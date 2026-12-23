import json
from pathlib import Path

import pytest

from harness.metrics import SCORERS, faithfulness, precision_at_k, recall_at_k, reciprocal_rank, tokens
from harness.run import load_cases

QUALITY = Path(__file__).parent.parent / "data" / "quality.jsonl"


def score(type_, output, **params):
    return SCORERS[type_]({"scorer": {"type": type_, **params}}, output)


def test_rank_metrics():
    assert precision_at_k(["a"], {"a"}, 5) == 0.2  # denominator is k, not the number returned
    assert precision_at_k(["a", "a", "b"], {"a", "b"}, 2) == 0.5  # a duplicate wastes its slot
    assert recall_at_k(["a", "a", "b"], {"a", "b"}, 2) == 0.5
    assert reciprocal_rank(["x", "x", "a"], {"a"}) == pytest.approx(1 / 3)
    assert reciprocal_rank(["x", "x", "a"], {"a"}, k=2) == 0
    assert precision_at_k([], {"a"}, 3) == 0


@pytest.mark.parametrize("relevant,k", [(set(), 3), ({"a"}, 0)])
def test_rank_metrics_reject_undefined_input(relevant, k):
    for fn in (precision_at_k, recall_at_k, reciprocal_rank):
        with pytest.raises(ValueError):
            fn(["a"], relevant, k)


def test_tokens():
    assert tokens("The café’s 1,200.0 m, −5 and .50; 10-12 isn’t 3/4") == [
        "cafe", "1200", "m", "-5", "and", "0.5", "10", "12", "isnt", "3/4"]


@pytest.mark.parametrize("output,gold,expected", [
    ("**12**.", "12", 1), ("$\\boxed{12}$", "12", 1), ("It is 12.0 kg", "12", 1), ("12kg", "12", 1),
    ("120", "12", 0), ("12.5", "12", 0), ("-12", "12", 0), ("1,200", "1200", 1), ("1,200", "200", 0),
    ("Parisian", "Paris", 0), ("PARIS!", "Paris", 1), ("Malmo", "Malmö", 1), ("New\nYork", "new york", 1),
    ("It is not Paris.", "Paris", 0), ("It isn’t Paris", "Paris", 0), ("Not Rome. Paris", "Paris", 1),
    ("No, 12", "12", 1), ("", "Paris", 0), ("a b", "A", 0),
])
def test_correctness(output, gold, expected):
    assert score("qa", output, answers=[gold])["correctness"] == expected


def test_reject_catches_hedging_but_not_correction():
    params = {"answers": ["Canberra"], "reject": ["Sydney"]}
    assert score("qa", "Sydney or Canberra", **params)["correctness"] == 0
    assert score("qa", "Canberra, not Sydney", **params)["correctness"] == 1


def test_token_f1():
    assert score("qa", "the red fox", answers=["fox", "red fox"])["token_f1"] == 1
    assert score("qa", "red red red fox", answers=["red fox"])["token_f1"] == pytest.approx(2 / 3)
    assert score("qa", "", answers=["fox"])["token_f1"] == 0


def test_faithfulness():
    ctx = "The Brask robot weighs 14.5 kg and was built by Orla Finch."
    assert faithfulness("The robot weighs 14.5 kg. It was built by Orla Finch.", ctx) == 1
    assert faithfulness("1. The robot weighs 14.5 kg.\n2. Orla Finch built the robot.", ctx) == 1
    assert faithfulness("The robot weighs 14 kg.", ctx) == 0
    assert faithfulness("The robot weighs 14.5 kg. It enjoys dancing at parties.", ctx) == 0.5
    assert faithfulness("", ctx) == 0
    # Known failures of the proxy, pinned so nobody mistakes it for entailment.
    assert faithfulness("The robot was not built by Orla Finch.", ctx) == 1
    assert faithfulness("Its mass is fourteen and a half kilograms.", ctx) == 0


@pytest.mark.parametrize("output,expected", [
    ("Not stated", 1), ("**Not stated.**", 1), ("The passage doesn’t say.", 1), ("I don't know.", 1),
    ("The cost is not explicitly mentioned; only the 4 sails are.", 1), ("It cannot be determined.", 1),
    ("I don't know, but it was probably Ivo.", 0), ("Not stated, but it opened in 1987.", 0),
    ("The builder is unknown to most, it was Ivo.", 0), ("Ivo", 0), ("", 0),
    ("The passage does not indicate this.", 1), ("It doesn't tell us.", 1), ("That is not included in the text.", 1),
    ("Not stated, but Ivo built it.", 1),  # known failure: a guess with no hedge word or new number gets through
])
def test_unanswerable(output, expected):
    assert score("unanswerable", output, context="The mill has 4 sails.") == {"correctness": expected}


def test_exact_format():
    want = {"json": {"n": 1, "ok": True}}
    for output, expected in [('{"ok": true, "n": 1}', 1), ('```json\n{"n": 1, "ok": true}\n```', 1),
                             ('{"n": true, "ok": 1}', 0), ('{"n": 1}', 0), ('{"n": 1, "ok": true, "x": 0}', 0),
                             ('Here: {"n": 1, "ok": true}', 0), ("[1]", 0), ("", 0), ("[" * 100_000, 0)]:
        assert score("exact_format", output, **want)["correctness"] == expected, output[:40]
    for output, expected in [(" **Negative**.\n", 1), ("It is negative", 0), ("positive or negative", 0), ("", 0)]:
        assert score("exact_format", output, label="negative")["correctness"] == expected, output


def test_quality_suite():
    for c in load_cases(QUALITY):
        s, prompt = c["scorer"], c["messages"][-1]["content"]
        fn = SCORERS[s["type"]]
        if "context" in s:
            assert s["context"] in prompt, c["id"]
        for answer in s.get("answers", []):
            got = fn(c, answer)
            assert got["correctness"] == got["token_f1"] == 1, (c["id"], answer)
        if s["type"] == "qa":
            assert fn(c, prompt)["correctness"] == 0, c["id"]  # the question must not leak its answer
        if s["type"] == "grounded_qa":
            assert fn(c, s["answers"][0])["faithfulness"] == 1, c["id"]
            assert fn(c, "Not stated")["correctness"] == 0, c["id"]
        if s["type"] == "unanswerable":
            assert fn(c, "Not stated")["correctness"] == 1, c["id"]
        if s["type"] == "exact_format":
            assert fn(c, json.dumps(s["json"]) if "json" in s else s["label"])["correctness"] == 1, c["id"]

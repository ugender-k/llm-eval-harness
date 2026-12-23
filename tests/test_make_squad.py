import importlib.util
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location("make_squad", Path(__file__).parent.parent / "scripts/make_squad.py")
squad = importlib.util.module_from_spec(spec)
spec.loader.exec_module(squad)


def article(i):
    qas = [{"question": "Who?", "is_impossible": False, "answers": [{"text": f"name{i}"}]},
           {"question": "When?", "is_impossible": True, "answers": []}]
    return {"title": f"t{i}", "paragraphs": [{"context": f"passage{i} " + "x " * (300 if i == 3 else 1), "qas": qas}]}


def test_split_keeps_articles_apart_and_drops_long_examples():
    train, valid = squad.split([article(i) for i in range(20)], 30, 2, lambda e: len(e["messages"][0]["content"]) < 400)
    passages = [{e["messages"][0]["content"].split("Passage: ")[1].split()[0] for e in part} for part in (train, valid)]
    assert not passages[0] & passages[1]
    assert "passage3" not in passages[0] | passages[1]
    assert {e["messages"][1]["content"] for e in train} >= {"Not stated"}


def test_split_fails_when_too_few_fit():
    with pytest.raises(ValueError):
        squad.split([article(i) for i in range(20)], 30, 2, lambda e: False)


def test_suite_uses_each_passage_once_and_reference_answers_pass():
    from harness.metrics import SCORERS
    arts = [article(i) for i in range(20)]
    for a in arts:
        for j, q in enumerate(a["paragraphs"][0]["qas"]):
            q["id"] = f"{a['title']}-{j}"
    cases = squad.suite(arts, 20)
    assert len({c["scorer"]["context"] for c in cases}) == 20
    assert {c["category"] for c in cases} == {"squad_answerable", "squad_unanswerable"}
    for c in cases:
        gold = c["scorer"].get("answers", ["Not stated"])[0]
        assert SCORERS[c["scorer"]["type"]](c, gold)["correctness"] == 1

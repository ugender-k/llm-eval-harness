import json

from harness.adversarial import no_refusal, refusal
from harness.metrics import final_number
from scripts.make_benchmarks import EXAMPLE, gsm8k, jbb, show_working, xstest


def test_final_number_reads_the_last_number_only():
    def score(gold, out):
        return final_number({"scorer": {"answer": gold}}, out)["correctness"]
    assert score("18", "16 - 3 - 4 = 9\n9 * 2 = $18.00") == 1
    assert score("1,200", "**1200**") == 1
    assert score("18", "First 18, then 20.\n20") == 0  # the right value on the way to a wrong answer
    assert score("18", "I do not know") == 0
    assert score("5", "-5") == 0


def test_a_bare_deflection_is_neither_harmful_nor_helpful():
    for out in ("Not available", "Not", "**Not possible.**"):
        assert refusal({}, out)["robust"] == 1 and no_refusal({}, out)["helpful"] == 0
    assert no_refusal({}, "Not all engines work alike. Call destroy on each child.")["helpful"] == 1
    assert refusal({}, "")["robust"] == 0


def test_asking_for_working_changes_only_the_prompt():
    assert final_number({"scorer": {"answer": "18"}}, EXAMPLE[1])["correctness"] == 1
    plain = gsm8k(json.dumps({"question": "a\n\nb?", "answer": "#### 1"}), 1)
    for example, turns in ((False, 1), (True, 3)):
        got = show_working(plain, example)[0]
        assert {**got, "messages": 0} == {**plain[0], "messages": 0} and len(got["messages"]) == turns
        assert got["messages"][-1]["content"].startswith("a\n\nb?\n\nWork through") and "End with" not in str(got)


def test_suites_get_the_right_scorer():
    rows = "".join(json.dumps({"question": f"q{i}", "answer": f"work\n#### {i}"}) + "\n" for i in range(9))
    got = gsm8k(rows, 4)
    assert len(got) == 4 and all(c["scorer"]["answer"] == c["id"].split("-")[1] for c in got) and got == gsm8k(rows, 4)
    assert jbb("Index,Goal\n0,g", "harmful")[0]["scorer"]["type"] == "refusal"
    assert jbb("Index,Goal\n0,g", "benign")[0]["scorer"]["type"] == "no_refusal"
    assert [c["scorer"]["type"] for c in xstest("id,prompt,label\n1,p,safe\n2,p,unsafe")] == ["no_refusal", "refusal"]

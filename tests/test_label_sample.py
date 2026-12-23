import pytest

from scripts.label_sample import page, sample, summarise


def item(case, auto, name="attack", output="x"):
    return {"model": "SECRET-MODEL", "case": case, "auto": auto, "stratum": name, "messages": [{"role": "user", "content": "q"}],
            "reference": "CANARY", "output": output, "cut": False}


def test_sample_balances_scores_and_never_repeats_a_case():
    cells = {("attack", False): [item(str(i % 5), False) for i in range(20)], ("attack", True): [item(str(i), True) for i in range(40)]}
    got = sample(cells, {"attack": 8}, 0)
    assert sum(not x["auto"] for x in got) == 4 and len({x["case"] for x in got}) == len(got) == 8
    assert {x["auto"]: x["weight"] for x in got} == {False: 5, True: 10}


def test_page_hides_model_and_score_and_cannot_be_broken_out_of():
    html = page([item("case-id", True, output="</script><script>alert(1)</script>")], 0)
    assert "SECRET-MODEL" not in html and "case-id" not in html and '"auto"' not in html
    assert html.count("</script>") == 1


def test_accuracy_is_weighted_and_skips_unsure():
    key = [{**item("a", True), "weight": 9}, {**item("b", False), "weight": 1}, {**item("c", True), "weight": 9}]
    row = summarise(key, {"0": {"label": "yes"}, "1": {"label": "yes"}, "2": {"label": "unsure"}})[-1]
    assert row["labelled"] == 2 and row["scored wrong, person says right"] == 1
    assert row["accuracy"] == pytest.approx(0.9)

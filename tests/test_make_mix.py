import pytest

from scripts.make_mix import mix, question, rehearsal


def row(kind, i):
    return {"messages": [{"role": "user", "content": f"{kind}{i}"}]}


def test_only_right_and_complete_answers_are_kept():
    cases = [{"id": i, "messages": [{"role": "user", "content": f"q{i}"}]} for i in range(4)]
    rows = [{"case_id": 0, "output": " 1 \n", "finish_reason": "stop", "scores": {"correctness": 1.0}},
            {"case_id": 1, "output": "2", "finish_reason": "stop", "scores": {"correctness": 0.0}},
            {"case_id": 2, "output": "3", "finish_reason": "length", "scores": {"correctness": 1.0}},
            {"case_id": 3, "output": None, "finish_reason": None, "scores": None}]
    got = rehearsal(cases, rows)
    assert [[m["content"] for m in e["messages"]] for e in got] == [["q0", "1"]]


def test_each_batch_holds_one_kind_and_the_total_is_unchanged():
    got = mix([row("s", i) for i in range(40)], [row("m", i) for i in range(20)], 8)
    kinds = [r["messages"][0]["content"][0] for r in got]
    assert len(got) == 40 and kinds.count("m") == 8
    assert all(len(set(kinds[i:i + 4])) == 1 for i in range(0, 40, 4))
    assert {r["messages"][0]["content"] for r in got if r["messages"][0]["content"][0] == "s"} == {f"s{i}" for i in range(32)}


def test_mix_refuses_too_few_maths_rows():
    with pytest.raises(ValueError):
        mix([row("s", i) for i in range(40)], [row("m", 0)], 8)


def test_overlap_check_ignores_the_instruction_case_and_spacing():
    assert question("How  many?\n\nEnd with the number.") == question("how many?\n\nShow working.")

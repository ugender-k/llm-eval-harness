import hashlib
import json

import pytest

from harness.seeds import compare, t_interval


def test_t_interval_matches_a_hand_calculation():
    mean, low, high = t_interval([1.0, 2.0, 3.0])  # sd 1, so half-width is 4.303 / sqrt(3)
    assert (mean, low, high) == pytest.approx((2, 2 - 2.4844, 2 + 2.4844), abs=1e-3)


def test_compare_pairs_methods_by_seed(tmp_path):
    suite = tmp_path / "s.jsonl"
    case = {"messages": [{"role": "user", "content": "q"}], "category": "c", "scorer": {"type": "qa", "answers": ["yes"]}}
    suite.write_text("".join(json.dumps({"id": str(i), **case}) + "\n" for i in range(4)))
    right = {"x-s0": 4, "x-s1": 3, "y-s0": 2, "y-s1": 1}
    for label, n in right.items():
        d = tmp_path / label
        d.mkdir()
        (d / "s.meta.json").write_text(json.dumps({"suite_sha256": hashlib.sha256(suite.read_bytes()).hexdigest()}))
        (d / "s.jsonl").write_text("".join(json.dumps({"case_id": str(i), "output": "yes" if i < n else "no"}) + "\n"
                                           for i in range(4)))
    row = next(r for r in compare(tmp_path, "x", "y", [0, 1], [suite]) if r["group"] == "all" and r["metric"] == "correctness")
    assert row["x"] == [1, 0.75] and row["y"] == [0.5, 0.25]
    assert (row["difference"], row["low"], row["high"]) == pytest.approx((0.5, 0.5, 0.5))
    (tmp_path / "x-s0" / "s.jsonl").write_text("".join(json.dumps({"case_id": str(i), "error": "x"}) + "\n" for i in range(4)))
    with pytest.raises(ValueError):
        compare(tmp_path, "x", "y", [0, 1], [suite])

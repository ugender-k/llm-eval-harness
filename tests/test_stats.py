import pytest

from harness.stats import bootstrap_ci, holm, mcnemar, paired_bootstrap_ci


def test_bootstrap_ci():
    mean, low, high = bootstrap_ci([1] * 30 + [0] * 30)
    assert mean == 0.5
    # Normal approximation: 0.5 +- 1.96 * sqrt(0.25 / 60) = 0.373..0.627
    assert low == pytest.approx(0.373, abs=0.02) and high == pytest.approx(0.627, abs=0.02)
    assert bootstrap_ci([1, 0, 1]) == bootstrap_ci([1, 0, 1])
    assert bootstrap_ci([1] * 60) == (1, 1, 1)


def test_pairing_uses_ids_and_removes_shared_difficulty():
    a = {i: i % 2 for i in range(60)}
    b = dict(reversed(a.items()))  # same answers in another order
    assert paired_bootstrap_ci(a, b) == (0, 0, 0)
    assert paired_bootstrap_ci({"x": 1, "y": 1}, {"y": 0, "x": 0})[0] == 1  # sign is a - b


def test_mcnemar():
    base = {i: 0 for i in range(60)}
    wins = lambda n: {i: int(i < n) for i in range(60)}
    assert mcnemar(wins(5), base) == (5, 0, 0.0625)
    assert mcnemar(base, wins(6)) == (0, 6, 0.03125)
    assert mcnemar(base, base) == (0, 0, 1)
    assert mcnemar({1: 1, 2: 0}, {1: 0, 2: 1}) == (1, 1, 1)


def test_holm():
    assert holm([0.04, 0.01, 0.03]) == pytest.approx([0.06, 0.03, 0.06])  # input order, monotone
    assert holm([0.9, 0.8]) == [1, 1]


@pytest.mark.parametrize("call", [
    lambda: bootstrap_ci([]), lambda: bootstrap_ci([float("nan")]), lambda: bootstrap_ci([1], alpha=0),
    lambda: paired_bootstrap_ci({}, {}), lambda: paired_bootstrap_ci({1: 1}, {1: 1, 2: 0}),
    lambda: mcnemar({1: 1}, {2: 1}), lambda: mcnemar({1: 0.5}, {1: 1}), lambda: holm([]), lambda: holm([1.2]),
])
def test_bad_input_raises(call):
    with pytest.raises(ValueError):
        call()

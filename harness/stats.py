"""Uncertainty for small paired evals. Paired functions take {case_id: value} so rows cannot be misaligned."""
import math
import random
from statistics import fmean


def bootstrap_ci(values, alpha=0.05, n_boot=10_000, seed=0):
    """-> (mean, low, high), percentile bootstrap over cases. If every value is equal the interval has zero
    width: that says the sample has no spread, not that the true mean is known."""
    values = list(values)
    if not values or not all(math.isfinite(v) for v in values):
        raise ValueError("need at least one value, all finite")
    if not 0 < alpha < 1 or n_boot < 1:
        raise ValueError("need 0 < alpha < 1 and n_boot >= 1")
    rng = random.Random(seed)
    means = sorted(fmean(rng.choices(values, k=len(values))) for _ in range(n_boot))
    cut = int(alpha / 2 * n_boot)
    return fmean(values), means[cut], means[-1 - cut]


def _pairs(a, b):
    if not a or a.keys() != b.keys():
        raise ValueError("paired comparison needs the same, non-empty set of case ids on both sides")
    return [(a[i], b[i]) for i in a]


def paired_bootstrap_ci(a, b, **kw):
    """-> (mean of a - b, low, high). Resamples cases, so each model keeps its own answer to the same case."""
    return bootstrap_ci([x - y for x, y in _pairs(a, b)], **kw)


def mcnemar(a, b):
    """-> (only a right, only b right, exact two-sided p). Under H0 each disagreement is a fair coin flip."""
    pairs = _pairs(a, b)
    if any(v not in (0, 1) for p in pairs for v in p):
        raise ValueError("McNemar needs binary outcomes")
    a_only, b_only = sum(x > y for x, y in pairs), sum(x < y for x, y in pairs)
    n = a_only + b_only
    tail = sum(math.comb(n, i) for i in range(min(a_only, b_only) + 1))
    return a_only, b_only, min(1.0, 2 * tail / 2**n)


def holm(pvalues):
    """Holm-adjusted p-values in the input order. Reject where adjusted p <= alpha."""
    if not pvalues or not all(0 <= p <= 1 for p in pvalues):
        raise ValueError("need at least one p-value, all in 0..1")
    m, worst, out = len(pvalues), 0.0, [0.0] * len(pvalues)
    for rank, i in enumerate(sorted(range(m), key=pvalues.__getitem__)):
        worst = max(worst, min(1.0, (m - rank) * pvalues[i]))
        out[i] = worst
    return out

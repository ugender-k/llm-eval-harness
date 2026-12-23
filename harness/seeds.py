"""Compare two methods across training seeds. The seed, not the question, is the unit of evidence here.

  python -m harness.seeds --a lora --b qlora --seeds 0 1 2 --suites data/external/squad_v2.jsonl data/quality.jsonl

Reads runs/<method>-s<seed>/ and writes aggregates to results/seeds.json and results/seeds.md.
"""
import argparse
import json
import statistics
from pathlib import Path

from harness.score import score_run

T95 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262}


def t_interval(xs):
    """Mean and 95% t interval. With three seeds it is wide, and it should be."""
    mean = statistics.mean(xs)
    half = T95[len(xs) - 1] * statistics.stdev(xs) / len(xs) ** 0.5
    return mean, mean - half, mean + half


def means(run_dir, suite):
    """{(category or "all", metric): mean}. Refuses failed requests: means over different cases are not comparable."""
    _, rows = score_run(run_dir, suite)
    if any(r["scores"] is None for r in rows):
        raise ValueError(f"{run_dir}: {suite} has failed requests")
    cells = {}
    for r in rows:
        for metric, v in r["scores"].items():
            for group in ("all", r["category"]):
                cells.setdefault((group, metric), []).append(v)
    return {k: statistics.mean(v) for k, v in cells.items()}


def compare(runs, a, b, seeds, suites):
    out = []
    for suite in map(Path, suites):
        got = {m: [means(Path(runs) / f"{m}-s{s}", suite) for s in seeds] for m in (a, b)}
        for key in got[a][0]:
            x, y = ([g[key] for g in got[m]] for m in (a, b))
            mean, low, high = t_interval([i - j for i, j in zip(x, y)])
            out.append({"suite": suite.stem, "group": key[0], "metric": key[1], a: x, b: y,
                        "difference": mean, "low": low, "high": high})
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--runs", default="runs")
    p.add_argument("--a", required=True)
    p.add_argument("--b", required=True)
    p.add_argument("--seeds", nargs="+", type=int, required=True)
    p.add_argument("--suites", nargs="+", required=True)
    p.add_argument("--out", default="results")
    a = p.parse_args()
    rows = compare(a.runs, a.a, a.b, a.seeds, a.suites)
    (Path(a.out) / "seeds.json").write_text(json.dumps({"seeds": a.seeds, "rows": rows}, indent=2) + "\n")
    lines = [f"# {a.a} vs {a.b} across training seeds {', '.join(map(str, a.seeds))}", "",
             f"Each list has one mean per seed. The difference is {a.a} minus {a.b}, paired by seed, with a 95% t interval over "
             "seeds. Intervals are not corrected for the number of rows.", "",
             "`token_f1` and `faithfulness` cover only cases whose answer is in the passage. `faithfulness` counts a wrong \"Not stated\" "
             "as 0, because those words are not in the passage: a lower value can mean more declining, not more invention.", "",
             f"| suite | group | metric | {a.a} | {a.b} | difference [95% CI] |", "| --- | --- | --- | --- | --- | --- |"]
    for r in rows:
        x, y = (" ".join(f"{v:.2f}" for v in r[m]) for m in (a.a, a.b))
        lines.append(f"| {r['suite']} | {r['group']} | {r['metric']} | {x} | {y} | "
                     f"{r['difference']:+.2f} [{r['low']:+.2f}, {r['high']:+.2f}] |")
    (Path(a.out) / "seeds.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()

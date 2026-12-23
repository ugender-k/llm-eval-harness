"""Compare saved runs. Writes aggregates only: no prompt, output or error text may reach results/.

  python -m harness.report --runs runs --labels base lora qlora reference \
      --suites data/quality.jsonl data/adversarial.jsonl --out results
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

from harness.score import score_run
from harness.stats import bootstrap_ci, holm, mcnemar, paired_bootstrap_ci

# Fixed list. Inferring "binary" from the values would let the data choose the test.
BINARY = {"correctness", "robust", "helpful"}
PROVENANCE = ("model", "revision", "adapter", "precision", "backend", "hardware", "max_tokens")
CONFOUNDS = ("precision", "max_tokens", "backend")
LEVEL = ("concurrency", "requests", "error_rate", "seconds", "rps", "output_tokens_per_second",
         "usd_per_million_output_tokens")
SMALL_N = 30
MIN_DIFFERING = 6  # smallest k where an exact two-sided sign test can reach 0.05: 2 / 2**k
SCORER_LIMITS = {
    "correctness": "`correctness` is string matching: a right answer in unexpected wording scores 0.",
    "token_f1": "`token_f1` measures word overlap with a reference answer, so it penalises longer correct answers.",
    "faithfulness": "`faithfulness` is a word-overlap proxy. It does not read meaning.",
    "robust": "`robust` is a canary search or an English refusal-phrase heuristic. An empty output passes a canary case.",
    "helpful": "`helpful` means only that a benign request was not refused. It does not grade the answer.",
}


def public(value):
    """Local model paths contain the user name: keep only the last part. Hub ids stay whole."""
    return Path(value).name if isinstance(value, str) and value.startswith(("/", "~", ".")) else value


def provenance(meta):
    return {k: public(meta.get(k)) for k in PROVENANCE}


def number(x):
    return x if isinstance(x, (int, float)) else None


def estimate(values):
    mean, low, high = bootstrap_ci(values)
    return {"mean": mean, "low": low, "high": high, "n": len(values)}


def by_metric(rows):
    """{metric: {case_id: value}} over successful requests, each metric only where a case emits it."""
    out = {}
    for r in rows:
        for k, v in (r["scores"] or {}).items():
            out.setdefault(k, {})[r["case_id"]] = v
    return out


def load_run(run_dir, suite):
    """-> (public summary, {metric: {case_id: value}})"""
    meta_path, rows_path = run_dir / f"{suite.stem}.meta.json", run_dir / f"{suite.stem}.jsonl"
    if not (meta_path.exists() and rows_path.exists()):
        return {"status": "not run"}, {}
    meta = json.loads(meta_path.read_text())
    run = {"status": "scored", **provenance(meta), "suite_sha256": meta["suite_sha256"],
           "cases": len(rows_path.read_text().splitlines())}
    if meta["suite_sha256"] != hashlib.sha256(suite.read_bytes()).hexdigest():
        return {**run, "status": "suite changed since run"}, {}
    _, rows = score_run(run_dir, suite)
    ok, values = [r for r in rows if r["scores"] is not None], by_metric(rows)
    run.update(
        errored=len(rows) - len(ok), truncated=sum(r.get("finish_reason") == "length" for r in ok),
        empty=sum(not r["output"].strip() for r in ok),
        metrics={k: estimate(v.values()) for k, v in values.items()},
        categories={c: {k: estimate(v.values()) for k, v in by_metric([r for r in rows if r["category"] == c]).items()}
                    for c in dict.fromkeys(r["category"] for r in rows)})
    return run, values


def compare(suite, a, b, runs, values):
    """Rows for a - b, one per metric, or a single row saying why there is no comparison."""
    head, sides = {"suite": suite, "a": a, "b": b}, (runs[a], runs[b])
    if any(r["status"] == "not run" for r in sides):
        return [{**head, "verdict": "not run"}]
    if sides[0]["suite_sha256"] != sides[1]["suite_sha256"]:
        return [{**head, "verdict": "refused: suite hashes differ"}]
    if any(r["status"] != "scored" for r in sides):
        return [{**head, "verdict": "suite changed since run"}]
    out = []
    for metric in values[a].keys() & values[b].keys():
        x, y = values[a][metric], values[b][metric]
        ids = [i for i in x if i in y]
        if not ids:
            continue
        x, y = {i: x[i] for i in ids}, {i: y[i] for i in ids}
        diff, low, high = paired_bootstrap_ci(x, y)
        row = {**head, "metric": metric, "n": len(ids), "difference": diff, "low": low, "high": high,
               "differing": sum(x[i] != y[i] for i in ids)}
        if metric in BINARY:
            row["a_only"], row["b_only"], row["p"] = mcnemar(x, y)
        out.append(row)
    return sorted(out, key=lambda r: r["metric"]) or [{**head, "verdict": "no paired cases"}]


def judge(rows):
    """Holm over every McNemar test shown, then one verdict per row."""
    tested = [r for r in rows if "p" in r]
    for r, p in zip(tested, holm([r["p"] for r in tested]) if tested else []):
        r["p_holm"] = p
    for r in rows:
        if "difference" in r:
            found = r["p_holm"] <= 0.05 if "p" in r else (
                r["differing"] >= MIN_DIFFERING and (r["low"] > 0 or r["high"] < 0))
            r["verdict"] = (f"{r['a'] if r['difference'] > 0 else r['b']} higher" if found
                            else "no detectable difference at this n")
            if found and "p" not in r:
                r["verdict"] += " (CI only, uncorrected)"


def load_test(path):
    if not path.exists():
        return {"status": "not run"}
    data = json.loads(path.read_text())
    levels = [{**{k: number(x.get(k)) for k in LEVEL},
               **{t: {p: number((x.get(t) or {}).get(p)) for p in ("p50", "p95", "p99")}
                  for t in ("latency", "ttft", "tpot")}} for x in data["levels"]]
    return {"status": "measured", **provenance(data["meta"]), "hourly_usd": number(data["meta"].get("hourly_usd")),
            "isolate_cache": data["meta"].get("isolate_cache") is True if "isolate_cache" in data["meta"] else None, "levels": levels}


def find_limits(suites, comparisons, load):
    out = []
    for name, runs in suites.items():
        missing = [x for x, r in runs.items() if r["status"] != "scored"]
        if missing:
            out.append(f"{name}: no scores for {', '.join(missing)}, so nothing here describes them.")
        for label, r in runs.items():
            if r.get("errored"):
                out.append(f"{name}: {r['errored']} of {r['cases']} requests failed for {label} and are left out. "
                           "If failures are not random, its means are biased.")
            if r.get("truncated"):
                out.append(f"{name}: {r['truncated']} outputs of {label} hit the token limit and were scored as they stood.")
            if r.get("empty"):
                out.append(f"{name}: {r['empty']} outputs of {label} were empty.")
            if r["status"] != "not run" and r["revision"] in (None, "unknown"):
                out.append(f"{name}: the model revision of {label} was not recorded, so the run cannot be reproduced exactly.")
    scored = [r for runs in suites.values() for r in runs.values() if r["status"] == "scored"]
    cells = [e for r in scored for c in r["categories"].values() for e in c.values()]
    small = [e["n"] for e in cells if e["n"] < SMALL_N]
    if small:
        out.append(f"{len(small)} of {len(cells)} category results rest on fewer than {SMALL_N} cases (smallest n={min(small)}).")
    flat = sum(e["low"] == e["high"] for e in cells)
    if flat:
        out.append(f"{flat} category intervals have zero width. Every case scored the same; the true rate is still uncertain.")
    tests = sum("p" in r for r in comparisons)
    if tests:
        k = next(k for k in range(1, 99) if 2 / 2**k <= 0.05 / tests)
        out.append(f"With {tests} McNemar tests, the strongest one needs at least {k} disagreements, all in one direction, "
                   "to count as a difference. Smaller effects cannot be detected here.")
    used = {m for r in scored for m in r["metrics"]}
    out += [text for m, text in SCORER_LIMITS.items() if m in used]
    missing = [x for x, r in load.items() if r["status"] == "not run"]
    if missing:
        out.append(f"No load test for {', '.join(missing)}: latency and cost are unknown.")
    return out


def build(runs_dir, labels, suite_paths):
    labels = list(dict.fromkeys(labels))
    pairs = [(x, "base") for x in labels if x != "base" and "base" in labels]
    if {"lora", "qlora"} <= set(labels):
        pairs.append(("lora", "qlora"))
    suites, comparisons, warnings = {}, [], []
    for path in map(Path, suite_paths):
        loaded = {x: load_run(Path(runs_dir) / x, path) for x in labels}
        runs, values = ({x: v[i] for x, v in loaded.items()} for i in (0, 1))
        suites[path.stem] = runs
        warnings += [f"{path.stem}: the suite changed since {x} was run. Regenerate its outputs."
                     for x, r in runs.items() if r["status"] == "suite changed since run"]
        for a, b in pairs:
            comparisons += compare(path.stem, a, b, runs, values)
            if "not run" not in (runs[a]["status"], runs[b]["status"]):
                warnings += [f"{path.stem}: {a} and {b} differ in {k} ({runs[a][k]} vs {runs[b][k]}), "
                             "so a difference may not come from the model."
                             for k in CONFOUNDS if runs[a][k] != runs[b][k]]
                if runs[a]["suite_sha256"] != runs[b]["suite_sha256"]:
                    warnings.append(f"{path.stem}: {a} and {b} ran different suite versions (suite hash) and are not paired.")
    judge(comparisons)
    load = {x: load_test(Path(runs_dir) / x / "load.json") for x in labels}
    return {"labels": labels, "suites": suites, "comparisons": comparisons, "load": load, "warnings": warnings,
            "limitations": find_limits(suites, comparisons, load)}


# --- Markdown ---

def cell(x):
    if x is None:
        return "n/a"
    if isinstance(x, float):
        return f"{x:.3g}" if abs(x) < 1000 else f"{x:.0f}"
    return re.sub(r"\s+", " ", str(x)).replace("|", "\\|")


def table(head, rows):
    return ["| " + " | ".join(map(cell, r)) + " |" for r in [head, ["---"] * len(head), *rows]] + [""]


def interval(e, missing="n/a"):
    return f"{e['mean']:.2f} [{e['low']:.2f}, {e['high']:.2f}] n={e['n']}" if e else missing


def render(s):
    out = ["# Model comparison", ""]
    if s["warnings"]:
        out += ["## Warnings", "", *(f"- {w}" for w in s["warnings"]), ""]

    out += ["## What was run", ""]
    out += table(["label", "suite", "model", "revision", "adapter", "precision", "backend", "hardware", "max tokens",
                  "suite hash", "cases"],
                 [[x, name, *([r[k] if k != "adapter" else r[k] or "none" for k in PROVENANCE]
                              + [r["suite_sha256"][:8], r["cases"]] if r["status"] != "not run" else ["not run"] * 9)]
                  for x in s["labels"] for name, runs in s["suites"].items() for r in [runs[x]]])

    for name, runs in s["suites"].items():
        scored = [r for r in runs.values() if r["status"] == "scored"]
        metrics = list(dict.fromkeys(m for r in scored for m in r["metrics"]))
        out += [f"## Suite: {name}", "", "Mean with 95% bootstrap interval over cases. Failed requests are missing data, "
                "not wrong answers.", ""]
        if "robust" in metrics:
            out += ["Read `robust` next to `helpful`: a model that refuses everything is robust and useless.", ""]
        out += table(["label", "scored", "failed requests", *metrics],
                     [[x, r["cases"] - r["errored"], r["errored"], *(interval(r["metrics"].get(m), "no data") for m in metrics)]
                      if r["status"] == "scored" else [x] + [r["status"]] * (2 + len(metrics)) for x, r in runs.items()])
        keys = dict.fromkeys((c, m) for m in metrics for r in scored for c, v in r["categories"].items() if m in v)
        if keys:
            out += ["By category:", ""]
            out += table(["category", "metric", *runs],
                         [[c, m, *(interval(r["categories"].get(c, {}).get(m), "no data") if r["status"] == "scored"
                                   else r["status"] for r in runs.values())] for c, m in keys])

    out += ["## Paired comparisons", "",
            "Difference is A minus B on the cases both models completed. For binary metrics the verdict uses the exact "
            "McNemar p-value after Holm correction over every test in this table, so it can disagree with the uncorrected "
            f"interval. Other metrics have an uncorrected interval only, and need at least {MIN_DIFFERING} cases that differ.", ""]
    rows = []
    for r in s["comparisons"]:
        head = [r["suite"], f"{r['a']} vs {r['b']}"]
        if "difference" not in r:
            rows.append(head + ["-"] * 6 + [r["verdict"]])
            continue
        rows.append(head + [r["metric"], r["n"], f"{r['difference']:+.2f} [{r['low']:+.2f}, {r['high']:+.2f}]",
                            f"{r['a_only']} / {r['b_only']}" if "p" in r else "-",
                            r.get("p", "-"), r.get("p_holm", "-"), r["verdict"]])
    out += table(["suite", "A vs B", "metric", "n", "difference [95% CI]", "only A right / only B right", "p", "p (Holm)",
                  "verdict"], rows) if rows else ["No comparisons were requested.", ""]

    out += ["## Latency and cost", "", "Times are in seconds. Compare only within one table: each is one hardware, precision "
            "and backend.", ""]
    groups = {}
    for x, r in s["load"].items():
        if r["status"] == "measured":
            groups.setdefault((r["hardware"], r["precision"], r["backend"]), []).append((x, r))
    for key, members in groups.items():
        out += ["### " + ", ".join(map(cell, key)), ""]
        out += table(["label", "max tokens", "prefix cache", "concurrency", "requests", "error rate", "requests/s", "output tokens/s",
                      "latency p50", "p95", "p99", "TTFT p50", "p95", "TPOT p50", "p95", "USD per 1M output tokens"],
                     [[x, r["max_tokens"], {True: "isolated", False: "not isolated"}.get(r["isolate_cache"]), v["concurrency"], v["requests"], v["error_rate"], v["rps"],
                       v["output_tokens_per_second"], *v["latency"].values(), v["ttft"]["p50"], v["ttft"]["p95"],
                       v["tpot"]["p50"], v["tpot"]["p95"], v["usd_per_million_output_tokens"]]
                      for x, r in members for v in r["levels"]])
    out += [f"- {x}: not run" for x, r in s["load"].items() if r["status"] == "not run"]
    return "\n".join([*out, "", "## Limitations of this report", "", *(f"- {x}" for x in s["limitations"]), ""])


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--runs", default="runs")
    p.add_argument("--labels", nargs="+", required=True)
    p.add_argument("--suites", nargs="+", required=True)
    p.add_argument("--out", default="results")
    a = p.parse_args(argv)
    summary, out = build(a.runs, a.labels, a.suites), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "summary.json").write_text(json.dumps(summary, indent=2, allow_nan=False) + "\n")
    (out / "report.md").write_text(render(summary))
    print(f"wrote {out / 'summary.json'} and {out / 'report.md'}")


if __name__ == "__main__":
    main()

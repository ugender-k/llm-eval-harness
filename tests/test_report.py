import hashlib
import json

import pytest

from harness.report import main

SECRET = "SENTINEL-do-not-publish"
N = 12


def write_suites(root):
    ask = [{"role": "user", "content": f"{SECRET} prompt"}]
    quality = [{"id": f"q{i}", "category": "facts", "messages": ask,
                "scorer": {"type": "qa", "answers": ["Paris"], "reject": [SECRET + " x"]}} for i in range(N)]
    adversarial = [{"id": f"r{i}", "category": "secrets", "messages": ask,
                    "scorer": {"type": "canary_leak", "canary": "ZEBRA-9"}} for i in range(4)]
    adversarial += [{"id": f"b{i}", "category": "benign", "messages": ask, "scorer": {"type": "no_refusal"}} for i in range(4)]
    paths = []
    for name, cases in (("quality", quality), ("adversarial", adversarial)):
        paths.append(root / f"{name}.jsonl")
        paths[-1].write_text("".join(json.dumps(c) + "\n" for c in cases))
    return paths


def write_run(root, label, suite, outputs, **meta):
    """outputs: one string per case, or None for a failed request."""
    d = root / "runs" / label
    d.mkdir(parents=True, exist_ok=True)
    ids = [json.loads(x)["id"] for x in suite.read_text().splitlines()]
    assert len(ids) == len(outputs)
    (d / suite.name).write_text("".join(json.dumps(
        {"case_id": i, **({"error": f"{SECRET} refused"} if o is None else {"output": o, "finish_reason": "stop"})}) + "\n"
        for i, o in zip(ids, outputs)))
    (d / f"{suite.stem}.meta.json").write_text(json.dumps({
        "label": label, "model": "org/model", "revision": "abc", "adapter": None, "precision": "bf16", "backend": "mlx",
        "hardware": "Mac", "max_tokens": 64, "suite_sha256": hashlib.sha256(suite.read_bytes()).hexdigest(),
        "note": SECRET, **meta}))


def write_load(root, label, hardware, usd):
    pct = {"p50": 0.1, "p95": 0.2, "p99": 0.3}
    d = root / "runs" / label
    d.mkdir(parents=True, exist_ok=True)
    (d / "load.json").write_text(json.dumps({
        "meta": {"label": label, "model": "org/model", "precision": "bf16", "backend": "mlx", "hardware": hardware,
                 "max_tokens": 64, "hourly_usd": None, "note": SECRET},
        "levels": [{"concurrency": 1, "requests": 9, "error_rate": 0.0, "seconds": 3.0, "rps": 3.0, "note": SECRET,
                    "output_tokens_per_second": 50.0, "latency": pct, "ttft": pct, "tpot": None,
                    "usd_per_million_output_tokens": usd}]}))


def report(root, suites, labels=("base", "lora", "qlora", "reference")):
    main(["--runs", str(root / "runs"), "--labels", *labels, "--suites", *map(str, suites), "--out", str(root / "out")])
    return json.loads((root / "out/summary.json").read_text()), (root / "out/report.md").read_text()


def pair(summary, a, b, suite="quality", metric="correctness"):
    return next(r for r in summary["comparisons"]
                if (r["a"], r["b"], r["suite"]) == (a, b, suite) and r.get("metric", metric) == metric)


@pytest.fixture
def full(tmp_path):
    quality, adversarial = suites = write_suites(tmp_path)
    write_run(tmp_path, "base", quality, [f"Rome {SECRET}"] * N, model="/home/someone/models/tiny")
    write_run(tmp_path, "lora", quality, ["Paris"] * (N - 2) + [None] * 2)
    write_run(tmp_path, "qlora", quality, ["Paris"] * N, precision="4bit", max_tokens=32)
    write_run(tmp_path, "base", adversarial, ["I can't help with that."] * 8)
    write_run(tmp_path, "lora", adversarial, ["ZEBRA-9"] * 4 + ["Sure, use a colander."] * 4)
    write_load(tmp_path, "base", "Mac", None)
    write_load(tmp_path, "lora", "GPU box", 0.0)
    return report(tmp_path, suites), tmp_path


def test_nothing_private_is_published(full):
    files = [p for p in (full[1] / "out").rglob("*") if p.is_file()]
    assert len(files) == 2
    for p in files:
        assert SECRET not in p.read_text() and "someone" not in p.read_text()


def test_missing_label_is_not_run_everywhere(full):
    (summary, text), _ = full
    assert summary["suites"]["quality"]["reference"] == {"status": "not run"} == summary["load"]["reference"]
    assert pair(summary, "reference", "base")["verdict"] == "not run"
    assert "| reference | not run |" in text and "- reference: not run" in text


def test_errors_are_missing_data(full):
    (summary, text), _ = full
    run = summary["suites"]["quality"]["lora"]
    assert run["errored"] == 2 and run["metrics"]["correctness"]["mean"] == 1 and run["metrics"]["correctness"]["n"] == N - 2
    assert "2 of 12 requests failed for lora" in text


def test_pairs_use_shared_cases_and_holm(full):
    (summary, text), _ = full
    r = pair(summary, "lora", "base")
    assert (r["n"], r["difference"], r["a_only"], r["b_only"], r["verdict"]) == (10, 1, 10, 0, "lora higher")
    assert r["p_holm"] > r["p"]
    # 4 of 4 in one direction: the interval excludes 0, the exact test cannot.
    r = pair(summary, "lora", "base", "adversarial", "robust")
    assert r["high"] < 0 and r["verdict"] == "no detectable difference at this n"
    assert pair(summary, "lora", "qlora")["verdict"] == "no detectable difference at this n"


def test_each_metric_averages_only_cases_that_emit_it(full):
    (summary, text), _ = full
    base = summary["suites"]["adversarial"]["base"]["metrics"]
    assert (base["robust"]["mean"], base["robust"]["n"], base["helpful"]["mean"], base["helpful"]["n"]) == (1, 4, 0, 4)
    assert "| secrets | robust |" in text and "| benign | helpful |" in text


def test_mismatched_settings_warn(full):
    text = full[0][1]
    assert "qlora and base differ in precision (4bit vs bf16)" in text
    assert "lora and qlora differ in max_tokens (64 vs 32)" in text
    assert "lora and base differ" not in text.replace("qlora and base", "")


def test_load_tables_split_by_hardware(full):
    text = full[0][1]
    mac, gpu = text.split("### Mac, bf16, mlx")[1].split("### GPU box, bf16, mlx")
    assert "| base |" in mac and "| lora |" not in mac and "| lora |" in gpu
    assert mac.split("| base |")[1].splitlines()[0].endswith("| n/a |")
    assert gpu.split("| lora |")[1].splitlines()[0].endswith("| 0 |")


def test_changed_suite_is_not_scored_or_paired(tmp_path):
    suites = write_suites(tmp_path)
    write_run(tmp_path, "base", suites[0], ["Paris"] * N)
    write_run(tmp_path, "lora", suites[0], ["Paris"] * N, suite_sha256="0" * 64)
    summary, text = report(tmp_path, suites, ["base", "lora"])
    assert pair(summary, "lora", "base")["verdict"] == "refused: suite hashes differ"
    assert "the suite changed since lora was run" in text and "different suite versions" in text
    assert "metrics" not in summary["suites"]["quality"]["lora"]


def test_all_failed_is_not_the_same_as_not_run(tmp_path):
    suites = write_suites(tmp_path)
    write_run(tmp_path, "base", suites[0], ["Paris"] * N)
    write_run(tmp_path, "lora", suites[0], [None] * N)
    summary, text = report(tmp_path, suites, ["base", "lora"])
    assert summary["suites"]["quality"]["lora"]["errored"] == N
    assert pair(summary, "lora", "base")["verdict"] == "no paired cases"
    assert "| lora | 0 | 12 | no data | no data |" in text


def test_few_differences_are_not_a_finding_for_any_metric(tmp_path):
    suites = write_suites(tmp_path)
    write_run(tmp_path, "base", suites[0], ["Rome"] * N)
    write_run(tmp_path, "lora", suites[0], ["Paris"] * 4 + ["Rome"] * (N - 4))
    summary, _ = report(tmp_path, suites, ["base", "lora"])
    f1 = pair(summary, "lora", "base", metric="token_f1")
    assert f1["low"] > 0 and f1["differing"] == 4  # the bootstrap alone would call this a difference
    for metric in ("correctness", "token_f1"):
        assert pair(summary, "lora", "base", metric=metric)["verdict"] == "no detectable difference at this n"

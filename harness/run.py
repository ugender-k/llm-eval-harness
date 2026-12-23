"""Generate one model's outputs for one or more suites. Scoring is separate (harness.score), so a
scorer can change without paying for generation again.

  python -m harness.run --label base --model google/gemma-3-1b-it --precision bfloat16 --backend mlx \
      --hardware "Apple M5 Pro" --suite data/quality.jsonl data/adversarial.jsonl
"""
import argparse
import concurrent.futures
import hashlib
import json
import time
from pathlib import Path

from harness.client import chat


def load_cases(path):
    cases = [json.loads(x) for x in Path(path).read_text().splitlines() if x.strip()]
    ids = [c["id"] for c in cases]
    if not cases or len(set(ids)) != len(ids):
        raise ValueError(f"{path}: empty suite or duplicate ids")
    for c in cases:
        if not c["messages"] or "type" not in c["scorer"] or not c["category"]:
            raise ValueError(f"{path}: malformed case {c['id']}")
    return cases


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--label", required=True, help="Short name shown in the report: base, lora, qlora, reference")
    p.add_argument("--model", required=True)
    p.add_argument("--revision", default="unknown")
    p.add_argument("--adapter", default=None)
    p.add_argument("--precision", required=True)
    p.add_argument("--backend", required=True)
    p.add_argument("--hardware", required=True)
    p.add_argument("--url", default="http://127.0.0.1:8080")
    p.add_argument("--suite", nargs="+", required=True)
    p.add_argument("--max-tokens", type=int, default=256)
    p.add_argument("--concurrency", type=int, default=1)
    p.add_argument("--out", default="runs")
    a = p.parse_args()

    out = Path(a.out) / a.label
    out.mkdir(parents=True, exist_ok=True)
    for suite in a.suite:
        cases, name = load_cases(suite), Path(suite).stem
        start = time.perf_counter()
        with concurrent.futures.ThreadPoolExecutor(a.concurrency) as pool:
            got = list(pool.map(lambda c: chat(a.url, a.model, c["messages"], a.max_tokens), cases))
        meta = {k: getattr(a, k) for k in ("label", "model", "revision", "adapter", "precision", "backend",
                                          "hardware", "max_tokens", "concurrency")}
        meta.update(suite=name, suite_sha256=hashlib.sha256(Path(suite).read_bytes()).hexdigest(),
                    seconds=time.perf_counter() - start, created=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
        (out / f"{name}.jsonl").write_text(
            "".join(json.dumps({"case_id": c["id"], **g}, ensure_ascii=False) + "\n" for c, g in zip(cases, got)))
        (out / f"{name}.meta.json").write_text(json.dumps(meta, indent=2))
        errors = sum("error" in g for g in got)
        print(f"{a.label}/{name}: {len(got)} cases, {errors} errors, {meta['seconds']:.1f}s")
        if errors == len(got):
            raise SystemExit("every request failed: " + got[0]["error"])


if __name__ == "__main__":
    main()

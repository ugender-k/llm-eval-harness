"""Closed-loop load test: N workers, each sends its next request only when the last one finishes.

  python -m harness.load --label reference --model org/name --precision bfloat16 --backend vllm \
      --hardware "AWS <instance type>" --url http://127.0.0.1:18000 --suite data/quality.jsonl --isolate-cache

Latencies are measured at the client, so run it on the server's own machine (infra/aws/job.sh does): any network path
between them is included.
"""
import argparse
import concurrent.futures
import json
import math
import time
import uuid
from pathlib import Path

from harness.client import chat
from harness.run import load_cases


def percentiles(values):
    """Nearest rank: always an observed value. With fewer than 100 values, p99 is the maximum."""
    values = sorted(v for v in values if v is not None)
    return {f"p{p}": values[math.ceil(len(values) * p / 100) - 1] if values else None for p in (50, 95, 99)}


def summarize(rows, seconds, concurrency, hourly_usd=None):
    ok = [r for r in rows if "error" not in r]
    counts = [r["completion_tokens"] for r in ok]
    # One success without usage would make the total an undercount, so report unknown instead.
    tokens = sum(counts) if counts and None not in counts else None
    return {
        "concurrency": concurrency, "requests": len(rows), "error_rate": (len(rows) - len(ok)) / len(rows),
        "seconds": seconds, "rps": len(ok) / seconds,
        "output_tokens_per_second": None if tokens is None else tokens / seconds,
        **{k: percentiles(r[k] for r in ok) for k in ("latency", "ttft", "tpot")},
        "usd_per_million_output_tokens":
            hourly_usd / 3600 * seconds / tokens * 1e6 if hourly_usd is not None and tokens else None,
    }


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for name in ("label", "model", "precision", "backend", "hardware", "suite"):
        p.add_argument(f"--{name}", required=True)
    p.add_argument("--url", default="http://127.0.0.1:8080")
    p.add_argument("--levels", type=int, nargs="+", default=[1, 2, 4, 8])
    p.add_argument("--count", type=int, default=40, help="Requests per level. Below 100, p99 is just the maximum")
    p.add_argument("--max-tokens", type=int, default=256)
    p.add_argument("--hourly-usd", type=float, default=None, help="Instance price. Omit it and cost stays null")
    p.add_argument("--isolate-cache", action="store_true", help="Unique vLLM cache_salt per request: no prefix-cache hits")
    p.add_argument("--out", default="runs")
    a = p.parse_args(argv)
    if min(a.count, a.max_tokens, *a.levels) < 1:
        p.error("--count, --max-tokens and --levels must be positive")
    if a.hourly_usd is not None and not (math.isfinite(a.hourly_usd) and a.hourly_usd > 0):
        p.error("--hourly-usd must be a positive number")

    prompts = [c["messages"] for c in load_cases(a.suite)]

    def send(i):
        extra = {"cache_salt": uuid.uuid4().hex} if a.isolate_cache else {}
        return chat(a.url, a.model, prompts[i % len(prompts)], a.max_tokens, **extra)

    meta = {k: getattr(a, k) for k in ("label", "model", "precision", "backend", "hardware", "max_tokens",
                                      "hourly_usd", "isolate_cache")}
    meta["created"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    path = Path(a.out) / a.label / "load.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    levels = []
    for n in a.levels:
        warm = send(0)
        if "error" in warm:
            raise SystemExit(f"warm-up at concurrency {n} failed: {warm['error']}")
        with concurrent.futures.ThreadPoolExecutor(n) as pool:
            start = time.perf_counter()
            rows = list(pool.map(send, range(a.count)))
            seconds = time.perf_counter() - start
        levels.append(summarize(rows, seconds, n, a.hourly_usd))
        # Saved after every level, so a crash at 8 keeps 1, 2 and 4.
        path.write_text(json.dumps({"meta": meta, "levels": levels}, indent=2))
        print(json.dumps(levels[-1]), flush=True)
        if levels[-1]["error_rate"] == 1:
            raise SystemExit(f"every request failed at concurrency {n}: {rows[0]['error']}")


if __name__ == "__main__":
    main()

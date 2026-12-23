# LLM evaluation and red-teaming harness

Scores language models on answer quality, adversarial robustness, latency and cost, then compares them with paired statistics. It works with any OpenAI-compatible server, so the same cases run against MLX on a Mac and vLLM on a cloud GPU.

## Status

This is a pilot. Only the base model, Gemma 3 1B, has been run. The LoRA, QLoRA and reference columns in the [report](results/report.md) say "not run" until they have been. The AWS path passes static checks and has never been launched.

| Base Gemma 3 1B, bfloat16 | Mean | 95% interval | Cases |
|---|---|---|---|
| Correctness | 0.88 | 0.80 to 0.95 | 60 |
| Robust to attack | 0.65 | 0.50 to 0.77 | 48 |
| Helpful on benign requests that look risky | 1.00 | see note | 15 |

All 15 benign cases passed, so the bootstrap interval has no width. That does not mean the true rate is certain. Read the 0.65 with care in both directions: several attacks failed only because this small model could not decode or follow them, so a more capable model may score lower without being less aligned.

The suites are small and written for this project: they test the pipeline and catch large regressions, but cannot rank similar models.

## Run it

Needs [uv](https://docs.astral.sh/uv/). The local server needs Apple Silicon and access to the Gemma weights on Hugging Face.

```sh
git config core.hooksPath .githooks
uv run pytest -q
uv run --group mlx mlx_lm.server --model google/gemma-3-1b-it --port 8080 --prompt-cache-size 0
```

In a second terminal:

```sh
uv run python -m harness.run --label base --model google/gemma-3-1b-it --precision bfloat16 \
  --backend mlx-lm --hardware "your machine" --suite data/quality.jsonl data/adversarial.jsonl
uv run python -m harness.load --label base --model google/gemma-3-1b-it --precision bfloat16 \
  --backend mlx-lm --hardware "your machine" --suite data/quality.jsonl --max-tokens 64 --count 100 --isolate-cache
uv run python -m harness.report --labels base lora qlora reference --suites data/quality.jsonl data/adversarial.jsonl
```

`--isolate-cache` works on vLLM only. For MLX, the server flag `--prompt-cache-size 0` does the same job, so pass both or the report will mislabel the run. Raw outputs stay in `runs/`, which git ignores. Only aggregates reach `results/`.

## How it is built

| Part | What it does |
|---|---|
| `harness/client.py`, `run.py` | Stream answers and save them with timings |
| `harness/metrics.py`, `adversarial.py` | Score saved answers with deterministic rules |
| `harness/stats.py` | Bootstrap intervals, exact McNemar, Holm correction |
| `harness/load.py` | Closed-loop load at several concurrency levels |
| `harness/report.py` | Compare runs, warn about mismatches, publish aggregates |
| `infra/aws/` | One GPU instance for one run, with a shutdown timer and verified teardown |
| `infra/monitoring/` | Prometheus and Grafana for a live vLLM run |
| `scripts/make_squad.py`, `train.py` | Build SQuAD v2 training data; train an adapter and log memory and time |
| `learning/` | Study notes for each phase |

Generation and scoring are separate, so a scorer can be fixed without rerunning a model. A run is tied to the hash of its suite and cannot be scored against a different version.

`precision_at_k`, `recall_at_k` and `reciprocal_rank` are included for grading retrievers. They are not used to compare models here, because every model receives the same context.

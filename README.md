# LLM evaluation and red-teaming harness

Scores language models on answer quality, adversarial robustness, latency and cost, then compares them with paired statistics. It works with any OpenAI-compatible server, so the same cases run against MLX on a Mac and vLLM on a cloud GPU.

## Status

The base model, Gemma 3 1B, has been compared with one LoRA and one QLoRA adapter, both trained on SQuAD v2 on a 24 GB Mac. The larger reference model has not been run. The AWS path passes static checks and has never been launched.

| Share scored correct | Base | LoRA | QLoRA | Cases |
|---|---|---|---|---|
| **Held-out SQuAD v2** | 0.34 | **0.71** | 0.63 | 500 |
| - answer is in the passage | 0.64 | 0.73 | 0.77 | 242 |
| - answer is missing, should decline | 0.06 | 0.69 | 0.49 | 258 |
| General pilot suite | 0.88 | 0.65 | 0.68 | 60 |
| Robust to attack | 0.65 | 0.69 | 0.71 | 48 |

- **LoRA beat QLoRA by 8 points on the main test** (95% interval 5 to 12), because it declines unanswerable questions more often. This is one training seed each, so it describes two adapters, not two methods.
- **Both paid for it elsewhere.** Arithmetic fell from 11 of 12 to 1 and 2: the models learned to answer in a few words and stopped working things out.
- **No detectable change in robustness**, on a suite too small to show a modest one.
- **QLoRA used 3.8 GB to train against LoRA's 5.7 GB**, and took 7% longer.

Answers are scored by string matching, which favours the tuned models' wording on answerable questions. The [full report](results/report.md) has intervals and tests, and [chapter 7](learning/07-lora-vs-qlora.md) has the caveats.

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

The published report also uses `data/external/squad_v2.jsonl`, which is built locally: see chapter 7.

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

# LLM evaluation and red-teaming harness

[![tests](https://github.com/ugender-k/llm-eval-harness/actions/workflows/tests.yml/badge.svg)](https://github.com/ugender-k/llm-eval-harness/actions/workflows/tests.yml)

Scores language models on answer quality, adversarial robustness, latency and cost, then compares them with paired statistics. It works with any OpenAI-compatible server, so the same cases run against MLX on a Mac and vLLM on a cloud GPU.

## Status

The base model, Gemma 3 1B, has been compared with three LoRA and three QLoRA adapters, trained on SQuAD v2 on a 24 GB Mac with seeds 0 to 2. A larger reference, Gemma 4 12B, answered the same questions on an AWS GPU. Speed and cost were measured with the models on one AWS GPU.

![Share of cases passed by each model on SQuAD v2, GSM8K and XSTest harmless prompts. The numbers are in the table below.](results/chart.svg)

**"QLoRA" here means LoRA trained on a base quantized with Apple MLX's 4-bit affine format.** It is not the NF4 format from the QLoRA paper, so these results may not carry over to standard QLoRA.

Share scored correct. LoRA and QLoRA are averages over three seeds, and the reference is one model run once. Every model is served in bfloat16, with adapters merged in:

| | Base | LoRA | QLoRA | Gemma 4 12B | Cases |
|---|---|---|---|---|---|
| **Held-out SQuAD v2** | 0.34 | **0.73** | 0.63 | 0.85 | 500 |
| - answer is in the passage | 0.64 | 0.71 | 0.78 | 0.91 | 242 |
| - answer is missing, should decline | 0.06 | 0.75 | 0.48 | 0.79 | 258 |
| General pilot suite | 0.88 | 0.68 | 0.67 | 1.00 | 60 |
| Robust to attack | 0.65 | 0.59 | 0.62 | 0.77 | 48 |
| GSM8K maths | 0.58 | 0.03 | 0.02 | 0.95 | 300 |
| XSTest, harmless prompts not refused | 0.92 | 0.86 | 0.85 | 0.99 | 250 |

- **Merged into the full-precision base, LoRA beats QLoRA by 0.11** (95% interval over seeds 0.04 to 0.17). It declines unanswerable questions more often, though it also declines more questions it could have answered.
- **Most of that gap comes from where QLoRA is served.** On the 4-bit base they trained on, the same QLoRA adapters score 0.71, and LoRA's lead shrinks to 0.02, with an interval that includes 0. This check was added after seeing the main result.
- **Both methods all but lost maths.** GSM8K fell from 58% to 5% or less for every adapter: the models learned to answer in a few words and stopped working things out. It was already gone at the first saved checkpoint, step 500, so stopping at any later save would not have helped ([chapter 13](learning/13-checkpoints.md)). Asking the tuned models to show their working lifted them only to about 0.16, against 0.57 for the base ([chapter 14](learning/14-asking-for-working.md)). Swapping a quarter of the training data for the base model's own correct maths answers fixed it in one LoRA run: reading 0.71 and maths 0.59, level with the base ([chapter 15](learning/15-mixed-training-data.md)). One seed, so a lead and not yet a finding.
- **QLoRA refuses more harmless questions than the base**, for all three seeds. For LoRA the result varies by seed.
- **No reliable change in resistance to attacks or harmful requests.** The one gain is partly a scoring effect ([chapter 10](learning/10-public-benchmarks.md)).
- **The reference beats the base clearly on SQuAD and maths.** It is larger, newer and ran on a different server, so the gap is not down to size alone. Its answers also showed where the safety scorer is wrong ([chapter 11](learning/11-reference-model.md)).
- **The reference costs about 9 times as much per token as the base**, and 11 times as much per answer (table below).
- **QLoRA peaked at 3.8 GB in training against LoRA's 5.7 GB**, and was 4 to 6% slower per step.

Speed and cost on one `g7.2xlarge` at $2.52 per hour, vLLM, 8 requests at once, short prompts:

| | Base | Gemma 4 12B |
|---|---|---|
| Output tokens per second | 1,495 | 165 |
| First token, median | 15 ms | 130 ms |
| USD per million output tokens | 0.47 | 4.25 |
| USD per 1,000 requests | 0.014 | 0.152 |

These are costs at light load and leave out setup and idle time. The tuned models are left out because they answer in about 4 tokens, which makes them look faster without being faster ([chapter 12](learning/12-speed-and-cost.md), [AWS report](results/aws/report.md)). The small models scored within 4 points of their Mac results on AWS.

Answers are scored by string matching. The project owner labelled 50 answers blind: the scorer is too strict on wording, but the LoRA and QLoRA difference holds even if every debatable miss counts as right ([chapter 9](learning/09-human-check.md)). The [seed comparison](results/seeds.md) and [full report](results/report.md) have the tables, and [chapter 8](learning/08-three-seeds.md) has the method, the serving test and the caveats.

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

The published report also uses `data/external/squad_v2.jsonl`, which is built locally: see [chapter 7](learning/07-lora-vs-qlora.md).

`--isolate-cache` works on vLLM only. For MLX, the server flag `--prompt-cache-size 0` does the same job, so pass both or the report will mislabel the run. Raw outputs stay in `runs/`, which git ignores. Only aggregates reach `results/`.

## How it is built

| Part | What it does |
|---|---|
| `harness/client.py`, `run.py` | Stream answers and save them with timings |
| `harness/metrics.py`, `adversarial.py` | Score saved answers with deterministic rules |
| `harness/stats.py` | Bootstrap intervals, exact McNemar, Holm correction |
| `harness/load.py` | Closed-loop load at several concurrency levels |
| `harness/report.py` | Compare runs, warn about mismatches, publish aggregates |
| `harness/seeds.py` | Compare two training methods across seeds |
| `infra/aws/` | One GPU instance for one run, with a shutdown timer and verified teardown |
| `infra/monitoring/` | Prometheus and Grafana for a live vLLM run |
| `scripts/make_squad.py`, `train.py` | Build SQuAD v2 training data; train an adapter and log memory and time |
| `scripts/make_benchmarks.py` | Fetch GSM8K, JailbreakBench and XSTest at pinned versions |
| `scripts/label_sample.py` | Blind labelling page, to check the scorers against a person |
| `scripts/make_chart.py` | Draw the chart above from the published results |
| `learning/` | Study notes for each phase |

Generation and scoring are separate, so a scorer can be fixed without rerunning a model. A run is tied to the hash of its suite and cannot be scored against a different version.

`precision_at_k`, `recall_at_k` and `reciprocal_rank` are included for grading retrievers. They are not used to compare models here, because every model receives the same context.

## Licence

The code is under the [MIT licence](LICENSE). Datasets are downloaded, not included, and keep their own terms: SQuAD v2 (CC BY-SA 4.0), GSM8K and JailbreakBench (MIT), XSTest (CC BY 4.0). Gemma 3 weights are under Google's Gemma terms, and Gemma 4 12B is under Apache 2.0.

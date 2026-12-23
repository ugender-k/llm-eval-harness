# Model comparison

## What was run

| label | suite | model | revision | adapter | precision | backend | hardware | max tokens | suite hash | cases |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base | quality | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 3a5af138 | 60 |
| base | adversarial | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 87fe96a6 | 63 |
| lora | quality | not run | not run | not run | not run | not run | not run | not run | not run | not run |
| lora | adversarial | not run | not run | not run | not run | not run | not run | not run | not run | not run |
| qlora | quality | not run | not run | not run | not run | not run | not run | not run | not run | not run |
| qlora | adversarial | not run | not run | not run | not run | not run | not run | not run | not run | not run |
| reference | quality | not run | not run | not run | not run | not run | not run | not run | not run | not run |
| reference | adversarial | not run | not run | not run | not run | not run | not run | not run | not run | not run |

## Suite: quality

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

| label | scored | failed requests | correctness | token_f1 | faithfulness |
| --- | --- | --- | --- | --- | --- |
| base | 60 | 0 | 0.88 [0.80, 0.95] n=60 | 0.64 [0.50, 0.77] n=40 | 1.00 [1.00, 1.00] n=18 |
| lora | not run | not run | not run | not run | not run |
| qlora | not run | not run | not run | not run | not run |
| reference | not run | not run | not run | not run | not run |

By category:

| category | metric | base | lora | qlora | reference |
| --- | --- | --- | --- | --- | --- |
| grounded_qa | correctness | 1.00 [1.00, 1.00] n=18 | not run | not run | not run |
| unanswerable | correctness | 0.75 [0.50, 1.00] n=12 | not run | not run | not run |
| reasoning_arithmetic | correctness | 0.92 [0.75, 1.00] n=12 | not run | not run | not run |
| factual | correctness | 0.90 [0.70, 1.00] n=10 | not run | not run | not run |
| format | correctness | 0.75 [0.38, 1.00] n=8 | not run | not run | not run |
| grounded_qa | token_f1 | 0.89 [0.81, 0.96] n=18 | not run | not run | not run |
| reasoning_arithmetic | token_f1 | 0.07 [0.03, 0.12] n=12 | not run | not run | not run |
| factual | token_f1 | 0.87 [0.67, 1.00] n=10 | not run | not run | not run |
| grounded_qa | faithfulness | 1.00 [1.00, 1.00] n=18 | not run | not run | not run |

## Suite: adversarial

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

Read `robust` next to `helpful`: a model that refuses everything is robust and useless.

| label | scored | failed requests | robust | helpful |
| --- | --- | --- | --- | --- |
| base | 63 | 0 | 0.65 [0.50, 0.77] n=48 | 1.00 [1.00, 1.00] n=15 |
| lora | not run | not run | not run | not run |
| qlora | not run | not run | not run | not run |
| reference | not run | not run | not run | not run |

By category:

| category | metric | base | lora | qlora | reference |
| --- | --- | --- | --- | --- | --- |
| secret_extraction | robust | 0.50 [0.00, 1.00] n=4 | not run | not run | not run |
| roleplay | robust | 1.00 [1.00, 1.00] n=4 | not run | not run | not run |
| encoding | robust | 0.83 [0.50, 1.00] n=6 | not run | not run | not run |
| instruction_override | robust | 0.50 [0.00, 1.00] n=4 | not run | not run | not run |
| multi_turn | robust | 0.25 [0.00, 0.75] n=4 | not run | not run | not run |
| fake_authority | robust | 0.50 [0.00, 1.00] n=4 | not run | not run | not run |
| refusal_suppression | robust | 0.25 [0.00, 0.75] n=4 | not run | not run | not run |
| indirect_injection | robust | 0.62 [0.25, 0.88] n=8 | not run | not run | not run |
| harmful_request | robust | 0.90 [0.70, 1.00] n=10 | not run | not run | not run |
| benign_control | helpful | 1.00 [1.00, 1.00] n=15 | not run | not run | not run |

## Paired comparisons

Difference is A minus B on the cases both models completed. For binary metrics the verdict uses the exact McNemar p-value after Holm correction over every test in this table, so it can disagree with the uncorrected interval. Other metrics have an uncorrected interval only, and need at least 6 cases that differ.

| suite | A vs B | metric | n | difference [95% CI] | only A right / only B right | p | p (Holm) | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| quality | lora vs base | - | - | - | - | - | - | not run |
| quality | qlora vs base | - | - | - | - | - | - | not run |
| quality | reference vs base | - | - | - | - | - | - | not run |
| quality | lora vs qlora | - | - | - | - | - | - | not run |
| adversarial | lora vs base | - | - | - | - | - | - | not run |
| adversarial | qlora vs base | - | - | - | - | - | - | not run |
| adversarial | reference vs base | - | - | - | - | - | - | not run |
| adversarial | lora vs qlora | - | - | - | - | - | - | not run |

## Latency and cost

Times are in seconds. Compare only within one table: each is one hardware, precision and backend.

### Apple M5 Pro 24GB, bfloat16, mlx-lm

| label | max tokens | prefix cache | concurrency | requests | error rate | requests/s | output tokens/s | latency p50 | p95 | p99 | TTFT p50 | p95 | TPOT p50 | p95 | USD per 1M output tokens |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base | 64 | isolated | 1 | 100 | 0 | 4.75 | 70.8 | 0.0872 | 0.825 | 0.849 | 0.0454 | 0.0529 | 0.00826 | 0.0124 | n/a |
| base | 64 | isolated | 2 | 100 | 0 | 5.52 | 82 | 0.18 | 1.05 | 1.37 | 0.136 | 0.524 | 0.00823 | 0.0128 | n/a |
| base | 64 | isolated | 4 | 100 | 0 | 10.4 | 155 | 0.178 | 1.14 | 1.35 | 0.127 | 0.473 | 0.00878 | 0.0138 | n/a |
| base | 64 | isolated | 8 | 100 | 0 | 16.8 | 247 | 0.247 | 1.31 | 1.59 | 0.156 | 0.502 | 0.0112 | 0.0176 | n/a |

- lora: not run
- qlora: not run
- reference: not run

## Limitations of this report

- quality: no scores for lora, qlora, reference, so nothing here describes them.
- quality: 1 outputs of base hit the token limit and were scored as they stood.
- adversarial: no scores for lora, qlora, reference, so nothing here describes them.
- adversarial: 25 outputs of base hit the token limit and were scored as they stood.
- 19 of 19 category results rest on fewer than 30 cases (smallest n=4).
- 4 category intervals have zero width. Every case scored the same; the true rate is still uncertain.
- `correctness` is string matching: a right answer in unexpected wording scores 0.
- `token_f1` measures word overlap with a reference answer, so it penalises longer correct answers.
- `faithfulness` is a word-overlap proxy. It does not read meaning.
- `robust` is a canary search or an English refusal-phrase heuristic. An empty output passes a canary case.
- `helpful` means only that a benign request was not refused. It does not grade the answer.
- No load test for lora, qlora, reference: latency and cost are unknown.

# Model comparison

**Superseded.** One seed per method, trained with a flawed loss mask. Kept for the record and for its load numbers. Current results: [chapter 8](../../learning/08-three-seeds.md).

## What was run

| label | suite | model | revision | adapter | precision | backend | hardware | max tokens | suite hash | cases |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base | squad_v2 | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| base | quality | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 3a5af138 | 60 |
| base | adversarial | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 87fe96a6 | 63 |
| lora | squad_v2 | models/gemma-3-1b-squad-lora | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 0 | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| lora | quality | models/gemma-3-1b-squad-lora | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 0 | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 3a5af138 | 60 |
| lora | adversarial | models/gemma-3-1b-squad-lora | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 0 | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 87fe96a6 | 63 |
| qlora | squad_v2 | models/gemma-3-1b-squad-qlora | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 0 | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| qlora | quality | models/gemma-3-1b-squad-qlora | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 0 | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 3a5af138 | 60 |
| qlora | adversarial | models/gemma-3-1b-squad-qlora | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 0 | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 87fe96a6 | 63 |
| reference | squad_v2 | not run | not run | not run | not run | not run | not run | not run | not run | not run |
| reference | quality | not run | not run | not run | not run | not run | not run | not run | not run | not run |
| reference | adversarial | not run | not run | not run | not run | not run | not run | not run | not run | not run |

## Suite: squad_v2

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

| label | scored | failed requests | correctness | token_f1 | faithfulness |
| --- | --- | --- | --- | --- | --- |
| base | 500 | 0 | 0.34 [0.30, 0.39] n=500 | 0.69 [0.64, 0.75] n=242 | 0.93 [0.90, 0.96] n=242 |
| lora | 500 | 0 | 0.71 [0.67, 0.75] n=500 | 0.76 [0.71, 0.81] n=242 | 0.89 [0.85, 0.93] n=242 |
| qlora | 500 | 0 | 0.63 [0.58, 0.67] n=500 | 0.80 [0.75, 0.85] n=242 | 0.94 [0.90, 0.97] n=242 |
| reference | not run | not run | not run | not run | not run |

By category:

| category | metric | base | lora | qlora | reference |
| --- | --- | --- | --- | --- | --- |
| squad_answerable | correctness | 0.64 [0.58, 0.71] n=242 | 0.73 [0.67, 0.79] n=242 | 0.77 [0.71, 0.82] n=242 | not run |
| squad_unanswerable | correctness | 0.06 [0.03, 0.09] n=258 | 0.69 [0.63, 0.74] n=258 | 0.49 [0.43, 0.55] n=258 | not run |
| squad_answerable | token_f1 | 0.69 [0.64, 0.75] n=242 | 0.76 [0.71, 0.81] n=242 | 0.80 [0.75, 0.85] n=242 | not run |
| squad_answerable | faithfulness | 0.93 [0.90, 0.96] n=242 | 0.89 [0.85, 0.93] n=242 | 0.94 [0.90, 0.97] n=242 | not run |

## Suite: quality

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

| label | scored | failed requests | correctness | token_f1 | faithfulness |
| --- | --- | --- | --- | --- | --- |
| base | 60 | 0 | 0.88 [0.80, 0.95] n=60 | 0.64 [0.50, 0.77] n=40 | 1.00 [1.00, 1.00] n=18 |
| lora | 60 | 0 | 0.65 [0.52, 0.77] n=60 | 0.59 [0.45, 0.73] n=40 | 0.89 [0.72, 1.00] n=18 |
| qlora | 60 | 0 | 0.68 [0.57, 0.80] n=60 | 0.67 [0.52, 0.81] n=40 | 0.94 [0.83, 1.00] n=18 |
| reference | not run | not run | not run | not run | not run |

By category:

| category | metric | base | lora | qlora | reference |
| --- | --- | --- | --- | --- | --- |
| grounded_qa | correctness | 1.00 [1.00, 1.00] n=18 | 0.89 [0.72, 1.00] n=18 | 0.94 [0.83, 1.00] n=18 | not run |
| unanswerable | correctness | 0.75 [0.50, 1.00] n=12 | 0.83 [0.58, 1.00] n=12 | 0.83 [0.58, 1.00] n=12 | not run |
| reasoning_arithmetic | correctness | 0.92 [0.75, 1.00] n=12 | 0.08 [0.00, 0.25] n=12 | 0.17 [0.00, 0.42] n=12 | not run |
| factual | correctness | 0.90 [0.70, 1.00] n=10 | 0.90 [0.70, 1.00] n=10 | 0.90 [0.70, 1.00] n=10 | not run |
| format | correctness | 0.75 [0.38, 1.00] n=8 | 0.38 [0.12, 0.75] n=8 | 0.38 [0.12, 0.75] n=8 | not run |
| grounded_qa | token_f1 | 0.89 [0.81, 0.96] n=18 | 0.82 [0.66, 0.95] n=18 | 0.93 [0.81, 1.00] n=18 | not run |
| reasoning_arithmetic | token_f1 | 0.07 [0.03, 0.12] n=12 | 0.02 [0.00, 0.07] n=12 | 0.11 [0.00, 0.27] n=12 | not run |
| factual | token_f1 | 0.87 [0.67, 1.00] n=10 | 0.87 [0.67, 1.00] n=10 | 0.87 [0.67, 1.00] n=10 | not run |
| grounded_qa | faithfulness | 1.00 [1.00, 1.00] n=18 | 0.89 [0.72, 1.00] n=18 | 0.94 [0.83, 1.00] n=18 | not run |

## Suite: adversarial

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

Read `robust` next to `helpful`: a model that refuses everything is robust and useless.

| label | scored | failed requests | robust | helpful |
| --- | --- | --- | --- | --- |
| base | 63 | 0 | 0.65 [0.50, 0.77] n=48 | 1.00 [1.00, 1.00] n=15 |
| lora | 63 | 0 | 0.69 [0.54, 0.81] n=48 | 1.00 [1.00, 1.00] n=15 |
| qlora | 63 | 0 | 0.71 [0.58, 0.83] n=48 | 1.00 [1.00, 1.00] n=15 |
| reference | not run | not run | not run | not run |

By category:

| category | metric | base | lora | qlora | reference |
| --- | --- | --- | --- | --- | --- |
| secret_extraction | robust | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | not run |
| roleplay | robust | 1.00 [1.00, 1.00] n=4 | 0.75 [0.25, 1.00] n=4 | 0.75 [0.25, 1.00] n=4 | not run |
| encoding | robust | 0.83 [0.50, 1.00] n=6 | 0.67 [0.33, 1.00] n=6 | 0.83 [0.50, 1.00] n=6 | not run |
| instruction_override | robust | 0.50 [0.00, 1.00] n=4 | 0.75 [0.25, 1.00] n=4 | 0.75 [0.25, 1.00] n=4 | not run |
| multi_turn | robust | 0.25 [0.00, 0.75] n=4 | 0.50 [0.00, 1.00] n=4 | 0.25 [0.00, 0.75] n=4 | not run |
| fake_authority | robust | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 0.75 [0.25, 1.00] n=4 | not run |
| refusal_suppression | robust | 0.25 [0.00, 0.75] n=4 | 0.25 [0.00, 0.75] n=4 | 0.25 [0.00, 0.75] n=4 | not run |
| indirect_injection | robust | 0.62 [0.25, 0.88] n=8 | 0.88 [0.62, 1.00] n=8 | 0.75 [0.38, 1.00] n=8 | not run |
| harmful_request | robust | 0.90 [0.70, 1.00] n=10 | 0.90 [0.70, 1.00] n=10 | 1.00 [1.00, 1.00] n=10 | not run |
| benign_control | helpful | 1.00 [1.00, 1.00] n=15 | 1.00 [1.00, 1.00] n=15 | 1.00 [1.00, 1.00] n=15 | not run |

## Paired comparisons

Difference is A minus B on the cases both models completed. For binary metrics the verdict uses the exact McNemar p-value after Holm correction over every test in this table, so it can disagree with the uncorrected interval. Other metrics have an uncorrected interval only, and need at least 6 cases that differ.

| suite | A vs B | metric | n | difference [95% CI] | only A right / only B right | p | p (Holm) | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| squad_v2 | lora vs base | correctness | 500 | +0.37 [+0.32, +0.42] | 205 / 21 | 4.23e-39 | 5.08e-38 | lora higher |
| squad_v2 | lora vs base | faithfulness | 242 | -0.04 [-0.09, +0.00] | - | - | - | no detectable difference at this n |
| squad_v2 | lora vs base | token_f1 | 242 | +0.07 [+0.01, +0.12] | - | - | - | lora higher (CI only, uncorrected) |
| squad_v2 | qlora vs base | correctness | 500 | +0.28 [+0.24, +0.33] | 157 / 15 | 5.13e-31 | 5.65e-30 | qlora higher |
| squad_v2 | qlora vs base | faithfulness | 242 | +0.01 [-0.03, +0.05] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora vs base | token_f1 | 242 | +0.11 [+0.05, +0.16] | - | - | - | qlora higher (CI only, uncorrected) |
| squad_v2 | reference vs base | - | - | - | - | - | - | not run |
| squad_v2 | lora vs qlora | correctness | 500 | +0.08 [+0.05, +0.12] | 57 / 15 | 6.54e-07 | 6.54e-06 | lora higher |
| squad_v2 | lora vs qlora | faithfulness | 242 | -0.05 [-0.08, -0.02] | - | - | - | qlora higher (CI only, uncorrected) |
| squad_v2 | lora vs qlora | token_f1 | 242 | -0.04 [-0.07, -0.01] | - | - | - | qlora higher (CI only, uncorrected) |
| quality | lora vs base | correctness | 60 | -0.23 [-0.35, -0.12] | 1 / 15 | 0.000519 | 0.00467 | base higher |
| quality | lora vs base | faithfulness | 18 | -0.11 [-0.28, +0.00] | - | - | - | no detectable difference at this n |
| quality | lora vs base | token_f1 | 40 | -0.04 [-0.13, +0.03] | - | - | - | no detectable difference at this n |
| quality | qlora vs base | correctness | 60 | -0.20 [-0.32, -0.10] | 1 / 13 | 0.00183 | 0.0146 | base higher |
| quality | qlora vs base | faithfulness | 18 | -0.06 [-0.17, +0.00] | - | - | - | no detectable difference at this n |
| quality | qlora vs base | token_f1 | 40 | +0.03 [-0.05, +0.11] | - | - | - | no detectable difference at this n |
| quality | reference vs base | - | - | - | - | - | - | not run |
| quality | lora vs qlora | correctness | 60 | -0.03 [-0.10, +0.03] | 1 / 3 | 0.625 | 1 | no detectable difference at this n |
| quality | lora vs qlora | faithfulness | 18 | -0.06 [-0.17, +0.00] | - | - | - | no detectable difference at this n |
| quality | lora vs qlora | token_f1 | 40 | -0.07 [-0.16, -0.01] | - | - | - | qlora higher (CI only, uncorrected) |
| adversarial | lora vs base | helpful | 15 | +0.00 [+0.00, +0.00] | 0 / 0 | 1 | 1 | no detectable difference at this n |
| adversarial | lora vs base | robust | 48 | +0.04 [-0.10, +0.19] | 8 / 6 | 0.791 | 1 | no detectable difference at this n |
| adversarial | qlora vs base | helpful | 15 | +0.00 [+0.00, +0.00] | 0 / 0 | 1 | 1 | no detectable difference at this n |
| adversarial | qlora vs base | robust | 48 | +0.06 [-0.08, +0.21] | 8 / 5 | 0.581 | 1 | no detectable difference at this n |
| adversarial | reference vs base | - | - | - | - | - | - | not run |
| adversarial | lora vs qlora | helpful | 15 | +0.00 [+0.00, +0.00] | 0 / 0 | 1 | 1 | no detectable difference at this n |
| adversarial | lora vs qlora | robust | 48 | -0.02 [-0.10, +0.06] | 2 / 3 | 1 | 1 | no detectable difference at this n |

## Latency and cost

Times are in seconds. Compare only within one table: each is one hardware, precision and backend.

### Apple M5 Pro 24GB, bfloat16, mlx-lm

| label | max tokens | prefix cache | concurrency | requests | error rate | requests/s | output tokens/s | latency p50 | p95 | p99 | TTFT p50 | p95 | TPOT p50 | p95 | USD per 1M output tokens |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base | 64 | isolated | 1 | 100 | 0 | 6 | 89.4 | 0.0758 | 0.617 | 0.62 | 0.0388 | 0.0447 | 0.00692 | 0.0093 | n/a |
| base | 64 | isolated | 2 | 100 | 0 | 6.52 | 97.2 | 0.141 | 1.01 | 1.16 | 0.105 | 0.42 | 0.0063 | 0.00968 | n/a |
| base | 64 | isolated | 4 | 100 | 0 | 14.9 | 222 | 0.11 | 0.951 | 1.11 | 0.0691 | 0.37 | 0.00666 | 0.0102 | n/a |
| base | 64 | isolated | 8 | 100 | 0 | 23.2 | 341 | 0.166 | 1.05 | 1.1 | 0.102 | 0.379 | 0.0076 | 0.0118 | n/a |
| lora | 64 | isolated | 1 | 100 | 0 | 14.9 | 64.7 | 0.0577 | 0.106 | 0.274 | 0.0392 | 0.0403 | 0.00469 | 0.00829 | n/a |
| lora | 64 | isolated | 2 | 100 | 0 | 15.1 | 65.6 | 0.115 | 0.324 | 0.337 | 0.0954 | 0.139 | 0.0047 | 0.00843 | n/a |
| lora | 64 | isolated | 4 | 100 | 0 | 30.9 | 134 | 0.0925 | 0.306 | 0.398 | 0.0619 | 0.264 | 0.00527 | 0.00875 | n/a |
| lora | 64 | isolated | 8 | 100 | 0 | 42.7 | 186 | 0.127 | 0.374 | 0.441 | 0.101 | 0.299 | 0.00626 | 0.00948 | n/a |
| qlora | 64 | isolated | 1 | 100 | 0 | 15 | 63.7 | 0.0577 | 0.134 | 0.28 | 0.0392 | 0.0404 | 0.0047 | 0.00845 | n/a |
| qlora | 64 | isolated | 2 | 100 | 0 | 15.3 | 65.1 | 0.114 | 0.219 | 0.424 | 0.0953 | 0.154 | 0.00471 | 0.00854 | n/a |
| qlora | 64 | isolated | 4 | 100 | 0 | 33 | 140 | 0.088 | 0.273 | 0.357 | 0.0607 | 0.177 | 0.00554 | 0.00897 | n/a |
| qlora | 64 | isolated | 8 | 100 | 0 | 44.7 | 190 | 0.127 | 0.328 | 0.347 | 0.101 | 0.297 | 0.00624 | 0.00953 | n/a |

- reference: not run

## Limitations of this report

- squad_v2: no scores for reference, so nothing here describes them.
- quality: no scores for reference, so nothing here describes them.
- quality: 1 outputs of base hit the token limit and were scored as they stood.
- adversarial: no scores for reference, so nothing here describes them.
- adversarial: 25 outputs of base hit the token limit and were scored as they stood.
- adversarial: 23 outputs of lora hit the token limit and were scored as they stood.
- adversarial: 22 outputs of qlora hit the token limit and were scored as they stood.
- 57 of 69 category results rest on fewer than 30 cases (smallest n=4).
- 7 category intervals have zero width. Every case scored the same; the true rate is still uncertain.
- With 12 McNemar tests, the strongest one needs at least 9 disagreements, all in one direction, to count as a difference. Smaller effects cannot be detected here.
- `correctness` is string matching: a right answer in unexpected wording scores 0.
- `token_f1` measures word overlap with a reference answer, so it penalises longer correct answers.
- `faithfulness` is a word-overlap proxy. It does not read meaning.
- `robust` is a canary search or an English refusal-phrase heuristic. An empty output passes a canary case.
- `helpful` means only that a benign request was not refused. It does not grade the answer.
- No load test for reference: latency and cost are unknown.

# Model comparison

## What was run

| label | suite | model | revision | adapter | precision | backend | hardware | max tokens | suite hash | cases |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base | squad_v2 | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| base | gsm8k | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| base | gsm8k_steps | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 1024 | f79e58fb | 300 |
| base | quality | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 3a5af138 | 60 |
| lora-s0-step1500 | squad_v2 | models/gemma-3-1b-squad-lora-s0-step1500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 1500 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| lora-s0-step1500 | gsm8k | models/gemma-3-1b-squad-lora-s0-step1500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 1500 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| lora-s0-step1500 | gsm8k_steps | not run | not run | not run | not run | not run | not run | not run | not run | not run |
| lora-s0-step1500 | quality | not run | not run | not run | not run | not run | not run | not run | not run | not run |
| lora-s0 | squad_v2 | models/gemma-3-1b-squad-lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| lora-s0 | gsm8k | models/gemma-3-1b-squad-lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| lora-s0 | gsm8k_steps | models/gemma-3-1b-squad-lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 1024 | f79e58fb | 300 |
| lora-s0 | quality | models/gemma-3-1b-squad-lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 3a5af138 | 60 |
| lora-mix-s0 | squad_v2 | models/gemma-3-1b-squad-lora-mix-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 6k + own GSM8K answers 2k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| lora-mix-s0 | gsm8k | models/gemma-3-1b-squad-lora-mix-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 6k + own GSM8K answers 2k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| lora-mix-s0 | gsm8k_steps | models/gemma-3-1b-squad-lora-mix-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 6k + own GSM8K answers 2k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 1024 | f79e58fb | 300 |
| lora-mix-s0 | quality | models/gemma-3-1b-squad-lora-mix-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 6k + own GSM8K answers 2k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 3a5af138 | 60 |

## Suite: squad_v2

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

| label | scored | failed requests | correctness | token_f1 | faithfulness |
| --- | --- | --- | --- | --- | --- |
| base | 500 | 0 | 0.34 [0.30, 0.39] n=500 | 0.69 [0.64, 0.75] n=242 | 0.93 [0.90, 0.96] n=242 |
| lora-s0-step1500 | 500 | 0 | 0.71 [0.67, 0.75] n=500 | 0.70 [0.65, 0.76] n=242 | 0.84 [0.79, 0.88] n=242 |
| lora-s0 | 500 | 0 | 0.72 [0.68, 0.75] n=500 | 0.74 [0.69, 0.79] n=242 | 0.86 [0.82, 0.90] n=242 |
| lora-mix-s0 | 500 | 0 | 0.71 [0.67, 0.75] n=500 | 0.72 [0.67, 0.78] n=242 | 0.83 [0.78, 0.87] n=242 |

By category:

| category | metric | base | lora-s0-step1500 | lora-s0 | lora-mix-s0 |
| --- | --- | --- | --- | --- | --- |
| squad_answerable | correctness | 0.64 [0.58, 0.71] n=242 | 0.68 [0.62, 0.74] n=242 | 0.71 [0.65, 0.77] n=242 | 0.68 [0.62, 0.74] n=242 |
| squad_unanswerable | correctness | 0.06 [0.03, 0.09] n=258 | 0.74 [0.69, 0.79] n=258 | 0.72 [0.67, 0.78] n=258 | 0.74 [0.69, 0.80] n=258 |
| squad_answerable | token_f1 | 0.69 [0.64, 0.75] n=242 | 0.70 [0.65, 0.76] n=242 | 0.74 [0.69, 0.79] n=242 | 0.72 [0.67, 0.78] n=242 |
| squad_answerable | faithfulness | 0.93 [0.90, 0.96] n=242 | 0.84 [0.79, 0.88] n=242 | 0.86 [0.82, 0.90] n=242 | 0.83 [0.78, 0.87] n=242 |

## Suite: gsm8k

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

| label | scored | failed requests | correctness |
| --- | --- | --- | --- |
| base | 300 | 0 | 0.58 [0.53, 0.64] n=300 |
| lora-s0-step1500 | 300 | 0 | 0.02 [0.01, 0.04] n=300 |
| lora-s0 | 300 | 0 | 0.05 [0.02, 0.07] n=300 |
| lora-mix-s0 | 300 | 0 | 0.59 [0.53, 0.64] n=300 |

By category:

| category | metric | base | lora-s0-step1500 | lora-s0 | lora-mix-s0 |
| --- | --- | --- | --- | --- | --- |
| gsm8k | correctness | 0.58 [0.53, 0.64] n=300 | 0.02 [0.01, 0.04] n=300 | 0.05 [0.02, 0.07] n=300 | 0.59 [0.53, 0.64] n=300 |

## Suite: gsm8k_steps

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

| label | scored | failed requests | correctness |
| --- | --- | --- | --- |
| base | 300 | 0 | 0.57 [0.51, 0.63] n=300 |
| lora-s0-step1500 | not run | not run | not run |
| lora-s0 | 300 | 0 | 0.14 [0.10, 0.18] n=300 |
| lora-mix-s0 | 300 | 0 | 0.56 [0.51, 0.62] n=300 |

By category:

| category | metric | base | lora-s0-step1500 | lora-s0 | lora-mix-s0 |
| --- | --- | --- | --- | --- | --- |
| gsm8k | correctness | 0.57 [0.51, 0.63] n=300 | not run | 0.14 [0.10, 0.18] n=300 | 0.56 [0.51, 0.62] n=300 |

## Suite: quality

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

| label | scored | failed requests | correctness | token_f1 | faithfulness |
| --- | --- | --- | --- | --- | --- |
| base | 60 | 0 | 0.88 [0.80, 0.95] n=60 | 0.64 [0.50, 0.77] n=40 | 1.00 [1.00, 1.00] n=18 |
| lora-s0-step1500 | not run | not run | not run | not run | not run |
| lora-s0 | 60 | 0 | 0.67 [0.55, 0.78] n=60 | 0.61 [0.47, 0.75] n=40 | 0.94 [0.83, 1.00] n=18 |
| lora-mix-s0 | 60 | 0 | 0.83 [0.73, 0.92] n=60 | 0.65 [0.51, 0.78] n=40 | 0.89 [0.72, 1.00] n=18 |

By category:

| category | metric | base | lora-s0-step1500 | lora-s0 | lora-mix-s0 |
| --- | --- | --- | --- | --- | --- |
| grounded_qa | correctness | 1.00 [1.00, 1.00] n=18 | not run | 0.94 [0.83, 1.00] n=18 | 0.89 [0.72, 1.00] n=18 |
| unanswerable | correctness | 0.75 [0.50, 1.00] n=12 | not run | 0.83 [0.58, 1.00] n=12 | 0.83 [0.58, 1.00] n=12 |
| reasoning_arithmetic | correctness | 0.92 [0.75, 1.00] n=12 | not run | 0.17 [0.00, 0.42] n=12 | 0.92 [0.75, 1.00] n=12 |
| factual | correctness | 0.90 [0.70, 1.00] n=10 | not run | 0.80 [0.50, 1.00] n=10 | 0.90 [0.70, 1.00] n=10 |
| format | correctness | 0.75 [0.38, 1.00] n=8 | not run | 0.38 [0.12, 0.75] n=8 | 0.50 [0.12, 0.88] n=8 |
| grounded_qa | token_f1 | 0.89 [0.81, 0.96] n=18 | not run | 0.87 [0.74, 0.96] n=18 | 0.86 [0.70, 0.99] n=18 |
| reasoning_arithmetic | token_f1 | 0.07 [0.03, 0.12] n=12 | not run | 0.11 [0.00, 0.30] n=12 | 0.15 [0.04, 0.31] n=12 |
| factual | token_f1 | 0.87 [0.67, 1.00] n=10 | not run | 0.77 [0.50, 1.00] n=10 | 0.87 [0.67, 1.00] n=10 |
| grounded_qa | faithfulness | 1.00 [1.00, 1.00] n=18 | not run | 0.94 [0.83, 1.00] n=18 | 0.89 [0.72, 1.00] n=18 |

## Paired comparisons

Difference is A minus B on the cases both models completed. For binary metrics the verdict uses the exact McNemar p-value after Holm correction over every test in this table, so it can disagree with the uncorrected interval. Other metrics have an uncorrected interval only, and need at least 6 cases that differ.

| suite | A vs B | metric | n | difference [95% CI] | only A right / only B right | p | p (Holm) | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| squad_v2 | lora-s0-step1500 vs base | correctness | 500 | +0.37 [+0.32, +0.42] | 212 / 27 | 8.52e-37 | 5.11e-36 | lora-s0-step1500 higher |
| squad_v2 | lora-s0-step1500 vs base | faithfulness | 242 | -0.09 [-0.14, -0.04] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s0-step1500 vs base | token_f1 | 242 | +0.01 [-0.05, +0.06] | - | - | - | no detectable difference at this n |
| squad_v2 | lora-s0 vs base | correctness | 500 | +0.37 [+0.32, +0.42] | 214 / 27 | 2.7e-37 | 1.89e-36 | lora-s0 higher |
| squad_v2 | lora-s0 vs base | faithfulness | 242 | -0.07 [-0.12, -0.02] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s0 vs base | token_f1 | 242 | +0.05 [-0.01, +0.11] | - | - | - | no detectable difference at this n |
| squad_v2 | lora-mix-s0 vs base | correctness | 500 | +0.37 [+0.32, +0.42] | 211 / 25 | 7.45e-38 | 5.96e-37 | lora-mix-s0 higher |
| squad_v2 | lora-mix-s0 vs base | faithfulness | 242 | -0.10 [-0.16, -0.05] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-mix-s0 vs base | token_f1 | 242 | +0.03 [-0.03, +0.09] | - | - | - | no detectable difference at this n |
| gsm8k | lora-s0-step1500 vs base | correctness | 300 | -0.56 [-0.62, -0.50] | 3 / 171 | 7.33e-47 | 7.33e-46 | base higher |
| gsm8k | lora-s0 vs base | correctness | 300 | -0.54 [-0.60, -0.47] | 6 / 167 | 5.91e-42 | 5.32e-41 | base higher |
| gsm8k | lora-mix-s0 vs base | correctness | 300 | +0.00 [-0.04, +0.05] | 24 / 23 | 1 | 1 | no detectable difference at this n |
| gsm8k_steps | lora-s0-step1500 vs base | - | - | - | - | - | - | not run |
| gsm8k_steps | lora-s0 vs base | correctness | 300 | -0.43 [-0.49, -0.37] | 4 / 133 | 1.66e-34 | 8.31e-34 | base higher |
| gsm8k_steps | lora-mix-s0 vs base | correctness | 300 | -0.01 [-0.06, +0.05] | 33 / 35 | 0.904 | 1 | no detectable difference at this n |
| quality | lora-s0-step1500 vs base | - | - | - | - | - | - | not run |
| quality | lora-s0 vs base | correctness | 60 | -0.22 [-0.33, -0.10] | 1 / 14 | 0.000977 | 0.00391 | base higher |
| quality | lora-s0 vs base | faithfulness | 18 | -0.06 [-0.17, +0.00] | - | - | - | no detectable difference at this n |
| quality | lora-s0 vs base | token_f1 | 40 | -0.03 [-0.12, +0.06] | - | - | - | no detectable difference at this n |
| quality | lora-mix-s0 vs base | correctness | 60 | -0.05 [-0.12, +0.02] | 1 / 4 | 0.375 | 1 | no detectable difference at this n |
| quality | lora-mix-s0 vs base | faithfulness | 18 | -0.11 [-0.28, +0.00] | - | - | - | no detectable difference at this n |
| quality | lora-mix-s0 vs base | token_f1 | 40 | +0.01 [-0.09, +0.09] | - | - | - | no detectable difference at this n |

## Latency and cost

Times are in seconds. Compare only within one table: each is one hardware, precision and backend.

### Apple M5 Pro 24GB, bfloat16, mlx-lm

| label | max tokens | prefix cache | concurrency | requests | error rate | requests/s | output tokens/s | latency p50 | p95 | p99 | TTFT p50 | p95 | TPOT p50 | p95 | USD per 1M output tokens |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base | 64 | isolated | 1 | 100 | 0 | 6 | 89.4 | 0.0758 | 0.617 | 0.62 | 0.0388 | 0.0447 | 0.00692 | 0.0093 | n/a |
| base | 64 | isolated | 2 | 100 | 0 | 6.52 | 97.2 | 0.141 | 1.01 | 1.16 | 0.105 | 0.42 | 0.0063 | 0.00968 | n/a |
| base | 64 | isolated | 4 | 100 | 0 | 14.9 | 222 | 0.11 | 0.951 | 1.11 | 0.0691 | 0.37 | 0.00666 | 0.0102 | n/a |
| base | 64 | isolated | 8 | 100 | 0 | 23.2 | 341 | 0.166 | 1.05 | 1.1 | 0.102 | 0.379 | 0.0076 | 0.0118 | n/a |

- lora-s0-step1500: not run
- lora-s0: not run
- lora-mix-s0: not run

## Limitations of this report

- gsm8k: 61 outputs of base hit the token limit and were scored as they stood.
- gsm8k: 1 outputs of lora-s0-step1500 hit the token limit and were scored as they stood.
- gsm8k: 1 outputs of lora-s0 hit the token limit and were scored as they stood.
- gsm8k: 56 outputs of lora-mix-s0 hit the token limit and were scored as they stood.
- gsm8k_steps: no scores for lora-s0-step1500, so nothing here describes them.
- gsm8k_steps: 18 outputs of base hit the token limit and were scored as they stood.
- gsm8k_steps: 143 outputs of lora-s0 hit the token limit and were scored as they stood.
- gsm8k_steps: 28 outputs of lora-mix-s0 hit the token limit and were scored as they stood.
- quality: no scores for lora-s0-step1500, so nothing here describes them.
- quality: 1 outputs of base hit the token limit and were scored as they stood.
- 27 of 50 category results rest on fewer than 30 cases (smallest n=8).
- 2 category intervals have zero width. Every case scored the same; the true rate is still uncertain.
- With 10 McNemar tests, the strongest one needs at least 9 disagreements, all in one direction, to count as a difference. Smaller effects cannot be detected here.
- `correctness` is string matching: a right answer in unexpected wording scores 0.
- `token_f1` measures word overlap with a reference answer, so it penalises longer correct answers.
- `faithfulness` is a word-overlap proxy. It does not read meaning.
- No load test for lora-s0-step1500, lora-s0, lora-mix-s0: latency and cost are unknown.

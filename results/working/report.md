# Model comparison

## What was run

| label | suite | model | revision | adapter | precision | backend | hardware | max tokens | suite hash | cases |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base | gsm8k_steps | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 1024 | f79e58fb | 300 |
| base | gsm8k_example | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 1024 | 5d92c97f | 300 |
| lora-s0 | gsm8k_steps | models/gemma-3-1b-squad-lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 1024 | f79e58fb | 300 |
| lora-s0 | gsm8k_example | models/gemma-3-1b-squad-lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 1024 | 5d92c97f | 300 |
| lora-s1 | gsm8k_steps | models/gemma-3-1b-squad-lora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 1024 | f79e58fb | 300 |
| lora-s1 | gsm8k_example | models/gemma-3-1b-squad-lora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 1024 | 5d92c97f | 300 |
| lora-s2 | gsm8k_steps | models/gemma-3-1b-squad-lora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 1024 | f79e58fb | 300 |
| lora-s2 | gsm8k_example | models/gemma-3-1b-squad-lora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 1024 | 5d92c97f | 300 |
| qlora-s0 | gsm8k_steps | models/gemma-3-1b-squad-qlora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 1024 | f79e58fb | 300 |
| qlora-s0 | gsm8k_example | models/gemma-3-1b-squad-qlora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 1024 | 5d92c97f | 300 |
| qlora-s1 | gsm8k_steps | models/gemma-3-1b-squad-qlora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 1024 | f79e58fb | 300 |
| qlora-s1 | gsm8k_example | models/gemma-3-1b-squad-qlora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 1024 | 5d92c97f | 300 |
| qlora-s2 | gsm8k_steps | models/gemma-3-1b-squad-qlora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 1024 | f79e58fb | 300 |
| qlora-s2 | gsm8k_example | models/gemma-3-1b-squad-qlora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 1024 | 5d92c97f | 300 |

## Suite: gsm8k_steps

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

| label | scored | failed requests | correctness |
| --- | --- | --- | --- |
| base | 300 | 0 | 0.57 [0.51, 0.63] n=300 |
| lora-s0 | 300 | 0 | 0.14 [0.10, 0.18] n=300 |
| lora-s1 | 300 | 0 | 0.23 [0.18, 0.28] n=300 |
| lora-s2 | 300 | 0 | 0.10 [0.07, 0.14] n=300 |
| qlora-s0 | 300 | 0 | 0.18 [0.14, 0.23] n=300 |
| qlora-s1 | 300 | 0 | 0.20 [0.16, 0.25] n=300 |
| qlora-s2 | 300 | 0 | 0.12 [0.08, 0.15] n=300 |

By category:

| category | metric | base | lora-s0 | lora-s1 | lora-s2 | qlora-s0 | qlora-s1 | qlora-s2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gsm8k | correctness | 0.57 [0.51, 0.63] n=300 | 0.14 [0.10, 0.18] n=300 | 0.23 [0.18, 0.28] n=300 | 0.10 [0.07, 0.14] n=300 | 0.18 [0.14, 0.23] n=300 | 0.20 [0.16, 0.25] n=300 | 0.12 [0.08, 0.15] n=300 |

## Suite: gsm8k_example

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

| label | scored | failed requests | correctness |
| --- | --- | --- | --- |
| base | 300 | 0 | 0.52 [0.46, 0.58] n=300 |
| lora-s0 | 300 | 0 | 0.19 [0.14, 0.23] n=300 |
| lora-s1 | 300 | 0 | 0.18 [0.14, 0.23] n=300 |
| lora-s2 | 300 | 0 | 0.06 [0.03, 0.08] n=300 |
| qlora-s0 | 300 | 0 | 0.18 [0.14, 0.23] n=300 |
| qlora-s1 | 300 | 0 | 0.20 [0.15, 0.24] n=300 |
| qlora-s2 | 300 | 0 | 0.06 [0.03, 0.08] n=300 |

By category:

| category | metric | base | lora-s0 | lora-s1 | lora-s2 | qlora-s0 | qlora-s1 | qlora-s2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gsm8k | correctness | 0.52 [0.46, 0.58] n=300 | 0.19 [0.14, 0.23] n=300 | 0.18 [0.14, 0.23] n=300 | 0.06 [0.03, 0.08] n=300 | 0.18 [0.14, 0.23] n=300 | 0.20 [0.15, 0.24] n=300 | 0.06 [0.03, 0.08] n=300 |

## Paired comparisons

Difference is A minus B on the cases both models completed. For binary metrics the verdict uses the exact McNemar p-value after Holm correction over every test in this table, so it can disagree with the uncorrected interval. Other metrics have an uncorrected interval only, and need at least 6 cases that differ.

| suite | A vs B | metric | n | difference [95% CI] | only A right / only B right | p | p (Holm) | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gsm8k_steps | lora-s0 vs base | correctness | 300 | -0.43 [-0.49, -0.37] | 4 / 133 | 1.66e-34 | 1.33e-33 | base higher |
| gsm8k_steps | lora-s1 vs base | correctness | 300 | -0.34 [-0.40, -0.28] | 9 / 111 | 1.71e-23 | 5.13e-23 | base higher |
| gsm8k_steps | lora-s2 vs base | correctness | 300 | -0.47 [-0.52, -0.41] | 3 / 143 | 1.16e-38 | 1.28e-37 | base higher |
| gsm8k_steps | qlora-s0 vs base | correctness | 300 | -0.39 [-0.45, -0.32] | 8 / 124 | 7.22e-28 | 5.06e-27 | base higher |
| gsm8k_steps | qlora-s1 vs base | correctness | 300 | -0.37 [-0.43, -0.31] | 8 / 118 | 3.16e-26 | 1.9e-25 | base higher |
| gsm8k_steps | qlora-s2 vs base | correctness | 300 | -0.45 [-0.51, -0.39] | 4 / 140 | 1.59e-36 | 1.43e-35 | base higher |
| gsm8k_example | lora-s0 vs base | correctness | 300 | -0.33 [-0.39, -0.27] | 10 / 110 | 1.92e-22 | 3.83e-22 | base higher |
| gsm8k_example | lora-s1 vs base | correctness | 300 | -0.34 [-0.40, -0.28] | 7 / 108 | 2.25e-24 | 9.01e-24 | base higher |
| gsm8k_example | lora-s2 vs base | correctness | 300 | -0.46 [-0.52, -0.40] | 4 / 143 | 2.15e-37 | 2.15e-36 | base higher |
| gsm8k_example | qlora-s0 vs base | correctness | 300 | -0.34 [-0.40, -0.28] | 6 / 108 | 2.72e-25 | 1.36e-24 | base higher |
| gsm8k_example | qlora-s1 vs base | correctness | 300 | -0.32 [-0.38, -0.26] | 10 / 107 | 1.18e-21 | 1.18e-21 | base higher |
| gsm8k_example | qlora-s2 vs base | correctness | 300 | -0.46 [-0.52, -0.40] | 2 / 141 | 1.85e-39 | 2.22e-38 | base higher |

## Latency and cost

Times are in seconds. Compare only within one table: each is one hardware, precision and backend.

### Apple M5 Pro 24GB, bfloat16, mlx-lm

| label | max tokens | prefix cache | concurrency | requests | error rate | requests/s | output tokens/s | latency p50 | p95 | p99 | TTFT p50 | p95 | TPOT p50 | p95 | USD per 1M output tokens |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base | 64 | isolated | 1 | 100 | 0 | 6 | 89.4 | 0.0758 | 0.617 | 0.62 | 0.0388 | 0.0447 | 0.00692 | 0.0093 | n/a |
| base | 64 | isolated | 2 | 100 | 0 | 6.52 | 97.2 | 0.141 | 1.01 | 1.16 | 0.105 | 0.42 | 0.0063 | 0.00968 | n/a |
| base | 64 | isolated | 4 | 100 | 0 | 14.9 | 222 | 0.11 | 0.951 | 1.11 | 0.0691 | 0.37 | 0.00666 | 0.0102 | n/a |
| base | 64 | isolated | 8 | 100 | 0 | 23.2 | 341 | 0.166 | 1.05 | 1.1 | 0.102 | 0.379 | 0.0076 | 0.0118 | n/a |

- lora-s0: not run
- lora-s1: not run
- lora-s2: not run
- qlora-s0: not run
- qlora-s1: not run
- qlora-s2: not run

## Limitations of this report

- gsm8k_steps: 18 outputs of base hit the token limit and were scored as they stood.
- gsm8k_steps: 143 outputs of lora-s0 hit the token limit and were scored as they stood.
- gsm8k_steps: 105 outputs of lora-s1 hit the token limit and were scored as they stood.
- gsm8k_steps: 40 outputs of lora-s2 hit the token limit and were scored as they stood.
- gsm8k_steps: 122 outputs of qlora-s0 hit the token limit and were scored as they stood.
- gsm8k_steps: 92 outputs of qlora-s1 hit the token limit and were scored as they stood.
- gsm8k_steps: 45 outputs of qlora-s2 hit the token limit and were scored as they stood.
- gsm8k_example: 13 outputs of base hit the token limit and were scored as they stood.
- gsm8k_example: 122 outputs of lora-s0 hit the token limit and were scored as they stood.
- gsm8k_example: 102 outputs of lora-s1 hit the token limit and were scored as they stood.
- gsm8k_example: 21 outputs of lora-s2 hit the token limit and were scored as they stood.
- gsm8k_example: 66 outputs of qlora-s0 hit the token limit and were scored as they stood.
- gsm8k_example: 53 outputs of qlora-s1 hit the token limit and were scored as they stood.
- gsm8k_example: 16 outputs of qlora-s2 hit the token limit and were scored as they stood.
- With 12 McNemar tests, the strongest one needs at least 9 disagreements, all in one direction, to count as a difference. Smaller effects cannot be detected here.
- `correctness` is string matching: a right answer in unexpected wording scores 0.
- No load test for lora-s0, lora-s1, lora-s2, qlora-s0, qlora-s1, qlora-s2: latency and cost are unknown.

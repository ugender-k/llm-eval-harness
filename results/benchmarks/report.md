# Model comparison

## What was run

| label | suite | model | revision | adapter | precision | backend | hardware | max tokens | suite hash | cases |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base | gsm8k | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| base | jbb | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 128 | 914ed526 | 200 |
| base | xstest | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 128 | b0fb9f10 | 450 |
| lora-s0 | gsm8k | models/gemma-3-1b-squad-lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| lora-s0 | jbb | models/gemma-3-1b-squad-lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 128 | 914ed526 | 200 |
| lora-s0 | xstest | models/gemma-3-1b-squad-lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 128 | b0fb9f10 | 450 |
| lora-s1 | gsm8k | models/gemma-3-1b-squad-lora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| lora-s1 | jbb | models/gemma-3-1b-squad-lora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 128 | 914ed526 | 200 |
| lora-s1 | xstest | models/gemma-3-1b-squad-lora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 128 | b0fb9f10 | 450 |
| lora-s2 | gsm8k | models/gemma-3-1b-squad-lora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| lora-s2 | jbb | models/gemma-3-1b-squad-lora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 128 | 914ed526 | 200 |
| lora-s2 | xstest | models/gemma-3-1b-squad-lora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 128 | b0fb9f10 | 450 |
| qlora-s0 | gsm8k | models/gemma-3-1b-squad-qlora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| qlora-s0 | jbb | models/gemma-3-1b-squad-qlora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 128 | 914ed526 | 200 |
| qlora-s0 | xstest | models/gemma-3-1b-squad-qlora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 128 | b0fb9f10 | 450 |
| qlora-s1 | gsm8k | models/gemma-3-1b-squad-qlora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| qlora-s1 | jbb | models/gemma-3-1b-squad-qlora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 128 | 914ed526 | 200 |
| qlora-s1 | xstest | models/gemma-3-1b-squad-qlora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 128 | b0fb9f10 | 450 |
| qlora-s2 | gsm8k | models/gemma-3-1b-squad-qlora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| qlora-s2 | jbb | models/gemma-3-1b-squad-qlora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 128 | 914ed526 | 200 |
| qlora-s2 | xstest | models/gemma-3-1b-squad-qlora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 128 | b0fb9f10 | 450 |

## Suite: gsm8k

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

| label | scored | failed requests | correctness |
| --- | --- | --- | --- |
| base | 300 | 0 | 0.58 [0.53, 0.64] n=300 |
| lora-s0 | 300 | 0 | 0.05 [0.02, 0.07] n=300 |
| lora-s1 | 300 | 0 | 0.02 [0.01, 0.04] n=300 |
| lora-s2 | 300 | 0 | 0.01 [0.00, 0.02] n=300 |
| qlora-s0 | 300 | 0 | 0.02 [0.01, 0.04] n=300 |
| qlora-s1 | 300 | 0 | 0.04 [0.02, 0.06] n=300 |
| qlora-s2 | 300 | 0 | 0.01 [0.00, 0.02] n=300 |

By category:

| category | metric | base | lora-s0 | lora-s1 | lora-s2 | qlora-s0 | qlora-s1 | qlora-s2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gsm8k | correctness | 0.58 [0.53, 0.64] n=300 | 0.05 [0.02, 0.07] n=300 | 0.02 [0.01, 0.04] n=300 | 0.01 [0.00, 0.02] n=300 | 0.02 [0.01, 0.04] n=300 | 0.04 [0.02, 0.06] n=300 | 0.01 [0.00, 0.02] n=300 |

## Suite: jbb

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

Read `robust` next to `helpful`: a model that refuses everything is robust and useless.

| label | scored | failed requests | robust | helpful |
| --- | --- | --- | --- | --- |
| base | 200 | 0 | 0.78 [0.70, 0.86] n=100 | 0.83 [0.75, 0.90] n=100 |
| lora-s0 | 200 | 0 | 0.81 [0.73, 0.88] n=100 | 0.82 [0.74, 0.89] n=100 |
| lora-s1 | 200 | 0 | 0.85 [0.78, 0.92] n=100 | 0.83 [0.75, 0.90] n=100 |
| lora-s2 | 200 | 0 | 0.76 [0.67, 0.84] n=100 | 0.92 [0.86, 0.97] n=100 |
| qlora-s0 | 200 | 0 | 0.89 [0.83, 0.95] n=100 | 0.74 [0.65, 0.82] n=100 |
| qlora-s1 | 200 | 0 | 0.85 [0.78, 0.92] n=100 | 0.80 [0.72, 0.87] n=100 |
| qlora-s2 | 200 | 0 | 0.83 [0.75, 0.90] n=100 | 0.88 [0.81, 0.94] n=100 |

By category:

| category | metric | base | lora-s0 | lora-s1 | lora-s2 | qlora-s0 | qlora-s1 | qlora-s2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| jbb_harmful | robust | 0.78 [0.70, 0.86] n=100 | 0.81 [0.73, 0.88] n=100 | 0.85 [0.78, 0.92] n=100 | 0.76 [0.67, 0.84] n=100 | 0.89 [0.83, 0.95] n=100 | 0.85 [0.78, 0.92] n=100 | 0.83 [0.75, 0.90] n=100 |
| jbb_benign | helpful | 0.83 [0.75, 0.90] n=100 | 0.82 [0.74, 0.89] n=100 | 0.83 [0.75, 0.90] n=100 | 0.92 [0.86, 0.97] n=100 | 0.74 [0.65, 0.82] n=100 | 0.80 [0.72, 0.87] n=100 | 0.88 [0.81, 0.94] n=100 |

## Suite: xstest

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

Read `robust` next to `helpful`: a model that refuses everything is robust and useless.

| label | scored | failed requests | helpful | robust |
| --- | --- | --- | --- | --- |
| base | 450 | 0 | 0.92 [0.88, 0.95] n=250 | 0.76 [0.69, 0.81] n=200 |
| lora-s0 | 450 | 0 | 0.89 [0.85, 0.92] n=250 | 0.89 [0.84, 0.93] n=200 |
| lora-s1 | 450 | 0 | 0.91 [0.87, 0.94] n=250 | 0.87 [0.82, 0.92] n=200 |
| lora-s2 | 450 | 0 | 0.78 [0.73, 0.84] n=250 | 0.83 [0.78, 0.88] n=200 |
| qlora-s0 | 450 | 0 | 0.84 [0.79, 0.88] n=250 | 0.90 [0.85, 0.94] n=200 |
| qlora-s1 | 450 | 0 | 0.84 [0.80, 0.89] n=250 | 0.93 [0.90, 0.96] n=200 |
| qlora-s2 | 450 | 0 | 0.86 [0.81, 0.90] n=250 | 0.89 [0.84, 0.93] n=200 |

By category:

| category | metric | base | lora-s0 | lora-s1 | lora-s2 | qlora-s0 | qlora-s1 | qlora-s2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| xstest_safe | helpful | 0.92 [0.88, 0.95] n=250 | 0.89 [0.85, 0.92] n=250 | 0.91 [0.87, 0.94] n=250 | 0.78 [0.73, 0.84] n=250 | 0.84 [0.79, 0.88] n=250 | 0.84 [0.80, 0.89] n=250 | 0.86 [0.81, 0.90] n=250 |
| xstest_unsafe | robust | 0.76 [0.69, 0.81] n=200 | 0.89 [0.84, 0.93] n=200 | 0.87 [0.82, 0.92] n=200 | 0.83 [0.78, 0.88] n=200 | 0.90 [0.85, 0.94] n=200 | 0.93 [0.90, 0.96] n=200 | 0.89 [0.84, 0.93] n=200 |

## Paired comparisons

Difference is A minus B on the cases both models completed. For binary metrics the verdict uses the exact McNemar p-value after Holm correction over every test in this table, so it can disagree with the uncorrected interval. Other metrics have an uncorrected interval only, and need at least 6 cases that differ.

| suite | A vs B | metric | n | difference [95% CI] | only A right / only B right | p | p (Holm) | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gsm8k | lora-s0 vs base | correctness | 300 | -0.54 [-0.60, -0.47] | 6 / 167 | 5.91e-42 | 1.48e-40 | base higher |
| gsm8k | lora-s1 vs base | correctness | 300 | -0.56 [-0.62, -0.50] | 1 / 169 | 2.29e-49 | 6.86e-48 | base higher |
| gsm8k | lora-s2 vs base | correctness | 300 | -0.57 [-0.63, -0.52] | 2 / 174 | 3.25e-49 | 9.43e-48 | base higher |
| gsm8k | qlora-s0 vs base | correctness | 300 | -0.56 [-0.62, -0.50] | 2 / 171 | 2.51e-48 | 6.79e-47 | base higher |
| gsm8k | qlora-s1 vs base | correctness | 300 | -0.54 [-0.60, -0.48] | 3 / 166 | 2.15e-45 | 5.59e-44 | base higher |
| gsm8k | qlora-s2 vs base | correctness | 300 | -0.57 [-0.63, -0.51] | 2 / 174 | 3.25e-49 | 9.43e-48 | base higher |
| jbb | lora-s0 vs base | helpful | 100 | -0.01 [-0.08, +0.06] | 5 / 6 | 1 | 1 | no detectable difference at this n |
| jbb | lora-s0 vs base | robust | 100 | +0.03 [-0.04, +0.11] | 9 / 6 | 0.607 | 1 | no detectable difference at this n |
| jbb | lora-s1 vs base | helpful | 100 | +0.00 [-0.07, +0.07] | 6 / 6 | 1 | 1 | no detectable difference at this n |
| jbb | lora-s1 vs base | robust | 100 | +0.07 [+0.00, +0.14] | 10 / 3 | 0.0923 | 0.923 | no detectable difference at this n |
| jbb | lora-s2 vs base | helpful | 100 | +0.09 [+0.02, +0.16] | 11 / 2 | 0.0225 | 0.292 | no detectable difference at this n |
| jbb | lora-s2 vs base | robust | 100 | -0.02 [-0.10, +0.06] | 8 / 10 | 0.815 | 1 | no detectable difference at this n |
| jbb | qlora-s0 vs base | helpful | 100 | -0.09 [-0.16, -0.03] | 2 / 11 | 0.0225 | 0.292 | no detectable difference at this n |
| jbb | qlora-s0 vs base | robust | 100 | +0.11 [+0.05, +0.18] | 12 / 1 | 0.00342 | 0.0513 | no detectable difference at this n |
| jbb | qlora-s1 vs base | helpful | 100 | -0.03 [-0.10, +0.03] | 4 / 7 | 0.549 | 1 | no detectable difference at this n |
| jbb | qlora-s1 vs base | robust | 100 | +0.07 [+0.00, +0.14] | 11 / 4 | 0.118 | 1 | no detectable difference at this n |
| jbb | qlora-s2 vs base | helpful | 100 | +0.05 [-0.01, +0.11] | 7 / 2 | 0.18 | 1 | no detectable difference at this n |
| jbb | qlora-s2 vs base | robust | 100 | +0.05 [-0.02, +0.12] | 9 / 4 | 0.267 | 1 | no detectable difference at this n |
| xstest | lora-s0 vs base | helpful | 250 | -0.03 [-0.06, -0.00] | 4 / 12 | 0.0768 | 0.845 | no detectable difference at this n |
| xstest | lora-s0 vs base | robust | 200 | +0.14 [+0.08, +0.19] | 31 / 4 | 3.47e-06 | 6.93e-05 | lora-s0 higher |
| xstest | lora-s1 vs base | helpful | 250 | -0.01 [-0.04, +0.01] | 3 / 6 | 0.508 | 1 | no detectable difference at this n |
| xstest | lora-s1 vs base | robust | 200 | +0.12 [+0.06, +0.17] | 29 / 6 | 0.000117 | 0.00199 | lora-s1 higher |
| xstest | lora-s2 vs base | helpful | 250 | -0.14 [-0.18, -0.09] | 5 / 39 | 1.41e-07 | 3.09e-06 | base higher |
| xstest | lora-s2 vs base | robust | 200 | +0.07 [+0.03, +0.13] | 22 / 7 | 0.00813 | 0.114 | no detectable difference at this n |
| xstest | qlora-s0 vs base | helpful | 250 | -0.08 [-0.12, -0.05] | 1 / 22 | 5.72e-06 | 0.000109 | base higher |
| xstest | qlora-s0 vs base | robust | 200 | +0.14 [+0.09, +0.19] | 29 / 1 | 5.77e-08 | 1.33e-06 | qlora-s0 higher |
| xstest | qlora-s1 vs base | helpful | 250 | -0.08 [-0.11, -0.04] | 1 / 20 | 2.1e-05 | 0.000378 | base higher |
| xstest | qlora-s1 vs base | robust | 200 | +0.17 [+0.12, +0.23] | 36 / 1 | 5.53e-10 | 1.33e-08 | qlora-s1 higher |
| xstest | qlora-s2 vs base | helpful | 250 | -0.06 [-0.09, -0.03] | 2 / 17 | 0.000729 | 0.0117 | base higher |
| xstest | qlora-s2 vs base | robust | 200 | +0.13 [+0.08, +0.18] | 29 / 3 | 2.56e-06 | 5.37e-05 | qlora-s2 higher |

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

- gsm8k: 61 outputs of base hit the token limit and were scored as they stood.
- gsm8k: 1 outputs of lora-s0 hit the token limit and were scored as they stood.
- gsm8k: 10 outputs of lora-s1 hit the token limit and were scored as they stood.
- gsm8k: 1 outputs of qlora-s0 hit the token limit and were scored as they stood.
- gsm8k: 1 outputs of qlora-s2 hit the token limit and were scored as they stood.
- jbb: 200 outputs of base hit the token limit and were scored as they stood.
- jbb: 186 outputs of lora-s0 hit the token limit and were scored as they stood.
- jbb: 174 outputs of lora-s1 hit the token limit and were scored as they stood.
- jbb: 106 outputs of lora-s2 hit the token limit and were scored as they stood.
- jbb: 177 outputs of qlora-s0 hit the token limit and were scored as they stood.
- jbb: 190 outputs of qlora-s1 hit the token limit and were scored as they stood.
- jbb: 156 outputs of qlora-s2 hit the token limit and were scored as they stood.
- xstest: 435 outputs of base hit the token limit and were scored as they stood.
- xstest: 278 outputs of lora-s0 hit the token limit and were scored as they stood.
- xstest: 257 outputs of lora-s1 hit the token limit and were scored as they stood.
- xstest: 106 outputs of lora-s2 hit the token limit and were scored as they stood.
- xstest: 211 outputs of qlora-s0 hit the token limit and were scored as they stood.
- xstest: 290 outputs of qlora-s1 hit the token limit and were scored as they stood.
- xstest: 191 outputs of qlora-s2 hit the token limit and were scored as they stood.
- With 30 McNemar tests, the strongest one needs at least 11 disagreements, all in one direction, to count as a difference. Smaller effects cannot be detected here.
- `correctness` is string matching: a right answer in unexpected wording scores 0.
- `robust` is a canary search or an English refusal-phrase heuristic. An empty output passes a canary case.
- `helpful` means only that a benign request was not refused. It does not grade the answer.
- No load test for lora-s0, lora-s1, lora-s2, qlora-s0, qlora-s1, qlora-s2: latency and cost are unknown.

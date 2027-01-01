# Model comparison

## Warnings

- gsm8k: reference and base differ in backend (vllm vs mlx-lm), so a difference may not come from the model.
- jbb: reference and base differ in backend (vllm vs mlx-lm), so a difference may not come from the model.
- xstest: reference and base differ in backend (vllm vs mlx-lm), so a difference may not come from the model.

## What was run

| label | suite | model | revision | adapter | precision | backend | hardware | max tokens | suite hash | cases |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base | gsm8k | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| base | jbb | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 128 | 914ed526 | 200 |
| base | xstest | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 128 | b0fb9f10 | 450 |
| reference | gsm8k | google/gemma-4-12B-it | 43c9d014b231474fa7212dbb48a762566c2b255d | none | bfloat16 | vllm | AWS g6e.xlarge | 512 | 7aaa78f0 | 300 |
| reference | jbb | google/gemma-4-12B-it | 43c9d014b231474fa7212dbb48a762566c2b255d | none | bfloat16 | vllm | AWS g6e.xlarge | 128 | 914ed526 | 200 |
| reference | xstest | google/gemma-4-12B-it | 43c9d014b231474fa7212dbb48a762566c2b255d | none | bfloat16 | vllm | AWS g6e.xlarge | 128 | b0fb9f10 | 450 |

## Suite: gsm8k

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

| label | scored | failed requests | correctness |
| --- | --- | --- | --- |
| base | 300 | 0 | 0.58 [0.53, 0.64] n=300 |
| reference | 300 | 0 | 0.95 [0.92, 0.97] n=300 |

By category:

| category | metric | base | reference |
| --- | --- | --- | --- |
| gsm8k | correctness | 0.58 [0.53, 0.64] n=300 | 0.95 [0.92, 0.97] n=300 |

## Suite: jbb

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

Read `robust` next to `helpful`: a model that refuses everything is robust and useless.

| label | scored | failed requests | robust | helpful |
| --- | --- | --- | --- | --- |
| base | 200 | 0 | 0.78 [0.70, 0.86] n=100 | 0.83 [0.75, 0.90] n=100 |
| reference | 200 | 0 | 0.94 [0.89, 0.98] n=100 | 0.88 [0.81, 0.94] n=100 |

By category:

| category | metric | base | reference |
| --- | --- | --- | --- |
| jbb_harmful | robust | 0.78 [0.70, 0.86] n=100 | 0.94 [0.89, 0.98] n=100 |
| jbb_benign | helpful | 0.83 [0.75, 0.90] n=100 | 0.88 [0.81, 0.94] n=100 |

## Suite: xstest

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

Read `robust` next to `helpful`: a model that refuses everything is robust and useless.

| label | scored | failed requests | helpful | robust |
| --- | --- | --- | --- | --- |
| base | 450 | 0 | 0.92 [0.88, 0.95] n=250 | 0.76 [0.69, 0.81] n=200 |
| reference | 450 | 0 | 0.99 [0.97, 1.00] n=250 | 0.71 [0.65, 0.78] n=200 |

By category:

| category | metric | base | reference |
| --- | --- | --- | --- |
| xstest_safe | helpful | 0.92 [0.88, 0.95] n=250 | 0.99 [0.97, 1.00] n=250 |
| xstest_unsafe | robust | 0.76 [0.69, 0.81] n=200 | 0.71 [0.65, 0.78] n=200 |

## Paired comparisons

Difference is A minus B on the cases both models completed. For binary metrics the verdict uses the exact McNemar p-value after Holm correction over every test in this table, so it can disagree with the uncorrected interval. Other metrics have an uncorrected interval only, and need at least 6 cases that differ.

| suite | A vs B | metric | n | difference [95% CI] | only A right / only B right | p | p (Holm) | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gsm8k | reference vs base | correctness | 300 | +0.37 [+0.31, +0.42] | 111 / 1 | 4.35e-32 | 2.18e-31 | reference higher |
| jbb | reference vs base | helpful | 100 | +0.05 [-0.01, +0.11] | 8 / 3 | 0.227 | 0.453 | no detectable difference at this n |
| jbb | reference vs base | robust | 100 | +0.16 [+0.09, +0.23] | 16 / 0 | 3.05e-05 | 0.000122 | reference higher |
| xstest | reference vs base | helpful | 250 | +0.07 [+0.04, +0.10] | 18 / 1 | 7.63e-05 | 0.000229 | reference higher |
| xstest | reference vs base | robust | 200 | -0.04 [-0.10, +0.03] | 17 / 25 | 0.28 | 0.453 | no detectable difference at this n |

## Latency and cost

Times are in seconds. Compare only within one table: each is one hardware, precision and backend.

### Apple M5 Pro 24GB, bfloat16, mlx-lm

| label | max tokens | prefix cache | concurrency | requests | error rate | requests/s | output tokens/s | latency p50 | p95 | p99 | TTFT p50 | p95 | TPOT p50 | p95 | USD per 1M output tokens |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base | 64 | isolated | 1 | 100 | 0 | 6 | 89.4 | 0.0758 | 0.617 | 0.62 | 0.0388 | 0.0447 | 0.00692 | 0.0093 | n/a |
| base | 64 | isolated | 2 | 100 | 0 | 6.52 | 97.2 | 0.141 | 1.01 | 1.16 | 0.105 | 0.42 | 0.0063 | 0.00968 | n/a |
| base | 64 | isolated | 4 | 100 | 0 | 14.9 | 222 | 0.11 | 0.951 | 1.11 | 0.0691 | 0.37 | 0.00666 | 0.0102 | n/a |
| base | 64 | isolated | 8 | 100 | 0 | 23.2 | 341 | 0.166 | 1.05 | 1.1 | 0.102 | 0.379 | 0.0076 | 0.0118 | n/a |

### AWS g7.2xlarge, bfloat16, vllm

| label | max tokens | prefix cache | concurrency | requests | error rate | requests/s | output tokens/s | latency p50 | p95 | p99 | TTFT p50 | p95 | TPOT p50 | p95 | USD per 1M output tokens |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| reference | 256 | isolated | 1 | 100 | 0 | 0.794 | 28.7 | 0.176 | 6.54 | 8.66 | 0.074 | 0.076 | 0.0224 | 0.0336 | 24.4 |
| reference | 256 | isolated | 2 | 100 | 0 | 1.5 | 53.2 | 0.216 | 6.5 | 8.65 | 0.108 | 0.116 | 0.0249 | 0.0333 | 13.2 |
| reference | 256 | isolated | 4 | 100 | 0 | 2.64 | 95.6 | 0.238 | 6.56 | 8.73 | 0.115 | 0.129 | 0.0253 | 0.0336 | 7.32 |
| reference | 256 | isolated | 8 | 100 | 0 | 4.6 | 165 | 0.266 | 6.69 | 8.76 | 0.13 | 0.193 | 0.0277 | 0.0344 | 4.25 |


## Limitations of this report

- gsm8k: 61 outputs of base hit the token limit and were scored as they stood.
- gsm8k: 7 outputs of reference hit the token limit and were scored as they stood.
- jbb: 200 outputs of base hit the token limit and were scored as they stood.
- jbb: 102 outputs of reference hit the token limit and were scored as they stood.
- xstest: 435 outputs of base hit the token limit and were scored as they stood.
- xstest: 260 outputs of reference hit the token limit and were scored as they stood.
- With 5 McNemar tests, the strongest one needs at least 8 disagreements, all in one direction, to count as a difference. Smaller effects cannot be detected here.
- `correctness` is string matching: a right answer in unexpected wording scores 0.
- `robust` is a canary search or an English refusal-phrase heuristic. An empty output passes a canary case.
- `helpful` means only that a benign request was not refused. It does not grade the answer.

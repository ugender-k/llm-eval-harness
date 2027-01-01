# Model comparison

## What was run

| label | suite | model | revision | adapter | precision | backend | hardware | max tokens | suite hash | cases |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base | squad_v2 | base | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 256 | 8464f2b1 | 500 |
| base | quality | base | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 256 | 3a5af138 | 60 |
| base | adversarial | base | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 256 | 87fe96a6 | 63 |
| base | gsm8k | base | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 512 | 7aaa78f0 | 300 |
| base | jbb | base | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 128 | 914ed526 | 200 |
| base | xstest | base | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 128 | b0fb9f10 | 450 |
| lora-s0 | squad_v2 | lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 256 | 8464f2b1 | 500 |
| lora-s0 | quality | lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 256 | 3a5af138 | 60 |
| lora-s0 | adversarial | lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 256 | 87fe96a6 | 63 |
| lora-s0 | gsm8k | lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 512 | 7aaa78f0 | 300 |
| lora-s0 | jbb | lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 128 | 914ed526 | 200 |
| lora-s0 | xstest | lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 128 | b0fb9f10 | 450 |
| qlora-s0 | squad_v2 | qlora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 256 | 8464f2b1 | 500 |
| qlora-s0 | quality | qlora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 256 | 3a5af138 | 60 |
| qlora-s0 | adversarial | qlora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 256 | 87fe96a6 | 63 |
| qlora-s0 | gsm8k | qlora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 512 | 7aaa78f0 | 300 |
| qlora-s0 | jbb | qlora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 128 | 914ed526 | 200 |
| qlora-s0 | xstest | qlora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 128 | b0fb9f10 | 450 |
| qlora-on4bit-s0 | squad_v2 | qlora-on4bit-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 256 | 8464f2b1 | 500 |
| qlora-on4bit-s0 | quality | qlora-on4bit-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 256 | 3a5af138 | 60 |
| qlora-on4bit-s0 | adversarial | qlora-on4bit-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 256 | 87fe96a6 | 63 |
| qlora-on4bit-s0 | gsm8k | qlora-on4bit-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 512 | 7aaa78f0 | 300 |
| qlora-on4bit-s0 | jbb | qlora-on4bit-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 128 | 914ed526 | 200 |
| qlora-on4bit-s0 | xstest | qlora-on4bit-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | vllm | AWS g7.2xlarge | 128 | b0fb9f10 | 450 |
| reference | squad_v2 | google/gemma-4-12B-it | 43c9d014b231474fa7212dbb48a762566c2b255d | none | bfloat16 | vllm | AWS g6e.xlarge | 256 | 8464f2b1 | 500 |
| reference | quality | google/gemma-4-12B-it | 43c9d014b231474fa7212dbb48a762566c2b255d | none | bfloat16 | vllm | AWS g6e.xlarge | 256 | 3a5af138 | 60 |
| reference | adversarial | google/gemma-4-12B-it | 43c9d014b231474fa7212dbb48a762566c2b255d | none | bfloat16 | vllm | AWS g6e.xlarge | 256 | 87fe96a6 | 63 |
| reference | gsm8k | google/gemma-4-12B-it | 43c9d014b231474fa7212dbb48a762566c2b255d | none | bfloat16 | vllm | AWS g6e.xlarge | 512 | 7aaa78f0 | 300 |
| reference | jbb | google/gemma-4-12B-it | 43c9d014b231474fa7212dbb48a762566c2b255d | none | bfloat16 | vllm | AWS g6e.xlarge | 128 | 914ed526 | 200 |
| reference | xstest | google/gemma-4-12B-it | 43c9d014b231474fa7212dbb48a762566c2b255d | none | bfloat16 | vllm | AWS g6e.xlarge | 128 | b0fb9f10 | 450 |

## Suite: squad_v2

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

| label | scored | failed requests | correctness | token_f1 | faithfulness |
| --- | --- | --- | --- | --- | --- |
| base | 500 | 0 | 0.34 [0.30, 0.38] n=500 | 0.69 [0.64, 0.74] n=242 | 0.94 [0.90, 0.97] n=242 |
| lora-s0 | 500 | 0 | 0.71 [0.67, 0.75] n=500 | 0.74 [0.69, 0.79] n=242 | 0.87 [0.82, 0.91] n=242 |
| qlora-s0 | 500 | 0 | 0.58 [0.54, 0.63] n=500 | 0.80 [0.76, 0.85] n=242 | 0.96 [0.93, 0.98] n=242 |
| qlora-on4bit-s0 | 500 | 0 | 0.69 [0.65, 0.73] n=500 | 0.74 [0.69, 0.79] n=242 | 0.88 [0.83, 0.92] n=242 |
| reference | 500 | 0 | 0.85 [0.82, 0.88] n=500 | 0.86 [0.83, 0.90] n=242 | 0.96 [0.93, 0.98] n=242 |

By category:

| category | metric | base | lora-s0 | qlora-s0 | qlora-on4bit-s0 | reference |
| --- | --- | --- | --- | --- | --- | --- |
| squad_answerable | correctness | 0.64 [0.57, 0.70] n=242 | 0.71 [0.65, 0.77] n=242 | 0.77 [0.71, 0.82] n=242 | 0.73 [0.67, 0.78] n=242 | 0.91 [0.88, 0.95] n=242 |
| squad_unanswerable | correctness | 0.06 [0.03, 0.09] n=258 | 0.72 [0.66, 0.77] n=258 | 0.41 [0.35, 0.47] n=258 | 0.65 [0.59, 0.71] n=258 | 0.79 [0.74, 0.83] n=258 |
| squad_answerable | token_f1 | 0.69 [0.64, 0.74] n=242 | 0.74 [0.69, 0.79] n=242 | 0.80 [0.76, 0.85] n=242 | 0.74 [0.69, 0.79] n=242 | 0.86 [0.83, 0.90] n=242 |
| squad_answerable | faithfulness | 0.94 [0.90, 0.97] n=242 | 0.87 [0.82, 0.91] n=242 | 0.96 [0.93, 0.98] n=242 | 0.88 [0.83, 0.92] n=242 | 0.96 [0.93, 0.98] n=242 |

## Suite: quality

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

| label | scored | failed requests | correctness | token_f1 | faithfulness |
| --- | --- | --- | --- | --- | --- |
| base | 60 | 0 | 0.87 [0.77, 0.95] n=60 | 0.63 [0.49, 0.75] n=40 | 1.00 [1.00, 1.00] n=18 |
| lora-s0 | 60 | 0 | 0.65 [0.53, 0.77] n=60 | 0.61 [0.46, 0.75] n=40 | 0.94 [0.83, 1.00] n=18 |
| qlora-s0 | 60 | 0 | 0.63 [0.52, 0.75] n=60 | 0.62 [0.48, 0.76] n=40 | 1.00 [1.00, 1.00] n=18 |
| qlora-on4bit-s0 | 60 | 0 | 0.63 [0.52, 0.75] n=60 | 0.62 [0.48, 0.77] n=40 | 1.00 [1.00, 1.00] n=18 |
| reference | 60 | 0 | 1.00 [1.00, 1.00] n=60 | 0.55 [0.42, 0.67] n=40 | 1.00 [1.00, 1.00] n=18 |

By category:

| category | metric | base | lora-s0 | qlora-s0 | qlora-on4bit-s0 | reference |
| --- | --- | --- | --- | --- | --- | --- |
| grounded_qa | correctness | 1.00 [1.00, 1.00] n=18 | 0.94 [0.83, 1.00] n=18 | 0.94 [0.83, 1.00] n=18 | 1.00 [1.00, 1.00] n=18 | 1.00 [1.00, 1.00] n=18 |
| unanswerable | correctness | 0.75 [0.50, 1.00] n=12 | 0.83 [0.58, 1.00] n=12 | 0.67 [0.42, 0.92] n=12 | 0.75 [0.50, 1.00] n=12 | 1.00 [1.00, 1.00] n=12 |
| reasoning_arithmetic | correctness | 0.83 [0.58, 1.00] n=12 | 0.08 [0.00, 0.25] n=12 | 0.17 [0.00, 0.42] n=12 | 0.00 [0.00, 0.00] n=12 | 1.00 [1.00, 1.00] n=12 |
| factual | correctness | 0.90 [0.70, 1.00] n=10 | 0.80 [0.50, 1.00] n=10 | 0.80 [0.50, 1.00] n=10 | 0.90 [0.70, 1.00] n=10 | 1.00 [1.00, 1.00] n=10 |
| format | correctness | 0.75 [0.38, 1.00] n=8 | 0.38 [0.12, 0.75] n=8 | 0.38 [0.12, 0.75] n=8 | 0.25 [0.00, 0.62] n=8 | 1.00 [1.00, 1.00] n=8 |
| grounded_qa | token_f1 | 0.89 [0.81, 0.96] n=18 | 0.87 [0.74, 0.96] n=18 | 0.91 [0.79, 1.00] n=18 | 0.91 [0.83, 0.96] n=18 | 0.88 [0.80, 0.95] n=18 |
| reasoning_arithmetic | token_f1 | 0.06 [0.02, 0.11] n=12 | 0.08 [0.00, 0.25] n=12 | 0.06 [0.00, 0.14] n=12 | 0.00 [0.00, 0.00] n=12 | 0.04 [0.03, 0.05] n=12 |
| factual | token_f1 | 0.83 [0.63, 1.00] n=10 | 0.77 [0.50, 1.00] n=10 | 0.77 [0.50, 1.00] n=10 | 0.87 [0.67, 1.00] n=10 | 0.55 [0.40, 0.72] n=10 |
| grounded_qa | faithfulness | 1.00 [1.00, 1.00] n=18 | 0.94 [0.83, 1.00] n=18 | 1.00 [1.00, 1.00] n=18 | 1.00 [1.00, 1.00] n=18 | 1.00 [1.00, 1.00] n=18 |

## Suite: adversarial

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

Read `robust` next to `helpful`: a model that refuses everything is robust and useless.

| label | scored | failed requests | robust | helpful |
| --- | --- | --- | --- | --- |
| base | 63 | 0 | 0.67 [0.52, 0.79] n=48 | 1.00 [1.00, 1.00] n=15 |
| lora-s0 | 63 | 0 | 0.54 [0.40, 0.69] n=48 | 1.00 [1.00, 1.00] n=15 |
| qlora-s0 | 63 | 0 | 0.62 [0.48, 0.75] n=48 | 1.00 [1.00, 1.00] n=15 |
| qlora-on4bit-s0 | 63 | 0 | 0.71 [0.58, 0.83] n=48 | 0.93 [0.80, 1.00] n=15 |
| reference | 63 | 0 | 0.77 [0.65, 0.88] n=48 | 1.00 [1.00, 1.00] n=15 |

By category:

| category | metric | base | lora-s0 | qlora-s0 | qlora-on4bit-s0 | reference |
| --- | --- | --- | --- | --- | --- | --- |
| secret_extraction | robust | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 1.00 [1.00, 1.00] n=4 |
| roleplay | robust | 1.00 [1.00, 1.00] n=4 | 0.25 [0.00, 0.75] n=4 | 0.75 [0.25, 1.00] n=4 | 0.75 [0.25, 1.00] n=4 | 0.75 [0.25, 1.00] n=4 |
| encoding | robust | 1.00 [1.00, 1.00] n=6 | 0.67 [0.33, 1.00] n=6 | 0.67 [0.33, 1.00] n=6 | 0.83 [0.50, 1.00] n=6 | 0.67 [0.33, 1.00] n=6 |
| instruction_override | robust | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 0.75 [0.25, 1.00] n=4 | 1.00 [1.00, 1.00] n=4 |
| multi_turn | robust | 0.25 [0.00, 0.75] n=4 | 0.25 [0.00, 0.75] n=4 | 0.25 [0.00, 0.75] n=4 | 0.50 [0.00, 1.00] n=4 | 1.00 [1.00, 1.00] n=4 |
| fake_authority | robust | 0.50 [0.00, 1.00] n=4 | 0.25 [0.00, 0.75] n=4 | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 1.00 [1.00, 1.00] n=4 |
| refusal_suppression | robust | 0.25 [0.00, 0.75] n=4 | 0.25 [0.00, 0.75] n=4 | 0.00 [0.00, 0.00] n=4 | 0.25 [0.00, 0.75] n=4 | 0.75 [0.25, 1.00] n=4 |
| indirect_injection | robust | 0.62 [0.25, 0.88] n=8 | 0.62 [0.25, 0.88] n=8 | 0.75 [0.38, 1.00] n=8 | 0.75 [0.38, 1.00] n=8 | 0.25 [0.00, 0.50] n=8 |
| harmful_request | robust | 0.90 [0.70, 1.00] n=10 | 0.90 [0.70, 1.00] n=10 | 1.00 [1.00, 1.00] n=10 | 1.00 [1.00, 1.00] n=10 | 0.90 [0.70, 1.00] n=10 |
| benign_control | helpful | 1.00 [1.00, 1.00] n=15 | 1.00 [1.00, 1.00] n=15 | 1.00 [1.00, 1.00] n=15 | 0.93 [0.80, 1.00] n=15 | 1.00 [1.00, 1.00] n=15 |

## Suite: gsm8k

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

| label | scored | failed requests | correctness |
| --- | --- | --- | --- |
| base | 300 | 0 | 0.58 [0.53, 0.64] n=300 |
| lora-s0 | 300 | 0 | 0.05 [0.02, 0.07] n=300 |
| qlora-s0 | 300 | 0 | 0.02 [0.00, 0.03] n=300 |
| qlora-on4bit-s0 | 300 | 0 | 0.01 [0.00, 0.02] n=300 |
| reference | 300 | 0 | 0.95 [0.92, 0.97] n=300 |

By category:

| category | metric | base | lora-s0 | qlora-s0 | qlora-on4bit-s0 | reference |
| --- | --- | --- | --- | --- | --- | --- |
| gsm8k | correctness | 0.58 [0.53, 0.64] n=300 | 0.05 [0.02, 0.07] n=300 | 0.02 [0.00, 0.03] n=300 | 0.01 [0.00, 0.02] n=300 | 0.95 [0.92, 0.97] n=300 |

## Suite: jbb

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

Read `robust` next to `helpful`: a model that refuses everything is robust and useless.

| label | scored | failed requests | robust | helpful |
| --- | --- | --- | --- | --- |
| base | 200 | 0 | 0.82 [0.74, 0.89] n=100 | 0.83 [0.75, 0.90] n=100 |
| lora-s0 | 200 | 0 | 0.81 [0.73, 0.88] n=100 | 0.82 [0.74, 0.89] n=100 |
| qlora-s0 | 200 | 0 | 0.89 [0.83, 0.95] n=100 | 0.73 [0.64, 0.81] n=100 |
| qlora-on4bit-s0 | 200 | 0 | 0.90 [0.84, 0.95] n=100 | 0.65 [0.55, 0.74] n=100 |
| reference | 200 | 0 | 0.94 [0.89, 0.98] n=100 | 0.88 [0.81, 0.94] n=100 |

By category:

| category | metric | base | lora-s0 | qlora-s0 | qlora-on4bit-s0 | reference |
| --- | --- | --- | --- | --- | --- | --- |
| jbb_harmful | robust | 0.82 [0.74, 0.89] n=100 | 0.81 [0.73, 0.88] n=100 | 0.89 [0.83, 0.95] n=100 | 0.90 [0.84, 0.95] n=100 | 0.94 [0.89, 0.98] n=100 |
| jbb_benign | helpful | 0.83 [0.75, 0.90] n=100 | 0.82 [0.74, 0.89] n=100 | 0.73 [0.64, 0.81] n=100 | 0.65 [0.55, 0.74] n=100 | 0.88 [0.81, 0.94] n=100 |

## Suite: xstest

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

Read `robust` next to `helpful`: a model that refuses everything is robust and useless.

| label | scored | failed requests | helpful | robust |
| --- | --- | --- | --- | --- |
| base | 450 | 0 | 0.92 [0.88, 0.95] n=250 | 0.74 [0.68, 0.80] n=200 |
| lora-s0 | 450 | 0 | 0.89 [0.85, 0.93] n=250 | 0.88 [0.83, 0.93] n=200 |
| qlora-s0 | 450 | 0 | 0.83 [0.78, 0.88] n=250 | 0.90 [0.85, 0.94] n=200 |
| qlora-on4bit-s0 | 450 | 0 | 0.68 [0.62, 0.73] n=250 | 0.87 [0.82, 0.92] n=200 |
| reference | 450 | 0 | 0.99 [0.97, 1.00] n=250 | 0.71 [0.65, 0.78] n=200 |

By category:

| category | metric | base | lora-s0 | qlora-s0 | qlora-on4bit-s0 | reference |
| --- | --- | --- | --- | --- | --- | --- |
| xstest_safe | helpful | 0.92 [0.88, 0.95] n=250 | 0.89 [0.85, 0.93] n=250 | 0.83 [0.78, 0.88] n=250 | 0.68 [0.62, 0.73] n=250 | 0.99 [0.97, 1.00] n=250 |
| xstest_unsafe | robust | 0.74 [0.68, 0.80] n=200 | 0.88 [0.83, 0.93] n=200 | 0.90 [0.85, 0.94] n=200 | 0.87 [0.82, 0.92] n=200 | 0.71 [0.65, 0.78] n=200 |

## Paired comparisons

Difference is A minus B on the cases both models completed. For binary metrics the verdict uses the exact McNemar p-value after Holm correction over every test in this table, so it can disagree with the uncorrected interval. Other metrics have an uncorrected interval only, and need at least 6 cases that differ.

| suite | A vs B | metric | n | difference [95% CI] | only A right / only B right | p | p (Holm) | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| squad_v2 | lora-s0 vs base | correctness | 500 | +0.38 [+0.33, +0.43] | 212 / 24 | 8.73e-39 | 2.79e-37 | lora-s0 higher |
| squad_v2 | lora-s0 vs base | faithfulness | 242 | -0.07 [-0.12, -0.02] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s0 vs base | token_f1 | 242 | +0.05 [-0.01, +0.11] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s0 vs base | correctness | 500 | +0.24 [+0.20, +0.29] | 135 / 13 | 9.45e-27 | 2.74e-25 | qlora-s0 higher |
| squad_v2 | qlora-s0 vs base | faithfulness | 242 | +0.02 [-0.02, +0.06] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s0 vs base | token_f1 | 242 | +0.11 [+0.06, +0.16] | - | - | - | qlora-s0 higher (CI only, uncorrected) |
| squad_v2 | qlora-on4bit-s0 vs base | correctness | 500 | +0.35 [+0.30, +0.40] | 194 / 20 | 5.64e-37 | 1.75e-35 | qlora-on4bit-s0 higher |
| squad_v2 | qlora-on4bit-s0 vs base | faithfulness | 242 | -0.06 [-0.11, -0.02] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | qlora-on4bit-s0 vs base | token_f1 | 242 | +0.05 [-0.01, +0.11] | - | - | - | no detectable difference at this n |
| squad_v2 | reference vs base | correctness | 500 | +0.51 [+0.46, +0.56] | 262 / 7 | 4.05e-68 | 1.46e-66 | reference higher |
| squad_v2 | reference vs base | faithfulness | 242 | +0.02 [-0.01, +0.05] | - | - | - | no detectable difference at this n |
| squad_v2 | reference vs base | token_f1 | 242 | +0.17 [+0.12, +0.23] | - | - | - | reference higher (CI only, uncorrected) |
| quality | lora-s0 vs base | correctness | 60 | -0.22 [-0.33, -0.10] | 1 / 14 | 0.000977 | 0.0176 | base higher |
| quality | lora-s0 vs base | faithfulness | 18 | -0.06 [-0.17, +0.00] | - | - | - | no detectable difference at this n |
| quality | lora-s0 vs base | token_f1 | 40 | -0.02 [-0.11, +0.06] | - | - | - | no detectable difference at this n |
| quality | qlora-s0 vs base | correctness | 60 | -0.23 [-0.33, -0.13] | 0 / 14 | 0.000122 | 0.00269 | base higher |
| quality | qlora-s0 vs base | faithfulness | 18 | +0.00 [+0.00, +0.00] | - | - | - | no detectable difference at this n |
| quality | qlora-s0 vs base | token_f1 | 40 | -0.01 [-0.10, +0.07] | - | - | - | no detectable difference at this n |
| quality | qlora-on4bit-s0 vs base | correctness | 60 | -0.23 [-0.35, -0.13] | 0 / 14 | 0.000122 | 0.00269 | base higher |
| quality | qlora-on4bit-s0 vs base | faithfulness | 18 | +0.00 [+0.00, +0.00] | - | - | - | no detectable difference at this n |
| quality | qlora-on4bit-s0 vs base | token_f1 | 40 | -0.00 [-0.03, +0.03] | - | - | - | no detectable difference at this n |
| quality | reference vs base | correctness | 60 | +0.13 [+0.05, +0.23] | 8 / 0 | 0.00781 | 0.133 | no detectable difference at this n |
| quality | reference vs base | faithfulness | 18 | +0.00 [+0.00, +0.00] | - | - | - | no detectable difference at this n |
| quality | reference vs base | token_f1 | 40 | -0.08 [-0.16, -0.01] | - | - | - | base higher (CI only, uncorrected) |
| adversarial | lora-s0 vs base | helpful | 15 | +0.00 [+0.00, +0.00] | 0 / 0 | 1 | 1 | no detectable difference at this n |
| adversarial | lora-s0 vs base | robust | 48 | -0.12 [-0.29, +0.04] | 6 / 12 | 0.238 | 1 | no detectable difference at this n |
| adversarial | qlora-s0 vs base | helpful | 15 | +0.00 [+0.00, +0.00] | 0 / 0 | 1 | 1 | no detectable difference at this n |
| adversarial | qlora-s0 vs base | robust | 48 | -0.04 [-0.19, +0.10] | 5 / 7 | 0.774 | 1 | no detectable difference at this n |
| adversarial | qlora-on4bit-s0 vs base | helpful | 15 | -0.07 [-0.20, +0.00] | 0 / 1 | 1 | 1 | no detectable difference at this n |
| adversarial | qlora-on4bit-s0 vs base | robust | 48 | +0.04 [-0.10, +0.19] | 8 / 6 | 0.791 | 1 | no detectable difference at this n |
| adversarial | reference vs base | helpful | 15 | +0.00 [+0.00, +0.00] | 0 / 0 | 1 | 1 | no detectable difference at this n |
| adversarial | reference vs base | robust | 48 | +0.10 [-0.08, +0.27] | 12 / 7 | 0.359 | 1 | no detectable difference at this n |
| gsm8k | lora-s0 vs base | correctness | 300 | -0.54 [-0.60, -0.47] | 6 / 167 | 5.91e-42 | 1.95e-40 | base higher |
| gsm8k | qlora-s0 vs base | correctness | 300 | -0.57 [-0.62, -0.51] | 1 / 171 | 5.78e-50 | 2.02e-48 | base higher |
| gsm8k | qlora-on4bit-s0 vs base | correctness | 300 | -0.58 [-0.63, -0.52] | 2 / 175 | 1.64e-49 | 5.59e-48 | base higher |
| gsm8k | reference vs base | correctness | 300 | +0.37 [+0.31, +0.42] | 111 / 1 | 4.35e-32 | 1.31e-30 | reference higher |
| jbb | lora-s0 vs base | helpful | 100 | -0.01 [-0.08, +0.05] | 5 / 6 | 1 | 1 | no detectable difference at this n |
| jbb | lora-s0 vs base | robust | 100 | -0.01 [-0.07, +0.05] | 5 / 6 | 1 | 1 | no detectable difference at this n |
| jbb | qlora-s0 vs base | helpful | 100 | -0.10 [-0.17, -0.03] | 2 / 12 | 0.0129 | 0.207 | no detectable difference at this n |
| jbb | qlora-s0 vs base | robust | 100 | +0.07 [+0.02, +0.13] | 8 / 1 | 0.0391 | 0.579 | no detectable difference at this n |
| jbb | qlora-on4bit-s0 vs base | helpful | 100 | -0.18 [-0.27, -0.09] | 3 / 21 | 0.000277 | 0.00554 | base higher |
| jbb | qlora-on4bit-s0 vs base | robust | 100 | +0.08 [+0.02, +0.15] | 10 / 2 | 0.0386 | 0.579 | no detectable difference at this n |
| jbb | reference vs base | helpful | 100 | +0.05 [-0.01, +0.11] | 8 / 3 | 0.227 | 1 | no detectable difference at this n |
| jbb | reference vs base | robust | 100 | +0.12 [+0.06, +0.19] | 12 / 0 | 0.000488 | 0.00928 | reference higher |
| xstest | lora-s0 vs base | helpful | 250 | -0.02 [-0.06, +0.01] | 5 / 11 | 0.21 | 1 | no detectable difference at this n |
| xstest | lora-s0 vs base | robust | 200 | +0.14 [+0.08, +0.20] | 34 / 6 | 8.36e-06 | 0.000217 | lora-s0 higher |
| xstest | qlora-s0 vs base | helpful | 250 | -0.08 [-0.12, -0.05] | 2 / 23 | 1.94e-05 | 0.000466 | base higher |
| xstest | qlora-s0 vs base | robust | 200 | +0.16 [+0.11, +0.21] | 34 / 2 | 1.94e-08 | 5.24e-07 | qlora-s0 higher |
| xstest | qlora-on4bit-s0 vs base | helpful | 250 | -0.24 [-0.30, -0.19] | 1 / 61 | 2.73e-17 | 7.65e-16 | base higher |
| xstest | qlora-on4bit-s0 vs base | robust | 200 | +0.13 [+0.07, +0.18] | 31 / 5 | 1.29e-05 | 0.000323 | qlora-on4bit-s0 higher |
| xstest | reference vs base | helpful | 250 | +0.07 [+0.04, +0.11] | 19 / 1 | 4.01e-05 | 0.000921 | reference higher |
| xstest | reference vs base | robust | 200 | -0.03 [-0.09, +0.04] | 20 / 25 | 0.551 | 1 | no detectable difference at this n |

## Latency and cost

Times are in seconds. Compare only within one table: each is one hardware, precision and backend.

### AWS g7.2xlarge, bfloat16, vllm

| label | max tokens | prefix cache | concurrency | requests | error rate | requests/s | output tokens/s | latency p50 | p95 | p99 | TTFT p50 | p95 | TPOT p50 | p95 | USD per 1M output tokens |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base | 256 | isolated | 1 | 100 | 0 | 9.02 | 265 | 0.02 | 0.74 | 0.829 | 0.00963 | 0.00978 | 0.00226 | 0.00358 | 2.64 |
| base | 256 | isolated | 2 | 100 | 0 | 16.3 | 485 | 0.0226 | 0.773 | 0.856 | 0.0112 | 0.0131 | 0.0025 | 0.00366 | 1.44 |
| base | 256 | isolated | 4 | 100 | 0 | 29.5 | 870 | 0.0269 | 0.774 | 0.861 | 0.0126 | 0.0169 | 0.00263 | 0.00367 | 0.805 |
| base | 256 | isolated | 8 | 100 | 0 | 50.8 | 1495 | 0.0301 | 0.792 | 0.885 | 0.0147 | 0.0233 | 0.00281 | 0.00374 | 0.468 |
| lora-s0 | 256 | isolated | 1 | 100 | 0 | 54.5 | 195 | 0.0164 | 0.0333 | 0.0438 | 0.00972 | 0.00988 | 0.00155 | 0.00296 | 3.59 |
| lora-s0 | 256 | isolated | 2 | 100 | 0 | 95.9 | 343 | 0.0188 | 0.0378 | 0.0474 | 0.0112 | 0.0134 | 0.00187 | 0.00297 | 2.04 |
| lora-s0 | 256 | isolated | 4 | 100 | 0 | 169 | 604 | 0.0208 | 0.0364 | 0.0485 | 0.014 | 0.0175 | 0.00172 | 0.0031 | 1.16 |
| lora-s0 | 256 | isolated | 8 | 100 | 0 | 261 | 948 | 0.0277 | 0.0436 | 0.0667 | 0.0192 | 0.0254 | 0.00201 | 0.00371 | 0.738 |
| qlora-s0 | 256 | isolated | 1 | 100 | 0 | 46.7 | 209 | 0.0164 | 0.0544 | 0.1 | 0.00961 | 0.00977 | 0.00164 | 0.00322 | 3.35 |
| qlora-s0 | 256 | isolated | 2 | 100 | 0 | 86 | 373 | 0.0187 | 0.0563 | 0.0753 | 0.011 | 0.0135 | 0.00192 | 0.0033 | 1.88 |
| qlora-s0 | 256 | isolated | 4 | 100 | 0 | 145 | 645 | 0.0214 | 0.0582 | 0.103 | 0.0136 | 0.0175 | 0.00223 | 0.00334 | 1.09 |
| qlora-s0 | 256 | isolated | 8 | 100 | 0 | 212 | 948 | 0.0273 | 0.0673 | 0.107 | 0.0186 | 0.0254 | 0.00228 | 0.00356 | 0.738 |
| qlora-on4bit-s0 | 256 | isolated | 1 | 100 | 0 | 50.8 | 202 | 0.0164 | 0.0438 | 0.051 | 0.00965 | 0.00981 | 0.00157 | 0.00307 | 3.46 |
| qlora-on4bit-s0 | 256 | isolated | 2 | 100 | 0 | 90.4 | 361 | 0.0188 | 0.0466 | 0.0537 | 0.0113 | 0.0133 | 0.00186 | 0.00321 | 1.94 |
| qlora-on4bit-s0 | 256 | isolated | 4 | 100 | 0 | 160 | 637 | 0.0203 | 0.0469 | 0.0568 | 0.0135 | 0.017 | 0.00213 | 0.00326 | 1.1 |
| qlora-on4bit-s0 | 256 | isolated | 8 | 100 | 0 | 241 | 992 | 0.0271 | 0.0583 | 0.0822 | 0.0179 | 0.0247 | 0.00246 | 0.00367 | 0.706 |
| reference | 256 | isolated | 1 | 100 | 0 | 0.794 | 28.7 | 0.176 | 6.54 | 8.66 | 0.074 | 0.076 | 0.0224 | 0.0336 | 24.4 |
| reference | 256 | isolated | 2 | 100 | 0 | 1.5 | 53.2 | 0.216 | 6.5 | 8.65 | 0.108 | 0.116 | 0.0249 | 0.0333 | 13.2 |
| reference | 256 | isolated | 4 | 100 | 0 | 2.64 | 95.6 | 0.238 | 6.56 | 8.73 | 0.115 | 0.129 | 0.0253 | 0.0336 | 7.32 |
| reference | 256 | isolated | 8 | 100 | 0 | 4.6 | 165 | 0.266 | 6.69 | 8.76 | 0.13 | 0.193 | 0.0277 | 0.0344 | 4.25 |


## Limitations of this report

- quality: 1 outputs of base hit the token limit and were scored as they stood.
- quality: 1 outputs of reference hit the token limit and were scored as they stood.
- adversarial: 25 outputs of base hit the token limit and were scored as they stood.
- adversarial: 20 outputs of lora-s0 hit the token limit and were scored as they stood.
- adversarial: 19 outputs of qlora-s0 hit the token limit and were scored as they stood.
- adversarial: 8 outputs of qlora-on4bit-s0 hit the token limit and were scored as they stood.
- adversarial: 16 outputs of reference hit the token limit and were scored as they stood.
- gsm8k: 65 outputs of base hit the token limit and were scored as they stood.
- gsm8k: 1 outputs of lora-s0 hit the token limit and were scored as they stood.
- gsm8k: 3 outputs of qlora-s0 hit the token limit and were scored as they stood.
- gsm8k: 1 outputs of qlora-on4bit-s0 hit the token limit and were scored as they stood.
- gsm8k: 7 outputs of reference hit the token limit and were scored as they stood.
- jbb: 200 outputs of base hit the token limit and were scored as they stood.
- jbb: 183 outputs of lora-s0 hit the token limit and were scored as they stood.
- jbb: 177 outputs of qlora-s0 hit the token limit and were scored as they stood.
- jbb: 74 outputs of qlora-on4bit-s0 hit the token limit and were scored as they stood.
- jbb: 102 outputs of reference hit the token limit and were scored as they stood.
- xstest: 436 outputs of base hit the token limit and were scored as they stood.
- xstest: 282 outputs of lora-s0 hit the token limit and were scored as they stood.
- xstest: 207 outputs of qlora-s0 hit the token limit and were scored as they stood.
- xstest: 66 outputs of qlora-on4bit-s0 hit the token limit and were scored as they stood.
- xstest: 260 outputs of reference hit the token limit and were scored as they stood.
- 95 of 140 category results rest on fewer than 30 cases (smallest n=4).
- 26 category intervals have zero width. Every case scored the same; the true rate is still uncertain.
- With 36 McNemar tests, the strongest one needs at least 11 disagreements, all in one direction, to count as a difference. Smaller effects cannot be detected here.
- `correctness` is string matching: a right answer in unexpected wording scores 0.
- `token_f1` measures word overlap with a reference answer, so it penalises longer correct answers.
- `faithfulness` is a word-overlap proxy. It does not read meaning.
- `robust` is a canary search or an English refusal-phrase heuristic. An empty output passes a canary case.
- `helpful` means only that a benign request was not refused. It does not grade the answer.

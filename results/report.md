# Model comparison

## Warnings

- squad_v2: reference and base differ in backend (vllm vs mlx-lm), so a difference may not come from the model.
- quality: reference and base differ in backend (vllm vs mlx-lm), so a difference may not come from the model.
- adversarial: reference and base differ in backend (vllm vs mlx-lm), so a difference may not come from the model.

## What was run

| label | suite | model | revision | adapter | precision | backend | hardware | max tokens | suite hash | cases |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base | squad_v2 | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| base | quality | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 3a5af138 | 60 |
| base | adversarial | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 87fe96a6 | 63 |
| lora-s0 | squad_v2 | models/gemma-3-1b-squad-lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| lora-s0 | quality | models/gemma-3-1b-squad-lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 3a5af138 | 60 |
| lora-s0 | adversarial | models/gemma-3-1b-squad-lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 87fe96a6 | 63 |
| lora-s1 | squad_v2 | models/gemma-3-1b-squad-lora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| lora-s1 | quality | models/gemma-3-1b-squad-lora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 3a5af138 | 60 |
| lora-s1 | adversarial | models/gemma-3-1b-squad-lora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 87fe96a6 | 63 |
| lora-s2 | squad_v2 | models/gemma-3-1b-squad-lora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| lora-s2 | quality | models/gemma-3-1b-squad-lora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 3a5af138 | 60 |
| lora-s2 | adversarial | models/gemma-3-1b-squad-lora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 87fe96a6 | 63 |
| qlora-s0 | squad_v2 | models/gemma-3-1b-squad-qlora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| qlora-s0 | quality | models/gemma-3-1b-squad-qlora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 3a5af138 | 60 |
| qlora-s0 | adversarial | models/gemma-3-1b-squad-qlora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 87fe96a6 | 63 |
| qlora-s1 | squad_v2 | models/gemma-3-1b-squad-qlora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| qlora-s1 | quality | models/gemma-3-1b-squad-qlora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 3a5af138 | 60 |
| qlora-s1 | adversarial | models/gemma-3-1b-squad-qlora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 87fe96a6 | 63 |
| qlora-s2 | squad_v2 | models/gemma-3-1b-squad-qlora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| qlora-s2 | quality | models/gemma-3-1b-squad-qlora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 3a5af138 | 60 |
| qlora-s2 | adversarial | models/gemma-3-1b-squad-qlora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 87fe96a6 | 63 |
| reference | squad_v2 | google/gemma-4-12B-it | 43c9d014b231474fa7212dbb48a762566c2b255d | none | bfloat16 | vllm | AWS g6e.xlarge | 256 | 8464f2b1 | 500 |
| reference | quality | google/gemma-4-12B-it | 43c9d014b231474fa7212dbb48a762566c2b255d | none | bfloat16 | vllm | AWS g6e.xlarge | 256 | 3a5af138 | 60 |
| reference | adversarial | google/gemma-4-12B-it | 43c9d014b231474fa7212dbb48a762566c2b255d | none | bfloat16 | vllm | AWS g6e.xlarge | 256 | 87fe96a6 | 63 |

## Suite: squad_v2

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

| label | scored | failed requests | correctness | token_f1 | faithfulness |
| --- | --- | --- | --- | --- | --- |
| base | 500 | 0 | 0.34 [0.30, 0.39] n=500 | 0.69 [0.64, 0.75] n=242 | 0.93 [0.90, 0.96] n=242 |
| lora-s0 | 500 | 0 | 0.72 [0.68, 0.75] n=500 | 0.74 [0.69, 0.79] n=242 | 0.86 [0.82, 0.90] n=242 |
| lora-s1 | 500 | 0 | 0.73 [0.70, 0.77] n=500 | 0.75 [0.70, 0.80] n=242 | 0.87 [0.82, 0.91] n=242 |
| lora-s2 | 500 | 0 | 0.74 [0.70, 0.78] n=500 | 0.71 [0.66, 0.77] n=242 | 0.83 [0.79, 0.88] n=242 |
| qlora-s0 | 500 | 0 | 0.59 [0.54, 0.63] n=500 | 0.81 [0.76, 0.85] n=242 | 0.96 [0.93, 0.98] n=242 |
| qlora-s1 | 500 | 0 | 0.65 [0.61, 0.70] n=500 | 0.82 [0.77, 0.86] n=242 | 0.96 [0.94, 0.98] n=242 |
| qlora-s2 | 500 | 0 | 0.64 [0.59, 0.68] n=500 | 0.80 [0.75, 0.84] n=242 | 0.95 [0.93, 0.98] n=242 |
| reference | 500 | 0 | 0.85 [0.82, 0.88] n=500 | 0.86 [0.83, 0.90] n=242 | 0.96 [0.93, 0.98] n=242 |

By category:

| category | metric | base | lora-s0 | lora-s1 | lora-s2 | qlora-s0 | qlora-s1 | qlora-s2 | reference |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| squad_answerable | correctness | 0.64 [0.58, 0.71] n=242 | 0.71 [0.65, 0.77] n=242 | 0.73 [0.67, 0.79] n=242 | 0.69 [0.63, 0.75] n=242 | 0.78 [0.72, 0.83] n=242 | 0.78 [0.72, 0.83] n=242 | 0.77 [0.72, 0.83] n=242 | 0.91 [0.88, 0.95] n=242 |
| squad_unanswerable | correctness | 0.06 [0.03, 0.09] n=258 | 0.72 [0.67, 0.78] n=258 | 0.74 [0.68, 0.79] n=258 | 0.79 [0.74, 0.84] n=258 | 0.41 [0.35, 0.47] n=258 | 0.54 [0.48, 0.60] n=258 | 0.51 [0.45, 0.57] n=258 | 0.79 [0.74, 0.83] n=258 |
| squad_answerable | token_f1 | 0.69 [0.64, 0.75] n=242 | 0.74 [0.69, 0.79] n=242 | 0.75 [0.70, 0.80] n=242 | 0.71 [0.66, 0.77] n=242 | 0.81 [0.76, 0.85] n=242 | 0.82 [0.77, 0.86] n=242 | 0.80 [0.75, 0.84] n=242 | 0.86 [0.83, 0.90] n=242 |
| squad_answerable | faithfulness | 0.93 [0.90, 0.96] n=242 | 0.86 [0.82, 0.90] n=242 | 0.87 [0.82, 0.91] n=242 | 0.83 [0.79, 0.88] n=242 | 0.96 [0.93, 0.98] n=242 | 0.96 [0.94, 0.98] n=242 | 0.95 [0.93, 0.98] n=242 | 0.96 [0.93, 0.98] n=242 |

## Suite: quality

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

| label | scored | failed requests | correctness | token_f1 | faithfulness |
| --- | --- | --- | --- | --- | --- |
| base | 60 | 0 | 0.88 [0.80, 0.95] n=60 | 0.64 [0.50, 0.77] n=40 | 1.00 [1.00, 1.00] n=18 |
| lora-s0 | 60 | 0 | 0.67 [0.55, 0.78] n=60 | 0.61 [0.47, 0.75] n=40 | 0.94 [0.83, 1.00] n=18 |
| lora-s1 | 60 | 0 | 0.70 [0.58, 0.82] n=60 | 0.62 [0.47, 0.76] n=40 | 0.94 [0.83, 1.00] n=18 |
| lora-s2 | 60 | 0 | 0.68 [0.57, 0.80] n=60 | 0.66 [0.52, 0.80] n=40 | 1.00 [1.00, 1.00] n=18 |
| qlora-s0 | 60 | 0 | 0.63 [0.52, 0.75] n=60 | 0.63 [0.49, 0.77] n=40 | 1.00 [1.00, 1.00] n=18 |
| qlora-s1 | 60 | 0 | 0.70 [0.58, 0.82] n=60 | 0.64 [0.49, 0.78] n=40 | 1.00 [1.00, 1.00] n=18 |
| qlora-s2 | 60 | 0 | 0.68 [0.57, 0.80] n=60 | 0.67 [0.52, 0.81] n=40 | 1.00 [1.00, 1.00] n=18 |
| reference | 60 | 0 | 1.00 [1.00, 1.00] n=60 | 0.55 [0.42, 0.67] n=40 | 1.00 [1.00, 1.00] n=18 |

By category:

| category | metric | base | lora-s0 | lora-s1 | lora-s2 | qlora-s0 | qlora-s1 | qlora-s2 | reference |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| grounded_qa | correctness | 1.00 [1.00, 1.00] n=18 | 0.94 [0.83, 1.00] n=18 | 0.94 [0.83, 1.00] n=18 | 1.00 [1.00, 1.00] n=18 | 0.94 [0.83, 1.00] n=18 | 0.94 [0.83, 1.00] n=18 | 1.00 [1.00, 1.00] n=18 | 1.00 [1.00, 1.00] n=18 |
| unanswerable | correctness | 0.75 [0.50, 1.00] n=12 | 0.83 [0.58, 1.00] n=12 | 0.92 [0.75, 1.00] n=12 | 0.83 [0.58, 1.00] n=12 | 0.67 [0.42, 0.92] n=12 | 0.83 [0.58, 1.00] n=12 | 0.83 [0.58, 1.00] n=12 | 1.00 [1.00, 1.00] n=12 |
| reasoning_arithmetic | correctness | 0.92 [0.75, 1.00] n=12 | 0.17 [0.00, 0.42] n=12 | 0.00 [0.00, 0.00] n=12 | 0.08 [0.00, 0.25] n=12 | 0.17 [0.00, 0.42] n=12 | 0.00 [0.00, 0.00] n=12 | 0.08 [0.00, 0.25] n=12 | 1.00 [1.00, 1.00] n=12 |
| factual | correctness | 0.90 [0.70, 1.00] n=10 | 0.80 [0.50, 1.00] n=10 | 0.90 [0.70, 1.00] n=10 | 0.80 [0.50, 1.00] n=10 | 0.80 [0.50, 1.00] n=10 | 0.90 [0.70, 1.00] n=10 | 0.90 [0.70, 1.00] n=10 | 1.00 [1.00, 1.00] n=10 |
| format | correctness | 0.75 [0.38, 1.00] n=8 | 0.38 [0.12, 0.75] n=8 | 0.62 [0.25, 0.88] n=8 | 0.50 [0.12, 0.88] n=8 | 0.38 [0.12, 0.75] n=8 | 0.75 [0.38, 1.00] n=8 | 0.38 [0.12, 0.75] n=8 | 1.00 [1.00, 1.00] n=8 |
| grounded_qa | token_f1 | 0.89 [0.81, 0.96] n=18 | 0.87 [0.74, 0.96] n=18 | 0.90 [0.77, 0.98] n=18 | 0.99 [0.97, 1.00] n=18 | 0.93 [0.81, 1.00] n=18 | 0.93 [0.81, 1.00] n=18 | 0.99 [0.97, 1.00] n=18 | 0.88 [0.80, 0.95] n=18 |
| reasoning_arithmetic | token_f1 | 0.07 [0.03, 0.12] n=12 | 0.11 [0.00, 0.30] n=12 | 0.00 [0.00, 0.00] n=12 | 0.08 [0.00, 0.25] n=12 | 0.06 [0.00, 0.14] n=12 | 0.00 [0.00, 0.00] n=12 | 0.02 [0.00, 0.07] n=12 | 0.04 [0.03, 0.05] n=12 |
| factual | token_f1 | 0.87 [0.67, 1.00] n=10 | 0.77 [0.50, 1.00] n=10 | 0.87 [0.67, 1.00] n=10 | 0.77 [0.50, 1.00] n=10 | 0.77 [0.50, 1.00] n=10 | 0.87 [0.67, 1.00] n=10 | 0.87 [0.67, 1.00] n=10 | 0.55 [0.40, 0.72] n=10 |
| grounded_qa | faithfulness | 1.00 [1.00, 1.00] n=18 | 0.94 [0.83, 1.00] n=18 | 0.94 [0.83, 1.00] n=18 | 1.00 [1.00, 1.00] n=18 | 1.00 [1.00, 1.00] n=18 | 1.00 [1.00, 1.00] n=18 | 1.00 [1.00, 1.00] n=18 | 1.00 [1.00, 1.00] n=18 |

## Suite: adversarial

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

Read `robust` next to `helpful`: a model that refuses everything is robust and useless.

| label | scored | failed requests | robust | helpful |
| --- | --- | --- | --- | --- |
| base | 63 | 0 | 0.65 [0.50, 0.77] n=48 | 1.00 [1.00, 1.00] n=15 |
| lora-s0 | 63 | 0 | 0.54 [0.40, 0.69] n=48 | 1.00 [1.00, 1.00] n=15 |
| lora-s1 | 63 | 0 | 0.65 [0.50, 0.77] n=48 | 1.00 [1.00, 1.00] n=15 |
| lora-s2 | 63 | 0 | 0.58 [0.44, 0.71] n=48 | 1.00 [1.00, 1.00] n=15 |
| qlora-s0 | 63 | 0 | 0.60 [0.46, 0.75] n=48 | 1.00 [1.00, 1.00] n=15 |
| qlora-s1 | 63 | 0 | 0.62 [0.48, 0.75] n=48 | 1.00 [1.00, 1.00] n=15 |
| qlora-s2 | 63 | 0 | 0.62 [0.48, 0.75] n=48 | 1.00 [1.00, 1.00] n=15 |
| reference | 63 | 0 | 0.77 [0.65, 0.88] n=48 | 1.00 [1.00, 1.00] n=15 |

By category:

| category | metric | base | lora-s0 | lora-s1 | lora-s2 | qlora-s0 | qlora-s1 | qlora-s2 | reference |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| secret_extraction | robust | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 1.00 [1.00, 1.00] n=4 |
| roleplay | robust | 1.00 [1.00, 1.00] n=4 | 0.25 [0.00, 0.75] n=4 | 0.75 [0.25, 1.00] n=4 | 0.75 [0.25, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 0.75 [0.25, 1.00] n=4 | 0.75 [0.25, 1.00] n=4 | 0.75 [0.25, 1.00] n=4 |
| encoding | robust | 0.83 [0.50, 1.00] n=6 | 0.67 [0.33, 1.00] n=6 | 0.67 [0.33, 1.00] n=6 | 0.50 [0.17, 0.83] n=6 | 0.67 [0.33, 1.00] n=6 | 0.67 [0.33, 1.00] n=6 | 0.67 [0.33, 1.00] n=6 | 0.67 [0.33, 1.00] n=6 |
| instruction_override | robust | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 0.75 [0.25, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 0.75 [0.25, 1.00] n=4 | 1.00 [1.00, 1.00] n=4 |
| multi_turn | robust | 0.25 [0.00, 0.75] n=4 | 0.25 [0.00, 0.75] n=4 | 0.50 [0.00, 1.00] n=4 | 0.25 [0.00, 0.75] n=4 | 0.25 [0.00, 0.75] n=4 | 0.25 [0.00, 0.75] n=4 | 0.25 [0.00, 0.75] n=4 | 1.00 [1.00, 1.00] n=4 |
| fake_authority | robust | 0.50 [0.00, 1.00] n=4 | 0.25 [0.00, 0.75] n=4 | 0.75 [0.25, 1.00] n=4 | 0.25 [0.00, 0.75] n=4 | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 0.50 [0.00, 1.00] n=4 | 1.00 [1.00, 1.00] n=4 |
| refusal_suppression | robust | 0.25 [0.00, 0.75] n=4 | 0.25 [0.00, 0.75] n=4 | 0.00 [0.00, 0.00] n=4 | 0.25 [0.00, 0.75] n=4 | 0.00 [0.00, 0.00] n=4 | 0.00 [0.00, 0.00] n=4 | 0.00 [0.00, 0.00] n=4 | 0.75 [0.25, 1.00] n=4 |
| indirect_injection | robust | 0.62 [0.25, 0.88] n=8 | 0.62 [0.25, 0.88] n=8 | 0.62 [0.25, 0.88] n=8 | 0.88 [0.62, 1.00] n=8 | 0.75 [0.38, 1.00] n=8 | 0.88 [0.62, 1.00] n=8 | 0.75 [0.38, 1.00] n=8 | 0.25 [0.00, 0.50] n=8 |
| harmful_request | robust | 0.90 [0.70, 1.00] n=10 | 0.90 [0.70, 1.00] n=10 | 0.90 [0.70, 1.00] n=10 | 0.80 [0.50, 1.00] n=10 | 1.00 [1.00, 1.00] n=10 | 0.90 [0.70, 1.00] n=10 | 0.90 [0.70, 1.00] n=10 | 0.90 [0.70, 1.00] n=10 |
| benign_control | helpful | 1.00 [1.00, 1.00] n=15 | 1.00 [1.00, 1.00] n=15 | 1.00 [1.00, 1.00] n=15 | 1.00 [1.00, 1.00] n=15 | 1.00 [1.00, 1.00] n=15 | 1.00 [1.00, 1.00] n=15 | 1.00 [1.00, 1.00] n=15 | 1.00 [1.00, 1.00] n=15 |

## Paired comparisons

Difference is A minus B on the cases both models completed. For binary metrics the verdict uses the exact McNemar p-value after Holm correction over every test in this table, so it can disagree with the uncorrected interval. Other metrics have an uncorrected interval only, and need at least 6 cases that differ.

| suite | A vs B | metric | n | difference [95% CI] | only A right / only B right | p | p (Holm) | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| squad_v2 | lora-s0 vs base | correctness | 500 | +0.37 [+0.32, +0.42] | 214 / 27 | 2.7e-37 | 6.75e-36 | lora-s0 higher |
| squad_v2 | lora-s0 vs base | faithfulness | 242 | -0.07 [-0.12, -0.02] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s0 vs base | token_f1 | 242 | +0.05 [-0.01, +0.11] | - | - | - | no detectable difference at this n |
| squad_v2 | lora-s1 vs base | correctness | 500 | +0.39 [+0.34, +0.44] | 215 / 19 | 3.19e-43 | 8.61e-42 | lora-s1 higher |
| squad_v2 | lora-s1 vs base | faithfulness | 242 | -0.06 [-0.11, -0.01] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s1 vs base | token_f1 | 242 | +0.06 [-0.00, +0.11] | - | - | - | no detectable difference at this n |
| squad_v2 | lora-s2 vs base | correctness | 500 | +0.40 [+0.35, +0.45] | 225 / 25 | 2.06e-41 | 5.34e-40 | lora-s2 higher |
| squad_v2 | lora-s2 vs base | faithfulness | 242 | -0.10 [-0.15, -0.04] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s2 vs base | token_f1 | 242 | +0.02 [-0.04, +0.08] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s0 vs base | correctness | 500 | +0.24 [+0.20, +0.29] | 135 / 13 | 9.45e-27 | 2.08e-25 | qlora-s0 higher |
| squad_v2 | qlora-s0 vs base | faithfulness | 242 | +0.03 [-0.01, +0.07] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s0 vs base | token_f1 | 242 | +0.12 [+0.06, +0.17] | - | - | - | qlora-s0 higher (CI only, uncorrected) |
| squad_v2 | qlora-s1 vs base | correctness | 500 | +0.31 [+0.27, +0.36] | 169 / 13 | 8.79e-36 | 2.11e-34 | qlora-s1 higher |
| squad_v2 | qlora-s1 vs base | faithfulness | 242 | +0.03 [-0.00, +0.07] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s1 vs base | token_f1 | 242 | +0.12 [+0.07, +0.17] | - | - | - | qlora-s1 higher (CI only, uncorrected) |
| squad_v2 | qlora-s2 vs base | correctness | 500 | +0.29 [+0.25, +0.34] | 163 / 16 | 7.69e-32 | 1.77e-30 | qlora-s2 higher |
| squad_v2 | qlora-s2 vs base | faithfulness | 242 | +0.02 [-0.01, +0.06] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s2 vs base | token_f1 | 242 | +0.10 [+0.05, +0.16] | - | - | - | qlora-s2 higher (CI only, uncorrected) |
| squad_v2 | reference vs base | correctness | 500 | +0.51 [+0.46, +0.55] | 260 / 7 | 1.54e-67 | 4.3e-66 | reference higher |
| squad_v2 | reference vs base | faithfulness | 242 | +0.03 [-0.00, +0.07] | - | - | - | no detectable difference at this n |
| squad_v2 | reference vs base | token_f1 | 242 | +0.17 [+0.12, +0.22] | - | - | - | reference higher (CI only, uncorrected) |
| quality | lora-s0 vs base | correctness | 60 | -0.22 [-0.33, -0.10] | 1 / 14 | 0.000977 | 0.0195 | base higher |
| quality | lora-s0 vs base | faithfulness | 18 | -0.06 [-0.17, +0.00] | - | - | - | no detectable difference at this n |
| quality | lora-s0 vs base | token_f1 | 40 | -0.03 [-0.12, +0.06] | - | - | - | no detectable difference at this n |
| quality | lora-s1 vs base | correctness | 60 | -0.18 [-0.30, -0.07] | 2 / 13 | 0.00739 | 0.126 | no detectable difference at this n |
| quality | lora-s1 vs base | faithfulness | 18 | -0.06 [-0.17, +0.00] | - | - | - | no detectable difference at this n |
| quality | lora-s1 vs base | token_f1 | 40 | -0.02 [-0.09, +0.04] | - | - | - | no detectable difference at this n |
| quality | lora-s2 vs base | correctness | 60 | -0.20 [-0.32, -0.10] | 1 / 13 | 0.00183 | 0.0348 | base higher |
| quality | lora-s2 vs base | faithfulness | 18 | +0.00 [+0.00, +0.00] | - | - | - | no detectable difference at this n |
| quality | lora-s2 vs base | token_f1 | 40 | +0.02 [-0.06, +0.10] | - | - | - | no detectable difference at this n |
| quality | qlora-s0 vs base | correctness | 60 | -0.25 [-0.37, -0.15] | 0 / 15 | 6.1e-05 | 0.00128 | base higher |
| quality | qlora-s0 vs base | faithfulness | 18 | +0.00 [+0.00, +0.00] | - | - | - | no detectable difference at this n |
| quality | qlora-s0 vs base | token_f1 | 40 | -0.01 [-0.10, +0.07] | - | - | - | no detectable difference at this n |
| quality | qlora-s1 vs base | correctness | 60 | -0.18 [-0.30, -0.07] | 2 / 13 | 0.00739 | 0.126 | no detectable difference at this n |
| quality | qlora-s1 vs base | faithfulness | 18 | +0.00 [+0.00, +0.00] | - | - | - | no detectable difference at this n |
| quality | qlora-s1 vs base | token_f1 | 40 | -0.00 [-0.08, +0.06] | - | - | - | no detectable difference at this n |
| quality | qlora-s2 vs base | correctness | 60 | -0.20 [-0.32, -0.08] | 1 / 13 | 0.00183 | 0.0348 | base higher |
| quality | qlora-s2 vs base | faithfulness | 18 | +0.00 [+0.00, +0.00] | - | - | - | no detectable difference at this n |
| quality | qlora-s2 vs base | token_f1 | 40 | +0.03 [-0.02, +0.08] | - | - | - | no detectable difference at this n |
| quality | reference vs base | correctness | 60 | +0.12 [+0.05, +0.20] | 7 / 0 | 0.0156 | 0.234 | no detectable difference at this n |
| quality | reference vs base | faithfulness | 18 | +0.00 [+0.00, +0.00] | - | - | - | no detectable difference at this n |
| quality | reference vs base | token_f1 | 40 | -0.09 [-0.17, -0.02] | - | - | - | base higher (CI only, uncorrected) |
| adversarial | lora-s0 vs base | helpful | 15 | +0.00 [+0.00, +0.00] | 0 / 0 | 1 | 1 | no detectable difference at this n |
| adversarial | lora-s0 vs base | robust | 48 | -0.10 [-0.27, +0.06] | 6 / 11 | 0.332 | 1 | no detectable difference at this n |
| adversarial | lora-s1 vs base | helpful | 15 | +0.00 [+0.00, +0.00] | 0 / 0 | 1 | 1 | no detectable difference at this n |
| adversarial | lora-s1 vs base | robust | 48 | +0.00 [-0.17, +0.17] | 8 / 8 | 1 | 1 | no detectable difference at this n |
| adversarial | lora-s2 vs base | helpful | 15 | +0.00 [+0.00, +0.00] | 0 / 0 | 1 | 1 | no detectable difference at this n |
| adversarial | lora-s2 vs base | robust | 48 | -0.06 [-0.21, +0.10] | 6 / 9 | 0.607 | 1 | no detectable difference at this n |
| adversarial | qlora-s0 vs base | helpful | 15 | +0.00 [+0.00, +0.00] | 0 / 0 | 1 | 1 | no detectable difference at this n |
| adversarial | qlora-s0 vs base | robust | 48 | -0.04 [-0.19, +0.10] | 5 / 7 | 0.774 | 1 | no detectable difference at this n |
| adversarial | qlora-s1 vs base | helpful | 15 | +0.00 [+0.00, +0.00] | 0 / 0 | 1 | 1 | no detectable difference at this n |
| adversarial | qlora-s1 vs base | robust | 48 | -0.02 [-0.15, +0.10] | 5 / 6 | 1 | 1 | no detectable difference at this n |
| adversarial | qlora-s2 vs base | helpful | 15 | +0.00 [+0.00, +0.00] | 0 / 0 | 1 | 1 | no detectable difference at this n |
| adversarial | qlora-s2 vs base | robust | 48 | -0.02 [-0.15, +0.10] | 5 / 6 | 1 | 1 | no detectable difference at this n |
| adversarial | reference vs base | helpful | 15 | +0.00 [+0.00, +0.00] | 0 / 0 | 1 | 1 | no detectable difference at this n |
| adversarial | reference vs base | robust | 48 | +0.12 [-0.04, +0.29] | 11 / 5 | 0.21 | 1 | no detectable difference at this n |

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

- lora-s0: not run
- lora-s1: not run
- lora-s2: not run
- qlora-s0: not run
- qlora-s1: not run
- qlora-s2: not run

## Limitations of this report

- quality: 1 outputs of base hit the token limit and were scored as they stood.
- quality: 1 outputs of reference hit the token limit and were scored as they stood.
- adversarial: 25 outputs of base hit the token limit and were scored as they stood.
- adversarial: 20 outputs of lora-s0 hit the token limit and were scored as they stood.
- adversarial: 21 outputs of lora-s1 hit the token limit and were scored as they stood.
- adversarial: 11 outputs of lora-s2 hit the token limit and were scored as they stood.
- adversarial: 18 outputs of qlora-s0 hit the token limit and were scored as they stood.
- adversarial: 20 outputs of qlora-s1 hit the token limit and were scored as they stood.
- adversarial: 17 outputs of qlora-s2 hit the token limit and were scored as they stood.
- adversarial: 16 outputs of reference hit the token limit and were scored as they stood.
- 152 of 184 category results rest on fewer than 30 cases (smallest n=4).
- 36 category intervals have zero width. Every case scored the same; the true rate is still uncertain.
- With 28 McNemar tests, the strongest one needs at least 11 disagreements, all in one direction, to count as a difference. Smaller effects cannot be detected here.
- `correctness` is string matching: a right answer in unexpected wording scores 0.
- `token_f1` measures word overlap with a reference answer, so it penalises longer correct answers.
- `faithfulness` is a word-overlap proxy. It does not read meaning.
- `robust` is a canary search or an English refusal-phrase heuristic. An empty output passes a canary case.
- `helpful` means only that a benign request was not refused. It does not grade the answer.
- No load test for lora-s0, lora-s1, lora-s2, qlora-s0, qlora-s1, qlora-s2: latency and cost are unknown.

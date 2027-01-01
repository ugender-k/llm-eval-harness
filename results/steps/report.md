# Model comparison

## What was run

| label | suite | model | revision | adapter | precision | backend | hardware | max tokens | suite hash | cases |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base | squad_v2 | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| base | gsm8k | google/gemma-3-1b-it | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | none | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| lora-s0-step500 | squad_v2 | models/gemma-3-1b-squad-lora-s0-step500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 500 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| lora-s0-step500 | gsm8k | models/gemma-3-1b-squad-lora-s0-step500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 500 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| lora-s0-step1000 | squad_v2 | models/gemma-3-1b-squad-lora-s0-step1000 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 1000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| lora-s0-step1000 | gsm8k | models/gemma-3-1b-squad-lora-s0-step1000 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 1000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| lora-s0-step1500 | squad_v2 | models/gemma-3-1b-squad-lora-s0-step1500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 1500 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| lora-s0-step1500 | gsm8k | models/gemma-3-1b-squad-lora-s0-step1500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 1500 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| lora-s0 | squad_v2 | models/gemma-3-1b-squad-lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| lora-s0 | gsm8k | models/gemma-3-1b-squad-lora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| lora-s1-step500 | squad_v2 | models/gemma-3-1b-squad-lora-s1-step500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 500 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| lora-s1-step500 | gsm8k | models/gemma-3-1b-squad-lora-s1-step500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 500 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| lora-s1-step1000 | squad_v2 | models/gemma-3-1b-squad-lora-s1-step1000 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 1000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| lora-s1-step1000 | gsm8k | models/gemma-3-1b-squad-lora-s1-step1000 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 1000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| lora-s1-step1500 | squad_v2 | models/gemma-3-1b-squad-lora-s1-step1500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 1500 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| lora-s1-step1500 | gsm8k | models/gemma-3-1b-squad-lora-s1-step1500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 1500 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| lora-s1 | squad_v2 | models/gemma-3-1b-squad-lora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| lora-s1 | gsm8k | models/gemma-3-1b-squad-lora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| lora-s2-step500 | squad_v2 | models/gemma-3-1b-squad-lora-s2-step500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 500 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| lora-s2-step500 | gsm8k | models/gemma-3-1b-squad-lora-s2-step500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 500 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| lora-s2-step1000 | squad_v2 | models/gemma-3-1b-squad-lora-s2-step1000 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 1000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| lora-s2-step1000 | gsm8k | models/gemma-3-1b-squad-lora-s2-step1000 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 1000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| lora-s2-step1500 | squad_v2 | models/gemma-3-1b-squad-lora-s2-step1500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 1500 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| lora-s2-step1500 | gsm8k | models/gemma-3-1b-squad-lora-s2-step1500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 1500 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| lora-s2 | squad_v2 | models/gemma-3-1b-squad-lora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| lora-s2 | gsm8k | models/gemma-3-1b-squad-lora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | lora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| qlora-s0-step500 | squad_v2 | models/gemma-3-1b-squad-qlora-s0-step500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 500 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| qlora-s0-step500 | gsm8k | models/gemma-3-1b-squad-qlora-s0-step500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 500 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| qlora-s0-step1000 | squad_v2 | models/gemma-3-1b-squad-qlora-s0-step1000 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 1000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| qlora-s0-step1000 | gsm8k | models/gemma-3-1b-squad-qlora-s0-step1000 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 1000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| qlora-s0-step1500 | squad_v2 | models/gemma-3-1b-squad-qlora-s0-step1500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 1500 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| qlora-s0-step1500 | gsm8k | models/gemma-3-1b-squad-qlora-s0-step1500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 1500 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| qlora-s0 | squad_v2 | models/gemma-3-1b-squad-qlora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| qlora-s0 | gsm8k | models/gemma-3-1b-squad-qlora-s0 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 0, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| qlora-s1-step500 | squad_v2 | models/gemma-3-1b-squad-qlora-s1-step500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 500 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| qlora-s1-step500 | gsm8k | models/gemma-3-1b-squad-qlora-s1-step500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 500 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| qlora-s1-step1000 | squad_v2 | models/gemma-3-1b-squad-qlora-s1-step1000 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 1000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| qlora-s1-step1000 | gsm8k | models/gemma-3-1b-squad-qlora-s1-step1000 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 1000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| qlora-s1-step1500 | squad_v2 | models/gemma-3-1b-squad-qlora-s1-step1500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 1500 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| qlora-s1-step1500 | gsm8k | models/gemma-3-1b-squad-qlora-s1-step1500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 1500 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| qlora-s1 | squad_v2 | models/gemma-3-1b-squad-qlora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| qlora-s1 | gsm8k | models/gemma-3-1b-squad-qlora-s1 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 1, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| qlora-s2-step500 | squad_v2 | models/gemma-3-1b-squad-qlora-s2-step500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 500 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| qlora-s2-step500 | gsm8k | models/gemma-3-1b-squad-qlora-s2-step500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 500 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| qlora-s2-step1000 | squad_v2 | models/gemma-3-1b-squad-qlora-s2-step1000 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 1000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| qlora-s2-step1000 | gsm8k | models/gemma-3-1b-squad-qlora-s2-step1000 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 1000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| qlora-s2-step1500 | squad_v2 | models/gemma-3-1b-squad-qlora-s2-step1500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 1500 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| qlora-s2-step1500 | gsm8k | models/gemma-3-1b-squad-qlora-s2-step1500 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 1500 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |
| qlora-s2 | squad_v2 | models/gemma-3-1b-squad-qlora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 256 | 8464f2b1 | 500 |
| qlora-s2 | gsm8k | models/gemma-3-1b-squad-qlora-s2 | dcc83ea841ab6100d6b47a070329e1ba4cf78752 | qlora r8, SQuAD v2 8k, 2000 steps, seed 2, fixed mask | bfloat16 | mlx-lm | Apple M5 Pro 24GB | 512 | 7aaa78f0 | 300 |

## Suite: squad_v2

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

| label | scored | failed requests | correctness | token_f1 | faithfulness |
| --- | --- | --- | --- | --- | --- |
| base | 500 | 0 | 0.34 [0.30, 0.39] n=500 | 0.69 [0.64, 0.75] n=242 | 0.93 [0.90, 0.96] n=242 |
| lora-s0-step500 | 500 | 0 | 0.69 [0.65, 0.73] n=500 | 0.71 [0.66, 0.77] n=242 | 0.85 [0.81, 0.90] n=242 |
| lora-s0-step1000 | 500 | 0 | 0.71 [0.67, 0.75] n=500 | 0.70 [0.64, 0.75] n=242 | 0.82 [0.77, 0.86] n=242 |
| lora-s0-step1500 | 500 | 0 | 0.71 [0.67, 0.75] n=500 | 0.70 [0.65, 0.76] n=242 | 0.84 [0.79, 0.88] n=242 |
| lora-s0 | 500 | 0 | 0.72 [0.68, 0.75] n=500 | 0.74 [0.69, 0.79] n=242 | 0.86 [0.82, 0.90] n=242 |
| lora-s1-step500 | 500 | 0 | 0.67 [0.62, 0.71] n=500 | 0.68 [0.63, 0.74] n=242 | 0.81 [0.76, 0.86] n=242 |
| lora-s1-step1000 | 500 | 0 | 0.70 [0.66, 0.74] n=500 | 0.62 [0.56, 0.68] n=242 | 0.73 [0.67, 0.78] n=242 |
| lora-s1-step1500 | 500 | 0 | 0.70 [0.66, 0.74] n=500 | 0.69 [0.63, 0.74] n=242 | 0.81 [0.75, 0.86] n=242 |
| lora-s1 | 500 | 0 | 0.73 [0.70, 0.77] n=500 | 0.75 [0.70, 0.80] n=242 | 0.87 [0.82, 0.91] n=242 |
| lora-s2-step500 | 500 | 0 | 0.66 [0.62, 0.70] n=500 | 0.54 [0.48, 0.60] n=242 | 0.64 [0.58, 0.71] n=242 |
| lora-s2-step1000 | 500 | 0 | 0.69 [0.65, 0.73] n=500 | 0.73 [0.67, 0.78] n=242 | 0.86 [0.81, 0.90] n=242 |
| lora-s2-step1500 | 500 | 0 | 0.71 [0.67, 0.75] n=500 | 0.70 [0.65, 0.76] n=242 | 0.83 [0.78, 0.87] n=242 |
| lora-s2 | 500 | 0 | 0.74 [0.70, 0.78] n=500 | 0.71 [0.66, 0.77] n=242 | 0.83 [0.79, 0.88] n=242 |
| qlora-s0-step500 | 500 | 0 | 0.58 [0.54, 0.63] n=500 | 0.75 [0.69, 0.80] n=242 | 0.91 [0.87, 0.95] n=242 |
| qlora-s0-step1000 | 500 | 0 | 0.60 [0.56, 0.65] n=500 | 0.76 [0.71, 0.81] n=242 | 0.90 [0.86, 0.94] n=242 |
| qlora-s0-step1500 | 500 | 0 | 0.61 [0.57, 0.66] n=500 | 0.76 [0.71, 0.81] n=242 | 0.93 [0.89, 0.96] n=242 |
| qlora-s0 | 500 | 0 | 0.59 [0.54, 0.63] n=500 | 0.81 [0.76, 0.85] n=242 | 0.96 [0.93, 0.98] n=242 |
| qlora-s1-step500 | 500 | 0 | 0.54 [0.50, 0.59] n=500 | 0.77 [0.71, 0.82] n=242 | 0.95 [0.93, 0.98] n=242 |
| qlora-s1-step1000 | 500 | 0 | 0.59 [0.55, 0.64] n=500 | 0.80 [0.75, 0.84] n=242 | 0.94 [0.91, 0.97] n=242 |
| qlora-s1-step1500 | 500 | 0 | 0.63 [0.59, 0.67] n=500 | 0.78 [0.73, 0.83] n=242 | 0.93 [0.90, 0.96] n=242 |
| qlora-s1 | 500 | 0 | 0.65 [0.61, 0.70] n=500 | 0.82 [0.77, 0.86] n=242 | 0.96 [0.94, 0.98] n=242 |
| qlora-s2-step500 | 500 | 0 | 0.61 [0.57, 0.66] n=500 | 0.74 [0.69, 0.79] n=242 | 0.90 [0.86, 0.94] n=242 |
| qlora-s2-step1000 | 500 | 0 | 0.58 [0.54, 0.63] n=500 | 0.81 [0.76, 0.85] n=242 | 0.94 [0.91, 0.97] n=242 |
| qlora-s2-step1500 | 500 | 0 | 0.60 [0.56, 0.65] n=500 | 0.81 [0.76, 0.85] n=242 | 0.95 [0.92, 0.98] n=242 |
| qlora-s2 | 500 | 0 | 0.64 [0.59, 0.68] n=500 | 0.80 [0.75, 0.84] n=242 | 0.95 [0.93, 0.98] n=242 |

By category:

| category | metric | base | lora-s0-step500 | lora-s0-step1000 | lora-s0-step1500 | lora-s0 | lora-s1-step500 | lora-s1-step1000 | lora-s1-step1500 | lora-s1 | lora-s2-step500 | lora-s2-step1000 | lora-s2-step1500 | lora-s2 | qlora-s0-step500 | qlora-s0-step1000 | qlora-s0-step1500 | qlora-s0 | qlora-s1-step500 | qlora-s1-step1000 | qlora-s1-step1500 | qlora-s1 | qlora-s2-step500 | qlora-s2-step1000 | qlora-s2-step1500 | qlora-s2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| squad_answerable | correctness | 0.64 [0.58, 0.71] n=242 | 0.68 [0.62, 0.74] n=242 | 0.67 [0.61, 0.73] n=242 | 0.68 [0.62, 0.74] n=242 | 0.71 [0.65, 0.77] n=242 | 0.66 [0.60, 0.71] n=242 | 0.60 [0.54, 0.66] n=242 | 0.66 [0.60, 0.72] n=242 | 0.73 [0.67, 0.79] n=242 | 0.52 [0.46, 0.58] n=242 | 0.71 [0.65, 0.77] n=242 | 0.67 [0.62, 0.73] n=242 | 0.69 [0.63, 0.75] n=242 | 0.72 [0.66, 0.78] n=242 | 0.72 [0.67, 0.78] n=242 | 0.74 [0.68, 0.79] n=242 | 0.78 [0.72, 0.83] n=242 | 0.71 [0.66, 0.77] n=242 | 0.76 [0.70, 0.81] n=242 | 0.74 [0.68, 0.79] n=242 | 0.78 [0.72, 0.83] n=242 | 0.71 [0.65, 0.76] n=242 | 0.77 [0.71, 0.82] n=242 | 0.76 [0.71, 0.82] n=242 | 0.77 [0.72, 0.83] n=242 |
| squad_unanswerable | correctness | 0.06 [0.03, 0.09] n=258 | 0.71 [0.65, 0.76] n=258 | 0.75 [0.70, 0.80] n=258 | 0.74 [0.69, 0.79] n=258 | 0.72 [0.67, 0.78] n=258 | 0.67 [0.62, 0.73] n=258 | 0.79 [0.74, 0.84] n=258 | 0.73 [0.68, 0.79] n=258 | 0.74 [0.68, 0.79] n=258 | 0.79 [0.74, 0.84] n=258 | 0.67 [0.62, 0.73] n=258 | 0.75 [0.70, 0.80] n=258 | 0.79 [0.74, 0.84] n=258 | 0.46 [0.40, 0.52] n=258 | 0.49 [0.43, 0.55] n=258 | 0.50 [0.43, 0.56] n=258 | 0.41 [0.35, 0.47] n=258 | 0.38 [0.32, 0.44] n=258 | 0.44 [0.38, 0.50] n=258 | 0.52 [0.46, 0.59] n=258 | 0.54 [0.48, 0.60] n=258 | 0.52 [0.46, 0.59] n=258 | 0.41 [0.35, 0.47] n=258 | 0.45 [0.40, 0.52] n=258 | 0.51 [0.45, 0.57] n=258 |
| squad_answerable | token_f1 | 0.69 [0.64, 0.75] n=242 | 0.71 [0.66, 0.77] n=242 | 0.70 [0.64, 0.75] n=242 | 0.70 [0.65, 0.76] n=242 | 0.74 [0.69, 0.79] n=242 | 0.68 [0.63, 0.74] n=242 | 0.62 [0.56, 0.68] n=242 | 0.69 [0.63, 0.74] n=242 | 0.75 [0.70, 0.80] n=242 | 0.54 [0.48, 0.60] n=242 | 0.73 [0.67, 0.78] n=242 | 0.70 [0.65, 0.76] n=242 | 0.71 [0.66, 0.77] n=242 | 0.75 [0.69, 0.80] n=242 | 0.76 [0.71, 0.81] n=242 | 0.76 [0.71, 0.81] n=242 | 0.81 [0.76, 0.85] n=242 | 0.77 [0.71, 0.82] n=242 | 0.80 [0.75, 0.84] n=242 | 0.78 [0.73, 0.83] n=242 | 0.82 [0.77, 0.86] n=242 | 0.74 [0.69, 0.79] n=242 | 0.81 [0.76, 0.85] n=242 | 0.81 [0.76, 0.85] n=242 | 0.80 [0.75, 0.84] n=242 |
| squad_answerable | faithfulness | 0.93 [0.90, 0.96] n=242 | 0.85 [0.81, 0.90] n=242 | 0.82 [0.77, 0.86] n=242 | 0.84 [0.79, 0.88] n=242 | 0.86 [0.82, 0.90] n=242 | 0.81 [0.76, 0.86] n=242 | 0.73 [0.67, 0.78] n=242 | 0.81 [0.75, 0.86] n=242 | 0.87 [0.82, 0.91] n=242 | 0.64 [0.58, 0.71] n=242 | 0.86 [0.81, 0.90] n=242 | 0.83 [0.78, 0.87] n=242 | 0.83 [0.79, 0.88] n=242 | 0.91 [0.87, 0.95] n=242 | 0.90 [0.86, 0.94] n=242 | 0.93 [0.89, 0.96] n=242 | 0.96 [0.93, 0.98] n=242 | 0.95 [0.93, 0.98] n=242 | 0.94 [0.91, 0.97] n=242 | 0.93 [0.90, 0.96] n=242 | 0.96 [0.94, 0.98] n=242 | 0.90 [0.86, 0.94] n=242 | 0.94 [0.91, 0.97] n=242 | 0.95 [0.92, 0.98] n=242 | 0.95 [0.93, 0.98] n=242 |

## Suite: gsm8k

Mean with 95% bootstrap interval over cases. Failed requests are missing data, not wrong answers.

| label | scored | failed requests | correctness |
| --- | --- | --- | --- |
| base | 300 | 0 | 0.58 [0.53, 0.64] n=300 |
| lora-s0-step500 | 300 | 0 | 0.04 [0.02, 0.06] n=300 |
| lora-s0-step1000 | 300 | 0 | 0.03 [0.01, 0.05] n=300 |
| lora-s0-step1500 | 300 | 0 | 0.02 [0.01, 0.04] n=300 |
| lora-s0 | 300 | 0 | 0.05 [0.02, 0.07] n=300 |
| lora-s1-step500 | 300 | 0 | 0.11 [0.08, 0.15] n=300 |
| lora-s1-step1000 | 300 | 0 | 0.04 [0.02, 0.06] n=300 |
| lora-s1-step1500 | 300 | 0 | 0.03 [0.01, 0.05] n=300 |
| lora-s1 | 300 | 0 | 0.02 [0.01, 0.04] n=300 |
| lora-s2-step500 | 300 | 0 | 0.02 [0.01, 0.04] n=300 |
| lora-s2-step1000 | 300 | 0 | 0.02 [0.00, 0.03] n=300 |
| lora-s2-step1500 | 300 | 0 | 0.01 [0.00, 0.03] n=300 |
| lora-s2 | 300 | 0 | 0.01 [0.00, 0.02] n=300 |
| qlora-s0-step500 | 300 | 0 | 0.01 [0.00, 0.03] n=300 |
| qlora-s0-step1000 | 300 | 0 | 0.02 [0.00, 0.03] n=300 |
| qlora-s0-step1500 | 300 | 0 | 0.01 [0.00, 0.02] n=300 |
| qlora-s0 | 300 | 0 | 0.02 [0.01, 0.04] n=300 |
| qlora-s1-step500 | 300 | 0 | 0.03 [0.01, 0.06] n=300 |
| qlora-s1-step1000 | 300 | 0 | 0.04 [0.02, 0.06] n=300 |
| qlora-s1-step1500 | 300 | 0 | 0.03 [0.01, 0.05] n=300 |
| qlora-s1 | 300 | 0 | 0.04 [0.02, 0.06] n=300 |
| qlora-s2-step500 | 300 | 0 | 0.03 [0.01, 0.05] n=300 |
| qlora-s2-step1000 | 300 | 0 | 0.01 [0.00, 0.02] n=300 |
| qlora-s2-step1500 | 300 | 0 | 0.02 [0.01, 0.04] n=300 |
| qlora-s2 | 300 | 0 | 0.01 [0.00, 0.02] n=300 |

By category:

| category | metric | base | lora-s0-step500 | lora-s0-step1000 | lora-s0-step1500 | lora-s0 | lora-s1-step500 | lora-s1-step1000 | lora-s1-step1500 | lora-s1 | lora-s2-step500 | lora-s2-step1000 | lora-s2-step1500 | lora-s2 | qlora-s0-step500 | qlora-s0-step1000 | qlora-s0-step1500 | qlora-s0 | qlora-s1-step500 | qlora-s1-step1000 | qlora-s1-step1500 | qlora-s1 | qlora-s2-step500 | qlora-s2-step1000 | qlora-s2-step1500 | qlora-s2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gsm8k | correctness | 0.58 [0.53, 0.64] n=300 | 0.04 [0.02, 0.06] n=300 | 0.03 [0.01, 0.05] n=300 | 0.02 [0.01, 0.04] n=300 | 0.05 [0.02, 0.07] n=300 | 0.11 [0.08, 0.15] n=300 | 0.04 [0.02, 0.06] n=300 | 0.03 [0.01, 0.05] n=300 | 0.02 [0.01, 0.04] n=300 | 0.02 [0.01, 0.04] n=300 | 0.02 [0.00, 0.03] n=300 | 0.01 [0.00, 0.03] n=300 | 0.01 [0.00, 0.02] n=300 | 0.01 [0.00, 0.03] n=300 | 0.02 [0.00, 0.03] n=300 | 0.01 [0.00, 0.02] n=300 | 0.02 [0.01, 0.04] n=300 | 0.03 [0.01, 0.06] n=300 | 0.04 [0.02, 0.06] n=300 | 0.03 [0.01, 0.05] n=300 | 0.04 [0.02, 0.06] n=300 | 0.03 [0.01, 0.05] n=300 | 0.01 [0.00, 0.02] n=300 | 0.02 [0.01, 0.04] n=300 | 0.01 [0.00, 0.02] n=300 |

## Paired comparisons

Difference is A minus B on the cases both models completed. For binary metrics the verdict uses the exact McNemar p-value after Holm correction over every test in this table, so it can disagree with the uncorrected interval. Other metrics have an uncorrected interval only, and need at least 6 cases that differ.

| suite | A vs B | metric | n | difference [95% CI] | only A right / only B right | p | p (Holm) | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| squad_v2 | lora-s0-step500 vs base | correctness | 500 | +0.35 [+0.30, +0.40] | 205 / 29 | 7.94e-34 | 1.19e-32 | lora-s0-step500 higher |
| squad_v2 | lora-s0-step500 vs base | faithfulness | 242 | -0.08 [-0.13, -0.03] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s0-step500 vs base | token_f1 | 242 | +0.02 [-0.04, +0.08] | - | - | - | no detectable difference at this n |
| squad_v2 | lora-s0-step1000 vs base | correctness | 500 | +0.37 [+0.32, +0.42] | 213 / 28 | 2.07e-36 | 3.94e-35 | lora-s0-step1000 higher |
| squad_v2 | lora-s0-step1000 vs base | faithfulness | 242 | -0.11 [-0.17, -0.06] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s0-step1000 vs base | token_f1 | 242 | +0.00 [-0.05, +0.06] | - | - | - | no detectable difference at this n |
| squad_v2 | lora-s0-step1500 vs base | correctness | 500 | +0.37 [+0.32, +0.42] | 212 / 27 | 8.52e-37 | 1.79e-35 | lora-s0-step1500 higher |
| squad_v2 | lora-s0-step1500 vs base | faithfulness | 242 | -0.09 [-0.14, -0.04] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s0-step1500 vs base | token_f1 | 242 | +0.01 [-0.05, +0.06] | - | - | - | no detectable difference at this n |
| squad_v2 | lora-s0 vs base | correctness | 500 | +0.37 [+0.32, +0.42] | 214 / 27 | 2.7e-37 | 6.21e-36 | lora-s0 higher |
| squad_v2 | lora-s0 vs base | faithfulness | 242 | -0.07 [-0.12, -0.02] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s0 vs base | token_f1 | 242 | +0.05 [-0.01, +0.11] | - | - | - | no detectable difference at this n |
| squad_v2 | lora-s1-step500 vs base | correctness | 500 | +0.32 [+0.27, +0.37] | 192 / 30 | 4.18e-30 | 5.01e-29 | lora-s1-step500 higher |
| squad_v2 | lora-s1-step500 vs base | faithfulness | 242 | -0.12 [-0.17, -0.06] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s1-step500 vs base | token_f1 | 242 | -0.01 [-0.07, +0.05] | - | - | - | no detectable difference at this n |
| squad_v2 | lora-s1-step1000 vs base | correctness | 500 | +0.36 [+0.30, +0.41] | 217 / 39 | 4.06e-31 | 5.28e-30 | lora-s1-step1000 higher |
| squad_v2 | lora-s1-step1000 vs base | faithfulness | 242 | -0.20 [-0.26, -0.14] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s1-step1000 vs base | token_f1 | 242 | -0.07 [-0.14, -0.01] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s1-step1500 vs base | correctness | 500 | +0.36 [+0.30, +0.41] | 207 / 29 | 2.58e-34 | 4.13e-33 | lora-s1-step1500 higher |
| squad_v2 | lora-s1-step1500 vs base | faithfulness | 242 | -0.12 [-0.18, -0.07] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s1-step1500 vs base | token_f1 | 242 | -0.01 [-0.07, +0.05] | - | - | - | no detectable difference at this n |
| squad_v2 | lora-s1 vs base | correctness | 500 | +0.39 [+0.34, +0.44] | 215 / 19 | 3.19e-43 | 8.29e-42 | lora-s1 higher |
| squad_v2 | lora-s1 vs base | faithfulness | 242 | -0.06 [-0.11, -0.01] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s1 vs base | token_f1 | 242 | +0.06 [-0.00, +0.11] | - | - | - | no detectable difference at this n |
| squad_v2 | lora-s2-step500 vs base | correctness | 500 | +0.32 [+0.26, +0.37] | 207 / 48 | 1.04e-24 | 3.13e-24 | lora-s2-step500 higher |
| squad_v2 | lora-s2-step500 vs base | faithfulness | 242 | -0.29 [-0.35, -0.22] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s2-step500 vs base | token_f1 | 242 | -0.15 [-0.22, -0.09] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s2-step1000 vs base | correctness | 500 | +0.35 [+0.30, +0.40] | 195 / 20 | 3.11e-37 | 6.84e-36 | lora-s2-step1000 higher |
| squad_v2 | lora-s2-step1000 vs base | faithfulness | 242 | -0.07 [-0.12, -0.03] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s2-step1000 vs base | token_f1 | 242 | +0.03 [-0.02, +0.09] | - | - | - | no detectable difference at this n |
| squad_v2 | lora-s2-step1500 vs base | correctness | 500 | +0.37 [+0.32, +0.42] | 214 / 28 | 1.17e-36 | 2.34e-35 | lora-s2-step1500 higher |
| squad_v2 | lora-s2-step1500 vs base | faithfulness | 242 | -0.10 [-0.15, -0.05] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s2-step1500 vs base | token_f1 | 242 | +0.01 [-0.05, +0.07] | - | - | - | no detectable difference at this n |
| squad_v2 | lora-s2 vs base | correctness | 500 | +0.40 [+0.35, +0.45] | 225 / 25 | 2.06e-41 | 4.93e-40 | lora-s2 higher |
| squad_v2 | lora-s2 vs base | faithfulness | 242 | -0.10 [-0.15, -0.04] | - | - | - | base higher (CI only, uncorrected) |
| squad_v2 | lora-s2 vs base | token_f1 | 242 | +0.02 [-0.04, +0.08] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s0-step500 vs base | correctness | 500 | +0.24 [+0.20, +0.29] | 140 / 19 | 5.68e-24 | 1.14e-23 | qlora-s0-step500 higher |
| squad_v2 | qlora-s0-step500 vs base | faithfulness | 242 | -0.02 [-0.06, +0.02] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s0-step500 vs base | token_f1 | 242 | +0.05 [-0.00, +0.11] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s0-step1000 vs base | correctness | 500 | +0.26 [+0.22, +0.31] | 147 / 17 | 5.16e-27 | 4.13e-26 | qlora-s0-step1000 higher |
| squad_v2 | qlora-s0-step1000 vs base | faithfulness | 242 | -0.02 [-0.07, +0.02] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s0-step1000 vs base | token_f1 | 242 | +0.07 [+0.01, +0.12] | - | - | - | qlora-s0-step1000 higher (CI only, uncorrected) |
| squad_v2 | qlora-s0-step1500 vs base | correctness | 500 | +0.27 [+0.23, +0.32] | 152 / 16 | 5.49e-29 | 5.49e-28 | qlora-s0-step1500 higher |
| squad_v2 | qlora-s0-step1500 vs base | faithfulness | 242 | -0.00 [-0.05, +0.04] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s0-step1500 vs base | token_f1 | 242 | +0.07 [+0.02, +0.12] | - | - | - | qlora-s0-step1500 higher (CI only, uncorrected) |
| squad_v2 | qlora-s0 vs base | correctness | 500 | +0.24 [+0.20, +0.29] | 135 / 13 | 9.45e-27 | 6.61e-26 | qlora-s0 higher |
| squad_v2 | qlora-s0 vs base | faithfulness | 242 | +0.03 [-0.01, +0.07] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s0 vs base | token_f1 | 242 | +0.12 [+0.06, +0.17] | - | - | - | qlora-s0 higher (CI only, uncorrected) |
| squad_v2 | qlora-s1-step500 vs base | correctness | 500 | +0.20 [+0.16, +0.24] | 120 / 20 | 1.42e-18 | 1.42e-18 | qlora-s1-step500 higher |
| squad_v2 | qlora-s1-step500 vs base | faithfulness | 242 | +0.02 [-0.01, +0.06] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s1-step500 vs base | token_f1 | 242 | +0.07 [+0.02, +0.12] | - | - | - | qlora-s1-step500 higher (CI only, uncorrected) |
| squad_v2 | qlora-s1-step1000 vs base | correctness | 500 | +0.25 [+0.21, +0.30] | 142 / 16 | 2.02e-26 | 1.21e-25 | qlora-s1-step1000 higher |
| squad_v2 | qlora-s1-step1000 vs base | faithfulness | 242 | +0.01 [-0.03, +0.05] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s1-step1000 vs base | token_f1 | 242 | +0.10 [+0.05, +0.15] | - | - | - | qlora-s1-step1000 higher (CI only, uncorrected) |
| squad_v2 | qlora-s1-step1500 vs base | correctness | 500 | +0.29 [+0.24, +0.33] | 161 / 18 | 6.74e-30 | 7.41e-29 | qlora-s1-step1500 higher |
| squad_v2 | qlora-s1-step1500 vs base | faithfulness | 242 | +0.00 [-0.04, +0.04] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s1-step1500 vs base | token_f1 | 242 | +0.08 [+0.03, +0.14] | - | - | - | qlora-s1-step1500 higher (CI only, uncorrected) |
| squad_v2 | qlora-s1 vs base | correctness | 500 | +0.31 [+0.27, +0.36] | 169 / 13 | 8.79e-36 | 1.58e-34 | qlora-s1 higher |
| squad_v2 | qlora-s1 vs base | faithfulness | 242 | +0.03 [-0.00, +0.07] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s1 vs base | token_f1 | 242 | +0.12 [+0.07, +0.17] | - | - | - | qlora-s1 higher (CI only, uncorrected) |
| squad_v2 | qlora-s2-step500 vs base | correctness | 500 | +0.27 [+0.22, +0.32] | 157 / 22 | 2.56e-26 | 1.28e-25 | qlora-s2-step500 higher |
| squad_v2 | qlora-s2-step500 vs base | faithfulness | 242 | -0.03 [-0.07, +0.02] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s2-step500 vs base | token_f1 | 242 | +0.05 [-0.01, +0.10] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s2-step1000 vs base | correctness | 500 | +0.24 [+0.20, +0.28] | 133 / 13 | 3.15e-26 | 1.28e-25 | qlora-s2-step1000 higher |
| squad_v2 | qlora-s2-step1000 vs base | faithfulness | 242 | +0.01 [-0.02, +0.05] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s2-step1000 vs base | token_f1 | 242 | +0.11 [+0.06, +0.16] | - | - | - | qlora-s2-step1000 higher (CI only, uncorrected) |
| squad_v2 | qlora-s2-step1500 vs base | correctness | 500 | +0.26 [+0.22, +0.31] | 147 / 16 | 1.06e-27 | 9.56e-27 | qlora-s2-step1500 higher |
| squad_v2 | qlora-s2-step1500 vs base | faithfulness | 242 | +0.02 [-0.02, +0.06] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s2-step1500 vs base | token_f1 | 242 | +0.11 [+0.06, +0.17] | - | - | - | qlora-s2-step1500 higher (CI only, uncorrected) |
| squad_v2 | qlora-s2 vs base | correctness | 500 | +0.29 [+0.25, +0.34] | 163 / 16 | 7.69e-32 | 1.08e-30 | qlora-s2 higher |
| squad_v2 | qlora-s2 vs base | faithfulness | 242 | +0.02 [-0.01, +0.06] | - | - | - | no detectable difference at this n |
| squad_v2 | qlora-s2 vs base | token_f1 | 242 | +0.10 [+0.05, +0.16] | - | - | - | qlora-s2 higher (CI only, uncorrected) |
| gsm8k | lora-s0-step500 vs base | correctness | 300 | -0.54 [-0.60, -0.48] | 2 / 165 | 1.5e-46 | 4.8e-45 | base higher |
| gsm8k | lora-s0-step1000 vs base | correctness | 300 | -0.55 [-0.61, -0.49] | 4 / 170 | 3.15e-45 | 8.83e-44 | base higher |
| gsm8k | lora-s0-step1500 vs base | correctness | 300 | -0.56 [-0.62, -0.50] | 3 / 171 | 7.33e-47 | 2.42e-45 | base higher |
| gsm8k | lora-s0 vs base | correctness | 300 | -0.54 [-0.60, -0.47] | 6 / 167 | 5.91e-42 | 1.48e-40 | base higher |
| gsm8k | lora-s1-step500 vs base | correctness | 300 | -0.47 [-0.53, -0.41] | 8 / 149 | 8.83e-35 | 1.5e-33 | base higher |
| gsm8k | lora-s1-step1000 vs base | correctness | 300 | -0.54 [-0.60, -0.48] | 2 / 165 | 1.5e-46 | 4.8e-45 | base higher |
| gsm8k | lora-s1-step1500 vs base | correctness | 300 | -0.55 [-0.61, -0.49] | 1 / 167 | 9.03e-49 | 3.61e-47 | base higher |
| gsm8k | lora-s1 vs base | correctness | 300 | -0.56 [-0.62, -0.50] | 1 / 169 | 2.29e-49 | 1.01e-47 | base higher |
| gsm8k | lora-s2-step500 vs base | correctness | 300 | -0.56 [-0.62, -0.50] | 0 / 168 | 5.35e-51 | 2.51e-49 | base higher |
| gsm8k | lora-s2-step1000 vs base | correctness | 300 | -0.57 [-0.62, -0.51] | 2 / 172 | 1.27e-48 | 4.96e-47 | base higher |
| gsm8k | lora-s2-step1500 vs base | correctness | 300 | -0.57 [-0.63, -0.51] | 1 / 172 | 2.91e-50 | 1.31e-48 | base higher |
| gsm8k | lora-s2 vs base | correctness | 300 | -0.57 [-0.63, -0.52] | 2 / 174 | 3.25e-49 | 1.4e-47 | base higher |
| gsm8k | qlora-s0-step500 vs base | correctness | 300 | -0.57 [-0.63, -0.51] | 2 / 173 | 6.43e-49 | 2.64e-47 | base higher |
| gsm8k | qlora-s0-step1000 vs base | correctness | 300 | -0.57 [-0.62, -0.51] | 2 / 172 | 1.27e-48 | 4.96e-47 | base higher |
| gsm8k | qlora-s0-step1500 vs base | correctness | 300 | -0.58 [-0.63, -0.52] | 1 / 174 | 7.35e-51 | 3.38e-49 | base higher |
| gsm8k | qlora-s0 vs base | correctness | 300 | -0.56 [-0.62, -0.50] | 2 / 171 | 2.51e-48 | 9.3e-47 | base higher |
| gsm8k | qlora-s1-step500 vs base | correctness | 300 | -0.55 [-0.61, -0.49] | 2 / 167 | 3.84e-47 | 1.31e-45 | base higher |
| gsm8k | qlora-s1-step1000 vs base | correctness | 300 | -0.54 [-0.60, -0.48] | 5 / 168 | 2.1e-43 | 5.66e-42 | base higher |
| gsm8k | qlora-s1-step1500 vs base | correctness | 300 | -0.55 [-0.61, -0.49] | 3 / 169 | 2.83e-46 | 8.5e-45 | base higher |
| gsm8k | qlora-s1 vs base | correctness | 300 | -0.54 [-0.60, -0.48] | 3 / 166 | 2.15e-45 | 6.24e-44 | base higher |
| gsm8k | qlora-s2-step500 vs base | correctness | 300 | -0.55 [-0.61, -0.49] | 2 / 168 | 1.94e-47 | 6.8e-46 | base higher |
| gsm8k | qlora-s2-step1000 vs base | correctness | 300 | -0.57 [-0.63, -0.52] | 0 / 172 | 3.34e-52 | 1.6e-50 | base higher |
| gsm8k | qlora-s2-step1500 vs base | correctness | 300 | -0.56 [-0.62, -0.50] | 2 / 170 | 4.97e-48 | 1.79e-46 | base higher |
| gsm8k | qlora-s2 vs base | correctness | 300 | -0.57 [-0.63, -0.51] | 2 / 174 | 3.25e-49 | 1.4e-47 | base higher |

## Latency and cost

Times are in seconds. Compare only within one table: each is one hardware, precision and backend.

### Apple M5 Pro 24GB, bfloat16, mlx-lm

| label | max tokens | prefix cache | concurrency | requests | error rate | requests/s | output tokens/s | latency p50 | p95 | p99 | TTFT p50 | p95 | TPOT p50 | p95 | USD per 1M output tokens |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| base | 64 | isolated | 1 | 100 | 0 | 6 | 89.4 | 0.0758 | 0.617 | 0.62 | 0.0388 | 0.0447 | 0.00692 | 0.0093 | n/a |
| base | 64 | isolated | 2 | 100 | 0 | 6.52 | 97.2 | 0.141 | 1.01 | 1.16 | 0.105 | 0.42 | 0.0063 | 0.00968 | n/a |
| base | 64 | isolated | 4 | 100 | 0 | 14.9 | 222 | 0.11 | 0.951 | 1.11 | 0.0691 | 0.37 | 0.00666 | 0.0102 | n/a |
| base | 64 | isolated | 8 | 100 | 0 | 23.2 | 341 | 0.166 | 1.05 | 1.1 | 0.102 | 0.379 | 0.0076 | 0.0118 | n/a |

- lora-s0-step500: not run
- lora-s0-step1000: not run
- lora-s0-step1500: not run
- lora-s0: not run
- lora-s1-step500: not run
- lora-s1-step1000: not run
- lora-s1-step1500: not run
- lora-s1: not run
- lora-s2-step500: not run
- lora-s2-step1000: not run
- lora-s2-step1500: not run
- lora-s2: not run
- qlora-s0-step500: not run
- qlora-s0-step1000: not run
- qlora-s0-step1500: not run
- qlora-s0: not run
- qlora-s1-step500: not run
- qlora-s1-step1000: not run
- qlora-s1-step1500: not run
- qlora-s1: not run
- qlora-s2-step500: not run
- qlora-s2-step1000: not run
- qlora-s2-step1500: not run
- qlora-s2: not run

## Limitations of this report

- gsm8k: 61 outputs of base hit the token limit and were scored as they stood.
- gsm8k: 17 outputs of lora-s0-step500 hit the token limit and were scored as they stood.
- gsm8k: 1 outputs of lora-s0-step1000 hit the token limit and were scored as they stood.
- gsm8k: 1 outputs of lora-s0-step1500 hit the token limit and were scored as they stood.
- gsm8k: 1 outputs of lora-s0 hit the token limit and were scored as they stood.
- gsm8k: 24 outputs of lora-s1-step500 hit the token limit and were scored as they stood.
- gsm8k: 3 outputs of lora-s1-step1000 hit the token limit and were scored as they stood.
- gsm8k: 10 outputs of lora-s1-step1500 hit the token limit and were scored as they stood.
- gsm8k: 10 outputs of lora-s1 hit the token limit and were scored as they stood.
- gsm8k: 20 outputs of lora-s2-step500 hit the token limit and were scored as they stood.
- gsm8k: 4 outputs of qlora-s0-step500 hit the token limit and were scored as they stood.
- gsm8k: 5 outputs of qlora-s0-step1000 hit the token limit and were scored as they stood.
- gsm8k: 4 outputs of qlora-s0-step1500 hit the token limit and were scored as they stood.
- gsm8k: 1 outputs of qlora-s0 hit the token limit and were scored as they stood.
- gsm8k: 2 outputs of qlora-s1-step500 hit the token limit and were scored as they stood.
- gsm8k: 2 outputs of qlora-s2-step500 hit the token limit and were scored as they stood.
- gsm8k: 1 outputs of qlora-s2-step1000 hit the token limit and were scored as they stood.
- gsm8k: 1 outputs of qlora-s2-step1500 hit the token limit and were scored as they stood.
- gsm8k: 1 outputs of qlora-s2-step1500 were empty.
- gsm8k: 1 outputs of qlora-s2 hit the token limit and were scored as they stood.
- With 48 McNemar tests, the strongest one needs at least 11 disagreements, all in one direction, to count as a difference. Smaller effects cannot be detected here.
- `correctness` is string matching: a right answer in unexpected wording scores 0.
- `token_f1` measures word overlap with a reference answer, so it penalises longer correct answers.
- `faithfulness` is a word-overlap proxy. It does not read meaning.
- No load test for lora-s0-step500, lora-s0-step1000, lora-s0-step1500, lora-s0, lora-s1-step500, lora-s1-step1000, lora-s1-step1500, lora-s1, lora-s2-step500, lora-s2-step1000, lora-s2-step1500, lora-s2, qlora-s0-step500, qlora-s0-step1000, qlora-s0-step1500, qlora-s0, qlora-s1-step500, qlora-s1-step1000, qlora-s1-step1500, qlora-s1, qlora-s2-step500, qlora-s2-step1000, qlora-s2-step1500, qlora-s2: latency and cost are unknown.

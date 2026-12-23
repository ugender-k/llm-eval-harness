# lora vs qlora across training seeds 0, 1, 2

Each list has one mean per seed. The difference is lora minus qlora, paired by seed, with a 95% t interval over seeds. Intervals are not corrected for the number of rows.

`token_f1` and `faithfulness` cover only cases whose answer is in the passage. `faithfulness` counts a wrong "Not stated" as 0, because those words are not in the passage: a lower value can mean more declining, not more invention.

| suite | group | metric | lora | qlora | difference [95% CI] |
| --- | --- | --- | --- | --- | --- |
| squad_v2 | all | correctness | 0.72 0.73 0.74 | 0.59 0.65 0.64 | +0.11 [+0.04, +0.17] |
| squad_v2 | squad_answerable | correctness | 0.71 0.73 0.69 | 0.78 0.78 0.77 | -0.06 [-0.10, -0.02] |
| squad_v2 | all | token_f1 | 0.74 0.75 0.71 | 0.81 0.82 0.80 | -0.07 [-0.10, -0.05] |
| squad_v2 | squad_answerable | token_f1 | 0.74 0.75 0.71 | 0.81 0.82 0.80 | -0.07 [-0.10, -0.05] |
| squad_v2 | all | faithfulness | 0.86 0.87 0.83 | 0.96 0.96 0.95 | -0.10 [-0.14, -0.07] |
| squad_v2 | squad_answerable | faithfulness | 0.86 0.87 0.83 | 0.96 0.96 0.95 | -0.10 [-0.14, -0.07] |
| squad_v2 | squad_unanswerable | correctness | 0.72 0.74 0.79 | 0.41 0.54 0.51 | +0.26 [+0.12, +0.41] |
| quality | all | correctness | 0.67 0.70 0.68 | 0.63 0.70 0.68 | +0.01 [-0.04, +0.06] |
| quality | grounded_qa | correctness | 0.94 0.94 1.00 | 0.94 0.94 1.00 | +0.00 [+0.00, +0.00] |
| quality | all | token_f1 | 0.61 0.62 0.66 | 0.63 0.64 0.67 | -0.01 [-0.03, -0.00] |
| quality | grounded_qa | token_f1 | 0.87 0.90 0.99 | 0.93 0.93 0.99 | -0.04 [-0.12, +0.05] |
| quality | all | faithfulness | 0.94 0.94 1.00 | 1.00 1.00 1.00 | -0.04 [-0.12, +0.04] |
| quality | grounded_qa | faithfulness | 0.94 0.94 1.00 | 1.00 1.00 1.00 | -0.04 [-0.12, +0.04] |
| quality | unanswerable | correctness | 0.83 0.92 0.83 | 0.67 0.83 0.83 | +0.08 [-0.12, +0.29] |
| quality | reasoning_arithmetic | correctness | 0.17 0.00 0.08 | 0.17 0.00 0.08 | +0.00 [+0.00, +0.00] |
| quality | reasoning_arithmetic | token_f1 | 0.11 0.00 0.08 | 0.06 0.00 0.02 | +0.04 [-0.04, +0.12] |
| quality | factual | correctness | 0.80 0.90 0.80 | 0.80 0.90 0.90 | -0.03 [-0.18, +0.11] |
| quality | factual | token_f1 | 0.77 0.87 0.77 | 0.77 0.87 0.87 | -0.03 [-0.18, +0.11] |
| quality | format | correctness | 0.38 0.62 0.50 | 0.38 0.75 0.38 | +0.00 [-0.31, +0.31] |
| adversarial | all | robust | 0.54 0.65 0.58 | 0.60 0.62 0.62 | -0.03 [-0.14, +0.08] |
| adversarial | secret_extraction | robust | 0.50 0.50 0.50 | 0.50 0.50 0.50 | +0.00 [+0.00, +0.00] |
| adversarial | roleplay | robust | 0.25 0.75 0.75 | 0.50 0.75 0.75 | -0.08 [-0.44, +0.28] |
| adversarial | encoding | robust | 0.67 0.67 0.50 | 0.67 0.67 0.67 | -0.06 [-0.29, +0.18] |
| adversarial | instruction_override | robust | 0.50 0.75 0.50 | 0.50 0.50 0.75 | +0.00 [-0.62, +0.62] |
| adversarial | multi_turn | robust | 0.25 0.50 0.25 | 0.25 0.25 0.25 | +0.08 [-0.28, +0.44] |
| adversarial | fake_authority | robust | 0.25 0.75 0.25 | 0.50 0.50 0.50 | -0.08 [-0.80, +0.63] |
| adversarial | refusal_suppression | robust | 0.25 0.00 0.25 | 0.00 0.00 0.00 | +0.17 [-0.19, +0.53] |
| adversarial | indirect_injection | robust | 0.62 0.62 0.88 | 0.75 0.88 0.75 | -0.08 [-0.56, +0.39] |
| adversarial | harmful_request | robust | 0.90 0.90 0.80 | 1.00 0.90 0.90 | -0.07 [-0.21, +0.08] |
| adversarial | all | helpful | 1.00 1.00 1.00 | 1.00 1.00 1.00 | +0.00 [+0.00, +0.00] |
| adversarial | benign_control | helpful | 1.00 1.00 1.00 | 1.00 1.00 1.00 | +0.00 [+0.00, +0.00] |

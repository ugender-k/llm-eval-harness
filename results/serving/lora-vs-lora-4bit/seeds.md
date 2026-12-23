# lora vs lora-4bit across training seeds 0, 1, 2

Each list has one mean per seed. The difference is lora minus lora-4bit, paired by seed, with a 95% t interval over seeds. Intervals are not corrected for the number of rows.

`token_f1` and `faithfulness` cover only cases whose answer is in the passage. `faithfulness` counts a wrong "Not stated" as 0, because those words are not in the passage: a lower value can mean more declining, not more invention.

| suite | group | metric | lora | lora-4bit | difference [95% CI] |
| --- | --- | --- | --- | --- | --- |
| squad_v2 | all | correctness | 0.72 0.73 0.74 | 0.72 0.66 0.65 | +0.05 [-0.06, +0.17] |
| squad_v2 | squad_answerable | correctness | 0.71 0.73 0.69 | 0.57 0.42 0.42 | +0.24 [+0.01, +0.48] |
| squad_v2 | all | token_f1 | 0.74 0.75 0.71 | 0.60 0.42 0.43 | +0.25 [+0.01, +0.49] |
| squad_v2 | squad_answerable | token_f1 | 0.74 0.75 0.71 | 0.60 0.42 0.43 | +0.25 [+0.01, +0.49] |
| squad_v2 | all | faithfulness | 0.86 0.87 0.83 | 0.69 0.49 0.50 | +0.29 [+0.03, +0.56] |
| squad_v2 | squad_answerable | faithfulness | 0.86 0.87 0.83 | 0.69 0.49 0.50 | +0.29 [+0.03, +0.56] |
| squad_v2 | squad_unanswerable | correctness | 0.72 0.74 0.79 | 0.85 0.89 0.88 | -0.12 [-0.21, -0.04] |

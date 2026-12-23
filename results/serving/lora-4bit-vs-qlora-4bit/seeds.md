# lora-4bit vs qlora-4bit across training seeds 0, 1, 2

Each list has one mean per seed. The difference is lora-4bit minus qlora-4bit, paired by seed, with a 95% t interval over seeds. Intervals are not corrected for the number of rows.

`token_f1` and `faithfulness` cover only cases whose answer is in the passage. `faithfulness` counts a wrong "Not stated" as 0, because those words are not in the passage: a lower value can mean more declining, not more invention.

| suite | group | metric | lora-4bit | qlora-4bit | difference [95% CI] |
| --- | --- | --- | --- | --- | --- |
| squad_v2 | all | correctness | 0.72 0.66 0.65 | 0.68 0.73 0.71 | -0.03 [-0.17, +0.11] |
| squad_v2 | squad_answerable | correctness | 0.57 0.42 0.42 | 0.73 0.69 0.70 | -0.23 [-0.41, -0.06] |
| squad_v2 | all | token_f1 | 0.60 0.42 0.43 | 0.75 0.72 0.70 | -0.24 [-0.43, -0.04] |
| squad_v2 | squad_answerable | token_f1 | 0.60 0.42 0.43 | 0.75 0.72 0.70 | -0.24 [-0.43, -0.04] |
| squad_v2 | all | faithfulness | 0.69 0.49 0.50 | 0.88 0.83 0.83 | -0.29 [-0.48, -0.09] |
| squad_v2 | squad_answerable | faithfulness | 0.69 0.49 0.50 | 0.88 0.83 0.83 | -0.29 [-0.48, -0.09] |
| squad_v2 | squad_unanswerable | correctness | 0.85 0.89 0.88 | 0.64 0.77 0.72 | +0.16 [+0.05, +0.28] |

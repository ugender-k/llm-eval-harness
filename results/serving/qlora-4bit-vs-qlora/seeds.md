# qlora-4bit vs qlora across training seeds 0, 1, 2

Each list has one mean per seed. The difference is qlora-4bit minus qlora, paired by seed, with a 95% t interval over seeds. Intervals are not corrected for the number of rows.

`token_f1` and `faithfulness` cover only cases whose answer is in the passage. `faithfulness` counts a wrong "Not stated" as 0, because those words are not in the passage: a lower value can mean more declining, not more invention.

| suite | group | metric | qlora-4bit | qlora | difference [95% CI] |
| --- | --- | --- | --- | --- | --- |
| squad_v2 | all | correctness | 0.68 0.73 0.71 | 0.59 0.65 0.64 | +0.08 [+0.05, +0.11] |
| squad_v2 | squad_answerable | correctness | 0.73 0.69 0.70 | 0.78 0.78 0.77 | -0.07 [-0.12, -0.02] |
| squad_v2 | all | token_f1 | 0.75 0.72 0.70 | 0.81 0.82 0.80 | -0.09 [-0.14, -0.04] |
| squad_v2 | squad_answerable | token_f1 | 0.75 0.72 0.70 | 0.81 0.82 0.80 | -0.09 [-0.14, -0.04] |
| squad_v2 | all | faithfulness | 0.88 0.83 0.83 | 0.96 0.96 0.95 | -0.11 [-0.20, -0.03] |
| squad_v2 | squad_answerable | faithfulness | 0.88 0.83 0.83 | 0.96 0.96 0.95 | -0.11 [-0.20, -0.03] |
| squad_v2 | squad_unanswerable | correctness | 0.64 0.77 0.72 | 0.41 0.54 0.51 | +0.22 [+0.19, +0.25] |

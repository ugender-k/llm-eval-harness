# qlora-bf16 vs qlora across training seeds 0, 1, 2

Each list has one mean per seed. The difference is qlora-bf16 minus qlora, paired by seed, with a 95% t interval over seeds. Intervals are not corrected for the number of rows.

`token_f1` and `faithfulness` cover only cases whose answer is in the passage. `faithfulness` counts a wrong "Not stated" as 0, because those words are not in the passage: a lower value can mean more declining, not more invention.

| suite | group | metric | qlora-bf16 | qlora | difference [95% CI] |
| --- | --- | --- | --- | --- | --- |
| squad_v2 | all | correctness | 0.58 0.65 0.64 | 0.59 0.65 0.64 | -0.00 [-0.02, +0.01] |
| squad_v2 | squad_answerable | correctness | 0.76 0.77 0.78 | 0.78 0.78 0.77 | -0.00 [-0.02, +0.02] |
| squad_v2 | all | token_f1 | 0.80 0.81 0.80 | 0.81 0.82 0.80 | -0.00 [-0.02, +0.01] |
| squad_v2 | squad_answerable | token_f1 | 0.80 0.81 0.80 | 0.81 0.82 0.80 | -0.00 [-0.02, +0.01] |
| squad_v2 | all | faithfulness | 0.96 0.96 0.95 | 0.96 0.96 0.95 | -0.00 [-0.01, +0.00] |
| squad_v2 | squad_answerable | faithfulness | 0.96 0.96 0.95 | 0.96 0.96 0.95 | -0.00 [-0.01, +0.00] |
| squad_v2 | squad_unanswerable | correctness | 0.41 0.53 0.51 | 0.41 0.54 0.51 | -0.00 [-0.02, +0.01] |

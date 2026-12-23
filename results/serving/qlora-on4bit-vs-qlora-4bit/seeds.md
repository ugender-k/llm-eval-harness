# qlora-on4bit vs qlora-4bit across training seeds 0, 1, 2

Each list has one mean per seed. The difference is qlora-on4bit minus qlora-4bit, paired by seed, with a 95% t interval over seeds. Intervals are not corrected for the number of rows.

`token_f1` and `faithfulness` cover only cases whose answer is in the passage. `faithfulness` counts a wrong "Not stated" as 0, because those words are not in the passage: a lower value can mean more declining, not more invention.

| suite | group | metric | qlora-on4bit | qlora-4bit | difference [95% CI] |
| --- | --- | --- | --- | --- | --- |
| squad_v2 | all | correctness | 0.69 0.73 0.70 | 0.68 0.73 0.71 | -0.00 [-0.02, +0.02] |
| squad_v2 | squad_answerable | correctness | 0.73 0.68 0.69 | 0.73 0.69 0.70 | -0.00 [-0.02, +0.01] |
| squad_v2 | all | token_f1 | 0.75 0.71 0.69 | 0.75 0.72 0.70 | -0.00 [-0.01, +0.01] |
| squad_v2 | squad_answerable | token_f1 | 0.75 0.71 0.69 | 0.75 0.72 0.70 | -0.00 [-0.01, +0.01] |
| squad_v2 | all | faithfulness | 0.89 0.82 0.83 | 0.88 0.83 0.83 | -0.00 [-0.02, +0.01] |
| squad_v2 | squad_answerable | faithfulness | 0.89 0.82 0.83 | 0.88 0.83 0.83 | -0.00 [-0.02, +0.01] |
| squad_v2 | squad_unanswerable | correctness | 0.65 0.77 0.71 | 0.64 0.77 0.72 | +0.00 [-0.02, +0.02] |

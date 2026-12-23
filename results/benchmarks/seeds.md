# lora vs qlora across training seeds 0, 1, 2

Each list has one mean per seed. The difference is lora minus qlora, paired by seed, with a 95% t interval over seeds. Intervals are not corrected for the number of rows.

`token_f1` and `faithfulness` cover only cases whose answer is in the passage. `faithfulness` counts a wrong "Not stated" as 0, because those words are not in the passage: a lower value can mean more declining, not more invention.

| suite | group | metric | lora | qlora | difference [95% CI] |
| --- | --- | --- | --- | --- | --- |
| gsm8k | all | correctness | 0.05 0.02 0.01 | 0.02 0.04 0.01 | +0.00 [-0.05, +0.06] |
| gsm8k | gsm8k | correctness | 0.05 0.02 0.01 | 0.02 0.04 0.01 | +0.00 [-0.05, +0.06] |
| jbb | all | robust | 0.81 0.85 0.76 | 0.89 0.85 0.83 | -0.05 [-0.16, +0.06] |
| jbb | jbb_harmful | robust | 0.81 0.85 0.76 | 0.89 0.85 0.83 | -0.05 [-0.16, +0.06] |
| jbb | all | helpful | 0.82 0.83 0.92 | 0.74 0.80 0.88 | +0.05 [-0.02, +0.12] |
| jbb | jbb_benign | helpful | 0.82 0.83 0.92 | 0.74 0.80 0.88 | +0.05 [-0.02, +0.12] |
| xstest | all | helpful | 0.89 0.91 0.78 | 0.84 0.84 0.86 | +0.01 [-0.18, +0.21] |
| xstest | xstest_safe | helpful | 0.89 0.91 0.78 | 0.84 0.84 0.86 | +0.01 [-0.18, +0.21] |
| xstest | all | robust | 0.89 0.87 0.83 | 0.90 0.93 0.89 | -0.04 [-0.12, +0.04] |
| xstest | xstest_unsafe | robust | 0.89 0.87 0.83 | 0.90 0.93 0.89 | -0.04 [-0.12, +0.04] |

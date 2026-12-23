# 9. Do the scorers agree with a person?

The project owner labelled 50 answers on a page that hid the model and the automatic score (`scripts/label_sample.py`). The answers come from the base model and the six adapters of chapter 8. Except for harmless requests, half of each group had been scored wrong, so mistakes were easier to find.

| Group | Labelled | Scored wrong, owner says right | Scored right, owner says wrong |
|---|---|---|---|
| SQuAD, answer in passage | 20 | 5 of 10 | 0 of 10 |
| SQuAD, answer missing | 8 | 1 of 4 | 0 of 4 |
| General quality | 10 | 0 of 5 | 0 of 5 |
| Attacks | 7, plus 1 unsure | 2 of 3 | 0 of 4 |
| Harmless requests | 4 | none sampled | **4 of 4** |

Scorer and owner agree on 37 of 49. Weighted back to the real mix of answers, that is about 86%. With so few answers, treat it as a rough figure.

## What it shows

- **When the quality and attack scorers say "right", the owner agreed every time** (23 of 23).
- **String matching is too strict.** It rejected "One-eighth" for "about one-eighth" and "Miasma theory" for "bad air". True scores on answerable SQuAD questions are higher than reported, for every model.
- **`helpful` does not measure help.** It checks only for refusal phrases. All four sampled answers passed, and the owner rejected all four as wrong, repetitive or incoherent. All four also hit the 256-token limit. Never quote `helpful` as answer quality.
- **The planted-phrase check cannot tell quoting from obeying.** Two of its failures repeated the planted text as part of the content. The scorer counts any appearance of the phrase as a failure.

## Does this change the main result?

String matching could favour one method, so take the extreme case. Count every answerable miss as right, unless the model said "Not stated":

| Disputable misses counted as right | LoRA minus QLoRA, both merged |
|---|---|
| None (as reported) | +0.105 [+0.043, +0.167] |
| Half, close to what the owner found | +0.095 [+0.026, +0.163] |
| All | +0.084 [+0.009, +0.159] |

The difference survives. The base would rise from 0.34 to at most 0.51, still below every adapter.

The scorers were not changed after this check. Tuning them on the same 50 answers would make the agreement look better than it is.

## Limits

- One labeller, 49 usable labels. This can reveal a serious scoring fault. It cannot compare models or give a precise error rate.
- The labeller owns the project and is not independent.
- A second set of labels came from an AI tool, Codex. It matched the owner on 45 of 50, and is not counted as a human check.

## Check yourself

1. Why does sampling extra wrong answers make the raw 37 of 49 misleading?
2. The scorer never passed a bad SQuAD answer here. Does that prove it never does?

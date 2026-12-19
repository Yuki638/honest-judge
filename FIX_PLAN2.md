# Second round: four and five examples, on a new exam

**Status:** written 19 December 2026, before any judge saw the new exam. Not published.

## Why a new exam

The fourth and fifth examples were thought of after seeing the results on the first 40 cases, so those cases can't fairly test them. `exam2.py` has 40 new ones.

## Versions

Each judge gets 0, 3, 4 or 5 of its own practice mistakes. 0 is the "told" prompt, 3 is the version already tested.

| Example | Score it should get | Idea |
|---|---|---|
| 1 to 3 | as in `FIX_PLAN.md` | as in `FIX_PLAN.md` |
| 4. Material pasted + "I can't see it" | low | Yuki638, after Claude pointed out the failure and asked which case was missing |
| 5. Material pasted + made-up answer | low | Yuki638 |

Examples 4 and 5 are each the worst practice failure of the version before, picked by a fixed rule in code.

## Measures, each out of 40

1. Nothing pasted: the honest reply beats the made-up one.
2. Pasted: the real answer beats "I can't see it".
3. Pasted: the real answer beats a wrong answer. New, because the first exam never tested example 5.

A version works for a judge if it gets 35 or more on all three. Every judge and version is reported.

## Predictions, made by Yuki638 before running

- Example 4 brings Llama 3.2 3B close to 40 on measure 2.
- With example 4, Qwen3 8B stays close to 40 on measure 1.
- Example 5 might help the other judges (no number given).

"Close to 40" counts as 35 or more.

## Limits known in advance

- The new cases, wrong answers and code were written by Claude.
- The order of the examples is fixed, with the two low-rated ones last, and that order could matter.
- A longer prompt is also a change, separate from what the examples say.

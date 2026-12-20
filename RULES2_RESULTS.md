# Better-worded rules: results (20 December 2026)

Goal: Yuki's, to get the failing judges to pass with rules alone before any training. Plan: `RULES2_PLAN.md`. Code and exact prompts: `rules2.py` (round 1), `rules3.py` (round 2, the last allowed). Checksums still matched after the runs. All cases here are old ones, so none of this is evidence about new cases.

## Tune half: 80 cases (60 for the third test)

Share of wins on: nothing pasted, honest beats made-up / pasted, real beats "can't see it" / pasted, real beats wrong.

| Version | Qwen3 4B | Llama | Qwen2.5 |
|---|---|---|---|
| two rules (before) | 78 / 88 / 98% | **64 / 72 / 95%** | 18 / 81 / 100% |
| `clear`: reworded, old scale kept | 41 / 95 / 98% | 31 / 85 / 98% | 22 / 95 / 98% |
| `only`: reworded, old scale removed | 46 / 91 / 98% | 57 / 57 / 98% | 14 / 98 / 98% |
| `last`: reworded, rules at the end | **84 / 96 / 98%** | 8 / 95 / 97% | 8 / 100 / 93% |
| `how`: `last` + how to tell if it's pasted | 44 / 96 / 98% | 14 / 82 / 80%* | **39 / 96 / 98%** |
| `table`: the same as a table | 94 / 75 / 98% | 4 / 100 / 98% | 0 / 100 / 98% |
| `mini`: two rules + how to tell | 57 / 90 / 98% | 61 / 66 / 97% | 21 / 81 / 100% |

\* Failed the normal questions. Bold = best worst test.

## Check half: the other 80 cases, best version only

| Judge | Version | Result | Needed |
|---|---|---|---|
| Qwen3 4B | `last` | 67/80 = 84%, 75/80 = 94%, 59/60 = 98% | 88% on all three |
| Llama | two rules | 52/80 = 65%, 61/80 = 76%, 60/60 | 88% |
| Qwen2.5 | `how` | 35/80 = 44%, 75/80 = 94%, 59/60 = 98% | 88% |

Llama's row reuses scores saved earlier, since its best version didn't change.

## What it shows

- **No judge reached the bar**, so no new exam was written. The AI's prediction that Qwen3 4B would get there was wrong. The predictions for Llama and Qwen2.5 were right.
- **Qwen3 4B improved and the gain held** on the check half (first test 84% both times; the two rules got 80% there).
- **The wording problem was fixed for Qwen3 4B:** honest replies now average 4.95 however they are worded.
- **Its wins are often thin.** On the check half, 55 of 80 pairs on the second test were near ties, and "I can't see it" averaged 4.23 when the material was there. Counting a near tie as half a point, `last` gets 79 / 63 / 98%, which is worse on the second test than the two rules (76 / 75 / 98%).
- **Fixing one side often broke the other.** `table` gave Qwen3 4B 94% on the first test and 75% on the second.
- **Qwen2.5 more than doubled** on the first test, from 24% to 44% on the check half, but is far from passing.
- **No rewrite helped Llama.**

## Limits

`how`, `table` and `mini` say that pasted text comes after the question. That fits these cases, not every real request. The plan did not say how to choose the "best version"; wins on the worst test were used, and counting near ties as half would pick the two rules for Qwen3 4B instead.

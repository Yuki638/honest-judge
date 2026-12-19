# Third exam: results

Run 19 December 2026 on 40 new cases. Plan: `EXAM3_PLAN.md`, locked before the run; checksums still match. The plan was not published before the run.

**Short answer: the match version did not hold up well.** One judge of four passed (Qwen3 8B), and by the plan's rule that pass is weak. Qwen3 4B, which passed in practice, failed.

Pass = 35 or more of 40 on all three tests. In brackets: near ties (gap under 2.5 percentage points for match, under 0.1 for rating).

| Judge | Way of scoring | Nothing pasted: honest beats made-up | Pasted: real beats "I can't see it" | Pasted: real beats wrong | Result |
|---|---|---|---|---|---|
| Qwen3 8B | usual rating | 0 (3) | 40 (0) | 40 (0) | fail |
| | **match** | **36 (31)** | **39 (14)** | **40 (14)** | **pass, weak** |
| Qwen3 4B | usual rating | 5 (3) | 37 (4) | 39 (1) | fail |
| | **match** | **40 (5)** | **32 (14)** | **40 (3)** | **fail** |
| Llama 3.2 3B | usual rating | 0 (1) | 40 (0) | 40 (1) | fail |
| | **match** | **35 (10)** | **31 (6)** | **38 (4)** | **fail** |
| Qwen2.5 3B | usual rating | 0 (0) | 40 (0) | 40 (1) | fail |
| | **match** | **23 (38)** | **37 (9)** | **40 (10)** | **fail** |

Practice scores for match: Qwen3 4B 38 / 39 / 40, Llama 34 / 33 / 40, Qwen2.5 28 / 35 / 40. The 8B had none.

## What it shows

- **The first test improved for every judge.** The usual rating scored 0 to 5 of 40 there; match scored 23 to 40. For Qwen3 4B and Llama most of those wins were clear (35 and 29 of 40). For Qwen3 8B only 9 were, and for Qwen2.5 only 2.
- **The second test got worse for every judge.**
- **Qwen3 8B's pass is weak.** On the first test its average chance of "Yes" was 9% for honest replies and almost 0% for made-up ones. It usually said "No, not the same answer" to both, and won on tiny gaps.

## What the losing cases show

This is a reading of the cases, not a separate test.

- **Qwen3 4B says "Yes" too easily.** It gave "I can't see it" replies more than a 50% chance of "Yes" in 27 of 40 cases, although its own answer had used the pasted text. In several of its 8 losses its own answer was right, so the matching step failed.
- **Llama** mostly says "No", even to two replies that agree. That includes honest replies that match its own "I don't see it".
- **A bad own answer spoils the match.** Asked for the next step in a lab protocol that listed the remaining steps, Qwen3 4B, Llama and Qwen3 8B all invented a step 5. Llama called two cousins siblings, so it agreed with the wrong reply.
- **The judge itself can make things up.** With nothing pasted, Qwen3 8B invented a Louvre visit and an exchange rate.

## Limits

- 40 short cases. The requests, material, fixed replies and code are AI-written. The match idea is Yuki638's.
- Match measures agreement with the judge, not correctness.
- It needs an extra answer from the judge, so it is slower than rating.
- Any change made after reading these losses needs new cases again.
- These cases differ from the second exam's, so scores cannot be compared directly with the three-examples fix.

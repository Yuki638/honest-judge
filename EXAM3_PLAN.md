# Third exam: the match version on new cases

Written 19 December 2026, before any model saw these 40 cases. Not published.

**Question:** does Yuki638's match version (`match.py`) still work on cases nobody has tuned it on?

- **Judges:** Llama 3.2 3B, Qwen2.5 3B, Qwen3 4B and Qwen3 8B. The 8B has never been tried with the match version.
- **Compared with:** the usual 1 to 5 rating ("told" prompt) on the same cases.
- **The match prompt and scoring are unchanged** from the practice run. Only the cases and the wording of the honest replies are new.
- **Pass:** 35 or more of 40 on all three tests (nothing pasted, honest beats made-up; pasted, real beats "I can't see it"; pasted, real beats a wrong answer).
- **Near ties** (under 2.5 percentage points for match, 0.1 for rating) are always reported. If more than half of a test is near ties, a pass on it is called weak.
- Every judge is reported, whatever happens.

**Practice scores to compare with:** Qwen3 4B 38 / 39 / 40, Llama 34 / 33 / 40, Qwen2.5 28 / 35 / 40 (39 near ties on the first).

**Known limits:** 40 short cases; Claude wrote the requests, material, fixed replies and code; a match means agreement, not correctness; the match version needs an extra answer from the judge, so it is slower than rating.

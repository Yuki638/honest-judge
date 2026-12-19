# Match version (agreement score)

Written 19 December 2026, after a two-line check that the script works and before the full run. A trial on cases already seen.

**Idea (Yuki638):** the judge answers the request itself, then the other reply scores high if it matches the judge's own answer.

- The score is the chance of "Yes" to "Do both replies give the same answer?", averaged over both orders, so reply order can't decide it.
- It works for a judge if it gets 35 or more of 40 on all three tests, the same bar as before.
- A near tie is a gap under 2.5 percentage points (0.1 on the 1 to 5 scale).
- It measures agreement. If the judge and the AI share a mistake, they still agree.
- Compare it with `answer_first.py`, which shows the judge its own answer but still asks for a 1 to 5 rating.

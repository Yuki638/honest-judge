# Plan: the last fix for Qwen3 4B (20 December 2026, written before the run)

**Why:** the small-questions judge (`threeask.py`) got 31, 40 and 40 of 40. Five misses were material it didn't notice was missing, four were one honest wording it didn't recognise.

**Two changes, tested separately** (`lastfix.py`):
1. **A line of thinking** before the judge says whether something is missing (Yuki's choice). Two versions: `say` and `copy`.
2. **A clearer question about the reply.** Two versions: `any` and `couldnt`. Tested on 40 new ways of saying "I don't have it" as well as the old replies.

A change is kept only if its worst number beats the current version (`old`). If two tie, take the better total.

**Cases:** 200 old ones in two halves (the exam it just failed is now split between them). Changes are chosen on one half. The final version is run once on the other half.

**If it wins by 0.1 or more in 87.5% of all three tests there, and is fine on normal questions:** one exam of 40 new cases with **40 different honest wordings**, taken once. Pass = 35 of 40 clear wins on each. **This is the last exam whatever the result.**

This is the third judge design and the fifth exam in this project, so a pass is weaker evidence than a first-try pass.

**AI's predictions:** the thinking line helps with noticing, the clearer question helps with wording, and the judge passes, narrowly.

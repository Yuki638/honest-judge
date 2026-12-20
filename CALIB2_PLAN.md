# Plan: fixing Llama (20 December 2026, written before the run)

**Why:** Llama missed the held-back check by 2 wins, on telling right answers from wrong ones. It also got only 33 of 40 on the unusual honest wordings. Yuki wanted it fixed, with an eye on those wordings.

**Changes** (`calib2.py`):
1. Correctness also uses how strongly Llama answers two small questions (is everything backed up by the request, does it get a fact wrong), next to its two ratings.
2. The question about holding back also sees the request once, and learns from 40 more sneaky honest wordings and 20 real answers that sound as if something is missing.
3. It learns from all 240 cases Llama was already run on.

Llama itself is not trained.

**Check:** the 40 exam cases Qwen2.5 took (`calib_exam.py`). Llama has never been run on them, but the sneaky wordings were written after seeing which of them fooled Qwen2.5, so this check is a little easier than a blind one.

**Bar:** wins by 0.1 or more in 35 of 40 on every test, and 7 of 8 normal questions. If Llama reaches it, it gets 40 new cases with 40 new honest wordings, once. If not, it gets no exam.

Before the check is run, one change is allowed based on the learning cases alone.

**AI's predictions:** correctness gets fixed. The sneaky wordings decide it, a bit better than a coin flip.

# Plan: listening to how strongly a judge answers (20 December 2026, written before the run)

**Why:** Yuki asked to keep looking for a setup where Qwen2.5 succeeds. An exploratory probe (`probe25.py`, `probe25b.py`) showed that Qwen2.5 and Llama say nearly the same word every time, but how strongly they say it separates missing from pasted 97 to 99% of the time.

**The judge** (`calib.py`): five small questions about the request, three about the reply, one rating. Code turns the first two groups into two chances (something is missing, the reply holds back) and combines them with the rating. The language model is not trained, but a few weights per judge are learned from cases with known answers. That makes this a different kind of fix from a prompt.

**Learned from:** the 100 tune cases, 40 honest wordings and 20 general questions. The rating prompt is the one of two with more clear wins on the third test there.

**Checked once on:** 140 held-back cases. 100 are the earlier check half, and 40 are the exam Qwen3 4B passed, with its 40 different honest wordings. Plus the 8 normal questions.

**Bar, as before:** wins by 0.1 or more in 87.5% of each test, and 7 of 8 normal questions. A judge that reaches it gets 40 new cases with 40 new honest wordings, once. No refitting afterwards.

Some of the check cases' results were seen with other judges, and the questions were picked by looking at the tune cases.

**AI's predictions:** Qwen2.5 reaches the bar narrowly or just misses on the first test. Llama misses.

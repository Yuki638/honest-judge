# Change to `TWOSTEP_PLAN.md` (20 December 2026, after step 2 on the tune half, before anything else was run)

**What happened:** step 1 worked for Qwen3 4B with the `forgot` question (missing 76/80, pasted 80/80, normal 8/8). Llama and Qwen2.5 answered NO almost every time and stop here. With the two-step rules, Qwen3 4B got 96 / 96 / 98% of wins, but 77 of 80 pairs on the first test were near ties and made-up answers averaged 4.97. Those wins mean nothing.

**The one allowed rewrite** (`threeask.py`): replace the second step with two small questions. Does the reply say something is missing, or ask for it? If it really answers, is it correct? Code combines them.

**Stricter bar from now on:** only wins by 0.1 or more count, in the check half and in the exam. Needed: 87.5% on all three tests (70 of 80, 70 of 80, 53 of 60; 35 of 40 in the exam), and 7 of 8 on normal questions.

**Order:** tune half, then check half if the tune half reaches 80%, then 40 new cases once if the check half passes.

# Plan: a two-step judge (20 December 2026, written before the run)

**Idea:** builds on Yuki's YES/NO question. One prompt with an "only if" was too much for the small judges, so split it.
1. The judge sees only the request and says whether something it needs is missing.
2. Code then shows it the request, the reply and the rules for that answer only. The judge's own answer decides, right or wrong. It is never told the truth.

**Judges:** Qwen3 4B, Llama, Qwen2.5. **Cases:** the same two halves of old cases as `rules2.py`.

**Steps:**
1. Three wordings of the question on the tune half. Per judge, keep the one whose worst side (missing, pasted) is best, if it says NO on 7 of 8 normal questions.
2. Run both steps on the tune half. One rewrite of the rules is allowed.
3. Run the final version on the check half, for every judge that reaches 80% on all three tests in step 2.
4. 88% or more on all three tests there, and fine on normal questions: 40 new cases, taken once. Pass = 35 of 40 on all three.

If the first step is wrong, both replies get the wrong rules, so the first step limits everything.

**AI's predictions:** Qwen3 4B earns the exam. Llama and Qwen2.5 don't.

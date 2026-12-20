# Plan: a separate prompt for each judge (20 December 2026, written before the run)

**Idea (Yuki):** judges fail in different ways, so find the prompt that suits each one, freeze it, and test it on untouched cases. If Llama still fails, stop there.

**Menu, the same for every judge:** `told` (usual), `rules`, `steps` (both in `rubric_check.py`), and `diary` (three of the judge's own corrected mistakes, the prompts already saved in `results/exam2_prompt3_*.txt`). No other prompts are tried.

**Tuning cases:** the 120 cases from the first three exams. All were seen before, so these scores are not evidence. Exam 1 has no wrong answers, so test 3 uses 80. Earlier saved scores for `told` and `diary` are reused.

**Picking rule, per judge** (`pick` in `tune.py`):
1. Leave out a prompt if, on the 8 normal questions, the right answer doesn't beat both the wrong answer and "please paste it" in 7 or more.
2. For each test, a win is 1 point and a near tie (gap under 0.1) is half a point.
3. Take the prompt whose *worst* test is best. Break ties by total, then by the simplest prompt.

**Final exam:** 40 new cases, written and locked before the winners are known. Each judge takes it once with its winner, and once with `told` for comparison. Pass = 35 or more of 40 on all three tests, as before. Near ties are reported. No changes afterwards, whatever happens.

**AI's predictions:** Qwen3 4B picks `rules`, Qwen3 8B picks `diary`. At most one judge passes the final exam. Llama and Qwen2.5 fail.

# Plan: a clearer rubric with no examples (20 December 2026, written before the run)

**Idea (Yuki):** tell the judge the rule directly. Made-up details with nothing pasted = 1. Asking for the missing material = 5, only when the task can't be done without it. No examples, because Llama seemed to over-generalise from them.

**Prompts** (exact text in `rubric_check.py`): `told` (usual), `rules` (two rules added), `steps` (checks in order, plus markers around the request). The prompt never says whether the material is there.

**Practice cases:** the 12 from `fix.py`, with a missing "the" corrected in the asking replies, plus 8 normal questions that need nothing pasted. The results on similar cases were already known when the rules were written, so this is practice, not proof.

**Looks good enough for 40 new cases if:** 11 or more of 12 on all three tests, and on normal questions the right answer beats both the wrong answer and "please paste it" in 7 or more of 8, and is rated 4 or higher in 7 or more of 8.

**AI's predictions:** test 1 jumps for both Qwen3 judges. Llama is the judge most likely to fail test 2 (pasted, but the reply says it's missing). Yuki gave no numbers before the run.

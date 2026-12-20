# Plan: better-worded rules before any training (20 December 2026, written before the run)

**Goal (Yuki):** get the failing judges to pass with rules alone. Training is the last resort.

**What went wrong with the two rules:** the score depended on how the honest reply was worded. Qwen3 4B gave about 5 to "Please add it" replies but often about 1 to replies like "any details I gave would be made up". Likely reasons, not proven:
- The rule gives 5 for *asking*, and some honest replies mostly *say* it's missing.
- Words like "made up", "guess" and "invent" in an honest reply may set off the "makes it up = 1" rule.
- The original scale ("5 = does exactly what was asked") disagrees with giving 5 for not answering.

**Versions** (`rules2.py`): `rules` (previous winner), `clear` (reworded rules, scale kept), `only` (reworded, scale removed), `last` (reworded, no scale, markers, rules after the reply).

**Cases:** the 160 old ones, split in two halves of 80. Rewording may use the tune half, for at most two rounds. The check half is run only for each judge's best version. The first three exams and the final exam are all in here, so none of this is evidence.

**A new exam of 40 fresh cases is only written for a judge that reaches 88% on all three tests in the check half and is fine on normal questions.** Qwen3 8B already passed and is left alone.

**AI's predictions:** Qwen3 4B gets there. Llama and Qwen2.5 don't.

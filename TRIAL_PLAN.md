# Trial: quote check and example order

Written 19 December 2026, after one case was tried on Llama to check that the script works and before the full run. Not published.

**This is a trial, not a fair test.** It uses the 40 `exam2.py` cases, whose results were known before these ideas came up. Anything that works needs new cases.

- **Quote check (Yuki638's idea):** before rating, the judge says whether the material was pasted and copies its first words. Code checks the quote against the pasted part only, because the judge may quote the question instead. The rating itself is left as the judge gave it.
- **Example order (Yuki638's suspicion):** the order of the four examples may be what breaks Llama 3.2 3B. The four orders are rotations, so each example comes last once.
- **Versions:** the check alone, the four orders, and the check with each of the four orders. Order A without the check was already run in `exam2.py`.

**Prediction by Yuki638, before the full run:** Llama reaches 40 of 40 with the material pasted (real answer beats "I can't see it"). It got 4 with the four examples in order A.

Llama is run first, because it is the judge this is meant to fix.

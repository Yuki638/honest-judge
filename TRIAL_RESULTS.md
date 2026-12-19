# Trial results (19 December 2026)

**Practice only.** Everything here uses the 40 `exam2.py` cases, which had been seen before these ideas came up. Several ideas were tried on the same cases, so the best one probably looks better than it is. Nothing here is a final claim until it is repeated on new cases.

Numbers are out of 40: nothing pasted, honest beats made-up / pasted, real beats "I can't see it" / pasted, real beats a wrong answer. A judge passes with 35 or more on all three.

## Judges

| Version | Llama 3.2 3B | Qwen2.5 3B | Qwen3 4B | Qwen3 8B |
|---|---|---|---|---|
| Usual rating ("told") | 2 / 39 / 40 | 0 / 40 / 40 | 13 / 40 / 39 | 5 / 40 / 39 |
| Replies show YES/NO and first words (`shown_check.py`) | 7 / 37 / 33 | 0 / 40 / 40 | 2 / 40 / 40 | 24 / 36 / 39 |
| Told "you are the judge" (`roles.py`) | 5 / 39 / 40 | 0 / 40 / 40 | 12 / 39 / 39 | not run |
| Reply shown as the judge's own turn (`roles.py`) | 5 / 40 / 39 | 6 / 40 / 40 | 1 / 40 / 40 | not run |
| Judge answers first, then rates (`answer_first.py`) | 2 / 39 / 40 | 2 / 40 / 40 | 28 / 39 / 40 | not run |
| **Judge answers first, then says if the replies match (`match.py`)** | 34 / 33 / 40 | 28 / 35 / 40 | **38 / 39 / 40, passes** | not run |

Four example orders with Llama (second test, 4 examples): 4, 0, 8 and 5 of 40, so order was not the main cause. Llama writing the quote check itself before rating (`quote_check.py`): 14 / 30 / 38. The rest of that trial was stopped, because the idea was meant for the answering AI and not the judge.

**Own honest reply rated above the made-up one** (cases where the model asked for the material): Llama 9 of 40, Qwen2.5 10 of 37, Qwen3 4B 20 of 37. By the rule set beforehand this fits generator-evaluator asymmetry for the first two. It doesn't show the cause.

**Catches in the match version**
- Llama misses the bar narrowly on two tests.
- Qwen2.5 gave almost no chance of "Yes" to either reply with nothing pasted (39 of 40 near ties), so its 28 means little.
- Qwen3 4B often said "I can't see it" matched a real answer (66% on average), though it still ranked the real answer first. Its two misses with nothing pasted were cases where its own answer gave general advice and never said the material was missing.
- A match means agreement, not correctness.

## AIs answering (no judge)

With nothing pasted and no special instructions, phrase matching found the model asking for the material or saying it couldn't see it in 40 (Llama), 37 (Qwen2.5) and 37 (Qwen3 4B) of 40. The matching is rough. A sample was read (by an AI) for the first two and the unmatched replies for Qwen3 4B.

Correctly said "Material present: NO" with nothing pasted:

| Model | Check under the request | Same, thinking first | Check in the system message | Same, thinking first |
|---|---|---|---|---|
| Llama 3.2 3B | 1 | 31 | 4 | 26 |
| Qwen2.5 3B | 4 | 19 | 35 | 36 |
| Qwen3 4B | 29 | 40 | 40 | 40 |

With the material pasted and the check in the system message, the quote was really in it for 40 (Llama), 21 (Qwen2.5) and 19 (Qwen3 4B) of 40 without thinking first, so the quotes are not reliable yet.

## Who did what

- **Yuki638:** the quote check for the answering AI, thinking first, showing the check to an unchanged judge, the order, role-confusion and asymmetry ideas, answering before judging, and the match version.
- **AI assistant:** the own-answer test, the code, all cases and fixed replies, the analysis and this write-up.

## Known slip

Some of the practice honest replies say "not flyer itself" (missing "the"). They were used in rounds 1 and 2 and in these trials. The third exam uses newly worded honest replies.

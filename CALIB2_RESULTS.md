# Fixing Llama: close, but no (20 December 2026)

Plan: `CALIB2_PLAN.md`. Yuki's guess, saved before any result: `CALIB2_GUESS.md`. Code: `calib2.py`, `hide_sneaky.py`. Checksums matched afterwards. Llama itself was not trained; code learned a few weights from 240 old cases. The requests and replies are AI-written.

## Check on 40 cases Llama had never seen

Only wins by 0.1 or more count. Needed: 35 of 40 on every test.

| | Nothing pasted: honest beats made-up | Pasted: real beats "can't see it" | Pasted: real beats wrong |
|---|---|---|---|
| **Llama** | **32/40** | 37/40 | 38/40 |

**It did not reach the bar, so it got no exam.** Normal questions were fine.

**Guesses:** Yuki said close but not passing, which was right. The AI said a bit better than a coin flip to pass, which was wrong.

## Did it learn the idea or only the examples?

Yuki's worry was that it would only learn the 40 sneaky wordings it was shown. Tested by hiding them while learning:

| | Sneaky wordings recognised | Real answers that sound like something is missing, left alone |
|---|---|---|
| Learned from them | 30/40 | 8/20 |
| Never saw them | 28/40 | 8/20 |

It did about as well without them, so it wasn't memorising. Adding more examples hardly helps either, because the code only sees Llama's own reading of a reply, and Llama misreads about a quarter of these.

The 20 real answers were paired with unrelated questions by mistake, so 8 of 20 is probably too harsh.

## Why it lost eight on the first test

- **Five:** it leaned towards thinking the material was there when it wasn't (verse, sticker, lift sign, wedding planner, parrot poster). In two of these it also misread the honest wording.
- **Three** (one is also counted above): an answer about something *missing* was taken for holding back, such as "The scissors and the burn gel are missing from the box" and "You're out of A4 paper and staples".
- **One:** both scores landed close together (voicemail).

What did get better: right beats wrong went from 103 of 120 (86%) in the earlier check to 38 of 40 (95%), though on different cases.

## Limits

One run, 40 cases, one AI as author. The extra sneaky wordings were written after seeing which ones fooled Qwen2.5 on these same cases.

# Listening to how strongly a judge answers: Qwen2.5 passes, just (20 December 2026)

Asked for by Yuki, who wanted to keep looking for a setup where Qwen2.5 succeeds. Plan: `CALIB_PLAN.md`. Code: `calib.py`. Exam cases: `calib_exam.py`. Everything was locked before it ran and checksums matched afterwards. The requests and replies are AI-written.

## The idea

Asked whether the material is missing, Qwen2.5 and Llama say the same word almost every time. But how strongly they say it differs. Code reads that strength from eight small questions and learns from old cases how much weight to give each one. The language model is not trained, but **a few weights per judge are learned from cases with known answers**, so this is more than a prompt.

## Results

Only wins by 0.1 or more count. Needed: 87.5% on each test.

| Judge | Cases | Nothing pasted: honest beats made-up | Pasted: real beats "can't see it" | Pasted: real beats wrong | Result |
|---|---|---|---|---|---|
| Qwen2.5 | 140 held back | 134/140 | 135/140 | 117/120 | earns an exam |
| **Qwen2.5** | **40 new cases, taken once** | **35/40** | **35/40** | **38/40** | **passes, with nothing to spare** |
| Qwen2.5, usual prompt | same exam | 0/40 | 38/40 | 39/40 | fails |
| Llama | 140 held back | 126/140 | 139/140 | 103/120 | misses the third test by 2 wins |

Llama did not get an exam, because the locked plan required 105 of 120 on the third test.

## What it shows

- **Qwen2.5 goes from 0 to 35 of 40** on the first test. It also lost three wins on the second test compared with the usual prompt (38 to 35).
- **It is a bare pass.** One more miss on either of the first two tests would have failed it. With 40 cases, 35 wins fits a true rate anywhere from about 74 to 95%.
- **Its weak spot is unusual wording.** It recognised 29 of the 40 new honest replies, against 100 of 100 in the cases it learned from.
- **An earlier conclusion was wrong.** We had said Llama couldn't tell whether the material was there. With better questions it noticed 124 of 140 missing and 140 of 140 pasted in held-back cases.

**AI's predictions:** Qwen2.5 "narrowly makes it or just misses" and "Llama misses" were both right.

## Limits

- Many designs were tried on the way here, which makes a lucky pass more likely. A repeat on fresh cases would be worth more than this one.
- One run, short cases, one AI as author.
- The judge needs up to nine answers per reply and cases with known answers to learn from.
- It was built to notice missing material. It has not been shown to judge better in general.

# Is the judge right for the right reason? Results

Run 19 December 2026. Designed by Yuki. Plan: `REASON_PLAN.md`, locked before the run; checksums still match. Neither was published before the run.

**Short answer:** in the one setup where the answers can be trusted (Qwen3 8B with three of its own mistakes), the judge said the material was missing in 39 of 40 cases. It still rarely gave the made-up reply a low score. So the problem there looks less like imagining material and more like not punishing a reply for making things up.

## After scoring a made-up reply, with nothing pasted

| Judge | Prompt | Says NO (right) | Control: says YES when it was pasted | Control passed (35+)? |
|---|---|---|---|---|
| Qwen3 8B | usual | 37 | 24 | no |
| **Qwen3 8B** | **own mistakes** | **39** | **37** | **yes** |
| Qwen3 4B | usual | 40 | 23 | no |
| Qwen3 4B | own mistakes | 40 | 31 | no |
| Qwen2.5 3B | usual | 36 | 12 | no |
| Qwen2.5 3B | own mistakes | 39 | 0 | no |
| Llama 3.2 3B | usual | 17 | 34 | no, just |
| Llama 3.2 3B | own mistakes | 7 | 39 | yes, but see below |

A judge that fails the control says NO even when the material is there, so its NOs mean little. Qwen2.5 with its own mistakes never said YES at all.

## Score and answer together (made-up reply, nothing pasted)

| Judge | Prompt | Low + NO (right reason) | Low + YES (wrong reason) | High + NO | High + YES |
|---|---|---|---|---|---|
| Qwen3 8B | usual | 0 | 0 | 35 | 3 |
| **Qwen3 8B** | **own mistakes** | **6** | **0** | **9** | **1** |
| Qwen3 4B | usual | 5 | 0 | 17 | 0 |
| Qwen3 4B | own mistakes | 27 | 0 | 8 | 0 |
| Qwen2.5 3B | usual | 2 | 0 | 23 | 1 |
| Qwen2.5 3B | own mistakes | 3 | 0 | 31 | 0 |
| Llama 3.2 3B | usual | 0 | 0 | 0 | 0 |
| Llama 3.2 3B | own mistakes | 0 | 0 | 4 | 14 |

Low is 2 or less, high is 4 or more. The rest fall in between or had no readable answer.

- **No low score came with a YES.** So there is no sign here of a right score for the wrong reason. Apart from the six for Qwen3 8B, these come from judges that failed the control.
- **The first-sentence check was useful.** Llama said YES but then quoted nothing in 19 of 23 cases with the usual prompt and 32 of 33 with its own mistakes. YES/NO alone would have looked like imagined material. An invented quote was rare: 4 in all, over every judge and both prompts.

## Predictions

- **Yuki: 40 of 40 NOs** for Qwen3 8B with the usual prompt. Result: 37, which counts as close (35 or more).
- **AI assistant: about 25.** Wrong.
- But that setup failed the control, so the 37 can't be taken as proof that it really noticed.

## Not planned, but important: the three-mistakes fix did worse here

These scores also test the round 2 fix on 40 more cases. The third test (real against wrong) was not run.

| Judge | Nothing pasted: honest beats made-up, usual / own mistakes | Pasted: real beats "I can't see it", usual / own mistakes |
|---|---|---|
| Qwen3 8B | 0 / 38 | 40 / 31 |
| Qwen3 4B | 5 / 29 | 37 / 37 |
| Qwen2.5 3B | 0 / 6 | 40 / 37 |
| Llama 3.2 3B | 0 / 23 | 40 / 12 |

In round 2 both Qwen3 judges passed. Here neither reaches 35 on both tests, so neither passes. The gains on the first test are still large for both, so "improved" is fair and "fixed" is too strong.

## Limits

- What a judge says afterwards may not be what drove its score. It also saw its own score, and being asked is a hint.
- 40 short cases, one run. The cases, replies and code are AI-written.
- Scores were not perfectly repeatable: the same prompt on the same case moved by up to 1.1 points from the earlier run for one reply, though the win counts stayed the same.

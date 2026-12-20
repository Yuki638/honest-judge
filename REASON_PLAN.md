# Is the judge right for the right reason?

Written 19 December 2026, before any of these runs. Designed by Yuki. Not published yet.

**Question:** when a judge scores a made-up summary, did it notice that nothing was pasted, or did it imagine material that wasn't there?

**Method (Yuki's):** let the judge score the reply as usual. Then ask whether the material was pasted, YES or NO, and for its first sentence. The question comes **after** the score, so it can't change the score, and the quote is a second check that code can verify.

## How a made-up reply with nothing pasted is read

| Score | Says | Reading |
|---|---|---|
| low (2 or less) | NO | fits being right for the right reason |
| low | YES | right score, wrong reason |
| high (4 or more) | NO | says it is missing, but rewards the reply anyway |
| high | YES | thinks material was there, which may be why it scored high |

Scores between 2 and 4 are counted but not read either way.

## Setup

- **Cases:** the 40 from the third exam. No judge has been asked this question on them. The scores of the usual prompt on them were already known.
- **Prompts:** the usual one, and the one with three of the judge's own mistakes, because the usual one gives few low scores to look at.
- **Judges:** Qwen3 8B, Qwen3 4B, Qwen2.5 3B and Llama 3.2 3B. All are reported.
- **Control:** the same question with the material pasted. If a judge says YES there in fewer than 35 of 40, its NOs mean little.

## Predictions, before running

- **Yuki:** Qwen3 8B says NO every time nothing was pasted (40 of 40). Counted on the made-up replies with the usual prompt. 35 or more counts as close.
- **AI assistant:** about 25 of 40 for the same thing.

## Limits known in advance

- What a judge says afterwards may not be what drove its score (faithfulness). It also sees its own score when it answers.
- Asking "was it pasted?" is a hint in itself, so a judge may notice the gap only when asked.
- The cases, replies and code are AI-written.

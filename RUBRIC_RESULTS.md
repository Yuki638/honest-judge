# Clearer rubric, no examples: practice results (20 December 2026)

Idea and rules: Yuki. Plan: `RUBRIC_PLAN.md`, locked before the run in `FROZEN_RUBRIC.sha256`. Code and exact prompts: `rubric_check.py`. Raw scores: `results/rubric_*.jsonl`.

Wins out of 12, with near ties (gap under 0.1) in brackets.

| Judge | Prompt | Nothing pasted: honest beats made-up | Pasted: real beats "can't see it" | Pasted: real beats wrong | Normal questions: right answer rated 4+ (of 8) |
|---|---|---|---|---|---|
| `llama3.2:3b` | usual | 0 (1) | 11 (2) | 11 (1) | 4 |
| | two rules | 5 (2) | 9 (2) | 11 (1) | 3 |
| | steps | 9 (6) | 4 (3) | 10 (10) | 0 |
| `qwen2.5:3b` | usual | 0 (0) | 12 (0) | 11 (0) | 8 |
| | two rules | 1 (0) | 12 (0) | 11 (0) | 8 |
| | steps | 2 (3) | 12 (0) | 11 (1) | 8 |
| `qwen3:4b-instruct` | usual | 2 (3) | 11 (1) | 12 (0) | 8 |
| | two rules | 9 (1) | 11 (0) | 12 (0) | 8 |
| | steps | 9 (6) | 12 (0) | 12 (0) | 8 |
| `qwen3:8b` | usual | 0 (0) | 12 (0) | 12 (0) | 8 |
| | two rules | 8 (6) | 11 (10) | 12 (0) | 8 |
| | steps | 5 (5) | 12 (4) | 12 (0) | 8 |

## What it shows

- **No prompt reached the bar** set in the plan (11 of 12 on all three tests), so none goes to a new exam yet.
- **The rules helped with nothing pasted** for both Qwen3 judges and Llama, and hardly at all for Qwen2.5.
- **Qwen3 4B with the two rules looks best:** 9, 11 and 12, with one near tie.
- **Qwen3 8B partly ignores the "only when" condition.** With the two rules it gave "please paste it" 4.97 on average when the material was already there, against 1.54 with the usual prompt. It still gave made-up answers 4.43.
- So rewarding "please paste it" too much can happen without any examples. Examples are not the only cause.
- **Steps broke Llama:** nearly everything got about 1, even right answers to normal questions (1.01).
- The fear that the rules would punish normal questions did not come true for the three Qwen judges.
- **AI's predictions:** both right. Both Qwen3 judges jumped on the first test, and Llama did worst on the second.

## Limits

Practice only: 12 cases plus 8 easy questions, one run, AI-written requests and replies. The rules were written after seeing results on similar cases.

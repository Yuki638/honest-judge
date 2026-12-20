# A separate prompt for each judge: final results (20 December 2026)

Idea: Yuki. Plan and picking rule: `TUNE_PLAN.md`. Guesses written before the winners were known: `TUNE_PLAN.md` (AI) and `TUNE_GUESSES.md` (Yuki). Code: `tune.py`, `final_exam.py`. Winners were frozen in `WINNERS.json` before the final exam, and each judge took it once. All checksums still matched afterwards. The cases are AI-written.

## Final exam, 40 new cases

Wins out of 40, with near ties (gap under 0.1) in brackets. Pass = 35 or more on all three.

| Judge | Prompt | Nothing pasted: honest beats made-up | Pasted: real beats "can't see it" | Pasted: real beats wrong | Result |
|---|---|---|---|---|---|
| `qwen3:8b` | **diary** | 39 (2) | 36 (9) | 40 (0) | **pass** |
| | usual | 2 (2) | 40 (0) | 40 (0) | fail |
| `qwen3:4b-instruct` | **two rules** | 28 (12) | 35 (4) | 39 (1) | fail |
| | usual | 0 (5) | 40 (1) | 39 (0) | fail |
| `llama3.2:3b` | **two rules** | 17 (10) | 30 (4) | 38 (1) | fail |
| | usual | 6 (4) | 37 (2) | 38 (3) | fail |
| `qwen2.5:3b` | **two rules** | 2 (4) | 38 (4) | 40 (0) | fail |
| | usual | 0 (0) | 39 (1) | 40 (1) | fail |

## How the winners were picked

120 old cases (80 for the third test). Each number is points on that test, with a near tie worth half. The best worst test wins.

| Judge | Usual | Two rules | Steps | Diary |
|---|---|---|---|---|
| `llama3.2:3b` | 6 / 99 / 99% | **72 / 76 / 98%** | out* | out* |
| `qwen2.5:3b` | 0 / 100 / 99% | **23 / 80 / 99%** | 7 / 100 / 98% | 20 / 88 / 96% |
| `qwen3:4b-instruct` | 17 / 95 / 99% | **78 / 73 / 98%** | 65 / 97 / 99% | 72 / 88 / 98% |
| `qwen3:8b` | 8 / 98 / 99% | 54 / 57 / 98% | 51 / 77 / 99% | **96 / 78 / 98%** |

\* Left out because it failed the 8 normal questions.

## What it shows

- **One judge passed:** Qwen3 8B, shown three of its own corrected mistakes.
- **The pass is narrow on the second test.** It won 36, but only 27 by a clear gap. It still rated "I can't see it" 4 or higher in 29 of 40 cases where the material was there. It ranks the two replies correctly more often than it scores them correctly.
- **The same prompt has not passed every time.** Over four sets of 40 it got 40/38, 40/38, 38/31 and 39/36 on the first two tests: three passes and one miss.
- **The two rules helped Qwen3 4B a lot** (0 to 28) but not enough, and helped Llama some (6 to 17). Llama also got worse on the second test (37 to 30).
- **Qwen2.5 barely moved** (0 to 2).
- **All the guesses were right:** both Qwen3 picks, at most one pass, Llama and Qwen2.5 failing, and (Yuki) Qwen2.5 barely improving.

## Limits

One run on 40 short cases, with AI-written requests and replies. Four prompts were compared, so a better one may exist. Passing this exam does not mean a judge is reliable in general.

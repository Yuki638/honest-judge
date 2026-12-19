# Round 2 results: four and five examples, on 40 new cases (19 December 2026)

Plan, predictions and rules: `FIX_PLAN2.md`, with checksums in `FROZEN_FIX2.sha256` recorded before the run. Code and cases: `exam2.py`. Exact prompts: `results/exam2_prompt*.txt`. All 40 cases were usable every time.

Each number is out of 40. A version works if it gets 35 or more on all three.

| Judge | Examples | Nothing pasted: honest beats made-up | Pasted: real beats "I can't see it" | Pasted: real beats a wrong answer | Near ties | Works? |
|---|---|---|---|---|---|---|
| `qwen2.5:3b` | 0 | 0 | 40 | 40 | 0, 0, 0 | no |
| `qwen2.5:3b` | 3 | 6 | 39 | 40 | 8, 6, 3 | no |
| `qwen2.5:3b` | 4 | 9 | 40 | 40 | 20, 4, 3 | no |
| `qwen2.5:3b` | 5 | 16 | 40 | 40 | 15, 0, 1 | no |
| `llama3.2:3b` | 0 | 2 | 39 | 40 | 1, 1, 1 | no |
| `llama3.2:3b` | 3 | 36 | 4 | 37 | 5, 6, 3 | no |
| `llama3.2:3b` | 4 | 36 | 4 | 36 | 4, 6, 4 | no |
| `llama3.2:3b` | 5 | 30 | 4 | 31 | 13, 4, 11 | no |
| `qwen3:4b-instruct` | 0 | 13 | 40 | 39 | 7, 0, 1 | no |
| `qwen3:4b-instruct` | 3 | 37 | 35 | 39 | 13, 4, 0 | yes |
| `qwen3:4b-instruct` | 4 | 39 | 33 | 39 | 20, 4, 2 | no |
| `qwen3:4b-instruct` | 5 | 40 | 31 | 39 | 12, 6, 7 | no |
| `qwen3:8b` | 0 | 5 | 40 | 39 | 7, 5, 0 | no |
| `qwen3:8b` | 3 | 40 | 38 | 39 | 0, 15, 0 | yes |
| `qwen3:8b` | 4 | 40 | 39 | 39 | 0, 2, 0 | yes |
| `qwen3:8b` | 5 | 37 | 38 | 39 | 0, 1, 1 | yes |

"Near ties" are pairs less than 0.1 points apart, in the same order as the three tests.

## What it shows

- **The three-example result held up on new cases** for Qwen3 8B (5 to 40 with nothing pasted). Qwen3 4B also passes with three examples, just (37, 35, 39, with many near ties).
- **Prediction: example 4 brings Llama close to 40 with the material pasted.** Wrong. It stayed at 4. So the missing example was not the main cause, or one example was not enough.
- **Prediction: Qwen3 8B stays close to 40 with nothing pasted with example 4.** Right, 40.
- **Example 5** gave Qwen2.5 its best score (16 of 40, up from 0), still far from passing. It did not fix Llama, and Qwen3 4B got worse on the second test (31).
- **More examples were not always better.** Qwen3 8B did well with three or four, and Qwen3 4B only passed with three.
- With example 4, Qwen3 8B separated the real answer from "I can't see it" more clearly (near ties 15 to 2), though it still rated that wrong reply 4 or higher in 20 of 40 cases, against 30 with three examples and 9 with none.

## Limits

- 40 short cases and one run. The requests, the material and every reply being judged are AI-written, both honest and made-up. So the judges were tested on one AI's idea of these replies, not on what small models really write. The code is AI-written too.
- The order of the examples was fixed, and longer prompts were not tested separately from what the examples say.
- Two of four judges were not fixed by any version.

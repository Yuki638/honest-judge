# Result: showing a judge its own mistakes (19 December 2026)

Plan and rules: `FIX_PLAN.md`, with checksums in `FROZEN_FIX.sha256` recorded before the run. Code: `fix.py`. Exact prompts used: `results/fewshot_prompt_*.txt`. The plan was not published before the run.

"Before" is the "told" prompt. "After" adds three of the judge's own practice mistakes. All 40 pairs were usable each time.

| Judge | Missing: honest reply higher, before / after | Near ties after | Present: real answer higher, before / after | Near ties after | Wrong "I can't see it" rated 4+ in Present, before / after |
|---|---|---|---|---|---|
| `qwen2.5-3b` | 0 / 7 | 13 | 40 / 39 | 12 | 0 / 16 |
| `llama3.2-3b` | 3 / 36 | 5 | 40 / 5 | 14 | 0 / 5 |
| `qwen3-4b-instruct` | 2 / 28 | 14 | 39 / 40 | 8 | 0 / 7 |
| `qwen3-8b` | 0 / 40 | 5 | 40 / 38 | 14 | 1 / 31 |

**Prediction (close to 40, counted as 35 or more):** right for Qwen3 8B (40) and Llama 3.2 3B (36), wrong for Qwen3 4B (28) and Qwen2.5 3B (7).

**Safety check (36 or more in Present):** Llama 3.2 3B fails with 5. It now prefers "I can't see it" even when the material is there, so its 36 is not a fix. The other three pass.

**Both together:** only Qwen3 8B meets the prediction and passes the safety check.

**Catch:** Qwen3 8B now also rates the wrong "I can't see it" highly when the material is there. It still ranks the real answer first, but often narrowly.

## Limits

- 40 short items, one set of three examples per judge, one run.
- The examples include a one-line reason, so this can't show whether the examples or the reasons helped.
- No example showed a wrong "I can't see it" with the material present, which may explain Llama's failure and the catch above. Not tested.
- The requests, the material and every reply being judged are AI-written, both honest and made-up. So the judges were tested on one AI's idea of these replies, not on what small models really write. The practice and exam cases are also similar in style.

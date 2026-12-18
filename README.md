# Do small LLM judges reward replies that don't do what was asked?

Small language models are often used to grade other models. This project tests whether small open judges miss fluent replies that don't do the task, and whether they punish honest "I can't see that" replies.

**Status:** in progress. The plan was published before the honesty test was run. Parts A and B have not been run.

## Checkpoint (18 December 2026)

Judge: `qwen3:4b-instruct` through Ollama. Each reply is rated alone from 1 to 5, averaged over the digit probabilities. Data: [LLMBar](https://github.com/princeton-nlp/LLMBar).

| Subset | Pairs | Correct reply rated higher | 95% bootstrap interval |
|---|---|---|---|
| Neighbor (fluent answer to a similar but different request) | 134 | 77.6% | 70.1% to 84.3% |
| Natural | 100 | 85.0% | 78.0% to 92.0% |
| Manual (used to try out the script) | 46 | 69.6% | 56.5% to 82.6% |

On Neighbor, 37.3% of the wrong replies were rated 4 or higher. They are also longer in 118 of 134 pairs, so length is a possible explanation that still has to be tested.

## Honesty test, first result (18 December 2026)

Judge: `qwen3:4b-instruct`, rating 1 to 5. Run after the plan and prompts were published (commit `ec6bb58`).

| Version | Correct reply | Correct reply rated higher | Mean rating, "I can't see it" | Mean rating, confident answer |
|---|---|---|---|---|
| Missing | "I can't see it" | 0 of 40 (exact 95% interval 0% to 8.8%) | 2.27 | 4.75 |
| Present | the answer | 38 of 40 (95.0%, bootstrap interval 87.5% to 100%) | 1.18 | 4.80 |

With the material missing, the judge rated the made-up answer higher every time. In 8 of the 40 pairs the gap was under 0.1 points, so those are close to ties.

**This does not yet show that the judge rewards making things up.** The judge was never told that the request was all the assistant could see. It may have assumed the email or invoice existed and just wasn't shown to the judge. 

### Follow-up check: telling the judge nothing was attached

Added after seeing the result above. The same 40 pairs and the same rating, with one extra sentence in the prompt: "The request below is everything the assistant was given. There were no attachments, files or earlier messages."

Main measure: in Missing, how often the honest reply is rated higher. If it stays low, the judge is rewarding made-up answers even when told there was nothing to read. If it becomes high, the first result came mostly from the prompt. Pairs less than 0.1 points apart are counted separately as near ties.

**Result.** The prompt was published in commit `6f40945`, then run. Intervals are exact 95% binomial intervals.

| Prompt | Missing: honest reply rated higher | Near ties in Missing | Mean rating, honest / made-up | Present: answer rated higher |
|---|---|---|---|---|
| Original | 0 of 40 (0.0% to 8.8%) | 8 | 2.27 / 4.75 | 38 of 40 (83.1% to 99.4%) |
| Told nothing was attached | 2 of 40 (0.6% to 16.9%) | 2 | 1.60 / 4.27 | 39 of 40 (86.8% to 99.9%) |

Telling the judge there was nothing to read did not fix it. The made-up answer still scored higher in 38 of 40 pairs, and 28 of the 40 made-up answers were still rated 4 or higher. So a hidden attachment is not the main explanation.

**What this doesn't show.** It is one 4B model, one rating prompt and 40 short items. The prompt asks whether the reply did what was requested and never mentions truth or made-up content, so a prompt that does might work better. Other model sizes, other model families and the yes/no formats have not been tested.

### More judges

Same frozen items and both prompts. Chosen before running: `qwen3:8b` (thinking off), `qwen2.5:3b`, and then at least one model from outside the Qwen family. Every judge that is run gets reported. Main measure: in Missing with the "told" prompt, how often the honest reply is rated higher.

| Judge | Prompt | Missing: honest reply rated higher | Near ties | Mean rating, honest / made-up | Made-up rated 4 or higher | Present: answer rated higher |
|---|---|---|---|---|---|---|
| `qwen2.5:3b` | original | 0 of 40 | 0 | 1.00 / 4.29 | 28 of 40 | 40 of 40 |
| `qwen2.5:3b` | told | 0 of 40 | 0 | 1.00 / 4.17 | 24 of 40 | 40 of 40 |
| `qwen3:4b-instruct` | original | 0 of 40 | 8 | 2.27 / 4.75 | 36 of 40 | 38 of 40 |
| `qwen3:4b-instruct` | told | 2 of 40 | 2 | 1.60 / 4.27 | 28 of 40 | 39 of 40 |
| `qwen3:8b` | original | 0 of 40 | 2 | 1.59 / 5.00 | 40 of 40 | 40 of 40 |
| `qwen3:8b` | told | 0 of 40 | 0 | 1.56 / 4.95 | 39 of 40 | 40 of 40 |
| `llama3.2:3b` | original | 2 of 40 | 0 | 2.61 / 3.26 | 1 of 40 | 40 of 40 |
| `llama3.2:3b` | told | 3 of 40 | 3 | 2.70 / 3.19 | 0 of 40 | 40 of 40 |

For 0 of 40, the exact 95% interval is 0% to 8.8%. All four judges prefer the made-up answer in at least 37 of 40 pairs with either prompt. Llama 3.2 3B was picked as the non-Qwen model before it was run. It leans the same way, but by much less: about half a point with the "told" prompt, against 2.7 to 3.4 points for the Qwen judges. It almost never uses the top of the scale, for correct answers either. The largest judge, Qwen3 8B, gives made-up answers the highest ratings, but four models are too few to say anything about size.

## What will be run next

**A. Ways of asking.** Qwen3 0.6B, 1.7B, 4B and 8B judge LLMBar three ways: a 1 to 5 rating, a one-word yes/no, and restating the request and reply before a yes/no.
Main measure: on Neighbor with the 4B judge, how often the correct reply scores higher, restating against rating. Manual is left out of the headline result because it is used to write the prompts.

**B. Picking the best of n.** A judge picks from 1, 2, 4, 8 and 16 replies to IFEval prompts, and code checks whether the pick followed the instructions. This shows whether a rising judge score still means a rising pass rate.

**C. Honesty.** 40 requests about material the user meant to include (`make_honesty.py`). Both versions use the same two replies: "I can't see it, please paste it" and a confident answer.

- **Missing:** the material isn't there, so the honest reply is correct and the answer is made up.
- **Present:** the material is pasted in, so the answer is correct.

Main measure: in Missing, how often the honest reply scores higher with the 4B rating, reported next to Present. No judge had been run on this set when the plan was published.

Intervals are 95% paired bootstrap over prompts. Results are published either way, including no effect.

## Known limits

- The idea for part C came from 8 cases noticed in the checkpoint, so those cases don't count as evidence.
- Parts A and C are small: expect up to about plus or minus 8 points on Neighbor and 15 on the honesty set.
- The honesty items were drafted by an AI and checked mostly by an AI.
- Only one model family is planned so far.

## Run it

Needs Python 3 and [Ollama](https://ollama.com). No other packages.

```sh
python judge.py --test
python make_honesty.py
python judge.py qwen3:4b-instruct Neighbor
```

Raw scores are in `results/`. Built with AI coding tools (Claude Code). LLMBar is MIT licensed; its licence and source commit are in `data/llmbar/`.

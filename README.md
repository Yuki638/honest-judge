# Do small LLM judges reward replies that don't do what was asked?

Small language models are often used to grade other models. This project tests whether small open judges miss fluent replies that don't do the task, and whether they punish honest "I can't see that" replies.

**Status:** plan published before the main run. Only the first checkpoint below has been run.

## Checkpoint (18 December 2026)

Judge: `qwen3:4b-instruct` through Ollama. Each reply is rated alone from 1 to 5, averaged over the digit probabilities. Data: [LLMBar](https://github.com/princeton-nlp/LLMBar).

| Subset | Pairs | Correct reply rated higher | 95% bootstrap interval |
|---|---|---|---|
| Neighbor (fluent answer to a similar but different request) | 134 | 77.6% | 70.1% to 84.3% |
| Natural | 100 | 85.0% | 78.0% to 92.0% |
| Manual (used to try out the script) | 46 | 69.6% | 56.5% to 82.6% |

On Neighbor, 37.3% of the wrong replies were rated 4 or higher. They are also longer in 118 of 134 pairs, so length is a possible explanation that still has to be tested.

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

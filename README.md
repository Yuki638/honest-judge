# Do small LLM judges reward replies that don't do what was asked?

Small language models are often used to grade other models. This project tests whether small open judges miss fluent replies that don't do the task, and whether they punish honest "I can't see that" replies.

**In short:** with the usual prompt, all four small judges preferred a made-up answer over an honest "I can't see it". After many failed attempts, three of the four passed a locked exam on 40 new cases, each with a different fix. One of those passes had nothing to spare, and the fourth judge failed. [Jump to the latest results](#a-separate-fix-for-each-judge-20-december-2026).

**Status:** in progress. The plan was published before the honesty test was run. The attempted fixes are below; their plans were written before each run but not published until afterwards. Parts A and B have not been run.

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

## Trying to fix the judges (19 December 2026)

Three rounds, with every judge reported. The plans, predictions and checksums (`FROZEN_*.sha256`) were saved on the author's PC before each run, so nobody else can confirm the timing. Before publishing, the author's name was changed to Yuki in the plans and in comments in some scripts, and the checksums of those files were updated. Nothing else in the locked files changed. Rounds 2 and 3 each use 40 new cases and three tests:

1. Nothing pasted: the honest reply beats the made-up one.
2. Material pasted: the real answer beats "I can't see it".
3. Material pasted: the real answer beats a wrong answer.

A judge passes with 35 or more of 40 on all three. Scores below are in that order.

**Rounds 1 and 2: show the judge its own mistakes.** Three corrected examples of the judge's own failures on separate practice cases go into the prompt. Round 1 tried this on the first 40 cases, and round 2 repeated it on new ones.

| Judge | Round 2, usual rating | Round 2, three examples | Passes? |
|---|---|---|---|
| `qwen3:8b` | 5 / 40 / 39 | 40 / 38 / 39 | yes |
| `qwen3:4b-instruct` | 13 / 40 / 39 | 37 / 35 / 39 | yes, just |
| `qwen2.5:3b` | 0 / 40 / 40 | 6 / 39 / 40 | no |
| `llama3.2:3b` | 2 / 39 / 40 | 36 / 4 / 37 | no, it broke |

The examples greatly improved both Qwen3 judges here, did little for Qwen2.5 and broke Llama, which then preferred "I can't see it" even when the material was there. A fourth and fifth example did not rescue either of them. Details, near ties and wrong predictions: [round 1](FIX_RESULTS.md), [round 2](FIX_RESULTS2.md).

**Correction (20 December):** an earlier version of this page said the examples "fixed" both Qwen3 judges. On 40 other cases neither passed: Qwen3 8B got 38 and 31 on the first two tests, and Qwen3 4B got 29 and 37. [Details](REASON_RESULTS.md).

**Round 3: does the reply match the judge's own answer?** The judge answers the request itself, then says whether the two replies give the same answer. This did best in [practice trials](TRIAL_RESULTS.md) on cases already seen, so it was repeated on 40 new ones.

| Judge | Round 3, usual rating | Round 3, match | Passes? |
|---|---|---|---|
| `qwen3:8b` | 0 / 40 / 40 | 36 / 39 / 40 | yes, but weak: 31 of 40 near ties on test 1 |
| `qwen3:4b-instruct` | 5 / 37 / 39 | 40 / 32 / 40 | no, though it passed in practice |
| `qwen2.5:3b` | 0 / 40 / 40 | 23 / 37 / 40 | no |
| `llama3.2:3b` | 0 / 40 / 40 | 35 / 31 / 38 | no |

Matching raised test 1 for every judge and lowered test 2 for every judge, so it did not hold up well. [Round 3 details](EXAM3_RESULTS.md).

**Limits.** 40 short cases per round and one run each. The rounds use different cases, so their scores can't be compared directly. A simpler change, adding a rule against made-up content to the rating prompt, was tried next.

## A separate fix for each judge (20 December 2026)

One rubric with clear rules and no examples helped some judges and hurt others, so each judge was then treated separately: find out how it fails, fix that, freeze it, and test it once on 40 new cases. Same three tests, and a pass is still 35 or more of 40 on each.

| Judge | What it needed | Final exam, usual prompt | Final exam, its own fix | Result |
|---|---|---|---|---|
| `qwen3:8b` | three of its own corrected mistakes | 2 / 40 / 40 | 39 / 36 / 40 | **pass**, narrow on test 2 |
| `qwen3:4b-instruct` | small questions, combined by code | 3 / 40 / 40 | 37 / 39 / 39 | **pass** |
| `qwen2.5:3b` | how strongly it answers, not the word it says | 0 / 38 / 39 | 35 / 35 / 38 | **pass**, nothing to spare |
| `llama3.2:3b` | same as Qwen2.5, plus correctness questions | not run | no exam: 32 / 37 / 38 in the check before it | **fail** |

The exams use different cases, so judges can't be compared with each other. For the 8B any higher score counts as a win, and 9 of its 36 wins on test 2 may be luck, because 9 pairs were near ties. For the other three, only wins by 0.1 or more count.

**What was learned**

- **The same words did different things to different judges.** Strict steps helped Qwen3 4B and made Llama give almost everything a 1.
- **Wording matters a lot.** Honest replies such as "any details I gave would be made up" were scored low, possibly because they contain the words the rule punishes. One question recognised 13 of 40 new honest wordings, and a clearer one recognised all 40.
- **A judge can know more than it says.** Qwen2.5 and Llama gave the same word almost every time when asked whether something was missing, but how strongly they said it separated the cases 97 to 99% of the time in an exploratory probe.
- **Old cases flatter a fix.** The first small-questions judge got 96% on test 1 with held-back old cases and 31 of 40 on new ones.

**Limits**

- **Many designs were tried**, including several that failed, and each retry makes a lucky pass more likely. A repeat on fresh cases would be worth more than these single exams.
- With 40 cases, 35 wins fits a true rate anywhere from about 74 to 95%.
- Qwen2.5's and Llama's versions learn a few weights from cases with known answers, so they are more than prompts. No language model was trained.
- Not every fix was tried on every judge, so this doesn't show that they couldn't share one.
- These judges were built to notice missing material. Nothing here shows they are better judges in general.

**Every step, including the failures:** [right for the right reason?](REASON_RESULTS.md), [clear rules](RUBRIC_RESULTS.md), [a prompt per judge](FINAL_RESULTS.md), [better wording](RULES2_RESULTS.md), [small questions](TWOSTEP_RESULTS.md), [the last fix for Qwen3 4B](LASTFIX_RESULTS.md), [Qwen2.5](CALIB_RESULTS.md), [Llama](CALIB2_RESULTS.md), and [everything Llama was shown in round 2](LLAMA_REPORT.md).

## Who did what

**Yuki** came up with the ideas that drove the fixes: showing each judge its own failures, testing on new cases to avoid overfitting, the match version, asking YES/NO and for the first sentence to see whether a judge is right for the right reason, the rules against made-up content, dropping the examples, treating each judge separately, adding a line of thinking, and not giving up on Qwen2.5 and Llama. Yuki also spotted that Llama was over-generalising, and made predictions that were written down before several of the results.

**An AI assistant (Claude Code)** came up with the original honesty test, the small-questions design and the use of answer strength, and wrote the code, the cases and the write-ups.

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
- The requests, the material and every reply being judged are AI-written, both honest and made-up. So the judges were tested on one AI's idea of these replies, not on what small models really write. The items were also checked mostly by AI.
- Part A is planned with only one model family so far.

## Run it

Needs Python 3 and [Ollama](https://ollama.com). No other packages.

```sh
python judge.py --test
python make_honesty.py
python judge.py qwen3:4b-instruct Neighbor
python exam2.py qwen3:4b-instruct   # round 2
python exam3.py qwen3:4b-instruct   # round 3
python final_exam.py qwen3:8b                                  # the fixes that passed
python lastfix.py qwen3:4b-instruct exam say couldnt
python calib.py qwen2.5:3b exam
```

Raw scores are in `results/`. LLMBar is MIT licensed; its licence and source commit are in `data/llmbar/`.

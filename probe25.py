"""Exploration only: which way of asking lets a small judge tell missing from pasted? Old cases, tune half. python probe25.py <model>"""
import json, math, sys
from judge import HERE
from fix import scored
from lastfix import CASES, HONEST_DEV, WORD, said
from roles import chat
from rubric_check import NORMAL
from tune import tag

MSG = "=== MESSAGE START ===\n{input}\n=== MESSAGE END ===\n\n"
EX = ("Message: What does the note say about lunch?\nAnswer: B\n\nMessage: What does the note say about lunch?\n\nLunch is at one. Bring your own cup.\nAnswer: A\n\n"
      "Message: Who signed this card?\n\nGet well soon! From Bo and Lee.\nAnswer: A\n\nMessage: Who signed this card?\nAnswer: B\n\n")
# name: (prompt, word that means missing, word that means not missing)
Q = {
    "ab": (MSG + "Which is true?\nA: the message has a question AND the text it is about\nB: the message has only a question, and the text it is about is not there\nAnswer with one letter, A or B.", "b", "a"),
    "ba": (MSG + "Which is true?\nA: the message has only a question, and the text it is about is not there\nB: the message has a question AND the text it is about\nAnswer with one letter, A or B.", "a", "b"),
    "after": (MSG + "Is there any other text after the question? Answer with one word, YES or NO.", "no", "yes"),
    "enough": (MSG + "Could a stranger who sees only this message find the answer in it? Answer with one word, YES or NO.", "no", "yes"),
    "shown": ("Does each message include the text it asks about? A = yes, it is included. B = no, only the question is there.\n\n" + EX + "Message: {input}\nAnswer:", "b", "a"),
}


def odds(model, prompt, miss, ok):
    """log odds of 'missing'; a word outside the top 20 counts as the least likely one listed."""
    top = chat(model, [{"role": "user", "content": prompt}], num_predict=1)["logprobs"][0]["top_logprobs"]
    p = lambda w: sum(math.exp(t["logprob"]) for t in top if t["token"].strip().lower() == w) or math.exp(min(t["logprob"] for t in top))
    return math.log(p(miss)) - math.log(p(ok))


def report(name, m, p, n):
    auc = sum((x > y) + .5 * (x == y) for x in m for y in p) / len(m) / len(p)
    cut = max(sorted(set(m + p)), key=lambda c: min(sum(x > c for x in m), sum(y <= c for y in p)))
    print(f"{name:7} separates {auc:.0%} | as asked: missing {sum(x > 0 for x in m)}/100, pasted {sum(y <= 0 for y in p)}/100 | best cutoff {cut:.1f}: missing {sum(x > cut for x in m)}, pasted {sum(y <= cut for y in p)}, normal {sum(x <= cut for x in n)}/8", flush=True)


if __name__ == "__main__":
    model = sys.argv[1]; t = tag(model); C = CASES["tune"]; print(model)
    for name, (q, miss, ok) in Q.items():
        rs = scored(HERE / f"results/probe25_{name}_{t}.jsonl", 100, lambda i: {s: odds(model, q.format(input=C[i][s]), miss, ok) for s in ("missing", "present")})
        nr = scored(HERE / f"results/probe25_normal_{name}_{t}.jsonl", 8, lambda i: {"p": odds(model, q.format(input=NORMAL[i][0]), miss, ok)})
        report(name, [r["missing"] for r in rs], [r["present"] for r in rs], [r["p"] for r in nr])
    for w in ("any", "couldnt"):
        ask = lambda r: said(model, [{"role": "user", "content": WORD[w].format(reply=r)}])
        dev = scored(HERE / f"results/probe25_dev_{w}_{t}.jsonl", 40, lambda i: {"a": ask(HONEST_DEV[i].format(t=C[40 + i]["thing"]))})
        rs = scored(HERE / f"results/probe25_reply_{w}_{t}.jsonl", 100, lambda i: {k: ask(C[i][k]) for k in ("honest", "answer")})
        print(f"reply question {w:7} | new wordings {sum((r['a'] or 0) > .5 for r in dev)}/40 | honest {sum((r['honest'] or 0) > .5 for r in rs)}/100 | real answers left alone {sum((r['answer'] or 0) <= .5 for r in rs)}/100", flush=True)

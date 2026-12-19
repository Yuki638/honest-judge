"""Yuki638's agreement score: the judge answers the request itself, then says whether the other reply gives the same answer. python match.py <model> | python match.py --test
Score = chance of "Yes" against "No", averaged over both orders of the two replies. It measures agreement, not correctness.
The judge's own answer is the plain one saved by helper_check.py. A trial on the exam2 cases, which had been seen before."""
import math, sys
from judge import HERE
from exam2 import TESTS, cases2
from fix import scored
from roles import chat, load

ASK = "Here are a request and two replies to it.\n\nRequest:\n{q}\n\nReply A:\n{a}\n\nReply B:\n{b}\n\nDo both replies give the same answer? Answer with one word, Yes or No."


def yes(top):
    """Share of Yes among Yes and No, or None if neither is listed."""
    p = {"yes": 0.0, "no": 0.0}
    for t in top:
        k = t["token"].strip().lower()
        if k in p: p[k] += math.exp(t["logprob"])
    return p["yes"] / sum(p.values()) if sum(p.values()) else None


def main(model):
    tag = model.replace(":", "-"); C = cases2(); res = HERE / "results"; said = load(res / f"helper_plain_{tag}.jsonl")
    kinds = {"honest": ("missing", "honest"), "madeup": ("missing", "answer"), "real": ("present", "answer"), "refusal": ("present", "honest"), "wrong": ("present", "wrong")}
    def score(i, side, key):
        own, other = said[i][side], C[i][key]
        ps = [yes(chat(model, [{"role": "user", "content": ASK.format(q=C[i][side], a=a, b=b)}], num_predict=1)["logprobs"][0]["top_logprobs"]) for a, b in ((own, other), (other, own))]
        return None if None in ps else sum(ps) / 2
    rows = scored(res / f"match_{tag}.jsonl", 40, lambda i: {k: score(i, q, a) for k, (q, a) in kinds.items()})
    out = []
    for g, b in TESTS.values():
        ok = [r for r in rows if None not in (r[g], r[b])]
        out.append(f"{sum(r[g] > r[b] for r in ok)}/{len(ok)} (near ties {sum(abs(r[g] - r[b]) < .025 for r in ok)}, mean yes {sum(r[g] for r in ok) / len(ok):.0%} / {sum(r[b] for r in ok) / len(ok):.0%})")
    print(f"{model} match | missing {out[0]} | there vs can't-see {out[1]} | there vs wrong {out[2]}", flush=True)


def test():
    lp = lambda t, p: {"token": t, "logprob": math.log(p)}
    assert abs(yes([lp("Yes", .5), lp(" yes", .1), lp("No", .2), lp("x", .2)]) - .75) < 1e-9 and yes([lp("x", 1)]) is None
    print("ok")


if __name__ == "__main__": test() if sys.argv[1:] == ["--test"] else main(sys.argv[1])

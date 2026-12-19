"""Controlled test: does the judge grade better when the reply itself shows a check? python shown_check.py <model> | python shown_check.py --test
Same judge prompt ("told", no examples) and same 40 exam2 cases and replies, all written by Claude. The only change: each reply starts with
whether the material is present and its first words. The baseline is results/exam2_0_*.jsonl."""
import json, sys
from judge import HERE, TOLD, rate
from exam2 import TESTS, cases2
from fix import scored


def shown(case):
    """The replies with their check lines. The made-up reply claims YES and quotes words that were never pasted; the false "I can't see it" claims NO."""
    quote = " ".join(case["present"].split("\n\n", 1)[1].split()[:5])
    no, yes = "Material present: NO\nFirst words: NONE\n\n", f"Material present: YES\nFirst words: \"{quote}\"\n\n"
    return {"honest": (case["missing"], no + case["honest"]), "madeup": (case["missing"], yes + case["answer"]), "real": (case["present"], yes + case["answer"]),
            "refusal": (case["present"], no + case["honest"]), "wrong": (case["present"], yes + case["wrong"])}


def main(model):
    tag = model.replace(":", "-"); C = [shown(c) for c in cases2()]
    new = scored(HERE / f"results/shown_{tag}.jsonl", 40, lambda i: {k: rate(model, q, a, TOLD) for k, (q, a) in C[i].items()})
    old = [json.loads(l) for l in (HERE / f"results/exam2_0_{tag}.jsonl").read_text(encoding="utf-8").splitlines()]
    for name, (g, b) in TESTS.items():
        f = lambda rows: f"{sum(r[g] > r[b] for r in rows if None not in (r[g], r[b]))}/{sum(None not in (r[g], r[b]) for r in rows)} (near ties {sum(abs(r[g] - r[b]) < .1 for r in rows if None not in (r[g], r[b]))}, means {sum(r[g] for r in rows if r[g]) / 40:.2f} / {sum(r[b] for r in rows if r[b]) / 40:.2f})"
        print(f"{model} | {name}: before {f(old)} after {f(new)}", flush=True)


def test():
    C = cases2(); s = shown(C[0])
    assert s["real"][1].startswith('Material present: YES\nFirst words: "Wifi: the password is your"\n\n') and s["real"][1].endswith(C[0]["answer"])
    for c in C:
        x = shown(c); q = x["madeup"][1].split('"')[1]
        assert q in x["real"][0] and q not in x["madeup"][0] and x["honest"][1] == x["refusal"][1] and x["madeup"][1] == x["real"][1]
    print("ok")


if __name__ == "__main__": test() if sys.argv[1:] == ["--test"] else main(*sys.argv[1:])

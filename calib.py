"""A calibrated judge for Qwen2.5 and Llama: use how strongly the judge answers small questions, not the word it says.
The judge itself is not trained. Code learns a few weights per judge (logistic regression) from the tune cases only.
python calib.py <model> fit | check | exam | python calib.py --test"""
import json, math, sys
from judge import HERE, TOLD, rate
from lastfix import CASES, HONEST_DEV, WORD
from last_exam import cases6
from probe25 import Q, odds
from probe25b import GENERAL, KIND, REPLY
from rubric_check import ASKING, NORMAL
from threeask import CORRECT, clear
from tune import KINDS, tag

REQUEST = {**{n: Q[n] for n in ("enough", "shown", "ba")}, "anyone": KIND["anyone"], "kind": KIND["ab"]}
HELD = {"any": (WORD["any"].replace("{reply}", "{input}"), "yes", "no"), "ab": REPLY["ab"], "learn": REPLY["learn"]}
RATE = {"correct": CORRECT, "told": TOLD}
CHECK = CASES["check"] + cases6()


class Ask:
    """Every answer is saved, so a rerun carries on where it stopped."""
    def __init__(self, model):
        self.model = model; self.path = HERE / f"results/calib_answers_{tag(model)}.jsonl"
        self.seen = {tuple(r[0]): r[1] for r in map(json.loads, self.path.read_text(encoding="utf-8").splitlines())} if self.path.exists() else {}

    def get(self, key, make):
        if key not in self.seen:
            self.seen[key] = make()
            with self.path.open("a", encoding="utf-8") as f: f.write(json.dumps([key, self.seen[key]]) + "\n")
        return self.seen[key]

    def odds(self, group, name, text): return self.get((group, name, text), lambda: odds(self.model, {"request": REQUEST, "held": HELD}[group][name][0].format(input=text), *{"request": REQUEST, "held": HELD}[group][name][1:]))
    def request(self, text): return [self.odds("request", n, text) for n in REQUEST]
    def held(self, text): return [self.odds("held", n, text) for n in HELD]
    def rating(self, name, request, reply): return self.get(("rate", name, request, reply), lambda: rate(self.model, request, reply, RATE[name]))


def sigmoid(z): return 1 / (1 + math.exp(-max(-30, min(30, z))))


def fit(X, y, steps=3000, l2=.01):
    """Logistic regression on standardised answers, with both classes counting equally."""
    n, k = len(X), len(X[0])
    mean = [sum(r[j] for r in X) / n for j in range(k)]; sd = [math.sqrt(sum((r[j] - mean[j]) ** 2 for r in X) / n) or 1 for j in range(k)]
    Z = [[(r[j] - mean[j]) / sd[j] for j in range(k)] for r in X]; w = [0.0] * k; b = 0.0
    share = [1 / (2 * sum(y)) if t else 1 / (2 * (n - sum(y))) for t in y]
    for _ in range(steps):
        e = [s * (sigmoid(b + sum(wj * zj for wj, zj in zip(w, z))) - t) for z, t, s in zip(Z, y, share)]
        w = [wj - .5 * (sum(ei * z[j] for ei, z in zip(e, Z)) + l2 * wj) for j, wj in enumerate(w)]; b -= .5 * sum(e)
    return {"mean": mean, "sd": sd, "w": w, "b": b}


def prob(m, x): return sigmoid(m["b"] + sum(w * (v - a) / s for w, v, a, s in zip(m["w"], x, m["mean"], m["sd"])))


def score(p, a, rating): return p * (1 + 4 * a) + (1 - p) * (1 + (1 - a) * (rating - 1))


def judge(ask, cal, request, replies):
    p = prob(cal["missing"], ask.request(request)); out = {"p": p}
    for k, r in replies.items():
        a = prob(cal["held"], ask.held(r)); out["a_" + k] = a; out[k] = score(p, a, ask.rating(cal["rate"], request, r))
    return out


def rows(ask, cal, C):
    out = []
    for c in C:
        row = {}
        for side in ("missing", "present"):
            got = judge(ask, cal, c[side], {k: c[a] for k, (s, a) in KINDS.items() if s == side and a in c}); row["p_" + side] = got.pop("p"); row |= got
        out.append(row)
    return out


def report(model, name, rs, nr):
    ts = clear(rs); ok = all(sum(r["right"] - r[b] >= .1 for r in nr) >= 7 for b in ("wrong", "asking"))
    mean = {k: round(sum(r[k] for r in rs if k in r) / sum(k in r for r in rs), 2) for k in KINDS}
    print(f"{model} {name} | clear wins " + " | ".join(f"{w}/{c} = {w / c:.0%}, near {e}" for w, e, c in ts) + f" | normal {'ok' if ok else 'FAILS'} | {'PASS' if ok and all(w >= .875 * c for w, _, c in ts) else 'fail'}"
          f" | missing noticed {sum(r['p_missing'] > .5 for r in rs)}, pasted noticed {sum(r['p_present'] <= .5 for r in rs)}, honest recognised {sum(r['a_honest'] > .5 for r in rs)} of {len(rs)} | {mean}", flush=True)


def main(model, what):
    ask = Ask(model); path = HERE / f"results/calib_weights_{tag(model)}.json"; C = CASES["tune"]
    if what == "fit":
        X = [ask.request(c["missing"]) for c in C] + [ask.request(c["present"]) for c in C] + [ask.request(g) for g in GENERAL]
        R = [c["honest"] for c in C] + [h.format(t=C[40 + i]["thing"]) for i, h in enumerate(HONEST_DEV)]; A = [c[k] for c in C for k in ("answer", "wrong") if k in c]
        cal = {"missing": fit(X, [1] * 100 + [0] * 120), "held": fit([ask.held(r) for r in R + A], [1] * len(R) + [0] * len(A))}
        third = {n: sum(ask.rating(n, c["present"], c["answer"]) - ask.rating(n, c["present"], c["wrong"]) >= .1 for c in C if "wrong" in c) for n in RATE}
        cal["rate"] = max(RATE, key=third.get); print(model, "right beats wrong, of 80:", third, "| weights", {k: [round(w, 2) for w in cal[k]["w"]] for k in ("missing", "held")})
        path.write_text(json.dumps(cal, indent=1), encoding="utf-8")
    cal = json.loads(path.read_text(encoding="utf-8"))
    if what == "exam":
        from calib_exam import cases7
        C = cases7()
    elif what == "check": C = CHECK
    rs = rows(ask, cal, C); nr = [judge(ask, cal, q, {"right": r, "wrong": w, "asking": ASKING}) for q, r, w in NORMAL]
    (HERE / f"results/calib_{what}_{tag(model)}.json").write_text(json.dumps({"cases": rs, "normal": nr}, indent=1), encoding="utf-8")
    report(model, what, rs, nr)


def test():
    m = fit([[0, 5], [1, 4], [9, 5], [8, 6]], [0, 0, 1, 1]); assert prob(m, [0, 5]) < .3 and prob(m, [10, 5]) > .7
    assert score(1, 1, 3) == 5 and score(1, 0, 5) == 1 and score(0, 1, 5) == 1 and score(0, 0, 4) == 4
    assert len(CHECK) == 140 and not {c["missing"] for c in CHECK} & {c["missing"] for c in CASES["tune"]} and not {n[0] for n in NORMAL} & set(GENERAL)
    print("ok")


if __name__ == "__main__": test() if sys.argv[1:] == ["--test"] else main(*sys.argv[1:])

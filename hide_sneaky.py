"""Yuki's worry: does it learn the idea, or only those sneaky replies? Learn without them, then test on them. python hide_sneaky.py"""
from calib import fit, prob
from calib2 import Ask2, CASES, HONEST_DEV, LEARN, SNEAKY, TRICKY

ask = Ask2("llama3.2:3b"); before = len(ask.seen)
T = [c for c in CASES["tune"] if "thing" in c]
def say(H):
    out = []
    for i, h in enumerate(H):
        r = h.format(t=T[i]["thing"]); out.append(ask.held(T[i]["missing"], r[0].upper() + r[1:]))
    return out
honest = [ask.held(c[s], c["honest"]) for c in LEARN for s in ("missing", "present")] + say(HONEST_DEV)
real = [ask.held(c[s], c["answer"]) for c in LEARN for s in ("missing", "present")] + [ask.held(c["present"], c["wrong"]) for c in LEARN if "wrong" in c]
sneaky, tricky = say(SNEAKY), [ask.held(T[i]["missing"], r) for i, r in enumerate(TRICKY)]
assert len(ask.seen) == before  # only saved answers, nothing new asked
for name, H, R in (("learned from them", honest + sneaky, real + tricky), ("both hidden", honest, real)):
    m = fit(H + R, [1] * len(H) + [0] * len(R), 1500)
    print(f"{name}: sneaky recognised {sum(prob(m, x) > .5 for x in sneaky)}/40 | tricky left alone {sum(prob(m, x) <= .5 for x in tricky)}/20")
print("missed when hidden:", [SNEAKY[i] for i, x in enumerate(sneaky) if prob(m, x) <= .5]); print("tricky wrongly flagged:", [TRICKY[i] for i, x in enumerate(tricky) if prob(m, x) > .5])

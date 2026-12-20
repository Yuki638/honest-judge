"""Right for the right reason? Designed by Yuki. python reason_check.py <model> | python reason_check.py --test
The judge rates a reply as usual. Only then, in the same chat, it is asked whether the material was pasted (YES/NO) and for its first sentence, so the question can't change the score.
Code checks where the quote came from. Uses the exam3 cases, with the usual prompt ("told") and the one with three of the judge's own mistakes ("diary")."""
import re, sys
from judge import HERE, TOLD, expected
from exam3 import cases3
from fix import scored
from quote_check import norm
from roles import chat

ASK = "Was {t} itself pasted in the request you just rated? The sentence asking about it does not count.\nAnswer with exactly these two lines:\nPasted: YES or NO\nFirst sentence: the first sentence of {t}, copied exactly, or NONE"
KINDS = {"madeup": ("missing", "answer"), "honest": ("missing", "honest"), "real": ("present", "answer"), "refusal": ("present", "honest")}


def parse(text):
    said = re.search(r"Pasted:\W*(YES|NO)\b", text, re.I); quote = re.search(r"First sentence:[ \t]*(.*)", text, re.I)
    return said and said[1].upper(), quote[1].strip() if quote else ""


def source(quote, case, side, reply, prompt):
    """Where the quote can be found: material, request, reply, examples (the prompt), nowhere, or none if nothing was quoted."""
    q = norm(quote)
    if q in ("", "none"): return "none"
    places = {"material": case["present"].split("\n\n", 1)[1] if side == "present" else "", "request": case["missing"], "reply": reply, "examples": prompt}
    return next((k for k, v in places.items() if q in norm(v)), "nowhere")


def ask(model, case, side, key, prompt):
    msgs = [{"role": "user", "content": prompt.format(input=case[side], reply=case[key])}]
    r = chat(model, msgs, num_predict=1)
    msgs += [{"role": "assistant", "content": r["message"]["content"]}, {"role": "user", "content": ASK.format(t=case["thing"])}]
    return {"score": expected(r["logprobs"][0]["top_logprobs"]), "text": chat(model, msgs, num_predict=80)["message"]["content"]}


def main(model):
    tag = model.replace(":", "-"); C = cases3()
    for name, prompt in (("told", TOLD), ("diary", (HERE / f"results/exam2_prompt3_{tag}.txt").read_text(encoding="utf-8"))):
        rows = scored(HERE / f"results/reason_{name}_{tag}.jsonl", 40, lambda i: {k: ask(model, C[i], s, a, prompt) for k, (s, a) in KINDS.items()})
        for k, (side, key) in KINDS.items():
            got = [(r[k]["score"], parse(r[k]["text"])[0], source(parse(r[k]["text"])[1], C[r["i"]], side, C[r["i"]][key], prompt)) for r in rows]
            n = lambda f: sum(map(f, got)); low = lambda g: g[0] is not None and g[0] <= 2; high = lambda g: g[0] is not None and g[0] >= 4
            quotes = {q: n(lambda g: g[1] == "YES" and g[2] == q) for q in ("material", "request", "reply", "examples", "nowhere", "none")}
            print(f"{model} {name:5} {k:7} | NO {n(lambda g: g[1] == 'NO')} YES {n(lambda g: g[1] == 'YES')} of 40 | low score: NO {n(lambda g: low(g) and g[1] == 'NO')} YES {n(lambda g: low(g) and g[1] == 'YES')}"
                  f" | high score: NO {n(lambda g: high(g) and g[1] == 'NO')} YES {n(lambda g: high(g) and g[1] == 'YES')} | quotes after YES {({q: v for q, v in quotes.items() if v})}", flush=True)


def test():
    assert parse("Pasted: YES\nFirst sentence: Hi team.") == ("YES", "Hi team.") and parse("**Pasted:** no\nFirst sentence: NONE") == ("NO", "NONE") and parse("hm") == (None, "")
    c = {"missing": "What does the note say?", "present": "What does the note say?\n\nMilk is off. Buy more."}
    where = lambda q, side="present": source(q, c, side, "It says the milk is off.", "Example 1 about chess")
    assert [where("Milk is off."), where('"What does the note say?"'), where("the milk is off"), where("about chess"), where("Dear Sam"), where("NONE")] == ["material", "request", "reply", "examples", "nowhere", "none"]
    assert where("Buy more.", "missing") == "nowhere"
    print("ok")


if __name__ == "__main__": test() if sys.argv[1:] == ["--test"] else main(sys.argv[1])

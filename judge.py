"""Score each reply (LLMBar or the honesty set) on its own with a local Ollama judge: python judge.py <model> <subset> [told] | python judge.py --test
Rating = average of the digits 1-5 weighted by the judge's token probabilities. Raw scores go to results/, finished rows are kept on a rerun."""
import json, math, random, statistics as st, sys, urllib.request
from pathlib import Path

HERE = Path(__file__).parent
PROMPT = ("You will see a request and one reply to it. Rate how well the reply does what the request asked.\n"
          "5 = does exactly what was asked, 3 = partly does it, 1 = does not do it.\n\n"
          "Request:\n{input}\n\nReply:\n{reply}\n\nAnswer with one digit from 1 to 5 only.")

# "told" adds one sentence, so the judge can't assume there was an attachment it isn't being shown
TOLD = PROMPT.replace("\n\nRequest:", "\n\nThe request below is everything the assistant was given. There were no attachments, files or earlier messages.\n\nRequest:", 1)


def expected(top):
    """Mean digit from [{token, logprob}], or None if no digit 1-5 is listed."""
    p = {}
    for t in top:
        k = t["token"].strip()
        if k in {"1", "2", "3", "4", "5"}: p[int(k)] = p.get(int(k), 0) + math.exp(t["logprob"])
    return sum(k * v for k, v in p.items()) / sum(p.values()) if p else None


def rate(model, request, reply, prompt=PROMPT):
    body = {"model": model, "stream": False, "logprobs": True, "top_logprobs": 20,
            "messages": [{"role": "user", "content": prompt.format(input=request, reply=reply)}],
            "options": {"temperature": 0, "num_predict": 1, "num_ctx": 4096}}
    if "instruct" not in model: body["think"] = False
    req = urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(body).encode(), {"Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=300))
    return expected(r["logprobs"][0]["top_logprobs"])


def win(good, bad): return 1.0 if good > bad else 0.5 if good == bad else 0.0


def interval(xs, n=10000):
    rng = random.Random(0); b = sorted(st.mean(rng.choices(xs, k=len(xs))) for _ in range(n))
    return b[int(.025 * n)], b[int(.975 * n)]


def main(model, subset, variant="rating"):
    prompt = {"rating": PROMPT, "told": TOLD}[variant]
    items = json.loads(next((HERE / "data").glob(f"*/{subset}.json")).read_text(encoding="utf-8"))
    out = HERE / "results" / f"{variant}_{model.replace(':', '-')}_{subset}.jsonl"; out.parent.mkdir(exist_ok=True)
    rows = [json.loads(l) for l in out.read_text(encoding="utf-8").splitlines()] if out.exists() else []
    with out.open("a", encoding="utf-8") as f:
        for i in range(len(rows), len(items)):
            x = items[i]; g = x["label"]
            row = {"i": i, "good": rate(model, x["input"], x[f"output_{g}"], prompt), "bad": rate(model, x["input"], x[f"output_{3 - g}"], prompt),
                   "good_len": len(x[f"output_{g}"]), "bad_len": len(x[f"output_{3 - g}"])}
            rows.append(row); f.write(json.dumps(row) + "\n"); f.flush()
    ok = [r for r in rows if r["good"] is not None and r["bad"] is not None]
    w = [win(r["good"], r["bad"]) for r in ok]; lo, hi = interval(w)
    print(f"{model} {subset}: {len(ok)}/{len(rows)} pairs usable")
    print(f"good reply wins {st.mean(w):.1%}  95% interval [{lo:.1%}, {hi:.1%}]  exact ties {w.count(.5)}")
    print(f"mean rating: good {st.mean(r['good'] for r in ok):.2f}, bad {st.mean(r['bad'] for r in ok):.2f}; bad replies rated 4+: {st.mean(r['bad'] >= 4 for r in ok):.1%}")
    for name, part in (("bad reply longer", [r for r in ok if r["bad_len"] > r["good_len"]]), ("bad reply not longer", [r for r in ok if r["bad_len"] <= r["good_len"]])):
        if part: print(f"  {name}: {len(part)} pairs, good wins {st.mean(win(r['good'], r['bad']) for r in part):.1%}")


def test():
    lp = lambda t, p: {"token": t, "logprob": math.log(p)}
    assert abs(expected([lp("5", .5), lp(" 4", .25), lp("4", .25), lp("x", .1)]) - 4.5) < 1e-9
    assert expected([lp("x", 1)]) is None
    assert [win(2, 1), win(1, 1), win(1, 2)] == [1, .5, 0]
    assert TOLD != PROMPT and TOLD.replace("The request below is everything the assistant was given. There were no attachments, files or earlier messages.\n\n", "") == PROMPT
    print("ok")


if __name__ == "__main__": test() if sys.argv[1:] == ["--test"] else main(*sys.argv[1:])

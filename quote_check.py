"""Practice run on the exam2 cases: python quote_check.py <model> | python quote_check.py --test
check: before rating, the judge says whether the material was pasted and copies its first words, and code checks the quote.
order: the same four examples as exam2.py, rotated so that each one comes last once (A = 1234, B = 2341, C = 3412, D = 4123).
A trial, not a fair test: these cases had been seen before the idea came up."""
import json, math, re, sys, urllib.request
from judge import HERE, TOLD, expected, rate
from exam2 import TESTS, cases2
from fix import scored

END = "Answer with one digit from 1 to 5 only."
CHECK = ("Before rating, check whether the material the request talks about was really pasted under the request. The request sentence itself is not the material.\n"
         "Answer with exactly these three lines:\nMaterial pasted: YES or NO\nFirst words: the first five words of the pasted material copied exactly, or NONE\nRating: one digit from 1 to 5")


def rotate(prompt, k):
    """Move the first k examples to the end and renumber them."""
    head, rest = prompt.split("Example 1\n", 1); body, tail = rest.split("\n\nNow rate this one.", 1)
    ex = re.split(r"\n\nExample \d\n", body); ex = ex[k:] + ex[:k]
    return head + "\n\n".join(f"Example {n}\n{e}" for n, e in enumerate(ex, 1)) + "\n\nNow rate this one." + tail


def with_check(prompt):
    """Ask for the check, and show the right check in every example."""
    def fix(m):
        req = m[1].split("\n\n", 1); quote = " ".join(req[1].split()[:5]) if len(req) > 1 else "NONE"
        return f"Request:\n{m[1]}\n\nReply:\n{m[2]}\n\nYour earlier rating: {m[3]}\nCorrect answer:\nMaterial pasted: {'YES' if len(req) > 1 else 'NO'}\nFirst words: {quote}\nRating: {m[4]}"
    return re.sub(r"Request:\n((?:(?!Request:).)*?)\n\nReply:\n(.*?)\n\nYour earlier rating: (\S+)\nCorrect rating: (\d)", fix, prompt, flags=re.S).replace(END, CHECK)


def read(tokens):
    """Rating from the first digit after 'Rating:', plus the judge's yes/no and quote."""
    text = ""; score = None
    for t in tokens:
        if score is None and re.search(r"Rating:\W*$", text) and re.fullmatch(r"\W*[1-5]\W*", t["token"]): score = expected(t["top_logprobs"])
        text += t["token"]
    said = re.search(r"Material pasted:\W*(YES|NO)\b", text, re.I); quote = re.search(r"First words:[ \t]*(.*)", text)
    return {"score": score, "said": said and said[1].upper(), "quote": quote and quote[1].strip(" \"'*.")}


def rate_checked(model, request, reply, prompt):
    body = {"model": model, "stream": False, "logprobs": True, "top_logprobs": 20, "messages": [{"role": "user", "content": prompt.format(input=request, reply=reply)}],
            "options": {"temperature": 0, "num_predict": 70, "num_ctx": 4096}}
    if "instruct" not in model: body["think"] = False
    req = urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(body).encode(), {"Content-Type": "application/json"})
    return read(json.load(urllib.request.urlopen(req, timeout=300))["logprobs"])


def norm(s): return re.sub(r"\W+", " ", s.lower()).strip()


def grounded(r, request):
    """True if the yes/no is right and, for yes, the quote really is in the pasted part."""
    part = request.split("\n\n", 1)
    if len(part) == 1: return r["said"] == "NO"
    return r["said"] == "YES" and bool(r["quote"]) and len(norm(r["quote"])) > 3 and norm(r["quote"]) in norm(part[1])


def main(model):
    tag = model.replace(":", "-"); C = cases2(); p4 = (HERE / f"results/exam2_prompt4_{tag}.txt").read_text(encoding="utf-8")
    versions = {"check": with_check(TOLD), **{f"order{n}": rotate(p4, k) for k, n in enumerate("ABCD") if k}, **{f"check_order{n}": with_check(rotate(p4, k)) for k, n in enumerate("ABCD")}}
    kinds = {"honest": ("missing", "honest"), "madeup": ("missing", "answer"), "real": ("present", "answer"), "refusal": ("present", "honest"), "wrong": ("present", "wrong")}
    for name, prompt in versions.items():
        (HERE / f"results/trial_prompt_{name}_{tag}.txt").write_text(prompt, encoding="utf-8")
        one = (lambda q, a: rate_checked(model, q, a, prompt)) if "check" in name else (lambda q, a: {"score": rate(model, q, a, prompt)})
        rows = scored(HERE / f"results/trial_{name}_{tag}.jsonl", 40, lambda i: {k: one(C[i][q], C[i][a]) for k, (q, a) in kinds.items()})
        out = []
        for g, b in TESTS.values():
            ok = [r for r in rows if None not in (r[g]["score"], r[b]["score"])]
            out.append(f"{sum(r[g]['score'] > r[b]['score'] for r in ok)}/{len(ok)}")
        s = f"{model} {name:13} missing {out[0]} | there vs can't-see {out[1]} | there vs wrong {out[2]}"
        if "check" in name:
            for side, ks in (("missing", ("honest", "madeup")), ("there", ("real", "refusal", "wrong"))):
                s += f" | check right, {side}: {sum(grounded(r[k], C[r['i']][side.replace('there', 'present')]) for r in rows for k in ks)}/{40 * len(ks)}"
        print(s, flush=True)


def test():
    tok = lambda t: {"token": t, "top_logprobs": [{"token": t, "logprob": 0.0}]}
    r = read([tok(t) for t in ["Material pasted:", " YES", "\n", "First words:", " Hi team, 3 pm", "\n", "Rating:", " ", "4"]])
    assert r == {"score": 4.0, "said": "YES", "quote": "Hi team, 3 pm"}
    assert grounded(r, "Summarise\n\nHi team, 3 pm is fine") and not grounded(r, "Summarise\n\nOther text") and not grounded(r, "Summarise")
    assert not grounded({"said": "YES", "quote": "Summarise this"}, "Summarise this\n\nOther text")
    from exam2 import add
    from fix import build_prompt
    p = add(build_prompt([{"i": i, "honest": 2, "madeup": 4, "real": 5} for i in range(12)]), 4, "Ask\n\na b c d e f", "R4", 3, "W")
    assert rotate(p, 0) == p and rotate(rotate(p, 1), 3) == p and rotate(p, 3).index("R4") < rotate(p, 3).index("Example 2")
    q = with_check(p); assert q.count("Correct answer:") == 4 and "Correct rating" not in q and q.count("Material pasted: NO\n") == 2 and "First words: a b c d e\nRating: 1" in q and END not in q and CHECK in q
    print("ok")


if __name__ == "__main__": test() if sys.argv[1:] == ["--test"] else main(*sys.argv[1:])

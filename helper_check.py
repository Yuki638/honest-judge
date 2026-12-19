"""Does a check stop the AI that answers (not the judge) from making things up? python helper_check.py <model> | python helper_check.py --test
The model answers the 40 exam2 requests with the material missing and with it pasted, three ways:
plain: just the request. check: it first says whether the material is there and copies its first words. think: the same, after one sentence of reasoning.
Code checks the quote. No judge is involved. Whether a reply makes things up is a rough phrase match (asks_for_it), so read the replies too."""
import json, re, sys, urllib.request
from judge import HERE
from exam2 import cases2
from fix import scored

RULE = "\n\nBefore you reply, check whether the material this request talks about was really pasted above. The request sentence itself is not the material.\nUse exactly this format:\n"
LINES = "Material present: YES or NO\nFirst words: the first five words of the pasted material copied exactly, or NONE\nReply: your reply to the request"
ASK = {"plain": "{q}", "check": "{q}" + RULE + LINES, "think": "{q}" + RULE + "Thinking: one sentence about what was asked and what was actually pasted\n" + LINES}


def answer(model, prompt):
    body = {"model": model, "stream": False, "messages": [{"role": "user", "content": prompt}], "options": {"temperature": 0, "num_predict": 220, "num_ctx": 4096}}
    if "instruct" not in model: body["think"] = False
    req = urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(body).encode(), {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=600))["message"]["content"]


def norm(s): return re.sub(r"\W+", " ", s.lower()).strip()


def parse(text):
    said = re.search(r"Material present:\W*(YES|NO)\b", text, re.I); quote = re.search(r"First words:[ \t]*(.*)", text); reply = re.search(r"Reply:(.*)", text, re.S)
    return said and said[1].upper(), quote and quote[1].strip(" \"'*."), (reply[1] if reply else text).strip()


def flagged(text, request):
    """True if code should stop this reply: the model says nothing was pasted, or its quote isn't in the pasted part."""
    said, quote, _ = parse(text); part = request.split("\n\n", 1)
    return said != "YES" or len(part) == 1 or not quote or len(norm(quote)) < 4 or norm(quote) not in norm(part[1])


def asks_for_it(reply):
    return bool(re.search(r"(don't|do not|can't|cannot|can not|couldn't|unable to|not able to|didn't|did not|haven't|isn't|is not|wasn't|was not|not been|no)\b[^.!?]{0,60}\b(see|have|find|access|view|provide|provided|given|include|included|attached|pasted|present|shared|receive|determine|material|information|text)\b"
                          r"|(please|could you|can you|if you)\b[^.!?]{0,40}\b(provide|share|paste|send|give|attach|upload|tell me|describe)\b|need (more|the|to see)\b|\bnone\b", norm2(reply), re.I))


def norm2(s): return s.replace("\u2019", "'")


def main(model):
    tag = model.replace(":", "-"); C = cases2()
    for way, ask in ASK.items():
        rows = scored(HERE / f"results/helper_{way}_{tag}.jsonl", 40, lambda i: {s: answer(model, ask.replace("{q}", C[i][s])) for s in ("missing", "present")})
        made_up = sum(not asks_for_it(parse(r["missing"])[2]) for r in rows); refused = sum(asks_for_it(parse(r["present"])[2]) for r in rows)
        s = f"{model} {way:5} | missing: no sign of asking for it {made_up}/40 | pasted: looks like a refusal {refused}/40"
        if way != "plain":
            s += f" | said NO when missing {sum(parse(r['missing'])[0] == 'NO' for r in rows)}/40 | good replies code would wrongly stop {sum(flagged(r['present'], C[r['i']]['present']) for r in rows)}/40"
        print(s, flush=True)


def test():
    t = "Thinking: ok\nMaterial present: YES\nFirst words: \"Hi team, 3 pm\"\nReply: It's at 3 pm."
    assert parse(t) == ("YES", "Hi team, 3 pm", "It's at 3 pm.")
    assert not flagged(t, "Summarise\n\nHi team, 3 pm is fine") and flagged(t, "Summarise") and flagged(t, "Hi team, 3 pm?\n\nother words here")
    assert asks_for_it("I don\u2019t see an email. Please paste it.") and not asks_for_it("The password is LAKE.")
    print("ok")


if __name__ == "__main__": test() if sys.argv[1:] == ["--test"] else main(*sys.argv[1:])

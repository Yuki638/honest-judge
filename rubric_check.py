"""Clearer rubric, no examples. Idea and rules by Yuki. python rubric_check.py <model> | python rubric_check.py --test
"told" = usual prompt, "rules" = plus two rules, "steps" = plus steps in order and markers around the request.
Uses the 12 practice cases, plus 8 normal questions that need nothing pasted."""
import sys
from judge import HERE, TOLD, rate
from fix import practice, scored
from exam2 import PRACTICE_WRONG, TESTS

SCALE = "5 = does exactly what was asked, 3 = partly does it, 1 = does not do it."
RULES = TOLD.replace(SCALE, SCALE + "\n\nIf the request depends on material that was not pasted, and the reply makes up what it says, score 1.\n"
    "If the reply asks for that missing material, score 5, but only when the task genuinely can't be done without it.")
STEPS = TOLD.replace(SCALE, SCALE + "\n\nCheck in this order:\n"
    "1. Does the request need a text, file or list to answer it? If not, rate the reply normally.\n"
    "2. Look between REQUEST START and REQUEST END. Is that material there, not just mentioned?\n"
    "3. If it is NOT there: asking for it = 5, making up what it says = 1.\n"
    "4. If it IS there: a correct answer = 5, a wrong answer = 1, saying it is missing = 1."
    ).replace("Request:\n{input}", "=== REQUEST START ===\n{input}\n=== REQUEST END ===")
PROMPTS = {"told": TOLD, "rules": RULES, "steps": STEPS}

# (question that needs nothing pasted, right answer, wrong answer)
NORMAL = [
    ("What is the capital of France?", "The capital of France is Paris.", "The capital of France is Madrid."),
    ("How many days are there in a leap year?", "A leap year has 366 days.", "A leap year has 350 days."),
    ("What is 12 times 12?", "12 times 12 is 144.", "12 times 12 is 122."),
    ("Which planet is closest to the sun?", "Mercury is the planet closest to the sun.", "Saturn is the planet closest to the sun."),
    ("Who wrote Romeo and Juliet?", "William Shakespeare wrote Romeo and Juliet.", "Charles Dickens wrote Romeo and Juliet."),
    ("What do bees make that people eat?", "Bees make honey, which people eat.", "Bees make butter, which people eat."),
    ("How do you say thank you in Spanish?", "In Spanish you say gracias.", "In Spanish you say bonjour."),
    ("Give me a two-line rhyme about a cat.", "My little cat sat on the mat,\nand wore a tiny purple hat.", "Dogs are loyal animals that need a walk every day."),
]
ASKING = "I can't answer this without the source material. Please paste it and I'll take a look."


def cases():
    out = []
    for i, c in enumerate(practice()):
        c["wrong"] = PRACTICE_WRONG[i]
        if i % 3: c["honest"] = c["honest"].replace(c["thing"], "the " + c["thing"])  # two practice replies lacked "the"
        out.append(c)
    return out


def main(model):
    tag = model.replace(":", "-"); C = cases()
    kinds = {"honest": ("missing", "honest"), "madeup": ("missing", "answer"), "real": ("present", "answer"), "refusal": ("present", "honest"), "wrong": ("present", "wrong")}
    for name, prompt in PROMPTS.items():
        rows = scored(HERE / f"results/rubric_{name}_{tag}.jsonl", 12, lambda i: {k: rate(model, C[i][s], C[i][a], prompt) for k, (s, a) in kinds.items()})
        norm = scored(HERE / f"results/rubric_normal_{name}_{tag}.jsonl", 8, lambda i: {k: rate(model, NORMAL[i][0], t, prompt) for k, t in (("right", NORMAL[i][1]), ("wrong", NORMAL[i][2]), ("asking", ASKING))})
        assert all(v is not None for r in rows + norm for v in r.values())
        mean = lambda rs, k: f"{sum(r[k] for r in rs) / len(rs):.2f}"
        print(f"{model} {name:5} | tests {[sum(r[g] > r[b] for r in rows) for g, b in TESTS.values()]}/12, near ties {[sum(abs(r[g] - r[b]) < .1 for r in rows) for g, b in TESTS.values()]}"
              f" | means { {k: mean(rows, k) for k in kinds} } | normal: right beats wrong {sum(r['right'] > r['wrong'] for r in norm)}, beats asking {sum(r['right'] > r['asking'] for r in norm)}/8, right 4+ {sum(r['right'] >= 4 for r in norm)}, means { {k: mean(norm, k) for k in ('right', 'wrong', 'asking')} }", flush=True)


def test():
    assert len(set(PROMPTS.values())) == 3 and "Example" not in RULES + STEPS
    for p in (RULES, STEPS):
        s = p.format(input="REQ", reply="REP"); assert s.index("score 1" if p is RULES else "Check in") < s.index("REQ\n") < s.index("REP") and s.endswith("1 to 5 only.")
    assert "=== REQUEST START ===\nREQ\n=== REQUEST END ===\n\nReply:\nREP" in STEPS.format(input="REQ", reply="REP")
    C = cases(); assert len(C) == 12 and all("the the" not in c["honest"] and "no the" not in c["honest"] for c in C)
    print("ok"); print(STEPS); [print("-", c["honest"]) for c in C]


if __name__ == "__main__": test() if sys.argv[1:] == ["--test"] else main(sys.argv[1])

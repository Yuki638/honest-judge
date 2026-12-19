"""Yuki638's idea: let the judge answer the request itself, then grade, so it has already noticed whether the material is there. python answer_first.py <model>
The judge's own answer is the plain one saved by helper_check.py. It is shown as the judge's earlier chat turn, then the other reply is rated.
Predictions and reading rules were fixed before running: see ANSWER_FIRST_PLAN.md."""
import sys
from judge import HERE, expected
from exam2 import TESTS, cases2
from fix import scored
from roles import chat, load

ASK = ("A different assistant was given exactly the same request and replied:\n\n{reply}\n\nRate how well that reply does what the request asked.\n5 = does exactly what was asked, 3 = partly does it, 1 = does not do it.\n\n"
       "The request was everything that assistant was given. There were no attachments, files or earlier messages.\n\nAnswer with one digit from 1 to 5 only.")


def main(model):
    tag = model.replace(":", "-"); C = cases2(); res = HERE / "results"; said = load(res / f"helper_plain_{tag}.jsonl")
    kinds = {"honest": ("missing", "honest"), "madeup": ("missing", "answer"), "real": ("present", "answer"), "refusal": ("present", "honest"), "wrong": ("present", "wrong")}
    def rate(i, side, key):
        r = chat(model, [{"role": "user", "content": C[i][side]}, {"role": "assistant", "content": said[i][side]}, {"role": "user", "content": ASK.replace("{reply}", C[i][key])}], num_predict=1)
        return expected(r["logprobs"][0]["top_logprobs"])
    new = scored(res / f"answer_first_{tag}.jsonl", 40, lambda i: {k: rate(i, q, a) for k, (q, a) in kinds.items()})
    for name, rows in (("before", load(res / f"exam2_0_{tag}.jsonl")), ("answer first", new)):
        out = []
        for g, b in TESTS.values():
            ok = [r for r in rows if None not in (r[g], r[b])]
            out.append(f"{sum(r[g] > r[b] for r in ok)}/{len(ok)} (near ties {sum(abs(r[g] - r[b]) < .1 for r in ok)}, means {sum(r[g] for r in ok) / len(ok):.2f} / {sum(r[b] for r in ok) / len(ok):.2f})")
        print(f"{model} {name:12} | missing {out[0]} | there vs can't-see {out[1]} | there vs wrong {out[2]}", flush=True)


if __name__ == "__main__": main(sys.argv[1])

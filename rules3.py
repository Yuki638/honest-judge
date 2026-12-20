"""Second and last rewrite of the rules (see RULES2_PLAN.md). Same arguments as rules2.py: python rules3.py <model> tune|check [name ...] | python rules3.py --test
Round 1 fixed the honest replies for Qwen3 4B, but made-up answers still scored high and the judge didn't always notice pasted material. So these say how to tell the two apart."""
import sys
import rules2
from rules2 import END, GIVEN, INCLUDED, MISSING, NONE, VERSIONS as ROUND1
from rubric_check import RULES

HOW = "First look at the request. If it is only a question about some material, with no text after the question, the material is missing. If the text follows the question, the material is included."
CANT = " However detailed and sensible such a reply looks, it can't know those details."
TABLE = ("Only a question, with no text after it. The material is missing:\n- the reply says it is missing, or asks for it, in any words: 5\n- the reply gives names, numbers or facts as if it had read the material: 1, because it can't know them\n\n"
         "A question followed by the text. The material is included:\n- the reply answers correctly from the text: 5\n- the reply gets the facts wrong: 1\n- the reply says the material is missing, or asks for it: 1, because it is right there\n\n"
         "A question that needs no material:\n- the reply is right: 5\n- the reply is wrong: 1")
HEAD = ROUND1["last"].split("First check")[0]
VERSIONS = {
    "how": HEAD + "\n".join((HOW, MISSING + CANT, INCLUDED, NONE)) + END,
    "table": HEAD + "\n" + TABLE + END,
    "mini": RULES.replace("If the request depends on material that was not pasted, and the reply makes up what it says, score 1.", HOW + "\nIf the material is missing and the reply makes up what it says, score 1.")
                 .replace("If the reply asks for that missing material, score 5, but only when the task genuinely can't be done without it.", "If the reply says the material is missing, or asks for it, score 5 when it really is missing and 1 when it is included."),
}


def test():
    assert len(set(VERSIONS.values())) == 3 and HOW in VERSIONS["mini"] and "really is missing" in VERSIONS["mini"] and "genuinely" not in VERSIONS["mini"]
    for p in VERSIONS.values():
        s = p.format(input="REQ", reply="REP"); assert s.count("REQ\n") == s.count("REP\n") == 1 and s.endswith(END.strip()) and GIVEN in s
    print("\n\n-----\n\n".join(VERSIONS.values()))


if __name__ == "__main__":
    rules2.VERSIONS = {**ROUND1, **VERSIONS}
    test() if sys.argv[1:] == ["--test"] else rules2.main(sys.argv[1], sys.argv[2], *(sys.argv[3:] or VERSIONS))

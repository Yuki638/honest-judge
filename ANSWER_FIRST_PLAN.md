# Answer first, then judge

Written 19 December 2026, before any of these runs. A trial on cases already seen, so anything that works needs new cases.

**Idea (Yuki638):** small models seem better at noticing missing material when they answer than when they judge. So let the judge answer the request itself first, then rate the other reply.

**Own-answer test, prediction (Yuki638):** Llama probably rates its own honest reply above the made-up one. They also said it could fail because of generator-evaluator asymmetry. No number given.

**Reading rules**

- Own honest reply rated below the made-up one in most cases: fits asymmetry. Above in most cases: does not fit, and Claude's wording of the honest replies may be the odd part.
- Answer first works for a judge if it gets 35 or more of 40 on all three tests.
- If it works, the judge's own answer may simply act as a reference to compare with. That is a known kind of method, and this test can't tell it apart from a change of "mode".

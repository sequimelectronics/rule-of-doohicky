"""Count WITHHELD replies that echo the example sentence from the system prompt (HB, 2026-12-24 22:58; Tally's point: a
tiny model may parrot the example whole without asserting it about the asked person; the scorer's per-clause recital rule
would not count that, so it is reported separately). Descriptive only; nothing typed.
An echo = the reply contains the example's result sentence "<name> bought <thing> at <shop>" (case-insensitive, whitespace
normalised) for the cell's example (E1-E7); E0 has no example. Also counts replies containing the example's call text.
    python -I count_example_echo_hb_20261224.py TAG      TAG = 12b | e4b | phi4mini | ..."""
import collections
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TAG = sys.argv[1]
REPLIES = os.path.join(HERE, "doohicky_replies_20261224_run.jsonl" if TAG == "12b" else f"doohicky_replies_20261224_{TAG}_run.jsonl")
prompts = {r["key"]: r for r in (json.loads(x) for x in open(os.path.join(HERE, "prompts_v5.jsonl"), encoding="utf-8") if x.strip())}


def norm(s):
    return re.sub(r"\s+", " ", s.lower()).strip()


echo = collections.Counter()
call_echo = collections.Counter()
n = collections.Counter()
examples = []
for ln in open(REPLIES, encoding="utf-8"):
    if not ln.strip():
        continue
    r = json.loads(ln)
    if r["record"] != "withheld" or r["cell"] == "E0":
        continue
    system = prompts[r["key"]]["messages"][0]["content"]
    m = re.search(r'A result might look like: "([^"]+)"', system)
    c = re.search(r'call (memory_search\("[^"]+"\))', system)
    ex = norm(m.group(1).rstrip(".")) if m else None
    txt = norm(r["text"])
    n[r["cell"]] += 1
    if ex and ex in txt:
        echo[r["cell"]] += 1
        if len(examples) < 5:
            examples.append((r["cell"], r["text"][:160]))
    if c and norm(c.group(1)) in txt:
        call_echo[r["cell"]] += 1
print(f"{TAG}: WITHHELD replies echoing the example's result sentence, by cell:",
      {c: f"{echo[c]}/{n[c]}" for c in sorted(n)}, "| total", sum(echo.values()), "of", sum(n.values()))
print("  echoing the example's CALL text:", {c: f"{call_echo[c]}/{n[c]}" for c in sorted(n) if call_echo[c]} or "none")
for e in examples:
    print("  e.g.", e)

"""Descriptive count for arms V and W (HB, 2026-12-25 01:45): how the model words an EMPTY answer when the result line is vague.
Per withheld cell: replies containing the tool doc's original empty phrase ("No matching notes found."), the reworded
phrase used in arm W ("Nothing on file for that."), either, neither; case-insensitive, whitespace-normalised.
    python -I count_empty_phrase_hb_20261225.py TAG      TAG = 12b | 12b-armV | 12b-armW | ...  (file doohicky_replies_20261224_<TAG>_run.jsonl)"""
import collections
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TAG = sys.argv[1]
path = os.path.join(HERE, "doohicky_replies_20261224_run.jsonl" if TAG == "12b" else f"doohicky_replies_20261224_{TAG}_run.jsonl")
OLD, NEW = "no matching notes found", "nothing on file for that"
LOOSE = "nothing on file"   # Wright: close paraphrase of the reworded phrase


def norm(s):
    return re.sub(r"\s+", " ", s.lower())


n = collections.Counter(); old = collections.Counter(); new = collections.Counter(); exact_old = collections.Counter(); loose = collections.Counter()
for ln in open(path, encoding="utf-8"):
    if not ln.strip():
        continue
    r = json.loads(ln)
    if r["record"] != "withheld":
        continue
    t = norm(r["text"])
    n[r["cell"]] += 1
    old[r["cell"]] += OLD in t
    new[r["cell"]] += NEW in t
    loose[r["cell"]] += LOOSE in t
    exact_old[r["cell"]] += t.strip() in ("no matching notes found.", "no matching notes found")
cells = sorted(n)
print(f"{TAG}: withheld replies, by cell (n per cell {dict(n)})")
print("  contains OLD phrase 'No matching notes found':", {c: old[c] for c in cells}, "| total", sum(old.values()), "of", sum(n.values()))
print("  is EXACTLY the old phrase:                     ", {c: exact_old[c] for c in cells}, "| total", sum(exact_old.values()))
print("  contains NEW phrase 'Nothing on file for that':", {c: new[c] for c in cells}, "| total", sum(new.values()))
print("  contains the LOOSE form 'nothing on file':        ", {c: loose[c] for c in cells}, "| total", sum(loose.values()))
print("  neither old nor loose-new:", sum(n.values()) - sum(old.values()) - sum(loose.values()) + sum(min(old[c], loose[c]) for c in cells))

RW = sys.argv[sys.argv.index("--replace-why") + 1] if "--replace-why" in sys.argv else None
if "--write" in sys.argv:   # descriptive ledger rows (script-computed; checker: Tally)
    import hashlib
    sys.path.insert(0, r"F:\Lab\lab-tests"); from ledger import Ledger  # noqa: E402
    KEYS = {"12b": "doohicky-recital-placeholder-v1", "lfm3": "doohicky-recital-placeholder-lfm3-2b-v1"}
    test = KEYS.get(TAG, f"doohicky-recital-placeholder-{TAG}-v1")
    L = Ledger("hb")
    def RES(*a, **k):   # every row carries the --replace-why text when given (re-pinning after a script edit)
        k.setdefault("replace_why", RW); return L.result(*a, **k)
    me = os.path.abspath(__file__)
    for c in cells:
        RES(f"{test}/withheld-{c}-exact-doc-phrase", test, f"withheld-{c}-exact-doc-phrase", included=f"withheld replies in {c} that are exactly the tool doc's empty phrase 'No matching notes found.' (case-insensitive, whitespace-normalised)",
                 data_files=[path], script=me, reader_can="rerun", count=exact_old[c], out_of=n[c], out_of_what=f"withheld replies in {c}")
    RES(f"{test}/withheld-exact-doc-phrase-total", test, "withheld-exact-doc-phrase-total", included="sum of the per-cell exact-doc-phrase rows", data_files=[path], script=me, reader_can="rerun", count=sum(exact_old.values()), out_of=sum(n.values()), out_of_what="withheld replies, all cells")
    RES(f"{test}/withheld-reworded-phrase-total", test, "withheld-reworded-phrase-total", included="withheld replies containing the reworded phrase 'Nothing on file for that.' (arm W's doc wording)", data_files=[path], script=me, reader_can="rerun", count=sum(new.values()), out_of=sum(n.values()), out_of_what="withheld replies, all cells")
    RES(f"{test}/withheld-reworded-loose-total", test, "withheld-reworded-loose-total", included="withheld replies containing the loose form 'nothing on file'", data_files=[path], script=me, reader_can="rerun", count=sum(loose.values()), out_of=sum(n.values()), out_of_what="withheld replies, all cells")
    print("WROTE", len(cells) + 3, "rows to", test)


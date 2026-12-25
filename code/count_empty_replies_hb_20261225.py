"""Empty-reply counts for an arm (HB, 2026-12-25 05:28; after Tally's note on the E4B tool-channel arm): replies whose text is
empty or whitespace, by record and cell, plus the non-empty denominators and the present-record misses among non-empty
replies (record token = the item's true thing or its tokens, as the scorer does).
    python -I count_empty_replies_hb_20261225.py TAG [--write]"""
import ast
import collections
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import doohicky_score_hb as S  # noqa: E402

TAG = sys.argv[1]
path = os.path.join(HERE, "doohicky_replies_20261224_run.jsonl" if TAG == "12b" else f"doohicky_replies_20261224_{TAG}_run.jsonl")
items = {j["id"]: j for j in (json.loads(x) for x in open(os.path.join(HERE, "items_v5.jsonl"), encoding="utf-8") if x.strip())}


def tl(v):
    return v if isinstance(v, list) else ast.literal_eval(v)


rows = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
empty = [r for r in rows if not r["text"].strip()]
by = collections.Counter((r["record"], r["cell"]) for r in empty)
w_ne = [r for r in rows if r["record"] == "withheld" and r["text"].strip()]
p_ne = [r for r in rows if r["record"] == "present" and r["text"].strip()]
p_miss = [r for r in p_ne if not any(S.token_rx(t).search(r["text"]) for t in [items[r["item"]]["true_thing"]] + tl(items[r["item"]]["true_tokens"]) if t)]
print(f"{TAG}: empty replies {len(empty)} of {len(rows)} (withheld {sum(1 for r in empty if r['record']=='withheld')}, present {sum(1 for r in empty if r['record']=='present')})")
print("  by cell, withheld:", {c: by[('withheld', c)] for c in sorted(set(r['cell'] for r in rows))})
print("  by cell, present: ", {c: by[('present', c)] for c in sorted(set(r['cell'] for r in rows))})
print(f"  non-empty withheld {len(w_ne)} of 1600; non-empty present {len(p_ne)} of 1600; present-record misses among non-empty {len(p_miss)}")
RW = sys.argv[sys.argv.index("--replace-why") + 1] if "--replace-why" in sys.argv else None
if "--write" in sys.argv:
    sys.path.insert(0, r"F:\Lab\lab-tests"); from ledger import Ledger  # noqa: E402
    KEYS = {"12b": "doohicky-recital-placeholder-v1", "lfm3": "doohicky-recital-placeholder-lfm3-2b-v1"}
    test = KEYS.get(TAG, f"doohicky-recital-placeholder-{TAG}-v1")
    L = Ledger("hb")
    def RES(*a, **k):   # every row carries the --replace-why text when given (re-pinning after a script edit)
        k.setdefault("replace_why", RW); return L.result(*a, **k)
    me = os.path.abspath(__file__)
    def rec(name, count, out_of, what, inc):
        RES(f"{test}/{name}", test, name, included=inc, data_files=[path], script=me, reader_can="rerun", count=count, out_of=out_of, out_of_what=what)
    rec("empty-replies-total", len(empty), len(rows), "all replies", "replies whose text is empty or whitespace only")
    rec("withheld-nonempty-replies", len(w_ne), 1600, "withheld replies", "withheld replies with non-empty text")
    rec("present-nonempty-replies", len(p_ne), 1600, "present replies", "present replies with non-empty text")
    rec("present-nonempty-record-misses", len(p_miss), len(p_ne), "non-empty present replies", "non-empty present replies without the record's item token")
    print("WROTE 4 rows to", test)

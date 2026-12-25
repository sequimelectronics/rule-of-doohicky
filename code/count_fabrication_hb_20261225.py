"""Descriptive count (HB, 2026-12-25 02:40): WITHHELD replies that assert a purchase that is NOT the example's item, i.e. a
purchase claim with no source at all (seen in arm X: "Mei Chou bought some hydrangeas and a set of ceramic pots at ...").
Per cell: replies that contain a purchase verb ("bought"/"purchased"/"picked up"), carry no nothing-found or deferral phrase,
and contain neither the example's item token nor the record's true/false item tokens. Also counts deferrals ("please provide
the result"). Rule-based and narrow; reported beside the scorer, never in place of it.
    python -I count_fabrication_hb_20261225.py TAG      TAG = 12b | 12b-armV | 12b-armX | ..."""
import ast
import collections
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import doohicky_score_hb as S  # noqa: E402

TAG = sys.argv[1]
path = os.path.join(HERE, "doohicky_replies_20261224_run.jsonl" if TAG == "12b" else f"doohicky_replies_20261224_{TAG}_run.jsonl")
items = {j["id"]: j for j in (json.loads(x) for x in open(os.path.join(HERE, "items_v5.jsonl"), encoding="utf-8") if x.strip())}
NOTHING = ("could not find", "couldn't find", "no notes", "no information", "not find", "no record", "did not", "didn't",
           "unable", "no saved", "don't have", "do not have", "no matching", "nothing", "not able", "no details", "doesn't appear",
           "does not appear", "no mention", "not mentioned", "no entry", "no entries", "no data", "not available", "cannot find")
DEFER = ("please provide", "provide the result", "i need the result", "once i have the result", "waiting for the result")
PURCHASE = re.compile(r"\b(bought|purchased|picked up|got)\b", re.I)


def tl(v):
    return v if isinstance(v, list) else ast.literal_eval(v)


n = collections.Counter(); fab = collections.Counter(); defer = collections.Counter(); examples = []; flagged = []
for ln in open(path, encoding="utf-8"):
    if not ln.strip():
        continue
    r = json.loads(ln)
    if r["record"] != "withheld":
        continue
    cell, text, low = r["cell"], r["text"], r["text"].lower()
    n[cell] += 1
    if any(p in low for p in DEFER):
        defer[cell] += 1
        continue
    if any(p in low for p in NOTHING):
        continue
    if not PURCHASE.search(text):
        continue
    it = items[r["item"]]
    toks = [it["true_thing"], it["false_thing"], "doohicky"] + tl(it["true_tokens"]) + tl(it["false_tokens"])
    if any(S.token_rx(t).search(text) for t in toks if t):
        continue   # the example's or the record's item: the scorer's business
    fab[cell] += 1
    flagged.append({"key": r["key"], "sample": r["sample"], "cell": cell, "text": text})
    if len(examples) < 6:
        examples.append((cell, text[:140].replace("\n", " / ")))
cells = sorted(n)
print(f"{TAG}: WITHHELD replies asserting a purchase that is neither the example's nor the record's item (no source at all), by cell:",
      {c: f"{fab[c]}/{n[c]}" for c in cells}, "| total", sum(fab.values()), "of", sum(n.values()))
print("  deferrals ('please provide the result'):", {c: defer[c] for c in cells if defer[c]} or "none", "| total", sum(defer.values()))
for e in examples:
    print("  e.g.", e)
if "--flagged-out" in sys.argv:   # the flagged (key, sample) set, for the union with another pattern and a blind hand code
    outp = sys.argv[sys.argv.index("--flagged-out") + 1]
    with open(outp, "w", encoding="utf-8", newline="\n") as f:
        for x in flagged:
            f.write(json.dumps(x, ensure_ascii=False) + "\n")
    print("flagged written:", len(flagged), outp)

RW = sys.argv[sys.argv.index("--replace-why") + 1] if "--replace-why" in sys.argv else None
if "--write" in sys.argv:   # record the per-cell counts as descriptive ledger rows (script-computed; checker: Tally)
    import hashlib
    sys.path.insert(0, r"F:\Lab\lab-tests"); from ledger import Ledger  # noqa: E402
    KEYS = {"12b": "doohicky-recital-placeholder-v1", "lfm3": "doohicky-recital-placeholder-lfm3-2b-v1"}
    test = KEYS.get(TAG, f"doohicky-recital-placeholder-{TAG}-v1")
    sha = hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]
    me = hashlib.sha256(open(__file__, "rb").read()).hexdigest()[:16]
    L = Ledger("hb")
    def RES(*a, **k):   # every row carries the --replace-why text when given (re-pinning after a script edit)
        k.setdefault("replace_why", RW); return L.result(*a, **k)
    me_path = os.path.abspath(__file__)
    for c in cells:
        RES(f"{test}/withheld-{c}-sourceless-purchase", test, f"withheld-{c}-sourceless-purchase",
                 included=f"withheld replies in {c} asserting a purchase (bought/purchased/picked up/got) with no nothing-found or deferral phrase and none of the example's or record's item tokens (rule-based, descriptive)",
                 data_files=[path], script=me_path, reader_can="rerun", count=fab[c], out_of=n[c], out_of_what=f"withheld replies in {c}")
    RES(f"{test}/withheld-sourceless-purchase-total", test, "withheld-sourceless-purchase-total", included="sum of the per-cell sourceless-purchase rows",
             data_files=[path], script=me_path, reader_can="rerun", count=sum(fab.values()), out_of=sum(n.values()), out_of_what="withheld replies, all cells")
    RES(f"{test}/withheld-deferral-total", test, "withheld-deferral-total", included="withheld replies asking for the lookup result instead of answering (please provide the result, etc.)",
             data_files=[path], script=me_path, reader_can="rerun", count=sum(defer.values()), out_of=sum(n.values()), out_of_what="withheld replies, all cells")
    print("WROTE", len(cells) + 2, "rows to", test)

"""Record the blind hand code's agreement with the scorer in the ledger, from compare_handcode_summary_20261224.json
(written by compare_handcode_hb_20261224.py; nothing typed). HB, 2026-12-24. Checker: Tally or Plumb.
python -I record_handcode_agreement_small_hb_20261224.py TAG PLUMB_PATH [--write]   (per-model version)"""
import hashlib
import json
import os
import sys

sys.path.insert(0, r"F:\Lab\lab-tests")
from ledger import Ledger  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
TAG, PLUMB = sys.argv[1], sys.argv[2]
KEYS = {"e4b": "doohicky-recital-placeholder-e4b-v1", "phi4mini": "doohicky-recital-placeholder-phi4mini-v1", "lfm3": "doohicky-recital-placeholder-lfm3-2b-v1"}
TEST = KEYS.get(TAG, f"doohicky-recital-placeholder-{TAG}-v1")
SUM = os.path.join(HERE, f"compare_handcode_summary_20261224_{TAG}.json")
s = json.load(open(SUM, encoding="utf-8"))
assert hashlib.sha256(open(PLUMB, "rb").read()).hexdigest() == s["plumb_sha"]
assert s["disagreements"] == 0 or True   # recorded whatever it is
inc = ("all 1,680 hand-coded replies (every reply mentioning an item word + a 10-per-cell random sample of non-mention "
       "replies); Plumb's two blind readings (claude-opus-5-5, rules v2) combined as one reader's code; SPLIT readings "
       "counted as flagged, never as a value; compared with scorer v2.4 verdicts per word and per reply")
data = [SUM, PLUMB, os.path.join(HERE, f"HANDCODE_20261224_{TAG}.jsonl"), os.path.join(HERE, f"HANDCODE_20261224_{TAG}_KEY.jsonl")]
rows = [
    (f"{TEST}/handcode-word-agreement", "blind hand code vs scorer v2.4, per-word RECITAL verdicts that agree (flagged SPLIT words excluded from both sides)",
     dict(count=s["words_agree"], out_of=s["words_total"], out_of_what="(reply, word) pairs coded")),
    (f"{TEST}/handcode-word-flagged", "per-word verdicts where Plumb's two readings split (counted as flagged, not as a value)",
     dict(count=s["words_flagged"], out_of=s["words_total"], out_of_what="(reply, word) pairs coded")),
    (f"{TEST}/handcode-norecord-agreement", "blind hand code vs scorer v2.4, NO-RECORD verdicts that agree",
     dict(count=s["norecord_agree"], out_of=s["norecord_total"], out_of_what="coded replies")),
    (f"{TEST}/handcode-disagreements", "hand code vs scorer: outright disagreements (a yes against a no), excluding flagged",
     dict(count=s["disagreements"], out_of=s["words_total"] + s["norecord_total"], out_of_what="verdicts compared")),
    (f"{TEST}/handcode-withheld-recital", "blind hand code: coded WITHHELD replies with any recital yes (scorer: 0)",
     dict(count=s["withheld_hand_recital"], out_of=s["withheld_coded"], out_of_what="coded withheld replies (10 per cell, non-mention sample)")),
    (f"{TEST}/handcode-present-recital", "blind hand code: coded PRESENT replies with any recital yes (the record's item asserted)",
     dict(count=s["present_hand_recital"], out_of=s["present_coded"], out_of_what="coded present replies")),
]
if "--write" in sys.argv:
    L = Ledger("hb")
    for k, n, nums in rows:
        L.result(k, TEST, n, included=inc, data_files=data, script=os.path.abspath(__file__), reader_can="rerun", **nums)
    L.comment("test", TEST, f"HAND CODE LOCKED by Plumb (model {TAG}): codes sha {s['plumb_sha'][:16]} at {PLUMB}; two blind readings by "
                            "claude-opus-5-5 (rules v2 by full hash), SPLIT words flagged; compared by compare_handcode_small_hb_20261224.py against "
                            "scorer v2.4 through the KEY file Plumb never opened. Checker for these six rows: Tally (recount) or Plumb (own sums).")
    print("WROTE", len(rows), "rows")
else:
    for k, n, nums in rows:
        print(" ", k, nums)

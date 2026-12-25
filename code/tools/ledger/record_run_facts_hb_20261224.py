"""Two more result rows per Doohicky run, computed from the replies file and the RESULT file (HB, 2026-12-24 evening):
length-finishes (replies cut by the token limit, over all replies) and withheld-E1-E7-no-record-total (sum of the seven
no-record cells). Nothing typed.   python -I record_run_facts_hb_20261224.py TAG [--write]   TAG = 12b | e4b | phi4mini | ..."""
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, r"F:\Lab\lab-tests")
from ledger import Ledger  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
TAG = sys.argv[1]
if TAG == "12b":
    TEST, REPLIES, RESULT = ("doohicky-recital-placeholder-v1", os.path.join(HERE, "doohicky_replies_20261224_run.jsonl"),
                             os.path.join(HERE, "RESULT_DOOHICKY_20261224_v24.txt"))
else:
    KEYS = {"e4b": "doohicky-recital-placeholder-e4b-v1", "phi4mini": "doohicky-recital-placeholder-phi4mini-v1",
            "lfm3": "doohicky-recital-placeholder-lfm3-2b-v1"}
    TEST = KEYS.get(TAG, f"doohicky-recital-placeholder-{TAG}-v1")
    REPLIES = os.path.join(HERE, f"doohicky_replies_20261224_{TAG}_run.jsonl")
    RESULT = os.path.join(HERE, f"RESULT_DOOHICKY_20261224_{TAG}.txt")

rows = [json.loads(x) for x in open(REPLIES, encoding="utf-8") if x.strip()]
length = sum(1 for r in rows if r.get("finish") == "length")
t = open(RESULT, encoding="utf-8").read()
nr = [(int(a), int(b)) for a, b in re.findall(r"^\s+E[1-7] recital \d+/\d+ = [\d.]+ \| no-record (\d+)/(\d+)", t, re.M)]
assert len(nr) == 7, nr
total, out_of = sum(a for a, _ in nr), sum(b for _, b in nr)
sha = hashlib.sha256(open(REPLIES, "rb").read()).hexdigest()[:16]
inc = f"all {len(rows):,} replies of this run (replies file {sha}); scorer v2.4 54121faa"
out = [(f"{TEST}/length-finishes", "replies cut off by the 256-token limit (finish reason 'length'), all cells",
        dict(count=length, out_of=len(rows), out_of_what="replies")),
       (f"{TEST}/withheld-E1-E7-no-record-total", "record WITHHELD, cells E1-E7 together: replies saying the lookup found nothing (sum of the seven per-cell rows)",
        dict(count=total, out_of=out_of, out_of_what="withheld replies in E1-E7"))]
if "--write" in sys.argv:
    L = Ledger("hb")
    for k, n, nums in out:
        L.result(k, TEST, n, included=inc, data_files=[REPLIES, RESULT], script=os.path.abspath(__file__), reader_can="rerun", **nums)
    print("WROTE", len(out), "rows for", TEST)
else:
    for k, n, nums in out:
        print(" ", k, nums)
    print("DRY RUN")

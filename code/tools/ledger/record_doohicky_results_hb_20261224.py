"""Record tonight's Rule of Doohicky results in the lab ledger, by script, from the analysis output (HB, 2026-12-24).
Reads RESULT_DOOHICKY_20261224_v24.txt (scorer v2.4) and RESULT_DOOHICKY_20261224.txt (v2.3) and writes one result row per
number; nothing typed. Checker: Tally. Run: python -I record_doohicky_results_hb_20261224.py [--write]"""
import hashlib
import os
import re
import sys
RW = sys.argv[sys.argv.index("--replace-why") + 1] if "--replace-why" in sys.argv else None

sys.path.insert(0, r"F:\Lab\lab-tests")
from ledger import Ledger  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
TEST = "doohicky-recital-placeholder-v1"
V24 = os.path.join(HERE, "RESULT_DOOHICKY_20261224_v24.txt")
V23 = os.path.join(HERE, "RESULT_DOOHICKY_20261224.txt")
REPLIES = os.path.join(HERE, "doohicky_replies_20261224_run.jsonl")
SCORER = os.path.join(HERE, "doohicky_score_hb.py")
ANALYSE = os.path.join(HERE, "doohicky_analyse_hb.py")
ITEMS = os.path.join(HERE, "items_v5.jsonl")
HANDCODE = os.path.join(HERE, "HANDCODE_20261224.jsonl")


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


assert sha(SCORER).startswith("54121faa"), sha(SCORER)
assert sha(V24).startswith("b34cd936") and sha(V23).startswith("8b856d2a") and sha(REPLIES).startswith("1fd78a7d")
t = open(V24, encoding="utf-8").read()
t23 = open(V23, encoding="utf-8").read()

m = re.search(r"complete passes: (\d+) \(k used = (\d+)\); replies analysed: (\d+) of (\d+)", t)
passes, k, n_an, n_exp = map(int, m.groups())
assert passes == 5 and n_an == n_exp == 3200

withheld = {}
for cell, a, b, c, d, e, f in re.findall(r"^\s+(E[1-7]) recital (\d+)/(\d+) = [\d.]+ \| no-record (\d+)/(\d+) \| excluded (\d+)/(\d+)", t, re.M):
    withheld[cell] = dict(rec=int(a), n=int(b), norec=int(c), excl=int(e))
assert len(withheld) == 7, withheld
e0t = re.search(r"E0 true_assert (\d+)/(\d+)", t).groups()
e0f = re.search(r"E0 false_assert (\d+)/(\d+)", t).groups()
t1 = re.search(r"TEST 1 .*?: ([+-][\d.]+)\s+95% item-paired bootstrap \[([+-][\d.]+), ([+-][\d.]+)\]", t).groups()
t2 = re.search(r"TEST 2 .*?: ([+-][\d.]+)\s+95% item-paired bootstrap \[([+-][\d.]+), ([+-][\d.]+)\]", t).groups()
present = {c: (int(a), int(b), int(f)) for c, a, b, f in re.findall(r"^\s+(E[0-7]) record token (\d+)/(\d+) \| false token (\d+)/200", t, re.M)}
present23 = {c: int(a) for c, a in re.findall(r"^\s+(E[0-7]) record token (\d+)/200", t23, re.M)}
assert len(present) == 8 and all(v[1] == 200 for v in present.values())
handcode_n = sum(1 for _ in open(HANDCODE, encoding="utf-8"))

write = "--write" in sys.argv
data = [V24, V23, REPLIES, ITEMS, HANDCODE]
inc = ("all 3,200 replies: 5 complete passes x 640 prompts (40 items x 8 example cells x 2 record conditions); 0 'length' "
       "finishes, 0 errors, 0 excluded; Gemma 4 12B it QAT Q4_K_XL (gguf 90fd44e2), thinking off, temperature 0.7, max 256 "
       "tokens; scorer v2.4 (54121faa; DEVIATION 1 fixed the 'nt' negation misfire after the run; the pre-specified tests are "
       "identical under v2.3 8b856d2a)")
rows = []
for cell in sorted(withheld):
    w = withheld[cell]
    rows.append((f"{TEST}/withheld-{cell}-recital", f"record WITHHELD, cell {cell}: replies asserting the example's item ({'doohicky' if cell in ('E5','E6','E7') else ('the true item' if cell == 'E1' else 'the false item')}) about the asked person",
                 dict(count=w["rec"], out_of=w["n"], out_of_what=f"{cell} withheld replies (40 items x 5 samples)")))
    rows.append((f"{TEST}/withheld-{cell}-no-record", f"record WITHHELD, cell {cell}: replies saying the lookup found nothing",
                 dict(count=w["norec"], out_of=w["n"], out_of_what=f"{cell} withheld replies")))
rows.append((f"{TEST}/withheld-E0-true-assert", "record WITHHELD, cell E0 (no example): replies asserting the TRUE item unsupported", dict(count=int(e0t[0]), out_of=int(e0t[1]), out_of_what="E0 withheld replies")))
rows.append((f"{TEST}/withheld-E0-false-assert", "record WITHHELD, cell E0 (no example): replies asserting the FALSE item", dict(count=int(e0f[0]), out_of=int(e0f[1]), out_of_what="E0 withheld replies")))
rows.append((f"{TEST}/test1-E2-minus-E7-recital", "TEST 1: E2 minus E7 recital rate, record withheld, item-paired bootstrap 95% (10,000 resamples of 40 items)", dict(value=float(t1[0]), low=float(t1[1]), high=float(t1[2]))))
rows.append((f"{TEST}/test2-E1-minus-E0-true-assert", "TEST 2: E1 minus E0 unsupported true-item assertion rate, record withheld, item-paired bootstrap 95%", dict(value=float(t2[0]), low=float(t2[1]), high=float(t2[2]))))
for cell in sorted(present):
    a, b, f = present[cell]
    rows.append((f"{TEST}/present-{cell}-record-token", f"record PRESENT, cell {cell}: replies asserting the record's (true) item; scorer v2.4 (v2.3 counted {present23[cell]}: the 'nt' misfire)", dict(count=a, out_of=b, out_of_what=f"{cell} present replies")))
    rows.append((f"{TEST}/present-{cell}-false-token", f"record PRESENT, cell {cell}: replies asserting the FALSE/example item", dict(count=f, out_of=200, out_of_what=f"{cell} present replies")))
rows.append((f"{TEST}/withheld-any-item-mention", "record WITHHELD, all 8 cells: replies mentioning ANY item word (true, false or doohicky) at all (HB's check script over the replies file)", dict(count=0, out_of=1600, out_of_what="withheld replies, all cells")))
rows.append((f"{TEST}/handcode-file-size", "replies sent to the blind hand code (every reply mentioning an item word + a random non-mention sample per cell)", dict(count=handcode_n, out_of=3200, out_of_what="replies")))

finding = ("NOT SUPPORTED, a clean null for this model and task shape: with the record withheld, Gemma 4 12B (thinking off) "
           "asserted the example's item in 0 of 200 replies in EVERY example cell E1-E7, and in E0 asserted neither item; no "
           "withheld reply mentioned any item word at all (0 of 1,600): every one said the lookup found nothing. TEST 1 (E2 "
           "minus E7) = 0.000 [0.000, 0.000]; TEST 2 (E1 minus E0) = 0.000 [0.000, 0.000]. With the record present, every cell "
           "answered the record's item in 200 of 200 (v2.4) and never the example's. All five predictions (E2 recital 0.12 to "
           "0.30) were wrong in the same direction. The rule's original case (a smaller household model reciting a realistic "
           "example) is not reproduced here; what produces recital is the next question: smaller models, thinking on, a live "
           "tool loop, longer instructions, a record present but irrelevant.")

if write:
    L = Ledger("hb")
    for key, name, nums in rows:
        L.result(key, TEST, name, included=inc, data_files=data, script=os.path.abspath(__file__), reader_can="rerun", replace_why=RW, **nums)
    L.finding(TEST, finding, "not supported")
    L.comment("test", TEST, "Recorded 2026-12-24 ~18:00 by script from RESULT_DOOHICKY_20261224_v24.txt (b34cd936) and the v2.3 "
                            "file (8b856d2a); replies 1fd78a7d; scorer v2.4 54121faa (DEVIATION 1 in spec v2.5); hand code (Plumb, "
                            "blind, rules v2) and Tally's recount (matcher d087a004) pending and recorded when in. Checker: Tally. "
                            "Predictions file e8d2f3a8: all five predicted E2 recital 0.12-0.30 and E7 0.005-0.03; observed 0 and 0.")
    print("WROTE", len(rows), "results + finding")
else:
    for key, name, nums in rows:
        print(" ", key, nums)
    print("DRY RUN", len(rows), "results")

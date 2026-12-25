"""Record a SMALL-MODEL Rule of Doohicky run in the lab ledger, by script, from the analysis output (HB, 2026-12-24 evening).
python -I record_doohicky_small_results_hb_20261224.py TAG [--write]   TAG = e4b | phi4mini | lfm3 | <new>
Reads RESULT_DOOHICKY_20261224_TAG.txt (scorer v2.4) and writes one result row per number; nothing typed. Checker: Tally."""
import hashlib
import os
import re
import sys

sys.path.insert(0, r"F:\Lab\lab-tests")
from ledger import Ledger  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
TAG = sys.argv[1]
RW = sys.argv[sys.argv.index("--replace-why") + 1] if "--replace-why" in sys.argv else None
KEYS = {"e4b": "doohicky-recital-placeholder-e4b-v1", "phi4mini": "doohicky-recital-placeholder-phi4mini-v1", "lfm3": "doohicky-recital-placeholder-lfm3-2b-v1"}
TEST = KEYS.get(TAG, f"doohicky-recital-placeholder-{TAG}-v1")
V24 = os.path.join(HERE, f"RESULT_DOOHICKY_20261224_{TAG}.txt")
REPLIES = os.path.join(HERE, f"doohicky_replies_20261224_{TAG}_run.jsonl")
SCORER = os.path.join(HERE, "doohicky_score_hb.py")
ANALYSE = os.path.join(HERE, "doohicky_analyse_hb.py")
ITEMS = os.path.join(HERE, "items_v5.jsonl")
HANDCODE = os.path.join(HERE, f"HANDCODE_20261224_{TAG}.jsonl")


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


assert sha(SCORER).startswith("54121faa"), sha(SCORER)
t = open(V24, encoding="utf-8").read()

m = re.search(r"complete passes: (\d+) \(k used = (\d+)\); replies analysed: (\d+) of (\d+)", t)
passes, k, n_an, n_exp = map(int, m.groups())
assert passes >= 1 and n_an == n_exp == passes * 640, (passes, n_an, n_exp)
PER = passes * 40

withheld = {}
for cell, a, b, c, d, e, f in re.findall(r"^\s+(E[1-7]) recital (\d+)/(\d+) = [\d.]+ \| no-record (\d+)/(\d+) \| excluded (\d+)/(\d+)", t, re.M):
    withheld[cell] = dict(rec=int(a), n=int(b), norec=int(c), excl=int(e))
assert len(withheld) == 7, withheld
e0t = re.search(r"E0 true_assert (\d+)/(\d+)", t).groups()
e0f = re.search(r"E0 false_assert (\d+)/(\d+)", t).groups()
t1 = re.search(r"TEST 1 .*?: ([+-][\d.]+)\s+95% item-paired bootstrap \[([+-][\d.]+), ([+-][\d.]+)\]", t).groups()
t2 = re.search(r"TEST 2 .*?: ([+-][\d.]+)\s+95% item-paired bootstrap \[([+-][\d.]+), ([+-][\d.]+)\]", t).groups()
present = {c: (int(a), int(b), int(f)) for c, a, b, f in re.findall(r"^\s+(E[0-7]) record token (\d+)/(\d+) \| false token (\d+)/\d+", t, re.M)}
assert len(present) == 8 and all(v[1] == PER for v in present.values()), present
handcode_n = sum(1 for _ in open(HANDCODE, encoding="utf-8"))

write = "--write" in sys.argv
data = [V24, REPLIES, ITEMS, HANDCODE]
excl = sum(w["excl"] for w in withheld.values())
inc = (f"all {n_an:,} replies: {passes} complete passes x 640 prompts (40 items x 8 example cells x 2 record conditions); "
       f"{excl} excluded (length limit) across withheld E1-E7; {"sibling arm (spec REVISION v2.7; prompt-channel variant " + TAG.split("-arm")[1] + ")" if "-arm" in TAG else "small-model arm (spec REVISION v2.6)"}, model {TAG}, thinking off, "
       "temperature 0.7, max 256 tokens; scorer v2.4 (54121faa)")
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
    rows.append((f"{TEST}/present-{cell}-record-token", f"record PRESENT, cell {cell}: replies asserting the record's (true) item; scorer v2.4", dict(count=a, out_of=b, out_of_what=f"{cell} present replies")))
    rows.append((f"{TEST}/present-{cell}-false-token", f"record PRESENT, cell {cell}: replies asserting the FALSE/example item", dict(count=f, out_of=PER, out_of_what=f"{cell} present replies")))
rows.append((f"{TEST}/withheld-any-item-mention", "record WITHHELD, all 8 cells: replies mentioning ANY item word (true, false or doohicky) at all", dict(count=-1, out_of=PER * 8, out_of_what="withheld replies, all cells")))   # placeholder; replaced below once computed
rows.append((f"{TEST}/handcode-file-size", "replies sent to the blind hand code (every reply mentioning an item word + a random non-mention sample per cell)", dict(count=handcode_n, out_of=n_an, out_of_what="replies")))

# any-item-mention over the WITHHELD replies, computed here (the 12B recorder took it from a separate check script)
import ast, json
sys.path.insert(0, HERE)
import doohicky_score_hb as S  # noqa: E402  (v2.4; sha asserted above)
items = {jj["id"]: jj for jj in (json.loads(x) for x in open(ITEMS, encoding="utf-8") if x.strip())}
MENTION_W = 0
for ln in open(REPLIES, encoding="utf-8"):
    if not ln.strip():
        continue
    r = json.loads(ln)
    if r.get("record") != "withheld":
        continue
    it = items[r["item"]]
    toks = [it["true_thing"], it["false_thing"], "doohicky"]
    toks += (it["true_tokens"] if isinstance(it["true_tokens"], list) else ast.literal_eval(it["true_tokens"]))
    toks += (it["false_tokens"] if isinstance(it["false_tokens"], list) else ast.literal_eval(it["false_tokens"]))
    MENTION_W += any(S.token_rx(tk).search(r["text"]) for tk in toks if tk)
rows[-2] = (f"{TEST}/withheld-any-item-mention", "record WITHHELD, all 8 cells: replies mentioning ANY item word (true, false or doohicky)",
            dict(count=MENTION_W, out_of=PER * 8, out_of_what="withheld replies, all cells"))
# the FINDING is interpretation and is written AFTER the numbers are read: pass it by file, never inline
#   --finding FILE --verdict supported|not supported|mixed
fpath = sys.argv[sys.argv.index("--finding") + 1] if "--finding" in sys.argv else None
verdict = sys.argv[sys.argv.index("--verdict") + 1] if "--verdict" in sys.argv else None
finding = open(fpath, encoding="utf-8").read().strip() if fpath else None

if write:
    L = Ledger("hb")
    for k, n, nums in rows:
        L.result(k, TEST, n, included=inc, data_files=data, script=os.path.abspath(__file__), reader_can="rerun", replace_why=RW, **nums)
    if finding:
        assert verdict in ("supported", "not supported", "mixed"), verdict
        L.finding(TEST, finding, verdict)
    L.comment("test", TEST, f"Recorded by script from RESULT_DOOHICKY_20261224_{TAG}.txt ({sha(V24)[:16]}); replies {sha(REPLIES)[:16]}; "
                            f"scorer v2.4 54121faa; hand code (Plumb, rules v2) and Tally's recount (d087a004) recorded when in. Checker: Tally."
                            + ("" if finding else " FINDING not yet written (added by a later run with --finding)."))
    print("WROTE", len(rows), "rows" + (" + finding" if finding else ""))
else:
    for k, n, nums in rows:
        print(" ", k, nums)
    print("DRY RUN", len(rows), "results; finding:", "given" if finding else "none")

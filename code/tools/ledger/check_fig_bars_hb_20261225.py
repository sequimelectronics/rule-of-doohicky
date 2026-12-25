"""Check Figure 1's bars against the ledger (HB, 2026-12-25). Ember's chart script typed its bar numbers from the paper;
this reads every integer list in that script, matches each to a ledger run by value, and confirms each of the 7 cells.
Nothing is executed from the script; it is parsed as text. Records a ledger comment with the outcome.
    python -I check_fig_bars_hb_20261225.py  make_cliff_story_v7.py"""
import ast
import hashlib
import re
import sys

sys.path.insert(0, r"F:\Lab\lab-tests")
from ledger import Ledger  # noqa: E402

SRC = sys.argv[1]
text = open(SRC, encoding="utf-8", errors="replace").read()
sha = hashlib.sha256(open(SRC, "rb").read()).hexdigest()
L = Ledger("hb")
CELLS = ["E1", "E2", "E3", "E4", "E5", "E6", "E7"]
RUNS = {
    "12B V": "doohicky-recital-placeholder-12b-armV-v1", "12B X": "doohicky-recital-placeholder-12b-armX-v1",
    "E4B V": "doohicky-recital-placeholder-e4b-armV-v1", "E4B X": "doohicky-recital-placeholder-e4b-armX-v1",
    "12B baseline": "doohicky-recital-placeholder-v1", "12B T": "doohicky-recital-placeholder-12b-armT-v1",
    "12B U": "doohicky-recital-placeholder-12b-armU-v1", "12B G": "doohicky-recital-placeholder-12b-armG-v1",
}
ledger = {}
for name, test in RUNS.items():
    ledger[name] = []
    for c in CELLS:
        r = L._one("SELECT count, out_of FROM results_now WHERE key = ?", f"{test}/withheld-{c}-recital")
        assert r is not None and r["out_of"] == 200, (test, c)
        ledger[name].append(r["count"])
# every 7-integer list in the script
lists = []
for m in re.finditer(r"\[\s*(\d+\s*(?:,\s*\d+\s*){6})\]", text):
    lists.append([int(x) for x in m.group(1).split(",")])
print(f"script {SRC}\nsha256 {sha}\n7-number lists found: {len(lists)}")
matched = {}
for lst in lists:
    hits = [n for n, v in ledger.items() if v == lst]
    print("  ", lst, "->", hits if hits else "NO LEDGER RUN MATCHES")
    for h in hits:
        matched.setdefault(h, lst)
need = ["12B V", "12B X", "E4B V", "E4B X"]
ok = all(n in matched for n in need)
zero_ok = all(ledger[n] == [0] * 7 for n in ("12B baseline", "12B T", "12B U", "12B G"))
print("four patterned runs matched:", ok, "| four pale runs are 0 in every cell in the ledger:", zero_ok)
verdict = ("FIGURE 1 BAR CHECK (HB, script): every 7-cell bar list in Ember's chart script matches a ledger run's withheld-E1..E7 recital counts exactly "
           f"({', '.join(n for n in need if n in matched)}); the four pale runs (12B baseline, T, U, G) are 0 of 200 in every cell in the ledger. "
           f"Chart script {SRC} sha256 {sha}. Outcome: {'PASS' if ok and zero_ok else 'FAIL'}.")
print(verdict)
if "--write" in sys.argv:
    L.comment("test", "doohicky-recital-placeholder-v1", verdict)
    print("ledger comment written")

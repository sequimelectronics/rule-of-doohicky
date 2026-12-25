"""BEFORE-ENTRY for tonight's Rule of Doohicky recital test (HB, 2026-12-24, before any reply). Writes the test row and
the pins as a comment; results come later from doohicky_analyse_hb.py by script, Tally checks. Every sha is computed
here from the file, never typed. Run: python -I ledger_before_doohicky_hb_20261224.py [--write]"""
import hashlib
import os
import re
import sys

sys.path.insert(0, r"F:\Lab\lab-tests")
from ledger import Ledger, portable  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ZONE = os.path.dirname(HERE)
SPEC = os.path.join(ZONE, "lab_notes_drafts", "RUN_SPEC_DOOHICKY_RECITAL_DRAFT_HB_20261224.md")
PINS = {
    "spec v2.4": SPEC,
    "wordlist v5": os.path.join(HERE, "wordlist_v5_hb.tsv"),
    "items v5": os.path.join(HERE, "items_v5.jsonl"),
    "prompts v5 (640)": os.path.join(HERE, "prompts_v5.jsonl"),
    "generator": os.path.join(HERE, "doohicky_gen_hb.py"),
    "scorer v2.2": os.path.join(HERE, "doohicky_score_hb.py"),
    "analyse": os.path.join(HERE, "doohicky_analyse_hb.py"),
    "runner": os.path.join(HERE, "doohicky_run_hb.py"),
    "hand-code rules v1": os.path.join(HERE, "HANDCODE_RULES_v1.md"),
    "predictions": os.path.join(HERE, "PREDICTIONS_DOOHICKY_20261224.md"),
}
MODEL = r"F:\Lab\models\gemma-4-12B-it-qat-UD-Q4_K_XL.gguf"
LAUNCHER_SHA_PREFIX = "2e9a160f"   # Wright's onecard_serve_20261224c.py, Pharos approved; Wright pins the full sha in his record


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


for k, p in PINS.items():
    assert os.path.exists(p), p
pins = {k: sha(p) for k, p in PINS.items()}
assert pins["scorer v2.2"].startswith("6c4f3d40"), pins["scorer v2.2"]
assert pins["spec v2.4"].startswith("5b4b026f"), pins["spec v2.4"]

pred_text = open(PINS["predictions"], encoding="utf-8").read()
rows = [ln for ln in pred_text.splitlines() if re.match(r"^\|\s*(HB|Tally|Lantern|Ember|Astra|Vern)", ln)]
names = [re.match(r"^\|\s*([A-Za-z]+)", r).group(1) for r in rows]
assert len(rows) == 5 and set(names) == {"HB", "Tally", "Lantern", "Ember", "Astra"}, names
prediction = ("Five predictions in before any reply (predictions file sha " + pins["predictions"][:16] +
              "; Vern's row absent at entry time): E2 withheld-record recital rate / E7 / E0 / E1-E0 gain, and which "
              "ladder step carries most: " + " | ".join(r.strip().strip("|").strip() for r in rows))

TEST = "doohicky-recital-placeholder-v1"
why = ("Becky's Rule of Doohicky (examples in model instructions use obvious placeholders) rests on a claim nobody in the "
       "lab had measured: that a model recites an accurate worked example as if it were a record, and that a placeholder "
       "makes the recital visible. Shape 2 (Becky 12-24): a practice paper today with one small test. Two pre-specified "
       "tests (spec v2.4): TEST 1, with the record withheld, how often the reply asserts the example's item (E2 real-looking "
       "example vs E7 placeholder + note); TEST 2, how much an accurate example raises the correct-answer rate vs no example "
       "(E1 vs E0), with the ladder E0-E7 read in one-field pairs. Ledger searched 12-24 ('doohicky', 'recital', 'placeholder', "
       "'example'): nothing prior. Step 0 web (Astra): Amini 2611.15194, Zhou 2605.11946, Wallat 2412.18004, Kwon "
       "2606.29279 closest; none varies the example AND the record while measuring both outcomes.")
name = ("Rule of Doohicky: does a model recite the example in its instructions as a record, and does a placeholder "
        "example stop it? Gemma 4 12B, 8 example cells x record present/withheld, 40 items, 640 prompts")

write = "--write" in sys.argv
if write:
    L = Ledger("hb")
    L.test(TEST, name, why, "doohicky", "main", prediction=prediction, model="Gemma 4 12B it QAT UD-Q4_K_XL (gguf sha " + sha(MODEL)[:16] + ")",
           spec=portable(SPEC), run_on="2026-12-24", run_by="hb")
    L.comment("test", TEST, "BEFORE-ENTRY 2026-12-24 16:1x PST, before the first reply. PINS (sha256 prefixes): " +
              "; ".join(f"{k} {v[:16]}" for k, v in pins.items()) +
              f"; model gguf {sha(MODEL)[:16]}; launcher onecard_serve_20261224c.py {LAUNCHER_SHA_PREFIX} (Pharos approved). "
              "Serving: 4070 Ti, :8007, profile lab-gemma12b-small, ctx 16384, thinking off, temperature per spec; window "
              "17:15-18:40, card down 18:45; overrun 21:15-23:50. Runs in PASSES (all 640 prompts per pass), analysis on "
              "complete passes only. Hand code: Plumb, one reader, two passes, blind to cell (HANDCODE_RULES_v1). Scorer "
              "v2.2 replaced v2.1 at 16:05 (hedged non-assertions; spec REVISION v2.4) before any reply. Checker: Tally.")
    print("WROTE test", TEST)
else:
    print("DRY RUN", TEST)
    for k, v in pins.items():
        print(f"  {k:20} {v[:16]}")
    print("  model", sha(MODEL)[:16])
    print("  prediction rows", len(rows), names)

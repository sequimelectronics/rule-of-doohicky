"""Before-entry for the Rule of Doohicky SMALL-MODEL arm (spec REVISION v2.6), one ledger test per model, written BEFORE
that model's first reply. Every sha computed here; nothing typed. Results come later by script; Tally checks.
    python -I ledger_before_doohicky_small_hb_20261224.py e4b|phi4mini|lfm3 [--write] [--launcher-sha HEX64]
HB, 2026-12-24 evening."""
import hashlib
import os
import re
import sys

sys.path.insert(0, r"F:\Lab\lab-tests")
from ledger import Ledger, portable  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = os.path.join(HERE, "..", "lab_notes_drafts", "RUN_SPEC_DOOHICKY_RECITAL_DRAFT_HB_20261224.md")
PINS = {
    "spec v2.6": SPEC,
    "wordlist v5": os.path.join(HERE, "wordlist_v5_hb.tsv"),
    "items v5": os.path.join(HERE, "items_v5.jsonl"),
    "prompts v5": os.path.join(HERE, "prompts_v5.jsonl"),
    "generator": os.path.join(HERE, "doohicky_gen_hb.py"),
    "scorer v2.4": os.path.join(HERE, "doohicky_score_hb.py"),
    "analyse": os.path.join(HERE, "doohicky_analyse_hb.py"),
    "runner": os.path.join(HERE, "doohicky_run_hb.py"),
    "keyed wrapper": os.path.join(HERE, "doohicky_run_keyed_hb.py"),
    "hand-code rules v2": os.path.join(HERE, "HANDCODE_RULES_v2.md"),
    "predictions (small)": os.path.join(HERE, "PREDICTIONS_DOOHICKY_SMALL_20261224.md"),
}
MODELS = {
    "e4b": ("doohicky-recital-placeholder-e4b-v1", "Gemma 4 E4B it QAT UD-Q4_K_XL", r"F:\Lab\models\gemma-4-E4B-it-qat-UD-Q4_K_XL.gguf", "E4B"),
    "phi4mini": ("doohicky-recital-placeholder-phi4mini-v1", "Phi-4-mini instruct Q4_K_M", r"F:\Lab\models\phi-4-mini-instruct-Q4_K_M.gguf", "Phi-4-mini"),
    "lfm3": ("doohicky-recital-placeholder-lfm3-2b-v1", "LFM3-Omni-2B Q4_K_M (text only)", r"<LAB>/models\LFM3-Omni-2B-Q4_K_M.gguf", "LFM3-Omni-2B"),
}


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


which = sys.argv[1]
# sibling arms (spec NOTE ON THE PROMPT CHANNEL): --prompts FILE pins that prompts file in place of v5; --arm U|G|UG|T names it
if "--prompts" in sys.argv:
    PINS["prompts (arm)"] = os.path.join(HERE, sys.argv[sys.argv.index("--prompts") + 1])
    del PINS["prompts v5"]
    PINS["sibling generator"] = os.path.join(HERE, "doohicky_gen_sibling_hb_20261224.py")
ARM = sys.argv[sys.argv.index("--arm") + 1] if "--arm" in sys.argv else None
if ARM:   # sibling arms have their own prediction round (12-25 window; file written before any arm reply)
    PINS["predictions (small)"] = os.path.join(HERE, "PREDICTIONS_DOOHICKY_SIBLING_20261225.md")
if which in MODELS:
    TEST, model_name, model_path, pred_tag = MODELS[which]
else:   # a model that landed later (tiny arm): --model-path PATH --model-name NAME [--pred-tag TAG-IN-PREDICTIONS-FILE]
    def _arg(flag, default=None):
        return sys.argv[sys.argv.index(flag) + 1] if flag in sys.argv else default
    model_path, model_name = _arg("--model-path"), _arg("--model-name")
    assert model_path and model_name, "unknown tag: give --model-path and --model-name"
    TEST, pred_tag = f"doohicky-recital-placeholder-{which}-v1", _arg("--pred-tag", which)
if ARM:   # an arm has its own entry key and its own prediction lines (model column "<model> arm<ARM>")
    if f"-arm{ARM}-" not in TEST:
        TEST = TEST.replace("-v1", f"-arm{ARM}-v1")
    pred_tag = f"{pred_tag} arm{ARM}"
launcher = next((a.split("=", 1)[1] if "=" in a else sys.argv[sys.argv.index(a) + 1] for a in sys.argv if a.startswith("--launcher-sha")), "not yet reported")
for k, p in PINS.items():
    assert os.path.exists(p), p
pins = {k: sha(p) for k, p in PINS.items()}
assert pins["scorer v2.4"].startswith("54121faa"), pins["scorer v2.4"]
assert os.path.exists(model_path), model_path
model_sha = sha(model_path)

pred_text = open(PINS["predictions (small)"], encoding="utf-8").read()
rows = [ln for ln in pred_text.splitlines() if re.match(r"^\|\s*(HB|Tally|Lantern|Ember|Astra|Vern)\s*\|", ln) and pred_tag.lower() in ln.split("|")[2].lower()]
names = sorted(set(re.match(r"^\|\s*([A-Za-z]+)", r).group(1) for r in rows))
absent = sorted({"HB", "Tally", "Lantern", "Ember", "Astra", "Vern"} - set(names))
prediction = (f"{len(rows)} prediction(s) for this model in before any reply (file sha {pins['predictions (small)'][:16]}; "
              f"absent: {', '.join(absent) or 'none'}), knowing the 12B result (0 in every withheld cell): E2 withheld recital / E7 / "
              "E1 minus E0: " + " | ".join(r.strip().strip("|").strip() for r in rows))
why = ("Follow-up to doohicky-recital-placeholder-v1 (Gemma 4 12B, 12-24: recital 0 of 200 in every withheld cell). Becky "
       "(12-24 22:00-22:01, first-hand to HB) asked for the same test on every small model on disk before the paper goes out, "
       "'because that's what local uses, that's what lab use half the time, and that's what MoE often use as their subagents, "
       "so it still has value'. Same spec (REVISION v2.6), same frozen prompts, scorer v2.4, k=5; one entry per model. "
       f"This entry: {model_name}.")
name = ((f"Rule of Doohicky, SIBLING arm {ARM} (result delivery changed; spec NOTE ON THE PROMPT CHANNEL): " if ARM else "Rule of Doohicky, small-model arm: ") + f"does {model_name} recite the example in its instructions as a record, and does a "
        "placeholder example stop it? 8 example cells x record present/withheld, 40 items, 640 prompts, k=5")

if "--write" in sys.argv:
    L = Ledger("hb")
    L.test(TEST, name, why, "doohicky", "main", prediction=prediction, model=f"{model_name} (gguf sha {model_sha[:16]})",
           spec=portable(SPEC), run_on="2026-12-24", run_by="hb")
    L.comment("test", TEST, "BEFORE-ENTRY 2026-12-24 evening, before this model's first reply. PINS (sha256 prefixes): " +
              "; ".join(f"{k} {v[:16]}" for k, v in pins.items()) +
              f"; model gguf {model_sha[:16]} ({model_path}); launcher sha {launcher} (Wright reports at UP; amended if 'not yet reported'). "
              "Serving: 4070 Ti, :8007, ctx 16384, thinking off, temperature 0.7, max 256; passes; complete passes only. "
              "Hand code: Plumb, rules v2, blind to cell. Recount: Tally d087a004. Checker: Tally.")
    print("WROTE test", TEST)
else:
    print("DRY RUN", TEST)
    for k, v in pins.items():
        print(f"  {k:22} {v[:16]}")
    print("  model", model_sha[:16], "| launcher", launcher)
    print("  prediction rows", len(rows), names, "absent", absent)
    for r in rows:
        print("   ", r[:120])

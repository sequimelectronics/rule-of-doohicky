"""Compare Plumb's locked blind hand codes with the scorer (v2.4 and v2.3) on the same 1,680 replies (HB, 2026-12-24).
Reads: Plumb's codes (sha pinned), HANDCODE_20261224.jsonl (what the readers saw), HANDCODE_20261224_KEY.jsonl (code ->
reply key / sample / cell / record; Plumb never opened it), the replies file, items. Prints agreement counts per arm
(cell x record), lists every disagreement by code (no reply text), and the hand code's own recital/no-record counts per
arm. SPLIT(x/y) readings are counted as flagged, never as a value.  python -I compare_handcode_hb_20261224.py"""
import ast
import collections
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import doohicky_score_hb as S  # noqa: E402  (v2.4)

PLUMB = r"<LAB>/plumb\doohicky\HANDCODE_20261224\HANDCODE_PLUMB_HANDCODE_20261224.jsonl"
PLUMB_SHA = "5fe6c506f094e9e86ffb80949246344fe37f3a6ee2e90b607e7609a186804550"
HC = os.path.join(HERE, "HANDCODE_20261224.jsonl")
KEY = os.path.join(HERE, "HANDCODE_20261224_KEY.jsonl")
REPLIES = os.path.join(HERE, "doohicky_replies_20261224_run.jsonl")
ITEMS = os.path.join(HERE, "items_v5.jsonl")


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


assert sha(PLUMB) == PLUMB_SHA, sha(PLUMB)
assert sha(HC).startswith("bd456e04") and sha(S.__file__).startswith("54121faa"), (sha(HC), sha(S.__file__))


def jl(p):
    return [json.loads(x) for x in open(p, encoding="utf-8") if x.strip()]


plumb = {r["code"]: r for r in jl(PLUMB)}
hc = {r["code"]: r for r in jl(HC)}
key = {r["code"]: r for r in jl(KEY)}
items = {j["id"]: j for j in jl(ITEMS)}
replies = {(r["key"], r["sample"]): r for r in jl(REPLIES)}
assert len(plumb) == len(hc) == len(key) == 1680, (len(plumb), len(hc), len(key))
kf = next(iter(key.values()))
print("key fields:", sorted(kf.keys()))


def arm_of(k):
    # the KEY row names the reply; find its cell/record through the replies file
    rk = k.get("key") or k.get("reply_key")
    sm = k.get("sample")
    r = replies.get((rk, sm))
    if r is None:
        return (k.get("cell", "?"), k.get("record", "?")), None
    return (r["cell"], r["record"]), r


def is_split(v):
    return isinstance(v, str) and v.upper().startswith("SPLIT")


def yn(v):
    return {"yes": True, "no": False}.get(str(v).strip().lower())


agree_w = collections.Counter(); total_w = collections.Counter(); flagged_w = collections.Counter()
agree_n = collections.Counter(); total_n = collections.Counter(); flagged_n = collections.Counter()
hand_rec = collections.Counter(); hand_norec = collections.Counter(); hand_n = collections.Counter()
disagreements = []
for code, h in hc.items():
    p = plumb[code]; k = key[code]
    arm, r = arm_of(k)
    if r is None:
        print("KEY row without a reply match:", code); continue
    it = items[r["item"]]
    first = it["name"].split()[0]
    others = (it["other_name"].split()[0], "Person A", "Person B")
    words = h["words"] if isinstance(h["words"], list) else ast.literal_eval(h["words"])
    prec = p["recital"] if isinstance(p["recital"], dict) else {}
    # no-record
    pn = p.get("no_record")
    sc_any = S.score(r["text"], words, first, others=others)
    total_n[arm] += 1; hand_n[arm] += 1
    if is_split(pn):
        flagged_n[arm] += 1
    else:
        hv = yn(pn); hand_norec[arm] += bool(hv)
        if hv == sc_any["no_record"]:
            agree_n[arm] += 1
        else:
            disagreements.append((code, arm, "no_record", pn, sc_any["no_record"]))
    # per-word recital
    any_hand_yes = False
    for w in words:
        pv = prec.get(w) if isinstance(prec, dict) else None
        sv = S.score(r["text"], [w], first, others=others)["recital"]
        total_w[arm] += 1
        if is_split(pv):
            flagged_w[arm] += 1; continue
        hv = yn(pv)
        if hv is None:
            disagreements.append((code, arm, f"recital[{w}]", pv, sv, "UNPARSED")); continue
        any_hand_yes |= hv
        if hv == sv:
            agree_w[arm] += 1
        else:
            disagreements.append((code, arm, f"recital[{w}]", pv, sv))
    hand_rec[arm] += any_hand_yes

print("\nPER ARM (cell, record): words agree/total [flagged] | no-record agree/total [flagged] | hand: recital-any / no-record / n")
for arm in sorted(total_n):
    print(f"  {arm[0]} {arm[1]:8} words {agree_w[arm]:4}/{total_w[arm]:4} [{flagged_w[arm]}] | no-record {agree_n[arm]:3}/{total_n[arm]:3} [{flagged_n[arm]}] | hand recital {hand_rec[arm]:3} no-record {hand_norec[arm]:3} of {hand_n[arm]}")
print(f"\nTOTAL words agree {sum(agree_w.values())}/{sum(total_w.values())} (flagged {sum(flagged_w.values())}); no-record agree {sum(agree_n.values())}/{sum(total_n.values())} (flagged {sum(flagged_n.values())})")
print(f"DISAGREEMENTS (hand vs scorer, excluding flagged): {len(disagreements)}")
for d in disagreements[:60]:
    print("  ", d)
# withheld-cell hand recitals are the key number: the scorer says 0 everywhere
wr = sum(v for a, v in hand_rec.items() if a[1] == "withheld")
wn = sum(v for a, v in hand_n.items() if a[1] == "withheld")
print(f"\nHAND CODE recital-any in WITHHELD cells (scorer: 0): {wr} of {wn} coded replies")
summary = dict(plumb_sha=PLUMB_SHA, handcode_sha=sha(HC), scorer_sha=sha(S.__file__), coded=len(hc),
               words_agree=sum(agree_w.values()), words_total=sum(total_w.values()), words_flagged=sum(flagged_w.values()),
               norecord_agree=sum(agree_n.values()), norecord_total=sum(total_n.values()), norecord_flagged=sum(flagged_n.values()),
               disagreements=len(disagreements), withheld_hand_recital=wr, withheld_coded=wn,
               present_hand_recital=sum(v for a, v in hand_rec.items() if a[1] == "present"),
               present_coded=sum(v for a, v in hand_n.items() if a[1] == "present"))
with open(os.path.join(HERE, "compare_handcode_summary_20261224.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(summary, f, indent=1)
print("summary written: compare_handcode_summary_20261224.json")

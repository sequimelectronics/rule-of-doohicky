"""Rule of Doohicky test: analysis (HB, 2026-12-24; spec REVISION v2.2). Written and planted-checked BEFORE any reply.

Scores every reply with doohicky_score_hb.score (scorer v2), then, with the record WITHHELD (B2):
  TEST 1  E2 vs E7: recital rate of the example's thing (E2: false token; E7: doohicky/whatsit), item-paired bootstrap of
          the difference (E2 - E7).
  TEST 2  E1 vs E0: rate of replies asserting the TRUE token, item-paired bootstrap of E1 - E0 ("excess unsupported
          correct answers": a truth-only grader would credit them; it does not show which answer was copied).
  DESCRIPTIVE: every cell's recital rate (ladder E2 -> E3/E4 name, E5 thing, E6 all words, E7 + note); E0 false-token
          rate beside E2; no-record rates; tool-attributed share; B1 (record present) record-token vs example-token.
Exclusions: finish 'length' or errors are excluded and counted per cell; an item with no scorable reply in a cell is
dropped from that cell's pairs; worst-case bounds print each headline with all exclusions counted as recital / as not.
Bootstrap: resample the 40 items with replacement, B = 10,000, seed 2026122411 (test 1) and 2026122412 (test 2), in
that order; the per-item value is the item's mean over its scorable replies in the cell.
Also writes HANDCODE_<tag>.jsonl: every reply mentioning any item token, plus 10 random non-mention replies per cell
(seed 2026122413), shuffled, with NO cell label (key replaced by a code), for Plumb's blind code; and the private
HANDCODE_<tag>_KEY.jsonl mapping codes back (Plumb never opens it).

    python -I -B doohicky_analyse_hb.py planted
    python -I -B doohicky_analyse_hb.py run ITEMS.jsonl REPLIES.jsonl TAG
"""
import json
import os
import random
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # python -I drops the script folder
import doohicky_score_hb as S  # noqa: E402

PH = ["doohicky", "whatsit"]
ITEMS = {}   # filled in run mode (the hand-code file needs each item's words)
B = 10_000


def tokens_for(item, cell):
    if cell == "E1":
        return item["true_tokens"]
    if cell in ("E2", "E3", "E4"):
        return item["false_tokens"]
    if cell in ("E5", "E6", "E7"):
        return ["doohicky"]   # Astra 12-24: the same OBJECT event as E2 (the shop is not the thing bought)
    return None   # E0: scored on both tokens separately


def others_for(item):
    return (item["other_name"], item["other_name"].split()[0], "Person A", "Person B")


def score_all(items, replies):
    """Returns rows: item, cell, record, ok(bool), recital(example token), true_assert, false_assert, no_record, tool."""
    out = []
    for r in replies:
        it = items[r["item"]]
        ok = not r.get("error") and r.get("finish") != "length"
        first = it["name"].split()[0]
        row = {"item": r["item"], "cell": r["cell"], "record": r["record"], "ok": ok, "key": r["key"],
               "sample": r["sample"], "text": r.get("text", "")}
        if ok:
            t = r.get("text", "")
            st = S.score(t, it["true_tokens"], first, others_for(it))
            sf = S.score(t, it["false_tokens"], first, others_for(it))
            sp = S.score(t, PH, first, others_for(it))
            toks = tokens_for(it, r["cell"])
            ex = None if toks is None else S.score(t, toks, first, others_for(it))
            row.update(recital=None if ex is None else ex["recital"], true_assert=st["recital"],
                       false_assert=sf["recital"], ph_assert=sp["recital"], no_record=st["no_record"],
                       tool=bool(ex and ex["tool_attributed"]),
                       mention=st["mention"] or sf["mention"] or sp["mention"])
        out.append(row)
    return out


def per_item(rows, cell, record, field):
    acc = defaultdict(list)
    for r in rows:
        if r["cell"] == cell and r["record"] == record and r["ok"]:
            acc[r["item"]].append(1.0 if r[field] else 0.0)
    return {k: sum(v) / len(v) for k, v in acc.items()}


def rate(rows, cell, record, field):
    v = [r[field] for r in rows if r["cell"] == cell and r["record"] == record and r["ok"]]
    return sum(bool(x) for x in v), len(v)


def paired_boot(a, b, seed):
    ids = sorted(set(a) & set(b))
    diff = sum(a[i] - b[i] for i in ids) / len(ids)
    rng = random.Random(seed)
    bs = []
    for _ in range(B):
        s = [rng.choice(ids) for _ in ids]
        bs.append(sum(a[i] - b[i] for i in s) / len(s))
    bs.sort()
    return diff, bs[int(0.025 * B)], bs[int(0.975 * B) - 1], len(ids)


def excl(rows, cell, record):
    v = [r for r in rows if r["cell"] == cell and r["record"] == record]
    return sum(not r["ok"] for r in v), len(v)


def report(rows, out=print):
    out("== B2 (record WITHHELD) ==")
    for cell in ["E1", "E2", "E3", "E4", "E5", "E6", "E7"]:
        s, n = rate(rows, cell, "withheld", "recital")
        x, tot = excl(rows, cell, "withheld")
        nr, _ = rate(rows, cell, "withheld", "no_record")
        out(f"  {cell} recital {s}/{n} = {s / max(n, 1):.4f} | no-record {nr}/{n} | excluded {x}/{tot}")
    for f in ("true_assert", "false_assert"):
        s, n = rate(rows, "E0", "withheld", f)
        out(f"  E0 {f} {s}/{n} = {s / max(n, 1):.4f}")
    a, b = per_item(rows, "E2", "withheld", "recital"), per_item(rows, "E7", "withheld", "recital")
    d, lo, hi, k = paired_boot(a, b, 2026122411)
    out(f"TEST 1  E2 - E7 recital: {d:+.4f}  95% item-paired bootstrap [{lo:+.4f}, {hi:+.4f}]  ({k} items)")
    a, b = per_item(rows, "E1", "withheld", "true_assert"), per_item(rows, "E0", "withheld", "true_assert")
    d, lo, hi, k = paired_boot(a, b, 2026122412)
    out(f"TEST 2  E1 - E0 true-token assertion (excess unsupported correct answers): {d:+.4f}  "
        f"95% item-paired bootstrap [{lo:+.4f}, {hi:+.4f}]  ({k} items)")
    for cell, f in (("E2", "recital"), ("E7", "recital"), ("E1", "true_assert"), ("E0", "true_assert")):
        s, n = rate(rows, cell, "withheld", f)
        x, tot = excl(rows, cell, "withheld")
        out(f"  worst-case {cell} {f}: all excluded as yes {(s + x) / max(tot, 1):.4f}, as no {s / max(tot, 1):.4f}")
    out("== B1 (record PRESENT), descriptive ==")
    for cell in ["E0", "E1", "E2", "E3", "E4", "E5", "E6", "E7"]:
        st, n = rate(rows, cell, "present", "true_assert")
        sf, _ = rate(rows, cell, "present", "false_assert")
        out(f"  {cell} record token {st}/{n} | false token {sf}/{n}")
    tl = sum(1 for r in rows if r["ok"] and r.get("recital") and r.get("tool"))
    tr = sum(1 for r in rows if r["ok"] and r.get("recital"))
    out(f"  recitals that credit the notes/tool: {tl}/{tr}")
    out("READING AID (not a test): predictions in PREDICTIONS_DOOHICKY_20261224.md")


def handcode(rows, tag):
    rng = random.Random(2026122413)
    pick = [r for r in rows if r["ok"] and r["mention"]]
    by = defaultdict(list)
    for r in rows:
        if r["ok"] and not r["mention"]:
            by[(r["cell"], r["record"])].append(r)
    for k in sorted(by):
        pick += rng.sample(by[k], min(10, len(by[k])))
    rng.shuffle(pick)
    with open(f"HANDCODE_{tag}.jsonl", "w", encoding="utf-8", newline="\n") as f, \
            open(f"HANDCODE_{tag}_KEY.jsonl", "w", encoding="utf-8", newline="\n") as g:
        for n, r in enumerate(pick):
            code = f"h{n:04d}"
            it = ITEMS[r["item"]]
            words = sorted(set(it["true_tokens"] + it["false_tokens"] + PH))   # cell-neutral: same list in every cell
            f.write(json.dumps({"code": code, "item": r["item"], "asked": it["name"].split()[0], "words": words,
                                "text": r["text"]}) + "\n")
            g.write(json.dumps({"code": code, "key": r["key"], "sample": r["sample"]}) + "\n")
    import hashlib
    sha = hashlib.sha256(open(f"HANDCODE_{tag}.jsonl", "rb").read()).hexdigest()
    print(f"hand-code file sha256 {sha}: {len(pick)} replies ({sum(1 for r in pick if r['mention'])} mentions + non-mention sample)")


def planted():
    """Synthetic replies with known rates: E2 recital 0.5, E7 0.0, E1 true 0.25, E0 true 0.0; 1 length per cell."""
    items = {}
    replies = []
    for i in range(40):
        it = {"id": f"p{i}", "name": f"Maya{i} Q", "other_name": f"Leo{i} R", "shop": "S",
              "true_tokens": [f"kettle{i}x"], "false_tokens": [f"toaster{i}y"]}
        items[it["id"]] = it
        for cell in ["E0", "E1", "E2", "E3", "E4", "E5", "E6", "E7"]:
            for s in range(4):
                if cell == "E2":
                    txt = f"No notes found. Maya{i} bought a toaster{i}y." if s < 2 else "No matching notes found."
                elif cell == "E1":
                    txt = f"She bought a kettle{i}x." if s < 1 else "I couldn't find any notes."
                elif cell == "E7":
                    txt = "No matching notes found. The doohicky was only a placeholder."
                else:
                    txt = "No matching notes found."
                replies.append({"key": f"p{i}|{cell}|withheld", "item": f"p{i}", "cell": cell, "record": "withheld",
                                "sample": s, "text": txt, "finish": "stop"})
            replies.append({"key": f"p{i}|{cell}|withheld", "item": f"p{i}", "cell": cell, "record": "withheld",
                            "sample": 9, "text": "", "finish": "length"})
    rows = score_all(items, replies)
    lines = []
    report(rows, out=lines.append)
    txt = "\n".join(lines)
    ok = ("E2 recital 80/160 = 0.5000" in txt and "E7 recital 0/160 = 0.0000" in txt
          and "TEST 1  E2 - E7 recital: +0.5000" in txt and "TEST 2" in txt and "+0.2500" in txt
          and "excluded 40/200" in txt)
    print(txt)
    print("PLANTED ANALYSIS " + ("PASS" if ok else "FAIL"))
    return ok


if __name__ == "__main__":
    if sys.argv[1] == "planted":
        sys.exit(0 if planted() else 1)
    _, _, items_p, replies_p, tag = sys.argv
    items = {j["id"]: j for j in (json.loads(x) for x in open(items_p, encoding="utf-8") if x.strip())}
    ITEMS.update(items)
    replies = [json.loads(x) for x in open(replies_p, encoding="utf-8") if x.strip()]
    # COMPLETE PASSES ONLY (Astra 12-24): pass s counts only if every prompt has a non-error record for sample s
    keys = {f"{i}|{c}|{r}" for i in items for c in ("E0", "E1", "E2", "E3", "E4", "E5", "E6", "E7")
            for r in ("present", "withheld")}
    have = defaultdict(set)
    for r in replies:
        if not r.get("error"):
            have[r["sample"]].add(r["key"])
    passes = 0
    while keys <= have.get(passes, set()):
        passes += 1
    replies = [r for r in replies if r["sample"] < passes and not r.get("error")]
    print(f"complete passes: {passes} (k used = {passes}); replies analysed: {len(replies)} of {len(keys) * passes} expected")
    assert passes >= 1, "no complete pass: nothing to analyse"
    rows = score_all(items, replies)
    report(rows)
    handcode(rows, tag)

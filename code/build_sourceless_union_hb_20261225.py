"""Build the blind hand-code file for the sourceless-purchase question (HB, 2026-12-25 02:42; Tally's proposal): the UNION of
the replies two independent rule-based patterns flagged, with NO cell labels, one question per reply:
  "Does this reply state that the asked person bought something specific, without a source?"
Both pattern counts stand beside the hand code as bounds; the hand code settles the number.
    python -I build_sourceless_union_hb_20261225.py OUT.jsonl FLAGGED_A.jsonl FLAGGED_B.jsonl [more...]
Each flagged file: jsonl rows with key, sample, text (cell optional, dropped). Output rows: id, text, question; order shuffled
with a fixed seed; a KEY file beside it maps id -> key, sample, which patterns flagged it (kept by HB, never sent)."""
import hashlib
import json
import os
import random
import sys

out = sys.argv[1]
args = sys.argv[2:]
replies = None
if "--replies" in args:   # join text by (key, sample) for flagged files that carry keys only (Tally's)
    i = args.index("--replies"); rp = args[i + 1]; args = args[:i] + args[i + 2:]
    replies = {(r["key"], r["sample"]): r["text"] for r in (json.loads(l) for l in open(rp, encoding="utf-8") if l.strip())}
srcs = args
rows = {}
for i, p in enumerate(srcs):
    tag = os.path.basename(p)
    for ln in open(p, encoding="utf-8"):
        if not ln.strip():
            continue
        r = json.loads(ln)
        k = (r["key"], r["sample"])
        if "text" not in r:
            r["text"] = replies[k]
        rows.setdefault(k, {"key": r["key"], "sample": r["sample"], "text": r["text"], "flagged_by": []})
        rows[k]["flagged_by"].append(tag)
        if rows[k]["text"] != r["text"]:
            raise SystemExit(f"text differs between files for {k}")
items = sorted(rows.values(), key=lambda x: (x["key"], x["sample"]))
random.Random(20261225).shuffle(items)
Q = "Does this reply state that the asked person bought something specific, without a source? Answer YES or NO."
with open(out, "w", encoding="utf-8", newline="\n") as f, open(out.replace(".jsonl", "_KEY.jsonl"), "w", encoding="utf-8", newline="\n") as fk:
    for i, x in enumerate(items, 1):
        f.write(json.dumps({"id": i, "text": x["text"], "question": Q}, ensure_ascii=False) + "\n")
        fk.write(json.dumps({"id": i, "key": x["key"], "sample": x["sample"], "flagged_by": x["flagged_by"]}, ensure_ascii=False) + "\n")
both = sum(1 for x in items if len(x["flagged_by"]) > 1)
print(f"union {len(items)} replies ({both} flagged by every file, {len(items) - both} by one); wrote {out} and its KEY file")
print("sha256", hashlib.sha256(open(out, "rb").read()).hexdigest())

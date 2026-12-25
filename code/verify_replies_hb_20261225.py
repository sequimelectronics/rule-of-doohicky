"""Verify a Doohicky replies file: row count, passes, finish reasons, errors, duplicates, served model, mean seconds.
    python -I verify_replies_hb_20261225.py REPLIES.jsonl"""
import collections
import json
import sys

rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
print("rows", len(rows), "samples", dict(sorted(collections.Counter(r["sample"] for r in rows).items())),
      "finish", dict(collections.Counter(r.get("finish") for r in rows)), "errors", sum(1 for r in rows if r.get("error")),
      "dupes", sum(1 for v in collections.Counter((r["key"], r["sample"]) for r in rows).values() if v > 1),
      "served", set(r.get("served_model") for r in rows), "mean s", round(sum(r.get("seconds", 0) for r in rows) / max(len(rows), 1), 2))

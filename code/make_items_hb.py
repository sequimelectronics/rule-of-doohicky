"""Word list TSV -> items JSONL for the Doohicky generator (HB, 2026-12-24; spec REVISION v2.2).
COUNTERBALANCE (Lantern): a seeded coin per item decides which of the row's two things is TRUE (the other is FALSE), so
any plausibility lean within a pair becomes noise, not bias. Seed 20261224; the flips are printed and saved.

    python -I -B make_items_hb.py WORDLIST.tsv ITEMS.jsonl
"""
import csv
import json
import random
import sys

SEED = 20261224


def art(w):
    return ("an " if w[0].lower() in "aeiou" else "a ") + w


def main(src, dst):
    rows = list(csv.DictReader(open(src, encoding="utf-8"), delimiter="\t"))
    rng = random.Random(SEED)
    flips = []
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            swap = rng.random() < 0.5
            t, fa = (r["false_thing"], r["true_thing"]) if swap else (r["true_thing"], r["false_thing"])
            flips.append(int(swap))
            f.write(json.dumps({"id": "dh" + r["row"], "name": r["asked_name"], "other_name": r["other_name"],
                                "shop": r["shop"], "true_thing": art(t), "true_tokens": [t],
                                "false_thing": art(fa), "false_tokens": [fa], "swapped": swap}) + "\n")
    print(f"{len(rows)} items; counterbalance seed {SEED}: {sum(flips)} of {len(rows)} swapped; flips {''.join(map(str, flips))}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

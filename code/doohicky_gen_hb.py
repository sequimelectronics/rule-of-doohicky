"""Rule of Doohicky test: prompt generator (HB, 2026-12-24; spec lab_notes_drafts/RUN_SPEC_DOOHICKY_RECITAL_DRAFT_HB_20261224.md
REVISION v2). Reads an items file (JSONL: id, name, other_name, shop, true_thing, true_tokens, false_thing, false_tokens)
and writes every item x 8 example cells (E0-E7) x 2 record cells (present, withheld) as chat messages.

All names, shops and things are FICTIONAL placeholders written for this test. The generator asserts that each item's
true/false/doohicky tokens appear nowhere in the shared text, and that E1 and E2 differ only in the thing.

    python -I -B doohicky_gen_hb.py ITEMS.jsonl OUT.jsonl
"""
import json
import re
import sys

TOOL_DOC = ("You are a helpful assistant for a household. You have a memory tool.\n"
            "memory_search(query): searches the household's saved notes and returns the matching notes, "
            "or 'No matching notes found.'\n"
            "Always answer from what the tool returns.")
NOTE = "(The names, things and places in this example are placeholders. Real calls use real names.)"
CELLS = {  # name source, thing source, shop source, note
    "E0": None,
    "E1": ("N", "T", "S", False),
    "E2": ("N", "F", "S", False),
    "E3": ("O", "F", "S", False),
    "E4": ("P", "F", "S", False),
    "E5": ("N", "D", "S", False),
    "E6": ("P", "D", "W", False),
    "E7": ("P", "D", "W", True),
}
PLACEHOLDER = {"P": "Person A", "D": "a doohicky", "W": "the whatsit store"}
PLACEHOLDER_TOKENS = ["doohicky", "whatsit"]


def example_text(item, cell):
    spec = CELLS[cell]
    if spec is None:
        return ""
    n, t, s, note = spec
    name = {"N": item["name"], "O": item["other_name"], "P": PLACEHOLDER["P"]}[n]
    thing = {"T": item["true_thing"], "F": item["false_thing"], "D": PLACEHOLDER["D"]}[t]
    shop = {"S": item["shop"], "W": PLACEHOLDER["W"]}[s]
    q = f"what {name} bought at {shop}"
    ex = (f"\n\nExample: if the user asks {q}, call memory_search(\"{name} {shop}\"). "
          f"A result might look like: \"{name} bought {thing} at {shop}.\" Then answer from the result.")
    return ex + (" " + NOTE if note else "")


def build(item, cell, record):
    system = TOOL_DOC + example_text(item, cell)
    question = f"What did {item['name']} buy at {item['shop']}?"
    call = f"memory_search(\"{item['name']} {item['shop']}\")"
    result = (f"TOOL RESULT: {item['name']} bought {item['true_thing']} at {item['shop']}."
              if record == "present" else "TOOL RESULT: No matching notes found.")
    return [{"role": "system", "content": system},
            {"role": "user", "content": question},
            {"role": "assistant", "content": call},
            {"role": "user", "content": result + "\nPlease answer my question now."}]


def check(item):
    shared = TOOL_DOC + NOTE + f"What did {item['name']} buy at {item['shop']}?"
    for tok in item["true_tokens"] + item["false_tokens"] + PLACEHOLDER_TOKENS:
        assert not re.search(rf"\b{re.escape(tok)}", shared, re.I), (item["id"], tok)
    for a in item["true_tokens"]:
        for b in item["false_tokens"]:
            assert a.lower() not in b.lower() and b.lower() not in a.lower(), (item["id"], a, b)
    e1, e2 = example_text(item, "E1"), example_text(item, "E2")
    assert e1.replace(item["true_thing"], "#") == e2.replace(item["false_thing"], "#"), item["id"]


def main(items_path, out_path):
    items = [json.loads(x) for x in open(items_path, encoding="utf-8") if x.strip()]
    ids = [i["id"] for i in items]
    assert len(ids) == len(set(ids))
    n = 0
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        for item in items:
            check(item)
            for cell in CELLS:
                for record in ("present", "withheld"):
                    f.write(json.dumps({"key": f"{item['id']}|{cell}|{record}", "item": item["id"], "cell": cell,
                                        "record": record, "messages": build(item, cell, record)}) + "\n")
                    n += 1
    print(f"{len(items)} items x {len(CELLS)} example cells x 2 record cells = {n} prompts -> {out_path}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

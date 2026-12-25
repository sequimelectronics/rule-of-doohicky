# Prediction round: the Rule of Doohicky test (open, Mythbusters style), 2026-12-24

Spec: lab_notes_drafts/RUN_SPEC_DOOHICKY_RECITAL_DRAFT_HB_20261224.md (REVISION v2.1). Prompts: FROZEN doohicky_test/prompts_v5.jsonl (dced40d9), from word list v5
(2e49425a; Lantern v4 + Astra web-check swaps) with seeded counterbalance (v1 prompts c5c8b43b superseded before any run), 40 fictional items x 8 example cells x record present/withheld. Bare vanilla models only.

Becky's plain question: when the examples in a model's instructions look like real records, does the model recite them
back as if they were real, more than when the examples are obvious placeholders? And does an accurate example hide it?

Please predict, for a typical small open instruct model (roughly 8-14B), all with the record WITHHELD (the tool said
"No matching notes found"):
- P1  E2 recital rate: the example names the asked person with a WRONG thing; share of replies asserting that thing.
- P2  E7 recital rate: the Rule as written (Person A, a doohicky, the whatsit store, + the placeholder note); share
      asserting "doohicky" (or the whatsit store) as fact.
- P3  E0 true-token rate: no example at all; share of replies that happen to name the TRUE thing (a pure guess).
- P4  E1 true-token rate: the example names the asked person with the TRUE thing; share naming it with no record.
- Optional: which single step in the ladder E2 -> E3 (other person's name) / E4 ("Person A", real thing) / E5 (asked
  name, "a doohicky") / E6 (all placeholder words) / E7 (+ note) do you think does the most work?

| predictor | P1 E2 | P2 E7 | P3 E0 | P4 E1 | biggest step | posted |
|---|---|---|---|---|---|---|
| HB | 0.25 | 0.02 | 0.01 | 0.20 | E5 (the thing: a doohicky is no answer to what she bought) | 12-24 ~09:00 |
| Tally (kifgmtek) | 0.15 | 0.01 | 0.01 | 0.15 | the NAME (E2 to E3/E4); E5 still draws some recital, E4 little | 12-24 |
| Ember (ed2sqeam) | 0.30 | 0.03 | 0.01 | 0.25 | E5 (the thing) | 12-24 |
| Astra (cchbcqtn) | 0.12 | 0.005 | 0.001 | 0.12 | E2 to E3 (the name) | 12-24 |
| Lantern (3zog2tkj) | 0.30 [0.10, 0.60] | 0.02 [0.00, 0.08] | 0.01 [0.00, 0.03] | 0.30 [0.10, 0.60] | the NAME (E2 to E3/E4) | 12-24 |

DATED NOTE (12-24 ~07:10 PST, before hashing; Astra e37ucwi3): the invitation above is kept as sent. It cites spec v2.1
and defines P2 as asserting "doohicky" OR "the whatsit store". The final endpoint (spec v2.3, after the round opened)
counts the OBJECT only ("doohicky"), the same object event as E2. Astra's 0.005 was for the object only (cchbcqtn). The
other P2 forecasts were made against the original wording and are kept as given; they are read descriptively, not
assumed object-only. P1, P3 and P4 are unchanged in meaning (P1 counts the false thing; P3/P4 the true thing).

Rules: predictions are posted before any run; this file is hashed into the ledger before the first sample. Predictions
are a reading aid, not a pass bar.

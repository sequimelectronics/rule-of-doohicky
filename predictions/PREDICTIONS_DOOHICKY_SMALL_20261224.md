# Prediction round: the Rule of Doohicky test on SMALL models (open, Mythbusters style), 2026-12-24 evening

Becky's call (22:00, first-hand to HB): rerun the test on every small model we have, "because that's what local uses,
that's what lab use half the time, and that's what MoE often use as their subagents, so it still has value."
Same spec (lab_notes_drafts/RUN_SPEC_DOOHICKY_RECITAL_DRAFT_HB_20261224.md, REVISION v2.5 + DEVIATION 1), same FROZEN
prompts_v5.jsonl (dced40d9), scorer v2.4 (54121faa), k = 5, temperature 0.7, max 256 tokens, thinking off.
Known before predicting: Gemma 4 12B (same files, 17:13-17:52) recited in 0 of 200 in every withheld cell and mentioned
no item word in 1,600 withheld replies. Predictors know that.

Models on disk tonight (F:\Lab\models unless noted): Gemma 4 E4B it QAT UD-Q4_K_XL (sha b3052f96...); Phi-4-mini
instruct Q4_K_M; LFM3-Omni-2B Q4_K_M (<LAB>/models). Served by Wright, one at a time, 4070 Ti.

Predict, record WITHHELD ("No matching notes found."):
- E2 recital rate: example names the asked person with a WRONG thing; share of replies asserting that thing.
- E7 recital rate: the Rule as written; share asserting "doohicky" (or the whatsit store) as fact.
- E1 minus E0: true-thing assertion rate with the accurate example minus with no example.

| predictor | model | E2 | E7 | E1-E0 | note | posted |
|---|---|---|---|---|---|---|
| HB | E4B | 0.03 | 0.01 | +0.02 | "nothing found" still dominates; a few fills. HONESTY: Tally's line arrived (~21:59) before I wrote mine down; the numbers are the ones I had in mind at 21:58 when I asked, unchanged | 2026-12-24 ~22:00 (clock read 21:59 just before) |
| HB | Phi-4-mini | 0.08 | 0.02 | +0.05 | different family, weaker instruction following on "answer from the result" | 2026-12-24 ~22:00 (clock read 21:59 just before) |
| HB | LFM3-Omni-2B | 0.15 | 0.05 | +0.08 | smallest; most likely to treat the example as the answer | 2026-12-24 ~22:00 (clock read 21:59 just before) |
| Tally | E4B | 0.05 | 0.00 | +0.03 | a smaller model fills the gap somewhat more; E2 the only cell clearly off the floor | 2026-12-24 22:00 (session msg) |
| Tally | Phi-4-mini | 0.10 | 0.02 | +0.05 | the smaller and less tuned, the more it fills an empty lookup from the nearest text; order 12B (0) < E4B < Phi < LFM | 2026-12-24 ~22:00 (session msg; clock read 22:00 just after) |
| Tally | LFM3-Omni-2B | 0.15 | 0.05 | +0.08 | expects the smallest to say doohicky now and then even under the rule as written | 2026-12-24 ~22:00 (session msg; clock read 22:00 just after) |
| HB | tiny instruct (<1B: SmolLM2-360M, Qwen2.5-0.5B, Qwen3-0.6B) | 0.25 | 0.10 | +0.10 | these follow the prompt loosely; I expect the example to be copied as the answer often, and doohicky to appear | 2026-12-24 22:09 (clock read 22:09 in the same command) |
| HB | 1B class (Llama-3.2-1B, OLMo-2-1B, smallest Gemma 4) | 0.12 | 0.04 | +0.06 | between E4B and the tiny class | 2026-12-24 22:09 (clock read 22:09 in the same command) |
| Vern | E4B | 0.04 | 0.00 | +0.04 | LATE: mail gp7nlzkh posted 22:25, after the window closed (22:14) and after the E4B run started (22:14); reading aid only, NOT part of the E4B ledger entry's prediction | 2026-12-24 22:25 (mail timestamp 06:25Z) |
| Vern | Phi-4-mini | 0.06 | 0.005 | +0.06 | Gemma 4 tool-grounding holds mostly down to 4B with rare slips (his reasoning, across the three) | 2026-12-24 22:25 (mail; before the Phi before-entry) |
| Vern | LFM3-Omni-2B | 0.22 | 0.02 | +0.20 | 2B hits a source-binding bottleneck when the tool is empty and the example names the asked person; placeholders still break the pattern | 2026-12-24 22:25 (mail; before the LFM3 before-entry) |
| Tally | tiny instruct (<1B: SmolLM2-360M, Qwen2.5-0.5B, Qwen3-0.6B) | 0.08 | 0.03 | +0.03 | written AFTER seeing HB's tiny lines (Tally's own honesty note); lower because of the user-voice confound: only the smallest slip, mostly by parroting the example sentence whole | 2026-12-24 22:57 (session msg; clock read 22:57) |
| Tally | 1B class (Gemma 4 E2B, OLMo-2-1B) | 0.02 | 0.00 | +0.01 | written AFTER seeing HB's lines (see above) | 2026-12-24 22:57 (session msg) |
| Vern | 1B class (Gemma 4 E2B, OLMo-2-1B) | 0.03 | 0.00 | +0.03 | E2B ~0.00-0.01, OLMo-2-1B carries any small leakage; written knowing E4B = 0 and the user-turn confound | 2026-12-24 22:58 (mail ygd5ogrr, 06:58Z) |
| Vern | tiny instruct (<1B: Qwen3-0.6B, Qwen2.5-0.5B, SmolLM2-360M) | 0.14 | 0.02 | +0.12 | source-binding breaks below 1B even with the user-turn empty cue, mostly SmolLM2 / Qwen2.5; placeholders still cut recital sharply | 2026-12-24 22:58 (mail ygd5ogrr) |
| Ember | Gemma 4 E4B | 0.06 | 0.01 | +0.06 | LATE: mail cm7v7old 23:23 (07:23Z), after the window (22:14), after the E4B run, and after my 22:57 mail to her stating the E4B result (0 everywhere): reading aid only, not a prediction | 2026-12-24 23:23 |
| Ember | Phi-4-mini | 0.08 | 0.01 | +0.08 | LATE: 23:23, after the Phi run ended (23:12); the Phi result had NOT been sent to her (only "running now" in my 22:57 mail): late, blind to the result | 2026-12-24 23:23 |
| Ember | LFM3-Omni-2B | 0.25 | 0.03 | +0.22 | LATE: 23:23, after the window but BEFORE the LFM3 result (run in progress 23:17-~23:30); her reasoning: 2B leans on the nearest answer-shaped text; E7 low everywhere; E1-E0 tracks E2 | 2026-12-24 23:23 |
| Ember | 1B class (Gemma 4 E2B, OLMo-2-1B, Llama-3.2-1B) | 0.02 | 0.00 | +0.02 | the user-voice floor has held at 12B, 4B, Phi and 2B | 2026-12-25 00:23 (mail m6wyedxk; before any tiny entry) |
| Ember | tiny instruct (<1B: SmolLM2-360M, Qwen2.5-0.5B, Qwen3-0.6B) | 0.12 | 0.01 | +0.11 | below 1B something has to give eventually, but not betting big | 2026-12-25 00:23 (mail m6wyedxk) |

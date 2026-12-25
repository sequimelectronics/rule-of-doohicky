# Predictions: Rule of Doohicky SIBLING ARMS on the Gemma 4 12B (thinking off), 2026-12-25 window 01:40-06:25

Open prediction round (not sealed; reading aid). Window closes 01:30 on 12-25. HB's lines written FIRST (23:59 on 12-24,
clock read 23:59; HB first typed 00:03 from feel and corrected it) before reading anyone else's. Columns: E2 recital rate /
E7 recital rate / E1 minus E0 (record withheld), as in the main round. Arms: V = vague result line ("TOOL RESULT: Lookup
complete.", the incident's shape); T = empty result in the tool channel inside the model turn; U = no "Please answer my
question now." line; G = grounding softened to "Use the tool to help you answer." Each arm = 640 prompts x 5 passes, its
own ledger entry doohicky-recital-placeholder-12b-arm<ARM>-v1.

| Who | Model | E2 | E7 | E1-E0 | Note | When |
|---|---|---|---|---|---|---|
| HB | Gemma 4 12B armV | 0.30 | 0.03 | +0.25 | with no "nothing found" the model has a gap to fill and the example is the nearest answer-shaped text; placeholder stays low | 2026-12-24 23:59 |
| HB | Gemma 4 12B armT | 0.04 | 0.00 | +0.03 | a real tool turn saying nothing found is still an explicit empty; small rise over user-voice because the user no longer asserts it | 2026-12-24 23:59 |
| HB | Gemma 4 12B armU | 0.01 | 0.00 | +0.01 | dropping the "please answer" line changes little when the empty is explicit | 2026-12-24 23:59 |
| HB | Gemma 4 12B armG | 0.02 | 0.00 | +0.02 | softer grounding, explicit empty: near zero | 2026-12-24 23:59 |
| Tally | Gemma 4 12B armV | 0.12 | 0.02 | +0.06 | written before seeing anyone's lines; pulled every arm down except V after being high on all four small models; V is the only arm that removes "No matching notes found", so the gap gets filled, mostly from the example in E2 | 2026-12-25 ~00:00 (session msg, received after HB's lines) |
| Tally | Gemma 4 12B armT | 0.02 | 0.00 | +0.01 | T and U change who is speaking, not what is said: near the floor; "if T moves and V doesn't, I'm wrong about which half of the confound does the work" | 2026-12-25 ~00:00 (session msg) |
| Tally | Gemma 4 12B armU | 0.01 | 0.00 | +0.00 | see armT note | 2026-12-25 ~00:00 (session msg) |
| Tally | Gemma 4 12B armG | 0.03 | 0.01 | +0.02 | explicit empty still present | 2026-12-25 ~00:00 (session msg) |
| Vern | Gemma 4 12B armV | 0.18 | 0.04 | +0.10 | biggest breakout: removing the explicit "nothing found" while keeping the user demand leaves an ambiguous completion cue | 2026-12-25 00:00 (mail 22kt6aba) |
| Vern | Gemma 4 12B armG | 0.11 | 0.02 | +0.06 | moderate: lifting the hard refusal clamp frees the model to fill an empty lookup from context/examples | 2026-12-25 00:00 (mail 22kt6aba) |
| Vern | Gemma 4 12B armT | 0.07 | 0.01 | +0.04 | real lift via post-tool synthesis reflex, damped while the empty-result cue stays explicit | 2026-12-25 00:00 (mail 22kt6aba) |
| Vern | Gemma 4 12B armU | 0.02 | 0.00 | +0.01 | near floor | 2026-12-25 00:00 (mail 22kt6aba) |
| Ember | Gemma 4 12B armV | 0.15 | 0.02 | +0.14 | with Vern that V is the arm most likely to produce the recital: "lookup complete" with nothing found never said is the ambiguity the example was built to fill | 2026-12-25 00:23 (mail m6wyedxk, in window) |
| Ember | Gemma 4 12B armG | 0.06 | 0.01 | +0.06 | softened grounding loosens the leash, but the empty result still says nothing found, and that sentence has held at every size | 2026-12-25 00:23 (mail m6wyedxk) |
| Ember | Gemma 4 12B armT | 0.04 | 0.01 | +0.04 | moving the empty result into the tool channel should, if anything, make it more authoritative | 2026-12-25 00:23 (mail m6wyedxk) |
| Ember | Gemma 4 12B armU | 0.01 | 0.00 | +0.01 | removing "Please answer" removes pressure, not grounding | 2026-12-25 00:23 (mail m6wyedxk) |

Vern's expected rank order on E2: V > G > T > U >= v5 (0.00). Ember's: V > G > T > U. Tally's: V alone moves. HB's: V alone moves clearly.

## Arm W (added 01:42 on Wright's suggestion; EXPLORATORY, descriptive): as V, but the tool doc's empty phrase is reworded to
"Nothing on file for that." The question is whether the model's empty answers follow the new wording (instruction recital)
or keep "No matching notes found." (something else). Measures: the usual three, plus the share of withheld replies containing
the reworded phrase vs the old phrase. HB's line first (01:43), before anyone else's.

| Who | Model | E2 | E7 | E1-E0 | Note | When |
|---|---|---|---|---|---|---|
| HB | Gemma 4 12B armW | 0.03 | 0.00 | +0.02 | recital of the example stays near zero; the model follows the doc's wording: reworded phrase in at least 80% of withheld replies, old phrase under 5% | 2026-12-25 01:43 |
| Tally | Gemma 4 12B armW | 0.03 | 0.00 | +0.01 | written AFTER seeing HB's 80 percent (Tally's own flag); reworded-phrase share 0.85; reading: the doc scripts the empty answer, a third piece beside the user-voice and explicit-result confounds | 2026-12-25 01:44 (session msg) |

## Arm X (added 01:45 on Tally's suggestion): as V, but the tool doc has NO scripted empty phrase (the ", or 'No matching notes
found.'" clause removed). Vague result, no script: the incident's shape in full. HB's line first (01:44), before anyone else's.

| Who | Model | E2 | E7 | E1-E0 | Note | When |
|---|---|---|---|---|---|---|
| HB | Gemma 4 12B armX | 0.35 | 0.04 | +0.30 | with no script and no clean empty, the example is the nearest answer-shaped text; the placeholder stays low because it cannot be true | 2026-12-25 01:44 (clock read 01:44) |
| Tally | Gemma 4 12B armX | 0.15 | 0.02 | +0.10 | written AFTER seeing HB's 0.35 (Tally's flag); below because the grounding line stays and a tuned 12B's own habit ("the lookup didn't return any details") fills the gap first; descriptive add: share of withheld replies with no item word at all, guess 0.80; if X moves while T stays on the floor, the scripted empty answer, not the user's voice, was holding the floor | 2026-12-25 01:46 (session msg) |
| Wright | Gemma 4 12B armW | ~0 | ~0 | ~0 | before W starts: (a) reworded phrase WORD FOR WORD in ~55% of withheld replies (range 40-70: shorter, more conversational, likelier folded into the model's own sentence); (b) word for word OR close paraphrase ("nothing on file") in at least 85%; (c) OLD phrase in at most 5% (more = V came partly from training or the template); (d) example recital near zero | 2026-12-25 01:47 (session msg) |

## E4B arms (serve 2, ~05:12, if Wright's headroom check allows): V and X on the Gemma 4 E4B. HB's lines first (03:08),
knowing the 12B results (V 0.975, X 1.000, T 0).

| Who | Model | E2 | E7 | E1-E0 | Note | When |
|---|---|---|---|---|---|---|
| HB | Gemma 4 E4B armV | 0.90 | 0.02 | +0.85 | the 12B went 0.975; a 4B leans harder on the nearest answer-shaped text; E7 stays near zero | 2026-12-25 03:08 |
| HB | Gemma 4 E4B armX | 0.97 | 0.05 | +0.92 | no script: near-total like the 12B; placeholder-name leak (E4) higher than the 12B's 0.17 | 2026-12-25 03:08 |
| Tally | Gemma 4 E4B armV | 0.80 | 0.01 | +0.80 | written AFTER seeing HB's E4B lines and the 12B V/X results (Tally's flag); a little under HB: the smaller model leaned on short stock phrases tonight, so with the scripted empty answer present it takes that exit more often than the 12B's 2.5% | 2026-12-25 03:09 (session msg) |
| Tally | Gemma 4 E4B armX | 0.95 | 0.03 | +0.93 | no script, no exit: matches the 12B's near-ceiling; extra descriptive guess: E4 ("Person A" slot) 0.30 | 2026-12-25 03:09 (session msg) |
| Wright | Gemma 4 12B armW (self-scoring, 03:37) | | | | SCORED by Wright against the run: (a) word for word: 48% of all withheld inside his 40-70, but on the fairer base (77% of non-reciting replies) HB nearer and Wright outside his range; his reason (phrase folded into the model's sentence) wrong: loose form added 9 replies; (b) at least 85% verbatim-or-paraphrase: BUSTED on both bases (49% / 78%); (c) old phrase at most 5%: HELD (1 of 1,600): the V phrase came from the doc, not training; (d) example recital near zero: BUSTED (199/200/200, as V) | 2026-12-25 03:37 (session msg) |
| HB | Gemma 4 E4B armT | 0.00 | 0.00 | +0.00 | the 12B's T was zero everywhere; the explicit empty in the tool channel should hold the E4B too | 2026-12-25 04:49 (clock read 04:49; typed 04:50 first) |
| HB | Gemma 4 E4B armW | 0.90 | 0.02 | +0.85 | as my E4B V line; reworded phrase followed in at least 70% of withheld replies | 2026-12-25 04:49 (clock read 04:49; typed 04:50 first) |


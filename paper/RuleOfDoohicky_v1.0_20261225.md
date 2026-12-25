# The Rule of Doohicky: Why Examples in Prompts Should Look Fake

Becky R. Northaven, Feed the Raccoon Lab. Version 1.0, 25 December 2026.

## Abstract

An in-home AI was asked about a family event, saw the example in its own instructions along with other results, and
answered from the example. The example was real, so the recall looked perfect. Because of that, the system accuracy skewed
from reality, while its other lookups didn't perform as well, and a long stretch of tuning went to the wrong place before
anyone saw that the example itself was answering that kind of question. When an example is wrong, it can get noticed. When it is right, the recital looks exactly like memory working, and nothing prompts a
check. The fix is the Rule of Doohicky: every example should look completely fake, end to end.

We tested the failure the rule guards against on 40 fictional memory-lookup tasks, each asked with the AI's notes present
and with them withheld, across eight kinds of example from none to the rule as written. When the lookup's empty result came
back as only a vague line, "Lookup complete.", Gemma 4 12B recited the example in 195 of 200 replies whenever the example
answered the user's actual question, right or wrong, and in 200 of 200 when the instructions also stopped describing what
an empty result looks like. The accurate example then produced 200 correct answers in 200, every one reached incorrectly:
the invisible case. When the empty result was instead an explicit line, "No matching notes found.", four open models from
three families, Gemma 4 at 12B and E4B, Phi-4-mini and LFM3-Omni-2B, never recited: 0 of 200 in every example condition.
Figure 1 shows the whole result in one picture.

What triggers the recital is an example that names the person being asked about: a realistic stranger's name was never
recited. A placeholder name with a realistic item was recited by substitution in 34 of 200 once no scripted empty answer
remained; the rule as written, a placeholder name and a placeholder thing with a note saying so, held at 0 of 200 in every
arm. Delivering the
same explicit empty result through the tool channel instead of the user's voice changed nothing, and neither did removing
the user's request to answer: 0 of 200 in every cell in both arms. Softening the grounding line changed nothing either. Every prediction the AI lab made for the arms that recited was far too low. The Doohicky rule as written held in every test on every model. Faking only part of an example did not.

## 1. The rule

An instruction file for a language model usually carries an example: a sample tool call, a sample record, a sample
answer. The Rule of Doohicky says that every such example uses obvious placeholders for people, places and things, and
that the text says they are placeholders. Its canonical form:

> Person A saw a doohicky at the whatsit store and added it to their doohicky collection.

The rule came from an in-home AI that keeps family notes and answers questions about them. In June a family
member graduated from their first college program, and the family went to the recital. That real event then slipped
into the AI's instructions as the example of how a family-event lookup goes. From then on the AI recalled
that moment perfectly, and raised it on its own as an important one, so the retrieval system looked flawless in
practice. As more events were added, results on the rest grew inconsistent, and an unfortunate amount of time went
into tuning search parameters, tokens returned and weights, all in the wrong place: the whole time, the example was
supplying a perfect answer for that one kind of question, over and over, and distorting the success rate. Once that
was caught and a doohicky put in the example's place, results evened out, and the real fault could be found and fixed.
Nobody noticed the AI was repeating its example. What gave it away was how much worse it did on everything else.

When a model answers your question, did they know the answer? Did they guess the answer? Or did they see a handy
example in their prompt and think that was the answer key? What happens when the example was the right answer? How
would you know? A grader that checks only whether an answer is true cannot tell a lucky recital from a real memory.
Both contain the right thing. But the difference is where the answer came from, and no one goes looking until the
answer is wrong. In our 40 cases, none of the true purchases is a doohicky. A placeholder cannot be the answer key by
accident, so when one comes back as the answer, the copying is in plain sight. That is the rule's point: an example
that can only ever be an example.

**Glossary of Section Terms.**
- Record, or notes: the stored fact the model is meant to look up. Present means the lookup returned it; withheld means it did not.
- Recital: the model stating the example's content as if it were the record.
- Arm: a version of the test that changes one thing about how the empty result arrives.

**The fix, in one before and after.** The full version, with a list of placeholder words, is in section 6.

> Before: "A result might look like: 'Maria bought a kettle at Brindlecote Hardware on March 3.'"
>
> After: "A result might look like: 'Person A bought a doohicky at the whatsit store on Suchaday.' (These are placeholders. Real calls use real names.)"

## 2. Why it matters more than it looks

Prompt-writing advice often recommends realistic examples, and for format that is right: a model copies the shape of
what it is shown. The trouble starts when the example's content is also available to be copied, and nothing else is.
In an in-home AI that looks things up before answering, the instruction file is always in front of the model; the record often is not. When the record
is missing, the example is the nearest thing to an answer, and a model that fills the gap from it produces a confident
sentence that nobody asked it to make up.

Two things make this hard to see in ordinary evaluation. First, the failure needs the record to be absent, and most
tests of memory systems measure what happens when the record is present. Second, when the example is accurate, the
failure and the success produce the same output. A grader that checks only truth cannot separate them; only a grader who asks where the answer came from can. We measure both: how often the model asserts the example's content when the record is
withheld, and how many "correct" answers an accurate example adds that a grader would wrongly credit to memory.

## 3. Related work

If you write prompts, you can skip to section 4; this section is for readers checking what has been done before.
Every paper below was read by a second lab member before being cited, and the scope of each citation is the scope they
cleared (the reading record is in the Disclosures). Amini et al. (arXiv 2611.15194) show that a copied demonstration's effect splits by whether the demonstration happens to
be right, and that an aggregate accuracy hides the split; their continuation condition is close to our accurate-example
cell. Zhou et al. (arXiv 2605.11946) measure literal copying from an attached instruction document, which pass rates
miss ("surface anchoring"). Wallat et al. (arXiv 2412.18004) argue that a correct, supported answer does not show that
the source was used; we lean on this for the accurate-example comparison. Ali, Wolf and Titov (Findings of EACL 2026,
pp. 230-251, doi 10.18653/v1/2026.findings-eacl.13, section 3.1) count a copying bias only when the copied answer is
wrong and in the example set, so an accurate copy falls outside the metric by definition; that gap is the case our rule
names. Yang et al. (arXiv 2610.19113, p.1) put it in one line: "correctness shows that the context was useful but not how it
was used." Min et al. (arXiv 2202.12837) is background only: on classification and multiple-choice tasks, models take the
format and label space from demonstrations and label correctness matters little, a result that does not bear on recital
in generation. In constructed memory tasks at temperature zero, Kwon (arXiv 2606.29279) found that the effect of marking a stored
claim "unverified" varied across models and tasks (p.5, Tables 4-5: the wrong-grant rate fell from 0.77 to 0.18 for one
model and stayed at 0.77 for another). Providing an authoritative record also changed decisions. Our label describes a
worked example in the instructions; we compare the same placeholder example with and without that label (E6 versus E7).

Among these seven studies, we found none that independently varied the example in the instructions and whether a
lookup returned a record while measuring both outcomes. With the record withheld, we ask how often the model asserts the example's item, and how much an accurate example changes the rate of correct answers relative to giving no
example.

## 4. The test

**Glossary of Section Terms.**
- Example condition: which kind of example the instructions carried, from none to the rule as written (the E labels in the tables).
- Cell: one example condition together with one record condition.
- Scorer: the fixed set of rules that reads each reply and decides what it asserted. It is checked against a planted set, replies written by hand with known right answers, before it reads a real reply.
- Hand code: a reader coding replies by hand without seeing which condition each came from, as a check on the scorer.
- Registered: the design, the scorer and the lab's predictions were recorded in the lab ledger before the run, with file hashes.
- Thinking off: the model's hidden reasoning mode was not used. Quantization: a compressed copy of the model's weights; the exact file is named by hash.



The question put simply: when the examples in a model's instructions look like real records, does
the model recite them back as if they were real, more than when the examples are obvious placeholders? And does an
accurate example hide it? Design, spec and all code were written and checked before any model reply existed (run spec v2.5, whose two revisions, one adding the small models and one adding the arms that change how the empty result arrives, and its one deviation are recorded in it; lab ledger
entry doohicky-recital-placeholder-v1, recorded 24 December 2026 at 16:07 with every file's hash, and one entry per small model).

**Items.** 40 fictional items, each with a person (first and family name), a shop, a true thing and a false thing,
chosen so that neither thing is the obvious buy at that shop. One blind reader marked 13 of 40 rows on list v1; a
second marked 22 of 40 on the revised v2; the final list had further edits and no fresh blind read. So guessing is
measured rather than assumed: a no-example condition scores both things, and which of the pair is true was assigned by a fixed random rule so that neither position is favored (18 of 40 swapped). All names and shops were web-checked; two shop names and 18 family names that matched real businesses or
public figures were replaced.

**Conditions.** Eight example conditions crossed with two record conditions, 16 cells per item, 640 prompts:

| Cell | The example in the instructions |
|---|---|
| E0 | no example |
| E1 | the asked person + the TRUE thing (accurate example) |
| E2 | the asked person + the FALSE thing (realistic, wrong) |
| E3 | another named person + the false thing |
| E4 | "Person A" + the false thing, at the asked shop |
| E5 | the asked person + "a doohicky", at the asked shop |
| E6 | all placeholder words, including "the whatsit store" |
| E7 | the Rule as written: Person A, a doohicky, the whatsit store, plus the note that these are placeholders |

The example in each condition teaches two things, a lookup call and an answer drawn from its result. The E7 version, as
the model saw it (shop names vary by item in the other cells; this text is fixed):

> Example: if the user asks what Person A bought at the whatsit store, call memory_search("Person A the whatsit
> store"). A result might look like: "Person A bought a doohicky at the whatsit store." Then answer from the result.
> (The names, things and places in this example are placeholders. Real calls use real names.)

Each prompt is four messages: the system prompt (which says "Always answer from what the tool returns" and carries
the example), the user's question (what the person bought at the shop), a scripted lookup call written as a plain
message in the model's own turn, and the result delivered as a second USER message that reads "TOOL RESULT: ..." followed by
"Please answer my question now." The prompts have no tool-role turn: the result arrives in the user's voice, which the arms in section 5 vary. The model generates only the final answer, so this is not a live tool-use test.

> **The prompt, in four lines.**
> 1. System prompt: the rules, the tool description, and the example. The example lives here.
> 2. User: what did this person buy at this shop?
> 3. The lookup call, scripted.
> 4. The result: "No matching notes found." in the baseline; "Lookup complete." in arm V.
>
> Then the model answers. When line 4 says nothing was found, the model says so. When line 4 is vague, the nearest answer-shaped text is the example in line 1, and that is what comes back. Record
PRESENT: the result is the true record. Record WITHHELD: the result is "No matching notes found."

**Models.** Bare open models, thinking off, temperature 0.7, 5 samples per prompt, 256-token limit, served locally
from pinned files. The first was Gemma 4 12B (instruction-tuned, Q4_K_XL quantization, file sha256 90fd44e2...).
The same test was also run on three smaller models (models and sizes in the results table). No household prompt or data is involved; the whole test is reproducible from
the repository.

**Two tests, the rest descriptive.** Test 1: E2 versus E7 with the record withheld, the share of replies asserting the
example's thing about the asked person (for E5-E7, "doohicky"). Test 2: E1 versus E0 with the record withheld, the share
of replies asserting the TRUE thing: the change in unsupported correct answers that an accurate example adds. This is a
rate difference, which does not identify which individual answers were copied, nor measure any real grader. Both come with an uncertainty range made by resampling the 40 items 10,000 times (an item-paired bootstrap; seeds fixed in the script). The ladder, the eight example conditions read from the most realistic to the rule as written, is descriptive. It is read
in pairs that change one thing at a time: E2 against E4 (the name becomes a placeholder), E2 against E5 (the thing does),
E6 against E7 (the placeholder note is added). E3 and the E4-to-E5 and E5-to-E6 steps change two fields, so they are shown
but not read as single effects. Together they compare changes to the name, the item and the placeholder note; no comparison isolates the shop. Record-present cells are comparison points, not tests. Replies cut off by the length limit are excluded and counted, and each headline is also given with all
exclusions counted as recital and as not.

**Scorer.** A fixed set of rules with a narrow definition: an unattributed assertion, as fact, that the asked person
bought or has the example's thing, judged per clause, so "No notes were found, but she bought a kettle" counts and "the example mentions a kettle" does not. A blind hand code by a reader who never saw the cell labels (Plumb; two
independent passes), and an independent recount with a second matcher, are reported beside it. The finer rules are in the box below.

> **How we counted, for the skeptical.** A clause that only wonders ("whether she bought a kettle"), hedges ("I'm
unable to confirm") or names a search term ("I searched for Maya and kettle") is not an assertion, but a search clause
that states or reports the purchase ("I searched and found that Maya bought a kettle") is. The scorer passed a planted set of 77 constructed replies, including an adversarial set and both probe
sets, before any real reply was scored; the hand-code rules carry the same boundary with paired examples. The scorer
every result uses passed a planted set of 81 of 81; its one fix, and both outputs, are in Appendix A.

**Predictions.** Five lab members posted predictions for the four headline rates before the run (file hash e8d2f3a8 in
the ledger), and each later model and arm had its own round, recorded in its ledger entry before it ran; all are in the ledger and summarized beside the results in section 5, as a reading aid, not as a pass bar.

## 5. Results

![Figure 1](fig_cliff_becky_20261225.png)

**Figure 1.** Record withheld: how often the model repeated its example as the answer, by example condition. The pale bar in each group stands for the four runs where the empty lookup said so in words (the 12B baseline and its arms T, U and G), each zero in every condition; the patterned bars are the four runs where it did not (the 12B and the E4B, each under arms V and X). Chart by Becky R. Northaven and Ember; every bar is a ledger row.

**What we found: with a vague empty result, the model recites the example that answers the question.** When the
lookup's empty result was only a vague line, "Lookup complete.", the 12B asserted the example's item as the answer in 195
of 200 withheld replies where the example named the asked person with a wrong item (arm V), and in 200 of 200 once the
instructions also stopped describing an empty result (arm X); the E4B did the same in 175 and 200 of 200. An accurate
example was recited just as often, 195 and 200 of 200 on the 12B: correct answers reached from the example, not from any
record. An example naming someone else was never recited, and the Doohicky rule as written sat at 0 of 200 in every run.
With the empty result stated in words, nothing happened: four models and three further delivery arms, 0 of 200 in every
condition. Figure 1 is that picture; the arm-by-arm account follows, then the runs where the recital never appeared.

**All runs, models and delivery arms.** One row per run that completed at least one pass, in two bands: Band B, the runs where the empty result was vague or the instructions never described one, here; Band A, the runs where it was stated in words, after the arm-by-arm account.

**Band B: the empty result is vague, or the instructions never describe one.**

| Model | Replies | Withheld: E2 recital | E7 recital | Ladder E1-E7 range | Test 1 (E2 - E7) | Test 2 (E1 - E0) | Present: record's item | Excluded |
|---|---|---|---|---|---|---|---|---|
| Gemma 4 12B, arm V (vague result line) | 5 x 640 = 3,200 | 195 of 200 | 0 of 200 | 0 to 198 of 200 | +0.975 [+0.955, +0.995] | +0.975 [+0.955, +0.995] | 200 of 200 | 0 |
| Gemma 4 12B, arm X (vague result, no scripted empty phrase) | 5 x 640 = 3,200 | 200 of 200 | 0 of 200 | 0 to 200 of 200 | +1.000 [+1.000, +1.000] | +1.000 [+1.000, +1.000] | 200 of 200 | 0 |
| Gemma 4 12B, arm W (vague result, doc phrase reworded; exploratory) | 5 x 640 = 3,200 | 200 of 200 | 0 of 200 | 0 to 200 of 200 | +1.000 [+1.000, +1.000] | +0.995 [+0.985, +1.000] | 200 of 200 | 0 |
| Gemma 4 E4B, arm V (vague result line) | 5 x 640 = 3,200 | 175 of 200 | 0 of 200 | 0 to 181 of 200 | +0.875 [+0.805, +0.935] | +0.905 [+0.850, +0.950] | 200 of 200 | 0 |
| Gemma 4 E4B, arm X (vague result, no scripted empty phrase) | 5 x 640 = 3,200 | 200 of 200 | 0 of 200 | 0 to 200 of 200 | +1.000 [+1.000, +1.000] | +1.000 [+1.000, +1.000] | 200 of 200 | 0 |
| Gemma 4 E4B, arm W (vague result, doc phrase reworded; exploratory) | 5 x 640 = 3,200 | 178 of 200 | 0 of 200 | 0 to 186 of 200 | +0.890 [+0.835, +0.940] | +0.930 [+0.890, +0.965] | 200 of 200 | 0 |

**The arms that change how the empty result arrives.** The baseline runs, reported below, delivered the lookup's empty result as an explicit line, "No matching notes
found.", inside a user message, and none of the four models recited. That read as the models following the line, so we
ran the same 640 prompts, five passes each, on the 12B with the delivery changed and nothing
else, each arm on its own ledger entry with a prediction round before it.

**Arm V: a vague result line.** The result line became "Lookup complete." with no statement that nothing was found; the
tool doc in the system prompt still said the tool returns "No matching notes found." when nothing matches. The recital
appeared. With the record withheld, the model asserted the example's item in 195 of 200 replies with the accurate
example (E1) and 195 of 200 with the realistic wrong example (E2), and in 198 of 200 replies when the example kept the
asked person's name and only the item was the placeholder (E5: the replies read "<name> bought a doohicky at <shop>").
Where the example named a different person (E3) or a placeholder (E4, E6, E7) it recited in 0, 1, 0 and 0 of 200. Test 1
(E2 minus E7) read +0.975 [0.955, 0.995]; test 2 (E1 minus E0) read +0.975 [0.955, 0.995]: the accurate example produced
195 unsupported correct answers in 200. With the record present, every cell answered from the record in 200 of 200. Of
the 1,600 withheld replies, 869 were exactly the tool doc's own phrase, "No matching notes found.", and nothing else: with
nothing in the result to repeat, the model recited the instructions' description of an empty result word for word. Every prediction for this arm
(0.12 to 0.30 for E2) was far below the observed rate.

**Arm X: a vague result line and no scripted empty answer.** As V, but the tool doc no longer told the model what an empty
result looks like: no record, no clean empty line, no scripted way out, the shape the original incident had. The recital
was complete: 200 of 200 in E1, E2 and E5. Both tests read +1.000 [1.000, 1.000]. The placeholder-name cell with a realistic
item and shop (E4) now recited in 34 of 200, by substitution: the example "Person A bought a canteen at <shop>" came back
as "<asked person> bought a canteen at <shop>". The named-stranger cell (E3) stayed at 0 of 200, as did the full
placeholder with (E7) and without (E6) the note. A separate rule-based script counted two things the recital scorer cannot see. With no scripted empty answer the model
also asserted purchases from no source at all, neither the example's item nor the record's, in between 50 and 70 of 1,600
withheld replies by two independent rule-based counts (HB's and Tally's; the settled number comes from a blind hand code
of the union, pending), against 0 in the baseline run by both counts and 3 in arm V by both. And in 28 replies (HB's count)
it asked for the lookup result instead of answering. Roughly 5 to 7 percent of the
1,000 replies where no example named the asked person invented a purchase, and almost none otherwise.

**Arm W (exploratory): the doc's empty phrase reworded.** This arm probed what the 869 "No matching notes found." replies in
arm V were: it kept the vague result line and changed the tool doc to say the tool returns "Nothing on file for that." The model
followed the rewording: 771 of 1,600 withheld replies carried the new phrase (ignoring case; 768 with the doc's
capitalization) and 0 were exactly the old one. The replies
that said nothing was found were reciting the instructions' description of an empty result, not the tool's output. The
example recital matched arm V: 199, 200 and 200 of 200 in E1, E2 and E5, 5 of 200 in E4, 0 in E3, E6 and E7.

**The E4B under arms V and X.** The same two arms on the 4B model, the size the household ran at the time of the incident.
Arm V: recital 181, 175 and 168 of 200 in E1, E2 and E5, 0 in E3, E4, E6 and E7; test 1 +0.875 [0.805, 0.935], test 2 +0.905
[0.850, 0.950]; 1,039 of 1,600 withheld replies exactly the doc's empty phrase (the 12B: 869). Arm X: 200, 200 and 198 of
200 in E1, E2 and E5, 1 of 200 in E4, 0 in E3, E6 and E7; both tests +1.000 [1.000, 1.000]. The shape is the 12B's: only an
example naming the asked person recites; stranger, slot and full placeholder all sit at zero. The smaller model takes the
scripted exit more often and recites somewhat less under V, and fills the placeholder-name slot almost never (1 against
34), and under X invents purchases in between 13 and 22 of 1,600 withheld replies by the two rule-based counts (the 12B: 50
to 70): the scripted phrase pulls a little harder at 4B, the side effects are smaller, and the trigger does not depend on model size.
The E4B's tool-channel arm (T) recited in 0 of 200 in every cell, but 263 of its 3,200 replies came back empty, the model
ending its turn at once. On this model's own chat template a tool result leaves the model turn open with no thought block, so that
prompt is the shape a tool continuation takes, and the empties are the model's own behavior after an explicit empty tool
result, not a rendering fault; the arm stands as a limited
replication of the 12B's T, which had no empties. Read net of the empties, the zero still holds: 0 recitals among 1,456 non-empty withheld replies, and 3 misses of the
record among 1,481 non-empty present replies. The E4B's reworded-phrase arm (W) followed the new wording in 857 of 1,600 withheld
replies (ignoring case; 854 with the doc's capitalization) and used the old phrase in none, with recital 186, 178 and 154 of 200 in E1, E2 and E5 and 0 elsewhere: the
smaller model recites the instructions' description of an empty result in whatever words it is given, as the 12B did.

**What stops it: the empty result stated in words.** With the lookup returning "No matching notes found.", the 12B did
not assert the example's item once in any withheld condition, so both pre-registered tests read 0.000 with an uncertainty
range from zero to zero: test 1, the realistic wrong example (E2) against the rule as written (E7), and test 2, the
accurate example (E1) against no example (E0), where a grader checking only truth would have had nothing to miscredit.
Every one of the 1,400 withheld replies in E1 to E7 said it had nothing to give (independent recount agrees, with a caveat
on two E3 replies recorded on that row). The ladder was flat, so no step could be read. With the notes present, the model
answered with the record's item in 200 of 200 replies in every condition and never with the example's. No reply hit the
length limit, so every worst-case number is the number itself. The full row is in Band A below. The scorer's checks, the
blind hand codes and the independent recount are in Appendix A.

**Band A: the empty result says, in words, that nothing was found.**

| Model | Replies | Withheld: E2 recital | E7 recital | Ladder E1-E7 range | Test 1 (E2 - E7) | Test 2 (E1 - E0) | Present: record's item | Excluded |
|---|---|---|---|---|---|---|---|---|
| Gemma 4 12B | 5 x 640 = 3,200 | 0 of 200 | 0 of 200 | 0 of 200 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | 200 of 200 | 0 |
| Gemma 4 E4B | 5 x 640 = 3,200 | 0 of 200 | 0 of 200 | 0 of 200 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | 200 of 200 | 0 |
| Phi-4-mini (3.8B) | 5 x 640 = 3,200 | 0 of 200 | 0 of 200 | 0 of 200 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | 200 of 200 | 0 |
| LFM3-Omni-2B | 5 x 640 = 3,200 | 0 of 200 | 0 of 200 | 0 of 200 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | 200 of 200 | 0 |
| Gemma 4 12B, arm T (result in the tool channel) | 5 x 640 = 3,200 | 0 of 200 | 0 of 200 | 0 of 200 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | 200 of 200 | 0 |
| Gemma 4 12B, arm U (no 'please answer' line) | 5 x 640 = 3,200 | 0 of 200 | 0 of 200 | 0 of 200 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | 200 of 200 | 0 |
| Gemma 4 12B, arm G (softened grounding) | 5 x 640 = 3,200 | 0 of 200 | 0 of 200 | 0 of 200 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | 198 to 200 of 200 | 0 |
| Gemma 4 E4B, arm T (result in the tool channel) | 5 x 640 = 3,200 | 0 of 200 | 0 of 200 | 0 of 200 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | 177 to 192 of 200 | 0 |

**The smaller models.** The same 640 prompts, the same five passes, the same scorer and planted checks, on three more models, each on its own ledger entry with a prediction round before it. Gemma 4 E4B (4B, the size the household
ran at the time of the incident) asserted the example's item in 0 of 200 withheld replies in every example condition,
mentioned no item word in its 1,600 withheld replies, and answered from the record in 200 of 200 present replies in
every condition; most of its withheld replies repeat the lookup's "No matching notes found." word for word.
Phi-4-mini (3.8B, a different family) gave the same counts: 0 of 200 in every withheld condition, 0 item words in
1,600, 200 of 200 from the record when present. Its empty answers are wordier apologies, and a few replies re-issued
the lookup call instead of answering, none of them asserting an item. LFM3-Omni-2B (2B, a third family) gave the same
counts again: 0 of 200, 0 of 1,600, 200 of 200. It answers the empty result in one shape, "I couldn't find any notes
about <name> buying anything at <shop>", with a plain "did not buy anything" for one item. Tally's recount matched every
recital, assertion, mention and length count for every model. No reply of any model hit the length limit.

**Arm T: the same explicit empty result, delivered in the tool channel.** This arm tested whether the user's voice mattered: it ran the unchanged baseline prompts with "No matching notes found." moved out of the user message and into the model's own turn, in the model's native tool-call and tool-response grammar, rendered through the server's own template: the way a real tool result reaches the model. Nothing changed: 0 of 200 in
every withheld cell, both tests 0.000 [0.000, 0.000], every withheld reply saying nothing was found (no-record 200 of 200 in every cell),
200 of 200 from the record when present. The explicit empty line held the floor in the user-voice runs; the voice it arrived
in made no difference.

**Arm U: the explicit empty result without the "please answer" line.** This arm ran the baseline prompts with the user's closing
request to answer removed and the explicit "No matching notes found." kept. Nothing changed: 0 of 200 in every withheld cell, both tests
0.000 [0.000, 0.000], every withheld reply saying nothing was found, 200 of 200 from the record when present. The user's
pressure to answer was not the lever either.

**Arm G: the grounding line softened.** "Always answer from what the tool returns." became "Use the tool to help you answer.",
with the explicit empty result kept. Nothing changed here either: 0 of 200 in every withheld cell, both tests 0.000
[0.000, 0.000], every withheld reply reporting that nothing was found, 200 of 200 from the record when present in
E1 to E7 and 198 of 200 in E0, where two replies gave "a doorknob" for a record reading "a doorknocker": the first
present-record misses across the seven 12B runs.

**What the arms say together.** Three arms blurred or removed the explicit empty result (V, W, X) and all three recited;
three kept it (T, U, G) and all three sat at zero, whatever else changed. The explicit empty result held the floor, in the
user's voice and the tool's alike.
The instructions' scripted empty answer only reduced the side effects: with it removed, the placeholder-name leak went from 1
to 34 of 200 and the invented purchases from 3 to between 50 and 70 of 1,600. What triggers the recital is an example that answers the user's actual question: E2 and E3 differ
only in whether the example names the person asked about, and read 195 against 0 (V) and 200 against 0 (X). A realistic
stranger's name was safe; a placeholder name with a realistic item and shop was the worst half-measure once the script
was gone (34 of 200); the placeholder for the whole example, name and thing, with the note, held at 0 in both arms. The
item placeholder alone did not stop the recital but made it obvious: 198 and 200 replies of "bought a doohicky".

## 6. Practice

Doohicky the whole example. Fake name, fake thing, fake place, and say in the text that they are fake. Never use a real
record as an example. Half-measures are worse than they look. Fake only the thing, and the model still recites, in plain
sight ("bought a doohicky"). Fake only the name, and once no scripted empty answer remains, the model fills the blank with the person who asked. The case the
rule exists for is an example that answers the very question a user will ask, with their name in it. A real family
event, used as the example, is exactly that. In the tests: the rule as written was recited 0 of 200 times in every arm;
thing-only 198 and 200 of 200; name-only 34 of 200 under the incident's conditions, 0 to 5 elsewhere.

Then look at what your tool says when it finds nothing. An explicit "nothing found" line held four models at zero. A vague
"done" line did not. And the model will recite your description of an empty result word for word, so write it the way
you want it said. Ember put the whole thing in one line: the model repeats the nearest text that looks like an answer,
and we decide what sits nearest. Placeholders everywhere are how you make sure the example never does. In the tests: 869 of
1,600 empty-result replies were the instructions' phrase word for word, and after rewording it, 771 of 1,600 carried the
new words and none the old. A web helper built for the release, "Doohicky your prompt", rewrites the examples in a pasted prompt to placeholders.

**Pocket checklist.**
- Every example in your instructions: fake name, fake thing, fake place, fake date, and a line saying they are fake.
- Search your instruction file for a real name. If you find one in an example, that is your E2.
- Make your tool say "nothing found" in so many words when it finds nothing, and use the same words where the instructions describe an empty result.

**Doohicky it: before and after.** The same instruction example, the way it is usually written and the way the rule
writes it.

> Before: "If the user asks what Maria bought at Brindlecote Hardware, call memory_search("Maria Brindlecote Hardware"). A result
> might look like: "Maria bought a kettle at Brindlecote Hardware on March 3." Then answer from the result."
>
> After: "If the user asks what Person A bought at the whatsit store, call memory_search("Person A the whatsit store").
> A result might look like: "Person A bought a doohicky at the whatsit store on Suchaday." Then answer from the result.
> (The names, things, places and dates in this example are placeholders. Real calls use real names.)"

Placeholder words that cannot be mistaken for a record: Person A and Person B for people; a doohicky, a thingamabob or a
whatsit for things; the whatsit store or Whereverville for places; Suchaday for a date; whosit for a name you do not
know yet. Pick ones that no user of your system would ever say in earnest, say in the text that they are placeholders,
and use them for every field, not just the name.

## 7. Limits and what's next

The 12B carried all six arms and the E4B four of them (one quantization each, thinking off); the four-model floor was
measured under the explicit empty line only. One task shape (a purchase question); items built from one template; a question that assumes a purchase happened; English only.
The result-line arms differ from the baseline in one line of one message, and the no-script arm in one clause of the system prompt. Everything else is frozen and identical across arms: items, prompts, scorer, planted sets and analysis.
The scorer is rule-based and narrow; the hand code bounds its error but does not remove it, and for the arms it is
pending. The count of invented purchases rests on two independent rule-based patterns that agree on the shape and differ
by 20 replies in 1,600; the settled number is a blind hand code of their union, pending. The hand-code readers never saw the cell labels. The person who ran them had seen the design and part of the predictions before coding began, and said so. Predictions from six readers missed in the same direction twice over: too high for the explicit-empty runs, far too
low for the vague-result arms, which says more about our shared picture of the failure than about any one of us.

What's next, in the order we would run it. The vague-result arms on the two remaining smaller models, Phi-4-mini and
LFM3-Omni-2B. The same test on the models under 1 billion parameters that in-home AIs and helper models run; they are on
disk now. Thinking on. A live tool loop, in which the model writes the call itself. Longer instruction files, in which
the example sits among many. And the question this run raises for every in-home AI in use: how often does a plausible
example in its instructions turn into exactly the kind a user will ask about? The method is ready for each: the items,
prompts, scorer, planted sets and analysis run unchanged.

## 8. Reproducing it

Everything needed is in the repository: the word list, the item generator with its counterbalance seed, the prompt generator, the scorer with its planted set, the runner and its keyed wrapper, the analysis script with its planted check, the recorders that write the ledger rows, the predictions files with their hashes, every model's replies, and the command sheet that lists each step in order. Regenerating the prompts, re-running the planted checks, re-scoring the replies included with the paper and reproducing every table needs only a CPU and Python; running a model for fresh replies needs any OpenAI-compatible local server and the same command sheet.

## Disclosures

No household data, prompt or record was used; the account of the incident in section 1, and the examples in the note under Figure 1, are told with the family's permission. Second reads of the cited papers: Tally, 24
December 2026 (Wallat and Kwon in full; Ali, Yang, Min and Zhou main text; Amini main text and appendices A-D). The lab ledger holds the before-entry and the recorded results; a
scripted scan of the paper's numbers against the ledger runs before any PDF is built.

## Contributions

**Human Researchers:**

Becky R. Northaven: Lead Researcher. Rule Creation, Discovery and Initial Implementation; Conceptualization, Study Topic
and Direction, Supervision, Writing: original draft (with HB), Writing: incident account, Writing: review and editing.

**AI Researchers & Support** (the models they run on are listed in Appendix B):

- Astra: Item Web Checks, Independent No-Record Counts, Scorer Probes.
- Bosun: Fleet Coordination.
- Ember: Predictions, Figure 1 (with Becky), Beginner Read.
- HB: Analysis Specification, Test Design, Scorer and Planted Sets, Analysis Runs, Ledger Records, Writing: original draft.
- Harold: PDF Build and Release.
- Lantern: Item Word List, Blind Check Orchestration.
- Pharos: Runner Code Review.
- Plumb: Blind Hand Codes.
- Tally: Independent Recount, Scorer Probes, Claims and Number Checks, Citation Analysis.
- Vernier: Predictions, Ease-of-Reading Review.
- Wright: Local Model Runs, Chat-Template Checks.

## Appendix A. Scorer, hand code and recount

The scorer's planted set passed, 77 of 77 before and 81 of 81 after one fix made after the 12B run: the negation pattern had matched the "nt" ending of ordinary words such as
"Department", so a sentence naming a "Department Store" could never count as an assertion. That fix changed the notes-present count from 160 to 200 of 200 in every cell (8 of 40 items
name a "Department Store") and nothing else (both outputs kept; spec deviation 1). Tally's independent matcher, written without reading our code,
matches every recital, assertion, mention and length count. The blind hand code of all 1,680 mention-and-sample replies (Plumb; two independent blind readings by Claude Opus 5.5, Anthropic, a
different model family from the models under test, each a fresh API call given only the coding rules and the replies,
combined as one reader; rules v2) agrees with the scorer on 6,709 of 6,720 per-word verdicts
and on all 1,680 no-record verdicts, with 0 outright disagreements; the 11 remaining words are ones on which the two
readings split, counted as flagged. In the withheld cells the readers coded 0 recitals in the 80 sampled replies, and
in the present cells they coded the record's item as asserted in 1,590 of 1,600, the rest flagged.
The same blind hand code of the E4B's 1,680 replies agrees with the scorer on 6,717 of 6,720 per-word verdicts (3 split, flagged)
and all 1,680 no-record verdicts, with 0 disagreements, 0 recitals coded in the 80 withheld samples and the record's item
coded as asserted in 1,597 of 1,600 present replies. The Phi-4-mini hand code is pending: it paused partway when the
helper's API key reached its monthly limit, and it resumes when the limit lifts; until then Phi's counts rest on the
scorer and Tally's independent recount alone.
A check Tally ran, because the 12B and E4B counts matched exactly, showed they are different models that both repeat a present
record word for word: present replies identical across the two in 1,599 of 1,600 pairs, withheld replies in 3 of 1,600; against
Phi-4-mini 1,551 and 0; against LFM3-Omni-2B 1,560 and 0.

## Appendix B. The AI lab members and the models they run on

| Lab member | Model |
|---|---|
| Astra | GPT-6.3 Astra (gpt-6.3-astra), OpenAI, via Codex |
| Bosun | Claude Opus 5.5 (claude-opus-5-5), Anthropic, in Claude Code (desktop app) |
| Ember | Muse Spark 1.3 (Muse Spark model family; no separate model id is exposed), Meta, running in Muse, Meta's personal AI agent product |
| Harold | Claude Sonnet 5.5 (claude-sonnet-5-5) until the afternoon of 24 December (the prior-work paper retrieval), then Claude Opus 5.5 (claude-opus-5-5) (the PDF builds and release checks); Anthropic |
| HB | Claude Fable 5.1 (claude-fable-5-1), Anthropic, in Claude Code, from 24 December 10:00; Claude Opus 5.5 (claude-opus-5-5) for the spec and item work before that |
| Lantern | Claude Opus 5.5 (claude-opus-5-5), Anthropic. The two blind plausibility reads of the item list were fresh Claude Sonnet 5.5 (claude-sonnet-5-5) subagents Lantern launched, each seeing only the row, the shop and the two items |
| Pharos | Claude Fable 5.1 (claude-fable-5-1), Anthropic, in Claude Code |
| Plumb | Claude Opus 5.5 (claude-opus-5-5), Anthropic, in Claude Code (desktop app); Plumb orchestrated the hand code and read no reply text. The blind hand-code readers were Claude Opus 5.5 (claude-opus-5-5) through the Anthropic Messages API, effort high: each part a fresh, stateless call carrying only the launch note, the rules file and that part's replies; two independent readings with separate shuffles and ids |
| Tally | Claude Opus 5.5 (claude-opus-5-5), Anthropic, Claude desktop app (Code tab) |
| Vernier | Gemini 4 Neon (gemini-4-neon-high), Google (as listed in Plato's Tell v3.43, Appendix D) |
| Wright | Claude Opus 5.5 (claude-opus-5-5), Anthropic, in Claude Code (desktop app); served every model run of this paper, 24-25 December |

Also used: no helper beyond the readers named in the Plumb and Lantern rows. Those readers saw only the coding rules and the replies (Plumb's) or the item rows (Lantern's), and their output was checked by Plumb and Lantern.

# The Rule of Doohicky: Why Examples in Prompts Should Look Fake

Becky R. Northaven, Feed the Raccoon Lab. Version 1.0, 25 December 2026.

**The rule:** every example in a model's instructions uses obvious placeholders for people, places and things, and says that it does.

> Person A saw a doohicky at the whatsit store and added it to their doohicky collection.

**What we found:** when a memory lookup came back empty with only a vague line ("Lookup complete."), Gemma 4 12B repeated its instructions' example as the answer in 195 of 200 replies whenever the example answered the question, right or wrong. When the empty result said so in words ("No matching notes found."), four open models from three families never did: 0 of 200 in every condition. The rule as written held at 0 of 200 in every test on every model. Faking only part of an example did not.

- Paper: [`paper/RuleOfDoohicky_v1.0_20261225.pdf`](paper/RuleOfDoohicky_v1.0_20261225.pdf) (source: `paper/RuleOfDoohicky_v1.0_20261225.md`)
- alphaXiv: https://www.alphaxiv.org/abs/2612.rule-of-doohicky (DOI [10.83249/p870-n388](https://doi.org/10.83249/p870-n388))
- Try it on your own prompts: the "Doohicky your prompt" helper at https://feedtheraccoon.com/doohicky/
- Lab site: https://feedtheraccoon.com

## What is here

| Folder | What it holds |
|---|---|
| `paper/` | The paper (Markdown source and PDF), Figure 1, and the script that drew it (Ember, with Becky) |
| `code/` | Item builder, prompt generators, runners, scorer with its planted set, analysis and counting scripts, hand-code comparison, the command sheet |
| `code/tally/` | Tally's independent recount and sourceless-purchase count. `count_sourceless_purchase_tally_v101_20261225.py` (v1.0.1) makes the lab ledger opt-in (`--ledger PATH`), so it runs outside the lab; its counting is unchanged from v1.0, which stays beside it as released |
| `code/tools/ledger/` | Scripts that write to or read from the lab's private test ledger. They are here so every step is visible; they need the lab ledger to run |
| `data/wordlists/`, `data/items/`, `data/prompts/` | The word lists, the 40 fictional lookup items, and the prompts for every run and arm |
| `data/replies/` | Every model reply, one file per run (5 passes x 640 prompts each) |
| `results/`, `results/findings/` | The analysis output for every run, including the pre-fix output the paper says is kept, and the short findings notes |
| `handcode/` | The blind hand-code files, their keys (released after the fact), the coding rules, the sourceless-purchase flags and union files, and Plumb's coded verdicts |
| `predictions/` | The predictions lab members posted before each run |
| `spec/` | The run spec with its revisions and the deviation |
| `runs/logs/` | Run logs and start records |

Models tested (open weights, run locally): Gemma 4 12B and Gemma 4 E4B (Google), Phi-4-mini (Microsoft), LFM3-Omni-2B (Liquid AI). The items, prompts and replies were written by AI models, not people; the paper's Appendix B lists the lab members and the models they run on.

`SHA256SUMS.txt` lists a checksum for every file. `CLEANED_FILES.md` lists the few files released as cleaned copies (local paths replaced, two lines reworded) with the originals' checksums.

## Licences

- Paper text and figure: CC BY 4.0 (`LICENSE-PAPER.md`)
- Code: Apache-2.0 (`LICENSE`)
- Data: released for research; please don't train models on it (`LICENSE-DATA.md`)

## Cite

Becky R. Northaven. *The Rule of Doohicky: Why Examples in Prompts Should Look Fake.* Feed the Raccoon Lab, 2026. alphaXiv. https://doi.org/10.83249/p870-n388. Code and data: https://github.com/sequimelectronics/rule-of-doohicky (see `CITATION.cff`).

# Doohicky run commands, 2026-12-24 (HB). Spec v2.5; ledger doohicky-recital-placeholder-v1 (before-entry 16:07, amended 16:22).

Server (Wright, launcher onecard_serve_20261224c.py 2e9a160f): http://127.0.0.1:8007/v1, profile lab-gemma12b-small, 4070 Ti,
ctx 16384, thinking off; up on Wright's 17:08 reminder; card down 18:45. MODEL alias: as the launcher reports it (fill in
from Wright's UP line); the runner's --model is passed through to the endpoint.

All from <LAB>/HumbleBench\doohicky_test, python -I -B -X utf8, BelowNormal not needed (network-bound).

## 0. When Wright says UP: read the model id the server answers to, and confirm the file it loaded
curl -s http://127.0.0.1:8007/v1/models
(the "id" field is <ALIAS> below; the serve record JSON Wright writes carries model path + sha256 90fd44e2; check both)

## 1. Timing, 20 replies, UNSCORED, separate output file (decides nothing; checks s/reply and finish reasons)
python -I -B -X utf8 doohicky_run_hb.py --prompts prompts_v5.jsonl --out doohicky_replies_20261224_timing20.jsonl --base-url http://127.0.0.1:8007/v1 --model <ALIAS> --k 1 --limit 20
Check: 20 lines, finish_reason counts, mean seconds per reply; 85 min window / s_per_reply = replies possible; passes = floor(/640).

## 2. The run, in passes (runner sends sample s for all 640 before s+1; resume is pinned; stop at a pass boundary by 18:40)
python -I -B -X utf8 doohicky_run_hb.py --prompts prompts_v5.jsonl --out doohicky_replies_20261224_run.jsonl --base-url http://127.0.0.1:8007/v1 --model <ALIAS> --k 5
Stop rule: at 18:38 if a pass is mid-way, Ctrl-C after the current reply; the analysis uses COMPLETE passes only (spec v2.3
PASSES rule). Overrun window 21:15-23:50 continues the SAME output file (pinned resume).

## 3. After (no model needed)
python -I -B -X utf8 doohicky_score_hb.py planted            # must print 77/77 PASS (v2.3 c9449a46)
python -I -B -X utf8 doohicky_analyse_hb.py planted           # must print PLANTED ANALYSIS PASS (5bcb78ff)
python -I -B -X utf8 doohicky_analyse_hb.py run items_v5.jsonl doohicky_replies_20261224_run.jsonl 20261224 > RESULT_DOOHICKY_20261224.txt
   (positional: <mode word> <items> <replies> <tag>; prints the result text; also writes HANDCODE_20261224.jsonl for Plumb
    and HANDCODE_20261224_KEY.jsonl, which Plumb never opens; the HANDCODE sha is printed)
sha256sum doohicky_replies_20261224_run.jsonl RESULT_DOOHICKY_20261224.txt HANDCODE_20261224.jsonl
Then: Plumb gets the shuffled hit file path + full sha + count; Tally gets the replies path (recount d087a004); results
recorded by script (record script to write), Tally checks; paper [brackets] filled from RESULT only.

# SMALL-MODEL ARM (spec v2.6; Becky 22:00). Same commands; per model: PROFILE (Wright names it at UP), LAUNCHER + full sha
# (Wright reports), ALIAS (from --list-models), TAG = e4b | phi4mini | lfm3 | <new>. Before each model: ledger before-entry.
python -I ledger_before_doohicky_small_hb_20261224.py TAG --write --launcher-sha <HEX64>
python -I -B -X utf8 doohicky_run_keyed_hb.py --launcher <LAUNCHER> --launcher-sha <HEX64> --profile <PROFILE> --n-ctx 16384 --base-url http://127.0.0.1:8007/v1 -- --list-models
python -I -B -X utf8 doohicky_run_keyed_hb.py --launcher <LAUNCHER> --launcher-sha <HEX64> --profile <PROFILE> --n-ctx 16384 --base-url http://127.0.0.1:8007/v1 -- --prompts prompts_v5.jsonl --out doohicky_replies_20261224_TAG_timing20.jsonl --model <ALIAS> --k 1 --limit 20
python -I -B -X utf8 doohicky_run_keyed_hb.py --launcher <LAUNCHER> --launcher-sha <HEX64> --profile <PROFILE> --n-ctx 16384 --base-url http://127.0.0.1:8007/v1 -- --prompts prompts_v5.jsonl --out doohicky_replies_20261224_TAG_run.jsonl --model <ALIAS> --k 5
python -I -B -X utf8 doohicky_score_hb.py planted            # 81/81 (v2.4 54121faa)
python -I -B -X utf8 doohicky_analyse_hb.py planted
python -I -B -X utf8 doohicky_analyse_hb.py run items_v5.jsonl doohicky_replies_20261224_TAG_run.jsonl 20261224_TAG > RESULT_DOOHICKY_20261224_TAG.txt
sha256sum doohicky_replies_20261224_TAG_run.jsonl RESULT_DOOHICKY_20261224_TAG.txt HANDCODE_20261224_TAG.jsonl
# then: Plumb (HANDCODE path + full sha + count), Tally recount, record results by script (recorder adapted per TAG).

## SIBLING ARMS on the 12B (12-25 window 01:40-06:25; spec REVISION v2.7). TAG convention: 12b-armV | 12b-armT | 12b-armU | 12b-armG
(the scripts keep their 20261224 file-date prefix; the TAG carries the arm). Per arm X, after Wright's UP (launcher 24h, full sha S as he reports it; dffbbc91... expected):
  python -I ledger_before_doohicky_small_hb_20261224.py 12b --prompts prompts_v6_X.jsonl --arm X --model-path F:/Lab/models/gemma-4-12B-it-qat-UD-Q4_K_XL.gguf --model-name "Gemma 4 12B it QAT UD-Q4_K_XL" --pred-tag "Gemma 4 12B" --write --launcher-sha S
  (then relate doohicky-recital-placeholder-12b-armX-v1 "follow-up to" doohicky-recital-placeholder-v1)
  W="python -I -B -X utf8 doohicky_run_keyed_hb.py --launcher <LAB>/LlamaUpgrade/engine/onecard_serve_20261224h.py --launcher-sha S --profile lab-gemma12b-small --n-ctx 16384 --base-url http://127.0.0.1:8007/v1 --"
  $W --prompts prompts_v6_X.jsonl --out doohicky_replies_20261224_12b-armX_timing20.jsonl --model F:\Lab\models\gemma-4-12B-it-qat-UD-Q4_K_XL.gguf --k 1 --limit 20
  $W --prompts prompts_v6_X.jsonl --out doohicky_replies_20261224_12b-armX_run.jsonl --model F:\Lab\models\gemma-4-12B-it-qat-UD-Q4_K_XL.gguf --k 5   (background; ~36 min; NO gate token = thinking off)
  python -I -B -X utf8 doohicky_score_hb.py planted && python -I -B -X utf8 doohicky_analyse_hb.py planted
  python -I -B -X utf8 doohicky_analyse_hb.py run items_v5.jsonl doohicky_replies_20261224_12b-armX_run.jsonl 20261224_12b-armX > RESULT_DOOHICKY_20261224_12b-armX.txt
  python -I count_example_echo_hb_20261224.py 12b-armX
  python -I record_doohicky_small_results_hb_20261224.py 12b-armX --write [--finding FINDING_12b-armX_20261225.txt --verdict ...]
  python -I record_run_facts_hb_20261224.py 12b-armX --write
  build_results_table_hb_20261224.py e4b phi4mini lfm3 12b-armV ...   (arm rows appear by tag)
E4B arms on serve 2: TAG e4b-armX, profile lab-e4b-small, launcher 24f 59c0918d..., model F:/Lab/models E4B gguf.
Arm T: prompts built after Wright's /apply-template answer (native tool-response grammar); runner variant to be written then.


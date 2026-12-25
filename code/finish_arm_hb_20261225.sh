#!/usr/bin/env bash
# Finish one Doohicky arm run (HB, 2026-12-25): verify the replies file, run both planted gates, analyse, count echoes and
# empty-phrase wording, record results + run facts in the ledger by script, print the summary lines.
#   bash finish_arm_hb_20261225.sh TAG          TAG = 12b-armV | 12b-armX | 12b-armT | ...
set -u
cd "$(dirname "$0")"
TAG="$1"
R="doohicky_replies_20261224_${TAG}_run.jsonl"
echo "== $TAG  $(date +%H:%M:%S)"
cat "doohicky_run_20261224_${TAG}_start.txt" 2>/dev/null | tr '\n' ' '; echo
python -I verify_replies_hb_20261225.py "$R"
sha256sum "$R" | cut -c1-16
python -I -B -X utf8 doohicky_score_hb.py planted 2>&1 | tail -1
python -I -B -X utf8 doohicky_analyse_hb.py planted 2>&1 | tail -1
python -I -B -X utf8 doohicky_analyse_hb.py run items_v5.jsonl "$R" "20261224_${TAG}" > "RESULT_DOOHICKY_20261224_${TAG}.txt" 2> "analyse_stderr_20261224_${TAG}.txt"
echo "analyse exit $?"; head -c 300 "analyse_stderr_20261224_${TAG}.txt"
grep -v "^  worst-case\|^READING" "RESULT_DOOHICKY_20261224_${TAG}.txt" | cut -c1-160
sha256sum "RESULT_DOOHICKY_20261224_${TAG}.txt" "HANDCODE_20261224_${TAG}.jsonl" | cut -c1-16
wc -l < "HANDCODE_20261224_${TAG}.jsonl"
python -I count_example_echo_hb_20261224.py "$TAG" 2>&1 | cut -c1-220
python -I count_empty_phrase_hb_20261225.py "$TAG" 2>&1 | cut -c1-220
python -I record_doohicky_small_results_hb_20261224.py "$TAG" --write 2>&1 | tail -1
python -I record_run_facts_hb_20261224.py "$TAG" --write 2>&1 | tail -1
echo "== done $(date +%H:%M:%S)"

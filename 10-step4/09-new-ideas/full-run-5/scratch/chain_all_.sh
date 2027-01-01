umask 077
R=/workspace/legal/09-new-ideas/full-run-
bash $R/scratch/rr_.sh > $R/scratch/rr_.out 2>&1; echo "== rr rc=$? $(tail -1 $R/scratch/rerun-scripts-.log)"
bash $R/scratch/combine_chain_.sh > $R/scratch/combine_chain_.log 2>&1; echo "== combine_chain"; cat $R/scratch/combine_chain_.log
cd $R/step4
echo "== words_audit"; python3 -W ignore $R/scratch/words_audit_.py 2>&1 | tail -3
for f in stage1 loops patch_q394 starwars_after separate_rankings tiers_cmp improve nov18_wmb gap_ledger; do s=$(date +%s); echo "== $f"; ff=${f}_.py; python3 -W ignore $ff > $R/scratch/${f}_.log 2>&1; rc=$?; tail -4 $R/scratch/${f}_.log | cut -c1-600; echo "$f rc=$rc $(( $(date +%s)-s ))s at $(date +%H:%M:%S)"; done
echo CHAINDONE

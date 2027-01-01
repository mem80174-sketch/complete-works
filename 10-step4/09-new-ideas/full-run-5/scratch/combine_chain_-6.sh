cd /workspace/legal/09-new-ideas/full-run-/step4
W=/workspace/legal/WORDS-MASTER.txt
{ echo "before $(sha256sum $W) size $(stat -c %s $W) prefix1147291 $(head -c 1147291 $W | sha256sum | cut -c1-8) at $(date)"; } > ../scratch/WORDS-SHA-AT-COMBINE-.txt
for f in run_combine place pubplace q20gaps register; do s=$(date +%s); python3 -W ignore ${f}_.py > ../scratch/${f}_.log 2>&1; echo "$f rc=$? $(( $(date +%s)-s ))s"; done
echo "after $(sha256sum $W) size $(stat -c %s $W) prefix1147291 $(head -c 1147291 $W | sha256sum | cut -c1-8) at $(date)" >> ../scratch/WORDS-SHA-AT-COMBINE-.txt
echo CHAIN-DONE

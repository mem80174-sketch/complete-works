umask 077
SB=/workspace/legal/09-new-ideas/full-run-/scratch/rerun
LOG=/workspace/legal/09-new-ideas/full-run-/scratch/rerun-scripts-.log
: > $LOG
for p in $(awk '{print $1}' /workspace/legal/09-new-ideas/full-run-/logs/rerun-scripts.log | sort -u); do
  d=$(dirname $p); f=$(basename $p); s=$(date +%s)
  (cd $SB/$d/step4 && timeout 600 python3 $f > $SB/rr-$f.out 2>&1); rc=$?
  echo "$p rc=$rc $(( $(date +%s)-s ))s" >> $LOG
done
echo DONE >> $LOG

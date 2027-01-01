set -e
cd /workspace/legal/09-new-ideas/full-run-/step4
L=../scratch/
{ time python3 run_combine_.py > $L/combine.log 2>&1 ; } 2> $L/combine.time
python3 place_.py > $L/place.log 2>&1
python3 pubplace_.py > $L/pubplace.log 2>&1
{ time python3 q20gaps_.py > $L/q20.log 2>&1 ; } 2> $L/q20.time
{ time python3 loops_.py > $L/loops.log 2>&1 ; } 2> $L/loops.time
python3 starwars_after_.py > $L/starwars.log 2>&1
echo PIPELINE_DONE > $L/done.txt

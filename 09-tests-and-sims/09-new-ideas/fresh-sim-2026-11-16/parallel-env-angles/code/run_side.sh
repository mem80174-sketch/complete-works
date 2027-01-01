#!/bin/bash
P=/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/parallel-env-angles; C=$P/code; L=$P/logs
run(){ name=$1; shift; mkdir -p $P/results/$name; echo "start $name $(date +%H:%M:%S)" >> $L/run_side.log; ( cd $C && env OUTDIR=$P/results/$name "$@" ) > $L/$name.log 2>&1; echo "end $name rc=$? $(date +%H:%M:%S)" >> $L/run_side.log; }
( run angle_merged_s1116105 PRISM_WORK=$P/models/merged PRISM_SEED=1116105 python3 angle_screen.py ) &
run vacuum_rngfix        PRISM_WORK=$P/models/rngfix python3 vacuum_screen.py
run vacuum_merged        PRISM_WORK=$P/models/merged python3 vacuum_screen.py
run radiator_s20261116   PRISM_WORK=$P/models/rngfix VENT_SEED=20261116 python3 radiator_screen.py
run radiator_s1116102    PRISM_WORK=$P/models/rngfix VENT_SEED=1116102  python3 radiator_screen.py
run radiator_merged_s1116102 PRISM_WORK=$P/models/merged VENT_SEED=1116102 python3 radiator_screen.py
run acoustic_s20261116   VENT_SEED=20261116 python3 acoustic_screen.py
run acoustic_s1116101    VENT_SEED=1116101  python3 acoustic_screen.py
wait; echo "SIDE DONE $(date +%H:%M:%S)" >> $L/run_side.log

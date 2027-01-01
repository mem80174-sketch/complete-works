#!/bin/bash
# Fresh sim pass chain runner (16 Nov 2026). Runs ONLY inside fresh-sim-2026-11-16/work-merged/prism-concept (a copy of the frozen snapshot).
set -e
W=/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-merged/prism-concept; L=/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/results/logs_merged; mkdir -p $L
stage=$1
if [ "$stage" = "v4post" ]; then
  cd $W/ceiling-v4/sims; python3 line_max_v4.py > $L/line_max_v4.log 2>&1 & python3 rack_v4.py > $L/rack_v4.log 2>&1; wait
  cd $W/gpu-v5/sims; python3 gpu_v5.py > $L/gpu_v5.log 2>&1; python3 recheck_v5.py > $L/recheck_v5.log 2>&1
fi
if [ "$stage" = "v6pkg" ]; then
  cd $W/base-v6/sims
  V="pref base_B1 base_B0opt tp_lane tp_tile latch_rx latch_both"
  for b in B2 B1 B0opt; do for tp in lane tile lane+tile; do for la in rx both hub; do
    case "$b|$tp|$la" in "B2|lane+tile|hub"|"B1|lane+tile|hub"|"B0opt|lane+tile|hub"|"B2|lane|hub"|"B2|tile|hub"|"B2|lane+tile|rx"|"B2|lane+tile|both") ;; *) V="$V c__${b}__${tp}__${la}";; esac
  done; done; done
  echo $V | tr ' ' '\n' | xargs -P 8 -I{} sh -c 'python3 base_v6.py {} > '$L'/base_v6_{}.log 2>&1'
fi
if [ "$stage" = "v6post" ]; then
  cd $W/base-v6/sims
  python3 rack_builds_v6.py > $L/rack_builds.log 2>&1
  python3 interference_v6.py > $L/interference.log 2>&1
  python3 system_check_v6.py > $L/system_check.log 2>&1
  python3 check_choices.py > $L/check_choices.log 2>&1
  python3 tiers_v6.py > $L/tiers_0.7.log 2>&1 & GLASS_C=1.0 python3 tiers_v6.py > $L/tiers_1.0.log 2>&1 & GLASS_C=1.3 python3 tiers_v6.py > $L/tiers_1.3.log 2>&1; wait
  python3 cost_supply_v6.py > $L/cost_0.7.log 2>&1; TIERS_SUFFIX=_glass1 python3 cost_supply_v6.py > $L/cost_1.0.log 2>&1; TIERS_SUFFIX=_glass1.3 python3 cost_supply_v6.py > $L/cost_1.3.log 2>&1
  python3 doc_tables_v6.py > $L/doc_tables.log 2>&1; python3 write_tiers_doc_v6.py > $L/write_tiers_doc.log 2>&1; python3 figs_v6.py > $L/figs.log 2>&1
fi
echo "stage $stage done $(date)"

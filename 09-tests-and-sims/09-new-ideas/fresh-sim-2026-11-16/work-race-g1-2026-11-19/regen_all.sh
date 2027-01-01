#!/bin/sh
# usage: regen_all.sh <audit-label>
cd /workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race-g1-2026-11-19
export OMP_NUM_THREADS=1
python3 make_report2.py | tail -1
python3 append_sections.py
python3 sealed25_final_doc.py
(cd ../work-tiers-2026-11-19; python3 tier_md.py | tail -1; python3 tier_nuc.py; python3 tier_check.py | tail -1)
for n in ALL-INVENTIONS-RACE-GROUP1-2026-11-19 ALL-INVENTIONS-RACE-GROUP2-2026-11-19 NUCLEAR-RACE-2026-11-19 TIER-CATALOG-2026-11-19 TIER-CATALOG-NUCLEAR-SEPARATE-2026-11-19 SEALED-25-WINNING-COMBOS-2026-11-19 SYLDRUN-SCORECARD-2026-11-19; do python3 mk_pdf.py $n | tail -1; done
python3 audit.py $1 | rg "FAIL|of "

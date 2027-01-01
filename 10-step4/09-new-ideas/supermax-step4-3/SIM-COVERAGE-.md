# SIM-COVERAGE 

| Idea id | Sims | Tests | Gaps found → added |
|---|---|---|---|
| HFOOD1 (#295) | F1 | combine scoring + recapture rule | none |
| HMOLDCAS1 (#296) | M1, M2, M2b, M3 | combine scoring + recapture rule | neutron stage: no practical focusing → flagged low, kept |
| HLAYMAK1 (#297) | M4, M5, M6 | combine scoring + recapture rule | polar alignment weak at room temp → M5 shows it; counter added |
| HTRAPMK1 (#298) | M7 | combine scoring + recapture rule | none |
| HSTRBND1 (#299) | M8, RV3 | combine scoring + recapture rule | none |
| HCRT1 (#300) | C1, C1b, RV6, RV7 | combine scoring + recapture rule | none |
| HSELFFAB1 (#301) | A1, HX3 | combine scoring + recapture rule | doubling time OPEN → A1 in doublings |
| HOBSASK1 (#302) | O1, O2+O3, O4 | O2+O3/O4 | CUDA-side gate had no test → O4 added; learning curve needed ≥5 passes (#1134) → 8 passes |
| HSEALSA (#303) | sealed loop | combine scoring + recapture rule | none |
| HSEALSB (#304) | sealed loop | combine scoring + recapture rule | none |
| HHEXSPIDER1 (#305) | HX1, HX2 | HX5 | none |
| HHEXARMS1 (#305) | HX1, HX4 | HX5 | none |
| HHEXLIFT1 (#305) | HX2, HX5 | HX5 | tip-over when raised → HX2 added |
| HHEXOMNI1 (#305) | HX6 | HX5 | speed/load OPEN → HX6 needs_sim |
| HHEXSPLIT1 (#305) | HX3, HX5 | HX5 | split/rejoin safety order → HX5 added |
| HHEXSWAP1 (#305) | HX5 (swap interlock), HX5 break-even | HX5 | none |
| HHEXGRIP1 (#305) | HX4 | HX5 | none |
| HHEXMIX1 (#305) | SP1–SP6 spider sweep | HX5 | none |
| HHEXROAD1 (#305) | SP1–SP6 (road envelope) | HX5 | none |
| HHEXCOMPACT1 (#305) | SP4 stowed vs deployed, SP5 unpack steps | HX5 | none |
| HTRAILSPLIT1 (#1) | SP sweep split knob; PPA-1 interlocks HX5 | combine scoring + recapture rule | none |
| HHEXBIO1 (#305) | SP7 bio survey (PUBLIC) | HX5 | none |
| HSYLCTL1 (#None) | in every pair; O2–O4 | O2+O3/O4 | none |

Earlier rows #1–#294 keep their registered sims (step4b registry, coreconv, energyconv, flint, latch, vacuum, vortex, materials, bait, ref-item); all were in this combine; none unmapped.
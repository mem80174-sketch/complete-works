# Burner-warmed cells (JX-PPA-039)

Run: super combine Dec 10, 2026 (PT). Placeholder claim directions only; no final claim text.

## Improvements from this run
- CH1-P01 tree-vein warm loop: path resistance share vs one straight feed 0.320117 / 0.14048 / 0.037321 tree-vein resistance over parallel-straight resistance, same volume and outlet count (DERIVED (Poiseuille + Murray radius rule, PUBLISHED 1926; length rule ASSUMED))
- RKT ground power unit (058-061, reserved) can host these cells later; nothing about the engine core enters this packet
- Cross-run sizing kept: 045 exhaust duct share 0.0722 / 0.1281 / 0.1729 share of exhaust heat taken by PN-9C split cells on a ground power unit or burner exhaust (DERIVED from earlier MODELED values (JX-PPA-045 exhaust walk)) (same duct model reused for the rocket ground power unit)

## Cross-ties
- 045 waste hubs (warm feed and exhaust reuse)
- 384 (water from the cells feeds the salt-liquid loop; R5 cross-run)
- 383 (store, duplicate claim C3, choose one home at nonprovisional)
- 053 chaos (CH2 held-portion heating shares the burner)
- Tag-scored top partners (triage pointers only): packets CH2, PKT:045:c1, PKT:384:c1, PKT:C:c11, PKT:047:c8; filed FILED:PPA-5, FILED:PPA-2, FILED:PN-6

## Overlap with filed applications
- PPA-17 (#106) novelty note stays with counsel; PN-6 and PPA-5 overlap as hosts only. The 16 "proton" hits are proton-conducting ceramic cells (public cell type), not element change.

## Claims on file in the packet (unchanged): 26 claims, independent 1, 4, 16
- Reference numerals declared 9400-9499, highest used 9497

## Sealed-term scan of packet text
- spider: 30, proton: 16. "spider" hits use the filed PPA-19 wording, as allowed.

## Leftovers to watch, rechecked (exact gaps kept)
- Heat-store hold time: needs a real store medium and insulation datasheet.  =>  rechecked against all new sims: no new data closes it; exact gap kept
- Exact zone limits per cell type: set by test; the run uses the spec windows 400-600 C and 600-1000 C.  =>  rechecked against all new sims: no new data closes it; exact gap kept
- Regenerator efficiency in the desiccant combo is ASSUMED (0.5 / 0.7 / 0.85); heat of dilution not included.  =>  rechecked against all new sims: no new data closes it; exact gap kept
- Calcia-stabilized zirconia substitute: not computed.  =>  rechecked against all new sims: no new data closes it; exact gap kept
- Spider-family and space hosts, and the ion-trapping extension (the  words), are held for counsel and were not run.  =>  rechecked: plain trapping allowed ; element-change trapping sealed

## Two versions and build chain
- Today version (existing equipment) and Version B (the units, worded only as in filed PPA-19) both required; build chain: stage 1 today parts, stage 2 upgraded parts, stage 3 the units. Already present in the packet spec except where noted in Improvements.

## Verdict
- FILE (counsel note on PPA-17 novelty stays attached)

# STRINGENT CHECK — full redo — 18 Nov 2026

[Chat quote omitted]

| ID | Check | Result | Detail |
|---|---|---|---|
| D01 | Claims v9, v10, v11 unchanged (md5 against the saved list) | PASS | 3 files, changed: [] |
| D02 | The idea log edit is a pure append (backup is an exact prefix, 0 lines removed) | PASS | 128906 -> 131443 bytes |
| D02 | The decisions round edit is a pure append (backup is an exact prefix, 0 lines removed) | PASS | 79724 -> 81576 bytes |
| D03 | All five of the messages (1:06, 1:08, 1:30, 1:32) are in the idea log and decisions file word for word | PASS | missing: [] |
| D04 | Every new doc starts with a Simple version box | PASS | without: [] |
| D05 | The backup passphrase value appears in no new file (value not printed) | PASS | files containing it: 0; secret present to test: True |
| D06 | Every clock time with AM or PM in the new docs is labelled PT | PASS | [] |
| D07 | Every result file is newer than the content file it depends on (content before sims; the four late content edits were rerun) | PASS | older than content: [] |
| D08 | Cooling classes unchanged by fix F7 (MA 364.9, MB 1,123.2, MC-a 4,207.4 W per tower) | PASS | {'MA today': 364.9, 'MA-lite today': 251.7, 'MB near, water passivated': 1123.2, 'MB-d near, dielectric 1ph': 524.8, 'MC-w ceiling, water 2ph': 0.0, 'MC-d ceiling, CO2 2ph': 0.0, 'MC-r ceiling, R1233zd 2ph': 1826.3, 'MC-a ceiling, ammonia 2ph': 4207.4, 'MC-p ceiling, propane 2ph': 3159.0} |
| D09 | Every material in the registry carries a tag to the words | PASS | untagged: [] |
| D10 | No claim sentence (70+ chars) of claims v11 appears in any new doc | PASS | 404 sentences tested, copied: [] |
| D11 | All six new charts exist | PASS | [] |
| D12 | No doc says an optional-found choice is adopted | PASS | [] |
| D13 | Older check suites still pass | PASS | combo-pass check 25 PASS 0 FAIL, space-pass physics 35 PASS 0 FAIL, space-pass stringent 27 PASS 0 FAIL |
| D14 | New media and gap checks (checks_redo.py) all pass | PASS | 44 of 44 |

## Fixes

| Fix | File | What was wrong | How found | Change | Effect |
|---|---|---|---|---|---|
| F1 | c_media.py | kformate, cacl2br, hydrogel, mud were tagged dielectric 'Y' although they are ionic conductors (salt brines, wet gels, wet clay). | media sim review (cavity dielectric-only ranking showed a brine as 'dielectric') | diel set to 'N' for the four items; media ranking and stack sims rerun after the change | brines no longer appear in dielectric-only cavity ranking |
| F2 | c_places.py | seal water-vapour permeability for silicone and epoxy was 4 to 4 orders of magnitude too high (1e-9, 2e-11 kg m/(m2 s Pa)). | order-of-magnitude check of ingress (would give 350 g of water per day through a seal ring) | set to 4e-14 and 2e-15 (from typical water-vapour transmission rates of 20 and 1 g/m2/day per mm, A) | 15-year ingress through a silicone seal ring is tens of grams, not tonnes; desiccant sizing becomes realistic |
| F3 | media_sim.py | liquid-metal TIM pastes with Cu, Ag, Al or ZnO filler were listed as best pastes, but gallium alloys attack or alloy with those metals. | review of the top-TIM list | those pairs excluded from the TIM sweep (Ga-alloy paste fillers limited to ceramics, carbon, SiC) | top removable TIM changes from Ga+Cu paste to pure Ga alloy or Ga+SiC (no real change in resistance, which is contact-limited) |
| F4 | media_sim.py | liquid metal (freezes at -19 C) passed the cold-soak filter and permanent attach metals (sinter, solder) were mixed with removable TIMs. | review of the top-TIM list | class filter now Tlo<=0 C with an explicit cold-soak flag; permanent attach listed separately | Ga alloy kept as best removable TIM but flagged for cold climates (X07) |
| F5 | media_sim.py | two-phase cavity fluids were labelled 'near' maturity; no two-phase fluid in an interlayer cavity is a product yet. | class mapping review against the saved horizons | all two-phase in-tower rows labelled 'ceiling'; stack maturity includes the feature (top microchannel = near, cavity every 4 or 2 = near, every die = ceiling) | today and near classes no longer claim cavity cooling |
| F6 | media_stack.py, pkg_sim.py | two-phase classes MC-w (water) and MC-d (CO2) were physically impossible: water vapour at 45 C is so thin that a 150 um cavity can carry only about 6 W, and CO2 has no liquid above 31 C. Package gains of +60 to +95 percent from them were wrong. | physics check of vapour velocity in the cavity (first-principles, not in the saved model) | added a vapour-flow (choking) cap per tower; water and CO2 two-phase marked invalid; R1233zd class capped; place and tier runs redone with propane, ammonia, capped R1233zd | ceiling gain from media falls from +95 percent (wrong) to about +10 to +50 percent, and only with propane or ammonia |
| F7 | media_lib.py | Lewis-Nielsen conductivity diverges near maximum packing and gave values above the Wiener or Hashin-Shtrikman bounds (5,142 sweep rows flagged by check M01/M02; the first HS test also used the lower bound by mistake). | math check M01/M02 of the sweep against exact bounds | k clamped to Hashin-Shtrikman bounds (spheres) or Wiener bounds (flakes, fibres); HS function corrected; media sims, ranking and stacks rerun; stack class resistances unchanged | no change to the cooling classes (their TIM, wrap and bond values do not come from the sweep); paste, underfill, nanofluid and store-composite numbers are now inside physical bounds |
| F8 | media_rank.py | Cavity ranking still listed water and CO2 two-phase on top, although the vapour-flow cap (F6) makes them invalid in micro-cavities. | stringent read of the ranking against the stack result | two-phase fluids whose tower vapour cap is below 1,123 W (the best water one-phase class) are excluded and listed as invalid | cavity ranking now agrees with the stacks (ammonia, propane, R1233zd stay; water, CO2, methanol, acetone, HFE, FC-72 two-phase out) |

## Disclosures

- Four content edits (F1, F2, a vapour-property addendum, two-phase labels) came after the first sim run began; all dependents were rerun and only reruns are used.
- F7 and F8 were found by the checks and the ranking read-through.
- The older check scripts, when rerun, regenerated `STRINGENT-CHECK-combo-pass-2026-11-18.md` and two status files in the space-pass folder with the same pass counts.
- Web spot-checks used public searches with no claim text and no secrets (sodium acetate, [REDACTED media A], graphite foam, regolith, TSMC and Microsoft figures); all matched, with one caveat on the practical sodium acetate heat.
- Tier limit: the saved 12-cell tier builds were not re-opened one by one.

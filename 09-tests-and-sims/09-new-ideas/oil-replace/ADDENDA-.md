---

## ADDENDUM — spillover: did the oil pieces help the OTHER inventions? (Nov 27 2026)

Source: the combine (1,679 items, 2,817,362 pairs, hub-fair scorer; the score is a pointer, not physics) → step4/spill.py → step4/SPILLOVER-.json. Tag-noise matches were dropped; only physically sensible pairs are kept. Every number comes from a registered sim. New quick sims are marked (new). needs_sim = 0.
Tags: the = the; the-combo = the combo on PUBLIC parts; PUBLIC = public baseline. **[unpicked #18x]** = depends on a sealed choice on record not picked yet.

| # | Spillover combo (plain name) | Sim | worst / **mid** / best | Tag | C / M / P |
|---|---|---|---|---|---|
| 1 | Food/heat farm #295 + garbage-loop digester CO2 into greenhouses | greenhouse_co2_loop_343 (new) | +10% / **+20%** / +30% crop yield; ~$4.5/m²/yr of bought CO2 saved; mid CO2 flow supplies ~158 km² | the-combo **[unpicked #183]** | C: heat only (food_heat_farm_337 mid 50.6% of winter heat) · M: + CO2 · P: + compute-campus heat |
| 2 | Wellspring compute campus #3 / deep-water cooling #6 + sodium-ion/iron-air two-store pack, with waste heat sent to #295 | two_store_pack_341 + food_heat_farm_337 | 1.255 / **1.193** / 1.181 × LFP+diesel cost (~4× cheaper than all-LFP); 6% / **51%** / 100% of farm winter heat | the-combo **[unpicked #186]** | C: pack · M: + heat to farm · P: + flex |
| 3 | Self-building factory #301 / warehouse #116 using garbage pellets + road recycling as print stock | print_material_sub_341 | 28% / **58%** / 80% of virgin plastic avoided | the-combo **[unpicked #184, #188]** | C: pellets · M: + road mix · P: both + on-site spiders |
| 4 | Pykrete-X ice module/hull #2 frozen on cheap or surplus hours | pykrete_flex_freeze_343 (new); ice_cold_store_341 | 50% / **60%** / 75% of freezing power cost cut (~37 kWh/t mid) | the-combo **[unpicked #185, #190]** | C: night freeze · M: + Syldrun flex · P: + ice store |
| 5 | Hurricane #320 / tsunami #316 aftermath: spiders clear and sort storm debris | disaster_debris_loop_343 (new) | 5% / **13.7%** / 35% of debris removal cost cut | the (HSPYGARB1) **[unpicked #181 for sort-at-pickup]**; hazardous debris named only (S-J) | C: haul · M: + sort · P: + biomass fuel |
| 6 | Starhitch/Lifehaven RV #1 (and service rigs) with a sodium-ion cold-weather pack | rv_naion_cold_343 (new) | 1.07 / **1.35** / 1.67 × usable energy at −20 °C vs LFP (~10–15% heavier) | the-combo on PUBLIC chemistry | C: house pack · M: + drive pack · P: + two-store at camp |
| 7 | Syldrun control #HSYLCTL1 running flex across all the plants | flex_electrolysis_341 | 4% / **11.4%** / 18% cheaper hydrogen | the | C/M/P = one/several/all plants |
| 8 | HelioMesh #322 surplus → e-diesel | imp_array_efuel_309 | 0.8% / **4.8%** / 16% of US diesel | the-combo (counsel-gated) | P only |
| 9 | Carrier #324 / big hulls: spiders press sections on site | spider_onsite_process_341 | 8.3× / **12.2×** / 20× fewer volume-trips | the **[unpicked #182]** | M |
| 10 | Low-heat craft #317 / carrier #324 on the e-fuel | efuel_his_plant_341 | $2.60 / **$1.54** / $0.92 per L (fossil ~$0.75) | the-combo | M |

Military, stealth and energetic sides of rows 9 and 10 are named only (sealed S-O, S-J). No filing was done. The PPA-19 draft is unchanged; the card answer "" is logged and waits for the go on the exact change.
Flag: INV317 still shows up in 44.6% of top-10 lists, which is a hub artifact of the scorer.


---

## ERRATA — picks #180–#190 (stale-on-pick)

selected all of #180–#190 ("180-190 yes. Include all this"). They are now the, keyed PICK180–PICK190 in REGISTRY.json (the CHOICE keys remain as aliases). So:
- Section 9 heading "optional ideas, NOT picked" and the line "These are open choices" are superseded: all eleven are picked.
- In the spillover table above, every **[unpicked #18x]** mark is superseded. Those rows are now the (rows 1–5 and 9), not dependent on an open choice. Their numbers do not change.
- Section 10 said PPA-19 was not modified. That was true for. At the PPA-19 draft was revised at the direction (v2: loop, mobile kits, driver units, carrier ground drive). v1 is backed up. Nothing was filed.
- SIM-COVERAGE-'s "open choices CHOICE180–CHOICE190 (not PICKed)" is superseded the same way.

## ADDENDUM / — pointer

Mobile kits, drivers that drive or fly (corrected by: the DRIVERS carried by the carrier drive or fly per trip; the carrier separately keeps a ground-drive mode), the no-oil comparison against diesel and jet fuel, and the aluminium sell/keep split are in **../mobile-kits-/RESULTS-.md** (and.pdf).

---

## ERRATA  

Stale-on-pick: the 9 spillover combos listed in the addendum as open (HSPILL1–HSPILL9) were all picked by project ("All"). They are now **the picks** (source, built on picks #180–#190), added to the master catalog notes, the combine knobs and the registered sims (serves updated; see 09-new-ideas/spider-drones-build-audit-/). Drone combos with them are in spider_drone_spill_combos_346. Earlier text calling them "open" is superseded by this note; the earlier text was not rewritten.

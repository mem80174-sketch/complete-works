# Replacing oil on two tracks with plentiful domestic inputs (–)

PRIVATE. (America/Los_Angeles). Sole inventor the project, 100% the. Nothing filed, sent, paid or published. Sims are honest first-order pointers using PUBLIC baselines (EIA 2025/2026, EPA 2018 MSW, WoodMac Nov 2026, Form Energy, DOE); they are not proof. No over-unity. Military/energetic aspects are sealed line **S-O** (named only). Tiers are listed C, M, P and graded **C least, P best**.

## 1. The words (verbatim, logged first with a backup before each append)

- **** (between 7:28 and; logged late this run): "."
- ****: "?"
- ****: "."
- ****: "."
- The options in the analysis reply (sodium-ion, iron-air, e-fuels from air/water/electricity, the biodiesel food-vs-fuel problem, CO2/plant-waste/biogas to chemicals) are **PUBLIC**, not the.

## 2. Added first

- **The existing pieces pulled in before the sweep:** #319 new fuel and best fuel/power with picks #73–#84 (SOFC sections, e-cycloalkane, LOHC, hydrides, Al-seawater #77, Al-air #78, island solar e-fuel plant #79, Syldrun fuel router #82, Li-S buffers #83); the / fuel study; garbage run (GPGP rafts, pyrolysis, Middle East tyres, picks #119–#128); spidey #305 and the self-building factory #301; spider printing and speed-first (#170–#177, mid 6.5 months building-ready); carrier #324; waste heat and recapture #106, #119, #210; heat store #8; cross-feed loop #26; stores #86; batteries #269; ice and cold pieces #2 (Pykrete-X), #7 (cold stage), #34 (freezer tech); food-heat farm #295; HelioMesh #322, Sun ring #323 and the HelioMesh e-fuel sink (imp_array_efuel_309); Syldrun control layer HSYLCTL1; the materials, with the reserved ones (#312–#314) named only.
- **New the knobs (7):** HOILREP1 (replace oil), HBATDOM1 (better battery, less foreign dependence), HOILMAKE1 (making things without oil), HPLENTY1 (plentiful inputs rule), HBIODQ1 (biodiesel question), HMINEALT1 (improve or reinvent so more is the), **HSPYGARB1 (spider garbage loop, the idea)**. Sealed line SEAL-SO.
- **PUBLIC enablers (17), flagged for prior art:** sodium-ion, iron-air, power-to-liquids, direct air capture, anaerobic digestion, biodiesel/HVO, biomass-to-liquids, mechanical recycling, pyrolysis, NIR/AI sorting, methanol-to-olefins/bio-PE, reclaimed asphalt, re-refining, ice storage, flexible electrolysis, EIA 2025 data and EPA 2018 MSW data.
- **Master record:** a note folding this into #319 (track A) and #305 (track B), with no duplicate row . **Sealed choices #180–#190** were added as optional suggestions. None are the until selection open them.

## 3. Step-4 combine (both ways, ALL the stuff)

- Items 1,679 (all 324 master rows, 13 §2 materials, 43 register pointers, 752 registry knobs, 172 picks including #178/#179, HSYLCTL1, private pointers named only, 92 PUBLIC items, and 11 open choices). Pairs 2,817,362 both ways, skipped **0**. New item pairs: 60,408.
- Old pairs that changed: 44,552. Revived 43,775, still low 266,333, cycled back 28,174.
- With the hub-fair scorer, top-10 concentration went 0.436 → **0.208**. The flag stays on #317, which is in 44.6% of top-10 lists, above the ~40% line. That's because it is a genuinely broad row.
- Verbatim inclusion audit: 2,479 entries from day one through, mean coverage 0.979, 41 flagged (old chat/link lines). – score 1.0 except at 0.909 ('darn', 'diesels'; the biodiesel question is knob HBIODQ1). Rows in combine: 324/324.
- The combine scorer is a tag-overlap pointer, not physics. It ranked the #82 fuel router, #295 food-heat farm, #119 recapture, #319 new fuel, HSYLCTL1, pick #170, #2 Pykrete and #151 gravity loops as the existing pieces that fit both tracks best. The numbers below come from the sims, not from the scorer.

## 4. The bar to beat (PUBLIC)

- A diesel genset delivers useful work for about **$0.259/kWh** in fuel alone at mid ($0.212 with cheap oil, $0.341 with expensive oil). Crude oil is $0.0412/kWh as heat.
- **Dependence, honestly stated:** in 2025 the US was a net petroleum *exporter* (2.848 Mb/d) but still a net *crude* importer (2.207 Mb/d, about 10.6% of the 20.736 Mb/d it uses, mostly from Canada). Oil is priced on a world market, so price shocks still hit. Battery dependence is a separate problem, because lithium and graphite refining are mostly overseas. Plastics feedstock in the US is mostly domestic shale-gas ethane.
- About 15% of US petroleum is not burned at all. It goes into plastics feedstocks (mostly hydrocarbon gas liquids), asphalt (0.9 quad), naphtha and other feedstocks (0.6 quad), and lubricants and waxes (EIA 2025).

## 5. Track A — fuel and storage

| Sim | Worst / mid / best | Unit | Verdict | Tag |
|---|---|---|---|---|
| storage_compare_341 | 0.159 / 0.08 / 0.041 | $ per kWh delivered, sodium-ion daily cycling | PASS (PUBLIC): sodium-ion and iron-air both run on plentiful domestic inputs. Sodium-ion is NOT cheaper than LFP up front today (WoodMac Nov 2026: ~$229 vs ~$200/kWh system; China tender ~$153 vs ~$79) but is quoted ~21% lower 20-year cost of ownership and works better in the cold. Iron-air is ~$20-25/kWh capacity but only ~33-45% round trip, so it is for multi-day backup, not daily. | PUBLIC |
| two_store_pack_341 | 1.255 / 1.193 / 1.181 | two-store cost / (LFP + diesel backup) cost, per kW-year of firm power | PARTIAL PASS: the two-store pack is ~4x cheaper than LFP-only for 3-day firming and uses zero oil, but it still costs somewhat more than keeping a diesel genset for rare lulls (mid ~1.2x). The heat credit from routing iron-air losses into the heat store is real but small (low-grade heat; physical test needed). | the-combo-on-PUBLIC |
| efuel_his_plant_341 | 2.603 / 1.543 / 0.924 | $ per litre e-diesel, the combo (biogenic CO2 + spider-built plant + Syldrun flex) | PARTIAL: the combo cuts e-diesel from ~$2.91/L (public DAC route, mid) to ~$1.54/L mid, but that is still ~2.1x fossil diesel (~$0.75/L pre-tax). Worth it for long range / aviation / islands where batteries do not fit, not as a general gasoline replacement. | the-combo-on-PUBLIC |
| flex_electrolysis_341 | 0.04 / 0.114 / 0.179 | share cut in hydrogen cost vs running flat-out (CF 0.95) | PASS (small-to-moderate): choosing the run fraction cuts H2 cost a few % when electrolyzers are expensive and up to ~15-25% when they are cheap. Flexible electrolysis is PUBLIC practice; the share is the Syldrun routing tied to the stores and plants. | the-combo-on-PUBLIC |
| garbage_feedstock_ceiling_341 | 0.036 / 0.136 / 0.311 | share of US plastic resin demand met by captured garbage plastic kept AS plastic | KEY FINDING: garbage plastic burned as fuel replaces only ~0.1-1.4% of US oil use, but kept as plastic it can meet ~4-31% of resin demand and saves ~2x more oil-equivalent per tonne. Fuel only for the unsortable residue. Crop/forest RESIDUES (not food crops, the biodiesel trap) could replace ~5-17% of petroleum energy as fuel. | PUBLIC data + the loop |
| al_scrap_fuel_vs_metal_341 | 4.4 / 2.6 / 2.6 | x more value keeping scrap aluminium as metal than burning it as fuel | FAIL as general fuel: scrap aluminium is worth ~2.6-4.4x more as metal, and recycling it saves ~40-50 kWh/kg vs new aluminium. Keep the Al-water/Al-air packs (#77/#78) for rafts, islands and off-spec scrap only. | the (#77/#78) — FAIL as general fuel |
| ice_cold_store_341 | 5.6 / 7.4 / 8.5 | $ saved per tonne processed by making the cooling as ice on cheap hours (vs peak-hour chilling) | PASS (small): an ice store shifts processing-section cooling to cheap/surplus hours and saves a few $/t; a colder condenser may also keep a little more light oil (assumed 0-5%, physical test needed). FAIL for cryogenic tyre grinding: ice is far too warm. | the-combo-on-PUBLIC (small) |

Other numbers: burning garbage plastic as fuel would replace only 0.1% / 0.6% / 1.4% of US oil use. Biofuels from crop and forest residues (no food crops) could cover 5.0% / 10.0% / 16.6% of petroleum energy. The public direct-air-capture e-diesel route costs $2.915/L at mid, against $1.543/L with the combo. In the mid case for firm power, LFP alone costs $1714, LFP plus a diesel genset $381, and the two-store pack $454 per kW-year. The HelioMesh surplus to e-fuel (imp_array_efuel_309, P tier, counsel-gated) covers about 4.8% of US diesel at mid.

**Biodiesel, the question:** the oils-and-fats route (biodiesel/HVO) is PUBLIC and works, but it competes with food crops for land and cooking oil, so it plateaued at a few percent of diesel. The way around that is residues and waste (corn stover, forest waste, used cooking oil and grease, and garbage organics), and the spider loop can collect those on backhaul.

## 6. Track B — making things without oil

| Sim | Worst / mid / best | Unit | Verdict | Tag |
|---|---|---|---|---|
| spider_garbage_loop_341 | -52.0 / 158.0 / 348.0 | net $ per tonne of mixed plastic waste (sorted value minus marginal spider handling) | PASS at mid/best, FAIL at worst: because the spiders are already moving, the extra cost is handling time only (~$10-120/t) instead of a dedicated route (~$100-200/t). Sorting at pickup turns near-worthless mixed waste into sellable streams, so the loop pays for itself at mid. Worst case (slow handling, high op cost) loses money like a normal route. | **the ** |
| spider_onsite_process_341 | 8.3 / 12.2 / 20.0 | x fewer carrier/truck volume-trips after on-site pelletizing (loose plastic -> pellets) | PASS: processing on site shrinks loose plastic ~8-20x by volume, so the carrier (#324) and spiders move pellets, not air. Pellets sell at ~60-85% of virgin resin. The waste heat covers only drying/preheat (~10-30% of pyrolysis heat) from low-grade (<150 C) sources; hot exhaust (e.g. an SOFC section) can cover ~30-70% where present. Physical test needed. | the loop + PUBLIC unit steps |
| garbage_feedstock_ceiling_341 | 0.036 / 0.136 / 0.311 | share of US plastic resin demand met by captured garbage plastic kept AS plastic | KEY FINDING: garbage plastic burned as fuel replaces only ~0.1-1.4% of US oil use, but kept as plastic it can meet ~4-31% of resin demand and saves ~2x more oil-equivalent per tonne. Fuel only for the unsortable residue. Crop/forest RESIDUES (not food crops, the biodiesel trap) could replace ~5-17% of petroleum energy as fuel. | PUBLIC data + the loop |
| garbage_biogas_co2_341 | 1.99 / 4.75 / 8.64 | Mt per year biogenic CO2 delivered by the garbage loop from US food+yard waste | PASS as a CO2 source, small as an energy source: methane from all US food/yard waste is under 1% of US natural gas use, but the by-product CO2 (~2-9 Mt/yr) is concentrated and cheap, enough for roughly 0.5-2.2 Mt/yr of plastic building blocks via e-methanol. | the loop + PUBLIC digesters |
| co2_to_olefins_341 | 4.31 / 2.86 / 1.79 | $ per kg olefin (plastic building block), the combo with biogenic CO2 | PARTIAL: plastic made from CO2 + green hydrogen costs ~4.1x oil/gas-based olefin at mid even with the cheap biogenic CO2 (DAC route ~6.6x). Hydrogen price is the main lever. For a 25 g bottle the extra cost is ~$0.05, so it suits durable/high-value goods first. | the-combo-on-PUBLIC |
| asphalt_lube_alts_341 | 0.032 / 0.063 / 0.095 | share of US non-fuel fossil use displaced (asphalt + lubricants) | PASS (modest): more recycled asphalt + lignin/bio binder laid by spiders, and used oil collected on backhaul for re-refining, displace ~3-9% of non-fuel fossil use. Methods are PUBLIC; the share is the spider in-place recycling and backhaul collection. | the-combo-on-PUBLIC |
| print_material_sub_341 | 0.28 / 0.58 / 0.8 | share of virgin plastic avoided in the printed builds | PASS in the builds (~28-80% less virgin plastic), but nationally it only matters with wide adoption: building/construction is ~16% of US plastic use, so the national ceiling is ~4-13%. | the (#305 print) + PUBLIC materials |

Other numbers: the spiders' extra handling costs about $120 / $35 / $10 per tonne, against $100–200 per tonne for a dedicated collection route. A 1,000-spider fleet using its spare hours could move [0.2, 1.2, 4.2] Mt a year, which needs a field test. On-site pellets sell for [0.64, 0.75, 0.85] of the virgin resin price. Plastic made from CO2 costs [7.18, 4.08, 2.23] times today's olefin, and the direct-air-capture route costs $4.59/kg at mid.

## 7. Best combos per track (C least → P best), with mid numbers against oil

**Track A — fuel and storage**

- **C:** Na-ion daily + iron-air multi-day site pack (PUBLIC stores, the routing) + residue/garbage biofuels for what must burn; garbage plastic kept as plastic. Mid: storage delivers power for about $0.08/kWh (sodium-ion), against $0.259/kWh for diesel-genset fuel. The two-store pack uses zero oil at 1.193x the cost of LFP plus diesel backup.
- **M:** C + Syldrun flex electrolysis + spider-printed island/site e-fuel plant using biogenic CO2 from the garbage loop + waste-heat recapture into the heat store. Mid: e-diesel costs $1.543/L, 2.057x fossil diesel (down from $2.915/L on the public route), and Syldrun flex cuts hydrogen cost by 11.4%.
- **P:** M + HelioMesh surplus power to e-fuel (counsel-gated; existing sim imp_array_efuel_309) + full stores/cross-feed; Sun ring far future only (no number). Mid: the HelioMesh surplus covers about 4.8% of US diesel as e-fuel (existing sim).

**Track B — making things**

- **C:** spider garbage loop: collect + sort at pickup + deliver on backhaul to existing recyclers; RAP/bio-binder roads; used-oil to re-refiners. Mid: net +$158 per tonne, and garbage plastic kept as plastic meets about 13.6% of US resin demand. Asphalt and lubricants together cover about 6.3% of non-fuel fossil use.
- **M:** C + on-site wash-shred-pellet and small pyrolysis sections (carrier #324), pellets feed spider printers; digester CO2 captured. Mid: about 12.2x fewer volume-trips, and 4.75 Mt/yr of biogenic CO2 delivered.
- **P:** M + e-methanol-to-olefins hub fed by garbage-loop CO2 and the solar plant (HelioMesh surplus where counsel clears it), spider-printed plant shell. Mid: plastic building blocks cost $2.86/kg, about 4.08x today's oil/gas-based price, or about $0.05 more for a 25 g bottle.

## 8. What is the vs PUBLIC (where the pieces improve, combine with, or reinvent the public methods)

| Public method (PUBLIC) | What the pieces add | Tag |
|---|---|---|
| Sodium-ion / iron-air cells | Syldrun hour-by-hour routing between the two stores, the stores and cross-feed loop (#26/#86), and iron-air loss heat sent to the heat store (#8/#106/#119). The reserved materials (#312–#314) could be tested as electrode or conductor candidates; they are named only and need measurement. | the-combo-on-PUBLIC |
| E-fuels (power-to-liquids) | Biogenic CO2 from the garbage loop instead of direct air capture, the spider-printed plant shell (#305/#301, #174), the island/site plant (#79), Syldrun flex (#82, HSYLCTL1), and waste-heat recapture. | the-combo-on-PUBLIC |
| Biodiesel / HVO / residue biofuels | Spiders collect residues, used cooking oil and grease on backhaul, so the feed is waste, not food crops. | the-combo-on-PUBLIC |
| Mechanical and chemical plastic recycling | **The spider garbage loop:** collect while already working, sort at pickup, process on site, deliver by carrier #324, and feed pellets back to the spider printers. | **the** (on PUBLIC unit steps) |
| Anaerobic digestion / CO2-to-chemicals | The loop supplies the digesters and hands their concentrated CO2 to the e-methanol/e-fuel plant. | the-combo-on-PUBLIC |
| Recycled asphalt / re-refined oil | Spider in-place road recycling, and used-oil collection on backhaul. | the-combo-on-PUBLIC |
| Aluminium-water / Al-air | The #77/#78 packs, kept only for rafts, islands and off-spec scrap. | the (niche; FAIL as general fuel) |
| Ice thermal storage | The Pykrete/cold-core build (#2/#7/#34) and Syldrun timing, for processing-section cooling. | the-combo-on-PUBLIC (small) |
| Space solar power | HelioMesh Prime (#322) and the Sun ring (#323). The owner posted HelioMesh publicly on Sep 26, so counsel should check it first. | the (counsel-gated) |

Plainly: the chemistry and the cells stay PUBLIC. What can be the are the **systems around them**: the garbage loop, the CO2 hand-off, the spider-built plants, the Syldrun routing and the recapture loops. Nothing here reinvents a cell chemistry or a catalyst, and no number is claimed for the reserved materials.

## 9. New sealed choices #180–#190 (optional ideas, NOT picked)


These are open choices, so no headline above depends on them as the. Where a C/M/P line uses one, it is marked by its sim name.

## 10. Filing candidates vs trade secret (PPA-19 draft at ppa-19-packet-2026-11-27/ was NOT modified)

PPA-19 is now 40 pages (18-page description, 7 pages of claims, 15 drawings), leaving about 55–60 pages before the 100-sheet limit at $65. Nothing in it covers a garbage-feedstock loop; it only mentions waste heat.

| Candidate | Est. pages | Worth filing? | Prior-art flags |
|---|---|---|---|
| Spider-fleet waste-feedstock loop: collect on backhaul, sort at pickup, process on site, deliver by carrier, close the loop to the spider printers, hand off CO2 (base idea ; detail from #180–#184 and #189 if picked) | 5–8 pages + 3 drawings (~8–11 sheets) | **Yes, the best candidate.** It is the combination, and its value comes from the spider fleet already working. It could join PPA-19 if selection open the choices and asks for a revised draft, or go into a later provisional. | AI/NIR robotic sorting (AMP Robotics, TOMRA); containerized or mobile pyrolysis and recycling units; autonomous refuse-collection robots (e.g. Volvo ROAR 2015); reverse-logistics backhaul recycling; distributed recycling to 3D-print filament (Pearce et al.). The claims must be narrowed to the spider-fleet combination. |
| Garbage-loop biogenic CO2 → e-fuel / e-methanol with a spider-printed plant (#183) | 2–4 pages, best as a dependent section under the loop | Maybe, as a dependent detail only | Biogas-plant CO2 to methanol or methane (power-to-gas at digesters) is public. |
| Two-store site pack with Syldrun routing and loss-heat recapture (#186) | 2–3 pages | Weak; a rider at most | Hybrid storage energy-management systems and Li-ion plus iron-air pairing are already public. |
| Spider in-place road recycling and used-oil backhaul (#188/#189) | 1–2 pages, as a rider under the loop | Optional | In-place recycling trains (e.g. Wirtgen) and used-oil collection networks are public. |
| Syldrun flex-run rule for electrolyzers (#185) | — | No; keep as know-how | Dynamic electrolyzer operation is widely published. |
| Al scrap as fuel; plastic-to-fuel at national scale; ice for cryo-grinding | — | No (they tested badly) | — |

**Trade secret (named only):** sort-model thresholds and training data; settings for the on-site sections; any trial of the reserved materials (#312–#314) in sodium-ion or iron-air parts; the making and thinning recipes. **Grace periods:** and are private chat, not public. The HelioMesh post (Sep 26) still applies to the P tier. **counsel:** nothing was added to counsel/COUNSEL-DEC7-QUESTIONS.md in this run. If required the loop filed, the parent should add a prior-art question for it.

## 11. Process fixes made in this run

- **Shared words loader:** entries whose date text had parentheses were silently dropped. That covered and –, plus the newly logged, and one card answer was attached to the wrong message. A regex fallback was added (with a backup), and all are now loaded: 2,476 entries.
- **** was missing. It is now logged verbatim with an approximate time window, marked "logged late".
- **test_simlib.py:** `unittest.main` sat above class T27, so T27 never ran when the file was run as a script. The guard was moved to the end; 32 tests now run and pass.
- **Earlier run:** an improvement note was appended to RESULTS-.md (backup made first) saying that sortable plastic should be kept as plastic, with fuel only from the residue.

## 12. Checks

- Backups and checksums were taken at start and end. Filed packets (PPA-17, PPA-18, the filing packet and the filed tree of 275 files) are unchanged. The PPA-19 draft was read-only and its checksums still match. Files are mode 600, folders 700, umask 077.
- Library: 301 registered sims re-run, 301 OK, errors 0, missing 0. There are 16 new `_341` sims, all registered, and a new test, T28. **needs_sim = 0** for this run's items.
- The audit files are INCLUSION-MATRIX-.md, SIM-COVERAGE-.md, NO-MISSES-AUDIT-.md, SKIPPED-AND-LOW-RANKED-.md and SAFE-SUMMARY-.md. Combine data is in step4/, and the snapshot tarball is in this folder.
- Nothing was filed, sent, paid or published. .

---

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

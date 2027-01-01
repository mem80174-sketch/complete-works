# New fuel and best fuel/power combos for all the platforms (row #319)

PRIVATE. (America/Los_Angeles). Sole inventor the project, 100% the. Nothing filed, sent or paid. No claims or drawings yet (claims last). Sims are first-order public chemistry and physics, not proof; unknowns are marked **physical test needed**. Military pieces are SEALED and named only. Nuclear (#43, #294) is named only and ran in its own private run. No energetic-material recipes or synthesis routes anywhere.

Tiers are listed C, M, P and graded **C least, M middle, P best** ; the owner can make exceptions.

## The words (verbatim, logged first with a backup)


## 1. Added first (the pieces pulled in)

- **New row #319** (new fuel + best fuel/power for all). Picks #62–#72 marked PICKED = the in the sealed file, the #305 note and row #318. **Sealed line S-E** (military fuel and power, named only).
- **The pieces pulled in:** / fuel study (HENOPT1; diesel section 66.9 MWh mid, diesel hybrid 64.5 corrected); flameless engine, waste-heat reuse and stealth civilian side (#317, picks #59/#60); hybrid #59+#61 (hybrid 1,197 km mid; H2-only corrected to 1,185 km); stores #86; batteries #269; recapture #106/#119; cross-feed #26; solar/prism items (#33, #7/#81/#82); spidey #305 + sea raft #64 + space #318 (#65–#68); tsunami gates #316 (#55/#56); superlink #264; Syldrun HSYLCTL1 and #302 ask-first; materials §2 and the 43-item register (pointers only); all 65 picks; nuclear/fusion #43/#294 named only (private run).
- **8 new knobs:** HNFNEW1 (new fuel), HNFPWR1 (more power), HNFHEAT1 (less heat), HNFSHORT1 (short range land/carrier/island), HNFLONG1 (fuel for long range), HNFALL1 (combos for all), HNFOPT1 (options like spidey), SEAL-SE. **8 PUBLIC enablers** flagged for prior art: e-fuels, ammonia, LOHC, metal fuels, hydrides, SOFC/PEM, next batteries, dense cycloalkanes.

## 2. Step-4 combine (both ways, ALL the stuff)

- **Items:** 1,324 (all 319 master rows incl. new #319, 13 §2 materials, 43 register pointers, 752 knobs, 65 picks, HSYLCTL1, private pointers, 34 PUBLIC items).
- **Pairs:** 1,751,652 both ways; skipped **0**; 1,301,368 differ from their reverse. New knob pairs: 21,168.
- **Old pairs** changed by half a link or more: 26,398; revived 21,013; still low 286,611; physics-flagged 24,966 (never lifted); cycled back to the queue 17,517.
- **Verbatim inclusion audit:** 2,406 entries, day one (#0001) through; mean coverage 0.979; 43 flagged (the earlier 42 chat/link lines plus, which is personal chat with no invention). Rows in combine: 319/319.
- **Nuclear private run (conceptual, counts only):** 280,688 pairs both ways, skipped 0.

## 3. Tests and sims

- **New sims built and kept (STEP4-SIM-LIBRARY, `*_85`):** 14 — 13 PASS (most with limits), 1 SEALED (military, named only). Registered library sims now **136**, all re-run with 0 errors; library test suite OK (new test T7). Everything new was simmed before finishing .

## 4. New fuel: candidates ranked

Baseline: diesel 45.6 MJ/kg, 38.6 MJ/L; in a genset (40% mid) that is **15.52 MJ of work per kg** of fuel system and 13.12 MJ per litre. "Work" = system energy (tank counted) × converter efficiency. Heat = waste heat per kW delivered. IR index = waste heat per kW × the 3–5 µm share of emission at the reject temperature, vs a diesel genset (1.0). 3–5 µm share: 750 K 0.3237, 500 K 0.1488, 350 K 0.0332, 310 K 0.016.

| Rank | Candidate + converter | Material MJ/kg / MJ/L (× diesel) | Work MJ/kg (w/m/b) | Work vs diesel kg / L (mid) | Heat per kW vs diesel | IR index (mid) | Safety 1–5 | $/kWh work | TRL | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Dense e-cycloalkane (JP-10-class synthetic) + SOFC-GT — SOFC-gas turbine hybrid | 42.1 / 39.6 (0.92× / 1.03×) | 19.55/22.91/26.53 | 1.48× / 1.64× | 0.38× | 0.1516 | 4 | 0.6 | 4 | densest liquid per litre in the set; e-route TRL low |
| 2 | e-diesel + SOFC-GT hybrid — SOFC-gas turbine hybrid | 43.5 / 34.5 (0.95× / 0.89×) | 20.18/23.68/27.44 | 1.53× / 1.43× | 0.38× | 0.1516 | 4 | 0.48 | 5 | more work per kg than diesel genset |
| 3 | Diesel/HVO + SOFC (same fuel, flameless converter) — SOFC (reformer, fuel-flexible) | 45.6 / 38.6 (1.0× / 1.0×) | 18.25/22.12/25.42 | 1.43× / 1.43× | 0.5× | 0.2311 | 4 | 0.22 | 6 | reformer + SOFC; slow start, low kW/kg -> battery buffer |
| 4 | LNG / e-methane + SOFC — SOFC (reformer, fuel-flexible) | 50.0 / 22.2 (1.1× / 0.58×) | 13.75/18.52/23.25 | 1.19× / 0.67× | 0.5× | 0.2311 | 3 | 0.16 | 7 | boil-off; methane slip must be ~0 |
| 5 | Aluminium + seawater (water free at sea) — Al-water reactor + PEM + heat bottoming | 31.0 / 83.8 (0.68× / 2.17×) | 5.42/7.69/9.77 | 0.5× / 1.19× | 1.48× | 0.2044 | 4 | 0.7 | 4 | activation (Ga-In-type) needed; Al recycled by island solar smelter |
| 6 | Diesel (baseline) — ICE (diesel engine/genset) | 45.6 / 38.6 (1.0× / 1.0×) | 12.77/15.52/18.45 | 1.0× / 1.0× | 1.0× | 1.0 | 4 | 0.24 | 9 | baseline |
| 7 | e-diesel / e-kerosene (Fischer-Tropsch, drop-in) — ICE (diesel engine/genset) | 43.5 / 34.5 (0.95× / 0.89×) | 12.18/14.8/17.64 | 0.95× / 0.89× | 1.0× | 1.0 | 4 | 0.55 | 7 | from CO2 + green H2; drop-in |
| 8 | e-Methanol + SOFC — SOFC (reformer, fuel-flexible) | 19.9 / 15.8 (0.44× / 0.41×) | 7.95/9.63/11.1 | 0.62× / 0.58× | 0.5× | 0.2311 | 3 | 0.5 | 6 | toxic, but liquid at room temp |
| 9 | Liquid H2 + PEM (large tanks) — PEM fuel cell | 120.0 / 8.5 (2.63× / 0.22×) | 4.32/9.9/21.6 | 0.64× / 0.23× | 0.55× | 0.056 | 3 | 0.95 | 6 | system 8/15/30 wt%: only big tanks win per kg |
| 10 | LOHC (dibenzyltoluene) + SOFC heat-coupled — SOFC (reformer, fuel-flexible) | 7.4 / 6.8 (0.16× / 0.18×) | 3.15/3.82/4.4 | 0.25× / 0.27× | 0.5× | 0.2311 | 5 | 0.7 | 6 | diesel-like safe liquid; release heat ~27% of LHV paid from SOFC waste heat |
| 11 | Iron powder (burn/reduce cycle, stationary) — iron powder burner + steam (stationary) | 7.4 / 29.0 (0.16× / 0.75×) | 1.57/2.01/2.45 | 0.13× / 0.6× | 1.56× | 0.5028 | 5 | 0.3 | 5 | no CO2; recyclable with H2; bases/islands only |
| 12 | Metal hydride (MgH2-class) cassette + SOFC heat-coupled — SOFC (reformer, fuel-flexible) | 9.1 / 13.2 (0.2× / 0.34×) | 1.2/2.39/3.72 | 0.15× / 0.31× | 0.5× | 0.2311 | 5 | 0.9 | 5 | release heat ~31% of LHV; heavy = good counterweight |
| 13 | Ammonia cracker + PEM — PEM fuel cell | 18.6 / 11.5 (0.41× / 0.3×) | 5.04/7.15/8.94 | 0.46× / 0.34× | 0.55× | 0.056 | 2 | 0.55 | 6 | cracking ~13-15% of LHV as heat (counted) |
| 14 | Aluminium + carried water (land) — Al-water reactor + PEM + heat bottoming | 10.3 / 26.0 (0.23× / 0.67×) | 1.8/2.57/3.26 | 0.17× / 0.4× | 1.48× | 0.2044 | 4 | 0.7 | 4 | must carry 2 kg water per kg Al |
| 15 | Ammonia direct-SOFC — SOFC (reformer, fuel-flexible) | 18.6 / 11.5 (0.41× / 0.3×) | 5.6/7.41/9.24 | 0.48× / 0.35× | 0.5× | 0.2311 | 2 | 0.45 | 5 | toxic; NOx control; carbon-free |
| 16 | LFP battery pack — battery (discharge) | 0.5 / 1.0 (0.01× / 0.03×) | 0.4/0.47/0.56 | 0.03× / 0.07× | 0.04× | 0.0021 | 5 | 0.25 | 9 | safe, long life |
| 17 | Solid-state Li-metal pack (early) — battery (discharge) | 1.25 / 2.9 (0.03× / 0.08×) | 0.92/1.17/1.39 | 0.08× / 0.21× | 0.04× | 0.0021 | 4 | 0.4 | 6 | early production |
| 18 | Ammonia borane (solid H2, concept) — PEM fuel cell | 23.5 / 18.3 (0.52× / 0.47×) | 3.24/5.94/8.64 | 0.38× / 0.35× | 0.55× | 0.056 | 3 | 2.5 | 3 | regeneration off-board hard; concept/test only |
| 19 | H2 700 bar + PEM — PEM fuel cell | 120.0 / 4.8 (2.63× / 0.12×) | 2.43/3.63/5.04 | 0.23× / 0.13× | 0.55× | 0.056 | 3 | 1.0 | 8 | 4.5/5.5/7 wt% system |
| 20 | Al-air cell, swap plates (mechanical recharge) — metal-air cell | 31.0 / 83.8 (0.68× / 2.17×) | 0.96/1.62/2.5 | 0.1× / 0.15× | 0.81× | 0.0595 | 3 | 0.8 | 5 | primary cell; plates swapped (#31 swap) |
| 21 | H2/O2 reactants (space, oxidizer carried) + PEM — PEM fuel cell | 13.4 / 4.0 (0.29× / 0.1×) | 2.43/3.69/4.8 | 0.24× / 0.1× | 0.55× | 0.056 | 3 | 2.0 | 8 | O2 counted; regenerative with solar |
| 22 | NMC battery pack — battery (discharge) | 0.75 / 1.5 (0.02× / 0.04×) | 0.6/0.7/0.86 | 0.05× / 0.11× | 0.04× | 0.0021 | 3 | 0.25 | 9 |  |
| 23 | Li-S pack (early) — battery (discharge) | 1.3 / 1.3 (0.03× / 0.03×) | 0.92/1.22/1.39 | 0.08× / 0.09× | 0.04× | 0.0021 | 3 | 0.4 | 5 | cycle life 100-500 today |
| 24 | Li-air pack (research) — battery (discharge) | 2.0 / 1.6 (0.04× / 0.04×) | 1.24/1.88/2.59 | 0.12× / 0.11× | 0.04× | 0.0021 | 2 | 1.0 | 3 | research; air-handling, cycle life |

Rank weights are assumptions (work/kg 3, work/L 2, low heat 2, safety 2, cost 1, scale 1, novelty 1). $/kWh are rough 2025–26 orders.

**Concept only (no recipes, no routes, not developed):**
- Boron powder: 58.9 MJ/kg, 137.8 MJ/L on paper; incomplete burn (oxide layer), flame; energetic-propulsion research domain. **CONCEPT ONLY - not developed, no routes**.
- Self-oxidizing energetic compounds (class): about 4-7 MJ/kg (generic public range) - LESS than diesel because they carry their own oxidizer; they only release faster. **EXCLUDED - no names, routes or recipes**.
- Strained cage hydrocarbons (class): paper densities above JP-10; costly; stability and safety unknown. **CONCEPT ONLY - physical test needed, no routes**.

**Recapture check (#106/#119, no over-unity):** SOFC waste heat pays the hydrogen release heat. LOHC needs 27% of LHV, 30% available mid, covered 100% (net efficiency 0.57); MgH2 needs 31% of LHV, 30% available mid, covered 97% (net efficiency 0.565); NH3 crack needs 14% of LHV, 30% available mid, covered 100% (net efficiency 0.57). Covered never exceeds the waste heat that exists.

### Honest verdict

- **No chemical "new fuel" greatly beats hydrocarbons once tanks count.** Hydrogen (120 MJ/kg) and methane (50) beat diesel per kg only as bare fuel; with tanks only big liquid-hydrogen tanks win per kg (best case), and they lose 4–5× per litre. Only metals beat diesel per litre (aluminium 83.8 MJ/L, iron, boron), and they are heavy, need water or air, and must be recycled.
- **"More power AND less heat" is won by a better converter on a dense liquid fuel, not by a new molecule.** Winners on both: Diesel/HVO + SOFC (same fuel, flameless converter), Dense e-cycloalkane (JP-10-class synthetic) + SOFC-GT, e-diesel + SOFC-GT hybrid, LNG / e-methane + SOFC. Per litre too: Diesel/HVO + SOFC (same fuel, flameless converter), Dense e-cycloalkane (JP-10-class synthetic) + SOFC-GT, e-diesel + SOFC-GT hybrid. They give about 1.4–1.5× the work per kg of a diesel genset with about 0.38–0.5× the waste heat per kW, no flame, and an IR index of about 0.15–0.23.
- **The best "new fuel" for the owner:** a dense synthetic e-cycloalkane (JP-10-class, made from CO2 + green hydrogen on the island/solar plants) burned flamelessly in an SOFC-gas-turbine hybrid: 42.1 MJ/kg, 39.6 MJ/L (1.03× diesel per litre), about 1.48× diesel-genset work per kg and 1.64× per litre. The molecule class is public; the angle is the combination (plant + converter + stores + Syldrun + platforms). e-route and SOFC-GT on this fuel: **physical test needed**.
- **Batteries and PEM fuel cells win on heat** (IR index about 0.002–0.06) but lose on energy (3–25% of diesel work per kg). That is why "the best engines are short range uses", as noted.
- **Energetic compounds lose:** they carry their own oxidizer, so they hold less energy than diesel (about 4–7 MJ/kg); they only release it faster. Excluded.
- SOFCs are heavy (0.05–0.3 kW/kg) and slow to change load, so they always need a battery buffer and do not fit small aircraft.

## 5. Best fuel and power combos for every platform (C least → P best)

### Short range (land, carrier deck/port, island, base)

| Platform | C (least) | M (middle) | P (best) |
|---|---|---|---|
| Spidey land section (#305) | diesel/HVO genset + LFP buffer, grid/MCS: **66.9 MWh**/section mid (scale) | multi-fuel SOFC + LFP/LTO buffer: **91.1 MWh**, 0.5× heat/kW (military deltas S-E1 sealed) | e-diesel/HVO + SOFC-GT + LFP/Na-ion buffer + hydride counterweight (#76) + fold-out solar + recapture: **94.7 MWh**, 0.38× heat/kW, no flame |
| Spidey sea version / hex raft (#64) | HVO genset + LFP, shore charge | diesel/HVO + SOFC + Al-seawater backup (S-E6 sealed) | e-diesel + SOFC-GT + **Al + seawater pellets** (1.19× diesel work per litre) + solar deck |
| Tsunami gates (#316, pick #55) | LFP + solar trickle (78.5% left after a year with no trickle) | hydraulic N2 accumulator + LFP (94.2%) | accumulator + hydride/PEM backup + solar/wave trickle (~98.8%), monthly self-check (#56) |
| Drones (25 kg) | NMC: **29.0 min** hover | solid-state: **48.3 min** | Li-S **50.2 min** or 700 bar H2 + PEM **64.5 min** (Li-air research 77.3 min) |
| Cars / city vehicles (500 kg pack) | LFP **384 km** | NMC **572 km** | solid-state **956 km** (early) |
| #59/#61 craft, short hops | NMC battery only **322 km** | solid-state **559 km** | Li-S **610 km** (Li-air research 932 km) |
| Island (10 MW avg) | 62.5 MWp solar (~104.2 ha) + 120 MWh LFP + diesel/HVO backup | + long store 2400 MWh (iron powder ~4,299 t or iron-air) + wind | + local e-fuel plant (~56 m² PV per t/yr) + e-methanol (~897 t) or LOHC (~2,262 t) long store + Al recycling smelter + SOFC CHP |
| Land base | grid + LFP + HVO genset | solar + LFP + multi-fuel SOFC, grid-independent (S-E2 sealed) | solar + LFP + LOHC store heat-coupled to SOFC CHP + e-fuel plant + Syldrun fuel router (#82) |
| Carrier deck / ship in port | shore power + LFP | shore power + LFP + SOFC hotel load | shore power + LFP + SOFC-GT, zero idle exhaust |

### Long range (open road, sea, air, space)

| Platform | C (least) | M (middle) | P (best) |
|---|---|---|---|
| Long-haul trucks (4 t energy store) | diesel/HVO **13,796 km** (batteries only 418–622 km) | LNG/e-methane + SOFC **16,462 km** | diesel/HVO/e-diesel + SOFC + battery buffer **19,662 km** |
| Ships / carrier at sea (60 MW, 30 days, 43,200 MWh) | diesel genset: 10,021 t fuel (LNG + SOFC is the cheapest option: 0.84× mass, 1.49× volume) | diesel/HVO + SOFC: ~0.70× mass; military carrier propulsion nuclear **named only**, S-E4 sealed | e-diesel / dense e-fuel + SOFC-GT: **0.66× mass, 0.7× volume** + Al + seawater reserve (0.84× volume) |
| #59/#61 craft (2 t), long legs | 700 bar H2 + NMC buffer **1,197 km** mid | 700 bar H2 + Li-S buffer **1,306 km** | LH2 15 wt% + Li-S buffer **3,521 km** (physical test needed; burning fuel 4,484 km, with flame) |
| Space version (#318), 20 kW | solar + Li-ion (LEO eclipse ~60 kg battery) | solar + Li-ion + regenerative fuel cell (S-D3 sealed) | solar + regenerative H2/O2 fuel cell using the #65 shield water: **~10.1 t vs ~35.4 t Li-ion** for a 354 h lunar night (~47% of the shield water as working fluid); electric cruise + small chemical stage (#68); nuclear named only |
| Sea raft transit | HVO genset + LFP | diesel/HVO + SOFC | e-diesel + SOFC-GT + Al-seawater range reserve |

- **Short range → electric** (batteries, PEM fuel cells, swap packs, solar): least heat, simplest. **Long range → dense liquid fuel** (HVO / e-diesel / dense e-fuel), best in a flameless SOFC or SOFC-GT with a battery buffer. That matches what noted: "the best engines are short range uses ... Fuel is still long".
- Every combo keeps two sources so Syldrun can reroute if one fails , and waste heat goes to the #106 loops, #60 reuse and #72 climate packs (recapture rule, no over-unity).

## 6. Military: sealed, file-ready (named only here)

- **SEALED LINE S-E** (new): S-E1 single-fuel multi-fuel SOFC energy section; S-E2 forward-base / island fuel-and-power kit; S-E3 low-heat power module (name only); S-E4 ship / carrier hybrid power (carrier propulsion nuclear named only); S-E5 fuel-choice router and hardened power control; S-E6 aluminium + seawater power for sea/amphibious units. File-ready packet skeleton (spec, drawings list, tests, claim-concept outline; claims last) is in `sealed/` only. Kept out of filings unless decision open (,  release rule).
- counsel, Dec 7: export and secrecy questions added for S-E and the civilian #319 pieces.

## 7. Physical tests needed (no invented numbers)

Dense e-cycloalkane synthesis yield and cost from CO2 + H2; SOFC and SOFC-GT running on that fuel and on HVO/e-diesel (reformer sulfur and coking, start-up time, load steps with a battery buffer, stack life); LOHC and MgH2 release driven by real SOFC exhaust heat; aluminium activation and Al(OH)3 recycling energy; Al-air plate swap cycle; small LH2 tank wt% for the #59 craft; Li-S and solid-state cycle life in drones and craft; hydride counterweight mass change; gate accumulator and hydride standby over 12 months; regenerative fuel cell using the shield water; island e-fuel plant output per m².

## 8. New sealed choices #73–#84 (optional ideas, NOT picked; the to accept or decline)

- **#73** "Better engine on dense fuel" energy section for spidey: diesel/HVO/e-diesel + flameless SOFC or SOFC-gas-turbine + LFP buffer — about 1.36-1.41x the work of a diesel-genset section (~91-95 MWh on the  scale vs 66.9), about half or less of the waste heat per kW, no flame.
- **#74** Dense e-cycloalkane (JP-10-class synthetic made from CO2 + green H2) as the long-range "new fuel": 42.1 MJ/kg, 39.6 MJ/L (1.03x diesel per litre); with SOFC-GT about 1.48x diesel-genset work per kg and 1.64x per litre (e-route TRL low; physical test needed).
- **#75** SOFC waste heat pays the release heat of an LOHC (about 27% of LHV, fully covered at mid) — a diesel-like safe liquid hydrogen store for bases, islands and ships (recapture rule; no over-unity).
- **#76** Metal-hydride cassettes as the spidey counterweight (picks #26/#30): about 11 MWh per section (model mid) and only ~3-8% lighter when empty.
- **#77** Aluminium + seawater hydrogen pellets for sea versions, the #64 hex raft and islands (water is free at sea): about 1.19x diesel work per litre (0.51x per kg); Al(OH)3 recycled by an island solar smelter.
- **#78** Swap-plate Al-air range pack (mechanical recharge via the pick #31 swap) for vehicles and boats: about 1.6 MJ/kg delivered mid (~2x an NMC pack), low-temperature heat.
- **#79** Island/base solar e-fuel plant (prism/solar items, #33): about 56 m2 of PV per tonne a year of e-diesel mid (~11% sunlight-to-fuel), so every platform is fuelled locally.
- **#80** LH2 tank for the #59+#61 craft: 10 wt% tank ~2,156 km, 15 wt% + Li-S buffer ~3,521 km mid (vs 1,197 km baseline; burning fuel 4,484 km); small-tank wt% needs a physical test.
- **#81** Space long-night power: regenerative H2/O2 fuel cell that uses the #65 shield corner-tank water as its reactant store (~10 t vs ~35 t of Li-ion for 20 kW over a 354 h lunar night; uses ~47% of the 7-hex shield water as working fluid; physical test needed).
- **#82** Syldrun fuel-choice router: per mission picks the carrier + converter mix (short range battery/fuel cell, long range dense liquid + SOFC) and routes all waste heat to the #106 loops and #72 climate packs.
- **#83** Li-S / solid-state buffer packs for drones and the #59 craft climb buffer (25 kg drone hover ~29 -> ~50 min).
- **#84** Tsunami gate store (pick #55): hydraulic N2 accumulator plus a small hydride + PEM backup, keeping ~94-98% of the rise energy after a year with no trickle.

## 9. Checks

- Backups and checksums at the start and end (PPA-17, PPA-18 and filing packet SHA256 all OK; protected tree 124/124; claims v9–v11 unchanged). Filed packets untouched. Files 600, folders 700, umask 077.
- Inclusion matrix `INCLUSION-MATRIX-.md`, sim coverage `SIM-COVERAGE-.md`, skipped list `SKIPPED-AND-LOW-RANKED-.md`, no-misses audit `NO-MISSES-AUDIT-.md`, combine data in `step4/`, snapshot tarball in this folder.
- Nothing filed, sent, paid or published. PPA-19 stays on hold until it is full.

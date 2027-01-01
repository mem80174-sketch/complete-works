# See-through / low-heat craft  — add, step-4 combine, sims and worth-it

PRIVATE. (America/Los_Angeles). Sole inventor the project, 100% the. Nothing filed, sent or paid. No claims, no drawings. Sims are first-order public physics, not proof; unknowns are needs_sim or OPEN. Military pieces are SEALED and named only (line S-C). No countermeasure designs are written anywhere.

## The words (verbatim, logged with a backup first)


## 1. Added first (the pieces pulled in)

- **New master row #317** (open, civilian side): see-through + low-heat craft and adaptive skins. Military pieces go to sealed line **S-C** (named only) and the trade-secrets pointer file; marked keep-out-of-filings.
- **The existing pieces pulled in:** prism optical stack #7; angle tuning #19; diffraction #78; per-surface prism coatings #81; multiple prisms #82; reflective coatings everywhere #97; cameras #111; pixels anywhere #112 and changing/spreading pixels #113; recapture rule #119; waste-heat harvest #106; stores that fund the loop #86; batteries of every type #269; new structures/materials #274; eye-like sensing #285; through-pass health check #292; radiative-cooling film; §2 materials and the 43-item register (secret recipes as pointers only); the / fuel and energy study (HENOPT1); redundancy and Syldrun reroute; Syldrun control layer HSYLCTL1; picks #1–#27, #29–#33, #40–#52.
- **9 new the knobs:** HSTL317, HSTLCLR1 (see-thru), HSTLPRISM1 (prism tech), HSTLCAM1 (cams that project), HSTLENG1 (engine without burning fuel), HSTLHEAT1 (heat gone or mostly), SEAL-SC (sealed pointer), HTIERSEC1 , HTIERGRADE1 .

## 2. Step-4 combine (both ways, ALL the stuff)

- **Items:** 1,270 (all 317 master rows incl. #316 and new #317, 13 §2 materials, 43 register pointers, 752 knobs, 45 picks, HSYLCTL1, private pointers, 26 PUBLIC items).
- **Pairs:** 1,611,630 both ways; skipped **0**; 1,194,452 pairs differ from their reverse (both directions really scored). New – knob pairs: 20,304.
- **Old pairs** changed by half a link or more: 25,191; revived 19,941; still low 287,683; physics-flagged 23,940 (never lifted); cycled back to the queue 16,142.
- **Verbatim inclusion audit:** 2,395 entries, day one (#0001) through; mean coverage 0.979; 42 flagged (same chat/link lines as earlier runs; no invention gaps)., and each 1.0. Rows in combine: 317/317.
- **Nuclear private run (conceptual, counts only):** 269,240 pairs both ways, skipped 0.
- **Strongest links for the new pieces** (two-way score): eye-like sensing #285 (6.4), prism coatings #81 (5.2), recapture #119 (5.2), HSYLCTL1 (5.1), prism stack #7 (4.9), batteries #269 (4.8), pixels #113 (4.5). The C<M<P grading knob is a rule and links to nothing by design.

## 3. Sims and tests (9 new, built and kept in STEP4-SIM-LIBRARY)

Library now holds 105 registered sims; the full test suite (9 test groups, incl. the new T5) passes.

| Sim | Worst | Mid | Best | Unit | Verdict |
|---|---|---|---|---|---|
| transparent_airframe_74 | 1.33 | 1.33 | 0.79 | stiffness-matched panel mass vs aluminium (clear materials: heaviest / polycarbonate / lightest) | PARTIAL: see-through PANELS, canopies, floors and small drones PASS; a whole see-through primary airframe FAILS today: clear monolithic materials have ~0.03-0.12x Al toughness (K_IC); the clear glass-fibre composite reaches ~1.0x Al specific strength but ~0.6x toughness, ~75% light and haze; CFRP is still lighter (0.56x) |
| adaptive_skin_74 | 0.15 | 1.0 | 1.0 | brightness match to background (1 = matches) | PARTIAL: camera+display skins match only for limited viewer angles and dim/indoor/overcast scenes; bright daylight sky (5-10k nits) beats outdoor panels; prior art heavy |
| prism_route_74 | 0.582 | 0.782 | 0.953 | light passed around the blind spot (coated prisms/lenses + mirrors) | PARTIAL: prism/periscope routing (the #7/#81/#82/#97 coatings) passes 60-95% of light but only over a narrow paraxial field (public ray-optics cloak order: a few degrees); PASS for A-pillar / blind-spot / wildlife-blind views |
| flameless_ir_74 | 0.026 | 0.02 | 0.009 | excess radiant exitance per m2 vs hot exhaust (mid temps): fuel cell / motor / battery | PASS (civilian): flameless electric or fuel-cell drives run ~0.5-3% of the hot-surface radiance per m2; NOT zero - the heat is still there at low temperature and fuel cells reject MORE total heat (about 1 W heat per W power) through bigger radiators |
| waste_heat_74 | 0.0 | 63.2 | 101.9 | kW of waste heat reused (cabin/de-ice/battery warming) on a 200 kW fuel-cell+motor drive | PASS (civilian): Syldrun (HSYLCTL1) routes waste heat to cabin, de-ice and battery warming; reuse <= heat available (recapture rule) |
| electric_range_74 | 180 | 322 | 547 | km range, light electric aircraft (battery 30-40% of mass) | PARTIAL: flameless battery planes ~180-550 km (first order, before reserves) vs ~2,500-7,400 km first order burning fuel (~14x less at mid); H2 fuel cell ~800-2,800 km sits between; drones/short hops/trainers PASS, long range FAILS on battery |
| drone_endurance_74 | 12 | 21 | 35 | minutes hover, multirotor (quiet electric) | PASS: 20-35 min class; fixed-wing/hybrid VTOL several times longer; see-through PC shell adds ~5-15% mass (needs_sim) |
| redundancy_74 | 6.0e-06 | 1.5e-07 | 2.8e-09 | chance per flight-hour of losing 2+ motors (distributed electric propulsion; Syldrun reroutes power after 1 loss) | PASS: many small motors + Syldrun rerouting make a single motor loss survivable (redundancy rule) |
| ir_decoy_74 | not modelled | not modelled | not modelled | n/a | SEALED military-only (S-C3): concept named only; no sim, design or recipe by policy; counsel first |

**Clear materials vs airframe metals** (public handbook orders; plate mass is for equal stiffness):

| Material | Specific strength vs Al | Plate mass vs Al | Toughness K_IC (MPa·√m) | Light through | Note |
|---|---|---|---|---|---|
| Al 7075-T6 | 1.0 | 1.0 | 26 | 0.0 | baseline metal airframe |
| CFRP quasi-iso | 2.16 | 0.56 | 30 | 0.0 | baseline composite airframe |
| Polycarbonate | 0.3 | 1.33 | 3.0 | 0.88 | ductile; scratches; UV/craze; real canopy material |
| Stretched acrylic | 0.35 | 1.19 | 1.6 | 0.92 | airliner/fighter-class window material |
| Chem-strengthened glass | 0.56 | 0.88 | 0.8 | 0.91 | brittle; design stress far below lab flex strength |
| Sapphire / transp. alumina | 0.56 | 0.84 | 2.5 | 0.85 | very hard, heavy, costly; small sizes |
| ALON | 0.58 | 0.79 | 2.0 | 0.85 | transparent armor ceramic; costly; size-limited |
| MgAl spinel | 0.31 | 0.82 | 1.7 | 0.87 | transparent ceramic; size-limited |
| Glass-fibre/epoxy index-matched | 1.03 | 1.0 | 15 | 0.75 | transparent composite (lab/early commercial); haze at angle/temperature |

**Range by energy carrier, light aircraft, first order** (energy numbers from the  fuel study; before reserves; needs_sim for real airframes):

| Carrier | Worst km | Mid km | Best km | Flame? |
|---|---|---|---|---|
| Li-ion NMC pack | 180 | 322 | 547 | no |
| Solid-state (emerging) | 225 | 441 | 713 | no |
| H2 700 bar + fuel cell | 802 | 1,588 | 2,831 | no |
| Kerosene/diesel (burns, flame) | 2,475 | 4,484 | 7,378 | yes |
| HVO (drop-in, burns) | 2,537 | 4,597 | 7,564 | yes |

**Surface heat (excess radiance per m², public temperature orders):** jet-type hot exhaust/nozzle (public order) 15,785 W/m² mid; piston exhaust manifold 8,748 W/m² mid; PEM fuel-cell stack/exhaust 405 W/m² mid; electric motor housing 321 W/m² mid; battery pack 141 W/m² mid. A flameless drive cuts the per-m² glow to about 1–3% of a hot exhaust, but the heat does not disappear: fuel cells reject roughly as much heat as they make power (about 200 kW of heat on a 200 kW drive), through larger, cooler radiators. That is the honest version of "heat is gone or mostly".

## 4. Physics honesty

- **See-through airframes:** clear monolithic materials (polycarbonate, acrylic, glass, sapphire, ALON, spinel) have roughly 0.03–0.12× aluminium's toughness; ceramics are heavy and size-limited; polycarbonate is tough but soft and 1.3× the mass of aluminium for equal stiffness. A transparent glass-fibre composite gets ~1.0× aluminium specific strength but ~0.6× toughness, ~75% light and haze. CFRP stays lighter (0.56×). **Verdict:** whole clear primary airframe FAILS today; clear panels, canopies, floors and small drone shells PASS.
- **Camera/display skins:** they only look right from limited angles (one view direction serves about 0.2–7% of all directions unless a multi-view/light-field display is used), they lose to bright daylight sky (5–10k nits vs 1.5–5k nit panels), they cost ~240 W/m² at match, and lag shows as image error (0.2° mid). Heavy prior art. **Verdict:** PARTIAL; good for fixed-viewer civilian uses.
- **Prism routing:** the coated prisms/mirrors pass 58–95% of the light around a blind spot, but over a narrow field only (public ray-optics cloaks work over a few degrees). **Verdict:** PASS for A-pillars, corners and blinds.
- **Flameless engine:** see the heat table above. Batteries give ~14× less range than burning fuel at mid; H2 fuel cell sits between (~1,600 km mid). **Verdict:** PASS for drones, trainers, short hops, quiet urban craft; long range needs H2 or a hybrid.
- **Engine-area decoy device:** MILITARY-ONLY. Concept named only (S-C3). Not modelled, no design and no recipe, by policy.

## 5. Prior art to check (public examples from general knowledge; verify in the prior-art phase)

- Adaptive / optical camouflage: retro-reflective projection camouflage (Tachi lab, ~2003); BAE Adaptiv IR tiles (2011); Mercedes F-Cell "invisible car" LED stunt (2012); lenticular "Quantum Stealth" sheets (2019).
- See-through vehicle parts: Land Rover "transparent bonnet" (2014); camera/OLED see-through A-pillar concepts and patents (many automakers).
- Ray-optics cloaks: "Rochester cloak" four-lens design (2014).
- Transparent aircraft: Airbus transparent-cabin concept (2011); windowless display-cabin bizjet concepts; ALON/spinel transparent armour (commercial).
- Electric/flameless flight: certified electric trainer (Pipistrel Velis Electro, 2020); eVTOL makers; hydrogen fuel-cell flight demos (2020s).
- **What may be the:** the specific combination of the coated multi-prism routing (#81/#82/#97) with camera-display skins, through-pass health checks (#292) on clear panels, and Syldrun power/heat rerouting with waste-heat reuse on a flameless distributed drive. Novelty is OPEN until the prior-art search.

## 6. Worth-it verdicts per piece (tiers C → M → P; C least, P best)

| Piece | Civilian use | Commercial (C, least spec) | Military (M, mid) | Private (P, best spec) | Commercial value | Filing value | Risk | Worth it? |
|---|---|---|---|---|---|---|---|---|
| 1. Clear panels / canopies / floors (#317, HSTLCLR1) | tour aircraft, eVTOL floors, RV/vehicle roofs, drone shells | polycarbonate or acrylic panels, 0.3–1 m² | civilian twin only; military airframes = S-C4 SEALED | ALON/spinel or index-matched composite panels, 1–4 m², with #292 crack check | MEDIUM | MEDIUM (combo with #292 health check) | LOW–MED (certification) | **YES, civilian panels** |
| 2. Whole see-through airframe | none practical today | small clear-shell drone, 0.25–2 kg | S-C4 SEALED, keep out of filings | clear composite drone up to ~25 kg | LOW | LOW | HIGH (strength, toughness) | **NO as an airframe; YES as small drones only** |
| 3. Prism / periscope light routing (HSTLPRISM1) | A-pillar and corner see-through, wildlife and film blinds | 2–4 surface periscope kit | military concealment use = S-C1 SEALED | 8–12 surface coated multi-prism route with the #81 coatings | MEDIUM | MEDIUM (the coatings + routing) | LOW | **YES, civilian** |
| 4. Camera + display skin (HSTLCAM1) | vehicle blind spots, building facades hiding boxes/towers, wildlife blinds, film sets | single-view panel, 1–10 m², 1.5k nits | military cloaking = S-C1 SEALED, keep out of filings | multi-view/light-field panel, 10–100 m², 5k nits, Syldrun-timed | MEDIUM | LOW–MED (heavy prior art) | MED (export screening) | **YES, civilian only** |
| 5. Flameless engine (HSTLENG1) | quiet drones, trainers, urban air taxis, short hops | battery drone 0.25–25 kg, 20–35 min | civilian twin only; signature uses = S-C2 SEALED | H2 fuel cell + battery hybrid, 6–8 motors, ~1,600 km mid | HIGH market, crowded | MEDIUM (the Syldrun reroute + heat reuse) | LOW (civilian) | **YES, civilian** |
| 6. Heat gone or mostly (HSTLHEAT1) | cabin heat, de-icing, battery warming from waste heat | motor-heat reuse ~30% | military heat masking = S-C2 SEALED, keep out of filings | fuel-cell + motor heat reuse up to ~60%, PCM buffer 90–360 kg/h of motor heat | MEDIUM | MEDIUM | LOW civilian / HIGH military | **YES as heat reuse; masking SEALED** |
| 7. Engine-area decoy device | none | — | **MILITARY-ONLY, S-C3 SEALED, named only, no design** | — | n/a (keep secret) | **NONE: keep out of filings** | HIGH (ITAR, secrecy order) | **SKIP for now; sealed for the factory later** |
| 8. Distributed motors + Syldrun reroute  | drones, eVTOL, RV sections | 4 motors | civilian twin only | 8 motors + H2 extender | MEDIUM | MEDIUM | LOW | **YES** |

**Options and sizes (plenty, per  rule):** drones 0.25 / 2 / 25 kg; light aircraft 2-seat trainer / 4–6 seat air taxi / 9–19 seat commuter (battery, H2 fuel cell, or battery+H2 hybrid; HVO hybrid kept as a burning-fuel fallback); clear panels 0.3 / 1 / 4 m² in polycarbonate, acrylic, glass laminate, index-matched composite, ALON or spinel; display skins 1 / 10 / 100 m² single-view or multi-view; prism routes 2 / 4 / 8 / 12 surfaces, coated or uncoated; heat reuse 0 / 30 / 60%, with or without a PCM buffer.

## 7. Civilian-safe vs secret / skip

- **Civilian-safe (filing candidates after prior art):** clear panels with #292 health check; small clear-shell drones; prism/periscope blind-spot routing; camera-display skins for vehicles, buildings and blinds; flameless electric / fuel-cell distributed drive with Syldrun reroute; waste-heat reuse loop.
- **Keep secret, keep out of every filing (sealed S-C, named only):** S-C1 military cloaking/adaptive camouflage; S-C2 military heat-signature masking; S-C4 see-through military airframes. Release path: the factory later .
- **Skip (no work now):** S-C3 engine-area decoy device — military-only, concept named only, no design, no sim.
- **Export / secrecy flag:** signature reduction and IR countermeasures are typically ITAR (USML Cat. VIII/XIII-type) or EAR 600-series territory; even a civilian filing could draw a secrecy-order review (35 USC 181). Questions added to counsel's Dec 7 list. Civilian-only license terms per preference.

## 8. New sealed choices (optional ideas, NOT picked; the to accept or decline)

- **#57** See-through A-pillar / blind-spot kit for trucks, RVs and the #305 road sections (camera-display or coated-prism periscope).
- **#58** Clear floor/canopy panels for small eVTOLs, tour aircraft and drones with the #292 crack/health check run by Syldrun.
- **#59** Flameless distributed-electric drone/light aircraft: 6–8 motors, Syldrun reroute, H2 fuel-cell range extender.
- **#60** Waste-heat reuse loop on electric/fuel-cell aircraft (cabin, de-icing, battery warming; ~63 kW mid on a 200 kW drive).
- **#61** Camera-fed "show what's behind" display skins for buildings, utility boxes, blind corners, wildlife and film blinds.

## 9. Checks

- Backups and checksums at the start and end (PPA-17, PPA-18 and filing packet SHA256 all OK; protected tree 124/124; claims v9–v11 unchanged). Filed packets untouched. Files 600, folders 700.
- Inclusion matrix: `INCLUSION-MATRIX-.md`. Sim coverage: `SIM-COVERAGE-.md`. Combine data: `step4/`. Snapshot tarball in this folder.
- Nothing filed, sent, paid or published. PPA-19 stays on hold until it is full.

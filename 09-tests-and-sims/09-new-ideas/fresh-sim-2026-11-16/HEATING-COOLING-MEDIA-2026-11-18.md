# HEATING, COOLING, STORAGE AND TRANSPORT MEDIA — every form, every category — 18 Nov 2026 — PRIVATE

[Chat quote omitted]

Basis marks: **W** = your words, **D** = your draft files, **P** = your pick, **A** = assumption or published-range value. Property values are textbook or public-range numbers (marked H or A in the registry), not lab tests of yours.

## 1. What was covered

**Categories:** dusts and powders (26), minerals, rock, soil (23), organic, plant-derived (19), phase-change store (19), organic, other (synthetic or petro oils, polymers aside) (16), metals and alloys (15), ceramics (13), water and aqueous fluids (12), polymers (12), carbon and diamond (11), organic, animal-derived (11), salts and hydrates (11), volcanic (9), solar-related surfaces and absorbers (8), gases (7), composites and combos (6), glass and foam glass (6), vacuum (2).

**Forms:** powder (28), solid (27), liquid (24), phase-change (20), foam (13), gas (7), paste (4), gel (2). Combos: matrix + filler pastes and gels (32,130 formulations over 5 base fluids/oils, fillers, 6 shapes, sizes 0.05 to 30 um, fractions to 70 percent), nanofluids, slurries, foam-infiltrated phase-change stores, hybrid bond layers, and base-plus-additive mixes. Your named example, organic, is 46 organic materials (plant 19, animal 11, other 16) plus waxes and esters.

**Roles checked (11 slots):** top path (TOP-TIM), side wrap, bond fill, in-tower cavity, package loop, heat store, heat mover (thermosyphon), heater, cover, radiator surface, shell body. Manufacturing media (M01 to M14) are in section 9.

## 2. Known commercial art (said plainly)

| Area | What already exists | What it means for your pieces |
|---|---|---|
| Thermal pastes, greases, gels, pads | Commodity: filled silicone or oil pastes, 1 to 10 W/mK. Many vendors. | Your use as a tower-top layer is an application, not a new material. Recipes would be trade secret, not patent. |
| Phase-change materials | Paraffin, salt hydrates, sodium acetate packs are sold (hand warmers, building storage). | Sodium acetate foam stores are known art; your use inside a package for burst or reverse mode is the new part. |
| Liquid-metal TIM | Gallium alloys sold for PCs and the PS5. Attack Al, Cu; freeze at about -19 C; conduct electricity. | Ranked first for the top layer, but with cold-soak and chemistry flags. Contact limits it to about 3 mm2K/W anyway. |
| In-chip liquid cooling | TSMC IMC-Si (2.5 to 3.2 W/mm2 uniform with 40 C water, hot spots 14.6 W/mm2), Microsoft microfluidics (up to 3x cold plate), IBM interlayer cooling. | Your tower with water cavities matches the published density. Your edge is inside the tower and the whole system, not the idea of channels. |
| Refrigerant two-phase | Ammonia and propane thermosyphons and heat pipes are everyday HVAC and space hardware. | Boiling in micro-cavities is research. It is the ceiling path, with toxic or flammable fluid. |
| Insulation, aerogel, MLI, foam glass | All sold. | Used as cover and shell choices; your fibre-ice and foam-glass hull are PPA-2 and PPA-3. |
| PFAS fluids (R1233zd, HFE, FC-72) | Supply and rule risk (PFAS restrictions). | R1233zd stays a dielectric option; FC-72 and HFE dropped by the vapour cap anyway. |

Public anchors checked on the web this pass (safe searches, no claim text): sodium acetate trihydrate melts at 58 C with 264 kJ/kg (published practical range 218 to 264); [REDACTED media A] 16.5 W/mK, melts -19 C, attacks aluminium and copper; graphite foam 45 (in-plane) to 135 (through) W/mK at 0.5 g/cc; lunar regolith 0.0007 to 0.0015 W/mK at the surface and 0.01 to 0.015 below 3 cm; TSMC and Microsoft figures above. All matched the registry. One honest caveat: working sodium acetate heat is often 160 to 216 kJ/kg (phase separation), so treat the 506 J/cm3 store figure as an upper value (A).

## 3. Top path: the paste or metal between tower and lid

Model: filler in matrix (Lewis-Nielsen with a Kapitza interface loss, bounded by Hashin-Shtrikman and Wiener limits after fix F7). Bond-line thickness follows filler size. In-service offset 1.09 mm2K/W so liquid metal reads the saved 4.

| Rank (ground) | Formulation | Score | Resistance mm2K/W |
|---|---|---|---|
| 1 | [REDACTED media A]+sic bimodal sphere d3um phi0.6 | 0.715 | 3.31 |
| 2 | [REDACTED media A]+gnp flake d3um phi0.4 | 0.714 | 3.26 |
| 3 | [REDACTED media A]+aln bimodal sphere d3um phi0.6 | 0.714 | 3.3 |
| 4 | [REDACTED media A]+cnt fibre d3um phi0.3 | 0.713 | 3.26 |
| 5 | [REDACTED media A]+graphite flake d3um phi0.4 | 0.712 | 3.32 |
| 6 | beeswax+al sphere d3um phi0.6 | 0.71 | 6.59 |

**Findings.** (1) The floor is contact, about 3 mm2K/W, reached at filler size 1 to 3 um (Chart 8). Smaller fillers lose to the interface loss; bigger ones thicken the layer. (2) Diamond, SiC, AlN and graphene fillers in liquid metal all land within a few percent of each other. (3) Cheapest pastes: a chalk-in-polyethylene-glycol paste gives about 14 mm2K/W for under a dollar per kg; a tallow-and-MgO paste gives about 8 (organic, global supply). (4) Organic best: beeswax with diamond powder, about 6.5 mm2K/W, and soy ester with diamond powder, about 8, are the best plant and animal options; both cost far more than mineral fillers. (5) Permanent attach metals (sintered silver 2.2, tin-silver-copper solder 3.0) are listed apart from removable pastes (fix F4). (6) Cold-soak flags: liquid metal freezes at -19 C and pure gallium at 30 C, so a cold-start place needs the heat-on-demand pack (MC10).

Fix F3: gallium-alloy pastes with copper, silver, aluminium or zinc-oxide filler were removed (chemically wrong). Only inert fillers stay (SiC, AlN, BN, diamond, graphene, carbon).

## 4. Side wrap, bond fill, cavity fluid

**Side wrap.** | Rank | Wrap | Score | Side conductance W/K per tower |
|---|---|---|---|
| 1 | pgs 100 um | 0.894 | 6.0 |
| 2 | diamond 100 um | 0.848 | 6.0 |
| 3 | pgs 50 um | 0.756 | 4.0 |
| 4 | pitchfibre 100 um | 0.743 | 3.69 |
| 5 | diamond 50 um | 0.717 | 4.1 |

Sizing change from your draft (A): the saved model used 25 um of graphite sheet (side conductance about 2 W/K). A 50 to 100 um sheet gives 4 to 6 W/K. This is a sizing option for you; it does not change any claim.

**Bond fill.** Filling the gap between dies with a better-conducting film (silicon nitride, diamond-like film, copper pillars) helps only a little: the gain factor is 0.30 to 0.5 of the baseline gap resistance. Best today-maturity choice: Si3N4 film + Cu pillars 0%; near: Si3N4 film + Cu pillars 20%; ceiling: diamond-like film + Cu pillars 5%. Copper pillars take signal area (5 to 20 percent): a trade you decide.

**Cavity fluid (inside the tower).** Single-phase results (water-anchored micro-channel model, pump power capped at 10 W per tower):

| Fluid (single phase) | Cavity R mm2K/W | Top R mm2K/W | Pump W per cavity | Dielectric? | Range C |
|---|---|---|---|---|---|
| ammonia single-phase | 59.7 | 17.3 | 7.70 | N | -77 to 40 |
| water single-phase | 60.0 | 13.0 | 8.67 | N | 0 to 100 |
| seawater single-phase | 63.9 | 13.4 | 7.71 | N | -2 to 100 |
| egw single-phase | 110.0 | 20.3 | 9.08 | N | -37 to 110 |
| kformate single-phase | 122.5 | 15.9 | 3.09 | N | -45 to 100 |
| pgw single-phase | 138.2 | 23.6 | 6.17 | N | -34 to 110 |
| cacl2br single-phase | 144.6 | 17.0 | 2.57 | N | -48 to 100 |
| glycw single-phase | 149.8 | 23.6 | 5.14 | N | -23 to 100 |
| ethw single-phase | 155.8 | 19.5 | 2.76 | N | -25 to 78 |
| acetone single-phase | 159.4 | 36.7 | 6.22 | Y | -90 to 100 |

**Findings.** Water wins every single-phase test. Dielectric oils and fluids are 3 to 10 times worse in tiny channels (Chart 9). Nanofluids give no gain (all within 1 to 2 percent of water: the particle conductivity gain is cancelled by viscosity). Slurries (capsule PCM in water) only cut pump power. Water needs passivated walls (a thin oxide or polymer coat) to avoid corrosion; with that it is the near-term choice (class MB).

**Boiling fluids (the ceiling).** Boiling can reach the saved C4 and C5 cavity values (30 to 40 mm2K/W) only for fluids that can carry the vapour out. The vapour-flow cap (fix F6) is how fast vapour can leave a 150 um cavity at 50 m/s:

| Fluid | Heat per cavity W | Tower cap W (16 cavities) | Verdict |
|---|---|---|---|
| water | 6.4 | 116 | invalid in micro-cavity |
| ammonia | 595.9 | 10,725 | OK for ceiling |
| propane | 449.2 | 8,086 | OK for ceiling |
| r1233 | 101.5 | 1,826 | OK for ceiling |
| hfe | 20.4 | 368 | invalid in micro-cavity |
| methanol | 38.2 | 688 | invalid in micro-cavity |
| acetone | 32.0 | 575 | invalid in micro-cavity |
| co2 | - | 0 | invalid in micro-cavity |

**Water and CO2 boiling are impossible in 150 um cavities** (their vapour is too thin to carry the heat out; CO2 is also supercritical at 45 C). This corrects the earlier version, which used them. Only ammonia (toxic, supply global) and propane (flammable) carry past C5; R1233zd (a PFAS-class dielectric) stays below C5. Large pipes (your PPA-2 thermosyphon) are a different case: CO2 or ammonia work fine there.

## 5. Stacks: media put through the tower model

4,544 combinations (TIM x wrap x bond x fluid x every-die/every-2/every-4 cavities) through the saved tower model. Saved class ceilings for comparison, W per tower: C1 277.6, C2 425.3, C3 657.6, C3+ 952.7, C4 1254.3, C5 2870.9.

| Class built from media | Heat per tower W | Valid? | Notes |
|---|---|---|---|
| MA today (media-derived) | 364.9 | True | none (no top micro, no cavity); wrap graphite sheet 50 um |
| MA-lite today (cheap) | 251.7 | True | none (no top micro, no cavity); wrap Cu foil 100 um |
| MB near, water passivated | 1,123.2 | True | water 1ph (passivated walls); wrap graphite sheet 100 um (contact cap) |
| MB-d near, dielectric 1ph (R1233zd) | 524.8 | True | R1233zd 1ph (dielectric); wrap graphite sheet 100 um (contact cap) |
| MC-w ceiling, water 2ph | 0.0 | False | water 2ph mid; wrap graphite sheet 100 um (contact cap) |
| MC-d ceiling, CO2 2ph (dielectric) | 0.0 | False | CO2 2ph mid (dielectric); wrap graphite sheet 100 um (contact cap) |
| MC-r ceiling, R1233zd 2ph (dielectric) | 1,826.3 | capped | R1233zd 2ph mid (dielectric); wrap graphite sheet 100 um (contact cap) |
| MC-a ceiling, ammonia 2ph (toxic) | 4,207.4 | True | ammonia 2ph mid (toxic); wrap graphite sheet 100 um (contact cap) |
| MC-p ceiling, propane 2ph (flammable) | 3,159.0 | True | propane 2ph mid (flammable); wrap graphite sheet 100 um (contact cap) |

**Best builds (Pareto fronts):** today 367 W (saved C1 277.6: about +31 percent from the thicker graphite wrap alone, class MA); near 1,129 W with water (566 W dielectric-safe); ceiling 4,209 W with ammonia, 3,160 W with propane, above the saved C5 (2,871). Near-term note: the saved C4 (1,254 W) assumes a cavity value of 40 mm2K/W that only boiling reaches; single-phase water gives 60, so water reaches about 90 percent of C4 in tower watts (and 4 percent more package speed in the Gen-2 P line, because of the thicker wrap). The choice of paste inside these stacks barely matters, because the cavity sets the limit.

Two-phase sensitivity (published-range bands, A): r1233 low 1,863 W; r1233 mid 2,654 W; r1233 high 3,864 W; ammonia low 2,801 W; ammonia mid 4,207 W; ammonia high 6,813 W; propane low 2,032 W; propane mid 3,161 W; propane high 4,546 W. The ranking of fluids does not change with the band.

## 6. Package loop, heat mover, store, heater

**Loop fluid:** water (0.81); seawater (0.77); kformate (0.743); [REDACTED media A] (0.738). Water first; seawater free at sea sites but corrosive; potassium formate holds liquid to -45 C (the only one that survives a cold start; none survive -55 C). **Heat mover (thermosyphon):** by temperature band, ground: cold -10 C ammonia at -10 C (0.669); co2 at -10 C (0.628); warm 40 C water at 40 C (0.899); acetone at 40 C (0.737); hot 100 C water at 100 C (0.928).

**Heat store (45 to 85 C window):** ground naac pure (0.893); naac +graphite flake 5% (0.889); naac in al foam, porosity 0.92 (0.885); space steel pure (0.877); basalt pure (0.864); al2o3 pure (0.857). Sodium acetate trihydrate holds 506 J/cm3 over the window (A: practical 340 to 450 after phase separation), 3.7 times copper's 138 J/cm3, but it is slow (k 0.4) until it sits in foam or fins. Best fast-and-dense choice is it inside aluminium or graphite foam (porosity 0.92). Ice holds 9.2 times more than chilled water per cm3 for cold storage. Chart 10a.

**Heater (cold start, reverse mode):** zeolite (0.911); silicagel (0.796); soywax (0.769); water (0.756). Zeolite 13X holds 214 Wh/kg but needs a dry charge at 130 to 180 C; sodium acetate packs hold 97 Wh/kg and release on a click (supercooling). Chart 10b.

## 7. Cover, surface, shell, space

Cover on the ground: pir (0.623); cellulose (0.611); xps (0.607); pumice (0.601); in vacuum: mli (0.867); pumice (0.851); diatom (0.802); ash (0.797). Surface: osr (0.893); basaltdust (0.888); whitepaint (0.723) (an optical-solar-reflector surface at 1,106 W/m2 for a 45 C radiator). Shell: pir (0.815); xps (0.775); cellulose (0.772) (PIR reproduces your draft 13 kW leak; aerogel 9 kW). Moon, Mars, deep sea, dust and shock results are in the full report and in `work-redo-2026-11-18/results/gaps.json`.

## 8. Formulation families (recipe space, trade-secret options)

Recipes are implementation options held under NDA, not claims. Families the sweeps covered: (a) filled pastes (matrix: silicone, epoxy, mineral oil, PAO, silicone oil, PEG, tallow, beeswax, soy ester, liquid metal) with fillers al2o3, zno, mgo, aln, bn, sic, diampow, graphite, gnp, cnt, cu, ag and more; (b) gels and slurries (water or glycol with PCM capsules, hydrogel, mud: tested, rejected for dielectric use by fix F1); (c) phase-change stores with graphite flake or metal foam; (d) hybrid bond layers; (e) heat-on-demand packs (sodium acetate, [REDACTED media B], zeolite, silica gel, soy wax); (f) fibre-ice and foam-glass for PPA-2 and PPA-3.

## 9. Manufacturing media (M01 to M14)

| Code | Step | Medium | Role | Category | Where in your drafts |
|---|---|---|---|---|---|
| M01 | Wafer thinning and grinding | chilled deionised water plus slurry | cooling and lubrication | DUS WAT | Section 25; tower tiles |
| M02 | Hybrid bonding anneal | dry nitrogen or forming gas, 200 to 300 C oven | heating atmosphere | GAS | tile and tower bonding |
| M03 | Solder reflow | nitrogen oven, or vapour-phase fluorinated fluid at fixed boiling point | heating medium | GAS ORG-O | package assembly |
| M04 | Sintered silver bond | paste cured at 200 to 250 C under pressure | heating, then solid bond | MET | base to tile, side foil |
| M05 | Underfill and thermal-paste cure | oven or hot plate, 100 to 165 C | heating | POL COM | bond fill, TIM |
| M06 | Burn-in and thermal test | fluorinated or glycol thermal-fluid baths, -40 to 150 C | heating and cooling fluid | ORG-O WAT | claim 98 test and burn-in thermal control |
| M07 | Tile known-good sort | thermal chuck, chilled liquid | cooling | WAT | claim 96 tile test |
| M08 | Glass or ceramic carrier firing | kiln atmospheres; slow cool | heating atmosphere | CER GLS | claim 100 ceramic carrier |
| M09 | Liquid-metal TIM fill | glove-box dry argon or nitrogen | protective gas | GAS MET | top TIM |
| M10 | Foam-glass and fibre-ice making | blown glass cullet; frozen fibre slurry layers at -15 to -20 C | heating, cooling | GLS WAT ORG-P | PPA-2, PPA-3 drafts |
| M11 | PCM compounding | melt-blend above the melt point, then cool | heating | PCM ORG-A ORG-P | store media |
| M12 | Cryogenic or chilled test | liquid nitrogen vapour or chiller | cooling | GAS | cold-start screens |
| M13 | Laser weld and brazing | shield gas, water-cooled fixtures | cooling and gas | GAS WAT | PPA-3 panels; heat-sink brazing |
| M14 | Cement shell cure | steam or ambient wet cure | heating, water | CER WAT | PPA-2 pontoon shell |

Rule: pick the cleanest, cheapest medium that meets the step temperature. Nitrogen anneal (M02), dry argon for liquid metal (M09) and a chilled deionised water loop (M01, M07) are the three that matter for the tower line.

## 10. Choices for you (optional-found; not adopted)

| ID | Choice | Pieces |
|---|---|---|
| MC1 | Media-derived cooling classes: replace the assumed class numbers (top path, side wrap, bond fill, cavity) by values built from named media | CC HC |
| MC2 | Organic media line: plant- or animal-derived pastes, waxes, fats, esters and fibres as a named family (the 'organic' words) | ORG MA |
| MC3 | Natural-ester (plant oil) dielectric as the cavity or immersion coolant | ORG CL |
| MC4 | Liquid-metal cavity coolant moved by magnetohydrodynamic pumping (the magnet use 2), research grade | MG PU |
| MC5 | Phase-change pocket or store sized to the gating bursts (reverse mode store) | ST HR RS |
| MC6 | Regolith burial and regolith-fill cover for Moon modules | CL VOL |
| MC7 | Particle-damping powder cells and viscoelastic gel mounts for shock and seismic | MA SV |
| MC8 | Desiccant-sealed dry case rule for corrosion places | MA CL |
| MC9 | Oil-filled pressure-compensated case for deep sea | CL |
| MC10 | Heat-on-demand cold-start pack (supercooled hydrate or PCM) beside the self-heat path | HR ST |
| MC11 | Place packs (N3) now backed by a medium per place and role | CL |
| MC12 | Gap-place packs: Moon equator, Moon pole, Mars, Venus-not-a-target, corrosion, dust, deep sea, radiation, shock, cold start | CL |

Pick any in your own words and it becomes yours, logged word for word with the date. Counsel decides inventorship.

## 11. Risk flags

- Property values are public-range (H or A); no lab test of yours behind any number.
- Ammonia is toxic, propane is flammable: a sealed tower with ammonia or propane needs a hazard review and certification. Both are choices, not defaults.
- Liquid metal attacks aluminium and copper, is conductive, and freezes at -19 C.
- PFAS-class fluids (R1233zd, HFE, FC-72) have rule and supply risk.
- Safety rejects: NaK (reacts with water) and beryllia (toxic dust) are listed and excluded.
- Ground-up recipes stay trade secret under NDA. Military use stays generic and held for counsel. Export-control flags: high-end compute cooling and space radiators go to counsel.
- Quantum honesty: HoldGate and TwinPath are classical. No cooling result here makes them quantum.
- Fixes this pass: F1 to F8 (listed in the stringent check).

<!-- PASS3-BEGIN (keys, locks, clocks; added  18 Nov 2026) -->
## Pass 3 addendum: pumps, carriers and rotating exchange

[Chat quote omitted]

| Class | W per tower (cap = 10 W hydraulic) | pump eff 0.5 | pump eff 0.25 |
|---|---|---|---|
| MB near, water passivated | 1123 | 930 | 917 |
| MB-d near, dielectric 1ph (R1233zd) | 525 | 525 | 500 |

| Rotary carrier | Best gain vs held still | Best gain vs copper bar | Use |
|---|---|---|---|
| water | 1.01x | 1.00x | gap fluid |
| oil (PAO) | 1.00x | 1.00x | gap fluid |
| liquid metal | 1.27x | 1.09x | pocket carrier |
| sodium acetate PCM (pocket) | 1.00x | 1.00x | pocket carrier |
| air/gas (1 atm) | 1.00x | 1.00x | heat wheel gas |
| copper block pocket (solid) | 8.57x | 3.82x | pocket carrier |

Drag of a 30 mm disc at 3000 rpm, 10 µm gap: water 1.4 W, PAO oil 30 W, liquid metal 3.8 W, gas 0.03 W. Oil is a poor pump coolant at speed. Vacuum: no oil. Cold: oils thicken; use dry film or heat the bearing set. Details: `KEYS-LOCKS-CLOCKS-2026-11-18.md`.

<!-- PASS3-END -->

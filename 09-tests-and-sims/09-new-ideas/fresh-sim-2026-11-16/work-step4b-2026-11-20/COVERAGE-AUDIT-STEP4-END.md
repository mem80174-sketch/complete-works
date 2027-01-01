# COVERAGE AUDIT (the words record -> model knob or sim) re-run 9:3x PM PT Nov 19 2026 for on the FULL master

Parsed: Part A 1279, Part B 521, appended t-messages 934 (ids, card-answers, card-answers, card-answers, card-answers, card-answers, card-answers, card-answers, card-answers,). The earlier audit read Part A only; this one reads all three.

| Idea class | A | B | C | Status | Where covered |
|---|---|---|---|---|---|
| shapes | 22 | 19 | 61 | VSMS+step4 | SHP-1..6 first pass; s4_reverse R4 golden/hex layouts, R5 Murray; s4_film strip wraps |
| optical-lanes | 25 | 142 | 46 | AI-combine | mem/omtune/m knobs; families photon2, link2 |
| hbm-memory | 16 | 12 | 14 | AI-combine | mem tiers |
| base-ceramic | 9 | 9 | 3 | AI-combine | base knob |
| tower-heat-spread | 12 | 8 | 7 | AI-combine | tower variants W1-W3, M6 |
| coolant-fluids | 26 | 23 | 47 | group2 | M1-coolant |
| heat-store-battery | 4 | 2 | 0 | group2 | M2-heatstore, PPA-1 |
| insulation-cover | 23 | 15 | 18 | group2 | M3-cover |
| radiator-surface | 10 | 7 | 10 | group2 | M4-surface, PPA-5 |
| structure-hull | 30 | 15 | 27 | group2 | M5, PPA-2, PPA-3 |
| superconductor | 2 | 3 | 12 | group2 | M7 |
| freezer-chiller | 1 | 1 | 1 | AI-combine | fz knob |
| paste-newmedia | 14 | 11 | 18 | AI-combine | tim knob (TS-M01, TS-M08, hispaste) |
| quantum | 16 | 23 | 2 | family | qp/ql/qubit knobs, quantum families |
| brains-core | 49 | 52 | 42 | AI-combine | brains / core knobs |
| lock-keys | 88 | 46 | 80 | lock | lock stack |
| games-boards | 44 | 22 | 35 | lock | game-board layer |
| vacuum | 1 | 1 | 7 | step4 | s4_film vacuum wraps, s4_enable radiative vacuum (process chamber), R9 air-gap layer, s4_heatlight H1 (vacuum radiation limit) |
| sound-vibration | 12 | 8 | 5 | step4 | s4_incl_sims sound (thermoacoustic cooling vs Carnot, ultrasound streaming in the channels, vibration harvest); s4_flow E1 oscillator numerics |
| magnets | 8 | 7 | 12 | step4 | s4_incl_sims magnets (field-energy store vs battery, magnetocaloric, MHD pump, mu-metal shield) + s4_bas route 6 (magnetic carrier) + MAG-1..4 (VSMS) |
| gravity | 2 | 2 | 3 | step4 | s4_incl_sims gravity (pump-free thermosiphon, gravity store); s4_flow E1 pendulum (gravity as restoring force); s4_extra_sims spin ring (orbital build family) |
| gunpowder-explosions | 3 | 3 | 1 | excluded-safety | energy numbers recorded in s4_incl_sims explosives_cold; EXCLUDED from the design set for safety (MAG-4 flag); no sim of use |
| superfluids-ionization | 4 | 4 | 1 | step4 | s4_incl_sims superfluid_ion (He II transport, electrolysis / hydrogen store round trip, ion-wind cooling) |
| reverse-loop-pump | 10 | 11 | 28 | step4 | s4_flow E3/E5 slow-down recovery diverted to targets |
| animal-natural | 4 | 4 | 2 | group2 | material library (M1-M7 libraries) |
| place-climate | 9 | 7 | 6 | AI-combine | worst/mid/best cases and place families |
| original-six | 24 | 5 | 3 | group2 | PPA-1..6 |
| nuclear | 10 | 8 | 29 | nuclear | separate secure files |
| software-syldrun | 65 | 41 | 93 | software | Syldrun lane A |
| tiers-selling | 96 | 62 | 58 | no-sim | tier lists (not a physics sim) |
| legal-admin | 196 | 103 | 93 | no-sim | legal / admin |
| bible-apps | 30 | 5 | 22 | no-sim | apps |
| organic-molecule-shapes | 3 | 3 | 0 | V2 | NAT-1..3 (nautilus channel, heat-powered circulation, molecule / periodic-table layouts) |
| pulsing | 3 | 1 | 2 | step4 | s4_flow E1 pendulum/resonance, s4_reverse R2 pulsed monitors, s4_lockphase L1-L5 |
| chip-arithmetic-splits | 11 | 9 | 15 | software | swstack (overflow.py, rounding.py, memory.py; tests) + V2 CHIP-1..3 exerciser |
| eyeglass-test | 2 | 1 | 1 | AI-combine | phoropter search (eye_search) plus s4 phoropter tuning of security knobs |
| dmz-mesh-software | 8 | 9 | 1 | software | software lane (10-software-code: dmz, mesh) |
| vehicles-places | 9 | 6 | 2 | group2 | PPA place families and workload set |
| stronger-lighter | 1 | 0 | 0 | group2 | M5 / PPA-2 material search |
| method-instructions | 296 | 169 | 226 | no-sim | method instructions (handled by the combine / tier loops / legal rules) |
| restamp-software | 1 | 1 | 0 | software | swstack (restamp fixtures) |
| supply-chain-variants | 7 | 2 | 1 | step4 | s4_extra_sims supply-chain variants (US-only / allies / world: cost, availability, cost per good unit); market research stays separate |
| missed-common-materials | 2 | 2 | 0 | group2 | material libraries (M1-M7 and PPA lists) |
| gen-tiers | 3 | 2 | 0 | AI-combine | Gen-1 / Gen-2 tiers |
| derating-handicap | 1 | 1 | 0 | earlier-screen+ | tier-cap rechecks (final_audit) re-run in checks |
| ac-dc | 0 | 0 | 2 | step4 | s4_flow E2/E5 (DC distribution, phase/power factor, ripple) |
| pendulum-resonance | 0 | 0 | 2 | step4 | s4_flow E1/E5 pendulum exchange; E7 M2 resonance timing |
| staged-boost-slow | 5 | 1 | 18 | step4 | s4_flow E3/E5/E7 net balance, diversion, zero-added-input boosts |
| self-running | 1 | 0 | 2 | step4 | s4_flow self-run fraction and outside-energy cut with recovery share |
| catalog-release | 4 | 5 | 21 | no-sim | release order / catalogs: later, no sim (-) |
| film-wrap | 1 | 1 | 3 | step4 | s4_film strip/overlap wrap model; M3-cover item race |
| robot-arms-optimus | 1 | 1 | 1 | step4 | s4_bas route 2 (AI-printed arms) + part B; PPA-1 / PPA-6 families in s4_post / s4_flow |
| heat-reuse-energy | 3 | 3 | 11 | step4 | s4_flow E3/E5 (slow-down recovery, diversion), s4_heatlight (heat to power: thermoelectric, mechanical, TPV, thermionic, within Carnot) |
| obsidian-volcanic | 2 | 2 | 1 | step4 | s4_bas route 4 (obsidian blunts on BAs; diamond / cBN edges); volcanic / all materials in the combine material sets |
| magnet-field-energy | 2 | 2 | 1 | step4 | s4_bas route 6 (temporary magnetic carrier); MAG-1..4 (VSMS) for storing / converting fields; not a combine knob |
| weld-mesh-lock | 1 | 1 | 5 | step4 | s4_bas route 1 (joins: laser fuse, diffusion bond, braze, regrowth; seam resistance and arsenic) |
| bas-thin-film | 0 | 0 | 16 | step4 | s4_bas (routes 1-6, part B), s4_film, s4_enable |
| heat-as-light | 0 | 0 | 1 | step4 | s4_heatlight H1 (guided thermal light through coated channels, blackbody limit) and anti-Stokes cooling |
| prism-mats-enablers | 0 | 0 | 2 | step4 | s4_enable (the prism / optical work and materials as enablers across all concepts and inventions) |
| light-instead-of-wires | 1 | 1 | 1 | step4 | s4_enable B (optical data energy, power by light), s4_flow E6; prism optical memory in the combine |
| pulsed-instead-of-constant | 3 | 1 | 2 | step4 | s4_pulse (pulsing per medium: power, heating, cooling, magnets, lasers, fluids, data; BAs; 16 inventions) + stacked loop knobs pulsed_*; the pulsed laser #10 earlier (s4_enable pulsed HAZ, s4_reverse R2) |
| heat-powers-cooling | 2 | 2 | 1 | step4 | s4_pulse heat_driven_cooling (absorption / adsorption / thermoelectric chain, Carnot-checked) + knob heat_driven_cooling; s4_heatlight conversions |
| conduit-materials | 1 | 1 | 2 | step4 | s4_pulse conduit (13 fluids and gases incl. the new gel placeholder; capillary barrier in BAs stencils) + knob conduit_fluid; s4_channels |
| arsenic-recapture | 0 | 0 | 1 | step4 | s4_growth recapture (capture x reincorporation, stable-time extension, energy in the lost vapour) + furnace heat recovery; knob recapture |
| dilution-flux-growth | 0 | 0 | 1 | step4 | s4_growth dilution (flux / solution growth: boron solubility, temperature drop, growth-rate, energy); knob dilution_flux |
| dosed-injection | 0 | 0 | 2 | step4 | s4_growth dosing (reservoir temperature, window P_eq to cold-spot, pulsed valve) + feeding (steady vs intermittent); knobs dosed_overpressure, intermittent_feed |
| liquid-trap | 0 | 0 | 1 | step4 | s4_growth feeding (liquid trap vs open chamber) + knob liquid_trap; s4_vessel liquid cover and funnel |
| intermittent-feed | 0 | 0 | 1 | step4 | s4_growth feeding: intermittent sawtooth vs steady supply, film per arsenic fed |
| gap-fill-next-best | 0 | 0 | 1 | step4 | s4_fill (Bruggeman voids, grain boundaries, rough interface; 10 fillers; the methods) + knob gap_fill in s4_growth |
| larger-grains | 0 | 0 | 1 | step4 | s4_fill larger grain size and tile size vs boundary resistance |
| coated-channels-tree-vein | 1 | 1 | 1 | step4 | s4_channels (tree / vein / root / helix networks with coatings), s4_pulse conduit media |
| stencils-templates | 0 | 0 | 1 | step4 | s4_bas route 5 (stencils / templates), s4_fill methods (stencil push), s4_enable ceramic stencils |
| sim-tests-coverage | 0 | 0 | 4 | step4 | s4_simcov (SIM-COVERAGE table), s4_module_tests (tests for every step-4 sim), SIM-REGISTRY section 7, s4_loop.sh |
| vessel-shapes | 0 | 0 | 1 | step4 | s4_vessel vessels (tub, hole in the ground, lids, funnel head, reflux) |
| centrifugal | 0 | 0 | 1 | step4 | s4_vessel spin (centrifugal drift of bubbles and grains, pulsed spin with regeneration); earlier spinning ideas #0733 / #0738 / #0742 (s4_flow E1 oscillators) |
| centripetal-reverse | 0 | 0 | 1 | step4 | s4_vessel spin (inflow vortex, cyclone-style inward collection, counter-rotation) |
| multi-chamber | 0 | 0 | 1 | step4 | s4_vessel canals (staged multi-chamber transfer) + architectures |
| generic-designs | 0 | 0 | 1 | step4 | s4_vessel architectures: PUBLIC ampoule, multi-zone CVD, cluster tool, cascade reactor vs the |
| webs | 0 | 0 | 1 | step4 | s4_vessel webs (film pattern, radial / spiral channels, lattice scaffold, gas gutters) |
| canals-locks | 0 | 0 | 1 | step4 | s4_vessel canals (gated stages, side ponds, lock energy) + staged_paths for cooling / data / power; knob staged_levels in s4_stack_opt |
| names-equation | 1 | 1 | 0 | step4 | s4_extra_sims names equation (speed, ingenuity, uniqueness weights; first pass) |
| mold-ported-near-net | 0 | 0 | 1 | step4 | s4_mold (vapour / liquid / powder routes through N ports, placement coverage, mold materials and release, the shapes as molds, rebuild in place) |
| seed-crystal | 0 | 0 | 1 | step4 | s4_mold seeded: seed size, orientation, quality, growth rate vs defects, slicing and seed reuse |
| heatshield-space-note | 2 | 2 | 5 | step4 | NOTE kept : section 10 notes kept for later; space family (PPA-5 Sunreach) already in s4_flow / s4_enable / s4_heatlight; no heat-shield sim yet (carry-forward) |
| rocket-engine-track | 0 | 0 | 4 | step4 | s4_rocket (PUBLIC Raptor basics + nozzle / Bartz / regen / film / transpiration physics; throat, materials, system pairings, instability, coolants, fuels, parts, priorities, clog / wear); section 8f |
| engine-goal-cards | 0 | 0 | 3 | step4 | s4_rocket goals (six goals), fuels, priority, clog_wear; every option kept; filing decided after step 4 results |
| throat-wear-direction | 0 | 0 | 1 | step4 | s4_rocket neck_wear (how, where, direction, recession by channel option); section 8f |
| throat-ideas- | 0 | 0 | 1 | step4 | s4_rocket throat_modules 1-5; s4_allcombos; section 8g |
| suction | 0 | 0 | 1 | step4 | s4_rocket throat module 6; s4_allcombos; s4_vehicle; s4_spin |
| cycle-back-combos | 0 | 0 | 2 | step4 | cycle-in (s4_cycle_in, s4_allcombos, s4_vehicle, s4_spin) and appendix (section 8j) |
| vehicle-shape | 1 | 1 | 5 | step4 | s4_vehicle (bodies, fins, vents, umbrella, eggs); section 8h |
| spin-rotate | 0 | 0 | 2 | step4 | s4_spin (three phases, 26,352 combinations); section 8i |
| tests-demand | 0 | 0 | 2 | step4 | dedicated tests per addition; SIM-COVERAGE tonight table |
| shed-jacket-snake | 0 | 0 | 1 | step4 | s4_shed (jacket Pareto, snake features); section 8i2 |
| counter-agents-pulsed | 0 | 0 | 2 | step4 | s4_counter (counter agents, continuous vs pulsed vs controlled bursts); section 8i3 |
| syl-coord-preempt-laneshift | 0 | 0 | 1 | step4 | #169 HPREEMPT1 / #170 HLANESH1 public-property illustrations; Syldrun control-layer only |
| springs-or-coils-anywhere | 0 | 0 | 1 | step4 | #171 HSPRCOIL1 public-property illustrations |
| magnetic-pull-road-tilt | 0 | 0 | 1 | step4 | #172 HMAGSLIDE1 / HTILTLN1 public-property illustrations |
| apply-storefeed-levers-to-card1 | 0 | 0 | 1 | step4 | apply the store-feed levers to CARD1 as well; public-property illustrations on path and store-feed |
| store-feed-servers-waiters-windows | 0 | 0 | 1 | step4 | typo-accurate store-feed levers, already folded; public-property illustrations in the wrap |
| charged-pos-neg-lanes-marks | 0 | 0 | 1 | step4 | #173 HCHGLANE1 / HRDMARK1 public-property illustrations and combos |
| widen-outward-jam-shoulders | 0 | 0 | 1 | step4 | #174 HSHLDWID1 public-property illustrations and combos |
| include-all-sims-tests-step4 | 0 | 0 | 1 | step4 | process instruction, honored in full step4 |
| add-any-new-you-need | 0 | 0 | 1 | step4 | process instruction, honored in full step4 |
| run-step4-against-the-cards | 0 | 0 | 1 | step4 | explicit go; full step4 super-combine |
| giant-open-door-straight-feeders-fuse | 0 | 0 | 1 | step4 | #175 HGIANTDR1 / HOPENSIDE1 / HFUSEBX1 public-property illustrations |
| converter-or-meter-inner-paths-anywhere | 0 | 0 | 1 | step4 | #176 HCONVMTR1 / HMETER1 public-property illustrations |
| halfpipe-lanes-slight-decline-jam-widen-without-widening | 0 | 0 | 1 | step4 | #177 HHPPIPE1 public-property illustrations |
| other-ideas-change-neutral-to-pos-or-neg | 0 | 0 | 1 | step4 | #178 HNEUTCV1 public-property illustrations |
| tetris-puzzle-pieces-or-better-pattern | 0 | 0 | 1 | step4 | #179 HTETRIS1 / HPATTRN1 public-property illustrations |
| best-pulse-control-all-or-specific-areas | 0 | 0 | 1 | step4 | #180 HPULCTRL1 public-property illustrations |
| combine-existing-words-methods-to-improve-electronics | 0 | 0 | 2 | step4 | / #181 the direction public-property illustrations |
| emergency-bridge-or-offramp-loop-lanes | 0 | 0 | 1 | step4 | #182 HEMERLN1 public-property illustrations |
| side-circles-recirculate-instead-of-dump | 0 | 0 | 1 | step4 | #183 HSIDECRC1 public-property illustrations |
| noise-dampener | 0 | 0 | 1 | step4 | #184 HNOISDP1 public-property illustrations |
| timing-guard-pulse-spread-no-overlap | 0 | 0 | 1 | step4 | #185 HTIMGRD1 endpoint-electronics Q2 |
| need-better-serdes-cad-adc-or-combo | 0 | 0 | 1 | step4 | #186 direction/need endpoint-electronics Q1 |
| light-plus-slower-energy-method-sync | 0 | 0 | 1 | step4 | #187 HLTSYNC1 endpoint-electronics Q3 |
| modified-holdgates-at-clog-points | 0 | 0 | 1 | step4 | #188 HHGCLG1 endpoint-electronics Q3 |
| no-moving-parts-mats-nonstick-fluids-gel-paste | 0 | 0 | 1 | step4 | #189 HNOMOVE1 / HNSFLUID1 endpoint-electronics Q4/Q5/Q6 |
| reverse-prism-refocus-spread-and-angle-steer | 0 | 0 | 1 | step4 | #190 HREVPRISM1 endpoint-electronics Q2 as labeled |
| energy-per-bit-rightsizing-vs-fade | 0 | 0 | 1 | step4 | #191 HEBITRS1 endpoint-electronics Q5 as labeled |
| cards-specifically-for-last-gap-serdes-cad-adc | 0 | 0 | 1 | step4 | confirms #186 need; hint-free SerDes/DAC/ADC cards if the core gap remains after soft check |
| syldrun-plus-order-reorder-slot-vending-register-serdes | 0 | 0 | 1 | step4 | #192 HSERCOMB1 SerDes card S1/S5 as mapped |
| new-fiber-optic-cables-or-akin-bottleneck | 0 | 0 | 1 | step4 | #193 HFIBERND1 fiber / cable bottleneck direction |
| artillery-volley-machine-gun-on-throughput-or-serdes-dac-adc | 0 | 0 | 1 | step4 | #194 HVOLSER1 citing #76 HPL1 and #114 |
| adc-analog-weak-link-or-adc-minus-the-analog | 0 | 0 | 1 | step4 | #195 HADCDIR1 ADC direction / need |
| artillery-lob-bits-over-jams-while-others-clear | 0 | 0 | 1 | step4 | #196 HLOBJAM1 citing #164 HJAMHOP1 |
| combine-lob-with-all-the-rest-many-options | 0 | 0 | 1 | step4 | combine-all direction on #196 lob-over-jam with all other rows |
| how-much-left-for-a-new-serdes-invention | 0 | 0 | 1 | step4 | SerDes leftover tally, no hints |
| holdgate-principles-with-other-things-new-converter | 0 | 0 | 1 | step4 | #197 HHGCONV1 HoldGate-combined converter candidate |
| spectrum-analyzer-at-least-with-waves | 0 | 0 | 1 | step4 | #198 HSPECTAN1 F3 |
| mix-of-fiber-and-wire-cost-heat-bits | 0 | 0 | 1 | step4 | #199 HYBFWIRE1 F3 |
| larger-endpoints-wider-cable-narrows-less | 0 | 0 | 1 | step4 | #200 HWIDECAB1 F3 |
| prism-diamond-rifling-shapes-along-cable | 0 | 0 | 1 | step4 | #201 HRIFLCAB1 F3 |
| attract-or-pull-light-at-ends-or-joints | 0 | 0 | 1 | step4 | #202 HLITEPL1 F3 |
| steady-siphoning-joints-optional-frayed-ends | 0 | 0 | 1 | step4 | #203 HJOINTSIP1 F3 |
| silicon-or-pliable-bulletproof-glass-optics | 0 | 0 | 1 | step4 | #204 HSIPLOPT1 F3 |
| syldrun-on-adc-codes-resolution-enob-jitter-any-cards | 0 | 0 | 1 | step4 | #205 HSYLADC1 |
| lens-like-glasses-refocus-converter-inputs | 0 | 0 | 1 | step4 | #206 HLENSADC1 |
| larger-or-multiple-split-ports-keep-wider-cable | 0 | 0 | 1 | step4 | #207 HSPLITPT1 |
| larger-or-more-efficient-or-totally-new-converter | 0 | 0 | 1 | step4 | #208 HLARGCV1 #209 HNEWCV1 |
| heat-assisted-conversion-with-syldrun-divert | 0 | 0 | 1 | step4 | #210 HHEATCV1 |
| still-looking-for-the-conversion-core | 0 | 0 | 1 | step4 | still looking for the per-converter conversion-rate core |
| connector-retention-plastic-snap-metal-screw-combos | 0 | 0 | 1 | step4 | #211 HCONRET1 |
| replace-or-remove-analog-front-end | 0 | 0 | 1 | step4 | #212 HANALOG1 |
| c-shape-in-out-no-moving-parts | 0 | 0 | 1 | step4 | #213 HCSHAPE1 |
| the-cpu-core-used-in-serdes-dac-adc | 0 | 0 | 1 | step4 | #214 HCPU3IN1 |
| new-new-analog-waves-to-bits-from-other-rows | 0 | 0 | 1 | step4 | #215 HNEWANLG1 |
| prism-or-optics-or-lenses-converter-or-any-combo | 0 | 0 | 1 | step4 | #216 HPRISMCV1 |
| stationed-thin-pins-measure-and-send-right-amounts | 0 | 0 | 1 | step4 | #217 HTHINPIN1 |
| photodiodes-as-inputs-diodes-in-all-combos | 0 | 0 | 1 | step4 | #218 HDIODALL1 |
| outputs-reform-to-bits-or-normal-energy | 0 | 0 | 1 | step4 | #219 HREFORM1 |
| special-foam-and-or-gel-servicing-convertings | 0 | 0 | 1 | step4 | #220 HFOAMGEL1 |
| designated-type-entry-spots-filter-and-convert-remainder | 0 | 0 | 1 | step4 | #221 HTYPEENT1 |
| less-or-improved-analog-or-a-new-invention | 0 | 0 | 1 | step4 | #222 HLESSANL1 |
| converter-process-card-how-and-what-converts | 0 | 0 | 1 | step4 | converter process card request |
| syldrun-virtual-digital-cores-or-energy-offset-compensate-boost | 0 | 0 | 1 | step4 | #223 HVIRTBST1 |
| fade-capsule-serdes-dac-adc-distance-dependent-timing | 0 | 0 | 1 | step4 | #224 HCAPSULE1 |
| include-adc-in-the-combos | 0 | 0 | 1 | step4 | include ADC in capsule and virtual-boost combos |
| cshape-lined-with-diodes-and-other-places | 0 | 0 | 1 | step4 | #225 HCDLIN1 |
| fix-cards-for-mobile-reading | 0 | 0 | 1 | step4 | presentation request, not a mechanism row |
| tiny-house-wall-light-switches | 0 | 0 | 1 | step4 | #226 HTINYSW1 |
| filaments-anywhere-in-all-inventions | 0 | 0 | 1 | step4 | #227 HFILANY1 |
| piano-keys-and-attached-strings-for-better-analog | 0 | 0 | 1 | step4 | #228 HPIANO1 |
| fuse-box-with-buttons-not-switches | 0 | 0 | 1 | step4 | #229 HBTNBOX1 |
| sparkplug-and-igniter | 0 | 0 | 1 | step4 | #230 HSPARK1 |
| vehicle-mechanics-concepts-and-principles | 0 | 0 | 1 | step4 | #231 HVEHMEC1 |
| partial-patent-note-other-company-parts | 0 | 0 | 1 | step4 | claiming-strategy observation, not a mechanism row |
| radio-and-other-through-material-signals | 0 | 0 | 1 | step4 | #232 HRFTHRU1 |
| holdgate-on-green-card-steps | 0 | 0 | 1 | step4 | #233 HHGGREEN1 |
| holdgate-plus-value-assign-and-simple-conversions | 0 | 0 | 1 | step4 | #234 HHGVAL1 |
| prism-inside-holdgate-to-sample-measure-convert | 0 | 0 | 1 | step4 | #235 HHGPRISM1 |
| tiny-coating-to-facilitate-conversions | 0 | 0 | 1 | step4 | #236 HCOATCV1 |
| try-this-all-over | 0 | 0 | 1 | step4 | apply-all for #232-#236 |
| low-power-thru-signals-even-if-weaker | 0 | 0 | 1 | step4 | #237 HTHRULOW1 |
| single-part-all-in-one-housing-everything | 0 | 0 | 2 | step4 | / #237 vs #104 HCOOKIE1 |
| less-space-more-stuff-in-the-room | 0 | 0 | 1 | step4 | folded into #237 |
| more-non-moving-parts-possibly | 0 | 0 | 1 | step4 | folded into #237 |
| earlier-prism-thing-on-prior-x-account-claim-belief-only | 0 | 0 | 1 | step4 | claim/belief only, counsel list, not a unique mechanism row |
| does-adding-or-removing-electrons-cause-conversions | 0 | 0 | 1 | step4 | physics question, answered in report, not a unique mechanism row |
| core-of-solid-state-or-gel-or-paste | 0 | 0 | 1 | step4 | materials question, folded with #238 HNESTCR1 |
| nested-glass-prism-diamond-core-with-inner-best-shape-core | 0 | 0 | 1 | step4 | #238 HNESTCR1 |
| inner-core-fluid-or-gel-fill-bounce-diffraction-cooling | 0 | 0 | 1 | step4 | #238 HNESTCR1 |
| diodes-on-inner-or-outer-core-or-prisms | 0 | 0 | 1 | step4 | folded into #238 HNESTCR1 |
| leave-mosaic-in-the-vault-old-account-deleted | 0 | 0 | 1 | step4 | private vault only, not counsel list |
| run-as-all-inventions-secrets-ideas-vs-all | 0 | 0 | 1 | step4 | all-vs-all apply for #238 |
| run-all-things-against-all-things-new-may-help-older | 0 | 0 | 1 | step4 | widened all-vs-all for #238 |
| super-thin-anti-escape-coating-along-the-way | 0 | 0 | 1 | step4 | #239 HTHINESC1 |
| mats-always-include-all-substances | 0 | 0 | 1 | step4 | standing rule, not a unique mechanism row |
| insulation-or-foil-to-cook-heat-backwards | 0 | 0 | 1 | step4 | #240 HHEATFOIL1 |
| f5-silicon-optics | 0 | 0 | 1 | step4 | applies already-logged #204 HSIPLOPT1 to fiber-card F5, not a new unique row |
| full-super-combine-unless-not-needed | 0 | 0 | 1 | step4 | process instruction |
| prior-patents-drawings-claims-etcetera | 0 | 0 | 1 | step4 | downstream update instruction |
| c-m-p-and-max-profits-in-there-tiers | 0 | 0 | 1 | step4 |; the words: commercial, military, private, worst to best |
| tiny-radio-or-pass-thru-prime-at-optimal-distance | 0 | 0 | 1 | step4 | #241 HJOINTPR1 |
| pin-sends-prime-or-receives-boost-or-both | 0 | 0 | 1 | step4 | #241 |
| | 0 | 0 | 1 | step4 | #241 |
| | 0 | 0 | 1 | step4 | #242 HNEWFIB1 |
| silicon-only-short-fiber-better-long | 0 | 0 | 1 | step4 | #242 |
| wireless-and-or-light-lasers | 0 | 0 | 1 | step4 | #243 HNOCABLE1 |
| bounce-or-boost-them-to-help-distances | 0 | 0 | 1 | step4 | #243 |
| otherwise-no-cables | 0 | 0 | 1 | step4 | #243 |
| would-time-magnets-help-or-hurt | 0 | 0 | 1 | step4 | #244 #245 #246 timed magnets, three equal readings |
| | 0 | 0 | 1 | step4 | process instruction, equal weight, full sizes-and-shapes sweep |
| yes-timed-star-typo-fix | 0 | 0 | 1 | step4 | typo fix of time magnets to timed magnets, not a choice of one variant |
| i-was-just-correcting-my-typo | 0 | 0 | 1 | step4 | confirms was only a typo correction |
| timed-or-pulsed-magnets-reading | 0 | 0 | 0 | step4 | - #244 HTIMDMAG1 equal reading 1 |
| time-crystals-reading | 0 | 0 | 0 | step4 | - #245 HTIMCRYS1 equal reading 2 |
| magnets-near-electronics-or-copper-reading | 0 | 0 | 0 | step4 | - #246 HTIMNEAR1 equal reading 3 |
| starlink-and-other-sats-light-and-radio | 0 | 0 | 1 | step4 | folded into #243 HNOCABLE1; Starlink PUBLIC reference only |
| going-no-cable-should-be-good | 0 | 0 | 1 | step4 | #243 |
| makes-sure-its-mine-ofc | 0 | 0 | 1 | step4 | inventorship confirmation, not a new unique row |
| cellphones-as-well-combined-or-separately | 0 | 0 | 1 | step4 | folded into #243; Starlink Direct to Cell PUBLIC reference only |
| what-im-proposing-should-be-pretty-sweet | 0 | 0 | 1 | step4 | #243 |
| storecell-feed-or-silicon-core-or-convertor-or-combos | 0 | 0 | 1 | step4 | #247 HSILAPP1 |
| | 0 | 0 | 1 | step4 | |
| measure-n-loss-pin-parascope-360 | 0 | 0 | 1 | step4 | #248 HPINPER1 |
| connect-straight-thru-to-the-rack | 0 | 0 | 1 | step4 | #249 HTHRURACK1 |
| | 0 | 0 | 1 | step4 | #250 HRFCVCORE1 |
| ionizing-to-give-and-knock-off-electrons | 0 | 0 | 1 | step4 | #251 HIONCV1 |
| all-combos-in-step4- | 0 | 0 | 1 | step4 | |
| | 0 | 0 | 1 | step4 | process, no new unique row |
| having-two-may-bother-ppl | 0 | 0 | 1 | step4 | process, no new unique row |
| | 0 | 0 | 1 | step4 | process, no new unique row |
| everything-or-provisional-patent-only-things | 0 | 0 | 1 | step4 | process, no new unique row |
| isnt-bad-to-show-things-without-provisionals | 0 | 0 | 1 | step4 | process, no new unique row |
| buyers-sellers-catalog-and-royalties | 0 | 0 | 1 | step4 | process, no new unique row |
| semi-core-that-can-ionize | 0 | 0 | 1 | step4 | #252 HSEMISTK1 |
| material-i-forget-that-weakened-noise | 0 | 0 | 1 | step4 | #252; closest already-logged match #184, also tested #24 #0735 |
| solid-straight-to-rack | 0 | 0 | 1 | step4 | #252 pulls #249 |
| | 0 | 0 | 1 | step4 | #252 pulls #210 |
| plus-radio-waves | 0 | 0 | 1 | step4 | added to #252; pulls #250 and #232-237, tested with and without |
| bits-per-step-capsule-dots | 0 | 0 | 1 | step4 | #253 HCAPBPS1 pulls #224 and #38 |
| which-numbers-in-the-cards-need-complete | 0 | 0 | 1 | step4 | open-card checklist request, not a unique mechanism row |
| however-theyre-numbered-answer-when-finished | 0 | 0 | 1 | step4 | |
| syldrun-best-cuda-not-just-best-protection | 0 | 0 | 1 | step4 | logged typo-accurately; question about remaining needs; not a unique mechanism row in the - pass |
| brilliant-idea-in-shower-help-elsewhere-too | 0 | 0 | 1 | step4 | #257 HCAPDEGJ1 |
| capsules-that-degrade-as-a-means | 0 | 0 | 1 | step4 | #257; pulls #224 |
| signs-and-lights-didnt-stop-a-jam | 0 | 0 | 1 | step4 | #257; pulls HTRFSGN1 / |
| artillery-when-long-enough-or-boosting | 0 | 0 | 1 | step4 | #257; pulls #76/#194/#196 and already-logged boosting |
| cars-on-path-jumping-hoping-propelled | 0 | 0 | 1 | step4 | #257; typo-accurate hoping; pulls #164 |
| and-now-i-have-a-roadster | 0 | 0 | 1 | step4 | public comparison only, never claimed; says flying/jumping cars are old public ideas;: this name is not used for the feature |
| like-elons-roadster-car-thst-jumps | 0 | 0 | 1 | step4 | PUBLIC comparison, not Elon-specific per, never claimed, no card;: this name is not used for the feature |
| | 0 | 0 | 1 | step4 | #257; pulls #177; energy/holding force from stored capsule energy |
| flying-and-jumping-cars-are-old-ideas | 0 | 0 | 1 | step4 |: COMMON / PUBLIC, not claimed; the claimed part is capsule degradation as the means |
| name-roadster-i-wouldnt-bother-using | 0 | 0 | 1 | step4 |: that name is not used for the feature |
| capsules-simply-allow-direction-movements | 0 | 0 | 1 | step4 | #257: the feature is directional movements via capsule degradation |
| get-all-it-ready-for-the-filing | 0 | 0 | 1 | step4 | process / filing instruction, coverage only, no new unique row in the - pass |
| tailored-each-switchoff-system-codes-any-device | 0 | 0 | 1 | step4 | folded as coverage of already-logged #255 HSWOFF1; fax / TV-remote / bubble wording is a process note, not a second unique row in this pass |
| those-dont-count-as-check-downs | 0 | 0 | 1 | step4 | coverage of already-logged Switchoff / check-downs discussion, not a unique mechanism row |
| apply-both-ways-itll-only-make-it-better | 0 | 0 | 1 | step4 | coverage / instruction, not a unique mechanism row in this pass |
| code-on-anything-around-me-switchoff | 0 | 0 | 1 | step4 | coverage of already-logged #255 HSWOFF1, not a second unique row |
| | 0 | 0 | 1 | step4 | process / filing instruction, coverage only |
| device-that-works-by-human-keys | 0 | 0 | 1 | step4 | question / future product note, coverage only, not a unique mechanism row in this pass |
| -ndas | 0 | 0 | 1 | step4 | process / demo question, coverage only |
| | 0 | 0 | 1 | step4 | typo-accurately including thst; process / marketing question, coverage only |
| im-filing-tonight-also | 0 | 0 | 1 | step4 | process / filing timing, coverage only; live packet is not edited in this pass |
| emails-ndas-demo-file-then-marketing | 0 | 0 | 1 | step4 | process / NDA and marketing question, coverage only |
| reverse-polarization-float-above-another-on-the-path | 0 | 0 | 1 | step4 | #258 HSTACKCUP1; PUBLIC like-charge / polarity standing alone |
| electron-thing-to-add-or-knockoff-meglev | 0 | 0 | 1 | step4 | #258 typo-accurate meglev; pulls #251 HIONCV1 /; PUBLIC maglev standing alone |
| syldrun-densely-packed-cup-bowl-space | 0 | 0 | 1 | step4 | #258 HSTACKCUP1; Syldrun control only |
| yes-go-for-this-step4-run | 0 | 0 | 1 | step4 | the go for this step-4 run, typo-accurately including the emoji; not a unique mechanism by itself |
| halfpipe-walls-or-closed-ceiling-ricochet | 0 | 0 | 1 | step4 | #258; pulls #177; PUBLIC ordinary ricochet / banked walls standing alone |
| ricochet-could-also-act-as-boosts | 0 | 0 | 1 | step4 | #258; energy from already-stored sources, no over-unity |
| jump-from-car-group-to-group-and-drop-off | 0 | 0 | 1 | step4 | #258; combined with #257; Syldrun timing only |
| apply-this-new-stuff-to-a-core-or-convertor-or-elsewhere | 0 | 0 | 1 | step4 | typo-accurate convertor; cross-apply instruction, not a second unique row; tested all-versus-all |
| any-inventions-possible-principles-concepts-techniques-energy-capsules-dots | 0 | 0 | 1 | step4 | #258 cross-apply including already-logged dots #253 / #38 and energy / capsules; no invented leftover close |
| hop-a-long-keep-less-degraded-energy-upfront | 0 | 0 | 1 | step4 | #258, folded in, not a second unique row; hop cost counts; cannot undo degradation |
| | 0 | 0 | 1 | step4 | #258; pulls #76/#194/#196 and ricochets; Syldrun timing only |
| top-ones- | 0 | 0 | 1 | step4 | #258; top-down cup-gap refill; reduces, does not eliminate, cup collapse |
| -as-fuel | 0 | 0 | 1 | step4 | #259 HCAPFUEL1; fuel is stored energy, not new energy; pulls #224/#253/#258 |
| thicker-shells-too-to-feed-the-fuel | 0 | 0 | 1 | step4 | #259; thicker reserve can also hurt packing |
| hybrid-fade-serdes-and-and-dac-mixed-shell | 0 | 0 | 1 | step4 | #259 typo-accurate and and dac; pulls #224 fade SerDes / DAC non-fade |
| solid-retains-like-a-basket-or-ribbon-still-holds-the-dots | 0 | 0 | 1 | step4 | #259 typo-accurate so it fade; all shapes and sizes; no invented best shape |
| when-done-get-filing-up-to-date | 0 | 0 | 1 | step4 | process / filing instruction, coverage only, not a unique mechanism row |
| run-all-new-stuff-against-inventions-and-secrets-nuclear | 0 | 0 | 1 | step4 | all-versus-all coverage instruction, not a unique mechanism row; private pointers only in open files |
| entire-top-capsule-straight-up-fuel | 0 | 0 | 1 | step4 | #259, folded in, not a second unique row; fuel is stored energy, not new energy |
| syldrun-time-how-many-how-often-right-combos-pure-hybrid-fade | 0 | 0 | 1 | step4 | #259; Syldrun times count, frequency, and mix only; invents no energy; a wrong mix can hurt |
| | 0 | 0 | 1 | step4 | #260; cross-apply to store, feed, and everywhere already-logged techniques already fit; not a raised store-feed door |
| trucks-dock-grouped-then-get-one-on-top | 0 | 0 | 1 | step4 | #260; stacked-cup dock at the store-feed |
| keep-moving-artillery-or-jump-hops-from-pure-fuel-over-store-feed-window-onto-moving-trucks | 0 | 0 | 1 | step4 | #260; launch energy is already-stored; failure: missed hop, speed mismatch |
| syldrun--plus-the-fuel | 0 | 0 | 1 | step4 | #260; Syldrun times servings only; invents no energy; mis-serve can hurt |
| | 0 | 0 | 1 | step4 | #260; not a claim of unlimited capacity; Syldrun is control only |
| even-if-it-doesnt- | 0 | 0 | 1 | step4 | folded into #259 and #260; default mode ride/hop/serve without the dedicated fuel reserve |
| fuel-more-a-emergency-use-thing | 0 | 0 | 1 | step4 | typo-accurately 'a emergency'; fuel is optional emergency use, not the default; still already-stored energy |

## Classes without a full model (gaps by status VSMS / earlier-screen)

| Class | Messages | Status | Where |
|---|---|---|---|
| gunpowder-explosions | 7 | excluded-safety | energy numbers recorded in s4_incl_sims explosives_cold; EXCLUDED from the design set for safety (MAG-4 flag); no sim of use |
| organic-molecule-shapes | 6 | V2 | NAT-1..3 (nautilus channel, heat-powered circulation, molecule / periodic-table layouts) |

## Idea-like messages that matched no class (136)

| Src | Id | Text |
|---|---|---|
| A | 0035 |  |
| A | 0043 |  |
| A | 0046 |  |
| A | 0077 | ? |
| A | 0083 | Love you, make us and Elon proud 🤗💛 |
| A | 0086 | . |
| A | 0135 |  |
| A | 0153 |  |
| A | 0198 | ? |
| A | 0268 | Do we have enough to invent more |
| A | 0330 | ? |
| A | 0349 |  |
| A | 0377 | ? |
| A | 0383 |  |
| A | 0384 |  |
| A | 0403 | Yes please make.it correct |
| A | 0471 |  possibl |
| A | 0537 |  |
| A | 0601 |  🙏 |
| A | 0615 |  🙏 |
| A | 0625 | ? |
| A | 0632 |  |
| A | 0694 |  |
| A | 0696 |  |
| A | 0701 |  |
| A | 0707 |  😊 |
| A | 0711 | . |
| A | 0824 | Perfect, yes use your judgment 😊 |
| A | 0849 |  🙂 |
| A | 0854 | . |
| A | 0868 |  💛 |
| A | 0879 | . |
| A | 0881 |  🙏 |
| A | 0888 |  |
| A | 0907 |  clau |
| A | 0980 |  |
| A | 0999 |  |
| A | 1041 |  |
| A | 1091 |  |
| A | 1128 |  marke |
| A | 1129 | You mentioned questions, what could there be? |
| A | 1149 |  |
| A | 1186 | ? |
| A | 1210 | . |
| A | 1230 | ? |
| A | 1234 | ? |
| A | 1241 | ? |
| A | 1278 | ??? |
| B | 0001 |     <search-snippet:2147e498aec0; search |
| B | 0013 | .    <search-snip |
| B | 0036 | Is that a good idea?    <search-snippet:2147e498aec0; search-snippet:9869b227c86b; search-snippet:project-WORDS; search-snippet:a32310a34733; search-snippet:a4b4 |
| B | 0037 | ?    <search-snippet:2147e498aec0; search-snippet:9869b227c86b; search-snippet:project-WORDS; search-snippet:a32310a3 |
| B | 0072 | [card@1609]    <memory journal> |
| B | 0144 | .    <search-snippet: |
| B | 0249 |     <tid-quote in files (134ad88440e63252993203a749b0956483caf5de7dbbaea21494c071f7e14f40.txt,7b82bdd185960cf633a9787623d9 |
| B | 0264 | Also try multi 🔑    <memory journal; tid-quote in files (05d461a3c174992942b4112e161c509e473e82f0d2a285579162b5e9d9ebfb7b.txt,73df737bc85f70fab5f52b52132af648aa |
| B | 0343 |     <tid-quote in files (05d461a3c174992942b4112e161c509e473e82f0d2a285579162b5e9d9ebfb7b.txt,SEALE |
| B | 0386 | AI use (the words,  + ; CONFIRMED): the invention, as already described, applies to AI/SI training and inference workloads [the light-man |
| B | 0390 | ?    <memory journal; tid-quote in files (ppa_race.py)> |
| B | 0398 | ?    <tid-quote in files (539e9d33ac4e90b46293b8206d994f2173a5d29f0444765f6b8233ec0572526d.txt, |
| B | 0400 | Yea just an idea    <tid-quote in files (539e9d33ac4e90b46293b8206d994f2173a5d29f0444765f6b8233ec0572526d.txt,7db739cfde471cc63bfa31387ba06415b7200cc7dedb1e61c0 |
| B | 0404 | ?    <tid-quote in files (539e9d33ac4e90b46293b8206d994f2173a5d29f0444765f6b8233ec0572526d.txt,7db739 |
| B | 0498 | ?    <tid-quote in files (539e9d33ac4e90b46293b8206d994f2173a5d29f0444765f6b8233ec |
| B | 0503 |  possibl |
| B | 0505 | ?    <transcript:e398c9ea947921e44a1b1372308b4ea78c51b |
| C | | To any run to anything lol |
| C | | |
| C | | |
| C |  |   |
| C | | Include random number generators |
| C | | (verbatim): "?" |
| C | |: |
| C | |: 🙏 |
| C | |: ? |
| C | |: ? |
| C | |: |
| C | |: 👌 |
| C | |: |
| C | |: |
| C | |: |
| C | |: |
| C | |: 🤔 |
| C | |: ??? |
| C | |: cou |
| C | |: ? |
| C | |: N all included maybe? Not coming |
| C | |: wou |
| C | |: |
| C | |: |
| C | |: Is thst good or try better? |
| C | |: I'll try a better answer first |
| C | |: Just don't run step4 |
| C | |: |
| C | |: stori |
| C | |: Include newest in the scoring please |
| C | |: Include magnify glass n concepts into step4 |
| C | |: |
| C | |: Include diffraction I'm step4 too |
| C | |: |
| C | |: |
| C | | answer |
| C | | worki |
| C | |. |
| C | |: ? |
| C | | |
| C | | |
| C | | ? |
| C | | pe |
| C | | All thsts left now is, run step4 |
| C | | t |
| C | | |
| C | | ther |
| C | | |
| C | | |
| C | | 😁 |
| C | | kn |
| C | | |
| C | | |
| C | | |
| C | | |
| C | | |
| C | | 💛 |
| C | | |
| C | | l |
| C | | |
| C | | p |
| C | | |
| C | | Also try the previous no mirrors |
| C | | |
| C | | |
| C | | |
| C | | 🤔 |
| C | | |
| C | |. |
| C | | |
| C | | |

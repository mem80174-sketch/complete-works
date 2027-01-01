# COVERAGE AUDIT (the words record -> model knob or sim) re-run 9:3x PM PT Nov 19 2026 for on the FULL master

Parsed: Part A 1279, Part B 521, appended t-messages 295 (ids, card-answers, card-answers, card-answers, card-answers, card-answers, card-answers, card-answers, card-answers,). The earlier audit read Part A only; this one reads all three.

| Idea class | A | B | C | Status | Where covered |
|---|---|---|---|---|---|
| shapes | 22 | 19 | 15 | VSMS+step4 | SHP-1..6 first pass; s4_reverse R4 golden/hex layouts, R5 Murray; s4_film strip wraps |
| optical-lanes | 25 | 142 | 3 | AI-combine | mem/omtune/m knobs; families photon2, link2 |
| hbm-memory | 16 | 12 | 4 | AI-combine | mem tiers |
| base-ceramic | 9 | 9 | 0 | AI-combine | base knob |
| tower-heat-spread | 12 | 8 | 2 | AI-combine | tower variants W1-W3, M6 |
| coolant-fluids | 26 | 23 | 13 | group2 | M1-coolant |
| heat-store-battery | 4 | 2 | 0 | group2 | M2-heatstore, PPA-1 |
| insulation-cover | 23 | 15 | 6 | group2 | M3-cover |
| radiator-surface | 10 | 7 | 3 | group2 | M4-surface, PPA-5 |
| structure-hull | 30 | 15 | 5 | group2 | M5, PPA-2, PPA-3 |
| superconductor | 2 | 3 | 2 | group2 | M7 |
| freezer-chiller | 1 | 1 | 0 | AI-combine | fz knob |
| paste-newmedia | 14 | 11 | 2 | AI-combine | tim knob (N1, N8, hispaste) |
| quantum | 16 | 23 | 2 | family | qp/ql/qubit knobs, quantum families |
| brains-core | 49 | 52 | 19 | AI-combine | brains / core knobs |
| lock-keys | 88 | 46 | 17 | lock | lock stack |
| games-boards | 44 | 22 | 13 | lock | game-board layer |
| vacuum | 1 | 1 | 5 | step4 | s4_film vacuum wraps, s4_enable radiative vacuum (process chamber), R9 air-gap layer, s4_heatlight H1 (vacuum radiation limit) |
| sound-vibration | 12 | 8 | 1 | step4 | s4_incl_sims sound (thermoacoustic cooling vs Carnot, ultrasound streaming in the channels, vibration harvest); s4_flow E1 oscillator numerics |
| magnets | 8 | 7 | 5 | step4 | s4_incl_sims magnets (field-energy store vs battery, magnetocaloric, MHD pump, mu-metal shield) + s4_bas route 6 (magnetic carrier) + MAG-1..4 (VSMS) |
| gravity | 2 | 2 | 0 | step4 | s4_incl_sims gravity (pump-free thermosiphon, gravity store); s4_flow E1 pendulum (gravity as restoring force); s4_extra_sims spin ring (orbital build family) |
| gunpowder-explosions | 3 | 3 | 0 | excluded-safety | energy numbers recorded in s4_incl_sims explosives_cold; EXCLUDED from the design set for safety (MAG-4 flag); no sim of use |
| superfluids-ionization | 4 | 4 | 0 | step4 | s4_incl_sims superfluid_ion (He II transport, electrolysis / hydrogen store round trip, ion-wind cooling) |
| reverse-loop-pump | 10 | 11 | 5 | step4 | s4_flow E3/E5 slow-down recovery diverted to targets |
| animal-natural | 4 | 4 | 1 | group2 | material library (M1-M7 libraries) |
| place-climate | 9 | 7 | 2 | AI-combine | worst/mid/best cases and place families |
| original-six | 24 | 5 | 0 | group2 | PPA-1..6 |
| nuclear | 10 | 8 | 18 | nuclear | separate secure files |
| software-syldrun | 65 | 41 | 20 | software | Syldrun lane A |
| tiers-selling | 96 | 62 | 7 | no-sim | tier lists (not a physics sim) |
| legal-admin | 196 | 103 | 32 | no-sim | legal / admin |
| bible-apps | 30 | 5 | 4 | no-sim | apps |
| organic-molecule-shapes | 3 | 3 | 0 | V2 | NAT-1..3 (nautilus channel, heat-powered circulation, molecule / periodic-table layouts) |
| pulsing | 3 | 1 | 1 | step4 | s4_flow E1 pendulum/resonance, s4_reverse R2 pulsed monitors, s4_lockphase L1-L5 |
| chip-arithmetic-splits | 11 | 9 | 7 | software | swstack (overflow.py, rounding.py, memory.py; tests) + V2 CHIP-1..3 exerciser |
| eyeglass-test | 2 | 1 | 0 | AI-combine | phoropter search (eye_search) plus s4 phoropter tuning of security knobs |
| dmz-mesh-software | 8 | 9 | 0 | software | software lane (10-software-code: dmz, mesh) |
| vehicles-places | 9 | 6 | 0 | group2 | PPA place families and workload set |
| stronger-lighter | 1 | 0 | 0 | group2 | M5 / PPA-2 material search |
| method-instructions | 296 | 169 | 61 | no-sim | method instructions (handled by the combine / tier loops / legal rules) |
| restamp-software | 1 | 1 | 0 | software | swstack (restamp fixtures) |
| supply-chain-variants | 7 | 2 | 0 | step4 | s4_extra_sims supply-chain variants (US-only / allies / world: cost, availability, cost per good unit); market research stays separate |
| missed-common-materials | 2 | 2 | 0 | group2 | material libraries (M1-M7 and PPA lists) |
| gen-tiers | 3 | 2 | 0 | AI-combine | Gen-1 / Gen-2 tiers |
| derating-handicap | 1 | 1 | 0 | earlier-screen+ | tier-cap rechecks (final_audit) re-run in checks |
| ac-dc | 0 | 0 | 1 | step4 | s4_flow E2/E5 (DC distribution, phase/power factor, ripple) |
| pendulum-resonance | 0 | 0 | 2 | step4 | s4_flow E1/E5 pendulum exchange; E7 M2 resonance timing |
| staged-boost-slow | 5 | 1 | 4 | step4 | s4_flow E3/E5/E7 net balance, diversion, zero-added-input boosts |
| self-running | 1 | 0 | 2 | step4 | s4_flow self-run fraction and outside-energy cut with recovery share |
| catalog-release | 4 | 5 | 8 | no-sim | release order / catalogs: later, no sim (-) |
| film-wrap | 1 | 1 | 2 | step4 | s4_film strip/overlap wrap model; M3-cover item race |
| robot-arms-optimus | 1 | 1 | 1 | step4 | s4_bas route 2 (AI-printed arms) + part B; PPA-1 / PPA-6 families in s4_post / s4_flow |
| heat-reuse-energy | 3 | 3 | 3 | step4 | s4_flow E3/E5 (slow-down recovery, diversion), s4_heatlight (heat to power: thermoelectric, mechanical, TPV, thermionic, within Carnot) |
| obsidian-volcanic | 2 | 2 | 1 | step4 | s4_bas route 4 (obsidian blunts on BAs; diamond / cBN edges); volcanic / all materials in the combine material sets |
| magnet-field-energy | 2 | 2 | 1 | step4 | s4_bas route 6 (temporary magnetic carrier); MAG-1..4 (VSMS) for storing / converting fields; not a combine knob |
| weld-mesh-lock | 1 | 1 | 2 | step4 | s4_bas route 1 (joins: laser fuse, diffusion bond, braze, regrowth; seam resistance and arsenic) |
| bas-thin-film | 0 | 0 | 9 | step4 | s4_bas (routes 1-6, part B), s4_film, s4_enable |
| heat-as-light | 0 | 0 | 1 | step4 | s4_heatlight H1 (guided thermal light through coated channels, blackbody limit) and anti-Stokes cooling |
| prism-mats-enablers | 0 | 0 | 1 | step4 | s4_enable (the prism / optical work and materials as enablers across all concepts and inventions) |
| light-instead-of-wires | 1 | 1 | 0 | step4 | s4_enable B (optical data energy, power by light), s4_flow E6; prism optical memory in the combine |
| pulsed-instead-of-constant | 3 | 1 | 1 | step4 | s4_pulse (pulsing per medium: power, heating, cooling, magnets, lasers, fluids, data; BAs; 16 inventions) + stacked loop knobs pulsed_*; the pulsed laser #10 earlier (s4_enable pulsed HAZ, s4_reverse R2) |
| heat-powers-cooling | 2 | 2 | 1 | step4 | s4_pulse heat_driven_cooling (absorption / adsorption / thermoelectric chain, Carnot-checked) + knob heat_driven_cooling; s4_heatlight conversions |
| conduit-materials | 1 | 1 | 1 | step4 | s4_pulse conduit (13 fluids and gases incl. the new gel placeholder; capillary barrier in BAs stencils) + knob conduit_fluid; s4_channels |
| arsenic-recapture | 0 | 0 | 1 | step4 | s4_growth recapture (capture x reincorporation, stable-time extension, energy in the lost vapour) + furnace heat recovery; knob recapture |
| dilution-flux-growth | 0 | 0 | 1 | step4 | s4_growth dilution (flux / solution growth: boron solubility, temperature drop, growth-rate, energy); knob dilution_flux |
| dosed-injection | 0 | 0 | 2 | step4 | s4_growth dosing (reservoir temperature, window P_eq to cold-spot, pulsed valve) + feeding (steady vs intermittent); knobs dosed_overpressure, intermittent_feed |
| liquid-trap | 0 | 0 | 1 | step4 | s4_growth feeding (liquid trap vs open chamber) + knob liquid_trap; s4_vessel liquid cover and funnel |
| intermittent-feed | 0 | 0 | 1 | step4 | s4_growth feeding: intermittent sawtooth vs steady supply, film per arsenic fed |
| gap-fill-next-best | 0 | 0 | 1 | step4 | s4_fill (Bruggeman voids, grain boundaries, rough interface; 10 fillers; the methods) + knob gap_fill in s4_growth |
| larger-grains | 0 | 0 | 1 | step4 | s4_fill larger grain size and tile size vs boundary resistance |
| coated-channels-tree-vein | 1 | 1 | 1 | step4 | s4_channels (tree / vein / root / helix networks with coatings), s4_pulse conduit media |
| stencils-templates | 0 | 0 | 1 | step4 | s4_bas route 5 (stencils / templates), s4_fill methods (stencil push), s4_enable ceramic stencils |
| sim-tests-coverage | 0 | 0 | 3 | step4 | s4_simcov (SIM-COVERAGE table), s4_module_tests (tests for every step-4 sim), SIM-REGISTRY section 7, s4_loop.sh |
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
| rocket-engine-track | 0 | 0 | 2 | step4 | s4_rocket (PUBLIC Raptor basics + nozzle / Bartz / regen / film / transpiration physics; throat, materials, system pairings, instability, coolants, fuels, parts, priorities, clog / wear); section 8f |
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

## Classes without a full model (gaps by status VSMS / earlier-screen)

| Class | Messages | Status | Where |
|---|---|---|---|
| gunpowder-explosions | 6 | excluded-safety | energy numbers recorded in s4_incl_sims explosives_cold; EXCLUDED from the design set for safety (MAG-4 flag); no sim of use |
| organic-molecule-shapes | 6 | V2 | NAT-1..3 (nautilus channel, heat-powered circulation, molecule / periodic-table layouts) |

## Idea-like messages that matched no class (82)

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

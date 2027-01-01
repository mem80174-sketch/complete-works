# COVERAGE AUDIT (the words record -> model knob or sim)

Messages read: 1279 (Part A of WORDS-MASTER.txt). Keyword triage; one message can match several classes.

| Idea class | Messages | Status | Where covered | First message ids |
|---|---|---|---|---|
| shapes | 22 | VSMS+step4 | SHP-1..6 first pass; s4_reverse R4 golden/hex layouts, R5 Murray; s4_film strip wraps | #0045, #0316, #0469, #0473, #0654, #0655 |
| optical-lanes | 25 | AI-combine | mem/omtune/m knobs; families photon2, link2 | #0306, #0311, #0314, #0316, #0329, #0415 |
| hbm-memory | 16 | AI-combine | mem tiers | #0306, #0311, #0327, #0328, #0392, #0415 |
| base-ceramic | 9 | AI-combine | base knob | #0314, #0327, #0394, #0476, #0480, #0487 |
| tower-heat-spread | 12 | AI-combine | tower variants W1-W3, M6 | #0337, #0394, #0396, #0467, #0469, #0474 |
| coolant-fluids | 26 | group2 | M1-coolant | #0062, #0297, #0308, #0329, #0345, #0387 |
| heat-store-battery | 4 | group2 | M2-heatstore, PPA-1 | #0275, #0276, #0715, #0740 |
| insulation-cover | 23 | group2 | M3-cover | #0122, #0297, #0469, #0472, #0476, #0519 |
| radiator-surface | 10 | group2 | M4-surface, PPA-5 | #0080, #0674, #0715, #0732, #0803, #0933 |
| structure-hull | 30 | group2 | M5, PPA-2, PPA-3 | #0025, #0042, #0045, #0082, #0157, #0207 |
| superconductor | 2 | group2 | M7 | #1127, #1203 |
| freezer-chiller | 1 | AI-combine | fz knob | #1164 |
| paste-newmedia | 14 | AI-combine | tim knob (TS-M01, TS-M08, hispaste) | #0214, #0470, #0539, #0679, #0715, #0732 |
| quantum | 16 | family | qp/ql/qubit knobs, quantum families | #0852, #0858, #0859, #0882, #0885, #0906 |
| brains-core | 49 | AI-combine | brains / core knobs | #0060, #0134, #0302, #0352, #0467, #0476 |
| lock-keys | 88 | lock | lock stack | #0017, #0023, #0025, #0045, #0054, #0061 |
| games-boards | 44 | lock | game-board layer | #0016, #0061, #0087, #0089, #0163, #0187 |
| vacuum | 1 | step4 | s4_film vacuum wraps, s4_enable radiative vacuum (process chamber), R9 air-gap layer, s4_heatlight H1 (vacuum radiation limit) | #0673 |
| sound-vibration | 12 | step4 | s4_incl_sims sound (thermoacoustic cooling vs Carnot, ultrasound streaming in the channels, vibration harvest); s4_flow E1 oscillator numerics | #0002, #0157, #0208, #0476, #0517, #0671 |
| magnets | 8 | step4 | s4_incl_sims magnets (field-energy store vs battery, magnetocaloric, MHD pump, mu-metal shield) + s4_bas route 6 (magnetic carrier) + MAG-1..4 (VSMS) | #0734, #0735, #0737, #0738, #0742, #0958 |
| gravity | 2 | step4 | s4_incl_sims gravity (pump-free thermosiphon, gravity store); s4_flow E1 pendulum (gravity as restoring force); s4_extra_sims spin ring (orbital build family) | #0808, #1182 |
| gunpowder-explosions | 3 | excluded-safety | energy numbers recorded in s4_incl_sims explosives_cold; EXCLUDED from the design set for safety (MAG-4 flag); no sim of use | #0732, #0733, #0738 |
| superfluids-ionization | 4 | step4 | s4_incl_sims superfluid_ion (He II transport, electrolysis / hydrogen store round trip, ion-wind cooling) | #0803, #0924, #0925, #0926 |
| reverse-loop-pump | 10 | step4 | s4_flow E3/E5 slow-down recovery diverted to targets | #0733, #0738, #0739, #0741, #0742, #0808 |
| animal-natural | 4 | group2 | material library (M1-M7 libraries) | #0470, #0735, #0898, #0911 |
| place-climate | 9 | AI-combine | worst/mid/best cases and place families | #0062, #0673, #0675, #0678, #0715, #0810 |
| original-six | 24 | group2 | PPA-1..6 | #0005, #0015, #0023, #0025, #0036, #0040 |
| nuclear | 10 | nuclear | separate secure files | #0441, #0449, #0476, #0510, #0759, #0760 |
| software-syldrun | 65 | software | Syldrun lane A | #0001, #0004, #0005, #0013, #0014, #0015 |
| tiers-selling | 96 | no-sim | tier lists (not a physics sim) | #0061, #0063, #0085, #0108, #0120, #0155 |
| legal-admin | 196 | no-sim | legal / admin | #0025, #0032, #0080, #0085, #0087, #0107 |
| bible-apps | 30 | no-sim | apps | #0001, #0002, #0003, #0013, #0027, #0029 |
| organic-molecule-shapes | 3 | V2 | NAT-1..3 (nautilus channel, heat-powered circulation, molecule / periodic-table layouts) | #0808, #0926, #1015 |
| pulsing | 3 | step4 | s4_flow E1 pendulum/resonance, s4_reverse R2 pulsed monitors, s4_lockphase L1-L5 | #0415, #0417, #0420 |
| chip-arithmetic-splits | 11 | software | swstack (overflow.py, rounding.py, memory.py; tests) + V2 CHIP-1..3 exerciser | #0098, #0318, #0474, #0715, #0858, #0917 |
| eyeglass-test | 2 | AI-combine | phoropter search (eye_search) plus s4 phoropter tuning of security knobs | #0808, #0955 |
| dmz-mesh-software | 8 | software | software lane (10-software-code: dmz, mesh) | #0893, #0969, #0993, #1025, #1026, #1032 |
| vehicles-places | 9 | group2 | PPA place families and workload set | #0023, #0045, #0051, #0085, #0154, #0770 |
| stronger-lighter | 1 | group2 | M5 / PPA-2 material search | #0095 |
| method-instructions | 296 | no-sim | method instructions (handled by the combine / tier loops / legal rules) | #0001, #0002, #0005, #0015, #0022, #0034 |
| restamp-software | 1 | software | swstack (restamp fixtures) | #0990 |
| supply-chain-variants | 7 | step4 | s4_extra_sims supply-chain variants (US-only / allies / world: cost, availability, cost per good unit); market research stays separate | #0081, #0562, #0600, #0692, #0697, #0715 |
| missed-common-materials | 2 | group2 | material libraries (M1-M7 and PPA lists) | #0897, #0899 |
| gen-tiers | 3 | AI-combine | Gen-1 / Gen-2 tiers | #0465, #0749, #0921 |
| derating-handicap | 1 | earlier-screen+ | tier-cap rechecks (final_audit) re-run in checks | #0913 |
| ac-dc | 0 | step4 | s4_flow E2/E5 (DC distribution, phase/power factor, ripple) |  |
| pendulum-resonance | 0 | step4 | s4_flow E1/E5 pendulum exchange; E7 M2 resonance timing |  |
| staged-boost-slow | 5 | step4 | s4_flow E3/E5/E7 net balance, diversion, zero-added-input boosts | #0057, #0300, #0664, #0699, #1140 |
| self-running | 1 | step4 | s4_flow self-run fraction and outside-energy cut with recovery share | #0080 |
| catalog-release | 4 | no-sim | release order / catalogs: later, no sim (-) | #0918, #0919, #1184, #1211 |
| film-wrap | 1 | step4 | s4_film strip/overlap wrap model; M3-cover item race | #1261 |
| robot-arms-optimus | 1 | step4 | s4_bas route 2 (AI-printed arms) + part B; PPA-1 / PPA-6 families in s4_post / s4_flow | #0045 |
| heat-reuse-energy | 3 | step4 | s4_flow E3/E5 (slow-down recovery, diversion), s4_heatlight (heat to power: thermoelectric, mechanical, TPV, thermionic, within Carnot) | #0470, #0737, #0738 |
| obsidian-volcanic | 2 | step4 | s4_bas route 4 (obsidian blunts on BAs; diamond / cBN edges); volcanic / all materials in the combine material sets | #0470, #0715 |
| magnet-field-energy | 2 | step4 | s4_bas route 6 (temporary magnetic carrier); MAG-1..4 (VSMS) for storing / converting fields; not a combine knob | #0735, #0737 |
| weld-mesh-lock | 1 | step4 | s4_bas route 1 (joins: laser fuse, diffusion bond, braze, regrowth; seam resistance and arsenic) | #0893 |
| bas-thin-film | 0 | step4 | s4_bas (routes 1-6, part B), s4_film, s4_enable |  |
| heat-as-light | 0 | step4 | s4_heatlight H1 (guided thermal light through coated channels, blackbody limit) and anti-Stokes cooling |  |
| prism-mats-enablers | 0 | step4 | s4_enable (the prism / optical work and materials as enablers across all concepts and inventions) |  |
| light-instead-of-wires | 1 | step4 | s4_enable B (optical data energy, power by light), s4_flow E6; prism optical memory in the combine | #0306 |
| pulsed-instead-of-constant | 3 | step4 | s4_pulse (pulsing per medium: power, heating, cooling, magnets, lasers, fluids, data; BAs; 16 inventions) + stacked loop knobs pulsed_*; the pulsed laser #10 earlier (s4_enable pulsed HAZ, s4_reverse R2) | #0415, #0417, #0420 |
| heat-powers-cooling | 2 | step4 | s4_pulse heat_driven_cooling (absorption / adsorption / thermoelectric chain, Carnot-checked) + knob heat_driven_cooling; s4_heatlight conversions | #0394, #0808 |
| conduit-materials | 1 | step4 | s4_pulse conduit (13 fluids and gases incl. the new gel placeholder; capillary barrier in BAs stencils) + knob conduit_fluid; s4_channels | #0469 |
| arsenic-recapture | 0 | step4 | s4_growth recapture (capture x reincorporation, stable-time extension, energy in the lost vapour) + furnace heat recovery; knob recapture |  |
| dilution-flux-growth | 0 | step4 | s4_growth dilution (flux / solution growth: boron solubility, temperature drop, growth-rate, energy); knob dilution_flux |  |
| dosed-injection | 0 | step4 | s4_growth dosing (reservoir temperature, window P_eq to cold-spot, pulsed valve) + feeding (steady vs intermittent); knobs dosed_overpressure, intermittent_feed |  |
| liquid-trap | 0 | step4 | s4_growth feeding (liquid trap vs open chamber) + knob liquid_trap; s4_vessel liquid cover and funnel |  |
| intermittent-feed | 0 | step4 | s4_growth feeding: intermittent sawtooth vs steady supply, film per arsenic fed |  |
| gap-fill-next-best | 0 | step4 | s4_fill (Bruggeman voids, grain boundaries, rough interface; 10 fillers; the methods) + knob gap_fill in s4_growth |  |
| larger-grains | 0 | step4 | s4_fill larger grain size and tile size vs boundary resistance |  |
| coated-channels-tree-vein | 1 | step4 | s4_channels (tree / vein / root / helix networks with coatings), s4_pulse conduit media | #0803 |
| stencils-templates | 0 | step4 | s4_bas route 5 (stencils / templates), s4_fill methods (stencil push), s4_enable ceramic stencils |  |
| sim-tests-coverage | 0 | step4 | s4_simcov (SIM-COVERAGE table), s4_module_tests (tests for every step-4 sim), SIM-REGISTRY section 7, s4_loop.sh |  |
| vessel-shapes | 0 | step4 | s4_vessel vessels (tub, hole in the ground, lids, funnel head, reflux) |  |
| centrifugal | 0 | step4 | s4_vessel spin (centrifugal drift of bubbles and grains, pulsed spin with regeneration); earlier spinning ideas #0733 / #0738 / #0742 (s4_flow E1 oscillators) |  |
| centripetal-reverse | 0 | step4 | s4_vessel spin (inflow vortex, cyclone-style inward collection, counter-rotation) |  |
| multi-chamber | 0 | step4 | s4_vessel canals (staged multi-chamber transfer) + architectures |  |
| generic-designs | 0 | step4 | s4_vessel architectures: PUBLIC ampoule, multi-zone CVD, cluster tool, cascade reactor vs the |  |
| webs | 0 | step4 | s4_vessel webs (film pattern, radial / spiral channels, lattice scaffold, gas gutters) |  |
| canals-locks | 0 | step4 | s4_vessel canals (gated stages, side ponds, lock energy) + staged_paths for cooling / data / power; knob staged_levels in s4_stack_opt |  |
| names-equation | 1 | step4 | s4_extra_sims names equation (speed, ingenuity, uniqueness weights; first pass) | #0497 |
| mold-ported-near-net | 0 | step4 | s4_mold (vapour / liquid / powder routes through N ports, placement coverage, mold materials and release, the shapes as molds, rebuild in place) |  |
| seed-crystal | 0 | step4 | s4_mold seeded: seed size, orientation, quality, growth rate vs defects, slicing and seed reuse |  |
| heatshield-space-note | 2 | step4 | NOTE kept : section 10 notes kept for later; space family (PPA-5 Sunreach) already in s4_flow / s4_enable / s4_heatlight; no heat-shield sim yet (carry-forward) | #0080, #0647 |
| rocket-engine-track | 0 | step4 | s4_rocket (PUBLIC Raptor basics + nozzle / Bartz / regen / film / transpiration physics; throat, materials, system pairings, instability, coolants, fuels, parts, priorities, clog / wear); section 8f |  |
| engine-goal-cards | 0 | step4 | s4_rocket goals (six goals), fuels, priority, clog_wear; every option kept; filing decided after step 4 results |  |
| throat-wear-direction | 0 | step4 | s4_rocket neck_wear (how, where, direction, recession by channel option); section 8f |  |
| throat-ideas- | 0 | step4 | s4_rocket throat_modules 1-5; s4_allcombos; section 8g | |
| suction | 0 | step4 | s4_rocket throat module 6; s4_allcombos; s4_vehicle; s4_spin |  |
| cycle-back-combos | 0 | step4 | cycle-in (s4_cycle_in, s4_allcombos, s4_vehicle, s4_spin) and appendix (section 8j) |  |
| vehicle-shape | 1 | step4 | s4_vehicle (bodies, fins, vents, umbrella, eggs); section 8h | #0700 |
| spin-rotate | 0 | step4 | s4_spin (three phases, 26,352 combinations); section 8i |  |
| tests-demand | 0 | step4 | dedicated tests per addition; SIM-COVERAGE tonight table |  |
| shed-jacket-snake | 0 | step4 | s4_shed (jacket Pareto, snake features); section 8i2 |  |
| counter-agents-pulsed | 0 | step4 | s4_counter (counter agents, continuous vs pulsed vs controlled bursts); section 8i3 |  |

## Gaps: classes without a model in the combine or items (status VSMS or earlier-screen)

| Class | Messages | Status | Where | Message ids |
|---|---|---|---|---|
| shapes | 22 | VSMS+step4 | SHP-1..6 first pass; s4_reverse R4 golden/hex layouts, R5 Murray; s4_film strip wraps | #0045, #0316, #0469, #0473, #0654, #0655, #0691, #0700, #0782, #0803, #0807, #0808, #0883, #0892, #0910, #0911, #0918, #0974, #0983, #1018, #1024, #1039 |
| vacuum | 1 | step4 | s4_film vacuum wraps, s4_enable radiative vacuum (process chamber), R9 air-gap layer, s4_heatlight H1 (vacuum radiation limit) | #0673 |
| sound-vibration | 12 | step4 | s4_incl_sims sound (thermoacoustic cooling vs Carnot, ultrasound streaming in the channels, vibration harvest); s4_flow E1 oscillator numerics | #0002, #0157, #0208, #0476, #0517, #0671, #0732, #0738, #0807, #0970, #0972, #1182 |
| magnets | 8 | step4 | s4_incl_sims magnets (field-energy store vs battery, magnetocaloric, MHD pump, mu-metal shield) + s4_bas route 6 (magnetic carrier) + MAG-1..4 (VSMS) | #0734, #0735, #0737, #0738, #0742, #0958, #0974, #1182 |
| gravity | 2 | step4 | s4_incl_sims gravity (pump-free thermosiphon, gravity store); s4_flow E1 pendulum (gravity as restoring force); s4_extra_sims spin ring (orbital build family) | #0808, #1182 |
| gunpowder-explosions | 3 | excluded-safety | energy numbers recorded in s4_incl_sims explosives_cold; EXCLUDED from the design set for safety (MAG-4 flag); no sim of use | #0732, #0733, #0738 |
| superfluids-ionization | 4 | step4 | s4_incl_sims superfluid_ion (He II transport, electrolysis / hydrogen store round trip, ion-wind cooling) | #0803, #0924, #0925, #0926 |
| reverse-loop-pump | 10 | step4 | s4_flow E3/E5 slow-down recovery diverted to targets | #0733, #0738, #0739, #0741, #0742, #0808, #0810, #0867, #0892, #0973 |
| organic-molecule-shapes | 3 | V2 | NAT-1..3 (nautilus channel, heat-powered circulation, molecule / periodic-table layouts) | #0808, #0926, #1015 |
| pulsing | 3 | step4 | s4_flow E1 pendulum/resonance, s4_reverse R2 pulsed monitors, s4_lockphase L1-L5 | #0415, #0417, #0420 |
| supply-chain-variants | 7 | step4 | s4_extra_sims supply-chain variants (US-only / allies / world: cost, availability, cost per good unit); market research stays separate | #0081, #0562, #0600, #0692, #0697, #0715, #0946 |
| derating-handicap | 1 | earlier-screen+ | tier-cap rechecks (final_audit) re-run in checks | #0913 |
| ac-dc | 0 | step4 | s4_flow E2/E5 (DC distribution, phase/power factor, ripple) |  |
| pendulum-resonance | 0 | step4 | s4_flow E1/E5 pendulum exchange; E7 M2 resonance timing |  |
| staged-boost-slow | 5 | step4 | s4_flow E3/E5/E7 net balance, diversion, zero-added-input boosts | #0057, #0300, #0664, #0699, #1140 |
| self-running | 1 | step4 | s4_flow self-run fraction and outside-energy cut with recovery share | #0080 |
| film-wrap | 1 | step4 | s4_film strip/overlap wrap model; M3-cover item race | #1261 |
| robot-arms-optimus | 1 | step4 | s4_bas route 2 (AI-printed arms) + part B; PPA-1 / PPA-6 families in s4_post / s4_flow | #0045 |
| heat-reuse-energy | 3 | step4 | s4_flow E3/E5 (slow-down recovery, diversion), s4_heatlight (heat to power: thermoelectric, mechanical, TPV, thermionic, within Carnot) | #0470, #0737, #0738 |
| obsidian-volcanic | 2 | step4 | s4_bas route 4 (obsidian blunts on BAs; diamond / cBN edges); volcanic / all materials in the combine material sets | #0470, #0715 |
| magnet-field-energy | 2 | step4 | s4_bas route 6 (temporary magnetic carrier); MAG-1..4 (VSMS) for storing / converting fields; not a combine knob | #0735, #0737 |
| weld-mesh-lock | 1 | step4 | s4_bas route 1 (joins: laser fuse, diffusion bond, braze, regrowth; seam resistance and arsenic) | #0893 |
| bas-thin-film | 0 | step4 | s4_bas (routes 1-6, part B), s4_film, s4_enable |  |
| heat-as-light | 0 | step4 | s4_heatlight H1 (guided thermal light through coated channels, blackbody limit) and anti-Stokes cooling |  |
| prism-mats-enablers | 0 | step4 | s4_enable (the prism / optical work and materials as enablers across all concepts and inventions) |  |
| light-instead-of-wires | 1 | step4 | s4_enable B (optical data energy, power by light), s4_flow E6; prism optical memory in the combine | #0306 |
| pulsed-instead-of-constant | 3 | step4 | s4_pulse (pulsing per medium: power, heating, cooling, magnets, lasers, fluids, data; BAs; 16 inventions) + stacked loop knobs pulsed_*; the pulsed laser #10 earlier (s4_enable pulsed HAZ, s4_reverse R2) | #0415, #0417, #0420 |
| heat-powers-cooling | 2 | step4 | s4_pulse heat_driven_cooling (absorption / adsorption / thermoelectric chain, Carnot-checked) + knob heat_driven_cooling; s4_heatlight conversions | #0394, #0808 |
| conduit-materials | 1 | step4 | s4_pulse conduit (13 fluids and gases incl. the new gel placeholder; capillary barrier in BAs stencils) + knob conduit_fluid; s4_channels | #0469 |
| arsenic-recapture | 0 | step4 | s4_growth recapture (capture x reincorporation, stable-time extension, energy in the lost vapour) + furnace heat recovery; knob recapture |  |
| dilution-flux-growth | 0 | step4 | s4_growth dilution (flux / solution growth: boron solubility, temperature drop, growth-rate, energy); knob dilution_flux |  |
| dosed-injection | 0 | step4 | s4_growth dosing (reservoir temperature, window P_eq to cold-spot, pulsed valve) + feeding (steady vs intermittent); knobs dosed_overpressure, intermittent_feed |  |
| liquid-trap | 0 | step4 | s4_growth feeding (liquid trap vs open chamber) + knob liquid_trap; s4_vessel liquid cover and funnel |  |
| intermittent-feed | 0 | step4 | s4_growth feeding: intermittent sawtooth vs steady supply, film per arsenic fed |  |
| gap-fill-next-best | 0 | step4 | s4_fill (Bruggeman voids, grain boundaries, rough interface; 10 fillers; the methods) + knob gap_fill in s4_growth |  |
| larger-grains | 0 | step4 | s4_fill larger grain size and tile size vs boundary resistance |  |
| coated-channels-tree-vein | 1 | step4 | s4_channels (tree / vein / root / helix networks with coatings), s4_pulse conduit media | #0803 |
| stencils-templates | 0 | step4 | s4_bas route 5 (stencils / templates), s4_fill methods (stencil push), s4_enable ceramic stencils |  |
| sim-tests-coverage | 0 | step4 | s4_simcov (SIM-COVERAGE table), s4_module_tests (tests for every step-4 sim), SIM-REGISTRY section 7, s4_loop.sh |  |
| vessel-shapes | 0 | step4 | s4_vessel vessels (tub, hole in the ground, lids, funnel head, reflux) |  |
| centrifugal | 0 | step4 | s4_vessel spin (centrifugal drift of bubbles and grains, pulsed spin with regeneration); earlier spinning ideas #0733 / #0738 / #0742 (s4_flow E1 oscillators) |  |
| centripetal-reverse | 0 | step4 | s4_vessel spin (inflow vortex, cyclone-style inward collection, counter-rotation) |  |
| multi-chamber | 0 | step4 | s4_vessel canals (staged multi-chamber transfer) + architectures |  |
| generic-designs | 0 | step4 | s4_vessel architectures: PUBLIC ampoule, multi-zone CVD, cluster tool, cascade reactor vs the |  |
| webs | 0 | step4 | s4_vessel webs (film pattern, radial / spiral channels, lattice scaffold, gas gutters) |  |
| canals-locks | 0 | step4 | s4_vessel canals (gated stages, side ponds, lock energy) + staged_paths for cooling / data / power; knob staged_levels in s4_stack_opt |  |
| names-equation | 1 | step4 | s4_extra_sims names equation (speed, ingenuity, uniqueness weights; first pass) | #0497 |
| mold-ported-near-net | 0 | step4 | s4_mold (vapour / liquid / powder routes through N ports, placement coverage, mold materials and release, the shapes as molds, rebuild in place) |  |
| seed-crystal | 0 | step4 | s4_mold seeded: seed size, orientation, quality, growth rate vs defects, slicing and seed reuse |  |
| heatshield-space-note | 2 | step4 | NOTE kept : section 10 notes kept for later; space family (PPA-5 Sunreach) already in s4_flow / s4_enable / s4_heatlight; no heat-shield sim yet (carry-forward) | #0080, #0647 |
| rocket-engine-track | 0 | step4 | s4_rocket (PUBLIC Raptor basics + nozzle / Bartz / regen / film / transpiration physics; throat, materials, system pairings, instability, coolants, fuels, parts, priorities, clog / wear); section 8f |  |
| engine-goal-cards | 0 | step4 | s4_rocket goals (six goals), fuels, priority, clog_wear; every option kept; filing decided after step 4 results |  |
| throat-wear-direction | 0 | step4 | s4_rocket neck_wear (how, where, direction, recession by channel option); section 8f |  |
| throat-ideas- | 0 | step4 | s4_rocket throat_modules 1-5; s4_allcombos; section 8g | |
| suction | 0 | step4 | s4_rocket throat module 6; s4_allcombos; s4_vehicle; s4_spin |  |
| cycle-back-combos | 0 | step4 | cycle-in (s4_cycle_in, s4_allcombos, s4_vehicle, s4_spin) and appendix (section 8j) |  |
| vehicle-shape | 1 | step4 | s4_vehicle (bodies, fins, vents, umbrella, eggs); section 8h | #0700 |
| spin-rotate | 0 | step4 | s4_spin (three phases, 26,352 combinations); section 8i |  |
| tests-demand | 0 | step4 | dedicated tests per addition; SIM-COVERAGE tonight table |  |
| shed-jacket-snake | 0 | step4 | s4_shed (jacket Pareto, snake features); section 8i2 |  |
| counter-agents-pulsed | 0 | step4 | s4_counter (counter agents, continuous vs pulsed vs controlled bursts); section 8i3 |  |

## Idea-like messages that matched no class (48): please review

| Message | Text (first 160 chars) |
|---|---|
| #0035 |  |
| #0043 |  |
| #0046 |  |
| #0077 | ? |
| #0083 | Love you, make us and Elon proud 🤗💛 |
| #0086 | . |
| #0135 |  |
| #0153 |  |
| #0198 | ? |
| #0268 | Do we have enough to invent more |
| #0330 | ? |
| #0349 |  |
| #0377 | ? |
| #0383 |  |
| #0384 |  |
| #0403 | Yes please make.it correct |
| #0471 |  possibl |
| #0537 |  |
| #0601 |  🙏 |
| #0615 |  🙏 |
| #0625 | ? |
| #0632 |  |
| #0694 |  |
| #0696 |  |
| #0701 |  |
| #0707 |  😊 |
| #0711 | . |
| #0824 | Perfect, yes use your judgment 😊 |
| #0849 |  🙂 |
| #0854 | . |
| #0868 |  💛 |
| #0879 | . |
| #0881 |  🙏 |
| #0888 |  |
| #0907 |  clau |
| #0980 |  |
| #0999 |  |
| #1041 |  |
| #1091 |  |
| #1128 |  marke |
| #1129 | You mentioned questions, what could there be? |
| #1149 |  |
| #1186 | ? |
| #1210 | . |
| #1230 | ? |
| #1234 | ? |
| #1241 | ? |
| #1278 | ??? |

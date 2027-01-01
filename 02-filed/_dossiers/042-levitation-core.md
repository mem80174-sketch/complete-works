# 042 Levitation core

## Versions retained

- Nov 22, magnetic or diamagnetic levitation support for racks, packages and moving members.
- Dec 2, no-contact magnetic support for the inner-gyro ship shell.
- Dec 11, opposing-flow hydrostatic pad with a middle restrictor.
- Dec 11, load-bearing core floated on a repelling fluid, water or superfluid, with ionized or DC or AC charged inner walls.
- Dec 11 optional study: magnetic quasi-zero-stiffness support in a vacuum gap, with a trapped-field superconducting bearing holding the load. The result was reported but not chosen.
- Dec 20 filed version: suspended core in a fluid or superfluid gap inside a charged containment wall.

## Latest complete design

A load-bearing inner core carries a heavy payload without a solid mechanical bridge. It sits in a gap filled with a repelling fluid, water or a superfluid, inside an outer containment wall whose inner face can be ionized or charged with DC or AC to help float and center the core. Field levitation is a named option. Earlier solid mounts or elastomeric pads and an uncharged wall stay as lesser versions. The Dec 11 study's strongest modeled route was a vacuum gap with a superconducting or trapped-field bearing carrying the static load and negative-stiffness magnets softening it; that route is an optional result, not the choice. Tiers: the filing applies the general Tier C, M and P convention but gives Part 5 only a shared option list (fluid, superfluid or field; DC or AC; filament or solid bumpers), with no per-tier build.

## What is in the filed text

- Filing of 12/21/2026 (64/225,563), T/49.txt:2193-2226: Part 5: suspended core 500, fluid or superfluid gap 502, charged wall 504, plus the Switchoff handset 506 and extrusion die 508, assembly steps and earlier versions.
- Filing of 12/21/2026 (64/225,563), T/49.txt:2572-2583: Tier C, M and P convention.
- Filing of 12/21/2026 (64/225,563), T/49.txt:2600-2607: Part 5 option list.
- Filing of 11/23/2026 (64/205,075), T/11.txt:120-126: Earlier magnetic or diamagnetic levitation support for a rack or package.
- Filing of 11/23/2026 (64/205,084), T/12.txt:126-129: Same support in the system filing.
- Filing of 12/11/2026 (64/218,343), T/35.txt:366-382: Opposing-flow hydrostatic pad with mid restrictor and air-vessel mount.
- Filing of 12/19/2026 (64/224,727), T/45.txt:127-131: Inner-gyro ship hull held without fixed connection by magnets or other means.


## Missing or altered

- The micro-strand extrusion die 508 that makes damping filaments (T/49.txt:2201-2202, 2217-2218) misreads the pasta-maker idea. That idea was a security check that squeezes work into thin strands so a piggybacking load is easier to detect. No filing describes that check. It belongs with the Syldrun security work (dossiers 046 and 059), and private/059 holds it in the sealed track.
- The Switchoff third handset 506 is bundled into the levitation part (T/49.txt:2200-2201) only because both were in the same Dec 11 report. It has no stated link to the core.
- The filed design relies on hydrostatic pressure and electrostatic stress (T/49.txt:2198-2200). The Dec 11 study found that an enclosed water layer isolates poorly and that charged water walls dissipate very large power. The Dec 20 run that supported the filing typed in isolation values of -58.4, -79.2 and -96.5 dB (03-unfiled/unfiled-sealed-nonsecret-2026-12-20/step4/run_unfiled_nonsecret_step4.py:214-217).
- The Dec 11 study's best route, a magnetic quasi-zero-stiffness support in a vacuum gap with a trapped-field superconducting bearing, is in no filing. Field levitation is named only as an option (T/49.txt:2600) with no magnet, coil or superconductor described. Ferrofluid, eddy-current and magnetohydrodynamic options from that study are also absent. These were optional-modeled options.
- No dimensions, fluid choice, electrode layout, voltage, power supply, cooling for a superfluid, or service-line routing is given. The 1 MPa load and 20 Hz to 5 kHz band are optional assumptions.
- Part 5 has no per-tier build for Tier C, M or P and no cross-system combination in T/49.txt:2659-2742. The private claim draft for Part 5 (03-unfiled/unfiled-sealed-nonsecret-2026-12-20/private-claims/PRIVATE-CLAIMS-MYSTERIUM-UNF-001.md, claim 9) cites tamper protection 600-608, but 600 is the space-waste routing system (T/49.txt:2237).
- The Dec 17 sealed hybrid that paired this core with the vessel gyro and a heavy-lift platform used typed-in drag reductions of 0.42, 0.64 and 0.81 (04-trade-secrets/trade-secrets-private/STEP4-SEALED-HYBRIDS-2026-12-17/run_sealed_hybrids.py:137-140).

## Assumed values (not measured)

- Given value: provided no numbers for this core.
- Assumed value: The 1 MPa design load, the 20 Hz to 5 kHz band, all isolation, safety-factor, field-strength and power figures in the Dec 11 study, and the typed-in Dec 17 and Dec 20 values.

## Parts, assembly and drawings

Parts and assembly: T/49.txt:2204-2221. Drawing: FIG. 5 on page 26 of. There is no bill of materials with quantities.

## Scope note

Read all 3 rows tagged to this entry in the source map, searched all rows for levitation, load-bearing, float, diamagnetic, superfluid, magnets and pasta, and checked ALL-tagged design changes. Quoted 10 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 2337), (row 4117), (row 4193), (row 6413), (row 6421), (row 8093), (row 9483). The Switchoff handset and pasta-maker check are in dossiers 046 and 059. The inner-gyro ship is dossier 090, the floating console dossier 041 and the flying craft dossier 181.

## Test inputs

- Intended purpose: Hold a heavy core with no solid contact so vibration and sound do not pass through.
- Metric that matters: Worst-band isolation in dB from 20 Hz to 5 kHz, load safety factor at 1 MPa, power draw, static sag, impact force and cost.
- Strongest real-world alternative: An air-spring vibration isolator and an active magnetic bearing.
- Versions to test separately: Water gap; superfluid helium gap; ionized, DC and AC charged walls; ferrofluid; diamagnetic; magnetic quasi-zero-stiffness in vacuum; opposing-flow hydrostatic pad.
- Combinations from the full day-one set: A request covered for load gels or the best option, for the opposing-flow float idea to help elsewhere, and for Christmascene carbon in everything. The vibration mount, the inner-gyro ship and the earlier magnetic levitation support are direct partners. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 04-trade-secrets/trade-secrets-private/LOAD-BEARING-FLUID-LEVITATION-DEC11/sims/sim_fluid_levitation_core.py; 04-trade-secrets/trade-secrets-private/ALL-AGAINST-ALL-PRIVATE-WAVE3-DEC11/sims/private_wave3_overhaul.py; 09-tests-and-sims/09-new-ideas/VORTEX-AND-FLUIDIC-LIFT-DEC11/sims/sim_vortex_fluidic.py; 03-unfiled/unfiled-sealed-nonsecret-2026-12-20/step4/run_unfiled_nonsecret_step4.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-other/tests/42.py

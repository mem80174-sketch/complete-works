# 037 Pure 3D all-photonic quantum computer

## Versions retained

- Dec 17: remove the ions and go all light, with a 3D design of split paths, prisms, reverse prisms, angles and mirrors.
- Dec 17: the shared pulse-burst decoder, miss catching, drilled prism manifold and shell options (to).
- Dec 18: the filed all-photonic system, restored after it was left out of the draft (to), plus focused entry optics.

## Latest complete design

Purpose: a quantum computer made only of light, laid out in three dimensions, with no vacuum chamber.

Routing: a 3D optical chassis at ambient pressure holds mirror, prism and reverse-prism blocks with drilled, angled and coated holes. Light enters through 2, 4, 6, 8 or more ports sized to the laser. Y and star couplers branch the paths, and tapered-cone gyro couplers join modules. The 3D design may be built into the unit, left to the rack, or both.

Gates: a photon source bank and switched delay multiplexer feed multiplexed fusion gates. Racetrack trimmers match phase and frequency.

Reuse: failed or missed pulses go to mapped catch receivers and return through golden-ratio coiled loops. HoldGate or LightGate catching, the spiral light catcher and the cluster stack are options the owner included.

Control: a split-path parity gate with a rounding-first buffer and a nine-barrel tripod decoder. Only a small detector pod is cooled.

Tiers: required every choice kept. The filed text has licensing tiers for the whole bundle but no build chain specific to this type.

Works with: Color-coded optical processor core, HoldGate and TwinPath, LightGate, Crystal unit, Material regions and rack frame, 4 K quantum computer, Open-middle trapped-ion quantum computer, Syldrun.

## What is in the filed text

- Filing of 12/19/2026 (64/224,718), T/41.txt:3974-4031: Field, summary and drawing list.
- Filing of 12/19/2026 (64/224,718), T/41.txt:4032-4098: Parts table.
- Filing of 12/19/2026 (64/224,718), T/41.txt:4099-4139: Routing, fusion gates, recirculation, decoder, detector pod and tamper protection.
- Filing of 12/19/2026 (64/224,718), T/41.txt:4140-4152: Best mode and assembly.
- Filing of 12/19/2026 (64/224,718), T/41.txt:2562-2665: Tie-ins with the other quantum types.
- Filing of 12/21/2026 (64/225,563), T/49.txt:617-622: Earlier photonic qubit catalog entry.
- Filing of 12/21/2026 (64/225,563), T/49.txt:2510-2568: Focused entry optics.


## Missing or altered

- The choice of building the 3D design into the unit, leaving it to the rack, or both, and light carried through the rack itself, are not described. A general optical path along a rack frame is at T/11.txt:21-22. These are optional variants.
- HoldGate or LightGate catching, the spiral light catcher, sun-and-orbit routing and the cluster stack (to) are not in Part VI. Related text is at T/43.txt:582 and T/43.txt:1041. These are the ideas.
- Shell shapes, emitter layouts and lens options (to) remain. A request covered for all choices.
- Fading capsules and wave interference are not in Part VI. They are in Part I at T/41.txt:738-745. These are the ideas.
- The fusion gates, the six-mode multiplexer and the detector pod were added in the Dec 18 run; listed for the run and its results to be filed.
- The trimmer is called cryogenic while the chassis is at ambient pressure and only the detector pod is cooled (T/41.txt:4109-4131). T/41.txt:2571 gives 3-4 K against 2-4 K in Part VI. 
- The Syldrun control used in the Dec 18 run is not named in T/41. A Syldrun control link for the separate qubit core is at T/49.txt:2167.

## Assumed values (not measured)

- Given value: 2, 4, 6, 8 or more openings; 0/1 and 2 parity entries; nine barrels.
- Assumed value: The six-mode fusion multiplexing, loop dimensions, golden-ratio lengths, detector temperature and all modeled figures.

## Parts, assembly and drawings

Parts and assembly: T/41.txt:4032-4098 and T/41.txt:4140-4152.

## Scope note

Read all 131 rows tagged to this entry in the source map, searched all rows for quantum, qubit, photonic and all light, and checked ALL-tagged design changes. Quoted 45 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 7612), (row 7635), (row 7637), (row 7639). The openings, parity entry, Y and star couplers and nine-barrel tripod were first described for the 4 K type and carried into this one.

## Test inputs

- Intended purpose: Compute with light in a 3D layout that loses fewer photons than a flat chip and needs no vacuum chamber.
- Metric that matters: Photon loss per path, fusion success rate, logical error rate, cooling power and cost.
- Strongest real-world alternative: A planar photonic quantum circuit with multiplexed fusion gates.
- Versions to test separately: Filed all-photonic system; unit-integrated versus rack-integrated 3D layout; with HoldGate or LightGate catching.
- Combinations from the full day-one set: A request covered to use all the things in the 3D design, paired it with GEM, HyperID, HoldGate and LightGate, and asked for everything against the quantum. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 10-step4/09-new-ideas/run-step4-all3-quantum/step4/run_step4_all3_quantum.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-other/tests/37.py

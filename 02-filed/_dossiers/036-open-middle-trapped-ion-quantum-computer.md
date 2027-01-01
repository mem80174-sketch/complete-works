# 036 Open-middle trapped-ion quantum computer

## Versions retained

- Nov 27: trapped ion chosen as the first qubit type to try, with pressure, vapor erasure and electron flipping.
- Dec 17: stacked shuttling lanes using the stacked-cup, half-pipe, full pipe, open-middle and polarity pieces (to).
- Dec 17: the shared optical collector, pulse-burst decoder and miss catching (to).
- Dec 17: 0 and 1 represented by ion trap and polarity timing, shaking or distance.
- Dec 18: the filed open-middle system, restored after it was left out of the draft (to), plus the entry funnel and focused entry.

## Latest complete design

Purpose: a trapped-ion quantum computer whose trap is open in the middle so light can reach and leave the ions.

Trap: opposing curved RF and segmented DC electrodes in a stacked-cup and half-pipe arrangement surround an open central waist. The owner also named full pipe, polarization, reverse polarity and ion charge control. Shuttling lanes may be stacked vertically or run side by side. Y-junctions and six-way star intersections move ions between storage, gate and readout zones.

Enclosure: a cryogenic ultra-high-vacuum shroud with three-axis magnetic coils, tapered-cone gyro collars, copper foam and a braided cooling wrap. The hybrid plates, HoldGate and TwinPath, and shutter clamps were included as candidates.

Light collection: a 3D mirror and drilled, angled prism or reverse-prism collector gathers fluorescence through the open middle. Sacrificial multi-hole prisms are used in making it. Unused light lands on mapped catch receivers and returns through golden-ratio coiled loops.

Encoding and routing: 0 and 1 are carried by polarization and timing, optionally with motional shaking or ion spacing. A split-path parity gate and a rounding-first buffer feed the nine-barrel tripod decoder. Wave interference cancels micromotion.

Entry: a plate or cone funnel and angled, focused entry optics.

Tiers: required all choices kept and this type standalone with tie-ins. The filed text has licensing tiers for the whole bundle but no build chain specific to this type.

Works with: Multi-lane signal paths inside a computing package, HoldGate and TwinPath, Liquid cooling fin block, 4 K quantum computer, Pure 3D all-photonic quantum computer, Trapped-ion and qubit devices, Syldrun.

## What is in the filed text

- Filing of 12/19/2026 (64/224,718), T/41.txt:3814-3864: Field, summary and drawing list.
- Filing of 12/19/2026 (64/224,718), T/41.txt:3865-3928: Parts table.
- Filing of 12/19/2026 (64/224,718), T/41.txt:3929-3960: Trap, collector, encoding, tie-ins and tamper protection.
- Filing of 12/19/2026 (64/224,718), T/41.txt:3961-3973: Best mode and assembly.
- Filing of 12/19/2026 (64/224,718), T/41.txt:2562-2665: Tie-ins with the other quantum types.
- Filing of 12/21/2026 (64/225,563), T/49.txt:2088-2192: Related trapped-ion chamber with pressure, vapor erasure and electron flipping.
- Filing of 12/21/2026 (64/225,563), T/49.txt:2510-2568: Entry funnel and focused entry optics.


## Missing or altered

- The title says 2D/3D, but only the 3D stack is described; planar traps appear only as the baseline (T/41.txt:3823-3832). termed this the 2D ion type. 
- Full pipe and reverse polarity are not in Part V. Related lane text is at T/28.txt:221 and T/16.txt:104, and polar-reverse trapping for the separate qubit device is at T/49.txt:609 and T/49.txt:2109. These are optional variants.
- The hybrid plates, HoldGate and TwinPath gating and shutter clamps are not in Part V. They remain. HoldGate-style holding is at T/49.txt:609. These were optional candidates accepted.
- The neutral-atom alternative from the Dec 17 comparison is not in T/41. A neutral-atom modality is listed for the separate qubit device at T/49.txt:2108. This was an optional proposal accepted.
- Fading capsules, the rack as light path, the cluster stack, shell shapes and lens options are not in Part V. Fading capsules are in Part I at T/41.txt:738. These are the ideas.
- No ion species or electrode dimensions are given. 
- Numeral 5218 serves both the service port and the optical trunk (T/41.txt:3901-3903), and T/41.txt:2661-2662 uses 5210 and 5212 for the enclosure and mesh. T/41.txt:2570 gives 4 K / 10 K against 4 K / 40 K in Part V. 
- The Syldrun control used in the Dec 18 run is not named in T/41. Syldrun control of a qubit core is at T/49.txt:2167.

## Assumed values (not measured)

- Given value: 0/1 and 2 parity entries; nine barrels.
- Assumed value: The 4 K / 40 K shroud, golden-ratio loop lengths, 1326 and 1550 nm links, and all modeled figures.

## Parts, assembly and drawings

Parts and assembly: T/41.txt:3865-3928 and T/41.txt:3961-3973.

## Scope note

Read all 137 rows tagged to this entry in the source map, searched all rows for quantum, qubit, ion trap, trapped ion and open middle, and checked ALL-tagged design changes. Quoted 50 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 7635), (row 7637), (row 7639). The parity entry, Y and star junctions and nine-barrel tripod were first described for the 4 K type and carried into this one.

## Test inputs

- Intended purpose: Give trapped ions open optical access, faster shuttling and low-loss readout.
- Metric that matters: Fluorescence collected, readout time, heating rate, gate fidelity, shuttling time and cost.
- Strongest real-world alternative: A commercial trapped-ion machine or a parabolic-mirror ion trap with about 55% fluorescence collection.
- Versions to test separately: Filed 3D open-middle stack; a 2D version; the version with full pipe, reverse polarity and HoldGate gating.
- Combinations from the full day-one set: it was paired with the stacked-cup, half-pipe, open-middle and polarity pieces (to), the plates, HoldGate and clamps, and everything against the quantum. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 10-step4/09-new-ideas/run-step4-all3-quantum/step4/run_step4_all3_quantum.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-other/tests/36.py

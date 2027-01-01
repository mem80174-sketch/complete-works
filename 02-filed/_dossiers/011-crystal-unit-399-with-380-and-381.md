# 011 Crystal unit (#399, with #380 and #381)

## Versions retained

- Nov 27: the GPU, as a single unit on the rack, with cube and Rubik's cube floorplans (to).
- Dec 1: the crystal unit, one hybrid 3D stack holding GPU, CPU core, memory, converters, optics, pads and wrap (to).
- Rubik's cube light-trap rooms (to).
- Dec 4: bridged stacks of crystals, continued in Crystal hyperlink.
- Dec 13: crystal unit inside the console and display, mixed with Hyperid only if mixing is better.
- Dec 24: laser routed through the crystal itself.
- Dec 26 and 27: the tensor engine folded into the crystal, and wrapping within the crystal for security.

## Latest complete design

Purpose: one sealed computing unit that replaces the separate GPU, CPU, memory and board parts on a rack.

Components and connections, top to bottom:
- Flexible wrap around the unit.
- Domed cap holding a lightly gelled water cube as a burst buffer.
- Logic layers alternating with interlayer coolant tunnel layers. Tunnel walls carry dimples, pimples, grooves, rifling, louvers or waves; a later rule keeps laminar microchannels smooth.
- Hollow coolant core through the stack, fed by an equal-length H-tree manifold.
- Memory-cooling layer between logic and memory.
- Memory stacks and the CPU core chiplet.
- Base with power converters, sitting on rack pads.
- Edge optics: prism and reverse prism in a clear medium, PIN diodes at catch points, refocus points.
- Power enters from the base and from the sides through the pads, spread by an equal-length grid.
- Pre-tested sub-stacks with spare units that the controller maps in when one fails.
- Altermagnetic layers for idle hold, records and sensing.
- Light path without store and feed for long hops; diodes on any necessary wire.
- Light-trap rooms at the edge optics, each with doors and its own catch setup.
- Body shape hex or hex-capsule, with other shapes kept.

Later additions: storage-only, compute-only and mixed modes; laser through the crystal itself; the zero-drift tensor engine and 3D conical X-hub folded into the crystal; crystal wrap security.

Tiers: C, M and P block designs inside a build-chain ladder from a partial GPU around today's part up to a superunit of crystals, in edge, workstation, datacenter and hyperscale sizes. Every lower rung stays a buyer option.

Works with: HoldGate and TwinPath, Color-coded optical processor core, Super cable and Superunit, H-tree superlink, Plug-in memory stick, Crystal hyperlink, Gel computing (the Hyperid all-in-one), GEM, gel energy matter, Hex game console, All-in-one display, Four-mode computing and shared memory pool, Prism-face spacer, Zero-drift HoldGate tensor engine, 3D conical X-hub, Three-tier interconnect, Crystal wrap and hardware path-cut.

## What is in the filed text

- Filing of 12/01/2026 (64/210,233), T/33.txt:53-127: Field, background, summary and drawings.
- Filing of 12/01/2026 (64/210,233), T/33.txt:128-333: Single unit, shapes, coolant, water cube, edge optics, memory cooling, power feed, spares, altermagnetic layers, chip-to-chip, light path and block design.
- Filing of 12/01/2026 (64/210,233), T/33.txt:334-472: Ladder of versions and options.
- Filing of 12/01/2026 (64/210,233), T/33.txt:473-575: Rubik's cube light-trap rooms.
- Filing of 12/01/2026 (64/210,233), T/33.txt:576-624: Package sizes, assembly, materials and connections.
- Filing of 12/01/2026 (64/210,233), T/33.txt:625-754: Reference numerals.
- Filing of 12/01/2026 (64/210,233), T/33.txt:755-872: Claims 1 to 29.
- Filing of 12/11/2026 (64/218,343), T/35.txt:484-499: Later coolant surface rule.
- Filing of 12/14/2026 (64/219,979), T/37.txt:2598-2814: Crystal unit written out in the console and display filing.
- Filing of 12/21/2026 (64/225,561), T/48.txt:1361-1364: Tamper protection for single-unit stacked processors.
- Filing of 12/21/2026 (64/225,569), T/51.txt:1082-1150: Corrective follow-on parts table, tiers and assembly.
- Filing of 12/27/2026 (64/235,581), T/60.txt:782-796: Hollow-hex 3D stack with an optical-crystal all-in-one core option.


## Missing or altered

- Laser routing through the crystal itself is not in T/33, which puts the optics at the edge and "never inside the stack" (T/33.txt:215-217). the analysis stated on Dec 24 that it was already filed. T/51.txt:1082-1150 lists a vertical optical/TSV bus and T/60.txt:782-796 an optical-crystal core, but neither describes laser routing through the crystal. This is the idea, and T/33.txt:467 lists light inside the stack as research only, and claim 6 (T/33.txt:780-783) excludes it from the processor stack. A reverse prism inside a clear substance is quoted at T/33.txt:207-210. T/60.txt:328-331 and claim 11 (T/60.txt:2749) describe an optical-crystal core array that routes light, T/60.txt:1001 lists an optical-crystal photonic waveguide core, and T/60.txt:1256 has laser-prism-crystal waveguides. None of these describes laser routing through the crystal unit itself.
- The corrective follow-on (T/51.txt:1082-1150) uses a generic template and omits the memory stacks, edge optics, water cube and light-trap rooms. 
- The wafer-scale top version, altermagnet use next to qubits and the making recipes were held out on purpose (09-tests-and-sims/09-new-ideas/packet-JX-PPA-037-PN-9A/HELD-FOR-COUNSEL.md). These are optional-drafted options held under design rule that anything risking a secrecy order waits for the lawyer, and the recipes are trade secrets. Sealed and unfiled items that can be reverse engineered were to be prepared.
- the analysis later said this design was not run to its full limit before filing (reply to). 
- T/33 labels the M tier only as the second version., chosen to avoid military wording.

## Assumed values (not measured)

- Given value: A 1 ft stack of crystals as a scaling target.
- Assumed value: All figures in T/33: the block design sizes, power levels, throughput ladder, yield, coolant, power-loss and light-trap results, and package areas. The ladder also repeats identical numbers for rungs 2 and 3.

## Parts, assembly and drawings

Parts and assembly: T/33.txt:587-754 and T/51.txt:1082-1150.

## Scope note

Read all 153 rows tagged to this entry in the source map, searched all rows for crystal, GPU, cube, reverse prism and altermagnet, and checked ALL-tagged design changes. Quoted 68 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 3361). Universal song and facility-security rows tagged here are left to their own dossiers.

## Test inputs

- Intended purpose: Deliver more computing per watt and per volume than separate GPU, CPU and memory packages.
- Metric that matters: Sustained throughput per watt, memory bandwidth, junction and memory temperatures, power delivery loss, yield and cost per good unit.
- Strongest real-world alternative: A current datacenter GPU package such as NVIDIA Blackwell or Rubin with HBM on a 2.5D interposer and direct liquid cooling.
- Versions to test separately: C, M and P block designs; crystal single unit; improved crystal unit; light-trap rooms.
- Combinations from the full day-one set: A request covered for Syldrun or the offshoots in all the things, the cooling and reuse and the new magnetism. Partner inventions named in the design: HoldGate and TwinPath, Color-coded optical processor core, Super cable and Superunit, H-tree superlink, Plug-in memory stick, Crystal hyperlink, Gel computing (the Hyperid all-in-one), GEM, gel energy matter, Hex game console, All-in-one display, Four-mode computing and shared memory pool, Prism-face spacer, Zero-drift HoldGate tensor engine, 3D conical X-hub, Three-tier interconnect, Crystal wrap and hardware path-cut. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/fair-retest-2026-12-29/batch1-reviewed/03-crystal/crystal3.py

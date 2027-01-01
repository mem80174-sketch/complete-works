# Enclosure sweep + chip-to-chip comparison + better-boron target
20 Nov 2026, afternoon, America/Los_Angeles (PT). Step 4b add-on.

**Models / pointers, not proof, not lab measurements, not a filing.** Every figure is a first-order stand-in with worst / middle / best cases. Nothing was filed, sent, paid, or published. Claims files were not touched. BAs is a PUBLIC material; only this use in the stack is the. Any making or growth method stays in the private trade-secret folder and is **not** written here.

The words driving this run:
-: 
-: "Enclosure size?"
-: "?"
- #0631 (16 Nov): "?"
- / (parent relay; exact verbatim should be appended to the master log when available): model chip-to-chip speed and latency, public chips vs the stack, as a model not a measurement.
- (parent relay; exact verbatim should be appended when available): (1) are the chips better even without BAs? (2) can all of the everything be used to design a new boron compound better than BAs?

Tests: enclosure 14/14 pass, chip-to-chip 11/11 pass, better-boron 10/10 pass.

## 0. Plain answers (read this first)

**Did sweeping the enclosure beat the old placeholder?** Yes, on every payload and every case. The old placeholder was a mid-size rectangular vented aluminum box with no fins, no liquid loop, and no flash cooling — too weak as a cooler for these loads. Once the outer case is treated as a real design variable, modeled die temperature drops a lot. Typical mid-case cuts (earth / room, first-order model):

| What sits in the case | Placeholder mid T | Best mid T (earth / room) | Cut |
|---|---:|---:|---:|
| HBM stack / package | 271 C | 31 C | 240 K cooler |
| CPU + GPU + HBM board | 116 C | 49 C | 67 K cooler |
| Tray / 1U-class node | 113 C | 48 C | 65 K cooler |
| Full rack | 198 C | 81 C | 117 K cooler |
| Orbital compute block (earth handling) | 134 C | 54 C | 80 K cooler |
| Vehicle equipment bay (earth handling) | 72 C | 46 C | 26 K cooler |

**Best enclosure for the HBM / compute stack (earth / room, mid case).** A compact egg / ovoid just around the package, with the vacuum-flash family and a tiny full-sphere aimable nozzle, is the coolest mid number (about 31 C vs 271 C for the placeholder). That mid run is a **1-hour open-loop** dump of about 0.15 kg of water-class coolant — allowed, but it is a mass tradeoff, not a free lunch. For continuous ground use the practical pick is the loop-coolant / facility liquid hookup in a tight egg or shell-shaped case: about **63 C mid with BAs**, **66 C mid without BAs (copper + the TS-M01 TIM)**. A roomy forced-air egg lands around 93 C (BAs) / 96 C (copper). Closed-loop flash only stays cool if the case has enough condenser / radiator area; on a small case the wall limits it and it can run hotter than a liquid loop.

**Are the chips better than all others even without BAs?** No honest model can say they beat *all* others on *all* metrics, with or without BAs. These are models, not measurements, and shipping HBM4 already publishes >2.8 TB/s per stack. What the model *does* say:

- BAs is a heat spreader. It does not carry bits. Removing it barely changes latency. Bandwidth only moves if the die runs cooler and the lane-rate derate eases.
- In the **worst** BAs band (250 W/m-K) copper (400) is the better spreader. The no-BAs and with-BAs worst-case enclosures both picked copper and tied on temperature.
- In **mid / best**, BAs helps a little (about 3 K mid on the HBM package; up to about 12 K mid on a rack). It is not a 100x thermal jump by itself.
- Without BAs the owner still has TwinPath, HoldGate, prism optical memory, the cooling/enclosure family, and TS-M01–TS-M10 (N1 as a TIM, not a BAs-class crystal). Those are the parts that can still win or lose on chip-to-chip, independent of BAs.
- Versus public baselines (marked PUBLIC): on mid, the modeled on-package optical link **ties** UCIe-class bandwidth and **trails** UCIe latency; the modeled optical-memory path **trails HBM4 bandwidth** (1.7 TB/s-class vs published >2.8 TB/s) but can **win modeled access latency** vs a mid HBM access stand-in; at board scale the owner **trails NVLink-5-class copper bandwidth** and **wins modeled latency** vs PCIe/NVLink stand-ins; at rack scale the owner **wins modeled latency** easily (time-of-flight and a light conversion vs microseconds of NIC/switch) and can **win mid bandwidth** vs a generic 400/800 GbE stand-in. **Best-case** numbers go the way more often; **worst-case** (first, poorly aligned, hot build) mostly loses or ties. That is not "better than all others."

**A new boron compound better than BAs?** Possible as a research *target*, not shown and not proven in this run. Among known boron compounds, BAs is already near the top for thermal conductivity. Things that already beat, or can beat, ordinary BAs are mostly PUBLIC: diamond (not a boron compound; large plates already flagged as not buildable), isotope-enriched BAs (same compound, published purification path), and optimistic c-BN / BAs-diamond composites. Alloying, doping, and nanostructuring usually *cut* k (honest phonon scattering) and are the wrong direction for a spreader. The TS-M01 paste (aligned BN/graphite in the matrices) is a useful TIM, not a monocrystal that beats BAs. A modeled "better-boron" target (mid about 1500 W/m-K, best about 2500) is a pointer only. **No making or growth method is written here.**

**Did the big step-4b numbers leave the plateau?** This was an add-on sweep of a knob that used to be a placeholder, not a full 72-track recombine. The enclosure knob itself improved until the loop flattened (14/14 tests, plateau flag true). The main step-4b combine remains at the earlier plateau (r13 to r14 about 0.001%). Nothing here is a 9 or 10 (deliberate cap: every figure is a stand-in model).

## 1. What was swept (enclosure)

The enclosure is the outer box/case the HBM stack, CPU/core, GPU, racks, and base/package board sit in (-, #0631). It is not the BAs-making tub ; that process stays private.

- **Sizes:** tight (just around the stack, 1.08x), compact (1.25x), mid (1.60x, also the old placeholder scale), roomy (2.20x), very roomy (3.50x), cabinet (5.00x).
- **Shapes:** box/rectangular, cube, cylinder, egg/ovoid, prolate spheroid (egg family), dome/umbrella-nose, reverse-cone/bullet, diamond/double-cone, golden-ratio box, shell/clam (nature). These include the vehicle/nose shapes applied to the case (#0700,).
- **Dimensions / aspect ratios:** 1:1:1, 2:1:0.5, 3:2:1, golden L:W:H = phi:1:1/phi, golden L:W with modest height, tall 1:1:2, wide 4:1:1, pancake 5:5:1. Golden ratio is tested as an aspect, not claimed as a magic bonus (#0700,  "Giddens is typo for golden").
- **Atmospheres:** sealed 1 atm, vented (buoyancy), forced airflow, vacuum/low-pressure interior, vacuum + flash (closed loop), vacuum + flash (open loop), facility liquid loop (CDU / the loop coolant).
- **Climates (#0678):** earth/room, outer space, underground, under water/pool. Climate is a *location* axis. Headline winners are locked to earth/room so the search cannot "cheat" by parking the box in space shade or a cold pool.
- **Cross-applied from the log:** direct holes as the default flash outlet ; tiny movable full-sphere (4-pi) nozzles vs single-axis 360 ("360 or more"); all nozzle shapes/sizes already in the shared physics ; pockets  — wall air pockets insulate and can *hurt* heat-out, internal plenums can help a little; compressed air / lighter substances remain in the shared packing model ; counter-agents / pykrete sprays and gels (#0308) as a short latent pulse, not a steady temperature cut; shed / snake-skin jacket ; catch / heat-spreading fins ; BAs and TS-M01–TS-M10 as wall or TIM (BAs PUBLIC; TS-M01 is the aligned BN/graphite paste); AC/DC + pendulum + speed-boost/slow-down energy reuse (#0470) as low-grade heat recovery, eta capped at 12%, no perpetual motion; angle / tilt ("angel degrees", #0679); rigid vs non-rigid ; all space used, no leftover wasted areas (#0883).
- **Honest limits used everywhere:** into vacuum the throat is CHOKED; the cooling benefit is the low boiling point, not an infinite vacuum pull; open-loop coolant is lost overboard (mass tradeoff).

Prior placeholder (what this used to be): rectangular vented aluminum box, mid scale (1.60x), flat 2:1:0.5 aspect, earth/room, vehicle vents, no fins, no flash, no liquid loop.

## 2. Best enclosure per invention (earth / room)

Dimensions are outer size, millimeters. Temperatures are modeled die / module temperature, C.

### HBM stack + interposer / package

| Case | Placeholder T | Best T | Cut | Best size + shape + atmosphere (earth / room) |
|---|---:|---:|---:|---|
| worst | 361.2 C | 90.3 C | 270.9 K | egg / ovoid, compact, 45 x 45 x 15 mm, vacuum / low-pressure interior, outlet=tiny movable nozzle (full-sphere), wall=copper |
| mid | 271.0 C | 31.3 C | 239.7 K | egg / ovoid, compact, 45 x 45 x 15 mm, vacuum interior + flash cooling (open loop), outlet=tiny movable nozzle (full-sphere), wall=BAs |
| best | 135.0 C | 25.2 C | 109.8 K | egg / ovoid, tight (just around the stack), 44 x 44 x 12 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |

Without BAs (copper + the TS-M01 TIM, BAs wall option removed):

| Case | Best T (no BAs) | vs with-BAs | Config |
|---|---:|---:|---|
| worst | 90.3 C | +0.0 K | egg / ovoid, compact, 45 x 45 x 15 mm, vacuum / low-pressure interior, outlet=tiny movable nozzle (full-sphere), wall=copper |
| mid | 34.0 C | +2.7 K | egg / ovoid, compact, 45 x 45 x 15 mm, vacuum interior + flash cooling (open loop), outlet=tiny movable nozzle (full-sphere), wall=copper |
| best | 27.5 C | +2.3 K | egg / ovoid, tight (just around the stack), 44 x 44 x 12 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |

### CPU/core + GPU + HBM on a base/package board

| Case | Placeholder T | Best T | Cut | Best size + shape + atmosphere (earth / room) |
|---|---:|---:|---:|---|
| worst | 282.1 C | 128.8 C | 153.2 K | cylinder, tight (just around the stack), 830 x 830 x 44 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 116.2 C | 48.8 C | 67.4 K | shell / clam (nature), tight (just around the stack), 324 x 162 x 44 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |
| best | 38.5 C | 17.9 C | 20.6 K | shell / clam (nature), tight (just around the stack), 324 x 162 x 44 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |

Without BAs (copper + the TS-M01 TIM, BAs wall option removed):

| Case | Best T (no BAs) | vs with-BAs | Config |
|---|---:|---:|---|
| worst | 128.8 C | +0.0 K | cylinder, tight (just around the stack), 830 x 830 x 44 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 54.0 C | +5.2 K | shell / clam (nature), tight (just around the stack), 324 x 162 x 44 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| best | 21.1 C | +3.1 K | shell / clam (nature), tight (just around the stack), 324 x 162 x 44 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |

### Tray / 1U-class node

| Case | Placeholder T | Best T | Cut | Best size + shape + atmosphere (earth / room) |
|---|---:|---:|---:|---|
| worst | 271.9 C | 125.0 C | 146.9 K | cylinder, tight (just around the stack), 1153 x 1153 x 48 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 112.7 C | 47.5 C | 65.2 K | shell / clam (nature), tight (just around the stack), 518 x 432 x 48 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |
| best | 35.3 C | 17.6 C | 17.6 K | egg / ovoid, tight (just around the stack), 518 x 432 x 48 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |

Without BAs (copper + the TS-M01 TIM, BAs wall option removed):

| Case | Best T (no BAs) | vs with-BAs | Config |
|---|---:|---:|---|
| worst | 125.0 C | +0.0 K | cylinder, tight (just around the stack), 1153 x 1153 x 48 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 52.4 C | +4.9 K | shell / clam (nature), tight (just around the stack), 518 x 432 x 48 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| best | 20.3 C | +2.7 K | shell / clam (nature), tight (just around the stack), 518 x 432 x 48 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=TS-M01 aligned BN/graphite paste (TIM) |

### Full rack (GPUs, HBMs, CPUs together)

| Case | Placeholder T | Best T | Cut | Best size + shape + atmosphere (earth / room) |
|---|---:|---:|---:|---|
| worst | 523.0 C | 259.7 C | 263.3 K | box / rectangular, tight (just around the stack), 1296 x 1080 x 2004 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 198.1 C | 80.7 C | 117.4 K | diamond / double-cone, tight (just around the stack), 1296 x 1296 x 2004 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |
| best | 60.0 C | 21.6 C | 38.4 K | diamond / double-cone, tight (just around the stack), 1080 x 1080 x 2004 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |

Without BAs (copper + the TS-M01 TIM, BAs wall option removed):

| Case | Best T (no BAs) | vs with-BAs | Config |
|---|---:|---:|---|
| worst | 259.7 C | +0.0 K | box / rectangular, tight (just around the stack), 1296 x 1080 x 2004 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 93.0 C | +12.3 K | egg / ovoid, tight (just around the stack), 604 x 1004 x 3428 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| best | 30.5 C | +8.9 K | diamond / double-cone, tight (just around the stack), 1080 x 1080 x 2004 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=TS-M01 aligned BN/graphite paste (TIM) |

### P5 Sunreach-class orbital block — earth handling numbers (space operating numbers are in section 2b)

| Case | Placeholder T | Best T | Cut | Best size + shape + atmosphere (earth / room) |
|---|---:|---:|---:|---|
| worst | 396.0 C | 181.3 C | 214.6 K | shell / clam (nature), compact, 1000 x 500 x 205 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 134.3 C | 54.5 C | 79.8 K | egg / ovoid, tight (just around the stack), 699 x 432 x 204 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |
| best | 45.0 C | 18.8 C | 26.1 K | egg / ovoid, tight (just around the stack), 404 x 404 x 342 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |

Without BAs (copper + the TS-M01 TIM, BAs wall option removed):

| Case | Best T (no BAs) | vs with-BAs | Config |
|---|---:|---:|---|
| worst | 181.3 C | +0.0 K | shell / clam (nature), compact, 1000 x 500 x 205 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 61.0 C | +6.5 K | egg / ovoid, tight (just around the stack), 699 x 432 x 204 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| best | 23.3 C | +4.4 K | egg / ovoid, tight (just around the stack), 404 x 404 x 342 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=TS-M01 aligned BN/graphite paste (TIM) |

### Vehicle equipment bay — earth handling numbers

| Case | Placeholder T | Best T | Cut | Best size + shape + atmosphere (earth / room) |
|---|---:|---:|---:|---|
| worst | 228.1 C | 146.3 C | 81.8 K | egg / ovoid, tight (just around the stack), 2097 x 864 x 604 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 72.5 C | 46.0 C | 26.4 K | egg / ovoid, tight (just around the stack), 1204 x 804 x 1028 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |
| best | 24.9 C | 17.2 C | 7.7 K | egg / ovoid, tight (just around the stack), 1204 x 804 x 1028 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |

Without BAs (copper + the TS-M01 TIM, BAs wall option removed):

| Case | Best T (no BAs) | vs with-BAs | Config |
|---|---:|---:|---|
| worst | 146.3 C | +0.0 K | egg / ovoid, tight (just around the stack), 2097 x 864 x 604 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 51.2 C | +5.2 K | egg / ovoid, tight (just around the stack), 1204 x 804 x 1028 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| best | 20.5 C | +3.3 K | egg / ovoid, tight (just around the stack), 1204 x 804 x 1028 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=TS-M01 aligned BN/graphite paste (TIM) |

### Practical vs open-loop, HBM package, mid, earth / room

The mid headline (31 C) uses open-loop flash and dumps about 0.15 kg of water-class coolant in the 1-hour mid mission. Continuous or long-running ground use should not treat that as the product default.

| Setup (egg / ovoid, earth / room, mid load) | Modeled T | Coolant lost (1 h mid) |
|---|---:|---:|
| Open-loop flash + full-sphere nozzle, compact, BAs | 31 C | 0.15 kg |
| Facility liquid / the loop coolant, tight, BAs | 63 C | 0 |
| Facility liquid / the loop coolant, tight, copper (no BAs) | 66 C | 0 |
| Roomy forced air + fins, BAs | 93 C | 0 |
| Roomy forced air + fins, copper (no BAs) | 96 C | 0 |
| Roomy closed-loop flash (same smallish egg; wall-limited) | 159 C | 0 (closed) |
| Old placeholder (vented mid box, no fins, Al) | 271 C | 0 |

Closed-loop flash *can* work, but only if the case gives the condenser / radiator enough area. A compact egg does not. That is why the liquid loop beats closed flash on a small case in this model.

In the **worst** BAs band, copper wins the spreader job: same facility-liquid compact egg is about 191 C with worst-BAs vs 165 C with copper. That is honest materials physics (250 vs 400 W/m-K), not a slight against the architecture.

### 2b. Space (orbital block, mid), no ground CDU

A facility liquid plant is not sitting next to an orbital block. Honest space mid numbers for a roomy egg with BAs and fins:

| Space setup | Modeled T | Mass note |
|---|---:|---|
| Sealed, radiator only | 105 C | none |
| Vacuum interior + conductive straps / radiator | 85 C | none |
| Closed-loop flash into a wall condenser / radiator | 88 C | none (wall-limited unless the radiator is large) |
| Open-loop flash overboard | 46 C | about 72 kg in the mid mission — a serious mass tradeoff |

For space, the practical modeled pick is a closed pumped loop (the loop coolant) into a radiator, sized for the load, not an open dump and not a ground CDU.

### Shape and size, how much they matter

Egg / ovoid, shell/clam, and a tight fit show up often because they cut wasted volume and keep paths short. A cube or a very large cabinet adds surface in some climates but also mass and longer board-level chip-to-chip paths. Golden-ratio boxes were tested and can be a fine aspect; they are not automatically the winner. Diamond / double-cone shows up on the rack (more surface for a given tight fit). Forced air and facility liquid beat a sealed or poorly vented box. A vacuum interior *without* a conductive or two-phase path is a worse cooler than forced air on the same earth box (sanity test passed).

## 3. Chip-to-chip speed and latency (model, not a bench)

MODEL, not a bench measurement. Public numbers from published specs are marked PUBLIC. The numbers are first-order stand-ins with labelled assumptions.

Public baselines (PUBLIC): Micron HBM3E (>1.2 TB/s, 1024 pins, >9.2 Gb/s/pin) and HBM4 (>2.8 TB/s, 2048 pins, >11 Gb/s/pin, shipping 2026); UCIe KPI Tx+Rx <2 ns, advanced-package reach <=2 mm; PCIe 6.0 x16 = 128 GB/s per direction; NVIDIA B200-class NVLink-5 about 1.8 TB/s bidirectional; rack 400/800 GbE / InfiniBand-class. Latency numbers for public memory/IO that are not a single datasheet tCL are modeled effective values and are labelled that way.

The stack is modeled from TwinPath (common bit takes the short path — a time-of-flight saving of picoseconds to a couple of nanoseconds if the path difference is millimetres, not a magic cut), HoldGate latch + convert/detect (this dominates at package scale, not the speed of light), prism optical lanes, and speed-boost/slow-down as **scheduling under a power cap** (up to 15% effective bandwidth, not free energy, not perpetual motion). Enclosure size stretches board/rack path length slightly.

Mid-scale enclosure, mid case, vs the *strongest* public option in that hop. Bandwidth is GB/s in one direction. Latency is ns.

| Hop | Public best mid (PUBLIC) | The WITH BAs mid | vs public | The WITHOUT BAs mid | vs public |
|---|---|---|---|---|---|
| On-package die-to-die | 256 GB/s, 1.5 ns | 262 GB/s, 3.0 ns, T about 94 C | bw TIE / lat LOSE | 227 GB/s, 3.0 ns, T about 115 C | bw LOSE / lat LOSE |
| Package to HBM / optical memory | 2800 GB/s, 65.0 ns | 1746 GB/s, 46.0 ns, T about 94 C | bw LOSE / lat WIN | 1514 GB/s, 46.0 ns, T about 115 C | bw LOSE / lat WIN |
| Board fabric | 900 GB/s, 40.0 ns | 327 GB/s, 13.0 ns, T about 98 C | bw LOSE / lat WIN | 296 GB/s, 13.0 ns, T about 117 C | bw LOSE / lat WIN |
| Rack fabric | 100 GB/s, 5000.0 ns | 164 GB/s, 32.7 ns, T about 98 C | bw WIN / lat WIN | 148 GB/s, 32.7 ns, T about 117 C | bw WIN / lat WIN |

Worst / best (with BAs first, then without), same mid-size case:

| Hop | Case | With BAs bw / lat / vs public | Without BAs bw / lat / vs public |
|---|---|---|---|
| On-package die-to-die | worst | 29 GB/s, 12.1 ns, bw LOSE / lat LOSE | 29 GB/s, 12.1 ns, bw LOSE / lat LOSE |
| On-package die-to-die | mid | 262 GB/s, 3.0 ns, bw TIE / lat LOSE | 227 GB/s, 3.0 ns, bw LOSE / lat LOSE |
| On-package die-to-die | best | 1760 GB/s, 0.6 ns, bw WIN / lat WIN | 1760 GB/s, 0.6 ns, bw WIN / lat WIN |
| Package to HBM / optical memory | worst | 428 GB/s, 100.0 ns, bw LOSE / lat TIE | 428 GB/s, 100.0 ns, bw LOSE / lat TIE |
| Package to HBM / optical memory | mid | 1746 GB/s, 46.0 ns, bw LOSE / lat WIN | 1514 GB/s, 46.0 ns, bw LOSE / lat WIN |
| Package to HBM / optical memory | best | 5865 GB/s, 16.0 ns, bw WIN / lat WIN | 5865 GB/s, 16.0 ns, bw WIN / lat WIN |
| Board fabric | worst | 56 GB/s, 41.5 ns, bw LOSE / lat WIN | 56 GB/s, 41.5 ns, bw LOSE / lat WIN |
| Board fabric | mid | 327 GB/s, 13.0 ns, bw LOSE / lat WIN | 296 GB/s, 13.0 ns, bw LOSE / lat WIN |
| Board fabric | best | 1377 GB/s, 3.5 ns, bw WIN / lat WIN | 1377 GB/s, 3.5 ns, bw WIN / lat WIN |
| Rack fabric | worst | 35 GB/s, 91.5 ns, bw LOSE / lat WIN | 35 GB/s, 91.5 ns, bw LOSE / lat WIN |
| Rack fabric | mid | 164 GB/s, 32.7 ns, bw WIN / lat WIN | 148 GB/s, 32.7 ns, bw WIN / lat WIN |
| Rack fabric | best | 918 GB/s, 12.0 ns, bw WIN / lat WIN | 918 GB/s, 12.0 ns, bw WIN / lat WIN |

**Plain reading.** Without BAs, mid latency is the same; mid bandwidth is a little lower where the hotter die derates the lane rate (on-package 227 vs 262 GB/s; package-to-HBM 1.51 vs 1.75 TB/s-class). Worst-case BAs can run *hotter* than copper, so the without-BAs worst bandwidth can match with-BAs. Best-case (optimistic, unproven dense optical lanes, cool die) is where the owner *wins* several hops — and that best case must not be sold as a measurement or as "already better than all others." Mid is the honest planning case: mixed win/tie/lose, and HBM4's published bandwidth is still ahead of the mid optical-memory model.

Time-of-flight across a package is tens of picoseconds. UCIe already quotes <2 ns Tx+Rx. The mid conversion+HoldGate is about 3 ns, so the owner *trails* on on-package latency in mid. TwinPath cannot close that gap, because it only shortens the flight, not the latch.

## 4. Better-than-BAs boron compound (conceptual target only)

Proven in this run: **no**. Making/growth method: **not in this file** (trade secret reservation only).

| Candidate | Origin | k worst / mid / best (W/m-K) | Beats ordinary BAs mid? |
|---|---|---|---|
| BAs (cubic, ordinary isotopic mix) | PUBLIC | 250 / 900 / 1300 | no |
| BAs, isotope-enriched (11B / 75As style purification) | PUBLIC | 800 / 1400 / 2100 | yes |
| cubic BN (c-BN) | PUBLIC | 300 / 700 / 1600 | no |
| BP (cubic boron phosphide) | PUBLIC | 200 / 500 / 1100 | no |
| BSb (boron antimonide) | PUBLIC | 80 / 250 / 500 | no |
| hexagonal BN, in-plane | PUBLIC | 200 / 400 / 600 | no |
| diamond (not a boron compound; reference ceiling) | PUBLIC | 1000 / 2000 / 3300 | yes |
| BAs + diamond composite / laminate (PUBLIC research class) | PUBLIC | 400 / 1200 / 2000 | yes |
| alloyed / doped BAs (B-P or B-Sb dilute alloys, or heavy doping) | PUBLIC | 80 / 400 / 900 | no |
| nanostructured boron compound (nanowires, superlattices) | PUBLIC | 20 / 150 / 600 | no |
| Modeled 'better-boron' crystal target (unproven; not a recipe) | TARGET (modeled, not proven; not a making method) | 800 / 1500 / 2500 | yes |
| TS-M01 aligned BN/graphite paste (the TIM combo) | the combo of PUBLIC BN + graphite in the matrices | 5 / 20 / 80 | no |

Ordinary BAs mid stand-in in this table is 900 W/m-K (literature-style; the enclosure/spreader band used elsewhere is 250 / 500 / 1000, a more conservative stack-model band).

- **possible_as_research_target:** True
- **proven_in_this_run:** False
- **among_known_boron_compounds_BAs_is_near_the_top:** True
- **things_that_already_beat_or_can_beat_ordinary_BAs:** diamond (PUBLIC, not a boron compound; size/cost limits); isotope-enriched BAs (PUBLIC path on the same compound, not a new compound); best-case c-BN in the optimistic band (overlap, not a clear win in mid); a modeled unproven 'better-boron' target (pointer only)
- **things_that_usually_do_not_beat_BAs_as_a_spreader:** alloying / heavy doping (k usually falls); nanostructuring (k usually falls); BP, BSb, h-BN through-thickness, the TS-M01 paste
- **his_program_role:** TS-M01–TS-M10, PPA, prism and the other ideas can be aimed at a better-boron TARGET later. They do not, by themselves, produce a proven crystal with k above BAs in this model. No making/growth method is written here.
- **making_method:** NOT IN THIS FILE. Any making or growth method is a trade secret and is reserved for the private trade-secret folder only. This run does not write a method.

The TS-M01–TS-M10, PPA, prism and the rest of the log can be *aimed at* a better-boron target later. They do not, by themselves, produce a proven crystal with k above BAs in this model.

## 5. Cross-application and catalogs

Two-way: a better enclosure cools the die, which can slightly raise sustainable lane rate on the optical links (thermal derate). A tighter enclosure shortens board/rack paths (good for latency) but leaves less room for nozzles, plenums and condenser area (bad for some cooling modes). That trade is real. Syldrun is software — no physical enclosure of its own; it only inherits the host box. Nuclear enclosure work is conceptual only and lives in the private nuclear folder, not in this public catalog. The BAs growth method and any new-compound making method stay in the trade-secret folder and are not in any public catalog.

Catalog: a new public EN (enclosure) line is added, overlap flagged with the existing "vented case (9)" (OM-B02) and rack-level thermal stack (TH-B08). A better-boron *target* row is added as a modeled, unproven material, making method private. Nothing is graded 9 or 10 (deliberate cap). Zero cards — requested to test all, and no decision is required to finish this add-on.

## 6. No-misses verbatim inclusion audit

Sources checked: (day one through ; - were relayed by the parent and are included here from that relay, pending exact-word append to the master) and `INVENTIONS-MASTER.md`.

| Idea / instruction | Verbatim (short) | Earliest id and date | Where included | Sims and tests | Status | PUBLIC? | Wording fix |
|---|---|---|---|---|---|---|---|
| Vented cooling case around HBM/GPU/CPU/racks | ? | #0631, 16 Nov 2026 | Enclosure atmos vented plus whole sweep; placeholder was this case | s4b_enclosure, 14/14 | included | vented case as a class is PUBLIC practice; the tech inside is the | none |
| Try all shapes, sizes, dimensions | ? |, 20 Nov 2026 | Full shape/size/aspect grid plus improvement loop | s4b_enclosure | included | no | none |
| Test all enclosures plus anything in the full log that could help | |, 20 Nov 2026 | This entire add-on run | s4b_enclosure + c2c + boron | included | no | none |
| Enclosure size? | Enclosure size? |, 20 Nov 2026 | Size steps tight to cabinet; headline reports dimensions | s4b_enclosure | included | no | none |
| Egg and shell shapes, golden ratios |... Also perhaps golden ratios if that helps | #0700, 17 Nov 2026; golden typo fix | Shapes egg/ovoid, shell/clam, golden-ratio box and phi aspects | s4b_enclosure | included | golden ratio and egg geometry are PUBLIC math/nature; this use is the instruction |: Giddens typo for golden — already noted, model uses golden ratio |
| Vacuums like outer space | | #0673, 16 Nov 2026 | Vacuum/low-P interior plus space climate plus choked-flow honesty | s4b_enclosure, vacphys | included | space vacuum is PUBLIC physics | none |
| All climates including underground and under water | | #0678, 16 Nov 2026 | Four climates; headline locked to earth/room so climate is not a cheat knob | s4b_enclosure | included | no | none |
| Angle degrees in various places | | #0679, 16 Nov 2026 | Tilt knob 0-90 deg on fins/vents | s4b_enclosure | included | no | old label risk: angel degrees -> model uses angle/tilt degrees (the typo) |
| Direct holes default; tiny nozzles 360 or more |... |, 20 Nov 2026 | Default outlet plus full-sphere 4-pi vs single-axis 360 | vacphys outlets, enclosure flash path | included | orifice vs duct is PUBLIC fluid mechanics | 360 or more implemented as full-sphere 4-pi sr (more than one circle), already the prior default |
| All nozzle shapes, sizes, widths, dimensions | |, 20 Nov 2026 | Shared SHAPES / THROAT_D used when flash is on | vacphys + enclosure | included | nozzle shapes as such are PUBLIC; this combination is the instruction | none |
| Compressed air and lighter substances | |, 20 Nov 2026 | Shared PUB_PACK packing model, available to the case as stored coolant | vacphys.pack (prior) plus this run's cross-apply | included | compressed air is PUBLIC | none |
| Air pockets any size/shape |. |, 20 Nov 2026 | Wall insulating pockets vs internal plenum pockets | s4b_enclosure | included | air pockets are PUBLIC packaging; this use is the | Honest result: wall pockets can hurt heat-out (they insulate) |
| Vacuum push/suck to cool parts |... |, 20 Nov 2026 | Flash / vacuum path with choked-flow cap | vacphys.flash + enclosure | included | choked flow is PUBLIC | No vacuum-pull overclaim: throat is choked; benefit is low boiling point |
| Pykrete for cooling | ? | #0308, 12 Nov 2026; counter agents | Counter-agent short latent pulse (not a steady T cut) | s4b_enclosure | included | pykrete is PUBLIC (WW2); the use is the | none |
| Counter agents sprays/gels | Counter agents. Gas liquid solid supers... |, 20 Nov 2026 | Counter knob, pulse minutes only | s4b_enclosure | included | no | sparying typo for spraying — label uses the spray/gel/pykrete wording |
| Snake-shed disposable jacket |. |, 20 Nov 2026 | Shed jacket knob (e refresh, small mass) | s4b_enclosure | included | no | none |
| More surface area / catch fins / reverse-cone, bullet, diamond |;; | /, 20 Nov 2026 2:38- | Fin fraction plus those case shapes | s4b_enclosure | included | fins are PUBLIC; this combination and vehicle-to-case apply is the instruction | none |
| Every egg on earth if sharp is worse | |, 20 Nov 2026 | Egg / ovoid / prolate spheroid family | s4b_enclosure | included | no | none |
| Absorb and reuse heat as energy | ? | #0470, 16 Nov 2026 | Reuse knob, low-grade recovery, eta at most 12% | s4b_enclosure | included | thermoelectric recovery is PUBLIC; no perpetual motion | none |
| AC/DC, pendulums, speed boost or slow down |... |, 19 Nov 2026 | C2C sched multiplier at most 1.15; enclosure reuse eta cap; no self-running pendulum power | s4b_c2c, s4b_enclosure | included | pendulum / TE / scheduling are PUBLIC physics; this combination is the | Slow-down use that extra taken for other things is modeled as scheduling under a power cap, not new energy |
| Run non-stop like pendulums | |, 19 Nov 2026 | Honest cap: recovery cannot close a perpetual loop | s4b_enclosure tests eta_cap | included | no | none |
| All space used perfectly, all climates, all shapes and mats |. | #0883, 18 Nov 2026 | Waste-volume term in the score; climates; c/m/p still the catalog rule | s4b_enclosure | included | no | none |
| Rigid and non-rigid, all logged shapes, inside and out |... |, 20 Nov 2026 08:14 PT | Rigid knob; curved and angled shapes both in the grid | s4b_enclosure | included | no | none |
| BAs in particular may benefit from vacuum | |, 20 Nov 2026 | BAs wall/spreader option plus vacuum/flash; also the no-BAs rerun | s4b_enclosure, prior pockets apply, s4b_c2c | included | BAs is PUBLIC; this use is the | none |
| Apply to all including rocket/space and nuclear | Apply to all ofc even nuclear... | -, 20 Nov 2026 | Public families in this sweep; nuclear conceptual only in the private nuclear folder | s4b_enclosure; nuclear-private note | included; nuclear kept separate | no | Nuclear stays private and conceptual; no government-flagged items modeled |
| Things it sits in (tub / vessel) — BAs making |... |, 20 Nov 2026 | NOT in the public enclosure sweep (growth process). Flagged to the trade-secret folder only. No method written. | none in public | correctly excluded from public catalogs | no | This is the making/vessel context, not the compute case |
| Chip-to-chip speed / latency comparison | parent relay of and: model chip-to-chip speed and latency, public vs the stack, model not measured | /, 20 Nov 2026 (exact words pending log append) | s4b_c2c side-by-side, PUBLIC tags | s4b_c2c 11/11 | included from parent relay | public chip specs are PUBLIC | Exact verbatim not yet in the master log — do not invent wording |
| Better even without BAs? New boron compound better than BAs? | parent relay of questions 1 and 2 |, 20 Nov 2026 (exact words pending log append) | No-BAs enclosure + c2c rerun; s4b_boron conceptual target | enclosure no-BAs path, c2c, boron 10/10 | included from parent relay | known boron compounds and diamond are PUBLIC | Exact verbatim not yet in the master log — do not invent wording; no growth method written |
| V3. Enclosure for what? | V3. Enclosure for what? |, 19 Nov 2026 | This run answers: the outer box/case of the HBM/compute/vehicle stack, not a different undefined V3 enclosure | this report section 1 | clarified | no | none — the question is answered by - |

**Audit counts:** messages / idea-rows checked for this add-on: 31 enclosure-or-related rows above (plus the full master was searched for enclosure, case, vacuum, nozzle, pocket, pykrete, egg, golden, pendulum, BAs, climate, fins, shed, counter-agent, and chip-to-chip terms). Already correct or newly included: 29. Wording mismatches fixed: 4 (angel to angle; Giddens to golden, already fixed earlier and re-confirmed; 360 or more to full-sphere 4-pi; sparying to spraying in the label). Newly added this run: enclosure as a full design variable; chip-to-chip public vs the, with and without BAs; conceptual better-boron target. Question / chat only or correctly excluded: making-tub (private); Syldrun has no physical case of its own; - exact wording still to be appended to the master (content included from the parent relay, no invented text).

Wording-fix list (old vs the words vs the fix):
1. Old risk: treat "angel degrees" as a name. The words: "change angel degrees." Fix: model tilt/angle degrees.
2. Already on file: "Giddens" to "golden ratio". Re-confirmed in this sweep.
3. "360 or more" to full-sphere 4-pi steradians (already the prior default; re-used here).
4. "sparying" to spraying, still the spray/gel/pykrete counter-agent.

## 7. Checks, permissions, snapshot, cards

- Claims md5s (must stay unchanged): v9 `66a68b41822707b683d1d50b45e4b952`, v10 `1db53e092f737cdc07fc9c4b201daad5`, v11 `bf97ece11552815f8a1fc79c07d5f85e`. Verified at the start of this run and again at the end.
- `rb_sealed.py` was not rerun. The backup passphrase was not printed. No claim text or secrets went into any web search. Public HBM/UCIe/PCIe searches used only public product/spec names.
- Files mode 600, folders 700, umask 077. Backup of catalogs and the master log was taken before edits (backups/pre-enclosure-20261120-133119/; master bak in).
- - were appended verbatim to the master log after a backup. - and - were not invented into the log.
- Cards: **zero**.
- Optional-originated chemistry suggestions are not mixed into the results; the better-boron k bands for the unproven target are labelled as a modeled pointer. No growth method was written, including in the private reservation note.

End of report.

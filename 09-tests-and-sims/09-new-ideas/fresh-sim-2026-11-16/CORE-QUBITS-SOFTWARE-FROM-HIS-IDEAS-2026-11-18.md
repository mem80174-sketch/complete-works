# Core, qubits and software: what the ideas already answer (18 Nov 2026, ; software section updated)

[Chat quote omitted]

Status words: **SOLVED-BY-the-WORDS** (the words and saved sims answer it), **PARTLY** (part answered, the open part is stated as an open problem), **OPEN** (nothing of the applies). (A) = a public figure or assumption, not the. Worst / middle / best = your standing three-case rule (18 Nov). Everything here is read-only: no claims, drawings, catalog or sends were touched. Counsel judges inventorship; this is a map, not a legal call.

## 0. What you told me to do, in your words

- 16 Nov 2026,:  (IDEA-PRISM-OPTICAL-STACK.md, 16 Nov 2026 entry).
- 17 Nov 2026, (card answer): "the design aims to design my own new CPU", and "Add quantum computer control racks as a use".
- 17 Nov 2026,: .
- 17 Nov 2026,: "." Also "."
- 18 Nov 2026,: "."
- 18 Nov 2026,:  (the pool instruction; verified earlier in QUESTIONS-RESOLVED).
- 18 Nov 2026,: . 

## 1. The pieces used (key, date, source)

| Key | The piece | Date and words | Source file |
|---|---|---|---|
| HG | HoldGate latch (holds a bit until it changes) | 12 Nov 2026, | IDEA-PRISM-OPTICAL-STACK.md; CONCEPT; claims 1 to 3, 15 to 20 |
| TP | TwinPath (the bit value picks a short or long path) | 12 Nov 2026,: "." | IDEA log; claims 10, 137, 145 |
| BN | Bounces for delay | 12 Nov 2026,:  | IDEA log; CONCEPT 9.4 |
| LG | Laser pulsed with the storage (light only on a change) | 13 Nov 2026,:  | IDEA log; CONCEPT 23.15 |
| AS | Activity signal and rack signal | 16 Nov 2026, | IDEA log; claims 7 to 9, 85, 86 |
| TW | Towers, 1, 2, 4 up to 48 | 17 Nov 2026 | claims 13, 14, 48 to 52, 191 to 195 |
| SC | Shutters and lens-cycler gate timing | 17 Nov 2026,: " doct..." | IDEA log; claims 144, 145, 156, 170 to 172 |
| W1 | Open the gate one step early | 17 Nov 2026,: "." | IDEA log; claims 21, 169 to 172 |
| RR | Reroute around a failed column or a partly failed tower, sold as a lower tier; spare lanes | the A6 pick, 17 Nov 2026,: "A6: adopt as a tier route" | CONCEPT 11.7, 31; claims 94, 96 |
| RH | Radiation-hard latches (draft) | CONCEPT 11.3 | CONCEPT |
| CT | Cold-running path and latches (draft, with honest limits) | CONCEPT 11.4 | CONCEPT |
| TM | Path monitor (tamper) | CONCEPT 11.6 | CONCEPT |
| PU, FG, HC | Pumps, flood gates, hollow core (cooling) | 17 Nov 2026, 11:52 AM, 12:13 PM, | IDEA log |
| FAN | Fan space freed | 17 Nov 2026,: "." | IDEA log |
| QR | Quantum computer control racks as a use | 17 Nov 2026, 2:20 PM and (above) | IDEA log; CONCEPT 24.1 item 24, 29; claim 198 |
| KLC | Keys, locks, Swiss and grandfather clocks, overlapping rotating keys | 18 Nov 2026,: "..." and: "try all and combos" | KEYS-LOCKS-CLOCKS-2026-11-18.md |
| TREE | Tree and root manifolds, leaf veins, helices | 18 Nov 2026,: "..."; 17 Nov: "." | BIOMIMETIC-LIBRARIES-2026-11-18.md |
| MEDIA | Heating and cooling media, materials pool | 18 Nov 2026,; | HEATING-COOLING-MEDIA-2026-11-18.md |
| SF | Superfluids, to test with the stuff | 18 Nov 2026,:  | FULL-REPORT-REDO2 (sf_study) |
| PLACE | Places and climates | 16 Nov 2026,:  | IDEA log |
| TIER | Tiers: C/M/P, six sizes per generation, gens | 17 Nov 2026,: ".";: "." | IDEA log; REDO2 |
| SW | Software plan | 18 Nov 2026, 9:18 to | SOFTWARE-DESIGN-BRIEF-2026-11-18.md |

Finding that holds for everything below (CPU-FINDING, 17 Nov): you have an optical CPU package *around* a core, not a core. The ideas below are all of the "around" kind unless stated.

## 2. SECTION A: the CPU core

### 2.1 The 7 problems sent 11:10 AM

#### Problem 1. Understanding orders (decode, runs today's software, about 8 instructions per clock). Status: PARTLY

- **The ideas that apply directly:** QR/2:47 PM "first invent using all my words..." (the request itself); SW 9:40 AM answer ." (the same compatibility rule, stated for software); HG and TP carry bits to the core (the feed path only).
- **By combining:** TP (common value gets the short path) plus HG (hold until change) gives a bit lane that is quick for the most common value. That helps *delivering* an instruction word, not reading what it means.
- **Variants (the pieces only):** V1.1 core fed by towers over the links with decode left as someone else's block, the package your own (the "open or licensed core" in CPU-FINDING). V1.2 the same with the early gate on the instruction lanes. V1.3 TP short path for the most frequent instruction bits.
- **Sim:** not meaningful for decode (no decode in the words). The delivery side is in Problem 5.
- **Open problem OC1** (Section 5).

#### Problem 2. Doing the math (energy and time per operation; moving data costs more than math; heat per mm2; wire length). Status: PARTLY

- **The ideas:** the whole optical-link family replaces long wires: prism and light paths (12 Nov 2026), LG (light only on change), HG (the latch costs 0.005 pJ per bit in the model). Heat per mm2: the 1.0 W/mm2 heat rule, tree manifold and leaf veins (TREE, "12 to 42x lower pressure drop than a uniform tree" for the same channel volume, BIOMIMETIC), hollow core (HC), pumps (PU), cooling classes and media (MEDIA), fan space freed (FAN).
- **By combining:** short links where wires are long (the breakeven length below), gated so idle lanes cost nothing, with the tree manifold and hollow core carrying heat out of the dense spots.
- **Variants:** V2.1 optical links only beyond the breakeven wire length, on-die wires shorter than that. V2.2 V2.1 with gated light. V2.3 V2.2 with tree manifold and pumps on the hot spots. V2.4 V2.3 using the freed fan space for the pump and heat store.
- **Sim (the cpu_sim.py, Monte Carlo 20,000 plus low, base, high corners; results/cpu_sim.json). Worst / middle / best for today's Gen-1:**

| Measure | Worst | Middle | Best |
|---|---|---|---|
| Package power saved | 3.7% | 11.0% | 21.8% |
| Same-power speed gain | 1.05x | 1.17x | 1.45x |
| The optical link energy (pJ per bit; activity 100% / 50% / 25%) | 0.267 | 0.220 | 0.189 |
| Chip-to-chip link energy saved | 62% | 82% | 88% |
| On-die mesh wire energy saved | 14% | 45% | 63% |
| Breakeven wire length (links beat wires beyond this) | 9.5 mm | 7.3 mm | 6.2 mm |

  Near-term (Gen-2): power saved 4.1% / 11.7% / 22.4%; ceiling 4.7% / 12.3% / 23.1%. Monte Carlo today: 9.1% to 13.1% (10th to 90th percent), median 11.0%. Corners 3.7% to 21.8% bracket the Monte Carlo and a second method. Baselines are the public EPYC 9965 (192 cores, 500 W) and Xeon 6980P (A).
- **What is still open:** the arithmetic itself: **OC2**.

#### Problem 3. Keeping time (clocking; clock trees take about a third of power). Status: PARTLY

- **The ideas:** PF (latch lines paths up to one common timing reference, 12 Nov , claim 18); LG and AS (no change, no light, no idle tick on the link); SC and W1 (gate timing, open one step early); TP, BN (short path and bounces tune arrival); KLC: Swiss lever, balance wheel, grandfather pendulum, overlapping rotating keys (1:46 AM and , "try all and combos"); the spiral delay line from the nature library, joined to the TwinPath long path (TREE).
- **By combining:** the pulse train that times the memory links is the one reference the latches align to (combo pass 4.5); the escapement-style slow beat can serve as a slow reference.
- **Variants:** V3.1 common reference from the link pulse train. V3.2 V3.1 plus gated pulses (no change, no tick). V3.3 slow mechanical or MEMS beat as the slow reference, electronics doing the rest. V3.4 spiral delay lines as the tuned long path.
- **Sim:** the link energy at activity 100% / 50% / 25% (worst / middle / best) is 0.267 / 0.220 / 0.189 pJ per bit (today). From CONCEPT 23.15: Gen-2 power -49% to -51% at 10% activity and -24% to -25% at 50%, Gen-1 -23% to -25% at 10% and -12% at 50%, none at 100%, 0 to 1.6% for random data. Mechanical beats cannot be the core clock: the KEYS sim ceiling is about 1.9e8 events per second at 1 um features (short by 5.3x of 1 GHz) and the best window is about 45 ns.
- **Open:** a core clock or a core that needs no beat: **OC3**.

#### Problem 4. Guessing ahead (branch prediction 95 to 97%; security holes). Status: PARTLY (link level only)

- **The ideas:** W1 "Open gate 1 step early" (an early-open rule); TP (the more used value gets the short path, a frequency rule); AS (activity signal).
- **By combining:** the link is readied one step before an expected change, and the common value is the quick one. That is a *guess at the link*, with no thought about program flow.
- **Variants:** V4.1 early gate on lanes whose next value is likely a change. V4.2 TP short path for the common value. V4.3 both.
- **Sim:** not meaningful. The sims never model program branches, and none was invented for this.
- **Security holes:** TM (path monitor) flags a disturbed optical path; it is a link alarm, not a fix for guess-based leaks.
- **Open problem OC4.**

#### Problem 5. Feeding the core (memory to the math units with no stalls). Status: PARTLY (supply side strong; no-stall rules open)

- **The ideas:** the optical memory towers (TW) with 1, 2, 4 up to 48 towers; HG at the top of each tower; TP and bounces for timing; LG gated light; spare lanes (RR).
- **Sim (the cpu_sim towers, derated by the saved REDO2 TB/s survival of Gen-1 today: worst 0.27, middle 0.54, best 1.19 of paper). Cores a package could feed with no stall, at public per-core memory demand (A): 20 / 6.6 / 3.2 GB per second per core (worst / middle / best, from a bandwidth-hungry load, a Xeon 6980P ratio, an EPYC 9965 ratio):**

| Package (Gen-1 today) | Paper TB/s | Worst TB/s (x EPYC) | Middle TB/s (x EPYC) | Best TB/s (x EPYC) | Cores fed worst / mid / best |
|---|---|---|---|---|---|
| 2 towers, 1,024 lanes | 4.61 | 1.26 (2.0x) | 2.50 (4.1x) | 5.49 (8.9x) | 63 / 379 / 1,714 |
| 2 towers, 4,096 lanes | 18.43 | 5.03 (8.2x) | 10.01 (16.3x) | 21.93 (35.7x) | 251 / 1,517 / 6,854 |
| 4 towers, 4,096 lanes | 36.86 | 10.06 (16.4x) | 20.02 (32.6x) | 43.86 (71.4x) | 503 / 3,033 / 13,707 |
| Gen-2 near, 4 towers, 4,096 lanes | 51.2 | 14.83 (24.2x) | 29.73 (48.4x) | 64.55 (105x) | 742 / 4,504 / 20,171 |

  These are upper bounds on bandwidth, not core counts. Memory delay cut in the corner sims is 16% / 22% / 31% (towers) against today's DRAM path. Compare: EPYC 9965 has 192 cores on 614 GB/s (3.2 GB/s per core).
- **What is open:** what stays near the core so it never waits (cache levels and rules, Q3): **OC5**.

#### Problem 6. Errors (heat, radiation, wear). Status: PARTLY

- **The ideas:** RR (spare lanes, reroute around a failed column or partly failed tower, sold as a lower tier, the A6 pick); RH (radiation-hard latches); TM (path monitor); cooling classes and places (PLACE, MEDIA); leaf-vein loops ("+22 percent channel length keeps 99 percent of terminals served at 5 percent random failures (a plain tree: 55 percent)", BIOMIMETIC, "your 'reroute around a failed column'").
- **Variants:** V6.1 5% spare lanes per tower plus reroute. V6.2 V6.1 with a failed tower sold as a lower tier. V6.3 V6.1 plus RH latches in radiation places. V6.4 leaf-vein loop for the light and coolant distribution.
- **Sim (new, core_sims.py S-B): chance a tower is whole after bonding, with lane failure rates of 4% / 1% / 0.1% (worst / middle / best, (A)):**

| Lanes per tower | Spares | Worst | Middle | Best |
|---|---|---|---|---|
| 1,024 | 0% | 0.0% | 0.0% | 35.9% |
| 1,024 | 5% | 94.97% | 100% | 100% |
| 2,048 | 5% | 98.79% | 100% | 100% |
| 4,096 | 5% | 99.91% | 100% | 100% |
| any | 10% | 100% | 100% | 100% |

  Without spares the tower is lost in the worst and middle cases, so spares are what make the towers buildable at those failure rates.
- **Open:** errors inside the core's own logic and storage from heat, radiation and wear: **OC6**. The radiation and cold latch notes are drafts with no numbers.

#### Problem 7. How many and how big (core count, size, mix per tier). Status: PARTLY

- **The ideas:** TIER (, workstation "bigger power and smaller chips and both"); 17 Nov: "."; C/M/P and cost, speed, ease tiers (18 Nov); TW tower counts; the package heat rule.
- **Bounds from the side:** Problem 5 table gives the most cores the feed could serve; the 1.0 W/mm2 rule limits cores per area; the tier ladder gives how many package classes exist.
- **Variants:** V7.1 core counts that fill each tier's feed (upper bound). V7.2 a smaller core count at a lower heat. V7.3 one core design in six sizes. 
- **Sim:** the feed bound only. The heat bound needs a core's watts per core, which is not in the words (public: EPYC 9965 500 W over 192 cores; Xeon 6980P 500 W over 128 cores (A)).
- **Open:** the actual count, size and mix: **OC7**. This is a spec choice that is the to make.

### 2.2 Recheck of Q1 to Q9f against everything of the

| Q | Item | What of the applies | Status | What remains open |
|---|---|---|---|---|
| Q1 | Core: fetch, know, run | feed path (TW, HG, TP, W1, AS); 2:47 PM "first invent using all my words..." | PARTLY | decode and run |
| Q2 | Math unit | same-or-different bit test, 0 and 1 arriving at different times (TP), early gate | OPEN | only a same-or-different test exists; no adder |
| Q3 | Cache levels | latch, tower, three placements, 1, 2, 4 to 48 towers | PARTLY | what lives in each level, what decides what stays |
| Q3b | Registers | HG holds a bit until changed | OPEN | nothing of the holds working numbers |
| Q4 | Core clock | PF common reference, W1, LG, SC, BN; KLC slow reference (ceiling 1.9e8 per second) | PARTLY | core clock or no clock |
| Q5 | Fan space | the 1:06 AM picks (battery or storage, heat store and loop, magnetic shielding, coil and pump); 2:47 PM "Maybe even not needing the fan" | SOLVED-BY-the-WORDS | none (every listed use is in) |
| Q6 | Qubit | nothing | OPEN | a 0 and 1 held at once |
| Q7 | Quantum errors | only classical fault tolerance (RR, RH, TM) | OPEN | catching and fixing qubit errors |
| Q8 | Cold fridge | CT, PU, FG, HC, cold space site, fibre-ice store, SF study (below) | PARTLY | the cold stage |
| Q9a | Quantum control and readout | QR rack; control paths, HG, W1; 2:23 PM words | PARTLY | which part of the warm-to-cold link is the |
| Q9b | Quantum timing reference | PF latch aligns to a reference | PARTLY | where a quantum timing reference comes from |
| Q9c | Quantum memory | HG holds a classical bit only | OPEN | storing a quantum state |
| Q9d | Photon sources and detectors | gated classical sources, detector plus latch | OPEN | single-photon or photon-pair sources and detectors |
| Q9e | Quantum sensing | change-only readout (LG, AS) | OPEN | what to sense and how |
| Q9f | Secure links | TM path monitor (classical) | OPEN | a link that tells when someone listens |

### 2.3 Q63 to Q66 and Q90 (core and qubit pieces from the 11 Nov list)

| Q | Short | The pieces | Status |
|---|---|---|---|
| Q63 | Smallest instruction set and how the two-path lane says which one | TP (value picks the path), HG | OPEN (a two-path lane only separates a 0 from a 1; an instruction set is not in the words) |
| Q64 | Math unit: add and carry with the difference test and unequal paths | same-or-different test, TP unequal paths | OPEN (nearest pieces only) |
| Q65 | A qubit: hold a 0 and 1 at once, undisturbed | none; cold pieces CT as support | OPEN |
| Q66 | The cold stage made smaller or cheaper with one pool thing | SF, HC, PU, MEDIA studies | PARTLY (see 3.4) |
| Q90 | Cold stage that is yours (superfluid, helium-3 limits) | SF; study results | PARTLY (see 3.4) |

## 3. SECTION B: qubits

Your own words give no qubit. They give a *use*: "Add quantum computer control racks as a use" (17 Nov 2:20 PM) and "use all my things... " (2:23 PM). Public anchors used for limits below, all (A), from published sources opened 18 Nov 2026: superconducting qubit coherence typically tens to about 100 us, a few over 300 us (arXiv 2606.10114 and 2602.12773); best published two-qubit gate fidelity about 99.99% in trapped ions (arXiv 2510.17286) and about 99.9% in superconducting; dilution refrigerators give tens of microwatts at 10 to 20 mK, about a milliwatt near 100 mK and at most a few watts near 4 K (arXiv 2601.03922).

### 3.1 Item by item

| Item | The ideas that apply (direct or combined) | Status | What remains |
|---|---|---|---|
| Qubit type | none | OPEN | OQ1 |
| Control and readout | QR rack (a use); fibre-fed control with no wired heat is published art, and the fibre claim is about the base of a package; HG and W1 time a gate for someone else's qubits; gated light (LG) | PARTLY | OQ2 |
| Error correction | only classical fault tolerance: RR spares and reroute, RH latches, TM link alarm; the classical side can hold data and time a gate for a decoder (combo 7.1, weak) | OPEN | OQ3 |
| Cold stage | CT cold-running path and latches (the draft limits); pumps, flood gates, hollow core and cold-site store on the warm side (combo 8.1 to 8.4); SF study | PARTLY | OQ4 |
| Linking qubits to the classical package | optical feed link, AS activity signal, fibre to the base, TM monitor; CT limits | PARTLY | OQ5 |
| Scaling per tier | TIER ladder, C/M/P, PLACE (cold space-facing site, radiator facing deep space, the A9 pick: concept only); control racks sized per tier | PARTLY | OQ6 |
| Quantum tech outside qubits (the 12:39 AM words) | memory, sources and detectors, sensing, secure links: only path monitor, gated change-only readout, space rack (combo 9e, 9f: weak) | OPEN | OQ7 |

### 3.2 Variants (the pieces only)

V-Q1 control rack with no fan: warm side cooled by PU, FG and HC with the freed fan space for a heat store (FAN). V-Q2 optical feed link from the classical package to the cold system with HG at the warm end and gated light. V-Q3 V-Q2 plus CT cold-running latches at an intermediate stage. V-Q4 rack in a cold space-facing site with the radiator facing deep space (A9, concept only). V-Q5 tier ladder: one rack node per tier from T1 to Best T4, C/M/P.

### 3.3 Sims

Not meaningful for the qubit, error correction or the readout: there is no qubit of the to model, and an invented one would be optional work. What does apply is already above: the warm-side feed bound (Problem 5 table) and the link energy (0.19 to 0.25 pJ per bit), which would be the *warm end* of any link.

### 3.4 Cold stage and superfluid study (Q8, Q66, Q90), from the 8:36 AM request

Saved sf_study results (FULL-REPORT-REDO2, the-only pool, worst / middle / best): superfluid helium (middle case) carries about 1.2 W/cm2 by counterflow (about 1.0 usable) against copper 0.002 W/cm2 (about 600 times); a boundary step of about 0.1 K at 0.1 W/cm2. Cooling the whole 4.1 kW package at 1.8 K would need about **6.8 / 3.8 / 2.3 MW** of electricity, so superfluid does not cool the package; it only suits a few watts at the cold stage. Whether any of the pieces makes a cold stage smaller or cheaper is open (OQ4).

## 4. SECTION C: software, the technical side (updated  with the 11:45 AM, 12:06 PM and 12:12 PM answers)

The plan words (SOFTWARE-DESIGN-BRIEF, 9:18, 9:40, 9:48, 10:00, 10:30,  18 Nov) answered the plan. The later answers add the mechanism at the level of a flow. They are logged verbatim in SOFTWARE-DESIGN-BRIEF-2026-11-18.md, Section 8F:
- 11:45 AM : " 🤔"
- 12:06 PM : ""
- 12:12 PM : ""
- 12:16 PM: ""
- 12:18 PM : " 😄"
- Status line : OS-A (translator) is PARTLY. The server-held list and the sealed two-sided matching zone are logged. Still open: (1) what each listed item becomes on the chip; (2) how to show the answers come out exactly the same, number for number, including when vendors change their lists.
- 12:20 PM: "?"
- Status line : this covers the signal or carrier used for matching inside the sealed zone, which fits the optical chip. OS-A open items 1 and 2 are unchanged.
- 12:22 PM : "?"
- Status line : this is a possible checking approach for OS-A open item 2 (showing the answers match), using echo or spectrum comparison. Still open: what exactly gets compared, and how a one-digit difference is caught. Item 1 is unchanged.
- 12:25 PM : ""
- 12:28 PM : ""
- 12:32 PM : ""
- 12:33 PM , about the 12:32 PM item: " 🤔 🙃" Logged as a REWORK of the earlier ideas, not a new idea. Original dates: 17 Nov 2026, 10:38 AM ("."); 17 Nov 12:10 AM (nature and shell shapes ""); 17 Nov 1:25 AM ("Or magnets?"), 1:29 AM (" 1:32 AM (magnetic fields); 18 Nov 7:35 AM ("..."); 18 Nov 8:07 AM ("."). The word "inverted" first appears in the 12:32 PM message.
- 12:33 PM : ""
- Status line : the colour-light matcher, the reverses, the routing versions and the full second pass are tested in Section 4.3b below (worst, middle, best). Result in one sentence: a colour or frequency key alone covers only about 16 / 95 / 698 distinct instructions (worst / middle / best), so it keys the roughly 300 basic ones only in the best case; a tag steered along the veins-style branching paths keys all the sizes tested; and no key, colour or other, makes the math bit-identical. OS-A open items 1 and 2 stay open.
- 12:45 PM : "3. Isn't this mine???"
- Status line : yes. The best matcher (a steered tag on veins-style 8-way branching paths, with HoldGate and TwinPath) is assembled only from the ideas, found by ranking only the ideas at the 12:33 PM request (""). OS-F is CLOSED as the selection from the ideas; it is not an open problem for the owner. The component sources: veins and leaf-vein loops (17 Nov 2026, 10:38 AM; 12:10 AM nature shapes); the tree and roots and helices (18 Nov, 7:35 AM; 8:07 AM "the tree"); the inverted tree, steered tag and pre-planned paths (18 Nov, 12:32 PM, a rework of those earlier ideas); HoldGate and gated laser (13 Nov, 12:19 AM); TwinPath, short and long paths (12 Nov, 7:27 PM); spares (the saved lane-spare idea); colour per layer (12 Nov, 7:41 PM); the carrier list (18 Nov, 12:20 PM); the reverses (18 Nov, 12:28 PM); and worst, middle, best (18 Nov, 7:47 AM). Which carriers to add inside the mix remains the choice from the ranked table in 4.3b. OS-A items 1 and 2 stay open.
- 12:45 PM : ""
- Status line : OS-F stays CLOSED as the current best (the design, selected from the ideas). Beating it is the ongoing goal: an ongoing improvement target, not a gap or an open problem. OS-A items 1 and 2 stay open.
- 12:48 PM : "?"
- Status line : OS-A items 1 and 2 are PARTLY addressed. Numbered IDs (primes, or odds and evens) in a fixed order can identify each instruction and fix the operation order, and a fixed order is a known way to make results the same on every run. Still open (hint-free): which basic commands are on the chip's list, and whether the equations also fix the rounding and precision. A quick worst, middle and best test is in the core report, Section 4.3c.
- 12:50 PM : ""
- Status line : read as: skip rounding, and use equations with primes, odds and evens (and 1s/0s and the alphabet) that leave no rounding, for both open parts of OS-A. Tested (single-code test); results are in the core report, Section 4.3d. OS-A items 1 and 2 stay PARTLY addressed and open as stated there.
- 12:51 PM : ""
- Status line : read as more exact codes to test: tally lines ("tiny lines"), Roman numerals and dots. Tested with the others in Section 4.3d of the core report.
- 12:51 PM : "Braille"
- Status line : Braille added to the exact-code test; tested with the others in Section 4.3d of the core report.
- 12:52 PM : ""
- Status line : done. All the exact codes were recombined with each other and with the prior best matcher (a steered tag on veins 8-way paths with HoldGate and TwinPath), every combination, worst, middle and best, ranked; method and results are in the core report, Section 4.3d.
- 1:03 PM : ""
- Status line : read as: the side stays whole (exact) and any rounding happens only on the vendor side, using odd/even or up/down rounding rules. Tested; results are in the core report, Section 4.3e. The rounding item of OS-A stays open as stated there.
- 1:04 PM : ""
- Status line : read as: set all values to 0 (a reset to a zero baseline) and restamp them, as an approach to the rounding, conversion and overflow items. Tested worst, middle and best; results are in the core report, Section 4.3e. Items stay open as stated there.
- 1:05 PM : "?"
- Status line : read as: values split into bits sent over the long and short paths with assigned delays so they arrive in the right order at speed. This repeats the earlier long path and short path ideas (12 Nov 2026, 6:47 PM, 6:53 PM, 7:27 PM and 8:07 PM; 16 Nov 2026, 5:25 PM) applied to values. Tested worst, middle and best; results are in the core report, Section 4.3e. Items stay open as stated there.

- 1:11 PM : ""
- Status line : read as: two keys enter the sealed zone, each tooth sits in a locked box with its own code, the lock opens when the key enters, and the two keys' teeth then mesh. Tested worst, middle and best; results are in the core report, Section 4.3f.
- 1:12 PM : "Also try multi 🔑"
- Status line : read as: more than two keys (the side, vendor side, a check key and more), all-must-mesh or a majority must mesh. Tested worst, middle and best in Section 4.3f of the core report.
- 1:12 PM : " 👌"
- Status line : read as: full combination the translator results so far into the best end-to-end setup. Done worst, middle and best; ranking in Section 4.3k of the core report.
- 1:15 PM : ""
- Status line : read as: the vendor side gets the rounded total and the side keeps the exact difference as a whole number, so exact = rounded + difference. Tested worst, middle and best (match to vendor-style, the side exact, storage cost of the difference, overflow); results are in Section 4.3h of the core report and the setup is in the ranking.
- 1:18 PM : "?"
- Status line : read as: both sides exchange data in bursts (volleys) while shielded (encrypted) and constantly moving (path, position, colour and key shift every volley). Tested worst, middle and best for delivery, observer exposure, latency and cost; results in Section 4.3g of the core report. Moving-target defence and frequency hopping are known art; the combination may still be the; counsel judges.
- 1:19 PM : ""
- Status line : read as: add prism-like bouncing and long/short split paths to the volleys to compensate timing, and confirm that all the timing ideas, secret ones included, are in the final pass. Done; the timing ideas used are listed by name and date in Section 4.3g of the core report. Secret details are not written in this brief.
- 1:20 PM : ""
- Status line : read as: use all the ideas, trade secrets included, in the final pass; keep secret details only in the sealed or internal files and name them only here. Done: nothing secret is described in this brief or in the core report; names and dates only.
- 1:28 PM : ""
- Status line : read as: confirm the clock and gear ideas and every other timing or mechanism idea are in; add keys with an x-axis and a y-axis (a two-axis key grid meshing on both axes) and try every combination with the other keys, timing and matchers. Done worst, middle and best: Section 4.3i of the core report (the clock and gear confirmation is there, with dates).
- 1:31 PM : ""
- Status line : read as: the physical principles of vanishing or invisible ink (a pattern that stays hidden until heat, light, a chemical or a voltage reveals it, and that fades or is erased) and of moving it with metals, electrons, charge or magnetic fields (electrochromic, electrophoretic, photochromic, thermochromic and magnetic-ink ideas), applied to data and keys in the sealed zone. Tested worst, middle and best and included in the combinations: Section 4.3j of the core report, with the earlier magnet and metal words and their dates.
- 1:21 PM : ""
- Status line : read as: the final pass draws on all the inventions and the newer ideas such as qubits, each marked as helping the translator or not. Done in Section 4.3k of the core report (marking from the tests; no new runtime for the other inventions).
- 1:21 PM : "Improve all possible"
- Status line : read as: improve every part of the translator setup as far as possible using the ideas. Done in Section 4.3k of the core report (return fire, spare routes, the early gate, the latch); what could not be improved is stated there.
- 1:22 PM : ""
- Status line: read as: runtimes only for the translator setup for now; runtimes for all inventions come later only if the translator succeeds and cannot be improved. Followed: no runtime was started for any other invention. message was not received verbatim by this agent; the scope is taken from.
- 1:30 PM : ""
- Status line: read as: item 13: self-erasing data or keys in the sealed zone; tested with in Section 4.3j.
- 1:36 PM : "ensure all combos are tried"
- Status line : read as: every combination of every stage is enumerated per stage and counted exactly; the method is in Section 4.3l.
- 1:36 PM : "Plus all ideas everyrhing"
- Status line : read as: every idea group since day one is in the final pass; the groups are listed in Section 4.3l.
- 1:41 PM : ""
- Status line : read as: nautilus whole, split pair and sliced taps, periodic-table cell code and key grid, and molecule node code and shape key are in Section 4.3l.
- 1:42 PM : "Assigning the info as weights"
- Status line : read as: the assigned-weights code and weight-ordered routing are in Section 4.3l.
- 1:43 PM : "Giddens ratio and pi"
- Status line: read as: corrected the first word to "Golden": golden ratio and pi as path spacing, spiral layout, key shapes and code spacing are in Section 4.3l.
- 1:45 PM : "full combination"
- Status line : read as: the final pass combines all the items and every past idea, worst, middle and best, and ranks the best overall (Section 4.3l).
- 1:48 PM : ""
- Status line : read as: item 17: game boards and rules as structures for keys, routing, matching and placement; Section 4.3l.
- 1:49 PM : "Mazes and games like dos"
- Status line : read as: item 17 extended: mazes (routes only the right key can solve) and Dos-style games. Ambiguity noted: read first as the number and colour matching card game Dos; classic DOS-era games (Minesweeper, Tetris, Pac-Man-style mazes, dungeon key-and-door games) were also considered and only the Minesweeper-style neighbour-count check was run (Section 4.3l).
- 1:49 PM : "Combine and try all"
- Status line : read as: all 17 items and every past idea tried together, worst, middle and best, and ranked (Section 4.3l).
- 1:54 PM : ""
- Status line : read as: item 19: every top combination run with the DMZ and directly (no DMZ), side by side on speed, match rate and exposure (Section 4.3l).
- 2:01 PM : ""
- Status line : read as: item 20: one-way relay (vendor, DMZ wipe to placeholder, the takeover erasing the previous CUDA, on to the app), with and without the DMZ (Section 4.3l).
- 2:02 PM : " 🙏"
- Status line : read as: report first, stating whether a solution was reached; the all-inventions improvement pass is launched separately and was NOT started in this pass (Section 4.3l).
- 2:14 PM : ""
- Status line : read as: item 21: a thin but very secure wall both sides' full codes pass through, are encrypted once they cross  side, so all processing can be applied while each stays encrypted on the opposite side and neither can take or see the other. The words were not received verbatim by this agent; the sentence is the parent's journal summary and is marked as a summary, not a quote.
- 2:15 PM : ""
- Status line : read as: item 21 corrected: the two sides' codes must bypass each other while crossing the thin wall (the earlier words 'bypassing each other'), unless they can shoot through each other. Tested both ways (bypass: separate lanes that never touch; shoot through: same space, opposite directions) in Section 4.3l, Result 7.
- (time not received; between 1:35 and 1:45 PM) : ""
- Status line : read as: item 14: puzzle-piece keys and structures (pieces join only where the edge shapes match, the whole picture is the check). Tested in the key-family stage, all combinations (Section 4.3l, Result 8). Logged late: it was missed in the first report.
- (time not received; between 1:35 and 1:45 PM) : ""
- Status line : read as: item 16: reflect the light by prism angles so it only reaches the correct places, sensors or signals; a passive router tested in all combinations (Section 4.3l, Result 8).
- (time not received; between 1:35 and 1:45 PM) : ""
- Status line : read as: item 18: brain signalling (sparse spikes, population vote, lateral inhibition) and storage that survives when the shape is opened, halved or in pieces; tested in all combinations (Section 4.3l, Result 8).
- 2:18 PM : " 😃😄🤗☺️💛💛💛"
- Status line : read as: the 1:22 PM and 2:02 PM asks again: max out all the inventions while the coding and software are finished. 'Double instructions' has no earlier source in the log and is read as the twice-given ask. The all-inventions pass (ALL-INVENTIONS-PASS-2026-11-18.md) is the answer.
- 2:30 PM : ""
- Status line : read as: item 22: shoot-through at different speeds and lengths, codes written as a mix of lines, dots and Braille in the shortest form, encrypted by the collision, then swapped or decrypted as they pass (and the reverse orders), staying encoded; tested in all combinations against item 21 and the DMZ winner (Section 4.3l, Result 9).
- 2:32 PM : ""
- Status line : read as: re-test every one of the ideas and combinations against the 19 open software items (STUBS-AWAITING-project.md), mark each solved, partly or still open, ask any still-open item again more simply and with a visual, then max all inventions (STUBS-VS-the-IDEAS-2026-11-18.md; ALL-INVENTIONS-PASS-2026-11-18.md).
- 2:37 PM : ""
- Status line: read as: item 23 (the words give the 3 brains): both sides' instructions pass encrypted, or shadow copies of both CUDA are passed along so each has the other's instructions; 3 big brains at the top delegate jobs (sphere, Venn diagram or boxes layout) to smaller ones that filter back when idle;. Logged late (it had not reached the testing agent). Tested in STUBS-VS-the-IDEAS-2026-11-18.md Section 10: shadow copies (four versions, checked against and, with conflicts recorded) and the sphere, Venn, boxes and pooled layouts, pushing down, pulling when idle and sending up.
- 2:44 PM : "Always reroute idles and extra energy appropriately"
- Status line : read as: runtime rule: reroute idle capacity and spare energy appropriately. Logged late; not yet tested (log fix only).
- 2:45 PM : "Never cheat steal or lie"
- Status line: read as: policy rule, with rules: never cheat, steal or lie. Logged late; a policy requirement, nothing to simulate.
- 2:45 PM : ""
- Status line : read as: runtime and policy rule: be as helpful and useful as possible, always learn and self improve (as in). Logged late; learning was tested in STUBS-VS-the-IDEAS-2026-11-18.md Section 8b.
- 2:38 PM : ""
- Status line : read as: recombine all of the ideas against the 19 open software stubs and say, if possible, whether invented a new CUDA: STUBS-VS-the-IDEAS-2026-11-18.md Sections 4 and 5 (this is a separate message from item 23, which is).
- 2:39 PM : ""
- Status line : read as: the top-level command rules for the whole stack: R1 never take others' data and keep only the; R2 always protect all data; R3 always run perfectly. Applied as acceptance tests to every combination (STUBS-VS-the-IDEAS-2026-11-18.md Section 6). Not read as the per-instruction command list (stubs 1 and 2 stay open).
- 2:41 PM : ""
- Status line : read as: the answer to the command-list stub: all math, data moves and compares become the answers by the methods. Mapped class by class in STUBS-VS-the-IDEAS-2026-11-18.md Section 7 (stubs 1 and 2 moved from open to partly).
- 2:43 PM : "."
- Status line : read as: the runtime and scheduler rules ('orioer' read as 'priority'); tested with the brain delegation, TwinPath learning and save layouts (STUBS-VS-the-IDEAS-2026-11-18.md Section 8a, 8b). The 3 brains come from the words (item 23).
- 2:44 PM : "."
- Status line : read as: runtime rule: look out for outside interference and cut off; tested against the shielding stub and the security layer (Section 8c).
- 2:46 PM : "Self diagnostic and fixes"
- Status line : read as: runtime rule: self diagnostic and fixes, combined with the domino and mahjong checks and the cutoff; tested against the tools and diagnostics stub (Section 8d).
- 2:47 PM : ""
- Status line : read as: runtime rule ('thingd' read as 'things'): correct values with failsafes everywhere; the checks, retries, latch and self diagnostics combined, tested against all 19 stubs (Section 9).
- 3:00 PM : ""
- Status line : read as: answer to the overflow and exceptions stub (open item 4); tested in STUBS-VS-the-IDEAS Section 11 (stub 4 stays PARTLY, three gaps left).
- 3:04 PM : "?"
- Status line : read as: options A (kept, sealed shadows) and B ('only keep yours' dropped, all encrypted) for item 23; tested in Section 12 (A is best; winner unchanged).
- 3:05 PM : "Apply all this to everything software"
- Status line : read as: apply every settled answer and rule to every software layer and stub (Section 14; code updated).
- 3:05 PM : "And all combos"
- Status line : read as: run it in all combinations (Section 14: 1,152 setups).
- 3:08 PM : "."
- Status line : read as: answer to the short-path size stub (open item 12); the connection is modelled as a sealed, encrypted, key-locked internal link (no open backdoor, to keep  and); tested in Section 13 (SOLVED for the size; timer length still the).
- 3:15 PM : ""
- Status line : read as: answer to the pure-version stub (open item 18): the layer priority (parent's example stack: 1 apps, 2 libraries, 3 language, 4 compiler, 5 runtime/driver, 6 hardware floor), so runtime/driver, hardware floor, compiler, apps, libraries, language, plus extra layers if beneficial (quick dumps); tested in STUBS-VS-the-IDEAS Section 15 (stub 18 moved to PARTLY).
- 3:19 PM : ""
- Status line : read as: answer to stub 2 (what each instruction becomes): load/store to the memory plus a direct cloud server (sealed, encrypted), then add/subtract/multiply/divide or conversion to the codes; tested in STUBS-VS-the-IDEAS Section 16 (stub 2 stays PARTLY, other command classes open).
- 3:20 PM : " 😀"
- Status line : read as: addition to the pure-version stub 18: each layer filters, sorts or blocks before passing on; tested in Section 17 (stub 18 stays PARTLY; what each layer checks is open).

### 4.1 Item by item

| Item | The words (date) | Status | What remains |
|---|---|---|---|
| Apps just work (problem 1), runs today's code | 12:06 PM: ""; 9:40 AM: "." Test idea 11:45 AM | SOLVED-BY-the-WORDS (plan level) | the 11:45 AM test is not yet run |
| Translating other chips' code correctly (problem 2), translator | 12:12 PM flow: start on CUDA, pure in parallel while encrypted, shield, shuffle and swap, feigned steps, decrypt what is needed, run; 12:16 PM: pure-side servers hold a list of ; 12:18 PM: a DMZ locked and blocked from both sides; 12:20 PM: how things can match ; 12:22 PM: bouncing like radar, sonar or spectrums as a possible check; 12:25 to 12:33 PM: colour light whose frequency is the matcher, reverses, routing versions (rework of the earlier tree, vein, helix and magnet ideas), every combination (tested in 4.3b); 12:48 PM: numbered IDs (primes or odds and evens) in a fixed order (tested in 4.3c); 12:50 to 12:52 PM: no-rounding equations, primes, odds/evens, 1s/0s, alphabet, tally lines, Roman numerals, dots, Braille, recombined (tested in 4.3d); 1:03 to 1:05 PM: rounding on their side only, zero and restamp, timing-encoded values (tested in 4.3e); 10:30 AM answer 7: "." | PARTLY (protection, flow, the server-held list and the sealed matching zone answered) | OS-A: (1) what each listed item becomes on the chip; (2) how to show results are exactly the same, number for number, including after vendor changes |
| Runtime on the hardware | hybrids carry all of CUDA and all of the pure version, ""; boxes and a brain | PARTLY | OS-E: what runs where on the towers and packages at each tier |
| Hybrid to pure path | ""; 10:30 AM answer 3 (Segway) | SOLVED-BY-the-WORDS (plan and mechanism at flow level) | none beyond problem 5 |
| Coders use the special parts without knowing the internals (problem 3) | ""; "cryptologic codes to encase them"; "" (offered as options with "perhaps" and "and or") | PARTLY | OS-B |
| Splitting a big job (problem 4) | "strength of task plus or times duration"; "backdoor links to big job"; "" | PARTLY (the plus-or-times choice is the) | OS-C |
| Tier locking against cheaters (problem 5), enforcement | "?" | PARTLY | OS-D |
| Tier gating plan: who gets what, free and paid, where | S1 to S10 map, free S1 to S3 worldwide, S4 free in US, S5 and S6 paid abroad, S7 to S10 US only (10:30 and 10:46 AM) | SOLVED-BY-the-WORDS | none |
| Prices, forms, generations | 10:30 AM answers 5, 6, 9 | SOLVED-BY-the-WORDS | none |
| Name | "Can be answered later. Keep reminder." | OPEN (the choice, kept) | the reminder |

Software scoreboard (10 items): 4 solved by the words, 5 partly, 1 open (the name, the kept reminder).

### 4.2 The past ideas that extend these answers (the pieces only)

Full table with dates and sources: SOFTWARE-DESIGN-BRIEF-2026-11-18.md, Section 8H. Short form: overlapping rotating keys (1:46 AM and 6:43 AM) for unlock keys that overlap; layered, staggered access levels (Q45) for the tier ladder; "Open gate 1 step early" and shutters (17 Nov) for getting an unlock ready early and opening a section only while it is needed; HoldGate for a grant held until changed; TwinPath for common jobs on a short local path and rare heavy jobs on the long path to the brain, and for CUDA and pure side by side; activity signal for a box reporting busy or idle; tamper monitor and the hardware as the locked room; tree and leaf-vein loops for boxes, brain and a second route; spare lanes, reroute and the lower tier for a spare server and a lowest-hybrid fallback; tiers and US-only for which tiers need an unlock and where it runs.

**Variants (the pieces only):** V-S5 overlapping rotating unlock keys. V-S6 two servers with a reroute and the lowest hybrid as the fallback. V-S7 heavy jobs on the long path to the brain, common jobs short and local. V-S8 a section opened only while needed, then closed. V-S9 the lowest hybrid plugged into existing things as the test bench (the 11:45 AM idea). Earlier: V-S1 to V-S4 (starter hybrid keeps habits; middle hybrids from mid-tier parts; swap option; per-country test for S4).

### 4.3 Sims (new, work-sw-2026-11-18/: sw_sims.py, sim3.py, sim4.py; results sw_sims.json, sim3.json, sim4.json). Every parameter is (A), an assumption of mine, not the and not measured.

**Sim 1, scheduler: "strength times duration" against "strength plus duration" on synthetic job mixes.** 40 boxes (equal numbers of capacity 1, 2, 4, 8) and a brain of 3 servers at 10% / 20% / 30% of fleet capacity (worst / middle / best). Jobs arrive at random, strength and duration are lognormal; worst mix: heavy tail, strength and duration move together (correlation 0.7), load 90%; middle: independent, load 70%; best: lighter tail, correlation -0.3, load 50%. The "plus" score divides each by its median first (A). Both rules send the highest-scoring jobs until the brain runs at 70% (A); results are the mean of 30 runs. A random choice is the control. Mean response time in seconds (queue wait in brackets):

| Case | All local | Random | Times | Plus | Times minus plus (paired, 30 runs) |
|---|---|---|---|---|---|
| Worst | 4,893 (4,536) | 4,040 | 3,646 (3,303) | 3,605 (3,261) | +41 s, standard error 52, times better in 5 of 30 |
| Middle | 626 (539) | 347 | 218 (141) | 228 (152) | -10.7 s, standard error 1.7, times better in 27 of 30 |
| Best | 112 (62) | 52 | 45.1 (9.9) | 45.8 (10.7) | -0.71 s, standard error 0.08, times better in 30 of 30 |

The slowest 5% of jobs (95th percentile, s): worst 23,906 all local, 16,349 times, 16,313 plus; middle 2,668, 879, 918; best 413, 144, 146. At 50% and 90% brain load the picture is the same (times about 4% ahead in the middle case, 1 to 2% in the best case, plus 1 to 2% ahead in the worst case). "Idle while work waits" does **not** fall under either rule (worst 0.383 to 0.391; middle 0.317 to 0.439; best 0.492 to 0.671), because offloaded heavy jobs leave boxes empty while the brain queues; wait time and response time are the measures that move. Limits: both rules cut waiting by the same order; the gap between them is small, its sign depends on the job mix, and the plus rule depends on the scaling constants. The choice stays the.

**Sim 2, brain-and-boxes routing overhead.** Overhead per trip = two round trips + data in and out over the link + decrypt or unmix at the brain. Worst: 150 ms round trip, 12 MB/s link, 100 MB/s filter, 200 MB each way; middle: 30 ms, 125 MB/s, 1 GB/s, 20 MB; best: 3 ms, 1.25 GB/s, 10 GB/s, 2 MB. Result per trip: **37.6 s / 0.42 s / 0.0096 s** (worst / middle / best). Break-even job length (a job of strength equal to its box, brain server speed 16): worst 40 to 75 s; middle 0.45 to 0.84 s; best about 0.01 s. Share of a brain trip that is overhead for a strength-4 job of 1 s / 1 min / 1 h: worst 99% / 72% / 4%; middle 63% / 2.7% / 0.05%; best 3.7% / 0.06% / 0%.

**Sim 3, server-side unlock latency and offline risk** (one year, minute steps, 20 runs; client outages per year 24 x 6 h / 12 x 2 h / 4 x 0.5 h; server outages 6 x 6 h plus one 72 h outage / 3 x 1 h / 1 x 0.25 h; launches per day 0.5 / 3 / 10; check latency 350 / 80 / 15 ms (worst / middle / best)). Share of launches blocked, one server (two servers with a reroute in brackets):

| Policy | Worst | Middle | Best |
|---|---|---|---|
| Check at every launch | 3.08% (1.93%) | 0.354% (0.340%) | 0.034% (0.031%) |
| Lease 1 day, hard expiry | 2.53% (1.61%) | 0.114% (0.114%) | 0.007% (0.005%) |
| Lease 7 days, hard expiry | 0.98% (0.69%) | 0.027% (0.022%) | 0.001% (0.001%) |
| Lease 30 days, hard expiry | 0.35% (0.17%) | 0% | 0% |
| Lease 1 hour, overlapping refresh (V-S5) | 2.83% (1.80%) | 0.240% (0.227%) | 0.009% |
| Lease 1 day, overlapping refresh (V-S5) | 0.86% (0.11%) | 0% | 0% |
| Lease 7 days or more, overlapping refresh | 0% | 0% | 0% |

Added check time per launch: every-launch check 350 / 80 / 15 ms; with a 1 day overlapping lease about 4.6 / 1.0 / 0.2 ms on average. The lowest-hybrid fallback (V-S6) turns every blocked launch into a launch at the lowest tier, so blocked launches fall to 0 and the cost is the share shown above running degraded. A site with no connection at all (space, secure sites) needs a lease at least as long as its offline time (no sim).

**Sim 4, overhead of the 12:12 PM flow** (CUDA and pure side by side, encrypted shielding, shuffle and swap, feigned steps, decrypt only what is needed). Added time = run time x (parallel shadow + feigned steps + shuffle) + one decrypt of the working set + re-decrypts after eviction + key fetch. Worst: full parallel run (+100%), feigned steps +50%, shuffle +10%, 200 MB working set at 0.2 GB/s decrypt, 350 ms key fetch; middle: 25% shadowed, +15%, +3%, 20 MB at 2 GB/s, 80 ms; best: 5%, +3%, +1%, 2 MB at 20 GB/s, 15 ms. Overhead on run time with the parallel run / without it:

| Job length | Worst | Middle | Best |
|---|---|---|---|
| 1 s | 297% / 197% | 52% / 27% | 10.5% / 5.5% |
| 1 min | 164% / 64% | 43% / 18% | 9.0% / 4.0% |
| 1 h | 162% / 62% | 43% / 18% | 9.0% / 4.0% |

The long-job overhead is set by the share of work that is shadowed or feigned; the working-set decrypt only matters for jobs of a second or two.

### 4.3b Test of the colour-light matcher, the reverses, the routing versions, and every combination (work-match-2026-11-18/: sim_match.py, sim_reverse.py, engine.py, rank.py, summary.py; all numbers (A) unless taken from the saved models)

**What was tested (the words only).** Instructions enter as colour light. The light's frequency, or any combination of the other carriers, is the key that looks up the matching entry inside the sealed zone (the 12:18 PM DMZ) against the server-held vendor list (the 12:16 PM words). Nothing outside the ideas was added as a carrier, a route or a modifier.

**The pieces used, with dates and the words.**

| Piece | Date and the words |
|---|---|
| Colour, one wavelength per layer | 12 Nov 2026, 7:41 PM: "Color coding for each layer" (up to 16 colours per column in the saved model; per-layer wavelength taps are known art, see 4.4) |
| Colour, frequency, sound, vibrations, flashes, 1s and 0s | 18 Nov, 12:20 PM: "?" |
| Bounce, echo, spectrum | 12 Nov 2026 (folding or bouncing the shorter path); 18 Nov, 12:22 PM: "?" |
| Reverses | 18 Nov, 12:28 PM: "" |
| Routing: tags, roots, tree, veins, helices, magnets | 18 Nov, 12:32 PM:  |
| Spare channels and routes, HoldGate (skip repeats), TwinPath (common instructions on the short path) | the saved ideas from 12 and 13 Nov (spares, gated laser, short and long paths); used as modifiers |
| Worst, middle, best | 18 Nov, 7:47 AM: "" |

**Model, in plain words.** Forward means one symbol of N is sent (one colour, one flash slot, one echo bin, one tone). Reverse means a broad or steady input is split into channels and the pattern of lit channels is the key, so u channels give 2^u keys, but splitting costs 10 log10(u) dB of power. Channel spacing is set by crosstalk and by temperature drift at 6 sigma (silicon drifts about 80 pm per kelvin, about 10 GHz per K). Light budget starts from the saved 8.54 dB link loss and 2 to 4 dB for the splitter. Routing: a tag is put on the signal at entry; tree = steered branching, b ways per step, depth d, b^d leaves; roots = the inverted tree where both sides meet; veins = a tree with local loops (the saved model: 99% of terminals served at 5% failures against 55% for a plain tree); table = straight pre-planned routes; helix turns act as delay bins; magnetic tags attract complementary patterns. Worst / middle / best: fail rate 4% / 1% / 0.1%, filter width 25 / 10 / 5 GHz, drift 2 / 0.2 / 0.05 K, crosstalk -15 / -25 / -35 dB, launch power -3 / 0 / +3 dBm.

**Pass 1, part 1: colour or frequency alone, forward (how many distinct instructions can it key?)**

| Case | Channels that resolve | Covers 300? | Covers 2,000? | Covers 20,000? | Lookup error | Latency (fixed filters) |
|---|---|---|---|---|---|---|
| Worst | 16 | no (5.3%) | no (0.8%) | no (0.08%) | 1.0% | 20 ns |
| Middle | 95 | no (31.7%) | no (4.8%) | no (0.5%) | 2e-9 | 2 ns |
| Best | 698 | yes | no (34.9%) | no (3.5%) | 2e-9 | 0.2 ns |

The worst case matches the saved 16 colours. Tunable (not fixed) filters add about 100 microseconds per retune. Colour alone therefore keys the basic set only in the best case. Adding the other forward carriers multiplies the key count: colour x bounce x code reaches 300 and 2,000 in the worst case and 82% of 20,000.

**Pass 1, part 2: the reverses (white light split into the spectrum, and the reverses of the others) against the forward versions.** "Covers" is for 300 / 2,000 / 20,000. Reverse extra dB is the splitting cost. Error "with boost" is after adding that much launch power.

| Carrier | Case | Forward symbols | Forward covers | Forward err | Reverse covers | Reverse extra dB | Reverse err | Reverse err with boost | Latency ns |
|---|---|---|---|---|---|---|---|---|---|
| colour/frequency | worst | 16 | no/no/no | 1.0% | yes/yes/yes | 11.8 | 99.9% | 1.0% | 20 |
| colour/frequency | mid | 95 | no/no/no | 2e-9 | yes/yes/yes | 11.8 | 44.8% | 3e-8 | 2 |
| colour/frequency | best | 698 | yes/no/no | 2e-9 | yes/yes/yes | 11.8 | 3e-5 | 3e-8 | 0.2 |
| sound/vibration | worst | 8 | no/no/no | 9e-4 | no/no/no | 9.0 | 1.1% | 7e-3 | 1e+05 |
| sound/vibration | mid | 32 | no/no/no | 4e-10 | yes/yes/yes | 11.8 | 2e-7 | 6e-9 | 1e+04 |
| sound/vibration | best | 128 | no/no/no | 7e-36 | yes/yes/yes | 11.8 | <1e-15 | <1e-15 | 1e+03 |
| flashes | worst | 16 | no/no/no | 1.2% | yes/yes/yes | 0.0 | 17.1% | 17.1% | 1.6 |
| flashes | mid | 64 | no/no/no | 2e-3 | yes/yes/yes | 0.0 | 2.6% | 2.6% | 3.2 |
| flashes | best | 256 | no/no/no | 6e-7 | yes/yes/yes | 0.0 | 9e-6 | 9e-6 | 5.12 |
| bounce / echo bins | worst | 4 | no/no/no | 1.2% | no/no/no | 6.0 | 12.3% | 4.9% | 0.4 |
| bounce / echo bins | mid | 8 | no/no/no | 2e-3 | no/no/no | 9.0 | 1.9% | 1.4% | 0.4 |
| bounce / echo bins | best | 16 | no/no/no | 6e-7 | yes/yes/yes | 11.8 | 9e-6 | 9e-6 | 0.32 |
| 1s and 0s | worst | 2^15 words | yes/yes/yes | 3e-8 | yes/yes/yes (inverted word) | 0 (lit share 0.2 vs 0.8, energy x4.0) | 3e-8 | 3e-8 | 0.60 |
| 1s and 0s | mid | 2^15 words | yes/yes/yes | <1e-15 | yes/yes/yes (inverted word) | 0 (lit share 0.5 vs 0.5, energy x1.0) | <1e-15 | <1e-15 | 0.30 |
| 1s and 0s | best | 2^15 words | yes/yes/yes | <1e-15 | yes/yes/yes (inverted word) | 0 (lit share 0.5 vs 0.5, energy x1.0) | <1e-15 | <1e-15 | 0.15 |

Reading: reverse (split into the spectrum, pattern of lit channels as the key) covers all three sizes with only 9 to 15 channels for colour and flashes in all three cases, for sound from the middle case up, for bounce only in the best case, and for 1s/0s in all three. The price is power: 9.5 to 11.8 dB extra for colour, so at the same light the error is much higher (worst 99.9%, middle 44.8%, best 3e-5) and it needs the boost to be usable. Flashes carry no splitting penalty but are limited by timing jitter. 1s/0s work both ways with low error; the inverted word costs energy x(1-p1)/p1, x4.0 in the worst case.

**Pass 1, part 3: routing versions (tag on entry, find the match along pre-planned branching or helical paths or by magnetic attraction), need 20,000, no modifiers.** "Short" means it cannot key all 20,000. Success includes the key being found, failures of channels and paths, and detection error.

| Version | Worst | Middle | Best |
|---|---|---|---|
| tree, 4-way, steered (forward) | covers, success 65.5%, err 9e-02, light -9.5 dB, 8 ns | covers, success 92.3%, err 8e-06, light +0.5 dB, 0.8 ns | covers, success 99.2%, err 8e-09, light +8.9 dB, 0.08 ns |
| tree, 8-way, steered | covers, success 80.9%, err 8e-03, light -6.5 dB, 5 ns | covers, success 95.1%, err 5e-06, light +2.0 dB, 0.5 ns | covers, success 99.5%, err 5e-09, light +9.5 dB, 0.05 ns |
| tree, 8-way, broadcast (reverse) | covers, success 41.7%, err 5e-01, light -48.2 dB, 0.25 ns | covers, success 49.6%, err 5e-01, light -42.2 dB, 0.25 ns | covers, success 54.0%, err 5e-01, light -36.2 dB, 0.25 ns |
| roots (inverted tree, two sides meet), 4-way | covers, success 46.9%, err 1e-01, light -9.5 dB, 8 ns | covers, success 85.1%, err 2e-05, light +0.5 dB, 0.8 ns | covers, success 98.4%, err 2e-08, light +8.9 dB, 0.08 ns |
| veins (loops), 4-way | covers, success 75.4%, err 2e-01, light -11.3 dB, 8 ns | covers, success 99.9%, err 8e-06, light -0.4 dB, 0.8 ns | covers, success 100.0%, err 8e-09, light +8.5 dB, 0.08 ns |
| veins (loops), 8-way | covers, success 97.5%, err 2e-02, light -7.6 dB, 5 ns | covers, success 99.9%, err 5e-06, light +1.4 dB, 0.5 ns | covers, success 100.0%, err 5e-09, light +9.2 dB, 0.05 ns |
| pre-planned straight routes | short, success 7.3%, err 7e-09, light -1.8 dB, 0.3 ns | short, success 0.0%, err 0e+00, light +4.2 dB, 0.1 ns | short, success 0.0%, err 0e+00, light +10.2 dB, 0.05 ns |
| colour forward + tree 8-way | covers, success 69.0%, err 2e-01, light -10.3 dB, 24 ns | covers, success 96.1%, err 3e-06, light -1.9 dB, 2.3 ns | covers, success 99.7%, err 4e-09, light +4.6 dB, 0.22 ns |
| colour reverse (white light split), no routing | covers, success 0.0%, err 1e+00, light -18.1 dB, 20 ns | covers, success 47.4%, err 4e-01, light -10.6 dB, 2 ns | covers, success 98.5%, err 3e-05, light -3.4 dB, 0.2 ns |
| colour forward + veins 8-way | covers, success 74.1%, err 2e-01, light -11.2 dB, 24 ns | covers, success 99.0%, err 3e-06, light -2.3 dB, 2.3 ns | covers, success 99.9%, err 4e-09, light +4.5 dB, 0.22 ns |
| helix forward + veins 8-way | covers, success 91.9%, err 3e-02, light -8.0 dB, 4.8 ns | covers, success 98.8%, err 2e-03, light +0.4 dB, 2 ns | covers, success 99.9%, err 6e-07, light +8.4 dB, 2.59 ns |
| magnetic + veins 8-way | covers, success 0.0%, err 1e+00, light -5.2 dB, 1e+07 ns | covers, success 85.5%, err 6e-03, light +4.5 dB, 1e+06 ns | covers, success 98.5%, err 0e+00, light +10.5 dB, 1e+04 ns |
| magnetic alone (forward) | short, success 0.0%, err 1e+00, light -1.5 dB, 1e+07 ns | short, success 98.3%, err 7e-03, light +4.5 dB, 1e+06 ns | short, success 99.9%, err 0e+00, light +10.5 dB, 1e+04 ns |

Reading: the steered tree, roots and veins all key 20,000 in all three cases because b^d grows fast (8-way, 5 steps is 32,768 leaves). At 8-way steps veins give 97.5% / 99.9% / 100% against 80.9% / 95.1% / 99.5% for the plain tree. At 4-way steps veins give 75.4% / 99.9% / 100%, the tree 65.5% / 92.3% / 99.2% and roots 46.9% / 85.1% / 98.4%. So veins are the most dependable, in line with the saved leaf-vein result. Broadcast (reverse, light sent everywhere) fails: the light margin falls to -36 to -48 dB. Pre-planned straight routes alone are too few. A helix alone (forward) or a magnet alone (forward) cannot key 20,000; reverse helix and reverse magnet can in the middle and best cases only. Magnets take about 10 microseconds to 10 milliseconds per lookup.

**Pass 2: every combination, ranked.** Method: full enumeration, no pruning. Carrier sets: every mix of 1, 2 or 3 of the 7 carriers (colour, sound, flashes, bounce, 1s/0s, magnet, helix), each forward or reverse (378 sets), plus the empty set (no carrier; the tag is steered by the switches alone): 379 sets. Routing: 20 options (none; table; tree, roots, veins at branching 2, 4, 8; steered or broadcast). Modifiers: 8 (spares, HoldGate, TwinPath each on or off). That is 379 x 20 x 8 = 60,640 combinations per instruction need (300, 2,000, 20,000) and per case (worst, middle, best), run in about 8 seconds per need. Rank by: number of cases that cover the need, then worst-case success, then middle, then best, then light margin, then latency. Success is the chance a lookup is right and reachable. Latency is the lookup time with the HoldGate and TwinPath where used.

**Need 300 instructions.** Combinations tried per case: 60,640. Combinations that can key all 300 in all three cases: 60,288. Combinations that also reach 90% / 99% / 99.9% success in worst / middle / best: 44.

| Rank | Carriers | Routing | Modifiers | Success % (worst / mid / best) | Lookup error | Light margin dB | Latency ns |
|---|---|---|---|---|---|---|---|
| 1 | no carrier (tag steered by switches only) | veins8-steer | HoldGate+TwinPath | 99.1 / 99.96 / 100.00 | 3e-03 / 3e-06 / 3e-09 | -5.2 / +2.6 / +9.7 | 1.22 / 0.066 / 0.00333 |
| 2 | no carrier (tag steered by switches only) | veins4-steer | HoldGate+TwinPath | 97.5 / 99.94 / 100.00 | 2e-02 / 5e-06 / 5e-09 | -7.6 / +1.4 / +9.2 | 2.03 / 0.11 / 0.00555 |
| 3 | 1s/0s fwd | veins8-steer | spares+HoldGate+TwinPath | 95.4 / 98.98 / 99.98 | 2e-03 / 2e-06 / 2e-09 | -4.0 / +3.2 / +10.0 | 0.877 / 0.0616 / 0.00666 |
| 4 | sound fwd | veins8-steer | spares+HoldGate+TwinPath | 95.3 / 98.98 / 100.00 | 3e-03 / 2e-06 / 1e-09 | -4.0 / +3.2 / +10.2 | 4.06e+04 / 2.2e+03 / 111 |
| 5 | 1s/0s fwd | veins4-steer | spares+HoldGate+TwinPath | 95.1 / 98.96 / 99.98 | 3e-03 / 3e-06 / 3e-09 | -5.2 / +2.6 / +9.7 | 1.28 / 0.0836 / 0.00777 |
| best with colour | colour fwd | veins8-steer | spares+HoldGate+TwinPath | 90.1 / 99.94 / 100.00 | 6e-02 / 1e-06 / 2e-09 | -8.8 / -1.0 / +7.0 | 8.93 / 0.462 / 0.0222 |
| best, no routing | colour fwd + sound fwd + 1s/0s fwd | none | spares+HoldGate+TwinPath | 87.7 / 98.31 / 99.98 | 9e-03 / 2e-09 / 2e-09 | -5.9 / +1.3 / +8.4 | 4.06e+04 / 2.2e+03 / 111 |
| best with helix | helix fwd | veins8-steer | spares+HoldGate+TwinPath | 94.2 / 98.80 / 100.00 | 1e-02 / 2e-03 / 6e-07 | -5.6 / +1.6 / +8.9 | 1.14 / 0.396 / 0.285 |
| best with magnet | sound fwd + 1s/0s fwd + magnet rev | none | spares+HoldGate+TwinPath | 42.7 / 98.19 / 99.98 | 5e-01 / 1e-03 / 0e+00 | -1.5 / +4.5 / +10.5 | 4.06e+06 / 2.2e+05 / 1.11e+03 |
| best with a reverse carrier | 1s/0s rev | none | spares+HoldGate+TwinPath | 81.0 / 98.31 / 99.98 | 2e-08 / 0e+00 / 0e+00 | -1.5 / +4.5 / +10.5 | 0.146 / 0.0396 / 0.00999 |
| best with roots | colour fwd + sound fwd + 1s/0s fwd | roots2-steer | spares+HoldGate+TwinPath | 87.6 / 98.31 / 99.98 | 9e-03 / 2e-09 / 2e-09 | -5.9 / +1.3 / +8.4 | 4.06e+04 / 2.2e+03 / 111 |

**Need 2,000 instructions.** Combinations tried per case: 60,640. Combinations that can key all 2,000 in all three cases: 60,008. Combinations that also reach 90% / 99% / 99.9% success in worst / middle / best: 68.

| Rank | Carriers | Routing | Modifiers | Success % (worst / mid / best) | Lookup error | Light margin dB | Latency ns |
|---|---|---|---|---|---|---|---|
| 1 | no carrier (tag steered by switches only) | veins8-steer | HoldGate+TwinPath | 98.6 / 99.95 / 100.00 | 6e-03 / 4e-06 / 4e-09 | -6.4 / +2.0 / +9.5 | 1.62 / 0.088 / 0.00444 |
| 2 | 1s/0s fwd | veins8-steer | spares+HoldGate+TwinPath | 95.1 / 98.96 / 99.96 | 3e-03 / 3e-06 / 3e-09 | -5.2 / +2.6 / +9.7 | 1.28 / 0.0836 / 0.00777 |
| 3 | sound fwd | veins8-steer | spares+HoldGate+TwinPath | 95.0 / 98.98 / 100.00 | 4e-03 / 2e-06 / 2e-09 | -5.2 / +3.2 / +10.0 | 4.06e+04 / 2.2e+03 / 111 |
| 4 | sound fwd | veins4-steer | spares+HoldGate+TwinPath | 94.6 / 99.02 / 100.00 | 7e-03 / 3e-06 / 2e-09 | -6.4 / +2.6 / +10.0 | 4.06e+04 / 2.2e+03 / 111 |
| 5 | 1s/0s fwd | veins4-steer | spares+HoldGate+TwinPath | 94.5 / 98.95 / 99.98 | 8e-03 / 4e-06 / 4e-09 | -6.4 / +2.0 / +9.5 | 1.69 / 0.106 / 0.00888 |
| best with colour | colour fwd + 1s/0s fwd | veins8-steer | spares+HoldGate+TwinPath | 89.0 / 99.92 / 100.00 | 3e-02 / 1e-06 / 2e-09 | -7.6 / -1.0 / +7.8 | 8.53 / 0.462 / 0.0222 |
| best, no routing | colour fwd + sound fwd + 1s/0s fwd | none | spares+HoldGate+TwinPath | 87.4 / 97.03 / 99.96 | 1e-02 / 2e-09 / 2e-09 | -6.3 / +1.2 / +8.4 | 4.06e+04 / 2.2e+03 / 111 |
| best with helix | helix fwd | veins8-steer | spares+HoldGate+TwinPath | 93.6 / 98.80 / 100.00 | 2e-02 / 2e-03 / 6e-07 | -6.8 / +1.6 / +8.7 | 1.54 / 0.396 / 0.286 |
| best with magnet | sound fwd + 1s/0s fwd + magnet rev | none | spares+HoldGate+TwinPath | 29.6 / 97.98 / 99.98 | 6e-01 / 2e-03 / 0e+00 | -1.5 / +4.5 / +10.5 | 4.06e+06 / 2.2e+05 / 1.11e+03 |
| best with a reverse carrier | 1s/0s rev | none | spares+HoldGate+TwinPath | 81.0 / 98.31 / 99.98 | 3e-08 / 0e+00 / 0e+00 | -1.5 / +4.5 / +10.5 | 0.179 / 0.0484 / 0.0122 |
| best with roots | colour fwd + sound fwd + 1s/0s fwd | roots2-steer | spares+HoldGate+TwinPath | 87.3 / 97.03 / 99.96 | 1e-02 / 2e-09 / 2e-09 | -6.3 / +1.2 / +8.4 | 4.06e+04 / 2.2e+03 / 111 |

**Need 20,000 instructions.** Combinations tried per case: 60,640. Combinations that can key all 20,000 in all three cases: 59,232. Combinations that also reach 90% / 99% / 99.9% success in worst / middle / best: 28.

| Rank | Carriers | Routing | Modifiers | Success % (worst / mid / best) | Lookup error | Light margin dB | Latency ns |
|---|---|---|---|---|---|---|---|
| 1 | no carrier (tag steered by switches only) | veins8-steer | HoldGate+TwinPath | 97.5 / 99.94 / 100.00 | 2e-02 / 5e-06 / 5e-09 | -7.6 / +1.4 / +9.2 | 2.03 / 0.11 / 0.00555 |
| 2 | sound fwd | veins8-steer | spares+HoldGate+TwinPath | 94.6 / 99.61 / 100.00 | 7e-03 / 4e-06 / 3e-09 | -6.4 / +2.0 / +9.7 | 4.06e+04 / 2.2e+03 / 111 |
| 3 | 1s/0s fwd | veins8-steer | spares+HoldGate+TwinPath | 94.5 / 98.95 / 99.94 | 8e-03 / 4e-06 / 4e-09 | -6.4 / +2.0 / +9.5 | 1.69 / 0.106 / 0.00888 |
| 4 | flashes fwd | veins8-steer | spares+HoldGate+TwinPath | 93.4 / 99.63 / 100.00 | 2e-02 / 2e-03 / 6e-07 | -6.4 / +2.6 / +9.7 | 2.27 / 0.77 / 0.572 |
| 5 | helix fwd | veins8-steer | spares+HoldGate+TwinPath | 91.9 / 99.43 / 100.00 | 3e-02 / 2e-03 / 6e-07 | -8.0 / +0.4 / +8.4 | 1.95 / 0.44 / 0.287 |
| best with colour | colour fwd + flashes fwd + 1s/0s fwd | veins8-steer | spares+HoldGate+TwinPath | 84.1 / 99.13 / 100.00 | 5e-02 / 2e-03 / 6e-07 | -7.6 / +0.8 / +8.3 | 8.53 / 0.44 / 0.0799 |
| best, no routing | 1s/0s rev | none | spares+HoldGate+TwinPath | 81.0 / 98.31 / 99.98 | 3e-08 / 0e+00 / 0e+00 | -1.5 / +4.5 / +10.5 | 0.244 / 0.066 / 0.0167 |
| best with helix | helix fwd | veins8-steer | spares+HoldGate+TwinPath | 91.9 / 99.43 / 100.00 | 3e-02 / 2e-03 / 6e-07 | -8.0 / +0.4 / +8.4 | 1.95 / 0.44 / 0.287 |
| best with magnet | sound rev + 1s/0s rev + magnet rev | none | spares+HoldGate+TwinPath | 16.7 / 98.10 / 99.98 | 8e-01 / 2e-03 / 0e+00 | -1.5 / +4.5 / +10.5 | 4.06e+06 / 2.2e+05 / 1.11e+03 |
| best with a reverse carrier | 1s/0s rev | none | spares+HoldGate+TwinPath | 81.0 / 98.31 / 99.98 | 3e-08 / 0e+00 / 0e+00 | -1.5 / +4.5 / +10.5 | 0.244 / 0.066 / 0.0167 |
| best with roots | 1s/0s rev | roots2-steer | spares+HoldGate+TwinPath | 81.0 / 98.31 / 99.98 | 4e-08 / 0e+00 / 0e+00 | -1.5 / +4.5 / +10.5 | 0.244 / 0.066 / 0.0167 |

**Pass 2 reading (the ideas only).**
1. The best combination at all three sizes is the veins-style branching paths with 8-way steps and a steered tag, with HoldGate and TwinPath, and no frequency carrier at all: 99.1% / 99.96% / 100% (300 keys), 98.6% / 99.95% / 100% (2,000), 97.5% / 99.94% / 100% (20,000), latency 2.0 ns / 0.11 ns / 0.0056 ns at 20,000.
2. Best with colour in it: colour forward + flashes + 1s/0s on veins 8-way steered (20,000: 84.1% / 99.1% / 100%); at 300, colour forward as the only carrier plus veins 8-way steered gives 90.1% / 99.94% / 100%. Colour adds channels but its worst case loses light (-7.6 to -8.8 dB) and costs 4 to 9 ns, so in this model colour helps most as one part of a mix, not as the whole key.
3. Best with no routing: 1s/0s reverse (inverted word) at 20,000: 81.0% / 98.3% / 99.98%, latency 0.24 / 0.07 / 0.017 ns. Combinations with sound or magnets are correct in the middle and best cases but take microseconds to milliseconds.
4. Roots (the inverted tree) rank below veins at every size; the best roots combination at 20,000 is 1s/0s reverse + roots, which is the 1s/0s result unchanged (the carrier already covers the need).
5. In the worst case the light budget does not close (margin negative) for every optical combination; no combination keeps a positive margin in all three cases. The middle and best cases are positive for the top ones.
6. For the top combination (veins, no carrier) spares added nothing beyond the vein loops (rows with and without spares tie); HoldGate and TwinPath cut its latency from 5 / 0.5 / 0.05 ns to 2.03 / 0.11 / 0.0056 ns (worst / middle / best, 20,000 instructions). With carriers present the spares rows rank first.

**Does matching by key also make the answers exactly right? Plain finding, no fix proposed.** A frequency key identifies WHICH instruction. It does not make the math bit-identical: rounding, precision and special cases are separate. Measured (exact_check.py, numpy float32, 2,000,000 cases per data type for multiply-add and 20,000 sums of 1,024 numbers; worst = data where the product nearly cancels the added number, middle = plain random numbers, best = well-behaved positive numbers): a fused multiply-add versus a separate multiply and add gave different results in 99.99% / 21.8% / 20.7% of cases (worst / middle / best), up to 855,540,432 / 122,681 / 1 units in the last place; adding the same 1,024 numbers sequentially versus in pairs differed in 95.0% / 94.7% / 93.5% of cases (up to 20,191 / 17,280 / 29 units in the last place). So even with a perfect key, number-for-number sameness is a separate open question (OS-A item 2).

**OS-F closed ; beating it is the ongoing improvement target , not a gap.** The best matcher above is the selection from the ideas (see  line in Section 4 and the source list there); no optional idea is in it. the optional parameters and the model are (A), not the.

**Caveats.** Every parameter is (A), mine, except the 8.54 dB link, 16 colours, and the 99% / 55% vein result. The sealed DMZ, the parallel run, decoys and the unlock are not modelled. Veins reliability uses the saved result as calibration, not a measurement. Magnet, helix and sound numbers are rougher than colour and flashes. "Success" counts lookup only, not the downstream math.

### 4.3c Quick test of the 12:48 PM idea: numbered IDs in a fixed order (work-match-2026-11-18/prime_order_check.py, prime_order_check.json; assumptions are mine)

**What was tested.** With the order of operations fixed by design rule (sums added in index order 1 to 1,024; multiply first, then add, fused or not fixed once), how often do two implementations give exactly the same float32 result when the rounding mode is the same versus different? Rounding modes compared: round to nearest-even and round toward zero. Sizes: 20,000 sums of 1,024 numbers and 1,000,000 multiply-adds per data type. Worst = multiply-adds where the product nearly cancels the added number, and sums of numbers over a wide range of sizes; middle = plain random numbers; best = well-behaved positive numbers. Exact match, worst / middle / best:

| Test | Exact match | Largest difference (units in the last place) |
|---|---|---|
| Sum, fixed order, same rounding mode | 100% / 100% / 100% | 0 / 0 / 0 |
| Sum, fixed order, different rounding mode | 0.055% / 0.05% / 0% | 2,061,525,424 / 722,432 / 324 |
| Multiply-add fused, same rounding mode | 100% / 100% / 100% | 0 / 0 / 0 |
| Multiply-add fused, different rounding mode | 50.921% / 49.972% / 50.059% | 1 / 1 / 1 |
| Multiply-add unfused, same rounding mode | 100% / 100% / 100% | 0 / 0 / 0 |
| Multiply-add unfused, different rounding mode | 50.064% / 51.439% / 42.435% | 864,026,624 / 131,072 / 2 |
| Multiply-add fused versus unfused, same rounding mode | 0.008% / 78.176% / 79.254% | 855,134,926 / 43,509 / 1 |

**Plain reading, no fix proposed.** With the order fixed and the rounding mode the same, the results match every time (100%). This is expected, because the same fixed steps are repeated, so it shows repeatability, not a surprise. With the order fixed but the rounding mode different, sums almost never match (0% to 0.06%) and multiply-adds match about half the time (42% to 51%), with large gaps in the worst data. Fused versus unfused multiply-add also differ even at the same rounding mode. So the fixed order and the numbered IDs settle which operation runs and in what order; they do not by themselves settle the rounding mode, the fused choice or the precision.

**Status.** OS-A items 1 and 2 are PARTLY addressed by the idea (numbered IDs identify each instruction and fix the order). Still open (hint-free): (1) which basic commands are on the chip's list; (2) whether the equations also fix the rounding and precision, so the results are the same number for number.

**Prior-art note (known art; counsel judges).** Fixed evaluation order and reproducible, deterministic arithmetic (strict floating-point modes, IEEE 754 rounding rules, reproducible summation) are known; numbering opcodes is how every instruction set works; Godel-style prime-power encoding dates from 1931; parity (odd or even) coding is standard. The combination (primes or odds and evens as the numbered ID that both selects the instruction and fixes the order, inside the sealed matching zone) may still be the; counsel judges that.

### 4.3d The exact codes: single-code test (to) and the recombination of all of them  (work-match-2026-11-18/: codes.py, code_single.py, engine_codes.py, rank_codes.py, rank_codes2.py; assumptions (A) are mine)

**What was asked.** Skip rounding; use equations (primes, odds and evens) that leave no rounding, and 1s/0s, the alphabet, tally lines, Roman numerals, dots and Braille; try this for both open parts of OS-A (what each listed instruction becomes; showing the answers come out the same). Then recombine all the codes with each other and with the prior best matcher (4.3b) and try every combination.

**The pieces used, with dates and words.** Primes, odds and evens, 1s/0s, alphabet (18 Nov, 12:50 PM, ; the alphabet-shape idea for paths is also the earlier 17 Nov, 11:05 AM "" and 11:52 AM ""); tally lines, Roman numerals, dots (12:51 PM); Braille (12:51 PM); numbered IDs in a fixed order (12:48 PM); the best matcher, HoldGate, TwinPath, spares, veins (see 4.3b); worst, middle, best (7:47 AM).

**Model.** Each code spells an instruction's ID as on/off light slots, so all codes are compared on the same footing: 1s/0s and odds/evens = ceil(log2 n) slots (an odds-and-evens string is the same length as binary); alphabet = 5 slots per letter (26 letters); Braille = 6 dots per cell, 63 cells; primes = the k-th prime written in binary; Roman numerals = 3 slots per letter (4 with barred letters above 3,999); tally lines = one mark per count plus a gap per group of 5 (one-mark-per-count); dots = one dot per count plus an end marker. Common instructions get the short words (the TwinPath thought; popularity follows 1/rank, (A)). Word length cap (A): 256 / 1,024 / 4,096 slots (worst / middle / best). Slot time (A) 100 / 50 / 20 ps. Detection uses the same link margin as the digital carrier (-1.5 / +4.5 / +10.5 dB). A code field sits on one light channel, so it has the one-channel failure rate of 4% / 1% / 0.1%. Combinations: every set of 1, 2 or 3 of the 8 codes, fields in series or in parallel (parallel costs 10 log10(fields) dB), plus none; the 20 routing options for whatever the codes leave over; spares, HoldGate, TwinPath on or off: 177 x 20 x 8 = 28,320 combinations per need and case, full enumeration.

**Single-code test: how well each code names 300 / 2,000 / 20,000 instructions.**

| Code | Longest word (slots) at 300 / 2,000 / 20,000 | Average word, common instructions short (slots) | Covers 300 (worst/mid/best) | Covers 2,000 | Covers 20,000 | Average time at 20,000, ns (worst / mid / best) |
|---|---|---|---|---|---|---|
| primes | 11 / 15 / 18 | 5.9 / 7.6 / 9.5 | yes/yes/yes | yes/yes/yes | yes/yes/yes | 0.951 / 0.475 / 0.19 |
| odds/evens | 9 / 11 / 15 | 9.0 / 11.0 / 15.0 | yes/yes/yes | yes/yes/yes | yes/yes/yes | 1.5 / 0.75 / 0.3 |
| 1s/0s | 9 / 11 / 15 | 9.0 / 11.0 / 15.0 | yes/yes/yes | yes/yes/yes | yes/yes/yes | 1.5 / 0.75 / 0.3 |
| alphabet | 10 / 15 / 20 | 10.0 / 15.0 / 20.0 | yes/yes/yes | yes/yes/yes | yes/yes/yes | 2 / 1 / 0.4 |
| tally lines | 360 / 2400* / 4096* | 57.8 / 293.9 / 470.5 | no/yes/yes | no/no/yes | no/no/no | does not cover alone |
| Roman numerals | 12 / 20 / 36 | 5.9 / 8.1 / 12.3 | yes/yes/yes | yes/yes/yes | yes/yes/yes | 1.229 / 0.615 / 0.246 |
| dots | 301 / 2001* / 4096* | 48.8 / 245.5 / 461.4 | no/yes/yes | no/no/yes | no/no/no | does not cover alone |
| Braille | 12 / 12 / 18 | 12.0 / 12.0 / 18.0 | yes/yes/yes | yes/yes/yes | yes/yes/yes | 1.8 / 0.9 / 0.36 |

*Word length shown is the one needed in the first case where the code can cover; a star means the middle case cannot cover, so the figure is for the best (longer-word) case.

Reading: primes, 1s/0s, odds/evens, alphabet, Braille and Roman numerals each name all 20,000 instructions with 15 to 36 slots in every case. Tally lines and dots are one-mark-per-count, so a word grows as long as the count: alone they name only about 213 / 853 / 3,413 (tally) or 255 / 1,023 / 4,095 (dots) instructions (worst / middle / best) and need the veins routing to reach 20,000. Error per lookup is about 7e-8 or lower in every case where a code covers; what limits success is the one-channel failure rate.

**Exact arithmetic (no rounding), versus vendor-style float results.**

| Test (exact arithmetic with no rounding, versus vendor-style float32) | Worst / middle / best |
|---|---|
| Integer or fixed-point sum, order changed (forward, reversed, running total): same answer | 100% / 100% / 100% |
| Integer multiply-add, fused versus unfused: same answer | 100% / 100% / 100% |
| Exact sum (rounded once) versus the vendor-style sequential float32 sum: exact match | 5.275% / 5.4% / 7.475% (largest gap 33,690 / 91,068 / 22 units in the last place) |
| Exact sum versus a pairwise float32 sum: exact match | 28.7% / 27.95% / 70.95% |
| Exact multiply-add (rounded once) versus the vendor-style unfused float32 multiply-add: exact match | 83.95% / 78.2% / 78.525% |
| Fixed-point sum at scale 2^24 versus the exact sum: exact match (the input conversion itself rounds) | 99.825% / 58.3% / 100% |
| Fixed-point sum at scale 2^32 versus the exact sum: exact match | 99.975% / 99.9% / 100% |
| Largest running total at scale 2^32 (needs a 64-bit accumulator; 32-bit holds about 2.1 billion) | 195,271,773,922,517 / 293,977,482,537 / 6,727,444,736,512 |
| Share of sums that overflow a 32-bit integer at scale 2^16 | 0.475% / 0% / 0% |
| Integer divide: floor versus truncate agree (so a rounding choice returns) | 49.48% / 49.915% / 50.4% |


Plain reading, no fix proposed: integer or fixed-point arithmetic gives the same answer whatever the order and whether the multiply-add is fused (100%), so it removes the order and rounding-mode differences measured in 4.3c. But the exact answer is its own answer, not the vendor's: it matches a vendor-style sequential float32 sum in only about 5% to 7% of cases and a pairwise float32 sum in 28% to 71%. Converting float inputs to fixed-point is itself a rounding step (58.3% exact match at scale 2^24 in the middle data), the running totals need 64-bit accumulators, and division or shifting brings a rounding choice back (floor and truncate agree about half the time). Primes, odds/evens, 1s/0s, the alphabet, tally lines, Roman numerals, dots and Braille identify the instruction and fix the order; none of them fixes the numbers by itself.

**Recombination (second pass), ranked.** Ranking order: cases that cover the need, then worst-case success, then middle, then best, then latency.

**Need 300.** Combinations per case: 28,320. Cover the need in all three cases: 28,288. Also reach 90% / 99% / 99.9% success (worst / middle / best): 13,824.

| Ranked by | Codes | Layout | Routing | Modifiers | Success % (worst / mid / best) | Light margin dB | Latency ns |
|---|---|---|---|---|---|---|---|
| 1. success first: the prior best, no code | none (the prior best alone) | none | veins8-steer | HoldGate+TwinPath | 99.09 / 99.96 / 100.00 | -5.2 / +2.6 / +9.7 | 1.22 / 0.066 / 0.00333 |
| fastest that still reaches 90 / 99 / 99.9% | P | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.24 / 0.0649 / 0.0131 |
| primes alone, best routing | P | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.24 / 0.0649 / 0.0131 |
| odds/evens alone, best routing | O | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.365 / 0.099 / 0.02 |
| 1s/0s alone, best routing | B | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.365 / 0.099 / 0.02 |
| alphabet alone, best routing | A | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.406 / 0.11 / 0.0222 |
| tally lines alone, best routing | T | ser | veins2-steer | HoldGate+TwinPath | 95.71 / 99.00 / 99.90 | -2.8 / +4.5 / +10.5 | 2.17 / 0.635 / 0.128 |
| Roman numerals alone, best routing | R | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.24 / 0.065 / 0.0131 |
| dots alone, best routing | D | ser | veins2-steer | HoldGate+TwinPath | 95.71 / 99.00 / 99.90 | -2.8 / +4.5 / +10.5 | 2.14 / 0.536 / 0.108 |
| Braille alone, best routing | K | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.487 / 0.132 / 0.0266 |

**Need 2,000.** Combinations per case: 28,320. Cover the need in all three cases: 28,288. Also reach 90% / 99% / 99.9% success (worst / middle / best): 13,696.

| Ranked by | Codes | Layout | Routing | Modifiers | Success % (worst / mid / best) | Light margin dB | Latency ns |
|---|---|---|---|---|---|---|---|
| 1. success first: the prior best, no code | none (the prior best alone) | none | veins8-steer | HoldGate+TwinPath | 98.62 / 99.95 / 100.00 | -6.4 / +2.0 / +9.5 | 1.62 / 0.088 / 0.00444 |
| fastest that still reaches 90 / 99 / 99.9% | P | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.307 / 0.0831 / 0.0168 |
| primes alone, best routing | P | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.307 / 0.0831 / 0.0168 |
| odds/evens alone, best routing | O | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.447 / 0.121 / 0.0244 |
| 1s/0s alone, best routing | B | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.447 / 0.121 / 0.0244 |
| alphabet alone, best routing | A | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.609 / 0.165 / 0.0333 |
| tally lines alone, best routing | T | ser | veins4-steer | HoldGate+TwinPath | 95.32 / 98.99 / 99.90 | -4.0 / +3.9 / +10.5 | 2.58 / 1.56 / 0.652 |
| Roman numerals alone, best routing | R | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.33 / 0.0895 / 0.0181 |
| dots alone, best routing | D | ser | veins8-steer | HoldGate+TwinPath | 95.71 / 98.99 / 99.90 | -2.8 / +3.9 / +10.5 | 2.14 / 1.53 / 0.545 |
| Braille alone, best routing | K | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.487 / 0.132 / 0.0266 |

**Need 20,000.** Combinations per case: 28,320. Cover the need in all three cases: 28,064. Also reach 90% / 99% / 99.9% success (worst / middle / best): 13,536.

| Ranked by | Codes | Layout | Routing | Modifiers | Success % (worst / mid / best) | Light margin dB | Latency ns |
|---|---|---|---|---|---|---|---|
| 1. success first: the prior best, no code | none (the prior best alone) | none | veins8-steer | HoldGate+TwinPath | 97.45 / 99.94 / 100.00 | -7.6 / +1.4 / +9.2 | 2.03 / 0.11 / 0.00555 |
| fastest that still reaches 90 / 99 / 99.9% | P | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.386 / 0.105 / 0.0211 |
| primes alone, best routing | P | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.386 / 0.105 / 0.0211 |
| odds/evens alone, best routing | O | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.609 / 0.165 / 0.0333 |
| 1s/0s alone, best routing | B | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.609 / 0.165 / 0.0333 |
| alphabet alone, best routing | A | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.812 / 0.22 / 0.0444 |
| tally lines alone, best routing | T | ser | veins8-steer | HoldGate+TwinPath | 93.68 / 98.98 / 99.90 | -5.2 / +3.2 / +10.2 | 2.98 / 1.59 / 1.05 |
| Roman numerals alone, best routing | R | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.499 / 0.135 / 0.0273 |
| dots alone, best routing | D | ser | veins8-steer | HoldGate+TwinPath | 93.68 / 98.98 / 99.90 | -5.2 / +3.2 / +10.2 | 2.95 / 1.55 / 1.03 |
| Braille alone, best routing | K | ser | none | HoldGate+TwinPath | 96.00 / 99.00 / 99.90 | -1.5 / +4.5 / +10.5 | 0.731 / 0.198 / 0.04 |

**Reading (the ideas only).**
1. By success, the prior best (steered tag on veins 8-way paths with HoldGate and TwinPath, no code) stays first at all three sizes. Every code-only combination is capped at 96.0% / 99.0% / 99.9% (one channel, no repair loops), and routing in front of a code that already covers the need changes nothing because no keys are left for the routes.
2. By speed, among combinations that still reach 90% / 99% / 99.9%, primes (with the common instructions on the small primes) are fastest: 0.386 / 0.105 / 0.0211 ns at 20,000 instructions against 2.03 / 0.11 / 0.0056 ns for the prior best; Roman numerals are next (0.499 / 0.135 / 0.0273 ns), then 1s/0s and odds/evens (0.609 / 0.165 / 0.0333 ns). Codes also keep a better worst-case light margin (-1.5 dB against -7.6 dB). In the best case the prior best is the faster of the two.
3. Mixing two or three codes only lengthens the word: no mix beats the best single code. Parallel fields cost light for the split and gain only where one code alone cannot cover.
4. Tally lines and dots are the slowest (about 3 / 1.6 / 1.0 ns at 20,000 even with veins), because their words are as long as the count.
5. All of this is key identification and order only. The exactness measurements above are separate and do not depend on the code chosen.

**Status.** OS-A items 1 and 2: PARTLY addressed (unchanged). Still open (hint-free): (1) which basic commands are on the chip's list; (2) how the results are shown to be the same number for number when exact arithmetic gives its own answer that differs from the vendor's float result in most sums, and what is done at division, shifting, overflow and the conversion of float inputs and outputs. Goal: results identical to the original, number for number, including after vendor updates. Limits: the sealed zone, the codes only; performance not compromised. Beat: exact-math match to a vendor-style sequential float32 sum 5.3% / 5.4% / 7.5% (worst / middle / best) and to a pairwise sum 28.7% / 28.0% / 71.0%.

**Prior-art note (known art; counsel judges).** Roman numerals, tally marks, Braille, alphabet encodings (ASCII, base-26), unary and variable-length codes (Huffman 1952), prime-number encodings (Godel, 1931), parity coding, integer, fixed-point and exact rational or big-integer arithmetic, and reproducible or deterministic floating-point libraries are all known. The combination (these codes as the numbered ID inside the sealed matching zone, together with the veins routing, HoldGate and TwinPath, and exact no-rounding equations) may still be the; counsel judges that.

**Caveats.** Every parameter is (A) except the saved link loss and vein result. The code-slot model treats a code as on/off slots on one channel; a code carried as many distinct colours would be a different design and is not in these numbers. The primes' speed depends on common instructions getting small primes, which is my assumption in the TwinPath spirit. Exactness tests use numpy float32 and integer arithmetic on random data; they are not a chip test.

### 4.3e Rounding policies , zero and restamp , and timing-encoded values  (work-match-2026-11-18/: restamp_check.py, timing_check.py; assumptions (A) are mine)

**Important limit.** No Nvidia chip was available. "Nvidia-style" below means proxies: a sequential float32 sum with round-to-nearest-even, a pairwise (tree) float32 sum as GPU reductions are often arranged, and an unfused float32 multiply-add. Bit-match against real Nvidia hardware was not measured. Data: worst = wide-range numbers and multiply-adds that nearly cancel; middle = plain random numbers; best = well-behaved positive numbers (4,000 sums of 1,024 numbers; 1,000,000 multiply-adds).

**: rounding goes to their side only, odds/evens, round up and down.** Exact-match percentages against the vendor-style result, sums done in the same fixed order:

| Rounding rule on every step | Sum matches vendor-style sequential float32 (worst / middle / best) | Multiply-add matches vendor-style unfused float32 |
|---|---|---|
| round half to even (the usual vendor rule) | 100 / 100 / 100% | 100 / 100 / 100% |
| round half to odd | 8.775 / 4.375 / 48.85% | 100 / 80.859 / 58.613% |
| always round up | 0 / 0 / 0% | 50.014 / 47.553 / 42.348% |
| always round down | 0 / 0 / 0% | 49.986 / 47.603 / 42.301% |
| alternate up and down each step | 2.7 / 3.075 / 3.7% | n/a |
| toward zero | 0.075 / 0.075 / 0% | 50.088 / 51.354 / 42.301% |
| The side kept whole (exact), rounded once at the boundary only | 4.7 / 5.725 / 6.825% | 0.009 / 78.317 / 79.302% |
| Same, against a pairwise (tree) float32 sum | 28.525 / 28 / 72.55% | n/a |

Plain reading, no fix proposed: a rule matches the vendor only when it is the vendor's own rule applied on every step (round half to even; 100% because it is the same rule and order). Round half to odd differs only on exact ties, so it matches in a few percent to half of the sums; always round up or down, and alternating up and down, almost never match. Keeping the side whole and rounding once at the boundary gives the correctly rounded answer, which matches the vendor-style sequential sum in only about 5% to 7% of cases and a pairwise sum in 28% to 73%. The side being exact does not by itself reproduce the vendor's per-step rounding.

**: set all values to 0 and restamp.** Read as: a float32 accumulator is zeroed after every K adds (a reset to a zero baseline), and its block total is restamped into a wide total that is rounded once at the end.

| Zero every K adds, restamp into a wide total | Match to the exact sum | Match to vendor-style sequential | Match to pairwise | Extra wide adds | Longest chain of steps | 32-bit fixed-point overflow |
|---|---|---|---|---|---|---|
| K = 8 | 38.6 / 39.25 / 96.025% | 4.8 / 5.575 / 6.85% | 26.35 / 26.15 / 72.325% | 12.5% | 136 | 0 / 0 / 0% |
| K = 32 | 25.05 / 24.15 / 83.5% | 4.15 / 4.6 / 7.425% | 20.375 / 19.5 / 69.15% | 3.12% | 64 | 0 / 0 / 0% |
| K = 128 | 12.85 / 14.125 / 46.85% | 5.125 / 4.575 / 6.9% | 12.525 / 13.35 / 45.925% | 0.78% | 136 | 0 / 0 / 0% |
| K = 1024 | 4.7 / 5.725 / 6.825% | 100 / 100 / 100% | 5.2 / 5.425 / 7.325% | 0.1% | 1025 | 1.2 / 0 / 0% |
| No restamp (K = 1,024, one chain) | 4.7 / 5.725 / 6.825% | 100% | 5.2 / 5.425 / 7.325% | 0% | 1,024 | 1.2 / 0 / 0% |

Conversion chain (256 steps, each converted to a fixed grid of 2^-20), mean absolute error, worst / middle / best: no restamp 2.97e-06 / 3.49e-06 / 3.52e-06; restamp in blocks of 8 2.94e-06 / 3.54e-06 / 3.52e-06; restamp in blocks of 128 2.97e-06 / 3.50e-06 / 3.52e-06; stamp once from an exact master 2.35e-07 / 2.35e-07 / 2.38e-07.

Plain reading: restamping brings the result closer to the exact answer (K = 8 gives 38.6% / 39.3% / 96.0% exact match, against 4.7% / 5.7% / 6.8% with no restamp) and removes the 32-bit fixed-point overflow seen in the worst data (1.2% with no restamp, 0% for K up to 128), at a cost of 1/K extra wide adds and a shorter chain of steps (136 instead of 1,024 at K = 8). It moves the result away from the vendor-style sequential sum (4% to 7% match for every K below 1,024). It does not remove the conversion rounding when the restamp starts from an already rounded running value; only a stamp taken once from an exact master does (error about 13 to 15 times lower).

**: timing-encoded values (long path and short path, assigned delays).** Each value is split into 32 bits sent over the short path (the common bit value, as in the 6:47 PM design) and long path, each bit given an assigned delay so the bits arrive in order. A bit is lost if the timing error exceeds the window: the 0.349 UI skew budget with no latch, or half of an 8-slot clock window with the top latch (12 Nov, 7:27 PM idea). Values launched one slot apart can swap order if the timing error is large; the order matters for float sums.

| Measure | Worst | Middle | Best |
|---|---|---|---|
| Slot (UI) and jitter (A) | 100 ps, 20 ps | 50 ps, 8 ps | 20 ps, 2 ps |
| Total timing spread (jitter plus length error and heat), ps | 20.307 | 8.016 | 2.001 |
| Bit arrives in the wrong slot, no latch (the 0.349 UI skew budget) | 8.57e-02 | 2.95e-02 | 4.87e-04 |
| Whole 32-bit value arrives exact, no latch | 5.7% | 38.4% | 98.5% |
| Bit arrives in the wrong slot, with the latch deskew (8-slot window) | 1.9e-09 | 3.5e-32 | 7.0e-122 |
| Whole 32-bit value arrives exact, with latch deskew | 99.99999% | 100.00000% | 100.00000% |
| Two neighbouring values swap order, no latch / with latch | 2.5e-04 / 5e-171 | 5.2e-06 / 5e-273 | 7.9e-13 / 0e+00 |
| Float sum unchanged by swaps, no latch (as modelled / swaps x100) | 99.7% / 76.13% | 100.0% / 98.43% | 100.0% / 100.0% |
| Fixed-point (exact) sum unchanged by swaps | 100.0% | 100.0% | 100.0% |
| Long path of glass for a 32-slot assignment | 64.0 cm | 32.0 cm | 12.8 cm |
| Loss on the long path | 2.18 dB | 1.09 dB | 0.44 dB |
| Word time | 3.2 ns | 1.6 ns | 0.64 ns |
| Laser energy against all-short paths (the common bits on the short path) | x1.26 | x1.057 | x1.011 |
| Energy per 32-bit word (the hop figure) plus latch | 8.872 + 0.16 pJ | 6.426 + 0.16 pJ | 5.174 + 0.16 pJ |

Plain reading: with no latch the 32-bit values arrive exact only 5.7% / 38.4% / 98.5% of the time (worst / middle / best), driven by jitter; with the top latch deskew they arrive exact essentially every time in all three cases. The long path for a 32-slot assignment is 64 / 32 / 12.8 cm of glass with 2.18 / 1.09 / 0.44 dB loss. Order swaps are rare as modelled and matter only for float sums: with swaps stressed 100 times, a float sum stays unchanged 76.1% / 98.4% / 100% of the time, while the fixed-point sum is never affected. Timing keeps the values and their order; it does not change the rounding. The match to the vendor-style result therefore stays at the figures above (4.7% to 6.8% for an exact side with a sequential vendor; 100% only when the vendor's own order and rounding are copied).

**The past ideas cited for.** 12 Nov 2026, 6:47 PM: "...." 12 Nov, 6:53 PM: "." 12 Nov, 7:27 PM: . 12 Nov, 8:07 PM: a faster firing laser for the short pathways. 16 Nov, 5:25 PM: short and long paths on every lane and inside endpoint tiles ("Current questions all 3 again", corrected at 5:26 PM to apply to the short/long path placement only). The idea applies these to values and their order, not only to single bits.

**Status.** OS-A stays PARTLY addressed. Open (hint-free), item 3 of the translator list, rounding, conversion and overflow: Goal: results identical to the original, number for number, including after vendor updates, with exact conversion of float inputs and outputs and defined behaviour at division, shifting and overflow. Limits: the side, the ideas only; performance not compromised. Beat: exact-side match to a vendor-style sequential float32 sum 4.7% / 5.7% / 6.8% and to a pairwise sum 28.5% / 28.0% / 72.6% (worst / middle / best); timing without a latch delivers exact 32-bit values only 5.7% / 38.4% / 98.5% of the time.

**Prior-art note (known art; counsel judges).** Chunked, blocked and pairwise summation, compensated (Kahan) summation, periodic accumulator reset and renormalisation, IEEE 754 round half to even and the directed modes, stochastic rounding, fixed-point DSP, time-division multiplexing, delay lines, skew compensation and deskew latches are all known; unequal optical path lengths with compensation appear in prior art (US20080054968A1, already in the prior-art search). The combination (a sealed exact side, rounding only on the vendor side, zero-and-restamp, and timing-encoded bits over the long and short paths with a top latch) may still be the; counsel judges that.

**Caveats.** Jitter, slot times, length error, clock window and the data are (A). The long-path loss uses the 0.034 dB per cm and 5 ps per mm in glass; energy uses the 0.16 to 0.22 pJ per bit hop and 0.005 pJ per bit latch. Float proxies are numpy float32, not a chip test.

### 4.3f Two keys with per-tooth locks  and multi-key  (work-match-2026-11-18/keys_check.py, keys_check.json; assumptions (A) are mine)

**Model.** Each key has one tooth per bit of the instruction ID; each tooth sits in a box with its own 8-bit lock code. The lock opens as the key enters the sealed zone; the keys mesh when every tooth of every key fits. Variants: 2 to 5 keys; all must mesh (AND) or a majority (any t of k, so the check key can outvote one bad key); sent one after another on one channel, or at once on one channel per key (the light is split, so each key loses 10 log10 k dB). Lock false-reject per tooth (A): 1e-4 / 1e-6 / 1e-8 (worst / middle / best); timing uses the latch-deskew figures of 4.3e and the link margins of the digital carrier. Run for 300, 2,000 and 20,000 instructions; the 20,000 table is shown, the others move the same way (slightly better for fewer instructions).

| Keys and rule | Layout | Mesh succeeds, worst / middle / best | Wrong key accepted by read errors, worst / middle / best | Guess work for a guesser without the lock codes (bits) | Latency (ns) | Energy (pJ) |
|---|---|---|---|---|---|---|
| 2 keys, both must mesh  | one channel | 99.700 / 99.997 / 100.000% | 2.1e-15 / 2.1e-19 / 2.1e-23 | 270 | 27.1 / 13.55 / 5.42 | 59.4 / 51.3 / 43.2 |
| 2 keys, both must mesh  | one channel per key | 99.654 / 99.997 / 100.000% | 2.8e-15 / 2.1e-19 / 2.1e-23 | 270 | 13.6 / 6.8 / 2.72 | 59.4 / 51.3 / 43.2 |
| 3 keys, all must mesh (the side, vendor side, check key) | one channel | 99.551 / 99.996 / 100.000% | 9.6e-23 / 9.6e-29 / 9.6e-35 | 405 | 40.6 / 20.3 / 8.12 | 89.1 / 76.95 / 64.8 |
| 3 keys, all must mesh (the side, vendor side, check key) | one channel per key | 98.055 / 99.996 / 100.000% | 7.9e-21 / 9.6e-29 / 9.6e-35 | 405 | 13.6 / 6.8 / 2.72 | 89.1 / 76.95 / 64.8 |
| 3 keys, any 2 mesh | one channel | 99.999 / 100.000 / 100.000% | 6.3e-15 / 6.3e-19 / 6.3e-23 | 390 | 40.6 / 20.3 / 8.12 | 89.1 / 76.95 / 64.8 |
| 3 keys, any 2 mesh | one channel per key | 99.987 / 100.000 / 100.000% | 1.2e-13 / 6.3e-19 / 6.3e-23 | 390 | 13.6 / 6.8 / 2.72 | 89.1 / 76.95 / 64.8 |
| 4 keys, all must mesh | one channel | 99.402 / 99.994 / 100.000% | 4.4e-30 / 4.4e-38 / 4.4e-46 | 540 | 54.1 / 27.05 / 10.82 | 118.8 / 102.6 / 86.4 |
| 4 keys, all must mesh | one channel per key | 90.213 / 99.994 / 100.000% | 3.6e-25 / 4.4e-38 / 4.4e-46 | 540 | 13.6 / 6.8 / 2.72 | 118.8 / 102.6 / 86.4 |
| 5 keys, any 3 mesh | one channel | 100.000 / 100.000 / 100.000% | 9.6e-22 / 9.6e-28 / 9.6e-34 | 645 | 67.6 / 33.8 / 13.52 | 148.5 / 128.25 / 108.0 |
| 5 keys, any 3 mesh | one channel per key | 99.774 / 100.000 / 100.000% | 7.1e-17 / 1.2e-27 / 9.6e-34 | 645 | 13.6 / 6.8 / 2.72 | 148.5 / 128.25 / 108.0 |
| 5 keys, all must mesh | one channel | 99.253 / 99.993 / 100.000% | 2.0e-37 / 2.0e-47 / 2.0e-57 | 675 | 67.6 / 33.8 / 13.52 | 148.5 / 128.25 / 108.0 |
| 5 keys, all must mesh | one channel per key | 72.279 / 99.992 / 100.000% | 2.6e-29 / 2.9e-47 / 2.0e-57 | 675 | 13.6 / 6.8 / 2.72 | 148.5 / 128.25 / 108.0 |

**Plain reading.** All must mesh: each extra key lowers the chance that a wrong key is accepted by read errors by many orders of magnitude and raises the work for a guesser who lacks the lock codes (270 bits for two keys, 675 bits for five keys at 20,000 instructions, counting 8 lock bits per tooth, (A)), but lowers success and, in the worst case with one channel per key, collapses it (five keys all-must-mesh: 72.3% worst at 20,000). A majority rule (any 3 of 5, any 2 of 3) keeps success at 99.77% to 100% in the worst case and is the best protected choice. One channel per key is 5 times faster (13.6 ns against 67.6 ns for five keys, worst) and costs the worst-case margin; the same energy is spent either way. No setup was found that is both the cheapest and the most protected; two keys is the cheapest protected setup (59.4 pJ, 27.1 ns worst).

**Prior-art note (known art; counsel judges).** Dual-control and multi-key locks, m-of-n and threshold schemes, secret sharing (Shamir, 1979), multi-signature, wavelength- or pattern-keyed optical locks and tamper-evident enclosures are known. The combination (keys entering a sealed zone, per-tooth locks in boxes, teeth meshing, a check key that can outvote a bad key, on the translator path) may still be the; counsel judges that.

**Caveats.** Guess work counts lock bits only; it is not a security proof. Lock reject rates are (A).

### 4.3g Space-defenders volleys , prism bounce and long/short compensation , and all the timing ideas  (work-match-2026-11-18/: volley_check.py, volley_check2.py; assumptions (A) are mine)

**Model.** Both sides send data in bursts (volleys) of 16 words of 32 bits. Shielded: the volley is encrypted (a 128-bit key; cost 0.05 pJ per bit and 0.2 to 1 ns, (A)). Moving: every volley hops to a new path, position and colour among 128 positions (the 16 colours per column times the 8-way veins paths), the key ratchets each volley, a full key mesh (4.3f, three keys, any two) renews it every 1,000 volleys, and a pilot resyncs the two sides every 1,000 volleys. Hop settle time (A): 10 / 2 / 0.5 ns; clock drift (A): 20 / 5 / 1 ppm; an observer needs 1 / 10 / 100 ns to find and follow a hop. One return-fire retry is allowed (both sides shoot at once, so the ack rides the next volley). Path lengths differ across the 128 positions (spread (A) 40 / 20 / 8 mm, 5 ps per mm), which skews arrivals.

| Mode | Volley arrives exact, first try (worst / middle / best) | With one return-fire retry | First-volley latency (ns) | Energy per word (x plain static) | Throughput (data share of time) | Observer with 1 detector captures | Wideband observer captures | Share of the session read if one key leaks | Observer sees activity |
|---|---|---|---|---|---|---|---|---|---|
| Static path, open (no shield, not moving) | 99.9998 / 100.0000 / 100.0000% | 100.000000 / 100.000000 / 100.000000% | 51.2 / 25.6 / 10.24 | x1.0 / x1.0 / x1.0 | 1.0 / 1.0 / 1.0 | 100.00% of volleys | 100% (ciphertext only) | 1e+00 | 10% of the time |
| Static path, shielded | 99.9998 / 100.0000 / 100.0000% | 100.000000 / 100.000000 / 100.000000% | 52.2 / 26.1 / 10.44 | x8.273 / x9.421 / x11.0 | 1.0 / 1.0 / 1.0 | 100.00% of volleys | 100% (ciphertext only) | 1e+00 | 10% of the time |
| Moving (hopping path, position and colour), open | 99.9954 / 100.0000 / 100.0000% | 100.000000 / 100.000000 / 100.000000% | 61.2 / 27.6 / 10.74 | x6.714 / x4.321 / x2.985 | 0.8366 / 0.9275 / 0.9534 | 0.78% of volleys | 100% (ciphertext only) | 1e+00 | 10% of the time |
| The volleys: shielded and moving, key ratchet each volley, full key mesh every 1,000 volleys | 99.9954 / 100.0000 / 100.0000% | 100.000000 / 100.000000 / 100.000000% | 62.2 / 28.1 / 10.94 | x16.853 / x14.742 / x14.182 | 0.8366 / 0.9275 / 0.9534 | 0.78% of volleys | 100% (ciphertext only) | 1e-03 | 10% of the time |
| V1 plus decoy volleys filling idle time | 99.9954 / 100.0000 / 100.0000% | 100.000000 / 100.000000 / 100.000000% | 62.2 / 28.1 / 10.94 | x168.528 / x147.415 / x141.823 | 0.8366 / 0.9275 / 0.9534 | 0.78% of volleys | 100% (ciphertext only) | 1e-03 | 100% of the time |
| V1 with a fresh two-of-three key mesh before every volley | 99.9827 / 100.0000 / 100.0000% | 99.999997 / 100.000000 / 100.000000% | 75.8 / 34.9 / 13.66 | x42.14 / x40.029 / x39.469 | 0.8366 / 0.9275 / 0.9534 | 0.78% of volleys | 100% (ciphertext only) | 1e-06 | 10% of the time |

**Plain reading of exposure.** Moving cuts what a narrow observer captures (0.78% of volleys for one detector, 6.25% for eight, because the hop is among 128 positions); it does nothing against a wideband observer, who sees every volley, but only as ciphertext. The shield is what protects the content. If one key leaks, a static shielded link is fully read; the ratcheted volleys expose at most the 1,000 volleys until the next mesh (0.1% of a million-volley session); a fresh mesh before every volley exposes one volley in a million but costs 42 times the plain energy and 14 ns more latency. Bursts show that something is being sent (10% duty, (A)); decoy volleys that fill the idle time hide that, at 10 times the energy. Moving costs 3 to 7 times the plain static energy and 5% to 16% of throughput (hop settle); shielding alone costs 8 to 11 times the plain energy (cipher cost, (A)). No setup was found that is protected, cheap and fast at once.

**: prism-like bounce and long/short split paths for timing compensation, and all the timing ideas.** The skew between hop positions is removed by padding every path to the longest (the bounce for delay, equal path length) with the common bit on the short path (TwinPath) so the extra light loss lands only on the uncommon bits. Ablation, worst / middle / best, 16-word volleys, key mesh included:

| Setup (V=16 words per volley) | Arrives exact, first try (worst / middle / best) | With retry | Latency of the whole volley (ns) | Energy per word (pJ) | Throughput | Skew fail (share of hop positions outside the window) | Padding loss (dB) |
|---|---|---|---|---|---|---|---|
| ALL the timing ideas on (volleys, shielded, moving) | 99.9871 / 100.0000 / 100.0000% | 99.999998 / 100.000000 / 100.000000% | 59.2 / 26.6 / 10.48 | 3.1726 / 1.916 / 1.0472 | 0.8828 / 0.9846 / 1.0 | 0.00 / 0.00 / 0.00 | 0.068 / 0.034 / 0.014 |
| no path-length compensation | 99.9871 / 100.0000 / 100.0000% | 99.999998 / 100.000000 / 100.000000% | 59.0 / 26.5 / 10.44 | 3.1716 / 1.9159 / 1.0472 | 0.8828 / 0.9846 / 1.0 | 0.00 / 0.00 / 0.00 | 0.0 / 0.0 / 0.0 |
| no top latch deskew | 0.0000 / 0.0000 / 77.9428% | 0.000000 / 0.000044 / 95.134799% | 59.2 / 26.6 / 10.48 | 3.1726 / 1.916 / 1.0472 | 0.8828 / 0.9846 / 1.0 | 0.00 / 0.00 / 0.00 | 0.068 / 0.034 / 0.014 |
| no latch and no compensation | 0.0000 / 0.0000 / 13.6010% | 0.000000 / 0.000008 / 25.352160% | 59.0 / 26.5 / 10.44 | 3.1716 / 1.9159 / 1.0472 | 0.8828 / 0.9846 / 1.0 | 0.83 / 0.83 / 0.83 | 0.0 / 0.0 / 0.0 |
| no gate-one-step-early | 99.9827 / 100.0000 / 100.0000% | 99.999997 / 100.000000 / 100.000000% | 62.4 / 28.2 / 10.98 | 3.1726 / 1.916 / 1.0472 | 0.8366 / 0.9275 / 0.9534 | 0.00 / 0.00 / 0.00 | 0.068 / 0.034 / 0.014 |
| no HoldGate / laser pulsed with storage | 99.9871 / 100.0000 / 100.0000% | 99.999998 / 100.000000 / 100.000000% | 59.2 / 26.6 / 10.48 | 3.709 / 2.8012 / 2.2692 | 0.8828 / 0.9846 / 1.0 | 0.00 / 0.00 / 0.00 | 0.068 / 0.034 / 0.014 |
| no TwinPath (pad every bit) | 99.9871 / 100.0000 / 100.0000% | 99.999998 / 100.000000 / 100.000000% | 59.2 / 26.6 / 10.48 | 3.174 / 1.9166 / 1.0473 | 0.8828 / 0.9846 / 1.0 | 0.00 / 0.00 / 0.00 | 0.068 / 0.034 / 0.014 |
| slow regulator beat as the only sync (no pilot) | 89.8879 / 96.2474 / 99.9629% | 98.977449 / 99.859183 / 99.999986% | 59.2 / 26.6 / 10.48 | 3.1655 / 1.91 / 1.0421 | 0.8828 / 0.9846 / 1.0 | 0.00 / 0.00 / 0.00 | 0.068 / 0.034 / 0.014 |
| lens-cycler stepping as the hop switch | 99.9871 / 100.0000 / 100.0000% | 99.999998 / 100.000000 / 100.000000% | 94.2 / 69.6 / 54.84 | 3.1726 / 1.916 / 1.0472 | 0.5505 / 0.371 / 0.1875 | 0.00 / 0.00 / 0.00 | 0.068 / 0.034 / 0.014 |
| static, open, no compensation (plain) | 99.9871 / 100.0000 / 100.0000% | 99.999998 / 100.000000 / 100.000000% | 51.2 / 25.6 / 10.24 | 0.22 / 0.19 / 0.16 | 1.0 / 1.0 / 1.0 | 0.00 / 0.00 / 0.00 | 0.0 / 0.0 / 0.0 |
| static, shielded | 99.9871 / 100.0000 / 100.0000% | 99.999998 / 100.000000 / 100.000000% | 52.2 / 26.1 / 10.44 | 1.284 / 0.905 / 0.538 | 1.0 / 1.0 / 1.0 | 0.00 / 0.00 / 0.00 | 0.0 / 0.0 / 0.0 |

| Volley length | Arrives exact, first try (worst / middle / best) | Throughput | Latency (ns) | Energy per word (pJ) |
|---|---|---|---|---|
| 4 words | 99.987 / 100.000 / 100.000% | 0.6531 / 0.9412 / 1.0 | 20.8 / 7.4 / 2.8 | 8.8354 / 4.9487 / 2.5747 |
| 16 words | 99.987 / 100.000 / 100.000% | 0.8828 / 0.9846 / 1.0 | 59.2 / 26.6 / 10.48 | 3.1726 / 1.916 / 1.0472 |
| 64 words | 94.720 / 100.000 / 100.000% | 0.9679 / 0.9961 / 1.0 | 212.8 / 103.4 / 41.2 | 1.7569 / 1.1579 / 0.6653 |
| 256 words | 38.030 / 79.531 / 100.000% | 0.9918 / 0.999 / 1.0 | 827.2 / 410.6 / 164.08 | 1.4029 / 0.9683 / 0.5698 |

**Plain reading of the timing ideas.** (1) The top latch deskew is the one that matters most: without it a 16-word volley arrives exact 0.0 / 0.0 / 77.9% of the time, with it 99.987 / 100.000 / 100.000%. (2) The prism-like bounce and long/short padding matters only when the latch is absent: without the latch and without padding, 83% of the hop positions (82.6% in all three cases) fall outside the timing window; with padding the share is 0; with the latch it is not needed, which is the "if need be". It costs 0.07 / 0.03 / 0.01 dB of padding loss and one path-length of latency (0.2 / 0.1 / 0.04 ns). (3) Opening the gate one step early lifts throughput from 83.7 / 92.8 / 95.3% to 88.3 / 98.5 / 100.0% and the sync failure from 4.4e-5 to 1.6e-12 in the worst case. (4) HoldGate with the pulsed laser cuts energy per word from 3.709 / 2.8012 / 2.2692 to 3.1726 / 1.916 / 1.0472 pJ, provided the hold test is made before the shield (an encrypted stream never repeats, so a hold after the cipher saves nothing). (5) TwinPath changes energy by under 0.2%. (6) A slow regulator beat as the only sync lowers delivery to 89.9 / 96.2 / 100.0% (a pilot is better; the beat remains a fallback). (7) The lens-cycler as the hop switch cuts throughput to 55.0 / 37.1 / 18.8% (mechanical stepping is too slow per volley; kept for slow setup only). Volley length: longer volleys raise throughput and lower delivery (64 words arrive exact 94.7% of the time in the worst case, 256 words 38% worst and 79.5% middle), so 16 words is the working length here; 64 words suits the middle and best cases.

**Timing ideas of the used in the final pass (names and dates only; secret details are not written here):** HoldGate hold-until-changed latch (12 Nov 2026); TwinPath short and long path (12 Nov, 6:47 PM); bounces for delay (12 Nov, 6:53 PM); folding or bouncing the short path to equalise (12 Nov, evening); top-of-stack latch as the deskew buffer (12 Nov, 7:27 PM); per-layer colour coding (12 Nov, 7:41 PM); faster-firing laser for the short path (12 Nov, 8:07 PM); laser pulsed with the storage (13 Nov, 12:19 AM); latch placement, do all 3 (16 Nov, 5:24 PM); short and long paths on every lane (16 Nov, 5:25 PM); activity signal (16 Nov, 5:28 PM); shutters and lens-cycler gate timing (17 Nov, 11:52 AM); open the gate one step early (17 Nov, 12:32 PM); keys, locks and clocks (escapement beat, balance-wheel and grandfather regulators, tourbillon) (18 Nov, 1:46 AM and 6:43 AM); the sealed-zone two-key mesh (18 Nov, 1:11 PM). No timing idea of the in the files was left out; trade-secret timing items are used and are named only here (details are in the sealed file).

**Prior-art note (known art; counsel judges).** Moving-target defence, frequency-hopping spread spectrum (Lamarr and Antheil, US 2,292,387, 1942), key ratcheting, cover traffic, burst-mode and time-division links, optical true-time-delay lines, equal-length routing and deskew latches are known. The volleys-while-shielded-and-moving combination, tied to the paths, latch and key mesh, may still be the; counsel judges that.

**Caveats.** Settle times, drift, observer speed, path spread, duty cycle, cipher costs and the 128-bit key are (A). The mesh success is counted once in the mesh stage and again inside the volley, so volley figures are very slightly low. No observer was built; exposure is modelled.

### 4.3h Rounding totaled to their side, the side keeps the whole difference  (work-match-2026-11-18/totaled_check.py, totaled_check.json; assumptions (A) are mine)

**Model.** The vendor side gets the rounded total; the side keeps the difference (exact minus rounded) as a whole number in the smallest unit, so exact = rounded + difference. Variant B: the vendor side runs its own per-step rounding (sequential float32, round half to even), and every step's rounding error is caught exactly (an error-free two-sum) and totalled; the total is the difference. Variant A: the vendor side gets the exact total rounded once. Data as in 4.3e (1,500 sums of 1,024 numbers; 60,000 unfused multiply-adds per case). Vendor-style means numpy proxies, not Nvidia hardware.

| Measure | Worst | Middle | Best |
|---|---|---|---|
| Unit (smallest step) of the whole numbers | 2^-52 | 2^-42 | 2^-23 |
| The side exact: vendor total plus the kept difference equals the exact sum (1,500 sums of 1,024 numbers) | 100.0% | 100.0% | 100.0% |
| Variant B (vendor side runs its own per-step rounding, every step's rounding caught and totalled): vendor-side output matches the vendor-style sequential result | 100.0% | 100.0% | 100.0% |
| Variant B: size of the kept difference, bits (largest / 99th percentile / mean, with sign) | 49 / 48 / 45.0 | 29 / 29 / 25.6 | 16 / 15 / 13.1 |
| Variant B: difference overflows 32 bits / 64 bits | 99.87% / 0.0% | 0.0% / 0.0% | 0.0% / 0.0% |
| Variant A (vendor side gets the exact total rounded once): vendor-side output matches the vendor-style sequential result | 6.0% | 5.67% | 7.13% |
| Variant A: size of the kept difference, bits (largest / 99th percentile / mean) | 44 / 43 / 40.2 | 25 / 24 / 20.7 | 11 / 10 / 9.0 |
| Variant A: difference overflows 32 bits / 64 bits | 99.07% / 0.0% | 0.0% / 0.0% | 0.0% / 0.0% |
| For comparison: the whole exact sum needs, bits (largest / 99th percentile / mean) | 69 / 68 / 66.2 | 50 / 49 / 46.8 | 35 / 35 / 35.0 |
| The whole exact sum overflows 32 bits / 64 bits | 100.0% / 87.47% | 100.0% / 0.0% | 100.0% / 0.0% |
| Multiply-add (unfused vendor-style, 60,000 each): kept difference, bits (largest / 99th percentile / mean) | 24 / 24 / 20.6 | 40 / 30 / 22.6 | 26 / 26 / 21.6 |
| Multiply-add: exact result needs, bits (largest / 99th percentile / mean) | 38 / 37 / 32.4 | 66 / 56 / 48.1 | 50 / 50 / 47.3 |
| Multiply-add: difference overflows 32 bits / 64 bits | 0.0% / 0.0% | 0.23% / 0.0% | 0.0% / 0.0% |
| Cost of catching every step's rounding (float operations per add: with / without) | 6 / 1 | 6 / 1 | 6 / 1 |

**Plain reading.** Variant B passes all three tests: the vendor side is the vendor-style result by construction (100%), the side recovers the exact sum in every one of the tested sums (100% in all three cases), and the difference is a smaller number than the exact total (worst case: 49 bits at most against 69; the exact total overflows 64 bits in 87.5% of the worst-case sums, the difference never does). It overflows 32 bits in 99.9% of the worst-case sums, so a 64-bit (or 49-bit) whole number is needed there. The cost is catching every step's rounding: 6 float operations per add instead of 1, or a wide exact accumulator. Variant A keeps the side exact but the vendor side matches the vendor-style sequential sum only 6.0% / 5.7% / 7.1%. Multiply-add: the difference needs 24 / 40 / 26 bits at most. This removes the rounding item of OS-A only as far as the vendor's per-step rounding and operation order are known and reproduced; the proxy is not a chip test.

**Prior-art note (known art; counsel judges).** Error-free transformations (Møller 1965, Knuth 1969, Dekker 1971), compensated summation (Kahan), double-double arithmetic, long exact accumulators (Kulisch), exact and reproducible summation libraries and residual tracking are known. The version (the vendor side keeps its rounding, the side keeps the whole difference, inside a sealed zone) may still be the; counsel judges that.

### 4.3i Keys on an x-axis and a y-axis , and the clock and gear confirmation (work-match-2026-11-18/xy_check.py, keys_xy.json; assumptions (A) as in 4.3f)

**Model.** A key carries a row of teeth on the x-axis and a column of teeth on the y-axis, and keys mesh on both axes. Three versions: (XY split) the ID bits are split across the two axes, both axes run at once on two channels (3 dB split loss, half the slots); (XY full, both axes must mesh) each axis carries the whole ID, so twice the teeth and both must fit; (XY full, either axis may mesh) either axis may cover for a bad one. Each version is combined with every key rule of 4.3f (2 to 5 keys, all-must-mesh or a majority, one channel or one channel per key), and every one of these meshes is then combined with every matcher, arithmetic and transport in the final pass (4.3k). Worst / middle / best.

| Keys, axes and rule | Layout | Mesh succeeds (worst / middle / best) | Wrong key accepted by read errors | Guess work (bits) | Latency (ns) | Energy (pJ) |
|---|---|---|---|---|---|---|
| 1D (the rows above); 2 keys, both must mesh  | one channel | 99.700 / 99.997 / 100.000% | 2.1e-15 / 2.1e-19 / 2.1e-23 | 270 | 27.1 / 13.55 / 5.42 | 59.4 / 51.3 / 43.2 |
| 1D (the rows above); 2 keys, both must mesh  | one channel per key | 99.654 / 99.997 / 100.000% | 2.8e-15 / 2.1e-19 / 2.1e-23 | 270 | 13.6 / 6.8 / 2.72 | 59.4 / 51.3 / 43.2 |
| 1D (the rows above); 3 keys, any 2 mesh | one channel | 99.999 / 100.000 / 100.000% | 6.3e-15 / 6.3e-19 / 6.3e-23 | 390 | 40.6 / 20.3 / 8.12 | 89.1 / 76.95 / 64.8 |
| 1D (the rows above); 3 keys, any 2 mesh | one channel per key | 99.987 / 100.000 / 100.000% | 1.2e-13 / 6.3e-19 / 6.3e-23 | 390 | 13.6 / 6.8 / 2.72 | 89.1 / 76.95 / 64.8 |
| 1D (the rows above); 5 keys, any 3 mesh | one channel | 100.000 / 100.000 / 100.000% | 9.6e-22 / 9.6e-28 / 9.6e-34 | 645 | 67.6 / 33.8 / 13.52 | 148.5 / 128.25 / 108.0 |
| 1D (the rows above); 5 keys, any 3 mesh | one channel per key | 99.774 / 100.000 / 100.000% | 7.1e-17 / 1.2e-27 / 9.6e-34 | 645 | 13.6 / 6.8 / 2.72 | 148.5 / 128.25 / 108.0 |
| XY split; 2 keys, both must mesh  | one channel | 99.654 / 99.997 / 100.000% | 2.8e-15 / 2.1e-19 / 2.1e-23 | 270 | 14.5 / 7.25 / 2.9 | 59.4 / 51.3 / 43.2 |
| XY split; 2 keys, both must mesh  | one channel per key | 94.980 / 99.997 / 100.000% | 6.0e-13 / 2.1e-19 / 2.1e-23 | 270 | 7.3 / 3.65 / 1.46 | 59.4 / 51.3 / 43.2 |
| XY split; 3 keys, any 2 mesh | one channel | 99.999 / 100.000 / 100.000% | 8.4e-15 / 6.3e-19 / 6.3e-23 | 390 | 21.7 / 10.85 / 4.34 | 89.1 / 76.95 / 64.8 |
| XY split; 3 keys, any 2 mesh | one channel per key | 96.267 / 100.000 / 100.000% | 3.8e-11 / 2.0e-18 / 6.3e-23 | 390 | 7.3 / 3.65 / 1.46 | 89.1 / 76.95 / 64.8 |
| XY split; 5 keys, any 3 mesh | one channel | 100.000 / 100.000 / 100.000% | 1.5e-21 / 9.6e-28 / 9.6e-34 | 645 | 36.1 / 18.05 / 7.22 | 148.5 / 128.25 / 108.0 |
| XY split; 5 keys, any 3 mesh | one channel per key | 71.657 / 100.000 / 100.000% | 1.6e-14 / 1.0e-21 / 9.6e-34 | 645 | 7.3 / 3.65 / 1.46 | 148.5 / 128.25 / 108.0 |
| XY full, both axes must mesh; 2 keys, both must mesh  | one channel | 99.309 / 99.994 / 100.000% | 1.0e-23 / 7.8e-28 / 7.8e-32 | 540 | 27.1 / 13.55 / 5.42 | 118.8 / 102.6 / 86.4 |
| XY full, both axes must mesh; 2 keys, both must mesh  | one channel per key | 90.213 / 99.994 / 100.000% | 2.2e-21 / 7.8e-28 / 7.8e-32 | 540 | 13.6 / 6.8 / 2.72 | 118.8 / 102.6 / 86.4 |
| XY full, both axes must mesh; 3 keys, any 2 mesh | one channel | 99.996 / 100.000 / 100.000% | 3.1e-23 / 2.3e-27 / 2.3e-31 | 780 | 40.6 / 20.3 / 8.12 | 178.2 / 153.9 / 129.6 |
| XY full, both axes must mesh; 3 keys, any 2 mesh | one channel per key | 87.733 / 100.000 / 100.000% | 1.2e-19 / 7.6e-27 / 2.3e-31 | 780 | 13.6 / 6.8 / 2.72 | 178.2 / 153.9 / 129.6 |
| XY full, both axes must mesh; 5 keys, any 3 mesh | one channel | 100.000 / 100.000 / 100.000% | 3.4e-34 / 2.2e-40 / 2.2e-46 | 1290 | 67.6 / 33.8 / 13.52 | 297.0 / 256.5 / 216.0 |
| XY full, both axes must mesh; 5 keys, any 3 mesh | one channel per key | 29.093 / 100.000 / 100.000% | 1.9e-27 / 2.3e-34 / 2.2e-46 | 1290 | 13.6 / 6.8 / 2.72 | 297.0 / 256.5 / 216.0 |
| XY full, either axis may mesh; 2 keys, both must mesh  | one channel | 99.999 / 100.000 / 100.000% | 1.1e-14 / 8.4e-19 / 8.4e-23 | 270 | 27.1 / 13.55 / 5.42 | 118.8 / 102.6 / 86.4 |
| XY full, either axis may mesh; 2 keys, both must mesh  | one channel per key | 99.871 / 100.000 / 100.000% | 2.4e-12 / 8.4e-19 / 8.4e-23 | 270 | 13.6 / 6.8 / 2.72 | 118.8 / 102.6 / 86.4 |
| XY full, either axis may mesh; 3 keys, any 2 mesh | one channel | 100.000 / 100.000 / 100.000% | 3.4e-14 / 2.5e-18 / 2.5e-22 | 390 | 40.6 / 20.3 / 8.12 | 178.2 / 153.9 / 129.6 |
| XY full, either axis may mesh; 3 keys, any 2 mesh | one channel per key | 99.946 / 100.000 / 100.000% | 1.5e-10 / 8.2e-18 / 2.5e-22 | 390 | 13.6 / 6.8 / 2.72 | 178.2 / 153.9 / 129.6 |
| XY full, either axis may mesh; 5 keys, any 3 mesh | one channel | 100.000 / 100.000 / 100.000% | 1.2e-20 / 7.7e-27 / 7.7e-33 | 645 | 67.6 / 33.8 / 13.52 | 297.0 / 256.5 / 216.0 |
| XY full, either axis may mesh; 5 keys, any 3 mesh | one channel per key | 97.605 / 100.000 / 100.000% | 1.2e-13 / 8.2e-21 / 7.7e-33 | 645 | 13.6 / 6.8 / 2.72 | 297.0 / 256.5 / 216.0 |

Best by each measure over all 1D and XY options whose success is at least 99.9% in all three cases (20,000 instructions; 14 of 48 options qualify):

| Keys, axes and rule | Layout | Mesh succeeds (worst / middle / best) | Wrong key accepted by read errors | Guess work (bits) | Latency (ns) | Energy (pJ) |
|---|---|---|---|---|---|---|
| **fastest:** 1D (the rows above); 3 keys, any 2 mesh | one channel per key | 99.987 / 100.000 / 100.000% | 1.2e-13 / 6.3e-19 / 6.3e-23 | 390 | 13.6 / 6.8 / 2.72 | 89.1 / 76.95 / 64.8 |
| **fastest on one channel (keys sent one after another):** XY split; 3 keys, any 2 mesh | one channel | 99.999 / 100.000 / 100.000% | 8.4e-15 / 6.3e-19 / 6.3e-23 | 390 | 21.7 / 10.85 / 4.34 | 89.1 / 76.95 / 64.8 |
| **cheapest in energy:** 1D (the rows above); 3 keys, any 2 mesh | one channel per key | 99.987 / 100.000 / 100.000% | 1.2e-13 / 6.3e-19 / 6.3e-23 | 390 | 13.6 / 6.8 / 2.72 | 89.1 / 76.95 / 64.8 |
| **most guess work:** XY full, both axes must mesh; 5 keys, any 3 mesh | one channel | 100.000 / 100.000 / 100.000% | 3.4e-34 / 2.2e-40 / 2.2e-46 | 1290 | 67.6 / 33.8 / 13.52 | 297.0 / 256.5 / 216.0 |
| **most guess work per pJ:** 1D (the rows above); 3 keys, any 2 mesh | one channel per key | 99.987 / 100.000 / 100.000% | 1.2e-13 / 6.3e-19 / 6.3e-23 | 390 | 13.6 / 6.8 / 2.72 | 89.1 / 76.95 / 64.8 |
| **highest worst-case success:** XY full, either axis may mesh; 5 keys, any 3 mesh | one channel | 100.000 / 100.000 / 100.000% | 1.2e-20 / 7.7e-27 / 7.7e-33 | 645 | 67.6 / 33.8 / 13.52 | 297.0 / 256.5 / 216.0 |

**Plain reading.** (1) XY split halves the key time on one channel (3 keys, any 2: 21.7 ns against 40.6 ns worst) at the same energy and guess work, and keeps the worst-case success at 99.999%; with one channel per key it halves the time again but the split loss drops the worst-case success to 96% for three keys and to 72% for five, so it qualifies only in the middle and best cases. (2) XY full, both axes must mesh doubles the guess work (540 bits against 270 for two keys; 1,290 bits against 645 for five keys) and cuts false accepts by a factor of 1e8 or more, at twice the energy and a lower worst-case success when parallel. (3) XY full, either axis may mesh gives the highest worst-case success (99.999% to 100%) and the same guess work as one axis; it protects against read errors, not against forgery. (4) The chain rate does not move (97.452% at 20,000 instructions in the worst case for all of them, within 0.002 points); the XY choice changes only latency, energy and guess work. No option is best at everything; the fastest overall is three keys any two, one channel per key, in one dimension (13.6 ns), and the most guess work is five keys with XY both axes (1,290 bits, 297 pJ).

**Confirmation: the clock, gear and other timing or mechanism ideas, with dates (names only; secret details are not written here).** Clocks and gears: keys, locks and clocks with Swiss lever escapement and balance wheel, hairspring, grandfather pendulum and anchor escapement, verge, remontoire and tourbillon (18 Nov 2026, 1:46 AM and ; KEYS-LOCKS-CLOCKS-2026-11-18.md); overlapping rotating keys including three in a triangle, spinning or stationary (18 Nov, 1:46 AM); a centre gear with radiating keys, locks and gears, an open centre with smaller perimeter gears, junk-boat-style meshing, welding and locking, touching bearings carrying heat (18 Nov, 6:43 AM); the shutters and lens-cycler wheel (17 Nov, 11:52 AM); TwinPath with its gear-ratio picture of a fast and a slow path (12 Nov, 6:47 PM); spinning parts and magnets (17 Nov, 1:25 to 1:43 AM). Other timing ideas: the list in 4.3g. How they were used: the mechanical clock and gear ideas are too slow for per-bit work (the best mechanical window is about 45 ns, the lens-cycler as a hop switch cuts throughput to 55% / 37% / 19%), so they enter as a slow reference (the regulator beat as a fallback sync, 4.3g), as the stepping of a gate (cycler) and as the logic of the key mesh (lock, tooth, meshing, 4.3f and here); the gear-ratio picture is carried by TwinPath, where the x and y axes can use the long path as a delay line to arrive together. Nothing of the in the timing or mechanism family was left out.

**Prior-art note (known art; counsel judges).** Two-dimensional codes and row-and-column addressing, crossbar and matrix keypads, multi-axis keys and dimple-and-bitting locks, 2-D barcodes and error-correcting product codes are known. The keys meshing on both axes in a sealed zone, with per-tooth locks and a majority rule, may still be the; counsel judges that.

**Caveats.** Same (A) assumptions as 4.3f; guess work counts lock bits only; the axes are modelled as independent channels.

### 4.3j Ink principles: vanishing ink and steering with metals, electrons and fields  (work-match-2026-11-18/ink_check.py, ink_check.json; every device figure is (A), in the range of published devices)

**Physical principles used.** (1) Vanishing or invisible ink: a pattern that stays hidden until a reaction or activation (heat, light, a chemical, a voltage) reveals it, and that fades or is erased after use. (2) Photochromic: light switches molecules between two forms; the form relaxes back by itself or with heat. (3) Thermochromic: heat changes the colour. (4) Electrochromic: a voltage moves ions and electrons and changes the colour (a redox change). (5) Electrophoretic: charged pigment particles in a fluid are moved by an electric field, which shows or hides the pattern (the principle of electronic-paper displays). (6) Magnetic ink and ferrofluid: magnetic particles are moved by a magnet or coil, so the pattern is steered to another place. (7) Metals and electrodes: reversible metal plating and stripping by charge, and conductive metal inks, move or form the pattern; electromigration (electrons pushing metal atoms) is a wear risk. Applied to the sealed zone: the key pattern is written as ink, hidden at rest, armed (readable) only for the key mesh, then erased; with steering the pattern also sits at a different place each time (a moving key store, the physical version of the moving volleys of 4.3g).

**The past metals, electrons, magnet and material words (with dates).** 17 Nov 2026,: "Or magnets?"; 17 Nov,: options for lowering, dispersing or absorbing magnetic fields; 17 Nov, between 1:29 and: magnetic fields stored or converted into energy, and electric charges acting as gunpowder, or sound, vibrations or frequency, with magnets spun fast; 16 Nov: materials, metal bits, dust, gas, liquid and water, and organic to metals to powders; 17 Nov, 11:52 AM: flood gates with gases, liquids, solids or powders; 18 Nov, 12:32 PM: tags that find each other "by magnetic"; 18 Nov, 1:46 AM: rotating keys that pass bits, energy or heat. No earlier word of the about ink was found in the files; is logged as a new idea of the, and "remember" may point to a conversation that is not in the files read.

**Test.** The ink stores the key; a key store captured at a random moment is readable for the share of time it is armed. Arm and erase times, wear cycles, energy, a ghost of the erased key (1e-2 / 1e-3 / 1e-4) and stray reveal at rest (1e-3 / 1e-5 / 1e-7) are (A) (worst / middle / best). The ink may re-key only as fast as it can arm and erase, with the key readable at most 1% of the time; steered inks (electrophoretic, magnetic) also move the pattern among 16 places, so a fixed probe sees it 1/16 of the time. The keys are three, any two, in the final pass; every ink type is combined with every key rule, XY version, matcher, arithmetic and transport in 4.3k.

| Key storage | Chain bit-identical, 20,000 instructions (worst / middle / best) | Key store readable at a random moment | Ink arm and erase time (ns) | Volleys between re-keys the ink allows | Share of the session read if the key store leaks | Wear life at that cadence (hours) | Extra energy (pJ per volley) |
|---|---|---|---|---|---|---|---|
| Electronic keys, no ink (the setup above) | 97.439 / 99.939 / 99.999% | 100% (readable at all times) | none | 1,000 (the mesh renews it) | 0.1% | no limit | 0 |
| photochromic (light reveals, fades by itself) | 97.439 / 99.939 / 99.999% | 2.1% / 1.1% / 1.01% | 1e+06 + 1e+07 / 1e+04 + 1e+05 / 1e+02 + 1e+03 | 9e+06 / 2e+05 / 5.1e+03 | 100% / 19.9% / 0.515% | 1.53 / 0.153 / 0.0154 | 0.0111 / 0.0502 / 0.194 |
| thermochromic (heat reveals) | 97.439 / 99.939 / 99.999% | 2.1% / 1.1% / 1.01% | 1e+07 + 1e+07 / 1e+06 + 1e+06 / 1e+05 + 1e+05 | 1.6e+07 / 3.6e+06 / 9.3e+05 | 100% / 100% / 93.1% | 27.8 / 27.8 / 27.8 | 0.0612 / 0.0828 / 0.107 |
| electrochromic (voltage reveals and fades) | 97.439 / 99.939 / 99.999% | 2.1% / 1.1% / 1.01% | 1e+08 + 1e+08 / 1e+07 + 1e+07 / 1e+06 + 1e+06 | 1.6e+08 / 3.6e+07 / 9.3e+06 | 100% / 100% / 100% | 27.8 / 27.8 / 27.8 | 0.0612 / 0.0276 / 0.0107 |
| electrophoretic (charged pigment moved by a field) | 97.439 / 99.939 / 99.999% | 0.131% / 0.0688% / 0.0631% | 1e+08 + 1e+08 / 1e+07 + 1e+07 / 1e+06 + 1e+06 | 1.6e+08 / 3.6e+07 / 9.3e+06 | 100% / 100% / 100% | 2.78e+03 / 2.78e+03 / 2.78e+03 | 0.00612 / 0.00828 / 0.0107 |
| magnetic ink steered by a magnet or metal electrodes | 97.439 / 99.939 / 99.999% | 0.131% / 0.0688% / 0.0631% | 1e+07 + 1e+07 / 1e+06 + 1e+06 / 1e+05 + 1e+05 | 1.6e+07 / 3.6e+06 / 9.3e+05 | 100% / 100% / 93.1% | 2.78e+03 / 2.78e+03 / 2.78e+03 | 0.612 / 0.276 / 0.107 |

**Plain reading.** (1) The chain rate is unchanged (arming succeeds 99.9% to 99.999% per key and any two of three must arm), the extra energy is under 1 pJ per volley and the extra latency about 2% of the mesh time: the ink is cheap in the chain. (2) It hides the key: a key store captured at a random moment is readable 1% to 2% of the time with a static ink, and 0.06% to 0.13% with a steered ink, against 100% for electronic keys. (3) The price is the re-key cadence: arm and erase take from 0.1 microsecond to 100 ms in these devices (photochromic, best case, to electrochromic, worst case), so the ink can re-key only every 5,000 volleys (photochromic, best case) to 160 million volleys (electrochromic, worst case), against 1,000 for the electronic mesh; if the key store leaks, the share of the session read rises from 0.1% to 0.5% (photochromic best), 19.9% (photochromic middle) and up to the whole session (93% to 100%) for all the others. (4) Wear: from 55 seconds (photochromic, best case, the fastest cadence) and 9 minutes (photochromic, middle) up to 2,780 hours (steered inks), at the cadence the ink needs; the photochromic wears out fastest because it cycles most often with the fewest cycles available. (5) Ink cannot gate individual teeth at nanosecond speed; it only arms and erases keys. Only the best-case photochromic ink approaches the electronic cadence; every other row trades hiding at rest for slow re-keying. No hybrid is assumed here.

**Prior-art note (known art; counsel judges).** Invisible and vanishing inks (ancient, with heat, light or chemical reveal), photochromic, thermochromic and electrochromic materials, electrophoretic displays (electronic paper), ferrofluid and magnetic-particle displays, electrowetting, reversible metal electrodeposition, UV-reactive security inks and physically unclonable inks, and self-erasing media are known. The use of ink-like hidden, armed and erased, field-steered key patterns inside a sealed zone, tied to the keys, teeth and volleys, may still be the; counsel judges that.

**Caveats.** All device times, cycles, energies, ghost and stray rates are (A). No chemistry was run; nothing here is a measured device. The wear life assumes continuous operation at the cadence shown.

### 4.3k Final combined pass , all inventions marked helped or not , improvement pass ; translator only  (work-match-2026-11-18/: combined_final.py, improve_pass.py)

**What was combined.** Matcher (the veins matcher, the exact codes: primes, 1s/0s, Roman numerals, Braille, alphabet; and the colour/flash mix) x key mesh (none, or 2 to 5 keys, serial or parallel) x arithmetic (rounding on their side only; exact then round once; zero-and-restamp every 8 or 32; fixed-point; and the two  versions) x transport (no latch, latch deskew, and three volley versions: all the timing ideas, no top latch, no latch and no path compensation). 70,805 setups per size (the key mesh now also includes the x/y-axis keys of 4.3i and the ink-armed keys of 4.3j) at 300, 2,000 and 20,000 instructions, worst / middle / best. The chain rate is the product of: instruction found, keys mesh, 32-bit value arrives exact, arithmetic matches the vendor-style sequential result (numpy proxy).

**Best setup at 20,000 instructions (ranked by worst, then middle, then best chain rate, then exactness on the side, then latency):**

| Matcher | Key mesh | Arithmetic | Transport | Whole chain bit-identical to the vendor-style result (worst / middle / best) | The side exact (worst / middle / best) | Latency (ns) | Energy (pJ) | Observer with 1 detector captures / share read if a key leaks (worst) |
|---|---|---|---|---|---|---|---|---|
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] |  vendor gets rounded total (its own per-step rounding), the side keeps the whole difference | latch deskew | 97.452 / 99.939 / 99.999% | 100 / 100 / 100% | 32.7 / 9.15 / 2.15 | 217 / 135 / 70.1 | 100.00% / 1e+00 |
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] | rounding on their side only, vendor's own order and rounding per step | latch deskew | 97.452 / 99.939 / 99.999% | 5 / 6 / 7% | 32.7 / 9.15 / 2.15 | 217 / 135 / 70.1 | 100.00% / 1e+00 |

**Best setup that is shielded and moving (volleys):**

| Matcher | Key mesh | Arithmetic | Transport | Whole chain bit-identical to the vendor-style result (worst / middle / best) | The side exact (worst / middle / best) | Latency (ns) | Energy (pJ) | Observer with 1 detector captures / share read if a key leaks (worst) |
|---|---|---|---|---|---|---|---|---|
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] |  vendor gets rounded total (its own per-step rounding), the side keeps the whole difference | volleys, shielded + moving, all the timing ideas (-) | 97.439 / 99.939 / 99.999% | 100 / 100 / 100% | 40.7 / 10.1 / 2.39 | 211 / 130 / 65.8 | 0.78% / 1e-03 |
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] |  vendor gets rounded total (its own per-step rounding), the side keeps the whole difference | volleys, shielded + moving, no top latch | 0.000 / 0.000 / 77.942% | 100 / 100 / 100% | 40.7 / 10.1 / 2.39 | 211 / 130 / 65.8 | 0.78% / 1e-03 |
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] |  vendor gets rounded total (its own per-step rounding), the side keeps the whole difference | volleys, shielded + moving, no latch and no path compensation | 0.000 / 0.000 / 13.601% | 100 / 100 / 100% | 40.5 / 10 / 2.35 | 211 / 130 / 65.8 | 0.78% / 1e-03 |

**Best per arithmetic (protected setups, 20,000 instructions):**

| Matcher | Key mesh | Arithmetic | Transport | Whole chain bit-identical to the vendor-style result (worst / middle / best) | The side exact (worst / middle / best) | Latency (ns) | Energy (pJ) | Observer with 1 detector captures / share read if a key leaks (worst) |
|---|---|---|---|---|---|---|---|---|
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] |  vendor gets rounded total (its own per-step rounding), the side keeps the whole difference | latch deskew | 97.452 / 99.939 / 99.999% | 100 / 100 / 100% | 32.7 / 9.15 / 2.15 | 217 / 135 / 70.1 | 100.00% / 1e+00 |
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] | rounding on their side only, vendor's own order and rounding per step | latch deskew | 97.452 / 99.939 / 99.999% | 5 / 6 / 7% | 32.7 / 9.15 / 2.15 | 217 / 135 / 70.1 | 100.00% / 1e+00 |
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] |  vendor gets the exact total rounded once, the side keeps the whole difference | latch deskew | 5.847 / 5.667 / 7.130% | 100 / 100 / 100% | 32.7 / 9.15 / 2.15 | 217 / 135 / 70.1 | 100.00% / 1e+00 |
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] | fixed-point 2^32 on the side, no rounding | latch deskew | 5.141 / 5.397 / 7.475% | 100 / 100 / 100% | 32.7 / 9.15 / 2.15 | 217 / 135 / 70.1 | 100.00% / 1e+00 |
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] | the side whole + zero and restamp every 8 | latch deskew | 4.678 / 5.572 / 6.850% | 39 / 39 / 96% | 32.7 / 9.15 / 2.15 | 217 / 135 / 70.1 | 100.00% / 1e+00 |
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] | the side whole (exact), rounded once at the boundary | latch deskew | 4.580 / 5.721 / 6.825% | 100 / 100 / 100% | 32.7 / 9.15 / 2.15 | 217 / 135 / 70.1 | 100.00% / 1e+00 |
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] | the side whole + zero and restamp every 32 | latch deskew | 4.044 / 4.597 / 7.425% | 25 / 24 / 84% | 32.7 / 9.15 / 2.15 | 217 / 135 / 70.1 | 100.00% / 1e+00 |

**Same table for 2,000 and 300 instructions (best protected, then best volleys):**

| Matcher | Key mesh | Arithmetic | Transport | Whole chain bit-identical to the vendor-style result (worst / middle / best) | The side exact (worst / middle / best) | Latency (ns) | Energy (pJ) | Observer with 1 detector captures / share read if a key leaks (worst) |
|---|---|---|---|---|---|---|---|---|
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] |  vendor gets rounded total (its own per-step rounding), the side keeps the whole difference | latch deskew | 98.621 / 99.951 / 100.000% | 100 / 100 / 100% | 25 / 7.14 / 1.75 | 161 / 101 / 52.9 | 100.00% / 1e+00 |
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] | rounding on their side only, vendor's own order and rounding per step | latch deskew | 98.621 / 99.951 / 100.000% | 5 / 6 / 7% | 25 / 7.14 / 1.75 | 161 / 101 / 52.9 | 100.00% / 1e+00 |

| Matcher | Key mesh | Arithmetic | Transport | Whole chain bit-identical to the vendor-style result (worst / middle / best) | The side exact (worst / middle / best) | Latency (ns) | Energy (pJ) | Observer with 1 detector captures / share read if a key leaks (worst) |
|---|---|---|---|---|---|---|---|---|
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] |  vendor gets rounded total (its own per-step rounding), the side keeps the whole difference | volleys, shielded + moving, all the timing ideas (-) | 98.608 / 99.951 / 100.000% | 100 / 100 / 100% | 33 / 8.14 / 1.99 | 156 / 96 / 48.6 | 0.78% / 1e-03 |
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] | rounding on their side only, vendor's own order and rounding per step | volleys, shielded + moving, all the timing ideas (-) | 98.608 / 99.951 / 100.000% | 5 / 6 / 7% | 33 / 8.14 / 1.99 | 156 / 96 / 48.6 | 0.78% / 1e-03 |
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 3 keys, any 2 mesh [ser] |  vendor gets rounded total (its own per-step rounding), the side keeps the whole difference | volleys, shielded + moving, all the timing ideas (-) | 98.608 / 99.951 / 100.000% | 100 / 100 / 100% | 24.9 / 5.97 / 1.55 | 94.6 / 58.3 / 29.6 | 0.78% / 1e-03 |
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 3 keys, any 2 mesh [ser] | rounding on their side only, vendor's own order and rounding per step | volleys, shielded + moving, all the timing ideas (-) | 98.608 / 99.951 / 100.000% | 5 / 6 / 7% | 24.9 / 5.97 / 1.55 | 94.6 / 58.3 / 29.6 | 0.78% / 1e-03 |

| Matcher | Key mesh | Arithmetic | Transport | Whole chain bit-identical to the vendor-style result (worst / middle / best) | The side exact (worst / middle / best) | Latency (ns) | Energy (pJ) | Observer with 1 detector captures / share read if a key leaks (worst) |
|---|---|---|---|---|---|---|---|---|
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] |  vendor gets rounded total (its own per-step rounding), the side keeps the whole difference | latch deskew | 99.094 / 99.963 / 100.000% | 100 / 100 / 100% | 20.9 / 6.13 / 1.54 | 134 / 83.5 / 44.2 | 100.00% / 1e+00 |
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] | rounding on their side only, vendor's own order and rounding per step | latch deskew | 99.094 / 99.963 / 100.000% | 5 / 6 / 7% | 20.9 / 6.13 / 1.54 | 134 / 83.5 / 44.2 | 100.00% / 1e+00 |

| Matcher | Key mesh | Arithmetic | Transport | Whole chain bit-identical to the vendor-style result (worst / middle / best) | The side exact (worst / middle / best) | Latency (ns) | Energy (pJ) | Observer with 1 detector captures / share read if a key leaks (worst) |
|---|---|---|---|---|---|---|---|---|
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] |  vendor gets rounded total (its own per-step rounding), the side keeps the whole difference | volleys, shielded + moving, all the timing ideas (-) | 99.081 / 99.963 / 100.000% | 100 / 100 / 100% | 28.9 / 7.13 / 1.78 | 128 / 78.9 / 39.9 | 0.78% / 1e-03 |
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 5 keys, any 3 mesh [ser] | rounding on their side only, vendor's own order and rounding per step | volleys, shielded + moving, all the timing ideas (-) | 99.081 / 99.963 / 100.000% | 5 / 6 / 7% | 28.9 / 7.13 / 1.78 | 128 / 78.9 / 39.9 | 0.78% / 1e-03 |
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 3 keys, any 2 mesh [ser] |  vendor gets rounded total (its own per-step rounding), the side keeps the whole difference | volleys, shielded + moving, all the timing ideas (-) | 99.081 / 99.963 / 100.000% | 100 / 100 / 100% | 22.3 / 5.35 / 1.43 | 78 / 48.1 / 24.4 | 0.78% / 1e-03 |
| the veins matcher (steered tag, 8-way) | XY full, either axis may mesh | 3 keys, any 2 mesh [ser] | rounding on their side only, vendor's own order and rounding per step | volleys, shielded + moving, all the timing ideas (-) | 99.081 / 99.963 / 100.000% | 5 / 6 / 7% | 22.3 / 5.35 / 1.43 | 78 / 48.1 / 24.4 | 0.78% / 1e-03 |

**Plain reading.** (1) The chain rate is set by identifying the instruction, not by the keys: every key option ties to within 0.002 points, so the mesh is chosen on latency, energy and guess work (criteria table in 4.3i). The best setup at all three sizes uses the veins matcher (steered tag, 8-way, spare routes, HoldGate, TwinPath), a majority key mesh (any 3 of 5, or any 2 of 3 when energy matters; x/y-axis keys when guess work or one-channel speed matters), the arithmetic (the vendor side runs its own per-step rounding and the side keeps the whole difference), and latch-deskewed transport. It is the only arithmetic that is both the vendor-style result (100% by construction) and exact on the side (100%) at once; all other arithmetic choices give 4% to 8% match to the vendor-style sequential result. (2) The volley version (shielded and moving) costs about 0.01 points of chain rate in the worst case (97.439% against 97.452% at 20,000), 7 to 8 ns more latency worst case and slightly lower energy (hold gating), and cuts a narrow observer's capture from 100% to 0.78% and the share read after a key leak from 100% to 0.1%. (3) Without the top latch, volleys fail in the worst and middle cases (0%) and reach 77.9% in the best case: the latch is required. (4) Worst-case chain rate falls with the number of instructions (99.08% at 300, 98.61% at 2,000, 97.44% at 20,000) because one-channel identification gets harder; the other two cases stay above 99.9%.

**: improvement pass.** Lever tested: return fire. The volley's own return shot repeats a chain that the key mesh found failed; errors are assumed independent between attempts (A) and the mesh misses a wrong key only at its false-accept rate. Spare routes, the early gate, the latch and the arithmetic were already in the best setup. Chain rate with 0 / 1 / 2 repeats, worst / middle / best, 20,000 instructions: 0 repeat(s): 97.43949 / 99.93852 / 99.99939%; 1 repeat(s): 99.93444 / 99.99996 / 100.00000%; 2 repeat(s): 99.99832 / 100.00000 / 100.00000%. Mean latency and energy rise only in the worst case (41.7 ns against 40.7 ns and 109.9 pJ against 107.1 pJ with one repeat). At 300 instructions one repeat gives 99.992% worst case. What could not be improved with the ideas alone: the arithmetic match is to a numpy proxy, not a chip; whether the vendor's real per-step order and fused behaviour can be reproduced stays open (OS-A item 3).

**: all inventions and newer ideas, marked helped or not (marking from the tests above; no new runtime for other inventions).** HELPED = a measured gain in the tests above; NO EFFECT = in the model, no change; NOT HELPING = tested and worse, or does not touch the translator; NOT TESTED = no model of the to test.

| Invention or piece | Mark | Evidence |
|---|---|---|
| Optical memory chip line: prism optical stack, HoldGate, TwinPath, bounce for delay, laser pulsed with storage, top latch, activity signal, per-layer colour | HELPED | Each is a switch in the ablation of 4.3g: the top latch is required for volleys; HoldGate with the pulsed laser cuts energy per word by 14% to 54%; padding and TwinPath remove path skew only when the latch is absent |
| CPU package optical links (around a core) | HELPED | The link margins and hop energy set every transport number |
| Tree, roots, veins, helices, magnet | HELPED | The best matcher is a steered tag on veins 8-way paths (4.3b) |
| Spare lanes and reroute (A6 pick) | HELPED | Repair term of the matcher; keeps 20,000 instructions reachable in the middle and best cases |
| Keys, locks, Swiss and grandfather clocks | HELPED | Per-tooth locks and key meshing (4.3f); the clock beat works as a fallback sync only (worst-case delivery 89.9% against 99.99% with a pilot) |
| Keys on an x-axis and y-axis  | HELPED | Halves key time on one channel at the same energy and guess work; both-axes version doubles guess work at twice the energy (4.3i) |
| Ink principles: vanishing ink, electrochromic, electrophoretic, photochromic, magnetic ink steered by metals, electrons and fields  | HELPED (hides keys at rest), with a cost | Key store readable 1% to 2% of the time (0.06% to 0.13% steered) instead of 100%; re-keying slows to 5,000 volleys or more (4.3j) |
| Game boards, rules and mazes as routes, codes, keys and checks (to) | NOT HELPING on match rate; one cheap check helps | None beat the veins routing; grid route 92% worst case as a route alone (the veins 8-branch 97%); the domino end-match check is cheapest at 11 slots; the Dos pair-sum key is fastest and weakest; mazes cost latency for forgery work (4.3l) |
| Golden ratio, pi and nautilus designs (to) | NOT HELPING (ties) | Golden spacing cuts spur crosstalk but loses delivery at the same period; pi spacing fails; nautilus path layouts change nothing measurable; Fibonacci and pi key patterns tie on match rate (4.3l) |
| Periodic table, molecules and assigned weights as codes and keys  | NOT HELPING (ties) | Valid and compact (molecule key: 95 bits of forgery work at 12 ns worst) but the match rate ties with plain keys (4.3l) |
| Bypassing the DMZ  | FASTER, LESS SAFE | About 1 ns faster in the middle case and 0.00005 points more accurate; the wire is fully readable and the other side sees plaintext (4.3l) |
| One-way relay with wipe to placeholder and takeover  | HELPED (residue) | Residue chance 100% to 3e-5 worst case; match above 99.98% worst case; full overlap of wipe and takeover breaks matching (about 82%) (4.3l) |
| Thin wall with codes bypassing or shooting through each other (item 21,) | TESTED: bypass wins the worst case | Both cost match rate in the worst case (bypass 98%, shoot-through 92% at 20,000, against 99.998% with no wall) and tie in the middle and best cases; shoot-through uses one aperture, bypass two (4.3l Result 7) |
| Magnets for power, spinning magnets, magnetic-field absorbers (17 Nov) | NOT HELPING | Power and heat ideas; only the magnetic tag of the 18 Nov 12:32 PM routing idea matters here, and it was tested as a route in 4.3b |
| Open the gate one step early | HELPED | Throughput up from 83.7% to 88.3% (worst), sync failure 4.4e-5 to 1.6e-12 |
| Shutters and lens-cycler gate | NOT HELPING (per volley) | As the hop switch it cuts throughput to 55% / 37% / 19%; mechanical stepping suits slow setup only |
| Towers and tiers | NO EFFECT | They carry the unlock and tier map of the software plan, not the translator numbers |
| Path monitor, radiation-hard and cold latches | NOT TESTED | No model of the translator uses them; the path monitor could serve as the alarm for the key mesh |
| Pumps, flood gates, hollow core, fan space, heating and cooling media, superfluids, places and climates | NOT HELPING | Thermal and mechanical; no effect on matching, timing or numbers in these tests |
| Qubits and quantum control racks; quantum beyond qubits | NOT HELPING / NOT TESTED | there is no qubit to model (Section 3); control racks would be users of compute, not part of the translator; secure-link ideas outside qubits stay open (OQ7) |
| Original six (vehicle, ice module, hull, power and compute campus, orbital compute, fab park) | NOT HELPING (they would use it) | The campus and orbital compute would run translated code; no runtime was started for them . Nuclear is kept separate and not included |
| Software plan (tiers, unlock, sealed zone, decoys, shuffle) | HELPED | The translator sits inside it; the key mesh and the shielded volleys are its sealed-zone transport |
| New this session: colour-light matcher and reverses, exact codes, restamp, timing-encoded values, multi-key, volleys, totaled rounding | HELPED | Results of 4.3b to 4.3h |

**Status.** OS-A stays PARTLY addressed. Open (hint-free), item 3 of the translator list, rounding, conversion and overflow: Goal: results identical to the original, number for number, including after vendor updates, with exact conversion of float inputs and outputs and defined behaviour at division, shifting and overflow. Limits: the side, the ideas only; performance not compromised. Beat: with arithmetic the chain reaches 97.44% / 99.94% / 99.999% (worst / middle / best at 20,000 instructions) bit-identical to a numpy vendor-style sequential float32 sum, and 99.93% / 99.99996% / 100% with one repeat; a chip-level match, the multiply-add fused or not, division, square root and shifts are not tested.

**Caveats.** Everything marked (A) is mine; the vendor-style results are numpy proxies, not Nvidia match rates; the ranking is a model, not a measurement.

### 4.4 Public-facts note (known art; not the; counsel judges)

- **Encryption and obfuscation to protect code, and server-based licensing, are known prior art.** Examples: US patent 6,343,280 (2002) moves selected instruction sequences to a license server and runs them there after authorization; a published 2009 application extracts essential code and data and delivers them only after the server validates the caller. Hiding code in locked, vendor-side environments and encrypting code until it is needed are long used.
- **Decoy code, junk steps, shuffled or swapped sections and false positives are known art in code obfuscation** (published in the software-protection literature, for example the 1997 taxonomy of obfuscating transformations; not re-opened this turn). Running two implementations side by side to compare them is known (redundant and lockstep execution). Sending big jobs to a shared pool and ordering jobs by size and length is known scheduling practice.
- **General obfuscation has theoretical limits:** a program cannot in general be made fully unintelligible to someone who has it (Barak and others, 2001), and white-box protection has formal impossibility results (eprint 2008/273). Anything run on a user's own machine can in principle be watched; code that only runs on the side of a link is the stronger form.
- **Instruction mapping tables, binary translation and confidential-computing enclaves (sealed, vendor-neutral zones) are known art.** The specific combination with the encrypted list, the decoys and the unlock system may still be the; counsel judges that. Using public instruction documentation is generally acceptable, copying vendor code is not; counsel should check that line.
- **Enigma is broken.** Bletchley Park first broke German Enigma traffic in January 1940, and Polish cryptanalysts did earlier work. The Zodiac 340-character cipher was solved in December 2020. Modern practice uses open, tested standards such as AES (NIST FIPS 197, 2001), so an Enigma-style or home-made cipher is not the practical form. This is public knowledge, not the invention.
- **Deterministic ordering, opcode numbering and prime encoding are known art** (see 4.3c).
- **Matching by wavelength or light pattern is known art.** Wavelength-division multiplexing (many colours on one fibre, 16 or more channels, 80 pm per K drift, crosstalk limits) is standard; optical content-addressable memory and optical lookup tables, prism and grating spectrometers, acoustic resonator banks, pulse-position and time-slot coding, optical delay lines, and branching routing trees (fat trees, H-trees) are all published. Per-layer wavelength taps are known (Samsung US9449653B2). The combination (colour or any mix of the carriers as the key inside a sealed matching zone, with veins-style routing and spares) may still be the; counsel judges that.
- **What may still be the:** the specific combination in the words (hybrids that carry all of CUDA and all of the pure version, split by tier and turned on by an unlock; the brain and boxes with the strength-and-duration rule; the parallel run lined up while encrypted) is not claimed to be old. Counsel judges that. the idea must not be assumed new because the parts are not.

### 4.5 optional design-side conclusions (interpretation of the sims and of the colour-light matcher test, which rule suits which mix, practical cautions) are appended to SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md and not offered as answers.

### 4.3l Final pass: all 17+ items and every past idea combined, games and mazes (to), the DMZ bypassed , the one-way relay , ratios and organic designs (to), ranked  (work-match-2026-11-18/: engine.py, engine_codes.py, codes.py, xy_check.py, ratios_check.py, relay_check.py, volley_check2.py, full_space2.py, final_tables.py; every parameter marked (A) is mine)

**What was run (translator setup only, the ideas only).** Stage 1, the matcher: every carrier set, every route (the tree, roots, veins, table, plus nine new game and maze routes), every code set of one to three codes (19 codes now: the 8 exact codes, periodic table, molecules, assigned weights, golden-ratio code, pi code, and six game codes), series or parallel, with the spares, HoldGate and TwinPath on or off. Stage 2, the DMZ key mesh: 1,225 key setups (the two-key and multi-key rules, x/y-axis keys, 13 new key families from the periodic table, molecules, weights, golden ratio, pi, chess, checkers, go, mahjong, domino end-matching, Connect-4 stacking, mazes and Dos pair-sum, each with five ink kinds or none). Stage 3, arithmetic and rounding (7 policies including totaled rounding with the whole difference). Stage 4, transport and timing (24 volley, timing, golden-ratio spacing and nautilus variants) crossed with six board checks (grid parity, Minesweeper-style neighbour count, domino end-match, mahjong set-completion, go liberty count, none). Stage 5, return fire (0, 1, 2 repeats). Stage 6, the one-way relay modes of (8 modes, applied exactly to the winners of each class because the relay is a multiplier that cannot change which setup wins on match rate).

**How 'all combinations' was done and counted .** Every matcher row is enumerated and counted; rows with identical results in all three cases are merged and evaluated once with their multiplicity. Then the setups that are beaten on all six numbers (success and latency in worst, middle and best) by another setup cannot win any ranking built on those numbers, so only the non-beaten front is crossed with every mesh, arithmetic, transport, check and repeat in numpy. This is exact for the ranking by match rate, latency and exposure; it is not a sample. The counts are below.

| Size (instructions) | Matcher rows | Unique outcomes | Not-beaten front | Meshes | Arithmetics | Transport x check | Repeats | Relay modes | Total combinations counted |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 300 | 728,688 | 74,449 | 55 | 1369 | 7 | 144 | 3 | 8 | 27,511,970,107,023,360 |
| 2000 | 728,688 | 106,777 | 65 | 1369 | 7 | 144 | 3 | 8 | 27,511,970,107,023,360 |
| 20000 | 728,688 | 116,425 | 43 | 1369 | 7 | 144 | 3 | 8 | 27,511,970,107,023,360 |

Exactness rule used in every ranking: the side must be bit-exact (at least 99.99% in all three cases). Without that rule, 'rounding on their side only' ties on vendor match and leaves the side at 4.7% to 6.8% exact, which is not a solution.

**Result 1: the best overall setup (the solution, on the model).** Match rate = chance the right instruction is found x key mesh passes x the value is exact on the side x the result matches the vendor-style result, after retries.

| Size | Class | Match rate worst / middle / best | Latency ns worst / middle / best | Eavesdropper (one detector) reads, worst | Key-forgery work, bits (worst) | Matcher (route / codes / carriers / mods) | Key mesh | Arithmetic | Transport | Board check | Repeats |
|---|---|---|---|---:|---:|---|---|---|---|---|---:|
| 300 | DIRECT (no DMZ: no key mesh, open wire) | 99.999926% / 100.000000% / 100.000000% | 4.91 / 1.79 / 0.67 | 1.0e+00 | 0 | veins8-steer / None / routing only / 011 | no key mesh |  vendor total + the whole difference (own per-step rounding) | latch deskew | domino end-match chain | 2 |
| 300 | shield only (no key mesh, shielded moving volleys) | 99.999922% / 100.000000% / 100.000000% | 12.78 / 2.69 / 0.87 | 7.8e-06 | 0 | veins8-steer / None / routing only / 011 | no key mesh |  vendor total + the whole difference (own per-step rounding) | no path-length compensation | domino end-match chain | 2 |
| 300 | key mesh only (open wire) | 99.999912% / 100.000000% / 100.000000% | 5.24 / 1.88 / 0.69 | 1.0e+00 | 28 | veins8-steer / None / routing only / 011 | Dos pair-sum key (number pair adds to centre card, colour bonus) ; 2 keys, both must mesh  [par] |  vendor total + the whole difference (own per-step rounding) | latch deskew | no board check | 2 |
| 300 | FULL DMZ (key mesh + shielded moving volleys) | 99.999909% / 100.000000% / 100.000000% | 13.12 / 2.78 / 0.89 | 7.8e-06 | 28 | veins8-steer / None / routing only / 011 | Dos pair-sum key (number pair adds to centre card, colour bonus) ; 2 keys, both must mesh  [par] |  vendor total + the whole difference (own per-step rounding) | no path-length compensation | no board check | 2 |
| 2000 | DIRECT (no DMZ: no key mesh, open wire) | 99.999737% / 100.000000% / 100.000000% | 5.34 / 1.81 / 0.67 | 1.0e+00 | 0 | veins8-steer / None / routing only / 011 | no key mesh |  vendor total + the whole difference (own per-step rounding) | latch deskew | domino end-match chain | 2 |
| 2000 | shield only (no key mesh, shielded moving volleys) | 99.999730% / 100.000000% / 100.000000% | 13.26 / 2.71 / 0.87 | 7.8e-06 | 0 | veins8-steer / None / routing only / 011 | no key mesh |  vendor total + the whole difference (own per-step rounding) | no path-length compensation | domino end-match chain | 2 |
| 2000 | key mesh only (open wire) | 99.999704% / 100.000000% / 100.000000% | 5.76 / 1.92 / 0.69 | 1.0e+00 | 39 | veins8-steer / None / routing only / 011 | Molecule shape key (element x geometry x bond order) ; 2 keys, both must mesh  [par] |  vendor total + the whole difference (own per-step rounding) | latch deskew | no board check | 2 |
| 2000 | FULL DMZ (key mesh + shielded moving volleys) | 99.999696% / 100.000000% / 100.000000% | 13.67 / 2.82 / 0.89 | 7.8e-06 | 39 | veins8-steer / None / routing only / 011 | Molecule shape key (element x geometry x bond order) ; 2 keys, both must mesh  [par] |  vendor total + the whole difference (own per-step rounding) | no path-length compensation | no board check | 2 |
| 20000 | DIRECT (no DMZ: no key mesh, open wire) | 99.99835% / 100.000000% / 100.000000% | 5.82 / 1.83 / 0.67 | 1.0e+00 | 0 | veins8-steer / None / routing only / 011 | no key mesh |  vendor total + the whole difference (own per-step rounding) | latch deskew | domino end-match chain | 2 |
| 20000 | shield only (no key mesh, shielded moving volleys) | 99.99832% / 100.000000% / 100.000000% | 13.83 / 2.73 / 0.87 | 7.8e-06 | 0 | veins8-steer / None / routing only / 011 | no key mesh |  vendor total + the whole difference (own per-step rounding) | no path-length compensation | domino end-match chain | 2 |
| 20000 | key mesh only (open wire) | 99.99832% / 100.000000% / 100.000000% | 6.91 / 2.12 / 0.73 | 1.0e+00 | 72 | veins8-steer / None / routing only / 011 | Dos pair-sum key (number pair adds to centre card, colour bonus) ; 3 keys, any 2 mesh [par] |  vendor total + the whole difference (own per-step rounding) | latch deskew | no board check | 2 |
| 20000 | FULL DMZ (key mesh + shielded moving volleys) | 99.99829% / 100.000000% / 100.000000% | 14.92 / 3.02 / 0.93 | 7.8e-06 | 72 | veins8-steer / None / routing only / 011 | Dos pair-sum key (number pair adds to centre card, colour bonus) ; 3 keys, any 2 mesh [par] |  vendor total + the whole difference (own per-step rounding) | no path-length compensation | no board check | 2 |

**Plain reading.** On the model, a solution is reached at every size: the best DMZ setup finds the right instruction, passes the key mesh, is exact on the side and matches the vendor-style result in at least 99.9983% of cases in the worst case and in 99.99999% or more in the middle and best cases, with two repeats allowed. The winning matcher is the veins routing (veins, 8 branches, steered) with the spare routes off, HoldGate and TwinPath on, rule (vendor side rounded as it likes, totaled; the owner keeps the whole difference) and latch-deskew timing. The key mesh that wins is a fast two- or three-key mesh (Dos pair-sum at 300 and 20,000, molecule shape at 2,000); all meshes tie on match rate to within 1e-6, so that choice is a tie broken by exposure then latency (Result 6 separates them). Game and maze routes, game codes and game keys did not beat the veins routing on match rate; see Result 3. Repeats matter most: without any repeat the best worst-case rate is far lower (table below).

| Repeats allowed | Best composite match (worst + 1e-6 middle + 1e-12 best), 300 / 2,000 / 20,000 |
|---|---|
| 0 | 0.990940679 / 0.986206134 / 0.974521765 |
| 1 | 0.999918911 / 0.999810702 / 0.999351809 |
| 2 | 1.000000256 / 0.999998375 / 0.999984459 |

**Result 2: DMZ versus bypassing the DMZ , side by side.** Direct = no key mesh and an open wire. Shield only = no key mesh, shielded moving volleys. Key mesh only = open wire. Full DMZ = key mesh and shielded moving volleys. Exposure = the share of the session one eavesdropper detector reads.

| Size | Direct (no DMZ): match / latency mid / exposure / other side sees plaintext | Full DMZ: match / latency mid / exposure / key-forgery bits | What the DMZ costs and buys |
|---|---|---|---|
| 300 | 99.999926% / 1.79 ns / 1.0 / yes | 99.999909% / 2.78 ns / 7.8e-06 / bits 28 | match rate down 0.00002 points in the worst case; latency up 0.99 ns (middle); exposure falls from 100% to 0.00078% |
| 2000 | 99.999737% / 1.81 ns / 1.0 / yes | 99.999696% / 2.82 ns / 7.8e-06 / bits 39 | match rate down 0.00004 points in the worst case; latency up 1.01 ns (middle); exposure falls from 100% to 0.00078% |
| 20000 | 99.99835% / 1.83 ns / 1.0 / yes | 99.99829% / 3.02 ns / 7.8e-06 / bits 72 | match rate down 0.00005 points in the worst case; latency up 1.19 ns (middle); exposure falls from 100% to 0.00078% |

Every top DMZ combination was also run directly (same matcher, arithmetic, board check and repeats; best open wire, no key mesh); those pairs are in full_space.json under dmz_vs_direct_pairs. Plain reading: bypassing the DMZ is a little faster and a hair more accurate, but the wire is fully readable, the other side sees the plaintext during the match, and nothing checks who is on the other end. The DMZ's cost on match rate is tiny; its cost is latency.

**Result 3: games, boards and mazes (to), extended any way that fit.** (a) As routes, scored the same way as the tree and veins (route only, no carriers, no spares), success worst / middle / best:

| Route (20,000 instructions) | Success worst / middle / best | Covers | Note |
|---|---|---|---|
| prism | 56.34% / 86.87% / 98.61% | no/no/no | the route for comparison |
| prism | 72.14% / 92.27% / 99.20% | yes/yes/yes | the route for comparison |
| prism | 81.54% / 95.10% / 99.50% | yes/yes/yes | the route for comparison |
| prism | 84.87% / 96.06% / 99.60% | yes/yes/yes | the route for comparison |
| prism | 73.30% / 97.03% / 99.70% | yes/yes/yes | the route for comparison |
| grid | 91.98% / 98.01% / 99.80% | yes/yes/yes | rook or queen moves: pick the row then the column, two hops |
| bishop | 91.98% / 98.01% / 99.80% | yes/yes/yes | same-colour squares only, two hops |
| knight | 0.00% / 0.00% / 59.48% | yes/yes/yes | eight moves per hop, many hops |
| king | 0.00% / 0.00% / 0.00% | yes/yes/yes | adjacent squares only, very many hops |
| stack | 0.00% / 0.00% / 3.68% | yes/yes/yes | Connect-4 stacking: pick one of 7 columns, gravity fills; deep stacks lose too much light |
| maze2 | 1.31% / 65.56% / 95.88% | no/no/no | junction turns are the key; wrong turn ends in a dead end |
| maze4 | 32.02% / 78.57% / 97.63% | yes/yes/yes | junction turns are the key; wrong turn ends in a dead end |
| domino | 77.81% / 94.15% / 99.40% | yes/yes/yes | each tile end picks the next tile: no switch |
| mahjong | 76.91% / 94.15% / 99.40% | yes/yes/yes | suit, rank, copy hierarchy |
| tree4 | 65.49% / 92.27% / 99.20% | yes/yes/yes | the route for comparison |
| veins4 | 75.40% / 99.90% / 100.00% | yes/yes/yes | the route for comparison |

(b) As codes (instruction IDs written as wire slots; longest word and average word, slots):

| Code | Longest word at 300 / 2,000 / 20,000 | Average word at 300 / 2,000 / 20,000 |
|---|---|---|
| chess squares | 10 / 20 / 20 | 10.0 / 11.2 / 13.1 |
| checkers squares | 14 / 14 / 21 | 7.9 / 9.3 / 10.5 |
| go points | 9 / 18 / 18 | 9.0 / 10.9 / 12.4 |
| mahjong tiles | 12 / 18 / 18 | 8.1 / 9.4 / 11.3 |
| domino chain / Connect-4 drops | 9 / 12 / 18 | 5.6 / 6.9 / 8.6 |
| Dos cards | 12 / 18 / 18 | 7.8 / 8.8 / 10.8 |

(c) As keys in the DMZ (3 keys, any 2 mesh, serial, 20,000 instructions); guess work = bits a forger must guess; false accept = a wrong key passes only through errors:

| Key family | Success worst / middle / best | Latency ns worst / middle / best | Guess work bits | False accept (best case) |
|---|---|---|---:|---:|
| Puzzle-piece key (2-D pieces join only by matching edge shapes; the whole picture checks) | 99.999939% / 100.000000% / 100.000000% | 7.3 / 3.6 / 1.5 | 64 | 1.8e-20 |
| Puzzle-piece key, jigsaw (pieces join on four edges, whole picture checks) | 99.999939% / 100.000000% / 100.000000% | 7.3 / 3.6 / 1.5 | 80 | 2.8e-25 |
| Chess piece-on-square key (file and rank axes) | 99.999921% / 100.000000% / 100.000000% | 7.9 / 4.0 / 1.6 | 86 | 3.4e-27 |
| Checkers key (32 dark squares x piece) | 99.999973% / 100.000000% / 100.000000% | 13.6 / 6.8 / 2.7 | 114 | 6.1e-28 |
| Go point key (19x19, x and y axes) | 99.999931% / 100.000000% / 100.000000% | 7.9 / 4.0 / 1.6 | 81 | 7.1e-26 |
| Mahjong tile key (34 tile kinds) | 99.999973% / 100.000000% / 100.000000% | 12.7 / 6.3 / 2.5 | 102 | 1.7e-24 |
| Domino end-match key (a tile fits if its end matches) | 99.999915% / 100.000000% / 100.000000% | 10.0 / 5.0 / 2.0 | 88 | 2.3e-20 |
| Connect-4 stacking key (column order, gravity) | 99.999892% / 100.000000% / 100.000000% | 19.9 / 9.9 / 4.0 | 177 | 7.8e-25 |
| Maze key (turns at 4-way junctions, wrong turn is a dead end) | 99.999808% / 100.000000% / 100.000000% | 24.1 / 12.1 / 4.8 | 224 | 4.5e-24 |
| Dos pair-sum key (number pair adds to centre card, colour bonus) | 99.999988% / 100.000000% / 100.000000% | 10.9 / 5.5 / 2.2 | 72 | 6.3e-23 |
| Weight key (base-16 mass digits) | 99.999952% / 100.000000% / 100.000000% | 14.5 / 7.2 / 2.9 | 128 | 1.1e-24 |
| Periodic-table grid key (group x period on two axes) | 99.999864% / 100.000000% / 100.000000% | 10.9 / 5.5 / 2.2 | 113 | 1.0e-27 |
| Molecule shape key (element x geometry x bond order) | 99.999988% / 100.000000% / 100.000000% | 12.1 / 6.0 / 2.4 | 95 | 5.2e-30 |
| Golden-ratio shape key (Fibonacci-word teeth) | 99.999327% / 100.000000% / 100.000000% | 40.6 / 20.3 / 8.1 | 390 | 6.3e-23 |
| Pi-digit key (pi-digit teeth) | 99.999327% / 100.000000% / 100.000000% | 40.6 / 20.3 / 8.1 | 390 | 6.3e-23 |

(d) As placement checks folded into the transport (check slots; share of failures caught, worst / middle / best):

| Board check | Check slots | Failures caught |
|---|---:|---|
| no board check | 0 | 0.0000% / 0.0000% / 0.0000% |
| grid parity rows+cols (chess/checkers board, 4x8) | 12 | 100.0000% / 100.0000% / 100.0000% |
| neighbour-count grid (Minesweeper-style DOS game) | 64 | 100.0000% / 100.0000% / 100.0000% |
| domino end-match chain | 11 | 100.0000% / 100.0000% / 100.0000% |
| mahjong set-completion (groups of 3) | 11 | 100.0000% / 100.0000% / 100.0000% |
| go liberty count | 12 | 100.0000% / 100.0000% / 100.0000% |

**Plain reading of the games.** Chess, checkers, go, mahjong, domino and Dos all give valid codes, keys and routes, and none beat the veins routing at full strength. As a route alone (no spares), the grid (rook or queen) route reaches 92% worst case at 20,000 against 65% for the tree and 75% for the veins with 4 branches, but below the veins with 8 branches (97%); domino end-matching and mahjong hierarchy are next (78%). Knight and king moves, and Connect-4 stacking, fail at 20,000 (0% worst case) because of too many hops or too much light lost down the stack; the 4-way maze covers 20,000 but reaches only 32% worst case, and the 2-way maze does not cover it. As keys, every family stays above 99.999% worst case; they differ in speed and forgery work: the Dos pair-sum rule is fastest and weakest in forgery work (72 bits, and a tolerant sum rule accepts many wrong pairs), the maze key needs 224 bits of forgery work at 24 ns worst case, the golden-ratio and pi keys 390 bits at 41 ns, and the x/y both-axes keys the most (see Result 6). All six board checks catch more than 99.9999% of failures in this model because nearly all failures are single-bit; they differ only in slot cost, and the domino end-match and mahjong set-completion checks are cheapest (11 slots). Mazes and Dos are ambiguous in the words: Dos was read as the number and colour matching card game; classic DOS-era games were considered, and only the Minesweeper-style neighbour count was run. Go territory behaves like the veins (regions with reclaimed stones are local loops), so it was not run as a separate row.

**Result 4: golden ratio, pi, nautilus (to).** Golden-ratio spacing of the assigned timing delays reduces clock-spur crosstalk (margin gain 0.68 / 0.21 / 0.07 dB) but packs delays closer at the same period, so at the same 64-UI period it loses delivery in the worst case; at a 128-UI period (twice the word time) it is slightly worse than the plain spacing (99.970% against 99.987%) and costs twice the latency. Pi spacing packs too tightly and fails. Nautilus spirals (golden or pi) for the long path add 0.01 to 0.3 dB of bend loss and change delivery by less than 0.001%. Fibonacci-word and pi-digit key patterns have a guaranteed worst-case out-of-turn agreement of 11 of 15 teeth (a random key can reach 15). They were tied with the plain keys on match rate.

| Timing variant (volley, worst case) | Delivery first try | Latency ns |
|---|---:|---:|
| ALL the timing ideas on (volleys, shielded, moving) | 99.9871% | 59.2 |
| ALL + golden-ratio timing spacing | 97.4415% | 59.2 |
| ALL + pi timing spacing | 0.0000% | 59.2 |
| ALL + golden spacing over 128 UI (twice the word time) | 99.9698% | 110.4 |
| ALL + nautilus (golden spiral) whole | 99.9871% | 59.2 |
| ALL + nautilus (golden spiral) split pair | 99.9871% | 59.2 |
| ALL + nautilus (golden spiral) sliced taps | 99.9871% | 59.2 |
| ALL + nautilus (pi spiral) whole | 99.9871% | 59.2 |

**Result 5: the one-way relay .** Vendor (CUDA) to DMZ (wiped to placeholder bits) to the side taking over the placeholder while erasing the previous CUDA, then on to the app, with nothing sent back to their side. Word = 32 bits; all timings and residue rates are (A). Each mode is applied to the winning setup of its class; match rates include retries.

| Relay mode (20,000 instructions) | Uses DMZ | Match worst / middle / best | Latency ns worst / middle / best | Chance a word keeps CUDA residue worst / best | Time CUDA plaintext remains, ns worst / best |
|---|---|---|---|---|---|
| two-way volleys as before (no relay) | yes | 99.99829% / 100.000000% / 100.000000% | 14.92 / 3.02 / 0.93 | 1.0e+00 / 1.0e+00 | never erased / never erased |
| direct pass-through, nothing erased (no DMZ) | no | 99.99829% / 100.000000% / 100.000000% | 9.27 / 1.77 / 0.51 | 1.0e+00 / 1.0e+00 | never erased / never erased |
| direct, takeover erases the CUDA as it writes (no DMZ, no placeholder) | no | 99.89777% / 100.000000% / 100.000000% | 12.26 / 2.27 / 0.56 | 3.2e-02 / 3.2e-08 | 2 / 0.05 |
| DMZ wipe to placeholder, then the takeover, then separate erase | yes | 99.99300% / 100.000000% / 100.000000% | 18.81 / 3.77 / 0.71 | 3.2e-05 / 0 | 5 / 0.1 |
| DMZ wipe to placeholder, the takeover erases the CUDA while taking over  | yes | 99.98203% / 100.000000% / 100.000000% | 16.99 / 3.27 / 0.66 | 3.2e-05 / 0 | 5 / 0.1 |
| DMZ wipe to placeholder only, no takeover erase | yes | 99.99300% / 100.000000% / 100.000000% | 16.72 / 3.27 / 0.66 | 3.2e-02 / 3.2e-08 | 5 / 0.1 |
| DMZ wipe twice, then takeover erasing while taking over (control, mine) | yes | 99.99299% / 100.000000% / 100.000000% | 21.93 / 4.27 / 0.76 | 3.2e-08 / 0 | 10 / 0.2 |
| DMZ wipe and takeover overlapped fully (takeover starts before the wipe ends) | yes | 81.13275% / 82.85855% / 82.88426% | 26.70 / 5.16 / 1.13 | 1.6e-03 / 1.6e-09 | 5 / 0.1 |

Plain reading: the order (wipe to placeholder in the DMZ, then the side takes over the placeholder while erasing the previous CUDA) works: the chance a word keeps CUDA residue falls from 100% (nothing erased) to about 3e-5 (worst) and under 1e-16 (best) because two erase events must both fail on the same bit; match rate stays above 99.98% in the worst case. The concurrent erase costs slightly more match rate than a separate erase afterwards (disturbance of neighbouring cells) but saves about 2 ns in the worst case. Starting the takeover before the wipe finishes (full overlap) breaks matching (about 82%). Without the DMZ (takeover erasing directly, no placeholder) the residue is about 3% (worst) because the old data is fully present while it is erased and rewritten. One-way also removes the return volley: I credited half the volley transport time for that (assumption (A)).

**Result 6: mesh families at the winning setup (what differs once the match rate ties).** At the winning matcher, arithmetic and transport of the full-DMZ class, every key mesh keeps the match rate within 1e-6 of the best, so families are separated by speed and forgery work:

| Size | Fastest mesh (latency mid, ns; guess bits) | Most forgery work (latency mid, ns; guess bits) | Best balance (most guess work within 1.5x of the fastest) |
|---|---|---|---|
| 300 | Dos pair-sum key (number pair adds to centre card, colour bonus) ; 5 keys, any 3 mesh [par] (2.78; 58) | XY full, both axes must mesh ; 5 keys, any 3 mesh [ser] (7.03; 774) | XY full, either axis may mesh ; 5 keys, any 3 mesh [par] (3.47; 387) |
| 2000 | Molecule shape key (element x geometry x bond order) ; 5 keys, any 3 mesh [par] (2.82; 75) | XY full, both axes must mesh ; 5 keys, any 3 mesh [ser] (8.05; 946) | 5 keys, any 3 mesh [par] (3.69; 473) |
| 20000 | Dos pair-sum key (number pair adds to centre card, colour bonus) ; 3 keys, any 2 mesh [par] (3.02; 72) | XY full, both axes must mesh ; 5 keys, any 3 mesh [ser] (10.05; 1290) | 3 keys, any 2 mesh [par] (4.11; 390) |

**Result 7: item 21, the thin wall, with the two sides' codes bypassing each other or shooting through each other .** Both sides' full codes cross a thin wall at the same time, encrypted once over the line, direct to the other side. Variant (a) bypass: separate lanes and two apertures, the codes never touch. Variant (b) shoot through: both cross the same space in opposite directions without interacting; the directions are split at each end by a circulator or directional coupler. Applied to the full-DMZ winner at each size, two-way (both sides send), word of 32 bits, retries included; every wall figure is (A).

| Size | Variant | Crosstalk dB worst / middle / best | Match worst / middle / best | Latency ns worst / middle / best | Apertures | Cipher share one tap sees | Cipher share two taps see |
|---|---|---|---|---|---:|---:|---:|
| 300 | no wall model (as in 4.3l) | n/a / n/a / n/a | 99.999909% / 100.000000% / 100.000000% | 13.12 / 2.78 / 0.89 | 0 | 7.8e-06 | 7.8e-06 |
| 300 | (a) bypass: separate lanes, never touch | -18.0 / -27.0 / -36.0 | 98.34704% / 100.000000% / 100.000000% | 17.14 / 2.78 / 0.89 | 2 | 3.9e-06 | 7.8e-06 |
| 300 | (b) shoot through: same space, opposite directions | -18.8 / -28.8 / -38.8 | 92.62052% / 100.000000% / 100.000000% | 20.76 / 2.79 / 0.89 | 1 | 7.8e-06 | 7.8e-06 |
| 2000 | no wall model (as in 4.3l) | n/a / n/a / n/a | 99.999696% / 100.000000% / 100.000000% | 13.67 / 2.82 / 0.89 | 0 | 7.8e-06 | 7.8e-06 |
| 2000 | (a) bypass: separate lanes, never touch | -18.0 / -27.0 / -36.0 | 98.27583% / 100.000000% / 100.000000% | 17.86 / 2.82 / 0.89 | 2 | 3.9e-06 | 7.8e-06 |
| 2000 | (b) shoot through: same space, opposite directions | -18.8 / -28.8 / -38.8 | 92.47123% / 100.000000% / 100.000000% | 21.60 / 2.83 / 0.90 | 1 | 7.8e-06 | 7.8e-06 |
| 20000 | no wall model (as in 4.3l) | n/a / n/a / n/a | 99.99829% / 100.000000% / 100.000000% | 14.92 / 3.02 / 0.93 | 0 | 7.8e-06 | 7.8e-06 |
| 20000 | (a) bypass: separate lanes, never touch | -18.0 / -27.0 / -36.0 | 98.10061% / 100.000000% / 100.000000% | 19.45 / 3.02 / 0.93 | 2 | 3.9e-06 | 7.8e-06 |
| 20000 | (b) shoot through: same space, opposite directions | -18.8 / -28.8 / -38.8 | 92.11273% / 100.000000% / 100.000000% | 23.47 / 3.03 / 0.93 | 1 | 7.8e-06 | 7.8e-06 |

The same wall variants combined with each relay mode of Result 5 (20,000 instructions, match worst case / middle latency ns):

| Relay mode | no wall model | (a) bypass | (b) shoot through |
|---|---|---|---|
| two-way volleys as before (no relay) | 99.99829% / 3.02 | 98.10061% / 3.02 | 92.11273% / 3.03 |
| direct pass-through, nothing erased (no DMZ) | 99.99829% / 1.77 | 98.10061% / 1.77 | 92.11273% / 1.78 |
| direct, takeover erases the CUDA as it writes (no DMZ, no placeholder) | 99.89777% / 2.27 | 96.62235% / 2.27 | 89.42983% / 2.28 |
| DMZ wipe to placeholder, then the takeover, then separate erase | 99.99300% / 3.77 | 97.84100% / 3.77 | 91.60176% / 3.78 |
| DMZ wipe to placeholder, the takeover erases the CUDA while taking over  | 99.98203% / 3.27 | 97.56342% / 3.27 | 91.07781% / 3.28 |
| DMZ wipe to placeholder only, no takeover erase | 99.99300% / 3.27 | 97.84100% / 3.27 | 91.60176% / 3.28 |
| DMZ wipe twice, then takeover erasing while taking over (control, mine) | 99.99299% / 4.27 | 97.84073% / 4.27 | 91.60125% / 4.28 |
| DMZ wipe and takeover overlapped fully (takeover starts before the wipe ends) | 81.13275% / 5.16 | 68.68589% / 5.16 | 57.81297% / 5.18 |

**Plain reading: which wins.** Either wall costs match rate in the worst case compared with no wall model (about 98% for bypass and 92% for shoot-through, against 99.998% without a wall, after retries) because the worst-case link has almost no light margin to spare; in the middle and best cases neither costs anything measurable. In this model, bypass wins on match rate in the worst case (98.10061% against 92.11273% at 20,000) because shoot-through pays two circulator losses (3 dB worst, 1.6 dB middle, 0.8 dB best) at a link that has almost no margin in the worst case, and its crosstalk (own-transmit leakage and reflection, plus a tiny nonlinear term) is about as large as the lane-to-lane coupling of bypass (18.8 dB against 18 dB worst case). In the middle and best cases the two tie on match rate (differences under 1e-6) and on latency (the wall crossing itself adds under 0.03 ns; shoot-through is slower by the two circulator delays, about 0.02 ns; in the worst case the extra retries add about 4 ns for shoot-through and about 4.5 ns for bypass against no wall). On exposure they trade: bypass has two apertures, so one tap sees only half of the cipher traffic but there are two places to tap; shoot-through has one aperture, so one tap sees both directions. Winner by the wording: bypass, with shoot-through acceptable where the light budget has room (middle and best cases) or where a single aperture matters more than half-traffic exposure. Caveats: the lane coupling, circulator loss, reflection, nonlinear and mismatch figures are all my assumptions; shoot-through interaction is only linear superposition plus the small terms listed, and a real thin wall may add effects not modelled.
**Result 8: items 14, 16 and 18 (puzzle pieces , prism-angle reflection , brains). These were missed in the first report and are now run in every combination (the totals above include them).** Item 14, puzzle-piece keys (pieces join only where edge shapes match, the whole picture checks), is in the key-family stage: 2-D pieces 104 bits of forgery work and jigsaw pieces 128 bits at 20,000 instructions (worst case), 3.9 ns middle-case key latency; they tie with every other key family on match rate (within 1e-6) and do not change the winner. Item 16, reflecting the light by prism angles so it only reaches the right sensor, is a passive router in the routing stage (loss 0.3 dB per reflection, no switch):

| Router (route only, the spares off, HoldGate and TwinPath on) | Endpoints | Success worst / middle / best | Route latency ns worst / middle / best |
|---|---:|---|---|
| veins8 | 300 | 99.09% / 99.96% / 100.00% | 1.218 / 0.066 / 0.003 |
| prism16 | 300 | 88.43% / 97.03% / 99.70% | 0.024 / 0.013 / 0.007 |
| prism32 | 300 | 81.30% / 98.01% / 99.80% | 0.016 / 0.009 / 0.004 |
| veins8 | 2,000 | 98.62% / 99.95% / 100.00% | 1.624 / 0.088 / 0.004 |
| prism16 | 2,000 | 88.43% / 97.03% / 99.70% | 0.024 / 0.013 / 0.007 |
| prism32 | 2,000 | 73.30% / 97.03% / 99.70% | 0.024 / 0.013 / 0.007 |
| veins8 | 20,000 | 97.45% / 99.94% / 100.00% | 2.030 / 0.110 / 0.006 |
| prism16 | 20,000 | 84.87% / 96.06% / 99.60% | 0.032 / 0.018 / 0.009 |
| prism32 | 20,000 | 73.30% / 97.03% / 99.70% | 0.024 / 0.013 / 0.007 |

Plain reading for item 16: the prism-angle router is about 50 to 60 times faster than the veins routing in the worst case (0.03 ns against 2.0 ns at 20,000 endpoints) and needs no switching energy, but the angle spread of the beam leaves 85% worst-case success against 97%, so with two repeats it reaches about 99.7% and does not beat veins at 99.998%. It does not change the match-rate winner. It is the latency pick; narrower beams (the sigma figures are my assumption) would change that.

Item 18, brain principles (sparse spikes, population vote, lateral inhibition, and storage spread over mirrored halves or many pieces so the table works when opened, halved or in pieces). Full-DMZ winner at 20,000 instructions, whole table or halved, worst-case match, middle-case latency ns and energy pJ per word:

| Storage | Signalling | Whole: match / latency / energy | Halved: match / latency / energy |
|---|---|---|---|
| S1 one copy, 16 pieces | G0 dense level-coded (as before) | 99.99829% / 3.02 / 12.18 | 86.50954% / 5.28 / 21.32 |
| S1 one copy, 16 pieces | G1 sparse spikes | 99.99809% / 3.22 / 1.22 | 86.47107% / 5.63 / 2.13 |
| S1 one copy, 16 pieces | G3 lateral inhibition (strongest wins) | 99.999780% / 3.02 / 12.18 | 87.00584% / 5.28 / 21.31 |
| S1 one copy, 16 pieces | G4 spikes + vote of 5 + lateral inhibition | 99.999733% / 3.22 / 6.09 | 86.97273% / 5.63 / 10.66 |
| S2 mirrored halves (two full copies, 8 pieces each) | G0 dense level-coded (as before) | 99.99829% / 3.02 / 12.18 | 99.99829% / 3.02 / 12.18 |
| S2 mirrored halves (two full copies, 8 pieces each) | G1 sparse spikes | 99.99809% / 3.22 / 1.22 | 99.99809% / 3.22 / 1.22 |
| S2 mirrored halves (two full copies, 8 pieces each) | G3 lateral inhibition (strongest wins) | 99.999780% / 3.02 / 12.18 | 99.999780% / 3.02 / 12.18 |
| S2 mirrored halves (two full copies, 8 pieces each) | G4 spikes + vote of 5 + lateral inhibition | 99.999733% / 3.22 / 6.09 | 99.999733% / 3.22 / 6.09 |
| S3 spread, any 8 of 16 pieces rebuild it | G0 dense level-coded (as before) | 99.99829% / 3.12 / 18.27 | 99.99829% / 3.12 / 18.27 |
| S3 spread, any 8 of 16 pieces rebuild it | G1 sparse spikes | 99.99809% / 3.32 / 1.83 | 99.99809% / 3.32 / 1.83 |
| S3 spread, any 8 of 16 pieces rebuild it | G3 lateral inhibition (strongest wins) | 99.999780% / 3.12 / 18.27 | 99.999780% / 3.12 / 18.27 |
| S3 spread, any 8 of 16 pieces rebuild it | G4 spikes + vote of 5 + lateral inhibition | 99.999733% / 3.32 / 9.13 | 99.999733% / 3.32 / 9.13 |

Plain reading for item 18: a single copy of the table in 16 pieces falls to 99.93% worst-case match when one piece is opened, 98.0% when four pieces are lost, and 86.5% when halved; mirrored halves (two full copies, twice the area) lose nothing in any of those cases at no added latency; spreading it so any 8 of 16 pieces rebuild it (also twice the area) loses nothing at +0.1 ns and 1.5 times the energy. Lateral inhibition (the strongest answer wins) is the one signalling idea that raises the winner's worst-case match, from 99.9983% to 99.9998% at 20,000; sparse spikes cut energy about ten times for 0.2 ns; a vote of five adds nothing here (the word error is already tiny) and costs five times the energy. Item 18 does not change the winning matcher, mesh, arithmetic or transport; it adds three add-ons to the winner (lateral inhibition, sparse spikes, mirrored halves) as numbered choices for project.
**Result 9: item 22 , shooting through each other at different speeds and lengths, codes written as lines, dots and Braille in the shortest form, encrypted by the collision, then swapped or decrypted as they pass (and the reverse orders).** One aperture as in item 21(b). Each side picks its speed (equal, or the slower side at 1.5 times the bit time) and its code length (plain 32 bits, or the shortest of lines, dots and Braille cells: 1.10 times on random-looking words in the worst case, 0.90 and 0.70 on structured words in the middle and best cases, all my assumptions). Two mixing events per word (the encrypting collision, then the swap or decrypt), each costing light and needing the two pulses to meet within a quarter of a bit time. Different speeds and lengths shrink the time the two pulses overlap, so less crosstalk lands on the data. Four orders: (i) encrypt on collision then swap places (stays encoded throughout); (ii) encrypt then decrypt as they pass; (iii) swap first then encrypt (reverse); (iv) decrypt on collision then re-encrypt (reverse). 20,000 instructions, full-DMZ winner, 2 repeats:

| Wall variant | Crosstalk dB worst / middle / best | Match worst / middle / best | Latency ns worst / middle / best | Plaintext window ps worst / middle / best |
|---|---|---|---|---|
| no wall model (as in 4.3l) | n/a / n/a / n/a | 99.99829% / 100.000000% / 100.000000% | 14.92 / 3.02 / 0.93 | n/a / n/a / n/a |
| (a) bypass: separate lanes, never touch | -18.0 / -27.0 / -36.0 | 98.10061% / 100.000000% / 100.000000% | 19.45 / 3.02 / 0.93 | n/a / n/a / n/a |
| (b) shoot through: same space, opposite directions | -18.8 / -28.8 / -38.8 | 92.11273% / 100.000000% / 100.000000% | 23.47 / 3.03 / 0.93 | n/a / n/a / n/a |
| (c) item 22: equal speed, equal length, plain bits (order i) | -18.8 / -28.8 / -38.8 | 74.81029% / 100.000000% / 100.000000% | 29.55 / 3.03 / 0.93 | 0.0 / 0.0 / 0.0 |
| (c) item 22: different speeds, equal length, plain bits (order i) | -21.0 / -31.8 / -42.8 | 90.21120% / 100.000000% / 100.000000% | 27.03 / 3.83 / 1.25 | 0.0 / 0.0 / 0.0 |
| (c) item 22: equal speed, different lengths, lines+dots+Braille shortest form (order i) | -20.4 / -31.0 / -41.8 | 84.25925% / 100.000000% / 100.000000% | 27.42 / 2.92 / 0.76 | 0.0 / 0.0 / 0.0 |
| (c) item 22: different speeds and lengths, lines+dots+Braille shortest form (order i) | -22.3 / -33.4 / -44.8 | 93.38344% / 100.000000% / 100.000000% | 26.24 / 3.64 / 0.98 | 0.0 / 0.0 / 0.0 |

Orders (ii) to (iv) have the same match, latency and crosstalk as order (i) in this model; they differ only in how long any plaintext exists inside the wall (order (ii) 8, 4, 1 ps; (iii) 8, 4, 1 ps; (iv) 20, 10, 3 ps; order (i) none). That difference is my assumption, not a measurement.
**Plain reading: does item 22 change the winner?** No. The DMZ winner (veins8-steer routing-only, the Dos pair-sum 3-key mesh,  arithmetic, two repeats) is unchanged: item 22 is a wall variant and does not touch it. Among wall variants, item 22 with different speeds and different lengths is the best way to shoot through (worst-case match 93.38344% against 92.11273% for plain shoot-through) and it is the only variant where nothing is ever in plaintext (order i), but bypass still wins the worst case (98.10061%) and is faster there (19.4 ns against 26.2 ns). In the middle and best cases every wall variant matches 100%; the equal-speed, different-length variant is the fastest of all of them (2.92 ns middle, 0.76 ns best, against 3.02 and 0.93 for bypass) because the shortest form shortens the word, but that saving depends entirely on the words being structured (my assumption). Exposure: one aperture, so one tap sees both coded streams (share 1.0 of the coded signal); bypass leaves one tap with half. Verdict (A): bypass wins on worst-case match and on exposure with one tap; item 22 wins on speed in the middle and best cases and on never exposing plaintext, if the shortest-form saving is real.

**Idea groups included .** Colour-light matcher and the reverses; WDM carriers (colour, sound, flashes, vibration, magnets, 1s and 0s); tree, roots, veins, helices and magnetic routing; the spares, HoldGate, TwinPath; exact codes (primes, odds and evens, 1s and 0s, alphabet, tally, Roman, dots, Braille); weights, periodic table, molecules, golden-ratio and pi codes; rounding policies, zero and restamp, long/short timing paths, totaled rounding; two keys, multi-keys, x/y-axis keys, ink principles; volleys, prism bounce, all timing ideas (names only for the secret ones), clock and gear; nautilus and organic designs; games, boards, mazes and Dos; the DMZ and the DMZ bypass; the one-way relay; the thin wall with bypass or shoot-through. Secret timing details stay in the sealed files and are named only.

**Caveats.** Every parameter marked (A) is mine; the vendor-style result is a numpy proxy, not Nvidia hardware; nothing here was built or measured. Many top setups differ by under 1e-6 in match rate, so those ranks are ties (the tie-break is exposure then latency). The best-in-class winner can change with assumptions (the stack route briefly won at 20,000 before a bug fix: game routes were missing the low-light error term; fixed and rerun, see the corrections log). The game-route, relay, check and ratio parameters are first guesses. Qubits did not enter the match path; see 4.3k. The all-inventions improvement pass  was not started.

## 5. Open problems (goal, limits, what to beat; no hints)

Core (OC1 to OC7)
- **OC1 Understanding orders.** Goal: a core of yours that reads the orders in today's software and runs them. Limits: current software runs unchanged; heat stays inside your 1.0 W/mm2 rule. Beat: about 8 instructions per clock on today's cores.
- **OC2 Doing the math.** Goal: arithmetic that spends less energy and time per operation than a public core, with no more heat per mm2. Limits: your heat rule, your latch and link energies. Beat: today's cost where moving data costs more than the math.
- **OC3 Keeping time.** Goal: every part of the core kept in step, or a core that needs no shared beat. Limits: a mechanical beat tops out near 1.9e8 events per second in your own sim. Beat: clock trees at about one third of power.
- **OC4 Guessing ahead.** Goal: guess what comes next without leaking secrets. Limits: your sims do not model program flow. Beat: 95 to 97% prediction and today's security holes.
- **OC5 Feeding with no stalls.** Goal: the right data near the math units at the moment it is needed. Limits: your tower bandwidth in the Problem 5 table. Beat: today's stalls on a 614 GB/s part.
- **OC6 Core errors.** Goal: errors inside the core from heat, radiation and wear caught or avoided. Limits: your lane repair covers links only. Beat: 94.97% whole towers at 4% lane failure with 5% spares (your worst case for links).
- **OC7 How many, how big, what mix per tier.** Goal: core count, size and mix for each tier. Limits: your feed bounds, 1.0 W/mm2, your tier ladder. Beat: EPYC 9965 192 cores at 500 W and Xeon 6980P 128 cores at 500 W (A).

Qubits (OQ1 to OQ7)
- **OQ1 Qubit type.** Goal: hold a 0 and a 1 at once without being disturbed. Limits: yours or from your pool, no one else's design. Beat: coherence of tens to about 100 us (a few over 300 us) for superconducting, over 1 s for trapped ions (A).
- **OQ2 Control and readout.** Goal: say which part of the warm-to-cold link is yours. Limits: no extra heat into the cold stage. Beat: a wired line adds about 1 mW at 20 mK against tens of microwatts of cooling (A).
- **OQ3 Error correction.** Goal: catch and fix qubit errors. Limits: classical side only holds data and times a gate in your words. Beat: public two-qubit gate fidelity of about 99.9% (superconducting) and 99.99% (ions) (A).
- **OQ4 Cold stage.** Goal: a cold stage or qubit fridge piece that is yours, smaller or cheaper. Limits: superfluid helium works only below 2.17 K and carries about 1 W/cm2; helium-3 supply is costly and export-controlled. Beat: a few tens of microwatts at 10 to 20 mK, about a milliwatt near 100 mK, a few watts near 4 K; your own study says cooling a 4.1 kW package at 1.8 K costs 2.3 to 6.8 MW (A).
- **OQ5 Link to your package.** Goal: connect qubits to your classical package. Limits: no wired heat, your link energy 0.19 to 0.25 pJ per bit. Beat: published fibre-fed control with no wired heat.
- **OQ6 Scaling per tier.** Goal: how many qubits' worth of support each tier carries. Limits: your tier ladder and cold-site places. Beat: a 500-qubit wafer-scale package in a commercial fridge (A).
- **OQ7 Quantum tech outside qubits (Q9b to Q9f).** Goal: say which of timing reference, memory, sources and detectors, sensing and secure links you want, and what is yours in each. Limits: yours only. Beat: published art in each.

Software (OS-A to OS-E; OS-A to OS-D are also in the brief, Section 8I)
- **OS-A Exactly correct translation (problem 2). Status: PARTLY.** Goal: code written for other chips and for CUDA is converted to run on your hardware with exactly the same results as the original. Open part 1: what each listed item becomes on your chip. Open part 2: how to show the answers come out exactly the same, number for number, including when vendors change their lists. Result of the 12:25 to 12:33 PM tests (4.3b): a key, whether colour or any mix of the carriers, can identify WHICH instruction, and a steered tag on veins-style paths keys 300 / 2,000 / 20,000 instructions at 99.9% to 100% in the middle and best cases (97.5% to 99.1% worst); a key does not make the math bit-identical (rounding, precision, special cases), so part 2 stays open. The 12:48 PM numbered-ID idea (4.3c) fixes which instruction and in what order; whether the equations also fix rounding and precision is still open. The 12:50 to 12:52 PM exact-code test (4.3d): exact arithmetic gives its own answer, which differs from a vendor-style float sum in most cases, so part 2 stays open. The 1:03 to 1:05 PM approaches to rounding, conversion and overflow (4.3e) are tested; that item stays open. Limits: your protection flow stays (encrypted, shuffled, feigned steps, the sealed matching zone); performance not compromised (10:30 AM answer 2); current software keeps working; no vendor code is copied (counsel checks that line). Beat: the translation mistakes developers hit today with the closest free thing.
- **OS-B What the coder sees (problem 3).** Goal: say which parts coders can use, what they see of them and what stays hidden. Limits: coders still get your speed; nothing secret shows in a free tier; counsel judges what is claimable. Beat: today's cost and pain of switching.
- **OS-C Choosing the jobs that go to the brain (problem 4).** Goal: a rule, plus or times (your choice), with a way to know strength and duration before a job runs. Limits: boxes stay separate; results return to their own box. Beat: the waiting time with every job kept local (sim 1: 4,893 / 626 / 112 s).
- **OS-D Locks that cheaters cannot get around (problem 5).** Goal: tier locks that hold when someone copies, replays or bypasses. Limits: servers can be down and some sites are offline (sim 3); export rules; counsel first. Beat: 3.08% / 0.354% / 0.034% of launches blocked with a check at every launch, and any bypass today's known art allows.
- **OS-E Runtime on your hardware.** Goal: what runs where on your towers and packages at each tier, from the lowest hybrid to the full new CUDA. Limits: your S1 to S10 map. Beat: a switch that forces users to start over.

## 6. Checks and notes

- 12:25 to 12:33 PM tests: sim_match.py, exact_check.py, sim_reverse.py, engine.py (all 60,640 combinations per need and case), rank.py, summary.py in work-match-2026-11-18/ with PROGRESS.txt. First engine runs had two errors found and fixed before these numbers (leaf detection missing on broadcast routes; reliability counted every channel instead of the one used); logged in CORRECTIONS-LOG.md row 55.
- Sims reused from the cpu_sim (16 Nov), REDO2, and sf_study; new this pass: core_sims.py (feed bound S-A, S-A2; lane repair S-B), saved to work-core-2026-11-18/core_sims.json.
- No optional idea is folded in. Public figures are labelled (A). Nothing sent, filed or published. Claims v9 to v11 untouched. Counsel decides inventorship.
- Limitations: the 7:17 AM filing quote exists only in the journal; the transcript search tool could not read this session, so the words come from the saved IDEA log, DECISIONS and SOFTWARE brief files.

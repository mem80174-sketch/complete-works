# Core, qubits and software: what the ideas already answer (18 Nov 2026)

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

## 4. SECTION C: software, the technical side

The plan words (SOFTWARE-DESIGN-BRIEF, 9:18, 9:40, 9:48, 10:00, 10:30,  18 Nov) answer the *plan*. They give requirements for the technical side but no mechanism.

| Item | The words (date) | Status | What remains |
|---|---|---|---|
| Runs today's code | 9:40 AM, answer ."; 10:30 AM, answer ." | PARTLY | OS1: how |
| Compiler or translator | 10:30 AM, answer 7: "."; answer 8: "tool first" | PARTLY (role, order and tier are the; method open) | OS2 |
| Runtime on the hardware | starter hybrid at the bottom, middle hybrids built from mid-tier parts, full new CUDA at the top (9:40, 9:48 AM); nearest hardware hooks: AS activity and rack signal | OPEN (technical) | OS3 |
| Hybrid to pure path | 10:30 AM, answer ."; answer 2: "." | SOLVED-BY-the-WORDS as a plan; the mechanism is open | OS4 |
| Tier gating: who gets what, free and paid, where | the 10 tiers S1 to S10, free S1 to S3 worldwide, S4 free in the US, S5 and S6 paid abroad, S7 to S10 US only by default, S7 and maybe S8 for allies under NDAs and with US government OK (10:46 AM, "."), Military and Private US only (10:30 AM, "Military only US Private Only US.") | SOLVED-BY-the-WORDS | none |
| Tier gating: how it is enforced in the product | the layered keys and tamper levels (6:43 AM, Q45, optional-asked), TM path monitor | PARTLY | OS5 |
| Prices, forms, generations | prices "based on markets"; buy, rent or custom, "as many options as we can"; match the chip gens (10:30 AM answers 5, 6, 9) | SOLVED-BY-the-WORDS | none |
| Name | "Can be answered later. Keep reminder." (10:30 AM, answer 11) | OPEN (the choice, kept) | the reminder |

**Variants (the pieces only):** V-S1 starter hybrid keeps the user's habits (answer 2) and uses the free pure version for those who want a clean switch. V-S2 the middle hybrids are each built from the matching mid-tier hardware parts so the user learns the same parts. V-S3 swap option for earlier buyers (answer 8) as the path to the next tier. V-S4 per-product, per-country test for S4 outside the US (10:46 AM).

**Sims:** none meaningful. No software of the exists to measure; the only numbers that connect are the hardware ones above. Per the brief (Section 10), a software sim, if ever run, gets worst, middle and best.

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

Software (OS1 to OS5)
- **OS1 Running today's code.** Goal: today's software runs on your hardware. Limits: performance not compromised (10:30 AM, answer 2). Beat: the cost and pain a developer faces today to switch (your brief).
- **OS2 Translator and tool.** Goal: your own one-line method for each. Limits: work with current software and your new CUDA. Beat: the closest free thing today.
- **OS3 Runtime on your hardware.** Goal: what runs where at each tier from starter hybrid to full new CUDA. Limits: your S1 to S10 map. Beat: a switch that forces users to start over.
- **OS4 Hybrid to pure mechanism.** Goal: a user moves from a hybrid to the pure version without relearning everything. Limits: free tiers stay free, the full new CUDA stays at mid-high to max. Beat: forced restarts.
- **OS5 Enforcing gates.** Goal: tier and country rules enforced in the product. Limits: counsel's export classification first; no secret exposed in a free tier. Beat: a deal that exposes a trade secret or breaks an export rule.

## 6. Checks and notes

- Sims reused from the cpu_sim (16 Nov), REDO2, and sf_study; new this pass: core_sims.py (feed bound S-A, S-A2; lane repair S-B), saved to work-core-2026-11-18/core_sims.json.
- No optional idea is folded in. Public figures are labelled (A). Nothing sent, filed or published. Claims v9 to v11 untouched. Counsel decides inventorship.
- Limitations: the 7:17 AM filing quote exists only in the journal; the transcript search tool could not read this session, so the words come from the saved IDEA log, DECISIONS and SOFTWARE brief files.

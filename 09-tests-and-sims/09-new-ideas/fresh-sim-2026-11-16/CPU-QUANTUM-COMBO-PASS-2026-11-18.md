# CPU and quantum combo pass: what the pieces give for the open problems

[Chat quote omitted]

**18 Nov 2026,.** Private. Not a filing. Not legal advice. Nothing filed, sent, paid or contacted. Content only: no sims, drawings or claims were run or changed. Claims v9, v10 and v11 were read only.

**The request (18 Nov 2026,  verbatim):** “. 💛”

Sources: `CPU-QUBIT-COVERAGE-TEST-2026-11-17.md` (§E Q1-Q8), `CPU-OPEN-PROBLEMS-2026-11-18.md`, `CPU-FINDING-2026-11-17.md`, `ALLWAYS-MATRIX` and `ALLWAYS-PASS-SUMMARY` (17 Nov), CONCEPT §§11, 24, 26-31, claims v11 (read only), the idea log, `DECISIONS-ROUND-2026-11-17.md`, `CORRECTIONS-LOG.md`, `project-WORDS-*.txt`, and the original-6 PPA drafts. The chat transcript was not readable from this worker. The words come from the idea log and the word files, which quote them with dates.

## 1. Result at a glance

| Problem | Verdict | Ways found (already in drafts / new joins) | What the owner gets |
|---|---|---|---|
| P1 Core: fetch, decode, run | **PARTLY** | 6 / 2 | Feed path, power and cooling around a core are covered. Fetch, decode and run logic is still a gap. |
| P2 Math unit (ALU) | **STILL GAP** | 3 / 1 | Only a same-or-different bit test exists. No add, subtract or magnitude compare. |
| P3 Cache levels and registers | **PARTLY** | 5 / 3 | Three levels can be built from the pieces by placement. Cache rules and registers are still a gap. |
| P4 Core clock | **PARTLY** | 6 / 2 | Timing for the memory links is covered. A core clock is still a gap. |
| P5 Fan space: further use | **COVERED** | 6 / 6 | Every use named is covered, and 7 more come from the words. |
| P6 Qubit | **STILL GAP** | 2 / 3 | No qubit in the words. Only a support rack around someone else's. |
| P7 Quantum error correction | **STILL GAP** | 2 / 2 | No error-correction idea in the words. Only classical fault tolerance. |
| P8 Cold fridge (cryostat) | **PARTLY** | 4 / 3 | Warm side and cold-running electronics are covered. The cold stage is still a gap. |
| P9 Quantum tech beyond qubits | **PARTLY** | 6 / 6 | Control and readout rack is covered as a use. Sensing, secure links, quantum memory and quantum sources are still a gap. |

Totals: 68 ways (40 already in the drafts, read together; 28 new joins of the tagged pieces, pending the pick).

Quantum honesty: classical optical gating is not a qubit, not error correction, not a quantum memory, not a quantum sensor and not a quantum key link. Where a way only gives control, timing, cooling or data-path support, it carries the flag Q.

## 2. How to read this

- **Type T:** the way is already in the drafts. This file only reads the pieces together. **Type J:** a new join of the tagged pieces. It is not in the drafts. It waits for the pick.
- **Strength:** DIRECT = the piece does that job. ASSIST = it helps the job. WEAK = it touches the job. NONE = it looks like the job but is not.
- **Verdict scale (same as the 17 Nov coverage test):** COVERED = the words or drafts already do the job. PARTLY = the pieces can sit in the role but the whole part is not described. STILL GAP = nothing of the describes it.
- **Basis:** W = the words. D = in the draft files, origin confirmed 17 Nov 2026, (“1. Yes 2. Yes go”), counsel decides inventorship. P = the pick on a card.
- **Flags:** **Q** Classical, not quantum. Control, timing, memory or cooling support only. It is not a qubit, not error correction, not a quantum memory, sensor or key link. **K1** Crowded known art (see Prior-art sanity). **K2** Looks like existing qubit-converter art (two paths, unequal delay, a switch, a clock). Counsel should check. **X** Export-sensitive. Keep generic and hold for counsel. **I** Draft-only basis (D). Counsel decides inventorship. **N** Not measured. No sim or test was run in this pass. **O** Obvious-join risk: joining known things may not be enough alone. **TS** Keep settings, cutoffs and recipes as trade secrets.
- A dash in the matrix means no sensible role was found. It does not mean forgotten.
- Nothing here invents a core, ALU, cache rule, clock tree, qubit, error code, fridge, quantum memory, sensor, source or key link. Anything that would need one is a problem for the owner in Section 8.

## 3. The pieces and their source tags

| Code | Piece | Date (PT) or draft | The words (verbatim) or draft | Basis |
|---|---|---|---|---|
| PR | Prism paths with angles | 12 Nov 2026, | “.” Drafts: CONCEPT §§3-9; claims 10, 32 | W |
| HG | HoldGate: side/top latch holds a value until it changes | 12 Nov 2026, | “” Drafts: claims 1-3, 15-20 | W |
| TP | TwinPath: short path and long path by bit value | 12 Nov 2026, | “.” Drafts: claims 10, 137, 145 | W |
| BN | Bounces add delay on the short or long path | 12 Nov 2026, | “.” Drafts: CONCEPT §9.4 | W |
| PF | Top latch for perfect timing | 12 Nov 2026, | “” Drafts: claim 18 (deskew to a common timing reference) | W |
| FS | Faster-firing light on the short path | 12 Nov 2026, | “” Drafts: claims 171-172 | W |
| MT | Mid-elevator then edges, a third of the way up | 12 Nov 2026, | “” Drafts: claims 146-147; CONCEPT §17 | W |
| LG | Pulsed / change-only light gated by the latch | 13 Nov 2026, | “” Drafts: claims 4-6, 169; CONCEPT §23.15 | W |
| AS | Activity signal from the latches; rack signal, three levels | 16 Nov 2026, | “[logB-4067]” Drafts: claims 7-9, 85-86 | W |
| LP | Latch placements; receiving end with the hub tile preferred | 16 Nov 2026, 5:28 PM and | “[card@1721]” Drafts: claims 15-20 | W |
| CPU | The intent for a better CPU | 16 Nov 2026, | “” Drafts: CONCEPT §26 (package only); claims 14, 137 | W |
| CT | Cryogenic operation of the stack or the path and latches | CONCEPT §11.4 (written under the 12 Nov 'more advanced versions' direction) | Draft piece. CONCEPT §11.4, §29; honest limits written there | D |
| RH | Radiation-hardened latches | CONCEPT §11.3 | Draft piece. CONCEPT §11.3, §31 item 25 (export flag) | D |
| TM | Tamper-evident path monitor | CONCEPT §11.6 | Draft piece. CONCEPT §11.6, §31 item 26 (export flag) | D |
| RR | Reroute around a failed column; partly-failed tower as a lower tier | CONCEPT §11.7; pick A6, 17 Nov 2026,: 'A6: adopt as a tier route' | Draft piece. CONCEPT §11.7, §31 items 27 and 45; claims 94, 96 | D/P |
| WD | Wavelength (colour) per layer | CONCEPT §11.2 | Draft piece. CONCEPT §11.2; claims 42-47 | D |
| FI | Fibre to the base for source delivery | CONCEPT §19 | Draft piece. CONCEPT §19; claim 77 | D |
| SC | Shutters and a cycling element (eye-test machine) | 17 Nov 2026, | “” Drafts: claims 144-145, 156, 170-172 | W |
| W1 | Open the gate one window early | 17 Nov 2026, | “.” Drafts: claims 21, 169-172 | W |
| NP | Steering without a prism (polarization, lenses, path length, sound) | 17 Nov 2026, | “” Drafts: claims 130-136 | W |
| FG | Flood-gate (gravity) movement of gas, liquid, solid or powder | 17 Nov 2026, | “” Drafts: claims 150-151, 162-164 | W |
| TW | Towers; widths down to a single light lane | 17 Nov 2026, | “.” Drafts: claims 13, 14, 48-52, 191, 193-195 | W |
| SZ | Scale: smallest to largest, down to components | 17 Nov 2026, | “.” Drafts: claims 184-195; CONCEPT §28 | W |
| HC | Hollow core (power, speed, heat, wires) | 17 Nov 2026, | “Hollow should help power, speed, heat” Drafts: claims 56, 125, 161 | W |
| SH | Shapes: alphabet and keyboard, honeycomb, leaf veins, golden ratio, egg and shell | 17 Nov 2026, | “Also perhaps golden ratios if that helps” Drafts: claims 113, 115, 116, 127-129, 153 | W |
| NA | Coolant through a nautilus shape, pushed by excess heat or power | 17 Nov 2026, | “.” Drafts: claim 148 | W |
| PU | Pump driven by heat plus regular power | 17 Nov 2026, | “?” Drafts: claims 159-161, 166-168, 173-174 | W |
| HR | Absorb and reuse the heat as energy | 16 Nov 2026 (afternoon) | “?” Drafts: claims 85, 174, 197 | W |
| RS | Room to spare: save power or charge the top piece | 16 Nov 2026 (afternoon) | “?” Drafts: claim 197 | W |
| FN | No fan; use that space for other stuff | 17 Nov 2026, | “.” Drafts: claims 196-197, 199 | W |
| ST | Battery or storage device; heat/power loop; reverse so heat feeds storage | 17 Nov 2026, (also and) | “” Drafts: claims 85, 125; CONCEPT §24.1 item 13 | W |
| MG | Magnets: four uses, shielding options, store or convert the field, spinning and power lines | 17 Nov 2026, (also, and) | “?” Drafts: claim 88; idea log to; FRESH-SIM-REPORT.md part 34 | W |
| SV | Sound, frequency, vibration | 16 Nov 2026, | “?” Drafts: claims 68, 135, 160 | W |
| RD | Radiator and vacuum like outer space | 16 Nov 2026, 10:43 PM and | “” Drafts: claims 81, 86-87, 189 | W |
| CL | Climates and enclosures | 16 Nov 2026, | “.” Drafts: claims 81-84 | W |
| MA | Materials genus, ceramic, pykrete, insulation, foil covers | 16 Nov 2026 (afternoon); 12 Nov; 17 Nov | “” Drafts: claims 141-142, 204; CONCEPT §23.17 | W |
| CC | Cooling and power supply at the racks; cooling classes | 16 Nov 2026 (afternoon) | “.” Drafts: CONCEPT §23.20, §31.8 (classes C1-C5) | W |
| DP | Drop what costs the most power | 17 Nov 2026, | “.” Drafts: claims 169-172 | W |
| LS | Other light sources: gas laser, pure light, tray lasers plus rack backup | 16 Nov 2026 (afternoon); | “?” Drafts: claims 4-6, 77; CONCEPT §19 | W |
| QR | Quantum control racks as a use (place of use only) | 17 Nov 2026, | “” Drafts: CONCEPT §24.1 item 24, §29; claim 198 | W |
| PK | Computing package: a processor plus the memory towers | 16 Nov 2026,: 'Yes, run a CPU sim' | “Yes, run a CPU sim” Drafts: claim 14; CONCEPT §26; Use 8 | W |
| HOLD | A4/A9 picks: fibre-ice cold store; quantum rack cold and space-facing, concept only | 17 Nov 2026, | “A9: add as a concept only” Drafts: CONCEPT §31 items 47 and 49 | P |
| AN | Angles up, down, changed in places | 16 Nov 2026, | “” Drafts: CONCEPT §9, §17 | W |

## 4. The combinations, problem by problem

### P1 Core: fetch, decode, run

**Verdict: PARTLY.** Feed path, power and cooling around a core are covered. Fetch, decode and run logic is still a gap. (8 ways: 6 already in drafts, 2 new joins; 6 DIRECT or ASSIST.)

| ID | Pieces | Source tags | What it gives | Type | Strength | Flags | Limit |
|---|---|---|---|---|---|---|---|
| 1.1 | PK, TW, PR, HG | PK: 16 Nov 2026,; claim 14; CONCEPT §26; Use 8; TW: 17 Nov 2026,; claims 13, 14, 48-52, 191, 193-195; PR: 12 Nov 2026,; CONCEPT §§3-9; claims 10, 32; HG: 12 Nov 2026,; claims 1-3, 15-20 | Instructions come from the towers over the optical memory links into the processor. The links replace wires between memory and processor. | T | DIRECT | K1 | This is the feed path only. The part that reads, decodes and runs instructions is not the yet. |
| 1.2 | PK, CPU | PK: 16 Nov 2026,; claim 14; CONCEPT §26; Use 8; CPU: 16 Nov 2026,; CONCEPT §26 (package only); claims 14, 137 | The core itself is an open or licensed core inside the package. The package works with it today. the core is the stated wish, with no design words yet. | T | DIRECT | - | Use 8 and claim 14 keep core logic unchanged. The words show intent only. |
| 1.3 | TP, HG, LG | TP: 12 Nov 2026,; claims 10, 137, 145; HG: 12 Nov 2026,; claims 1-3, 15-20; LG: 13 Nov 2026,; claims 4-6, 169; CONCEPT §23.15 | The more common bit value takes the short path and arrives first. A value that has not changed sends no light. Both can sit on the instruction and data feed. | J | ASSIST | N, O | Gain depends on how skewed real instruction bits are. Saved runs used random or bursty data. Random data saved about 0-1.6 percent (CONCEPT §23.15). |
| 1.4 | HG, LG, AS | HG: 12 Nov 2026,; claims 1-3, 15-20; LG: 13 Nov 2026,; claims 4-6, 169; CONCEPT §23.15; AS: 16 Nov 2026,; claims 7-9, 85-86 | The activity signal tells the controller what changed on the feed link, so cooling and job placement can follow it. | T | ASSIST | N | It steers power and heat for the package. It does not decode anything. |
| 1.5 | W1, AS | W1: 17 Nov 2026,; claims 21, 169-172; AS: 16 Nov 2026,; claims 7-9, 85-86 | The one-window-early gate opens before a predicted change. The prediction today is the latch-activity prediction for control. Nothing of the says what to predict in an instruction stream. | J | WEAK | N | A slot for prediction exists. What fills it is a problem for the owner (see problems). |
| 1.6 | TW, SZ, HC | TW: 17 Nov 2026,; claims 13, 14, 48-52, 191, 193-195; SZ: 17 Nov 2026,; claims 184-195; CONCEPT §28; HC: 17 Nov 2026,; claims 56, 125, 161 | One lane to 16,384 bits. A core at any size can have a feed link at a matching size. | T | ASSIST | N | Width sets feed bandwidth only. |
| 1.7 | FN, PU, FG, DP, CC | FN: 17 Nov 2026,; claims 196-197, 199; PU: 17 Nov 2026,; claims 159-161, 166-168, 173-174; FG: 17 Nov 2026,; claims 150-151, 162-164; DP: 17 Nov 2026,; claims 169-172; CC: 16 Nov 2026 (afternoon); CONCEPT §23.20, §31.8 (classes C1-C5) | No-fan package cooling, a pump on heat plus power, flood-gate valves, and dropping the biggest power cost serve whatever core sits inside. | T | ASSIST | N | Cooling and power only. The core is untouched. |
| 1.8 | RR, SZ | RR: CONCEPT §11.7, §31 items 27 and 45; claims 94, 96; SZ: 17 Nov 2026,; claims 184-195; CONCEPT §28 | A tower that lost a column keeps working by rerouting, and can be sold as a lower tier. The package keeps running around a fault. | T | WEAK | I, N | Memory reliability, not core logic. |

Missing: how a core reads, decodes and runs an instruction; the pipeline; the instruction set. Wish only: 16 Nov “” and 17 Nov “the design aims to design my own new CPU”.

### P2 Math unit (ALU)

**Verdict: STILL GAP.** Only a same-or-different bit test exists. No add, subtract or magnitude compare. (4 ways: 3 already in drafts, 1 new joins; 2 DIRECT or ASSIST.)

| ID | Pieces | Source tags | What it gives | Type | Strength | Flags | Limit |
|---|---|---|---|---|---|---|---|
| 2.1 | HG | HG: 12 Nov 2026,; claims 1-3, 15-20 | The controller already compares a new bit with the held bit and updates only if they differ. That is a same-or-different test on one bit. | T | WEAK | O, K1 | It is not add, subtract, or greater-or-less. Equality tests are ordinary. Do not call this an ALU. |
| 2.2 | PK, TW, PR | PK: 16 Nov 2026,; claim 14; CONCEPT §26; Use 8; TW: 17 Nov 2026,; claims 13, 14, 48-52, 191, 193-195; PR: 12 Nov 2026,; CONCEPT §§3-9; claims 10, 32 | A normal electronic math unit inside the core gets its numbers over the optical feed link. | T | ASSIST | K1 | Transport only. |
| 2.3 | TP, FS, BN, W1 | TP: 12 Nov 2026,; claims 10, 137, 145; FS: 12 Nov 2026,; claims 171-172; BN: 12 Nov 2026,; CONCEPT §9.4; W1: 17 Nov 2026,; claims 21, 169-172 | A 0 and a 1 reach the end at different times. The timing tools can move those times. Whether that can do math is not in the words. | J | WEAK | N, K1 | No arithmetic is described. See problem 2. |
| 2.4 | FN, PU, CC, SH, HC | FN: 17 Nov 2026,; claims 196-197, 199; PU: 17 Nov 2026,; claims 159-161, 166-168, 173-174; CC: 16 Nov 2026 (afternoon); CONCEPT §23.20, §31.8 (classes C1-C5); SH: 17 Nov 2026,; claims 113, 115, 116, 127-129, 153; HC: 17 Nov 2026,; claims 56, 125, 161 | Cooling and power pieces serve the hot spot of any math unit. | T | ASSIST | N | Support only. Hollow core and shapes are tower items, not die items. |

Missing: add, subtract, magnitude compare. The same-or-different test is not an ALU.

### P3 Cache levels and registers

**Verdict: PARTLY.** Three levels can be built from the pieces by placement. Cache rules and registers are still a gap. (8 ways: 5 already in drafts, 3 new joins; 4 DIRECT or ASSIST.)

| ID | Pieces | Source tags | What it gives | Type | Strength | Flags | Limit |
|---|---|---|---|---|---|---|---|
| 3.1 | HG, LP, TW | HG: 12 Nov 2026,; claims 1-3, 15-20; LP: 16 Nov 2026, 5:28 PM and; claims 15-20; TW: 17 Nov 2026,; claims 13, 14, 48-52, 191, 193-195 | The top or receiving-end latch holds a value until it changes. That is the fast buffer, the nearest level. | T | DIRECT | K1, O | Optical latches and optical caches are published. The edge is hold-until-change that keeps the light dark. |
| 3.2 | TW, PK | TW: 17 Nov 2026,; claims 13, 14, 48-52, 191, 193-195; PK: 16 Nov 2026,; claim 14; CONCEPT §26; Use 8 | The memory tower is the bulk level under the latch. | T | DIRECT | K1 | Capacity levels only. |
| 3.3 | LP, TW, SZ | LP: 16 Nov 2026, 5:28 PM and; claims 15-20; TW: 17 Nov 2026,; claims 13, 14, 48-52, 191, 193-195; SZ: 17 Nov 2026,; claims 184-195; CONCEPT §28 | Three placements already named: standalone stack, stack on the processor, stack beside the processor. They give near, middle and far levels by distance. | J | DIRECT | K1, N | Placements are in CONCEPT §22. Calling them levels is a join, not yet in the drafts. |
| 3.4 | SZ, TW, MT | SZ: 17 Nov 2026,; claims 184-195; CONCEPT §28; TW: 17 Nov 2026,; claims 13, 14, 48-52, 191, 193-195; MT: 12 Nov 2026,; claims 146-147; CONCEPT §17 | Small stacks near the core (1, 2 or 4 towers), larger ones farther out (up to 48). | J | ASSIST | N | Sizes exist. Which size sits at which level is not set. |
| 3.5 | TP, FS | TP: 12 Nov 2026,; claims 10, 137, 145; FS: 12 Nov 2026,; claims 171-172 | The common value arrives sooner on the short path. That is a faster read for that value, not a level. | T | WEAK | N | Hit time for one value. Not a cache policy. |
| 3.6 | HG, AS | HG: 12 Nov 2026,; claims 1-3, 15-20; AS: 16 Nov 2026,; claims 7-9, 85-86 | The activity signal shows which latch changed. It looks like a change marker in a cache. This is an analogy only. | J | WEAK | N, O | No line size, replacement or coherence rule exists in the words. |
| 3.7 | WD | WD: CONCEPT §11.2; claims 42-47 | Colour per layer could pick a layer. Published optical-cache work already uses colour (wavelength) addressing. Avoid. | T | WEAK | K1, I | Known art. Not recommended as a cache claim. |
| 3.8 | RR | RR: CONCEPT §11.7, §31 items 27 and 45; claims 94, 96 | A failed column is routed around, so a level keeps working. | T | WEAK | I, N | Reliability only. |

Missing: line size, which level keeps what, replacement, coherence; an architectural register file. The holds are register-like only.

### P4 Core clock

**Verdict: PARTLY.** Timing for the memory links is covered. A core clock is still a gap. (8 ways: 6 already in drafts, 2 new joins; 6 DIRECT or ASSIST.)

| ID | Pieces | Source tags | What it gives | Type | Strength | Flags | Limit |
|---|---|---|---|---|---|---|---|
| 4.1 | HG, PF | HG: 12 Nov 2026,; claims 1-3, 15-20; PF: 12 Nov 2026,; claim 18 (deskew to a common timing reference) | The latch lines up bits that arrive over unequal paths to one common timing reference. | T | DIRECT | K1 | The latch needs a reference. The source of that reference is not in the words. |
| 4.2 | W1, LG | W1: 17 Nov 2026,; claims 21, 169-172; LG: 13 Nov 2026,; claims 4-6, 169; CONCEPT §23.15 | The gate opens one window before a predicted change. Light fires on that timing window and not otherwise. | T | DIRECT | N | This times the links. It is not a core clock. |
| 4.3 | SC, W1 | SC: 17 Nov 2026,; claims 144-145, 156, 170-172; W1: 17 Nov 2026,; claims 21, 169-172 | Shutters and the cycling element open and close at set speeds, lengths and sizes. They time the gate. | T | DIRECT | N | Mechanical, MEMS or electro-optic. Speed limits are physics, not yet measured here. |
| 4.4 | TP, FS, BN | TP: 12 Nov 2026,; claims 10, 137, 145; FS: 12 Nov 2026,; claims 171-172; BN: 12 Nov 2026,; CONCEPT §9.4 | Short path, faster firing and bounces tune arrival times. | T | DIRECT | N | Timing of the memory path only. |
| 4.5 | LG, PF, HG | LG: 13 Nov 2026,; claims 4-6, 169; CONCEPT §23.15; PF: 12 Nov 2026,; claim 18 (deskew to a common timing reference); HG: 12 Nov 2026,; claims 1-3, 15-20 | The pulse train that times the memory links is the one reference the latches align to. | J | ASSIST | K1, N | Optical clock distribution is old and well published, including a 2023 femtosecond demonstration. Not recommended as a claim. |
| 4.6 | LG, HG, AS | LG: 13 Nov 2026,; claims 4-6, 169; CONCEPT §23.15; HG: 12 Nov 2026,; claims 1-3, 15-20; AS: 16 Nov 2026,; claims 7-9, 85-86 | No change means no light, and no idle tick on the link. | J | ASSIST | K1, O | Event-driven links are known art. It saves power only when data holds still. |
| 4.7 | TW, SZ | TW: 17 Nov 2026,; claims 13, 14, 48-52, 191, 193-195; SZ: 17 Nov 2026,; claims 184-195; CONCEPT §28 | Higher shaft rates tighten the timing budget. the write-up says so. | T | WEAK | N | A limit, not a design. |
| 4.8 | CT | CT: CONCEPT §11.4, §29; honest limits written there | Cold changes how latches and modulators behave. Timing must be re-checked cold. | T | WEAK | I, N | A caution already written in §11.4. |

Missing: a core clock source, clock tree and domains. The timing serves the memory path.

### P5 Fan space: further use

**Verdict: COVERED.** Every use named is covered, and seven more come from the words. (12 ways: 6 already in drafts, 6 new joins; 10 DIRECT or ASSIST.)

| ID | Pieces | Source tags | What it gives | Type | Strength | Flags | Limit |
|---|---|---|---|---|---|---|---|
| 5.1 | FN, RS, PU, HC | FN: 17 Nov 2026,; claims 196-197, 199; RS: 16 Nov 2026 (afternoon); claim 197; PU: 17 Nov 2026,; claims 159-161, 166-168, 173-174; HC: 17 Nov 2026,; claims 56, 125, 161 | A pump or hollow-core micro-assist in the freed volume. | T | DIRECT | - | Claim 197 already lists it. |
| 5.2 | FN, RS, HR | FN: 17 Nov 2026,; claims 196-197, 199; RS: 16 Nov 2026 (afternoon); claim 197; HR: 16 Nov 2026 (afternoon); claims 85, 174, 197 | A heat-to-energy recovery path in the freed volume. | T | DIRECT | N | Claim 197 lists it. Yield not measured. |
| 5.3 | FN, RS | FN: 17 Nov 2026,; claims 196-197, 199; RS: 16 Nov 2026 (afternoon); claim 197 | Charge or power the top piece of the tower from the freed volume. | T | DIRECT | - | Claim 197 lists it. |
| 5.4 | FN, TW | FN: 17 Nov 2026,; claims 196-197, 199; TW: 17 Nov 2026,; claims 13, 14, 48-52, 191, 193-195 | One more tower or optical lane in the freed volume. | T | DIRECT | - | Claim 197 lists it. |
| 5.5 | FN, SC, FG | FN: 17 Nov 2026,; claims 196-197, 199; SC: 17 Nov 2026,; claims 144-145, 156, 170-172; FG: 17 Nov 2026,; claims 150-151, 162-164 | A shutter, cycler or flood gate in the freed volume. | T | DIRECT | - | Claim 197 lists it. |
| 5.6 | FN, ST, RS | FN: 17 Nov 2026,; claims 196-197, 199; ST: 17 Nov 2026,; claims 85, 125; CONCEPT §24.1 item 13; RS: 16 Nov 2026 (afternoon); claim 197 | A battery or storage device in the freed volume, as a hold-up store. | J | DIRECT | N | The words say battery or storage device. Placing it in the fan volume is a join. |
| 5.7 | FN, ST, HR | FN: 17 Nov 2026,; claims 196-197, 199; ST: 17 Nov 2026,; claims 85, 125; CONCEPT §24.1 item 13; HR: 16 Nov 2026 (afternoon); claims 85, 174, 197 | A heat store and a loop where one side feeds heat and one feeds power. | J | DIRECT | N | The loop words are from and. Size and gain not measured. |
| 5.8 | FN, MG, MA | FN: 17 Nov 2026,; claims 196-197, 199; MG: 17 Nov 2026,; claim 88; idea log to; FRESH-SIM-REPORT.md part 34; MA: 16 Nov 2026 (afternoon); 12 Nov; claims 141-142, 204; CONCEPT §23.17 | Magnetic shielding material where a magnet-using pump or bearing sits near latches or detectors. | J | ASSIST | N, TS | Which shield and how thick are test items. Recipes stay secret. |
| 5.9 | FN, MG, PU | FN: 17 Nov 2026,; claims 196-197, 199; MG: 17 Nov 2026,; claim 88; idea log to; FRESH-SIM-REPORT.md part 34; PU: 17 Nov 2026,; claims 159-161, 166-168, 173-174 | A coil next to a pump to harvest power from moving or changing fields. | J | WEAK | N | Power gain likely small. Not measured. |
| 5.10 | FN, MA, SH | FN: 17 Nov 2026,; claims 196-197, 199; MA: 16 Nov 2026 (afternoon); 12 Nov; claims 141-142, 204; CONCEPT §23.17; SH: 17 Nov 2026,; claims 113, 115, 116, 127-129, 153 | Closed-cell insulation blocks, outboard only, in the freed volume. | T | ASSIST | I, N | From PPA-3 and §31 item 3. Never inboard where coolant and light run. |
| 5.11 | FN, RD, CL | FN: 17 Nov 2026,; claims 196-197, 199; RD: 16 Nov 2026, 10:43 PM and; claims 81, 86-87, 189; CL: 16 Nov 2026,; claims 81-84 | A finned condenser or radiator extension in the freed volume. | J | ASSIST | N | Passive loops only work while the room is colder than the tower. |
| 5.12 | FN, MA | FN: 17 Nov 2026,; claims 196-197, 199; MA: 16 Nov 2026 (afternoon); 12 Nov; claims 141-142, 204; CONCEPT §23.17 | A foil or space-blanket cover that holds heat where it helps, from the words. | J | WEAK | N | Helps only if heat is wanted there. |

Missing: only a use that is not on any of the lists. Claim 197 lists the named uses; the extra joins here are not in claim 197 and claims are frozen.

### P6 Qubit

**Verdict: STILL GAP.** No qubit in the words. Only a support rack around someone else's. (5 ways: 2 already in drafts, 3 new joins; 2 DIRECT or ASSIST.)

| ID | Pieces | Source tags | What it gives | Type | Strength | Flags | Limit |
|---|---|---|---|---|---|---|---|
| 6.1 | QR, PK, PU, FG, FN | QR: 17 Nov 2026,; CONCEPT §24.1 item 24, §29; claim 198; PK: 16 Nov 2026,; claim 14; CONCEPT §26; Use 8; PU: 17 Nov 2026,; claims 159-161, 166-168, 173-174; FG: 17 Nov 2026,; claims 150-151, 162-164; FN: 17 Nov 2026,; claims 196-197, 199 | A control, memory, timing and cooling rack around someone else's qubits, with no fan. | T | ASSIST | Q, K1, X | No qubit is described. Optical-fibre control of qubits is published art. |
| 6.2 | CT, RH | CT: CONCEPT §11.4, §29; honest limits written there; RH: CONCEPT §11.3, §31 item 25 (export flag) | Latches that run cold or tolerate radiation sit next to a cold system. | T | ASSIST | Q, I, X, N | Support electronics only. |
| 6.3 | MG, QR | MG: 17 Nov 2026,; claim 88; idea log to; FRESH-SIM-REPORT.md part 34; QR: 17 Nov 2026,; CONCEPT §24.1 item 24, §29; claim 198 | The shielding options protect a magnet-sensitive rack neighbour from the magnets. | J | WEAK | Q, N, TS | Which qubits care, and how much, is not in the words. |
| 6.4 | MG, PU, QR | MG: 17 Nov 2026,; claim 88; idea log to; FRESH-SIM-REPORT.md part 34; PU: 17 Nov 2026,; claims 159-161, 166-168, 173-174; QR: 17 Nov 2026,; CONCEPT §24.1 item 24, §29; claim 198 | A magnetic-bearing or no-moving-part magnetic pump (claim 88) in the warm loop avoids pump vibration. | J | WEAK | Q, N | Vibration need is not in the words. Claim 88 names the pump only. |
| 6.5 | TP, PR | TP: 12 Nov 2026,; claims 10, 137, 145; PR: 12 Nov 2026,; CONCEPT §§3-9; claims 10, 32 | One split, a 0 path and a 1 path. This looks like the two-path way some photon qubits are encoded. The split routes by the bit value. It is not a superposition. It is not a qubit. | J | NONE | Q, K2 | A qubit would need single photons and phase-stable paths. None of that is the. Do not claim. |

Missing: everything. No qubit kind is in the words.

### P7 Quantum error correction

**Verdict: STILL GAP.** No error-correction idea in the words. Only classical fault tolerance. (4 ways: 2 already in drafts, 2 new joins; 0 DIRECT or ASSIST.)

| ID | Pieces | Source tags | What it gives | Type | Strength | Flags | Limit |
|---|---|---|---|---|---|---|---|
| 7.1 | QR, HG, W1, TP | QR: 17 Nov 2026,; CONCEPT §24.1 item 24, §29; claim 198; HG: 12 Nov 2026,; claims 1-3, 15-20; W1: 17 Nov 2026,; claims 21, 169-172; TP: 12 Nov 2026,; claims 10, 137, 145 | The classical side holds data and times a gate for someone else's decoder. | J | WEAK | Q, K1, N | Fast decoders already run in under a microsecond on FPGAs. Nothing here corrects a qubit. |
| 7.2 | LG, AS | LG: 13 Nov 2026,; claims 4-6, 169; CONCEPT §23.15; AS: 16 Nov 2026,; claims 7-9, 85-86 | Change-only light and an activity signal move sparse events. | J | WEAK | Q, K1, O | Event-driven sparse decoding is published. Not the words about error correction. |
| 7.3 | RR, RH | RR: CONCEPT §11.7, §31 items 27 and 45; claims 94, 96; RH: CONCEPT §11.3, §31 item 25 (export flag) | Reroute around a failed column and radiation-hard latches cut classical bit faults. | T | WEAK | Q, I, X | Classical fault tolerance. It is not quantum error correction. |
| 7.4 | TM, AS | TM: CONCEPT §11.6, §31 item 26 (export flag); AS: 16 Nov 2026,; claims 7-9, 85-86 | A path monitor and the activity signal flag a disturbed classical link. | T | WEAK | Q, I, X | Classical link alarm only. |

Missing: everything. The fault tolerance is classical.

### P8 Cold fridge (cryostat)

**Verdict: PARTLY.** Warm side and cold-running electronics are covered. The cold stage is still a gap. (7 ways: 4 already in drafts, 3 new joins; 4 DIRECT or ASSIST.)

| ID | Pieces | Source tags | What it gives | Type | Strength | Flags | Limit |
|---|---|---|---|---|---|---|---|
| 8.1 | CT, QR | CT: CONCEPT §11.4, §29; honest limits written there; QR: 17 Nov 2026,; CONCEPT §24.1 item 24, §29; claim 198 | The path and latches run cold next to a cryogenic computer, with the honest limits already written. | T | DIRECT | Q, I, X, N | The cold stage is someone else's. |
| 8.2 | PU, FG, HC, CC, FN | PU: 17 Nov 2026,; claims 159-161, 166-168, 173-174; FG: 17 Nov 2026,; claims 150-151, 162-164; HC: 17 Nov 2026,; claims 56, 125, 161; CC: 16 Nov 2026 (afternoon); CONCEPT §23.20, §31.8 (classes C1-C5); FN: 17 Nov 2026,; claims 196-197, 199 | Pumps, flood gates and hollow core cool the warm electronics around the cold system. | T | DIRECT | Q, N | Warm side only. |
| 8.3 | HOLD, RD, CL | HOLD: 17 Nov 2026,; CONCEPT §31 items 47 and 49; RD: 16 Nov 2026, 10:43 PM and; claims 81, 86-87, 189; CL: 16 Nov 2026,; claims 81-84 | Put the rack in a cold, space-facing setting so the radiator faces deep space. Concept only (the A9 pick). | T | ASSIST | Q, X, N | A radiator alone reaches tens of kelvin at best. JWST's passive radiators sit near 35-40 K. Millikelvin still needs a fridge stage. |
| 8.4 | HOLD, MA | HOLD: 17 Nov 2026,; CONCEPT §31 items 47 and 49; MA: 16 Nov 2026 (afternoon); 12 Nov; claims 141-142, 204; CONCEPT §23.17 | A site-level fibre-ice cold store as a heat sink for the warm-side loop, in cold regions (the A4 pick). | T | ASSIST | Q, N | Near freezing, not cryogenic. |
| 8.5 | HR, ST, PU | HR: 16 Nov 2026 (afternoon); claims 85, 174, 197; ST: 17 Nov 2026,; claims 85, 125; CONCEPT §24.1 item 13; PU: 17 Nov 2026,; claims 159-161, 166-168, 173-174 | Reuse heat taken off the warm stages as energy. | J | WEAK | Q, N | Size and use not measured. |
| 8.6 | FI, LS, CT | FI: CONCEPT §19; claim 77; LS: 16 Nov 2026 (afternoon);; claims 4-6, 77; CONCEPT §19; CT: CONCEPT §11.4, §29; honest limits written there | Light fed by fibre to the cold stage keeps wired heat out. That is how published qubit control links work. | J | WEAK | Q, K1, X | Known art. The fibre claim 77 is about the base of a package. |
| 8.7 | CL, MA, RD | CL: 16 Nov 2026,; claims 81-84; MA: 16 Nov 2026 (afternoon); 12 Nov; claims 141-142, 204; CONCEPT §23.17; RD: 16 Nov 2026, 10:43 PM and; claims 81, 86-87, 189 | Vacuum enclosure, insulation and foil covers around a cold stage. | J | WEAK | Q, K1, O | Layered insulation in a vacuum is standard cryostat practice. |

Missing: how to make the cold stage smaller or cheaper. The pieces touch only the warm side, cold-running electronics and a cold site.

### P9 Quantum tech beyond qubits (9a control and readout, 9b timing, 9c memory, 9d photon sources and detectors, 9e sensing, 9f secure links)

**Verdict: PARTLY.** Control and readout rack is covered as a use. Sensing, secure links, quantum memory and quantum sources are still a gap. (12 ways: 6 already in drafts, 6 new joins; 5 DIRECT or ASSIST.)

Sub-verdicts: **9a control and readout rack: COVERED as a use** (the words 2:20 and , 17 Nov; claim 198), but fibre control of qubits is published art. **9b timing: PARTLY** (a timing-reference slot only). **9c quantum memory: STILL GAP.** **9d photon sources and detectors: PARTLY** (classical sources and a classical detector path only). **9e sensing: STILL GAP** (a data path only). **9f secure links: STILL GAP** (a classical link monitor only).

| ID | Pieces | Source tags | What it gives | Type | Strength | Flags | Limit |
|---|---|---|---|---|---|---|---|
| 9a.1 | QR, TP, HG, W1, SC, AS | QR: 17 Nov 2026,; CONCEPT §24.1 item 24, §29; claim 198; TP: 12 Nov 2026,; claims 10, 137, 145; HG: 12 Nov 2026,; claims 1-3, 15-20; W1: 17 Nov 2026,; claims 21, 169-172; SC: 17 Nov 2026,; claims 144-145, 156, 170-172; AS: 16 Nov 2026,; claims 7-9, 85-86 | Control and readout rack: the classical paths, hold-until-change, early gate, shutters and activity signal as control and data paths. | T | DIRECT | Q, K1, X | Use only. Optical fibre control and readout of qubits is published. The edge must come from HoldGate, TwinPath or gating. |
| 9a.2 | FI, CT, TM | FI: CONCEPT §19; claim 77; CT: CONCEPT §11.4, §29; honest limits written there; TM: CONCEPT §11.6, §31 item 26 (export flag) | Fibre to a cold stage with a latch and a path monitor on the classical side. | J | ASSIST | Q, K1, I, X | Fibre links to cryostats are known art. |
| 9b.1 | HG, PF, W1 | HG: 12 Nov 2026,; claims 1-3, 15-20; PF: 12 Nov 2026,; claim 18 (deskew to a common timing reference); W1: 17 Nov 2026,; claims 21, 169-172 | Quantum timing: the common timing reference is a slot that could take any reference. The latch aligns to it. | J | ASSIST | Q, K1, N | it is not stated where the reference comes from. A clock source is not the. |
| 9b.2 | LG, CT | LG: 13 Nov 2026,; claims 4-6, 169; CONCEPT §23.15; CT: CONCEPT §11.4, §29; honest limits written there | Pulsed light and cold operation keep timing marks steady in a cold rack. | J | WEAK | Q, N, K1 | Not measured. |
| 9c.1 | HG, CT | HG: 12 Nov 2026,; claims 1-3, 15-20; CT: CONCEPT §11.4, §29; honest limits written there | Quantum memory: the HoldGate holds a classical bit by photocurrent. It is not a stored quantum state. Do not call it quantum memory. | T | NONE | Q | No quantum memory exists in the words. |
| 9d.1 | LG, W1, LS | LG: 13 Nov 2026,; claims 4-6, 169; CONCEPT §23.15; W1: 17 Nov 2026,; claims 21, 169-172; LS: 16 Nov 2026 (afternoon);; claims 4-6, 77; CONCEPT §19 | Photon sources: gated or pulsed sources, tray lasers with rack backup, gas laser or pure light named in the words. These are classical sources fired in windows. | T | ASSIST | Q, K1 | Single-photon and entangled-pair sources are not the. |
| 9d.2 | HG, CT | HG: 12 Nov 2026,; claims 1-3, 15-20; CT: CONCEPT §11.4, §29; honest limits written there | Photon detectors: the detector plus latch can sit in a classical readout path. Cold lowers some detector noise per §11.4. | J | ASSIST | Q, I, X, N | Single-photon detectors are not the. |
| 9d.3 | WD, TW | WD: CONCEPT §11.2; claims 42-47; TW: 17 Nov 2026,; claims 13, 14, 48-52, 191, 193-195 | Colour per channel gives more streams on one path. | T | WEAK | K1, I | Per-layer colour taps exist in earlier art (Samsung). |
| 9e.1 | HG, LG, AS | HG: 12 Nov 2026,; claims 1-3, 15-20; LG: 13 Nov 2026,; claims 4-6, 169; CONCEPT §23.15; AS: 16 Nov 2026,; claims 7-9, 85-86 | Quantum sensing: a change-only readout and data path for a sensor. | J | WEAK | Q, K1, O | Fire-on-change sensors are known art (event sensors, flagged HIGH in the improve list). The sensor is not the. |
| 9e.2 | RH, TM, RD, HOLD | RH: CONCEPT §11.3, §31 item 25 (export flag); TM: CONCEPT §11.6, §31 item 26 (export flag); RD: 16 Nov 2026, 10:43 PM and; claims 81, 86-87, 189; HOLD: 17 Nov 2026,; CONCEPT §31 items 47 and 49 | A sensor rack in space: radiation-hard latches, a path monitor and a radiator facing deep space. | T | WEAK | Q, I, X, N | Place of use only. Concept only for the cold space setting. |
| 9f.1 | TM, FI, WD | TM: CONCEPT §11.6, §31 item 26 (export flag); FI: CONCEPT §19; claim 77; WD: CONCEPT §11.2; claims 42-47 | Secure links: a path monitor flags a disturbed optical path on the classical link. | T | WEAK | Q, K1, I, X | It is not a quantum key link and not unbreakable. Quantum key and quantum seal art is large. |
| 9f.2 | TM, TW, SZ | TM: CONCEPT §11.6, §31 item 26 (export flag); TW: 17 Nov 2026,; claims 13, 14, 48-52, 191, 193-195; SZ: 17 Nov 2026,; claims 184-195; CONCEPT §28 | The monitor can sit on links from one lane up to orbital blocks. | J | WEAK | Q, K1, X, N | Scale only. |

Missing: quantum memory, quantum sensor, quantum or entangled photon sources and detectors, secure-link physics, and the source of a timing reference.

## 5. Matrix: piece against problem

● = DIRECT or ASSIST in at least one way. ○ = WEAK or NONE only. — = no sensible role found.

| Code | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 | P9 |
|---|---|---|---|---|---|---|---|---|---|
| PR | ● | ● | — | — | — | ○ | — | — | — |
| HG | ● | ○ | ● | ● | — | — | ○ | — | ● |
| TP | ● | ○ | ○ | ● | — | ○ | ○ | — | ● |
| BN | — | ○ | — | ● | — | — | — | — | — |
| PF | — | — | — | ● | — | — | — | — | ● |
| FS | — | ○ | ○ | ● | — | — | — | — | — |
| MT | — | — | ● | — | — | — | — | — | — |
| LG | ● | — | — | ● | — | — | ○ | — | ● |
| AS | ● | — | ○ | ● | — | — | ○ | — | ● |
| LP | — | — | ● | — | — | — | — | — | — |
| CPU | ● | — | — | — | — | — | — | — | — |
| CT | — | — | — | ○ | — | ● | — | ● | ● |
| RH | — | — | — | — | — | ● | ○ | — | ○ |
| TM | — | — | — | — | — | — | ○ | — | ● |
| RR | ○ | — | ○ | — | — | — | ○ | — | — |
| WD | — | — | ○ | — | — | — | — | — | ○ |
| FI | — | — | — | — | — | — | — | ○ | ● |
| SC | — | — | — | ● | ● | — | — | — | ● |
| W1 | ○ | ○ | — | ● | — | — | ○ | — | ● |
| NP | — | — | — | — | — | — | — | — | — |
| FG | ● | — | — | — | ● | ● | — | ● | — |
| TW | ● | ● | ● | ○ | ● | — | — | — | ○ |
| SZ | ● | — | ● | ○ | — | — | — | — | ○ |
| HC | ● | ● | — | — | ● | — | — | ● | — |
| SH | — | ● | — | — | ● | — | — | — | — |
| NA | — | — | — | — | — | — | — | — | — |
| PU | ● | ● | — | — | ● | ● | — | ● | — |
| HR | — | — | — | — | ● | — | — | ○ | — |
| RS | — | — | — | — | ● | — | — | — | — |
| FN | ● | ● | — | — | ● | ● | — | ● | — |
| ST | — | — | — | — | ● | — | — | ○ | — |
| MG | — | — | — | — | ● | ○ | — | — | — |
| SV | — | — | — | — | — | — | — | — | — |
| RD | — | — | — | — | ● | — | — | ● | ○ |
| CL | — | — | — | — | ● | — | — | ● | — |
| MA | — | — | — | — | ● | — | — | ● | — |
| CC | ● | ● | — | — | — | — | — | ● | — |
| DP | ● | — | — | — | — | — | — | — | — |
| LS | — | — | — | — | — | — | — | ○ | ● |
| QR | — | — | — | — | — | ● | ○ | ● | ● |
| PK | ● | ● | ● | — | — | ● | — | — | — |
| HOLD | — | — | — | — | — | — | — | ● | ○ |
| AN | — | — | — | — | — | — | — | — | — |

## 6. What the owner gets today with no new words

**CPU package bundle (T, DIRECT or ASSIST):** an open or licensed core, fed over the optical memory links (1.1, 1.2); latch as the nearest level and towers as the bulk (3.1, 3.2); timing for the links from the latch deskew, the early gate, shutters and short-path tuning (4.1-4.4); no-fan cooling with a pump on heat plus power, flood-gate valves and dropping the biggest power cost (1.7); and the freed fan volume used as claim 197 names (5.1-5.5), plus the battery, heat-loop, shielding and insulation uses if selection open them (5.6-5.8, 5.10).

**Quantum-rack bundle (T, with flag Q):** the same package as the classical control, memory, timing and cooling rack around someone else's quantum processor (6.1, 9a.1); the path and latches running cold next to a cryogenic system with the honest limits (8.1); pumps and flood gates on the warm side (8.2); a cold, space-facing site and a site cold store as concepts (8.3, 8.4); gated classical light sources (9d.1). No qubit, error correction, fridge, quantum memory, sensor or key link is in it.

## 7. Risk flags for counsel and the prior-art sanity check

**Patentability risks**
- **Crowded art on the CPU side (K1).** Photonic latches, optical SRAM and optical caches are published and demonstrated, including a 2025 foundry-made cross-coupled photonic latch (IEDM 2025) and a shared optical L1 cache design (2022). Optical clock distribution is old and well published, including Intel patents from around 1999 and 2000 and a 2023 femtosecond demonstration. Reconfigurable optical math units and a 2-bit all-optical CPU have been shown. The edge in these areas is hold-until-change that keeps the light dark, TwinPath, and the package. Do not claim an optical cache, optical clock or optical ALU in general.
- **Crowded art on the quantum side (K1).** Optical fibre control and readout of superconducting qubits is published (Nature 2021; all-optical readout in Nature Physics; 2025 preprints). The control-rack use alone is weak. It needs HoldGate, TwinPath or gating to carry it. Quantum key distribution, satellite links and quantum seals are large fields. Quantum memory protocols are large. Fire-on-change sensors are already flagged HIGH risk in the improve list.
- **TwinPath near a qubit-converter family (K2).** Published qubit-converter art uses two rails, an unequal delay line, a fast switch and a clock (one listing shows US 12566355; the earlier prior-art file lists US12019354B2; counsel should confirm the numbers). TwinPath is classical, value-dependent delay and is not a qubit. A lawyer should check that no reading of it lands on that family. Do not describe TwinPath as a qubit or as a qubit encoder.
- **Inventorship (I).** Pieces from CONCEPT §11 (cold, radiation-hard, tamper-evident, reroute, colour per layer, fibre) are draft-basis D. Their specifics are not in the chat words. Counsel decides. Joins that rest on them are less safe.
- **Obvious joins (O).** Putting a known part in freed volume, or joining two known parts, may not stand alone. The value is in the combination with the core pieces.
- **Public disclosure.** Everything here is private. Posting, pitching or showing it before the filing, or without an NDA, can hurt rights. The new joins are not in the two provisionals yet. Nothing filed.
- **Trade secrets (TS).** Shield recipes, settings, cutoffs and suppliers stay secret.

**Export and military (X).** Quantum items and cryogenics are export-controlled. In the US a September 2024 rule added controls on quantum computers, cryogenic cooling systems that reach 0.1 K or below at stated power, cryo-CMOS and parametric amplifiers, cryogenic wafer probing, and the related software and technology (for example ECCN 3A904 and 4A906). A fridge or cryogenic design, a quantum rack for foreign buyers, and radiation-hard or tamper-evident variants may need a lawyer's export review. All of that stays generic and held for counsel. Nothing military was added. The generic Military line already flagged in claims v7 is unchanged.

**Prior-art sanity check (generic words only, 18 Nov 2026, ; no claim text, no secrets).** Queries and what they showed:

| Query (generic) | Finding | Link |
|---|---|---|
| optical memory latch buffer between processor and memory, photonic cache | Photonic latch for on-chip memory on a foundry platform (IEDM 2025); 16 GHz optical cache (2013); shared optical L1 cache (2022). | https://doi.org/10.1109/iedm50572.2025.11353814 ; https://doi.org/10.1109/jlt.2013.2290741 ; https://doi.org/10.1145/3531012 |
| dual-rail photonic qubit, path delay line, time-bin qubit | Two-rail qubits converted with unequal delay and a switch; patent listing; on-chip converter preprint. | https://exa.ai/library/legal/patent/jzd0hf1hqyn ; https://arxiv.org/abs/2511.16350 |
| export controls, quantum computers, dilution refrigerators, cryogenic | BIS interim final rule 6 Sep 2024: 3A904 cryogenic systems, 3A901 cryo-CMOS and amplifiers, 4A906 quantum computers. | https://www.federalregister.gov/documents/2024/09/06/2024-19633/commerce-control-list-additions-and-revisions-implementation-of-controls-on-advanced-technologies |
| optical clock distribution on chip | Optical clock networks, Intel optical clock patents, 2023 femtosecond comb clock demonstration. | https://www.nature.com/articles/s41467-023-38122-3 ; https://www.freepatentsonline.com/6125217.html |
| optical fibre link from room-temperature electronics to a cryogenic quantum processor | Photonic control and readout of superconducting qubits, 2021 and later. | https://www.nature.com/articles/s41586-021-03268-x ; https://www.nature.com/articles/s41567-024-02741-4 |
| all-optical logic gate, photonic arithmetic unit | Reconfigurable optical ALU (2026), optical adders, 2-bit all-optical CPU (2024). | https://www.nature.com/articles/s41467-026-75750-x ; https://arxiv.org/html/2403.00045v1 |
| quantum key distribution free-space satellite, tamper detection | Satellite QKD and quantum seals are established. | https://www.nature.com/articles/nature23655 ; https://arxiv.org/abs/1508.05334 |
| quantum memory, photonic storage of photon states | Rare-earth and atomic-ensemble memories are a mature field. | https://arxiv.org/pdf/1502.00307 |
| quantum sensor readout electronics | Standard photodiode, ADC and FPGA servo paths for magnetometers and clocks. | https://tf.nist.gov/general/pdf/2947.pdf |
| quantum error correction decoder, real-time, sparse detection events | FPGA decoders in under a microsecond; event-driven sparse decoding is known. | https://arxiv.org/html/2410.05202v1 |
| JWST passive cooling radiator temperature | Passive radiators about 35-40 K; the mid-infrared instrument needs an active cryocooler to about 6-7 K. | https://science.nasa.gov/mission/webb/cryocooler/ |

This is a light keyword look, not a patent search and not a clearance opinion. It cannot prove anything is free to use.

## 8. Remaining open problems

The short list, written as problems to solve in the words, is in `CPU-OPEN-PROBLEMS-2026-11-18.md`. Problems 1 to 4 and 8 are narrower now because the pieces nearest to each are listed. Problem 5 is nearly closed. Problems 6, 7 and 9c to 9f are unchanged: nothing of the sits there.

## 9. What was and was not done

- Written: this file, the updated `CPU-OPEN-PROBLEMS-2026-11-18.md`, `STRINGENT-CHECK-combo-pass-2026-11-18.md`, a CONCEPT §32 draft tagged “content pass, pending the pick”, and log lines in the idea log, `DECISIONS-ROUND-2026-11-17.md` and `CORRECTIONS-LOG.md`.
- Backed up before editing: the five edited files, in with the suffix `.pre-combo-pass-*`. Snapshot tarball: see Section 10.
- Not touched: claims (v9, v10, v11 md5 unchanged), drawings, sims, charts, market and money files. No sims, no drawings, no claims. The owner gets asked before any full refresh.
- Not done and not allowed without the owner: sending anything to the lawyer, filing, spending, sharing outside.

## 10. Snapshot

Snapshot tarball: with a `.sha256` file beside it. Pre-edit copies:.

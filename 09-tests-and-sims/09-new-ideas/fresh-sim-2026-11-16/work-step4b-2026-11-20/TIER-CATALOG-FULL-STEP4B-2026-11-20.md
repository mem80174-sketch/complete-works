# TIER CATALOG, FULL (step 4b), 2026-11-20 (PRIVATE until the owner releases it)

All lines except the three kept apart: Syldrun (own catalog, it is first out), nuclear (private, separate), trade secrets (private). Honest framing: every figure is a first-order model (A) with worst / middle / best cases; prices are placeholders; nothing here is a quote, a patent claim or a guarantee. 'Public' = prior art or public practice (flag for counsel); 'the' = the combination.

## 1. Earlier product lines (19 Nov ladders, 10 bands each), with the step-4b status of each

### OM: Optical memory / chip line (TwinPath, HoldGate latch, prism, light-shaft, latch-timed control)

Source: PRODUCT-LADDER.md levels 0-39, section 12 (178 base offerings, 542 geo variants). Step 4b: step 4b AI combine + prism/optical add-on knob; N1 TwinPath bit model; N2 lanes; N3 linked latches.

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free public-level guide and spec sheet; 1-16 bit single-lane dev parts (widths 1, 2, 4, 8, 16) | ladder 'low-width' bucket; widths 1/300/800/1080 are the, 2-32 are fills under the direction |
| 2 | COMP | OK | Cheapest components: latch cell/IP block (1), prism/turning element (2), detector (5), vented case (9) |  |
| 3 | COMP | OK | Components: light-shaft module (3), laser/LED source module (4), heat spreader (7), oval-pin cold plate (8), latch-timed controller (11), electrical buffer (14), heat-store module (13) | oval-pin needs 3-D CFD before sale as proven |
| 4 | COMP | OK | Specialist components and retrofit: ceramic/LTCC/AlN hermetic base (6), MHD/mag-bearing pump (10), radiator panel with sunshade/OSR (12), latch-only retrofit IP (0d), widths 32-128 | Ga supply risk on MHD; cost not yet modelled for several |
| 5 | ASSY | LAB | Towers and small devices: single tower (15), tower array/base (16), small device 143 W / 301 W (17), edge card (18), widths 256-1,080 | hollow-core towers need invention; small-build cost not modelled |
| 6 | ASSY | OK | Optical CPU package (19), cut-down builds, Gen-1 packages (20), Gen-2 cheapest/fastest (21) = cheapest hardware to market |  |
| 7 | ASSY | OK | Gen-2 cost-cap / in-between (22), mid / value cells (23), board (25), tray/node (26), IP bundles 0b process and 0c latch-timed control firmware |  |
| 8 | ASSY | OK | Gen-2 Best T4 headline package (24), Gen-2.5 packages (36), 12-site rack (27), 16-site rack (28), environment variants (30), IP bundle 0 core optical-memory IP | Gen-2.5 is a projection |
| 9 | SVC | PROJ | Pod / data-centre module (29), full turnkey equipment (31), Gen-3 packages (37) | pod not modelled as own SKU; Gen-3 needs lab proofs |
| 10 | ASSY | PROJ | Gen-4 packages (38); Gen-5 (39) concept only | Gen-5 has no knob set, no number, no product |

### CPU: Optical CPU package and CPU core (the seven core cards, big/small brains)

Source: CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md; group-1 report section 6. Step 4b: AI combine core/brain knobs.

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free public-level CPU guide: order-to-answer steps, how the filter layers bounce faults |  |
| 2 | DOC | OK | Core spec sheet and test vectors (math unit, registers, timing) for evaluators |  |
| 3 | IP | OK | Core IP blocks: math unit, register file with spare share, near-memory rule (most-used stay, timers send back) | registers/timing/near memory/cores are PARTLY solved; open items listed in the group-1 report |
| 4 | IP | LAB | Core cluster design kit (core count and size classes 1-3, assumed budgets) |  |
| 5 | ASSY | LAB | Single optical-CPU tile (core + near memory + latch-timed control) |  |
| 6 | ASSY | OK | Optical CPU package on bridge base (+$470-1,410 est., A) |  |
| 7 | ASSY | OK | CPU package with memory towers (7.5x to 60x a top server chip, A) |  |
| 8 | ASSY | OK | Server board / tray with optical CPU package(s) |  |
| 9 | SVC | LAB | CPU rack / pod (with 12-site memory racks) |  |
| 10 | IP | LAB | Big/small brain structure (mains with sub-brains on a central store) as licensed architecture | what the brains are made of and where they sit is still open |

### QX: Qubits / quantum support (classical readout, cold stage, linked holders, single-photon source, quantum-memory analog)

Source: group-1 report section 5; link2/photon2/qmem/coldstage runs. Step 4b: AI combine qubit knobs (qp/ql).

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free public-level quantum-support guide (what is and is not claimed; no advantage claimed) | no-cloning and classical-correlation limits stated |
| 2 | SW | OK | Readout rule kit: shadows, k-of-n majority, retries (error vs time per op) |  |
| 3 | SW | OK | Cold-stage wiring-load calculator and line-load data (4 K load, fibre base) |  |
| 4 | COMP | OK | Holder-link kit: 2-3 holders, same/mixed kinds, all/vote rule | linked holders are classical correlated, not entanglement |
| 5 | ASSY | LAB | Cold-stage module: insulation, thin spread-out layers, scaled-down sims  |  |
| 6 | ASSY | LAB | Heralded single-photon source module with ten selectors (prism+angles, key catches, volleys, frequencies, vibration/sound, energy, magnetics, gravity, forced gravity) | single photons only by probabilistic heralding; gravity has no practical effect on photons |
| 7 | ASSY | LAB | Quantum-memory analog block (hold gates + extra latch) |  |
| 8 | ASSY | LAB | Sensing module (the sensors; d' and detect rate) |  |
| 9 | SVC | LAB | Quantum-control rack (classical control, readout, cold stage, link) |  |
| 10 | SVC | PROJ | Full quantum-support system (control + cold stage + source + memory analog) | no qubit, code or fridge exists in the words |

### TH: Thermal stack: TIM compound, bond-fill film, top spreader foil, base plate (diamond replacements), cooling loops, freezer-enhanced cooling, heat store

Source: group-1 report sections 4, 7, 8; materials M1-M6. Step 4b: AI combine tower/base/TIM knobs; heat-to-power and coated-channel add-ons.

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free public-level thermal guide and material data sheets (the materials only) |  |
| 2 | MAT | OK | TIM filler compound (U1; liquid-metal base, bond line tuned; diamond powder baseline) |  |
| 3 | MAT | OK | Bond-fill film (U2) and top spreader foil (U3, 40 mm / 0.5 mm) |  |
| 4 | COMP | OK | Base plate / spreader (U4, 100 mm; the-only: aluminium or copper-matched plates; a 5 mm diamond base plate is NOT buildable at that size and is not offered) | very large diamond plates are not buildable at this size (flag) |
| 5 | COMP | LAB | Cold plate with oval pins; heat-store module (latch-predicted PCM) |  |
| 6 | ASSY | OK | Loop coolant package (liquids and gases, 1 mm channel) with pump / MHD option |  |
| 7 | ASSY | OK | Freezer-style common refrigeration enhanced with the ideas (per climate) |  |
| 8 | ASSY | OK | Rack-level thermal stack (spreader + plate + loop + store + vented case) |  |
| 9 | SVC | OK | Site cooling plant (sea/lake/fjord, ice store, heat export) |  |
| 10 | ASSY | LAB | Space thermal stack: radiator panel with sunshade/OSR, 960 m2/MW at 45 C |  |

### SN: Light manipulation and sensing ideas 

Source: list; photon2_race. Step 4b: N2 lane interference; pulsing sims.

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free public-level explainer for each selector (what it does and does not do) |  |
| 2 | DOC | OK | Selector data sheets with worst/middle/best results |  |
| 3 | COMP | OK | Prism-and-angles element (turning faces at 45 deg) |  |
| 4 | COMP | LAB | Key-catch and volley filter elements |  |
| 5 | COMP | LAB | Frequency and energy selector elements |  |
| 6 | COMP | LAB | Vibration/sound (acousto-optic) and magnetics (Faraday) selectors |  |
| 7 | COMP | CONCEPT | Gravity / forced-gravity selector | no practical effect on photons; kept as a tested idea, not a product |
| 8 | ASSY | LAB | Combined selector stack (top-3 combos from the supermax pass) |  |
| 9 | ASSY | LAB | Sensing station using the stack |  |
| 10 | SVC | PROJ | Integrated light-manipulation platform |  |

### KL: Keys-locks-clocks, derating, reliability and compare ideas (cross-cutting IP)

Source: KEYS-LOCKS-CLOCKS, DERATING docs; sealed-25 groups. Step 4b: lock lane; verbal audit F-list.

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free public-level explainer: keys, locks, clocks and derating in plain words |  |
| 2 | DOC | OK | Derating tables (what to run below its limit, worst/middle/best) |  |
| 3 | IP | OK | Key/lock/clock rule set as licensable method |  |
| 4 | SW | OK | Reliability scrub/vote/decouple method kit |  |
| 5 | SW | OK | Compare-and-verify harness (the race method: worst case first, observer-learned order) | software side is Syldrun; see line SW |
| 6 | COMP | LAB | Reliability module for a package (hardware voter, master reference) |  |
| 7 | ASSY | LAB | Reliability package for a rack |  |
| 8 | SVC | OK | Reliability design service (NRE) |  |
| 9 | SVC | OK | Reliability plan for a site |  |
| 10 | IP | OK | Full reliability architecture licence (all of the above) |  |

### NL: Nature's libraries (plants, roots, fungi, helices; public knowledge, mapped to the parts)

Source: BIOMIMETIC-LIBRARIES-2026-11-18.md. Step 4b: covered by the inclusion pass (see SIM-COVERAGE).

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free plants/roots/fungi library (51 entries) and helix library (41 entries) as plain lists | nature's designs are prior art: not patentable/licensable as IP; sold only as data/mapping |
| 2 | DOC | OK | Mapping sheets: library entry to the part (heat, structure, fluid) |  |
| 3 | DOC | OK | Murray's-law tree manifold data pack (12-42x lower pressure drop) | published prior art; the data pack is the product |
| 4 | DOC | OK | Leaf-vein loop and other top-six mapping packs |  |
| 5 | SW | OK | Sim kit B1-B16 (16 sims at five size tiers) |  |
| 6 | SVC | OK | Design-service: apply library to a customer part |  |
| 7 | DOC | OK | Library subscription with updates |  |
| 8 | DOC | OK | Training pack |  |
| 9 | DOC | OK | Custom library for a field |  |
| 10 | DOC | OK | Full library plus sims plus service bundle |  |

### SW: Syldrun software stack (S1-S10: guide, test kits, tool, translator; unlocks run from main servers)

Source: swstack/tiers.py (the 9:18-10:46 AM answers; brief 6A/6C). Step 4b: software stack (10-software-code, 162 tests); Syldrun catalog.

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | S1: Starter hybrid + free pure version (guide); follows chip tier T1 Edge, cheapest | design rule: worldwide; price: free |
| 2 | DOC | OK | S2: Starter hybrid + free pure version (guide); follows chip tier T2 Workstation | design rule: worldwide; price: free |
| 3 | DOC | OK | S3: Starter hybrid + free pure version (guide); follows chip tier T3 Datacentre, cheapest | design rule: worldwide; price: free |
| 4 | SW | OK | S4: Middle hybrid 1 (test kit); follows chip tier Value T4, cheapest | design rule: US free; abroad free only if judged safe per product and country, else first paid tier abroad; price: free |
| 5 | SW | OK | S5: Middle hybrid 2 (test kit); follows chip tier Best T4, cheapest | design rule: paid, abroad allowed; price: paid |
| 6 | SW | OK | S6: Middle hybrid 3 (test kit); follows chip tier T3 Datacentre, best-in-slot | design rule: paid, abroad allowed; price: paid |
| 7 | SW | OK | S7: Middle hybrid 4 (test kit + tool); follows chip tier Value T4, best-in-slot | design rule: US only by default; allies/others only under special NDAs and contracts; price: paid |
| 8 | SW | OK | S8: Full new CUDA (tool + translator); follows chip tier Best T4, best-in-slot | design rule: US only by default; maybe allies/others under special NDAs and contracts; price: paid |
| 9 | SW | OK | S9: Full new CUDA (translator + tool); follows chip tier Military (generic) line | design rule: US only; price: paid |
| 10 | SW | OK | S10: Full new CUDA (translator + tool); follows chip tier Private line | design rule: US only; price: paid |

### MT: Materials library (M1 coolant, M2 heat store, M3 cover, M4 surface, M5 structural, M6 baseplate, M7 superconductor link) and every one of the materials

Source: work-race2 lib2.MAT (the materials, src H and S), models2 M1-M7. Step 4b: materials library; add-ons.

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free public-level data sheet per material (the materials only) |  |
| 2 | MAT | OK | Sample / test-coupon kit of one material |  |
| 3 | MAT | OK | Bulk supply of one cheap material (sourcing, not invention) |  |
| 4 | MAT | OK | Bulk supply of a costlier or specialty material |  |
| 5 | MAT | OK | Formulated blend / compound (the combos, e.g. TIM, PCM heat store, cover stacks) |  |
| 6 | COMP | OK | Engineered part from a material (plate, foil, film, panel) |  |
| 7 | ASSY | OK | Material system for an item (coolant package, cover stack, surface coating, structural kit) |  |
| 8 | ASSY | LAB | Superconductor link / cryogenic conductor system (M7) |  |
| 9 | IP | OK | Material-selection licence (the top-3 winners per item, worst/middle/best) |  |
| 10 | IP | OK | Full materials programme licence plus data subscription |  |

### P1: Self-propelled long-body service and care vehicle with interlocked deployable work bay (PPA-1)

Source: 02-patents/PPA-1-*.md; models2 PPA-1. Step 4b: covered by the inclusion pass (see SIM-COVERAGE).

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free public guide: bay states S0-S6 and interlock logic in plain words |  |
| 2 | DOC | OK | Interlock-channel data sheets and test cases |  |
| 3 | COMP | OK | Deployment controller (independent interlock channels, e-stop) |  |
| 4 | ASSY | OK | Deployable work bay module (expandable wall, stretcher path, door) |  |
| 5 | ASSY | OK | Robot-arm service bay kit |  |
| 6 | ASSY | OK | Care space kit (stretcher path, patient-access door, evacuation route) |  |
| 7 | ASSY | OK | Towed test body with the same bay and interlocks |  |
| 8 | ASSY | OK | Service vehicle (work bay + robot arm) |  |
| 9 | ASSY | OK | Care vehicle and combination vehicle (service bay + care space) |  |
| 10 | IP | OK | Fleet / programme licence |  |

### P2: Floating fibre-ice module with embedded buoyancy cells and thermosyphon cooling, foam-cored pontoon (PPA-2)

Source: 02-patents/PPA-2-*.md; models2 PPA-2. Step 4b: covered by the inclusion pass (see SIM-COVERAGE).

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free public guide: ice-module concept and monitoring in plain words |  |
| 2 | DOC | OK | Fibre-ice mix data sheet and cure schedule (public level) |  |
| 3 | COMP | OK | Buoyancy-cell grid kit |  |
| 4 | COMP | OK | Thermosyphon and insulation kit with backup chiller |  |
| 5 | COMP | OK | Monitoring and control loop (temperature sensors, strain gauges, controller) |  |
| 6 | COMP | OK | Warm-water pontoon (foam-cored cementitious) |  |
| 7 | ASSY | LAB | Floating module 100 |  |
| 8 | ASSY | LAB | Combined platform (modules + pontoons) |  |
| 9 | IP | LAB | Launch-and-cure yard method licence |  |
| 10 | IP | LAB | Fleet / programme licence |  |

### P3: Lightweight hull: laser-welded steel sandwich panels, steel-cement-steel shell, composite superstructure, foam-glass flood-limiting voids (PPA-3)

Source: 02-patents/PPA-3-*.md; models2 PPA-3. Step 4b: covered by the inclusion pass (see SIM-COVERAGE).

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free public guide: sandwich-panel hull ideas in plain words |  |
| 2 | DOC | OK | Panel data sheet (public level) |  |
| 3 | COMP | OK | Laser-welded sandwich panel (deck/bulkhead) |  |
| 4 | COMP | OK | Steel-cement-steel shell panel |  |
| 5 | COMP | OK | Foam-glass void block set |  |
| 6 | COMP | OK | Composite superstructure kit |  |
| 7 | ASSY | OK | Hull section (panels + shell + voids) |  |
| 8 | ASSY | OK | Full floating structure hull |  |
| 9 | IP | OK | Shipyard method licence (steps S1-S7) |  |
| 10 | IP | OK | Fleet / programme licence |  |

### P4: Co-located power island and modular compute campus with curtailable export tie, DC distribution, warm-water cooling, heat export (PPA-4)

Source: 02-patents/PPA-4-*.md; models2 PPA-4. Step 4b: covered by the inclusion pass (see SIM-COVERAGE).

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free public guide: power-plus-compute campus in plain words |  |
| 2 | DOC | OK | Curtailment-sequence data sheet and test cases |  |
| 3 | COMP | OK | Controller (curtailment steps S1-S5) |  |
| 4 | ASSY | OK | Closed cooling-loop kit (dry coolers, heat pumps, thermal store) |  |
| 5 | ASSY | OK | Factory-built compute block (power skid + cooling skid) |  |
| 6 | ASSY | OK | Power island module |  |
| 7 | SVC | OK | Campus (island + tie + blocks) |  |
| 8 | SVC | OK | Campus with fab co-location |  |
| 9 | IP | OK | Campus method licence |  |
| 10 | IP | OK | Fleet / programme licence |  |

### P5: Orbital solar compute blocks (dawn-dusk orbit) and rechargeable energy return packs (PPA-5)

Source: 02-patents/PPA-5-*.md; models2 PPA-5. Step 4b: covered by the inclusion pass (see SIM-COVERAGE).

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free public guide: orbital compute and return packs in plain words |  |
| 2 | DOC | OK | Thermal-path and data-path data sheets (public level) |  |
| 3 | COMP | OK | Radiator and solar-array kit |  |
| 4 | SW | OK | Ground scheduler and station software |  |
| 5 | COMP | OK | Return-pack (rechargeable energy pack) unit |  |
| 6 | ASSY | LAB | Compute rack for orbit |  |
| 7 | ASSY | LAB | Orbital compute block |  |
| 8 | ASSY | LAB | Block + return packs + charging port |  |
| 9 | IP | LAB | Return-pack cycle method licence (steps S1-S5) |  |
| 10 | IP | LAB | Constellation / programme licence |  |

### P6: Multi-fab industrial park: standard fab-shell kit, shared gas island, precast yard, power island (PPA-6)

Source: 02-patents/PPA-6-*.md; models2 PPA-6. Step 4b: covered by the inclusion pass (see SIM-COVERAGE).

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free public guide: fab park in plain words |  |
| 2 | DOC | OK | Fab-shell kit data sheet (public level) |  |
| 3 | COMP | OK | Shared specialty-gas island kit (helium recovery) |  |
| 4 | ASSY | OK | Power island with standard-rating transformers |  |
| 5 | ASSY | OK | Standard modular fab-shell kit |  |
| 6 | IP | OK | Precast yard method |  |
| 7 | IP | OK | Building method licence (steps S1-S6) |  |
| 8 | SVC | OK | One fab building (shell + gas + power) |  |
| 9 | SVC | OK | Multi-fab park |  |
| 10 | IP | OK | Park programme licence |  |

### XC: Cross-chip sharing and compensation (send to / take from other chips: workload, clock speed, power, heat/cooling, classical results)

Source:; xchip_race.py (brains, sensing, shadow pre-checks, linked holders, central store). Step 4b: covered by the inclusion pass (see SIM-COVERAGE).

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free public-level explainer: what can and cannot be shared between chips (no qubit-state copying; heat only along real thermal paths) | physics limits stated |
| 2 | DOC | OK | Compensation data sheets and sim results (worst/middle/best) per chip family |  |
| 3 | SW | OK | Sensing-only monitor: per-chip temperature, speed and error readout fed to the brains  |  |
| 4 | SW | OK | Workload send/take module (move work between chips, shadow pre-check on) |  |
| 5 | SW | OK | Clock and power sharing module (speed up/down inside each chip's own limit; shared rail headroom) |  |
| 6 | COMP | LAB | Heat/cooling sharing kit (shared coolant loop; moves heat only through the real path, pump power counted) | needs a real shared loop; 3-D CFD/thermal proof before sale as proven |
| 7 | SW | OK | Classical results and calibration sharing via the central store (qubit control chips: classical data only) |  |
| 8 | ASSY | LAB | Full multi-chip compensation system (all of the above, brains-controlled) |  |
| 9 | IP | OK | Compensation platform licence (method + software, all chip families) |  |
| 10 | IP | LAB | Programme licence: compensation across a whole rack, campus or constellation |  |

### CS: Combined AI stack packages (the memory feed, CPU and core, cross-chip send/take, Syldrun brains, cooling and routing together; modelled against public GPU/HBM stacks)

Source: COMBINE-AI-SI-2026-11-19.md; work-combine-2026-11-19 . Step 4b: AI combine winners (section 2).

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free public-level explainer: what a combined stack is and what the model does and does not show (no mechanisms) | modelled only; ingest multiple is an assumption |
| 2 | DOC | OK | Result sheets: combined stack vs the public baseline, worst / middle / best, per standard workload |  |
| 3 | SW | OK | Stack configurator: choose which of the pieces to combine and see the modelled result |  |
| 4 | SW | OK | Iso-bandwidth software package: cross-chip send/take + Syldrun brains + the CPU core on a customer's own racks (modelled +2% to +10% speed) |  |
| 5 | COMP | LAB | Memory-feed package at the same bandwidth: the optical memory line in place of HBM power (modelled tokens per joule gain) | needs lab proof; wall-power figures are the model values |
| 6 | ASSY | PROJ | Memory-feed package at 2x bandwidth ingest (what-if; depends on the compute dies accepting it) | projection: the ingest multiple is an assumption |
| 7 | ASSY | PROJ | Rack package: memory feed + routing + thermal compound + cooling loop + sharing + brains (2x ingest what-if) | projection |
| 8 | ASSY | PROJ | Rack package at 8x ingest (what-if) | projection; the largest modelled numbers rest on the ingest assumption |
| 9 | IP | LAB | Combined-stack licence (method + software + memory feed) |  |
| 10 | IP | PROJ | Programme licence: combined stacks across a whole rack, campus or constellation |  |

### LK: Lock stack (SWi): the lock (keys, locks, clocks, sealed zone) + constant shadow rerouting + interceptors + redundant filter layers + mazes to dead ends + quarantine, erase, scramble, falsify + staging of all inbound traffic in temp shadow clouds (inside the defended system only)

Source: C6-CARD-ANSWERS-2026-11-19.md part B; work-c6-2026-11-19/lock_battery.py . Step 4b: lock lane + Syldrun loop.

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free public-level explainer: how a moving-shadow lock works and what a test battery can and cannot show (no mechanism detail) | tests show held against what was tried, not perfection |
| 2 | DOC | OK | Test-battery result sheets: nine public attack classes, hold rate, detection, false positives, overhead, worst / middle / best | stand-in numbers [A] |
| 3 | SW | OK | Battery runner: the design against the nine public attack classes on the customer's own test bench |  |
| 4 | SW | OK | Redundant filter-layer module (1 to 3 layers; defence in depth) |  |
| 5 | SW | OK | Shadow reroute and decoy module (rate and decoy count set by the stack choice) |  |
| 6 | SW | OK | Interceptor set: block, absorb, bounce back (refuse and return only), scramble | no counter-attack on outside systems; counsel reviews the bounce-back wording |
| 7 | SW | LAB | Mazes to dead ends plus quarantine in encrypted storage with erase / scramble / falsify (handled only inside the defended system) | legit traffic wrongly mazed or quarantined is a measured cost; erase destroys wrongly quarantined legit data |
| 8 | SW | LAB | Full lock stack (balanced, max-hold or light configuration of the top three) | modelled only; needs a real red-team test |
| 9 | IP | LAB | Lock-stack licence (method) | Syldrun-found combinations need the pick or tweak for inventorship |
| 10 | IP | PROJ | Programme licence for the lock stack with red-team data subscription |  |

### CB: Ceramic bases (the ladder level 6: ceramic / LTCC / AlN hermetic base; Cu pillars; CTE matching)

Source: PRODUCT-LADDER.md level 6; work-final fm.py base knob; final report section 6. Step 4b: covered by the inclusion pass (see SIM-COVERAGE).

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free public-level guide: why a matched-expansion base matters, with the-only options |  |
| 2 | DOC | OK | Data sheets: AlN, Si3N4, SiC, alumina, Cu and Al base options with thermal resistance and expansion mismatch |  |
| 3 | COMP | OK | Ceramic base tile (AlN or Si3N4), plain |  |
| 4 | COMP | OK | LTCC or AlN hermetic base with vias |  |
| 5 | COMP | LAB | AlN base with Cu pillars (the-only fallback to the diamond-like film) |  |
| 6 | COMP | LAB | Matched-expansion base plate for a given die and package |  |
| 7 | ASSY | LAB | Base plus TIM system (the pastes), tested together |  |
| 8 | ASSY | LAB | Rack-level base and cold-plate kit |  |
| 9 | IP | LAB | Base selection and design licence (worst / middle / best, the picks) |  |
| 10 | IP | PROJ | Programme licence: ceramic bases across a build line |  |

### PK: Pykrete chip cooling (the pykrete and ice-composite used as a cold sink for chip packages)

Source: src/pykrete.txt, src/pykrete-v2.txt; fm.py pyk knob. Step 4b: covered by the inclusion pass (see SIM-COVERAGE).

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free public-level guide to ice-composite cold sinks for chips |  |
| 2 | DOC | OK | Data sheet: melt time, thermal swing, mass per kW |  |
| 3 | MAT | LAB | Test block of ice composite (lab) |  |
| 4 | COMP | LAB | Cold-sink module for one package |  |
| 5 | ASSY | LAB | Rack-level cold-sink tray with refreeze loop |  |
| 6 | ASSY | LAB | Cold-sink plus liquid loop hybrid |  |
| 7 | SVC | PROJ | Site ice store feeding racks (the ice module) |  |
| 8 | SW | LAB | Pykrete cooling control firmware (Syldrun-timed) |  |
| 9 | IP | LAB | Pykrete cooling method licence |  |
| 10 | IP | PROJ | Programme licence: ice-composite cooling plant |  |

### QS: Quantum parts in the AI stack (linked holders, secure quantum links, quantum timing, single-photon source, qubit support)

Source:; QUANTUM-PHOTONICS files; fm.py qp/ql knobs; AUDIT-MISSED section 3. Step 4b: covered by the inclusion pass (see SIM-COVERAGE).

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Free public-level guide: what quantum parts do in an AI stack |  |
| 2 | DOC | OK | Result sheets: link success gain, timing, energy cost, worst / middle / best |  |
| 3 | SW | OK | Classical readout and calibration software for quantum parts |  |
| 4 | COMP | LAB | Linked-holder module (the linked holders) |  |
| 5 | COMP | LAB | Secure quantum link module for racks |  |
| 6 | COMP | LAB | Quantum timing module (Qtime) |  |
| 7 | COMP | LAB | Single-photon source module |  |
| 8 | ASSY | LAB | Rack-level quantum-secured fabric |  |
| 9 | IP | LAB | Quantum-parts selection licence |  |
| 10 | IP | PROJ | Programme licence: quantum-secured AI fabric |  |

## 2. AI-stack and all-16-invention performance ladders (step 4b stacked add-on loop)

Rungs: lite = flow-only; budget = staged levels only; good = every add-on on; better = best subset; best = best subset (exhaustive check agrees); max = best subset + self-run share. Metric: cut in outside energy (%), worst / middle / best. Refresh after rounds 12-13 of the combine.

| Invention | lite (flow-only) | budget (staged) | good (all on) | better (best subset) | best (exhaustive) | max adds self-run share |
|---|---|---|---|---|---|---|
| AI-stack combine flagship | 31.0% / 33.9% / 37.5% | 33.8% / 45.4% / 57.0% | 33.2% / 53.1% / 66.2% | 38.6% / 56.0% / 69.5% | 38.6% / 56.0% / 69.5% | 2.6% / 9.2% / 16.9% |
| Syldrun / security side | 20.9% / 23.6% / 26.9% | 24.2% / 38.6% / 51.5% | 22.1% / 43.6% / 57.7% | 28.5% / 47.3% / 62.4% | 28.5% / 47.3% / 62.4% | 1.4% / 5.3% / 10.7% |
| CPU | 23.7% / 28.7% / 34.1% | 26.3% / 39.5% / 52.1% | 25.7% / 47.6% / 62.1% | 31.8% / 50.9% / 65.9% | 31.8% / 50.9% / 65.9% | 2.3% / 7.8% / 14.4% |
| GPU | 30.9% / 34.1% / 38.0% | 33.6% / 45.3% / 57.2% | 32.7% / 52.8% / 65.9% | 38.4% / 55.8% / 69.4% | 38.4% / 55.8% / 69.4% | 2.9% / 10.2% / 18.6% |
| HBM | 21.0% / 24.0% / 27.6% | 26.5% / 47.7% / 64.9% | 26.0% / 55.1% / 72.1% | 31.9% / 57.8% / 75.0% | 31.9% / 57.8% / 75.0% | 1.5% / 5.8% / 11.5% |
| optical memory | 20.5% / 25.7% / 31.2% | 26.8% / 53.5% / 73.6% | 27.5% / 61.9% / 80.4% | 33.2% / 64.5% / 82.3% | 33.2% / 64.5% / 82.3% | 2.1% / 9.8% / 18.5% |
| racks | 35.8% / 33.4% / 31.8% | 39.0% / 45.5% / 52.5% | 37.7% / 53.0% / 62.9% | 42.7% / 54.5% / 64.6% | 42.7% / 54.5% / 64.6% | 1.6% / 5.5% / 11.0% |
| cooling | 21.4% / 28.4% / 38.3% | 26.5% / 41.1% / 58.8% | 23.9% / 57.3% / 73.0% | 34.6% / 58.6% / 74.7% | 34.6% / 58.6% / 74.7% | 4.0% / 14.6% / 28.9% |
| materials | 6.2% / 13.4% / 12.9% | 12.2% / 25.9% / 33.7% | 17.4% / 38.7% / 53.2% | 18.1% / 39.9% / 55.0% | 18.1% / 39.9% / 55.0% | 2.4% / 10.0% / 10.0% |
| qubits | 23.8% / 29.3% / 35.2% | 34.3% / 51.1% / 64.7% | 36.7% / 56.6% / 71.0% | 37.9% / 57.1% / 71.4% | 37.9% / 57.1% / 71.4% | 7.4% / 16.2% / 25.7% |
| PPA-1 Starhitch/Lifehaven tow | 23.0% / 32.4% / 45.7% | 25.7% / 38.0% / 54.0% | 25.6% / 43.0% / 59.8% | 29.2% / 44.8% / 61.7% | 29.2% / 44.8% / 61.7% | 4.0% / 14.1% / 29.9% |
| PPA-2 Pykrete-X ice module | 20.4% / 25.2% / 31.4% | 29.5% / 42.8% / 56.2% | 31.4% / 48.1% / 62.0% | 32.8% / 48.6% / 62.8% | 32.8% / 48.6% / 62.8% | 6.2% / 14.0% / 23.2% |
| PPA-3 hull | 8.6% / 25.0% / 25.4% | 14.5% / 35.1% / 40.8% | 17.2% / 39.9% / 52.3% | 17.8% / 40.3% / 52.8% | 17.8% / 40.3% / 52.8% | 4.9% / 22.1% / 23.0% |
| PPA-4 Wellspring campus | 36.3% / 35.4% / 36.0% | 39.5% / 45.6% / 53.6% | 38.1% / 50.9% / 61.0% | 42.6% / 52.7% / 62.9% | 42.6% / 52.7% / 62.9% | 2.4% / 8.3% / 16.6% |
| PPA-5 Sunreach orbital | 16.3% / 19.9% / 24.6% | 25.6% / 42.1% / 59.0% | 23.4% / 45.8% / 61.5% | 29.2% / 48.2% / 63.7% | 29.2% / 48.2% / 63.7% | 2.0% / 8.4% / 16.1% |
| PPA-6 Swiftforge fab | 32.4% / 40.7% / 49.9% | 35.1% / 46.7% / 58.6% | 35.1% / 52.7% / 66.8% | 39.1% / 54.9% / 69.2% | 39.1% / 54.9% / 69.2% | 4.6% / 18.9% / 34.0% |

## 3. Rocket combustion chamber (s4b_rocket_chamber) - ladders by priority

Public best vs the best (with public parts). Net vacuum Isp gain (s) / relative life (x, capped at 10 in the score) / mass factor / wall margin. Patent-or-secret choice for the coated-channel recipe is for counsel. Gov-flagged items stay in the private catalogs.

| Case | Priority | Public best | The best | Verdict |
|---|---|---|---|---|
| worst | more push | 6.4 s / x1.0 / x0.80 / 55 K | 7.3 s / x1.2 / x0.77 / 119 K | BEATS |
| worst | many flights | 0.2 s / x2.3 / x0.95 / 289 K | 0.2 s / x3.2 / x0.95 / 370 K | BEATS |
| worst | light weight | 3.1 s / x1.7 / x0.77 / 248 K | 3.1 s / x2.4 / x0.52 / 336 K | BEATS |
| mid | more push | 6.4 s / x2.0 / x0.77 / 318 K | 7.3 s / x5.7 / x0.77 / 323 K | BEATS |
| mid | many flights | 0.3 s / x3.6 / x0.90 / 401 K | 0.3 s / x25.2 / x0.90 / 649 K | BEATS |
| mid | light weight | 4.7 s / x2.5 / x0.77 / 371 K | 4.7 s / x17.2 / x0.52 / 638 K | BEATS |
| best | more push | 6.8 s / x2.5 / x0.77 / 409 K | 7.3 s / x15.7 / x0.77 / 650 K | BEATS |
| best | many flights | 1.4 s / x5.8 / x0.90 / 501 K | 1.4 s / x148.4 / x0.90 / 785 K | BEATS |
| best | light weight | 5.7 s / x3.8 / x0.77 / 485 K | 5.7 s / x96.2 / x0.52 / 781 K | BEATS |

## 4. Mass-limited counter agents (s4b_counter) - ladders by agent mass budget

Best practical agent per budget (not propellant-drawn, not hazardous): hole-rate factor (lower is better) at the middle case. Rung = budget size.

| Location | Rung | Budget | Best practical (middle case) |
|---|---|---|---|
| heat shield | lite | 100 kg | carbon dioxide gas (sensor-triggered burst), hole-rate x0.49, warp x0.67, 25.0 kg |
| heat shield | budget | 500 kg | carbon dioxide gas (sensor-triggered burst), hole-rate x0.49, warp x0.67, 125.0 kg |
| heat shield | good | 2000 kg | carbon dioxide gas (sensor-triggered burst), hole-rate x0.49, warp x0.67, 500.0 kg |
| heat shield | better | 8000 kg | ablative microballoon powd (sensor-triggered contr), hole-rate x0.35, warp x0.68, 8000.0 kg |
| heat shield | best | 8000 kg | ablative microballoon powd (sensor-triggered contr), hole-rate x0.35, warp x0.68, 8000.0 kg |
| heat shield | max | 20000 kg | ablative microballoon powd (open-loop pulses 1000 ), hole-rate x0.06, warp x0.72, 20000.0 kg |
| throat | lite | 0.5 kg | carbon dioxide gas (sensor-triggered burst), hole-rate x0.23, warp x0.87, 0.1 kg |
| throat | budget | 2 kg | carbon dioxide gas (sensor-triggered burst), hole-rate x0.23, warp x0.87, 0.5 kg |
| throat | good | 10 kg | carbon dioxide gas (sensor-triggered burst), hole-rate x0.23, warp x0.87, 2.5 kg |
| throat | better | 50 kg | carbon dioxide gas (sensor-triggered burst), hole-rate x0.23, warp x0.87, 12.5 kg |
| throat | best | 50 kg | carbon dioxide gas (sensor-triggered burst), hole-rate x0.23, warp x0.87, 12.5 kg |
| throat | max | 200 kg | ablative microballoon powd (open-loop pulses 1000 ), hole-rate x0.14, warp x0.90, 200.0 kg |
| nozzle skirt | lite | 20 kg | carbon dioxide gas (sensor-triggered burst), hole-rate x0.46, warp x0.90, 5.0 kg |
| nozzle skirt | budget | 100 kg | carbon dioxide gas (sensor-triggered burst), hole-rate x0.46, warp x0.90, 25.0 kg |
| nozzle skirt | good | 500 kg | carbon dioxide gas (sensor-triggered burst), hole-rate x0.46, warp x0.90, 125.0 kg |
| nozzle skirt | better | 500 kg | carbon dioxide gas (sensor-triggered burst), hole-rate x0.46, warp x0.90, 125.0 kg |
| nozzle skirt | best | 500 kg | carbon dioxide gas (sensor-triggered burst), hole-rate x0.46, warp x0.90, 125.0 kg |
| nozzle skirt | max | 2000 kg | ablative microballoon powd (sensor-triggered contr), hole-rate x0.44, warp x0.90, 2000.0 kg |

## 5. Other step-4b results as offerings (patent candidates; numbers in the RESULTS files)

| Line | Rungs (lite to max) | Where the numbers are |
|---|---|---|
| Vehicle shapes / spin / shed jacket / throat modules | public-practice baseline -> the combination (tree/vein channels, BAs spreader, umbrella + bullet bodies, extendable fins, disposable shed jacket) | ck/vehicle_results.json, spin_results.json, shed_results.json, rocket_results.json; RESULTS-STEP4B-* |
| Lane count / TwinPath bits / linked latches | N1-N3: single lane up to 64, 0/1 split with flip, single / pair / triple latches | ck/inclusion_adds.json (35 tests) |

## 6. Pointers
- Syldrun: `TIER-CATALOG-SYLDRUN-2026-11-20.md` (its own catalog).
- Nuclear: `06-nuclear/nuclear-private` (private, separate).
- Trade secrets: `04-trade-secrets/trade-secrets-private` (private).
- Deal types on every line: sell | license (per unit / per year / royalty) | rent | contract (build or service).

## 5. Ease-of-making tiers, build-speed tiers and the laptop / edge class (the #0918, #0785; added by the  AI audit)

| Ease tier | Examples | Build speed |
|---|---|---|
| Easiest | flat or cylindrical spreaders, plain channels, standard heat store, rate / identity layers in software | fastest to build; every rung from lite |
| Middle | helix and honeycomb channels, coated channels, prism links, stacked modules with plain joints, observer learning | weeks to months of tooling |
| Hardest | tree / vein / root networks, pinecone-scale shells, nature-shape stacked ship with detachable modules, BAs growth at scale (private), full lock stack plus worlds | slowest; needs the most validation |
Difficulty ranking is a rubric (A), not a measurement. Speed tiers: fastest to build = the easiest tier at the lite / budget rungs; cheapest = lite; max = hardest tier at the max rung. Laptop / edge class (the #0785: smaller stacks and fewer HBM + GPU + towers): the lite and budget rungs of each hardware line, defined as one base, 2 to 4 HBM stacks and one GPU die (A, a labelled definition, the to change).

## 4. Cross-application: shapes on every part, mass-trade knob, quantum, all-vs-all (to)

Shape sweep, 21 shapes x rigid/non-rigid x 23 public parts (rocket, AI stack, ALL quantum parts, BAs vessel): curved beats sharp-angled in 56 of 69 part-case cells; angled/triangulated wins on frames, shielding stacks and nested frames (stiffness per mass). Full tables: `CROSS-APPLICATION-WRITEUP-2026-11-20.md`. It is a screen on tabulated attributes (A), not a physics loop.

| Mission | keep as savings / payload / reinforcement (mid) | protection |
|---|---|---|
| LEO cargo | 0% / 80% / 20% | 77% |
| crewed long mission (food, safety) | 0% / 70% / 30% | 89% |
| reusable, return-heavy | 0% / 60% / 40% | 95% |
| tanker / lunar / Mars (fuel) | 0% / 80% / 20% | 77% |

All-vs-all: 65 items x 45 targets, both ways. Plausible public cross-domain pairings (screen, worst/mid/best):

Private-catalog pairings: a private-catalog pairing improved heat/cost targets, see private file (count 8 plausible).

## 7. Learning layer applied to all inventions (-)

See `OBSERVER-COUNT-AND-LEARNING-ALL-2026-11-20.md`: the learning layer helps where there is something to tune (thermal control, routing, calibration, process yield) and is honestly 'not meaningful' elsewhere.

## 8. Stacked nature-shape ship 

Good figure = payload gain over the stainless-cylinder baseline at the same mass (capped at 100% for display). Public basics: modular/detachable spacecraft and stacked stages. The: the stacked nature-shape design and its joining. Saved mass as a trade knob (keep / payload / local reinforcement): see CROSS-APPLICATION write-up.

| Rung | Option | Payload gain w / m / b |
|---|---|---|
| lite | single hull: stainless cylinder, belly first (baseline) | 0% / 0% / 0% |
| good | single hull: best single nature shape | 15% / 15% / 15% |
| best | stacked egg / pinecone / nature-shape modular ship (design) | 9% / 11% / 12% |

## 9. Compute power as a dynamic knob 

Same results as in the Syldrun catalog; applies to all the AI hardware and brains.

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| lite | P0 fixed split (speed-heavy 70/10/20) | 15% / 19% / 26% |
| budget | P1 fixed split (security-heavy 40/10/50) | 32% / 38% / 47% |
| good | P2 dynamic reallocation | 37% / 47% / 52% |
| better | P3 dynamic + boost/slow-down | 38% / 51% / 55% |
| best | P4 P3 + surge guard (corroborate, credits, cool-down, jitter) | 37% / 50% / 54% |
| max | P5 P4 + learned anticipation (pre-surge) | 37% / 51% / 61% |

## 10. Open-problem additions (-): public open problems, the coupling tested

These are NOT the inventions; the open problem is public. Only the specific coupling to the existing inventions is tested (see `OPEN-PROBLEM-ADDITIONS-2026-11-20.md`). Good figure before (best public) -> after (the coupling), worst / mid / best; definitions per item. Grades for these are capped at 5.

| ID | Open problem + the coupling | Good before -> after (w / m / b) | Verdict |
|---|---|---|---|
| A1 | Swarm collusion tell-tale tied to containment (Syldrun, over-3 rule) | 0.00->0.01 / 0.06->0.88 / 0.44->1.00 | WORTH IT |
| A2 | Decoy realism vs evaluation awareness (mirror-houses, phantoms, rainbow decoy) | 0.39->0.66 / 0.55->0.80 / 0.72->0.88 | WORTH IT |
| A4 | Self-hardening sandbox: layered endless adapts to escape attempts | -0.00->0.98 / 0.98->0.99 / 0.99->0.99 | WORTH IT (worst case) |
| A5 | Hardware egress throttle on model weights in the memory/optical path + separate update channel | 0.00->0.32 / 0.67->0.82 / 0.90->0.97 | WORTH IT |
| B1 | QEC decode deadline: optical change-only syndrome path (TwinPath / pulsed) | 0.39->0.67 / 0.85->0.96 / 0.98->1.00 | WORTH IT |
| B2 | Cryo control wiring: photonic link + pulsed + the insulation | 0.62->0.68 / 0.70->0.76 / 0.77->0.83 | WORTH IT |
| B3 | Radiation-adaptive redundancy for Sunreach compute packs + the shielding | 0.51->0.77 / 0.91->0.94 / 0.98->0.98 | WORTH IT (worst case) |
| B5 | Analog in-memory drift: optical (HoldGate) reference | 0.78->0.85 / 0.86->0.91 / 0.92->0.94 | WORTH IT (worst case) |
| C1 | Optical phase-change memory scaling: prism WDM + TwinPath + HoldGate + pulsed | 0.47->0.75 / 0.77->0.94 / 1.03->1.07 | WORTH IT |
| D1 | Fibre-reinforced ice creep with active cooling + the insulation (Pykrete-X) | 0.00->0.00 / 0.03->0.11 / 0.24->0.50 | WORTH IT |
| D2 | Self-healing heat-shield coating + built-in sensing | 0.55->0.87 / 0.70->0.96 / 0.80->0.99 | WORTH IT |
| E1 | Tumbling debris capture: magnet/eddy detumble then compliant grip (Starhitch) | 0.82->0.91 / 0.93->0.95 / 0.97->0.97 | WORTH IT (worst case) |
| E2 | In-shield post-flight damage sensing (fibre grid + acoustic + learning) | 0.75->0.88 / 0.75->0.93 / 0.75->0.96 | WORTH IT |
| E3 | Zero boil-off cryo storage with the insulation + vapour cooling | 0.68->0.82 / 0.83->0.90 / 0.93->0.95 | WORTH IT |
| E4 | Ice / fibre radiation wall with structural credit (Pykrete-X / Lifehaven) | 0.15->0.21 / 0.27->0.32 / 0.38->0.44 | WORTH IT |
| E5 | Ice-regolith composite for shadowed regions (Swiftforge / Pykrete-X) | 0.31->0.39 / 0.59->0.75 / 0.95->0.96 | WORTH IT |
| E6 | Momentum-exchange tether catch window + embedded health sensing (Starhitch) | 0.90->0.94 / 0.97->0.99 / 0.99->1.00 | SMALL GAIN |
| F2 | Beamed power with compute as the dispatchable sink (Sunreach / Wellspring) | 0.64->0.64 / 0.71->0.81 / 0.80->0.92 | WORTH IT |
| F3 | Data-centre waste heat + seasonal ice / pykrete store (Wellspring) | 0.35->0.42 / 0.54->0.61 / 0.73->0.81 | WORTH IT |

Flagged and kept OUT of the fileable-additions set (prior-art cautions only, not graded): A3 AI-agent traps / honeypots (general concept): Radware US 12,688,284 B2 overlaps the basic endless-core / trap concept: counsel must compare Syldrun filings before filing. Not in the fileable-additions set.; A6 On-chip compute governance / accelerator killswitch: NXP US 12,694,079 B2 (disable accelerator on failed watermark check); flexHEG open design is prior art. Not in the fileable set.; B4 Co-packaged optics laser reliability: Heavily patented (TSMC, Intel, Huawei, Cisco, Broadcom, Ayar Labs...). Prior-art caution only.; C2 HBM 12-16-high stack cooling: Crowded (Micron, SK hynix, Samsung). Prior-art caution only.; F4 Water from air with MOFs / waste heat: Core occupied (WaHa / UC Berkeley MOF families, US 12,343,672 B2). Prior-art caution only.

## Languages, scripts, computer / machine codes, animal signals 

Public representations used as knobs, not inventions. Helped: character-limited channels and short IDs (CJK / Hangul), alarm signalling (few symbols + repeats), puzzle / maze / goal-chase variety. Did not help: storage, bandwidth, compression, security by obscure script (0 bits against an attacker who knows the scheme), mirror-house realism (out-of-place scripts look fake). Details: `LANGUAGES-SCRIPTS-ANIMAL-SIGNALS-KNOBS-2026-11-20.md`.

## Free religious texts 

Public-domain texts only. Helped: puzzle / riddle / goal-chase variety (small) and dictionary compression of similar text. Did not help: mirror-house realism (a simple attacker spots them, AUC about 1.0), compression of system data, security. Details: `RELIGIOUS-TEXTS-KNOB-2026-11-20.md`.

## Pockets of air / gas / fluid and the substance sweep 

Winners: water for cooling, film injection, mass and heat storage; vacuum (or xenon / krypton) for insulation; self-pressurising liquids (ammonia, propane, CO2) for released-mass thrust; hydrogen / helium for buoyancy. Plain air rarely wins. 4-16 separate pockets (or check-valved) give damage tolerance. Details: `POCKETS-AND-SUBSTANCES-2026-11-20.md`.

Vent-to-vacuum part cooling through the existing vents : helps by avoiding a separate hole and aiming the small vapour thrust usefully; costs 1-7 C at the part and needs a check valve during ascent. Extendable vents add nothing for flow (choked).

Vacuum-flash / outlet / packing / nozzle family applied to all inventions (-): direct rounded holes are the default for cooling numbers (cooler than vents in the matched compare). A tiny full-sphere movable nozzle can improve those numbers when a hot-spot or a pointing job is real. Lighter compressed gases do not carry more mass in less volume. Details: `POCKETS-APPLY-ALL-2026-11-20.md`. The private nuclear run of the same family stays in nuclear-private/.



### EN: Enclosure / outer case family (added 20 Nov 2026,  sweep)

Source: ENCLOSURE-SWEEP-2026-11-20.md. Models, not proof. Overlap flagged with OM-B02 vented case and TH-B08 / TH-B10. Nothing graded 9-10 (deliberate cap).

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Enclosure / case guide: sizes, shapes, atmospheres, climates (stand-in model) | a plain box is PUBLIC practice; the combinations are the |
| 2 | COMP | OK | Compact / tight compute case, vented or forced-air, fins optional (egg, shell, box, golden-ratio box) | OVERLAP: vented case (9), TH-B08 |
| 3 | COMP | LAB | Case with default direct-hole flash cooling and tiny full-sphere aimable nozzles | open-loop is a mass tradeoff; closed loop needs condenser area |
| 4 | ASSY | OK | Facility liquid / the loop-coolant hooked case (tight egg or shell; practical continuous ground default) | mid HBM about 63 C with BAs, 66 C without (A); OVERLAP TH-B06/B08 |
| 5 | ASSY | LAB | Nature-shape and vehicle-nose cases applied to compute, all size steps | egg/shell often win the tight-fit score (A) |
| 6 | ASSY | LAB | Space enclosure: closed pumped loop into a radiator | not a ground CDU; open dump is a mass tradeoff; OVERLAP TH-B10 |

A modeled better-boron crystal TARGET was also added under materials (MT-B11, status PROJ): unproven pointer only; making/growth method is not in this catalog.


### CX: Crush-the-2.8 optical memory link family (added 20 Nov 2026,  /  max step 4)

Source: CRUSH-2.8TBS-MAX-STEP4-SWEEP-2026-11-20.md and CRUSH-2.8TBS-ANALYSIS-2026-11-20.md. Models, not proof. Nothing graded 9-10 (deliberate cap).

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Optical memory-link guide: lanes x rate x WDM needed to beat PUBLIC HBM4 2.8 TB/s (stand-in model) | guide / documentation, no performance claim |
| 2 | SW | OK | Sim-only optical link planner (all rates, WDM counts, edges, vertical and the pillar shapes, die sizes) | software planning tool on stand-in models; capped |
| 3 | ASSY | PROJ | Best-case optical package-to-memory link with the optical store, ~5.0 TB/s (~1.8x HBM4), feed-limited | best-case model only; needs <=0.97 pJ/bit and a store feeding >2.8 TB/s; paper-only |
| 4 | ASSY | PROJ | ~2x target link (5.6+ TB/s) via optical links to standard DRAM dies (PUBLIC-direction route; only the combination is the) | public research direction; overlap flagged; capped |
| 5 | ASSY | PROJ | Mid-case >2.8 TB/s link plan: the optical store + pillar light-in + wide-and-slow no-SerDes lanes + lower store energy (paper) | model only; mid ~5.0 TB/s needs >=4 levers together and a bigger link budget; store energy/feed is the gate; capped |

### AT: All the things applied (added 20 Nov 2026,  /  max step 4)

Source: ALL-the-THINGS-MAX-STEP4-2026-11-20.md. Models, not proof. Nothing graded 9-10 (deliberate cap). P2 = the ~2500 W/m-K target (intended reading); the PPA-2 cold store is a secondary note only. optional design options C1-C5 are not catalog items.

| Band | Kind | Status | What is offered | Note |
|---|---|---|---|---|
| 1 | DOC | OK | Prism home-test guide: TIR on/off (45-90-45 prism, air vs water / the TS-M01 behind the back face) + colour split (60-deg prism, phone white light + slit, ~2 m) | guide / documentation, no performance claim; shows ideas, not data rates |
| 2 | SW | OK | Free sim pack: ray optics (Snell, Fresnel, dispersion), full chip thermal stack, cold-store balance, pocket burst / recharge | software on stand-in models; capped |
| 3 | ASSY | PROJ (A) | P2 max: ~2500 W/m-K target slot in the maxed chip stack (the holes + aimable nozzles, indium / liquid-metal TIM, diamond); mid 13-29 C cooler, target adds 0.3-0.6 C best case only | model only; the 2500 crystal is unproven and low-leverage in a chip; cooling + TIM carry the gain; capped |
| 4 | ASSY | PROJ (A) | Pocket store-up / speed-burst link module (the concept): mid ~7.5 TB/s for ~2.8 min per 40 g pocket, sustained stays 5.0 TB/s | model only; burst-only gain, cycle average capped by cooling; lab-only for real pocket cycling; capped |
| 5 | SVC | PROJ (A) | All-AI application pack: memory-bound LLM x0.44/x1.79/x3.0 tokens/s, outside energy -33/-53/-66%, rack and power-electronics cooler, edge bursts, kill / dead-man / duress | model only; robot and switch rows are assumed placeholders; overlap with public co-packaged optics flagged; capped |

Message ID: 

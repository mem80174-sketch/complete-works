# What project’s methods can improve — master list (PRIVATE, living)

CONFIDENTIAL — the project. Opened 16 Nov 2026, America/Los_Angeles (PT). **Updated 16 Nov 2026 PT** to a ranked **top 50** uses, with staged embodiment paragraphs in `EMBODIMENT-USES.md`. **Final recheck, 16 Nov 2026 evening PT:** the 5:11 PM decisions folded in, base-v6 pointers added, chart notes corrected (see `../FINAL-RECHECK-2026-11-16.md`).

**Not legal, patent, tax or investment advice. Nothing has been filed, sent, shared or paid for.**
No existing patent draft was edited in this pass. This folder is staging for a later fold-in. Backup of the previous (top-10) list: `backups/MASTER-IMPROVE-LIST.pre-top50-20261116-1702.md`.

project’s request (pt509u, then pt520u, verbatim): required a list of existing things the methods, ideas, concepts and material combos can improve, “,” and then: *“.”* the owner also asked to *“always list each use explicitly.”* Scope includes consumer, transport, energy, industrial, medical, space and defense (military kept general), not just computing. **Ranked by money potential** (estimated licensing or sale upside, not raw market size).

This is a **living list**. Add rows when a new method or existing product is identified (see §7). The in-progress base / board / tray / rack study (`../prism-concept/base-v6/`) should be folded in when it lands. A related, narrower licensing rundown already exists at `../reactor-and-portfolio/PORTFOLIO-RUNDOWN.md` (not edited).

**Excluded:** NP-7 (window-vented renter battery charging chest) is not the idea. The scripture app and the film stay paused and are not listed.

---

## the DECISIONS (answered 16 Nov 2026,  on card; verbatim in `project-DECISIONS.md`), folded in at the final recheck

1. **[card@1609], with no named platforms or weapons. These go in the **separate** military application only (use 32, plus the military forms of uses 48 and 49).
2. **Orbital:** [card@1609] (use 50, NP-5).
3. **Consumer:** [logB-4157] (uses 29, 38 and 39, plus the below-the-cut wearables, set-top boxes / streaming sticks / home gateways, home routers / Wi-Fi access points, and digital signage / monitors).
4. **Reactor:** [logB-4148]. Advanced-reactor subsystems leave the harsh-environment provisional; conventional plants, grids, pipelines and battery telemetry stay in it.

---

## 0. How to read this

- **Whose idea is what.** Section 1 lists only project’s conceptions, with the date or source. Anything added by project-tooling is marked **(implementation option)**. Do not treat options as the inventions.
- **Each use is listed explicitly** (50 ranked uses). A short generic embodiment paragraph for each is in `EMBODIMENT-USES.md`, with a target filing.
- **Benefit figures** are engineering estimates from existing studies, or qualitative where no sim was run. None is a measured lab result. Unproven until a demo exists. Do not move a number from one row (for example the 101 TB/s memory figure) onto a different product.
- **Market sizes** are public figures opened on 16 Nov 2026 PT. Sources often disagree; conflicts are noted. A large market is not a valuable patent.
- **Money potential** is an estimate of *the* licensing or sale upside if the method works and is adopted — not the product’s total market.
- **Prior-art risk** is from a quick web / already-opened search only, not a freedom-to-operate opinion. “Not found” ≠ “does not exist.” Several lower rows were not given a new dedicated search in this pass.
- **Scores (estimates, 1–5):** Money potential (primary rank) × Ease of reaching a buyer / showing a demo × Claim strength. Composite = M × E × C (max 125). The 50 are sorted by **money potential**, with fit used only as a tie-break. Within the same money score, a stronger composite or a closer fit is listed first.
- **Filing (cheap-first):** fold into an unfiled draft where the matter already belongs; otherwise a new **$65** micro-entity provisional. Micro-entity caps count non-provisionals, not provisionals (`37 CFR 1.29`). Counsel should confirm.

---

## 1. Inventory of project’s methods, concepts and material combos

Credit only these as the. Working names (TwinPath, HoldGate, etc.) are labels; patent text should stay in plain technical words so brand names can change later.

### 1.1 Optical memory and interconnect (prism family)

| Method | What it is (the conception) | Source |
|---|---|---|
| **Prism / light instead of data wires** | Replace the ~1,000–2,000 vertical data wires in a stacked memory with light on a free-space path through per-layer angled prisms. LED preferred over laser in the original idea (later engineering note: LED is a poor fit for per-layer colours). | IDEA-PRISM, 12 Nov 2026; “The idea (project’s)” |
| **TwinPath (value-dependent short/long paths)** | Default / unfocused light = 0; light focused through prism angles = 1. The more-common bit takes the short path. | The words, 12 Nov 2026; flip added |
| **HoldGate (hold until the value changes)** | Latching storage that holds 0/1 until changed (not refreshed), so emitters need not fire continuously. First as side-of-stack storage, then placed on the **top** layers, with the light source at the **base**. | 12 Nov 2026; |
| **Latch as deskew** | Keep unequal short/long paths, and use the top latch so bits arrive, hold, and are read out together on a clock edge. | The words, 12 Nov 2026 |
| **Latch-driven laser gating / fire-on-change** | Pulse or gate the laser with the top latch so light is emitted only on 0/1 transitions. Cuts laser power and wear; little effect on in-stack DRAM heat. | The words, 13 Nov 2026 12:16–; §23.15 |
| **Colour per layer** | Each memory layer is assigned its own wavelength; that layer’s prism selects its colour and passes others. Claimed only in combination (per-layer taps are known, e.g. Samsung US9449653B2). | The words, 12 Nov 2026 |
| **Bounce / flip** | If the long path does not delay enough, bounce it more. Flip 0s and 1s so the common bit takes the short path. Or bounce the shorter path to close the timing gap. | The words, 12 Nov 2026 6:53, 7:10 and |
| **Shaft-to-edge / mid-elevator route** | A third of the way up, switch from a mid elevator to edge paths, for cooling and cost. Also: a faster-firing source on the short paths. | The words, 12 Nov 2026 |

**Simulated benefits already on file (estimates, not measured):**  
- Memory: Gen-1 buildable-today Private **101 TB/s** vs **32 TB/s** for 8× HBM4E (`ceiling-v4`).  
- GPU (base case): about **25.8%** less GPU power at the same work; T3 Gen-1 package about **304 TB/s**, ~**16×** Rubin (`gpu-v5`).  
- Gating, bursty traffic, Premium: package power falls about **23–25%** (Gen-1) / **49–51%** (Gen-2) at 10% activity; about **12%** / **24–25%** at 50%; ~0% at 100%. Random traffic ~0–1.6% (`§23.15`).  
- Rack: predictive coolant/VR from the latch signal, margin 15→10%, about **+6.4% TB/s**; latch-coordinated gating about **+8.6% TB/s per rack kW**; comb-laser shelf about **−23%** package power (`ceiling-v4`, estimates).
- **Fresh sim pass (16 Nov 2026, ~9 PM PT; `../fresh-sim-2026-11-16/FRESH-SIM-REPORT.md`):** the figures above were rerun. Memory 101 TB/s and GPU 25.8 % / 304 TB/s are unchanged. Gen-2 Best T4 package **13,624 → 14,730 TB/s** (+8.1 %); combination tiers Gen-2 **45.6 / 72.3 / 93.3 TB/s per kW** (was 45.4 / 72.2 / 91.7); yields **87.8 % / 63.8 %** (was 87.8 / 62.6). All ×NVL72 figures now use ONE reference: **Vera Rubin NVL72, 1,400 TB/s at 227 kW MaxP = 6.17 TB/s per kW** (NVIDIA datasheet). New CPU sim (use 8) added. Estimates, not measurements.

### 1.2 The other inventions (NP-1 to NP-6)

| # | Invention | The core methods / combos |
|---|---|---|
| **NP-1** Starhitch / Lifehaven | Self-propelled long-body service or care vehicle; deployable work bay; **ordered independent-channel interlocks** (drive-inhibit, stabilisers, level, people-clear, load retention) before a lift may rise; care space still usable with expansions stowed; outage mode when comms are lost. | 
| **NP-2** Cold-Core / Warmcrete | Fibre-reinforced ice module (about 2–14% fibre) with embedded closed-cell buoyancy cells and **passive thermosyphons**; Warmcrete = foam-cored fibre-reinforced geopolymer or UHPC pontoon for warm water. |
| **NP-3** PX lightweight hull | HSLA shell plating, laser-welded steel sandwich decks/bulkheads, composite superstructure, **non-combustible foam-glass blocks in a retaining grid in outboard voids only**. **Export-control flag** — pause filing until review. |
| **NP-4** Wellspring | Co-located oversized power island + compute campus; curtailable battery-backed export tie; DC distribution; warm-water closed-loop cooling; heat export; modular compute blocks. |
| **NP-5** Sunreach | Dawn-dusk orbital solar compute (no power beaming); rechargeable energy return packs. **WEAK** and export-flagged — reconsider or drop (`CHECK-SUMMARY-2026-11-16.md`). |
| **NP-6** Swiftforge | Multi-fab park: standard fab-shell kit, shared specialty-gas island, shared precast yard, co-located power island. Borderline WEAK; better as know-how than a first patent bet. |

### 1.3 Material categories requested to test (16 Nov 2026)

The question (verbatim, §23.17–23.18): metals, , **changing their shapes**; and outside-the-box materials such as sheetrock, animal skin, feather down, **fats**, **crustacean shells** (crab, lobster) ground to powder, other shells, **volcanic glass / obsidian** — all while keeping speed and lowering power; also **absorb and reuse the heat**.

**Findings (implementation options, not new conceptions):** natural/animal/mineral materials are generally **not usable inside a chip** (ions, moisture, low conductivity). Their *ideas* survive in engineered form:

| The starting material | Engineered form that can actually be used | Where it helps |
|---|---|---|
| Down / feathers | Silica aerogel | Package insulation (shield DRAM from GPU/laser heat) |
| Shells / nacre | Layered BN (or mica) composites | Heat spreaders, far from any neutron field (boron is a poison in a reactor) |
| Fats / waxes | Sealed facility or package PCM | Burst heat store, not steady in-stack heat |
| Sheetrock’s water | Zeolite / MOF adsorption chillers or “sweating” coatings | Facility cooling; coatings are for consumer/edge, not sealed liquid-cooled packages |
| Obsidian / volcanic glass | Fused-silica filler (already used in mould compound) | Package filler; expanded forms are insulators |
| Ice / water tanks | Facility ice or hot-water store (ties to **Cold-Core**) | Data-centre and HVAC buffers |
| — | Gallium / [REDACTED media A] TIM, graphite/diamond foil, microchannels | Package cooling. [REDACTED media A] TIM already ships in the **PS5** (known). |

In-chip thermoelectrics were a **net loss** (21–56% less cooling to recover ~0.2% power). Real power cuts come from the **gating**, plus warm-water chiller-free loops (up to ~27% of facility power vs a chiller plant, site-dependent) and district-heat sale. Predictive coolant *temperature and loop split* driven by the latch/gating signal is a narrow claim candidate **(implementation option tied to the latch)**.

Cooling hardware itself (microchannels, cold plates, 800 VDC, OIF external lasers, interlayer cavities) is **known art** and is not the conception.

---

## 2. Ranked top 50 uses (by Score = Money × Ease × Claim; re-sorted 16 Nov 2026 fresh pass)

Same columns for every use. Full embodiment paragraphs and filing notes: `EMBODIMENT-USES.md`. Chart of all 50 ranks: `top50-money-potential.png` (now drawn by Score, in the new rank order; file name kept).

### 2.1 Scoreboard

**Re-sorted strictly by Score (fresh sim pass, 16 Nov 2026 ~9 PM PT, the 7:55 PM decision).** Score = Money × Ease × Claim. Ties are broken by Money, then Ease, then the previous rank. **Rank** is the new order. **Use #** is the old rank and stays the use's ID everywhere else (section 2.2 headings, `EMBODIMENT-USES.md`, and the 14 REINVENT picks: uses 2, 3, 4, 8, 22, 24, 35, 36, 37, 42, 43, 44, 47, 50). All IMPROVE/REINVENT marks are unchanged. No M, E or C score changed in the fresh pass: the fresh numbers moved by at most about 8 % (Gen-2 Best T4 package 13,624 → 14,730 TB/s) and the new CPU sim (use 8) narrowed the estimate rather than changing its band. Backup of the previous list: `backups/MASTER-IMPROVE-LIST.pre-freshsim-*.md`. Details: `../fresh-sim-2026-11-16/FRESH-SIM-REPORT.md`.

| Rank | Use # | Existing use | Sector | M | E | C | Score | Target filing (short) | Path (7:09 PM) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | GPUs and AI accelerators | Computing | 5 | 3 | 4 | 60 | Chip provisional (GPU-side and chiplet embodiments). Do not design a whole GPU. | **IMPROVE** |
| 2 | 2 | HBM-class stacked AI memory | Computing | 5 | 3 | 4 | 60 | Chip provisional (core family). | **REINVENT** |
| 3 | 10 | Optical transceivers and co-packaged optics | Computing | 4 | 4 | 3 | 48 | Chip provisional. | **IMPROVE** |
| 4 | 3 | Data-centre campuses and grid-tied power islands | Energy / industrial | 5 | 3 | 3 | 45 | NP-4 (fold in before filing). Latch-signal details also in chip provisional, group F. | **REINVENT** |
| 5 | 4 | Data-centre racks (power, cooling and shared light shelf) | Computing | 4 | 3 | 3 | 36 | Chip provisional, group F. | **REINVENT** |
| 6 | 8 | CPUs | Computing | 4 | 3 | 3 | 36 | Chip provisional. | **REINVENT** |
| 7 | 9 | Custom AI ASICs and non-GPU accelerators | Computing | 4 | 3 | 3 | 36 | Chip provisional (explicit ASIC / accelerator embodiments). | **IMPROVE** |
| 8 | 11 | Network switches | Computing | 4 | 3 | 3 | 36 | Chip provisional. | **IMPROVE** |
| 9 | 14 | Supercomputers and HPC systems | Computing | 4 | 3 | 3 | 36 | Chip provisional (system and rack embodiments); campus ice or power in NP-4. | **IMPROVE** |
| 10 | 15 | PCs and workstations | Consumer | 3 | 3 | 3 | 27 | Chip provisional (desktop and workstation embodiments). | **IMPROVE** |
| 11 | 16 | Laptops | Consumer | 3 | 3 | 3 | 27 | Chip provisional (portable-computer embodiments). | **IMPROVE** |
| 12 | 17 | Game consoles | Consumer | 3 | 3 | 3 | 27 | Chip provisional (T2 / living-room computing embodiments). | **IMPROVE** |
| 13 | 18 | Utility-scale batteries and grid storage (BESS) | Energy / industrial | 3 | 3 | 3 | 27 | Harsh-environment $65 provisional (telemetry and thermal). Campus co-location in NP-4. | **IMPROVE** |
| 14 | 19 | Power grids and substations | Energy / industrial | 3 | 3 | 3 | 27 | Same $65 harsh-environment provisional as use 7 | **IMPROVE** |
| 15 | 26 | Industrial fibre sensing (pipelines and process plants) | Energy / industrial | 3 | 3 | 3 | 27 | Same $65 harsh-environment provisional as uses 7 and 19, written broadly. | **IMPROVE** |
| 16 | 27 | Smart NICs, DPUs and IPUs | Computing | 3 | 3 | 3 | 27 | Chip provisional. | **IMPROVE** |
| 17 | 34 | FPGAs and reconfigurable accelerators | Computing | 3 | 3 | 3 | 27 | Chip provisional. | **IMPROVE** |
| 18 | 5 | Cars — in-vehicle AI compute | Transport | 4 | 2 | 3 | 24 | Chip provisional (T1/T2 vehicle-computer embodiments). | **IMPROVE** |
| 19 | 6 | Phones and handhelds | Consumer | 4 | 2 | 3 | 24 | Chip provisional (T1 / edge embodiments). | **IMPROVE** |
| 20 | 7 | Power plants (conventional and advanced) — subsystems only | Energy / industrial | 4 | 2 | 3 | 24 | Split (5:11 PM): conventional-plant subsystems in the harsh-environment provisional; advanced-reactor subsystems in their own reactor filing. Not in the chip application. | **IMPROVE** |
| 21 | 12 | Commodity DRAM and LPDDR (non-HBM) | Computing | 4 | 2 | 3 | 24 | Chip provisional (explicit non-stacked and low-power-interface embodiments). | **IMPROVE** |
| 22 | 13 | NPUs and on-device AI accelerators | Computing | 4 | 2 | 3 | 24 | Chip provisional (T1 / edge NPU embodiments). | **IMPROVE** |
| 23 | 23 | HVAC and building cooling plants | Energy / industrial | 3 | 3 | 2 | 18 | NP-2 (fold land-based ice-buffer embodiments in before filing). | **IMPROVE** |
| 24 | 24 | Thermal energy storage and dedicated ice plants | Energy / industrial | 3 | 3 | 2 | 18 | NP-2 (land-based store embodiments). | **REINVENT** |
| 25 | 25 | District heating (waste-heat offtake) | Energy / industrial | 3 | 3 | 2 | 18 | NP-4 (heat-export embodiments). | **IMPROVE** |
| 26 | 33 | Data-centre heat-reuse equipment | Energy / industrial | 3 | 3 | 2 | 18 | NP-4 (heat-export equipment and loop-control embodiments). | **IMPROVE** |
| 27 | 20 | EV battery thermal management | Transport | 3 | 2 | 3 | 18 | Chip provisional (vehicle thermal look-ahead, tied to the in-vehicle computer). Optiona... | **IMPROVE** |
| 28 | 29 | Tablets | Consumer | 3 | 2 | 3 | 18 | Chip provisional (T1 / slate embodiments). | **IMPROVE** |
| 29 | 30 | Telecom baseband, radios and optical fronthaul | Industrial / computing | 3 | 2 | 3 | 18 | Chip provisional (telecom-equipment embodiments). | **IMPROVE** |
| 30 | 31 | Trucks and commercial fleet vehicles | Transport | 3 | 2 | 3 | 18 | Chip provisional (vehicle-computer and thermal embodiments, commercial duty). | **IMPROVE** |
| 31 | 21 | EV and vehicle battery management systems | Transport | 3 | 2 | 2 | 12 | Harsh-environment $65 provisional as a dependent, harsh-environment telemetry claim. Do... | **IMPROVE** |
| 32 | 22 | Ships and large floating structures (hulls) | Transport | 3 | 2 | 2 | 12 | Existing NP-3 draft. PAUSE until export-control and secrecy review. Do not fold this in... | **REINVENT** |
| 33 | 28 | SSDs, NAND flash and all-flash arrays | Computing | 3 | 2 | 2 | 12 | Chip provisional, as a dependent or narrow embodiment only. Do not claim that a NAND ce... | **IMPROVE** |
| 34 | 35 | Service and mobile-workshop vehicles | Transport | 2 | 3 | 2 | 12 | Existing NP-1 draft (after the already-listed fixes). Not a new provisional. | **REINVENT** |
| 35 | 36 | Ambulances and mobile care vehicles | Transport / medical | 2 | 3 | 2 | 12 | Existing NP-1 draft (care embodiments), after fixes. | **REINVENT** |
| 36 | 37 | RVs and expandable dwelling vehicles | Transport / consumer | 2 | 3 | 2 | 12 | Existing NP-1 draft (expandable-body embodiments), after fixes. | **REINVENT** |
| 37 | 38 | TVs and large displays (SoC and memory only) | Consumer | 2 | 3 | 2 | 12 | Chip provisional, SoC/memory embodiment only. | **IMPROVE** |
| 38 | 39 | AR, VR and mixed-reality headsets | Consumer | 2 | 2 | 3 | 12 | Chip provisional (T1 / wearable-display computing embodiments). | **IMPROVE** |
| 39 | 32 | Rugged, vehicle, shipboard, airborne and unmanned compute (defense, general only) | Defense (general only) | 3 | 1 | 3 | 9 | Separate military application, worded generally, no named platforms or weapons (5:11 PM). Not in the civilian chip claims. | **IMPROVE** |
| 40 | 40 | Medical imaging equipment | Medical | 2 | 2 | 2 | 8 | Chip provisional, later or dependent embodiment. Not a first filing. Regulatory path is... | **IMPROVE** |
| 41 | 41 | Hospital and clinic power and cooling plants | Medical / energy | 2 | 2 | 2 | 8 | NP-4 (campus-style power and heat) and NP-2 (ice store), as facility embodiments. | **IMPROVE** |
| 42 | 42 | Mobile and field hospitals | Medical / transport | 2 | 2 | 2 | 8 | Existing NP-1 draft (care and outage-mode embodiments). | **REINVENT** |
| 43 | 43 | Cold-Core floating ice platforms and barges | Transport / industrial | 2 | 2 | 2 | 8 | Existing NP-2 draft (floating-module embodiments), after listed fixes. | **REINVENT** |
| 44 | 44 | Warmcrete pontoons and warm-water marine structures | Transport / industrial | 2 | 2 | 2 | 8 | Existing NP-2 draft (warm-water pontoon embodiments). | **REINVENT** |
| 45 | 45 | Trains and rail onboard compute and thermal | Transport | 2 | 2 | 2 | 8 | Chip provisional (on-board computing and thermal embodiments). | **IMPROVE** |
| 46 | 46 | Home and residential batteries | Consumer / energy | 2 | 2 | 2 | 8 | Harsh-environment $65 provisional (telemetry and thermal only). This is not the renter ... | **IMPROVE** |
| 47 | 47 | Construction and aerial-work platforms | Industrial / transport | 2 | 2 | 2 | 8 | Existing NP-1 draft, as additional deployable-platform embodiments, if supported by the... | **REINVENT** |
| 48 | 48 | Aircraft and avionics high-speed links | Transport / space-adjacent | 2 | 1 | 2 | 4 | Chip provisional, general interconnect embodiment only. Export-control review before an... | **IMPROVE** |
| 49 | 49 | Unmanned vehicles (general only) | Transport / defense (general only) | 2 | 1 | 2 | 4 | Chip provisional (T1 vehicle-computer embodiments). If a ruggedized form is used, the s... | **IMPROVE** |
| 50 | 50 | Satellites, spacecraft and orbital compute (short version) | Space | 1 | 1 | 1 | 1 | NP-5, kept as a short version (5:11 PM). Not in the chip application. | **REINVENT** |

### 2.2 Each use, with the same columns

#### 1. GPUs and AI accelerators

- **Sector:** Computing
- **Method(s):** Value-dependent short/long optical paths; hold-until-change latch; latch-driven gating; memory stacks; latch-signal look-ahead
- **How:** Put the optical paths on long on-die or die-to-die routes, co-package the memory stacks, and drive voltage and cooling from the latch or gating state.
- **Benefit (estimate):** Base estimate: ~25.8% less GPU power at the same work; T3 Gen-1 package ~304 TB/s, about 16× a Rubin-class 19.2 TB/s package (gpu-v5). Not measured. Fresh pass (16 Nov 2026): both figures unchanged; Gen-2 Best T4 package now 14,730 TB/s (was 13,624).
- **Market (public):** AI-accelerator figures conflict (tens to low-hundreds of $B). One public anchor: NVIDIA data-centre revenue was $62.3B in FQ4 FY2026 (R&M HBM report).
- **Likely buyers / licensees:** Accelerator vendors and custom-ASIC buyers.
- **Prior-art risk (quick):** Same combination as the memory family. Copper NoCs and co-packaged optics are known.
- **Scores (est.):** Money 5 × Ease 3 × Claim 4 = **60**
- **Filing:** Chip provisional (GPU-side and chiplet embodiments). Do not design a whole GPU.
- **Path (project, 7:09 PM): IMPROVE.** A whole GPU needs a large design team and foundry access; license the paths, latch and base into GPU makers. The base-v6 package goes in as a licensed reference design.
- **base-v6 (folded in at the final recheck):** the base, board, tray and rack embodiments, claim groups G–J and the combination tiers are in `../prism-concept/base-v6/BASE-v6.md`. These are estimates, not lab results, and the numbers stay in that file.

#### 2. HBM-class stacked AI memory

- **Sector:** Computing
- **Method(s):** Per-layer angled optical paths; short/long encoding; top latch; colour per layer (in combination); bounce/flip; shaft-to-edge; fire-on-change gating
- **How:** Replace in-stack data wires with an optical path through per-layer angled surfaces, hold values at the top until they change, and emit light only on a change.
- **Benefit (estimate):** Gen-1 buildable-today Private estimate 101 TB/s vs 32 TB/s for eight HBM4E stacks (ceiling-v4). Not measured.
- **Market (public):** HBM about $35B (2025) and $45–50.5B (2026) (Goldman $45B; Research and Markets $50.50B; BofA $54.6B).
- **Likely buyers / licensees:** Stacked-memory manufacturers and packaging partners.
- **Prior-art risk (quick):** Combination candidate. Intra-stack optics, optical latches and laser gating exist alone. Counsel must still read MEMSYS 2019.
- **Scores (est.):** Money 5 × Ease 3 × Claim 4 = **60**
- **Filing:** Chip provisional (core family).
- **Path (project, 7:09 PM): REINVENT.** The prism memory stack is the design. Design it fully and have a memory maker build it under licence. The highest gain and the strongest claims, but three makers control supply.
- **base-v6 (folded in at the final recheck):** the base, board, tray and rack embodiments, claim groups G–J and the combination tiers are in `../prism-concept/base-v6/BASE-v6.md`. These are estimates, not lab results, and the numbers stay in that file.

#### 3. Data-centre campuses and grid-tied power islands

- **Sector:** Energy / industrial
- **Method(s):** Wellspring power island; curtailable export; DC distribution; warm-water cooling; heat export; Cold-Core ice store; latch-predictive plant control (option)
- **How:** Co-locate an oversized power island with the campus, absorb swings in batteries and ice, stop import and keep or increase export on grid stress, and run warm-water loops with heat offtake.
- **Benefit (estimate):** Ice buffer estimate: 10 MW for 6 h ≈ 650 t of ice (REACTOR-CONCEPTS). Warm water: up to about 27% of facility power vs a chiller plant, site-dependent (§23.18). Estimates.
- **Market (public):** Data-centre investment $580B in 2025 (Colliers).
- **Likely buyers / licensees:** Hyperscalers, power-campus developers, utilities, reactor-backed offtakers.
- **Prior-art risk (quick):** Campus plus curtailable tie has close combinations (K2IP, Lancium, Causam). Ice plants and district heat are known. NP-4 still needs the listed fixes.
- **Scores (est.):** Money 5 × Ease 3 × Claim 3 = **45**
- **Filing:** NP-4 (fold in before filing). Latch-signal details also in chip provisional, group F.
- **Path (project, 7:09 PM): REINVENT.** The NP-4 campus is the system and is built from standard equipment. A solo inventor can design it, and partners build it.

#### 4. Data-centre racks (power, cooling and shared light shelf)

- **Sector:** Computing
- **Method(s):** Latch-predictive voltage and coolant control; latch-coordinated gating; shared multi-wavelength light shelf (option); warm/cold loop split (option)
- **How:** Use the latch or gating state as look-ahead to pre-ramp rack power and coolant, and gate a shared rack light source.
- **Benefit (estimate):** Estimates from ceiling-v4: margin 15→10% ≈ +6.4% TB/s; gating ≈ +8.6% TB/s per rack kW; shared light shelf ≈ −23% package power.
- **Market (public):** Data-centre liquid cooling about $5.1–6.6B (2025) and $6.4–8.2B (2026) (figures conflict). Same $580B (2025) investment context.
- **Likely buyers / licensees:** Rack, CDU and power vendors; hyperscalers; server OEMs.
- **Prior-art risk (quick):** High-voltage DC, warm water, microfluidics and external laser sources are known. Latch-signal control is the candidate (group F).
- **Scores (est.):** Money 4 × Ease 3 × Claim 3 = **36**
- **Filing:** Chip provisional, group F.
- **Path (project, 7:09 PM): REINVENT.** The base-v6 board/tray/rack with all the methods (fresh pass 16 Nov 2026: **3.2–16.2× Vera Rubin NVL72 per kW** across the base-v6 tiers, was 3.2–15.0×; the old separate 16-site and 12-site builds have merged into one 12-site build at **16.2×**, was 16.4×; estimates, 3 % derated). It uses standard rack parts, so a contract manufacturer can build it.
- **base-v6 (folded in at the final recheck):** the base, board, tray and rack embodiments, claim groups G–J and the combination tiers are in `../prism-concept/base-v6/BASE-v6.md`. These are estimates, not lab results, and the numbers stay in that file.
- **New embodiment (the idea, 16 Nov 2026): vented cooling enclosure.** Vents, flaps or coolant valves at package, board, tray and/or rack level that open *ahead of the heat* from the latch activity signal. Simulated in the fresh pass (`../fresh-sim-2026-11-16/FRESH-SIM-REPORT.md`, section 9): about 1–1.8 % less total rack power and a thinner thermal guard band in liquid-cooled racks; negligible in the air-cooled workstation. Close prior art exists for workload-driven vents and fans, so it is best treated as dependent claims under the latch-signal group, not a new claim group (counsel to confirm).

#### 5. Cars — in-vehicle AI compute

- **Sector:** Transport
- **Method(s):** Same optical paths, latch and gating as the accelerator family, in a vehicle computer
- **How:** Treat the vehicle AI computer as an edge or workstation accelerator, with optional look-ahead thermal control.
- **Benefit (estimate):** Not simulated in a vehicle. If the GPU-style data-movement split holds, the gain is in link and memory energy, not traction. Estimate only.
- **Market (public):** Automotive electronics about $316B (2025) / $342B (2026) (TBRC; other houses $265–338B in 2025).
- **Likely buyers / licensees:** Vehicle makers and their compute and tier-1 suppliers.
- **Prior-art risk (quick):** In-vehicle networks and ECU sleep states are known. Hook is the same latch-and-path combination. Hard, long design-in.
- **Scores (est.):** Money 4 × Ease 2 × Claim 3 = **24**
- **Filing:** Chip provisional (T1/T2 vehicle-computer embodiments).
- **Path (project, 7:09 PM): IMPROVE.** Automotive qualification and OEM control make a solo build impractical; license into vehicle-computer suppliers.

#### 6. Phones and handhelds

- **Sector:** Consumer
- **Method(s):** Hold-until-change latch and fire-on-change gating on memory or links; T1-class stacks or chiplets
- **How:** Emit on the memory or interconnect path only when a value changes, for bursty on-device AI and interface traffic.
- **Benefit (estimate):** Not simulated on a phone. If §23.15 bursty gating transferred, path power could fall about 12–25% at 50% activity or 23–51% at 10%. Estimate only; existing sleep states may already capture part of this.
- **Market (public):** Smartphones $537.6B (2025) / $556.4B (2026) (Grand View); Mordor $609.3B (2026). Shipments expected down in 2026 (IDC).
- **Likely buyers / licensees:** Handset makers and mobile SoC and memory vendors.
- **Prior-art risk (quick):** Mobile power-gating and LPDDR low-power states are known. Value depends on beating those states. Hard design-in.
- **Scores (est.):** Money 4 × Ease 2 × Claim 3 = **24**
- **Filing:** Chip provisional (T1 / edge embodiments).
- **Path (project, 7:09 PM): IMPROVE.** Phone SoCs are closed, high-volume designs; license the latch and gating blocks.

#### 7. Power plants (conventional and advanced) — subsystems only (split into two filings, 5:11 PM)

- **Sector:** Energy / industrial
- **Method(s):** Hold-until-change fibre telemetry; gated interrogation; predictive balance-of-plant; non-safety ice buffer; Wellspring-style export tie
- **How:** Report sensor values when they change, look-ahead control of non-safety cooling and export, and an ice or thermal store so a plant can run flatter. Not a new reactor core.
- **Benefit (estimate):** A 1–3% uprate on one 80 MWe unit ≈ $0.38–1.15 M/year (estimate, sanity_calcs.py). An individual licenses subsystems, not a “better reactor.”
- **Market (public):** Power-generation equipment $171.60B (2025) / $180.93B (2026) (Fortune Business Insights). SMR revenue figures conflict widely (Guidehouse about $0.38B in 2025 to $8.1B by 2034).
- **Likely buyers / licensees:** I&C and fibre-sensing firms, plant vendors, utilities, national-lab partners.
- **Prior-art risk (quick):** Fibre DTS in plants is known (ORNL, INL). SCADA deadbands are known. Combination is a candidate. Do not claim printed-circuit heat exchangers alone. Atomic-energy applications are referred to DOE.
- **Scores (est.):** Money 4 × Ease 2 × Claim 3 = **24**
- **Filing (5:11 PM decision):** split. Conventional-plant monitoring and non-safety balance-of-plant subsystems go in the $65 harsh-environment provisional. Advanced-reactor subsystems go in **their own reactor filing**, to limit DOE review (AEA §151). Neither goes in the chip application.
- **Path (project, 7:09 PM): IMPROVE.** License subsystems (telemetry, non-safety balance of plant). No new plant or reactor.

#### 8. CPUs — REINVENT candidate (project, 7:09 PM: "the owner can invent a better one")

- **Sector:** Computing
- **Method(s):** All of the methods on one CPU package: value-dependent short/long optical paths, the hold-until-change latch, latch-driven light gating, the latch-change activity signal for predictive power and cooling, the glass or light base, and the board/tray/rack.
- **Concept (generic):**
  - (a) Last-level-cache and memory paths: the shared-cache slices and the memory attach (stacked memory on the light base) use the short/long optical paths and end at hold latches. Lines that repeat send no light.
  - (b) Core interconnect: the long inter-cluster and die-to-die routes become latch-gated optical lanes. Short local routes (registers, first-level cache) stay electrical.
  - (c) Off-package links (coherent memory expansion, socket-to-socket, accelerator attach) reuse the same lane format over fibre, with idle-off while the latches hold.
  - (d) Predictive power: the summed latch-change rate per cluster drives the on-base voltage regulators and coolant valves ahead of load steps, which allows a smaller voltage margin.
  - (e) The CPU uses the same base-v6 board/tray/rack as the accelerator packages (head node or standalone CPU racks).
  - Core logic comes from an open instruction set or a licensed core. These are implementation options, not the conception.
- **Benefit (estimate; the earlier un-simulated figure, kept for the record):**
  - Published studies put data movement at about 35 % (2013–14), 40 % (2014) and up to 62–66 % (2018, data-intensive) of system or processor-plus-memory energy ([IISWC 2014](https://doi.org/10.1109/iiswc.2014.6983056); [Benchmarking PIM, arXiv 2110.01709](https://arxiv.org/pdf/2110.01709); [DRAMA, CAL 2014](https://afarmahini.github.io/cal14.pdf)).
  - Assume half of that is the long or off-die movement these methods target (A), and that it is cut by 50–90 % (A; the range of interface pJ/b in gpu-v5/base-v6 against electrical HBM-class I/O). That gives roughly **9–28 % less energy for the same work**, or the same headroom spent on clock or cores.
  - **Superseded by the fresh-pass CPU sim (16 Nov 2026, `../fresh-sim-2026-11-16/sims/cpu_sim.py`):** against a public AMD EPYC 9965 baseline (192 cores, 500 W, 614 GB/s), package power at the same work falls **9–13 %** (p10–p90, median 11 %; corners 4–22 %) today, 10–14 % near-term; DRAM latency falls **13–22 %** keeping DDR5, **18–28 %** with on-package towers; with two 1,024-bit towers memory bandwidth is **4.6 TB/s (7.5× EPYC, 5.5× Xeon 6980P)**. Added cost **$470–1,410** per CPU (bridge base, 90 % yield) or $520–1,610 (glass base, 74 % yield); first unit 18 or 30 months. The old 9–28 % range was too high at the top end. Estimates, not measurements.
- **Market (public):**
  - Server CPUs: about $35B in 2025, with forecasts of $61.4–64.1B for 2026 and $170–240B by 2030 (BofA; [Benzinga, 13 Aug 2026](https://www.benzinga.com/markets/tech/26/08/61181681/bofa-210-billion-cpu-boom-amd-intel-arm); [EconoTimes](https://econotimes.com/Bank-of-America-Sees-240-2-Billion-Server-CPU-Market-by-2030-1776277)).
  - A narrower dataset gives $29.3B for 2025 ([jpdata](https://www.jpdata.co/data/cpu/the-dataset.html)). Forecasts conflict, so do not pick one.
  - Client CPUs are not sized in this pass.
- **Likely buyers / licensees:** Server and client CPU vendors, hyperscalers with in-house CPUs, and open-ISA core vendors, as a partner-built reinvent or a licence.
- **Prior-art risk (quick):** High for optical I/O chiplets co-packaged with a CPU, standing alone (a 2024 CPU optical-I/O chiplet demo at 5 pJ/b; UCIe optical chiplets in 2026). Hardware power-management and predictive DVFS are known. The hooks are the same five combinations not found in `../searches/PRIOR-ART-AND-TM-2026-11-16.md`, applied to cache, memory and core-interconnect lanes.
- **Scores (est.):** Money 4 × Ease 3 × Claim 3 = **36** (re-scored in the fresh pass with the CPU sim: unchanged. The sim narrows the benefit but the money band, ease and prior-art risk stay the same).
- **Filing:** Chip provisional, as an explicit CPU embodiment (no separate filing).
- **Path (project, 7:09 PM): REINVENT.** project (7:09 PM) says the owner can invent a better one. Reinvent it as a CPU package and system: memory and cache paths, core interconnect, latch-gated links and predictive power. Core logic comes from an open instruction set or a licensed core. Feasible as a design that a partner builds, not as a solo fab.
- **Note:** CPUs were already on the list as use 8, so this upgrades use 8 rather than adding a duplicate row. The ranks of the other uses are unchanged.

#### 9. Custom AI ASICs and non-GPU accelerators

- **Sector:** Computing
- **Method(s):** Same as GPUs, as a distinct product class (training and inference ASICs)
- **How:** License the memory stacks, the interconnect chiplet, or the on-die long-route methods into a custom accelerator without changing the buyer’s arithmetic units.
- **Benefit (estimate):** Not separately simulated. The gpu-v5 chiplet path was identified as the fastest licence because the buyer keeps its die. Qualitative.
- **Market (public):** Overlaps the AI-accelerator figures in use 1. Not a separate public total this pass.
- **Likely buyers / licensees:** Hyperscaler custom-silicon teams and merchant ASIC houses.
- **Prior-art risk (quick):** Same as the chip family.
- **Scores (est.):** Money 4 × Ease 3 × Claim 3 = **36**
- **Filing:** Chip provisional (explicit ASIC / accelerator embodiments).
- **Path (project, 7:09 PM): IMPROVE.** Each ASIC is customer-specific; license the blocks.

#### 10. Optical transceivers and co-packaged optics

- **Sector:** Computing
- **Method(s):** Hold-until-change latch and fire-on-change gating of an optical link; optional short/long path encoding; optional shared light shelf
- **How:** Gate a pluggable or co-packaged optical engine from a hold-until-change state so unchanged links spend less light power.
- **Benefit (estimate):** Not simulated on a transceiver. Shared-shelf package-power cut of about −23% is from the rack model (ceiling-v4), not a module-level measurement.
- **Market (public):** AI optical transceivers $16.5B (2025) / $26B (2026) (TrendForce). CPO about $8.1B by 2030 (Yole); LightCounting about $10B of CPO engines by 2030.
- **Likely buyers / licensees:** Optical-module, switch-silicon and co-packaged-optics vendors.
- **Prior-art risk (quick):** External laser sources and CPO are known (including OIF ELSFP). Only the latch or gating tie is a candidate.
- **Scores (est.):** Money 4 × Ease 4 × Claim 3 = **48**
- **Filing:** Chip provisional.
- **Path (project, 7:09 PM): IMPROVE.** Crowded, with incumbent CPO makers; license the lane format and the latch.
- **base-v6 (folded in at the final recheck):** the base, board, tray and rack embodiments, claim groups G–J and the combination tiers are in `../prism-concept/base-v6/BASE-v6.md`. These are estimates, not lab results, and the numbers stay in that file.

#### 11. Network switches

- **Sector:** Computing
- **Method(s):** Latch-gated optical links; optional shared light shelf
- **How:** Gate switch optical ports or a shelf from a hold-until-change state during idle or unchanged intervals.
- **Benefit (estimate):** Not simulated. Gating only helps when traffic is bursty (§23.15).
- **Market (public):** Overlaps the transceiver and CPO figures in use 10.
- **Likely buyers / licensees:** Switch-silicon and system vendors.
- **Prior-art risk (quick):** Wavelength-division switching and CPO are known. Combination hook only.
- **Scores (est.):** Money 4 × Ease 3 × Claim 3 = **36**
- **Filing:** Chip provisional.
- **Path (project, 7:09 PM): IMPROVE.** Switch silicon is incumbent-controlled; license.
- **base-v6 (folded in at the final recheck):** the base, board, tray and rack embodiments, claim groups G–J and the combination tiers are in `../prism-concept/base-v6/BASE-v6.md`. These are estimates, not lab results, and the numbers stay in that file.

#### 12. Commodity DRAM and LPDDR (non-HBM)

- **Sector:** Computing
- **Method(s):** Hold-until-change buffer and fire-on-change gating on a conventional memory interface or package
- **How:** Use a latching buffer so the interface holds a value until it changes. Intra-stack prisms are a weaker fit here than in HBM-class stacks.
- **Benefit (estimate):** Not simulated on DDR or LPDDR. Do not transfer the 101 TB/s figure to this row.
- **Market (public):** DRAM $150.9B in 2025 (IDC). 2026 forecasts conflict ($419B vs $619B). LPDDR was not separately sized.
- **Likely buyers / licensees:** Memory vendors, plus mobile and PC customers.
- **Prior-art risk (quick):** Low-power DRAM states and refresh management are known and close. Claim only in combination with the latch and gated emission.
- **Scores (est.):** Money 4 × Ease 2 × Claim 3 = **24**
- **Filing:** Chip provisional (explicit non-stacked and low-power-interface embodiments).
- **Path (project, 7:09 PM): IMPROVE.** Commodity memory has three makers and thin margins; license.

#### 13. NPUs and on-device AI accelerators

- **Sector:** Computing
- **Method(s):** Same latch, gating and, where present, optical attach as the phone and edge tiers
- **How:** Apply hold-until-change memory and links to a neural-network accelerator in a phone, PC, camera or vehicle.
- **Benefit (estimate):** Not separately simulated. Same transferred gating range as use 6, estimate only.
- **Market (public):** Not independently sized this pass (sits inside phone, PC and vehicle electronics).
- **Likely buyers / licensees:** Mobile and PC SoC vendors, and vehicle-compute suppliers.
- **Prior-art risk (quick):** Same as the chip family and phone use. Listed explicitly so the embodiment is not implied-only.
- **Scores (est.):** Money 4 × Ease 2 × Claim 3 = **24**
- **Filing:** Chip provisional (T1 / edge NPU embodiments).
- **Path (project, 7:09 PM): IMPROVE.** Embedded in SoCs; license.

#### 14. Supercomputers and HPC systems

- **Sector:** Computing
- **Method(s):** Memory stacks; accelerator methods; rack look-ahead cooling and power; optional campus ice and warm water
- **How:** The same package, rack and campus methods, applied to a scientific or engineering HPC system rather than a commercial AI cluster.
- **Benefit (estimate):** Not separately simulated. Package and rack estimates in gpu-v5 and ceiling-v4 may transfer at node and rack level only. Estimate.
- **Market (public):** Not independently sized this pass. Overlaps accelerator and data-centre figures.
- **Likely buyers / licensees:** HPC system integrators, national labs, and the same accelerator vendors.
- **Prior-art risk (quick):** Same as uses 1, 4 and 3. Listed explicitly as a use.
- **Scores (est.):** Money 4 × Ease 3 × Claim 3 = **36**
- **Filing:** Chip provisional (system and rack embodiments); campus ice or power in NP-4.
- **Path (project, 7:09 PM): IMPROVE.** Systems integrators build these; the rack (use 4) is the reinvent route.
- **base-v6 (folded in at the final recheck):** the base, board, tray and rack embodiments, claim groups G–J and the combination tiers are in `../prism-concept/base-v6/BASE-v6.md`. These are estimates, not lab results, and the numbers stay in that file.

#### 15. PCs and workstations

- **Sector:** Consumer
- **Method(s):** CPU, NPU and, in workstations, accelerator methods; latch-predictive cooling in a desktop envelope
- **How:** Use latch-gated memory and long-route links in a desktop or workstation, with optional look-ahead cooling.
- **Benefit (estimate):** Not simulated in a PC. Qualitative / transferred only.
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** CPU, GPU and memory vendors; PC OEMs.
- **Prior-art risk (quick):** Same as CPU and GPU uses.
- **Scores (est.):** Money 3 × Ease 3 × Claim 3 = **27**
- **Filing:** Chip provisional (desktop and workstation embodiments).
- **Path (project, 7:09 PM): IMPROVE.** License into the CPU and SoC parts (see use 8).

#### 16. Laptops

- **Sector:** Consumer
- **Method(s):** Same as phones and CPUs, in a thin thermal envelope
- **How:** Hold-until-change memory and links, and look-ahead thermal control, in a portable computer.
- **Benefit (estimate):** Not simulated in a laptop. Battery-life and skin-temperature claims would need a dedicated model. Estimate only.
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** Laptop OEMs and mobile-processor and memory vendors.
- **Prior-art risk (quick):** Laptop power states are known. Same combination hook.
- **Scores (est.):** Money 3 × Ease 3 × Claim 3 = **27**
- **Filing:** Chip provisional (portable-computer embodiments).
- **Path (project, 7:09 PM): IMPROVE.** License into the CPU and SoC parts (see use 8).

#### 17. Game consoles

- **Sector:** Consumer
- **Method(s):** Accelerator and memory methods in a console processor or package; latch-predictive cooling. Liquid-metal TIM used in some consoles is known and is not the conception.
- **How:** Treat the console as a compact workstation: hold-until-change memory traffic and pre-ramp cooling before a load spike.
- **Benefit (estimate):** Not simulated. Thermal headroom and acoustic improvement are the practical pitch. Do not quote GPU percentage cuts as console results.
- **Market (public):** Console hardware about $25–30B in 2026 (Grand View $30.3B; Mordor $25.56B; figures conflict).
- **Likely buyers / licensees:** Console makers and their processor and memory suppliers.
- **Prior-art risk (quick):** Console power management and liquid-metal TIM are known. Same latch combination. Few buyers; generation-by-generation SoC spins.
- **Scores (est.):** Money 3 × Ease 3 × Claim 3 = **27**
- **Filing:** Chip provisional (T2 / living-room computing embodiments).
- **Path (project, 7:09 PM): IMPROVE.** Console platforms are closed; license.

#### 18. Utility-scale batteries and grid storage (BESS)

- **Sector:** Energy / industrial
- **Method(s):** Hold-until-change cell or string telemetry; latch-predictive thermal control; optional Wellspring co-location
- **How:** Report cell, string or container values when they change, and pre-ramp cooling or power conversion from that activity.
- **Benefit (estimate):** Not simulated on a BESS. Event-only telemetry is already common; the hook is the latch plus predictive thermal or campus tie. Qualitative.
- **Market (public):** Grid- or utility-scale battery figures conflict widely: Grand View $13.3B (2025) / $16.7B (2026); other houses from about $23B (2025) to $39.6B or higher (2026). A disputed range, not a single fact.
- **Likely buyers / licensees:** Utilities, storage developers, BESS integrators, BMS vendors.
- **Prior-art risk (quick):** BMS event and deadband reporting is known. A stand-alone BMS patent is weak. Stronger as harsh-environment latch telemetry and as a Wellspring campus store.
- **Scores (est.):** Money 3 × Ease 3 × Claim 3 = **27**
- **Filing:** Harsh-environment $65 provisional (telemetry and thermal). Campus co-location in NP-4.
- **Path (project, 7:09 PM): IMPROVE.** Mature vendors; license telemetry and thermal.

#### 19. Power grids and substations

- **Sector:** Energy / industrial
- **Method(s):** Hold-until-change fibre or optical telemetry; gated interrogation; look-ahead on non-safety control
- **How:** Event-flagged sensing on lines, transformers or switchgear, with a gated interrogator.
- **Benefit (estimate):** Not simulated. Value is event time-stamps and lower interrogator duty, not bandwidth (REACTOR-CONCEPTS R1 logic).
- **Market (public):** Not independently sized this pass (broader than the $171–181B generation-equipment figure).
- **Likely buyers / licensees:** Utilities, T&D vendors, fibre-sensing firms.
- **Prior-art risk (quick):** SCADA deadbands and utility DTS are known. Combination with the optical latch and gated interrogation is a candidate if written broadly.
- **Scores (est.):** Money 3 × Ease 3 × Claim 3 = **27**
- **Filing:** Same $65 harsh-environment provisional as the conventional-plant part of use 7 (reactor material split out, 5:11 PM).
- **Path (project, 7:09 PM): IMPROVE.** Utility equipment vendors; license.

#### 20. EV battery thermal management

- **Sector:** Transport
- **Method(s):** Latch- or activity-derived look-ahead to coolant valves, pumps or preconditioning; optional facility-style PCM (implementation option)
- **How:** Pre-ramp pack cooling from a change or activity signal, rather than from temperature alone.
- **Benefit (estimate):** Not simulated in a vehicle pack. The rack margin cut (15→10%) is only a qualitative parallel, not a transferred number.
- **Market (public):** Sits inside automotive electronics. Related EV BMS $7.44B (2025) / $9.40B (2026) (Fortune Business Insights). Pack thermal was not separately sized.
- **Likely buyers / licensees:** Vehicle makers, pack suppliers, thermal-system tier-1s.
- **Prior-art risk (quick):** Predictive and preconditioning thermal control in EVs is known. Narrower hook: look-ahead from a hold-until-change latch or compute-activity signal, not temperature alone.
- **Scores (est.):** Money 3 × Ease 2 × Claim 3 = **18**
- **Filing:** Chip provisional (vehicle thermal look-ahead, tied to the in-vehicle computer). Optional dependent claim in the harsh-environment provisional.
- **Path (project, 7:09 PM): IMPROVE.** Tied to vehicle OEMs; license.

#### 21. EV and vehicle battery management systems

- **Sector:** Transport
- **Method(s):** Hold-until-change cell, module or pack telemetry, optionally coordinated with look-ahead thermal control
- **How:** Report or act when a battery measurand changes, and otherwise stay in a reduced-activity state.
- **Benefit (estimate):** Not simulated. Event or deadband BMS reporting is already common. Qualitative only.
- **Market (public):** EV BMS $7.44B (2025) / $9.40B (2026) (Fortune Business Insights). Other houses’ totals conflict (about $4B to $16B in 2025).
- **Likely buyers / licensees:** Vehicle makers, pack suppliers, BMS IC vendors.
- **Prior-art risk (quick):** High risk as a stand-alone BMS patent (deadband telemetry is known). Keep as a dependent harsh-environment claim.
- **Scores (est.):** Money 3 × Ease 2 × Claim 2 = **12**
- **Filing:** Harsh-environment $65 provisional as a dependent, harsh-environment telemetry claim. Do not file as a stand-alone BMS patent. Vehicle-computer overlap in the chip provisional.
- **Path (project, 7:09 PM): IMPROVE.** Tied to vehicle OEMs; license.

#### 22. Ships and large floating structures (hulls)

- **Sector:** Transport
- **Method(s):** NP-3 hull combo: HSLA shell, laser-welded sandwich, composite superstructure, foam-glass in outboard voids only
- **How:** A lighter, flood-limited hull that keeps propulsion and mission systems unchanged.
- **Benefit (estimate):** Weight and flood-limit claims are in the NP-3 draft. Not re-simulated here. NP-3 is scored WEAK→FIX.
- **Market (public):** Shipbuilding about $157–218B (2025–26) (Mordor $157.21B / $164.47B; TBRC $206.89B / $217.92B; IBISWorld $214.2B).
- **Likely buyers / licensees:** Shipyards and marine contractors. Naval buyers: ITAR risk.
- **Prior-art risk (quick):** Foam in hull voids is close art (DE19907916A1). Export-control flag. Pause filing until review.
- **Scores (est.):** Money 3 × Ease 2 × Claim 2 = **12**
- **Filing:** Existing NP-3 draft. PAUSE until export-control and secrecy review. Do not fold this into the chip application.
- **Path (project, 7:09 PM): REINVENT.** The NP-3 hull is the design. Paused for export and secrecy review.

#### 23. HVAC and building cooling plants

- **Sector:** Energy / industrial
- **Method(s):** Cold-Core fibre-ice store; thermosyphons; optional latch-predictive plant control
- **How:** Charge fibre-reinforced ice at off-peak times and melt it to offset a building cooling peak.
- **Benefit (estimate):** Not simulated for a building. Ice storage itself is a known product class. Differentiators are the fibre-ice + thermosyphon construction and, if used, latch-driven control.
- **Market (public):** HVAC equipment $179.25B (2025) / $193.06B (2026) (TBRC).
- **Likely buyers / licensees:** HVAC majors and TES firms (Trane / CALMAC-type), utilities.
- **Prior-art risk (quick):** High risk on ice storage itself (CALMAC and many others). Fibre-ice + thermosyphon is the NP-2 combination (already obvious-risk on broad claim 1).
- **Scores (est.):** Money 3 × Ease 3 × Claim 2 = **18**
- **Filing:** NP-2 (fold land-based ice-buffer embodiments in before filing).
- **Path (project, 7:09 PM): IMPROVE.** License the ice-buffer control into HVAC vendors.

#### 24. Thermal energy storage and dedicated ice plants

- **Sector:** Energy / industrial
- **Method(s):** Cold-Core fibre-ice; optional facility PCM from the fats/wax materials screen (implementation option)
- **How:** A dedicated ice or phase-change plant serving a district, campus or industrial site.
- **Benefit (estimate):** Not simulated as a stand-alone plant. Same 10 MW × 6 h ≈ 650 t ice estimate is a sizing illustration only (REACTOR-CONCEPTS).
- **Market (public):** Thermal energy storage about $6.5B (2025) / $7.36B (2026) (Research and Markets). Ice TES about $3.0B (2025) (HTF, secondary).
- **Likely buyers / licensees:** TES specialists, utilities, campus developers.
- **Prior-art risk (quick):** Same as use 23: ice plants are known; the construction combo is the hook.
- **Scores (est.):** Money 3 × Ease 3 × Claim 2 = **18**
- **Filing:** NP-2 (land-based store embodiments).
- **Path (project, 7:09 PM): REINVENT.** Cold-Core is the store design (NP-2). It is low-tech and buildable with partners: the best solo-feasibility reinvent.

#### 25. District heating (waste-heat offtake)

- **Sector:** Energy / industrial
- **Method(s):** Wellspring heat export; warm-water loops; optional latch-driven loop-temperature control; optional adsorption chiller (implementation option)
- **How:** Export campus or plant waste heat to a heat network, and optionally raise loop temperature when activity is low.
- **Benefit (estimate):** Facility saving is site-dependent (up to about 27% of facility power vs a chiller plant, §23.18). Heat sale replaces fuel elsewhere and is not a chip-power cut.
- **Market (public):** Not independently sized this pass as a stand-alone district-heat market. Related campus context: $580B data-centre investment (2025, Colliers).
- **Likely buyers / licensees:** Utilities, municipal heat networks, campus developers, heat-pump vendors.
- **Prior-art risk (quick):** District heating from data centres is widespread practice and not patentable alone. Latch-driven loop-temperature control is the narrower candidate.
- **Scores (est.):** Money 3 × Ease 3 × Claim 2 = **18**
- **Filing:** NP-4 (heat-export embodiments).
- **Path (project, 7:09 PM): IMPROVE.** Utility-owned networks; license the heat export.

#### 26. Industrial fibre sensing (pipelines and process plants)

- **Sector:** Energy / industrial
- **Method(s):** Hold-until-change fibre telemetry; gated interrogation; optional bleach window (option)
- **How:** Event-flagged distributed sensing on pipelines or process equipment, with a gated interrogator.
- **Benefit (estimate):** Not simulated. Bandwidth is not the value; event stamps and lower duty are (REACTOR-CONCEPTS R1).
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** Fibre-sensing firms, pipeline and process operators, oil-and-gas and chemical plant vendors.
- **Prior-art risk (quick):** Report-by-exception is known. Combination with the optical latch and gating is a candidate if written broadly.
- **Scores (est.):** Money 3 × Ease 3 × Claim 3 = **27**
- **Filing:** Same $65 harsh-environment provisional as uses 7 and 19, written broadly.
- **Path (project, 7:09 PM): IMPROVE.** Crowded sensing field; license the hold-until-change telemetry.

#### 27. Smart NICs, DPUs and IPUs

- **Sector:** Computing
- **Method(s):** Hold-until-change latch and gated optical or electrical host/network paths; optional stacked memory
- **How:** Put the latch and gated link in a data-processing or network-interface device in a server or storage node.
- **Benefit (estimate):** Not simulated. Qualitative / transferred only.
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** Server, NIC and DPU vendors.
- **Prior-art risk (quick):** Smart-NIC and DPU products are known. Hook is the same latch-and-gating combination.
- **Scores (est.):** Money 3 × Ease 3 × Claim 3 = **27**
- **Filing:** Chip provisional.
- **Path (project, 7:09 PM): IMPROVE.** License.

#### 28. SSDs, NAND flash and all-flash arrays

- **Sector:** Computing
- **Method(s):** Hold-until-change gating on the controller or a host/fabric link. TwinPath-style per-layer prisms do not map cleanly onto 3D NAND cell stacks
- **How:** Cut link and controller power when values are unchanged; optional optical or fabric attach.
- **Benefit (estimate):** Not simulated. Architectural fit is weaker than HBM-class stacks.
- **Market (public):** NAND $67.1B in 2025 (IDC); Gartner $93.8B in 2026.
- **Likely buyers / licensees:** NAND and SSD vendors and controller houses.
- **Prior-art risk (quick):** Optical SSD fabrics and controller power-gating are crowded. Low unique claim unless tied tightly to the latch.
- **Scores (est.):** Money 3 × Ease 2 × Claim 2 = **12**
- **Filing:** Chip provisional, as a dependent or narrow embodiment only. Do not claim that a NAND cell stack itself uses per-layer angled optical paths unless a later design supports it.
- **Path (project, 7:09 PM): IMPROVE.** Narrow fit; license.

#### 29. Tablets

- **Sector:** Consumer
- **Method(s):** Same as phones, in a slate form
- **How:** Hold-until-change memory and links in a tablet.
- **Benefit (estimate):** Not simulated. Same transferred-gating caveat as phones. Estimate only.
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** Tablet and SoC vendors (often the same as phone vendors).
- **Prior-art risk (quick):** Same as phones.
- **Scores (est.):** Money 3 × Ease 2 × Claim 3 = **18**
- **Filing:** Chip provisional (T1 / slate embodiments), included per the 5:11 PM decision.
- **Path (project, 7:09 PM): IMPROVE.** License (as for phones).

#### 30. Telecom baseband, radios and optical fronthaul

- **Sector:** Industrial / computing
- **Method(s):** Latch-gated optical fronthaul or midhaul links; last-value hold on link loss
- **How:** Gate optical links in a radio-access, baseband or fronthaul unit when values are unchanged.
- **Benefit (estimate):** Not simulated. Gating helps only if traffic is bursty.
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** Telecom-equipment vendors and optical-module suppliers.
- **Prior-art risk (quick):** Optical fronthaul and WDM are known. Combination hook only. Do not claim a radio waveform.
- **Scores (est.):** Money 3 × Ease 2 × Claim 3 = **18**
- **Filing:** Chip provisional (telecom-equipment embodiments).
- **Path (project, 7:09 PM): IMPROVE.** Telecom vendors; license.

#### 31. Trucks and commercial fleet vehicles

- **Sector:** Transport
- **Method(s):** In-vehicle compute and look-ahead thermal methods, commercial duty
- **How:** Apply the vehicle-computer and battery-thermal methods to trucks, buses and fleets.
- **Benefit (estimate):** Not simulated. Qualitative / transferred only.
- **Market (public):** Not independently sized this pass (sits inside automotive electronics).
- **Likely buyers / licensees:** Commercial-vehicle makers and their compute and pack suppliers.
- **Prior-art risk (quick):** Same as uses 5 and 20.
- **Scores (est.):** Money 3 × Ease 2 × Claim 3 = **18**
- **Filing:** Chip provisional (vehicle-computer and thermal embodiments, commercial duty).
- **Path (project, 7:09 PM): IMPROVE.** Tied to vehicle OEMs; license.

#### 32. Rugged, vehicle, shipboard, airborne and unmanned compute (defense, general only)

- **Sector:** Defense (general only)
- **Method(s):** Same memory, interconnect and latch methods, with general hardening (margin, spare lanes, wider temperature)
- **How:** Ruggedized computing modules using the same methods, in general forms: rugged or tactical edge units, vehicle-mounted, shipboard, airborne and unmanned-vehicle computers, and hardened links. No named platforms or weapons (5:11 PM).
- **Benefit (estimate):** Not simulated as a rugged unit. Military derating in ceiling-v4 is a model setting, not a field result.
- **Market (public):** Not independently sized this pass. Do not treat defense budget totals as the addressable market.
- **Likely buyers / licensees:** Defense primes and rugged-computer vendors, only after export-control review, and only in general terms.
- **Prior-art risk (quick):** Hardened computers are known. Hook is the same latch combination plus general margin. Export and secrecy-order risk if particularized. Keep general.
- **Scores (est.):** Money 3 × Ease 1 × Claim 3 = **9**
- **Filing:** Separate military application, worded generally, with no named platforms or weapons (5:11 PM). Not in the civilian chip claims as a platform. Policy and secrecy review before any foreign filing.
- **Path (project, 7:09 PM): IMPROVE.** Rugged and defense vendors; license only after export review. Solo defense manufacture is impractical.

#### 33. Data-centre heat-reuse equipment

- **Sector:** Energy / industrial
- **Method(s):** Heat export equipment; optional latch-driven loop split; optional adsorption / zeolite chiller (implementation option from the materials screen)
- **How:** A heat-reuse skid takes warm-loop heat from a computing facility and may adjust loop temperature from a latch signal.
- **Benefit (estimate):** Site-dependent. Adsorption chiller estimate +0.9–1.7% in §23.18 was for a hotter GPU loop, not a guaranteed skid result.
- **Market (public):** Not independently sized this pass. Related liquid-cooling figures in use 4.
- **Likely buyers / licensees:** CDU, heat-pump and heat-exchange vendors; campus operators.
- **Prior-art risk (quick):** Hot-water cooling and adsorption chillers on HPC are known (iDataCool). Latch-driven set-point is the narrower hook.
- **Scores (est.):** Money 3 × Ease 3 × Claim 2 = **18**
- **Filing:** NP-4 (heat-export equipment and loop-control embodiments).
- **Path (project, 7:09 PM): IMPROVE.** Skid vendors; license the loop control.

#### 34. FPGAs and reconfigurable accelerators

- **Sector:** Computing
- **Method(s):** Hold-until-change latch on memory, host or inter-die paths; optional stacked memory
- **How:** Apply the same interconnect and memory methods to a reconfigurable accelerator.
- **Benefit (estimate):** Not simulated. Qualitative / transferred only.
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** FPGA and reconfigurable-accelerator vendors.
- **Prior-art risk (quick):** Same as the chip family.
- **Scores (est.):** Money 3 × Ease 3 × Claim 3 = **27**
- **Filing:** Chip provisional.
- **Path (project, 7:09 PM): IMPROVE.** Two dominant vendors; license.

#### 35. Service and mobile-workshop vehicles

- **Sector:** Transport
- **Method(s):** NP-1 independent-channel interlocks on a deployable work bay and lift
- **How:** Enforce a safe deploy and lift order on a mobile workshop or service body.
- **Benefit (estimate):** Safety and uptime, not a bandwidth number.
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** Service-body and upfitter firms.
- **Prior-art risk (quick):** Each single interlock condition exists in the art (US6595330B1, US5934409A). Obvious-risk on broad claims. File after fixes because of the public SPLITBAY page (US grace deadline before 7 Nov 2027).
- **Scores (est.):** Money 2 × Ease 3 × Claim 2 = **12**
- **Filing:** Existing NP-1 draft (after the already-listed fixes). Not a new provisional.
- **Path (project, 7:09 PM): REINVENT.** the NP-1 vehicle design, which upfitters can build.

#### 36. Ambulances and mobile care vehicles

- **Sector:** Transport / medical
- **Method(s):** NP-1 care space usable with expansions stowed; outage mode; independent interlocks
- **How:** A mobile care or ambulance body that still works when a wall cannot deploy or a remote link is lost.
- **Benefit (estimate):** Care continuity, not a bandwidth number.
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** Ambulance and medical-upfitter firms.
- **Prior-art risk (quick):** Same as use 35, plus known mobile medical units. The degraded-mode care path is the differentiator to keep.
- **Scores (est.):** Money 2 × Ease 3 × Claim 2 = **12**
- **Filing:** Existing NP-1 draft (care embodiments), after fixes.
- **Path (project, 7:09 PM): REINVENT.** the NP-1 vehicle design, which upfitters can build.

#### 37. RVs and expandable dwelling vehicles

- **Sector:** Transport / consumer
- **Method(s):** NP-1 interlocks and stowed-usable functions on an expandable dwelling body
- **How:** Apply the same ordered interlocks and degraded-mode idea to an RV or slide-out dwelling vehicle.
- **Benefit (estimate):** Safety and usability, not a bandwidth number.
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** RV makers and slide-out / expansion-system suppliers.
- **Prior-art risk (quick):** RV slide-outs and leveling systems are known. Combination with independent-channel interlocks and stowed-usable functions is the hook, and shares NP-1 obvious-risk.
- **Scores (est.):** Money 2 × Ease 3 × Claim 2 = **12**
- **Filing:** Existing NP-1 draft (expandable-body embodiments), after fixes.
- **Path (project, 7:09 PM): REINVENT.** the NP-1 vehicle design, which upfitters can build.

#### 38. TVs and large displays (SoC and memory only)

- **Sector:** Consumer
- **Method(s):** Hold-until-change latch on the television SoC or memory path only
- **How:** Cut SoC and memory-link power when values do not change. Not a new display panel.
- **Benefit (estimate):** Not simulated. Fit is weaker than phones or consoles because most television power is the panel, which these methods do not cut.
- **Market (public):** TV hardware $63.9B (2025) / $66.8B (2026) (Grand View). Do not use the much larger TV-plus-streaming revenue figures.
- **Likely buyers / licensees:** Television makers and TV-SoC vendors.
- **Prior-art risk (quick):** Display-panel and backlight IP is crowded and off-target. SoC power-gating is known. Low unique claim unless the same latch block is licensed in.
- **Scores (est.):** Money 2 × Ease 3 × Claim 2 = **12**
- **Filing:** Chip provisional, SoC/memory embodiment only, included per the 5:11 PM decision. Do not claim a display panel or backlight.
- **Path (project, 7:09 PM): IMPROVE.** SoC-only fit; license.

#### 39. AR, VR and mixed-reality headsets

- **Sector:** Consumer
- **Method(s):** Hold-until-change memory or links at a wearable power envelope; optional look-ahead thermal control
- **How:** Apply the edge-compute methods to a head-mounted display’s processor and memory path, not to the display optics.
- **Benefit (estimate):** Not simulated. Wearable thermals would need a dedicated model. Estimate only.
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** Headset and mobile-SoC vendors.
- **Prior-art risk (quick):** Headset power management is known. Same combination hook as other T1 devices.
- **Scores (est.):** Money 2 × Ease 2 × Claim 3 = **12**
- **Filing:** Chip provisional (T1 / wearable-display computing embodiments).
- **Path (project, 7:09 PM): IMPROVE.** License.

#### 40. Medical imaging equipment

- **Sector:** Medical
- **Method(s):** Latch-gated data path from acquisition to reconstruction or storage; optional look-ahead cooling during a scan burst
- **How:** Move image data on a hold-until-change path and pre-ramp cooling during a scan, without claiming imaging physics.
- **Benefit (estimate):** Not simulated.
- **Market (public):** Medical imaging equipment about $32–49B (2025) and $33–51B (2026) (Frost equipment $31.63B / $33.19B; TBRC $48.52B / $51.23B; figures conflict).
- **Likely buyers / licensees:** Imaging-equipment vendors. FDA or equivalent path is separate and slow.
- **Prior-art risk (quick):** Medical-device data links and power management are crowded. Only as a later embodiment. Do not make clinical claims.
- **Scores (est.):** Money 2 × Ease 2 × Claim 2 = **8**
- **Filing:** Chip provisional, later or dependent embodiment. Not a first filing. Regulatory path is separate.
- **Path (project, 7:09 PM): IMPROVE.** Regulated; license.

#### 41. Hospital and clinic power and cooling plants

- **Sector:** Medical / energy
- **Method(s):** Wellspring-style on-site power or storage; Cold-Core ice; optional heat export; optional latch look-ahead from imaging or hospital compute
- **How:** A hospital energy plant uses an ice or thermal store and, where present, heat offtake and look-ahead control.
- **Benefit (estimate):** Not simulated for a hospital. Sizing illustrations only.
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** Hospital energy contractors, HVAC and TES firms.
- **Prior-art risk (quick):** Hospital combined heat and power and ice storage are known. Construction combo and latch look-ahead are the hooks. Life-safety codes are the licensee’s responsibility.
- **Scores (est.):** Money 2 × Ease 2 × Claim 2 = **8**
- **Filing:** NP-4 (campus-style power and heat) and NP-2 (ice store), as facility embodiments.
- **Path (project, 7:09 PM): IMPROVE.** License (NP-4/NP-2 controls into plant vendors).

#### 42. Mobile and field hospitals

- **Sector:** Medical / transport
- **Method(s):** NP-1 care and outage-mode methods in a mobile or field hospital body
- **How:** Deployable field care that remains usable with expansions stowed and with communications lost.
- **Benefit (estimate):** Care continuity, not a bandwidth number.
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** Disaster-response and military-medical upfitters (military kept general). Export review if sold as a defense item.
- **Prior-art risk (quick):** Mobile hospitals are known. Same NP-1 combination and obvious-risk.
- **Scores (est.):** Money 2 × Ease 2 × Claim 2 = **8**
- **Filing:** Existing NP-1 draft (care and outage-mode embodiments).
- **Path (project, 7:09 PM): REINVENT.** the NP-1 design, which upfitters can build.

#### 43. Cold-Core floating ice platforms and barges

- **Sector:** Transport / industrial
- **Method(s):** NP-2 fibre-ice module with buoyancy cells and passive thermosyphons
- **How:** A floating fibre-ice platform or barge with reserve buoyancy and passive cooling.
- **Benefit (estimate):** Claims are in the NP-2 draft. Not re-simulated here.
- **Market (public):** Not independently sized this pass (sits inside marine structures; shipbuilding figures are in use 22).
- **Likely buyers / licensees:** Marine contractors, cold-region and floating-structure firms.
- **Prior-art risk (quick):** Close art on ice plus thermosyphons (Lea, Husebye, Bishop). NP-2 claim 1 is already obvious-risk and needs the listed fixes.
- **Scores (est.):** Money 2 × Ease 2 × Claim 2 = **8**
- **Filing:** Existing NP-2 draft (floating-module embodiments), after listed fixes.
- **Path (project, 7:09 PM): REINVENT.** the NP-2 design (Cold-Core platform).

#### 44. Warmcrete pontoons and warm-water marine structures

- **Sector:** Transport / industrial
- **Method(s):** NP-2 Warmcrete: foam-cored fibre-reinforced geopolymer or UHPC pontoon
- **How:** A warm-water foam pontoon or marine structure distinct from the fibre-ice module.
- **Benefit (estimate):** Claims are in the NP-2 draft. Not re-simulated here.
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** Marine and civil-marine contractors.
- **Prior-art risk (quick):** Foam pontoons and UHPC marine structures exist. The drafted combo is the hook.
- **Scores (est.):** Money 2 × Ease 2 × Claim 2 = **8**
- **Filing:** Existing NP-2 draft (warm-water pontoon embodiments).
- **Path (project, 7:09 PM): REINVENT.** the NP-2 design (Warmcrete pontoon).

#### 45. Trains and rail onboard compute and thermal

- **Sector:** Transport
- **Method(s):** Hold-until-change compute and look-ahead thermal methods on a rail vehicle
- **How:** Apply the vehicle-computer methods to onboard rail electronics, without claiming traction control.
- **Benefit (estimate):** Not simulated. Qualitative / transferred only.
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** Rail-vehicle and onboard-electronics vendors.
- **Prior-art risk (quick):** Onboard rail computers and thermal systems are known. Same combination hook. Certification is slow.
- **Scores (est.):** Money 2 × Ease 2 × Claim 2 = **8**
- **Filing:** Chip provisional (on-board computing and thermal embodiments).
- **Path (project, 7:09 PM): IMPROVE.** Rail OEMs; license.

#### 46. Home and residential batteries

- **Sector:** Consumer / energy
- **Method(s):** Hold-until-change telemetry and look-ahead thermal control of a stationary home pack. Not the excluded renter charging chest.
- **How:** Event-flagged reporting and predictive thermal control on a residential battery.
- **Benefit (estimate):** Not simulated. Qualitative only.
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** Home-battery and inverter vendors.
- **Prior-art risk (quick):** Home-BESS telemetry is known. Weak as a stand-alone patent; keep as a dependent harsh-environment claim. Explicitly exclude NP-7 subject matter.
- **Scores (est.):** Money 2 × Ease 2 × Claim 2 = **8**
- **Filing:** Harsh-environment $65 provisional (telemetry and thermal only). This is not the renter charging-chest idea, which is excluded.
- **Path (project, 7:09 PM): IMPROVE.** Mature vendors; license telemetry.

#### 47. Construction and aerial-work platforms

- **Sector:** Industrial / transport
- **Method(s):** NP-1 ordered independent-channel interlocks on a boom or lift
- **How:** Apply the same lift-interlock sequence to a mobile aerial-work or construction platform.
- **Benefit (estimate):** Safety, not a bandwidth number. Only if the NP-1 text supports it or new matter is added before filing.
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** Aerial-lift and construction-equipment makers.
- **Prior-art risk (quick):** Aerial-lift interlocks are a mature, heavily patented field. High obvious-risk. Add only if a real gap remains after a dedicated search.
- **Scores (est.):** Money 2 × Ease 2 × Claim 2 = **8**
- **Filing:** Existing NP-1 draft, as additional deployable-platform embodiments, if supported by the present text or added as new matter before filing.
- **Path (project, 7:09 PM): REINVENT.** the NP-1 platform design. A support check is needed first.

#### 48. Aircraft and avionics high-speed links

- **Sector:** Transport / space-adjacent
- **Method(s):** Hold-until-change high-speed link and last-value hold, described generally
- **How:** A general avionics or aircraft computing link that holds a last valid value and reduces emission while unchanged.
- **Benefit (estimate):** Not simulated.
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** Avionics suppliers, only after export-control review.
- **Prior-art risk (quick):** Avionics buses and optical aircraft links are known. Export-control risk if particularized. Keep general. Do not file an aerospace-specific case until review.
- **Scores (est.):** Money 2 × Ease 1 × Claim 2 = **4**
- **Filing:** Chip provisional, general civil interconnect embodiment only. The airborne military form goes in the separate military application under use 32, worded generally (5:11 PM). Export-control review before any aerospace-specific filing or outreach.
- **Path (project, 7:09 PM): IMPROVE.** Avionics suppliers; license only after export review.

#### 49. Unmanned vehicles (general only)

- **Sector:** Transport / defense (general only)
- **Method(s):** Vehicle-computer latch and gating methods on an unmanned vehicle, described generally, no platforms or weapons
- **How:** Apply the same on-board computing and thermal look-ahead methods, in general terms, to an unmanned vehicle.
- **Benefit (estimate):** Not simulated. Qualitative / transferred only.
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** Unmanned-vehicle computer suppliers. Defense variants only after export review, and only in general terms (separate military application, 5:11 PM).
- **Prior-art risk (quick):** Unmanned-vehicle computers are known. Hook is the same latch combination. Do not particularize a weaponized or classified system.
- **Scores (est.):** Money 2 × Ease 1 × Claim 2 = **4**
- **Filing:** Chip provisional (civil T1 vehicle-computer embodiments). The rugged or military form goes in the separate military application under use 32, worded generally (5:11 PM). No named platforms or weapons.
- **Path (project, 7:09 PM): IMPROVE.** Vehicle-computer suppliers; license.

#### 50. Satellites, spacecraft and orbital compute (short version)

- **Sector:** Space
- **Method(s):** NP-5 dawn-dusk orbital compute with optical downlink and no power beaming; alternative energy return packs
- **How:** Offload latency-tolerant ground jobs to solar-powered orbital compute, or charge packs in orbit and return them.
- **Benefit (estimate):** Drafted, but scored WEAK in the 16 Nov 2026 review (US7611097B2, Suncatcher, Starcloud, SpaceX AI1). Not re-simulated.
- **Market (public):** Not independently sized this pass.
- **Likely buyers / licensees:** Space-compute start-ups, if the filing is kept.
- **Prior-art risk (quick):** Crowded and export-flagged. project chose to keep a short version (5:11 PM); the WEAK rating stands.
- **Scores (est.):** Money 1 × Ease 1 × Claim 1 = **1**
- **Filing:** NP-5, kept as a short satellite and orbital compute version (5:11 PM). WEAK and export-flagged in the 16 Nov 2026 review. Do not mix into the chip application.
- **Path (project, 7:09 PM): REINVENT.** the NP-5 system, but WEAK, capital-heavy and export-flagged: the lowest feasibility.

### 2.3 Below the cut (explicit uses, not in the 50)

These are real existing products the methods could touch, but they ranked below 50 on money potential, or are especially weak on prior art. Per the 5:11 PM decision, the weaker **consumer** items marked below now have short chip-provisional paragraphs in `EMBODIMENT-USES.md` (section "Additional consumer embodiments"). The other rows still have none.

| Existing use | Why it sits below 50 | If ever staged, likely filing | Path (7:09 PM) |
|---|---|---|---|
| Wearables (watches and bands) | Smaller money; same T1 latch methods as phones | Chip provisional, staged (5:11 PM) | IMPROVE — closed SoCs; license |
| Set-top boxes, streaming sticks and home gateways | Smaller money; SoC-only, like TVs | Chip provisional, staged (5:11 PM) | IMPROVE — SoC-only; license |
| Digital signage and monitors | Same SoC-only limit as TVs | Chip provisional, staged (5:11 PM) | IMPROVE — SoC-only; license |
| Cameras and image sensors (fire-on-change) | **High prior-art risk** — event-based sensors already fire only on change (e.g. US11317045B2) | Do not file separately | IMPROVE (do not file) — crowded |
| LiDAR | **High prior-art risk** — pulsed lasers are the baseline | Do not file separately | IMPROVE (do not file) — crowded |
| Quantum interconnects (classical control links only) | Crowded photonics; no unique mapping found | Do not file separately now | IMPROVE (do not file now) |
| Semiconductor fab parks (Swiftforge) | Borderline WEAK; better as know-how | NP-6, pause as a patent bet | REINVENT (the NP-6 design) — paused, know-how |
| Cold-chain warehouses and refrigerated stores | Real Cold-Core fit, but overlaps uses 23–24 | NP-2 | REINVENT (Cold-Core store) — overlaps uses 23–24 |
| Desalination preheat from waste heat | Mentioned as a heat-reuse offtake, small unique claim | NP-4, as an offtake example | IMPROVE — offtake example |
| Home routers and Wi-Fi access points | Weak SoC-only fit | Chip provisional, staged (5:11 PM) | IMPROVE — SoC-only; license |

### 2.4 IMPROVE vs REINVENT (project, 7:09 PM)

**IMPROVE** = license the methods into an existing product. **REINVENT** = project builds the version with all the tech (short/long paths, hold latch, latch-driven gating, predictive power/cooling, glass/light base, board/tray/rack, Cold-Core and the other NP designs), designed by the owner and built by partners. Reasons weigh performance gain, money, time to market, cost, supply risk, prior-art crowding and solo-inventor feasibility.

- **REINVENT (14):** 2, 3, 4, 8, 22, 24, 35, 36, 37, 42, 43, 44, 47, 50.
- **IMPROVE (36):** all the others.
- **Most practical reinvents for a solo inventor:** 24 (Cold-Core store, low-tech), 4 (rack, standard parts), 3 (campus). **Highest gain but hardest:** 2 (prism memory) and 8 (CPU), both needing a manufacturing partner. **Weakest:** 50.
- Every reinvent is still filed as an embodiment set; reinventing does not change the filing plan.
- The chart marks reinvent bars with hatching and [R].

---

## 3. Chart

All 50 ranks by money potential, with REINVENT items hatched and tagged [R] (7:09 PM): `top50-money-potential.png` in this folder (regenerated at the final recheck with the 5:11 PM labels by `make_top50_chart.py`). Earlier charts: `top20-money-potential.png` and `top10-money-potential.png` (superseded, kept for the record).

---

## 4. Filing map (cheap-first)

Nothing is filed until project says so. This is only a map. Staging text is in `EMBODIMENT-USES.md`.

**A. One unfiled chip / prism provisional — $65 when the owner files it (first).**
Uses 1, 2, 4–6, 8–17, 20, 27–31, 34, 38–40, 45, 48 and 49 (civil forms), plus the weaker consumer also-rans (5:11 PM: wearables, set-top boxes / gateways, home routers / Wi-Fi, digital signage / monitors). Include group F rack control. Keep brand names out of the claims. The base / board / tray / rack upgrades are now written in `../prism-concept/base-v6/BASE-v6.md` (claim groups G–J, §1.4 embodiment tables, combination tiers). Per the prior-art pass (`../searches/PRIOR-ART-AND-TM-2026-11-16.md`), counsel should tie independent claims to the five combinations not found there, and list glass core / photonic tiles / shared lasers as embodiments only.

**B. Unfiled NP-4 Wellspring — fold before filing.**
Uses 3, 25, 33, and hospital-plant overlap in use 41. Add the already-listed NP-4 fixes (heat pump, store size, interconnection definition).

**C. Unfiled NP-2 Cold-Core / Warmcrete — fold before filing.**
Uses 23, 24, 43, 44, and ice-store overlap in uses 3 and 41. Add the listed wording fixes.

**D. One new $65 provisional for harsh-environment latch telemetry — after the chip date is locked.**
Uses 7 (conventional-plant part only), 18, 19, 21, 26 and 46. **Do not put this in the chip application.**

**D2. Separate reactor filing (5:11 PM split).** The advanced-reactor subsystem material from use 7 and `../reactor-and-portfolio/REACTOR-CONCEPTS.md` goes in its own filing, to limit DOE review (AEA §151). Watch the AEA 180-day window (~mid-May 2027 for the 16 Nov 2026 reactor ideas); counsel should confirm it.

**E. Existing drafts, not new ideas:** NP-1 after its fixes — uses 35, 36, 37, 42, and 47 only if support or new matter is added (SPLITBAY deadline before 7 Nov 2027). **Pause NP-3** (use 22) for export review. **NP-5 kept as a short version** (use 50, 5:11 PM). Treat NP-6 (fab parks, below the cut) as know-how. Military models and use 32 (general rugged, vehicle, shipboard, airborne and unmanned forms, including the military forms of uses 48 and 49) stay in a **separate** application, worded generally, with no named platforms or weapons (5:11 PM).

**F. Do not file separately:** cameras, LiDAR, in-chip use of raw shells / fats / obsidian, microchannel heat exchangers alone, thermoelectric layers in the tower, NP-7, the paused scripture app and film.

---

## 5. How to add to this living list

Add a row, do not rewrite the file unless the inventory itself changes.

1. State whether the method is **project’s conception** (quote or date it) or an **implementation option**.
2. Name the **existing product** it would improve, and one line on how. List the use explicitly; do not bury it inside another row.
3. Give a benefit only if it is simulated or clearly labelled as an estimate. Never invent a number, and never move a number from another product.
4. Add a market size only with a source URL and the date opened. If sources conflict, say so.
5. Quick prior-art note (what was opened, or “not checked”).
6. Write a short generic embodiment paragraph in `EMBODIMENT-USES.md`, with a target filing, and no brand names.
7. Rescore M, E, C and, if money potential changes the ranking, refresh `top50-money-potential.png` (`make_top50_chart.py`) and the date line at the top.
8. Done at the final recheck: `../prism-concept/base-v6/` is written. Uses 1, 2, 4, 10, 11 and 14 point to it for the base, board, tray and rack embodiments. Keep its numbers in that file, and do not copy them onto other products.

---

## 6. Sources (opened 16 Nov 2026 PT unless noted)

Internal (not edited): `../../CHECK-SUMMARY-2026-11-16.md`; NP-1–NP-6 abstracts in `../../03-nonprovisionals/`; `../IDEA-PRISM-OPTICAL-STACK.md`; `../prism-concept/gpu-v5/GPU-v5.md`; `../prism-concept/ceiling-v4/CEILING-v4.md`; `../prism-concept/SECTION23_17.md`; `../prism-concept/SECTION23_18.md`; `../reactor-and-portfolio/REACTOR-CONCEPTS.md`; `../reactor-and-portfolio/PORTFOLIO-RUNDOWN.md`.

Market and art (public), including sources already used in the 16 Nov 2026 top-10 pass:

- HBM: https://www.researchandmarkets.com/reports/6288341/high-bandwidth-memory-hbm-market-size-share ; https://news.skhynix.com/en/2026-market-outlook-focus-on-the-hbm-led-memory-supercycle/
- DRAM 2025: https://my.idc.com/getdoc.jsp?containerId=US53447526
- NAND 2025: https://my.idc.com/getdoc.jsp?containerId=US53447626 ; 2026 Gartner: https://www.gartner.com/en/documents/7118030
- Liquid cooling (figures conflict): https://www.prnewswire.com/news-releases/data-center-liquid-cooling-market-to-reach-usd-29-5-billion-by-2033-as-ai-revolution-reshapes-global-infrastructure-302794905.html ; https://www.mordorintelligence.com/industry-reports/data-center-liquid-cooling-market
- Data-centre investment: https://www.datacenterdynamics.com/en/news/colliers-data-center-investment-tops-580-billion-beating-oil-investment-for-the-first-time/
- CPO / transceivers: https://www.cioe.cn/mail/2026/20260610-CPO-EN/20260610-CPO-EN.html ; https://www.trendforce.com/presscenter/news/20260420-13017.html
- Smartphones: https://www.grandviewresearch.com/industry-analysis/smart-phone-market
- TV hardware: https://www.grandviewresearch.com/industry-analysis/television-market-report
- Game consoles (figures conflict): https://www.grandviewresearch.com/industry-analysis/gaming-console-market ; https://www.mordorintelligence.com/industry-reports/gaming-console-market
- Auto electronics: https://www.thebusinessresearchcompany.com/report/automotive-electronics-global-market-report
- EV BMS: https://www.fortunebusinessinsights.com/electric-vehicle-battery-management-system-market-113890
- Shipbuilding (figures conflict): https://www.thebusinessresearchcompany.com/report/ship-building-global-market-report
- Power-generation equipment: https://www.fortunebusinessinsights.com/power-generation-equipment-market-116070
- HVAC equipment: https://www.thebusinessresearchcompany.com/report/heating-ventilation-and-air-conditioning-hvac-equipment-global-market-report
- Thermal energy storage: https://www.researchandmarkets.com/reports/6163771/thermal-energy-storage-market-report
- Grid-scale / utility BESS (figures conflict): https://www.grandviewresearch.com/industry-analysis/grid-scale-battery-storage-market ; https://www.usdanalytics.com/industry-reports/utility-scale-battery-energy-storage-systems-market
- Medical imaging equipment (figures conflict): https://store.frost.com/growth-opportunities-in-the-global-medical-imaging-industry-2026.html ; https://www.thebusinessresearchcompany.com/report/medical-imaging-equipment-global-market-report
- Event-camera prior art: https://patents.google.com/patent/US11317045B2
- 37 CFR 1.29: https://www.ecfr.gov/current/title-37/chapter-I/subchapter-A/part-1/subject-group-ECFR4c9a3a1a4f0d7cc/section-1.29
- Reactor, fibre, AEA and heat-reuse sources: `../reactor-and-portfolio/REACTOR-CONCEPTS.md` and `../prism-concept/SECTION23_18.md`

---

## 6a. Export-control correction (fresh pass, 16 Nov 2026)

**Singapore and Malaysia both now need export licences for advanced chips.** Under the BIS interim final rule of 16 Nov 2026, a licence is required for advanced computing items to Indonesia, Malaysia, Singapore, Thailand and Brazil, unless the end user's ultimate parent is US-headquartered (with reporting). The rule takes effect on Federal Register publication ([BIS IFR](https://www.bis.gov/media/documents/rin-0694-ak50.pdf); [KPMG](https://kpmg.com/us/en/taxnewsflash/news/2026/11/commerce-advanced-semiconductor-export-controls.html)). Any earlier note in this project that treats Singapore or Malaysia as a simple friendly site for making or selling the advanced tiers should be read with this licence requirement. `../research/MARKET-SUPPLY-2026-11-16.md` (§ friendly countries) still lists both without the licence note; it was **not edited** in this pass (flagged in the fresh-sim report). One public summary listed four countries instead of five; the BIS text is the authority. Not legal advice; counsel to confirm.

## 7. Not found or not checked this pass

- Attorney fees, bench-demo cost, and any comparable licence for a solo inventor’s optical-memory concept.
- Independent 2026 market sizes for many mid- and lower-rank uses (tablets, laptops, PCs, telecom equipment, DPUs, FPGAs, trucks, rail, district heat, industrial fibre, home batteries, construction platforms, avionics, satellites, defense, hospital energy, field hospitals, pontoons). Those rows say “not independently sized this pass.”
- Dedicated simulations for any use other than the existing chip, GPU, ceiling/rack, materials and reactor-campus studies. All other benefit lines are qualitative or transferred estimates.
- Full prior-art searches (MEMSYS 2019 still to be read in full; end-stage search still scheduled before a lawyer). Several new uses had only a quick or inherited prior-art note.
- Crab-shell, eggshell and hydroxyapatite conductivities (still not found numerically; see §23.18).
- 28 U.S.C. 1498 implications for NP-3.
- base-v6 written results (folder exists; study not yet written into this list).

*End of current revision. Next expected addition: base / board / tray / rack from `../prism-concept/base-v6/`, after project answers the four questions.*


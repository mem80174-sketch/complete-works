# Improved Design: Devices and computing

## 1. Summary

Largest hardware family (45 REGISTER entries, 382 Step 4 catalog items, 320 verified rows in TESTED.csv) spanning AI rack architecture, HoldGate/TwinPath sparse transfer skipping (#001), Cone intake (#002), H-tree superlink (#009), liquid cooling fin blocks (#013), air-gap computing (#019), quantum computing (#020-#024), custom numeric formats/chips (#027-#045), and consumer consoles. Whole-rack simulation draws 116.9 kW vs 120.0 kW for NVIDIA GB200 NVL72 on outlier-heavy AI traffic (winning on power and physical security), while drawing 123.0 kW on ordinary FP8 traffic (losing) and running ~11x slower in CPU-only software without custom silicon.

- **REGISTER entries in family:** 45
- **Step 4 catalog items in family:** 382
- **Verified rows in `10-step4/step4-dayone-2026-12-31/TESTED.csv`:** 320 (mixed: 134, about even: 51, loses: 50, depends on an unmeasured property: 35, matches standard practice: 27, beats: 8, depends on unmeasured property: 5, loses on heat: 1)
- **Step 4 hub-fair top combinations listed:** 8

## 2. All Original Options, Variants, Choices, and Tiers

Every original item, option, variant, and tier is preserved intact below. Engineering improvements in Section 4 are added alongside these choices rather than replacing them.

Original tiers preserved: (1) Software-only HoldGate/TwinPath + standard x86/GPU racks; (2) Custom ASIC/chiplet rack with direct-to-chip water/PG25 microchannel cooling + air-gap security; (3) Experimental optical/quantum/GEM/HyperID tier (research only until lab-characterized).

| # | Invention / Option Name | Status | Filing Reference(s) | Verified Test Outcome(s) |
| ---: | --- | --- | --- | --- |
| 1 | HoldGate and TwinPath (#7 to #10) | Filed | 64/205,038;64/209,196;64/224,714 | about even; depends on an unmeasured property; loses |
| 2 | Cone intake (#438) | Filed | 64/205,050;64/209,206;64/224,714 | about even; beats; loses |
| 3 | Multi-lane signal paths inside a computing package | Filed | 64/205,061;64/209,206;64/224,714 | about even; beats; depends on an unmeasured property |
| 4 | Rack-edge storage (#439) | Filed | 64/205,065;64/209,206;64/224,714 | about even; mixed |
| 5 | Material regions and rack frame (#440) | Filed | 64/205,075;64/209,206;64/224,714 | about even; beats; depends on an unmeasured property |
| 6 | Control layer (#441) | Filed | 64/205,084;64/209,206;64/224,714 | about even; beats; depends on an unmeasured property |
| 7 | Flood, empty and seal enclosures (#146) | Filed | 64/205,090;64/209,206;64/224,714 | about even; beats; loses |
| 8 | Color-coded optical processor core (#268 to #285) | Filed | 64/206,028;64/209,170;64/224,714 | see family/system tests or not yet individually tested |
| 9 | H-tree superlink (#286 to #293) | Filed | 64/206,175;64/209,170;64/224,714 | about even |
| 10 | Super cable and Superunit (#264, #265) | Filed | 64/205,358;64/209,170;64/224,720;64/225,569 | mixed |
| 11 | Crystal unit (#399, with #380 and #381) | Filed | 64/210,233;64/225,569 | about even |
| 12 | Plug-in memory stick (#378, #448) | Filed | 64/210,235;64/225,569 | see family/system tests or not yet individually tested |
| 13 | Liquid cooling fin block (#400) | Filed | 64/209,221;64/224,715 | about even; depends on an unmeasured property; loses |
| 14 | Gel computing (the Hyperid all-in-one) | Filed | 64/224,723 | about even; depends on an unmeasured property; depends on unmeasured property |
| 15 | HyperID standalone | Filed | 64/224,720 | about even; depends on unmeasured property; same as gel computing versions |
| 16 | GEM, gel energy matter | Filed | 64/224,720;64/235,581 | about even; depends on an unmeasured property; depends on unmeasured property |
| 17 | Crystal hyperlink | Filed | 64/224,723;64/225,565 | mixed |
| 18 | LightGate | Filed | 64/224,723 | depends on an unmeasured property; mixed |
| 19 | Air-gap computer (#450) | Filed | 64/224,723;64/218,343 | matches standard practice; wins |
| 20 | Chaos cooling paths (#410 to #437, 28 placements) | Filed | 64/224,723;64/224,727 | depends on an unmeasured property; loses |
| 21 | Heat-activated split cells (#379) | Filed | 64/225,565;64/224,725 | depends on an unmeasured property; loses; mixed |
| 22 | Self-refilling lanes (#386) | Filed | 64/225,565;64/224,725 | about even; depends on an unmeasured property; loses |
| 23 | Tiny BA seed (#49) | Filed | 64/225,565 | beats baseline; depends on an unmeasured property; mixed |
| 24 | Four-mode computing and shared memory pool | Filed | 64/225,561 | see family/system tests or not yet individually tested |
| 25 | Tamper-protected potted cores | Filed | 64/225,561;64/224,714;64/224,715;64/224,716 | see family/system tests or not yet individually tested |
| 26 | AI vision (#385) | Filed | 64/224,720;64/225,561 | about even |
| 27 | Zero-drift HoldGate tensor engine (the gpu Cuda software tpu hybrid) | Filed | 64/235,581 | mixed |
| 28 | Overflow lane (shoulder lanes used only in jams) | Filed | 64/235,581 | matches standard practice; mixed |
| 29 | Sandwiched lanes and Collatz folding | Filed | 64/235,581 | about even; mixed |
| 30 | 3D conical X-hub | Filed | 64/235,581 | about even; matches standard practice |
| 31 | Sub-level rounding underlanes | Filed | 64/235,581 | matches standard practice; mixed |
| 32 | Tiny negative-exponent scaling and power jumps | Filed | 64/235,581 | about even; mixed |
| 33 | Roots, veins and Flashpoints | Filed | 64/235,581 | matches standard practice; mixed |
| 34 | Three-tier interconnect | Filed | 64/235,581 | about even; depends on an unmeasured property; depends on unmeasured property |
| 35 | 4 K quantum computer | Filed | 64/224,718 | loses; mixed |
| 36 | Open-middle trapped-ion quantum computer | Filed | 64/224,718 | depends on an unmeasured property |
| 37 | Pure 3D all-photonic quantum computer | Filed | 64/224,718 | depends on an unmeasured property |
| 38 | Trapped-ion and qubit devices (#341, #36) | Filed | 64/225,563 | depends on an unmeasured property |
| 39 | Hex game console | Filed | 64/219,979;64/224,730;64/225,569 | about even; depends on an unmeasured property; loses |
| 40 | All-in-one display | Filed | 64/224,732 | about even; mixed |
| 41 | Floating console | Filed | 64/235,581 | loses; mixed |
| 42 | Levitation core | Filed | 64/225,563 | loses |
| 43 | Probe stack and golden-ratio timing | Filed | 64/225,565 | about even; depends on an unmeasured property; loses |
| 44 | Two-note trumpet (#449) | Filed | 64/225,565 | loses |
| 45 | Prism-face spacer | Filed | 64/209,410 | about even |

## 3. Recommended Configuration

| Deployment Tier | Recommended Configuration | Evidence Status |
| --- | --- | --- |
| **Tier 1 — Proven Production Rack** | HoldGate + TwinPath sparse zero-skipping (50.04% zero-transfer reduction measured on CPU) + graded plain-fin-to-elliptical-pin direct-to-chip water cold plates (4-6% thermal gain, 1.69 W vs 2.0 W pump power) + Air-Gap Computer (#019) + Keyed Sensor Admission (1.64 us latency). Exclude salt cooling, potting, and chaos paths. | Wins / Mixed (TESTED.csv) |
| **Tier 2 — Custom AI ASIC / Outlier-Heavy Rack** | Tier 1 + custom silicon supporting outlier-aware numeric format + H-tree superlink + Rack-Edge Storage (#004). Targets 116.9 kW vs 120.0 kW GB200 NVL72 on outlier-heavy AI workloads. | Mixed (wins on outlier-heavy AI; loses on plain FP8 without ASIC; TESTED.csv) |
| **Tier 3 — Cryogenic Quantum & Unmeasured Materials** | Molded lopsided-yet-uniform qubits (0% frequency collisions in sim vs 22.5% baseline) operated at dilution-fridge 15-20 mK (NOT 4 K for 5 GHz qubits), plus GEM/LightGate/HyperID pending lab validation. | Depends on unmeasured properties (TESTED.csv) |

## 4. Engineering Improvements

| Improvement | What Changes | Engineering Rationale | Grounding / Test Status |
| --- | --- | --- | --- |
| **Graded Plain-Fin to Elliptical-Pin Cold Plate with Center-Feed Manifold** | Replace end-to-end flow layout on Liquid Cooling Fin Block (#013) with a center-feed split manifold feeding graded plain fins into elliptical pins (minimum gap >= 0.5 mm for rack/campus plates). | End-to-end flow lost by ~9% (0.0123 K/W vs optimized skived plate). Graded plain fins + elliptical pins gain 4.0-5.9% on chip (matching 2 W baseline at 1.69 W) and 10-14% on rack/campus plates at >= 0.5 mm gap. | Grounded: 10-step4/step4-dayone-2026-12-31/TESTED.csv (Liquid cooling fin block rows) |
| **Strict Thermal Domain Isolation (Remove Solar Salt, Potting, and Chaos Paths from Silicon Racks)** | Keep Solar Salt (#077, 222 C melt), epoxy potting (+50 C junction penalty), and chaotic fluid paths (2-4x pump power) strictly separated from silicon compute nodes; route silicon exclusively to 25-45 C water/PG25 or dielectric loops. | Turning all computing cooling pieces on at once fails thermally (222 C is 137 C above silicon limits). Separating domains eliminates the whole-rack thermal failure mode. | Grounded: 10-step4/step4-dayone-2026-12-31/SAFE-SUMMARY.md & TESTED.csv (whole-rack thermal audit) |
| **Dual-Mode FP8 Bypass + Outlier-Heavy Sparse Path for Custom AI Silicon** | Add a native OCP MXINT8/FP8 fast-path alongside the outlier-aware numeric lane and HoldGate/TwinPath zero-skipper. | Whole rack beats NVIDIA GB200 NVL72 on outlier-heavy AI (116.9 vs 120.0 kW) but loses on ordinary FP8 (123.0 kW); a hardware bypass eliminates overhead on dense FP8 workloads. | **not yet tested** (microarchitecture upgrade targeting the recorded FP8 regression in TESTED.csv) |
| **Dilution-Cryostat (15 mK) Baseline or >100 GHz Qubit Shift for Quantum Track** | Operate 5 GHz molded lopsided-yet-uniform qubits at 15-20 mK (standard dilution fridge) as Option A; reserve 4 K operation (Option B) strictly for future >100 GHz qubits (e.g., spin/photonic/mm-wave). | TESTED.csv proves 4 K operation loses for 5 GHz qubits (~16 stray thermal photons/qubit at 83.35 GHz thermal frequency), whereas molded lopsided qubits cut frequency collisions from 22.5% to 0% in simulation. | Grounded: 10-step4/step4-dayone-2026-12-31/SAFE-SUMMARY.md & TESTED.csv (Quantum rows) |
| **Hex Game Console Power-Budget Cap (180-220 W Mobile-Class SoC + Vapor Chamber)** | Add an efficiency tier for the hex game console using a single 4 nm/3 nm APU capped at 200 W TDP with a flat vapor chamber instead of the 424 W multi-chip stack. | The 424 W hex console loses to Sony PS5 Pro (200-250 W) on power and acoustics; a 200 W tier makes it competitive for living-room thermal envelopes while preserving the high-power enthusiast tier. | **not yet tested** (thermal/power envelope fix targeting the 424 W loss in TESTED.csv) |
| **OCP ORv3 Blind-Mate Liquid & 48 V Busbar Backplane for Superunit (#010)** | Adopt Open Compute Project Open Rack v3 (ORv3) 48 V DC busbars and UQD04 blind-mate liquid quick-disconnects for Superunit (#010) and Plug-in Memory Stick (#012) blades. | Reduces custom connector part count, enables hot-swap serviceability, and simplifies data-center adoption. | **not yet tested** (industry standards & maintainability upgrade (OCP ORv3)) |
| **CXL 3.1 / PCIe Gen6 Protocol Bridge for Rack-Edge Storage (#004) & Memory Stick (#012)** | Expose Rack-Edge Storage and Plug-in Memory Sticks over standard CXL 3.1 coherent memory fabric alongside the proprietary Super Cable option. | Avoids software lock-in and lets unmodified Linux/AI frameworks pool rack-edge memory. | **not yet tested** (interface standardization upgrade (CXL 3.1)) |

### Top Step 4 Cross-Item Combinations

From `10-step4/step4-dayone-2026-12-31/work/family_top_combos.json` (hub-fair combine score; scored by combine matrix unless explicitly listed in `TESTED.csv`):

| Score | Item A | Item B | Test Status |
| ---: | --- | --- | --- |
| 2.3704 | 042: Levitation core | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.3482 | 010: Super cable and Superunit (#264, #265) | 120: Hexformer | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.3280 | 019: Air-gap computer (#450) | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.3200 | 042: Levitation core | HSYLCTL1: the Syldrun control layer running inside the hardware and other invent | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2986 | 014: Gel computing (the Hyperid all-in-one) | 120: Hexformer | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2986 | 015: HyperID standalone | 120: Hexformer | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2985 | 011: Crystal unit (#399, with #380 and #381) | 120: Hexformer | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2730 | 033: Roots, veins and Flashpoints | HSYLCTL1: the Syldrun control layer running inside the hardware and other invent | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |

## 5. Known Weak Spots, Test Misses, and Fixes

All test losses, thermal/mass penalties, and unmeasured dependencies remain fully visible below:

| Weak Spot / Loss | Recorded Evidence (`TESTED.csv`) | Engineering Fix or Scope Boundary |
| --- | --- | --- |
| **Ordinary FP8 AI traffic power loss** | TESTED.csv [loses]: whole rack draws 123.0 kW vs 120.0 kW NVIDIA GB200 NVL72 on ordinary FP8 traffic. | Add native FP8 hardware bypass path (not yet tested) and target outlier-heavy/sparse models where rack draws 116.9 kW. |
| **CPU-only software speed penalty** | TESTED.csv [mixed]: without custom ASIC/GPU kernels, software emulation runs ~11x slower on CPU. | Requires real NVIDIA/AMD GPU CUDA/Triton kernel benchmarks or taped-out ASIC (listed in LEFT-OUT.csv). |
| **Seven losing computing items** | TESTED.csv [loses]: chaos cooling (2-4x pump power), 4 K quantum for 5 GHz qubits (~16 thermal photons), hex console (424 W vs 200-250 W PS5 Pro), floating console, levitation core, two-note trumpet, and salt cooling (222 C melt). | Keep original variants documented as options; exclude from Tier 1/Tier 2 recommended rack; cap console Tier 1 at 200 W; run 5 GHz qubits at 15 mK. |
| **Ten unmeasured-material items** | TESTED.csv [depends on an unmeasured property]: GEM, LightGate, tiny BA seed, open-middle ion & all-photonic quantum, molded qubits, synthetic brain, crystal growth, crystal/HyperID rack. | Do not score; move to Tier 3 research track pending lab characterization of dielectric loss tangent, nanometer mold tolerance, and switching speed. |

## 6. Comparison Against Strongest Real Industry Alternatives

| Industry Baseline | Source | Comparison Summary |
| --- | --- | --- |
| **NVIDIA GB200 NVL72** | NVIDIA published spec; PREDICTIONS-COMPARE.csv PRED-05 (120.0 kW TDP) | Whole rack wins on outlier-heavy AI (116.9 kW) and physical security; loses on ordinary FP8 (123.0 kW) and lacks discrete GPU benchmark. |
| **OCP MXINT8 / FP8 Standard** | Open Compute Project Microscaling spec; PRED-06 (8.25 bits/value) | Custom outlier format wins on outlier RMSE and bit density; loses on CPU speed without custom silicon. |
| **IonQ / Quantinuum / PsiQuantum** | Quantinuum published 99.87% two-qubit gate fidelity; SAFE-SUMMARY.md | Molded lopsided qubits cut simulated frequency collisions from 22.5% to 0%, but cryogenic loss tangent and mold tolerances are unmeasured. |
| **Sony PS5 Pro** | Published 200-250 W console envelope; TESTED.csv | Original 424 W hex console loses on power; 200 W efficiency tier proposed (not yet tested). |

## 7. Build Notes: Parts, Materials, and Making Methods

- **Key Parts & Subassemblies:** Skived/CNC copper cold plates (graded plain + elliptical pin), UQD04 blind-mate manifolds, 48 V DC busbars, FPGA/ASIC interposers, optical transceivers, air-gap diode switches.
- **Materials:** C11000 oxygen-free copper, PG25 or deionized water with corrosion inhibitor, low-loss Megtron-7/8 PCB laminates, high-purity sapphire/silicon for cryogenic qubit molds.
- **Making Methods:** Micro-skiving and 5-axis CNC for cold plates; standard TSMC/Intel/Samsung advanced-node CMOS + CoWoS packaging for ASICs; precision EDM/diamond-turning for qubit molds (untested at nm tolerance).
- **Interfaces & Standards:** OCP ORv3, PCIe Gen6 / CXL 3.1, IEEE 802.3df 800GbE, ASHRAE W3/W4 liquid-cooling guidelines, FIPS 140-3 for air-gap/keyed-admission modules.

## 8. Open Tests Needed

- Real NVIDIA/AMD GPU CUDA and Triton kernel benchmarks (blocked on CPU-only host; LEFT-OUT.csv).
- Live instrumented server-rack power traces under mixed FP8 and outlier-heavy LLM inference.
- Dilution-refrigerator (15 mK) T1/T2 coherence and dielectric loss-tangent measurement of molded lopsided-yet-uniform qubits.
- Lab electrical/optical switching characterization of GEM, LightGate, and HyperID samples.

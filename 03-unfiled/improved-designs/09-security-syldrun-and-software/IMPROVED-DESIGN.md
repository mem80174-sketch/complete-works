# Improved Design: Security, Syldrun and software

## 1. Summary

Hardware-enforced security, physical air-gap isolation, multi-backend GPU software, and common safety firmware (14 REGISTER entries, 114 Step 4 catalog items, 17 verified rows in TESTED.csv). Covers Syldrun containment & Switchoff (#046), CUDA replacement (#047), Hybrid GPU runtime (#048), Security hooks & multi-CUDA fallback SSC/NCC (#049), Crystal wrap & hardware path-cut (#050), Temp-cloud undo (#051), Four-way sensing (#052), Sealed backup containers & color control (#053), Vault bridge (#054), Security hardware (#055), Learning security observer (#056), Keyed sensor admission (#057), Common control firmware (#058), and Sealed Syldrun layers (#059). Key verified wins: Keyed sensor admission (#057) runs at 1.64 us on CPU and Air-Gap Computer (#019) + bursty thermal-door containment win against standard baselines.

- **REGISTER entries in family:** 14
- **Step 4 catalog items in family:** 114
- **Verified rows in `10-step4/step4-dayone-2026-12-31/TESTED.csv`:** 17 (mixed: 9, matches standard practice: 2, about even: 2, depends on an unmeasured property: 1, wins: 1, wins on bursty thermal utilization (bounded below physical door limit): 1, beats: 1)
- **Step 4 hub-fair top combinations listed:** 8

## 2. All Original Options, Variants, Choices, and Tiers

Every original item, option, variant, and tier is preserved intact below. Engineering improvements in Section 4 are added alongside these choices rather than replacing them.

Original security and software tiers preserved: (1) Software-only Syldrun containment + Temp-cloud undo + Multi-backend GPU runtime; (2) Hardware-enforced Keyed Sensor Admission + Vault Bridge + Physical Switchoff relays; (3) Full Sealed Syldrun multi-layer stack + Crystal wrap optical path-cut (pending optical loss testing).

| # | Invention / Option Name | Status | Filing Reference(s) | Verified Test Outcome(s) |
| ---: | --- | --- | --- | --- |
| 46 | Syldrun containment and Switchoff (#42, #65, #255) | Filed | 64/205,101;64/209,170;64/224,714;64/235,581 | see family/system tests or not yet individually tested |
| 47 | Cuda replacement | Filed | 64/205,094;64/209,170 | see family/system tests or not yet individually tested |
| 48 | Hybrid GPU runtime | Filed | 64/225,561 | see family/system tests or not yet individually tested |
| 49 | Security hooks and multi-CUDA fallback (SSC and NCC) | Filed | 64/235,581 | matches standard practice |
| 50 | Crystal wrap and hardware path-cut | Filed | 64/235,581 | depends on an unmeasured property |
| 51 | Temp-cloud undo | Filed | 64/235,581 | matches standard practice; mixed |
| 52 | Four-way sensing | Filed | 64/235,581 | mixed |
| 53 | Sealed backup containers and color control | Filed | 64/235,581 | mixed |
| 54 | Vault bridge | Filed | 64/225,565 | about even |
| 55 | Security hardware | Filed | 64/225,565 | mixed |
| 56 | Learning security observer (#302) | Filed | 64/209,179;64/205,101 | mixed |
| 57 | Keyed sensor admission | Filed | 64/218,343 | wins |
| 58 | Common control firmware and safety module | Filed | 64/218,617 | about even |
| 59 | Sealed Syldrun security layers (#327 and the private Syldrun options) | Trade secret | Unfiled / Trade Secret | mixed |

## 3. Recommended Configuration

| Deployment Tier | Recommended Configuration | Evidence Status |
| --- | --- | --- |
| **Tier 1 — Production Hardware-Software Security Core** | Keyed Sensor Admission (#057, 1.64 us verified CPU latency) + Syldrun containment & physical Switchoff (#046) + Common Control Firmware (#058) + Keyed Full-Plane Hopping on Sealed Backup Containers (#053, visits all 8 planes instead of 2 of 8). | Wins / Mixed (TESTED.csv) |
| **Tier 2 — Multi-Vendor GPU & Transactional Sandbox** | Tier 1 + Hybrid GPU Runtime (#048) & NCC/SSC fallback (#049, 2.5% overhead per 512 ops) + Temp-Cloud Undo (#051) + Independent-Channel Four-Way Sensing (#052). | Matches standard practice / Mixed (TESTED.csv; real GPU kernel benchmark pending) |
| **Tier 3 — Optical & Sealed High-Assurance Track** | Tier 2 + Crystal Wrap & Hardware Path-Cut (#050, ~20 ps switch, pending optical insertion-loss budget) + Sealed Syldrun Layers (#059). | Depends on unmeasured property (TESTED.csv) |

## 4. Engineering Improvements

| Improvement | What Changes | Engineering Rationale | Grounding / Test Status |
| --- | --- | --- | --- |
| **Cryptographically Keyed Full-8-Plane Hopping for Sealed Backup Containers (#053)** | Replace the deterministic 2-of-8 plane hop schedule in the earlier filing with an AES-CTR / ChaCha20 keyed permutation visiting all 8 backup planes uniformly. | TESTED.csv explicitly found the original hop visited only 2 of 8 planes (weakening unpredictability), whereas keyed hopping visits all 8 planes. | Grounded: 10-step4/step4-dayone-2026-12-31/TESTED.csv (Sealed backup containers & color control row) |
| **Orthogonal-Modality Enforcement for Four-Way Sensing (#052)** | Require the 4 sensing channels in #052 to use physically independent modalities (e.g., power-rail current, EM near-field, acoustic/vibration, optical seal) with separate ADC/clock domains. | TESTED.csv proved detection rises from 6% to 48% only when sensors are independent, with little gain when correlated. | Grounded: 10-step4/step4-dayone-2026-12-31/TESTED.csv (Four-way sensing row) |
| **Pair Sub-Microsecond Physical Wrong-Bit Check with Hardware RoT Cryptographic Attestation** | Combine the sub-microsecond physical wrong-bit check and Keyed Sensor Admission (#057, 1.64 us) with standard SPDM / TPM 2.0 / DICE cryptographic attestation. | TESTED.csv notes physical checks win on sub-microsecond speed while losing to cryptographic attestation on subtle tampering in noisy racks; layering both closes both threat classes. | Grounded: 10-step4/step4-dayone-2026-12-31/TESTED.csv (sub-microsecond physical check vs crypto attestation row) |
| **Low-Loss (<0.3 dB) Silicon-Photonics MZI / MEMS Optical Switch Option for Crystal Wrap (#050)** | Specify an optical insertion-loss budget <= 0.3 dB (e.g., MEMS or low-loss SiN MZI switch) for Crystal Wrap path-cut (#050) alongside the fast 20 ps electro-optic option. | TESTED.csv showed a 1 dB optical loss costs 26% link power; minimizing passive insertion loss makes hardware path-cut viable for dense rack links. | Grounded: 10-step4/step4-dayone-2026-12-31/TESTED.csv (Crystal wrap row: 20 ps switch, 1 dB costs 26%); SiN/MEMS option not yet tested |
| **MLIR / OpenCL / Vulkan / Triton Backend Target for CUDA Replacement (#047) & Hybrid Runtime (#048)** | Compile NCC/SSC intermediate representation down to MLIR + Triton/ROCm/Vulkan compute shaders rather than maintaining separate hand-written vendor backends. | Cuts maintenance burden, avoids overclaiming 'CUDA lock broken' before real GPU benchmarks run (flagged in SAFE-SUMMARY.md public audit), and accelerates real AMD/NVIDIA parity testing. | **not yet tested** (compiler architecture upgrade; addresses LEFT-OUT.csv real GPU benchmark gap) |
| **Diverse-Vendor Redundant Safety MCUs on Common Control Firmware (#058)** | Run Common Control Firmware (#058) in lockstep across two diverse microcontroller architectures (e.g., ARM Cortex-R52 + RISC-V) with an independent hardware watchdog relay. | TESTED.csv notes shared failure modes cap N-way redundancy; hardware diversity removes common-mode silicon faults. | Grounded: 10-step4/step4-dayone-2026-12-31/TESTED.csv (shared failures cap redundancy); dual-arch lockstep not yet tested |

### Top Step 4 Cross-Item Combinations

From `10-step4/step4-dayone-2026-12-31/work/family_top_combos.json` (hub-fair combine score; scored by combine matrix unless explicitly listed in `TESTED.csv`):

| Score | Item A | Item B | Test Status |
| ---: | --- | --- | --- |
| 2.1918 | 053: Sealed backup containers and color control | HSYLCTL1: the Syldrun control layer running inside the hardware and other invent | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1746 | 059: Sealed Syldrun security layers (#327 and the private Syldrun options) | 130: Robot medical scans | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1686 | 058: Common control firmware and safety module | HSYLCTL1: the Syldrun control layer running inside the hardware and other invent | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1233 | 058: Common control firmware and safety module | -PODS-FULL: Multi-job rocket pods (swappable multi-room sections, escape p | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1141 | 058: Common control firmware and safety module | 086: Civilian twins (#405) | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1070 | 046: Syldrun containment and Switchoff (#42, #65, #255) | 120: Hexformer | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.0948 | 046: Syldrun containment and Switchoff (#42, #65, #255) | 130: Robot medical scans | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.0882 | 053: Sealed backup containers and color control | 130: Robot medical scans | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |

## 5. Known Weak Spots, Test Misses, and Fixes

All test losses, thermal/mass penalties, and unmeasured dependencies remain fully visible below:

| Weak Spot / Loss | Recorded Evidence (`TESTED.csv`) | Engineering Fix or Scope Boundary |
| --- | --- | --- |
| **Unbenchmarked discrete GPU claims (#047/#048/#049)** | LEFT-OUT.csv & SAFE-SUMMARY.md: NCC/SSC ran on 8-core CPU only; public posts claiming CUDA lock broken need caveat until real GPU benchmarks execute. | Run real NVIDIA H100/B200 and AMD MI300X benchmarks via Triton/ROCm/CUDA before publishing speedup claims. |
| **Shared-failure cap on N-way redundancy (#049)** | TESTED.csv [matches standard practice]: 2.5% overhead per 512 ops, but shared failures cap redundancy. | Use diverse-architecture lockstep MCUs and independent power/clock domains. |
| **Temp-cloud undo (#051) bounded by checker recall** | TESTED.csv [matches standard practice]: protection equals checker recall. | Pair #051 with immutable WORM snapshots and offline Vault Bridge (#054) recovery. |
| **1 dB optical loss penalty in Crystal Wrap (#050)** | TESTED.csv [depends on unmeasured property]: 1 dB optical loss costs 26% optical power. | Target <=0.3 dB MEMS/SiN optical switches or electrical isolation relays where nanosecond cut suffices. |

## 6. Comparison Against Strongest Real Industry Alternatives

| Industry Baseline | Source | Comparison Summary |
| --- | --- | --- |
| **NVIDIA CUDA / AMD ROCm / OpenAI Triton** | Published GPU software stacks; LEFT-OUT.csv | NCC/SSC overhead is 2.5% per 512 ops on CPU; discrete GPU parity is untested. |
| **TPM 2.0 / Caliptra / SPDM Hardware Root of Trust** | TCG / DMTF / OCP standards; TESTED.csv | Keyed sensor admission (1.64 us) wins on sub-microsecond speed; standard crypto RoT wins on subtle noisy-rack tamper detection — best combined. |
| **Commercial Transactional Sandboxes & Air-Gap Data Diodes** | Owl Cyber Defense / standard VM sandboxes; TESTED.csv | Temp-cloud undo matches standard transactional sandboxes; Air-gap computer + Switchoff wins on physical isolation. |

## 7. Build Notes: Parts, Materials, and Making Methods

- **Key Parts & Subassemblies:** Hardware RoT (TPM 2.0 / Caliptra FPGA), solid-state + mechanical Switchoff relays, 4-modality tamper sensors, optical MEMS/MZI path-cut switches, dual-architecture safety MCUs.
- **Materials:** EMI-shielded aluminum/mu-metal enclosures, tamper-evident conformal mesh, optical fiber patch harnesses.
- **Making Methods:** Secure supply-chain SMT PCB fabrication, formal verification / Rust / MISRA-C firmware builds, hardware-in-the-loop fault injection.
- **Interfaces & Standards:** FIPS 140-3 Level 3/4, Common Criteria EAL4+, DMTF SPDM, IEC 61508 SIL-3 (safety firmware), OpenSSF SLSA Level 3.

## 8. Open Tests Needed

- Real NVIDIA and AMD GPU kernel benchmarks comparing NCC/SSC against native CUDA, Triton, vLLM, and TensorRT-LLM (LEFT-OUT.csv).
- Optical insertion-loss and 20 ps switching endurance bench test for Crystal Wrap (#050).
- Red-team physical fault-injection and side-channel testing of Four-Way Sensing (#052) and Keyed Sensor Admission (#057).

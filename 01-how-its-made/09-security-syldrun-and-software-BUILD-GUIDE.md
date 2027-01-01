# Build Guide: Security, Syldrun, and Software

## 1. What It Is

This family covers 14 hardware-enforced security, containment, and cross-vendor software inventions: the Syldrun defensive containment system for malicious software agents, physical Switchoff and optical path-cut (Crystal Wrap), keyed sensor admission, four-way physical tamper sensing, a GPU program migration software bridge (Hybrid GPU Runtime with NCC/SSC fallback), transactional temp-cloud undo, air-gap computing, and common control/safety firmware.

## 2. Materials

| Subsystem | Commercial / Standard | Middle / High-Assurance | Best / Sealed & Optical |
| --- | --- | --- | --- |
| Security hardware & Switchoff | Standard FR-4 PCB; TPM 2.0 / Caliptra FPGA root of trust; solid-state + mechanical cutoff relays | EMI-shielded 6061-T6 aluminum enclosure; conformal tamper-evident trace mesh; independent watchdog MCU | Mu-metal + aluminum dual-shielded enclosure; 4-modality tamper sensors (light, pressure, temp, mesh continuity); optical MEMS/MZI path-cut switches |
| Software & firmware stack | Rust / C++20 / MISRA-C; Linux hardened kernel / microkernel; LLVM/MLIR compiler passes | Formally verified safety kernel (seL4 / Rust); SLSA Level 3 reproducible builds; signed DMTF SPDM attestation | Hardware-enforced sealed-zone translator + deterministic fallback scheduler + immutable ROM bootloader |

## 3. Parts List (BOM)

| Subsystem | Key Parts | Source Reference |
| --- | --- | --- |
| Syldrun Containment & Switchoff (Specs 15, 19) | Hardware Root of Trust (TPM 2.0 / Caliptra FPGA), isolated sandbox compute node, dual-stage physical Switchoff relay (solid-state + mechanical air-gap), out-of-band audit logger, keyed sensor admission gate | Specs 15, 19 |
| Four-Way Tamper & Crystal Wrap (#050, #052) | Optical intrusion photodiode, internal pressure/barometric sensor, thermal-shock thermistor, conductive tamper mesh, optical MEMS or MZI path-cut switch (~20 ps switch target) | `03-unfiled/improved-designs/09-security-syldrun-and-software/IMPROVED-DESIGN.md` |
| GPU Migration Bridge (Spec 14) | Sealed-zone instruction translator, intermediate representation (IR) normalizer, NCC/SSC deterministic fallback dispatcher, multi-vendor backend drivers (CUDA/ROCm/Vulkan/native) | Spec 14 |
| Common Control & Safety Firmware (Spec 36) | Dual-lockstep safety MCU (e.g., TMS570 / STM32H7), hardware watchdog timer, isolated CAN-FD/Ethernet PHYs, physical E-stop relay driver | Spec 36 |

## 4. How Each Part Is Made

- **Security PCBs & enclosures:** Fabricate multi-layer PCBs through audited SMT lines with buried tamper-mesh inner layers; CNC-machine EMI-gasketed aluminum/mu-metal housings; pot key-storage zones with opaque tamper-evident epoxy.
- **Software bridge & firmware:** Build translator and runtime using reproducible CI pipelines (OpenSSF SLSA Level 3); compile safety firmware under MISRA-C / Rust with static analysis and hardware-in-the-loop (HIL) fault injection.
- **Optical path-cut module:** Mount off-the-shelf or SiPh MZI/MEMS optical switch inside sealed ferrule housing wired directly to the hardware tamper trigger.

## 5. Step-by-Step Assembly

1. **Hardware Root of Trust & Switchoff:** Solder RoT FPGA/TPM, watchdog MCU, and series solid-state + mechanical Switchoff relays onto the main security board. Wire tamper-mesh enclosure switches to the non-maskable zeroize/cutoff pin.
2. **Provisioning:** Flash signed immutable bootloader and Common Control Safety Firmware (Spec 36) over JTAG, then permanently blow JTAG/debug disable fuses.
3. **Syldrun & Keyed Sensor Admission:** Deploy sandboxed runtime container/VM behind the keyed sensor admission verifier (1.64 us measured CPU latency in repo benchmark); route all external I/O through the physical Switchoff bus.
4. **GPU Bridge setup:** Install sealed-zone translator and vendor backend runtime; configure NCC/SSC fallback threshold (2.5% measured overhead per 512 ops in repo test).

## 6. How to Test It and What "Working" Looks Like

- **Keyed Sensor Admission test:** Replay forged, stale, and valid sensor packets; working means 100% of unauthenticated packets drop at the gate with ~1.64 us verification latency on valid packets.
- **Switchoff & tamper test:** Trigger each of the 4 tamper modalities (open lid, cut mesh, light flash, thermal shock); working means mechanical + solid-state Switchoff severs power/data links and zeroizes volatile keys within target cutoff time.
- **GPU Bridge test:** Run identical compute kernels across vendor A and vendor B GPUs via the translator; working means bit-compatible outputs and clean fallback on unsupported ops (full native CUDA/Triton/vLLM/TensorRT-LLM head-to-head benchmarks: to be set by testing).
- **Crystal Wrap optical switch test:** Measure optical insertion loss and switching endurance at ~20 ps target (to be set by testing).

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Production Security Core):** Keyed Sensor Admission + Syldrun containment & physical Switchoff + Common Control Safety Firmware (IEC 61508 SIL-3 target).
- **Tier 2 (Middle / Multi-Vendor GPU & Transactional Sandbox):** Tier 1 + Hybrid GPU Runtime with NCC/SSC fallback + Temp-Cloud Undo snapshot layer + independent audit logger.
- **Tier 3 (Best / Optical & Sealed High-Assurance):** Tier 2 + Crystal Wrap optical path-cut + full 4-way tamper sensing + Sealed Syldrun security layers (`04-trade-secrets/dossiers/059-...`).

## 8. Safety Notes

- **Fail-safe cutoff:** Wire Switchoff and E-stop relays as normally-open (de-energize to cut) so loss of control power automatically isolates the system.
- **Key management:** Follow FIPS 140-3 Level 3/4 and Common Criteria EAL4+ practices; never store production private keys in unencrypted flash or repo files.
- **Sandbox containment:** Treat all untrusted software agents as hostile; never bridge the out-of-band audit logger onto the sandbox network.

## 9. Source Files in This Repo

- `02-filed/14-software-bridge-that-migrates-gpu-programs-between-vendor-and-na/spec-14.txt`
- `02-filed/15-defensive-containment-system-for-malicious-software-agents-with/spec-15.txt`
- `02-filed/19-parts-lists-and-assembly-order-for-the-software-containment-cabl/spec-19.txt`
- `02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt`
- `03-unfiled/improved-designs/09-security-syldrun-and-software/IMPROVED-DESIGN.md`
- `04-trade-secrets/dossiers/059-sealed-syldrun-security-layers-327-and-the-private.md`
- `11-software/`
- `10-step4/step4-dayone-2026-12-31/TESTED.csv`

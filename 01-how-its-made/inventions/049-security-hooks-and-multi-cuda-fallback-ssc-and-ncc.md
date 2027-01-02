# Security hooks and multi-CUDA fallback (SSC and NCC)

Adds security to GPU computing and provides a fallback for the main software security system.

[All inventions](../../README.md) | [Build guide](../09-security-syldrun-and-software-BUILD-GUIDE.md) | [Specification](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt) | [Full dossier](../../02-filed/_dossiers/049-security-hooks-and-multi-cuda-fallback-ssc-and-ncc.md)

## How it works

Purpose: give the CUDA work a full security side and give Syldrun a safe fallback that is always available.

The design: all of the security concepts are built into the new code. Syldrun runs native CUDA as well as the replacement, and keeps extra independent CUDA planes cut off from both, as many as needed for coverage. Tracing covers upstream and downstream, and clones, shadows and bots are left behind. A GEM and silicon hybrid, or GEM with the new materials, replaces ordinary silicon and can harden or soften. Later additions are the three-tier interconnect, the crystal wrap and path-cut, temp-cloud undo, four-way sensing and sealed backups with color control. The whole stack includes the egg-pod building security and contract layers.

Filed form: Part VI (NCC) has entry and exit markers, upstream-heavy tracing, decoy doors, a Collatz state gate, slot remapping, a morphing-exit enforcer, HoldGate quarantine and a register scrubber, plus a native and translated CUDA bridge with N cut-off fallback planes. Part VII (SSC) repeats this under the Syldrun control layer with two-way tracing, a formally verified fail-closed policy and owner-perimeter clones, shadows and bots.

Tiers: Tier C, M and P each have three options in both parts ([Spec 60, lines 1118-1137](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1118-L1137), [Spec 60, lines 1927-1975](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1927-L1975)).

Works with: Syldrun containment and Switchoff, the CUDA replacement, Security hardware, the Learning security observer, GEM and the rest of this filing's compute hardware.

## Parts, materials and assembly

Filed parts, assembly, materials and tiers: [Spec 60, lines 2498-2620](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L2498-L2620). Drawings FIG. 14 to 18:. Private security audit: [SECURITY-STACK-FULL-AUDIT-PRIVATE.md](../../03-unfiled/bundle-11-3d-conical-stack-2026-12-27/SECURITY-STACK-FULL-AUDIT-PRIVATE.md).

## Versions, options and tiers

- Nov 18: tiered CUDA and pure hybrids with encryption, a DMZ, mesh keys and cut-off on interference.
- Nov 18 to 19: rerouted shadows, interceptors, mazes and separate safety compute with backups.
- Nov 30: hardware gating of anything that wants to link.
- Dec 22 to 24: Collatz security and slot remapping.
- Dec 27: security hooks, the GEM silicon hybrid and the multi-CUDA fallback.
- Dec 27: the non-secret Syldrun security CUDA (SSC) beside the new CUDA code (NCC), with downstream tracing, clones, shadows and bots.

## Specification details

- [Spec 60, lines 861-964](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L861-L964)
- [Spec 60, lines 967-1020](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L967-L1020)
- [Spec 60, lines 1109-1137](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1109-L1137)
- [Spec 60, lines 1669-1975](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1669-L1975)
- [Spec 60, lines 2498-2620](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L2498-L2620)
- [Spec 60, lines 2974-3039](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L2974-L3039)
- [Spec 60, lines 3058-3180](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L3058-L3180): Claim: A method for operating a secure, fault-tolerant accelerator system (1400, 1500)
- [Spec 14, lines 53-60](../../02-filed/14-software-bridge-that-migrates-gpu-programs-between-vendor-and-na/spec-14.txt#L53-L60)
- [Spec 15, lines 639-648](../../02-filed/15-defensive-containment-system-for-malicious-software-agents-with/spec-15.txt#L639-L648): 5.19 Interceptors; DMZ and mesh keys; optional path protection
- [Spec 15, lines 681-701](../../02-filed/15-defensive-containment-system-for-malicious-software-agents-with/spec-15.txt#L681-L701): 5.22 Separate safety compute, backups, isolated resources, and compute-power as a knob
- [Spec 50, lines 1942-1987](../../02-filed/50-heliomesh-space-based-power-network-generic-civil-power-and-logi/spec-50.txt#L1942-L1987): PART 5: SEALED SECURITY HARDWARE AND OBSERVABLE PROTOCOL MECHANISMS (HANDSHAKE, INTERCEPT, ROOT-SEPARATED LOCKBOXES, DECOY, STURMIAN PULSE, STAFF
- [Spec 42, lines 317-360](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt#L317-L360): PART I - GEL ENERGY MATTER (GEM): HARDEN-ON-COMMAND DIELECTRIC GEL HOST FOR DISPERSED SEALED COMPUTING MODULES (FIG. 1 - FIG. 2)

## Test data

[Test data for this invention](test-data/049-security-hooks-and-multi-cuda-fallback-ssc-and-ncc.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: Hybrid GPU runtime](048-hybrid-gpu-runtime.md) | [Invention pages](README.md) | [Next: Crystal wrap and hardware path-cut](050-crystal-wrap-and-hardware-path-cut.md)

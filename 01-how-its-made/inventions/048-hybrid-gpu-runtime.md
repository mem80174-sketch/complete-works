# Hybrid GPU runtime

Sends parallel computing tasks through an existing GPU path, a native path, or both at once.

[All inventions](../../README.md) | [Build guide](../09-security-syldrun-and-software-BUILD-GUIDE.md) | [Specification](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt) | [Full dossier](../../02-filed/_dossiers/048-hybrid-gpu-runtime.md)

## How it works

A hybrid parallel compute runtime that accepts work from a host application and sends each kernel down the legacy GPU path, the native path, or both at once, with whole-difference rounding before results return. Every transfer crosses an encrypted staging boundary with a one-way wipe-to-placeholder relay, an isolated matching zone and verified erasure. Capabilities unlock by tier through owner-signed tokens and per-unit keyed boxes behind a fail-closed lock. A separate builder and checker, a quarantine hold gate, an observer and an owner halt switch guard dispatch. The compute hardware sits in a potted, tamper-meshed module that erases its keys on intrusion and is re-keyed only through an owner service port. The build chain runs from existing equipment through a hybrid upgrade to full native silicon, and the top version adds the four-mode memory pool, optical coupling and a thermal and power co-scheduler. Tiers in the filing are C handheld, M console and P rack. The later rule makes C commercial, M middle and military, and P private, each with several options. The Dec 27 additions put direct native Cuda and independent fallback Cuda planes beside the hybrid path.

## Parts, materials and assembly

Bill of parts [Spec 48, lines 1807-1987](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L1807-L1987) and assembly [Spec 48, lines 1990-2042](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L1990-L2042). Drawings are pages 17 to 24 of.

## Versions, options and tiers

- Nov 18 to 23, the original hybrid Cuda replacement, filed as the Cuda replacement (dossier 047).
- Dec 17, the outward-facing hybrid GPU runtime written from those ideas and the Dec 17 combine, with required tamper protection added.
- Dec 20, the same runtime filed inside the compute and tamper bundle.
- Dec 27, direct native Cuda, the hybrid translator and independent fallback planes on the zero-drift engine.

## Specification details

- [Spec 48, lines 1620-1675](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L1620-L1675)
- [Spec 48, lines 1677-1698](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L1677-L1698): 4. PRODUCT AND SCALING TIERS (TIER C, TIER M, AND TIER P)
- [Spec 48, lines 1700-1717](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L1700-L1717): 5. THREE-STAGE BUILD CHAIN (EXISTING EQUIPMENT TO FULL NATIVE)
- [Spec 48, lines 1736-1804](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L1736-L1804): 7. DETAILED DESCRIPTION OF THE EMBODIMENTS
- [Spec 48, lines 1807-1987](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L1807-L1987): 8. COMPLETE BILL OF PARTS AND REFERENCE-NUMERAL TABLE
- [Spec 48, lines 1990-2042](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L1990-L2042): 9. STEP-BY-STEP PHYSICAL ASSEMBLY, MANUFACTURING, AND COMMISSIONING SEQUENCE
- [Spec 14, lines 47-74](../../02-filed/14-software-bridge-that-migrates-gpu-programs-between-vendor-and-na/spec-14.txt#L47-L74): SUMMARY
- [Spec 60, lines 937-964](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L937-L964)

## Test data

[Test data for this invention](test-data/048-hybrid-gpu-runtime.csv) | [Additional test data](test-data/048-hybrid-gpu-runtime-additional.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: Cuda replacement](047-cuda-replacement.md) | [Invention pages](README.md) | [Next: Security hooks and multi-CUDA fallback (SSC and NCC)](049-security-hooks-and-multi-cuda-fallback-ssc-and-ncc.md)

# Keyed sensor admission

Admits sensor readings through a lock-like entry and distributes them across coordinated channels of different sizes.

[All inventions](../../README.md) | [Build guide](../09-security-syldrun-and-software-BUILD-GUIDE.md) | [Specification](../../02-filed/35-six-improvements-one-way-optical-gate-cargo-hull-staged-ballast/spec-35.txt) | [Full dossier](../../02-filed/_dossiers/057-keyed-sensor-admission.md)

## How it works

Sensor readings pass into a canal-lock admission room through an entry gate and split across several channels. The channels work individually and coordinate, and they differ in size or width. In the filed form there are five channels with unequal time constants and equal apertures, each with an iris driven by a keyed chaotic schedule from a per-block key. While the entry gate is closed, the room runs a cross-channel consistency check, a keyed challenge, a closed-hold step check and a hold-trend check, and can compare against a signed outside reference. The exit gate opens only when all pass. The room is placed in front of controllers such as the vision change gate, the battery and capacitor selector, duct zone controllers and detector network nodes. Tiers: no C, M or P tiers are given for it. The filing uses a three-stage build chain of existing, retrofit and integrated versions.

## Parts, materials and assembly

Parts [Spec 35, lines 228-233](../../02-filed/35-six-improvements-one-way-optical-gate-cargo-hull-staged-ballast/spec-35.txt#L228-L233) and assembly [Spec 36, lines 1089-1103](../../02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt#L1089-L1103). Drawing FIG. 6.

## Versions, options and tiers

- Dec 11, first model: a canal-lock admission room with two extra orthogonal channels, a keyed challenge and a closed-hold step check.
- Dec 11, second model and filed form: five channels with unequal time constants, each gated by its own keyed iris, with four checks and an optional signed outside reference.
- Dec 11, other options named: six channels, different sizes or widths, and chaos, golden-ratio or Fibonacci spacing or hybrids of them.

## Specification details

- [Spec 35, lines 54-55](../../02-filed/35-six-improvements-one-way-optical-gate-cargo-hull-staged-ballast/spec-35.txt#L54-L55)
- [Spec 35, lines 228-247](../../02-filed/35-six-improvements-one-way-optical-gate-cargo-hull-staged-ballast/spec-35.txt#L228-L247)
- [Spec 35, lines 269-277](../../02-filed/35-six-improvements-one-way-optical-gate-cargo-hull-staged-ballast/spec-35.txt#L269-L277)
- [Spec 35, lines 724-736](../../02-filed/35-six-improvements-one-way-optical-gate-cargo-hull-staged-ballast/spec-35.txt#L724-L736): ELECTRONICS AND SAFETY
- [Spec 35, lines 945-961](../../02-filed/35-six-improvements-one-way-optical-gate-cargo-hull-staged-ballast/spec-35.txt#L945-L961)
- [Spec 36, lines 1062-1103](../../02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt#L1062-L1103)
- [Spec 40, lines 4821-4847](../../02-filed/40-section-by-section-bills-of-materials-and-assembly-order-for-six/spec-40.txt#L4821-L4847)

## Test data

[Test data for this invention](test-data/057-keyed-sensor-admission.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: Learning security observer (#302)](056-learning-security-observer-302.md) | [Invention pages](README.md) | [Next: Common control firmware and safety module](058-common-control-firmware-and-safety-module.md)

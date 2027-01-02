# Common control firmware and safety module

Boots powered hardware from signed firmware and enables outputs only after the firmware passes an admission check.

[All inventions](../../README.md) | [Build guide](../09-security-syldrun-and-software-BUILD-GUIDE.md) | [Specification](../../02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt) | [Full dossier](../../02-filed/_dossiers/058-common-control-firmware-and-safety-module.md)

## How it works

A common control and firmware module for the powered hardware. It boots only a signed firmware image in a fixed order from an immutable boot ROM and passes an admission gate before any output is enabled. Updates go to an inactive slot and are verified before use. Calibration records are signed and bound to the module's hardware identifier. A star ground, shielded sensor leads and a bleed path control interference. A hardware watchdog, out-of-range readings or a failed admission check open a series interlock loop that drops every output to its passive safe state without the processor. A power-up self-test and an append-only log record each event. Keyed, latched connectors and a standard mounting stack join the module to six hardware classes. The same filing gives parts lists and assembly steps for twenty hardware families, six figure families and the modular chain families. Tiers: the filing uses Tier 1 off-the-shelf, Tier 2 modular retrofit and Tier 3 integrated block, which are build stages rather than the C, M and P tiers.

## Parts, materials and assembly

Parts [Spec 36, lines 88-99](../../02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt#L88-L99), [Spec 36, lines 148-155](../../02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt#L148-L155), [Spec 36, lines 273-277](../../02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt#L273-L277) and assembly [Spec 36, lines 236-255](../../02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt#L236-L255). Drawings.

## Versions, options and tiers

- Nov 27, firmware and an operating system for the chips, with Syldrun or its offshoots used across all systems.
- Dec 11, a short electronics and safety paragraph in the combined follow-on.
- Dec 12, the standalone catch-up filing with a common control and firmware module plus parts lists and assembly steps for earlier families.

## Specification details

- [Spec 35, lines 724-736](../../02-filed/35-six-improvements-one-way-optical-gate-cargo-hull-staged-ballast/spec-35.txt#L724-L736): ELECTRONICS AND SAFETY
- [Spec 36, lines 1-42](../../02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt#L1-L42): Opening of the specification
- [Spec 36, lines 49-66](../../02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt#L49-L66): SUMMARY
- [Spec 36, lines 85-286](../../02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt#L85-L286): SECTION 1 - STANDALONE MODULAR FIRMWARE, ELECTRONICS, CALIBRATION, EMI, SAFE-STATE, DIAGNOSTICS AND CONNECTOR ARCHITECTURE
- [Spec 36, lines 288-300](../../02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt#L288-L300): SECTION 2 - COMPLETE ASSEMBLY SEQUENCES AND FULL BILLS OF MATERIALS FOR TWENTY PUBLIC HARDWARE FAMILIES AND SIX FIGURE FAMILIES
- [Spec 36, lines 4847-4936](../../02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt#L4847-L4936)
- [Spec 36, lines 4939-4955](../../02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt#L4939-L4955): ABSTRACT

## Test data

[Test data for this invention](test-data/058-common-control-firmware-and-safety-module.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: Keyed sensor admission](057-keyed-sensor-admission.md) | [Invention pages](README.md) | [Next: Sealed Syldrun security layers (#327 and the private Syldrun options)](059-sealed-syldrun-security-layers-327-and-the-private.md)

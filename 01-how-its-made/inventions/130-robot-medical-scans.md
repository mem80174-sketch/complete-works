# Robot medical scans

Allows a robot to perform medical scans at the patient's location.

[All inventions](../../README.md) | [Build guide](../08-health-people-and-displays-BUILD-GUIDE.md) | [Specification](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt) | [Full dossier](../../02-filed/_dossiers/130-robot-medical-scans.md)

## How it works

Purpose: let a robot do medical scans where the patient is.

Hardware: a humanoid or mobile robot carries a compact X-ray unit with retractable shielding and a no-magnet sensor array combining microwave imaging, ultrasound, electrical impedance tomography and multi-band AI vision.

Workflow: a low-power whole-body sweep maps the body, focused passes examine areas of interest, and AI fuses the data into a color MRI-style 3D image shown on the interactive holo.

Medical cloud: each patient has a real baseline scan stored in an encrypted cloud. Changes are painted over it only above 98% confidence or the best achievable level. Lower-confidence changes go to a human doctor. Growing children and older people get fresh baselines more often; many adults need only one, with later scans by case or injury.

Tiers: a three-stage build chain, ending with fused imaging that needs few or no baseline scans. No C, M or P labels are used.

## Parts, materials and assembly

Filed parts: [Spec 42, lines 2280-2338](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt#L2280-L2338). Assembly: [Spec 42, lines 485-506](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt#L485-L506).

## Versions, options and tiers

- Nov 8: ER trauma service vehicle with AI or remote doctors.
- Dec 11: an eye cluster that sees X-ray or MRI scans.
- Dec 15: robot on-site scans with a medical cloud.

## Specification details

- [Spec 42, lines 455-464](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt#L455-L464): PART IV - AUTONOMOUS ROBOT ON-SITE MULTI-MODAL MEDICAL SCANNING SYSTEM AND AGE-SCHEDULED TAMPER-PROTECTED MEDICAL CLOUD (FIG. 7 - FIG. 8)
- [Spec 42, lines 466-483](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt#L466-L483)
- [Spec 42, lines 485-506](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt#L485-L506): Quantitative Ranges, Build Chain, Best Mode, and Part IV Assembly Sequence
- [Spec 42, lines 833-850](../../02-filed/42-eleven-invention-hardware-bundle-from-gel-computing-and-vehicles/spec-42.txt#L833-L850): PART IX - CROSS-SYSTEM INTEGRATION, INTEROPERABILITY ARCHITECTURE, AND VERIFIED CROSS-REFERENCES TO FILED PROVISIONALS (FIG. 17 - FIG. 18)

## Test data

[Test data for this invention](test-data/130-robot-medical-scans.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: Elder Freedom](129-elder-freedom.md) | [Invention pages](README.md) | [Next: Anatomy sensing (#387 to #389)](131-anatomy-sensing-387-to-389.md)

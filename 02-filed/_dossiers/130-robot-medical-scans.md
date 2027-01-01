# 130 Robot medical scans

## Versions retained

- Nov 8: ER trauma service vehicle with AI or remote doctors.
- Dec 11: an eye cluster that sees X-ray or MRI scans.
- Dec 15: robot on-site scans with a medical cloud.

## Latest complete design

Purpose: let a robot do medical scans where the patient is.

Hardware: a humanoid or mobile robot carries a compact X-ray unit with retractable shielding and a no-magnet sensor array combining microwave imaging, ultrasound, electrical impedance tomography and multi-band AI vision.

Workflow: a low-power whole-body sweep maps the body, focused passes examine areas of interest, and AI fuses the data into a color MRI-style 3D image shown on the interactive holo.

Medical cloud: each patient has a real baseline scan stored in an encrypted cloud. Changes are painted over it only above 98% confidence or the best achievable level. Lower-confidence changes go to a human doctor. Growing children and older people get fresh baselines more often; many adults need only one, with later scans by case or injury.

Tiers: a three-stage build chain, ending with fused imaging that needs few or no baseline scans. No C, M or P labels are used.

## What is in the filed text

- Filing of 12/19/2026 (64/224,720), T/42.txt:456-466: Robot and scan hardware.
- Filing of 12/19/2026 (64/224,720), T/42.txt:467-485: Workflow and medical cloud.
- Filing of 12/19/2026 (64/224,720), T/42.txt:486-508: Ranges, build chain and assembly.
- Filing of 12/19/2026 (64/224,720), T/42.txt:834-852: Tie-ins to the other systems.


## Missing or altered

- No later fix on record was found after Dec 15.
- Using other creatures' senses is represented by ultrasonic echolocation and the other no-magnet sensors (T/42.txt:462-466). Anatomy sensing is filed separately in T/45.
- No simulation was run; the dose-reduction figures are assumptions (T/42.txt:486-490).

## Assumed values (not measured)

- Given value: Above 98% probability.
- Assumed value: The 95% and 99.5% gate values and all dose-reduction figures.

## Parts, assembly and drawings

Filed parts: T/42.txt:2281-2341. Assembly: T/42.txt:486-508.

## Scope note

Read all 12 rows tagged to this entry in the source map, searched all rows for MRI, X-ray, medical scan and doctor, and checked ALL-tagged design changes. Quoted 12 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 23), (row 6385).

## Test inputs

- Intended purpose: Produce a useful medical image at the patient's location with less radiation.
- Metric that matters: Image resolution, change-detection accuracy, false changes, radiation dose, scan time and cost.
- Strongest real-world alternative: A portable X-ray unit plus a handheld ultrasound and a portable low-field MRI.
- Versions to test separately: X-ray plus ultrasound; fused no-magnet array; fused array with the baseline cloud.
- Combinations from the full day-one set: AI vision, the interactive holo, Anatomy sensing, the crystal timing brain, the super cable, GEM, HyperID, Elder Freedom and the service vehicle. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 07-materials-and-making-methods/step4-bundle09-new-mats-sweep-2026-12-27/step4_b09mats_sweep.py

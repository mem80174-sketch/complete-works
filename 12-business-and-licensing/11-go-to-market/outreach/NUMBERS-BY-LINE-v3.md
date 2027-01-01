# Figures by line, v3 , Dec 1, 2026 PT

**PRIVATE.** the rule : "Make them benefits only and keep the numbers." Every figure below comes from the result files (path under `09-tests-and-sims/09-new-ideas`). Nothing is invented. All are **model estimate, not benched**. Safe = the number and its plain label can go in a buyer teaser or email with no mechanism, material, structure or component name (see INCIDENT-SECRETS-SLIP-.md). The source files themselves stay private; they contain mechanism words.

## Figures used in v3

| ID | Line | Figure (buyer wording) | Comparison | Source file | Safe? |
|---|---|---|---|---|---|
| FIG-D1 | Devices (compute) | 3.2 to 8.3 PF (FP8 dense) at 600 W, lowest version | NVIDIA RTX PRO 6000, 1.01 PF (public spec) | run-gpu-block-/BUILD-CHAIN-LADDER-.md | Yes. Already in v2. |
| FIG-D2 | Devices | 0.69 to 1.79 PF at 130 W, lowest edge version | NVIDIA Jetson Thor, 0.517 PF (public spec) | same | Yes. Already in v2. |
| FIG-D3 | Devices | Same peak PF as the RTX PRO 6000 at 15.6 to 29.3 % less power | RTX PRO 6000 | same | Yes. Already in v2. |
| FIG-C1 | Cooling | Up to about 193 W per square centimetre of footprint (1,934,114 W/m2), water coolant, 20 K rise, mid case | none public in file; no comparison claimed | run-fin-hybrids-/RESULTS-.md section 2 (best hybrid, mid, water, 100 mm, 0.1 m) | Yes, as a bare number with its operating conditions. The source says assumed pump class and names the structure, so none of that wording is used. counsel to confirm coverage. |
| FIG-P1 | Power | About 49 / 57 / 62 % net electrical efficiency (worst / mid / best) | About 40 % typical generator set (public typical value); 1.43x at mid | run-bloom-fp64-/RESULTS-.md table row "Electrical efficiency" (sim) | Yes with a check: the source names the section type, which is left out. Not used with Bloom, because Bloom's own public figure is 53-65 %. Filing coverage of #73-#75 is OPEN. |
| FIG-P2 | Power | Adds about 1.1 / 1.8 / 2.9 percentage points (worst / mid / best) to an on-site power block's efficiency (assumed inputs) | none; Bloom ships at over 90 % total with heat capture (public), so this is an add-on figure | run-bloom-fp64-/RESULTS-.md row "Heat reuse / total efficiency" (sim; assumed 3/5/8 % converter) | Yes with a check: the source names the converter type and the add-on, left out. Coverage OPEN for counsel. |
| FIG-R1 | Robots / factory | About 97.4 to 99.9 % uptime for a supported fleet vs about 60 to 70 % for a single machine that must leave site to refuel | single machine that leaves to refuel (the model baseline) | spidey-builders-/RESULTS-.md (hive uptime paragraph; resupply 50/20/5 km) | Yes with a check: the source describes the hive and resupply structure, left out. Civilian only; military pieces are sealed. Coverage OPEN for counsel. |

## Where figures were used
- Master NO-PN9A v3: D1, D2, D3, C1, P2, R1.
- 03 Hudson: none. 04 Reframe: R1. 05 Accelsius: C1, P2. 06 Built: R1. 07 ZutaCore: C1. 08 Armada: C1, P2, R1. 09 TensorWave: D1-D3, C1. 10 Crusoe: P1, P2, C1. 11 ICON: R1. 12 Lightmatter: D1-D3. 13 Ayar: D1-D3, C1. 14 Penguin: D1-D3, C1, P2. 15 Bloom: P2, C1.
- Emails: 6 R1; 7 C1; 8 C1; 9 D2 (already); 10 P2; 11 R1; 12 D1 (already); 13 C1 + D2; 14 D3 (already); 15 P2; 16 D1; 17 C1; 19 D1.

## Lines with no safe figure
- **Buildings / heating retrofit (Hudson, ICON buildings):** no % energy saved, kW or cost figure of the exists. Existing numbers are not usable: steam leftover power 1.1 / 11 / 66 kW and ice-store capacity 29.8 / 59.6 / 148.9 kWh (run-fullrun-/RESULTS-.md) both name the mechanism and the file says not to put them in a claim.
- **Vehicles and marine:** no benefit-level figure found (fuel and range sweeps name structure and fuels; none for service vehicles, floating modules or drive systems).
- **Factory build time or cost reduction:** none. The spidey-builders file says cost per metre "needs a real project estimate (physical test needed)".
- **Battery-to-grid and grid backup (PN-8BC):** no figure of the. The only backup arithmetic (3 kW for 4 minutes against the Open Rack V3 spec, ownpower-) is a public-spec cross-check of generic cells, not the result.
- **Power islands / compute campus:** no kW-per-rack or % figure of the found.
- **Compute devices beyond D1-D3:** more figures exist but are gated (PN-9A) or name structure; not used.

## Not safe (mechanism in the number itself)
Fin hybrid gains (+0.30 %, +10 %, etc.), copper 1.30x, dimples/grooves/rifling gains, HBM temperatures 95-145 / 49-63 / 32 C, tuning-heat -8 to -11 %, ice-store kWh, steam power kW. Each only makes sense with the structure named.

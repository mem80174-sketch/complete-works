# SIM-COVERAGE - Step 4 Waste-to-Mobility (Dec 24, 2026)

| Idea id | Sim | Test | Gap |
|---|---|---|---|
| HW2MREF24 | silica, soda ash, gypsum, slag routes; BMED; chlor-alkali; NaOH balance | molar mass conservation; CO2 balance closes; NaOH balance | dissolution heat, drying energy needs_measurement |
| HW2MBATT24 | anode silica precursor, Si equivalent bound, Mg upper bound, FeSO4, soda ash, aerogel | no over-unity products | SiOx composition, reduction energy, cycle life needs_measurement |
| HW2MTIRE24 | liner permeation range 30-50% (note) | needs_measurement flags | compound loadings and tire performance needs_measurement |
| HW2MHUB24 | spline shear, root torsion, shaft diameter, dual-detent demand, spline sizing | torque ordering; spline sizing meets target; tire radii | geometry, material, fatigue, cycle time needs_measurement |
| HW2MCONC24 | mineralized CaCO3, 45Q bounds, iron leach scenario, ethylene yield | ethylene theoretical ratio; CO2 balance | waste assays, ZLD energy needs_measurement |
| HW2MALL24 | full two-way combine | 453/453 rows mapped | none |
| #451, #453 | linked as feed sources | combine scores | acid/ash/slag output quantities not on record |
| HSYLCTL1 | internal pointer score only | n/a | excluded from commercial headlines |

Gaps found and added: first sim version treated BMED as regenerating nearly all NaOH; sodium balance corrected so NaOH exported as soda ash is replaced by chlor-alkali (v1 kept in backup-start).

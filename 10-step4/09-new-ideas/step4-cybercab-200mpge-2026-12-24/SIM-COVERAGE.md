# SIM-COVERAGE - Step 4 Cybercab 200+ MPGe (Dec 24, 2026)

| Idea id | Sim | Test | Gap |
|---|---|---|---|
| HCCWHEEL24 | cycle sim CdA reduction (worst/middle/best) | monotone cases; lower CdA lowers energy | no CFD; bounded by public analog |
| HCCTRUNK24 | cycle sim diffuser CdA reduction; mass sensitivity | mass monotone | diffuser gain and trim mass unmeasured |
| HCCPADFUN24 | charging-efficiency scenario; depot kWh/USD | pad only helps wireless | pad gain unmeasured; pad cost unknown |
| HCCPENTHS24 | harness I2R upper bound (parametric gauges) | breakdown sums | gauges unknown |
| HCCALLIN24 | mapped to stage collapse / super cable #264 | n/a | needs_sim |
| Track 2 filed families #269 #278 #264 #7 #399 #383 #104 #106 | ceilings (aux, charging) | Track 2 credited = Track 1 | needs_sim, credited 0 |
| HSYLCTL1 | internal pointer score | n/a | excluded from commercial headlines |

Gaps found and added: 6 master rows (#157, #161, #382, #392, #393, #394) were missed by the row parser on the first pass; parser fixed and all 453 rows mapped.

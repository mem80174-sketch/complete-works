# Step 4 Results - Cybercab 200+ MPGe Stack (Dec 24, 2026)

- **Inventor:** the project (sole inventor; review is not a co-inventor). Private, unfiled. Nothing filed, sent, paid or published.
- **Request:**  + .
- **Method:** first-order longitudinal dynamics, second by second, on the official EPA UDDS (city) and HWFET (highway) speed traces; EPA combined = 55% city + 45% highway on consumption. Sims are pointers, not proof. No over-unity.
- **Unit tests:** Ran 14 tests in 0.624s, ALL PASS.
- **Combine:** 3,108 items, 9,656,556 directed pairs, 0 skipped; all 453 of 453 master rows mapped.
- **Hub-fair scorer:** top10_concentration 0.1443 (old scorer 0.3498); max hub INV317 at 24.23% of top-10 lists (none above 40%).

## 1. Baseline check (verified)
- EPA label: 176 MPGe combined, 185 city, 166 highway (window sticker report). 33,700 / 176 = 191.48 Wh/mi wall.
- EPA recharge energy 53.365 kWh AC from wall for the 47.6 kWh pack -> wall-to-battery efficiency 89.20% (charging loss 10.80%).
- Recharge / 279 mi range = 191.27 Wh/mi, consistent with the label.
- The EPA recharge figure is "AC from wall"; the filing notes wireless as the primary method. DC-plug vs wireless baselines are not separately published, so both start from the same certified 175.94 combined baseline (harmonic of 185/166).
- Baseline reproduced by every calibration: city 185.00, highway 166.00, combined 175.94.

## 2. Baseline energy split (calibrated, DC Wh/mi, combined)
| Calibration | CdA m2 | Crr | Drive eff | Regen eff | Aux W | Inertia net | Rolling | Aero | Aux | Charging loss (wall) |
|---|---|---|---|---|---|---|---|---|---|---|
| low_aero | 0.46 | 0.0120 | 0.85 | 0.85 | 109 | 42.62 | 77.87 | 46.29 | 4.07 | 20.69 |
| mid_aero | 0.61 | 0.0077 | 0.85 | 0.85 | 532 | 41.22 | 49.02 | 60.73 | 19.88 | 20.69 |
| high_aero | 0.73 | 0.0052 | 0.85 | 0.6 | 253 | 55.76 | 33.02 | 72.60 | 9.48 | 20.69 |

The split is not uniquely determined by two label numbers, so three calibrations spanning the plausible set are carried (low / mid / high aero share). Headline = mid. CdA is a calibrated effective value; at the reported Cd of about 0.199 it implies a frontal area of 2.31-3.67 m2, while width x height is 2.47 m2. Treat the split as a range, not a measurement. Test mass ASSUMED = curb 3,113 lb + 300 lb.

## 3. Headline: Track 1 vs Track 2 (middle calibration; spread across the 3 calibrations in brackets)
| Track / charging | Worst MPGe comb (city / hwy) | Middle MPGe comb (city / hwy) | Best MPGe comb (city / hwy) |
|---|---|---|---|
| Baseline EPA (certified, both charging paths) | 175.94 (185.00 / 166.00) | 175.94 (185.00 / 166.00) | 175.94 (185.00 / 166.00) |
| Track 1 (today's Cybercab mods only), wireless pad | 175.94 (185.00 / 166.00) [spread 175.94-175.94] | 179.16 (187.29 / 170.13) [spread 178.94-179.28] | 182.43 (189.59 / 174.38) [spread 181.99-182.68] |
| Track 1 (today's Cybercab mods only), DC plug | 175.94 (185.00 / 166.00) [spread 175.94-175.94] | 178.77 (186.88 / 169.76) [spread 178.56-178.89] | 181.64 (188.77 / 173.63) [spread 181.20-181.89] |
| Track 2 (+ filed commercial techs, credited), wireless pad | 175.94 (185.00 / 166.00) [spread 175.94-175.94] | 179.16 (187.29 / 170.13) [spread 178.94-179.28] | 182.43 (189.59 / 174.38) [spread 181.99-182.68] |
| Track 2 (+ filed commercial techs, credited), DC plug | 175.94 (185.00 / 166.00) [spread 175.94-175.94] | 178.77 (186.88 / 169.76) [spread 178.56-178.89] | 181.64 (188.77 / 173.63) [spread 181.20-181.89] |

Track 2 equals Track 1 in credited MPGe because none of the filed commercial families has a measured vehicle-level saving on record. They are kept in the run as needs_sim with ceilings (section 5), not given invented numbers.

## 4. Wall Wh/mi saved per subsystem (middle calibration, combined)
| Case / charging | Wheel fairings | Rear diffuser | Charging: less energy drawn | Charging: pad efficiency | Harness I2R | Rear-trim mass | Total saved |
|---|---|---|---|---|---|---|---|
| worst / wireless | 0.00 | 0.00 | 0.00 | 0.00 | 0 credited (<0.09 upper bound) | 0 credited | 0.00 |
| worst / dc_plug | 0.00 | 0.00 | 0.00 | 0.00 | 0 credited (<0.09 upper bound) | 0 credited | 0.00 |
| middle / wireless | 2.12 | 0.91 | 0.33 | 0.41 | 0 credited (<0.09 upper bound) | 0 credited | 3.44 |
| middle / dc_plug | 2.12 | 0.91 | 0.33 | 0.00 | 0 credited (<0.09 upper bound) | 0 credited | 3.03 |
| best / wireless | 4.24 | 1.77 | 0.65 | 0.80 | 0 credited (<0.09 upper bound) | 0 credited | 6.82 |
| best / dc_plug | 4.24 | 1.77 | 0.65 | 0.00 | 0 credited (<0.09 upper bound) | 0 credited | 6.01 |

Notes:
- "Charging: less energy drawn" is charging loss avoided simply because the car uses less energy after the aero gains; it applies to both charging paths.
- "Charging: pad efficiency" applies only to wireless. Worst 0 (no measured gain). Middle 2% / Best 4% charging-loss cut = the optional in-chat estimate (reply), not the number and not measured.
- Wheel fairings: Worst 0 because Cybercab already has flat aero wheel covers (reported Tesla design patent) and fairings can add drag or mass. Best = CdA cut that reproduces the public Car and Driver Model 3 aero-cover result (3.1% lower consumption at 50 mph) on the highway cycle; a generous ceiling for an incremental gain on top of existing covers. Middle = half of Best.
- Rear diffuser: Worst 0, Best 2.5% CdA cut (public sedan diffuser CFD, up to about 2.5% drag improvement), Middle half.
- Harness (front penthouse): parametric upper bound 0.090 Wh/mi DC if the whole listed run length were removed (ASSUMED gauges 16/10 mm2; 0.040 at 35/25 mm2). Run lengths are optional layout estimates. Credited 0. Variant A (rear NACS) and Variant B (side-rocker NACS) are identical for driving MPGe because the charge bus is isolated while driving.
- Rear trim mass: 0.127 MPGe per 5 lb removed, 0.254 per 10 lb. Mass removed is not on record; credited 0. Fairing mass, if any, works the other way.
- Weight moved forward (penthouse): about 15-25 lb estimate from chat, under 0.5% distribution change; no MPGe effect modeled.

## 5. Ceilings (why 200+ is not reached by this stack)
- 200 MPGe needs 168.5 Wh/mi, a cut of 23.04 Wh/mi (12.0%).
- Lossless charging ceiling: 197.25 MPGe.
- All aux removed ceiling (middle calibration): 199.11 MPGe (low-aero 180.23, high-aero 186.27).
- Best Track 1 result: 182.68 MPGe (wireless, best case, high-aero calibration). Honest reading: the stack improves MPGe by roughly 3-7 MPGe in middle-to-best cases, and does not reach 200 on these bounds.

## 6. Weight, BOM, depot payback
- Car weight delta: 0 credited. Copper in the listed run lengths: 0.55-1.28 kg (only the shortened part is saved). Rear trim mass not measured.
- Car BOM delta: not costed; no cost data on record. Pad fix adds zero car BOM by design (note section 4).
- Depot pad, derived electricity price $0.174/kWh (window-sticker annual charging cost $500 / (15,000 mi x 0.1915 kWh/mi)):

| Cars per pad (proxy) | Case | kWh saved / pad-year | USD saved / pad-year |
|---|---|---|---|
| 10 | worst | 0.0 | 0.00 |
| 10 | middle | 62.1 | 10.80 |
| 10 | best | 124.1 | 21.61 |
| 20 | worst | 0.0 | 0.00 |
| 20 | middle | 124.1 | 21.61 |
| 20 | best | 248.2 | 43.21 |

Pad hardware cost is not on record, so payback months are not computed: payback months = pad cost / (USD saved per year / 12). Uses EPA 15,000 mi/yr per car; robotaxi mileage may differ.

## 7. Step 4 two-way combinations (functional, physics-checked)
The hub-fair tag scorer ranks by shared wording, so its top lists mix unrelated rows (for example bit-path rows for the wheel fairing). Combinations below are chosen by physical function; the hub-fair two-way score is shown for reference.

| # | Combination (master row / family IDs) | Hub-fair two-way | Physics reading |
|---|---|---|---|
| 1 | HCCPADFUN24 + #278 through-material wave power links (filed PPA-17, 64/206,028) | 0.629 | Pad-side ferrite flux funnel/collar + shield on the shared depot inductive pad, paired with the filed inductive/resonant power-link family. Same physics: coupling across the air gap. Gain bounded by the charging-loss pool (20.69 Wh/mi); no measured coupling gain on record, so credited 0 in worst and only the labelled 2-4% charging-loss scenario in middle/best. |
| 2 | HCCPENTHS24 + #264 all-in-one super cable (filed MYSTERIUM-BUNDLE-002 Part II, 64/224,720) + HCCALLIN24  | 1.213 | the remove-steps / all-in-one cable idea + front-edge penthouse. Physics: harness I2R upper bound is under 0.09 Wh/mi DC, so the MPGe gain is about 0; the real wins are copper mass/BOM and assembly, which are not costed on record. |
| 3 | HCCTRUNK24 (internal cooling bay venting into rear diffuser) + #269 battery pack thermal hold (filed PPA-17) + #104 distributed cooling | 1.13 | Low-drag internal cooling path out through the diffuser plus the filed pack thermal hold / spreader. Can cut cooling energy (part of aux). EPA label cycles run HVAC off, so this shows up in real-world range more than in label MPGe; needs_sim, credited 0. |
| 4 | HCCPENTHS24 + #269 battery pack / #383 battery+capacitor hybrid store (filed BUNDLE-004, 64/224,725) | 1.023 | Front penthouse on the pack edge next to the filed honeycomb pack with pocket buffer. Buffer trims cell pulse-heating; buffer losses unmeasured (filed text says so). Small MPGe effect, needs_sim, credited 0. |
| 5 | FSD compute/memory: #7 prism optical memory (filed PPA-FS-A, 64/205,038), #399 crystal unit (filed PN-9A, 64/210,233), #191 energy-per-bit right-sizing, vs aux/FSD load | 1.422 | Lower-wattage compute/memory cuts aux load. Ceiling: removing ALL aux (incl. HVAC) gives 199.11 MPGe on the middle calibration (180.23 low-aero, 186.27 high-aero). Compute is only part of aux; no measured watt saving on record; credited 0. |

Track 1 internal pairs (hub-fair two-way): HCCWHEEL24|HCCTRUNK24 0.72, HCCWHEEL24|HCCPADFUN24 0.229, HCCWHEEL24|HCCPENTHS24 0.945, HCCWHEEL24|HCCALLIN24 0.414, HCCTRUNK24|HCCPADFUN24 0.86, HCCTRUNK24|HCCPENTHS24 0.591, HCCTRUNK24|HCCALLIN24 0.622, HCCPADFUN24|HCCPENTHS24 1.054, HCCPADFUN24|HCCALLIN24 0.396, HCCPENTHS24|HCCALLIN24 0.544.

Syldrun (HSYLCTL1): kept out of all commercial / MPGe headlines per; internal pointer kept in the sealed folder.

## 8. Honest verdict
- Track 1 (today's mods alone): middle about 179.2 MPGe wireless / 178.8 DC plug; best about 182.4 / 181.6; worst = baseline 175.94 if the aero parts add drag or the car already captures those gains.
- Track 2 (with filed techs): same credited numbers; upside sits in aux/compute, thermal and charging, all needs_sim.
- 200+ MPGe is not reached on these bounds. the own words  that it "might be a winner already" fit the cost and factory side better than a 200 MPGe claim.

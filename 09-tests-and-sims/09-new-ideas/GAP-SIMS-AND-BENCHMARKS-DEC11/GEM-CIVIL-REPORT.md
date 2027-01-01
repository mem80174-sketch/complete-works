# GEM (GEL ENERGY MATTER), CIVIL AND NON-HARM USES ONLY - carrier physics and break-even against published energy storage

Run: Fri Dec 11, 2026, PT (America/Los_Angeles). Public physics and published figures only. No claim work and no claim text. Nothing was built, bench-tested, filed, sent or posted. Existing packets and master files were read only.
Tags: [PUBLISHED] = figure printed by a source named below; [DERIVED] = arithmetic on published relations; [MODELED] = output of the sim in this folder; [ASSUMED] = input chosen for a sweep. No measured or published value is rounded; computed values are printed to 5 significant digits (full values are in results/).
Script: sims/gem_civil_sim.py. Numbers: results/gem_civil_results.json. Scope: a gel carrier that holds an energy-bearing payload substance for fuel, power, manufacturing and alternative-material uses. No harm-side use is modeled. The payload substance itself is not modeled or assumed to exist; its specific energy is a swept input.

## 1. Findings in brief (hard limits first)

1. **The gel carrier is pure overhead.** Body specific energy = payload fraction x payload specific energy / (1 + shell mass over body). At payload fraction 0.2 and shell 0.05 of body, a payload of 100 Wh/kg gives 19.048 Wh/kg at body level [DERIVED]; at payload fraction 0.8 it gives 76.19 Wh/kg [DERIVED]. All value must sit in the payload substance.
2. **Break-even payload energy density is high.** At payload fraction 0.2 and shell 0.05, the payload must hold 357 Wh/kg to equal a 68 Wh/kg SuperBattery [PUBLISHED datasheet], 569.9 Wh/kg to equal an A123 cell (108.553 Wh/kg [DERIVED from datasheet]), and 2362.5 Wh/kg to equal a 450 Wh/kg silicon-anode cell [PUBLISHED press release]. Against gasoline as fuel mass alone (12068.9 Wh/kg [DERIVED from the published 43.448 MJ/kg]) the payload must hold 63362 Wh/kg [DERIVED], and against hydrogen as fuel mass alone (33300 Wh/kg [PUBLISHED, DOE]) 174825 Wh/kg [DERIVED]. Fuel-mass-only comparisons ignore tanks and engines, so they are the harshest bar, not a like-for-like one.
3. **Plain thermal gel is already close to a supercapacitor and is not a new store.** A water gel over a 60 K swing holds 66.667 Wh/kg [DERIVED at cp 4000 J/kg K, assumed] against 11.1 and 8.27 Wh/kg for two published supercapacitors (Skeleton D60 SCX5000 and SCF3400 [PUBLISHED datasheets]); paraffin latent heat of 200 kJ/kg [PUBLISHED range 180 to 220] adds 55.556 Wh/kg. This is heat, recoverable at low grade only.
4. **Containment cost grows linearly with pressure.** Thin-wall sphere shell mass over gel mass is 0.006 at 0.1 MPa, 0.06 at 1 MPa, 0.6 at 10 MPa and 3 at 50 MPa for an epoxy skin (60 MPa strength, safety factor 2 [ASSUMED]) [MODELED]. A cylinder's hoop stress is twice a sphere's.
5. **A gel cannot hold its own shape beyond centimetres.** A gel with yield stress 1 to 100 Pa [PUBLISHED range for common carbomer gels] stands about 2 cm at most (height about 2 x yield stress / (density x g) [DERIVED]); standing 5 cm needs 245.17 Pa, 0.2 m needs 980.66 Pa and 1 m needs 4903.3 Pa [DERIVED]. Beyond centimetres a hardened skin, whole-body hardening, or a container is required.
6. **Whole-body hardening by diffusion is slow for big pieces.** Thermal diffusion time scales with radius squared: 0.79365 h at 0.02 m, 4.9603 h at 0.05 m, 79.365 h at 0.2 m [MODELED].
7. **Buoyant thin shells have an external-pressure limit.** With a 0.2 knockdown factor [ASSUMED, in line with NASA SP-8032 practice], an epoxy sphere of thickness ratio 0.01 survives 0.07396 MPa and a steel sphere of the same ratio 4.9629 MPa [MODELED]. A fully filled, incompressible gel likely raises this, but the sim claims no number for it (needs a nonlinear finite-element run).

## 2. Reference specific energies (fuel or cell mass as published)

| Reference | Wh/kg | Tag |
|---|---|---|
| supercapacitor Skeleton D60 SCX5000 11.1 Wh/kg | 11.1 | [PUBLISHED] |
| supercapacitor Skeleton D60 SCF3400 8.27 Wh/kg | 8.27 | [PUBLISHED] |
| Skeleton SuperBattery D60 68 Wh/kg | 68 | [PUBLISHED] |
| A123 ANR26650M1-B 108.553 Wh/kg | 108.55 | [DERIVED] |
| Amprius SiMaxx 450 Wh/kg commercial cell | 450 | [PUBLISHED] |
| gasoline LHV 43.448 MJ/kg = 12.0689 kWh/kg (fuel only) | 12069 | [PUBLISHED] |
| hydrogen LHV 33.3 kWh/kg (fuel only) | 33300 | [PUBLISHED] |

Sources opened as listings: Skeleton D60 datasheets, Amprius SiMaxx press release, A123 ANR26650M1-B datasheet, DOE Alternative Fuels Data Center for hydrogen, and the gasoline lower heating value of 43.448 MJ/kg.

## 3. Break-even: payload Wh/kg needed so that the whole body equals a reference [DERIVED]

| Case (payload fraction | shell / body | reference) | Payload Wh/kg needed |
|---|---|
| fp=0.2|shell/body=0.05|supercapacitor Skeleton D60  | 43.417 |
| fp=0.2|shell/body=0.05|Skeleton SuperBattery D60 68 | 357 |
| fp=0.2|shell/body=0.05|A123 ANR26650M1-B 108.553 Wh | 569.9 |
| fp=0.2|shell/body=0.05|Amprius SiMaxx 450 Wh/kg com | 2362.5 |
| fp=0.2|shell/body=0.05|gasoline LHV 43.448 MJ/kg =  | 63362 |
| fp=0.2|shell/body=0.05|hydrogen LHV 33.3 kWh/kg (fu | 174825 |
| fp=0.2|shell/body=0.2|supercapacitor Skeleton D60  | 49.62 |
| fp=0.2|shell/body=0.2|Skeleton SuperBattery D60 68 | 408 |
| fp=0.2|shell/body=0.2|A123 ANR26650M1-B 108.553 Wh | 651.32 |
| fp=0.2|shell/body=0.2|Amprius SiMaxx 450 Wh/kg com | 2700 |
| fp=0.2|shell/body=0.2|gasoline LHV 43.448 MJ/kg =  | 72413 |
| fp=0.2|shell/body=0.2|hydrogen LHV 33.3 kWh/kg (fu | 199800 |
| fp=0.2|shell/body=0.5|supercapacitor Skeleton D60  | 62.025 |
| fp=0.2|shell/body=0.5|Skeleton SuperBattery D60 68 | 510 |
| fp=0.2|shell/body=0.5|A123 ANR26650M1-B 108.553 Wh | 814.14 |
| fp=0.2|shell/body=0.5|Amprius SiMaxx 450 Wh/kg com | 3375 |
| fp=0.2|shell/body=0.5|gasoline LHV 43.448 MJ/kg =  | 90517 |
| fp=0.2|shell/body=0.5|hydrogen LHV 33.3 kWh/kg (fu | 249750 |
| fp=0.5|shell/body=0.05|supercapacitor Skeleton D60  | 17.367 |
| fp=0.5|shell/body=0.05|Skeleton SuperBattery D60 68 | 142.8 |
| fp=0.5|shell/body=0.05|A123 ANR26650M1-B 108.553 Wh | 227.96 |
| fp=0.5|shell/body=0.05|Amprius SiMaxx 450 Wh/kg com | 945 |
| fp=0.5|shell/body=0.05|gasoline LHV 43.448 MJ/kg =  | 25345 |
| fp=0.5|shell/body=0.05|hydrogen LHV 33.3 kWh/kg (fu | 69930 |
| fp=0.5|shell/body=0.2|supercapacitor Skeleton D60  | 19.848 |
| fp=0.5|shell/body=0.2|Skeleton SuperBattery D60 68 | 163.2 |
| fp=0.5|shell/body=0.2|A123 ANR26650M1-B 108.553 Wh | 260.53 |
| fp=0.5|shell/body=0.2|Amprius SiMaxx 450 Wh/kg com | 1080 |
| fp=0.5|shell/body=0.2|gasoline LHV 43.448 MJ/kg =  | 28965 |
| fp=0.5|shell/body=0.2|hydrogen LHV 33.3 kWh/kg (fu | 79920 |
| fp=0.5|shell/body=0.5|supercapacitor Skeleton D60  | 24.81 |
| fp=0.5|shell/body=0.5|Skeleton SuperBattery D60 68 | 204 |
| fp=0.5|shell/body=0.5|A123 ANR26650M1-B 108.553 Wh | 325.66 |
| fp=0.5|shell/body=0.5|Amprius SiMaxx 450 Wh/kg com | 1350 |
| fp=0.5|shell/body=0.5|gasoline LHV 43.448 MJ/kg =  | 36207 |
| fp=0.5|shell/body=0.5|hydrogen LHV 33.3 kWh/kg (fu | 99900 |
| fp=0.8|shell/body=0.05|supercapacitor Skeleton D60  | 10.854 |
| fp=0.8|shell/body=0.05|Skeleton SuperBattery D60 68 | 89.25 |
| fp=0.8|shell/body=0.05|A123 ANR26650M1-B 108.553 Wh | 142.48 |
| fp=0.8|shell/body=0.05|Amprius SiMaxx 450 Wh/kg com | 590.63 |
| fp=0.8|shell/body=0.05|gasoline LHV 43.448 MJ/kg =  | 15840 |
| fp=0.8|shell/body=0.05|hydrogen LHV 33.3 kWh/kg (fu | 43706 |
| fp=0.8|shell/body=0.2|supercapacitor Skeleton D60  | 12.405 |
| fp=0.8|shell/body=0.2|Skeleton SuperBattery D60 68 | 102 |
| fp=0.8|shell/body=0.2|A123 ANR26650M1-B 108.553 Wh | 162.83 |
| fp=0.8|shell/body=0.2|Amprius SiMaxx 450 Wh/kg com | 675 |
| fp=0.8|shell/body=0.2|gasoline LHV 43.448 MJ/kg =  | 18103 |
| fp=0.8|shell/body=0.2|hydrogen LHV 33.3 kWh/kg (fu | 49950 |
| fp=0.8|shell/body=0.5|supercapacitor Skeleton D60  | 15.506 |
| fp=0.8|shell/body=0.5|Skeleton SuperBattery D60 68 | 127.5 |
| fp=0.8|shell/body=0.5|A123 ANR26650M1-B 108.553 Wh | 203.54 |
| fp=0.8|shell/body=0.5|Amprius SiMaxx 450 Wh/kg com | 843.75 |
| fp=0.8|shell/body=0.5|gasoline LHV 43.448 MJ/kg =  | 22629 |
| fp=0.8|shell/body=0.5|hydrogen LHV 33.3 kWh/kg (fu | 62438 |

## 4. Body-level specific energy for swept payloads [DERIVED]

| Case (payload Wh/kg | payload fraction | shell / body) | Body Wh/kg |
|---|---|
| e_payload=100|fp=0.2|s=0.05 | 19.048 |
| e_payload=100|fp=0.2|s=0.2 | 16.667 |
| e_payload=100|fp=0.5|s=0.05 | 47.619 |
| e_payload=100|fp=0.5|s=0.2 | 41.667 |
| e_payload=100|fp=0.8|s=0.05 | 76.19 |
| e_payload=100|fp=0.8|s=0.2 | 66.667 |
| e_payload=450|fp=0.2|s=0.05 | 85.714 |
| e_payload=450|fp=0.2|s=0.2 | 75 |
| e_payload=450|fp=0.5|s=0.05 | 214.29 |
| e_payload=450|fp=0.5|s=0.2 | 187.5 |
| e_payload=450|fp=0.8|s=0.05 | 342.86 |
| e_payload=450|fp=0.8|s=0.2 | 300 |
| e_payload=1000|fp=0.2|s=0.05 | 190.48 |
| e_payload=1000|fp=0.2|s=0.2 | 166.67 |
| e_payload=1000|fp=0.5|s=0.05 | 476.19 |
| e_payload=1000|fp=0.5|s=0.2 | 416.67 |
| e_payload=1000|fp=0.8|s=0.05 | 761.9 |
| e_payload=1000|fp=0.8|s=0.2 | 666.67 |
| e_payload=12069|fp=0.2|s=0.05 | 2298.9 |
| e_payload=12069|fp=0.2|s=0.2 | 2011.5 |
| e_payload=12069|fp=0.5|s=0.05 | 5747.1 |
| e_payload=12069|fp=0.5|s=0.2 | 5028.8 |
| e_payload=12069|fp=0.8|s=0.05 | 9195.4 |
| e_payload=12069|fp=0.8|s=0.2 | 8046 |
| e_payload=33300|fp=0.2|s=0.05 | 6342.9 |
| e_payload=33300|fp=0.2|s=0.2 | 5550 |
| e_payload=33300|fp=0.5|s=0.05 | 15857 |
| e_payload=33300|fp=0.5|s=0.2 | 13875 |
| e_payload=33300|fp=0.8|s=0.05 | 25371 |
| e_payload=33300|fp=0.8|s=0.2 | 22200 |

## 5. Internal-pressure containment, thin-wall sphere and cylinder [MODELED]

| Case | Shell mass / gel mass | Shell share of total |
|---|---|---|
| sphere|epoxy skin|p=0.1MPa | 0.006 | 0.0059642 |
| sphere|epoxy skin|p=1MPa | 0.06 | 0.056604 |
| sphere|epoxy skin|p=10MPa | 0.6 | 0.375 |
| sphere|epoxy skin|p=50MPa | 3 | 0.75 |
| sphere|steel skin|p=0.1MPa | 0.0066338 | 0.0065901 |
| sphere|steel skin|p=1MPa | 0.066338 | 0.062211 |
| sphere|steel skin|p=10MPa | 0.66338 | 0.39881 |
| sphere|steel skin|p=50MPa | 3.3169 | 0.76835 |
| cylinder_hoop|epoxy skin|p=0.1MPa | 0.012 | 0.011858 |
| cylinder_hoop|epoxy skin|p=1MPa | 0.12 | 0.10714 |
| cylinder_hoop|epoxy skin|p=10MPa | 1.2 | 0.54545 |
| cylinder_hoop|epoxy skin|p=50MPa | 6 | 0.85714 |
| cylinder_hoop|steel skin|p=0.1MPa | 0.013268 | 0.013094 |
| cylinder_hoop|steel skin|p=1MPa | 0.13268 | 0.11714 |
| cylinder_hoop|steel skin|p=10MPa | 1.3268 | 0.57022 |
| cylinder_hoop|steel skin|p=50MPa | 6.6338 | 0.869 |

## 6. External-pressure buckling, sphere (knockdown 0.2) [MODELED]

| Case | Classical MPa | With 0.2 knockdown MPa | Yield MPa | Governing MPa | Shell mass / displaced water |
|---|---|---|---|---|---|
| epoxy|t/R=0.005 | 0.09245 | 0.01849 | 0.6 | 0.01849 | 0.017561 |
| epoxy|t/R=0.01 | 0.3698 | 0.07396 | 1.2 | 0.07396 | 0.035122 |
| epoxy|t/R=0.02 | 1.4792 | 0.29584 | 2.4 | 0.29584 | 0.070244 |
| epoxy|t/R=0.05 | 9.245 | 1.849 | 6 | 1.849 | 0.17561 |
| steel|t/R=0.005 | 6.2036 | 1.2407 | 3.55 | 1.2407 | 0.11488 |
| steel|t/R=0.01 | 24.814 | 4.9629 | 7.1 | 4.9629 | 0.22976 |
| steel|t/R=0.02 | 99.257 | 19.851 | 14.2 | 14.2 | 0.45951 |
| steel|t/R=0.05 | 620.36 | 124.07 | 35.5 | 35.5 | 1.1488 |

## 7. Thermal time constants of a gel sphere with a skin [MODELED]

| Case | Internal tau s | Skin tau s | Total tau s | Heat stored over 60 K Wh | Gel mass kg |
|---|---|---|---|---|---|
| R=0.02|skin=0.5mm|k_gel=0.33 | 491.25 | 66.667 | 557.92 | 2.234 | 0.03351 |
| R=0.02|skin=0.5mm|k_gel=0.6 | 270.19 | 66.667 | 336.86 | 2.234 | 0.03351 |
| R=0.02|skin=2mm|k_gel=0.33 | 491.25 | 266.67 | 757.92 | 2.234 | 0.03351 |
| R=0.02|skin=2mm|k_gel=0.6 | 270.19 | 266.67 | 536.86 | 2.234 | 0.03351 |
| R=0.02|skin=10mm|k_gel=0.33 | 491.25 | 1333.3 | 1824.6 | 2.234 | 0.03351 |
| R=0.02|skin=10mm|k_gel=0.6 | 270.19 | 1333.3 | 1603.5 | 2.234 | 0.03351 |
| R=0.05|skin=0.5mm|k_gel=0.33 | 3070.3 | 166.67 | 3237 | 34.907 | 0.5236 |
| R=0.05|skin=0.5mm|k_gel=0.6 | 1688.7 | 166.67 | 1855.4 | 34.907 | 0.5236 |
| R=0.05|skin=2mm|k_gel=0.33 | 3070.3 | 666.67 | 3737 | 34.907 | 0.5236 |
| R=0.05|skin=2mm|k_gel=0.6 | 1688.7 | 666.67 | 2355.4 | 34.907 | 0.5236 |
| R=0.05|skin=10mm|k_gel=0.33 | 3070.3 | 3333.3 | 6403.7 | 34.907 | 0.5236 |
| R=0.05|skin=10mm|k_gel=0.6 | 1688.7 | 3333.3 | 5022 | 34.907 | 0.5236 |
| R=0.2|skin=0.5mm|k_gel=0.33 | 49125 | 666.67 | 49792 | 2234 | 33.51 |
| R=0.2|skin=0.5mm|k_gel=0.6 | 27019 | 666.67 | 27686 | 2234 | 33.51 |
| R=0.2|skin=2mm|k_gel=0.33 | 49125 | 2666.7 | 51792 | 2234 | 33.51 |
| R=0.2|skin=2mm|k_gel=0.6 | 27019 | 2666.7 | 29686 | 2234 | 33.51 |
| R=0.2|skin=10mm|k_gel=0.33 | 49125 | 13333 | 62459 | 2234 | 33.51 |
| R=0.2|skin=10mm|k_gel=0.6 | 27019 | 13333 | 40352 | 2234 | 33.51 |

Gel constants used: polyacrylamide-type shear modulus 8 to 54 kPa and conductivity 0.33 to 0.51 W/m K [PUBLISHED, listing level]; epoxy modulus about 3 GPa, strength 60 MPa, conductivity 0.2 W/m K, density 1200 kg/m3 [PUBLISHED typical].

## 8. Informal prior-art check (not a legal opinion, not a search)

| Item | What published work shows | Level |
|---|---|---|
| Gel carriers holding a functional phase | Shape-stabilized phase-change gels hold latent heat in a gel network (for example 182.34 J/g in one report) | listing |
| Gel electrolytes, gel-polymer batteries | Gels as ion carriers inside cells | known art |
| Ordinary gels as shells and carriers | Old, plentiful and cheap; the owner already noted the carrier is old prior art and the value sits in the substance | the note, Dec 8, 2026 |

Gap statement: a carrier gel is old. Any novelty or value would be in the payload substance and in how it is held and released, which this run does not model.

## 9. Not modeled, and leftovers to watch (exact gaps kept)

- The payload substance, its release path, its safety envelope, and its real specific energy: unknown, swept only.
- Chemical compatibility and swelling of gel with the payload; ageing and drying of hydrogels.
- Fire, toxicity and handling classes for any real payload.
- Near-miss kept: plain water gel stores 66.667 Wh/kg over 60 K against 68 Wh/kg for the SuperBattery; the gap is a factor of 1.02 [DERIVED], so a larger temperature swing or a latent-heat additive would be the cheapest thing to test first, for heat storage only.

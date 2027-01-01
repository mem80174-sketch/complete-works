# Interactive midair holo - eye safety, max-voxel and alignment pass (Dec 18, 2026)
PRIVATE, UNFILED. Local analysis only. No patent packet was modified, and nothing was filed, sent, uploaded or posted.

Tags: [PUBLISHED] = value printed in the cited source; [DERIVED] = arithmetic on published values; [MODELED] = output of the stated model; [ASSUMED] = my choice, project can change it; [NOMINAL] = standard textbook value; [OPEN] = not demonstrated.

Script: `03-unfiled/workspace-unfiled-ideas/interactive-holo/HOLO-EYE-SAFETY-AND-MAX-VOXEL-DEC18.py`  
Raw output: `03-unfiled/workspace-unfiled-ideas/interactive-holo/holo_eye_safety_max_voxel_dec18_results.txt`  
JSON: `03-unfiled/workspace-unfiled-ideas/interactive-holo/holo_eye_safety_max_voxel_dec18.json`

## Short answer
- **Laser eye safety:** an open-air femtosecond plasma filler cannot be a Class 1 product. One 50 uJ pulse is about 1,300x the IEC 60825-1 Class 1 single-pulse limit (about 3,300x if that pulse were 40 fs), and the filler average powers of 0.015 W to 0.75 W are about 7.9x to 393x the Class 1 average-power limit at 1045 nm. The direct-beam single-pulse hazard distance is about 0.61 m to 2.5 m from the focal point, so the beam stays hazardous across a room-scale distance. The consumer product can only be **Class 1 as an enclosed product**: laser, scanners and plasma volume sealed inside the housing, beam dump after the focal volume, IR-blocking / visible-pass windows on the AIRR light path, safety-interlocked access panels, and a hardware shutter. Hand-blanking is a backup, not the primary protection, because users touch the AIRR copy outside the housing, not the plasma.
- **Architecture B (visible LED / phosphor illumination, zero plasma):** the light reaching a 7 mm pupil is far below the visible Class 1 laser limit (worst-to-best about 0.000012x to 0.000061x from image luminance; isotropic upper bound about 0.0049x to 0.030x). LEDs are incoherent, so IEC 62471 lamp photobiological safety is the proper standard. A laser-based micro-projector would still be a laser and needs the enclosure logic.
- **Max voxels:** in the normal case the acoustic true-3D layer reaches about **7497 voxels/frame** at 40 kHz with 5 zone cells and change-only updates, still short of 10,000. It crosses 10,000 only with 80 kHz or 120 kHz plus zone cells plus change-only (about 1.499e+04 and 2.143e+04), and that depends on zone cells being independent and on only about 20% of voxels changing per frame [ASSUMED]. With the hybrid AIRR background the effective count passes 10,000 in every case, but those background elements are floating 2.5D pixels with limited parallax, not true 360-degree volumetric voxels.
- **Alignment:** worst and normal registration errors (16.68 mm and 2.556 mm RSS) are far above the 0.2909 mm limit at 1 m. Only the best case (0.0629 mm RSS, 0.1125 mm linear sum) gets under both limits, and it needs camera closed-loop calibration plus one-tick (25 us) clock locking.

## 1. Laser eye safety (ANSI Z136.1-2014 and IEC 60825-1:2014)
### 1.1 Published limits used
| Limit | Value | Source |
|---|---|---|
| ANSI ocular MPE, point source, 400-700 nm and 700-1050 nm, single pulse 1e-13 to 1e-11 s | 1.0 x 10^-7 J/cm2 | ANSI Z136.1-2014 Tables 5b, 5c [PUBLISHED] |
| ANSI pulses shorter than 100 fs (400-1400 nm) | limit peak irradiance to the MPE for a 100 fs pulse, so allowed energy scales with pulse duration | ANSI Z136.1-2014 section 8.2.2 [PUBLISHED] |
| ANSI average irradiance MPE, 500-700 nm, 10 to 30,000 s | 1.0 x 10^-3 W/cm2 | ANSI Z136.1-2014 Table 5b [PUBLISHED] |
| ANSI limiting aperture, 400-1200 nm | 7 mm | ANSI Z136.1-2014 Table 8a [PUBLISHED] |
| ANSI repetitive pulses, Cp | Cp = 1.0 when pulse duration <= tmin (5 us for 400-1050 nm); Rule 3 only for alpha > 5 mrad | ANSI Z136.1-2014 Table 6c, section 8.2.3 [PUBLISHED] |
| IEC Class 1 AEL, 400-700 nm and 700-1050 nm, 1e-13 to 1e-11 s | 3.8 x 10^-8 J | IEC 60825-1:2014 Table 3 [PUBLISHED] |
| IEC durations under 1e-13 s | equivalent power of the AEL at 1e-13 s | IEC 60825-1:2014 Table 3 Note b [PUBLISHED] |
| IEC Class 1 average AEL, 500-700 nm, >= 10 s | 3.9 x 10^-4 W; 700-1050 nm multiplied by C4 = 10^(0.002(lambda-700)) | IEC 60825-1:2014 Tables 3 and 9 [PUBLISHED] |
| IEC pulse trains, pulses <= Ti (5 us), time base > 0.25 s | C5 = 1.0 for N <= 600; C5 = 5 N^-0.25 for N > 600, minimum 0.4 | IEC 60825-1:2014 section 4.3 f) [PUBLISHED] |

On the task's N^(-0.25) pulse-train factor: in the 2014 editions it does not reduce the limit for a point-source ultrashort beam. ANSI 2014 sets Cp = 1.0 for pulses of 5 us or shorter, and IEC 2014 applies 5 N^-0.25 only above 600 pulses with a floor of 0.4. The single-pulse rule dominates anyway, because each pulse is far above the single-pulse limit.

### 1.2 Single-pulse comparison (whole pulse into a 7 mm pupil)
| Laser case | Pulse | Energy | ANSI limit in 7 mm | Energy / ANSI | IEC Class 1 AEL | Energy / IEC |
|---|---|---|---|---|---|---|
| System A, 800 nm | 40 fs | 200 uJ | 1.539e-08 J | 1.299e+04x | 1.52e-08 J | 1.316e+04x |
| System B, 1045 nm | 269 fs | 50 uJ | 3.848e-08 J | 1299x | 3.8e-08 J | 1316x |
| Task wording case, 1045 nm | 40 fs | 50 uJ | 1.539e-08 J | 3248x | 1.52e-08 J | 3289x |
| Visible sensitivity case, 532 nm | 40 fs | 50 uJ | 1.539e-08 J | 3248x | 1.52e-08 J | 3289x |

Notes: System A threshold pulse energy for plasma is about 0.2 mJ at 30 fs, 800 nm, 1 kHz; System B is 1045 nm, 269 fs, up to 50 uJ, 200 kHz [PUBLISHED Ochiai 2016]. The task wording '40 fs, 50 uJ' mixes System A pulse length with System B energy, so it is modeled as a sensitivity case [ASSUMED mixing].

### 1.3 Average power and enclosure attenuation
| Laser case | IEC Class 1 avg AEL | 0.015 W / AEL | 0.15 W / AEL | 0.75 W / AEL | Single-pulse attenuation needed for Class 1 enclosure |
|---|---|---|---|---|---|
| System A, 800 nm | 0.6181 mW | 24.27x | 242.7x | 1213x | 1.316e+04x (41.19 dB) |
| System B, 1045 nm | 1.91 mW | 7.853x | 78.53x | 392.6x | 1316x (31.19 dB) |
| Task wording case, 1045 nm | 1.91 mW | 7.853x | 78.53x | 392.6x | 3289x (35.17 dB) |
| Visible sensitivity case, 532 nm | 0.39 mW | 38.46x | 384.6x | 1923x | 3289x (35.17 dB) |

Filler average powers 0.015 / 0.15 / 0.75 W come from the earlier filler model (300 / 3,000 / 15,000 pulses/s x 50 uJ) [DERIVED, results.txt GAP 3].

### 1.4 Nominal ocular hazard distance (NOHD)
Direct beam, focused, measured from the focal point: NOHD = (1/phi) sqrt(1.27 Q / H_MPE), ANSI Z136.1-2014 Eq. B.51 [PUBLISHED form]. Full-angle divergence of the focusing cone phi = 2 lambda / wf from Ochiai Eq. 1 [DERIVED]. Focal spot area 2 x 10^-7 cm2 [PUBLISHED Ochiai 2016, System A], equivalent diameter 5.05 um [DERIVED]; the same spot is assumed for System B [ASSUMED].

| Laser case | Divergence | Single-pulse NOHD (ANSI) | Avg NOHD 0.015 W | Avg NOHD 0.15 W | Avg NOHD 0.75 W |
|---|---|---|---|---|---|
| System A, 800 nm | 0.3171 rad | 2.513 m | 0.1093 m | 0.3458 m | 0.7732 m |
| System B, 1045 nm | 0.4142 rad | 0.6084 m | 0.04762 m | 0.1506 m | 0.3367 m |
| Task wording case, 1045 nm | 0.4142 rad | 0.962 m | 0.04762 m | 0.1506 m | 0.3367 m |
| Visible sensitivity case, 532 nm | 0.2108 rad | 1.89 m | 0.207 m | 0.6546 m | 1.464 m |

The converging beam before the focus is hazardous too, so the whole beam path from the laser to the dump is a hazard zone.

Diffuse / scattered light. Isotropic estimate: NOHD = sqrt(E / (4 pi H_MPE)) [MODELED]. No published plasma glow fraction or forward-transmission fraction was found in the sources read, so the fractions are swept [ASSUMED].

| Laser case | Plasma glow fraction [ASSUMED] | Glow diffuse NOHD | Scattered laser fraction [ASSUMED] | Isotropic scatter NOHD | Beam-like forward leak NOHD |
|---|---|---|---|---|---|
| System A, 800 nm | 1e-06 | 0.01995 cm | 0.01 | 1.995 cm | 25.13 cm |
| System A, 800 nm | 1e-04 | 0.1995 cm | 0.1 | 6.308 cm | 79.48 cm |
| System A, 800 nm | 1e-02 | 1.995 cm | 0.5 | 14.1 cm | 177.7 cm |
| System B, 1045 nm | 1e-06 | 0.006308 cm | 0.01 | 0.6308 cm | 6.084 cm |
| System B, 1045 nm | 1e-04 | 0.06308 cm | 0.1 | 1.995 cm | 19.24 cm |
| System B, 1045 nm | 1e-02 | 0.6308 cm | 0.5 | 4.46 cm | 43.02 cm |
| Task wording case, 1045 nm | 1e-06 | 0.009974 cm | 0.01 | 0.9974 cm | 9.62 cm |
| Task wording case, 1045 nm | 1e-04 | 0.09974 cm | 0.1 | 3.154 cm | 30.42 cm |
| Task wording case, 1045 nm | 1e-02 | 0.9974 cm | 0.5 | 7.052 cm | 68.02 cm |
| Visible sensitivity case, 532 nm | 1e-06 | 0.009974 cm | 0.01 | 0.9974 cm | 18.9 cm |
| Visible sensitivity case, 532 nm | 1e-04 | 0.09974 cm | 0.1 | 3.154 cm | 59.76 cm |
| Visible sensitivity case, 532 nm | 1e-02 | 0.9974 cm | 0.5 | 7.052 cm | 133.6 cm |

Reading: the plasma glow itself is weak at viewing distances, but scattered or forward laser light, and any mirror-like reflection from capsules, glass, beads or beam splitters, can stay hazardous tens of centimetres to metres away. The laser beam, not the glow, sets the hazard.

### 1.5 Can open-air femtosecond plasma ever be Class 1 without an enclosure?
No, not while the plasma voxel is reachable by a straight beam path or a mirror-like reflection. The pulse energy needed to ionize air (about 0.2 mJ at 30 fs for System A, 50 uJ for System B [PUBLISHED]) is thousands of times the Class 1 single-pulse AEL, and the beam must pass through the space to reach the focus. Lowering the filler duty cuts average power but not the single-pulse energy, so the single-pulse rule still fails. Ochiai 2016 itself states the sources are Class 4 and that the plasma poses danger to the retina [PUBLISHED].

### 1.6 Architecture required for a Class 1 enclosed consumer product
1. Put the laser, scanners, focusing optics and the whole plasma volume inside a protective housing with no user-reachable beam path. The displayed content reaches the user only as the AIRR floating copy outside the housing.
2. Beam dump: terminate the diverging beam after the focal volume in an absorbing dump rated for the average and peak power, placed so no specular return can reach a window.
3. Windows on the AIRR light path: for 800 nm or 1045 nm lasers, use IR-blocking / visible-pass filters so the visible capsule and plasma light leaves toward the AIRR optics while laser-wavelength leakage is cut by at least the attenuation in table 1.3 (about 31 dB to 41 dB single pulse) plus margin [DERIVED requirement]. Visible-laser variants (for example 532 nm) cannot use wavelength filtering and need the beam fully trapped by geometry and baffles.
4. Access panels with safety interlocks that cut the beam when a panel is removed or opened (IEC 60825-1 protective housing and safety interlock requirements) [PUBLISHED scope].
5. Shutter latency: at 200 kHz a 1 ms cutoff still lets about 200 pulses (0.01 J at 50 uJ) through [DERIVED]; one 40 kHz acoustic tick (25 us) lets about 5 pulses through. Use a hardware shutter or supply cut in the tens of microseconds for service faults.
6. Active hand-blanking under 1 ms as a secondary layer: blank the laser if a hand or object is detected inside the cavity, and if any window or interlock sensor disagrees. Ochiai 2016 shut the plasma off within one 60 Hz frame (17 ms) on touch [PUBLISHED], 17x slower than 1 ms.
7. Single-fault check: housing and windows must survive a beam parked on them by a scanner fault.
8. Keep the potted laser safety controller with tamper mesh and owner re-key (Part V numeral 514).
9. Final classification needs a laser safety officer measurement of accessible emission under IEC 60825-1, including service conditions.

### 1.7 Architecture B: visible RGB LED / phosphor illumination, zero plasma
| Case | LED flux | Efficacy [ASSUMED] | LED optical power | Pupil power from image luminance | Ratio to IEC Class 1 0.39 mW | Isotropic upper bound pupil power | Ratio |
|---|---|---|---|---|---|---|---|
| worst | 15.71 lm | 100 lm/W | 0.1571 W | 4.739e-09 W | 1.215e-05x | 1.924e-06 W | 0.004934x |
| normal | 23.56 lm | 150 lm/W | 0.1571 W | 6.168e-09 W | 1.581e-05x | 1.924e-06 W | 0.004934x |
| best | 47.12 lm | 200 lm/W | 0.2356 W | 2.378e-08 W | 6.098e-05x | 1.155e-05 W | 0.0296x |

LED flux values are from the earlier brightness model [MODELED, results.json]. Image luminance 80 / 156.2 / 200.7 cd/m2 [PUBLISHED/DERIVED]. Architecture B removes the plasma hazard entirely and lights capsules with visible LEDs or phosphor sources inside the cavity, with AIRR floating the copy outside. Trade-off: it loses the laser's pinpoint filler detail, so fine detail has to come from the AIRR background layer and smaller capsules.

## 2. Max-voxel scaling
### 2.1 Frequency and air absorption (ISO 9613-1, 20 C, 50% RH)
Implementation check: 100 kHz gives 3.28 dB/m, matching the 3.28 dB/m reference value [DERIVED].

| Frequency | Wavelength | Half wavelength | Voxel pitch used | Absorption | Loss over 0.30 m | Loss over 0.60 m | Distance to 6 dB loss |
|---|---|---|---|---|---|---|---|
| 40 kHz | 8.575 mm | 4.287 mm | 4.287 mm | 1.318 dB/m | 0.3955 dB | 0.7909 dB | 4.552 m |
| 80 kHz | 4.287 mm | 2.144 mm | 2.144 mm | 2.606 dB/m | 0.7818 dB | 1.564 dB | 2.302 m |
| 120 kHz | 2.858 mm | 1.429 mm | 1.5 mm | 4.043 dB/m | 1.213 dB | 2.426 dB | 1.484 m |

Humidity sensitivity: at 20% RH, 0.7832 / 1.577 / 2.861 dB/m; at 80% RH, 1.232 / 3.096 / 4.922 dB/m (40 / 80 / 120 kHz) [DERIVED].

Voxel pitch = max(half wavelength, capsule diameter about 1.5 mm [PUBLISHED Fushimi 2019]). So 120 kHz gains less than the half-wavelength ratio because capsules about 1.5 mm across cannot sit 1.43 mm apart. Inside a dome under about 0.6 m the absorption loss stays a few dB even at 120 kHz, so attenuation does not rule out higher frequencies at this size; the harder limit is element size. Nyquist element pitch is the half wavelength (4.29 / 2.14 / 1.43 mm), while the baseline uses 10 mm transducers [PUBLISHED MA40S4S], so 80 kHz and 120 kHz need smaller transducer elements.

### 2.2 Parallel zone cells (3-6 outer prism spheres + centre hub)
| Case | Frequency | Zone cells | Cell radius | Traps per cell | Traps total | Neighbour isolation | Independent by distance? |
|---|---|---|---|---|---|---|---|
| worst | 40 kHz | 1 | 0.1 m | 10 | 10 | 12.44 dB | no |
| normal | 40 kHz | 5 | 0.075 m | 17.26 | 86.29 | 12.34 dB | no |
| best | 80 kHz | 7 | 0.15 m | 69.03 | 483.2 | 13.21 dB | no |

Cell radii, separation (3x cell radius) and the 20 dB independence threshold are [ASSUMED]. Traps per cell use 20.48 emitters per independently held particle (512/25) [DERIVED from PUBLISHED Marzo 2019], capped at the published 10 / 25 counts for worst / normal. Distance alone gives only about 12-13 dB of neighbour isolation, so cells are not independent unless baffles/absorbers, different drive frequencies per cell, or time-interleaving are added; time-interleaving removes the parallel gain [OPEN].

### 2.3 POV scanning step table (acoustic true-3D voxels per frame)
| Step | Worst | Normal | Best |
|---|---|---|---|
| S0 baseline: 40 kHz, one array, frame 1/refresh | 18.66 | 434.4 | 2.414e+04 |
| S1 + afterglow window max(1/refresh, tau) | 18.66 | 434.4 | 2.414e+04 |
| S2 + frequency lever | 18.66 | 434.4 | 4.828e+04 |
| S3 + parallel zone cells | 18.66 | 1499 | 8.453e+04 |
| S4 + change-only updates | 37.32 | 7497 | 1.691e+06 |

Afterglow windows 10 / 33 / 100 ms [ASSUMED per task] do not extend the baseline windows, because the baseline refresh choices (90 / 30 / 10 Hz) already give frame windows of 11.1 / 33.3 / 100 ms. Afterglow still helps brightness and smoothness, but it adds no voxel count here. Change-only fractions 0.50 / 0.20 / 0.05 [ASSUMED]; change-only only works while unchanged voxels stay visible, either held in place or held by persistence.

### 2.4 Static-lattice mode
| Case | Capsules loaded [ASSUMED] | Simultaneously lit [ASSUMED] | Independent traps total | Static voxels | Lattice sites in volume |
|---|---|---|---|---|---|
| worst | 1000 | 250 | 10 | 10 | 2.657e+04 |
| normal | 2000 | 1000 | 86.29 | 86.29 | 8.969e+04 |
| best | 6000 | 6000 | 483.2 | 483.2 | 5.74e+06 |

The volume has plenty of lattice sites, but independent traps, not sites, limit a parked static lattice (published independent control: 25 particles with 512 emitters [PUBLISHED Marzo 2019]).

### 2.5 Hybrid with AIRR background
| Case | Refresh | Afterglow | Brightness | POV acoustic (final) | Static acoustic | AIRR blur | AIRR background elements | Effective POV + AIRR | Effective static + AIRR |
|---|---|---|---|---|---|---|---|---|---|
| worst | 90 Hz | 10 ms | 80 cd/m2 | 37.32 | 10 | 0.7624 mm | 5.405e+04 | 5.409e+04 | 5.406e+04 |
| normal | 30 Hz | 33 ms | 156.2 cd/m2 | 7497 | 86.29 | 1.313 mm | 4.098e+04 | 4.847e+04 | 4.106e+04 |
| best | 10 Hz | 100 ms | 200.7 cd/m2 | 1.691e+06 | 483.2 | 5.193 mm | 1.049e+04 | 1.701e+06 | 1.097e+04 |

AIRR background area = dome cross-section [ASSUMED]. AIRR blur model in section 3. Background elements are floating pixels that follow the AIRR mirror geometry, so they carry fine detail and limited parallax, not full 360-degree volumetric parallax.

### 2.6 Normal case: what reaches 10,000 acoustic voxels
| Normal case | Without change-only | With change-only (20% [ASSUMED]) |
|---|---|---|
| 40kHz single | 434.4 | 2172 |
| 40kHz zones | 1499 | 7497 |
| 80kHz single | 868.8 | 4344 |
| 80kHz zones | 2999 | 1.499e+04 |
| 120kHz single | 1242 | 6208 |
| 120kHz zones | 4286 | 2.143e+04 |

Normal 40 kHz with zone cells needs a change fraction <= 0.1499; normal 80 kHz with zone cells needs <= 0.2999 [DERIVED].

### 2.7 Scan dynamics
| Case | Voxel pitch | Scan speed | Dwell per voxel | Turn acceleration at radius = pitch |
|---|---|---|---|---|
| worst | 4.287 mm | 0.72 m/s | 5.955 ms | 12.33 g |
| normal | 4.287 mm | 2.235 m/s | 1.918 ms | 118.8 g |
| best | 2.144 mm | 3.75 m/s | 0.5717 ms | 668.7 g |

Particle dynamics are nonlinear and distort the image, more at higher speed [PUBLISHED Fushimi 2019]. The best-case counts assume the published top speeds hold for fine detail, which is not demonstrated for dense content (the MATD paper reports complex rasterized content needed long-exposure photos) [PUBLISHED Hirayama 2019].

## 3. Three-layer alignment and sync budget
Doubling limits at 1 arcminute: 0.2909 mm at 1.0 m and 0.1454 mm at 0.5 m [NOMINAL/DERIVED].

### 3.1 AIRR sharpness (blur, not registration)
| Case | Retro element | Geometric blur | Diffraction blur at 0.20 m | Combined blur |
|---|---|---|---|---|
| worst | 0.4 mm | 0.4 mm | 0.649 mm | 0.7624 mm |
| normal | 0.2 mm | 0.2 mm | 1.298 mm | 1.313 mm |
| best | 0.05 mm | 0.05 mm | 5.192 mm | 5.193 mm |

Element sizes: 0.20 mm and 0.40 mm micro-prism retro-reflectors tested at 200 mm floating distance, with diffraction dominating below about 400 um [PUBLISHED, Optical Review 2026]; 50 um mean glass bead diameter is standard practice in retro-reflective coatings [PUBLISHED, WO2007028961A2 citing prior art]. No numeric AIRR lp/mm resolution value could be retrieved this session: the AIRR MTF papers (Optics Express 2020; OSA Continuum 2021; IEICE 2017) were not downloadable from this box. The blur values are therefore modeled from element size and diffraction [MODELED], not measured. Blur hurts sharpness; registration uses centroids, which can be located more precisely than the blur width.

### 3.2 Beam-splitter tilt
| Case | Tilt [ASSUMED] | Object distance [ASSUMED] | Lateral shift (2 L theta) |
|---|---|---|---|
| worst | 1000 urad | 0.3 m | 0.6 mm |
| normal | 250 urad | 0.2 m | 0.1 mm |
| best | 50 urad | 0.2 m | 0.02 mm |

### 3.3 Error stack
| Case | Acoustic jitter | AIRR registration | Beam-splitter shift | Static RSS | Skew | Dynamic at 0.5 m/s | Total RSS | Total linear | Under 0.2909 mm at 1 m (RSS/linear) | Under 0.1454 mm at 0.5 m (RSS/linear) |
|---|---|---|---|---|---|---|---|---|---|---|
| worst | 0.5 mm | 0.5 mm | 0.6 mm | 0.9274 mm | 33.3 ms | 16.65 mm | 16.68 mm | 18.25 mm | no/no | no/no |
| normal | 0.5 mm | 0.15 mm | 0.1 mm | 0.5315 mm | 5 ms | 2.5 mm | 2.556 mm | 3.25 mm | no/no | no/no |
| best | 0.05 mm | 0.03 mm | 0.02 mm | 0.06164 mm | 0.025 ms | 0.0125 mm | 0.0629 mm | 0.1125 mm | yes/yes | yes/yes |

Acoustic jitter 0.5 mm is the Pixie Dust position resolution [PUBLISHED]; best 0.05 mm assumes camera closed-loop correction [ASSUMED]. AIRR registration residuals are [ASSUMED]. Skew values are from results.txt GAP 5 (33.3 ms, 5 ms, one 40 kHz tick = 25 us). Hand/object speed 0.5 m/s [ASSUMED].

### 3.4 Hardware spec needed (linear-sum budget, four equal shares)
| Viewing distance | Limit | Share per term | Max layer skew | In 40 kHz ticks | Max beam-splitter tilt | Max acoustic jitter | Max AIRR registration |
|---|---|---|---|---|---|---|---|
| 0.5 m | 0.1454 mm | 0.03636 mm | 72.72 us | 2.909 | 90.9 urad | 0.03636 mm | 0.03636 mm |
| 1.0 m | 0.2909 mm | 0.07272 mm | 145.4 us | 5.818 | 181.8 urad | 0.07272 mm | 0.07272 mm |

So the strict 0.5 m limit needs skew at or below about 73 us, which one 25 us tick meets with margin, beam-splitter tilt at or below about 91 urad, and acoustic and AIRR registration each at or below about 0.036 mm, which needs camera-based closed-loop calibration on fiducial capsules. For sharpness, choose retro elements near 0.2-0.4 mm rather than 50 um beads, because the modeled diffraction blur grows as elements shrink.

| Case | Modeled AIRR blur | Signal units needed to centroid to 0.0364 mm |
|---|---|---|
| worst | 0.7624 mm | 439.6 |
| normal | 1.313 mm | 1305 |
| best | 5.193 mm | 2.039e+04 |

## Honest limits
- All results are paper models. No bench test of lasers, traps, capsules or AIRR optics was run.
- Plasma glow fraction, scattered laser fraction, zone isolation threshold, capsule counts, change fractions and several registration residuals are assumptions.
- AIRR resolution in lp/mm was not retrieved; blur is modeled.
- Zone-cell independence is not demonstrated; the normal-case acoustic path to 10,000 depends on it.
- Product classification requires measurement by a laser safety officer.

## Sources
- ANSI Z136.1-2014, American National Standard for Safe Use of Lasers: https://law.resource.org/pub/us/cfr/ibr/inc/ansi/ansi.z136.1.2014.pdf (Tables 5b, 5c, 6a, 6c, 8a; sections 8.2.2, 8.2.3; Eq. B.51)
- IEC 60825-1:2014, Safety of laser products - Part 1: https://avadocuments2026.com/preview/iec-60825-1-2014.pdf (Tables 2, 3, 9; section 4.3 e, f; protective housing and safety interlocks)
- ISO 9613-1:1993, atmospheric absorption: https://preview.sist.si/sist-preview/17426/3a2d69b767024b74805b83b063a91445/ISO-9613-1-1993.pdf (Eqs. 3-5); humidity conversion from https://github.com/dougjam/demos/blob/master/atmospheric-absorption/SPEC_AtmosphericAbsorption.md
- Ochiai et al., Fairy Lights in Femtoseconds, ACM Trans. Graph. 35(2) (2016): https://hoshistar81.jp/pdf/2016ToG.pdf
- Optical Review (2026), Modeling of imaging property in optical system of AIRR: https://link.springer.com/article/10.1007/s10043-026-01034-w
- WO2007028961A2, retro-reflective coatings (bead diameters): https://patents.google.com/patent/WO2007028961A2/en
- Kheibarihafshejani and Park, review of retroreflector arrays, J. Phys. Photonics 8 (2026) 042001: https://iopscience.iop.org/article/10.1088/2515-7647/aeaf98/pdf
- AIRR MTF papers not retrieved (listed for follow-up): https://doi.org/10.1364/oe.408983 ; https://doi.org/10.1364/osac.416504 ; https://doi.org/10.1587/transele.e100.c.958
- Earlier holo sources (Marzo 2019, Hirayama 2019, Fushimi 2019, Ochiai Pixie Dust 2014, Yamamoto 2014 AIRR): `03-unfiled/workspace-unfiled-ideas/interactive-holo/SOURCES.md`

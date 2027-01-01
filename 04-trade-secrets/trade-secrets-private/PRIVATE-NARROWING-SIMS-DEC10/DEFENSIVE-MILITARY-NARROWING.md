CONFIDENTIAL - TRADE SECRET OF the project

# DEFENSIVE MILITARY NARROWING SIMS - PRIVATE DEC10

PRIVATE. Sole inventor the project. Never into any packet, safe summary or public file. No claim text. Not legal advice; counsel confirms. Nothing filed, signed, paid, sent or posted. Written (America/Los_Angeles), asked in. Labels: [PUBLISHED] source figure as printed, [DERIVED] math on published figures, [MODELED] generic model output, [ASSUMED] placeholder input. No over-unity. Defensive protection only: zero weapon, blast or nuclear-yield numbers. No property of any of the unbuilt recipes is used or invented; the materials enter only as swept unknowns, and outputs are target windows. Code: sims/narrowing_sims.py; every number below is in sims/NARROWING_SIMS.json.

## 1. Body armor / impact stack (PROT-DRESS, GEM-DRESS)

### 1a. Bars and inputs
- [PUBLISHED] NIJ 0101.07 sec 6.1.3.1 (primary PDF ojp.gov/pdffiles1/nij/307346.pdf, cover dated October 2023, Addendum 1 November 12, 2024): each backface deformation BFDi <= 44.0 mm, OR (44.0 mm <= BFDi <= 50.0 mm AND BFDave + k1*s <= 44.0 mm); any BFDi > 50.0 mm fails. Clay check (App. B): each drop 19.0 mm +/- 3.0 mm, mean 19.0 mm.
- [PUBLISHED] NIJ 0123.00 test threats used for protective sizing only: RF1 7.62x51mm M80 Ball 147 grain at 2780 ft/s (847 m/s); RF3 .30-06 M2 AP 165.7 grain at 2880 ft/s (878 m/s). Shots must not perforate at reference velocity + 9.1 m/s, so the model sizes to 856.1 m/s and 887.1 m/s.
- [PUBLISHED] densities (Wikipedia/CRC): B4C 2.50, SiC (hex) 3.16, Al2O3 3.987 g/cm3; UHMWPE-class backing 0.97 g/cm3. Sintered armor-grade tiles run a bit lower than these crystal values.
- [ASSUMED] backing strain x strength (eps*sigma) classes: 1.75e7 Pa (0.035 x 0.5 GPa laminate), 3.5e7 Pa (0.035 x 1.0 GPa), 7.0e7 Pa (0.035 x 2.0 GPa).

### 1b. Florence weight frontier [MODELED, Florence 1969 ballistic-limit model]
Minimum total areal density (kg/m2) that holds the threat at reference + 9.1 m/s, with the ceramic share optimized:

| Threat | Ceramic | Backing 1.75e7 Pa | 3.5e7 Pa | 7.0e7 Pa |
|---|---|---|---|---|
| RF1 M80 | B4C | 42 | 38 | 34 |
| RF1 M80 | SiC | 50 | 44 | 38 |
| RF1 M80 | Al2O3 | 58 | 50 | 44 |
| RF3 M2 AP | B4C | 46 | 40 | 34 |
| RF3 M2 AP | SiC | 52 | 46 | 40 |
| RF3 M2 AP | Al2O3 | 60 | 54 | 46 |

- Best ceramic share of the areal density lands at 0.64 to 0.78 in every case (e.g. B4C RF1: 0.70 at 20 kg/m2, 0.76 at 30 and 40, 0.78 at 50). Plain reading: about three quarters of the weight belongs in the strike face; a backing-heavy stack wastes weight.
- B4C saves 6 to 8 kg/m2 over SiC and 10 to 16 kg/m2 over Al2O3 at the same backing.
- Doubling backing eps*sigma saves 4 to 8 kg/m2. This is where a better backing or interlayer recipe pays first.
- Diminishing returns (B4C, RF1): each extra 2 kg/m2 cuts the required backing strength by 33.4618% at 20 kg/m2, 28.043% at 30, 23.3812% at 40, 19.8436% at 50, 17.1227% at 60. Extra thickness keeps helping, but each step buys about half as much at 60 as at 20.
- Honest limits: Florence assumes a blunt, deformable projectile and an ideal 63 degree cone. It is weakest for hard-core AP threats (RF3), so the RF3 rows are a sizing pointer only.

### 1c. Dent (BFD) knobs [MODELED relative model]
- [DERIVED] clay calibration: impactor 1.043 kg, 63.5 mm, 2.0 m drop [ASSUMED carried from NIJ 0101.06 into ASTM E3004, ASTM text not opened] gives 20.4567 J into a 19.0 mm cap of 2.88254e-5 m3, so effective clay flow pressure is 709675 Pa.
- Model: energy left after momentum sharing with the cone and engaged backing, spread over deforming radius b. Absolute dent is not predictive, so a baseline (8 mm B4C + 12 mm UHMWPE-class, 31.64 kg/m2) is [ASSUMED] to sit exactly at 44.0 mm and every change is shown relative to it.
- Backing thickness (same 8 mm B4C): 8 mm -> 105.0227 mm, 10 mm -> 67.4288 mm, 12 mm -> 44 mm, 14 mm -> 29.278 mm, 16 mm -> 19.8928 mm, 20 mm -> 9.7694 mm. The dent falls very steeply near the bar, then flattens; past about 16 mm (35.52 kg/m2) more backing mostly adds weight.
- Interlayer target windows (the gel / energy-dispersing layer as an unknown; spread multiplies the deforming radius, absorb is the energy share it soaks):

| Interlayer spread x | absorb 0% | 10% | 20% | 30% | 40% |
|---|---|---|---|---|---|
| 1.0 | 44 | 39.6 | 35.2 | 30.8 | 26.4 |
| 1.1 | 31.8638 | 28.6774 | 25.491 | 22.3047 | 19.1183 |
| 1.2 | 23.5788 | 21.2209 | 18.863 | 16.5052 | 14.1473 |
| 1.3 | 17.7837 | 16.0053 | 14.2269 | 12.4486 | 10.6702 |
| 1.5 | 10.6246 | 9.5621 | 8.4996 | 7.4372 | 6.3747 |

- What narrowed: spread enters about squared (plus extra engaged mass), absorption enters only linearly. A 10% wider spread (31.8638 mm) beats 30% absorption with no spread (30.8 mm). So the lab target for the gel interlayer is lateral spreading first, energy soak second. Simple-formula windows (no mass coupling, conservative): to reach 30 mm needs absorb 0.318182 alone or spread 1.21106 alone; to reach 20 mm needs absorb 0.545455 or spread 1.48324.
- Still needs: NIJ range shots on conditioned clay for every stack (V50, P-BFD, the 44.0 / 50.0 mm statistics), plus the gel's measured spread and soak.

## 2. Rad-hard electronics, graded-Z shielding, BA spreader (MIL-B53, MIL-C3)

### 2a. Bars and inputs
- [PUBLISHED] Microchip RTG4: TID above 100 krad (DERIVED above 1000 Gy), SEL and configuration upset immunity above LET 103 MeV cm2/mg.
- [PUBLISHED] NIST mass attenuation mu/rho (cm2/g) at 0.1 / 0.5 / 1 / 2 MeV: Al 0.1704 / 0.08445 / 0.06146 / 0.04324; Cu 0.4584 / 0.08362 / 0.05901 / 0.04205; Sn 1.676 / 0.09374 / 0.05800 / 0.04112; Ta 4.302 / 0.1352 / 0.06567 / 0.04413; W 4.438 / 0.1378 / 0.06618 / 0.04433; polyethylene 0.1719 / 0.09947 / 0.07262 / 0.05064.
- [PUBLISHED empirical] Katz-Penfold electron range (g/cm2): 0.5 MeV 0.163753, 1 MeV 0.412, 2 MeV 0.945789, 3 MeV 1.484, 4 MeV 2.014.
- [ASSUMED] every stack is 1.5 g/cm2 total (about 5.5556 mm of aluminum); brems photons at E/3; narrow beam, no buildup.

### 2b. Equal-mass stacks [MODELED]
| Stack (outer -> inner) | Thickness mm | 100 keV photon pass | 1 MeV photon pass | 1 MeV e- brems out | 2 MeV e- brems out |
|---|---|---|---|---|---|
| all Al (baseline box) | 5.5556 | 0.774452 | 0.911932 | 0.00679329 | 0.0142359 |
| all polyethylene | 15.9574 | 0.772711 | 0.896793 | 0.00283742 | 0.00599443 |
| Ta then Al | 3.6928 | 0.0649226 | 0.909631 | 0.0337403 | 0.05171 |
| Al, Ta, Cu (low-Z outer) | 3.3435 | 0.0829523 | 0.91042 | 0.00600704 | 0.0267758 |
| W, Cu, Al, PE (high-Z outer) | 5.382 | 0.0772012 | 0.907134 | 0.0343254 | 0.0513585 |
| PE, Al, W, Cu (low-Z outer) | 5.382 | 0.0772012 | 0.907134 | 0.0034893 | 0.0244611 |

What narrowed:
- Order matters more than recipe. Same materials, same mass: low-Z outermost cuts brems from 1 MeV electrons from 0.0343254 to 0.0034893 (9.837331 times less) versus high-Z outermost [DERIVED from the table].
- High-Z in the middle cuts 100 keV photons about 10 times versus aluminum (0.0772012 vs 0.774452) at the same mass.
- At 1 MeV photons nothing helps much per gram (0.896793 to 0.911932 for every stack): Compton scattering is nearly Z-blind, so mass, not material, sets that line.
- 4 MeV electrons pass every 1.5 g/cm2 stack (range 2.014 g/cm2). The mission spectrum decides how much mass is worth it.
- LET above 103 MeV cm2/mg heavy ions are barely touched by any practical shield; that immunity must be in the part itself (RTG4-class design or the rad-tolerant domain logic).

### 2c. RTG4 margin [DERIVED, mission doses ASSUMED, design margin 2 ASSUMED]
Required dose cut to keep a part at 50 krad (half the 100 krad bar): 30 krad mission -> 0.6 (no shield needed), 100 -> 2, 300 -> 6, 1000 -> 20, 3000 -> 60.

### 2d. BA spreader in the shielded box [MODELED, Lee-Song-Au 1995 spreading resistance; 1 cm2 die, 40 mm plate, sink film 5000 W/m2K ASSUMED]
Junction rise at 100 W, 2 mm plate, bond lines 1e-6 m2K/W [ASSUMED]: Al 49.6412 K (6.78584 g), Cu 37.198 K (22.5189 g), BAs 900 W/m/K 26.3605 K (13.1193 g), BAs 1300 23.5454 K (13.1193 g), cBN 1600 22.3405 K (8.6708 g), diamond 2200 20.9029 K (8.83416 g).
- BAs at 1300 runs 13.6526 K cooler than copper and 26.0958 K cooler than aluminum at 100 W [DERIVED from above].
- Equal-temperature plate matching 3 mm copper (33.7784 g): BAs 900 needs 1.09 mm (7.15001 g), BAs 1300 0.74 mm (4.85414 g), cBN 0.6 mm (2.60124 g), diamond 0.43 mm (1.89934 g). Aluminum cannot match it at any thickness to 6 mm. So BA at 1300 saves 28.92426 g per 40 mm plate, 85.6297% of the copper mass [DERIVED].
- Combined shield + BA: the 28.92426 g a BA plate frees here can be re-spent as graded-Z shielding mass at no net weight gain; over the 1.5 g/cm2 stack that is 19.2828 cm2 of extra shield face per plate [DERIVED, 28.92426 g / 1.5 g/cm2]. The exact trade needs the real box geometry.
- Gap: published BAs crystals are about 4 x 2 x 1 mm. A 40 mm plate is a manufacturing target (the secret growing and seeding work), not a published part.

## 3. Passive craft signature and EM envelope (VESSEL-DEF)
- [MODELED] Stefan-Boltzmann (sigma 5.670374419e-8 W/m2/K4, PUBLISHED) and Planck 8-12 um band, 288.15 K background at emissivity 0.95 [ASSUMED]. Total emitted: 300 K skin at eps 0.95 436.335 W/m2, at eps 0.20 91.8601 W/m2; 340 K at eps 0.95 719.865, at eps 0.20 151.551 W/m2. LWIR contrast vs background: 300 K eps 0.95 +20.9584 W/m2; 310 K eps 0.95 +40.6994; 340 K eps 0.95 +111.472; 373.15 K eps 0.95 +210.004.
- What narrowed: dropping emissivity overshoots (300 K at eps 0.20 is -69.756 W/m2, colder-looking than the sea and sky), so the target is matching background, not minimum emission. Every 10 K of skin rise near 300 K roughly doubles LWIR contrast (20.9584 -> 40.6994 W/m2). Holding skin temperature near ambient (where the heat-store and spreader media come in) narrows the signature more than exotic coatings. Reflected sky and sun are ignored here and matter a lot for low-emissivity skins.
- [DERIVED] skin depth / absorption per 0.1 mm / far-field reflection: copper at 1 GHz 2.06288 um, 421.061 dB, 78.1126 dB; aluminum at 1 GHz 2.67267 um, 324.994 dB, 75.8632 dB; at 94 GHz copper 0.21277 um. A Galinstan-class liquid-metal coat at 1 GHz: 8.55622 um, 101.517 dB per 0.1 mm. So solid metal walls are never the weak point; seams, apertures and cable entries set real shielding.
- Real-world gaps (not guessed): ship radar cross-section, IR suppression specs, sonar and acoustic signatures, MIL-STD-461 / 464 limits, real seam and aperture leakage, steel resistivity and permeability per hull grade.

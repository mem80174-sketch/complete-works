# ROW 450 (AIR-GAP UNIT WITH PRISM PARTS AND A GATE) AND CRYSTAL HYPERLINK AND MONITOR - optics, isolation limits, bandwidth, thermal and power

Run: Fri Dec 11, 2026, PT (America/Los_Angeles). Public physics and published figures only. No claim work and no claim text. Nothing was built, bench-tested, filed, sent or posted. Existing packets and master files were read only.
Tags: [PUBLISHED] = figure printed by a source named below; [DERIVED] = arithmetic on published relations; [MODELED] = output of the sim in this folder; [ASSUMED] = input chosen for a sweep. No measured or published value is rounded; computed values are printed to 5 significant digits (full values are in results/).
Script: sims/row450_crystal_sim.py. Numbers: results/row450_crystal_results.json. Row 450 source: the words on an air-gap unit built from prism parts with a gate (light enters and is held; closing the gate stops it leaving). Crystal hyperlink and monitor source: the unfiled inventory rows for the crystal unit placed in the wrap-rack all-in-one and for a crystal screen. Optical constants: N-BK7 Sellmeier [PUBLISHED, SCHOTT]; silicone gels LS-3440 (1.40), LS-3443 (1.43), OC-431A (1.46) [PUBLISHED].

## 1. Findings in brief (hard limits first)

1. **A static prism or gel structure cannot trap light.** Linear, time-invariant, reciprocal media cannot isolate, so no arrangement of prisms and gel can make light enter and never leave [PUBLISHED: Jalas et al., Nature Photonics 7, 579 (2013)]. Isolation needs magneto-optics, nonlinearity or time modulation, each with finite isolation.
2. **Passive holding lasts about a nanosecond.** Light inside a BK7 cube is limited by the 4n^2 passive trapping bound (9.2027 for n = 1.5168 at 0.5876 um [PUBLISHED Yablonovitch 1982; DERIVED]); a 0.05 m cube holds light for 1.3595 ns, 0.02 m for 0.5438 ns and 0.2 m for 5.438 ns [MODELED].
3. **A switched gate holds light only for the loop time, and leaks.** Loop storage time tau = Q / omega: Si3N4 at Q 4.22e8 [PUBLISHED Puckett 2021] gives 351.73 ns; CaF2 whispering gallery at Q 3e11 [PUBLISHED Savchenkov 2007] gives 250.05 us [MODELED]. A gel loop at 0.1 dB/cm gives 2.0281 ns, so a published 3 ns switch is 1.4792 times tau; at 0.01 dB/cm tau is 20.281 ns [MODELED].
4. **A closed gate is never fully closed.** At 1570 nm, 1 mW stored with a 30 dB extinction ratio leaks a fraction 0.001 of the stored energy and 7903600000000 photons per second [MODELED]; even 120 dB leaves 7903.6 photons per second [MODELED]. Published isolators reach 30 to 40 dB (typical) and at least 55 dB in tandem [PUBLISHED, RP Photonics and Thorlabs].
5. **Gel on prism faces kills total internal reflection at 45 degrees.** BK7 to air has a critical angle of 41.245 degrees; to a 1.33 gel 61.264; 1.40 67.368; 1.43 70.523; 1.46 74.271 degrees [DERIVED]. A right-angle prism reflects by total internal reflection only against air; gel-coated faces need mirror coatings.
6. **Absorbed or leaked light becomes heat, and heat is a data channel.** Thermal covert channels are published at 1 to 8 bits per hour (BitWhisper [PUBLISHED, arXiv 1503.07919]) and an optical LED channel at 4000 bit/s (LED-it-GO [PUBLISHED, arXiv 1702.06715]). Closing the light path does not close thermal, acoustic or electrical paths, so "air-gap" cannot be modeled as absolute.
7. **Prism color separation is real but long.** A BK7 prism of 60 degree apex separates 450 and 650 nm by 0.95198 degrees at minimum deviation, so 1 mm of separation needs 0.060186 m of path; 45 degree apex 0.58218 degrees and 0.098416 m; 30 degree 0.34838 degrees and 0.16447 m [MODELED].
8. **Crystal hyperlink bridge bandwidth is not the limit; heat is.** A hybrid-bonded vertical bridge at 9 um pitch under a 10 mm hex side gives 6415 Tbit/s at 2 Gbit/s per bond (680.94 HBM3E stacks); at 50 um pitch 207.85 Tbit/s (22.062 stacks) [DERIVED]. TSMC SoIC lists up to 1.2 million interconnects per mm2 [PUBLISHED, listing level]. A series coolant path through 60 units of 100 W at 0.05 kg/s rises 28.216 K at cp 4182 [MODELED]; the existing spec's 28.219 K corresponds to cp of about 4181.9, so the two differ only by the cp used.
9. **A crystal monitor panel cannot shed unit heat by natural convection.** A 0.2 m2 panel back at 5 to 8 W/m2 K and 15 K rise sheds 15 to 24 W; a 100 W unit needs a 76.923 K rise and a 1200 W unit 923.08 K at h 6.5 [MODELED]. Forced air or liquid is required.
10. **Power by light covers only a small share at studied irradiance.** 20 units of 100 W electric need 4039.3 W optical at 68.9 percent conversion [PUBLISHED, Fraunhofer ISE 68.9 +/- 2.8 percent at 858 nm, 11.4 W/cm2]; the flux at 0.3 m is 0.35716 W/cm2, 0.03133 of the record test condition [MODELED]. One 10 mm hex face at record conditions yields 20.407 W electric [DERIVED].

## 2. Prism dispersion, N-BK7 [MODELED]

| Apex | Deviation 450 nm deg | Deviation 550 nm deg | Deviation 650 nm deg | Blue minus red deg | Path for 1 mm separation m | Path for 5 mm beam m |
|---|---|---|---|---|---|---|
| apex_30deg | 16.505 | 16.285 | 16.156 | 0.34838 | 0.16447 | 0.82233 |
| apex_45deg | 26.424 | 26.058 | 25.842 | 0.58218 | 0.098416 | 0.49208 |
| apex_60deg | 39.398 | 38.798 | 38.447 | 0.95198 | 0.060186 | 0.30093 |

Refractive index of N-BK7 [PUBLISHED Sellmeier, SCHOTT]: 0.4um 1.5308; 0.45um 1.5253; 0.5um 1.5214; 0.5876um 1.5168; 0.65um 1.5145; 0.7um 1.5131; 1.0um 1.5075; 1.55um 1.5007.

Backlight with a prism splitter against an absorbing color filter: the filter passes 0.33333 of white light [DERIVED]; a splitter at efficiency 0.5, 0.7 and 0.9 gives gains of 1.5, 2.1 and 2.7 times [DERIVED, idealized].

## 3. Passive trapping, escape and hold time [MODELED]

| Case | 4 n^2 | Escape fraction per face hit | Mean bounces to escape | Passive hold ns |
|---|---|---|---|---|
| BK7|cube 0.02 m | 9.2027 | 0.12405 | 8.0611 | 0.5438 |
| BK7|cube 0.05 m | 9.2027 | 0.12405 | 8.0611 | 1.3595 |
| BK7|cube 0.2 m | 9.2027 | 0.12405 | 8.0611 | 5.438 |
| gel 1.40|cube 0.02 m | 7.84 | 0.15007 | 6.6634 | 0.4149 |
| gel 1.40|cube 0.05 m | 7.84 | 0.15007 | 6.6634 | 1.0373 |
| gel 1.40|cube 0.2 m | 7.84 | 0.15007 | 6.6634 | 4.149 |
| gel 1.43|cube 0.02 m | 8.1796 | 0.14259 | 7.0133 | 0.44604 |
| gel 1.43|cube 0.05 m | 8.1796 | 0.14259 | 7.0133 | 1.1151 |
| gel 1.43|cube 0.2 m | 8.1796 | 0.14259 | 7.0133 | 4.4604 |

## 4. Gate loop storage time and bits stored [MODELED]

| Loop | tau | Bits stored at 100 Gbit/s |
|---|---|---|
| Si3N4 intrinsic Q 4.22e8 [PUBLISHED Puckett 2021] | 3.5173e-7 s | 35173 |
| CaF2 whispering gallery Q 3e11 [PUBLISHED Savchenkov 2007] | 0.00025005 s | 25005000 |
| gel loop loss 0.01 dB/cm | 20.281 ns | 2028.1 |
| gel loop loss 0.03 dB/cm | 6.7604 ns | 676.04 |
| gel loop loss 0.1 dB/cm | 2.0281 ns | 202.81 |
| gel loop loss 0.3 dB/cm | 0.67604 ns | 67.604 |
| gel loop loss 1.0 dB/cm | 0.20281 ns | 20.281 |

Leak through a closed gate, 1 mW stored, 1570 nm photon energy 1.2653e-19 J [DERIVED]:

| Extinction ratio | Fraction leaving | Leak power W | Photons per second |
|---|---|---|---|
| ER=20dB | 0.01 | 0.00001 | 79036000000000 |
| ER=30dB | 0.001 | 0.000001 | 7903600000000 |
| ER=40dB | 0.0001 | 1e-7 | 790360000000 |
| ER=55dB | 0.0000031623 | 3.1623e-9 | 24993000000 |
| ER=80dB | 1e-8 | 1e-11 | 79036000 |
| ER=120dB | 1e-12 | 1e-15 | 7903.6 |

## 5. Crystal hyperlink and monitor numbers [MODELED unless tagged]

Vertical bridge bandwidth (bonds per mm2 from pitch; 2 Gbit/s per bond [ASSUMED]; HBM3E stack 9.4208 Tbit/s [DERIVED from 9.2 Gbit/s x 1024 pins, PUBLISHED]):

| Case | Bonds per mm2 | Joint area mm2 | Bonds | Tbit/s | HBM3E stack multiples |
|---|---|---|---|---|---|
| pitch=50um|hex side=10mm | 400 | 259.81 | 103920 | 207.85 | 22.062 |
| pitch=50um|hex side=20mm | 400 | 1039.2 | 415690 | 831.38 | 88.25 |
| pitch=9um|hex side=10mm | 12346 | 259.81 | 3207500 | 6415 | 680.94 |
| pitch=9um|hex side=20mm | 12346 | 1039.2 | 12830000 | 25660 | 2723.8 |
| pitch=3um|hex side=10mm | 111110 | 259.81 | 28868000 | 57735 | 6128.5 |
| pitch=3um|hex side=20mm | 111110 | 1039.2 | 115470000 | 230940 | 24514 |

Optical edge links (hex edge 20 mm, 100 Gbit/s per wavelength [ASSUMED]):

| Case | Waveguides per edge | Tbit/s per edge | Tbit/s six edges |
|---|---|---|---|
| edge 20mm|wg pitch 127um|4 lambda x 100Gbps | 157.48 | 62.992 | 377.95 |
| edge 20mm|wg pitch 127um|8 lambda x 100Gbps | 157.48 | 125.98 | 755.91 |
| edge 20mm|wg pitch 127um|16 lambda x 100Gbps | 157.48 | 251.97 | 1511.8 |
| edge 20mm|wg pitch 250um|4 lambda x 100Gbps | 80 | 32 | 192 |
| edge 20mm|wg pitch 250um|8 lambda x 100Gbps | 80 | 64 | 384 |
| edge 20mm|wg pitch 250um|16 lambda x 100Gbps | 80 | 128 | 768 |

Series coolant rise:

| Case | Rise at last inlet K |
|---|---|
| 60 units x 100 W, mdot 0.05 kg/s | 28.216 |
| 30 units x 100 W, mdot 0.05 kg/s | 13.869 |
| 60 units x 100 W, mdot 0.2 kg/s | 7.054 |
| 60 units x 500 W, mdot 0.5 kg/s | 14.108 |

Display data rates: 4K60 10-bit 14.93 Gbit/s; 4K240 10-bit 59.72 Gbit/s; 8K60 10-bit 59.72 Gbit/s [DERIVED; DisplayPort 2.1 UHBR20 payload 77.37 Gbit/s PUBLISHED, VESA].

Panel back natural convection, 0.2 m2:

| Case | Heat shed W |
|---|---|
| h=5.0|dT=15.0K | 15 |
| h=5.0|dT=25.0K | 25 |
| h=5.0|dT=40.0K | 40 |
| h=8.0|dT=15.0K | 24 |
| h=8.0|dT=25.0K | 40 |
| h=8.0|dT=40.0K | 64 |
| h=25.0|dT=15.0K | 75 |
| h=25.0|dT=25.0K | 125 |
| h=25.0|dT=40.0K | 200 |

Power by light, 20 units of 500 W: optical 20197 W, flux at 0.3 m 1.7858 W/cm2 (0.15665 of the record condition) [DERIVED].

Published compute-density references: GB200 NVL72 rack 120 kW (1.6667 kW per GPU slot [DERIVED]); Cerebras CS-3 system 23 kW [PUBLISHED, page opened].

## 6. Informal prior-art check (not a legal opinion, not a search)

| Item | What published work shows | Source | Level |
|---|---|---|---|
| Reciprocity limit | A static linear medium cannot isolate | Jalas et al. 2013, https://web.stanford.edu/group/fan/publication/Jalas_NaturePhotonics_7_579_2013.pdf | listing |
| Passive trapping bound | 4n^2 | Yablonovitch 1982 | listing |
| Stopping light on a chip | Time-varying structures can hold and release light in a resonator | Yanik and Fan, PRL 92, 083901 | listing |
| Optical data diodes | Commercial one-way links (Waterfall, Owl) isolate by hardware direction, not by a passive prism | vendor listings | listing |
| Faraday isolators | 30 to 40 dB typical, at least 55 dB tandem | RP Photonics, Thorlabs | listing |
| Covert channels from air-gapped machines | Heat, light and sound channels | BitWhisper arXiv 1503.07919, LED-it-GO arXiv 1702.06715 | listing |

Gap statement: the sources show that holding light needs an active gate with a finite storage time and finite isolation, and that air-gaps leak by other channels. They do not rule out a useful gated unit; they set its limits as numbers above. This is a screening finding, not a freedom-to-operate statement.

## 7. Not modeled, and leftovers to watch (exact gaps kept)

- The air-gap parts as built: gate type, material, switching drive, and whether the gate is magneto-optic, nonlinear or time-modulated (only the generic limits were computed).
- Real gel absorption at the working wavelength (0.01 to 1.0 dB/cm was swept).
- Crystal unit internals; only the bridge, cooling, display and power-by-light budgets were sized.
- Near-miss kept: a 3 ns switch is 1.4792 times tau at 0.1 dB/cm, about the same order as the loop time, so a low-loss gel (0.01 dB/cm, ratio 0.14792) is the case worth testing first.

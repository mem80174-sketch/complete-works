# BARGE-ROAD MOBILE SUBMERGED TUNNEL SECTIONS AND SHORE / SUBSEA DOCKING BAYS - physics and informal prior-art check

Run: Fri Dec 11, 2026, PT (America/Los_Angeles). Public physics and published figures only. No claim work and no claim text. Nothing was built, bench-tested, filed, sent or posted. Existing packets and master files were read only.
Tags: [PUBLISHED] = figure printed by a source named below; [DERIVED] = arithmetic on published relations; [MODELED] = output of the sim in this folder; [ASSUMED] = input chosen for a sweep. No measured or published value is rounded; computed values are printed to 5 significant digits (full values are in results/).
Script: sims/barge_tunnel_sim.py. Numbers: results/barge_tunnel_results.json. Row source: the words of Dec 6, Dec 9 and Dec 11, 2026 as summarised in the gap audit (sections that seal, are flushed dry, submerge, form a mobile tunnel across steep shelf drop-offs and bad terrain, and dock in bays at each end).

## 1. Findings in brief (hard limits first)

1. **A dry, flushed bore is strongly buoyant, so submerging needs fixed heavy ballast or hold-down.** For a 100 m section with a 9 m bore (S355 shell sized for 100 m depth), the bore-dry, cells-flooded section floats with net uplift 4812 t [MODELED]; with the hex cells blown it floats with 7349.5 t [MODELED]. Only if the bore floods too does it sink (net -1462.8 t [MODELED]). Seawater in the hex cells is weightless in seawater, so flooding cells cannot sink a dry bore. Weight must come from fixed ballast (8399.2 t of concrete for neutral buoyancy at 100 m design depth [MODELED], which is 1.4137 of the cell ring volume, so it does not fit in the ring and must also sit in the bore floor) or from seabed tethers. This is why published immersed tubes are heavy: the Hong Kong-Zhuhai-Macao element is about 180 m long, 37.95 m wide, 11.4 m high and about 74,000 to 76,000 tonnes [PUBLISHED, listing level], which is 411.11 to 422.22 t per metre [DERIVED] and 0.92708 to 0.95214 of its rectangular displacement of 79820 t [DERIVED]. The model sections displace 65.686 to 67.020 t per metre for a 9 m bore [DERIVED] and need the same kind of ballast to reach that weight band.
2. **Hexagonal outer skins are the wrong pressure shape.** Flat hex panels need 17.718 times the thickness of a circular shell at 50 m and 7.2334 times at 300 m (S355, yield only, [DERIVED]); a ring-stiffened circular pressure tube is the efficient hull, with the hex cells as free-flooding or blown ballast cells outside it, not as the pressure wall.
3. **Collapse depth sets steel mass.** Ring-stiffened S355, 9 m bore, safety factor 1.5 [ASSUMED]: 16.482 mm at 50 m, 24.896 mm at 100 m, 43.099 mm at 200 m, 62.094 mm at 300 m [MODELED], i.e. 557.72 to 1579.9 t of steel per 100 m. Without ring frames the same depths need 60.069 to 129.01 mm and 1342.2 to 2904.5 t [MODELED]. HY-80 saves 25.333 percent of steel at 300 m [MODELED].
4. **Flushing against depth is an energy and power problem, not a time problem.** Pumping the full 100 m bore out at 100 m depth takes 9.1353 GJ (2.5376 MWh) at 0.70 pump efficiency [ASSUMED], against 0.18271 GJ if flushed at the surface with 2 m of head [MODELED]. At 5,000 m3/h [ASSUMED] the bore empties in 1.2723 h but needs 1.9944 MW at 100 m and 5.9832 MW at 300 m [MODELED]. Flush the bore at the surface, keep it dry for life, and use only the cell ring for trim: cell blowdown at 100 m is 3.1993 GJ by pump or 5.8935 GJ ideal isothermal compressed air [MODELED].
5. **Docking-bay seal load scales with depth times bore area.** A 9 m seal at 100 m carries a closing force of 63.947 MN, which is 0.42631 of the 150,000 kN compression a published Gina-type seal is built to withstand [PUBLISHED, page opened: "up to 150 000kN of compression forces ... up to 100mm in transverse direction and +/- 60mm axial"]; at 200 m it is 0.85263; at 300 m it is 1.2789 of that limit [DERIVED]. A 9 m bore passes 150,000 kN at 234.57 m depth [DERIVED], so deeper runs need more than one seal line or a smaller bore.
6. **Steep slopes defeat friction.** Of 36 slope cases, 18 slide without an anchor [MODELED]: 20 deg at friction 0.3; 30 deg at 0.3 and 0.5; 45 deg at 0.3, 0.5 and 0.7 (friction needed equals tan of the slope: 0.36397, 0.57735, 1 [DERIVED]). Steep drop-offs need tethers, anchors or crawlers.
7. **Current sets station-keeping power.** One 100 m section (11 m envelope [MODELED]) in a 1.0 m/s cross current sees 0.65496 MN at Cd 1.2 [ASSUMED] and needs about 2.3686 to 4.1872 MW of thruster shaft power to hold position with 8 to 4 thrusters; at 2.0 m/s that becomes 18.949 to 33.497 MW [MODELED]. The Gulf Stream surface maximum is about 2.5 m/s [PUBLISHED, listing level]. Self-propelled transit at 1.0 m/s needs only 0.034719 MW of shaft power [MODELED].
8. **Flight-portable sections are short.** At 200 m rating with a 2.4 m bore, steel sections reach 8.619 m on a 20,000 kg external sling (Mi-26 class [PUBLISHED, listing level]) and 35.302 m in a 77,519 kg (170,900 lb) payload [PUBLISHED, listing level] [MODELED]. A dry section that small is still buoyant (20.79 t uplift on the sling-limit section), so flown-in sections need hold-down or ballast added at the site.

## 2. Inputs

| Input | Value | Tag |
|---|---|---|
| Seawater density | 1025 kg/m3 | [PUBLISHED] standard value |
| Gravity | 9.80665 m/s2 | [PUBLISHED] |
| Steel E, Poisson | 205 GPa, 0.30 | [PUBLISHED] nominal |
| Yield S355, HY-80 | 355 MPa, 552 MPa | [PUBLISHED] nominal |
| Collapse safety factor | 1.5 | [ASSUMED] |
| Bore (road) diameter | 9 m (two lanes) large section; 1.6 and 2.4 m small section | [ASSUMED] |
| Frame spacing, bulkhead spacing | 1.0 m, 25 m large; 0.5 m, 6 m small | [ASSUMED] |
| Cell ring height, hex cell side, cell wall | 0.8 m, 0.4 m, 6 mm | [ASSUMED] |
| Pump / compressor efficiency | 0.70 / 0.60 | [ASSUMED] |
| Cross-flow drag coefficient | 0.7, 1.0, 1.2 | [ASSUMED] |
| Seabed friction | 0.3, 0.5, 0.7 | [ASSUMED] |
| Gina-type seal compression limit | 150,000 kN; 100 mm transverse; +/- 60 mm axial | [PUBLISHED] https://www.tunnelsandtunnelling.com/analysis/ensuring-the-seals-on-immersed-tunnels-281222-10500091/ (page opened) |
| Submarine rescue mating limits | 45 degrees from vertical, current up to 2 knots, internal pressure up to 3-1/2 atmospheres | [PUBLISHED] GlobalSecurity.org, page titled "DSRV Deep Submergence Rescue Vehicle" (page opened) |
| Large element reference | about 180 m x 37.95 m x 11.4 m, about 74,000 to 76,000 tonnes, water up to about 44 to 45 m | [PUBLISHED] listing level, https://www.haskoning.com/en/projects/hong-kong-zhuhai-macao-bridge and https://www.engineering.org.cn/engi/EN/10.1016/j.eng.2018.11.002 |
| Mi-26 sling payload | 20,000 kg | [PUBLISHED] https://www.rhc.ru/en/catalog/mi-26t/ (listing level) |
| C-17 maximum payload | 170,900 lb (77,519 kg) | [PUBLISHED] https://www.af.mil/About-Us/Fact-Sheets/Display/Article/1529726/c-17-globemaster-iii/ (listing level) |
| E39 floating tube bridge weight table | concrete 680 MN, bridge and pylon 345 MN, outfitting 15 MN, ballast water 180 MN, tether tension 360 MN, sum 1580 MN | [PUBLISHED] https://doi.org/10.2478/ncr-2019-0016 (listing level) |
| Gulf Stream surface maximum | about 2.5 m/s | [PUBLISHED] https://oceancurrents.rsmas.miami.edu/atlantic/gulf-stream.html (listing level) |

Collapse model: von Mises lobar buckling with Johnson-Ostenfeld plasticity correction, inter-frame and general-instability modes, plus midbay yield; textbook relations [DERIVED]. It is a screening model. A design would use a classification code (for example DNV-RP-C202) and finite-element checks.

## 3. Collapse pressure, wall thickness and ring stiffening (9 m bore, 100 m length) [MODELED]

| Steel | Depth m | Hydrostatic MPa | Design MPa (SF 1.5) | Thickness ring-stiffened mm | Thickness plain mm | Steel t per 100 m ring | Steel t per 100 m plain | Governing mode |
|---|---|---|---|---|---|---|---|---|
| S355 (355 MPa) | 50 | 0.50259 | 0.75389 | 16.482 | 60.069 | 557.72 | 1342.2 | shell |
| S355 (355 MPa) | 100 | 1.0052 | 1.5078 | 24.896 | 82.147 | 745.5 | 1839.9 | shell |
| S355 (355 MPa) | 200 | 2.0104 | 3.0155 | 43.099 | 109.96 | 1153 | 2470.4 | shell |
| S355 (355 MPa) | 300 | 3.0155 | 4.5233 | 62.094 | 129.01 | 1579.9 | 2904.5 | shell |
| HY-80 (552 MPa) | 50 | 0.50259 | 0.75389 | 16.305 | 60.069 | 553.78 | 1342.2 | shell |
| HY-80 (552 MPa) | 100 | 1.0052 | 1.5078 | 21.768 | 82.147 | 675.66 | 1839.9 | shell |
| HY-80 (552 MPa) | 200 | 2.0104 | 3.0155 | 32.666 | 109.96 | 919.24 | 2470.4 | shell |
| HY-80 (552 MPa) | 300 | 3.0155 | 4.5233 | 44.289 | 129.01 | 1179.7 | 2904.5 | shell |

Hexagonal flat-panel skin against a circular tube (clamped long plate sigma = p b2 / (2 t2), hexagon of inradius 4.5 m, side 5.1962 m) [DERIVED]:

| Steel | Depth m | Hex flat panel mm | Circle yield-only mm | Ratio hex/circle |
|---|---|---|---|---|
| S355 (355 MPa) | 50 | 169.32 | 9.5563 | 17.718 |
| S355 (355 MPa) | 100 | 239.45 | 19.113 | 12.529 |
| S355 (355 MPa) | 200 | 338.64 | 38.225 | 8.859 |
| S355 (355 MPa) | 300 | 414.75 | 57.338 | 7.2334 |
| HY-80 (552 MPa) | 50 | 135.78 | 6.1458 | 22.094 |
| HY-80 (552 MPa) | 100 | 192.03 | 12.292 | 15.623 |
| HY-80 (552 MPa) | 200 | 271.57 | 24.583 | 11.047 |
| HY-80 (552 MPa) | 300 | 332.6 | 36.875 | 9.0198 |

## 4. Net buoyancy, wet versus dry or flushed, and ballast needed (100 m section, S355) [MODELED]

Net uplift in tonnes; positive floats. "Bore dry, cells flooded" is the usual submerged state of the model; "cells flushed" blows the hex ring; "all flooded" is the wet state.

| Design depth m | Shell mm | Dry structure t | Uplift bore dry cells flooded t | Uplift bore dry cells flushed t | Uplift all flooded t | Cell ring volume m3 | Bore volume m3 |
|---|---|---|---|---|---|---|---|
| 50 | 16.482 | 1592.1 | 4976.5 | 7509.6 | -1298.5 | 2471.3 | 6361.7 |
| 100 | 24.896 | 1781.1 | 4812 | 7349.5 | -1462.8 | 2475.5 | 6361.7 |
| 200 | 43.099 | 2191 | 4455.2 | 7002 | -1819.2 | 2484.7 | 6361.7 |
| 300 | 62.094 | 2620.6 | 4081.4 | 6638 | -2192.6 | 2494.2 | 6361.7 |

Fixed solid ballast needed to reach a buoyancy-to-weight ratio (BWR) target, in tonnes with the share of the cell ring volume in brackets:

| Design depth m | BWR target | Sand-water 1900 | Concrete 2400 | Heavy concrete 3500 | Steel shot 4500 |
|---|---|---|---|---|---|
| 50 | seabed_0.95 | 12316 (2.623) | 9669 (1.6302) | 7694 (0.88953) | 7000.7 (0.62952) |
| 50 | neutral_1.00 | 10806 (2.3014) | 8686.2 (1.4645) | 7037.4 (0.81362) | 6444.4 (0.57949) |
| 50 | tether_1.10 | 8594.2 (1.8303) | 7158.8 (1.207) | 5968.3 (0.69001) | 5523 (0.49663) |
| 100 | seabed_0.95 | 11939 (2.5382) | 9372.6 (1.5775) | 7458.2 (0.86079) | 6786.1 (0.60918) |
| 100 | neutral_1.00 | 10449 (2.2215) | 8399.2 (1.4137) | 6804.9 (0.78539) | 6231.4 (0.55938) |
| 100 | tether_1.10 | 8267.1 (1.7577) | 6886.3 (1.1591) | 5741.2 (0.66262) | 5312.8 (0.47692) |
| 200 | seabed_0.95 | 11119 (2.3554) | 8729.5 (1.4639) | 6946.4 (0.79877) | 6320.5 (0.56529) |
| 200 | neutral_1.00 | 9674.2 (2.0492) | 7776.4 (1.3041) | 6300.3 (0.72448) | 5769.4 (0.516) |
| 200 | tether_1.10 | 7557.4 (1.6009) | 6295.2 (1.0557) | 5248.3 (0.60351) | 4856.7 (0.43437) |
| 300 | seabed_0.95 | 10261 (2.1652) | 8055.7 (1.3457) | 6410.2 (0.7343) | 5832.6 (0.51966) |
| 300 | neutral_1.00 | 8862.5 (1.8701) | 7123.9 (1.1901) | 5771.7 (0.66115) | 5285.3 (0.47089) |
| 300 | tether_1.10 | 6813.9 (1.4378) | 5675.8 (0.94816) | 4731.9 (0.54205) | 4378.9 (0.39014) |

Densities of 1900, 2400, 3500 and 4500 kg/m3 are [ASSUMED] bulk values. A share above 0.9 means the ballast cannot sit in the ring and must also fill the bore floor. Reading: heavy ballast or tethers are mandatory; the flooded cell ring only trims.

## 5. Flush pump energy and time per 100 m section [MODELED]

| Depth m | dP MPa | Bore pump GJ | Bore pump MWh | Cells pump GJ | Cells air ideal isothermal GJ | Cells air with 0.6 train GJ | Bore flush at surface 2 m GJ |
|---|---|---|---|---|---|---|---|
| 50 | 0.50259 | 4.5676 | 1.2688 | 1.5969 | 2.3978 | 3.9963 | 0.18271 |
| 100 | 1.0052 | 9.1353 | 2.5376 | 3.1993 | 5.8935 | 9.8226 | 0.18271 |
| 200 | 2.0104 | 18.271 | 5.0752 | 6.4223 | 14.341 | 23.901 | 0.18271 |
| 300 | 3.0155 | 27.406 | 7.6127 | 9.6704 | 23.973 | 39.954 | 0.18271 |

Time and electrical power by pump flow [ASSUMED 1,000 / 5,000 / 20,000 m3/h]:

| Depth m | Hours bore at 1,000 | MW bore at 1,000 | Hours bore at 5,000 | MW bore at 5,000 | Hours bore at 20,000 | MW bore at 20,000 |
|---|---|---|---|---|---|---|
| 50 | 6.3617 | 0.19944 | 1.2723 | 0.9972 | 0.31809 | 3.9888 |
| 100 | 6.3617 | 0.39888 | 1.2723 | 1.9944 | 0.31809 | 7.9776 |
| 200 | 6.3617 | 0.79776 | 1.2723 | 3.9888 | 0.31809 | 15.955 |
| 300 | 6.3617 | 1.1966 | 1.2723 | 5.9832 | 0.31809 | 23.933 |

## 6. Current drag, tether tension and slope [MODELED]

Cross-flow force on one 100 m section with the 11 m hex-ring envelope (F = 0.5 rho Cd D L U2):

| U m/s | Cd 0.7 MN | Cd 1.0 MN | Cd 1.2 MN |
|---|---|---|---|
| 0.5 | 0.095515 | 0.13645 | 0.16374 |
| 1 | 0.38206 | 0.5458 | 0.65496 |
| 2 | 1.5282 | 2.1832 | 2.6198 |
| 2.5 | 2.3879 | 3.4113 | 4.0935 |

Tether resultant for a tethered section (uplift set by buoyancy-to-weight ratio, drag at Cd 1.0), tilt from vertical, steel area at SF 2 and 0.45 x 1770 MPa allowable [ASSUMED]:

| BWR | U m/s | Uplift MN | Drag MN | Resultant MN | Tilt deg | Steel area m2 |
|---|---|---|---|---|---|---|
| 1.05 | 0.5 | 4.2638 | 0.13645 | 4.266 | 1.833 | 0.010712 |
| 1.05 | 1 | 4.2638 | 0.5458 | 4.2986 | 7.2947 | 0.010794 |
| 1.05 | 2.5 | 4.2638 | 3.4113 | 5.4605 | 38.662 | 0.013711 |
| 1.1 | 0.5 | 8.14 | 0.13645 | 8.1411 | 0.96036 | 0.020442 |
| 1.1 | 1 | 8.14 | 0.5458 | 8.1583 | 3.836 | 0.020485 |
| 1.1 | 2.5 | 8.14 | 3.4113 | 8.8259 | 22.737 | 0.022162 |
| 1.3 | 0.5 | 20.663 | 0.13645 | 20.664 | 0.37835 | 0.051886 |
| 1.3 | 1 | 20.663 | 0.5458 | 20.67 | 1.5131 | 0.051903 |
| 1.3 | 2.5 | 20.663 | 3.4113 | 20.943 | 9.3744 | 0.052587 |

Elastic stretch of a 900 m steel tether at that allowable stress (796.5 MPa, E 100 GPa [ASSUMED]) is 7.1685 m [DERIVED], so tethers on a steep shelf must be short (shelf-hugging at 50 to 200 m depth) or have slack and compliance designed in.

Slope sliding, submerged weight 0.02, 0.05 and 0.10 of displaced weight [ASSUMED]: 18 of 36 cases slide without an anchor. Failing combinations (slope, friction): 20 deg, mu 0.3; 30 deg, mu 0.3; 30 deg, mu 0.5; 45 deg, mu 0.3; 45 deg, mu 0.5; 45 deg, mu 0.7.

## 7. Docking-bay seal-face load, alignment and station keeping [MODELED]

Closing force F = rho g d x (pi/4 D2) on the dewatered joint, line load per metre of seal, and the tilt that opens a 100 mm gap across the face (equal to the published 100 mm transverse movement):

| Depth m | Seal dia m | Closing force MN | Line load MN/m | Share of 150 MN published limit | Tilt for 100 mm gap deg |
|---|---|---|---|---|---|
| 50 | 9 | 31.973 | 1.1308 | 0.21316 | 0.63659 |
| 50 | 2.2 | 1.9105 | 0.27642 | 0.012737 | 2.6026 |
| 100 | 9 | 63.947 | 2.2617 | 0.42631 | 0.63659 |
| 100 | 2.2 | 3.821 | 0.55285 | 0.025473 | 2.6026 |
| 200 | 9 | 127.89 | 4.5233 | 0.85263 | 0.63659 |
| 200 | 2.2 | 7.642 | 1.1057 | 0.050947 | 2.6026 |
| 300 | 9 | 191.84 | 6.785 | 1.2789 | 0.63659 |
| 300 | 2.2 | 11.463 | 1.6585 | 0.07642 | 2.6026 |

Alignment: a 9 m face tolerates 0.63659 degrees of tilt before a 100 mm gap opens, a 2.2 m face 2.6026 degrees [DERIVED]. Rescue-submarine mating is published to 45 degrees from vertical and 2 knots of current with a hold-down option [PUBLISHED, page opened]; no published precedent for a 9 m dry road bore docking at those angles was found.

Station-keeping thruster shaft power (figure of merit 0.6 [ASSUMED]):

| Current m/s | Force MN | Thrusters | Prop dia m | Ideal MW | Shaft MW |
|---|---|---|---|---|---|
| 0.5 | 0.13645 | 4 | 2 | 0.31404 | 0.52339 |
| 0.5 | 0.13645 | 8 | 2.5 | 0.17765 | 0.29608 |
| 1 | 0.5458 | 4 | 2 | 2.5123 | 4.1872 |
| 1 | 0.5458 | 8 | 2.5 | 1.4212 | 2.3686 |
| 2 | 2.1832 | 4 | 2 | 20.098 | 33.497 |
| 2 | 2.1832 | 8 | 2.5 | 11.369 | 18.949 |

Self-propelled transit, axial, 100 m section [MODELED]:

| Speed m/s | Knots | Drag kN | Effective MW | Shaft MW at 0.5 |
|---|---|---|---|---|
| 0.5 | 0.97192 | 4.4406 | 0.0022203 | 0.0044406 |
| 1 | 1.9438 | 17.36 | 0.01736 | 0.034719 |
| 1.5 | 2.9158 | 38.59 | 0.057886 | 0.11577 |

## 8. Flight-portable smaller sections [MODELED]

Longest steel section whose mass fits the payload, with 400 kg per metre of fit-out and two flat end plates [ASSUMED]:

| Payload | Depth m | Bore m | Shell mm | kg per m | Max length m | Uplift if dry t |
|---|---|---|---|---|---|---|
| Mi-26 external sling 20000 kg [PUBLISHED] | 50 | 1.6 | 4.4354 | 1256.1 | 15.42 | 12.132 |
| Mi-26 external sling 20000 kg [PUBLISHED] | 50 | 2.4 | 5.6072 | 1753.1 | 10.598 | 29.605 |
| Mi-26 external sling 20000 kg [PUBLISHED] | 100 | 1.6 | 5.8965 | 1314.7 | 14.732 | 10.811 |
| Mi-26 external sling 20000 kg [PUBLISHED] | 100 | 2.4 | 7.7258 | 1880 | 9.8825 | 26.417 |
| Mi-26 external sling 20000 kg [PUBLISHED] | 200 | 1.6 | 8.835 | 1433 | 13.516 | 8.4745 |
| Mi-26 external sling 20000 kg [PUBLISHED] | 200 | 2.4 | 12.311 | 2155.6 | 8.619 | 20.79 |
| Mi-26 external sling 20000 kg [PUBLISHED] | 300 | 1.6 | 11.985 | 1560.2 | 12.414 | 6.3564 |
| Mi-26 external sling 20000 kg [PUBLISHED] | 300 | 2.4 | 17.162 | 2448.3 | 7.5887 | 16.202 |
| C-17 max payload 77519 kg (170,900 lb) [PUBLISHED] | 50 | 1.6 | 4.4354 | 1256.1 | 61.213 | 50.037 |
| C-17 max payload 77519 kg (170,900 lb) [PUBLISHED] | 50 | 2.4 | 5.6072 | 1753.1 | 43.409 | 125.65 |
| C-17 max payload 77519 kg (170,900 lb) [PUBLISHED] | 100 | 1.6 | 5.8965 | 1314.7 | 58.483 | 44.79 |
| C-17 max payload 77519 kg (170,900 lb) [PUBLISHED] | 100 | 2.4 | 7.7258 | 1880 | 40.477 | 112.6 |
| C-17 max payload 77519 kg (170,900 lb) [PUBLISHED] | 200 | 1.6 | 8.835 | 1433 | 53.656 | 35.516 |
| C-17 max payload 77519 kg (170,900 lb) [PUBLISHED] | 200 | 2.4 | 12.311 | 2155.6 | 35.302 | 89.552 |
| C-17 max payload 77519 kg (170,900 lb) [PUBLISHED] | 300 | 1.6 | 11.985 | 1560.2 | 49.28 | 27.108 |
| C-17 max payload 77519 kg (170,900 lb) [PUBLISHED] | 300 | 2.4 | 17.162 | 2448.3 | 31.082 | 70.759 |

## 9. Build chain C0 to C4 sizing [MODELED]

| Stage | What | Bore m | Length m | Design depth m | Shell mm | Steel t | Displaced t | Steel / displaced |
|---|---|---|---|---|---|---|---|---|
| C0 | today: steel immersed-tube style element, tug-towed, trench or placed on prepared bed, concrete ballast | 9 | 100 | 50 | 16.482 | 557.72 | 6568.6 | 0.084907 |
| C1 | C0 + tether or anchor hold-down and Gina-type end seals, shore bays | 9 | 100 | 100 | 24.896 | 745.5 | 6593.1 | 0.11307 |
| C2 | C1 + hex flood-cell ring, bore always dry, cells blown/flooded for trim | 9 | 100 | 200 | 43.099 | 1153 | 6646.3 | 0.17348 |
| C3 | C2 + self-propulsion/thrusters, crawler or tether-walking on slope, subsea docking bays | 9 | 100 | 300 | 62.094 | 1579.9 | 6702 | 0.23574 |
| C4 | small flight-portable sections joined into long runs; units build and dock them | 2.4 | 12 | 200 | 12.311 | 21.068 | 56.791 | 0.37097 |

- C0 works today with normal equipment: steel immersed-tube style elements, tug towing, prepared seabed or trench, concrete ballast, Gina-type seals, dewatering of the end joint.
- C1 adds tethers or anchors and shore bays; C2 adds the hex cell ring for trim with the bore always dry; C3 adds thrusters, crawler or tether-walking on slopes, and subsea bays; C4 uses the units to build, dock and move small flown-in sections.
- Each lower stage stays usable by itself.

## 10. Informal prior-art check (not a legal opinion, not a search)

| Item | What published work shows | Source | Level |
|---|---|---|---|
| Submerged floating tube bridges | Neutrally buoyant tube held by pontoons or tethers; twin-tube; ballast water and tether tension are part of the weight table | https://doi.org/10.2478/ncr-2019-0016 | listing |
| No such tunnel built | "No submerged floating tunnel has been built anywhere"; concept studies and a cancelled detailed design in Norway | https://hdl.handle.net/2117/179810 and https://www.tunnelsandtunnelling.com/analysis/ita-on-immersed-floating-tunnels/ | listing |
| Qiandao Lake prototype | A 100 m prototype designed but never built | https://www.sciencedirect.com/science/article/pii/S1877705810005023 | listing |
| Immersed tube tunnels | Sections floated, sunk, joined by dewatering the joint and compressing a Gina seal; elements about 180 m, 74,000 to 76,000 t | tunnelsandtunnelling page above (opened) and HZMB sources | opened / listing |
| Submarine mating skirt | Skirt dewatered after landing, optional hold-down, 45 degree and 2 knot limits | GlobalSecurity.org DSRV page above | opened |

Gap statement: the searched sources show fixed immersed or tethered tubes. They do not show self-moving or flown-in dry tunnel sections that blow ballast to rise or sink and dock in bays on both sides. This is a screening finding, not a freedom-to-operate statement; counsel would run the formal search.

## 11. Not modeled, and leftovers to watch (exact gaps kept)

- Hull stress at docking ends, bulkhead design, and the 6.785 MN/m seal line load at 300 m for the 9 m bore against any published single-seal line-load limit (only the 150,000 kN total was found).
- Ballast placement inside the 9 m bore floor and the road deck mass (deck mass is an [ASSUMED] concrete slab, 2400 kg/m3, 0.30 m thick, 7.0 m wide, times a 0.6 mean-thickness factor).
- Wave and ship-impact loads near the surface, vortex-induced vibration of tethers, and fatigue.
- Cell-wall thickness for blown cells at differential pressure other than zero; cells are assumed free-flooding or equalised.
- The 0.36397, 0.57735 and 1 slope-friction thresholds assume rigid sliding; real seabed bearing failure and scour are not modeled.
- Seabed mound ("underwater mound") geometry, geotechnics and construction rate: not modeled.
- Near-miss kept: ballast need at BWR 1.10 and 300 m depth is 5675.8 t of concrete per 100 m section, 0.94816 of the cell ring volume; it fits the ring only barely, and only if no bore ballast is used.

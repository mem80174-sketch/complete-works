# PN-4 (PPA-21) — Ten improvement families (six more as dependent features) applied to eighteen filed provisionals: diodes, dampers, black walls, fin ways, latch ladders, frequency-split pointing, isolators, polarization stacking, relay cans, ledgers, hybrid paths, clear carriers, strips, pinholes

**PRIVATE. DRAFT. CONTENT ONLY. NOT FILED.** Docket JX-PPA-021 (proposed). Prepared Sat Nov 28, 2026 (Pacific time). Status: DRAFT (off hold), content ready; drawings HELD.

## Field
The invention relates to improvements that apply across the eighteen earlier filed provisional applications (PPA-1 to PPA-6, FS-A to FS-G and PPA-14 to PPA-18): power OR-ing, vibration damping, heat rejection, latching, optical pointing and isolation, metering and path arrangements.

## Background
Each family below is new matter relative to the earlier filings in which it is listed (the feature is not named in the filed text, by regex search of the filed specifications on Nov 28, 2026) or is a generic feature given new forms and numbers. The model numbers quoted are from a calculation model with ASSUMED inputs and are illustrative only. PPA-3 and PPA-14 have no new-matter row.

## Definitions
- **Family**: one improvement that is applied in more than one earlier filing
- **Application**: the use of a family in the field of one earlier filing
- **New matter**: a feature not named in the filed text of the earlier filing
- **Latch ladder**: two or more latches of different principle in series so that a gate fails to seal only if all fail
- **Dot ledger**: a count of fixed small units used to meter or record
- **Illustrative model number**: a number from a calculation with ASSUMED inputs; not a claimed performance

## Brief description of the drawings (drawing production HELD until "get all ready to file")
| Item | Figure | Shows | Numerals |
|---|---|---|---|
| DI-4-01 | FIG. 1 (new) | Ideal-diode OR-ing and two-way loop: parts and arrangement; applications to PPA-1, PPA-4, PPA-5, PPA-6, FS-A, PPA-17, PPA-18 | 3001, 3002, 3003, 3004 |
| DI-4-02 | FIG. 2 (new) | Dampers (eddy and viscoelastic hybrid): parts and arrangement; applications to PPA-1, FS-B, FS-C, FS-D, FS-E, PPA-16, PPA-17, PPA-18 | 3021, 3022, 3023, 3024 |
| DI-4-03 | FIG. 3 (new) | Black perforated wall with fin sweep: parts and arrangement; applications to PPA-2, PPA-4, PPA-6, FS-E, FS-G, PPA-16, PPA-17 | 3041, 3042, 3043, 3044 |
| DI-4-04 | FIG. 4 (new) | Fin ways on both sides with gel or water encasing: parts and arrangement; applications to PPA-2, PPA-4, FS-E, FS-G, PPA-17 | 3061, 3062, 3063, 3064 |
| DI-4-05 | FIG. 5 (new) | Black walls and radiators: parts and arrangement; applications to PPA-2, PPA-5, FS-E, PPA-17 | 3081, 3082, 3083 |
| DI-4-06 | FIG. 6 (new) | Latch ladder for flood, seal and release gates: parts and arrangement; applications to PPA-4, FS-B, FS-D, FS-F, FS-G, PPA-15, PPA-16, PPA-17 | 3101, 3102, 3103, 3104 |
| DI-4-07 | FIG. 7 (new) | Water-jacket tube: parts and arrangement; applications to PPA-4, FS-G, PPA-16 | 3121, 3122, 3123 |
| DI-4-08 | FIG. 8 (new) | Gyro and pilot frequency split: parts and arrangement; applications to PPA-5, FS-C, FS-F, PPA-16 | 3141, 3142, 3143, 3144 |
| DI-4-09 | FIG. 9 (new) | Faraday window and isolators: parts and arrangement; applications to PPA-5, FS-A, FS-C, PPA-16, PPA-17 | 3161, 3162, 3163 |
| DI-4-10 | FIG. 10 (new) | Polarization stacking: parts and arrangement; applications to PPA-5, FS-A, PPA-16, PPA-17 | 3181, 3182, 3183, 3184 |
| DI-4-11 | FIG. 11 (new) | Relay cans (1 m refocus): parts and arrangement; applications to FS-A, FS-C, PPA-16, PPA-17 | 3201, 3202, 3203, 3204 |
| DI-4-12 | FIG. 12 (new) | Dot ledger: parts and arrangement; applications to FS-B, FS-C, FS-D, FS-F, PPA-16 | 3221, 3222, 3223, 3224 |
| DI-4-13 | FIG. 13 (new) | Hybrid cup and light path: parts and arrangement; applications to FS-C, PPA-16 | 3241, 3242, 3243, 3244 |
| DI-4-14 | FIG. 14 (new) | Clear carriers: parts and arrangement; applications to FS-C, PPA-16 | 3261, 3262, 3263 |
| DI-4-15 | FIG. 15 (new) | Strip on carrier rows: parts and arrangement; applications to FS-C, PPA-16 | 3281, 3282, 3283 |
| DI-4-16 | FIG. 16 (new) | Pinholes: parts and arrangement; applications to FS-C, PPA-16 | 3301, 3302, 3303 |

## Parts list
| Ref. | Part | Where it goes | What it does | Made of |
|---|---|---|---|---|
| 3001 | Ideal-diode controller (F1) | In each source branch | To switch a transistor on only when current flows forward | Controller chip with sense input |
| 3002 | Pass transistor (F1) | In series with each source | To carry the current with low drop | Power MOSFET |
| 3003 | Common bus (F1) | Joining the branches | To collect current from the sources | Busbar or trace |
| 3004 | Two-way transfer path (F1) | Between the vehicle pack bus and the island bus | To carry current in either direction under a direction command | Back-to-back pass transistors with a command input |
| 3021 | Eddy-current damper element (F2) | At the moving load | To take energy from motion by induced current | Copper or aluminium plate and magnet |
| 3022 | Viscoelastic layer (F2) | Beside the eddy element | To take energy by shear | Rubber-class or gel layer |
| 3023 | Damper mount (F2) | Between load and frame | To hold the two elements in place | Metal bracket |
| 3024 | Gap adjuster (F2) | On the eddy-current damper element | To set the gap between magnet and plate from a measured bounce count | Small actuator with a bounce-count input |
| 3041 | Black perforated wall (F3) | Forming the heat-rejecting surface | To radiate and convect heat | Metal wall with holes and black coating |
| 3042 | Fin sweep (F3) | On the wall | To add surface area along the flow | Thin fins |
| 3043 | Wall frame (F3) | Around the wall | To carry the wall and the fins | Metal frame |
| 3044 | High-emissivity coat (F3) | On both faces of the black perforated wall | To raise radiated heat by an emissivity of at least about 0.9 | Black paint or anodised coat |
| 3061 | Two-sided fin way (F4) | On both faces of the plate | To carry heat to both faces | Fins on both faces |
| 3062 | Encasing gel or water (F4) | Around the fins | To pass heat from the fins into the outer medium | Gel or water jacket |
| 3063 | Outer film surface (F4) | Outside the encasing | To shed heat to still or moving air | Metal skin |
| 3064 | Encasing spacer ribs (F4) | Between the fin ways and the outer film surface | To keep the encasing layer at an equal thickness over both faces | Ribs or spacers of the same metal |
| 3081 | Black-coated radiator wall (F5) | On the outside of the unit | To radiate heat | Metal with high-emissivity coating |
| 3082 | Radiator spacing frame (F5) | Behind the wall | To hold the wall off the unit | Metal standoffs |
| 3083 | Heat spreader (F5) | Behind the radiator wall | To spread heat over the wall | Aluminium or copper sheet |
| 3101 | First latch (F6) | On the gate | To hold the gate shut by one principle | Mechanical latch |
| 3102 | Diverse second latch (F6) | On the gate | To hold the gate shut by a different principle | Magnetic or hydraulic latch |
| 3103 | Latch ladder sensor (F6) | At each latch | To report whether each latch is engaged | Position switch |
| 3104 | Release inhibit relay (F6) | Between the latch ladder sensors and the gate actuator | To allow the gate to release only when every latch reports disengaged, without passing through the control layer | Hard-wired relay |
| 3121 | Jacketed tube (F7) | In the heat path | To carry liquid with a water layer around it | Metal tube with outer jacket |
| 3122 | Jacket water inlet and outlet (F7) | On the jacket | To pass water through the jacket | Fittings |
| 3123 | Jacket spacer (F7) | Between tube and jacket | To keep a uniform water layer | Spacers or ribs |
| 3141 | Inertial (gyro) sensor (F8) | On the pointing stage | To sense fast motion | Gyro |
| 3142 | Pilot optical sensor (F8) | At the receiver | To sense slow pointing error from a pilot beam | Quadrant detector |
| 3143 | Loop splitter (F8) | In the control layer | To send fast error to the fast loop and slow error to the slow loop | Filter and controller |
| 3144 | Radio housekeeping channel (F8) | Beside the pointing link | To carry housekeeping data on radio, apart from both pointing loops | Radio transceiver |
| 3161 | Faraday rotator (F9) | In the beam path | To rotate polarization non-reciprocally | Magneto-optic crystal |
| 3162 | Input polarizer (F9) | Before the rotator | To pass a set polarization | Polarizer |
| 3163 | Output polarizer (F9) | After the rotator | To pass only the forward beam | Polarizer |
| 3181 | Polarization combiner (F10) | At the transmit end | To join two polarized beams on one path | Polarizing beam splitter |
| 3182 | Polarization splitter (F10) | At the receive end | To separate the two beams | Polarizing beam splitter |
| 3183 | Polarization-independent isolator (F10) | In the path | To block reflection for both polarizations | Isolator |
| 3184 | Lane-balance monitor (F10) | At the receive end | To measure the power in each polarization lane and trim the polarization angle | Power detectors and a waveplate trimmer |
| 3201 | Relay can (F11) | In the duct every metre | To refocus the beam | Short tube with lens pair |
| 3202 | Can mount (F11) | In the duct wall | To hold the can on the axis | Bracket |
| 3203 | Alignment target (F11) | On the can | To allow axis alignment | Fiducial mark |
| 3204 | Chambered cable passage (F11) | Beside the duct | To carry power and signal cables in a chamber apart from the beam duct, sharing the can mounts | Chambered duct wall |
| 3221 | Dot element (F12) | In the item path | To mark one unit of count | Pellet or mark |
| 3222 | Dot counter (F12) | At the path exit | To count the dot elements | Optical counter |
| 3223 | Ledger record (F12) | In the control layer | To record the count over time | Memory |
| 3224 | Energy-to-dot converter (F12) | At the source | To turn a fixed quantity of energy into one dot element | Pulse converter |
| 3241 | Cup carrier (F13) | In the carrier path | To hold the item in a cup form | Open cup or bowl shape |
| 3242 | Light path (F13) | Alongside the cup path | To carry the signal by light | Optical fibre or free-space path |
| 3243 | Cup-light coupler (F13) | Between the paths | To pass items or signal between the paths | Coupler |
| 3244 | Clear cup base window (F13) | In the base of the cup carrier | To let the light path pass through the cup | Clear polymer or glass window |
| 3261 | Clear carrier body (F14) | In the carrier path | To hold the item and pass light | Clear polymer or glass |
| 3262 | Clear carrier guide (F14) | Along the path | To guide the carriers | Clear rail |
| 3263 | Carrier marker (F14) | On the carrier | To identify the carrier | Printed mark |
| 3281 | Carrier row (F15) | In the path | To line carriers up in a row | Rail or tray |
| 3282 | Row strip (F15) | Along the row | To tie or mark the row | Strip or tape |
| 3283 | Row reader (F15) | At the row end | To read the strip | Optical reader |
| 3301 | Pinhole wall (F16) | In the surface | To pass flow through small holes | Metal sheet with fine holes |
| 3302 | Pinhole plenum (F16) | Behind the wall | To spread flow to the holes | Chamber |
| 3303 | Pinhole supply (F16) | At the plenum | To feed air or fluid to the plenum | Duct or fan |

## Sub-assemblies
- **F1 Ideal-diode OR-ing and two-way loop**: Ideal-diode controller (F1) 3001, Pass transistor (F1) 3002, Common bus (F1) 3003, Two-way transfer path (F1) 3004
- **F2 Dampers (eddy and viscoelastic hybrid)**: Eddy-current damper element (F2) 3021, Viscoelastic layer (F2) 3022, Damper mount (F2) 3023, Gap adjuster (F2) 3024
- **F3 Black perforated wall with fin sweep**: Black perforated wall (F3) 3041, Fin sweep (F3) 3042, Wall frame (F3) 3043, High-emissivity coat (F3) 3044
- **F4 Fin ways on both sides with gel or water encasing**: Two-sided fin way (F4) 3061, Encasing gel or water (F4) 3062, Outer film surface (F4) 3063, Encasing spacer ribs (F4) 3064
- **F5 Black walls and radiators**: Black-coated radiator wall (F5) 3081, Radiator spacing frame (F5) 3082, Heat spreader (F5) 3083
- **F6 Latch ladder for flood, seal and release gates**: First latch (F6) 3101, Diverse second latch (F6) 3102, Latch ladder sensor (F6) 3103, Release inhibit relay (F6) 3104
- **F7 Water-jacket tube**: Jacketed tube (F7) 3121, Jacket water inlet and outlet (F7) 3122, Jacket spacer (F7) 3123
- **F8 Gyro and pilot frequency split**: Inertial (gyro) sensor (F8) 3141, Pilot optical sensor (F8) 3142, Loop splitter (F8) 3143, Radio housekeeping channel (F8) 3144
- **F9 Faraday window and isolators**: Faraday rotator (F9) 3161, Input polarizer (F9) 3162, Output polarizer (F9) 3163
- **F10 Polarization stacking**: Polarization combiner (F10) 3181, Polarization splitter (F10) 3182, Polarization-independent isolator (F10) 3183, Lane-balance monitor (F10) 3184
- **F11 Relay cans (1 m refocus)**: Relay can (F11) 3201, Can mount (F11) 3202, Alignment target (F11) 3203, Chambered cable passage (F11) 3204
- **F12 Dot ledger**: Dot element (F12) 3221, Dot counter (F12) 3222, Ledger record (F12) 3223, Energy-to-dot converter (F12) 3224
- **F13 Hybrid cup and light path**: Cup carrier (F13) 3241, Light path (F13) 3242, Cup-light coupler (F13) 3243, Clear cup base window (F13) 3244
- **F14 Clear carriers**: Clear carrier body (F14) 3261, Clear carrier guide (F14) 3262, Carrier marker (F14) 3263
- **F15 Strip on carrier rows**: Carrier row (F15) 3281, Row strip (F15) 3282, Row reader (F15) 3283
- **F16 Pinholes**: Pinhole wall (F16) 3301, Pinhole plenum (F16) 3302, Pinhole supply (F16) 3303

## Assembly (ordered)
1. F1: fit ideal-diode controller, pass transistor, common bus and two-way transfer path in that order and connect them. (parts: 3001, 3002, 3003, 3004)
2. F2: fit eddy-current damper element, viscoelastic layer, damper mount and gap adjuster in that order and connect them. (parts: 3021, 3022, 3023, 3024)
3. F3: fit black perforated wall, fin sweep, wall frame and high-emissivity coat in that order and connect them. (parts: 3041, 3042, 3043, 3044)
4. F4: fit two-sided fin way, encasing gel or water, outer film surface and encasing spacer ribs in that order and connect them. (parts: 3061, 3062, 3063, 3064)
5. F5: fit black-coated radiator wall, radiator spacing frame and heat spreader in that order and connect them. (parts: 3081, 3082, 3083)
6. F6: fit first latch, diverse second latch, latch ladder sensor and release inhibit relay in that order and connect them. (parts: 3101, 3102, 3103, 3104)
7. F7: fit jacketed tube, jacket water inlet and outlet and jacket spacer in that order and connect them. (parts: 3121, 3122, 3123)
8. F8: fit inertial (gyro) sensor, pilot optical sensor, loop splitter and radio housekeeping channel in that order and connect them. (parts: 3141, 3142, 3143, 3144)
9. F9: fit faraday rotator, input polarizer and output polarizer in that order and connect them. (parts: 3161, 3162, 3163)
10. F10: fit polarization combiner, polarization splitter, polarization-independent isolator and lane-balance monitor in that order and connect them. (parts: 3181, 3182, 3183, 3184)
11. F11: fit relay can, can mount, alignment target and chambered cable passage in that order and connect them. (parts: 3201, 3202, 3203, 3204)
12. F12: fit dot element, dot counter, ledger record and energy-to-dot converter in that order and connect them. (parts: 3221, 3222, 3223, 3224)
13. F13: fit cup carrier, light path, cup-light coupler and clear cup base window in that order and connect them. (parts: 3241, 3242, 3243, 3244)
14. F14: fit clear carrier body, clear carrier guide and carrier marker in that order and connect them. (parts: 3261, 3262, 3263)
15. F15: fit carrier row, row strip and row reader in that order and connect them. (parts: 3281, 3282, 3283)
16. F16: fit pinhole wall, pinhole plenum and pinhole supply in that order and connect them. (parts: 3301, 3302, 3303)

## Alternative embodiments (each is an option that may be accepted or dropped)
- F1: applied in PPA-1, PPA-4, PPA-5, PPA-6, FS-A, PPA-17, PPA-18. Illustrative model: 7 W -> 0.5 W loss at 10 A (model). Alternative: use a different kind of the first part (see parts table "Made of").
- F2: applied in PPA-1, FS-B, FS-C, FS-D, FS-E, PPA-16, PPA-17, PPA-18. Illustrative model: 5 -> 2 bounces to settle (model). Alternative: use a different kind of the first part (see parts table "Made of").
- F3: applied in PPA-2, PPA-4, PPA-6, FS-E, FS-G, PPA-16, PPA-17. Illustrative model: 307 -> 1,342 W/m2 (model). Alternative: use a different kind of the first part (see parts table "Made of").
- F4: applied in PPA-2, PPA-4, FS-E, FS-G, PPA-17. Illustrative model: 40,000 -> 41,457 W/m2 (model). Alternative: use a different kind of the first part (see parts table "Made of").
- F5 (dependent feature of F3): applied in PPA-2, PPA-5, FS-E, PPA-17. Illustrative model: x2.08 natural air; x18 in vacuum (model). Alternative: use a different kind of the first part (see parts table "Made of").
- F6: applied in PPA-4, FS-B, FS-D, FS-F, FS-G, PPA-15, PPA-16, PPA-17. Illustrative model: 5 % -> 2.5e-4 fail to seal (model). Alternative: use a different kind of the first part (see parts table "Made of").
- F7 (dependent feature of F4): applied in PPA-4, FS-G, PPA-16. Illustrative model: illustrative only. Alternative: use a different kind of the first part (see parts table "Made of").
- F8: applied in PPA-5, FS-C, FS-F, PPA-16. Illustrative model: 5.39 -> 10.8 Tb/s (model, 3 m duct). Alternative: use a different kind of the first part (see parts table "Made of").
- F9 (dependent feature of F8): applied in PPA-5, FS-A, FS-C, PPA-16, PPA-17. Illustrative model: back-reflection -8.9 -> -43.9 dB (model). Alternative: use a different kind of the first part (see parts table "Made of").
- F10: applied in PPA-5, FS-A, PPA-16, PPA-17. Illustrative model: x2 lanes (model; needs a polarization-independent isolator). Alternative: use a different kind of the first part (see parts table "Made of").
- F11: applied in FS-A, FS-C, PPA-16, PPA-17. Illustrative model: 5.39 -> 26.86 Tb/s (paper model). Alternative: use a different kind of the first part (see parts table "Made of").
- F12: applied in FS-B, FS-C, FS-D, FS-F, PPA-16. Illustrative model: 0.023 % metering step (model). Alternative: use a different kind of the first part (see parts table "Made of").
- F13: applied in FS-C, PPA-16. Illustrative model: x + y 1.008 (model). Alternative: use a different kind of the first part (see parts table "Made of").
- F14 (dependent feature of F13): applied in FS-C, PPA-16. Illustrative model: illustrative only. Alternative: use a different kind of the first part (see parts table "Made of").
- F15 (dependent feature of F13): applied in FS-C, PPA-16. Illustrative model: illustrative only. Alternative: use a different kind of the first part (see parts table "Made of").
- F16 (dependent feature of F3): applied in FS-C, PPA-16. Illustrative model: 200 -> 959 W/m2 (model). Alternative: use a different kind of the first part (see parts table "Made of").

## Application of each family to the eighteen filings

| Family | Title | Applied in filings | Illustrative model (ASSUMED) |

|---|---|---|---|

| F1 | Ideal-diode OR-ing and two-way loop | PPA-1, PPA-4, PPA-5, PPA-6, FS-A, PPA-17, PPA-18 | 7 W -> 0.5 W loss at 10 A (model) |

| F2 | Dampers (eddy and viscoelastic hybrid) | PPA-1, FS-B, FS-C, FS-D, FS-E, PPA-16, PPA-17, PPA-18 | 5 -> 2 bounces to settle (model) |

| F3 | Black perforated wall with fin sweep | PPA-2, PPA-4, PPA-6, FS-E, FS-G, PPA-16, PPA-17 | 307 -> 1,342 W/m2 (model) |

| F4 | Fin ways on both sides with gel or water encasing | PPA-2, PPA-4, FS-E, FS-G, PPA-17 | 40,000 -> 41,457 W/m2 (model) |

| F5 | Black walls and radiators | PPA-2, PPA-5, FS-E, PPA-17 | x2.08 natural air; x18 in vacuum (model) |

| F6 | Latch ladder for flood, seal and release gates | PPA-4, FS-B, FS-D, FS-F, FS-G, PPA-15, PPA-16, PPA-17 | 5 % -> 2.5e-4 fail to seal (model) |

| F7 | Water-jacket tube | PPA-4, FS-G, PPA-16 | illustrative only |

| F8 | Gyro and pilot frequency split | PPA-5, FS-C, FS-F, PPA-16 | 5.39 -> 10.8 Tb/s (model, 3 m duct) |

| F9 | Faraday window and isolators | PPA-5, FS-A, FS-C, PPA-16, PPA-17 | back-reflection -8.9 -> -43.9 dB (model) |

| F10 | Polarization stacking | PPA-5, FS-A, PPA-16, PPA-17 | x2 lanes (model; needs a polarization-independent isolator) |

| F11 | Relay cans (1 m refocus) | FS-A, FS-C, PPA-16, PPA-17 | 5.39 -> 26.86 Tb/s (paper model) |

| F12 | Dot ledger | FS-B, FS-C, FS-D, FS-F, PPA-16 | 0.023 % metering step (model) |

| F13 | Hybrid cup and light path | FS-C, PPA-16 | x + y 1.008 (model) |

| F14 | Clear carriers | FS-C, PPA-16 | illustrative only |

| F15 | Strip on carrier rows | FS-C, PPA-16 | illustrative only |

| F16 | Pinholes | FS-C, PPA-16 | 200 -> 959 W/m2 (model) |

Totals: 16 families; 55 new-matter rows over 16 of the 18 filings (none for PPA-3 or PPA-14) and 17 supported-generic rows (source: FILED-18-IMPROVEMENTS-).

## Cross-reference
The pumped fin-block content (fins on both sides, black perforated wall with fin sweep) is developed as a standalone provisional, PN-3, and is not duplicated here; PPA-21 families F3 and F4 refer to it for the fin block details.

## Prior-art screen and narrowing (free web screen, claim text read where shown; not a freedom-to-operate opinion)

| Family | Title | Art verdict | Claim treatment | Closest documents (full list with links: screen/PRIOR-ART-CLAIM-SCREEN-.md) |
|---|---|---|---|---|
| F1 | Ideal-diode OR-ing and two-way loop | CROWDED | independent, narrowed with two-way transfer path | US 7,038,433; US 2017/0005491 A1; US 10,148,099 B2 |
| F2 | Dampers (eddy and viscoelastic hybrid) | CROWDED | independent, narrowed with gap adjuster | US 2017/008737 A1 (as listed); CN120991018A; CN118309757A |
| F3 | Black perforated wall with fin sweep | CROWDED | independent, narrowed with high-emissivity coat | GB 658,767; US 1,868,743; US 10,830,545 B2 |
| F4 | Fin ways on both sides with gel or water encasing | NEAR | independent, narrowed with encasing spacer ribs | US 2021/0307196 A1; CN117146470A; US 2024/0087985 A1 |
| F5 | Black walls and radiators | CROWDED | dependent feature of F3 | US 10,101,099 B2; US 5,241,836; US 8,157,217 |
| F6 | Latch ladder for flood, seal and release gates | NEAR | independent, narrowed with release inhibit relay | US 2026/0297998 A1; US 8,319,589 B2; US 7,049,914 |
| F7 | Water-jacket tube | CROWDED | dependent feature of F4 | GB 2,535,240; US 6,533,030 B2; US 4,348,794 A |
| F8 | Gyro and pilot frequency split | NEAR | independent, narrowed with radio housekeeping channel | US 8,355,635; US 2009/0323163 A1; US 7,227,111 |
| F9 | Faraday window and isolators | CROWDED | dependent feature of F8 | US 6,977,763 B1; US 7,961,391; US 5,612,813 |
| F10 | Polarization stacking | NEAR | independent, narrowed with lane-balance monitor | US 11,190,293; US 5,033,830; US 6,919,989 |
| F11 | Relay cans (1 m refocus) | NEAR | independent, narrowed with chambered cable passage | MDPI Buildings 15(23):4340 (2025); US 3,653,738; US 2017/0075072 A1 |
| F12 | Dot ledger | CROWDED | independent, narrowed with energy-to-dot converter | US 3,700,140; US 2023/0411024 A1; US 6,497,339 |
| F13 | Hybrid cup and light path | OPEN | independent, narrowed with clear cup base window | (no close document seen for a cup-shaped carrier path joined with a light path); US 6,659,349 |
| F14 | Clear carriers | CROWDED | dependent feature of F13 | US 6,659,349; US 10,300,510 B2; US 6,081,326 |
| F15 | Strip on carrier rows | CROWDED | dependent feature of F13 | US 6,659,349; US 6,081,326 |
| F16 | Pinholes | CROWDED | dependent feature of F3 | EP 1,651,518; US 3,623,711; US 3,698,834 |

Narrowing rule used: each independent claim now recites a fourth, distinguishing part tied to the first three; the earlier three-part claim is kept only as the reserve wording in the notes below (not in the claim set). Six families whose art is crowded (F5, F7, F9, F14, F15, F16) became dependent features of F3, F4, F8, F13, F13 and F3.

## Claims (narrowed after the prior-art screen; broader reserve wording is kept in the notes, not in the claim set)
1. An apparatus for joining several power or pack sources without back-flow loss, comprising: ideal-diode controller (3001); pass transistor (3002); common bus (3003); and two-way transfer path (3004), wherein the pass transistor (3002) is one of two pass transistors of opposite orientation in the two-way transfer path (3004), and the ideal-diode controller (3001) switches each on only when current flows in the commanded direction, so that the common bus (3003) can receive from and supply a source without back-flow.
2. The apparatus of claim 1, wherein the ideal-diode controller (3001) is made of: controller chip with sense input.
3. The apparatus of claim 1, wherein the pass transistor (3002) is made of: power MOSFET.
4. The apparatus of claim 1, wherein the common bus (3003) is made of: busbar or trace.
5. The apparatus of claim 1, installed in a service or care vehicle with a deployable work space.
6. The apparatus of claim 1, installed in a power island with a modular compute campus.
7. The apparatus of claim 1, further comprising a control layer that receives the state of each part and sends commands to it.
8. A method of joining several power or pack sources without back-flow loss, comprising: providing ideal-diode controller (3001), pass transistor (3002), common bus (3003) and two-way transfer path (3004); connecting them; and operating them together, wherein the pass transistor (3002) is one of two pass transistors of opposite orientation in the two-way transfer path (3004), and the ideal-diode controller (3001) switches each on only when current flows in the commanded direction, so that the common bus (3003) can receive from and supply a source without back-flow.
9. An apparatus for joining several power or pack sources without back-flow loss, comprising: means for switch a transistor on only when current flows forward (3001); means for carry the current with low drop (3002); means for collect current from the sources (3003); and means for carry current in either direction under a direction command (3004).
10. An apparatus for settling a load or lift in fewer bounces, comprising: eddy-current damper element (3021); viscoelastic layer (3022); damper mount (3023); and gap adjuster (3024), wherein the gap adjuster (3024) sets a gap between a magnet and a conductive plate of the eddy-current damper element (3021) according to a measured bounce count, the eddy-current damper element taking the larger motion and the viscoelastic layer (3022) taking the residual motion, both held by the damper mount (3023).
11. The apparatus of claim 10, wherein the eddy-current damper element (3021) is made of: copper or aluminium plate and magnet.
12. The apparatus of claim 10, wherein the viscoelastic layer (3022) is made of: rubber-class or gel layer.
13. The apparatus of claim 10, wherein the damper mount (3023) is made of: metal bracket.
14. The apparatus of claim 10, installed in a service or care vehicle with a deployable work space.
15. The apparatus of claim 10, installed in a concentrating intake with sequenced release.
16. The apparatus of claim 10, further comprising a control layer that receives the state of each part and sends commands to it.
17. A method of settling a load or lift in fewer bounces, comprising: providing eddy-current damper element (3021), viscoelastic layer (3022), damper mount (3023) and gap adjuster (3024); connecting them; and operating them together, wherein the gap adjuster (3024) sets a gap between a magnet and a conductive plate of the eddy-current damper element (3021) according to a measured bounce count, the eddy-current damper element taking the larger motion and the viscoelastic layer (3022) taking the residual motion, both held by the damper mount (3023).
18. An apparatus for settling a load or lift in fewer bounces, comprising: means for take energy from motion by induced current (3021); means for take energy by shear (3022); means for hold the two elements in place (3023); and means for set the gap between magnet and plate from a measured bounce count (3024).
19. An apparatus for rejecting heat from a wall to air, comprising: black perforated wall (3041); fin sweep (3042); wall frame (3043); and high-emissivity coat (3044), wherein each perforation of the black perforated wall (3041) opens into a gap between two fins of the fin sweep (3042) so that air entering through the perforation flows along the fins, the high-emissivity coat (3044) has an emissivity of at least about 0.9, and the wall frame (3043) holds the wall and the fins.
20. The apparatus of claim 19, wherein the black perforated wall (3041) is made of: metal wall with holes and black coating.
21. The apparatus of claim 19, wherein the fin sweep (3042) is made of: thin fins.
22. The apparatus of claim 19, wherein the wall frame (3043) is made of: metal frame.
23. The apparatus of claim 19, installed in a floating module with buoyancy cells and thermosyphon cooling.
24. The apparatus of claim 19, installed in a power island with a modular compute campus.
25. The apparatus of claim 19, further comprising a control layer that receives the state of each part and sends commands to it.
26. A method of rejecting heat from a wall to air, comprising: providing black perforated wall (3041), fin sweep (3042), wall frame (3043) and high-emissivity coat (3044); connecting them; and operating them together, wherein each perforation of the black perforated wall (3041) opens into a gap between two fins of the fin sweep (3042) so that air entering through the perforation flows along the fins, the high-emissivity coat (3044) has an emissivity of at least about 0.9, and the wall frame (3043) holds the wall and the fins.
27. An apparatus for rejecting heat from a wall to air, comprising: means for radiate and convect heat (3041); means for add surface area along the flow (3042); means for carry the wall and the fins (3043); and means for raise radiated heat by an emissivity of at least about 0.9 (3044).
28. An apparatus for carrying heat from a cold plate into fins on both faces, comprising: two-sided fin way (3061); encasing gel or water (3062); outer film surface (3063); and encasing spacer ribs (3064), wherein the two-sided fin way (3061) carries fins on both faces of a cold plate, the encasing gel or water (3062) fills the space around the fins on both faces to a thickness set by the encasing spacer ribs (3064), and the outer film surface (3063) is the single outer skin that sheds heat to air.
29. The apparatus of claim 28, wherein the two-sided fin way (3061) is made of: fins on both faces.
30. The apparatus of claim 28, wherein the encasing gel or water (3062) is made of: gel or water jacket.
31. The apparatus of claim 28, wherein the outer film surface (3063) is made of: metal skin.
32. The apparatus of claim 28, installed in a floating module with buoyancy cells and thermosyphon cooling.
33. The apparatus of claim 28, installed in a power island with a modular compute campus.
34. The apparatus of claim 28, further comprising a control layer that receives the state of each part and sends commands to it.
35. A method of carrying heat from a cold plate into fins on both faces, comprising: providing two-sided fin way (3061), encasing gel or water (3062), outer film surface (3063) and encasing spacer ribs (3064); connecting them; and operating them together, wherein the two-sided fin way (3061) carries fins on both faces of a cold plate, the encasing gel or water (3062) fills the space around the fins on both faces to a thickness set by the encasing spacer ribs (3064), and the outer film surface (3063) is the single outer skin that sheds heat to air.
36. An apparatus for carrying heat from a cold plate into fins on both faces, comprising: means for carry heat to both faces (3061); means for pass heat from the fins into the outer medium (3062); means for shed heat to still or moving air (3063); and means for keep the encasing layer at an equal thickness over both faces (3064).
37. The apparatus of claim 19, further comprising black-coated radiator wall (3081), radiator spacing frame (3082) and heat spreader (3083), configured to raising radiated and convected heat from walls and in vacuum.
38. An apparatus for making a gate fail to seal far less often, comprising: first latch (3101); diverse second latch (3102); latch ladder sensor (3103); and release inhibit relay (3104), wherein the diverse second latch (3102) holds the gate by a principle different from that of the first latch (3101), the latch ladder sensor (3103) is at each latch, and the release inhibit relay (3104) is hard-wired between the latch ladder sensor and a gate actuator so that the gate is released only when every latch reports disengaged.
39. The apparatus of claim 38, wherein the first latch (3101) is made of: mechanical latch.
40. The apparatus of claim 38, wherein the diverse second latch (3102) is made of: magnetic or hydraulic latch.
41. The apparatus of claim 38, wherein the latch ladder sensor (3103) is made of: position switch.
42. The apparatus of claim 38, installed in a power island with a modular compute campus.
43. The apparatus of claim 38, installed in a concentrating intake with sequenced release.
44. The apparatus of claim 38, further comprising a control layer that receives the state of each part and sends commands to it.
45. A method of making a gate fail to seal far less often, comprising: providing first latch (3101), diverse second latch (3102), latch ladder sensor (3103) and release inhibit relay (3104); connecting them; and operating them together, wherein the diverse second latch (3102) holds the gate by a principle different from that of the first latch (3101), the latch ladder sensor (3103) is at each latch, and the release inhibit relay (3104) is hard-wired between the latch ladder sensor and a gate actuator so that the gate is released only when every latch reports disengaged.
46. An apparatus for making a gate fail to seal far less often, comprising: means for hold the gate shut by one principle (3101); means for hold the gate shut by a different principle (3102); means for report whether each latch is engaged (3103); and means for allow the gate to release only when every latch reports disengaged, without passing through the control layer (3104).
47. The apparatus of claim 28, further comprising jacketed tube (3121), jacket water inlet and outlet (3122) and jacket spacer (3123), configured to carrying heat from a wall or tube into water.
48. An apparatus for pointing a beam with a fast inertial loop, a slow optical loop and radio housekeeping, comprising: inertial (gyro) sensor (3141); pilot optical sensor (3142); loop splitter (3143); and radio housekeeping channel (3144), wherein the loop splitter (3143) sends error signals above a split frequency to a fast loop driven by the inertial (gyro) sensor (3141) and error signals below the split frequency to a slow loop driven by the pilot optical sensor (3142), and housekeeping data is carried by the radio housekeeping channel (3144) apart from both loops.
49. The apparatus of claim 48, wherein the inertial (gyro) sensor (3141) is made of: gyro.
50. The apparatus of claim 48, wherein the pilot optical sensor (3142) is made of: quadrant detector.
51. The apparatus of claim 48, wherein the loop splitter (3143) is made of: filter and controller.
52. The apparatus of claim 48, installed in an orbital solar compute block.
53. The apparatus of claim 48, installed in a path family with a tightest node.
54. The apparatus of claim 48, further comprising a control layer that receives the state of each part and sends commands to it.
55. A method of pointing a beam with a fast inertial loop, a slow optical loop and radio housekeeping, comprising: providing inertial (gyro) sensor (3141), pilot optical sensor (3142), loop splitter (3143) and radio housekeeping channel (3144); connecting them; and operating them together, wherein the loop splitter (3143) sends error signals above a split frequency to a fast loop driven by the inertial (gyro) sensor (3141) and error signals below the split frequency to a slow loop driven by the pilot optical sensor (3142), and housekeeping data is carried by the radio housekeeping channel (3144) apart from both loops.
56. An apparatus for pointing a beam with a fast inertial loop, a slow optical loop and radio housekeeping, comprising: means for sense fast motion (3141); means for sense slow pointing error from a pilot beam (3142); means for send fast error to the fast loop and slow error to the slow loop (3143); and means for carry housekeeping data on radio, apart from both pointing loops (3144).
57. The apparatus of claim 48, further comprising faraday rotator (3161), input polarizer (3162) and output polarizer (3163), configured to stopping back-reflection in an optical path.
58. An apparatus for carrying two lanes in two polarizations on one path, comprising: polarization combiner (3181); polarization splitter (3182); polarization-independent isolator (3183); and lane-balance monitor (3184), wherein the polarization combiner (3181) joins two beams of orthogonal polarization travelling in the same direction on one path, the polarization splitter (3182) separates them at the receive end, the polarization-independent isolator (3183) blocks reflection of both, and the lane-balance monitor (3184) measures the power in each lane and trims the polarization angle.
59. The apparatus of claim 58, wherein the polarization combiner (3181) is made of: polarizing beam splitter.
60. The apparatus of claim 58, wherein the polarization splitter (3182) is made of: polarizing beam splitter.
61. The apparatus of claim 58, wherein the polarization-independent isolator (3183) is made of: isolator.
62. The apparatus of claim 58, installed in an orbital solar compute block.
63. The apparatus of claim 58, installed in an optical memory package.
64. The apparatus of claim 58, further comprising a control layer that receives the state of each part and sends commands to it.
65. A method of carrying two lanes in two polarizations on one path, comprising: providing polarization combiner (3181), polarization splitter (3182), polarization-independent isolator (3183) and lane-balance monitor (3184); connecting them; and operating them together, wherein the polarization combiner (3181) joins two beams of orthogonal polarization travelling in the same direction on one path, the polarization splitter (3182) separates them at the receive end, the polarization-independent isolator (3183) blocks reflection of both, and the lane-balance monitor (3184) measures the power in each lane and trims the polarization angle.
66. An apparatus for carrying two lanes in two polarizations on one path, comprising: means for join two polarized beams on one path (3181); means for separate the two beams (3182); means for block reflection for both polarizations (3183); and means for measure the power in each polarization lane and trim the polarization angle (3184).
67. An apparatus for refocusing a beam in a long duct, comprising: relay can (3201); can mount (3202); alignment target (3203); and chambered cable passage (3204), wherein a plurality of relay cans (3201) are spaced along a duct about one metre apart, each held on the axis by a can mount (3202) in the duct wall and aligned by reading the alignment target (3203) of the next can, and the chambered cable passage (3204) runs beside the duct and shares the can mounts.
68. The apparatus of claim 67, wherein the relay can (3201) is made of: short tube with lens pair.
69. The apparatus of claim 67, wherein the can mount (3202) is made of: bracket.
70. The apparatus of claim 67, wherein the alignment target (3203) is made of: fiducial mark.
71. The apparatus of claim 67, installed in an optical memory package.
72. The apparatus of claim 67, installed in a path family with a tightest node.
73. The apparatus of claim 67, further comprising a control layer that receives the state of each part and sends commands to it.
74. A method of refocusing a beam in a long duct, comprising: providing relay can (3201), can mount (3202), alignment target (3203) and chambered cable passage (3204); connecting them; and operating them together, wherein a plurality of relay cans (3201) are spaced along a duct about one metre apart, each held on the axis by a can mount (3202) in the duct wall and aligned by reading the alignment target (3203) of the next can, and the chambered cable passage (3204) runs beside the duct and shares the can mounts.
75. An apparatus for refocusing a beam in a long duct, comprising: means for refocus the beam (3201); means for hold the can on the axis (3202); means for allow axis alignment (3203); and means for carry power and signal cables in a chamber apart from the beam duct, sharing the can mounts (3204).
76. An apparatus for counting items or energy in small fixed steps for metering, comprising: dot element (3221); dot counter (3222); ledger record (3223); and energy-to-dot converter (3224), wherein each dot element (3221) stands for a fixed quantity of energy or of material, the energy-to-dot converter (3224) produces one dot element per fixed quantity of energy, the dot counter (3222) counts dot elements at the path exit, and the ledger record (3223) stores the count with a time.
77. The apparatus of claim 76, wherein the dot element (3221) is made of: pellet or mark.
78. The apparatus of claim 76, wherein the dot counter (3222) is made of: optical counter.
79. The apparatus of claim 76, wherein the ledger record (3223) is made of: memory.
80. The apparatus of claim 76, installed in a concentrating intake with sequenced release.
81. The apparatus of claim 76, installed in a path family with a tightest node.
82. The apparatus of claim 76, further comprising a control layer that receives the state of each part and sends commands to it.
83. A method of counting items or energy in small fixed steps for metering, comprising: providing dot element (3221), dot counter (3222), ledger record (3223) and energy-to-dot converter (3224); connecting them; and operating them together, wherein each dot element (3221) stands for a fixed quantity of energy or of material, the energy-to-dot converter (3224) produces one dot element per fixed quantity of energy, the dot counter (3222) counts dot elements at the path exit, and the ledger record (3223) stores the count with a time.
84. An apparatus for counting items or energy in small fixed steps for metering, comprising: means for mark one unit of count (3221); means for count the dot elements (3222); means for record the count over time (3223); and means for turn a fixed quantity of energy into one dot element (3224).
85. An apparatus for combining a cup-shaped carrier path with a light path, comprising: cup carrier (3241); light path (3242); cup-light coupler (3243); and clear cup base window (3244), wherein the cup carrier (3241) has a clear base window (3244) and the light path (3242) passes through the window, the cup-light coupler (3243) passing items or signal between the cup carrier and the light path.
86. The apparatus of claim 85, wherein the cup carrier (3241) is made of: open cup or bowl shape.
87. The apparatus of claim 85, wherein the light path (3242) is made of: optical fibre or free-space path.
88. The apparatus of claim 85, wherein the cup-light coupler (3243) is made of: coupler.
89. The apparatus of claim 85, installed in a path family with a tightest node.
90. The apparatus of claim 85, installed in a chambered energy and signal cable path.
91. The apparatus of claim 85, further comprising a control layer that receives the state of each part and sends commands to it.
92. A method of combining a cup-shaped carrier path with a light path, comprising: providing cup carrier (3241), light path (3242), cup-light coupler (3243) and clear cup base window (3244); connecting them; and operating them together, wherein the cup carrier (3241) has a clear base window (3244) and the light path (3242) passes through the window, the cup-light coupler (3243) passing items or signal between the cup carrier and the light path.
93. An apparatus for combining a cup-shaped carrier path with a light path, comprising: means for hold the item in a cup form (3241); means for carry the signal by light (3242); means for pass items or signal between the paths (3243); and means for let the light path pass through the cup (3244).
94. The apparatus of claim 85, further comprising clear carrier body (3261), clear carrier guide (3262) and carrier marker (3263), configured to carrying items in a transparent carrier so light passes through.
95. The apparatus of claim 85, further comprising carrier row (3281), row strip (3282) and row reader (3283), configured to putting a strip along rows of carriers.
96. The apparatus of claim 19, further comprising pinhole wall (3301), pinhole plenum (3302) and pinhole supply (3303), configured to passing air or light through small holes in a wall.

## Abstract
Ten improvement families are described, each with parts, assembly and claims, and six more as dependent features: ideal-diode two-way transfer, hybrid dampers with a gap adjuster, black perforated walls with fin sweep and emissivity coat, two-sided fin ways with spacer ribs, a latch ladder with a release inhibit relay, a three-way pointing split with radio housekeeping, polarization lanes with a lane-balance monitor, relay cans with a chambered cable passage, an energy dot ledger, and a hybrid cup-light path.

## Coverage check (machine-made)
Parts 58; sub-assemblies 16; steps 16; drawing items 16; claims 96 (independent 30; kinds: apparatus, means, method; means-plus-function backups 10); claim elements 198, each tied to at least one numeral; parts used in a claim 58 of 58; problems found: **0**.

## Notes and open items
- TERRITORY: US only for now ; foreign filing is later through the lawyer and buyers; all licence and territory options stay as offering modes.
- ASSUMPTION FLAG: the part names, where-it-goes and what-it-does entries in this draft are the optional proposals written from the titles and facts on file; each needs approval before filing (optional suggestions, labelled as options).
- PPA-21 released from hold by message; content only: nothing filed.
- Each independent family is a separate inventive concept: ten independent apparatus claims remain (down from 16); counsel may split them into groups (restriction risk). US-only filing for now by; foreign filing is a later decision.
-: F5, F7, F9, F14, F15, F16 were made dependent features after the art screen (crowded art); reserve wording: each earlier independent claim recited only its three parts, e.g. an apparatus comprising ideal-diode controller (3001), pass transistor (3002) and common bus (3003); counsel may restore any of them. All fourth parts and limitation clauses are optional narrowing options needing approval.
- Model numbers are illustrative only; no performance claim is made.
- Fee: provisional micro $65 / small $130 / undiscounted $325; micro status needs the certification.
- RELATED FILED APPLICATIONS (cross-reference only; NO benefit is claimed, because a provisional cannot claim benefit of another provisional): 64/206,028 (PPA-17), 64/205,358 (PPA-16), 64/206,175 (PPA-18) are the filed texts that share the most topic words with this draft (keyword check). Most parts and all independent claims here are new matter compared with them (see filed18/FILED-18-RECHECK-). A later non-provisional or PCT filing can claim benefit of each filed provisional and of this one, within 12 months of each filing date, only for what each text describes.
- LATER WORDS: on the 55-row parts and problems sheet noted . Every distinguishing part, design choice and fourth part listed on that sheet is therefore ACCEPTED, and each remains an optional design choice, accepted by project (not reworded as the idea). INVENTORSHIP FLAG STAYS: accepting optional proposals is not the same as conceiving them; counsel decides inventorship (USPTO revised guidance of Nov 28, 2025, Fed. Reg. 2025-21457: AI is a tool; only a natural person who conceives the complete invention is an inventor).
- LATER WORDS: accepted the corrected tier ladder ("1 ok"): C < M holds in 264 of 264 modes; M < P in 239 of 264 (a size order by definition, not guaranteed performance). On the header width noted "Do what you think is best here" (decision recorded in header/HEADER-DECISION-.md). On the parts and 4th distinguishing parts requested what "restated" meant; a problem-style sheet was made (sheet/), the owner answered it on (yes to all 55 rows; see the note above).
- DECISIONS : the owner reviewed the claim-scope list (CLAIM-SCOPE-DECISIONS) and said all 19 items looked good; applied as written. Item 19 (micro-entity status) stays the certification on the PTO form. Parts lists: noted "the parts seem ok"  = a general OK.
- INVENTORSHIP FLAG FOR COUNSEL: the part names, the fourth distinguishing parts and the limitations in this draft are optional proposals. The general OK of the parts is logged, but on record not restated each one individually, and they are NOT written up as the ideas. Under the USPTO revised guidance of Nov 28, 2025 (Federal Register 2025-21457) AI is a tool and only a natural person who conceives the complete invention can be an inventor; counsel decides inventorship before any filing.
- Prior-art screen is a free web search (not an FTO opinion, not a status check; cannot see unpublished applications). Re-run it TWO DAYS before the claims are filed or finalized (instruction).

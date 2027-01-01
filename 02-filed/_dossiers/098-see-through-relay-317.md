# 098 See-through relay (#317)

## Versions retained

- Nov 26: see-through craft using prism tech and camera projection, with a flameless engine.
- Nov 26: civilian pillar kit, clear panels, flameless multi-motor craft, waste-heat reuse and show-what's-behind skins (picks 57 to 61).
- Dec 10 to Dec 19: coated prism relay with an emissive top-up layer.
- Dec 20 to Dec 23: separate defensive adaptive skin packet that connects to the civilian optics only at a standard port.

## Latest complete design

Purpose: let people see past blocking parts of vehicles, craft and buildings, and make craft that are see-through and run without flame.

The design: new craft that could be see-through, using the prism tech together with cameras that capture the surroundings and project them, and an engine that does not burn fuel so most of the heat is gone. confirmed combining the flameless multi-motor craft with the show-what's-behind skins.

Filed form: a relay 11810 of two to twelve coated prisms or mirrors carries the scene around a blocking member 11802 to an exit face 11820. A transparent emissive layer 11830 on the exit face adds only the light the relay loses, set by a controller 11850 from a scene camera 11840 and an exit-face light sensor 11844. A viewer-position sensor 11842 lets the layer show the camera view outside the eye box. On a fault the layer goes dark and the passive view stays. Clear floor and canopy panels 11910 carry small relays on their frame members 11912 and a guided-light health check 11900. A small civilian craft 11920 has a clear shell 11922, and corner units 12000 serve buildings and blinds. The Dec 11 filing adds a conductive rib grid around open clear windows. Catalog entries hold the pillar kit, clear panels, flameless multi-motor craft and display skins. The defense filing has a camera-to-skin panel segment 5114 kept separate from the civilian optics.

Tiers: C uses today's parts, M adds the filed coatings, materials and control, and P uses the best parts and units. Build stages run V0 bought periscope or camera kit, V1 four-prism relay with transparent OLED, V2 eight to twelve surfaces with viewer tracking, V3 level M and V4 level P.

## What is in the filed text

- Filing of 12/01/2026 (64/209,404), T/29.txt:1128-1130: Show-what's-behind display skins.
- Filing of 12/01/2026 (64/209,409), T/31.txt:1359-1361: See-through pillar kit.
- Filing of 12/01/2026 (64/209,409), T/31.txt:2315-2317: Hybrid flameless craft with the display skins.
- Filing of 12/01/2026 (64/209,410), T/32.txt:1401-1415: Clear panels and flameless multi-motor craft.
- Filing of 12/11/2026 (64/218,343), T/35.txt:608-624: Relay with open clear-window rib grid.
- Filing of 12/12/2026 (64/218,617), T/36.txt:738-758: Catch-up parts and assembly for that relay.
- Filing of 12/19/2026 (64/224,723), T/43.txt:1298-1329: Summary of the see-through relay.
- Filing of 12/19/2026 (64/224,723), T/43.txt:1336-1359: Relay parts, top-up and eye box.
- Filing of 12/19/2026 (64/224,723), T/43.txt:1359-1377: Panels, craft shells, corner units and control.
- Filing of 12/19/2026 (64/224,723), T/43.txt:1377-1401: Build chain and assembly.
- Filing of 12/19/2026 (64/224,723), T/43.txt:1410-1434: Dec 10 to 11 update.
- Filing of 12/23/2026 (64/229,159), T/55.txt:645-668: Defensive skin scope and separation from the civilian optics.
- Filing of 12/23/2026 (64/229,159), T/55.txt:698-704: Camera-to-skin panel segments.
- Filing of 12/23/2026 (64/229,159), T/55.txt:790-815: Defensive skin tiers.


## Missing or altered

- The emissive top-up layer, eye-box handling and guided-light health check were worked out in analysis from the prism and camera idea.
- The flameless engine is not part of the relay filing. It survives as short catalog entries (T/32.txt:1412-1414, T/31.txt:2315-2317), and the defense filing has a flameless hybrid section on the spider platform (T/55.txt:989-991).
- Accepted optional pick 60, reusing motor and fuel-cell heat on electric aircraft for cabin heat, de-icing and battery warming, is not filed.
- A whole see-through airframe is not filed; the Nov 26 model found clear materials too brittle and kept panels and small drones.
- Military cloaking, heat masking and the heat-seeker decoy were held as secrets. The Dec 23 defense filing later described a defensive adaptive skin (T/55.txt:645-815). The decoy remains named only.
- The rib grid from T/35.txt:608-611 is not carried into the relay filing.

## Assumed values (not measured)

- Given value: 61km, which explained as picks 59 and 61 together.
- Assumed value: All transmission figures, brightness levels, eye-box sizes, shell masses and motor counts.

## Parts, assembly and drawings

Filed parts: T/43.txt:1469-1506. Assembly: T/43.txt:1384-1401. Drawings: (FIG. 41 to 51).

## Scope note

Read all 11 rows tagged to this entry in the source map, searched all rows for see thru, see-through, transparent, invisible, cloak and stealth, and checked ALL-tagged design changes. Quoted 11 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 3061), (row 3066), (row 8127). The Dec 29 retest found that today's transparent screens make the top-up relay dimmer in daylight than the relay alone.

## Test inputs

- Intended purpose: Show the view hidden behind a blocking part of a vehicle, craft or building.
- Metric that matters: Brightness match from night to daylight, eye-box size, lag, power used, fail-safe view and added mass.
- Strongest real-world alternative: A camera with an opaque high-brightness display and a passive periscope relay alone.
- Versions to test separately: Filed top-up relay; relay alone; relay with the rib grid; relay with the better coatings and a higher-transmission layer; clear panels and craft shells; corner units; flameless craft with display skins.
- Combinations from the full day-one set: The prism and coating work, the eye-like sensing, the optical gate, the interlocking layers, the clear dome, the new fuel and power mixes, the spider work units and the GEM craft. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/09-new-ideas/packet-B2-see-through-relay/runs/runs_f8.py; 09-tests-and-sims/09-new-ideas/REAL-RESULTS-VS-PACKETS-DEC10/sims/followup_opt_sims.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-devices/tests/098_relay/test.py

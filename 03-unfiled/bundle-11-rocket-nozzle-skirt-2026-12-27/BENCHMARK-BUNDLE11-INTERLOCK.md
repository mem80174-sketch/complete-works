# Bundle 11 Part II — first-order interlock and quick-drop pod model

First-order modeled mechanics only. Not FEA, not a coupon test, and not flight-tested. Kt values are assumed notch factors inside the stated comparison bands. Loads, wall thickness, allowables, and masses are assumed cases.

Ring diameter 9.0 m, circumference 28.274 m.

## Governing nominal stress and notch results
### worst
- Governing nominal stress: 162.15 MPa (belly-entry); launch+Max-Q 116.77 MPa; belly-entry 162.15 MPa.
- T_90: Kt 4.0, peak 648.6 MPa, static notch SF 0.53, fatigue notch SF 0.17.
- chevron_wedge: Kt 2.2, peak 356.7 MPa, static notch SF 0.97, fatigue notch SF 0.31.
- block_bulb: Kt 1.6, peak 259.4 MPa, static notch SF 1.33, fatigue notch SF 0.42.

### middle
- Governing nominal stress: 43.9 MPa (belly-entry); launch+Max-Q 32.78 MPa; belly-entry 43.9 MPa.
- T_90: Kt 3.5, peak 153.7 MPa, static notch SF 2.25, fatigue notch SF 0.72.
- chevron_wedge: Kt 1.9, peak 83.4 MPa, static notch SF 4.14, fatigue notch SF 1.32.
- block_bulb: Kt 1.42, peak 62.3 MPa, static notch SF 5.53, fatigue notch SF 1.76.

### best
- Governing nominal stress: 11.87 MPa (belly-entry); launch+Max-Q 9.19 MPa; belly-entry 11.87 MPa.
- T_90: Kt 3.0, peak 35.6 MPa, static notch SF 9.69, fatigue notch SF 3.09.
- chevron_wedge: Kt 1.6, peak 19.0 MPa, static notch SF 18.17, fatigue notch SF 5.79.
- block_bulb: Kt 1.25, peak 14.8 MPa, static notch SF 23.25, fatigue notch SF 7.41.

## Twist, stroke, latch, purge
- Twist 3_deg: arc travel 235.6 mm.
- Twist 6_deg: arc travel 471.2 mm.
- Twist 10_deg: arc travel 785.4 mm.
- Axial push-in stroke: worst 80.0 mm, middle 55.0 mm, best 40.0 mm.
- Chevron flank 12.0 deg (shallow): axial preload / twist force = 0.213.
- Chevron flank 20.0 deg (middle): axial preload / twist force = 0.364.
- Chevron flank 28.0 deg (steep): axial preload / twist force = 0.532.
- Latch worst: 2 latches x 80.0 kN, anti-rotation torque 720.0 kN·m.
- Latch middle: 3 latches x 120.0 kN, anti-rotation torque 1620.0 kN·m.
- Latch best: 4 latches x 160.0 kN, anti-rotation torque 2880.0 kN·m.
Redundant secondary latch locks rotation after the twist engages. Emergency standalone latch-release mode uses the latch alone, without a twist, for quick separation and connection. Capacities are assumed, not tested.
- Seam purge worst: gap 1.0 mm, 1.801 kg/s, 1296.5 kg over 12 min.
- Seam purge middle: gap 0.4 mm, 0.569 kg/s, 410.0 kg over 12 min.
- Seam purge best: gap 0.15 mm, 0.165 kg/s, 119.1 kg over 12 min.

## Joint mass versus bolted flange
- worst T_90: joint 504.4 kg vs bolted 624.0 kg, delta -119.5 kg.
- worst chevron_wedge: joint 491.3 kg vs bolted 624.0 kg, delta -132.7 kg.
- worst block_bulb: joint 492.7 kg vs bolted 624.0 kg, delta -131.3 kg.
- middle T_90: joint 323.9 kg vs bolted 412.8 kg, delta -89.0 kg.
- middle chevron_wedge: joint 312.4 kg vs bolted 412.8 kg, delta -100.4 kg.
- middle block_bulb: joint 313.6 kg vs bolted 412.8 kg, delta -99.2 kg.
- best T_90: joint 218.9 kg vs bolted 247.8 kg, delta -29.0 kg.
- best chevron_wedge: joint 209.1 kg vs bolted 247.8 kg, delta -38.7 kg.
- best block_bulb: joint 210.1 kg vs bolted 247.8 kg, delta -37.7 kg.

## Pod volumes
- crew_extra_safety: full usable 313.0 m3 of 381.7 m3; partial half-disk usable 156.5 m3. crew or extra safety; may be one room or partitioned
- fuel_propellant: full usable 417.3 m3 of 508.9 m3; partial half-disk usable 208.7 m3. propellant pod; interior is tank volume, not living rooms
- cargo: full usable 365.2 m3 of 445.3 m3; partial half-disk usable 182.6 m3. cargo
- construction_surface_base: full usable 365.2 m3 of 445.3 m3; partial half-disk usable 182.6 m3. construction or surface-base equipment
Interiors may use the whole space as one room or as more than one room, stocked as galley/kitchen, living quarters, recreation/play quarters, robotics bay, medical bay, safety/crew, fuel, cargo, or construction. Example three partitions: about 540 kg and about 4% volume loss, assumed.

## Tiers
- Tier_C: bolted or latch-only quick connect option, T or simple lug, one full cylinder pod, single-room interior, throw-away or reusable latch
- Tier_M: chevron twist ring plus secondary latch, full or partial disk pod, multi-room option, overlapping seam lip and purge
- Tier_P: rounded or flat block-bulb lugs plus redundant latch, interchangeable crew/safety, fuel, cargo, and construction pods, multi-room fitted interiors, sealed purged seam

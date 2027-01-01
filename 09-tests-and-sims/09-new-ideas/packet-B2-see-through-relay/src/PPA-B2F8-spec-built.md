# PROVISIONAL APPLICATION FOR PATENT

**Docket:** JX-PPA-055 (proposed) · **Inventor:** the project, California

## TITLE
See-through relay with emissive top-up for civilian vehicles, craft and buildings: a coated prism relay around a view-blocking member with a transparent emissive layer that adds only the light the relay loses, a fail-safe passive view, see-through panels and small craft shells with a built-in guided-light health check, and fixed-viewer corner units

## 1. CROSS-REFERENCE TO RELATED APPLICATIONS
This application incorporates by reference in their entirety the following U.S. provisional applications of the same inventor:

- PPA-1: U.S. Provisional Application No. 64/204,907
- PPA-2: U.S. Provisional Application No. 64/204,951
- PPA-3: U.S. Provisional Application No. 64/204,976
- PPA-4: U.S. Provisional Application No. 64/204,991
- PPA-5: U.S. Provisional Application No. 64/205,008
- PPA-6: U.S. Provisional Application No. 64/205,021
- PPA-14: U.S. Provisional Application No. 64/205,094
- PPA-15: U.S. Provisional Application No. 64/205,101
- PPA-16: U.S. Provisional Application No. 64/205,358
- PPA-17: U.S. Provisional Application No. 64/206,028
- PPA-18: U.S. Provisional Application No. 64/206,175
- PPA-19: U.S. Provisional Application No. 64/209,179
- PPA-20A: U.S. Provisional Application No. 64/209,196
- PPA-20B: U.S. Provisional Application No. 64/209,206
- PPA-20C: U.S. Provisional Application No. 64/209,170
- PPA-20D: U.S. Provisional Application No. 64/209,236
- PPA-FS-A: U.S. Provisional Application No. 64/205,038
- PPA-FS-B: U.S. Provisional Application No. 64/205,050
- PPA-FS-C: U.S. Provisional Application No. 64/205,061
- PPA-FS-D: U.S. Provisional Application No. 64/205,065
- PPA-FS-E: U.S. Provisional Application No. 64/205,075
- PPA-FS-F: U.S. Provisional Application No. 64/205,084
- PPA-FS-G: U.S. Provisional Application No. 64/205,090
- PN-3: U.S. Provisional Application No. 64/209,221
- PN-4: U.S. Provisional Application No. 64/209,213
- PN-6: U.S. Provisional Application No. 64/209,228
- PN-7: U.S. Provisional Application No. 64/209,246
- PN-8A: U.S. Provisional Application No. 64/209,401
- PN-8BC: U.S. Provisional Application No. 64/209,404
- PN-8D: U.S. Provisional Application No. 64/209,407
- PN-8E1: U.S. Provisional Application No. 64/209,409
- PN-8E2: U.S. Provisional Application No. 64/209,410
- PN-9A: U.S. Provisional Application No. 64/210,233
- PN-9B: U.S. Provisional Application No. 64/210,235

In particular this application gives the design detail for adopted picks that the filed applications name in one entry each: the see-through A-pillar and blind-spot kit of 64/209,409 (PN-8E1) entry 4951, the clear floor and canopy panels with through-pass crack check of 64/209,410 (PN-8E2) entry 6180, and the camera-fed display skins for civilian uses of 64/209,404 (PN-8BC) entry 5826. It also uses the prism reflective coatings per surface, multiple-prism checks and coatings in the right places of PN-8A, the through-pass and radar-like health check of 64/206,175 (PPA-18) section 6.8, the eye-like sensing and control layer of 64/206,028 (PPA-17), the small flying work units of 64/209,179 (PPA-19), and the interlocking layers of the pending docket JX-PPA-043. Propulsion is not part of this application. Reference numerals in this application are 11800-12099.

## 2. FIELD
Civilian see-through views past members that block a view (vehicle pillars, frame members of clear floors and canopies, building corners, blinds for wildlife watching and filming), and see-through panels and shells of small civilian craft with a built-in health check.

## 3. BACKGROUND
Two kinds of see-through pillars are known. Passive relays route light around the pillar with mirrors or prisms; they need no power but lose part of the light and work only near a design eye point. Camera and display systems show the hidden scene on an opaque or see-through display, using the driver's eye position; they need power, lag the scene and fall short of bright daylight. Edge-lit crack detection in glass and glazing, transparent drone housings and clear canopies are also known. The known systems use one channel or the other, not a passive relay whose loss is made up exactly by a thin emissive layer.

## 4. SUMMARY
The notes of Nov 26, 2026 proposed using the work to make new jets, planes, drones and other craft that could be see-through, using the prism work together with today's camera systems that show the surroundings. This application covers the civilian pieces the runs kept open: see-through panels, canopies and floors, small see-through drones, camera-and-display skins, and prism or periscope routing around blind spots.

The relay 11810 of coated prisms carries light from the scene around a blocking member 11802 to an exit face 11820 in front of the viewer. A transparent emissive layer 11830 on the exit face adds light. A camera 11840 measures the scene behind the member; a controller 11850 drives each region of the layer to add the share (1 - T) of the scene that the relay of transmission T loses, so relay light plus added light matches the scene. With power off or a fault, the relay still passes T of the scene. The same panels and shells carry a guided-light health check 11900.

## 5. BRIEF DESCRIPTION OF THE DRAWINGS
- FIG. 1: plan view of a vehicle pillar with the coated prism relay, exit face and emissive layer.
- FIG. 2: section of the exit face: relay light, emissive layer, camera and controller.
- FIG. 3: matched brightness versus scene brightness for relay only, display only, and relay with top-up.
- FIG. 4: eye box of the relay and the region filled by the emissive layer as the eye moves.
- FIG. 5: a clear floor or canopy panel with frame members carrying relays, and the guided-light health check.
- FIG. 6: a small civilian craft with a clear shell used as a light guide for its health check.
- FIG. 7: a fixed-viewer corner unit for a building corner or a blind.
- FIG. 8: control flow, including the fail-safe.
- FIG. 9: build chain stages from today's equipment to the most advanced version.
- FIG. 10: making and assembly steps.
- FIG. 11: required tamper-protection assembly (12095-12098) and supplemental part callouts.

## 6. DETAILED DESCRIPTION
Figures are labelled PUBLIC, DERIVED or MODELED (inputs assumed). The relay transmissions 0.582, 0.782 and 0.953 (worst, mid, best) come from the earlier simulation of coated prism routing (Nov 26, 2026) and are MODELED. Nothing has been built. Levels C (today's parts), M (upgraded with the filed coatings, materials and control) and P (the best parts and units) are kept, and every lesser level stays an option.

### 6.1 Parts of the relay with top-up (FIG. 1, FIG. 2)
- 11802 blocking member: a vehicle A-pillar, B-pillar or mirror housing, a frame member of a clear panel, a building corner, or a blind wall.
- 11810 relay: two to twelve prisms or mirrors placed around the member, object side 11812 and image side 11814.
- 11816 coatings: a reflective, partly reflective or anti-reflective coating chosen per prism surface (PN-8A), and coatings in the right places or everywhere.
- 11820 exit face facing the viewer.
- 11830 transparent emissive layer over the exit face: a transparent OLED, transparent micro-LED or edge-lit scattering film, divided into regions 11832.
- 11840 scene camera or cameras on the outside of the member; 11842 viewer-position sensor (a cabin camera, seat position or a stored viewer zone).
- 11844 light sensor at the exit face measuring relay light per region.
- 11850 controller: for each region computes the target scene light S from 11840 and the relay light R from 11844 (or T times S), and sets the layer to S - R, limited at zero and at the layer maximum.
- 11852 fault monitor: on loss of power, camera or layer, leaves the layer dark (transparent) so the passive relay view stays.
- 11854 link to the control layer of PPA-17 and, at level P, to the eye-like sensing.

### 6.2 Top-up runs (FIG. 3)
A relay alone is short by (1 - T) at every brightness. A display alone matches the scene only up to its maximum, 1500 to 5000 nits for the panels of the earlier run, while a daylight sky reaches 5000 to 10000 nits. With top-up the layer supplies only (1 - T) of the scene, so an exact match holds up to S* = Lmax / (1 - T) (DERIVED). MODELED (Lmax of a transparent layer ASSUMED). This first form leaves out the layer's own transmission; the corrected form S* = Lmax / (1 - t_layer x T) with a real transparent layer is given in the Dec 10-11 update below and governs.

The layer emits (1 - T) of the light a display-only pillar would emit: 0.418, 0.218 and 0.047 of it (DERIVED). Above S*, the layer runs at its maximum and the view is relay light plus Lmax, still brighter than relay alone.

### 6.3 Eye box (FIG. 4)
A relay is correct only near its design eye point. For a relay field half-angle a, the eye box at distance D is 2 D tan a (DERIVED). MODELED: a pillar 0.12 m wide at 0.7 m subtends 9.7982 degrees; the eye box is 0.0489 m at 2 degrees, 0.0979 m at 4 degrees and 0.1471 m at 6 degrees (inputs ASSUMED). Outside the eye box the controller uses the viewer-position sensor and drives the layer to show the camera view for the regions the relay no longer fills, and dims the relay contribution it measures at 11844; inside the eye box it only tops up.

### 6.4 Panels and small craft shells with guided-light health check (FIG. 5, FIG. 6)
- 11900 health check: light sources 11902 at one or more panel edges inject light above the critical angle so it is guided in the panel; detectors 11904 at other edges read it; a crack or delamination scatters light out and changes the readings; the controller logs, locates by source and detector pairs, and limits use. At level P the check reports to the through-pass health check of PPA-18.
- 11910 clear floor or canopy panel of polycarbonate, stretched acrylic, glass, index-matched glass-fibre composite, or a transparent ceramic; 11912 frame members, each carrying a small relay 11810 with top-up 11830 so the frame does not block the view.
- 11914 optional interlocking clear layers joined by the lamella pattern of JX-PPA-043.
- 11920 small civilian craft: a clear shell 11922, which is also the light guide of the check; an opaque core 11924 of small cross-section holding battery, controller and camera; arms 11926; a downward camera 11928 for the floor view.
- Critical angles (DERIVED, nominal indices ASSUMED): polycarbonate 39.0883 degrees, acrylic 42.1204, soda-lime glass 41.1395, sapphire 34.4003, ALON 33.9631, spinel 35.5487 degrees. Guided light over 1 m keeps 0.9512, 0.8187 and 0.6065 of its power at absorption 0.05, 0.2 and 0.5 per m (MODELED).

### 6.5 Fixed-viewer corner units (FIG. 7)
- 12000 corner unit for a building corner, a garage exit, a utility box, or a wildlife or film blind: relay 11810 through or around the corner, emissive layer 11830 on the viewer side, camera 11840 on the far side, and stored viewer zones 12002 (a walkway, a driveway lane, the blind seat).
- For a viewer moved d from the design point, at distance D from the unit, with the scene a distance B behind it, the parallax error is atan(d B / (D (D + B))) (DERIVED): 0.3274 degrees for d 0.1 m, D 5 m, B 2 m, and 11.7683 degrees for d 0.5 m, D 2 m, B 10 m (inputs ASSUMED). The controller picks the zone nearest the measured viewer, or uses a multi-view layer with one view per zone.

### 6.6 Control (FIG. 8)
1. Read scene camera, viewer position and exit-face light.
2. If inside the eye box: set each region to S - R. If outside: show the camera view in regions the relay does not fill.
3. If S - R exceeds Lmax: run at Lmax.
4. On any fault or power loss: layer off and transparent; relay view stays.
5. Health check: read the panel detectors each cycle; on change, log, locate and warn.

### 6.7 Build chain (FIG. 9)
Every stage stays selectable.
1. **Stage V0, today's equipment 12090:** a bought 2 to 4 surface periscope or mirror kit around a pillar, or a bought camera and display A-pillar kit; stock polycarbonate panels with edge LEDs and photodiodes.
2. **Stage V1, 12091:** a four-prism relay with per-surface coatings and a transparent OLED layer on the exit face, topped up from a bought camera.
3. **Stage V2, 12092:** eight to twelve surface coated relays, viewer tracking, region control, and relays on the frame members of clear floors and canopies.
4. **Stage V3, 12093 (level M):** the filed coatings and materials, interlocking clear layers, and the control layer of PPA-17 with the health check of PPA-18.
5. **Stage V4, most advanced 12094 (level P):** the prism parts and eye-like sensing, panels and shells made and serviced by the work units of PPA-19, and small craft of PPA-19 with clear shells.

### 6.8 Making and assembly (FIG. 10)
1. Measure the blocking member and the viewer zone; pick relay count, angles and coatings from the runs.
2. Cut, polish and coat prisms or mirrors; mount them in a housing on the member.
3. Laminate the transparent layer to the exit face; fit camera, light sensors and viewer sensor.
4. Calibrate: show a test scene, measure R and S per region, store T per region.
5. For panels: bond edge sources and detectors, record a baseline; for shells, mold the shell and fit the core.
6. Test: brightness match from night to daylight, eye-box walk, fault test (power off), and a crack test on a spare panel.
7. Required tamper protection (FIG. 11): house the relay controller 11850, fault monitor 11852, emissive-layer driver, and control-layer link 11854 inside protected hardware enclosure 12095; encapsulate the control electronics and non-volatile key store inside potting compound 12096; route continuous tamper detector 12097 along the enclosure and potting boundary; wire tamper detector 12097 directly to non-volatile key store and key-erase circuit 12098; and verify before commissioning that any opening, probing, or potting breach triggers 12098 to erase the stored key.

### 6.9 Six tiers (index runs)
Runs/RUNS-F8.json keeps the six standing tiers. Relay: every cost tier picks the 2 to 4 surface plain mirror periscope (0.582 matched share of an 8000 nit scene, ASSUMED scene); the ceiling is the 8 to 12 surface coated relay with a 400 nit top-up layer (full match). Panel: acrylic without a check on cost; the ceiling is acrylic with the edge-light check.

### 6.10 Reference numerals
11802 blocking member; 11810 relay; 11812 object-side prisms; 11814 image-side prisms; 11816 coatings; 11820 exit face; 11830 emissive layer; 11832 regions; 11840 scene camera; 11842 viewer-position sensor; 11844 exit-face light sensor; 11850 controller; 11852 fault monitor; 11854 control-layer link; 11900 health check; 11902 edge sources; 11904 edge detectors; 11910 clear panel; 11912 frame members; 11914 interlocking clear layers; 11920 small craft; 11922 clear shell; 11924 core; 11926 arms; 11928 downward camera; 12000 corner unit; 12002 viewer zones; 12090 to 12094 build chain stages; 12095 protected hardware enclosure; 12096 potting compound; 12097 tamper detector; 12098 non-volatile key store and key-erase circuit.

### 6.11 Results of the Dec 10-11, 2026 runs (real-number update)
The numbers below come from the Dec 10-11, 2026 run folders (DEEP-SIMS-31, REAL-RESULTS-VS-PACKETS with follow-ups FU1-FU7, PUBLIC-20 checks and world-best benchmarks, PRIMARY-SOURCES-5). Where a number here differs from an earlier number in this description, the number here governs. Triples are worst / middle / best unless stated. Nothing here was built or measured.

- **Relay transmission (update to 6.3)** [DERIVED from PUBLISHED coating data, Edmund Optics and Thorlabs; SCHOTT N-BK7 nd 1.51680 confirmed from the primary catalog]: 0.522006 for 4 protected-aluminum mirrors at the 85 % specification floor / 0.885293 for 4 protected-silver mirrors at 97 % / 0.970387 for 2 Porro prisms (4 total internal reflections) with AR faces. TIR prisms with AR faces keep 0.941651 after 8 reflections; uncoated prism faces cost more than the reflections (4 uncoated prisms 0.694437).
- **Daylight-match limit with layer transmission (replaces the S* table of 6.3)** [PUBLISHED, LG 55EW5PG-S transparent OLED, 38 % transmission, 150 / 400 nit at APL 100 / 25 %; DERIVED]: the layer passes only part of the relay light, so S* = Lmax / (1 - t_layer x T). With the LG layer: T 0.582, 192.594 / 513.584 nit; T 0.782, 213.420 / 569.120 nit; T 0.953, 235.161 / 627.097 nit; with the new relay triple, 187.117 / 498.979, 226.044 / 602.783 and 237.623 / 633.66 nit. With a transparent microLED layer of 60 % transmission and 800 nit [PUBLISHED, AUO via OLED-Info 2025]: 1164.83 / 1706.4 / 1914.94 nit. Today's transparent screens fall short of daylight; the relay share carries the view above that limit, and Version B with the parts is the route to a daylight match (system re-check S7). The relay's own modeled edge of 1.718213 times over a plain periscope is unchanged.
- **Camera lag (upgrade)** [DERIVED]: only the top-up share (1 - T) lags. A pedestrian at 5 m appears offset by 3.43775 / 1.71887 / 0.859437 deg at 200 / 100 / 50 ms of lag (UNECE R46 limit below 200 ms), an advantage over camera-only pillars.
- **Clear craft shell mass (correction)** [DERIVED, Makrolon 2405 polycarbonate 1.20 g/cm3 PUBLISHED]: a full 0.5 / 1.0 mm shell adds 47.3131 / 94.6263 % on a 249 g craft (30.2804 to 204.393 % across the Dec 10 cases), so the earlier 5 to 15 % note is not used. Relay window patches (4.73131 % at 0.5 mm) or a 0.5 mm top cap or skirt (11.8283 / 12.2455 %) reach the 10 to 15 % range at 249 g; a 0.5 mm canopy does from 2 kg (11.8125 %); a full 0.5 mm shell does at 10 kg (13.816 %) and 25 kg (10.1797 %).
- **Clear shell stiffness** [DERIVED, Makrolon 2405 modulus 2400 MPa PUBLISHED, buckling knockdown 0.2 ASSUMED]: a 0.5 mm shell holds 20 and 30 m/s gust pressure on 249 g to 10 kg craft; on a 25 kg craft its margin at 30 m/s is 0.815582 and a 1 mm shell gives 3.26233. In a 1 m drop every 0.5 mm shell deflects tens to hundreds of times its thickness, so drop behaviour is a drop-test or nonlinear FE item.
- **World-best comparison** [PUBLISHED]: see-through share of the middle and best relays 0.885293 / 0.970387 against 0.38 (LG transparent OLED) and 0.60 (AUO transparent microLED). Unbuilt; not a measured win.

### 6.12 Firmware, embedded control, non-volatile memory and signed update path
Where an embodiment of this application uses electronic control, sensing or computation (here, for example, the driver of the transparent emissive layer and the light sensors), the control functions may be carried out by firmware on one or more embedded microcontrollers, by a configuration of a field-programmable gate array (FPGA), or by an application-specific integrated circuit (ASIC) with microcode, alone or together with a general-purpose processor.

- Non-volatile memory: firmware images, calibration tables, set points and logs are held in non-volatile memory such as flash, EEPROM, ferroelectric RAM, one-time-programmable memory or mask ROM; a small boot stage held in read-only memory starts first and is not rewritten in the field.
- Signed update path: a new firmware image or FPGA configuration is accepted only after the device checks a cryptographic signature over a hash of the image (for example an ECDSA P-256 or Ed25519 signature over a SHA-256 hash) against a public key held in read-only or one-time-programmable memory; a version counter that only counts up blocks a return to an older, superseded image.
- Rollback and safe mode: the memory holds two image slots (A and B); a new image is written to the idle slot, started on trial and kept only if its self-test passes, and otherwise the device returns to the last image that passed. If a self-test fails, a watchdog timer expires or a reading leaves its set range, the device enters a safe mode that puts its actuators in a defined rest state (emissive layer off while the passive relay keeps working) and keeps logging.
- Diagnostics logging: timestamped records of sensor readings, control decisions, faults, resets, update attempts and their signature results are kept in non-volatile memory in a ring buffer and are read out by the owner over a wired service port or the normal data link.
- Build chain: Stage F0 (today's equipment): off-the-shelf microcontroller or programmable-logic boards using the maker's own secure-boot and signed-update features; Stage F1: a dedicated control board with a secure element, A/B image slots and the logging above; Stage F2: an FPGA or ASIC with the control logic and microcode built in and the boot key fused at manufacture; Stage F3 (most advanced): the same firmware functions run on the computing units of the incorporated applications. Each stage stays selectable and every lower stage remains available.

### 6.13 Required tamper protection (FIG. 11)
Tamper protection is required, not optional, on all important hardware, controllers, electronics, and equipment of this application, including the relay controller 11850, fault monitor 11852, emissive-layer driver, and control-layer link 11854. Each protected unit is housed in enclosure 12095 and encapsulated in potting compound 12096 wrapping the control electronics and non-volatile key store. A continuous tamper detector 12097 (such as a conductive mesh, peel sensor, optical breach sensor, or cover switch) surrounds the protected volume and is wired directly to non-volatile key store and key-erase circuit 12098. Upon any detected opening, drilling, solvent attack, or probing breach, tamper detector 12097 signals key-erase circuit 12098 to zeroize the stored cryptographic key immediately, rendering extracted hardware unusable without authorized re-provisioning.

## 7. ABSTRACT
A relay of coated prisms or mirrors carries light from the scene behind a vehicle pillar, panel frame, building corner or blind wall around it to an exit face. A transparent emissive layer on the exit face adds, region by region, the light the relay loses, from a camera view of the scene, so relay light plus added light matches the scene. The layer emits only the missing share, so it matches brighter scenes than a display alone: for relay transmission 0.782 and a published 400 nit transparent layer passing 38 % of the relay light, up to 569.120 nits (derived). With power off or a fault the layer goes transparent and the relay view remains. Outside the relay eye box the layer shows the camera view. Clear floors, canopies and small civilian craft shells carry edge-guided light with detectors as a built-in damage check. Versions run from bought kits to the parts.

# PROVISIONAL APPLICATION FOR PATENT

**Docket:** JX-PPA-057 (proposed) · **Inventor:** the project, California · **Status:** packet built Dec 11, 2026; not filed, not signed, not sent

## TITLE
Network of inner and outer earth-sensing nodes powered by leftover vibration through switchable snap-through catchers, with damped sensors, counter-pulse surge handling and small stores, for ground motion, tsunami signs, magnetic field, slow ground movement and tree-network signals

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

The self-propelled work units of 64/209,179 (PPA-19) are used here as described there. the application with docket JX-PPA-050 (earth-sheltered computing facility), filed or to be filed, is named as a host (section 6.7). Reference numerals in this application are 12200-12299.

## 2. FIELD
Geophysical and environmental sensing networks: ground motion, sea-floor pressure signs ahead of tsunamis, magnetic field, slow plate and deep ground movement, and signals carried through connected root and tree networks; also low-noise stations for physics measurements.

## 3. BACKGROUND
Seismometer and geophone networks that locate events by arrival times at several stations, sea-floor pressure recorders that flag tsunamis when the pressure residual after removing tides exceeds a threshold (about 30 mm in the North Pacific in public practice), magnetometers, plant and tree electrical-signal sensors, snap-through (bistable) vibration harvesters and self-powered wireless sensors are public and are cited only.

What is not addressed is one network that runs on the leftover vibration of the places where its nodes sit, with a catcher that can be switched between snap-through and linear behavior per vibration band, a counter-pulse that both cleans the sensor signal and sends a surge into a reuse loop or holds it, and inner nodes in buried halls and wells working with outer nodes at the surface, on the sea floor and on trees.

## 4. SUMMARY
Each node 12200 holds a catcher 12210 on leftover vibration, a latch switch 12211 that selects snap-through or linear behavior 12212 per band, a small store 12220, a sensor set 12230, a damping and counter-pulse unit 12236 and a link 12240. Inner nodes 12250 sit in buried halls and wells; outer nodes 12251 sit at the surface, sea-floor nodes 12252 on the bed, and tree nodes 12253 on trunks and roots. A hub 12260 times and locates events from many nodes and keeps running when grid power fails. A surge detector 12271 triggers a counter-pulse that sends a surge to a reuse loop 12270 or holds it.

Two versions are described: a version that works today with bought instruments (section 6.8) and a version with the units (section 6.9). A build chain joins them in stages C0 to C4 (section 6.10, FIG. 7).

## 5. BRIEF DESCRIPTION OF THE DRAWINGS
FIG. 1 is a block diagram of a node.

FIG. 2 shows the catcher with its latch switch in snap-through and linear settings.

FIG. 3 is a section of the ground showing inner, outer, sea-floor and tree nodes and the hub.

FIG. 4 is a block diagram of the counter-pulse and surge path to the reuse loop.

FIG. 5 shows location scatter falling as more stations report.

FIG. 6 is a block diagram of the two versions.

FIG. 7 is a diagram of the build chain, stages C0 to C4.

## 6. DETAILED DESCRIPTION

### 6.1 Node (FIG. 1)
The node 12200 has the catcher 12210, the store 12220 (a small battery or capacitor), the sensor set 12230 and the link 12240 (wired, radio, acoustic under water, or satellite). The sensor set may hold any of a seismometer or geophone 12231, a pressure gauge 12232, a magnetometer 12233, a tilt or strain gauge 12234 and a tree electrode pair 12235.

### 6.2 Catcher and latch switch (FIG. 2)
The catcher 12210 is a beam or plate with a proof mass and a piezoelectric or magnet-and-coil pick-up. The latch switch 12211 sets it to snap between two stable positions, or releases it to act as a linear catcher 12212. Off resonance and across several tones, the snap-through setting gathers 1.4629, 2.3607 and 2.4709 times what a linear catcher gathers (MODELED, worst, mid and best band mixes); at resonance a linear catcher gathers more, so the switch picks the setting per band. Measured as sensor duty supported, the run carried 1.0, 2.3607 and 2.4709 (DERIVED from the same model; the worst value 1.0 is kept as a floor).

### 6.3 Damping and cleaner signals
The unit 12236 sends a counter-pulse that cancels a share of a noise band at the sensor. Cancelling 50, 90 and 99 percent of the band power leaves 0.707107, 0.316228 and 0.1 of the band's rms amplitude (DERIVED).

### 6.4 Surge to the reuse loop (FIG. 4)
When the surge detector 12271 sees a surge in the catcher output or on the node's supply, the same counter-pulse path diverts it into the reuse loop 12270 or holds it in the store. The share returned or held is 0.7, 0.85 and 0.95 (DERIVED from a recapture rule; converter efficiency ASSUMED).

### 6.5 Network and location (FIG. 3, FIG. 5)
The hub 12260 times arrivals at the nodes and fixes the event. Four stations are the minimum for a three-dimensional fix (PUBLISHED practice). With location scatter going as 1/sqrt(N), 16 and 64 stations give 0.5 and 0.25 of the scatter of 4 stations (DERIVED); station spacing and timing set the absolute value (to be measured).

### 6.6 What the network reads
Ground motion from quakes; sea-floor pressure residuals after tides are removed, flagged at a threshold as in public tsunami practice; magnetic field; slow plate and deep ground movement from tilt, strain and long-period motion; and electrical signals carried through connected root and tree networks. The same nodes, set in quiet places, serve as low-noise stations for physics measurements.

### 6.7 Hosts
Inner nodes sit in buried halls of docket JX-PPA-050, where cancelers act first and the leftover vibration powers the sensors and backs up generator starts; in wells, tunnels and basements; outer nodes on piers, buildings, buoys and trees.

### 6.8 Version A, works today with normal equipment
Bought seismometers or geophones, sea-floor pressure recorders, magnetometers, tilt meters and tree electrodes; bought piezoelectric or magnet bistable harvesters with a mechanical stop or magnet that sets the snap-through or linear behavior; small batteries or supercapacitors; ordinary low-power radios, cellular or satellite modems; satellite timing; mounted on existing wells, piers, buildings and trees.

### 6.9 Version B, with the units, for when they are built
The work units of 64/209,179 place, dig in and service the nodes, as described there, and the buried-hall hosts of docket JX-PPA-050 carry the inner nodes. This application adds nothing to the construction of those units.

### 6.10 Build chain (FIG. 7)
Every stage stays selectable as a buyer option, and each lower stage remains available.
1. **Stage C0, 12290, today's equipment:** single bought sensor nodes on mains or solar power with ordinary links.
2. **Stage C1:** nodes powered by leftover vibration through snap-through catchers with stores; latch switch per band.
3. **Stage C2:** counter-pulse damping at each node and surge diversion to the reuse loop.
4. **Stage C3:** inner and outer network with sea-floor and tree nodes, hub timing and location, inner nodes in buried halls.
5. **Stage C4, 12291, most advanced:** Version B of 6.9, nodes placed and serviced by the work units.


### 6.10A Making and assembly sequence (FIG. 1, FIG. 2, FIG. 3, FIG. 4, FIG. 5)
The steps below are the physical making and assembly order of one node 12200 and of the network. They are separate from the build chain of 6.10, which lists development stages; every stage, from stage C0 12290 to stage C4 12291, uses this same order with the parts of 6.8 or 6.9.
1. **Catcher sub-assembly (FIG. 2).** Fix the proof mass to the free end of the beam or plate of the catcher 12210. Bond the piezoelectric pick-up to the beam root, or fix the magnet to the beam and the coil to the node frame across a set air gap. Clamp the beam root in the node frame.
2. **Latch switch.** Mount the latch switch 12211 (a mechanical stop or a switchable magnet) beside the beam so that its first position sets the snap-through behaviour and its second position releases the beam to the linear setting 12212. Check both positions by hand deflection before closing.
3. **Store and surge path (FIG. 4).** Wire the pick-up through a rectifier and charge controller to the store 12220 (battery or capacitor). Fit the surge detector 12271 on the catcher output and on the node supply line, and run the diversion path to the connector of the reuse loop 12270.
4. **Sensor set (FIG. 1).** Mount the sensor set 12230 on the node base plate: the seismometer or geophone 12231 levelled and bolted to the base; the pressure gauge 12232 through a sealed port for sea-floor use; the magnetometer 12233 on a non-magnetic standoff away from the catcher magnet and coil; the tilt or strain gauge 12234 bonded or bolted to the base; for a tree node, the tree electrode pair 12235 on shielded leads.
5. **Damping unit.** Fit the damping and counter-pulse unit 12236 between the catcher output and the sensor mounts, sharing the diversion path of step 3 so that one path serves both counter-pulse and surge diversion.
6. **Link.** Fit the link 12240 (wired port, radio with antenna, acoustic transducer under water, or satellite modem) with its timing receiver, and connect the sensors, the store and the link to the node controller.
7. **Tamper protection (required on this equipment).** Pot the node controller, the store electronics and the link electronics in potting compound inside the sealed housing, and fit a tamper detector (case switch, mesh or light sensor) that erases the stored key of the link 12240 when an opening, drilling or removal attempt is sensed; test the erase path before the housing is closed.
8. **Close and bench test.** Close and seal the housing; leak-test sea-floor housings; bench test catcher output in both latch positions, every sensor reading, the counter-pulse, the surge diversion and the link.
9. **Place the nodes (FIG. 3, FIG. 5).** Place inner nodes 12250 in buried halls 12280, wells, tunnels or basements; outer nodes 12251 on piers, buildings and buoys; sea-floor nodes 12252 on the seabed; tree nodes 12253 with the electrode pair on the trunk. Couple each base to rock, structure or seabed.
10. **Hub and network test.** Install the hub 12260 with its timing reference, join the link 12240 of each node to it, and run a timing and location check with a test source before service.

### 6.11 Runs
The runs (Dec 10, 2026) walked the starting points: the leftover vibration that is only good for sensors, cleaner signals by damping, a counter-pulse that sends a surge to the reuse loop, and the inner and outer network. Labels: PUBLISHED from a public source; MODELED from a model; DERIVED from public relations; ASSUMED inputs chosen for the run. No measured value is rounded.

### 6.12 Public sources
- S1: NOAA National Data Buoy Center, DART description and tsunami detection algorithm pages (15 s sampling, about 30 mm threshold in the North Pacific).
- S2: standard arrival-time location practice (four stations for a three-dimensional fix).

### 6.13 Reference numerals
| Numeral | Part |
|---|---|
| 12200 | node |
| 12210 | catcher |
| 12211 | latch switch |
| 12212 | linear setting |
| 12220 | store |
| 12230 | sensor set |
| 12231 | seismometer or geophone |
| 12232 | pressure gauge |
| 12233 | magnetometer |
| 12234 | tilt or strain gauge |
| 12235 | tree electrode pair |
| 12236 | damping and counter-pulse unit |
| 12240 | link |
| 12250 | inner node |
| 12251 | outer node |
| 12252 | sea-floor node |
| 12253 | tree node |
| 12260 | hub |
| 12270 | reuse loop |
| 12271 | surge detector |
| 12280 | buried hall host |
| 12290 | build chain stage C0 |
| 12291 | build chain stage C4 |

### 6.14 Dual-path arrival-time and phase sensing
The U.S. Provisional Application No. 64/209,401 (PN-8A) describes split paths, including the 0/1 split paths in which the common bit takes the short path. This section applies the long-path / short-path split to the sensing of this network. The drawings of this application do not show it; it is described here in words.

One source, which may be a probe pulse sent by a node 12200 or by the hub 12260, or a natural event, sends one signal into a short branch and a long branch that rejoin at a comparator at the node or at the hub. The comparator measures the arrival-time difference and the phase difference between the short branch and the long branch. A small change in strain, temperature, fluid density (for a sea-floor, well or water path) or ground motion changes the wave speed or the length of one branch differently from the other, so the difference between the branches moves even when the absolute arrival time is hard to read against clock and background noise. The branches may be optical fiber, acoustic paths through the ground or water, or electrical delay paths. Where probe pulses are repeated, spacing them on a golden-ratio schedule (fractional parts of multiples of (1 + sqrt(5)) / 2) keeps the probe train from locking to a periodic noise band or to a standing wave along the path.

Build chain for this section. Stage C0, today's equipment: a bought fiber-optic or acoustic sensing line laid as a short loop and a long loop from one source, read by an ordinary timing board. Stage C1 and C2: the comparison runs at the node, powered by the catcher 12210 and its store 12220. Stage C3: the hub 12260 compares branches across inner, outer, sea-floor and tree nodes. Stage C4: the work units of 64/209,179 place and service the branches with the nodes.

### 6.15 Firmware, embedded control, non-volatile memory and signed update path
Where an embodiment of this application uses electronic control, sensing or computation (here, for example, the detector nodes, the counter-pulse surge path and the dual-branch timing electronics), the control functions may be carried out by firmware on one or more embedded microcontrollers, by a configuration of a field-programmable gate array (FPGA), or by an application-specific integrated circuit (ASIC) with microcode, alone or together with a general-purpose processor.

- Non-volatile memory: firmware images, calibration tables, set points and logs are held in non-volatile memory such as flash, EEPROM, ferroelectric RAM, one-time-programmable memory or mask ROM; a small boot stage held in read-only memory starts first and is not rewritten in the field.
- Signed update path: a new firmware image or FPGA configuration is accepted only after the device checks a cryptographic signature over a hash of the image (for example an ECDSA P-256 or Ed25519 signature over a SHA-256 hash) against a public key held in read-only or one-time-programmable memory; a version counter that only counts up blocks a return to an older, superseded image.
- Rollback and safe mode: the memory holds two image slots (A and B); a new image is written to the idle slot, started on trial and kept only if its self-test passes, and otherwise the device returns to the last image that passed. If a self-test fails, a watchdog timer expires or a reading leaves its set range, the device enters a safe mode that puts its actuators in a defined rest state (surge path in its passive state, nodes logging only) and keeps logging.
- Diagnostics logging: timestamped records of sensor readings, control decisions, faults, resets, update attempts and their signature results are kept in non-volatile memory in a ring buffer and are read out by the owner over a wired service port or the normal data link.
- Build chain: Stage F0 (today's equipment): off-the-shelf microcontroller or programmable-logic boards using the maker's own secure-boot and signed-update features; Stage F1: a dedicated control board with a secure element, A/B image slots and the logging above; Stage F2: an FPGA or ASIC with the control logic and microcode built in and the boot key fused at manufacture; Stage F3 (most advanced): the same firmware functions run on the computing units of the incorporated applications. Each stage stays selectable and every lower stage remains available.

## 7. ABSTRACT
Earth-sensing nodes run on leftover vibration at the places where they sit. Each node has a catcher whose latch switch selects snap-through or linear behavior per vibration band, a small store, damped sensors and a link. A counter-pulse cleans the sensor signal and diverts surges into a reuse loop or holds them. Inner nodes sit in buried halls and wells; outer nodes sit at the surface, on the sea floor and on trees. A hub times and locates events, reading ground motion, sea-floor pressure signs ahead of tsunamis, magnetic field, slow ground movement and tree-network signals, and keeps running when grid power fails. A version works today with bought instruments, and a staged build chain leads to the units.

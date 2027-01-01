# PROVISIONAL APPLICATION FOR PATENT

**Docket:** JX-PPA-063 (proposed, not applied) · **Inventor:** the project, California · **Status:** packet built Dec 11, 2026; not filed, not signed, not sent

## TITLE
Isolated computing unit with a one-way light entry using prism parts and a light gate, so that light enters the unit and does not escape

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

In particular, the reverse prism held in a clear mat, the gate and the PIN catch points of 64/210,233 (PN-9A) are used here as described there; this application adds nothing to their construction. the application with docket JX-PPA-044 (gel-ring LightGate), filed or to be filed, is used for the entry of stage C3 (section 6.9). Reference numerals in this application are 12900-12999.

## 2. FIELD
Computers and controllers kept isolated from networks (air-gapped), and the entry path by which data reaches them as light that can travel inward only, together with enclosures that keep light and other signals from leaving.

## 3. BACKGROUND
One-way data links in which a send-only side has a light emitter and no detector and a receive-only side has a detector and no emitter are public (data diodes), as are optically coupled isolators mounted through shielded barriers, opto-isolators in fiber panels, Faraday optical isolators, and shielded enclosures. These are cited only.

What is not addressed is an isolated unit whose only entry is a light path built from prism parts and a light gate, in which the entering light is bent at set angles, caught, and held or absorbed inside, with a light-trap lining and a C-shaped path so that no light, and no signal carried by light, can leave through the entry, and an enclosure that gives no other way out.

## 4. SUMMARY
An enclosure 12900 holds an isolated computing unit 12910 that has no network radio and no wired link out. Data reaches it only through a light entry 12920: light from a send-only emitter 12930 outside passes a prism part 12921 that bends it at set angles, then a gate 12922 that lets it pass inward only, and reaches a receive-only detector 12923 inside. No emitter inside faces the entry. A light-trap lining 12940 and a C-shaped path 12941 absorb any stray light inside the entry, so it decays with every bounce. The enclosure walls 12950 are opaque and shielded, vents pass through light baffles 12961 that also act as waveguides below cutoff, power enters through a filter 12960 that carries no data, and indicators and displays inside sit under covers 12951.

Two versions are described: a version that works today with bought parts (section 6.7) and a version with the prism parts, gate and units (section 6.8). A build chain joins them in stages C0 to C4 (section 6.9, FIG. 7).

## 5. BRIEF DESCRIPTION OF THE DRAWINGS
FIG. 1 is a section of the enclosure with the isolated unit and the one-way light entry.

FIG. 2 is a detail of the light entry: prism part, gate, C-shaped path and light-trap lining.

FIG. 3 is a block diagram of the one-way rule: emitter only outside, detector only inside.

FIG. 4 is a section of the enclosure wall showing the shield, the vent baffle, the power filter and a shrouded indicator.

FIG. 5 shows a parabolic gatherer and a deformed loop store at the entry.

FIG. 6 is a block diagram of the two versions.

FIG. 7 is a diagram of the build chain, stages C0 to C4.

## 6. DETAILED DESCRIPTION

### 6.1 Enclosure and unit (FIG. 1)
The isolated computing unit 12910 is a computer, controller or storage unit with its radios removed or never fitted and with no cable leaving the enclosure 12900 other than the filtered power feed 12960. The enclosure is light-tight and electrically shielded.

### 6.2 Light entry (FIG. 2)
Light from the send-only emitter 12930 (an LED or laser driven by the outside system) enters at the entry 12920. The prism part 12921 bends the light at set angles toward the gate 12922. The gate passes light inward and blocks the reverse direction; any light scattered back meets the C-shaped path 12941 and the light-trap lining 12940, a dark absorbing surface. The receive-only detector 12923 (a photodiode such as a PIN photodiode) turns the light into data for the unit. The entry holds no emitter, and no part inside the enclosure can drive light out through it.

### 6.3 Decay of stray light in the trap
With a lining of reflectance R, stray light that must make n bounces to reach the entry mouth keeps R to the power n of its power. For R of 0.05, 0.02 and 0.01 (ASSUMED dark linings), three bounces leave 0.000125, 8e-06 and 1e-06, and five bounces leave 3.125e-07, 3.2e-09 and 1e-10 (DERIVED). This is in addition to the gate and to the rule that no emitter inside faces the entry.

### 6.4 One-way rule (FIG. 3)
Outside: emitter only, no detector facing the entry. Inside: detector only, no emitter facing the entry. The rule holds in hardware, not in software.

### 6.5 Enclosure walls, vents, power and indicators (FIG. 4)
Walls 12950 are opaque and shielded. Each vent passes through a baffle tube 12961 that blocks direct light and, being long and narrow, acts as a waveguide below cutoff: a round tube attenuates by about 31.992966 dB per diameter of length far below its cutoff, so a tube 3 diameters long gives about 95.978898 dB and 5 diameters about 159.96483 dB (DERIVED, standard waveguide relation). The power filter 12960 passes power and blocks data on the supply line. Indicators and displays 12951 sit under light-tight covers or face inward only.

### 6.6 Parabolic gatherer and deformed loop store (FIG. 5)
For free-space entry a parabolic reflector 12942 gathers light from the emitter onto the prism part. A diode lining 12943 along the entry passes light one way. In stage C3 a deformed (chaotic) loop 12944 at the entry stores the entering light and releases it inward only, toward the detector.

### 6.7 Version A, works today with normal equipment
A computer or controller with radios removed; a commercial fiber or free-space one-way data link (send-only emitter outside, receive-only detector inside); a commercial Faraday optical isolator and a bought prism or right-angle coupler in the entry; black flocked or anodized light-trap lining; an ordinary shielded, opaque cabinet with honeycomb or tube vent panels and a line filter on the power feed.

### 6.8 Version B, with the prism parts, gate and units, for when they are built
The reverse prism in a clear mat and the gate of 64/210,233 form the entry, with its PIN catch points as the receive-only detector, as described there; the LightGate of docket JX-PPA-044 may form the entry of stage C3; and the computing units of the incorporated applications serve as the isolated unit. This application adds nothing to the construction of those parts.

### 6.9 Build chain (FIG. 7)
Every stage stays selectable as a buyer option, and each lower stage remains available.
1. **Stage C0, 12990, today's equipment:** a radio-free computer in a shielded, opaque cabinet, fed only by a commercial one-way fiber link through a shielded feedthrough.
2. **Stage C1:** a bought prism or coupler and a Faraday isolator in the entry; C-shaped path and light-trap lining; vent baffle tubes and a power filter; shrouded indicators.
3. **Stage C2:** the reverse prism and the gate of 64/210,233 at the entry, with its PIN catch points as the detector; parabolic gatherer for free-space entry.
4. **Stage C3:** the LightGate of JX-PPA-044 at the entry, with a deformed loop store releasing inward only, and diode linings.
5. **Stage C4, 12991, most advanced:** Version B of 6.8 throughout, the isolated unit being one of the computing units.


### 6.9A Making and assembly sequence (FIG. 1, FIG. 2, FIG. 3, FIG. 4, FIG. 5)
The steps below are the physical making and assembly order of the enclosure and its light entry. They are separate from the build chain of 6.9, which lists development stages; every stage, from stage C0 12990 to stage C4 12991, uses this same order with the parts of 6.7 or 6.8.
1. **Walls (FIG. 4).** Build the enclosure 12900 from shielded opaque walls 12950: weld or bolt the panels with conductive gaskets at every seam so that the box is light-tight and electrically continuous. Cut one entry opening, the vent openings and one power entry.
2. **Vents (FIG. 4).** Fit a vent baffle tube 12961 in each vent opening, its length several tube diameters as set out in 6.5, bonded to the wall shield all round.
3. **Power entry (FIG. 4).** Fit the power filter 12960 at the power entry, bonded to the wall, as the only conductor that passes through the wall.
4. **Entry passage (FIG. 2).** Line the entry passage with the light-trap lining 12940 so that it forms the C-shaped path 12941; where used, fit the diode lining 12943 along the entry.
5. **Light entry (FIG. 2, FIG. 5).** Mount the light entry 12920 in the entry opening: the prism part 12921 at its set angles, the gate 12922 behind it oriented to pass light inward only, and the receive-only detector 12923 at the inner end. For free-space entry, fit the parabolic gatherer 12942 ahead of the prism part. For stage C3, fit the deformed loop store 12944 at the entry ahead of the detector.
6. **Unit (FIG. 1).** Remove the radios of the isolated computing unit 12910, or use a unit that never had them. Mount the unit inside the enclosure, connect the detector 12923 to its data input and the output of the power filter 12960 to its power input, and fit no other cable.
7. **Indicators (FIG. 4).** Fit the shrouded indicators 12951 under light-tight covers or facing inward only.
8. **Tamper protection (required on this equipment).** Pot the key store of the isolated computing unit 12910 and the electronics of the detector 12923 in potting compound inside the sealed housing, and fit a tamper detector (case switch, mesh or light sensor) that erases the stored key of the unit when an opening, drilling or removal attempt is sensed; test the erase path before the housing is closed.
9. **Close and fit the outside emitter (FIG. 3).** Close the enclosure. Outside, mount the send-only emitter 12930 aimed at the entry, with no detector facing the entry, so that the one-way rule of 6.4 holds in hardware.
10. **Test.** Dark test for light-tightness; one-way test (drive light from inside toward the entry and confirm that no outside detector sees it); shielding test; vent and power-filter tests (no data passes on the supply line); inward data transfer test.

### 6.10 Runs
The run (Dec 11, 2026) walked the starting point (light would enter and not escape) as a stray-light decay in the trap and as the vent attenuation of the enclosure. Labels: DERIVED from public relations; ASSUMED inputs chosen for the run. No measured value is rounded.

### 6.11 Public sources
- S1: standard waveguide-below-cutoff relation, attenuation about 54.58 divided by the cutoff wavelength in dB per unit length, cutoff wavelength 1.706 times the diameter for a round tube.

### 6.12 Reference numerals
| Numeral | Part |
|---|---|
| 12900 | enclosure |
| 12910 | isolated computing unit |
| 12920 | light entry |
| 12921 | prism part |
| 12922 | gate |
| 12923 | receive-only detector |
| 12930 | send-only emitter outside |
| 12940 | light-trap lining |
| 12941 | C-shaped path |
| 12942 | parabolic gatherer |
| 12943 | diode lining |
| 12944 | deformed loop store |
| 12950 | shielded opaque wall |
| 12951 | shrouded indicator |
| 12960 | power filter |
| 12961 | vent baffle tube |
| 12990 | build chain stage C0 |
| 12991 | build chain stage C4 |

### 6.13 Split-path optical pulse routing and split-reference readout
The U.S. Provisional Application No. 64/209,401 (PN-8A) describes split paths, including the light-only split path of its section 8.5 and the 0/1 split paths in which the common bit takes the short path. This section applies the split-path idea, together with the 3D golden-ratio wave timing, to the light paths that feed and serve the isolated unit. The drawings of this application do not show it; it is described here in words.

Crosstalk-free 3D optical pulse routing. Where several light streams run close together in three dimensions, in the light entry 12920, between prism parts 12921, or in light paths of the units that feed the entry, the pulses of neighbouring streams are spaced in time on a golden-ratio schedule: successive pulse intervals follow the fractional parts of multiples of the golden ratio (1 + sqrt(5)) / 2 = 1.6180339887... (DERIVED constant). Because the golden ratio is irrational, the moments at which pulses of two streams meet do not repeat at a fixed period, so periodic collisions and standing-wave dead spots that build up when streams share a repeating spacing are avoided, and the streams pass close to one another without piling up.

Low-disturbance split-reference readout. Part of the entering light is split off into a reference branch, while the main branch carries the data on to the receive-only detector 12923. The reference branch is read for arrival time or phase and compared with the main branch, so a shift between the two shows a change in the path (alignment, temperature or delay) without placing an extra tap or probe in the main branch. Both branches stay inside the light entry and the enclosure, and no emitter inside faces the entry, so the one-way rule of section 6.4 holds.

Build chain for this section. Stage C0 and C1, today's equipment: bought fiber splitters and directional couplers, delay fibers cut to a set length, and an ordinary photodiode timing board; a bought pulse generator or FPGA sets the golden-ratio schedule. Stage C2 and C3: the prism part and the gate of the entry form the split, and the reference branch is read by the PIN catch points of 64/210,233. Stage C4: the prism parts, gate and computing units route the pulses and read the split.

### 6.14 The deformed loop of the gate
The deformed loop of the gate is a non-circular light path (for example an oval, a C-shape closed by the gate, or a path with one or more bends) that stores entering light and releases it only inward, toward the receive-only detector; it has no release path back toward the entry.

### 6.15 Firmware, embedded control, non-volatile memory and signed update path
Where an embodiment of this application uses electronic control, sensing or computation (here, for example, the receive-only detector readout and the computing unit inside the enclosure), the control functions may be carried out by firmware on one or more embedded microcontrollers, by a configuration of a field-programmable gate array (FPGA), or by an application-specific integrated circuit (ASIC) with microcode, alone or together with a general-purpose processor.

- Non-volatile memory: firmware images, calibration tables, set points and logs are held in non-volatile memory such as flash, EEPROM, ferroelectric RAM, one-time-programmable memory or mask ROM; a small boot stage held in read-only memory starts first and is not rewritten in the field.
- Signed update path: a new firmware image or FPGA configuration is accepted only after the device checks a cryptographic signature over a hash of the image (for example an ECDSA P-256 or Ed25519 signature over a SHA-256 hash) against a public key held in read-only or one-time-programmable memory; a version counter that only counts up blocks a return to an older, superseded image. In the isolated assembly of this application an update reaches the computing unit only inward, through the one-way light entry or by hands-on service with the enclosure opened.
- Rollback and safe mode: the memory holds two image slots (A and B); a new image is written to the idle slot, started on trial and kept only if its self-test passes, and otherwise the device returns to the last image that passed. If a self-test fails, a watchdog timer expires or a reading leaves its set range, the device enters a safe mode that puts its actuators in a defined rest state (detector readout paused) and keeps logging.
- Diagnostics logging: timestamped records of sensor readings, control decisions, faults, resets, update attempts and their signature results are kept in non-volatile memory in a ring buffer and are read out by the owner by hands-on service with the enclosure opened, so that no data path leaves the enclosure.
- Build chain: Stage F0 (today's equipment): off-the-shelf microcontroller or programmable-logic boards using the maker's own secure-boot and signed-update features; Stage F1: a dedicated control board with a secure element, A/B image slots and the logging above; Stage F2: an FPGA or ASIC with the control logic and microcode built in and the boot key fused at manufacture; Stage F3 (most advanced): the same firmware functions run on the computing units of the incorporated applications. Each stage stays selectable and every lower stage remains available.

## 7. ABSTRACT
An isolated computing unit with no network radio and no data cable out sits in a light-tight, shielded enclosure. Data reaches it only as light through a one-way entry: a prism part bends the entering light at set angles, a gate passes it inward only, and a receive-only detector inside turns it into data. No emitter inside faces the entry, and a C-shaped path with a light-trap lining absorbs any light scattered back, so light enters and does not escape. Vents pass through light baffles that also act as waveguides below cutoff, power enters through a filter that carries no data, and indicators are shrouded. A version works today with bought parts, and a staged build chain leads to the prism parts, gate and units.

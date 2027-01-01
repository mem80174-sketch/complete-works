# PROVISIONAL APPLICATION FOR PATENT

**Docket:** JX-PPA-041 (#383) · **Inventor:** the project, California

## TITLE
Hybrid energy store pairing a store that holds more with a store that releases faster, with a pulse-and-peak mode selector, a heat-held split cell option, interlocking layer packaging, and uses across the filed families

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

In particular, the local energy stores, ride-through relation, battery types, honeycomb battery pack, pocket buffer and thermal hold loop of 64/206,028 (PPA-17); the short-range assignment with a battery or capacitor bank of 64/209,179 (PPA-19) and 64/209,236 (PPA-20D); the hydro power store of 64/209,246 (PN-7); the rack and data-center loops of 64/204,991 (PPA-4); and the control layer of 64/205,084 (PPA-FS-F) are used here. Reference numerals in this application are 9700-9799.

## 2. FIELD
Energy storage that combines a high-energy store, such as a battery, with a high-power store, such as a capacitor, and the control and packaging of the pair.

## 3. BACKGROUND
Batteries hold more energy per kilogram; capacitors give and take power faster and last more cycles. Pairing them with power electronics is known. the filed application 64/206,028 already gives the public ride-through relation (one kilogram of lithium-ion cells carries one kilowatt for roughly 8 to 15 minutes, one kilogram of supercapacitors for roughly 10 to 35 seconds), lists supercapacitors and lithium-ion capacitors among store types, and describes a pocket buffer that carries load pulses so the cells deliver a nearly flat current. The filed 64/209,179, 64/209,236 and 64/209,246 name "a battery or capacitor bank" or "small capacitor or battery" as one store or the other.

This application adds: a mode selector set by the run result of when the pair is lighter than either store alone; a high-energy side that may be a sealed split cell held conducting by a host's waste heat; packaging of alternating battery and capacitor cells in interlocking hexagonal layers; and the pair placed in each of the filed families.

## 4. SUMMARY
The notes of Dec 2, 2026 observed that one store holds more energy and the other releases it faster, proposed that a hybrid of the two would be good, and asked that it be added to the full run. The notes of Dec 1, 2026 proposed applying the heat-activated split cells to all of the battery and energy engine work, holding both stores, one of each, or combinations; and the notes of Dec 2, 2026 stated that interlocking layers could contain batteries or other fill.

A hybrid store 9700 has a high-energy store 9710, a fast store 9720, at least one converter 9730 and a controller 9740. The controller measures each load pulse and assigns the load above the average to the fast store only where the run shows the pair is lighter; otherwise the high-energy store runs alone. Every simpler version stays selectable as a buyer option.

## 5. BRIEF DESCRIPTION OF THE DRAWINGS
- FIG. 1: the hybrid store.
- FIG. 2: power split for a pulsed load.
- FIG. 3: mode map from the run.
- FIG. 4: connection options.
- FIG. 5: split cell plus fast store.
- FIG. 6: interlocking hexagonal layer with alternating cells.
- FIG. 7: uses in the filed families.
- FIG. 8: build chain stages.
- FIG. 9: making and assembly steps.
- FIG. 10: required tamper-protection assembly (9795-9798) and supplemental part callouts.

## 6. DETAILED DESCRIPTION
Figures are labelled PUBLIC, DERIVED or SIM (assumed inputs, worst / mid / best). They are not measurements. Nothing has been built.

### 6.1 Parts (FIG. 1)
1. High-energy store 9710: battery cells 9711 (for example lithium iron phosphate, nickel manganese cobalt or sodium-ion, or any type listed in 64/206,028), or a sealed split cell stack 9712 (6.5).
2. Fast store 9720: double-layer capacitor cells 9721 (activated carbon on aluminum foil) or lithium-ion capacitor cells 9722.
3. Converter 9730: a bidirectional DC/DC converter 9731 on the fast store, and optionally a second converter 9732 on the high-energy store.
4. Controller 9740 with a current sensor 9741, a voltage sensor 9742 on each store, a pulse timer 9743 and a mode selector 9744.
5. DC bus 9750 to the load 9751 and the charger or source 9752.
6. Enclosure 9760 with coolant channels 9761.

### 6.2 Power split (FIG. 2)
The load 9751 draws an average power with pulses up to a peak. The controller sets the high-energy store to the average (a nearly flat line 9771) and the fast store to the rest (pulses 9772), and refills the fast store between pulses from the high-energy store or from braking or other returned energy 9773. The fast store is sized to (peak minus average) times pulse length, divided by its usable share of 0.75 (from E = 1/2 C V squared with a half-voltage cut-off, PUBLIC).

### 6.3 Mode map from the run (FIG. 3)
The run walked from where the owner started (battery alone, which stores more) through the pair to capacitor alone (which releases faster), for one hour of 1 kW average load, peak-to-average ratio r from 1 to 100 and pulse length from 0.1 to 600 seconds. Battery energy per kilogram is from 64/206,028 (133.3333 / 191.6667 / 250 Wh/kg); capacitor 2.7778 / 6.25 / 9.7222 Wh/kg; battery C-rate (ASSUMED in this first run) 1 / 2 / 4 per hour, replaced by real cell data in the Dec 10-11 update below; capacitor power (ASSUMED) 5,000 / 10,000 / 15,000 W/kg.

**Run result (SIM).**
- The pair is lightest in 21 / 18 / 14 of 40 cases; the battery alone in 17 / 20 / 26; the capacitor alone in 2 / 2 / 0.
- The pair wins when pulses are 10 seconds or shorter and r is at least 2 / 3 / 5. With 60 and 600 second pulses the battery alone wins.
- At r = 10 and 1 second pulses the pair weighs 0.124 / 0.2345 / 0.46 of battery alone; at r = 100 and 1 second, 0.0364 / 0.058 / 0.106.
- Rule (DERIVED): the battery alone becomes power-limited, and the pair starts to pay, when r times the mission length in hours exceeds the battery's allowed C-rate.

**Mode selector 9744.** The controller reads the pulse timer and the peak-to-average ratio over a moving window and selects: battery-only mode 9781 below the rule; pair mode 9782 when pulses are short and r is above the rule; fast-store-led mode 9783 for very short, very high pulses with little energy. Thresholds are set per product from its cell data.

### 6.4 Connection options (FIG. 4)
- Passive parallel 9791: both stores on the bus with no converter; cheapest; the split follows the stores' internal resistances (in the run, credited with half the peak cut, ASSUMED).
- One converter 9792 on the fast store: the fast store's voltage can swing so its energy is used; full peak cut.
- Two converters 9793: each store on its own converter; full control.

All three stay selectable.

### 6.5 Split cell plus fast store (FIG. 5)
The high-energy store may be a sealed split cell stack 9712: ion-conducting ceramic cells holding their reactants sealed, with no outside air, kept in their conducting range by a host's rejected exhaust heat through a jacket 9713, as described in the provisional application with docket JX-PPA-039. These cells hold energy but change power slowly. The fast store 9720 carries the load above the average, so the cells are sized to the average: cell area 0.5 / 0.3333 / 0.2 / 0.1 of peak sizing at r = 2 / 3 / 5 / 10 (DERIVED). This combines the split cells ("combos") with the hybrid.

### 6.6 Interlocking hexagonal layers (FIG. 6)
Cells are seated in layers 9765 whose cells sit on a hexagonal grid, with battery cells 9711 and capacitor cells 9721 alternating so each battery cell has capacitor neighbors and the bus path between them is short. Each layer has interlocking tabs 9766 on its faces so layers press together and lock without fasteners, for quick assembly of interlocking layers (Dec 2, 2026), with coolant channels 9761 in the walls between cells. (PUBLIC geometry) Round cells on a hexagonal grid fill 0.9068996821171089 of the layer area against 0.7853981633974483 on a square grid, 15.470053837925146 % more. The honeycomb seating itself is in 64/206,028; the alternating battery and capacitor layout and the interlocking layers are added here.

**Locking by crossing lamellae.** The interlocking tabs 9766 may be raised lamellae in at least three orientation sets that cross one another at set angles, for example three sets at 60 degrees or four sets at 45 degrees, received in matching grooves in the face of the adjacent layer, so that the layers lock together and resist sliding relative to each other in every in-plane direction, which tabs running in one direction alone do not. (PUBLIC geometry, MODELED) If each set of ribs resists only the part of a sliding motion at right angles to it, all sets being equally stiff (ASSUMED), then, in units of the resistance of one set, the weakest direction resists 0.0 for one set, 1.0 for two sets at 90 degrees, 1.7320508075688772 for three sets at 60 degrees and 2.414213562373095 for four sets at 45 degrees, and the best direction resists 1.0, 1.414213562373095, 2.0 and 2.613125929752753. Friction, tooth shear and layer bending are not modeled, and nothing has been built or measured.

**Width-switched coolant channels.** A wall of the coolant channels 9761 may move past a shaper that has a smooth zone and a notched zone and is fixed to the enclosure 9760, so that each channel is set to a wide setting giving more coolant flow or to a thin setting giving more contact with the cell walls, and the channels are reset each time the wall passes. The controller 9740 may set the share of wide and thin channels from a sensed temperature or coolant flow. (PUBLIC first-order physics, DERIVED, laminar flow, no entrance effects, no shaper wear) At the same pressure and while the wide channel stays laminar (Reynolds limit in the Dec 10-11 update below), flow goes as the cube of the gap ratio, 1.953125 for a gap ratio of 1.25, 8 for 2, 27 for 3, 64 for 4 and 125 for 5, while the heat-transfer coefficient goes as the inverse of the gap ratio, 0.8, 0.5, 0.3333333333333333, 0.25 and 0.2.

**Cooling by dried air.** The coolant for the channels 9761 may be air or water cooled by a drying and evaporative cooling unit, as follows: a salt liquid takes water out of supply air in a contactor that is cooled while it absorbs; the dried air is cooled by evaporation; and the salt liquid is recharged by heating weak solution, for example with the warm-side loop on the cool face of a thermoelectric skin on the exhaust of a heat-making host, the strong solution being stored for later cooling (as in the applications with dockets JX-PPA-042 and JX-PPA-039).

### 6.7 Uses in the filed families (FIG. 7)
- **Short-range assignment, 64/209,179 and 64/209,236:** where those name "a battery or capacitor bank", the hybrid store 9700 is used, with the mode selector choosing per trip.
- **Hydro power store, 64/209,246:** the "small capacitor or battery" holding hydro power for lights is the pair, the capacitor taking the fast pulses from the generator and the battery holding the night's energy.
- **Computing racks and data centers, 64/206,028 and 64/204,991:** the local energy store 592 and pocket buffer of 64/206,028 use the mode selector of 6.3, so short dips go to capacitors and minutes-long ride-through to cells.
- **Exhaust lanes and hosts, JX-PPA-039:** the split cell plus fast store of 6.5 on store-feed carriers, cleanup units and grid backup generators.

### 6.8 Build chain (FIG. 8)
Every stage stays selectable.
1. **Stage B0, today's equipment 9701:** a bought lithium iron phosphate pack and a bought supercapacitor module in passive parallel on one bus.
2. **Stage B1, 9702:** add one bought bidirectional DC/DC converter on the capacitor module and a current sensor; the controller sets the battery to the average.
3. **Stage B2, 9703:** the mode selector with the pulse timer, and two converters where full control is wanted.
4. **Stage B3, 9704:** alternating battery and capacitor cells in interlocking hexagonal layers with wall coolant.
5. **Stage B4, most advanced 9705:** the sealed split cell held by host waste heat as the high-energy side (6.5), built into the filed families (6.7) under the control layer of 64/205,084.

### 6.8.1 Two versions, and the steps between them
Every form above can be built in two versions: Version A works today with normal, existing equipment, and Version B uses the work units (called spider units) of the filed applications, for when they are built. Each lower version stays selectable; it is not replaced by a higher one.

**Version A: today, with normal equipment.** Bought lithium-ion cells (for example lithium iron phosphate), a bought supercapacitor module, a bought bidirectional DC/DC converter, ordinary current and voltage sensors and a microcontroller; layer frames molded or printed in polymer; bus bars welded or clamped; built, wired, run and serviced by a normal crew of people with ordinary tools.

**Version B: with the spider units.** The work units of 64/209,179 (PPA-19) have an energy system with at least two energy sources, which a control layer reroutes around a failed source; its short-range assignment is a battery or capacitor bank, and a battery or similar buffer takes peaks and restarts. The pair of this application is that short-range store and buffer: the fast store takes the peaks and the high-energy store holds the average, with the mode selector 9744 choosing the pair mode for the peaks of the unit's load. The work units come in a size family from micro to mega, and a larger hive or core unit carries, charges and dispatches smaller units, so the hive may charge the pair of each smaller unit. The additive heads and construction tools of those units build shells, frames, racks and jigs at a site while precision items are bought and installed rather than printed, so the units may print the layer frames 9765 with their hexagonal seats, interlocking tabs 9766 and wall channels 9761, seat the bought cells and press the layers until they lock; the cells, converters, sensors and bus bars are bought. At a network vault of 64/209,246 (PN-7), the small walking spider service unit of that application, which may service the vault, may service the hybrid store that holds hydro power or rides through (6.7), a human service visit remaining an option.

**Steps between Version A and Version B.**
- **Step 1, normal equipment, starting form.** Passive parallel, one converter or two converters (stages B0 to B2, connection options 9791 to 9793 of 6.4, in that order), built and run by people with bought parts (Version A).
- **Step 2, normal equipment with the added options.** The mode selector with its pulse timer, the split cell high-energy side (6.5) where a host's waste heat is present, and the interlocking hexagonal layers with wall coolant (stage B3), still built by people.
- **Step 3, mixed.** Some spider work units are on the site beside a normal crew: units print the layer frames and seat and press the layers, the hive charges the stores, and people buy and fit the cells, converters and controller.
- **Step 4, full spider family (Version B, stage B4).** The hive, the size family and the service unit of the filed applications build, charge and service the stores in the families (6.7).
At every step a part of the filed systems may be used in place of an ordinary part where it fits.

### 6.9 Making and assembly (FIG. 9)
1. Choose cells by role and the mode map; size the fast store to (peak minus average) times pulse length divided by 0.75.
2. Mold or print the layer frames with hexagonal seats, interlocking tabs and wall coolant channels.
3. Seat battery and capacitor cells alternately; weld or clamp the bus bars.
4. Press layers together until the tabs lock; fit end plates and coolant ports.
5. Fit sensors, converters and the controller; load the mode thresholds.
6. Test: capacity, peak power, pulse response, battery current flatness, temperature, and a cycle test, with the selector on and off.
7. Required tamper protection (FIG. 10): house the hybrid energy store controller, power-split electronics, and enclosure (9700, 9730, 9760) inside protected hardware enclosure 9795; encapsulate the control electronics and non-volatile key store inside potting compound 9796; route continuous tamper detector 9797 along the enclosure and potting boundary; wire tamper detector 9797 directly to non-volatile key store and key-erase circuit 9798; and verify before commissioning that any opening, probing, or potting breach triggers 9798 to erase the stored key.

### 6.10 Reference numerals
- 9700: hybrid store
- 9701-9705: build chain stages B0-B4
- 9710: high-energy store
- 9711: battery cells
- 9712: sealed split cell stack
- 9713: exhaust jacket
- 9720: fast store
- 9721: double-layer capacitor cells
- 9722: lithium-ion capacitor cells
- 9730: converter
- 9731: converter on the fast store
- 9732: converter on the high-energy store
- 9740: controller
- 9741: current sensor
- 9742: voltage sensors
- 9743: pulse timer
- 9744: mode selector
- 9750: DC bus
- 9751: load
- 9752: charger or source
- 9760: enclosure
- 9761: coolant channels
- 9765: hexagonal cell layer
- 9766: interlocking tabs
- 9771: high-energy store power
- 9772: fast store pulses
- 9773: returned energy
- 9781: battery-only mode
- 9782: pair mode
- 9783: fast-store-led mode
- 9791: passive parallel
- 9792: one converter
- 9793: two converters
- 9795: protected hardware enclosure (tamper protection)
- 9796: potting compound
- 9797: tamper detector
- 9798: non-volatile key store and key-erase circuit

### 6.11 Results of the Dec 10-11, 2026 runs (real-number update)
The numbers below come from the Dec 10-11, 2026 run folders (DEEP-SIMS-31, REAL-RESULTS-VS-PACKETS with follow-ups FU1-FU7, PUBLIC-20 checks and world-best benchmarks, PRIMARY-SOURCES-5). Where a number here differs from an earlier number in this description, the number here governs. Triples are worst / middle / best unless stated. Nothing here was built or measured.

- **Real cell data (replaces the assumed C-rate and weight-win counts of 6.3)** [PUBLISHED, A123 ANR26650M1-B: 76 g, 2.5 Ah, 3.3 V, 6 mOhm at 1 kHz, 50 A continuous (20C), 120 A for 10 s, 2600 W/kg]: with this cell the battery alone is lightest in 36 of 40 cases, and in passive parallel the capacitor carries 0.64826 to 0.855193 of a 10 s pulse [MODELED]. The main value of the pair moves from weight to heat and life.
- **Heat and life (system re-check S3)** [DERIVED, Wang 2011 fade]: the capacitor cuts battery resistive heat during a 10 s pulse to 0.025447 to 0.144654 of battery alone; a cell 10 K warmer fades 1.514342 times faster; peak shaving alone gives 0.915679 to 1.011438 times life at 25 C.
- **Cell temperature under pulses** [MODELED, Lin et al., IEEE TCST 2013 two-state thermal model of the A123 26650, PUBLISHED parameters]: one 120 A, 10 s pulse warms the core 12.5301 / 33.6067 / 53.9678 K (best / middle / worst resistance). Repeated every 60 s for 1 h, a lone cell would run a mean 63.9659 to 275.505 K hot (outside any operating window), while the pair holds the mean rise to 1.62774 to 39.8529 K. Fade at the pair's mean rise is 1.06988 to 5.2269 times. A measured cell temperature under the real pulse set remains a bench item.
- **Width-switched coolant channels (correction to the cube law of 6.6)** [DERIVED and MODELED, Churchill 1977 all-regime friction adapted to plates]: the cube holds only while the wide channel stays laminar. At gap ratio 5: 123.102 with thin-gap Re near 20, 43.0922 at thin Re 200, 15.7846 with both channels turbulent (Blasius), 33.3962 laminar with entrance effects. Keep thin-gap Re near 20 for the full range.
- **Crossing-lamellae locks (system re-check S9)** [DERIVED]: tab bending governs, as in docket JX-PPA-043: A36 1 x 2 mm tab 20833.3 N/m at first yield, 4 times with a root twice the tip; the margin needs the host load cases.
- **World-best comparison** [PUBLISHED, Maxwell BCAP3000 5,900 W/kg; Skeleton 68 Wh/kg]: the pair is a heat-and-life lever, a different niche from those capacitor records.

### 6.12 Chaotic-path placements picked by the owner
Each placement below is one of the 28 chaotic-path picks the owner made on Dec 10, 2026. It is made by public methods only (stamping, molding, 3D printing, etching, winding or bought parts); any part that would need the making methods is left out of this application. The same placement is listed, with the same text, in docket JX-PPA-053 under the numeral given. The drawings of this application do not show it; it is described here in words.

**Placement CH1-P02 (listed as 11471 in docket JX-PPA-053).** Host: #383 (docket JX-PPA-041). Placement: alternating coolant channels in the interlocking hex store layers. Made by: stamped or molded layers (public methods only).
- Today version: the host built with ordinary parts, the alternating coolant channels in the interlocking hex store layers made by stamped or molded layers.
- Version with the work units: the work units of 64/209,179 place, inspect or service the part.
- Build chain: stage 1 plain one-way path; stage 2 alternating or curved path made by the public method; stage 3 tuned path set by the control layer from sensor readings.
- First-order figures (pointers, not proof): CH1-MIX: 466.7402 / 30.3771 / 3.5969 periods of alternating sections to thin striations 1000 times (DERIVED from MODELED exponents (RUNS-CHAOS C3)).

### 6.13 Firmware, embedded control, non-volatile memory and signed update path
Where an embodiment of this application uses electronic control, sensing or computation (here, for example, the pulse-and-peak selector controller and the cell monitoring), the control functions may be carried out by firmware on one or more embedded microcontrollers, by a configuration of a field-programmable gate array (FPGA), or by an application-specific integrated circuit (ASIC) with microcode, alone or together with a general-purpose processor.

- Non-volatile memory: firmware images, calibration tables, set points and logs are held in non-volatile memory such as flash, EEPROM, ferroelectric RAM, one-time-programmable memory or mask ROM; a small boot stage held in read-only memory starts first and is not rewritten in the field.
- Signed update path: a new firmware image or FPGA configuration is accepted only after the device checks a cryptographic signature over a hash of the image (for example an ECDSA P-256 or Ed25519 signature over a SHA-256 hash) against a public key held in read-only or one-time-programmable memory; a version counter that only counts up blocks a return to an older, superseded image.
- Rollback and safe mode: the memory holds two image slots (A and B); a new image is written to the idle slot, started on trial and kept only if its self-test passes, and otherwise the device returns to the last image that passed. If a self-test fails, a watchdog timer expires or a reading leaves its set range, the device enters a safe mode that puts its actuators in a defined rest state (store contactors opened) and keeps logging.
- Diagnostics logging: timestamped records of sensor readings, control decisions, faults, resets, update attempts and their signature results are kept in non-volatile memory in a ring buffer and are read out by the owner over a wired service port or the normal data link.
- Build chain: Stage F0 (today's equipment): off-the-shelf microcontroller or programmable-logic boards using the maker's own secure-boot and signed-update features; Stage F1: a dedicated control board with a secure element, A/B image slots and the logging above; Stage F2: an FPGA or ASIC with the control logic and microcode built in and the boot key fused at manufacture; Stage F3 (most advanced): the same firmware functions run on the computing units of the incorporated applications. Each stage stays selectable and every lower stage remains available.

### 6.14 Required tamper protection (FIG. 10)
Tamper protection is required, not optional, on all important hardware, controllers, electronics, and equipment of this application, including the hybrid energy store controller, power-split electronics, and enclosure (9700, 9730, 9760). Each protected unit is housed in enclosure 9795 and encapsulated in potting compound 9796 wrapping the control electronics and non-volatile key store. A continuous tamper detector 9797 (such as a conductive mesh, peel sensor, optical breach sensor, or cover switch) surrounds the protected volume and is wired directly to non-volatile key store and key-erase circuit 9798. Upon any detected opening, drilling, solvent attack, or probing breach, tamper detector 9797 signals key-erase circuit 9798 to zeroize the stored cryptographic key immediately, rendering extracted hardware unusable without authorized re-provisioning.

## 7. ABSTRACT
A hybrid energy store pairs a store that holds more, such as a battery or a sealed ceramic split cell kept hot by a host's waste heat, with a store that releases faster, such as a capacitor. A controller measures load pulse length and peak-to-average ratio and uses the pair only where it is lighter than either store alone: when pulses are short and the peak ratio exceeds the battery's allowed rate; otherwise the battery runs alone. The fast store is sized to the peak minus the average times the pulse length. Battery and capacitor cells may alternate on a hexagonal grid in layers that interlock without fasteners. Uses include vehicle short-range stores, hydro power stores for lights, computing racks and exhaust-heat hosts.

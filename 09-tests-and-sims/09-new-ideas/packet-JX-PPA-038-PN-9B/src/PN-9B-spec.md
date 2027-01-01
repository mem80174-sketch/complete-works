# PROVISIONAL APPLICATION FOR PATENT

**Docket:** JX-PPA-038 (PN-9B) · **Inventor:** the project, California

## TITLE
Plug-in memory stick family for stacked memory towers: a memory-slot stick with an interface bridge, an own-protocol plug-in module, and an on-package path, each offered with and without control-layer gating, with tower count and height sized to the slot link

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

The memory towers, including the optical hold-until-change store in a memory tower of 64/205,038 (PPA-FS-A) and the stacked towers of the other applications above, are the towers referred to here. Reference numerals in this application are 9300-9366 and do not reuse numerals of those applications or of the application JX-PPA-037.

## 2. FIELD
Computer memory: plug-in memory modules, memory-slot sticks, expansion-slot memory modules, and the build and test of a family of such modules offered as buyer tiers.

## 3. BACKGROUND
Public computers take memory as plug-in sticks in memory slots (for example DDR5 DIMM and SODIMM slots) or as modules in expansion slots (for example CXL memory modules on a PCIe link in E3.S drive form). Each slot has a link with a bandwidth ceiling and a power budget. the memory, including the optical hold-until-change towers of 64/205,038, was described for a computing package, with towers on a package and packages on a rack tray. Those towers are not in a stick form a buyer can plug into an ordinary computer.

## 4. SUMMARY
This tier is included. requested "Can my things make one tho?" , and chose to keep all three paths: "Test all three in the full run and keep them as tiers" (abc, ; A/B/C stick answer); . For smaller parts noted: "?" (#0785).

The family has three paths, each a buyer tier, each made both with and without the control layer, and every lower tier stays selectable:
- **Path C (C tier 9301):** public DDR5 sticks stay in the host slots and the towers sit on the host package.
- **Path A (M tier 9302):** a memory-slot stick 9310 carries the towers behind an interface bridge 9314 so the stick presents as standard memory to the host.
- **Path B (P tier 9303):** an own-protocol plug-in module 9320 (drive form) or add-in card 9326 carries the towers behind a protocol controller 9322 on an expansion link (for example CXL on PCIe).

On each stick or module the number of towers 9353 and their height 9354 are chosen so that the towers' bandwidth reaches, and does not far exceed, the slot link ceiling 9351. A control layer 9340 gates idle towers and interface parts and reroutes idle and extra energy, in the words .

## 5. BRIEF DESCRIPTION OF THE DRAWINGS
- FIG. 1: the family of tiers C, M and P, each with and without the control layer.
- FIG. 2: path A stick, front view.
- FIG. 3: path A section with the tower height limit.
- FIG. 4: path B module and add-in card.
- FIG. 5: path C, public sticks plus towers on the host package.
- FIG. 6: the control layer gating towers and interface.
- FIG. 7: sizing the towers to the slot link.
- FIG. 8: the build chain from materials to tier.

## 6. DETAILED DESCRIPTION
Figures in this section are first-order model estimates (**sim**) built from public interface figures and the tower model. They are not measurements. Ranges are worst / mid / best. Every part may be made in a first (C), second (M) or third (P) version, and every lesser version stays selectable.

### 6.1 Family and tiers (FIG. 1)
The plug-in memory family 9300 has a C tier 9301, an M tier 9302 and a P tier 9303. Each is made in a with-control-layer and a without-control-layer version 9304. The existing optical package, laptop and edge cut-downs and the M and P package lines are kept 9305. Under the buyer-option rule 9306 every lower tier stays on sale.

### 6.2 Path A: memory-slot stick (FIG. 2, FIG. 3)
**Parts.** The path A stick 9310 has:
1. a module board 9311 (multilayer printed circuit board, high-Tg glass-epoxy laminate, copper planes for power and ground, impedance-controlled traces);
2. an edge connector 9312 with gold-plated fingers in the slot's outline (for example a 288-pin DIMM or 262-pin SODIMM outline) and its key notch;
3. memory towers 9313 of the incorporated applications;
4. an interface bridge 9314 (a memory-interface PHY and bridge) between the towers and the edge connector, so the stick answers the host's memory commands;
5. a register / clock driver 9315 where the slot standard uses one;
6. a power manager 9316 that makes the tower and bridge rails from the slot supply;
7. a configuration store 9317 that tells the host the stick's size and timing;
8. a thermal pad 9307 and a heat spreader 9318 (aluminium or copper) over the towers.

**Height.** The towers, pad and spreader fit under the module height limit 9319 of the slot outline (about 31.25 mm for a DIMM and 30 mm for a SODIMM, public figures). Tower height in this application is a design choice. It is not yet modelled and is set by test.

**Power (sim).** With the towers sized to a DDR5-5600 link (44.8 GB/s), the towers use about 1.24 W (from the tower energy of about 3.47 pJ/bit). Public memory-interface energy is about 4.4, 11.6 and 27.7 pJ/bit (best / mid / worst), giving about 1.58 / 4.16 / 9.93 W in the bridge. A register / clock driver adds about 0.54 W (public figure). The stick then uses about 3.36 / 5.94 / 11.71 W without the control layer, against an observed DIMM operating range up to about 5.9 W (0.57 / 1.01 / 1.99x). With the control layer at a duty of 0.7 the mid case is about 4.32 W (0.73x), and the worst case at a duty of 0.5 is about 6.13 W (1.04x). At a DDR5-8000 link (64 GB/s) the mid case is 1.4x without the control layer, 1.01x at 0.7 and 0.75x at 0.5. Duty values are assumed.

### 6.3 Path B: own-protocol plug-in module and card (FIG. 4)
**Parts.** The path B module 9320 has:
1. a module connector 9321 in a drive-form outline (for example E3.S or E3.L);
2. a protocol controller 9322 that speaks an expansion-link memory protocol (for example CXL on a PCIe 5.0 link) and runs the towers;
3. memory towers 9323;
4. a power stage 9324;
5. a module case 9325 that also spreads heat.

The x16 add-in card variant 9326 carries the same parts on a card with a card edge 9327.

**Power (sim).** Public PCIe 5.0 transceiver energy is about 11.4 pJ/bit. On an x8 link (31.5 GB/s each way) the link uses about 5.75 W with both directions loaded, and towers sized to that link use about 0.87 W. That leaves about 18.4 W for the controller core in a 25 W E3.S slot, and 33.4 W in a 40 W E3.S 2T slot. On an x16 card (63 GB/s) the link and towers use about 13.24 W, leaving about 61.8 W of a 75 W card budget. Controller core power is not public for the controllers checked, so it is set by test. A public CXL memory module of this drive form is rated about 27-31 W in total.

### 6.4 Path C: public sticks plus towers on the package (FIG. 5)
Path C 9330 has a host board 9335 with host memory slots 9334 holding public DDR5 sticks 9333, and a host package 9331 with towers on the host package 9332. This path fits as it is and is the C tier.

### 6.5 Control layer (FIG. 6)
The control layer 9340 has an activity monitor 9341 on the host link 9346. A tower gate 9342 idles towers that are not in use, and an interface gate 9343 idles bridge or link parts that are not in use. A reroute path 9344 for idle and extra energy sends saved power where it is needed. A with / without selector 9345 sets whether the control layer runs, so each path is made and sold in both versions, . The control layer can raise link use toward the ceiling but never above it.

### 6.6 Sizing the towers to the link (FIG. 7)
For each slot, the slot link ceiling 9351 is known: about 44.8 GB/s for DDR5-5600, 64 GB/s for DDR5-8000, 31.5 GB/s for PCIe 5.0 x8 and 63 GB/s for x16. The tower count 9353 and tower height 9354 are chosen so that the chosen tower bandwidth 9352 is the smallest that reaches the ceiling. A larger tower set would add power and height without adding speed. This follows the "?" (#0785)

**Limit.** Every path is capped by its slot link. The family is a capacity and buyer-option family, not a bandwidth family; the on-package towers stay the bandwidth tier.

### 6.7 Build chain (FIG. 8)
The build chain 9360 runs as follows.
1. **Materials 9361:** laminate, copper, gold finger plating, solder and underfill, thermal pad, aluminium or copper spreader, case metal, and the tower materials of the incorporated applications.
2. **Parts 9362:** towers, module boards, interface bridges or protocol controllers, register / clock drivers, power managers or power stages, configuration stores, connectors, spreaders and cases.
3. **Subassemblies 9363:** towers are tested as known-good tower sets of the chosen count and height.
4. **Module assembly 9364**, in this order:
    1. fabricate and inspect the board;
    2. place and reflow the bridge or controller, the power parts and the configuration store;
    3. place and reflow the tested tower set, then underfill;
    4. program the configuration store;
    5. fit the thermal pad and spreader or case, and check the height limit;
    6. for path B, close the case or fit the card bracket.
5. **Test 9365:**
    1. link training with a host;
    2. bandwidth against the link ceiling;
    3. power against the slot budget;
    4. temperature at steady load;
    5. height;
    6. each of these with the control layer on and off.
6. **Tier assignment 9366:** each module is placed in its tier, C, M or P, with or without the control layer.

### 6.8 Connections
- Edge connector 9312 to the bridge 9314: memory data, command, clock and power.
- Bridge 9314 or controller 9322 to the towers 9313 / 9323: board traces.
- Power manager 9316 or power stage 9324: slot supply to the rails.
- Configuration store 9317: to the host on the slot's side band.
- Control layer 9340: runs in the bridge or controller and on the host side.

### 6.9 Reference numerals
- 9300: plug-in memory family
- 9301: C tier (path C)
- 9302: M tier (path A)
- 9303: P tier (path B)
- 9304: with / without control-layer versions
- 9305: kept existing memory lines
- 9306: buyer-option rule
- 9307: thermal pad
- 9310: path A stick
- 9311: module board
- 9312: edge connector
- 9313: memory tower
- 9314: interface bridge (PHY)
- 9315: register / clock driver
- 9316: power manager
- 9317: configuration store
- 9318: heat spreader
- 9319: module height limit
- 9320: path B module
- 9321: module connector
- 9322: protocol controller
- 9323: memory tower (path B)
- 9324: power stage
- 9325: module case
- 9326: x16 add-in card variant
- 9327: card edge
- 9330: path C arrangement
- 9331: host package
- 9332: towers on host package
- 9333: public DDR5 stick
- 9334: host memory slot
- 9335: host board
- 9340: control layer
- 9341: activity monitor
- 9342: tower gate
- 9343: interface gate
- 9344: reroute path for idle and extra energy
- 9345: with / without selector
- 9346: host link
- 9351: slot link ceiling
- 9352: chosen tower bandwidth
- 9353: tower count
- 9354: tower height
- 9360: build chain
- 9361: materials
- 9362: parts
- 9363: subassemblies
- 9364: module assembly
- 9365: test
- 9366: tier assignment

## 7. CLAIMS
1. A plug-in memory module comprising: a module board having a connector configured to plug into a memory slot or an expansion slot of a host computer; one or more stacked memory towers carried on the module board; and an interface circuit between the memory towers and the connector that presents the memory towers to the host computer over the link of the slot; wherein the number of memory towers, the height of the memory towers, or both, are chosen so that the combined bandwidth of the memory towers reaches the bandwidth ceiling of the link of the slot.

2. The plug-in memory module of claim 1, wherein the slot is a memory slot, the connector is a memory-stick edge connector, and the interface circuit is an interface bridge that answers memory commands of the host computer so that the module presents as memory of the slot's standard.

3. The plug-in memory module of claim 1, wherein the slot is an expansion slot, and the interface circuit is a protocol controller that carries an own memory protocol over the expansion link, the module being in a drive form or an add-in card form.

4. The plug-in memory module of claim 1, wherein the memory towers comprise optical hold-until-change storage elements.

5. The plug-in memory module of claim 1, further comprising a control layer that idles memory towers and interface parts that are not in use and reroutes idle and extra energy, and a selector that turns the control layer on or off.

6. The plug-in memory module of claim 2, wherein the memory towers, a heat spreader over the memory towers and a thermal pad between them fit under the module height limit of the memory-stick outline.

7. A memory product family comprising at least two of: (a) a memory-slot stick according to claim 2; (b) an expansion-slot module according to claim 3; and (c) a host arrangement having public memory sticks in its memory slots and stacked memory towers on its host package; wherein the members are offered as buyer tiers, each lower tier remaining selectable.

8. The memory product family of claim 7, wherein each member is offered both with and without a control layer that idles unused memory towers and interface parts.

9. A method of making a plug-in memory module, comprising: making and testing stacked memory towers; choosing the number and height of the memory towers so that their combined bandwidth reaches the bandwidth ceiling of the link of a target slot; mounting an interface circuit and the chosen memory towers on a module board having a connector for the target slot; testing the module for bandwidth against the link ceiling and for power against the slot budget; and assigning the module to a buyer tier.

10. The method of claim 9, wherein the testing is done both with a control layer that idles unused memory towers and interface parts turned on and with it turned off, and the module is assigned to a with-control-layer tier or a without-control-layer tier.

## 8. ABSTRACT
A plug-in memory family carries the stacked memory towers in buyer tiers. A memory-slot stick holds the towers behind an interface bridge. An own-protocol module or card holds them behind a protocol controller on an expansion link. A host arrangement keeps public sticks with towers on the host package. Each is made with and without a control layer that idles unused towers and interface parts and reroutes idle energy. On each module, tower count and height are sized so the towers' bandwidth reaches the slot link ceiling.

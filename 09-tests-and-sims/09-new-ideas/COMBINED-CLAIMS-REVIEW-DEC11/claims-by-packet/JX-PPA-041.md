# JX-PPA-041 - Battery plus capacitor hybrid store with a pulse-and-peak selector rule

Folder: packet-383-hybrid-store  
Phase 3 combined claim set, Fri Dec 11, 2026 (PT). Draft for the review; nothing filed or signed.  
Claims: 14 (independent 2: 1, 12; dependent 12)  
Spec 13 pages + drawings 9 sheets = 22 pages

Build chain in the claims:
- Tier 1, today's equipment: claims 2 (bought LFP pack, bought supercapacitor module, one bidirectional DC/DC converter)
- Tier 2, intermediate upgrades: claims 13 (two converters), 3, 4, 6, 7, 8
- Tier 3, most advanced: claims 14 (sealed split-cell energy side in interlocking hex layers), 5, 9-11

Changed or added in Phase 3: claims 1, 2, 12, 13, 14

## Claims

1. A hybrid energy store, comprising: a high-energy store; a fast store that delivers power faster and holds less energy than the high-energy store; a converter between at least one of the stores and a bus; and a controller having a pulse timer that measures the length of load pulses and a sensor from which a peak-to-average ratio of the load is found, the controller selecting a pair mode, in which the fast store carries the load above the average and the high-energy store carries the average, when the pulse length is below a pulse threshold and the peak-to-average ratio is above a ratio threshold, and otherwise selecting a mode in which the high-energy store carries the load alone; wherein the ratio threshold is set where the peak-to-average ratio times the mission length in hours exceeds an allowed C-rate of the high-energy store.

2. The store of claim 1, wherein, in a first build stage using today's equipment, the high-energy store is a bought lithium iron phosphate pack, the fast store is a bought supercapacitor module, and the converter is one bought bidirectional DC/DC converter on the supercapacitor module, the sensor being a current sensor.

3. The store of claim 1, wherein the controller also selects a fast-store-led mode for pulses shorter than a second threshold whose energy the fast store can carry alone.

4. The store of claim 1, wherein the fast store is sized to the product of the peak minus the average power and the pulse length, divided by the usable share of its stored energy.

5. The store of claim 1, wherein the high-energy store is a sealed split cell stack having ion-conducting ceramic cells that hold their reactants without outside air and are kept in their conducting range by waste heat of a host, and the split cells are sized to the average load.

6. The store of claim 1, wherein battery cells and capacitor cells are seated alternately on a hexagonal grid in layers, the layers having interlocking tabs that lock adjacent layers together without fasteners.

7. The store of claim 6, wherein coolant channels run in the layer walls between the cells.

8. The store of claim 1, wherein passive parallel, one-converter and two-converter connections are each selectable.

9. The store of claim 1, used as the store of a short-range assignment of a vehicle or carrier.

10. The store of claim 1, used as the store that holds power from a hydro generator for lights, the fast store taking generator pulses.

11. The store of claim 1, used as a local energy store of a computing rack, short dips going to the fast store and longer ride-through to the high-energy store.

12. A method of operating a hybrid energy store, comprising: measuring load pulse length and peak-to-average ratio; when the pulse length is below a pulse threshold and the ratio is above a ratio threshold set where the peak-to-average ratio times the mission length in hours exceeds an allowed C-rate of the high-energy store, carrying the average with a high-energy store and the load above the average with a fast store, and refilling the fast store between pulses; and otherwise carrying the load with the high-energy store alone.

13. The store of claim 8, wherein two converters are provided, one between each of the stores and the bus.

14. The store of claim 7, wherein, in a most advanced build stage, the high-energy store is a sealed split cell stack whose ion-conducting ceramic cells hold their reactants without outside air and are kept in their conducting range by waste heat of a host.

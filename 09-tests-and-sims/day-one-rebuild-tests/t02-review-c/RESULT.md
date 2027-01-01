# Control layer and flood, empty and seal enclosures: retest

Drew on 3441 messages and 129 earlier tests. Modeled 79 combinations; 241 are owed.

## What changed from the first pass
- Control layer: added vending metering, the optical spoke clock, gear throttle, regulator, reconfigurable array, brains and observers, traffic signs, monitors, serializer ordering and converter codes. Compared against a per-job power cap and a per-phase controller, and tuned the traffic baseline.
- Enclosures: used a high-cube container, a commercial 1 MW baseline and the weight limit; a standard warehouse with a mezzanine baseline; fins and boiling on housings; two-phase gravity loops; storage, compute and mixed loading.
- Both combined latest designs were modeled for the first time.

## Control layer

### Syldrun coordinating clock, cooling and links: mixed
9.5 percent more work per joule than a per-job power cap and 20.3 percent more than reactive scaling. Against a controller that already learns each phase it is 0.2 percent, about even.
Baseline: Per-job learned power cap (Zeus style) and a per-phase learned controller. Break-even: Controller may use 68 W per GPU against the per-job cap, 1.5 W against the per-phase one. Limits: Synthetic phase timing with real AI activity.

### Vending-machine metering: about even
Serves 99.3 percent of demand against 99.1 percent for rack power capping and 88.3 percent for fixed shares.
Baseline: Rack power capping. Break-even: The store adds little when demand is spread evenly. Limits: One rack of 18 trays.

### Redesigned clock and throttle: about even
An optical spoke trunk with resonant local clocking uses 24.5 W against 24.6 W for resonant clocking and 60 W for a plain clock tree. Learned deskew falls from 20 ps to about 1 ps. Fewer throttle gears cost about 2 percent.
Baseline: Resonant clock distribution. Break-even: Optical trunk helps only if the trunk is a larger share of clock power. Limits: Clock share of chip power is assumed.

### Brains, observers and workers: mixed
Three brains cut missed speed targets from 128 to 66 when splitting the work shortens decisions. More observers add under 0.5 percent.
Baseline: One controller. Break-even: A third brain adds little beyond two. Limits: Decision delay split is assumed; Syldrun itself is not built.

### Traffic control: mixed
At equal energy, delay is 0.18 ticks using recent traffic and 0.14 with a true preview, against 0.20 for tuned adaptive routing. Slow signs beat fixed lights but not plain serve-until-empty switching.
Baseline: Tuned least-loaded routing with priority queues. Break-even: Needs a real preview of arriving work for the larger gain. Limits: Synthetic bursts.

### Serializer and converter control: mixed
Adaptive converter resolution uses 42 percent less converter energy, and shaped codes halve that again. Lane assignment saves 6 to 8 percent. Reordering values costs more than it saves once the order is sent along.
Baseline: Fixed 8-bit converter. Break-even: Shaped codes are known in audio coding; the gain depends on the data. Limits: Real AI data from one model.

### Regulator and reconfigurable array: mixed
A shunt regulator loses 200 W against 89 W for a switching regulator. A reconfigurable array matches standard work stealing.
Baseline: Switching regulator and work stealing. Break-even: Bypass helps only to pause idle flow. Limits: Simple regulator model.

### Combined latest design: mixed
All working features together give 16.5 percent over a per-job cap, 6.6 percent over a per-phase controller, and 1.0 percent over that controller with resonant clocking.
Baseline: Per-phase controller with resonant clocking. Break-even: Controller budget about 8 W per GPU. Limits: Converter and clock shares are assumed.

## Flood, empty and seal enclosures

### Shaped racks: mixed
Hexagons fill 94 percent of a 20 m floor against 92 for squares and use 11 percent less wall than a standard rack shape. Rectangles fitted to the space fill it all. Cells sized to each part match a shared board.
Baseline: Fitted rectangular racks. Break-even: Hexagons win on wall length. Limits: Web and tree supports modeled only as coolant paths.

### Container as rack: mixed
Packing holds 4.7 MW by volume, limited by weight to 2.4 MW, or 3.0 MW with 20 percent lighter hardware. Commercial containers hold about 1 MW. Wall feeds lose 26 W against 54 W.
Baseline: QIT M1 1 MW container; racks filling the same container. Break-even: Beats 1 MW while service and utilities take under 92 percent. Limits: Outside power and cooling plant.

### Room as rack: mixed
In a standard warehouse, two packed levels hold 2.7 times one standard level and 1.3 times a two-level mezzanine. Floor load reaches 3905 kg/m2.
Baseline: Standard rack rows and a two-level mezzanine. Break-even: Needs a floor or structure rated for the load. Limits: Site power limits any real build.

### Submerged housings: mixed
With fins, water gives 0.0115 K/W, oil 0.0252, liquid metal 0.0062, against 0.0126 for a cold plate. Boiling gives about 0.009.
Baseline: GPU cold plate, 0.017 K/W measured. Break-even: Fluid conductivity of 0.85 W/mK with fins. Limits: Seal reliability; water needs sealed housings.

### Data strips on housings: mixed
A 1 cm2 strip pair couples 1.9 pF across 1 mm and 19 pF across 0.1 mm. A conductive fluid absorbs signals within millimeters.
Baseline: Wired or optical links. Break-even: Short gaps only. Limits: Crosstalk in a shared bath.

### Flood, empty and seal: mixed
A 10 L compartment drains in 11 s against 203 s for a whole tank, and 16 sealed compartments limit a leak to 6 percent.
Baseline: Single immersion tank, where servers can also be lifted out without draining. Break-even: Pays while valves and seals cost less than the leak protection is worth. Limits: Valve count and cost.

### Gravity circulation: mixed
A two-phase gravity loop carries 132 kW with no pump, saving about 318 W. A single-phase loop through cold plates rises about 60 K. An inline turbine returns about 5 W. A refillable tank needs 11 m3 per hour.
Baseline: Pumped liquid loop; two-phase thermosyphons are also known. Break-even: Two-phase fluid and a 0.1 m pipe. Limits: Condenser sizing.

### Storage, compute and mixed loading: about even
Storage only holds 3893 PB either way at the weight limit, or 7778 PB if weight is ignored. A half and half mix holds 1.2 MW of compute and 1947 PB.
Baseline: Supermicro ASG-4116S-NU160R storage racks. Break-even: Wins only with lighter hardware per drive. Limits: Drive weight share is assumed.

### Combined latest design: mixed
Packed container, finned water housings, sealed compartments, wall feeds, two-phase gravity loop, heat reuse and the control layer hold 3.0 MW with chips at 49 C and uses 2.3 percent less power than the same compute on the baseline. With oil, chips run at 65 C and it uses 4.1 percent more.
Baseline: 1 MW commercial container with cold plates. Break-even: Needs sealed water housings or a better dielectric fluid. Limits: Outside plant and cost of seals.

## Best combination
Control layer: per-phase learning with lookahead, three brains, adaptive converter resolution and lane assignment. Enclosure: packed container with finned sealed water housings, sealed compartments, wall feeds and a two-phase gravity loop.

## HyperIDs and GEM
HyperID gel computing and GEM were modeled as the shared medium. Their properties are unmeasured, so the model gives the conductivity and power density they would need. Standalone HyperID modules were counted as units in the container.

## Sources
- Container: https://qit.energy/guides/modular-data-center-companies, https://www.xynio.com/container-data-center/
- Cold plate: https://www.storagereview.com/id/review/msi-xpertstation-ws300-thermals-why-a-1300w-gb300-does-not-throttle-on-a-desk, https://www.apaltek.com/liquid-cold-plate-design-calculations/
- GPU power control: https://arxiv.org/html/2208.06102v1
- Resonant clock: https://dl.acm.org/doi/pdf/10.1145/2228360.2228389
- Thermosyphon: https://asmedigitalcollection.asme.org/electronicpackaging/article/146/3/031007/1194615/Characterization-of-a-Rack-Level-Thermosyphon
- Rack, immersion and storage figures as in tests/t02/common/SOURCES.md and tests/t02-review-b/inputs.json

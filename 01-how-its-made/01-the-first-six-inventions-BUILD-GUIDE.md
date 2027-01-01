# Build Guide: The First Six Inventions

## 1. What It Is

This family covers six foundational systems for mobile service, floating platforms, ship hulls, on-site powered computing campuses, orbital solar computing, and shared-utility chip factory parks. They can be built individually for terrestrial or marine use, or combined into an orbital and planetary surface infrastructure chain (Starhitch and Lifehaven, Pykrete-X ice module, lightweight hull, Wellspring water/ISRU unit, Sunreach solar array, and Swiftforge in-situ fabrication). Every part uses standard industrial alloys, composites, or locally sourced water ice.

## 2. Materials

| Subsystem | Commercial / Lowest Cost | Middle / Industrial | Best / Space & Harsh-Duty |
| --- | --- | --- | --- |
| Mobile service vehicle chassis & bay | Structural steel frame, aluminum 6061-T6 panels, LFP battery cells | High-strength low-alloy steel, Al 5083/6061 bay skins, 400 to 700 kWh LFP/Li-ion pack | Cold-worked 304L stainless steel frame, dual-isolated HV bus, armored work bay |
| Floating ice / Pykrete-X module | Local fresh water ice + 14% mass fraction wood pulp/cellulose fiber; HDPE buoyancy cells | Ice + 14% chopped basalt fiber; closed-cell foam-cored cementitious pontoon for warm zones | ISRU lunar/Mars water ice + 14% basalt fiber; aluminized polyimide/Mylar vapor-barrier MLI jacket |
| Lightweight ship / orbital hull | AH36/DH36 laser-welded steel sandwich panels; closed-cell foam-glass void fill | Higher-strength marine steel shell plating + braided basalt-epoxy composite superstructure | Cold-worked 304L stainless steel or Al-Li 2195 pressure shell; foam-glass fireproof bulkheads (cryogenic-to-reentry weld limits: to be set by testing) |
| Solar arrays & docking (Sunreach / Starhitch) | Commercial silicon PV modules on steel/aluminum rack frames | Roll-out thin-film GaAs/Si blankets (~100 to 150 W/kg) on carbon-composite booms | Flight-rated GaAs/Si blankets + IDSS-compliant docking ring with thermal/power umbilicals; concentrator optics (to be set by testing) |
| Water / ISRU & sintering (Wellspring / Swiftforge) | 316L stainless heat exchangers and water tanks; commercial masonry kiln | Rodwell downhole heat exchanger + Sabatier catalytic reactor (Inconel/316L) | Waste-heat-coupled Rodwell + microwave/solar regolith sintering head |

## 3. Parts List (BOM)

| Ref / Subsystem | Key Parts | Specifications / Quantities from Sources |
| --- | --- | --- |
| Mobile Service Vehicle (Spec 01) | Self-propelled long body (10), electric traction drive (12), traction battery (14), cab (16), deployable work bay (20), side bins (22), fold-down floor/ramp (24), drive-inhibit interlock (42), stowage latches (52) | Length 7 m to 14 m; closed width up to 2.59 m; deployed width ~5.69 m; gross mass 5 t to 30 t; battery 100 to 700 kWh (400 to 700 kWh energy variant) |
| Floating Ice / Pykrete-X Module (Spec 02) | Fibre-reinforced ice body, embedded buoyancy cells, passive thermosyphon cooling tubes, warm-zone foam-cored cementitious pontoon, vapor-barrier MLI jacket (space variant) | 14% fiber mass fraction; 20 g/cm2 surface radiation shield target (space ISRU); 10.8 t potable-water transit storm shelter option |
| Lightweight Hull (Spec 03) | Laser-welded steel sandwich panels, higher-strength outer shell plating, composite superstructure blocks, closed-cell foam-glass flood-limiting void blocks | Modular shipyard blocks; dock time ~24 months and pier outfitting ~12 months in large-vessel reference |
| On-Site Powered Compute Campus (Spec 04) | Co-located power island (gas/solar/grid), battery-backed export tie, DC distribution bus, modular compute containers | Curtailable battery-backed grid export tie; DC bus architecture (exact kW/MW rating scales per site) |
| Orbital Solar Compute & Sunreach (Spec 05) | Dawn-dusk orbital solar compute blocks, GaAs/Si solar wings, rechargeable energy return packs, Starhitch IDSS docking ring | ~100 to 150 W/kg solar blanket specific power; batch-job offload from ground data centers |
| Multi-Fab Chip Park & Swiftforge (Spec 06) | Standard modular fab-shell kit, shared specialty-gas island, shared precast utility spine, central water/power plant, sintering heads (space variant) | Shared utilities serve multiple independent fab shells on one industrial park |

## 4. How Each Part Is Made

- **Laser-welded steel sandwich panels:** Cut face sheets and web cores from AH36/DH36 or 304L coil; assemble in a clamping jig; stake-weld through the top face sheet into the internal webs using a fiber laser welder; fill non-structural cavities with cut closed-cell foam-glass blocks.
- **Pykrete-X / fibre-ice modules:** Mix 14% by mass wood pulp, cellulose, or chopped basalt fiber into chilled water; cast in slip-forms or spray-freeze in thin layers around pre-positioned buoyancy cells and passive thermosyphon pipes; wrap space shells in an aluminized polyimide/Mylar vapor barrier to stop vacuum sublimation.
- **Warm-zone pontoons:** Mold closed-cell foam cores with embedded buoyancy cells; cast fiber-reinforced cementitious concrete outer shell around the core; cure and waterproof-seal.
- **Pressure hulls and docking rings:** Machine IDSS-profile capture petals and seal flanges from 304L or Al-Li 2195 forgings; join hull barrels by friction-stir or automated orbital laser welding.
- **Solar booms and fab shells:** Roll-form or filament-wind carbon-composite booms for Sunreach; precast standard concrete utility spine segments and bolt-up structural steel fab-shell modules off-site.

## 5. Step-by-Step Assembly

1. **Mobile service vehicle:** Mount traction drive (12) and LFP battery pack (14) inside the low-floor chassis (10). Install cab (16) and deployable bay frame (20). Fit fold-down ramp (24), side bins (22), and mechanical stowage latches (52). Wire dual independent interlock channels (42) so traction drive cannot engage unless all bay latches and ramp sensors read closed.
2. **Floating ice / pontoon platform:** Position thermosyphon loops and buoyancy cells inside the formwork. Cast or spray-freeze fibre-ice layers to full thickness. For mixed-climate platforms, bolt cold-zone ice modules to warm-zone foam-cored cementitious pontoons using flexible marine couplings.
3. **Lightweight hull:** Erect laser-welded sandwich blocks in dry dock, weld block seams, install closed-cell foam-glass flood-limiting blocks in void compartments, fit composite superstructure blocks, flood dock, and float to outfitting pier for machinery and systems install.
4. **Compute campus & multi-fab park:** Pour precast utility spine and install shared specialty-gas and power islands first. Tie battery-backed DC bus and curtailable grid export switchgear. Crane modular compute pods or standard fab-shell kits onto the pre-plumbed utility taps.
5. **Orbital / surface chain:** Assemble Starhitch docking ring onto habitat/compute core; mount roll-out GaAs/Si solar wings; for surface bases, deploy Wellspring Rodwell/Sabatier unit to harvest local ice and pipe meltwater into Pykrete-X shell molds, routing Swiftforge kiln waste heat into the Rodwell loop.

## 6. How to Test It and What "Working" Looks Like

- **Service vehicle interlock test:** Attempt to engage traction drive with any single bay latch, bin, or ramp open; working means drive-inhibit (42) blocks motion on both independent channels, and the vehicle deploys from <=2.59 m road width to ~5.69 m work width smoothly.
- **Ice module & pontoon test:** Float-test loaded module for buoyancy trim and verify passive thermosyphon heat rejection under ambient load; for space Pykrete-X, vacuum-chamber test sublimation rate with MLI jacket (mass-loss rate: to be set by testing).
- **Lightweight hull test:** Ultrasonic/X-ray inspection of laser stake welds, compartment hydrostatic flood test verifying foam-glass buoyancy retention, and cryogenic-to-1,400 K coupon tensile/fatigue testing for space hull variants (to be set by testing).
- **Power campus & solar array test:** Verify curtailable grid-export transfer under sudden load drop without compute brownout; measure solar wing deployment and W/kg output under solar simulator.
- **ISRU & sintering test:** Run closed-loop Rodwell meltwater extraction and Sabatier conversion; measure sintered brick compressive strength (to be set by testing).

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Proven Near-Term):** Road-legal service vehicle (7 to 14 m, LFP pack); terrestrial AH36 sandwich-panel hull; standard DC compute campus with battery export tie; orbital Starhitch IDSS ring + commercial GaAs/Si Sunreach wing (~100 to 150 W/kg) + 10.8 t potable-water transit storm shelter in 304L/Al-Li hull.
- **Tier 2 (Middle / Hybrid ISRU & Multi-Fab):** Warm-zone cementitious pontoon + cold-zone fibre-ice platform; full shared-utility multi-fab industrial park; lunar/Mars surface base adding Wellspring Rodwell/Sabatier water extraction feeding local ice into 20 g/cm2 Pykrete-X molds + Swiftforge waste-heat-coupled sintering.
- **Tier 3 (Best / Full Research Architecture):** Cryogenic-to-reentry qualified lightweight multi-layer hull (#070) + exotic concentrator Sunreach optics + full autonomous orbital depot and tug fleet (pending material coupon qualification).

## 8. Safety Notes

- **Vehicle interlocks:** Use two independent hardwired interlock channels for drive-inhibit so no single sensor fault allows driving with an open work bay or deployed ramp.
- **High-voltage batteries & DC buses:** Isolate 400 to 700 kWh packs in fire-rated compartments with thermal-runaway venting and manual emergency disconnect.
- **Specialty-gas island (chip park):** Keep toxic/pyrophoric gas cylinders (silane, arsine, phosphine) in blast-vented, scrub-equipped bunkers with continuous gas detection and automatic shutoff valves.
- **Cryogenic & vacuum operations:** Follow ASME BPVC for pressure vessels and NASA-STD-5001B for spacecraft structural margins; never pressurize uninspected laser-welded hulls.

## 9. Source Files in This Repo

- `02-filed/01-self-propelled-mobile-service-and-care-vehicle-with-safety-inter/spec-01.txt`
- `02-filed/02-floating-fibre-reinforced-ice-module-with-buoyancy-cells-and-pas/spec-02.txt`
- `02-filed/03-lightweight-ship-hull-using-welded-sandwich-panels-and-foam-glas/spec-03.txt`
- `02-filed/04-on-site-powered-computing-campus-with-battery-backed-grid-export/spec-04.txt`
- `02-filed/05-orbital-solar-computer-that-takes-batch-jobs-off-ground-data-cen/spec-05.txt`
- `02-filed/06-shared-utility-industrial-park-for-several-chip-factories/spec-06.txt`
- `02-filed/21-parts-lists-and-build-methods-for-the-vehicle-hull-campus-orbita/spec-21.txt`
- `03-unfiled/improved-designs/01-the-first-six-inventions/IMPROVED-DESIGN.md`
- `08-parts/pykrete-move-note.md`
- `10-step4/step4-dayone-2026-12-31/TESTED.csv`

# REDO OF ALL INVENTIONS — smallest part to full system, with the new media — 18 Nov 2026 — PRIVATE

[Chat quote omitted]

Basis marks: W your words, D your drafts, P your pick, A assumption. Anything marked CHOICE becomes yours only on your pick. Counsel decides inventorship.

## 1. The ladder (level 0 smallest to level 7 largest)

| Level | Meaning |
|---|---|
| 0 | Part (a single piece) |
| 1 | Lane (a path pair plus its latch) |
| 2 | Tile (endpoint tile, hub tile) |
| 3 | Column (one memory tower) |
| 4 | Package (processor plus towers, base) |
| 5 | Cooling, power and heat loop |
| 6 | Tray, rack, campus |
| 7 | Enclosure and place (climate, vacuum, water, ground) |

## 2. Media picks per slot (from the media pass, ground ranking)

| Slot | Role | Best by maturity |
|---|---|---|
| TOP-TIM | tower top to lid or plate | today [REDACTED media A]+sic bimodal sphere d3um phi0.6; near [REDACTED media A]+sic bimodal sphere d3um phi0.6 |
| SIDE-WRAP | side-wall wrap carrying heat to the plate | today pgs 100 um; near pgs 100 um |
| BOND-FILL | gap between dies (filled bond, pillars) | today Si3N4 film + Cu pillars 0%; near Si3N4 film + Cu pillars 20%; ceiling diamond-like film + Cu pillars 5% |
| CAVITY | interlayer coolant cavity inside the tower | today water single-phase; near water single-phase; ceiling (heat-first) propane or ammonia boiling, hazard-reviewed |
| LOOP | package cold plate and rack loop | today water; near water |
| STORE | burst or reverse-mode heat store (45 to 120 C) | today naac pure; near naac pure |
| MOVE | thermosyphon, heat pipe or long loop fluid | cold: ammonia at -10 C; warm: water at 40 C; hot: water at 100 C |
| HEATER | cold start and reverse-mode heating | today soywax; near zeolite |
| COVER | covers, blankets, outboard fill, enclosure fill | air: pir; vacuum: mli |
| SURFACE | radiator or solar surface | today whitepaint; near whitepaint |
| SHELL | PPA-2 pontoon or fibre-ice body, PPA-3 voids | today pir; near pir |

Space settings change the ranking (steel store, MLI or pumice cover, OSR surface): see the media doc and place table.

## 3. Chip line, K01 to K32, smallest to largest

Each row: the optimum from the space pass (counts, sizes, shapes, materials, positions; unchanged, reused), plus which media slots touch it. Sim names point to the saved sims; the new media sims are in the media doc.

| ID | Lvl | Part | Codes | Counts tried (optimum in space pass) | Sizes | Shapes | Materials | Positions | Media slots | The words / basis |
|---|---|---|---|---|---|---|---|---|---|---|
| K01 | 0 | HoldGate latch cell | HG LP PF | 1 per lane (receiving end) / 2 per lane (both ends, 'two-way') / k per lane inside the tower / 1 per group of g lanes / 1 per tile (hub) | cell area per latch (not in the drafts: A); energy 0.005 pJ/b (D); hold time = until the value changes | electronic hold-until-change cell is what the sims model; optical latch, photonic SRAM, photoswitchable cell, phase-change cell named, not modelled | silicon (modelled); optical or phase-change materials (named only) | top of stack, along the sides, receiving end, sending end, both ends, hub tile, inside the tower every m layers, per layer | none | selected all placements as versions (16 Nov) and 'more latches, the two-way thingy, all the other skipped options' (17 Nov). Preferred: receiving end plus hub tile (16 Nov). |
| K02 | 0 | TwinPath path pair (short path for the common value, long path for the other) | TP BN FS | 1 pair per lane; pair on the base lane only / inside the tile only / both (continues to the latch) | long-path extra length sets the delay (CONCEPT §6.2); bounces add delay without more length | straight, folded, bounced; flip variant | glass ion-exchange waveguide, silicon nitride, polymer (named) | base lane, inside tile, in the tower layers | none | The 'long path bounces more' (12 Nov) and 'faster-firing light on the short path' (12 Nov) are separate options. |
| K03 | 0 | Path selector / switch | PR NP AN | 1 per layer per colour (prism) / 1 per lane (gate) / none (non-prism steering) | prism split angle and face; TFLN thickness (CONCEPT §11.1) | prism; polarization; movable lens; path length; sound | lithium niobate, silicon nitride, mirror coat, silicon face | in the layer, in the shaft, at the edge, mid-elevator then edges | none | Switch genus 'any switching element' (claim 101) is the words; species are options. |
| K04 | 0 | Modulator and receiver pair | TP LP | 1 per lane | ring or EAM size sets the lane pitch (40/30/20 µm today/near/ceiling) | ring, EAM, Mach-Zehnder (named) | silicon photonics | in the endpoint tile (receive-and-send) | none | Pitch is limited by the tile and the heat limit 1.0 W/mm² (D). |
| K05 | 0 | Light source | LG LS FI | 1 shared comb per tray/rack plus 1 SOA booster per lane; or LED base; gas laser or pure light named | laser W per lane follows the loss budget (8.54 dB, D) | comb, LED, gas laser (named), fibre to the base | III-V comb, GaN LED (Ga import risk), QD laser (named) | off-stack (tray/rack shelf), at the base edge by fibre, in the stack (not preferred) | none | LED costs -18% (Gen-1) and -85% (Gen-2 near) on file. |
| K06 | 0 | Laser gate (change-only light) | LG W1 SC | 1 per lane (SOA) or 1 per group of g lanes (shared) or whole-comb gate when the stack is idle | gate window 32 bits at ~1 ns (D); one window early (claim 21) | SOA, EOM, MEMS shutter, source modulation | SOA, TFLN, MEMS | at the lane, at the comb, at the tray | none | requested for gating driven by the latch (13 Nov). Gate group size is the new count question. |
| K07 | 0 | Shutters and the cycling element (eye-test machine) | SC | 1 cycler per tower / per tile / per package; N lens strengths | not given in the words or drafts | wheel of lenses/filters; MEMS; flip mirrors (A) | glass, MEMS silicon | at the base lane, at the layer, at the edge | none | The words 17 Nov: 'something like eye doctors use... cycles different lenses strengths'. Counts and sizes are a problem for the owner. |
| K08 | 0 | Waveguide | HC TW | shaft: ceil(bits per tower / colours) waveguides; edge: same; 1 lane up to 16,384 bits | shaft pitch 25 µm; edge pitch no tighter than 69.4 µm (D) | straight, serpentine, hollow-core vertical (published art K1) | glass ion-exchange 0.034 dB/cm, SiN, polymer, hollow core | central shaft, edge ring, in the base glass | none | Edge pitch rule from the headline family (CONCEPT §23.14). |
| K09 | 0 | Prism and angles | PR AN | 1 per layer (split) plus 1 transition prism shaft-to-edge | split angle, TIR margin, turn angle | wedge, two-reflection turn | LN, SiN, mirror-coated | in the layer, in the shaft, at the edge | none | Hunch 16 Nov: change angles in places. |
| K10 | 0 | Colour (wavelength) per layer | WD | 16 / 32 / 64 / 128 colours (family uses 16 to 128) | 100 GHz grid; 32 colours per waveguide in §23.14 | per-layer colour tap | comb lines | per layer | none | Known art on per-layer taps (Samsung US9449653B2, D). |
| K11 | 3 | Tower height (layers) | TW SZ | 4 / 8 / 12 / 16 layers (16 is the model); taller = Gen-3 'in-tower latches' | layer 50-100 µm class (A) | stack | DRAM dies, hybrid bond | vertical | TOP-TIM, SIDE-WRAP, BOND-FILL, CAVITY | Taller stacks need re-timing latches inside the tower (s31 item 9). |
| K12 | 3 | Tower column footprint and width | TW SZ SH | 1 to 48 towers; 1 lane to 16,384 bits per tower | 121 mm² column inside a 12.8×11 mm (140.8 mm²) HBM4-class top | square, 4:1 rectangle, golden 1.618, golden², hexagon / honeycomb, egg 2:1 and 1.3:1, nautilus, hollow 4:1 c20, ribbed core | silicon DRAM, glass, ceramic carrier (named) | beside the GPU, on top over a cooling die, around | SIDE-WRAP, CAVITY | The shapes list: alphabet, keyboard, honeycomb, leaf veins, golden ratio, egg and shell, nautilus. |
| K13 | 3 | Hollow core | HC | 0 or 1 core per tower; up to 5 uses at once | bore fraction of the 121 mm² column (A) | core with axial ribs, not pins; oval | glass, ceramic, copper wires/filaments | center of the column; shaft inside | CAVITY | Hollow uses: light shaft, coolant, wires, sensor or store (claims 125-126). |
| K14 | 3 | Heat parts inside the tower | MA SH | TIM 1 layer; side foil 2 sides; microchannels in the top die; interlayer cavities every 4 dies; thermal vias | pins 30% silicon; cavity 150 µm (D) | pin-fin in-line circular, egg micropillars, leaf-vein channels, oval pins | liquid-metal TIM, graphite or diamond foil, cubic BAs, BN or AlN filler, copper, PCM | top, sides, between dies, base | TOP-TIM, SIDE-WRAP, BOND-FILL, CAVITY | Radiation at chip temperature is negligible (0.055 W on 141 mm²). |
| K15 | 2 | Endpoint tile | LP TW | tiles of about 50 mm²; 15% to 50% of the GPU underside | pitch 40 / 30 / 20 µm | square site grid; hex lattice (0% gain on file) | silicon photonic, known-good-tested | under the GPU and under each memory die | BOND-FILL, TOP-TIM | Heat limit 1.0 W/mm² on this layer (D). |
| K16 | 2 | Hub tile (activity signal) | AS LP | 1 per tile group; sends the latch-change count to power and cooling | 0.5 to 2 W per package (D) | small tile | silicon | with the receiving-end latches | none | Rack signal in three levels, full control preferred (16 Nov). |
| K17 | 4 | Base core | PK | glass core B2 (recommended); bridge B0opt; big silicon B1 | panel 510×515 mm; 10-15 cm routes | flat panel | glass, glass-ceramic, ceramic | under the package | BOND-FILL, TOP-TIM | Claim wording 'glass, glass-ceramic or ceramic core' (s31 item 19). |
| K18 | 4 | Package: towers around / on top / sites | PK TW | around 8 / 12 / 16 sites; on top 0 / 4 / 8 / 12 (needs a cooling die) | tower edge 11 mm (12.8 mm other way); GPU die about 800 mm² | tower orientation along the die edge | n/a | around the GPU, over a microfluidic cooling die | TOP-TIM, SIDE-WRAP | 0 towers on top at full GPU power without a cooling die. |
| K19 | 5 | Pump (heat plus electric hybrid) | PU NA | 1 per package / per tray / per rack; 0 to 2 assist pumps | flow set by W per tower | nautilus coolant path; magnetic-bearing or MHD (named) | copper, ceramic, magnetic fluid | at the loop, at the radiator, at the base | LOOP, MOVE | Pump from heat plus regular power (17 Nov). |
| K20 | 5 | Flood gate (gravity valve; gas, liquid, solid, powder) | FG | 1 per loop branch / per tower / none | not given | gravity gate; nautilus bound on file | copper, ceramic; fluids: water, glycol, dielectric, powders | at the manifold, at the tower inlet | LOOP | Words 17 Nov. |
| K21 | 5 | Coolant path, cold plate, manifold | SH NA | 1 loop per package; leaf-vein / Murray manifold; cross-loops | oval pin aspect ladder (D) | leaf vein (pumping 0.744 vs H-tree), H-tree, nautilus | copper, silicon, glass | base cold plate, in-tower channels | LOOP, MOVE | Longer oval pins go in the base cold plate, not in the hollow core (D). |
| K22 | 5 | Heat store, battery, heat reuse | ST HR RS | 0 to N stores; reverse mode (run hot, store the heat) | not given | tallow Earth store, fibre-ice cold store (A9 concept only), PCM pocket | paraffin, metal PCM, water, tallow | at the top piece, at the loop, at the rack | STORE, HEATER | Heat to power at chip temperature is tiny (D). |
| K23 | 5 | Magnets, shielding, spinning parts | MG | 4 uses; shielding layers 0 to 3 | not given | ring, plate | mu-metal, ferrite, copper | around lasers, around pumps | COVER | Words 17 Nov 1:25 to. |
| K24 | 5 | Sound and vibration helpers | SV | 0 or 1 per tower or tray | not given | piezo part (adopted species) | piezo ceramic | at the cold plate, at the tower | COVER | Claims 68, 135, 160. |
| K25 | 5 | Covers, insulation, foil, powders | MA RD | 0 to 3 layers | blanket thickness (A) | blanket, foil, powder fill, shell powder | space foil, aerogel, volcanic glass, crushed shell, graphite foil | outside the tower, outside the enclosure | COVER, SURFACE | Words 16 Nov (afternoon) and 17 Nov. |
| K26 | 5 | Power parts (IVR, bus, outlets) | CC | 800 V DC to 12 V to core; IVR in the base | IVR 5x vertical power density (D) | n/a | GaN or SiC power stages (Ga export risk) | next to the package, in the base | none | Hook-up caps: USB, jack, outlet, dryer outlet at the small end (CONCEPT §28). |
| K27 | 5 | Fan and the freed space | FN | 0 fans; freed volume used for other parts | freed volume (A) | n/a | n/a | where the fan was | COVER, STORE | The words 17 Nov: use that space for other stuff. |
| K28 | 6 | Tray, rack, campus | SZ CC AS | 12 to 24 sites per rack; tray combs plus rack backup laser; CDU | 1 MW rack example | n/a | n/a | rack, tray, campus loop | LOOP | Rack signal levels L1 to L3. |
| K29 | 7 | Radiator and vacuum parts | RD | area per package; variable emissivity; heat pump to a hotter radiator | area from Stefan-Boltzmann | flat panel, two-sided | high-emissivity ceramic, coatings | space-facing | SURFACE, MOVE, COVER | Words 16 Nov 10:43 and. |
| K30 | 7 | Enclosure | CL RD | sealed dry N2, vacuum, hermetic ceramic, immersion (single-phase) | wall load 0.1 MPa class under vacuum | box, sphere (A) | ceramic, metal, glass | at the site | COVER, SHELL | Two-phase immersion conflicts with claim C6 (non-fluorinated). |
| K31 | 1 | Spare lanes and reroute | RR | 0% / 5% / 20% spare lanes (Military 20%) | spare area comes out of the tile | partly-failed tower as a lower tier (A6 pick) | n/a | in the tile and the column | TOP-TIM | Pick A6: adopt as a tier route. |
| K32 | 1 | Special variants (cryo, rad-hard, tamper) | CT RH TM | 1 variant each | not given | n/a | n/a | tile, path | COVER, STORE | Military stays generic and held. |

### What the media pass changes in the chip line

- **K14 heat parts in the tower:** side wrap 50 to 100 um graphite sheet (was 25 um): side conductance 2.0 to 4 to 6 W/K per tower (+31 percent tower heat today, class MA). Top layer liquid metal with SiC filler or a cheap silicone-MgO paste. Cavities: water single-phase near term, propane or ammonia boiling for the ceiling.
- **K13 / K12 cavity and pillars:** 150 um cavity unchanged; water needs passivated walls. Dielectric option (R1233zd single-phase) costs about half the heat (525 W vs 1,123 W per tower).
- **K22 / K27 stores:** sodium acetate in aluminium or graphite foam sized to the gating burst (choice MC5); copper block as the fast cheap store.
- **K23-K25, K30, K32 covers:** PIR or aerogel on the ground; MLI or pumice in vacuum.
- **K01-K10 optics and latches:** no media slot; the chip line optics is unchanged by this pass.

## 4. CPU package, pieces 0 to 8

| Level | Piece | Basis | Media slots | Media pick |
|---|---|---|---|---|
| 0 | Single storage element on one optical lane | CONCEPT 28; the 9:48- 17 Nov single-lane words | none | - |
| 1 | Tested and sorted single tile before bonding | CONCEPT 25 item 1, claim 96 | TOP-TIM | TOP-TIM: today [REDACTED media A]+sic bimodal sphere d3um phi0.6 |
| 2 | Handheld or wearable package, 1 tower | CONCEPT 28 form-factor ladder | COVER, STORE | COVER: air: pir; STORE: today naac pure |
| 3 | Laptop, workstation or edge package, 1/2/4 towers | CONCEPT 28 | TOP-TIM, SIDE-WRAP, COVER, HEATER | TOP-TIM: today [REDACTED media A]+sic bimodal sphere d3um phi0.6; SIDE-WRAP: today pgs 100 um |
| 4 | CPU package v2: processor plus towers with the later pieces (one-window-early gate, 1,080/800/300-bit widths, hybrid pump, heat-driven taller loop, flood gate, shielding) | CONCEPT 26; the 17 Nov 'start a new one too' | LOOP, MOVE, STORE, COVER | LOOP: today water; MOVE: cold: ammonia at -10 C |
| 5 | Fanless all-techniques package: freed fan volume used for pump, heat-to-energy, shutter, cycler, flood gate, insulation | CONCEPT 29; claim 197; the 17 Nov | COVER, STORE, MOVE, HEATER | COVER: air: pir; STORE: today naac pure |
| 6 | Tray or rack package, 12 to 24 sites | CONCEPT 28 | LOOP, MOVE | LOOP: today water; MOVE: cold: ammonia at -10 C |
| 7 | Campus package and vacuum or orbital enclosure | CONCEPT 28 | LOOP, SURFACE, COVER, STORE | LOOP: today water; SURFACE: today whitepaint |
| 8 | Quantum-rack control build (classical or optical side only; no qubit, no error correction, no fridge) | CONCEPT 29, 24.1 item 24 | COVER, STORE | COVER: air: pir; STORE: today naac pure |

Package sizing (unchanged from saved work): towers 1/2/4 up to 48 per package, hollow core 20 or 30 percent (slot-fill 14.1 percent is choice R3), tile ladder, spare-lane area 5 percent C and P, 20 percent M (choice).

## 5. The original six (PPA-1 to PPA-6)

### PPA-1: Starhitch / Lifehaven (self-propelled long-body service and care vehicle)

| Level | Part | Draft basis | Media slots | Media pick |
|---|---|---|---|---|
| 0 | Traction battery cell and pack, 400 to 700 kWh | draft [0018] lithium-ion or iron-phosphate | STORE, LOOP, HEATER, COVER | STORE: today naac pure; LOOP: today water |
| 1 | Stabilisers, lift, drive-inhibit latch, interlock channels | draft [0019]-[0025] | none | - |
| 2 | Deployable work bay or clean care space with expandable walls, ventilated oxygen and fire compartments | draft [0019], [0032] | COVER, HEATER, LOOP | COVER: air: pir; HEATER: today soywax |
| 3 | Body 10 with cab, comms, controller | draft [0018]-[0022] | COVER | COVER: air: pir |
| 4 | Towed body and fleet | draft [0036]-[0038] | none | - |

### PPA-2: Cold-Core / Warmcrete (fibre-ice module, thermosyphons, foam-cored cement pontoon)

| Level | Part | Draft basis | Media slots | Media pick |
|---|---|---|---|---|
| 0 | Fibre-ice material PX-1: fibre 2 to 14 percent (wood pulp, sawdust, paper, basalt, aramid, nanocellulose) in fresh or sea water | draft [0017] | SHELL, STORE | SHELL: today pir; STORE: today naac pure |
| 1 | Closed-cell buoyancy cell (foam glass or polymer foam, 0.5 to 2 m) | draft [0019] | SHELL, COVER | SHELL: today pir; COVER: air: pir |
| 2 | Passive two-phase thermosyphon (ammonia or CO2) with finned condenser | draft [0020] | MOVE | MOVE: cold: ammonia at -10 C |
| 3 | Insulating envelope (about 200 mm PIR or foam glass), wear skin, backup chiller with brine loop | draft [0021] | COVER, LOOP | COVER: air: pir; LOOP: today water |
| 4 | Module 100 (about 50 x 20 x 6 m) and pontoon 200 (foam core, geopolymer or UHPC shell) | draft [0018], [0024] | SHELL, COVER | SHELL: today pir; COVER: air: pir |
| 5 | Combined platform 300 (breakwater, pier, ice road, base) | draft [0025] | SHELL | SHELL: today pir |

### PPA-3: Lightweight hull (laser-welded sandwich panels, HSLA plate, composite, foam-glass flood limiters)

| Level | Part | Draft basis | Media slots | Media pick |
|---|---|---|---|---|
| 0 | Steel face sheets and core, laser welds, HSLA plate | draft [0018]-[0019] | none | - |
| 1 | Foam-glass blocks (cullet-made) in a retaining grid in outboard voids | draft [0021] | COVER, SHELL | COVER: air: pir; SHELL: today pir |
| 2 | Sandwich deck or bulkhead panel; steel-cement-steel panel (UHPC core) | draft [0019], [0024] | SHELL | SHELL: today pir |
| 3 | Composite superstructure with fire barrier | draft [0020] | COVER | COVER: air: pir |
| 4 | Module of 500 to 2,000 t, pre-outfitted block | draft [0025] | none | - |
| 5 | Shipyard material flow (panel factory, composite shop) | draft [0026] | none | - |

### PPA-4: Wellspring (co-located power island and modular compute campus)

| Level | Part | Draft basis | Media slots | Media pick |
|---|---|---|---|---|
| 0 | Battery unit (5 MWh), solid-state transformer, 800 V DC bus | draft [0015], [0017] | STORE, COVER | STORE: today naac pure; COVER: air: pir |
| 1 | Cold plate on every accelerator, sealed liquid loop at 40 to 45 C supply | draft [0019] | LOOP | LOOP: today water |
| 2 | Dry cooler and small adiabatic stage; heat pump lifting 50-55 C return to about 86 C | draft [0019]-[0020] | LOOP, MOVE | LOOP: today water; MOVE: cold: ammonia at -10 C |
| 3 | Thermal store (water tanks or shafts) and heat network | draft [0020] | STORE | STORE: today naac pure |
| 4 | Compute block (about 50 MW, 350 racks) with power skid and cooling skid | draft [0021] | LOOP | LOOP: today water |
| 5 | Power island, tie, controller, campus | draft [0014]-[0018] | none | - |

### PPA-5: Sunreach (orbital solar compute blocks, energy return packs)

| Level | Part | Draft basis | Media slots | Media pick |
|---|---|---|---|---|
| 0 | Solar array cell (80 to 120 W/kg), cold plate | draft [0016]-[0017] | TOP-TIM | TOP-TIM: today [REDACTED media A]+sic bimodal sphere d3um phi0.6 |
| 1 | Pumped liquid loop to deployable two-sided radiator held edge-on to the sun | draft [0016]-[0017] | MOVE, SURFACE, LOOP | MOVE: cold: ammonia at -10 C; SURFACE: today whitepaint |
| 2 | Compute rack in vacuum | draft [0016] | COVER, STORE | COVER: air: pir; STORE: today naac pure |
| 3 | Return pack: battery, heat shield, guided landing | draft [0019] | COVER, STORE, HEATER | COVER: air: pir; STORE: today naac pure |
| 4 | Compute block 10 to 1,000 MW; optical space-to-ground link | draft [0016], [0018] | SURFACE | SURFACE: today whitepaint |

### PPA-6: Swiftforge (multi-fab park, standard shell kit, gas island, precast yard)

| Level | Part | Draft basis | Media slots | Media pick |
|---|---|---|---|---|
| 0 | Precast element, reusable mold; cleanroom ceiling module with fan-filter unit | draft [0014] | SHELL | SHELL: today pir |
| 1 | Sub-fab utility skid (ultrapure water, exhaust, vacuum, chemicals), pre-tested | draft [0014] | LOOP | LOOP: today water |
| 2 | Gas island: air separation, rare-gas and helium recovery, NF3 or WF6 plant | draft [0015] | STORE, MOVE | STORE: today naac pure; MOVE: cold: ammonia at -10 C |
| 3 | Fab building from the standard kit; shared cooling loops and optional thermal storage | draft [0014], [0016] | LOOP, STORE | LOOP: today water; STORE: today naac pure |
| 4 | Park with 4 to 8 pads, power island, tool-staging hall, buffer store | draft [0013], [0016]-[0017] | none | - |

Specific media changes for the six (all options): PPA-2 thermosyphon keeps ammonia or CO2 (works in pipes; the micro-cavity limit does not apply); fibre-ice and foam-glass use the SHELL ranking (PIR or foam glass); PPA-4 loop is water at 40 to 45 C with sodium acetate or copper store for bursts; PPA-5 radiator uses an OSR surface at about 1,100 W/m2 (45 C loop); PPA-6 uses chilled-water and nitrogen media from the manufacturing list.

## 6. Best builds per generation and level (package level, P line, TB/s)

Method: the saved package model (reproduces the saved headline exactly), cooling class swapped for the media-derived class, best of the shapes tried, inlet 30 C. A tower count column shows the package towers that fit. Gen-2.5, Gen-3, Gen-4 are saved projections (A), not proven.

| Set | Saved class | Saved P TB/s | Best class | Best P TB/s | vs saved | Best without toxic or flammable | Its P TB/s | vs saved | Towers | Package kW |
|---|---|---|---|---|---|---|---|---|---|---|
| Gen-1/today | C1 | 110.6 | MA | 147.5 | +33% | MA | 147.5 | +33% | 8 | 5.1 |
| Gen-1/near | C4 | 1,536.0 | MB | 1,574.4 | +3% | MB | 1,574.4 | +3% | 24 | 40.4 |
| Gen-1/ceiling | C5 | 3,293.2 | MC-a | 4,866.0 | +48% | C5 | 3,293.2 | +0% | 24 | 120.0 |
| Gen-2/near | C4 | 6,835.2 | MB | 7,104.0 | +4% | MB | 7,104.0 | +4% | 24 | 57.3 |
| Gen-2/ceiling | C5 | 14,942.2 | MC-a | 22,462.5 | +50% | C5 | 14,942.2 | +0% | 24 | 152.6 |
| Gen-2.5 (A) | C5 | 16,413.7 | MC-a | 24,860.2 | +51% | C5 | 16,413.7 | +0% | 26 | 162.0 |
| Gen-3 low (A) | C6a | 25,948.2 | MC-a | 33,904.6 | +31% | C6a | 25,948.2 | +0% | 28 | 181.3 |
| Gen-3 mid (A) | C6b | 42,497.3 | MC-a | 45,239.0 | +6% | C6b | 42,497.3 | +0% | 34 | 215.3 |
| Gen-3 high (A) | C6b | 57,344.0 | MC-a | 58,752.0 | +2% | C6b | 57,344.0 | +0% | 40 | 247.3 |
| Gen-4 low (A) | C7 | 91,621.4 | C7 | 91,621.4 | +0% | C7 | 91,621.4 | +0% | 44 | 341.6 |
| Gen-4 high (A) | C7 | 118,554.6 | C7 | 118,554.6 | +0% | C7 | 118,554.6 | +0% | 48 | 383.9 |

Reading: the saved classes C5, C6a, C6b and C7 are assumed cavity values, not built from a named fluid. This pass shows that no named safe medium reaches them: only ammonia (toxic) or propane (flammable) boiling in the cavities does (and R1233zd boiling stays below C5). So every 'ceiling' number needs a hazard-reviewed boiling fluid, or it stays a goal. Media raise absolute speed where the heat ceiling was the limit (Gen-2 ceiling, Gen-2.5, Gen-3). At Gen-4 the saved C7 class already sits above every media class (its cavity value is assumed, not built from a named fluid). TB/s per kW is nearly flat across classes: media buy density, not efficiency. Chart 13.

Tier note (honest limit): T1 Edge, T2 Workstation and T3 Datacentre are not heat-limited in any class, so media change their cost and size, not their speed. The T4 Hyperscale-class package family was re-run in full for each class above. The saved 12-cell tier builds were not re-opened one by one.

## 7. Climates, space, and lines C / M / P

Every place keeps C (Commercial), M (Military, generic, held for counsel) and P (Private); the place table is in the full report (section 6). Moon, Mars, Venus (stated not a target), corrosion, dust, deep sea, radiation, shock and cold start are screened (full report section 7). Media per place are in the place packs.

## 8. Added tiers, gens, levels, slots: CHOICES, not adopted

| ID | Choice | Why (source) |
|---|---|---|
| N1 | T2.5 'Rack node' slot between T2 Workstation and T3 Datacentre | largest step on the ladder is T2 to T3 (6.15x Gen-2, 6.0x Gen-1) |
| N2 | T0 micro slot below T1 | from the space pass |
| N3 | Place packs (a medium set per place) | now filled with media: see place packs (choice MC11) |
| N4 | Ultra level above Best | from the space pass |
| N5 | Gen-3a/b/c and Gen-4a/b labels for the saved projections | Gen-3 low/mid/high and Gen-4 low/high were run here as (A) |
| N6 | Per-line endpoint area rule | from the space pass |
| N7 | Tile ladder | from the space pass |
| N8 | Slot-fill hollow core (14.1 percent) | from the space pass |
| N9 | Latch level | from the space pass |
| N10 | Gate level | from the space pass |
| N11 | Spare-lane level | from the space pass |
| N12 | Package edge rule: mixed tower orientation along each die edge | leftover 13.6 percent to 4.6 percent, free |
| MC1 | Media-derived cooling classes: replace the assumed class numbers (top path, side wrap, bond fill, cavity) by values built from named media | media pass choice |
| MC2 | Organic media line: plant- or animal-derived pastes, waxes, fats, esters and fibres as a named family (the 'organic' words) | media pass choice |
| MC3 | Natural-ester (plant oil) dielectric as the cavity or immersion coolant | media pass choice |
| MC4 | Liquid-metal cavity coolant moved by magnetohydrodynamic pumping (the magnet use 2), research grade | media pass choice |
| MC5 | Phase-change pocket or store sized to the gating bursts (reverse mode store) | media pass choice |
| MC6 | Regolith burial and regolith-fill cover for Moon modules | media pass choice |
| MC7 | Particle-damping powder cells and viscoelastic gel mounts for shock and seismic | media pass choice |
| MC8 | Desiccant-sealed dry case rule for corrosion places | media pass choice |
| MC9 | Oil-filled pressure-compensated case for deep sea | media pass choice |
| MC10 | Heat-on-demand cold-start pack (supercooled hydrate or PCM) beside the self-heat path | media pass choice |
| MC11 | Place packs (N3) now backed by a medium per place and role | media pass choice |
| MC12 | Gap-place packs: Moon equator, Moon pole, Mars, Venus-not-a-target, corrosion, dust, deep sea, radiation, shock, cold start | media pass choice |

## 9. Nuclear

Nuclear: kept separate (the  17 Nov pointer; reactor-and-portfolio/). Not redone here. Only the existing pointer note is carried.

<!-- PASS3-BEGIN (keys, locks, clocks; added  18 Nov 2026) -->
## Pass 3 addendum: rotating, key-and-lock and clock parts (K33 to K40)

[Chat quote omitted]

Source of the request: your 18 Nov words (verbatim in `IDEA-PRISM-OPTICAL-STACK.md`). Earlier words tied in: 17 Nov (eye-doctor lens machine, flood gates, pump), 17 Nov (freed fan space). Basis: A for sizes and speeds (published or modeled), CHOICE for every mapping.

| ID | Part | Choices | Count, size, shape, materials (A) | Media slots | Effect and limits |
|---|---|---|---|---|---|
| K33 | Overlap rotor exchanger (pairs, lines, nested rings; rotors at different heights) | KC1 KC10 | 2 to 9 rotors; 30 to 300 mm (heat) or 3 to 10 mm (light only); disc, lobed disc; copper rotor with Invar housing; gap 10 µm; 1 to 100 rpm | COVER LOOP | Add function, not tower watts. Beats a copper bar only at 0.1 to 0.3 m with solid copper pockets (3.6 to 3.8x) |
| K34 | Heat wheel in the freed fan volume (air to air) | KC2 | Ø 0.1 to 0.3 m, depth 0.3 D, 20 to 60 rpm, matrix aluminium or graphite, passage 0.5 mm, 80% open | COVER MOVE | About 350 W per 20 K at 0.3 m for about 3 W fan (model upper limit; plan with ×0.85). Needs gas on both sides: not for vacuum |
| K35 | Gear or planetary coolant pump with remontoire-style buffer | KC3 | Ø 10 to 20 mm, 8 teeth, 10,000 to 30,000 rpm, gap 3 to 10 µm, steel or ceramic; planetary only on meshable (even) rings | LOOP MOVE | Meets one tower's flow (43 mL/s water) at 0.6 to 0.8 total efficiency; sets the pump-power cap |
| K36 | Disc-detainer aperture stack as slow burst gate and cycler step (detent wheel, cam schedule) | KC4 KC6 | 2 to 8 discs, Ø 10 to 100 mm, 3 to 24 apertures, 100 to 1e5 rpm | COVER | Windows 45 ns to ms, up to 0.8 M per second; routing and setup, never per-bit |
| K37 | Balance-wheel or MEMS slow reference | KC5 | Balance wheel Ø 5 to 20 mm, 2 to 8 Hz; MEMS beam 1 kHz to 10 MHz | COVER | Gravity-independent slow beat; electronics multiply it; cannot be the core clock (P4) |
| K38 | Counter-rotating pairs with magnetic-gear coupling | KC7 KC8 | Even count only; torque density 50 to 150 kN·m/m³ with 10% of volume engaged | COVER STORE | Zero net angular momentum (space, shock); contactless power pass |
| K39 | Contactless bearing set (gas, magnetic or flexure) | KC9 | Per rotating part; life 1e12 to 1e13 revolutions | COVER | Needed for kilo-rpm over years; rubbing parts last about 13 to 127 rpm-years |
| K40 | Rotary joint and heat wheel between loops for orbit and Moon | KC11 | Radiator rotary joint (art: solar array drive); liquid or solid-pocket carrier in vacuum | SURFACE MOVE | Existing art; dry film or contactless bearings; dust seals on the Moon |

### Where they attach (smallest to largest)

| Level | Piece | Rotary parts that could attach (CHOICES) |
|---|---|---|
| Chip line | K07 shutters and cycler; K19 pumps; K20 flood gates; K21 heat movers; K22 store; K23 magnets; K27 heat exchange; K29 radiator | K36, K35, K36, K33, K34, K38, K34, K40 |
| CPU package 3 to 4 | Laptop, workstation, one to four towers | K37 slow reference (sets pump and shutter schedule); K35 pump only if a loop is used |
| CPU package 5 | Fanless all-techniques package (freed fan volume) | K34 heat wheel (gas side), K35 pump, K36 cycler gate (W247) |
| CPU package 6 to 7 | Tray, rack, campus, vacuum or orbital enclosure | K35, K39; in vacuum K40 instead of K34 |
| CPU package 8 | Quantum-rack control build (classical side only) | K37 only as a slow reference; no mechanical part touches qubits |
| PPA-1 | Starhitch / Lifehaven vehicle | K35 for care-bay coolant and thermal loops |
| PPA-2 | Cold-Core / Warmcrete | K35 for thermosyphon assist (optional) |
| PPA-5 | Space radiator and thermal parts | K40 rotary joint, K38 counter-rotating pairs, K39 |

### Places where the rotary parts can run

| Place | g (m/s²) | Heat wheel | Pendulum | Bearing rule | Gap shift, Invar housing (µm) |
|---|---|---|---|---|---|
| Baseline data centre (temperate, chiller to 30 | 9.81 | yes | yes; balance wheel works | any; sealed dry case | 0.5 |
| Hot desert (dry, little water) | 9.81 | yes | yes; balance wheel works | sealed case, filtered | 1.1 |
| Hot desert with evaporative water | 9.81 | yes | yes; balance wheel works | sealed case, filtered | 0.9 |
| Hot humid / tropical | 9.81 | yes | yes; balance wheel works | any; sealed dry case | 0.4 |
| Temperate | 9.81 | yes | yes; balance wheel works | any; sealed dry case | 1.0 |
| Cold / arctic | 9.81 | yes | yes; balance wheel works | any; sealed dry case | 1.5 |
| High altitude 3,000 m | 9.78 | yes | yes; balance wheel works | sealed case, filtered | 1.0 |
| Underground, dry rock | 9.81 | yes | yes; balance wheel works | sealed case, filtered | 0.2 |
| Underground with fjord or aquifer water | 9.81 | yes | yes; balance wheel works | any; sealed dry case | 0.2 |
| Underwater, seawater subsea module | 9.81 | inside sealed case only | yes; balance wheel works | any; sealed dry case | 0.2 |
| Underwater, deep lake | 9.81 | inside sealed case only | yes; balance wheel works | any; sealed dry case | 0.1 |
| Space / orbit (radiator only, vacuum) | 0.0 | no (vacuum): liquid or solid carrier | no; balance wheel works | dry film (MoS2) or contactless | 5.7 |
| Vacuum enclosure on Earth | 9.81 | no (vacuum): liquid or solid carrier | yes; balance wheel works | dry film (MoS2) or contactless | 5.7 |
| Pools, lakes, rivers (open water, non-subsea) | 9.81 | yes | yes; balance wheel works | any; sealed dry case | 0.6 |
| Moon surface, equator (day and night, about 29 | 1.62 | no (vacuum): liquid or solid carrier | weak (0.16 m per second); balance wheel works | dry film (MoS2) or contactless | 6.3 |
| Moon pole, sunlit ridge and permanently shadow | 1.62 | no (vacuum): liquid or solid carrier | weak (0.16 m per second); balance wheel works | dry film (MoS2) or contactless | 4.4 |
| Mars surface (thin carbon-dioxide air, dust st | 3.71 | yes | short (0.38 m); balance wheel works | sealed case, filtered | 3.0 |
| Venus surface (737 K, 92 bar) - stated honestl | 8.87 | yes | yes; balance wheel works | any; sealed dry case | 0.2 |

### Tiers, generations and media after the fold-in

Only the pump-efficiency sensitivity touches the earlier results (TB/s, pump efficiency 0.25 against the 10 W hydraulic cap):

| Gen and tier | Cooling class | Shape | Base TB/s | At pump eff 0.25 | Change |
|---|---|---|---|---|---|
| Gen-1/near | MB-d | square | 614 | 576 | -6% |
| Gen-1/near | MB | square | 1267 | 1037 | -18% |
| Gen-1/near | MB-d | hollow | 922 | 883 | -4% |
| Gen-1/near | MB | hollow | 1574 | 1344 | -15% |
| Gen-2/near | MB-d | square | 2688 | 2573 | -4% |
| Gen-2/near | MB | square | 5760 | 4723 | -18% |
| Gen-2/near | MB-d | hollow | 4070 | 3917 | -4% |
| Gen-2/near | MB | hollow | 7104 | 6067 | -15% |

Everything else (MA, MA-lite, C4, C5, MC classes, Gen-2.5 to Gen-4, tiers T1 to T3, all place results) is unchanged because those classes do not use the pump-limited water cavity or sit under a different cap. The base numbers stay as reported; the sensitivity is disclosed. Place results were not rerun: only near-tier water-cavity places are affected, by at most 18 percent.

<!-- PASS3-END -->

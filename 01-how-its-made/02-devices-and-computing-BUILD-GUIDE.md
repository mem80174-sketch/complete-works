# Build Guide: Devices and Computing

## 1. What It Is

This family covers 45 computing hardware inventions spanning optical and electrical memory (HoldGate, TwinPath, LightGate), multi-lane signal routing (cone intake, H-tree superlink, overflow lanes, sandwiched lanes with Collatz folding), rack-edge energy/signal storage, multi-chamber Super Cable and Superunit, 3D stacked Crystal Unit and plug-in memory sticks, liquid-cooled thin-fin blocks, chaos cooling paths, gel computing (HyperID and GEM), air-gap computing, four-mode shared-memory compute, tamper-protected potted cores, and zero-drift residual-carry tensor engines. They can be built as COTS copper/silicon prototypes today or upgraded to silicon-photonics and boron-arsenide (BAs) thermal substrates as those materials are qualified.

## 2. Materials

| Subsystem | Commercial / Lowest Cost | Middle / Industrial | Best / High-Density & Optical |
| --- | --- | --- | --- |
| Compute dies & logic | Commercial CMOS ASIC/FPGA (TSMC/Intel/GF nodes) | Silicon-photonics (SiPh) interposer + CMOS logic chiplets + HBM3E/HBM4 stacks | Co-packaged SiPh optical switch fabric + residual-carry tensor tiles + molded uniform qubit cavities (to be set by testing) |
| Thermal & cooling | Copper C11000 skived thin-fin cold plates; deionized water/glycol or dielectric mineral oil | CNC-machined copper micro-channel cold plates with chaos-path baffles; single-phase dielectric fluid (3M Novec / engineered fluorocarbon) | BAs (boron arsenide) or CVD diamond heat spreaders (~1,000 to 2,000 W/mK target; BAs wafer yield: to be set by testing); two-phase immersion coolant |
| Interconnects & Super Cable | Shielded twinax copper + OM4/OM5 multimode fiber in extruded PVC/PTFE multi-chamber jacket | Multi-chamber copper power bus + single-mode optical ribbons + wrapped flex-PCB driver boards | Equal-length H-tree SiPh waveguide network + hollow-core or low-loss single-mode fiber bundles |
| Enclosures, gel & potting | Standard 19-inch steel/aluminum rack; silicone potting compound | Flood/empty/seal welded 6061-T6 aluminum immersion tank; thermally conductive dielectric gel | Function-specific material-region chassis (EMI mu-metal, thermal copper, structural Al-SiC); tamper-evident epoxy potting with embedded sensor mesh |

## 3. Parts List (BOM)

| Subsystem | Key Parts | Source Reference |
| --- | --- | --- |
| HoldGate / TwinPath / LightGate | Change-detect comparator latch, value-dependent fast/slow path router, optical waveguide gate, one-way optical isolator | Specs 07, 17, 18, 35 |
| Package Intake, Multi-Lane & Edge Store | Cone intake nozzle, inner indexing release door, loss-map multi-lane routing substrate, rack-edge capacitor/buffer store, local energy-recycle converter | Specs 08, 09, 10, 11, 12 |
| Flood/Empty/Seal Rack Enclosure | Sealed immersion tank, wall-and-floor rack rails, coolant manifold, flood/drain pump + solenoid valves, vapor recovery condenser | Spec 13 |
| Super Cable & Superunit | Multi-chamber extruded core (power, coolant, optical, signal chambers), wrapped flex-circuit repeater boards, quick-disconnect blind-mate ends | Spec 16 |
| Crystal Unit & Memory Stick | Stacked 3D processor/memory die towers, through-silicon vias (TSVs), internal micro-cooling channels, high-density plug-in card-edge/optical connector | Specs 33, 34 |
| Liquid Cooling Fin Block & Chaos Paths | Pumped thin-fin cold plate (fin profile matched to liquid viscosity), 28 chaos-cooling flow-path placements, heat-activated split cells, self-refilling micro-lanes | Specs 24, 42, 43 |
| Gel Computing (HyperID / GEM) | Dielectric optical/thermal gel matrix, embedded light-powered compute nodes, external laser power/data injectors, sealed housing | Specs 42, 43 |
| Tensor Engine & Residual-Carry Compute | Zero-drift HoldGate tensor array, shoulder overflow lanes (activated on congestion), sandwiched Collatz-folded routing layers, four-mode memory controller, tamper-potted core | Specs 48, 60 |

## 4. How Each Part Is Made

- **Silicon & photonic chiplets:** Fabricate digital logic on standard CMOS foundry lines and optical waveguides/modulators on a silicon-photonics foundry line; bond onto a 2.5D/3D silicon or glass interposer using micro-bump or hybrid copper-copper bonding.
- **Thin-fin & chaos-path cold plates:** Skive, micro-mill, or direct-metal laser sinter (DMLS) copper C11000 cold plates with channel widths tuned to coolant viscosity; braze or friction-stir weld cover lids; pressure-test to 2x working pressure.
- **Multi-chamber Super Cable:** Co-extrude multi-lumen PTFE/PEEK polymer core; draw copper power conductors and pull optical fiber ribbons through separate chambers; wrap populated flex-PCB boards helically around the core; over-mold outer EMI shield and protective jacket.
- **Flood/empty/seal rack tanks:** CNC-bend and TIG-weld 6061-T6 or 304L tank shells; machine O-ring gasket grooves; install blind-mate dripless coolant quick-disconnects.
- **Tamper-potted cores:** Mount bare dies and 4-modality tamper sensor mesh on PCB; vacuum-degas thermally conductive epoxy or dielectric gel; pot under vacuum to eliminate air voids; cure per resin schedule.

## 5. Step-by-Step Assembly

1. **Chiplet & Crystal Unit build:** Attach CMOS compute dies, HBM memory towers, and SiPh optical engines to the interposer. Install thin-fin or chaos-path micro-cooler directly onto the die backsides with indium or phase-change thermal interface material.
2. **Board & lane routing:** Mount the package on the multi-lane PCB implementing loss-map placement, shoulder overflow lanes, and equal-length H-tree branches. Attach rack-edge buffer capacitors and local energy-recycle DC-DC stages at the board perimeter.
3. **Potting (if tamper-protected):** Encase security-critical cores in vacuum-degassed potting compound with continuous tamper-mesh wiring connected to the hardware root of trust.
4. **Rack & Super Cable integration:** Slide populated blades or plug-in memory sticks into the flood/empty/seal enclosure. Connect multi-chamber Super Cables to blind-mate power/coolant/optical manifolds.
5. **Commissioning:** Pressure-test coolant loop dry with nitrogen, then flood with dielectric coolant, bleed air from all chaos-path channels, and power up the control layer (Spec 12) to verify link training and thermal telemetry.

## 6. How to Test It and What "Working" Looks Like

- **HoldGate / TwinPath functional test:** Stream stationary vs changing tensor workloads; working means memory writes and optical updates fire only when values change, reducing dynamic switching energy (workload measurements: see `10-step4/step4-dayone-2026-12-31/TESTED.csv`).
- **Thermal & chaos-path test:** Apply full rated TDP via thermal test vehicle (TTV); working means junction temperatures remain within spec across all 28 placement zones with zero hot-spot runaway and pressure drop within pump head limits.
- **Optical & H-tree link test:** Measure bit error rate (BER <= 1e-12) and skew across equal-length H-tree branches using an optical sampling oscilloscope.
- **Overflow lane & residual-carry arithmetic test:** Inject synthetic traffic jams and long-horizon accumulation kernels; working means shoulder overflow lanes absorb bursts without packet drop and residual-carry outputs match bit-exact reference arithmetic with zero drift.
- **Gel / GEM bench test:** Measure optical transmittance, dielectric breakdown, and long-term gel stability under continuous laser injection (to be set by testing).

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Near-Term Copper + CMOS):** FPGA/ASIC HoldGate + residual-carry tensor engine on standard PCB with skived copper thin-fin liquid cooling, PCIe/CXL plug-in memory modules, and air-gapped enclave option.
- **Tier 2 (Middle / High-Density Immersion + SiPh):** Co-packaged silicon-photonics H-tree superlink, multi-chamber Super Cable, flood/empty/seal immersion rack with chaos-path cooling, shoulder overflow lanes, and tamper-potted security cores.
- **Tier 3 (Best / Advanced Media & Gel):** BAs/diamond thermal substrates, full 3D Crystal Unit stacks, optical LightGate switching, and HyperID/GEM gel computing modules (material and optical loss parameters to be set by testing).

## 8. Safety Notes

- **Optical lasers:** Enclose all Class 3B/4 pump and data lasers behind interlocked housings; use automatic laser shutdown on fiber disconnect (IEC 60825).
- **Dielectric coolant & high-current DC:** Follow UL 62368-1 and ASHRAE liquid-cooling guidelines; provide leak-detection trays, pressure relief valves on sealed tanks, and arc-flash isolation on 48 V / 380 V DC busbars.
- **Tamper-potted cores:** Cure potting resins in ventilated hoods; never machine or thermally strip cured epoxy containing embedded lithium backup cells.

## 9. Source Files in This Repo

- `02-filed/07-optical-memory-that-only-updates-when-the-value-changes-and-fast/spec-07.txt` through `spec-13.txt`
- `02-filed/16-multi-chamber-power-and-signal-cable-with-boards-wrapped-around/spec-16.txt` through `spec-19.txt`
- `02-filed/22-parts-lists-and-assembly-order-for-the-intake-path-storage-and-e/spec-22.txt`, `spec-24.txt`, `spec-33.txt`, `spec-34.txt`, `spec-38.txt`, `spec-39.txt`, `spec-40.txt`, `spec-42.txt`, `spec-43.txt`, `spec-48.txt`, `spec-60.txt`
- `03-unfiled/improved-designs/02-devices-and-computing/IMPROVED-DESIGN.md`
- `08-parts/b10-bom-audit/` and `08-parts/tiers-buildchains-work/`
- `10-step4/step4-dayone-2026-12-31/TESTED.csv`

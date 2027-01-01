# Build Guide: Grouped Add-Ons and Catalogs

## 1. What It Is

This family covers 5 grouped hardware add-on bundles and variant catalogs across 10 filed specifications: ten small hardware improvements (diodes, vibration dampers, cooling fins, mechanical latches, and optical spacers in Spec 23), a protective spacer on a prism face plus ~127 short variant entries (Spec 32), rack/signal-path/compute variant catalogs (Spec 28), building/vehicle/water/field-robot variant catalogs (Spec 29), general detail catalogs (Specs 30, 31), and follow-on parts tables and assembly orders for earlier filings (Specs 38, 39, 40, 51). These parts are modular drop-in upgrades meant to be paired with the primary family builds.

## 2. Materials

| Add-On Category | Commercial / Lowest Cost | Middle / Industrial | Best / Precision & Optical |
| --- | --- | --- | --- |
| Optical & prism-face spacers (Specs 23, 32) | Injection-molded PEEK / Ultem spacer rings; anti-scratch silicone edge bumpers | CNC-machined anodized 6061-T6 aluminum or fused-silica perimeter standoffs | Invar 36 or Zerodur low-CTE precision perimeter spacers (optical flatness: to be set by testing) |
| Vibration dampers & latches (Spec 23) | EPDM / neoprene elastomeric grommets; stainless 304 over-center toggle latches | Silicone/fluorosilicone wire-rope isolators; spring-loaded cam latches with secondary safety pins | Tuned-mass / viscoelastic composite dampers + captive quarter-turn aerospace latches (Ti-6Al-4V) |
| Cooling fins & electrical diodes (Spec 23) | Extruded 6063 aluminum fins; commercial Schottky/SiC blocking diodes | Skived C11000 copper thin fins; low-Vf SiC power diodes on AlN substrates | Micro-machined copper/diamond-coated fins; integrated ideal-diode MOSFET OR-ing modules |

## 3. Parts List (BOM)

| Spec | Key Modular Add-On Parts |
| --- | --- |
| Spec 23 | One-way electrical/optical diodes, tuned vibration dampers, shaped cooling fins, positive-lock mechanical latches, optical face spacers (10 small hardware improvements) |
| Spec 32 | Protective perimeter spacer for optical prism faces (prevents scratch/chip contact while preserving clear aperture) + ~127 cataloged mechanical/optical sub-variants |
| Specs 28, 29, 30, 31 | Variant catalogs for rack signal paths, enclosures, vehicles, buildings, water modules, and field robots (use alongside primary family BOMs) |
| Specs 38, 39, 40, 51 | Section-by-section follow-on parts tables, tamper-protection kits, drawing-repair tables, and assembly-order checklists for 17+ earlier filings |

## 4. How Each Part Is Made

- **Prism-face protective spacers:** CNC-turn or laser-cut perimeter rings with stepped registration ledges so the spacer contacts only the beveled edge of the prism, never the optical clear aperture; lap mating faces flat.
- **Latches & dampers:** Stamp or CNC-machine latch bodies from 304/316 stainless; mold elastomeric damper elements around threaded metal inserts.
- **Cooling fins & diode boards:** Skive or extrude fin arrays; reflow-solder SiC diodes or ideal-diode controllers onto aluminum-core MCPCBs.

## 5. Step-by-Step Assembly

1. **Prism-face spacer installation:** Clean prism bevel with optical-grade isopropanol; seat protective perimeter spacer around the bevel; secure with low-outgassing UV-cure optical adhesive or retaining clip without touching the clear aperture.
2. **Damper & latch retrofit:** Mount elastomeric/wire-rope dampers between vibrating subassemblies (pumps, fans, hulls) and frames; bolt positive-lock latches across access doors and tool bays; adjust tension so secondary safety pins drop freely.
3. **Fin & diode add-on:** Bond or bolt fin blocks with thermal interface material; wire blocking/OR-ing diodes in series with redundant DC power rails.
4. **Follow-on parts-table assembly:** Use Specs 38, 39, 40, and 51 as step-by-step subassembly checklists when building hardware from Families 01, 02, 05, 06, and 07.

## 6. How to Test It and What "Working" Looks Like

- **Prism spacer test:** Place spacer-equipped prism face-down on a clean flat surface and inspect clear aperture under microscope; working means zero surface contact or scratching and zero beam clipping in interferometer check.
- **Latch & damper test:** Cycle latches 1,000+ times and run sine-sweep vibration test; working means zero unintentional unlatching and measurable vibration transmissibility drop at target resonance.
- **Diode OR-ing test:** Short one redundant DC supply; working means blocking diode prevents backfeed and load bus stays within voltage tolerance.

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Drop-In Kit):** Standard PEEK optical spacers, EPDM grommet dampers, 304 stainless toggle latches, extruded aluminum fins, Schottky diodes.
- **Tier 2 (Middle / Industrial Retrofit):** Anodized aluminum/fused-silica spacers, wire-rope isolators, dual-pin safety latches, skived copper fins, SiC ideal-diode modules.
- **Tier 3 (Best / Precision & Harsh-Duty):** Invar/Zerodur optical spacers, aerospace captive titanium latches, tuned multi-axis dampers, full tamper-protection kits (Spec 39).

## 8. Safety Notes

- **Optical handling:** Wear powder-free nitrile gloves when installing prism spacers; use only low-outgassing adhesives (ASTM E595) near laser optics.
- **Electrical polarity:** Verify diode polarity and reverse-voltage rating before energizing high-current DC rails.

## 9. Source Files in This Repo

- `02-filed/23-ten-small-hardware-improvements-diodes-dampers-fins-latches-opti/spec-23.txt`
- `02-filed/28-catalog-of-rack-signal-path-and-compute-variants-added-to-earlie/spec-28.txt` through `spec-32.txt`
- `02-filed/38-follow-on-parts-tables-and-assembly-order-for-eleven-earlier-fil/spec-38.txt` through `spec-40.txt`
- `02-filed/51-follow-on-drawing-repairs-and-parts-tables-for-seventeen-earlier/spec-51.txt`
- `03-unfiled/improved-designs/12-grouped-add-ons-and-catalogs/IMPROVED-DESIGN.md`

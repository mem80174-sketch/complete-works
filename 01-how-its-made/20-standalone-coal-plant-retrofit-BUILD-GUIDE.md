# Standalone Build Guide: Coal-Plant Ash, Sulfur, and Waste-Heat Retrofit

## 1. What It Is

This add-on retrofit bolts onto the flue-gas and ash-handling side of an existing coal-fired power plant to convert fly ash, bottom ash, sulfur compounds, and low-grade waste heat into salable industrial products (cementitious/mineral additives, sulfur/sulfate chemicals, and supplemental electricity via waste-heat recovery) instead of landfill and disposal liabilities.

## 2. Materials

| Subsystem | Commercial / Standard Retrofit | Middle / Corrosion-Resistant | Best / High-Recovery Modular |
| --- | --- | --- | --- |
| Flue-gas ducts & scrubber | Carbon steel with epoxy/rubber liner; 316L wet scrubber internals | Duplex 2205 / Alloy C-276 wet desulfurization column; PTFE/ceramic filter bags | SiC high-temperature recuperator + C-276 acid-gas conversion reactor |
| Ash conversion & chemical skid | Carbon-steel silos; 316L slurry mixers and filter presses | Abrasion-resistant AR400/ceramic-lined ash cyclones + 316L/FRP chemical reactors | Closed-loop mineral-extraction and pozzolanic-binder activation skid |
| Waste-heat recovery | Carbon-steel/copper economizer + commercial Organic Rankine Cycle (ORC) skid | Stainless 316L condensing heat exchanger + dual-pressure ORC turbine | High-temp ceramic/alloy heat exchanger feeding both ORC power and district/process heat |

## 3. Parts List (BOM)

| Subsystem (Spec 52) | Key Parts |
| --- | --- |
| Flue-Gas Tie-In | Motorized bypass damper, induced-draft (ID) booster fan, flue-gas quench tower |
| Ash Capture & Conversion | High-efficiency baghouse / electrostatic precipitator (ESP) interface, dry/wet ash classifier, chemical activation/mineral-conversion reactor, dewatering filter press, product storage silo |
| Sulfur Capture & Recovery | Wet/dry alkali scrubber column, sorbent dosing system, oxidation/crystallization tank, sulfur/gypsum/chemical product separator |
| Waste-Heat Power Skid | Flue-gas heat exchanger, ORC evaporator/turbine/condenser/generator skid, grid-tie switchgear, PLC draft-protection controller |

## 4. How Each Part Is Made

- **Scrubber & reactor vessels:** Roll and weld 316L or C-276 steel shells per ASME BPVC; install internal spray headers, mist eliminators, and abrasion-resistant cyclone liners.
- **ORC & chemical skids:** Pre-assemble pumps, heat exchangers, and instrumentation onto road-shippable structural steel skids off-site to minimize power-plant outage time during tie-in.

## 5. Step-by-Step Assembly

1. **Outage tie-in:** During a scheduled boiler outage, cut in the motorized bypass damper and tie-in flange downstream of the existing air preheater.
2. **Skid placement:** Set ash-conversion, sulfur-recovery, and ORC waste-heat skids on concrete secondary-containment pads beside the flue stack.
3. **Ducting & piping:** Connect insulated flue-gas bypass duct, ID booster fan, sorbent feed lines, and cooling-water loop.
4. **Control integration:** Wire PLC draft-interlock so any retrofit fault automatically opens the main bypass damper and preserves safe boiler furnace draft.

## 6. How to Test It and What "Working" Looks Like

- **Draft & bypass fail-safe test:** Trip the retrofit ID fan at simulated load; working means main bypass damper opens smoothly with zero boiler pressure excursion.
- **Product & emissions test:** Run continuous slipstream flue gas; working means SOx/particulate stack emissions meet EPA/local permit limits, recovered ash/sulfur meets commercial chemical/ASTM C618 pozzolan specs, and ORC generator delivers steady net kW (exact yield varies by coal seam; to be set by plant-specific testing).

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Waste-Heat + Ash Only):** Flue-gas economizer + ORC skid + dry fly-ash classification for cement additive sales.
- **Tier 2 (Middle / Full Ash + Sulfur + Heat):** Add wet/dry desulfurization and commercial sulfur/gypsum/chemical recovery skid.
- **Tier 3 (Best / Zero-Landfill Mineral Recovery):** Add closed-loop trace-mineral extraction from coal ash + district-heat integration.

## 8. Safety Notes

- **Acid gas & hot flue dust:** Flue gas contains SO2, NOx, CO, and fine fly ash; enforce confined-space purging, gas detection, and N95/P100 respiratory protection.
- **Boiler draft protection:** Hardwire bypass damper fail-open so the retrofit can never choke the primary coal boiler.

## 9. Source Files in This Repo

- `02-filed/52-coal-plant-retrofit-that-turns-ash-sulfur-and-waste-heat-into-ac/spec-52.txt`
- `03-unfiled/improved-designs/04-energy-factories-and-materials/IMPROVED-DESIGN.md`
- `10-step4/step4-dayone-2026-12-31/TESTED.csv`

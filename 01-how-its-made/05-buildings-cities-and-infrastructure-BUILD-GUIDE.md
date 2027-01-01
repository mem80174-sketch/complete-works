# Build Guide: Buildings, Cities, and Infrastructure

## 1. What It Is

This family covers 14 building, urban utility, and resilient infrastructure inventions: low-pressure steam-heating riser retrofits, flood-water cooling with thermal ice stores and vertical gardens, buried data centers, desiccant cooling systems, modular egg-pod/shell buildings, faster spray-form concrete construction, and resilient water-reserve tanks. They are built from standard construction concrete, basalt rebar, stainless piping, and commercial HVAC components.

## 2. Materials

| Subsystem | Commercial / Lowest Cost | Middle / Municipal & Commercial | Best / Hardened & Long-Life |
| --- | --- | --- | --- |
| Steam-heating retrofit (Spec 25) | Schedule 40 black steel / copper risers; brass thermostatic radiator valves (TRVs); EPDM gaskets | Stainless 304L condensate return lines; motorized low-pressure modulating valves; fiberglass pipe insulation | Smart zone-level pressure/temperature manifolds with vacuum-assisted low-pressure steam return |
| Flood-water cooling & ice store (Spec 27) | Reinforced concrete underground cistern; HDPE heat-exchange coils; galvanized steel vertical-garden frames | Basalt-rebar reinforced waterproof concrete vault; 316L stainless plate heat exchangers; UV/ozone water treatment | Dual-barrier insulated concrete/foam-glass thermal ice vault + automated flood-diversion sluice gates |
| Buried data center & desiccant cooling (Spec 44) | Precast concrete box culverts; silica-gel/lithium-chloride desiccant wheel; standard CRAC blowers | Waterproofed shotcrete/basalt-rebar buried vault; liquid-desiccant absorber/regenerator (316L/Ti); earth-coupled heat sink | Deep buried modular data pods with passive thermosyphon/ground-loop rejection + redundant desiccant dehumidification |
| Egg-pod & modular buildings | Spray-applied fiber-reinforced concrete over inflatable forms + basalt rebar | Precast interlocking basalt-rebar concrete shells + foam-glass thermal/acoustic core | Hardened multi-shell egg-pod modules with sealed utility penetrations and integrated water/power reserves |

## 3. Parts List (BOM)

| Subsystem | Key Parts | Source Reference |
| --- | --- | --- |
| Low-Pressure Steam Retrofit (Spec 25) | Pressure-reducing station, low-pressure riser bypass/conversion manifold, thermostatic vents & traps, condensate return pump, zone temperature/pressure sensors | Spec 25 |
| Flood-Water, Ice Store & Vertical Garden (Spec 27) | Intake sediment screen, underground flood-water cistern, ice-bank thermal storage coils, chiller/heat-pump loop, vertical-garden drip-irrigation racks, overflow spillway | Spec 27 |
| Buried Data Center & Desiccant Cooling (Spec 44) | Waterproofed subterranean shell, prefabricated server racks, liquid or rotary desiccant dehumidifier, low-grade waste-heat regenerator, ground-coupled heat exchanger, emergency ventilation | Spec 44 |
| Resilient Water Reserve (#087) | 316L stainless storage tanks, electrolyzed-water sanitation cell, UV polish lamp, circulation pump, level/ORP sensors | `03-unfiled/dossiers/IMPROVED-DESIGN.md` |

## 4. How Each Part Is Made

- **Precast & spray-form shells:** Erect inflatable or collapsible formwork; tie basalt-rebar cages; spray-apply fiber-reinforced concrete (shotcrete) in controlled lifts; cure under moisture barrier; apply crystalline waterproofing membrane.
- **Steam retrofit manifolds:** Cut, thread, or weld Schedule 40 steel / 304L stainless headers off-site; hydrostatic-test assemblies before bringing into occupied buildings.
- **Ice-store & desiccant skids:** Fabricate HDPE or 316L serpentine ice-bank coils in modular frames; assemble desiccant contactor/regenerator skids with corrosion-resistant wetted parts (316L, titanium, or polypropylene).

## 5. Step-by-Step Assembly

1. **Steam heating retrofit:** Isolate boiler and drain existing risers. Install low-pressure regulating manifold at main header. Replace failed steam traps and add calibrated thermostatic vents on each radiator/riser. Refill, bleed air, and balance zone pressures.
2. **Flood-water cooling & vertical garden:** Excavate and pour waterproofed cistern and ice-store vault. Install sediment screens at storm-drain intake and heat-exchanger coils inside the vault. Plumb chiller/heat-pump loop to building HVAC and tie filtered graywater to vertical-garden drip manifolds.
3. **Buried data center:** Excavate trench, lay drainage gravel and waterproof membrane, crane precast concrete vaults into place, seal joints, backfill soil for thermal mass, and install racks, desiccant dehumidifiers, and earth-coupled cooling loops.
4. **Water reserve skid:** Set 316L tanks on seismic pad, plumb electrolyzed-water sanitation cell and circulation loop, and wire ORP/chlorine/level telemetry.

## 6. How to Test It and What "Working" Looks Like

- **Steam retrofit:** Run full heating cycle at reduced operating pressure; working means quiet operation (no water hammer), even room temperatures across floors, and lower boiler fuel consumption (exact building savings depend on envelope; to be set by testing).
- **Flood-water & ice store:** Hydrostatic leak test of cistern (24 to 48 hours, zero drop); freeze/thaw cycle of ice bank verifying cooling kWh delivery during peak ambient load.
- **Buried data center & desiccant:** Run continuous thermal load test verifying indoor relative humidity stays within ASHRAE TC 9.9 limits (no condensation on subterranean walls) and soil-loop temperature stabilizes.
- **Water reserve:** 12-month microbial stability trial verifying potable NSF/ANSI 61 water quality (to be set by testing).

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Building Retrofit):** Low-pressure steam riser conversion kit; standalone desiccant dehumidifier skid; rooftop/facade vertical garden with rainwater cistern.
- **Tier 2 (Middle / Campus & Municipal):** Underground flood-water cooling + ice-bank thermal store; spray-form basalt-rebar modular buildings; 316L resilient water reserve.
- **Tier 3 (Best / Hardened Subterranean Infrastructure):** Buried modular data center campus with earth-coupled heat rejection, closed-loop desiccant drying, and hardened egg-pod utility shells.

## 8. Safety Notes

- **Steam systems:** Follow ASME BPVC Section IV/VIII and local mechanical codes; never bypass boiler pressure-relief valves or low-water cutoffs.
- **Excavation & confined spaces:** Follow OSHA 1926 Subpart P (trench shoring) and OSHA 1910.146 (confined-space entry) for buried vaults and cisterns.
- **Potable vs graywater separation:** Enforce NSF/ANSI 61 materials and physical air-gap backflow preventers so flood/graywater can never cross-connect with drinking water.

## 9. Source Files in This Repo

- `02-filed/25-steam-heating-retrofit-that-converts-existing-risers-to-low-pres/spec-25.txt`
- `02-filed/27-building-retrofits-using-flood-water-cooling-an-ice-store-and-ve/spec-27.txt`
- `02-filed/44-six-part-infrastructure-bundle-buried-data-center-desiccant-cool/spec-44.txt`
- `03-unfiled/improved-designs/05-buildings-cities-and-infrastructure/IMPROVED-DESIGN.md`
- `03-unfiled/dossiers/IMPROVED-DESIGN.md`
- `10-step4/step4-dayone-2026-12-31/TESTED.csv`

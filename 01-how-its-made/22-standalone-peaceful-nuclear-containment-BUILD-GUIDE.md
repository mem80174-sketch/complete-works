# Standalone Build Guide: Peaceful Nuclear Containment and Passive Civilian Safety

## 1. What It Is

This strictly civilian safety architecture covers passive decay-heat removal, multi-barrier graded containment, and passive core-catcher protection for peaceful nuclear energy facilities. Every element is designed to operate without AC power or operator intervention during station-blackout events, using natural-circulation thermosyphons, thermal mass, and layered ceramic/concrete/borated containment barriers. No weapons, enrichment, or proliferation content is included.

## 2. Materials

| Subsystem | Commercial / Conventional Nuclear-Grade | Middle / Advanced Passive Safety | Best / High-Margin Multi-Barrier |
| --- | --- | --- | --- |
| Primary containment vessel | ASME Section III SA-533/SA-516 nuclear-grade carbon steel + prestressed concrete | 304L/316L stainless steel liner + basalt-rebar / steel-fiber reinforced concrete dome | Multi-shell steel + reinforced concrete + graded borated/high-Z shielding liner (Guide 21) |
| Passive decay-heat loop | 316L stainless natural-circulation water/steam thermosyphon pipes + elevated gravity water pool | Alloy 625 / 316L dual-loop passive air/water heat exchangers + external natural-draft cooling chimney | Redundant liquid-metal or molten-salt-compatible passive radiator loops (long-term corrosion life: to be set by testing) |
| Passive core-catcher basin | Sacrificial high-alumina / magnesia refractory brick basin | Zoned sacrificial refractory + passive gravity-flooded bottom-cooling channels | Modular replaceable sacrificial ceramic-composite core-catcher tray with passive sub-cooled water jacket |

## 3. Parts List (BOM)

| Subsystem (Spec 56 & `06-nuclear/`) | Key Parts |
| --- | --- |
| Multi-Barrier Containment Shell | Inner steel pressure liner, reinforced concrete biological shield, filtered containment venting system (FCVS) with passive rupture disks, hydrogen passive autocatalytic recombiners (PARs) |
| Passive Decay-Heat Removal (PDHR) | Elevated gravity-fed suppression/cooling pool, natural-circulation thermosyphon heat exchangers, fail-open pneumatic/fusible isolation valves, external natural-draft air-cooled radiator stacks |
| Passive Core Catcher | Sacrificial refractory spreading basin, passive melt-plug flood valves, sub-floor natural-circulation cooling channels |
| Radiation-Hardened Instrumentation | Self-powered neutron/gamma detectors, mineral-insulated thermocouples, battery/thermoelectric-powered out-of-band telemetry |

## 4. How Each Part Is Made

- **Nuclear-grade containment & piping:** Fabricate all pressure-retaining components strictly under ASME BPVC Section III and ASME NQA-1 quality assurance, with 100% volumetric NDE (UT/RT) of every weld and full mill-test traceability.
- **Passive autocatalytic recombiners (PARs):** Coat stainless steel or ceramic honeycomb plates with platinum/palladium catalyst and mount inside open natural-draft stainless chimneys inside containment.
- **Core-catcher refractory:** Press and fire high-purity magnesia/zirconia/alumina refractory blocks designed to dilute and spread corium while resisting thermal shock.

## 5. Step-by-Step Assembly

1. **Basemat & core catcher:** Pour seismic-isolated reinforced concrete basemat with integrated passive cooling channels; lay sacrificial refractory core-catcher basin below reactor cavity.
2. **Containment shell:** Erect and weld inner steel pressure liner; install penetrations and airlocks; pour outer reinforced concrete biological shield and dome.
3. **Passive heat-removal loops:** Install elevated cooling pools, natural-circulation thermosyphon risers/downcomers, fail-open isolation valves, PAR units, and filtered containment vent stack.
4. **Instrumentation:** Pull mineral-insulated radiation-hardened sensor cables through qualified containment penetrations to independent backup monitoring stations.

## 6. How to Test It and What "Working" Looks Like

- **Containment integrated leak-rate test (ILRT):** Pressurize containment with air to design basis accident pressure (per 10 CFR 50 Appendix J); working means leak rate stays below regulatory limit (typically <=0.1% mass/day).
- **Passive thermosyphon thermal-hydraulic test:** Run scaled or full-scale electrically heated non-nuclear mock-up simulating 72-hour+ station blackout; working means natural circulation removes decay heat without AC power, pumps, or operator action (exact transient margin for specific reactor geometry: to be set by licensed thermal-hydraulic testing).

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Existing-Plant Safety Retrofit):** Passive autocatalytic recombiners (PARs) + filtered containment venting (FCVS) + external gravity-fed makeup connections.
- **Tier 2 (Middle / SMR Passive Containment):** Full 72-hour+ passive thermosyphon decay-heat loop + multi-barrier steel/concrete containment for small modular reactors.
- **Tier 3 (Best / Full Passive Core-Catcher Architecture):** Tier 2 + sacrificial core-catcher basin + graded ceramic-hex/borated shielding liner + thermoelectric self-powered telemetry.

## 8. Safety Notes

- **Strictly civilian safety scope:** This guide covers passive containment and accident-mitigation hardware only.
- **Regulatory mandate:** Any nuclear facility design, fabrication, or testing requires full licensing and oversight by the U.S. NRC, IAEA, or national nuclear regulator under ASME Section III and NQA-1.

## 9. Source Files in This Repo

- `02-filed/56-peaceful-energy-containment-and-passive-safety-concept-sensitive/spec-56.txt`
- `06-nuclear/dossiers/IMPROVED-DESIGN.md`
- `06-nuclear/`
- `10-step4/step4-dayone-2026-12-31/TESTED.csv`

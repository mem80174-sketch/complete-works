# 074 Steam-heating retrofit (#403, #343)

## Versions retained

- Nov 27: whole-building kit and staged apartment-by-apartment kit, both kept.
- Nov 27: energy options so the retrofit can use one source or all of them, plus single-source versions alongside the all-in-one.
- Nov 29: isolate one riser while the rest of the building keeps heat, and harvest steam from the riser being worked on (to).
- Dec 19 and Dec 21: follow-on filings added formal drawings, parts tables, tamper protection and build tiers.

## Latest complete design

Purpose: convert a steam-heated multi-unit building to lower-temperature heat-pump heat without removing its risers and radiators, and give residents and owners cheaper energy options.

The concept: detach the riser being worked on and seal it or close a valve so the rest of the building stays heated; adjust or bleed the old steam supply because one riser is out of service; tap steam from the riser being worked on to generate or store power or hydraulic pressure. The output can run the crew's tools, be stored or credited to tenants or the owner, or do both, depending on how much is generated. If savings are small it goes to tools, or it can warm the workers in cold weather; the owner or a tenant vote decides. Energy sources can be used singly or together, with single-source versions offered beside the all-in-one.

Filed form: each existing riser becomes its own sub-atmospheric vapor zone. A heat pump heats a hot-water loop that drives a vapor generator. A vacuum pump draws the zone down, a pressure sensor and controller set zone pressure from an outdoor-temperature setpoint table, and a leak-up gate allows feed only after a pressure-decay test. A swing connection with an interlock lets a riser take steam from the old main or vapor from the generator, never both. Radiators get vacuum check vents, metering valves and optional booster fan coils. A condensate subcooler and receiver return water. The next riser is released only after the pilot-riser record passes. Energy modes are automatic by price, heat pump only, existing boiler only, hybrid, or district heat, biomass or waste heat. The disconnected-riser steam power unit is filed separately as a catalog entry with a mode selector and a control-layer link.

Tiers: the Dec 19 follow-on gives three build stages and Entry, Mid and Top tiers by number of risers. The Dec 21 follow-on gives generic Tier C, Tier M and Tier P options, two each. The steam power entry has C, M and P modes, with P paired to heat-buffer and battery pockets from an earlier filing.

Works with: the water-side building retrofits and the Roman-style hypocaust heating and cooling, which the filing keeps as connected modes.

## What is in the filed text

- Filing of 11/30/2026 (64/209,228), T/25.txt:6-39: Field, background and definitions, including the whole-building and staged modes and the energy modes.
- Filing of 11/30/2026 (64/209,228), T/25.txt:77-153: Parts list and sub-assemblies.
- Filing of 11/30/2026 (64/209,228), T/25.txt:154-183: Ten-step assembly, one riser at a time.
- Filing of 11/30/2026 (64/209,228), T/25.txt:184-220: Alternative embodiments and illustrative model results.
- Filing of 11/30/2026 (64/209,228), T/25.txt:288-372: Claims and abstract.
- Filing of 12/01/2026 (64/209,404), T/29.txt:242-273: Steam from a disconnected riser used for power, storage, credit, tools or hydraulics and worker warmth.
- Filing of 12/01/2026 (64/209,409), T/31.txt:1889-1897: Gas-only standalone configuration from.
- Filing of 12/12/2026 (64/218,617), T/36.txt:2015-2030: Parts table and assembly for the disconnected-riser steam power unit.
- Filing of 12/19/2026 (64/224,716), T/40.txt:1225-1240: Parts table and assembly order for the same unit.
- Filing of 12/19/2026 (64/224,715), T/39.txt:1044-1435: Formal drawings, parts table, assembly and tamper protection for the retrofit.
- Filing of 12/19/2026 (64/224,715), T/39.txt:1899-1915: Build stages and scaling tiers.
- Filing of 12/21/2026 (64/225,569), T/51.txt:15-43: Repaired drawing sheets and generic tiers.


## Missing or altered

- The disconnected-riser steam power idea (to) is not in the main retrofit filing. It is filed as a short catalog entry (T/29.txt:242-273) whose heading is cut off at "tenant". The tenant vote and the savings-size decision are not spelled out there. 
- The catalog entry does not say where steam comes from once the riser is cut off, or what generator or hydraulic device is used. the analysis asked that question on Nov 29 and answered with hydraulic.
- Adjusting or bleeding the old steam supply when one riser is out of service is not a step in the filed assembly. It appears only inside the quote in the catalog entry (T/29.txt:244). the analysis called it standard practice. 
- The domestic hot water add-on and preheat coil are labeled optional design choices in the filing (T/25.txt:37-39). A retrofit for water heaters was considered, and the B1 retrofit was confirmed.
- The Dec 21 follow-on tiers and assembly steps are generic text shared across items (T/51.txt:26-43). draft notes.

## Assumed values (not measured)

- Given value: An example of 12 dollars saved per person.
- Assumed value: All supply temperatures, vapor pressures, oversize ratios, prices, heat-pump efficiencies, savings and the steam power estimates.

## Parts, assembly and drawings

Filed parts: T/25.txt:77-153 and T/39.txt:1173-1361. Assembly: T/25.txt:154-183 and T/39.txt:1362-1422.

## Scope note

Read all 30 rows tagged to this entry in the source map, searched all rows for riser, steam, radiator, retrofit, B1, PN-6, water heater, 403 and 343, and checked ALL-tagged design changes. Quoted 15 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. The C2 apartment heating and cooling placement is tagged here but belongs with the water-side building retrofits and is recorded there.

## Test inputs

- Intended purpose: Lower heating cost in a steam-heated building while keeping its risers and radiators.
- Metric that matters: Annual heating cost, heat delivered at the radiators, installation cost, downtime and net energy from the disconnected riser.
- Strongest real-world alternative: A modern condensing boiler replacement, or a full conversion to hydronic heat pumps with new emitters.
- Versions to test separately: Whole-building kit; staged one-riser kit; each single energy source and the all-in-one; the retrofit with the disconnected-riser steam power unit in each of the three modes.
- Combinations from the full day-one set: The water-side building retrofits and Roman-style hypocaust (T/25.txt:198), the fibre-ice store, heat-buffer and battery pockets (T/29.txt:272), waste-heat recovery, the Hybrid battery and capacitor store, and the steam-pressure use. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/STEP4-SIM-LIBRARY/simlib.py (lines 5295-5309) (lines 53-61); 09-tests-and-sims/fair-retest-2026-12-29/batch3-other/tests/74.py

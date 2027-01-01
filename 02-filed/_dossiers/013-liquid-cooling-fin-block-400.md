# 013 Liquid cooling fin block (#400)

## Versions retained

- Nov 28: pumped thin-fin block with the fin shape chosen by liquid, three pump classes, flat, thin or tree headers, and a perforated-wall option (filed as is).
- Nov 29: double-layer fins and hybrid combinations of plain, wavy, louvered and offset-strip plates, with dimples, grooves or rifling.
- Wrapped two-sided fins.
- Tall oil structures with elliptical pins.
- Pump-free multi-loop with compression chambers.
- The new fuels and diesels tried as coolants.

## Latest complete design

Purpose: remove heat from chips, modules, trays, racks and campus loops with a liquid-cooled fin block.

Components and flow path: a pump draws liquid from a reservoir through a strainer into an inlet header. The header spreads flow across a thin-fin field bonded to a base plate. A shroud forces all flow through the fin gaps. An outlet header collects it and returns it through loop piping to a heat sink. A thermal interface sits between the base plate and the heat source. Sensor pockets and pressure taps sit in the base and headers.

Fin field: the shape is picked for the liquid. Water is the default. Oil is used only where it makes sense, mainly in tall structures with elliptical pins. Later options are double-layer fins, series or side-by-side hybrids of plain, wavy, louvered and offset-strip plates, dimples, grooves or rifling on the walls, and fins wrapped on both sides. A perforated wall among the fins is a low-pressure option. A later chaos-path version angles successive printed fin layers to turn the flow.

Headers: flat, thin or tree. The owner set the thin header's lower edge between 2.1 and 3.0 mm with an upper edge of 5.9 mm.

Pump: three pump groups lined up with C, M and P, compatible in both directions so any tier can use a stronger or weaker pump. Pump-free operation with multiple loops and compression chambers is a separate option.

Tiers: C, M and P, with backward and forward compatibility. Government buyers are a customer class.

Works with: Ten small improvements, Building and vehicle add-on catalog, Crystal unit, Chaos cooling paths, Control layer, Tamper-protected potted cores, Hex game console.

## What is in the filed text

- Filing of 11/30/2026 (64/209,221), T/24.txt:1-65: Field, background, definitions and drawing list.
- Filing of 11/30/2026 (64/209,221), T/24.txt:66-136: Parts list, sub-assemblies and assembly order.
- Filing of 11/30/2026 (64/209,221), T/24.txt:137-190: Alternative embodiments, model results and offering matrix.
- Filing of 11/30/2026 (64/209,221), T/24.txt:191-262: Claims 1 to 23 and abstract.
- Filing of 11/30/2026 (64/209,221), T/24.txt:263-335: Leftover drafting notes.
- Filing of 11/30/2026 (64/209,213), T/23.txt:92-97: Two-sided fin way with gel or water encasing.
- Filing of 12/01/2026 (64/209,404), T/29.txt:392-419: Tall oil structures and double layer as a catalog entry.
- Filing of 12/12/2026 (64/218,617), T/36.txt:2120-2150: The same catalog entries and the pump-free multi-loop.
- Filing of 12/19/2026 (64/224,715), T/39.txt:233-544: Restated fin block with parts, assembly and tamper protection.
- Filing of 12/19/2026 (64/224,715), T/39.txt:1854-1872: Build chain and tiers.
- Filing of 12/19/2026 (64/224,723), T/43.txt:1558-1560: Printed fin field with alternating angled layers.
- Filing of 12/01/2026 (64/210,233), T/33.txt:181-186: Dimples, grooves, rifling and elliptical pins in the crystal unit.


## Missing or altered

- The header range of a 2.1 to 3.0 mm lower edge and 5.9 mm upper edge was not put into T/24, which keeps wider than 2 mm and not wider than 6 mm (T/24.txt:211-213). The decision survives only. This is the range. required it filed provisionally and trimmed by the lawyer. T/39.txt:271 repeats the wider range.
- The drawing set in the local packet does not match the specification. It has 7 sheets labeled B-A1-cooling with numerals in the 300s and a draft banner, while T/24.txt:35-65 lists eight figures with numerals 1200 to 1238. 
- Claim 1 depends on a mode table that gives fin shape, gap and wall for each liquid and pump class (T/24.txt:191-197). Only three default shapes are given (T/24.txt:201-203). 
- Drafting notes and inventorship flags were filed with the text (T/24.txt:263-335), and claims 3 and 11 carry model caveats (T/24.txt:201-203, 220-222). 
- Hybrid plate combinations and double-layer fins appear only as the quoted words in a catalog entry (T/29.txt:392-419). The design itself is. These are the ideas, and no record shows held them.
- Pump-free multi-loop with compression chambers is a named part with no construction (T/36.txt:2139-2150, T/40.txt:1322-1330). This is the idea, and The disclosed wording is also at T/29.txt:420.
- Backward and forward compatibility across tiers is not stated in T/24. T/39.txt:1854-1872 uses entry, mid and top tiers and puts the perforated-wall mode in the top tier, although T/24 limits it to very low pump head. This is the idea, and The tier labels and placement are draft notes.
- The follow-on drawings in T/39's set are stacked labeled boxes. 

## Assumed values (not measured)

- Given value: Header width 2.1 to 5.9 mm, with the lower edge anywhere from 2.1 to 3.0 mm.
- Assumed value: Pump classes of 2, 10 and 50 kPa, the 0.2 mm minimum gap and wall, the filed header ranges, the 1 kPa and 5 kPa hybrid limits, block sizes, and all model results.

## Parts, assembly and drawings

Parts and assembly: T/24.txt:66-136 and T/39.txt:344-526.

## Scope note

Read all 40 rows tagged to this entry in the source map, searched all rows for fin, header, pump and cooling block, and checked ALL-tagged design changes. Quoted 35 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 2173), (row 2175), (row 3408), (row 3411), (row 3412), (row 3419), (row 3425). Outreach emails tagged here are left out. The nuclear remark in is not followed up.

## Test inputs

- Intended purpose: Remove more heat per area and per watt of pumping than a standard cold plate.
- Metric that matters: Thermal resistance, heat flux at a fixed temperature rise, pressure drop, pumping power, size and cost.
- Strongest real-world alternative: A commercial skived-fin copper cold plate on a water-glycol direct liquid cooling loop.
- Versions to test separately: Filed single-shape block; double-layer fins; hybrid plates; wrapped two-sided fins; tall oil elliptical pins; pump-free loop.
- Combinations from the full day-one set: A request covered to add the new fuels and diesels and to replace the pump with the stuff. Partner inventions named in the design: Ten small improvements, Building and vehicle add-on catalog, Crystal unit, Chaos cooling paths, Control layer, Tamper-protected potted cores, Hex game console. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/fair-retest-2026-12-29/batch1-devices/10-cooling-block/block.py

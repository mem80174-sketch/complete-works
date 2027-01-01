# Review of the pilot tests for the liquid cooling fin block and the self-refilling lanes

The pilot tests in tests/t01 were left unchanged. Corrected results are in this folder.

## Short answer
The pilot's core cold-plate arithmetic is sound, and its main conclusions on the as-filed block, the pump-free loop, fuels and even-load coolant lanes hold. The test was too narrow and uneven in places. It held the fin block to limits assumed, tested only one chip-sized plate, left the shaped fins unmodeled, and set aside several combinations. With equal freedom, the combined latest fin block is 2 to 6% better than an optimized plain plate, and most of that comes from grading the fin spacing. For the lanes, the salt-liquid dryer is the most fitting non-cooling job, and switching there saves 0 to 4% of fan power with a fixed number of channels.

## Correctness of the physics and code
- Rerunning the pilot from scratch reproduced its outputs exactly.
- An independent lumped recomputation matches the key numbers. Water baseline 0.01082 against 0.01084 K/W. PG25 baseline 0.01238 against 0.01236. Oil 0.0379 against 0.0372. Counterflow fluid resistance 0.00823 against 0.00824. Reynolds numbers, loop losses, pump power, the gel flow ratio and the ferrofluid pressure match.
- The header model used laminar friction where the header flow is turbulent, near Reynolds number 10,000. Headers were also left out of the main comparison.
- The hybrid series model averaged the two zones and used the same gap in both. Side-by-side hybrids were named but not modeled.
- The perforated-wall comparison left the active-flow correction off the perforated side only.
- Pump tiers were compared at one fixed flow, which hides what a stronger pump can do.
- The pin model used an approximate friction fit and was run below the correlation's valid range.
- The entry correction used nonstandard coefficients.
- The spreading formula is the published centroid form. The corrected test uses the exact area-average solution instead.
- In the lanes test, changing the gap also changed the number of fins, which a fixed plate cannot do.
- The lanes test's 3 to 5% gain in heat at equal pump power compared switched lanes with a fixed plate optimized for the whole duty cycle. Against a fixed plate optimized for that power, the gain disappears.
- The filed two-block shaper used a typed clearance formula and a lumped average.

## Was the baseline fair
- A 0.05 mm skived fin is the leading edge that manufacturers are pushing toward, not the usual production standard. Ebullient Insights describes about 0.1 mm as the historical limit and 0.05 mm as where the state of the art is heading. MES lists mainstream skived fins at 0.2 to 0.6 mm and brazed foil fins at 0.1 to 0.2 mm.
- The corrected test uses 0.1 mm as the strong production standard on both sides. Allowing 0.05 mm changes nothing, because the best plain fin is about 0.12 mm thick.
- Yes, the design was held to the analysis-chosen 0.2 mm minimum and to end-to-end flow. The 0.2 mm limit is written into some filed embodiments, but the broader claim does not require it or opposite-end headers, and project asked for real flow lengths and options.
- With equal freedom the as-filed gap of about 9% goes away, and the shaped and hybrid versions can be compared on equal terms.

## Was the intended purpose and full latest design tested
- The purpose of a larger, more efficient fin design was only tested on a 63 mm chip. The tray, rack and campus sizes in the filing were missing. Oil was only tested at chip scale.
- Wavy, louvered and offset-strip fins were reduced to break-even multipliers, apart from one offset-strip correlation.
- The wrapped two-sided form was modeled as a chip cooled from two faces. The filed encased form with an outer skin to air was not.
- The combined latest design was not tested as one system.
- For the lanes, the salt-liquid contactor was dismissed as coolant physics, and the material and path modes named in the full draft were barely tested.

## Were combinations dismissed too quickly
Yes. The engine and its ground versions were set aside as hosts, although the engine uses the coolant channels and tree-root veins and the ground engine's exhaust is paired with the salt dryer. Wall textures were dismissed for laminar channels without looking at the turbulent headers. Roots and veins, the crystal unit, flood enclosures and the thermal hold in the fuel and power mixes were not screened in. Civilian nuclear and non-weapon defense were excluded by scope, which the brief now includes. None of these changes the main outcome, but several bear on the system.

## What was fixed
- One shared solver for every fin shape, with headers and loop losses on both sides.
- Equal manufacturing limits, flow layouts and search effort on four scales.
- Published correlations for wavy, offset-strip, louvered and pin fins, used only inside their valid ranges.
- Double layers, series and side-by-side hybrids, and the best combined fin field.
- Lanes with a fixed channel count, a like-for-like baseline, the salt-liquid contactor, and the material and path modes.
- System-level combinations from the full day-one set.

## Corrected outcomes
Liquid cooling fin block:
- As filed: loses by about 9%, mostly because of end-to-end flow.
- Single shaped fins with equal freedom: mixed. Pins and short offset strips gain up to about 4%. Wavy fins lose 1.5 to 11% when flow can be split. Louvered and larger offset-strip fins lose by 23% or more.
- Combined latest fin block: mixed. It is 4 to 6% better on the chip and 2 to 3% on the rack. Against graded plain fins the extra gain is 0.5 to 2.3%.
- Coarser large plates with gaps of at least 0.5 mm: pins are 10 to 14% better in water.
- Oil pins: mixed. They lose with split flow and gain 5 to 10% with end-to-end flow on large plates.
- Pump-free single phase and fuels: lose.

Self-refilling lanes:
- Even-load coolant: loses. Free switching saves under 1%.
- Moving hot spot: mixed. 38 to 61% better than a uniform plate, and between 9% better and 17% worse than a zone valve.
- Salt-liquid dryer: mixed. 0 to 4% fan saving with a fixed channel count, 1 to 11% if the count can change.
- Conveyor lanes: matches standard practice.
- Material mode and the filed two-block shaper: depend on unmeasured properties.

## Limits that remain
Several fin correlations were fitted to air. Elliptical pins are an extension of a round-pin model. The double layer and series hybrid were not stacked. Manufacturing cost of shaped fins and the wear of moving lanes are not modeled.

## Sources
- https://timshedd26.substack.com/p/the-skinny-on-skived-cold-plates
- https://mesinc.net/cold-plate-manufacturing-methods-compared-how-data-center-liquid-cooling-plates-are-actually-made/
- Shi, Lin, Jog and Manglik, Characterization and Scaling of Forced Convective Swirl in Sinusoidal Wavy-Plate-Fin Cores of Compact Heat Exchangers, 2021.
- Tang et al., Study on thermal and flow characteristics and correlations of single-phase laminar wavy microchannels, Journal of Thermal Analysis and Calorimetry 150, 2025.
- https://www.osti.gov/biblio/3375059
- https://www.osti.gov/biblio/3375134
- https://www.sciencedirect.com/science/article/abs/pii/S0017931008006169
- Grespan et al., A comprehensive numerical study on heat transfer and friction characteristics of offset-strip fins, Applied Thermal Engineering.
- Vangeffelen et al., Macro-Scale Modeling of Compact Heat Transfer Devices with Offset Strip Fins, KU Leuven.
- Manglik and Bergles, offset strip fin correlations, 1995.
- Park and Jacobi, louvered fin correlations, 2009.
- Khan, pin fin heat sink model, 2004.
- Yovanovich, Thermal Resistances of Circular Source on Finite Circular Cylinder, 2003.
Copies of the open sources are in src/.

## Files
- 013-liquid-cooling-fin-block/RESULT.md
- 022-self-refilling-lanes/RESULT.md
- SUMMARY.csv
- private/COMBINATIONS-PRIVATE.md
- common/recompute_pilot.json, common/validation.json, common/combinations.json
- run_all.sh

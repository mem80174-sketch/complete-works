# Scale ranges — smallest to largest, every invention and key component

[Chat quote omitted]

**17 November 2026, America/Los_Angeles.** Private. Not a filing. project,: “.” Independents 1–14 stay floorless. Trade secrets (recipes, US-only line) stay out. Nuclear stays in its folder.

## Chip / optical stack and CPU package v2

The optical CPU package v2 is the same computing package (a processor plus the memory towers and later methods), not a new CPU core. It uses this same scale range.

| What | Smallest already supported | Largest already supported | Where it lives |
|---|---|---|---|
| Form factor | Handheld or wearable package, or a single-tower package and a die-to-die or processor-to-processor optical link | Tray or rack (12–24 sites, claim 62); multi-rack campus use; vacuum, space-facing, or orbital enclosure (claim 81, PPA-5 addendum) | §24.1 items 12–24; claims 58–62, 81; CONCEPT §26, §28 |
| Memory towers per package | 1, 2, or 4 (claim 59, reduced-stack) | 1 to 48 inclusive (claim 58); 4 to 24 (claim 60); a first radial ring of 24 to 48 (claim 61) | claims 58–61; FIG. 15, 27 |
| Data width / lanes | At least one optical lane, or 1 bit; named 1–64, 300, 800, 1,080 | 16,384 bits; named 2,048 / 4,096 / 8,192 / 12,288 / 16,384 | claims 48–52; `WIDTH-LOW-LADDER.md` |
| Cooling | Package or base pump or heat path; no rack CDU required in a handheld, wearable, or small drone | Tray pump; rack CDU; taller loop outside the tower; campus or facility loop; space radiator | claims 159–161, 167–168, 173; FIG. 20, 21, 38, 40 |
| Power hook-up (application / modelled, not a new circuit) | USB or barrel / power jack; laptop adapter cap already used in the small-stack screen (150 W); USB-C PD classes already screened (100 W / 240 W) | Home or office outlet (1.44 kW / 1.92 kW circuit caps in the screen); dryer-outlet circuit cap (5.76 kW, circuit only); tray, rack, or campus facility power; space-facing enclosure power | §24.1 item 21 (the 3:21 AM); `results/t2_small_stacks_screen.md`; PPA-4 / PPA-5 as place-of-use only |
| Components | One storage element; one optical lane; one tile sorted before bonding (claim 96); one replaceable tower (claim 99) | Stacked dies in a tower; up to 48 towers in a package; 12–24 packages at a rack; many racks at a campus | claims 1, 48, 58, 62, 96, 99 |

Modelled small-stack walls already in the t2 screen (assumptions labelled there, not new SKUs): some 1-tower or 4-tower families fit the 150 W laptop cap and the 240 W USB-PD class; 100 W at width ≥ 2,048 bits had no fit in that screen. Full as-built T2 packages still do not fit the 1.44 kW outlet. Those results are reused, not rerun as new physics.

## Factory methods

| What | Smallest | Largest | Where |
|---|---|---|---|
| Latch-count test and known-good sort | A single tile | Tiles bonded into a tower | claim 96; FIG. 25 |
| Optical loopback at test | One first-and-second path pair | The same method on a finished tower | claim 97 |
| Activity-signal feed to a test thermal head | One storage element’s activity signal | A test or burn-in apparatus for a tower or package | claim 98 |
| Replaceable optically-coupled tower | One tower uncoupled and replaced | A package with 1 to 48 towers, each replaceable the same way | claim 99; FIG. 30 |
| Co-fired ceramic carrier | A carrier for one tower, arrangement level only | A carrier with coolant or vent channels in a larger package; recipes stay secret | claim 100 |
| Fab-park context (provisional 2) | One fabrication building | A pre-permitted park of several fabs with shared utilities (PPA-6) | PPA-6; not a sixth chip method |

## Original 6 (provisional 2) — ranges already in those drafts

| Invention | Smallest already described | Largest already described |
|---|---|---|
| PPA-1 service / care vehicle | A towed test body carrying the same work bay and interlocks | A single self-propelled long body; a body that carries both a service bay and a care space |
| PPA-2 cold-core floating module | One floating module / warm-zone pontoon as already described | A floating platform of such modules, as already described (no new length invented here) |
| PPA-3 lightweight hull | A strength-governed region of a hull shell | A large floating structure using the already-described plating and sandwich panels |
| PPA-4 power-and-compute campus | A factory-built compute block already exemplified at about 50 MW IT and about 350 racks; firm generators in units of 25 MW to 50 MW | A campus whose example IT load is 1 GW, with firm generation, solar, and batteries as already written |
| PPA-5 orbital compute and return packs | One solar-powered compute block; a charged pack delivered to one destination | Dawn-dusk sun-synchronous orbital use; delivery to a lunar surface, Mars surface, spacecraft, or orbital tug, as already written |
| PPA-6 fab park | One semiconductor fabrication building from the kit | Several fabs on one pre-permitted site with a shared gas island and park-wide permits |

Computers on those systems may use the chip package at the chip scale range above (the 17 Nov cross-invention addendum). No new vehicle, hull, plant, or orbital mechanism was added.

## Nuclear (this folder only)

| What | Smallest already described | Largest already described |
|---|---|---|
| Site use | Small or remote computing-site electricity (high-level field already listed) | Firm site electricity for a computing campus or hall; optional process heat; pairing with campus cooling loops |

No reactor-core, fuel, enrichment, weapons, space-nuclear, or radioisotope scale is added or claimed. The chip provisional stays separate.

## What was not added (choices or holds)

- A new millimeter housing size, wearable strap, or phone body (that would be new hardware).
- A named “chiplet product SKU” or a new chiplet architecture (die-to-die links are already described; a new chiplet product is a choice if required one in the words).
- Importing t2 screen wattages or TB/s figures into the claims as guaranteed product ratings.
- A new CPU core or a new qubit, which remain choices.
- Nuclear-core sizing.

*Source:* 17 Nov 2026, as quoted above, applied only to embodiments and components the owner already described (single-lane 10:04 AM; 1/2/4 towers 3:43–3:46 AM; USB / outlet / dryer 3:21 AM; rack including all four 4:21 PM 16 Nov; campus and orbital in the original 6; space-facing and climates already claimed).

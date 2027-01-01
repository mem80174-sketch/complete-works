# 001 HoldGate and TwinPath (#7 to #10)

## Versions retained

- Nov 12 core: light replaces wires in memory stacks. One source is split into a short path for the more common value and a long path for the other. Storage at the top holds values so the source does not fire every time.
- Timing variants kept as options: extra bounces or folding, flipping 0 and 1, and using the top storage to line bits up.
- Path selectors kept as options: passive silicon nitride paths and a switching lithium niobate prism, plus non-prism steering (polarization, movable lenses, shaped paths, heat, chemical or material changes, sound, flood gates).
- Placements: standalone, on top of the GPU, beside the GPU.
- Base design (Nov 16): all three base materials with glass core preferred; paths on every lane and inside endpoint tiles; all three latch placements with receiving end plus hub tile preferred; tray lasers with rack backup preferred; 12-site and 16-site racks.
- Tiers: Commercial, Military, Private, with Private best. Within them cheapest and fastest to make, middle and best. Six sizes per generation. Three tier trees: flagship, all-the, and common-material replacements.
- Small builds: workstation, edge and laptop using fewer or smaller stacks, on USB-C, barrel, 120 V and 240 V.
- Later add-ons: more TwinPaths (quad, 6, 7, 8) and more or stacked HoldGates; HoldGates at congestion points; a prism inside the HoldGate; converter pairs around gates.
- Straight light-only path, fed into the cup and ricochet hybrid.
- Reuse elsewhere: LightGate (dossier 018), the zero-drift tensor engine (dossier 027), the 3D conical X-hub (dossier 030), the two-note trumpet, displays and quantum computers.

## Latest complete design

Purpose: a memory and interconnect package that moves data between processor and memory stacks by light instead of thousands of wires, and saves energy by firing the light only when a value changes.

Components and connections:
- Light source: tray lasers with a rack backup laser, delivered by fiber only to the base of the package. Pulsed firing is coordinated with the storage latch. Alternate sources (gas laser, ordinary light, heat) stay as options.
- Base: glass-core interposer and package board carrying the processor and the memory towers. Base lanes run across it to endpoint tiles.
- TwinPath: a path pair between the same two ends. The more frequent value takes the short path and the less frequent takes the long path. An assignment function picks the value. Extra pairs and multi-path versions (4 to 8 paths) are options.
- Tower: stacked memory dies with a prism or turning element on each layer. Each layer gets its own color. The route runs up a central shaft about a third of the way and then out to the edges. Towers sit on or beside the processor, in hexagon, honeycomb or other shapes.
- HoldGate: a latch, preferably at the receiving end with the hub tile on top of the tower, that holds a value until a different one arrives and gates the laser. It can also hold bits to line up timing. Later forms put HoldGates at congestion points, put a sampling prism inside, and add value assignment and simple conversion.
- Timing and steering options: shutters, a cycling set of lenses and apertures, opening a gate one step early, reflective coatings, multiple prisms.
- Gate and feed options: a splitting converter before a gate and a reinstater after it, reversed lane widths, cooling and boosts at the gate, pocket stores that burst, recapture of unused bits and energy.
- Cooling and power: in-stack and side cooling, vented case, heat plus electric pump, heat reuse into storage, fanless builds.

Tiers: C commercial, M military or middle, P private and best, each with several options inside. Higher tiers should be backward compatible with lower ones.

Works with: Cone intake, Multi-lane signal paths, Rack-edge storage, Material regions and rack frame, Control layer, Flood, empty and seal enclosures, Color-coded optical processor core (which sits at the processor site), Super cable and Superunit, H-tree superlink, Liquid cooling fin block, Four-mode computing (KV cache, storage only, compute only and mixed modes), and LightGate.

## What is in the filed text

- Filing of 11/23/2026 (64/205,038), T/07.txt:14-51: Core description: hold until change, laser gated on change, and the more frequent value on the shorter path.
- Filing of 11/23/2026 (64/205,038), T/07.txt:52-156: Claims 1 to 25.
- Filing of 11/23/2026 (64/205,038), T/07.txt:157-260: Supplemental embodiments: holding at congestion points, prism inside the holding element, nested conversion core, pulses, fade capsule, endpoint stages, claims 26 to 34.
- Filing of 11/24/2026 (64/206,028), T/17.txt:456-500: Hold-until-change deskew on clock spokes, and a text restatement of the package drawings: one-third-then-edges placement, cycler, bounce or fold delay, one-window-early gate, hybrid pump, flood gate, tower replacement checks.
- Filing of 11/30/2026 (64/209,196), T/21.txt:732-1048: Parts tables for the package, rack, paths, latch, cooling, control and tower shapes.
- Filing of 11/30/2026 (64/209,196), T/21.txt:1049-1078: Tier variants and assembly order.
- Filing of 11/30/2026 (64/209,196), T/21.txt:1079-1629: Individual names for grouped drawing numerals.
- Filing of 11/30/2026 (64/209,196), T/21.txt:1671-1680: Claims 7 and 8 on building the package.
- Filing of 12/01/2026 (64/209,401), T/28.txt:326-954: Catalog entries for many Nov 20 to 21 add-ons: optical-store read-out, QR codes, optical spinner, multiple prisms, reversed lanes, gate cooling, warehouse-style stores, recapture.
- Filing of 12/01/2026 (64/209,409), T/31.txt:742-745: Catalog entry for a pulsed laser coordinated with the top storage latch.
- Filing of 12/01/2026 (64/209,410), T/32.txt:280-282: Catalog entry for the cup and ricochet hybrid rerun against the light-only path.
- Filing of 12/19/2026 (64/224,714), T/38.txt:55-929: Part A: consolidated parts table and assembly sequence.
- Filing of 12/19/2026 (64/224,714), T/38.txt:4889-5014: Build chains and licensing tiers.


## Missing or altered

- The Nov 23 text (T/07.txt:14-51) states the behavior only. The tower, prism, shaft and base construction is described in later filings (T/17.txt:470-500, T/21.txt:732-1078). The construction is the design and was not held.
- Drafting notes were left in the filed text: T/21.txt:1058-1078 carries bracketed optional design choice notes, and T/38.txt:710 onward still has one and repeats 'The filed FS-A specification text states no making order'. 
- Using the top storage to line up bits from the short and long paths is not stated for the data paths in T/07 or T/21. A related deskew element for clock spokes is in T/17.txt:456-469. A light path synced with a slower energy path is at T/07.txt:201-203.
- Multi-path versions with 4 to 8 paths between the same ends and stacked or rotated HoldGates appear only as extra path pairs and stacked or rotated paths (T/21.txt:847-849). These are the ideas, and no record shows held them. Additional path pairs are also at T/09.txt:38, and an 8-door HoldGate exit bay is at T/60.txt:792-795.
- Two or one extra HoldGate linked to meet in the middle with the same value was not found in the filed texts. This is the idea, and A doubled merge-side HoldGate reconciler is at T/60.txt:128-129.
- The graphite sheet wrap around the memory tower chosen on card@4174 was not found for this package. The wrap was already in the drafts and the thickness and sides were optional card options. Graphite sheet data sits in the private trade-secret catalog (04-trade-secrets/trade-secrets-private/TIER-CATALOG-TRADE-SECRETS-PRIVATE-2026-11-20.md). Graphite sheets for other hosts are at T/37.txt:1130 and 1454.
- Keeping the light paths from interfering with each other is not stated in T/07, T/21 or T/38. A prism-face spacer against interfering light is in T/32.txt:112-130. This is the idea, and Spacing so one pulse's spread does not overlap the next is at T/07.txt:198-201.
- Tiers in T/21.txt:1049-1057 are labeled cheapest, in-between and best. T/38.txt:4965-5014 uses Entry, Mid and Top licensing tiers rather than the Commercial, Military and Private tiers. T/17.txt:499-500 names commercial, government or fieldable, and private lines. 
- Optical time reflection, which listed to apply across the items, is in the combine run was not found in the filed texts. Optical time reflection is a published effect listed to apply to the items. 
- Christmascene carbon, which listed to add to everything, appears in the air-gap gate filing (T/35.txt:82) and its follow-on, not in this package. Christmascene is the idea and it was not held.
- Backward and forward compatibility between tiers is not stated for this package. This is the idea, and Related text elsewhere: several filings say every lesser tier stays a selectable option (T/31.txt:130), T/38.txt:5001 says retrofit parts stay compatible with Tier 1 to Tier 3, and T/55.txt:349 preserves lesser tiers on a compatibility retention bus. The two-way compatibility described is not stated as such.
- The meshing and swiveling teeth are filed with the containment system (T/15.txt:260), not with this package. This is the idea and was not held.

## Assumed values (not measured)

- Given value: 2000, 2250, 2500, 2750 and 3000 bit steps; about 16,000 and 8,000 bits as targets; a third of the way up for the shaft; claim floor down to one light lane; six sizes per generation; 4 to 8 paths.
- Assumed value: All filed dimensions and ranges in T/21: 120 x 150 mm and 150 x 180 mm packages, 8 to 16 dies, 5.0 um waist, 2.6 um mode radius, 20 to 40 um tile pitch, 12 to 24 rack sites, 4:1 footprint, 20 or 30 percent hollow core. Also the laser powers, TB/s and heat figures in the early models.

## Parts, assembly and drawings

Parts and assembly: T/21.txt:732-1078 and T/38.txt:55-929. Drawings: (FIG. 1).

## Scope note

Read all 1065 rows tagged to this entry in the source map, searched all rows for HoldGate, TwinPath, split path, prism, latch and HBM, and checked ALL-tagged design changes. Quoted 183 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 3567), (row 4646). Rows about the reactor and other excluded subjects were left out. Many tagged rows are shared with the Device add-on catalog; the ones that change this package are quoted.

## Test inputs

- Intended purpose: Move data between a processor and stacked memory optically with less energy per bit and less heat than wired HBM.
- Metric that matters: Total energy per bit delivered (laser, modulation, detection, latch and conversion included), bandwidth per package, and stack temperature, on realistic traffic.
- Strongest real-world alternative: HBM4 on a silicon interposer, and co-packaged silicon photonics links, with data-comparison write or Flip-N-Write on the memory side.
- Versions to test separately: HoldGate alone; TwinPath alone; the combined tower package; the later add-ons one at a time.
- Combinations from the full day-one set: A request covered to reuse heat as an energy source and to build the whole piece of equipment with the tech. Partner inventions named in the design: Cone intake, Multi-lane signal paths, Rack-edge storage, Material regions and rack frame, Control layer, Flood, empty and seal enclosures, Color-coded optical processor core (which sits at the processor site), Super cable and Superunit, H-tree superlink, Liquid cooling fin block, Four-mode computing (KV cache, storage only, compute only and mixed modes), and LightGate. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work/prism-concept/base-v6/sims/base_v6.py; 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work/prism-concept/prism_lineup.py; 09-tests-and-sims/fair-retest-2026-12-29/batch1-reviewed/14-twinpath/tp2.py

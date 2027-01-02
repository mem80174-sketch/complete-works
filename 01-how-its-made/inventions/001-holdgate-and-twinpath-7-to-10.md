# HoldGate and TwinPath (#7 to #10)

Moves data between processors and memory with light, sending an optical signal only when a value changes.

[All inventions](../../README.md) | [Build guide](../25-standalone-holdgate-optical-and-gel-compute-BUILD-GUIDE.md) | [Specification](../../02-filed/07-optical-memory-that-only-updates-when-the-value-changes-and-fast/spec-07.txt) | [Full dossier](../../02-filed/_dossiers/001-holdgate-and-twinpath-7-to-10.md)

## How it works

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

## Parts, materials and assembly

Parts and assembly: [Spec 21, lines 730-1075](../../02-filed/21-parts-lists-and-build-methods-for-the-vehicle-hull-campus-orbita/spec-21.txt#L730-L1075) and [Spec 38, lines 55-929](../../02-filed/38-follow-on-parts-tables-and-assembly-order-for-eleven-earlier-fil/spec-38.txt#L55-L929). Drawings: (FIG. 1).

## Versions, options and tiers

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

## Specification details

- [Spec 07, lines 14-50](../../02-filed/07-optical-memory-that-only-updates-when-the-value-changes-and-fast/spec-07.txt#L14-L50): The invention
- [Spec 07, lines 52-155](../../02-filed/07-optical-memory-that-only-updates-when-the-value-changes-and-fast/spec-07.txt#L52-L155): Claims
- [Spec 07, lines 157-258](../../02-filed/07-optical-memory-that-only-updates-when-the-value-changes-and-fast/spec-07.txt#L157-L258): SUPPLEMENTAL DESCRIPTION  -  FURTHER EMBODIMENTS (ADDED NOVEMBER 22, 2026)
- [Spec 17, lines 456-500](../../02-filed/17-color-coded-optical-processor-core-multi-lane-signal-converter-a/spec-17.txt#L456-L500)
- [Spec 21, lines 730-1044](../../02-filed/21-parts-lists-and-build-methods-for-the-vehicle-hull-campus-orbita/spec-21.txt#L730-L1044)
- [Spec 21, lines 1047-1075](../../02-filed/21-parts-lists-and-build-methods-for-the-vehicle-hull-campus-orbita/spec-21.txt#L1047-L1075)
- [Spec 21, lines 1076-1624](../../02-filed/21-parts-lists-and-build-methods-for-the-vehicle-hull-campus-orbita/spec-21.txt#L1076-L1624)
- [Spec 21, lines 1668-1677](../../02-filed/21-parts-lists-and-build-methods-for-the-vehicle-hull-campus-orbita/spec-21.txt#L1668-L1677): Claim: A method of building an optical memory computing package
- [Spec 28, lines 306-862](../../02-filed/28-catalog-of-rack-signal-path-and-compute-variants-added-to-earlie/spec-28.txt#L306-L862)
- [Spec 31, lines 673-676](../../02-filed/31-list-of-about-230-short-variant-and-adopted-idea-entries-for-ear/spec-31.txt#L673-L676)
- [Spec 32, lines 257-259](../../02-filed/32-protective-spacer-on-a-prism-face-plus-about-127-short-variant-e/spec-32.txt#L257-L259)
- [Spec 38, lines 55-929](../../02-filed/38-follow-on-parts-tables-and-assembly-order-for-eleven-earlier-fil/spec-38.txt#L55-L929): PART A - OPTICAL MEMORY PACKAGE, RACK AND COOLING SYSTEM
- [Spec 38, lines 4888-5012](../../02-filed/38-follow-on-parts-tables-and-assembly-order-for-eleven-earlier-fil/spec-38.txt#L4888-L5012): ADDENDUM - THREE-STAGE BUILD CHAINS AND PRODUCT AND SCALING TIERS

## Test data

[Test data for this invention](test-data/001-holdgate-and-twinpath-7-to-10.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Invention pages](README.md) | [Next: Cone intake (#438)](002-cone-intake-438.md)

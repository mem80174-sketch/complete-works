# SUPERUNIT + — #265 HSUPUNIT1: rack board + super cable + chambers, best-fit chamber shapes, wrap-around boards

As of, America/Los_Angeles. 100% the project. review is not a co-inventor. Nothing filed. New unique row #265 / HSUPUNIT1. Unique rows 1–265, no gaps. Official leftovers not moved. 2.8 is the energy-door pass bar (internal units).

## Verbatim

 : "."

 : "."

: ingest note, never-issued unless found. Not invented.

## 1. The rack board piece — found

**Row #11 — "Base, interposer and package board done with the methods"** (registry knob INV-011, packaging, needs_sim).
- The words: "[logB-4142]" (memory-verbatim #0076; the inventions master logs it in the 13 Nov IDEA log, and the words master stamps it).
- The same cluster extends it to the whole board, equipment and rack, Mon Nov 16 2026: #0487 4:17 PM "?", #0489 4:18 PM "?", #0491 4:21 PM "Yes all 4 including rack", #0492 4:24 PM "".
- HBM invention: #7 prism optical memory/HBM (12 Nov; #0328  "Hbm4 has how many stacks"). So #11 is "a bit after the hbm invent". The owner also lists "rack boards" among the inventions (#1223).
- Related, pulled in: #12 rack power/cooling (tray lasers + rack backup), #13 copper/base for heat, #72 hex/honeycomb stacks, #152 shape menu (//), #153 container-as-rack, #154 per-component housings in shared medium (drain-and-open), #146 flood/empty/seal, wall feed + hex tiles with gel/fluid channels, #0631 vented cooling case, #249 straight-through to rack.
- Filed context: functional rack frame in FS-E 64/205,075; containers, shape menu, container-as-rack, wall/floor racks, housings, flood/empty/seal in FS-G 64/205,090. The #11 board itself is not described by name in any filed text (keyword check), so PPA-16 now carries the superunit.
- **Confirmed by project,:** "." J8 resolved: #11 is the rack board. Upgrade logged as #266 (RACKLINK--2026-11-24.md).

## 2. Superunit (#265)

#11 rack board (the base, the board, the whole piece of equipment and the rack) is folded into the #264 super cable. The chambers (#262/#263) hold or carry the board pieces. Rack boards wrap around the cable and chambers. Chambers are shaped to best fit (hexagon, capsule, whatever fits) for the cable cross-section and for the room or enclosure. The superunit piles up inside the space, taking over the rack's job (#153). Full super combine, day one through: all words, rows 1–265, picks 1 and 3 (all three still tried), sketch, all mats. Combined by inclusion and registry pull, not an invented 265×265 numeric matrix. Syldrun is control only.

## 3. Chamber-shape sweep (sized from the shape via public math)

Area fraction of a cross-section filled by whole chamber cells of size s (brute-force lattice count; the cell sizes are a hypothetical sweep, not the measurements). The rest is boundary loss, which can hold fills, gels, or channels.

| Space (cross-section) | s | square | hexagon | capsule / round (hex-arranged) | annular ring sectors |
|---|---|---|---|---|---|
| 40ft HC container 2.35×2.69 m | 0.10 m | **0.946** | 0.926 | 0.839 | — |
| 40ft HC | 0.25 m | **0.890** | 0.856 | 0.792 | — |
| 40ft HC | 0.50 m | **0.791** | 0.788 | 0.746 | — |
| 20ft container 2.35×2.39 m | 0.10 / 0.25 / 0.50 | **0.942** / **0.901** / 0.712 | 0.922 / 0.819 / **0.771** | 0.850 / 0.743 / 0.699 | — |
| the hexagonal case (R 1.2 m, hyp.) | 0.10 / 0.25 / 0.50 | 0.895 / 0.802 / 0.601 | **0.926** / **0.825** / **0.637** | 0.833 / 0.800 / 0.630 | — |
| the round case (R 1.2 m, hyp.) | 0.10 / 0.25 / 0.50 | 0.900 / 0.788 / **0.663** | 0.913 / **0.814** / 0.622 | 0.839 / 0.749 / 0.608 | **1.0** / 0.694 / 0.694 (1.0 only when ring thickness divides R) |
| wall unit slab 0.6×2.7 m (hyp.) | 0.10 / 0.25 / 0.50 | **0.963** / **0.772** / **0.772** | 0.834 / 0.668 / 0.668 | 0.829 / 0.545 / 0.364 | — |
| open room 10×3 m (hyp.) | 0.10 / 0.25 / 0.50 | **0.967** / **1.0** / **1.0** | 0.963 / 0.893 / 0.794 | 0.886 / 0.841 / 0.766 | — |
| super cable cross-section (s = R/5, R/2.5, R/2) | — | 0.789 / 0.611 / 0.557 | **0.805** / **0.706** / **0.620** | 0.750 / 0.640 / 0.563 | **1.0** when ring thickness divides R |

Public 3D ceilings: hexagonal prisms and boxes fill space completely (1.0). Equal spheres FCC/HCP 0.7405 (simple cubic 0.5236). Aligned capsules in hex columns, end to end (lower bound, no stagger) reach 0.756 at L=2r, 0.831 at L=6r, and 0.879 at L=20r, toward the 0.9069 long-cylinder limit.

**Best shape per space:**
- **Rectangular containers (20ft/40ft), wall unit, open room:** box / square-section chambers win, with hexagonal prisms a close second at small cells (within about 2–4 points). Hex can edge ahead when the cell is large relative to the space (20ft at 0.5 m).
- **The hexagonal cases:** hexagonal chambers.
- **The round / best-fit cases and the super cable cross-section:** wrap-around annular ring sectors. They tile a round section exactly when ring thickness matches the radius, and they are literally wrap-around. Hexagons are the best straight-sided shape there.
- **Flooding and gel-packing setups (#146/#154):** capsules or spheres. They leave 9–26% of the volume as the circulating medium by design (fill = cooling). Long capsules pack denser than spheres.
- **Mixed:** square/hex in the core and capsules or ring sectors at curved edges, under "whatever shape fits best".

## 4. Can the superunit replace racks? (40ft high-cube container, 76.1 m³ internal, public approx. dims)

Standard 19-inch racks (EIA-310: 482.6 mm panel, 1U = 44.45 mm, 42U), common 0.6×1.2 m footprint, one row plus a service aisle. The aisle, end-zone and channel/access fractions are labeled assumptions, not the numbers.

| run | racks: equipment volume / share | superunit: equipment volume / share | ratio |
|---|---|---|---|
| worst | 15 racks, 10.8 m³, 14.2% (aisle 1.15 m, end zone 3 m, 0.8 m deep gear) | 17.3 m³, 22.8% (0.5 m hex cells, 30% gel/fluid channels, 45% access kept) | **1.6×** |
| mid | 16 racks, 13.0 m³, 17.1% | 34.7 m³, 45.7% (0.25 m hex, 20% channels, 20% access) | **2.7×** |
| best | 18 racks, 16.2 m³, 21.3% | 59.4 m³, 78.1% (0.1 m box cells, 10% channels, no aisle —  drain-and-open service) | **3.7×** |

**Verdict: yes on geometry.** In a standard rectangular container the superunit can hold about 1.6–3.7× the equipment volume of a 19-inch rack row, so it can potentially replace common racks, as noted. Honest limits (OPEN / needs_sim): heat and power per volume rise as density rises (#72 note: packing = min(geometry, thermal, power-feed)). Real service access, structure and weight, fill and channel fraction, and part sizes are unmeasured. This is a total-volume / TOTAL-delivered effect and moves no official efficiency leftover.

## 5. wrap-around — hop distance (public geometry vs 19-inch racks)

Same 672 parts (16 racks × 42U, mid case). Each part is a 1U-equivalent volume (0.0172 m³; 0.258 m cube edge). Hop = distance from the nearest cable or trunk point to the part centre. Direct = a single straight segment that passes through no other part.

| run | 19-inch racks avg / max hop, direct share | wrap-around avg / max hop, direct share |
|---|---|---|
| worst | 6.23 m / 11.65 m, 0.15% (one trunk enters at container end, overhead) | 0.54 m / 0.90 m, 15.9% (cable R 0.25 m, 4 m wrapped, 75% ring fill, 4 rings, no channels) |
| mid | 1.73 m / 2.65 m, 2.4% (overhead tray, drop at each rack top) | 0.40 m / 0.65 m, 23.1% (R 0.10 m, 8 m wrapped, 90% fill, 3 rings) |
| best | 0.45 m / 0.45 m, 100% (vertical bus in every rack rear) | 0.36 m / 0.65 m, 86.5% (R 0.05 m, 10 m wrapped, full fill, staggered tiles with radial gel/fluid channels —  offset +  channels) |

Reading: against typical overhead-tray racks, wrap-around cuts average hop about 4× (mid) to over 10× (worst) and shrinks the maximum hop the same way. Against the best rack practice (a vertical bus in each rack) average hop is still about 20% shorter, but that rack layout gives every part a straight path (100%) versus 86.5% for wrap-around with channels. So "go straight to it a lot" holds, and "always" needs the channels. Inner rings block outer rings unless the tiles are staggered with radial channels. Path length relates to loss and latency, but real per-metre loss is not measured, so no official number moves.

## 6. Worst / mid / best with the counters

- **Heat density rises with packing.** Worst: hot spots, superconducting quench. Mid: gel/fluid channels , flood/empty/seal (#146), chamber cooling (#263). Best: plus the pick 3, recapture of leftover only (under 100%). OPEN.
- **Service access with no aisles.** Worst: you must keep aisles (worst run above). Mid: partial access. Best: drain and open the chamber . OPEN.
- **Inner rings block outer parts.** Counter: staggered tiles with radial channels (offset,  channels); hops, drop-in.
- **Shape misfit at boundaries.** Counter: whatever shape fits best, mixed shapes, ring sectors, fills in the gaps .
- **Power feed to everything.** Counter: the cable runs past every part; wall feed ; outside cable to the energy door (#264).

## 7. Official leftovers — unchanged

Energy door 1.875 vs the 2.8 pass bar (internal units), ev mid-edge 1.609, path 1.167, store-feed 1.198 / 1.258, stack 1.969, CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238, #238 29.792 of 32, caps 32 and 20. Moved: none. Packing and hop distance are geometry. They are not measured efficiency closes.

## 8. Choices (brand-new, not the — kept out of the drafts)

CHOICE 1 (not the words): a 19-inch-rail adapter face on a superunit block so it can retrofit into existing rack rooms during a transition. Not in PPA-16.

## 9. PPA-16

Superunit, best-fit chamber shapes, wrap-around boards, and shape-per-space results were added to the PPA-16 draft: spec section 8.15, FIG. 28–31, claims 43–50. Nothing filed.

## 10. Lawyer flags

- Rack-board identification (#11): confirmed by project (~99%).
- Container dims, 19-inch rack dims, and packing ceilings are public. Swept cell sizes, aisles and fractions are labeled assumptions. No measured values are claimed.
- FS-G (64/205,090) and FS-E (64/205,075) already cover container-as-rack, the shape menu, housings and the functional rack frame, so check claim overlap. PPA-16 adds the rack-board-in-cable superunit and wrap-around boards.
- Heat and power density limits must be disclosed honestly. Do not claim a measured density.

Claims md5 unchanged: True (v9 66a68b41822707b683d1d50b45e4b952, v10 1db53e092f737cdc07fc9c4b201daad5, v11 bf97ece11552815f8a1fc79c07d5f85e).

## Cards


Data: SUPERUNIT--2026-11-24.json; script s4b_superunit_.py. Official leftovers unchanged. Nothing filed.

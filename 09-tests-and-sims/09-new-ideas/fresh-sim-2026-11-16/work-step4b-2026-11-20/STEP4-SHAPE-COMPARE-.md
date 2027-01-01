# Step-4 shape comparison — (hex vs spheres vs web vs forest)

Written: | America/Los_Angeles. PRIVATE. For project only. NOT A FILING.

This is a geometry and packing estimate on public textbook figures, using the same warehouse baseline as (150,000 sq ft, 36 ft clear; usable volume 112508.4949 m³). It is not a full-system measured ev. Adopted headlines are unchanged. CARD1, CARD2, SYL-S1, and SYL-S2 stay open. The sealed energy-door card is not answered here.

 correction: “start with” hexagons meant begin tests with that shape, not that hex is best. The shape menu is open. This sim does not assume hex is best, and it does not declare a single winner.

## Packing (equal units, public figures)

| Shape | Solid fraction | Inherent coolant void | Status |
|---|---:|---:|---|
| Space-filling tiles (equal-area hex or rectangle) | 1.00000 | 0.00000 | computed |
| Hex-packed equal cylinders | 0.90690 | 0.09310 | computed |
| Equal spheres, FCC / HCP | 0.74048 | 0.25952 | computed (public Kepler / FCC, π/(3√2)) |
| Equal spheres, simple cubic (comparison only) | 0.52360 | 0.47640 | computed |
| Non-uniform spheres (the stated sizes) | — | — | needs_sim (can exceed 0.74048; no size mix given, no number invented) |
| Web / string | — | — | needs_sim (topology, not a unique packing lattice) |
| Forest / tree | — | — | needs_sim (topology, not a unique packing lattice) |

Hex tiles and rectangles of equal plan area both tessellate at 100%. The public “hex takes less space than squares” figure of 15.470% more units applies to packing equal *circles* (or cylinders) on a hex lattice versus a square lattice, not to space-filling tiles.

Web and forest can still be the coolant, power, or structural path through any of these packings. That use is not given a packing number here.

## Cooling / heat transfer (geometry only)

- Equal-sphere FCC leaves about 25.95% connected interstitial volume that can carry the cooling fluid. That is a real immersion-cooling benefit, and it costs packing density versus space-filling tiles.
- A sphere has the minimum surface area of any body of a given volume. For one 1.284 m³ housing, fully wetted surface is 5.7130 m² for a sphere, 7.9640 m² for the rectangular rack (1.394× the sphere), and 7.2492 m² for a regular hex prism of the same footprint and height (1.269× the sphere).
- Inter-sphere transfer through the shared fluid is a real public heat-transfer path (Fourier / conductive or convective medium). A rate or heat-transfer coefficient is not invented; that stays needs_sim until a fluid and a temperature / flow budget are named.
- No cooling “winner” number is declared.

If a standard rack envelope is inscribed in a sphere, box/sphere volume = 0.18986, so the packed component fraction at FCC is only 0.14059. That is a harsh case (a tall 42U box inside a sphere) and is shown for honesty, not as the intended design. Thin-shell housings fitted to each component, filled at the same typical 0.60 used for racks, pack to a component fraction of 0.44429. Mixed sizes stay needs_sim.

## Warehouse-baseline capacity (warehouse)

**11163 units baseline → 87110 units the-design geometry max (space-filling tiles, 5 levels, no aisles) → ~16720 realistic after cooling / power / serviceability derate (aisles retained, 2 serviceable levels).**

Parallel geometry estimates, same warehouse, rack-equivalent unit volume 1.284 m³:

- Equal-sphere FCC geometry max: 64883 units (sphere diameter 1.3485 m). With the same 1.20 m aisle-retained floor as the baseline layout and 2 serviceable levels: 16531 units. A looser 25% corridor check is 19352 at 2 levels, or 48662 at full usable height (FCC voids already count as coolant); that looser check is not mixed into the official realistic comparison.
- Hex-packed equal cylinders geometry max: 79465 units. With the same aisle-retained floor and 2 serviceable levels: 20247 units.

These are geometry packing estimates, not a measured ev. They do not move leftover 1.167, store-feed 1.198 (generous 1.258), energy door 1.875 vs 2.8, or CARD1 mid 4.888 / best 18.476.

## Honest conclusion

No single best shape is declared. Solid packing favors space-filling tiles; inherent immersion void favors spheres; wetted surface per volume favors non-spheres; web / forest and mixed sizes remain needs_sim. Inventorship: the novel combo is 100% the project. Public packing fractions, immersion cooling, spherical vessels, and conductive-medium heat transfer standing alone are not the. Nothing filed.

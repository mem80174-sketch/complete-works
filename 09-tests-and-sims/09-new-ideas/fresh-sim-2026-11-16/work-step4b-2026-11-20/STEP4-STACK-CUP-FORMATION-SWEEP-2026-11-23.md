# Step-4 packing sweep — — #258 HSTACKCUP1

As of, America/Los_Angeles. 100% the project. review is not a co-inventor. Nothing filed. No drawings or claims changes this run.

## 1. Which build

Primary: unique row **#258 / HSTACKCUP1** (stacked-cup packing of path carriers). Not ambiguous. ’s “grp of 4 to carry one” and “the cars on top” match the words.

- **** (America/Los_Angeles): “.”
- **** (America/Los_Angeles): “.”
- **** (America/Los_Angeles): “.”
- **** (America/Los_Angeles): “.”
- **** (America/Los_Angeles): “”

Related, not the referent of the 4-carry-1 cup:

- #148 / is the earlier cars-on-path throttle metaphor (walk / bike / car through traffic), not the 4-carry-1 cup.
- #259 / – puts no-fade fuel especially on top-layer carriers — application of the top layer, not a second cup mechanism.
- #260 / – is the store-feed dock / moving-window load of already-logged stacked-cup groups.
- is Syldrun traffic-lane coordination, not the cup.

This is a packing / formation / size sweep of already-logged #258, cross-applied, not a second unique row.

## 2. Public geometry (not claimable standing alone)

Equal-size spheres, mutually touching supports in a regular n-gon. Only n = 3, 4, 5 form a raised same-size cup. n = 6 is coplanar. n ≥ 7 falls through.

| n | kind | height / r | hole margin / r | load share | still a cup if one leaves |
|---|---|---|---|---|---|
| 3 | raised_cup | 1.6330 | 0.8453 | 1/3 | False |
| 4 | raised_cup | 1.4142 | 0.5858 | 1/4 | True |
| 5 | raised_cup | 1.0515 | 0.2987 | 1/5 | True |
| 6 | coplanar_center | 0.0000 | -0.0000 | 1/6 | True |
| 7 | falls_through | — | -0.3048 | 1/7 | False |
| 8 | falls_through | — | -0.6131 | 1/8 | False |
| 9 | falls_through | — | -0.9238 | 1/9 | False |
| 10 | falls_through | — | -1.2361 | 1/10 | False |

FCC / HCP volume ceiling (PUBLIC, Kepler): 0.740480 (74.05%). Simple cubic / unnested column: 0.523599 (52.36%). With labeled gap assumptions: mid 10% → 0.556334; worst 20% → 0.428519.

Square 4-cup nesting in 3D is the (100) view of FCC, so it reaches the same densest-known equal-sphere ceiling as hex / HCP layers.

## 3. Isolated group, pyramids, sides

A lone group of 4 carries exactly 1 on top, 0 on the sides without a wall or neighbor, and 0 second stacks on that single rider. A second layer above needs neighboring cups.

Square pyramids (sum of squares):

| base n | base count | on top (all upper layers) | total |
|---|---|---|---|
| 2 | 4 | 1 | 5 |
| 3 | 9 | 5 | 14 |
| 4 | 16 | 14 | 30 |
| 5 | 25 | 30 | 55 |
| 6 | 36 | 55 | 91 |
| 7 | 49 | 91 | 140 |
| 8 | 64 | 140 | 204 |

Tetrahedral / triangular pyramids:

| n | base triangle | on top | total |
|---|---|---|---|
| 2 | 3 | 1 | 4 |
| 3 | 6 | 4 | 10 |
| 4 | 10 | 10 | 20 |
| 5 | 15 | 20 | 35 |
| 6 | 21 | 35 | 56 |
| 7 | 28 | 56 | 84 |
| 8 | 36 | 84 | 120 |

A rigid wall plus two packed carriers can nest a third in the groove (public two-sphere + plane geometry). A closed half-pipe has two banks, so at most two wall-backed side columns per cross-section, plus any further carriers stacked up the bank. The exact side count needs the pipe radius and the carrier diameter (OPEN / needs_sim).

A closed ceiling can pin a top layer (the #257 /). It does not add a new geometric cup by itself.

## 4. Illustrative path windows (W, L, H in units of D; not a measured path)

Assumptions A1–A7 are in the JSON. Mid gap 10% and worst gap 20% are working assumptions, not measured Syldrun gaps. Worst also shows floor(count×0.75) as the arithmetic of one-in-four supporters gone, not a measured leave rate.

### mid window 4D × 10D × 4D

| run | formation | count | layers | packing frac in box | 1-of-4 vacant (worst only) |
|---|---|---|---|---|---|
| worst | square_fcc | 96 | 4 | 0.3142 | 72 |
| worst | hcp | 100 | 4 | 0.3272 | 75 |
| worst | simple_cubic | 72 | 3 | 0.2356 | 54 |
| worst | brick_unnested | 81 | 3 | 0.2651 | 60 |
| mid | square_fcc | 102 | 4 | 0.3338 | — |
| mid | hcp | 110 | 4 | 0.3600 | — |
| mid | simple_cubic | 81 | 3 | 0.2651 | — |
| mid | brick_unnested | 90 | 3 | 0.2945 | — |
| best | square_fcc | 174 | 5 | 0.5694 | — |
| best | hcp | 144 | 4 | 0.4712 | — |
| best | simple_cubic | 160 | 4 | 0.5236 | — |
| best | brick_unnested | 156 | 4 | 0.5105 | — |

### wide/tall 6D × 10D × 6D

| run | formation | count | layers | packing frac in box | 1-of-4 vacant (worst only) |
|---|---|---|---|---|---|
| worst | square_fcc | 216 | 6 | 0.3142 | 162 |
| worst | hcp | 231 | 6 | 0.3360 | 173 |
| worst | simple_cubic | 200 | 5 | 0.2909 | 150 |
| worst | brick_unnested | 205 | 5 | 0.2982 | 153 |
| mid | square_fcc | 300 | 7 | 0.4363 | — |
| mid | hcp | 285 | 6 | 0.4145 | — |
| mid | simple_cubic | 225 | 5 | 0.3272 | — |
| mid | brick_unnested | 250 | 5 | 0.3636 | — |
| best | square_fcc | 420 | 8 | 0.6109 | — |
| best | hcp | 409 | 7 | 0.5949 | — |
| best | simple_cubic | 360 | 6 | 0.5236 | — |
| best | brick_unnested | 366 | 6 | 0.5323 | — |

Layers vs height (large floor, 4-cup FCC and 3-cup HCP, 0 gap):

| H / D | FCC layers | HCP layers | simple-cubic layers | FCC layers @ 10% gap | FCC layers @ 20% gap |
|---|---|---|---|---|---|
| 2 | 2 | 2 | 2 | 2 | 2 |
| 3 | 3 | 3 | 3 | 3 | 3 |
| 4 | 5 | 4 | 4 | 4 | 4 |
| 5 | 6 | 5 | 5 | 6 | 5 |
| 6 | 8 | 7 | 6 | 7 | 6 |
| 7 | 9 | 8 | 7 | 8 | 8 |
| 8 | 10 | 9 | 8 | 9 | 9 |
| 9 | 12 | 10 | 9 | 11 | 10 |
| 10 | 13 | 12 | 10 | 12 | 11 |

## 5. Ranking

**Best group size:** 4.

The group of 4 as the cup unit, tiled in a square-cup nest that is the (100) view of FCC — same 74.05% ceiling as HCP / FCC (111). Fill the path window as a packed block. A lone 4-cup carries exactly one on top and cannot add a second stack on that single rider.

Why 4:

- The owner already chose it (four cars, open cup / bowl in the middle).
- Only n=3,4,5 make a raised same-size cup; n=6 is coplanar; n>=7 falls through.
- n=4 still makes a 3-cup if one supporter leaves (redundancy). n=3 does not, unless a wall stands in.
- n=4 tiles the plane and stacks to the public densest equal-sphere packing (FCC).
- n=5 is a valid but shallower cup and does not tile the plane.

Runners-up:

- 3-cup tetrahedral / HCP or FCC(111) hex layers: Same 74.05% density ceiling, tighter hole, but no leftover cup if one supporter leaves unless a wall replaces it.
- Square pyramid of 4-cups (finite tapered group, base 3 or 4): Stable taper, exact integer stacks (base 3 = 14 total, 5 above the 9; base 4 = 30 total, 14 above the 16). Fewer carriers per footprint than a filled rectangular block, better if the group hops as a unit.
- 5-cup pentagonal nest: Still a raised cup, more load share (1/5 each), but shallower, closer to falling through, and pentagons do not tile the plane.

Checked and worse or not an on-top stack:

- n=6 hexagon around a center: coplanar pack, not 'cars on top'.
- n>=7 ring: hole too wide, same-size rider falls through.
- Single column (1-on-1): no cup, laterally unstable (Earnshaw if only charge; no geometry lock).
- Simple cubic / directly stacked square or unnested brick layers: packing ceiling pi/6 ≈ 0.5236, worse than 0.7405, weaker nest.
- Isolated 4+1 only: 1 above, 0 sides, 0 second stack.

PUBLIC: equal-sphere cups, FCC, HCP, pyramids, hex, square, triangle, ring, column, brick, simple cubic. the: the path-carrier / Syldrun / charge-assist / half-pipe ricochet-hop-drop-in use of those packings (#258 and pulled rows). Optional-derived preference for a filled FCC block vs a free pyramid is a numbered choice, not a new unique row.

CHOICE 1 (optional analysis, not a new invention row): prefer a path-window-filling FCC / square-cup block of the 4-groups when the goal is count per footprint and volume.

CHOICE 2 (optional analysis, not a new invention row): prefer a finite square pyramid (base 3 = 14 or base 4 = 30) when the group must hop or drop as a unit and a taper is more stable at the edges.

## 6. Losses and the counters

- **One lower carrier leaves and the cup opens.** Worst: Rider can fall or jam if no refill. Mid: Syldrun holds spacing; a top carrier drop-in reforms a 3- or 4-cup. Best: Drop-in is already in place before the gap opens; walls also back the cup. Counter: top-down replace; Syldrun timing (control only, invents no force)
- **Packing too tight jams jumps or path flow.** Worst: Solid jam, no hop-off. Mid: 10% extra pitch (A5) plus reserved empty seats for maneuvers. Best: Syldrun 'just enough space'  with timed hops . Counter: The Syldrun spacing; hop / ricochet / drop-off; #164 / #257
- **Charge or maglev assist fades or is weak.** Worst: Treat assist as ~0; only geometry holds, and only while packed. Mid: Geometry cup + walls / ceiling do the hold; assist is optional leftover. Best: Assist may reduce contact load but is still stored energy, never new energy. Counter: Do not rely on #251 / for the official hold; recapture leftover if used
- **Earnshaw / no lateral lock.** Worst: A column or a loose group drifts or stacks tip. Mid: Cup nest + half-pipe walls. Best: Closed path (walls and ceiling) plus packed nest. Counter: half-pipe walls and ceiling; #177 / #257
- **Missed group-to-group hop or ricochet.** Worst: Spends stored energy and can drop a carrier. Mid: Timed hops, some misses counted. Best: Syldrun timing with walls as backstops, still not 100%. Counter: /; leftover recapture; no over-unity
- **Path height or width smaller than assumed boxes.** Worst: Only the isolated 4+1 fits (1 on top, 0 sides, 0 second stack). Mid: Counts must be recomputed from a measured window (A6). Best: A tall / wide window fills toward the FCC / HCP ceiling. Counter: OPEN: measure the path cross-section; do not invent W or H

## 7. Step-4 apply

No new unique row. Packing / formation / size sweep of already-logged #258, cross-applied, not a second mechanism.

Rows affected / pulled:

- #258 HSTACKCUP1 (primary)
- #251 HIONCV1 (electron add / knockoff lift assist; not the official hold)
- #224 HCAPSULE1 (carriers / capsules)
- #257 HCAPDEGJ1 (jumps, pins to wall or ceiling)
- #177 HHPPIPE1 (half-pipe walls)
- #164 HJAMHOP1 (hop-a-long)
- #148 path / throttle cars-on-path metaphor
- #170 HLANESH1 (lanes)
- #76 / #194 / #196 artillery family (timed with hops / ricochets)
- #259 no-fade fuel especially on top-layer carriers
- #260 store-feed dock of stacked-cup groups
- HSYLCTL1 Syldrun control only, invents no capacity

Unchanged. Path cap 1.167, store-feed 1.198 / 1.258, energy door 1.875 vs 2.8, CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238, ev 1.609, stack 1.969, #238 29.792 of 32. Caps 32 and 20 respected. CARD1, CARD2, SYL-S1, SYL-S2 stay open. This sweep does not close a leftover door.

Commercial / Private packing of path carriers. No new military row. Standing dual-use flag on the Syldrun security stack is unchanged and is not expanded by this packing study.

## 8. Lawyer flags (no draft)

- No claims or drawings were changed this run. If a later claim covers a specific packed arrangement of path carriers (as distinct from public sphere packing), a provisional supplement may be needed later — not drafted here.
- These are path carriers, not a design for stacking highway automobiles. Do not read the results as a road-vehicle stacking safety case.
- No new destructive or remote-payload issue. Standing counsel flags on #142 and on military / dual-use of the security stack are unchanged.

## 9. Open / needs_sim

- Real carrier shape, mass, and stiffness
- Measured path width, height, and half-pipe radius
- Measured Syldrun operating gap
- Leave rate of lower-group members and drop-in success rate
- Hop / ricochet success rate (do not invent a catch or hit rate)
- Any ev or leftover-door close (none claimed)

## 10. Cards


Official leftovers unchanged. CARD1 and CARD2 stay open. SYL-S1 and SYL-S2 stay open. needs_sim / needs_measurement. Nothing filed.

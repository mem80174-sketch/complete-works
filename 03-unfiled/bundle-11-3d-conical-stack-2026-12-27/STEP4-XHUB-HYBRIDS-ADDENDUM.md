# STEP 4 ADDENDUM - PRIVATE BUNDLE 11: 3D INTERSECTING-X HUB, GEOMETRIC ROUTING LIBRARY, RIGHT-SIZED / MORPHING EXITS

**Date:** Sunday Dec 27, 2026 (PT) | **Inventor:** the project | Private. Nothing filed, sent, or published.
**the words:**, (Dec 27, 2026), logged verbatim in DEC27-BUNDLE11-WORDS-SUPPLEMENT-PRIVATE.txt. ("Please") was the go-ahead for the Cone + Mini-H + W comparison. was not available to this run and is not recorded.
**Honesty label:** first-order software models, not taped-out silicon, not measured hardware. Civilian commercial/industrial compute only.
**Script:** sim_bundle11_3d_xhub_hybrids.py | **Numbers:** BENCHMARK-3D-XHUB-HYBRIDS.txt / .json
**Constants:** same as sim_bundle11_conical.py and sim_cone_htree_w.py (100 ps/mm; 90-deg corner +5% delay / +3% energy; via 2 ps per layer; mild bend +1.5% / +1%; 1.0 mm lateral pitch; 0.05 mm layer pitch; per-endpoint path-sum energy proxy).
**Bundle 10:** not modified (hash and mtime check before and after).

## Test 1 - local hub shootout

### 2x2x4 cluster (16 endpoints)
| local topology | mean path mm | max mm | skew ps | mean arrival ps | energy proxy | hops from hub |
|---|---|---|---|---|---|---|
| Balanced H-tree | 1.0750 | 1.0750 | 0.0 | 122.3 | 18.232 | 4.00 |
| Balanced 2D X-tree | 0.7996 | 0.8170 | 0.0 | 82.2 | 12.820 | 2.00 |
| 3D intersecting-X hub, 2-plane, direct star | 0.7571 | 0.7821 | 9.0 | 77.7 | 12.114 | 1.00 |
| 3D X-star hub, 3-plane, direct star | 0.7571 | 0.7821 | 9.0 | 77.7 | 12.114 | 1.00 |
| 3D X-hub, hierarchical 2-level (2 sub-hubs) | 0.7821 | 0.7821 | 2.0 | 81.2 | 12.514 | 2.00 |
Balanced (zero-skew padded) direct star: mean path 0.7996 mm, energy 12.820, arrival 82.2 ps, same as the balanced 2D X-tree.

### 4x4x8 cluster (128 endpoints)
| local topology | mean path mm | max mm | skew ps | mean arrival ps | energy proxy | hops from hub |
|---|---|---|---|---|---|---|
| Balanced H-tree | 3.1750 | 3.1750 | 0.0 | 357.2 | 430.784 | 4.00 |
| Balanced 2D X-tree | 2.2853 | 2.3633 | 0.0 | 237.6 | 296.872 | 2.50 |
| 3D intersecting-X hub, 2-plane, direct star | 1.5977 | 2.2963 | 164.4 | 163.8 | 204.503 | 1.00 |
| 3D X-star hub, 3-plane, direct star | 1.5977 | 2.2963 | 164.4 | 163.8 | 204.503 | 1.00 |
| 3D X-hub, hierarchical 2-level (8 sub-hubs) | 2.2713 | 2.2963 | 9.0 | 233.1 | 290.729 | 2.00 |
Balanced direct star: mean path 2.2945 mm, energy 297.265, arrival 237.6 ps. Balanced hierarchical: 2.3138 mm, energy 296.380.

Findings:
- Against the balanced H-tree at zero skew, the balanced X-tree / X-hub cuts energy by 29.7% (2x2x4) and 31.1% (4x4x8), and arrival by 32.8% and 33.5%.
- The direct star is the fastest and lowest-energy only when skew is allowed (4x4x8: 164.4 ps skew). Once padded to zero skew it matches the X-tree.
- **2-plane vs 3-plane came out identical on length, skew and energy.** With vertical-only TSVs / hybrid bonds, an XZ or YZ "diagonal" is a staircase whose length is at least the planar run plus the vertical run. The third plane adds exit headings (8 -> 12 diagonal headings) for reaching off-axis exits, not a shorter wire. An ideal straight 3D spoke would be 6.3% / 5.9% shorter, but that needs a sloped vertical conductor, which stacked vias do not provide.
- Hierarchical scaling barely changes balanced path/energy, but it cuts hub-center load: 4x4x8 unscaled star has 128 spokes and 256 central via landings; the 2-level hub has 8 spokes at the top and 16 per sub-hub.

Congestion (assumed keep-out radius 0.050 mm, track pitch 0.001 mm, via landing pitch 0.010 mm; "use" > 1 means it does not fit):
- 2x2x4: single-wire tracks fit everywhere. Central vias fit for single wires (use 0.205) but not for 512-bit spokes (use 105). Even H/X trees with 4 branches exceed the keep-out for 512-bit wide spokes (track use 6.52).
- 4x4x8: central vias already overflow for single wires (256 landings vs 78 sites, use 3.28). Unscaled star, 512-bit: track use 208.7. Hierarchical top hub, 512-bit: track use 13.0, via use 105.
- So hub congestion starts at wide-lane widths even in small clusters, and at the via column of a 128-endpoint cluster even for single wires, unless vertical vias are spread out to the endpoint columns instead of landing at the hub center.

## Test 2 - lane split for fast + sub-1 rounding + wide 512b+
Parallel side-by-side lanes (fast 1.0 mm ahead; side lanes 0.5 mm to each side):
| geometry | mean path mm | skew ps | mean arrival ps | fast-lane arrival ps | energy |
|---|---|---|---|---|---|
| V direct fanout | 1.0787 | 11.8 | 107.9 | 100.0 | 3.236 |
| K spine + angled taps | 1.1381 | 22.5 | 115.0 | 100.0 | 3.414 |
| Y split | 1.3333 | 52.2 | 134.8 | 100.0 | 4.000 |
| F/E comb, 90-deg taps | 1.3333 | 52.5 | 140.0 | 105.0 | 4.120 |
| F/E comb + W / HoldGate equalised | - | 0.0 | 157.5 | - | - |
The Y junction landed on the fast endpoint, so for parallel lanes the Y degenerates into a T and ties the comb.

Three exits 120 degrees apart (Y's natural fit): V 1.0000 mm, skew 0.0 ps, arrival 100.0 ps; Y 1.0000 mm, skew 0.0, arrival 100.0, branch angles 120/120/120; K 1.0000 mm, skew 1.5 ps, arrival 101.0; F/E comb 1.0000 mm, skew 0.0, arrival 105.0 (the 90-degree corner costs 5%).
- V is best or tied in both layouts. K keeps the fast lane straight (100.0 ps) with modest side-tap cost. Y wins only when the exits really sit 120 degrees apart, as in hex clusters. F/E comb is the weakest unless equalised, and equalising costs arrival time.

## Test 3 - direct vs power-gated D/P bypass (64 lanes, 6,000 cycles, 0.6 load per lane)
- Normal mode: gated D/P adds an assumed 2 ps on a 400 ps direct lane (+0.5%) and about 1% stub energy. An always-on loop would add about 15% energy.
- 1 lane fault: direct delivers 98.44% (3,593 held); gated D 100.0% (9 held), mean 4.21 cycles, p99 13; gated P 100.0%, mean 4.225, p99 14.
- 2 lanes fault: direct 96.84%; D 99.99%, mean 4.437, p99 20; P 99.99%, mean 4.469, p99 21.
- 1 hotspot lane (serves 1 packet per 3 cycles): direct 99.32%, mean 15.578 cycles; D 100.0%, mean 4.072, p99 8; P 100.0%, mean 4.079, p99 8.
- 2 hotspot lanes: direct 98.64%, mean 27.65, p99 1160.92; D 100.0%, mean 4.144, p99 9; P 100.0%, mean 4.158, p99 10.
- the "direct works better" holds in normal mode: the loop costs a little even when gated, and nothing when unused except the stub. The loop earns its place only on fault or hotspot. P (HoldGate return) is about 1 cycle slower than D on rerouted packets. Bypass depends on a healthy neighbour with a spare slot.

## Test 4 - full-chip combos
### 256 endpoints (8x8x4)
| topology | mean path mm | skew ps | mean arrival ps | energy |
|---|---|---|---|---|
| Flat 90-deg T-bus | 6.575 | 1122.5 | 726.2 | 1784.2 |
| Pure 3D Cone | 5.144 | 761.4 | 514.4 | 1316.8 |
| Full Balanced H-Tree | 11.650 | 0.0 | 1287.5 | 3161.3 |
| Cone + Mini-H + Global W | 8.985 | 0.0 | 924.6 | 2337.0 |
| Cone + Mini-H + 2-Zone W | 7.349 | 346.8 (0 in zone) | 751.3 | 1901.5 |
| Cone + Scaled 3D X-Hub (balanced) + Global W | 8.692 | 0.0 | 890.0 | 2253.8 |
| Cone + Scaled 3D X-Hub (balanced) + 2-Zone W | 7.056 | 346.8 (0 in zone) | 716.6 | 1818.3 |
| Cone + Scaled 3D X-Hub (direct, unpadded) | 5.870 | 636.5 | 589.0 | 1502.8 |
| FULL combo + Global W | 8.692 | 0.0 | 892.4 | 2256.5 |
| FULL combo + 2-Zone W | 7.056 | 346.8 (0 in zone) | 719.0 | 1820.9 |

### 2048 endpoints (16x16x8)
| topology | mean path mm | skew ps | mean arrival ps | energy |
|---|---|---|---|---|
| Flat 90-deg T-bus | 12.675 | 2472.5 | 1401.2 | 27515.9 |
| Pure 3D Cone | 9.889 | 1655.3 | 988.9 | 20252.6 |
| Full Balanced H-Tree | 23.850 | 0.0 | 2637.5 | 51775.5 |
| Cone + Mini-H + Global W | 17.778 | 0.0 | 1832.1 | 37033.9 |
| Cone + Mini-H + 2-Zone W | 14.262 | 745.5 (0 in zone) | 1459.4 | 29544.2 |
| Cone + Scaled 3D X-Hub (balanced) + Global W | 17.486 | 0.0 | 1796.9 | 36361.9 |
| Cone + Scaled 3D X-Hub (balanced) + 2-Zone W | 13.969 | 745.5 (0 in zone) | 1424.2 | 28872.1 |
| Cone + Scaled 3D X-Hub (direct, unpadded) | 10.679 | 1543.5 | 1071.9 | 21869.8 |
| FULL combo + Global W | 17.486 | 0.0 | 1799.4 | 36383.9 |
| FULL combo + 2-Zone W | 13.969 | 745.5 (0 in zone) | 1426.6 | 28894.2 |

FULL combo = 3D Cone + Scaled 3D X-Hub + W + K/Y taps + gated D/P + hollow-hex door pairings + 8-door HoldGate exit.
- Zero-skew winner: **Cone + Scaled 3D X-Hub (balanced) + Global W**. Vs Full H-Tree: energy -28.7% / -29.8%, path -25.4% / -26.7%, arrival -30.9% / -31.9% (256 / 2048). Vs Cone + Mini-H + Global W: energy -3.6% / -1.8%, arrival -3.7% / -1.9%. The local 2D X-tree gives the same numbers, because in a 2x2 group every corner lies on a 45-degree diagonal.
- Staggered-zone winner: **Cone + Scaled 3D X-Hub + 2-Zone W**: energy -42.5% / -44.2% vs Full H-Tree, and -22.2% / -22.0% vs Cone + Mini-H + Global W. Zero skew holds inside each zone only.
- If skew is acceptable, Pure 3D Cone still has the lowest energy (1316.8 / 20252.6).
- The FULL combo is about 0.1% higher energy and 2.4-2.5 ps slower than the X-hub + W base, from the K-tap bend share and the 2 ps gated bypass tap. Hollow-hex door pairings and the 8-door exit bay do not change entry wire length; their earlier modeled gains (hollow hex ring with pairings: mean hops 6.04 vs 8.56 without; 8 exit doors up to 8 packets/cycle) are separate and are not added into these wire numbers.

## Test 5 - right-sized and morphing branch exits 
Model: 8 hub exits, 64-bit micro-slices, 32-slice pool. Assumed widths: sub-1 = 1 slice, fast = 4, wide 512b = 8. Mixed traffic in 500-cycle phases (sub-1 heavy, fast heavy, wide heavy, even), 6,000 cycles, load 0.75.
| exit design | bits delivered | mean wait cycles | p99 wait | powered slice-cycles vs fixed |
|---|---|---|---|---|
| Fixed over-provisioned (every exit 256b) | 97.60% | 74.869 | 176.0 | 1.000 |
| Static right-sized (3x64b, 3x256b, 2x512b; no steering) | 72.71% | 297.146 | 3923.0 | 0.969 |
| Morphing universal (slices ganged on demand) | 98.47% | 49.006 | 139.0 | 0.810 |
| Morphing, if each regroup costs 1 lost cycle | 68.91% | 815.107 | 1726.0 | 0.863 |
- Morphing exits gave the best delivery and wait, and powered 19.0% fewer slice-cycles than fixed exits, after charging 3 ps mux delay and 2% switch energy.
- Honest limit: the gain depends on regrouping being fast. If every width change costs a lost cycle, morphing falls to 68.91%.
- Static right-sized exits lost here because traffic was not steered to a matching exit, so a wide transfer on a 64-bit exit was serialized. With steering to a matching exit, static right-sizing would do better; that case was not modeled. Right-sizing still saves area and powered wire when the traffic on a branch is known.

## Step 4 hybrid ranking (modeled)
1. Zero global skew: Cone + Scaled 3D X-Hub (balanced) + Global W, with K taps for fast/sub-1/wide where lanes run parallel, gated D/P bypass, and morphing exits if regrouping is fast.
2. Staggered zones allowed: Cone + Scaled 3D X-Hub + 2-Zone W (lowest energy among the sync options).
3. Skew acceptable: Pure 3D Cone, or Cone + direct unpadded X-hub star.
4. Full combo with hollow-hex pairings and 8-door HoldGate exit: same wire result as rank 1 within about 0.1%, plus the separate hop and exit-throughput gains from the earlier Bundle 11 run.

Physical limits to carry forward: hub-center via and track congestion at wide-lane widths; vertical vias should land at columns, not all at the hub; 45-degree routes need a mask/routing layer that allows diagonals (otherwise stair-steps approach Manhattan length); the third X plane adds directions, not shorter stacked wires.

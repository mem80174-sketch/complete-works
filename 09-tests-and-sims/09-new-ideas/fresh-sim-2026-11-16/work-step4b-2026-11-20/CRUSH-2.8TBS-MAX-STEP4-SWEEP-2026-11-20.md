# MAX STEP 4: crush-the-2.8 sweep across all sizes, shapes and dimensions (+)
20 Nov 2026, PT. Mode 600. Part of the max step-4 run (embedded in STEP4B-FULL-WRITEUP). Model values (A), worst/mid/best; PUBLIC baselines marked PUBLIC (HBM4 >2.8 TB/s per stack, Micron; Intel OCI and Ayar TeraPHY optical I/O). Model / pointer, not proof. No claim text, no recipe.

**Swept (the 'all sizes, shapes, dimensions' rule):** 10 lane rates (16, 25, 32, 50, 56, 64, 100, 112, 128, 200 Gb/s) x 7 WDM counts (4, 8, 16, 24, 32, 48, 64 wavelengths) x 10 coupling geometries (1, 2, 4 edges; vertical through-stack array; the pillar shapes: single centre round to ~1/3 depth, many small round / square / triangle / V / hollow O) x 7 die sizes (6, 8, 10, 12, 14, 16, 20 mm) = **4900 configurations per case per memory source**, x 2 memory sources x 3 cases = 29400 runs.
Achieved read bandwidth = the lowest of (lane/density capacity, what the link power budget allows, what the memory behind it can feed), and zero if the optical power budget does not close. Same thermal derate as the chip-to-chip model (s4b_c2c).

## 1. Plain result

- **Worst:** no configuration beats 2.8 (best 0.461 TB/s); 1652 of 4900 do not even close the optical budget.
- **Mid:** no configuration beats 2.8 with either memory source. Best 1.746 TB/s, set by the **link power budget** (35.0 W at ~2.0 pJ/bit) in 4593 of 4900 configs. This matches the earlier chip-to-chip mid (~1.75 TB/s). Lanes and geometry are not the wall: with power uncapped the geometry could carry ~23.148 TB/s, but would burn ~464.1 W. Even then the mid optical store feeds only 2.0 TB/s.
- **Best:** with the optical store, 4755 of 4900 configs beat 2.8; the ceiling is **5.0 TB/s, set by the store's feed rate** (memory feed binds in 3711 configs). That is ~1.8x HBM4, short of the ~2x (5.6) aim. Via the PUBLIC-direction route (optical link to standard DRAM dies) 2834 configs reach >=5.6 (ceiling 6.0 TB/s), but that route is public research, so only the specific combination would be the.
- **What would move mid over the line:** link energy at or below **0.965 pJ/bit** to beat 2.8 and **0.482 pJ/bit** to double it inside a 35.0 W link budget (PUBLIC optical I/O today ~5 pJ/bit, roadmap ~3), **plus** an optical store that can feed >2.8 TB/s (mid model: 2.0).
- **Aim for the ~2x case:** public HBM roadmaps also push past 2.8, so a 1.1x win would not last.

## 2. Per case and memory source

| Case | Memory source | Configs beating 2.8 | Configs >= 5.6 | Ceiling TB/s | Main limiter counts | Leanest config that beats 2.8 (rate x WDM, geometry, die, lanes, W) |
|---|---|---|---|---|---|---|
| worst | the optical store (HoldGate array) | 0 / 4900 | 0 | 0.461 | link lanes/density: 167, power cap: 3081, budget does not close: 1652 | none |
| worst | PUBLIC-direction route: optical link to standard DRAM dies (pointer) | 0 / 4900 | 0 | 0.461 | link lanes/density: 167, power cap: 3081, budget does not close: 1652 | none |
| mid | the optical store (HoldGate array) | 0 / 4900 | 0 | 1.746 | link lanes/density: 307, power cap: 4593 | none |
| mid | PUBLIC-direction route: optical link to standard DRAM dies (pointer) | 0 / 4900 | 0 | 1.746 | link lanes/density: 307, power cap: 4593 | none |
| best | the optical store (HoldGate array) | 4755 / 4900 | 0 | 5.0 | link lanes/density: 762, memory feed: 3711, power cap: 427 | 16 Gb/s x 4, edge x1, 14 mm, 2240 lanes, 17.8 W |
| best | PUBLIC-direction route: optical link to standard DRAM dies (pointer) | 4755 / 4900 | 2834 | 6.0 | link lanes/density: 943, memory feed: 2305, power cap: 1652 | 16 Gb/s x 4, edge x1, 14 mm, 2240 lanes, 17.8 W |

## 3. Best by geometry / shape (the optical store)

| Geometry / shape | worst | mid | best |
|---|---|---|---|
| edge x1 | 0.461 | 1.746 | 5.0 |
| edge x2 | 0.461 | 1.746 | 5.0 |
| edge x4 | 0.461 | 1.746 | 5.0 |
| vertical area-array (through-stack) | 0.461 | 1.746 | 5.0 |
| the pillar, single centre round (to ~1/3 depth) | 0.461 | 1.746 | 5.0 |
| the pillars, many small round | 0.461 | 1.746 | 5.0 |
| the pillars, many small square | 0.461 | 1.746 | 5.0 |
| the pillars, many small triangle | 0.461 | 1.746 | 5.0 |
| the pillars, many small V | 0.461 | 1.746 | 5.0 |
| the pillars, many small O (hollow, coolant core) | 0.461 | 1.746 | 5.0 |

Every geometry ties in mid because power, not shape, is the wall. In best, edges and pillars all reach the store's feed cap; pillar and vertical arrays need far fewer edge millimetres (the edge-space blocker), at a higher coupling loss.

## 4. Energy and power (per case)

| Case | Link power budget (W) | pJ/bit assumed (64G) | pJ/bit needed to beat 2.8 | pJ/bit needed for 2x | Power-uncapped geometric ceiling TB/s (W it would burn) |
|---|---|---|---|---|---|
| worst | 25.0 | 5.0 | 0.664 | 0.332 | 8.036 (435.9 W) |
| mid | 35.0 | 2.0 | 0.965 | 0.482 | 23.148 (464.1 W) |
| best | 50.0 | 0.6 | 1.404 | 0.702 | 70.755 (446.3 W) |

## 5. Relation to the companion lane sizing (CRUSH-2.8TBS-ANALYSIS)

The companion file sized the lanes needed for 3.5 TB/s (mid, ~747 lanes x 64 Gb/s x 16 wavelengths, ~97.0 W) and 5.6 TB/s (best, ~568 lanes x 128 Gb/s x 32 wavelengths, ~44.2 W). The max sweep adds the power budget and the memory feed: the mid lanes are buildable on paper but cost ~97.0 W, so inside a realistic budget the mid case does **not** beat 2.8. Best beats it (~5.0 TB/s with the store). Both files agree the real blocker is the optical memory feeding that rate, then power, edge space, alignment and ring heat-tuning.

## 6. Testability (classes)

T0 (free, private, on the box): this sweep and its reruns. T1 (home, qualitative only): prism splitting laser-pointer colours shows WDM in spirit, not data rates. T3 (facility): any real data-rate or energy-per-bit measurement. Paper/sim-only for the owner now; nothing bought or submitted.

Self-tests: 5/5 pass.

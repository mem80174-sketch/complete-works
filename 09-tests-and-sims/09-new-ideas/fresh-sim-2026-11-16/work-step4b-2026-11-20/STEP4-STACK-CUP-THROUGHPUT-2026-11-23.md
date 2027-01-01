# Step-4 path throughput and full-volume fill — – — #258 HSTACKCUP1

As of, America/Los_Angeles. 100% the project. review is not a co-inventor. Nothing filed. No drawings or claims changes this run. No new unique row.

## 1. What requested

- ****: “.... Apply this against all run step4”
- **/** (Mon Nov 23 2026, between 11:00 and): “[Exact verbatim OPEN — not in the words master at ingest. Parent relay only: requested how many stack vertically. Not invented.]”
- ****: “”
- ****: “”
- ****: “”

Maximize throughput Q (carriers through the path per unit time, and per cross-section) by upscaling 4+1 and, per, covering the sky and the entire path in all directions, still using the cups, jumps, drop-in, half-pipe walls, and other step-4 path pieces.

## 2. Formulas (no invented real path dimensions)

- **pitch:** p = D * (1 + g), with g = 0 (best), 0.10 (mid, assumption A5), 0.20 (worst, assumption A5w)
- **straight_grid_row:** n_row = floor((W - D)/p) + 1   (0 if W < D)
- **straight_grid_col:** n_col = floor((L - D)/p) + 1   (0 if L < D)
- **straight_grid_height:** n_height = floor((H - D)/p) + 1   (0 if H < D)
- **straight_total:** N_sc = n_row * n_col * n_height
- **fcc_height_pitch:** z_fcc = p / sqrt(2)
- **fcc_n_height:** n_height_fcc = floor((H - D)/z_fcc) + 1
- **hcp_height_pitch:** z_hcp = p * sqrt(2/3) = p * sqrt(6)/3
- **line_density:** lambda = N / L   (carriers per unit length, here per D when L is in D)
- **throughput:** Q = lambda * v = N * v / L    (carriers per unit time). v is OPEN / needs_sim; we report Q/v = lambda.
- **crossover:** A lower-density combo beats a higher-density combo only if its speed ratio exceeds the inverse density ratio: v_low/v_high > lambda_high/lambda_low.
- **vacancy_worst:** Optional worst occupancy 0.75 is the arithmetic of one-in-four supporters gone, not a measured leave rate. drop-in is the counter.
- **no_invented_dims:** W, L, H, and pipe diameter are hypothetical, in units of carrier diameter D. Real path width, height, and pipe radius stay OPEN / needs_sim.

Public equal-sphere ceilings: FCC/HCP 0.740480 (74.05%); simple cubic 0.523599 (52.36%). With gap assumptions: mid 0.556334; worst 0.428519.

## 3. Hypothetical table — capsules per row, column, height, and total (L = 10D)

Row = across the path (width W). Column = along the path (length L). Height = layers. All sizes are in units of carrier diameter D. Real W, L, H stay OPEN.

### best (g = 0.0)

| W/D | H/D | grid row × col × height | grid total | FCC row0 × col0 × height | FCC total | FCC λ=N/L | extra layers | extra carriers | gain |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 4 | 4×10×4 | 160 | 4×10×5 | 174 | 17.400 | 1 | 14 | 1.087 |
| 4 | 6 | 4×10×6 | 240 | 4×10×8 | 268 | 26.800 | 2 | 28 | 1.117 |
| 6 | 6 | 6×10×6 | 360 | 6×10×8 | 420 | 42.000 | 2 | 60 | 1.167 |
| 6 | 8 | 6×10×8 | 480 | 6×10×10 | 525 | 52.500 | 2 | 45 | 1.094 |
| 8 | 8 | 8×10×8 | 640 | 8×10×10 | 715 | 71.500 | 2 | 75 | 1.117 |
| 10 | 10 | 10×10×10 | 1000 | 10×10×13 | 1186 | 118.600 | 3 | 186 | 1.186 |
| 12 | 12 | 12×10×12 | 1440 | 12×10×16 | 1752 | 175.200 | 4 | 312 | 1.217 |

### mid (g = 0.1)

| W/D | H/D | grid row × col × height | grid total | FCC row0 × col0 × height | FCC total | FCC λ=N/L | extra layers | extra carriers | gain |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 4 | 3×9×3 | 81 | 3×9×4 | 102 | 10.200 | 1 | 21 | 1.259 |
| 4 | 6 | 3×9×5 | 135 | 3×9×7 | 180 | 18.000 | 2 | 45 | 1.333 |
| 6 | 6 | 5×9×5 | 225 | 5×9×7 | 300 | 30.000 | 2 | 75 | 1.333 |
| 6 | 8 | 5×9×7 | 315 | 5×9×9 | 385 | 38.500 | 2 | 70 | 1.222 |
| 8 | 8 | 7×9×7 | 441 | 7×9×9 | 507 | 50.700 | 2 | 66 | 1.150 |
| 10 | 10 | 9×9×9 | 729 | 9×9×12 | 870 | 87.000 | 3 | 141 | 1.193 |
| 12 | 12 | 11×9×11 | 1089 | 11×9×15 | 1352 | 135.200 | 4 | 263 | 1.242 |

### worst (g = 0.2)

| W/D | H/D | grid row × col × height | grid total | FCC row0 × col0 × height | FCC total | FCC λ=N/L | extra layers | extra carriers | gain |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 4 | 3×8×3 | 72 | 3×8×4 | 96 | 9.600 | 1 | 24 | 1.333 |
| 4 | 6 | 3×8×5 | 120 | 3×8×6 | 144 | 14.400 | 1 | 24 | 1.200 |
| 6 | 6 | 5×8×5 | 200 | 5×8×6 | 216 | 21.600 | 1 | 16 | 1.080 |
| 6 | 8 | 5×8×6 | 240 | 5×8×9 | 328 | 32.800 | 3 | 88 | 1.367 |
| 8 | 8 | 6×8×6 | 288 | 6×8×9 | 432 | 43.200 | 3 | 144 | 1.500 |
| 10 | 10 | 8×8×8 | 512 | 8×8×11 | 704 | 70.400 | 3 | 192 | 1.375 |
| 12 | 12 | 10×8×10 | 800 | 10×8×13 | 992 | 99.200 | 3 | 192 | 1.240 |

The full W,H sweep (2..12 D) is in the JSON key `hypothetical_tables_L10D`.

## 4. Throughput ranks (equal v, Q/v = λ)

Full-volume fill of the path in all directions (width, length, and sky/height) with the 4-cup tiled as FCC, or hex/HCP at the same 74.05% ceiling, plus the hops, drop-in, and half-pipe walls inside that fill.

: covering the sky and the ';: take 4+1 and upscale as much as possible to stuff as much through as possible. The 4+1 is the cup unit; tiling it with shared supporters *is* the FCC block. Jumping stays in the 'just enough space' gap and as group-to-group hops; drop-in reforms cups inside the fill.

At equal speed v, full-volume FCC (or HCP) has the highest Q because it has the highest line density. Partial trough 4+1 and separate (non-sharing) units leave empty sky and empty sides, so they move fewer carriers per unit time.

### Illustrative windows (hypothetical)

#### narrow_low: 3D × 10D × 3D

| run | combo | count in window | λ = Q/v | class |
|---|---|---|---|---|
| best | A_full_volume_fcc_block | 78 | 7.8000 | full_volume_fill |
| best | A_full_volume_hcp | 78 | 7.8000 | full_volume_fill |
| best | A_full_volume_straight_grid | 90 | 9.0000 | full_volume_fill_but_lower_density |
| best | A_full_volume_brick_unnested | 84 | 8.4000 | full_volume_fill_but_lower_density |
| best | A_full_closed_pipe_fcc_diam_W | 38 | 3.8000 | full_volume_fill_pipe |
| best | A_half_pipe_fcc_diam_W | 10 | 1.0000 | partial_if_sky_is_open__full_if_that_is_the_pipe |
| best | B_train_4p1_trough_only | 25 | 2.5000 | partial |
| best | B_train_4p1_upscaled_separate_no_share | 25 | 2.5000 | partial_or_full_extent_but_no_sharing |
| best | C_partial_fcc_trough_height_only | 48 | 4.8000 | partial_sky_unused |
| best | C_partial_fcc_half_height | 48 | 4.8000 | partial_sky_half_used |
| mid | A_full_volume_fcc_block | 52 | 5.2000 | full_volume_fill |
| mid | A_full_volume_hcp | 55 | 5.5000 | full_volume_fill |
| mid | A_full_volume_straight_grid | 36 | 3.6000 | full_volume_fill_but_lower_density |
| mid | A_full_volume_brick_unnested | 40 | 4.0000 | full_volume_fill_but_lower_density |
| mid | A_full_closed_pipe_fcc_diam_W | 25 | 2.5000 | full_volume_fill_pipe |
| mid | A_half_pipe_fcc_diam_W | 9 | 0.9000 | partial_if_sky_is_open__full_if_that_is_the_pipe |
| mid | B_train_4p1_trough_only | 15 | 1.8519 | partial |
| mid | B_train_4p1_upscaled_separate_no_share | 15 | 1.8519 | partial_or_full_extent_but_no_sharing |
| mid | C_partial_fcc_trough_height_only | 34 | 3.4000 | partial_sky_unused |
| mid | C_partial_fcc_half_height | 34 | 3.4000 | partial_sky_half_used |
| worst | A_full_volume_fcc_block | 48 | 4.8000 | full_volume_fill |
| worst | A_full_volume_hcp | 50 | 5.0000 | full_volume_fill |
| worst | A_full_volume_straight_grid | 32 | 3.2000 | full_volume_fill_but_lower_density |
| worst | A_full_volume_brick_unnested | 36 | 3.6000 | full_volume_fill_but_lower_density |
| worst | A_full_closed_pipe_fcc_diam_W | 24 | 2.4000 | full_volume_fill_pipe |
| worst | A_half_pipe_fcc_diam_W | 8 | 0.8000 | partial_if_sky_is_open__full_if_that_is_the_pipe |
| worst | B_train_4p1_trough_only | 10 | 1.4706 | partial |
| worst | B_train_4p1_upscaled_separate_no_share | 0 | 0.0000 | partial_or_full_extent_but_no_sharing |
| worst | C_partial_fcc_trough_height_only | 32 | 3.2000 | partial_sky_unused |
| worst | C_partial_fcc_half_height | 32 | 3.2000 | partial_sky_half_used |
| worst | full_fcc_with_1of4_vacancy | 36 | 3.6000 | worst_occupancy_assumption |

#### mid_window: 4D × 10D × 4D

| run | combo | count in window | λ = Q/v | class |
|---|---|---|---|---|
| best | A_full_volume_fcc_block | 174 | 17.4000 | full_volume_fill |
| best | A_full_volume_hcp | 144 | 14.4000 | full_volume_fill |
| best | A_full_volume_straight_grid | 160 | 16.0000 | full_volume_fill_but_lower_density |
| best | A_full_volume_brick_unnested | 156 | 15.6000 | full_volume_fill_but_lower_density |
| best | A_full_closed_pipe_fcc_diam_W | 94 | 9.4000 | full_volume_fill_pipe |
| best | A_half_pipe_fcc_diam_W | 47 | 4.7000 | partial_if_sky_is_open__full_if_that_is_the_pipe |
| best | B_train_4p1_trough_only | 25 | 2.5000 | partial |
| best | B_train_4p1_upscaled_separate_no_share | 100 | 10.0000 | partial_or_full_extent_but_no_sharing |
| best | C_partial_fcc_trough_height_only | 67 | 6.7000 | partial_sky_unused |
| best | C_partial_fcc_half_height | 67 | 6.7000 | partial_sky_half_used |
| mid | A_full_volume_fcc_block | 102 | 10.2000 | full_volume_fill |
| mid | A_full_volume_hcp | 110 | 11.0000 | full_volume_fill |
| mid | A_full_volume_straight_grid | 81 | 8.1000 | full_volume_fill_but_lower_density |
| mid | A_full_volume_brick_unnested | 90 | 9.0000 | full_volume_fill_but_lower_density |
| mid | A_full_closed_pipe_fcc_diam_W | 58 | 5.8000 | full_volume_fill_pipe |
| mid | A_half_pipe_fcc_diam_W | 34 | 3.4000 | partial_if_sky_is_open__full_if_that_is_the_pipe |
| mid | B_train_4p1_trough_only | 15 | 1.8519 | partial |
| mid | B_train_4p1_upscaled_separate_no_share | 15 | 1.8519 | partial_or_full_extent_but_no_sharing |
| mid | C_partial_fcc_trough_height_only | 51 | 5.1000 | partial_sky_unused |
| mid | C_partial_fcc_half_height | 51 | 5.1000 | partial_sky_half_used |
| worst | A_full_volume_fcc_block | 96 | 9.6000 | full_volume_fill |
| worst | A_full_volume_hcp | 100 | 10.0000 | full_volume_fill |
| worst | A_full_volume_straight_grid | 72 | 7.2000 | full_volume_fill_but_lower_density |
| worst | A_full_volume_brick_unnested | 81 | 8.1000 | full_volume_fill_but_lower_density |
| worst | A_full_closed_pipe_fcc_diam_W | 48 | 4.8000 | full_volume_fill_pipe |
| worst | A_half_pipe_fcc_diam_W | 32 | 3.2000 | partial_if_sky_is_open__full_if_that_is_the_pipe |
| worst | B_train_4p1_trough_only | 10 | 1.4706 | partial |
| worst | B_train_4p1_upscaled_separate_no_share | 10 | 1.4706 | partial_or_full_extent_but_no_sharing |
| worst | C_partial_fcc_trough_height_only | 48 | 4.8000 | partial_sky_unused |
| worst | C_partial_fcc_half_height | 48 | 4.8000 | partial_sky_half_used |
| worst | full_fcc_with_1of4_vacancy | 72 | 7.2000 | worst_occupancy_assumption |

#### wide_tall: 6D × 10D × 6D

| run | combo | count in window | λ = Q/v | class |
|---|---|---|---|---|
| best | A_full_volume_fcc_block | 420 | 42.0000 | full_volume_fill |
| best | A_full_volume_hcp | 409 | 40.9000 | full_volume_fill |
| best | A_full_volume_straight_grid | 360 | 36.0000 | full_volume_fill_but_lower_density |
| best | A_full_volume_brick_unnested | 366 | 36.6000 | full_volume_fill_but_lower_density |
| best | A_full_closed_pipe_fcc_diam_W | 246 | 24.6000 | full_volume_fill_pipe |
| best | A_half_pipe_fcc_diam_W | 134 | 13.4000 | partial_if_sky_is_open__full_if_that_is_the_pipe |
| best | B_train_4p1_trough_only | 25 | 2.5000 | partial |
| best | B_train_4p1_upscaled_separate_no_share | 225 | 22.5000 | partial_or_full_extent_but_no_sharing |
| best | C_partial_fcc_trough_height_only | 105 | 10.5000 | partial_sky_unused |
| best | C_partial_fcc_half_height | 165 | 16.5000 | partial_sky_half_used |
| mid | A_full_volume_fcc_block | 300 | 30.0000 | full_volume_fill |
| mid | A_full_volume_hcp | 285 | 28.5000 | full_volume_fill |
| mid | A_full_volume_straight_grid | 225 | 22.5000 | full_volume_fill_but_lower_density |
| mid | A_full_volume_brick_unnested | 250 | 25.0000 | full_volume_fill_but_lower_density |
| mid | A_full_closed_pipe_fcc_diam_W | 186 | 18.6000 | full_volume_fill_pipe |
| mid | A_half_pipe_fcc_diam_W | 86 | 8.6000 | partial_if_sky_is_open__full_if_that_is_the_pipe |
| mid | B_train_4p1_trough_only | 15 | 1.8519 | partial |
| mid | B_train_4p1_upscaled_separate_no_share | 60 | 7.4074 | partial_or_full_extent_but_no_sharing |
| mid | C_partial_fcc_trough_height_only | 85 | 8.5000 | partial_sky_unused |
| mid | C_partial_fcc_half_height | 130 | 13.0000 | partial_sky_half_used |
| worst | A_full_volume_fcc_block | 216 | 21.6000 | full_volume_fill |
| worst | A_full_volume_hcp | 231 | 23.1000 | full_volume_fill |
| worst | A_full_volume_straight_grid | 200 | 20.0000 | full_volume_fill_but_lower_density |
| worst | A_full_volume_brick_unnested | 205 | 20.5000 | full_volume_fill_but_lower_density |
| worst | A_full_closed_pipe_fcc_diam_W | 144 | 14.4000 | full_volume_fill_pipe |
| worst | A_half_pipe_fcc_diam_W | 88 | 8.8000 | partial_if_sky_is_open__full_if_that_is_the_pipe |
| worst | B_train_4p1_trough_only | 10 | 1.4706 | partial |
| worst | B_train_4p1_upscaled_separate_no_share | 20 | 2.9412 | partial_or_full_extent_but_no_sharing |
| worst | C_partial_fcc_trough_height_only | 72 | 7.2000 | partial_sky_unused |
| worst | C_partial_fcc_half_height | 112 | 11.2000 | partial_sky_half_used |
| worst | full_fcc_with_1of4_vacancy | 162 | 16.2000 | worst_occupancy_assumption |

#### sky_cover_10: 10D × 10D × 10D

| run | combo | count in window | λ = Q/v | class |
|---|---|---|---|---|
| best | A_full_volume_fcc_block | 1186 | 118.6000 | full_volume_fill |
| best | A_full_volume_hcp | 1224 | 122.4000 | full_volume_fill |
| best | A_full_volume_straight_grid | 1000 | 100.0000 | full_volume_fill_but_lower_density |
| best | A_full_volume_brick_unnested | 1050 | 105.0000 | full_volume_fill_but_lower_density |
| best | A_full_closed_pipe_fcc_diam_W | 834 | 83.4000 | full_volume_fill_pipe |
| best | A_half_pipe_fcc_diam_W | 425 | 42.5000 | partial_if_sky_is_open__full_if_that_is_the_pipe |
| best | B_train_4p1_trough_only | 25 | 2.5000 | partial |
| best | B_train_4p1_upscaled_separate_no_share | 625 | 62.5000 | partial_or_full_extent_but_no_sharing |
| best | C_partial_fcc_trough_height_only | 181 | 18.1000 | partial_sky_unused |
| best | C_partial_fcc_half_height | 543 | 54.3000 | partial_sky_half_used |
| mid | A_full_volume_fcc_block | 870 | 87.0000 | full_volume_fill |
| mid | A_full_volume_hcp | 910 | 91.0000 | full_volume_fill |
| mid | A_full_volume_straight_grid | 729 | 72.9000 | full_volume_fill_but_lower_density |
| mid | A_full_volume_brick_unnested | 765 | 76.5000 | full_volume_fill_but_lower_density |
| mid | A_full_closed_pipe_fcc_diam_W | 602 | 60.2000 | full_volume_fill_pipe |
| mid | A_half_pipe_fcc_diam_W | 324 | 32.4000 | partial_if_sky_is_open__full_if_that_is_the_pipe |
| mid | B_train_4p1_trough_only | 15 | 1.8519 | partial |
| mid | B_train_4p1_upscaled_separate_no_share | 180 | 22.2222 | partial_or_full_extent_but_no_sharing |
| mid | C_partial_fcc_trough_height_only | 145 | 14.5000 | partial_sky_unused |
| mid | C_partial_fcc_half_height | 435 | 43.5000 | partial_sky_half_used |
| worst | A_full_volume_fcc_block | 704 | 70.4000 | full_volume_fill |
| worst | A_full_volume_hcp | 700 | 70.0000 | full_volume_fill |
| worst | A_full_volume_straight_grid | 512 | 51.2000 | full_volume_fill_but_lower_density |
| worst | A_full_volume_brick_unnested | 576 | 57.6000 | full_volume_fill_but_lower_density |
| worst | A_full_closed_pipe_fcc_diam_W | 472 | 47.2000 | full_volume_fill_pipe |
| worst | A_half_pipe_fcc_diam_W | 224 | 22.4000 | partial_if_sky_is_open__full_if_that_is_the_pipe |
| worst | B_train_4p1_trough_only | 10 | 1.4706 | partial |
| worst | B_train_4p1_upscaled_separate_no_share | 60 | 8.8235 | partial_or_full_extent_but_no_sharing |
| worst | C_partial_fcc_trough_height_only | 128 | 12.8000 | partial_sky_unused |
| worst | C_partial_fcc_half_height | 320 | 32.0000 | partial_sky_half_used |
| worst | full_fcc_with_1of4_vacancy | 528 | 52.8000 | worst_occupancy_assumption |

#### sky_cover_12: 12D × 10D × 12D

| run | combo | count in window | λ = Q/v | class |
|---|---|---|---|---|
| best | A_full_volume_fcc_block | 1752 | 175.2000 | full_volume_fill |
| best | A_full_volume_hcp | 1736 | 173.6000 | full_volume_fill |
| best | A_full_volume_straight_grid | 1440 | 144.0000 | full_volume_fill_but_lower_density |
| best | A_full_volume_brick_unnested | 1524 | 152.4000 | full_volume_fill_but_lower_density |
| best | A_full_closed_pipe_fcc_diam_W | 1288 | 128.8000 | full_volume_fill_pipe |
| best | A_half_pipe_fcc_diam_W | 684 | 68.4000 | partial_if_sky_is_open__full_if_that_is_the_pipe |
| best | B_train_4p1_trough_only | 25 | 2.5000 | partial |
| best | B_train_4p1_upscaled_separate_no_share | 1050 | 105.0000 | partial_or_full_extent_but_no_sharing |
| best | C_partial_fcc_trough_height_only | 219 | 21.9000 | partial_sky_unused |
| best | C_partial_fcc_half_height | 876 | 87.6000 | partial_sky_half_used |
| mid | A_full_volume_fcc_block | 1352 | 135.2000 | full_volume_fill |
| mid | A_full_volume_hcp | 1335 | 133.5000 | full_volume_fill |
| mid | A_full_volume_straight_grid | 1089 | 108.9000 | full_volume_fill_but_lower_density |
| mid | A_full_volume_brick_unnested | 1155 | 115.5000 | full_volume_fill_but_lower_density |
| mid | A_full_closed_pipe_fcc_diam_W | 932 | 93.2000 | full_volume_fill_pipe |
| mid | A_half_pipe_fcc_diam_W | 426 | 42.6000 | partial_if_sky_is_open__full_if_that_is_the_pipe |
| mid | B_train_4p1_trough_only | 15 | 1.8519 | partial |
| mid | B_train_4p1_upscaled_separate_no_share | 300 | 37.0370 | partial_or_full_extent_but_no_sharing |
| mid | C_partial_fcc_trough_height_only | 179 | 17.9000 | partial_sky_unused |
| mid | C_partial_fcc_half_height | 636 | 63.6000 | partial_sky_half_used |
| worst | A_full_volume_fcc_block | 992 | 99.2000 | full_volume_fill |
| worst | A_full_volume_hcp | 1002 | 100.2000 | full_volume_fill |
| worst | A_full_volume_straight_grid | 800 | 80.0000 | full_volume_fill_but_lower_density |
| worst | A_full_volume_brick_unnested | 860 | 86.0000 | full_volume_fill_but_lower_density |
| worst | A_full_closed_pipe_fcc_diam_W | 720 | 72.0000 | full_volume_fill_pipe |
| worst | A_half_pipe_fcc_diam_W | 368 | 36.8000 | partial_if_sky_is_open__full_if_that_is_the_pipe |
| worst | B_train_4p1_trough_only | 10 | 1.4706 | partial |
| worst | B_train_4p1_upscaled_separate_no_share | 120 | 17.6471 | partial_or_full_extent_but_no_sharing |
| worst | C_partial_fcc_trough_height_only | 152 | 15.2000 | partial_sky_unused |
| worst | C_partial_fcc_half_height | 456 | 45.6000 | partial_sky_half_used |
| worst | full_fcc_with_1of4_vacancy | 744 | 74.4000 | worst_occupancy_assumption |

## 5. Crossover rules

A lower-density combo beats a higher-density combo only if its speed ratio exceeds the inverse density ratio: v_low/v_high > lambda_high/lambda_low.

On the mid window 4D×10D×4D, v-ratio needed for the other combo to match full FCC:

| run | combo | λ | v_other / v_FCC needed |
|---|---|---|---|
| best | A_full_volume_fcc_block | 17.4000 | 1.000 |
| best | A_full_volume_hcp | 14.4000 | 1.208 |
| best | A_full_volume_straight_grid | 16.0000 | 1.087 |
| best | A_full_volume_brick_unnested | 15.6000 | 1.115 |
| best | A_full_closed_pipe_fcc_diam_W | 9.4000 | 1.851 |
| best | A_half_pipe_fcc_diam_W | 4.7000 | 3.702 |
| best | B_train_4p1_trough_only | 2.5000 | 6.960 |
| best | B_train_4p1_upscaled_separate_no_share | 10.0000 | 1.740 |
| best | C_partial_fcc_trough_height_only | 6.7000 | 2.597 |
| best | C_partial_fcc_half_height | 6.7000 | 2.597 |
| mid | A_full_volume_fcc_block | 10.2000 | 1.000 |
| mid | A_full_volume_hcp | 11.0000 | 0.927 |
| mid | A_full_volume_straight_grid | 8.1000 | 1.259 |
| mid | A_full_volume_brick_unnested | 9.0000 | 1.133 |
| mid | A_full_closed_pipe_fcc_diam_W | 5.8000 | 1.759 |
| mid | A_half_pipe_fcc_diam_W | 3.4000 | 3.000 |
| mid | B_train_4p1_trough_only | 1.8519 | 5.508 |
| mid | B_train_4p1_upscaled_separate_no_share | 1.8519 | 5.508 |
| mid | C_partial_fcc_trough_height_only | 5.1000 | 2.000 |
| mid | C_partial_fcc_half_height | 5.1000 | 2.000 |
| worst | A_full_volume_fcc_block | 9.6000 | 1.000 |
| worst | A_full_volume_hcp | 10.0000 | 0.960 |
| worst | A_full_volume_straight_grid | 7.2000 | 1.333 |
| worst | A_full_volume_brick_unnested | 8.1000 | 1.185 |
| worst | A_full_closed_pipe_fcc_diam_W | 4.8000 | 2.000 |
| worst | A_half_pipe_fcc_diam_W | 3.2000 | 3.000 |
| worst | B_train_4p1_trough_only | 1.4706 | 6.528 |
| worst | B_train_4p1_upscaled_separate_no_share | 1.4706 | 6.528 |
| worst | C_partial_fcc_trough_height_only | 4.8000 | 2.000 |
| worst | C_partial_fcc_half_height | 4.8000 | 2.000 |

## 6. Runners-up and numbered choices

- Full-volume hex / HCP (3-cup) fill of the same window: Same 74.05% ceiling as FCC. In a finite window the count can be slightly higher or lower than square-FCC because of wall fitting. Tighter hole; no leftover cup if one supporter leaves unless a wall stands in.
- Full-volume fill of a closed pipe (cylinder) or a half-pipe plus sky-cover to a ceiling, still 4-cup FCC or HCP inside: walls and ceiling, and 'all directions' / 'coving the sky'. A circular wall cuts some corner seats vs a rectangular window of the same width (counts from the cylinder filter, hypothetical diam = W). Real pipe radius is OPEN.
- Shared intermediate blocks (many groups tiled, 'one grp per' with sharing) that together fill the window: If each 4+1 shares supporters with its neighbors, this *is* the giant FCC fill (the winner), not a different mechanism. Separate non-sharing 4+1 units, even upscaled to the sky, lose density to internal gaps.

CHOICE 1 (optional analysis, not a new row): treat 'one giant group' and tightly tiled 'one group per' 4-cups as the same full-volume FCC/HCP fill, and prefer that fill all the way to the sky/ceiling, because at equal v it maximizes Q.

CHOICE 2 (optional analysis, not a new row): keep hop / jump / drop-in inside the fill by using the 'just enough space' pitch rather than leaving an empty sky layer. Empty sky is a partial fill and cuts throughput at equal v.

CHOICE 3 (optional analysis, not a new row): only leave a reserved hop corridor or run smaller separate groups if a measured speed or jam-recovery advantage exceeds the crossover v ratio below. That advantage is OPEN / needs_sim and is not assumed here.

## 7. Losses and the counters

- **Empty sky or empty sides (partial fill).** Worst: Only a trough 4+1 train; most of the window unused. Mid: Some layers, not to the ceiling. Best: Full-volume fill to the sky/ceiling and walls . Counter: Upscale the 4+1 by tiling; cover sky and all directions
- **One lower carrier leaves and a cup opens.** Worst: Local collapse; in a giant fill a jam can stall the path. Mid: drop-in reforms the cup; neighbors share load. Best: Drop-in is already staged; walls back the cup; other columns keep moving if Syldrun splits the stream. Counter:; Syldrun timing (control only); hops to route around a hole
- **Packing too tight to jump.** Worst: Jam, hops blocked. Mid: 10% extra pitch (A5) as 'just enough space'. Best: Syldrun spacing plus timed ricochet/hops, still not 100%. Counter:, #164, #257; do not empty the sky to make room unless a measured need is shown
- **Giant-group stall vs many small groups.** Worst: One jam stops the whole fill; Q near 0 until cleared. Mid: Syldrun can split / hop past a hole; drop-in repairs. Best: Full fill with internal hop paths in the pitch gap, plus the artillery/hop timing. Counter: Jumping and drop-in stay in the combo; they do not require a partial fill
- **Speed of a dense fill may be lower (OPEN).** Worst: If v falls more than the density gain, a sparser train could win (crossover rule). Mid: Treat v as unknown; report Q/v; do not invent a speed. Best: If v holds, full fill wins by density. Counter: Measure v; Syldrun can pace the stream; no invented speed
- **Charge / maglev assist weak (Earnshaw).** Worst: Assist ~0; geometry holds only while packed. Mid: Cup + walls/ceiling hold; assist optional leftover. Best: Assist may reduce contact load, still stored energy, never new energy. Counter: Do not rely on #251 for the official hold
- **Unknown path size.** Worst: Only a lone 4+1 fits. Mid: Recompute from a measured W,H,pipe radius using the formulas. Best: A large window filled to the sky approaches the 74.05% ceiling. Counter: OPEN: do not invent W, H, or pipe radius

## 8. Step-4 apply

No new unique row. Throughput / full-volume-fill clarification of already-logged #258, not a second mechanism.

- #258 HSTACKCUP1 (primary)
- #251 HIONCV1 (charge assist; not the official hold)
- #224 HCAPSULE1
- #257 HCAPDEGJ1 (jumps, pins to wall or ceiling)
- #177 HHPPIPE1 (half-pipe walls)
- #164 HJAMHOP1
- #148 path / throttle metaphor
- #170 HLANESH1
- #76 / #194 / #196 artillery family
- #259 no-fade fuel on top-layer carriers
- #260 store-feed dock of stacked-cup groups
- HSYLCTL1 Syldrun control only, invents no capacity
- Related already-logged path-stack notes (pulled, not new rows): thick/height and stacked-bridge lanes; more paths / hold-gates / stack-rotate

Unchanged. Path cap 1.167, store-feed 1.198 / 1.258, energy door 1.875 vs 2.8, CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238, ev 1.609, stack 1.969, #238 29.792 of 32. Caps 32 and 20 respected. CARD1, CARD2, SYL-S1, SYL-S2 stay open. This does not close a leftover door.

Commercial / Private packing of path carriers. No new military row. Standing security-stack dual-use flag unchanged.

## 9. Lawyer flags (no draft)

- No claims or drawings were changed this run. A provisional supplement may later be needed if required to claim a specific packed arrangement of path carriers as distinct from public sphere packing — not drafted.
- These are path carriers / capsules, not a design for stacking highway automobiles.
- No new destructive or remote-payload issue. Standing counsel flags on #142 and on military / dual-use of the security stack are unchanged.

## 10. Open / needs_sim

- Real carrier shape, mass, stiffness
- Measured path width, height, and pipe radius
- Measured Syldrun gap and group headway
- Speed v of a full fill vs a sparse train (the crossover depends on this)
- Leave rate and drop-in / hop success (no invented catch rate)
- Any ev or leftover-door close (none claimed)

## 11. Cards


Official leftovers unchanged. CARD1 and CARD2 stay open. SYL-S1 and SYL-S2 stay open. needs_sim / needs_measurement. Nothing filed.

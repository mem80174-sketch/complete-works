# Step-4 path combo – — #258 HSTACKCUP1

As of, America/Los_Angeles. 100% the project. review is not a co-inventor. Nothing filed. No drawings or claims changes. No new unique row. Prior throughput files were checked intact and reused.

## Optic cable name (/)

**Not accepted:** “Prism optic maybe?” does not match the recorded name of the optic *cable*.

**Recorded cable name:** fiber optic / fiber optics cable. The word in front of optic/optical is **fiber**.

- **** (America/Los_Angeles): “.” — #193 / later folded into #242 family
- **** (America/Los_Angeles): “?” — #242 HNEWFIB1
- **** (America/Los_Angeles): “.” — #201 Prism is used *with/along* the fiber optics cable; it is not the recorded name of the cable.

Related, not the cable name:

- **free space optical** (America/Los_Angeles): “.” — #243 HNOCABLE1 This is the no-cable / laser-or-light link, which 's entry/exit points also tie to. 'Free space' sits in front of 'optical', but it is not the name of the optic *cable*.
- **prism optical memory / HBM stack** — #7 A recorded prism-optical *memory* name, not the fiber-optics cable.
- **silicon optics / bulletproof glass optics** —  Other optics variants named; not the cable title.

IDEA-PRISM-OPTICAL-STACK.md is a source-log filename in the words master, not a name provided the cable.

## Winner / best combo

Best combo: upscale the 4+1 into a full-volume fill of the path in all directions (width, length, and sky) with the 4-cup tiled as FCC or hex/HCP (same 74.05% ceiling), keep hops, drop-in, and half-pipe walls inside that fill, and replace both-side entry/exit hardware with per-capsule-size laser/light links (the free-space optical / #243, and/or the fiber optics cable / #242) so the path can be packed through the old port zones and sent directly to the next point.

 upscale and stuff through; covering the sky and entire path is 'better prob'; both-side sized entry/exits as laser or light like the optic cable, to fill perfectly and send to the next point.

At equal v, full-volume fill plus recovered end/side volume beats a trough 4+1 and beats a full fill that still wastes port length. Coupling efficiency and real L_port / L_opt stay OPEN.

Prior equal-v λ (Q/v) on hypothetical windows, reused:

{
  "mid_window_4x10x4_Q_over_v": {
    "best_full_fcc": 17.4,
    "mid_full_fcc": 10.2,
    "worst_full_fcc": 9.6,
    "worst_full_fcc_with_1of4_vacancy": 7.2,
    "best_trough_4p1": 2.5,
    "mid_trough_4p1": 1.8518518518518516,
    "worst_trough_4p1": 1.4705882352941178,
    "best_separate_upscaled_4p1": 10.0,
    "mid_separate_upscaled_4p1": 1.8518518518518516,
    "best_partial_trough_height_fcc": 6.7
  },
  "mid_window_counts": {
    "best_full_fcc_count": 174,
    "mid_full_fcc_count": 102,
    "worst_full_fcc_count": 96
  },
  "sky10_Q_over_v": {
    "best_full_fcc": 118.6,
    "mid_full_fcc": 87.0,
    "worst_full_fcc": 70.4,
    "best_trough_4p1": 2.5,
    "best_partial_trough_height_fcc": 18.1
  }
}

## both-side per-size laser/light entry/exits

Both ends (and sides where useful) get entry/exit points sized to each capsule diameter. Existing bulky hardware at those points is replaced with laser/light links — the #243 free-space optical / light / lasers for the direct send to the next point, and/or the #242 fiber optics cable when a guided hop is the better short or long path. That lets the packed fill occupy the old port zones (“fill the entire path perfectly”) and couple point-to-point.

Formulas (no invented real L_port, L_opt, or η):

- Q_old = λ v (L − 2 L_port) / L
- Q_new = λ v (L − 2 L_opt) / L
- gain = (L − 2 L_opt) / (L − 2 L_port)
- Full-face admission target ≈ λ carriers per D of travel (a 1D slab of the packed window). Old single-gate admission is a labeled contrast, not a measured gate count. Coupling η stays OPEN and is not multiplied in.

| run | L_port (hyp.) | L_opt (hyp.) | mid-window λ_eff old | λ_eff new | gain | sky10 λ_eff old | λ_eff new |
|---|---|---|---|---|---|---|---|
| best | 1.0D | 0.0D | 13.920 | 17.400 | 1.250 | 94.880 | 118.600 |
| mid | 2.0D | 0.25D | 6.120 | 9.690 | 1.583 | 52.200 | 82.650 |
| worst | 4.0D | 0.5D | 1.920 | 8.640 | 4.500 | 14.080 | 63.360 |

## Hypothetical row × column × height table , L=10D

### best

| W/D | H/D | grid r×c×h | grid tot | FCC r0×c0×h | FCC tot | FCC λ | extra layers | extra carriers | gain |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 4 | 4×10×4 | 160 | 4×10×5 | 174 | 17.400 | 1 | 14 | 1.087 |
| 4 | 6 | 4×10×6 | 240 | 4×10×8 | 268 | 26.800 | 2 | 28 | 1.117 |
| 6 | 6 | 6×10×6 | 360 | 6×10×8 | 420 | 42.000 | 2 | 60 | 1.167 |
| 6 | 8 | 6×10×8 | 480 | 6×10×10 | 525 | 52.500 | 2 | 45 | 1.094 |
| 8 | 8 | 8×10×8 | 640 | 8×10×10 | 715 | 71.500 | 2 | 75 | 1.117 |
| 10 | 10 | 10×10×10 | 1000 | 10×10×13 | 1186 | 118.600 | 3 | 186 | 1.186 |
| 12 | 12 | 12×10×12 | 1440 | 12×10×16 | 1752 | 175.200 | 4 | 312 | 1.217 |

### mid

| W/D | H/D | grid r×c×h | grid tot | FCC r0×c0×h | FCC tot | FCC λ | extra layers | extra carriers | gain |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 4 | 3×9×3 | 81 | 3×9×4 | 102 | 10.200 | 1 | 21 | 1.259 |
| 4 | 6 | 3×9×5 | 135 | 3×9×7 | 180 | 18.000 | 2 | 45 | 1.333 |
| 6 | 6 | 5×9×5 | 225 | 5×9×7 | 300 | 30.000 | 2 | 75 | 1.333 |
| 6 | 8 | 5×9×7 | 315 | 5×9×9 | 385 | 38.500 | 2 | 70 | 1.222 |
| 8 | 8 | 7×9×7 | 441 | 7×9×9 | 507 | 50.700 | 2 | 66 | 1.150 |
| 10 | 10 | 9×9×9 | 729 | 9×9×12 | 870 | 87.000 | 3 | 141 | 1.193 |
| 12 | 12 | 11×9×11 | 1089 | 11×9×15 | 1352 | 135.200 | 4 | 263 | 1.242 |

### worst

| W/D | H/D | grid r×c×h | grid tot | FCC r0×c0×h | FCC tot | FCC λ | extra layers | extra carriers | gain |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 4 | 3×8×3 | 72 | 3×8×4 | 96 | 9.600 | 1 | 24 | 1.333 |
| 4 | 6 | 3×8×5 | 120 | 3×8×6 | 144 | 14.400 | 1 | 24 | 1.200 |
| 6 | 6 | 5×8×5 | 200 | 5×8×6 | 216 | 21.600 | 1 | 16 | 1.080 |
| 6 | 8 | 5×8×6 | 240 | 5×8×9 | 328 | 32.800 | 3 | 88 | 1.367 |
| 8 | 8 | 6×8×6 | 288 | 6×8×9 | 432 | 43.200 | 3 | 144 | 1.500 |
| 10 | 10 | 8×8×8 | 512 | 8×8×11 | 704 | 70.400 | 3 | 192 | 1.375 |
| 12 | 12 | 10×8×10 | 800 | 10×8×13 | 992 | 99.200 | 3 | 192 | 1.240 |

## Crossovers

A sparser combo beats full-volume FCC only if v_other/v_FCC > λ_FCC/λ_other. On 4D×10D×4D at best:

| combo | λ | v ratio needed |
|---|---|---|
| A_full_volume_fcc_block | 17.4000 | 1.0 |
| A_full_volume_hcp | 14.4000 | 1.2083333333333333 |
| A_full_volume_straight_grid | 16.0000 | 1.0875 |
| A_full_volume_brick_unnested | 15.6000 | 1.1153846153846154 |
| A_full_closed_pipe_fcc_diam_W | 9.4000 | 1.8510638297872337 |
| A_half_pipe_fcc_diam_W | 4.7000 | 3.7021276595744674 |
| B_train_4p1_trough_only | 2.5000 | 6.959999999999999 |
| B_train_4p1_upscaled_separate_no_share | 10.0000 | 1.7399999999999998 |
| C_partial_fcc_trough_height_only | 6.7000 | 2.597014925373134 |
| C_partial_fcc_half_height | 6.7000 | 2.597014925373134 |

Optical ports beat bulky ports at the same v whenever L_opt < L_port.

## Choices, leftovers, flags

CHOICE 1 (analysis, not a new row): treat tightly tiled 'one group per' and one giant group as the same full-volume FCC/HCP fill, and fill to the sky.

CHOICE 2: keep jumps in the 'just enough space' pitch, not in an empty sky.

CHOICE 3: use a reserved corridor or small separate groups only if a measured v or jam-recovery advantage beats the crossover λ ratio.

CHOICE 4: size a full-face bank of laser/light ports to the packed cross-section (one aperture family per capsule size) on both ends, and on the sides where side-load helps, so admission can match the fill. Do not invent η.

Unchanged: path 1.167, store-feed 1.198/1.258, energy door 1.875 vs 2.8, CARD1 mid 4.888 vs 5.000 and best 18.476 vs 21.238, ev 1.609, stack 1.969, #238 29.792 of 32. Caps 32 and 20 respected. This does not raise the official cable cap of 20. CARD1, CARD2, SYL-S1, SYL-S2 stay open.

- No claims or drawings were changed. A provisional supplement may later be needed if the owner claims a specific packed arrangement, or a specific both-side per-size optical entry/exit arrangement, as distinct from public fiber, free-space optical, and sphere packing — not drafted.
- These are path carriers / capsules, not stacked highway cars.
- No new destructive-payload issue. Standing security-stack dual-use flag unchanged.

## Cards


Also reused, intact: through -03.png, and -02.png.

Official leftovers unchanged. Nothing filed.
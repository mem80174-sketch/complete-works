# Combined smaller/fewer-stack, fabric, and gating screen

**project, 3:43 / 3:44 /, 17 Nov 2026. This is a screen of best combined options per hook-up, not a chosen product design.** Times are America/Los_Angeles (PT).

The ideas, kept as the:

- **3:43 (Q1 / Q2):** for a laptop, use smaller and/or fewer stacks to try to fit USB-C PD and the existing 150 W cap; for a workstation, use smaller and/or fewer HBM stacks, GPU stacks and towers to try to fit a 120 V 15 A (1.44 kW) or 20 A (1.92 kW) outlet. Question 3 (the scale-up / board fabric) was still open at 3:43 — not decided then.
- **3:44:** for (1) and (2), use the **best combos** of those ideas per hook-up, together with the latch-gated laser and the C / M / P order. The owner would answer (3) shortly; it was not decided in that turn.
- **3:46:** for (3), **try all** — keep, shrink, or drop the modelled fabric (and any existing knob variants) — and **combine 1, 2 and 3** for the best options per hook-up (USB-C 100 W / 240 W, 150 W, 120 V 15/20 A, 240 V, dryer). Keep / shrink / drop are **the options to screen**, not a single pick made for the owner.

Release order stays **C, then M, then P** (the, kept). GPU 60 / 100 / 350 W classes are existing t5b / §22.6 assumptions **(A)**, not a newly named GPU. Fabric shrink is a labelled 50% scale of the existing `NET_RATIO` term; drop is `netk = 0`. Specific circuit citations, activity cases, and a new named GPU remain **implementation options (review), pending the selection.** Work-copy `base_v6.py` was not edited. No numbers were invented. Nothing was filed or sent.

Source: `results/t2_small_stacks_screen.json` (129 feasible families, 6,966 wall rows, seed 3203). `sims/t2_small_stacks_screen.py`. Alternative best sets were recomputed from the stored catalogue with the same wall math; 120 V 15 A Private speed-max matched the original pick exactly (103.9 TB/s at 1.1489 kW).

## 0. Headlines (read the labels)

**These speed-max figures are not a picked SKU.** Unless a later table says otherwise, the speed-max set uses the **60 W t5b assumption (A)**, **fabric drop**, and **10% bursty** latch-gating (already in §23.15). Alternative sets — existing T1/T2 GPU only, fabric kept, 50% bursty / ungated, and a conservative combination of those — are in §4.

### Laptop hook-ups (DC / USB-C PD or the already-modelled 150 W adapter cap)

Laptop wall compares per-package watts to the cited adapter or PD watts. It does **not** include the 0.3 kW tray CPU used on workstation hooks (that default alone would exceed 100–240 W), and it does **not** apply the 0.88 AC facility chain.

- **USB PD 100 W** (USB-IF PD 3.0 / 3.1 SPR, 20 V × 5 A): speed-max C **1.9 TB/s, 3.1×** (G2); M **3.2 TB/s, 5.3×** (G2); P no fit. Both fits are under 2,048 bits (**G2**). **No combo in this screen fits 100 W at bits ≥ 2,048**, including Private. Existing T1/T2 GPU classes also have no 100 W fit.
- **150 W adapter cap** (already used in §22.6; no new barrel-jack wattage invented): speed-max C **8.0 TB/s, 8.8×** (G2); M **8.4 TB/s, 9.2×**; P **10.1 TB/s, 11.1×**. Commercial's 8.0 TB/s / 8.8× row is a 4-tower, 1,024-bit (G2) package. The best **G2-free** Commercial is **7.0 TB/s, 7.7×** (1 tower, cap 150 W, 3,584 bits, wall 0.1226 kW). Private **10.1 TB/s, 11.1×** at 0.1455 kW, 4,608 bits, is G2-free. With fabric kept, Private is 8.9 TB/s, 9.8×. With existing T1 130 W GPU only (no G2): only Military fits (4.3 TB/s, 4.7×, fabric drop, 10% bursty); Commercial and Private do not. The conservative T1 + fabric-keep + 50% set has **no 150 W fit**.
- **USB PD 3.1 EPR 240 W** (48 V × 5 A): speed-max C **15.9 TB/s, 10.9×**; M **17.9 TB/s, 12.3×**; P **20.1 TB/s, 13.8×**, all G2-free, 1 tower, cap 240 W, 60 W t5b A, fabric drop, 10% bursty, walls 0.1908 / 0.204 / 0.2193 kW. With fabric kept (still 60 W A, 10% bursty, no G2): C 15.9 / M 17.9 / P 17.8 TB/s (Private drops because the wider 1-tower package no longer fits once fabric power is kept). With existing T1 130 W GPU and fabric drop: C 12.9 / M 14.7 / P 16.8 TB/s (8.8× / 10.1× / 11.5×). Conservative T1 + fabric-keep + 50% bursty: C 9.9 / M 4.3 / P 5.6 TB/s (6.8× / 2.9× / 3.8×).

The earlier statement that no *as-built T1 or T2 product cell* fits 100 / 150 / 240 W remains true. What is new here is that **smaller / fewer stacks**, with the latch-gated laser, can fit 150 W and 240 W under the labelled assumptions above. The quoted shapes-job small device (9.6 TB/s at 143 W package draw, 3,072 bits) is still a package-kW figure from that job — see §5.

### 120 V home/office outlets

NEC 210.19(A) / 210.20(A), continuous 80%. Workstation wall includes the 0.3 kW tray CPU and the AC chain (0.88 × L3 feed). A 1-tower ~1.07–1.28 kW package at a 1,440 W family cap is **model-accepted, not an existing product SKU**.

- **120 V 15 A (NEMA 5-15), 1.44 kW:** speed-max C **90.4 TB/s, 10.3×**; M **97.1 TB/s, 11.1×**; P **103.9 TB/s, 11.9×**, 1 tower, cap 1,440 W, 46,592–47,616 bits, walls 1.0657 / 1.106 / 1.1489 kW. **Fabric keep reaches the same derated TB/s** (Private still 103.9 TB/s, 11.9×) at a higher wall (1.2819 kW), which still fits 1.44 kW. Drop was selected in the speed-max table only because the tie-break prefers lower wall, not because keep fails. Existing T1 130 W GPU with fabric drop also reaches the same 90.4 / 97.1 / 103.9 TB/s (slightly higher wall, still fits). Conservative T1 + fabric-keep + 50% bursty: C **48.7 TB/s, 5.6×**; M **52.8 TB/s, 6.0×**; P **58.1 TB/s, 6.6×** at cap 600 W, walls 0.9303 / 0.9634 / 1.0102 kW — in the same region as the earlier as-built T1 Private **53.6 TB/s, 6.1×** (3:15 screen).
- **120 V 20 A (NEMA 5-20), 1.92 kW:** speed-max C **137.1 TB/s, 11.7×**; M **147.7 TB/s, 12.6×**; P **160.9 TB/s, 13.8×**, cap 1,440 W, walls 1.4118 / 1.4751 / 1.5695 kW (C/M = 2 towers; P = 4 towers). Here fabric **does** change Private speed: with fabric kept, Private falls to **103.9 TB/s, 8.9×** (the taller multi-tower Private wall no longer fits the 20 A budget). Commercial and Military still reach 137.1 / 147.7 TB/s with fabric kept. Conservative T1 + fabric-keep + 50%: C **90.4 TB/s, 7.7×**; M **97.1 TB/s, 8.3×**; P **103.9 TB/s, 8.9×**.

A full as-built T2 package still does **not** fit 1.44 or 1.92 kW, even with 10% bursty gating (min AC 2.69 kW) — that result from the 3:15 screen is unchanged. What fits 120 V here are **smaller / fewer-stack** families, not the as-built T2 SKU.

### 240 V circuits and the dryer outlet

5.76 kW is a **circuit limit only** (typical US dryer NEMA 14-30 / 10-30). No cited deskside PSU at that rating is used as a product class (top cited deskside remains 2.20–2.25 kW).

- **240 V 15 A, 2.88 kW:** speed-max C **194.7 TB/s, 11.1×**; M **211.1 TB/s, 12.0×**; P **227.9 TB/s, 13.0×**, 4 towers, cap 2,000 W, walls 1.8462 / 1.9551 / 2.0553 kW.
- **240 V 20 A, 3.84 kW:** speed-max C **274.1 TB/s, 11.7×**; M **295.5 TB/s, 12.6×**; P **321.8 TB/s, 13.8×** — two packages of the 120 V 20 A-class combos.
- **240 V 30 A dryer, 5.76 kW:** speed-max C **411.2 TB/s, 11.7×**; M **443.2 TB/s, 12.6×**; P **482.8 TB/s, 13.8×** — three packages of those same combos. Conservative T1 + fabric-keep + 50%: C **381.4 TB/s, 10.9×**; M **413.6 TB/s, 11.8×**; P **429.1 TB/s, 12.2×** (two packages).

### Q3 (fabric) — screened, not decided

Keep, shrink (0.5 × `NET_RATIO`), and drop (`netk = 0`) were all run and combined with Q1, Q2, latch-gating, and C / M / P. Shrink never uniquely set a speed-max (it sits between keep and drop on wall). On the 120 V **15 A** hook-up, keep and drop deliver the **same** derated TB/s; dropping fabric is not required to hit 103.9 TB/s Private. On some other hook-ups (150 W Private, 240 W Private, 120 V 20 A Private, dryer Private), dropping fabric is what lets a wider or multi-tower package still fit, so speed-max is genuinely higher with drop. That is a modelled option to weigh, not a product decision made here.

## 1. Method

family on work-merged ceiling-v4 knobs taken from the Gen-1/Gen-2 Value T2 Best cells, with around in {1,2,4} and package caps in {100,150,240,600,1440,1920,2000} W. Seed 3203 (same as t5b_small_device.py). SV applied only to T1/T2 tier GPU classes. Wall: package through base-IVR PDN, the preferred tray+backup × L3, design_gated net at NET_RATIO×scale, plus 0.3 kW tray CPU on AC (workstation) hooks only — not on USB/150 W laptop hooks. 23.15 save_frac applied to ev laser_W. DERATE 0.97 and Best-in-slot vent 0.0133 for × comparison only. Endpoints / base-hop laser not re-added (same caveat as the T2-capped LED family). AC fit uses chain 0.88 × L3 feed; DC/PD compares to per_pkg wall with no 0.88 chain. Work-copy base_v6.py not edited.

- GPU cases: 60 / 100 / 350 W t5b assumptions (A), no extra SV, as in `t5b_small_device.py`; and existing T1 130 W / T2 600 W classes with SV = 0.2584 applied, same method as the product T1/T2 cells.
- Tower counts (`around`) in {1, 2, 4}; family caps in {100, 150, 240, 600, 1,440, 1,920, 2,000} W.
- Preferred versions on every family: tray+backup × L3 × `fibre_gated` / `design_gated` (the already-chosen 5:28 versions).
- Gating save_frac (already in §23.15 / `verification/gating.py`): 10% bursty = 0.7249; 50% bursty = 0.3594.
- Best = maximum derated box TB/s that fits the hook-up. Ties prefer no G2 flag, then lower wall, then keep fabric, then milder gating, then fewer towers.
- Because lower wall is applied before fabric on a tie, a keep-fabric combo with the **same** TB/s can lose the headline row to drop. Those cases are called out in §0 and §4.
- Full as-built T1/T2 product cells from the 2:53 / 3:09 / 3:15 screens are not replaced. This screen adds smaller/fewer-stack families on top of them.

## 2. Cited hook-ups

| Budget | Class | Citation |
|---|---|---|
| **100 W** | USB PD SPR 100 W (20 V × 5 A) | USB-IF USB Power Delivery Spec Rev. 3.0 / 3.1 SPR: max 20 V × 5 A = 100 W. |
| **150 W** | 150 W laptop adapter cap (already used in §22.6) | Existing §22.6 / ladder 150 W laptop cap. No new barrel-jack wattage invented. |
| **240 W** | USB PD 3.1 EPR 240 W max (48 V × 5 A) | USB-IF USB PD Rev. 3.1 EPR: 28/36/48 V at 5 A, max 48 V × 5 A = 240 W. |
| **1.44 kW** | 120 V 15 A home/office, continuous 80% (NEMA 5-15) | NEC 210.19(A)/210.20(A): 15 A × 120 V × 0.80 = 1.44 kW. |
| **1.92 kW** | 120 V 20 A home/office, continuous 80% (NEMA 5-20) | NEC 210.19(A)/210.20(A): 20 A × 120 V × 0.80 = 1.92 kW. |
| **2.88 kW** | 240 V 15 A, continuous 80% | NEC 210.19(A)/210.20(A): 15 A × 240 V × 0.80 = 2.88 kW. |
| **3.84 kW** | 240 V 20 A, continuous 80% | NEC 210.19(A)/210.20(A): 20 A × 240 V × 0.80 = 3.84 kW. |
| **5.76 kW** | 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | NEC 210.19(A)/210.20(A): 30 A × 240 V × 0.80 = 5.76 kW. Circuit limit only; no cited deskside PSU at this rating. |

USB-C is the USB PD connector. The barrel DC jack is a separate OEM path; only the already-modelled 150 W cap is used for that path. Both were screened, as requested.

## 3. Speed-max of the full screened set

Winning rows in this set often use the 60 W t5b assumption (A), fabric drop, and 10% bursty gating. That is the speed-max of the screen, not a chosen product GPU and not a decision that fabric must be dropped.

| Hook-up | Line | Derated box TB/s | × NVL72 | Pkgs | Per-pkg wall kW | Towers | Cap W | GPU | Fabric | Gating | Bits | G2 |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---:|---|
| USB PD SPR 100 W (20 V × 5 A) | C | 1.9 | 3.1× | 1 | 0.0855 | 1 | 100 | 60 W t5b A | drop | 10% bursty | 1024 | yes |
| USB PD SPR 100 W (20 V × 5 A) | M | 3.2 | 5.3× | 1 | 0.0944 | 1 | 100 | 60 W t5b A | drop | 10% bursty | 1536 | yes |
| USB PD SPR 100 W (20 V × 5 A) | P | — | — | — | — | — | — | — | — | — | — | no fit |
| 150 W laptop adapter cap (already used in §22.6) | C | 8.0 | 8.8× | 1 | 0.1299 | 4 | 240 | 60 W t5b A | drop | 10% bursty | 1024 | yes |
| 150 W laptop adapter cap (already used in §22.6) | M | 8.4 | 9.2× | 1 | 0.1343 | 1 | 150 | 60 W t5b A | drop | 10% bursty | 4096 | no |
| 150 W laptop adapter cap (already used in §22.6) | P | 10.1 | 11.1× | 1 | 0.1455 | 1 | 150 | 60 W t5b A | drop | 10% bursty | 4608 | no |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | C | 15.9 | 10.9× | 1 | 0.1908 | 1 | 240 | 60 W t5b A | drop | 10% bursty | 8192 | no |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | M | 17.9 | 12.3× | 1 | 0.204 | 1 | 240 | 60 W t5b A | drop | 10% bursty | 8704 | no |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | P | 20.1 | 13.8× | 1 | 0.2193 | 1 | 240 | 60 W t5b A | drop | 10% bursty | 9216 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | C | 90.4 | 10.3× | 1 | 1.0657 | 1 | 1440 | 60 W t5b A | drop | 10% bursty | 46592 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | M | 97.1 | 11.1× | 1 | 1.106 | 1 | 1440 | 60 W t5b A | drop | 10% bursty | 47104 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | P | 103.9 | 11.9× | 1 | 1.1489 | 1 | 1440 | 60 W t5b A | drop | 10% bursty | 47616 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | C | 137.1 | 11.7× | 1 | 1.4118 | 2 | 1440 | 60 W t5b A | drop | 10% bursty | 35328 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | M | 147.7 | 12.6× | 1 | 1.4751 | 2 | 1440 | 60 W t5b A | drop | 10% bursty | 35840 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | P | 160.9 | 13.8× | 1 | 1.5695 | 4 | 1440 | 60 W t5b A | drop | 10% bursty | 18432 | no |
| 240 V 15 A, continuous 80% | C | 194.7 | 11.1× | 1 | 1.8462 | 4 | 2000 | 60 W t5b A | drop | 10% bursty | 25088 | no |
| 240 V 15 A, continuous 80% | M | 211.1 | 12.0× | 1 | 1.9551 | 4 | 2000 | 60 W t5b A | drop | 10% bursty | 25600 | no |
| 240 V 15 A, continuous 80% | P | 227.9 | 13.0× | 1 | 2.0553 | 4 | 2000 | 60 W t5b A | drop | 10% bursty | 26112 | no |
| 240 V 20 A, continuous 80% | C | 274.1 | 11.7× | 2 | 1.4118 | 2 | 1440 | 60 W t5b A | drop | 10% bursty | 35328 | no |
| 240 V 20 A, continuous 80% | M | 295.5 | 12.6× | 2 | 1.4751 | 2 | 1440 | 60 W t5b A | drop | 10% bursty | 35840 | no |
| 240 V 20 A, continuous 80% | P | 321.8 | 13.8× | 2 | 1.5695 | 4 | 1440 | 60 W t5b A | drop | 10% bursty | 18432 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | C | 411.2 | 11.7× | 3 | 1.4118 | 2 | 1440 | 60 W t5b A | drop | 10% bursty | 35328 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | M | 443.2 | 12.6× | 3 | 1.4751 | 2 | 1440 | 60 W t5b A | drop | 10% bursty | 35840 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | P | 482.8 | 13.8× | 3 | 1.5695 | 4 | 1440 | 60 W t5b A | drop | 10% bursty | 18432 | no |

## 4. Alternative best-combo sets

Same hook-ups, same pick rule, with the restrictions in each heading. These exist so the 60 W A + fabric-drop + 10% bursty speed-max is not mistaken for a chosen design.

### 4.1 Speed-max with bits ≥ 2,048 (no G2 flag)

Same pick rule, but any combo under the claim D1 2,048-bit floor is excluded.

| Hook-up | Line | Derated box TB/s | × NVL72 | Pkgs | Per-pkg wall kW | Towers | Cap W | GPU | Fabric | Gating | Bits | G2 |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---:|---|
| USB PD SPR 100 W (20 V × 5 A) | C | — | — | — | — | — | — | — | — | — | — | no fit |
| USB PD SPR 100 W (20 V × 5 A) | M | — | — | — | — | — | — | — | — | — | — | no fit |
| USB PD SPR 100 W (20 V × 5 A) | P | — | — | — | — | — | — | — | — | — | — | no fit |
| 150 W laptop adapter cap (already used in §22.6) | C | 7.0 | 7.7× | 1 | 0.1226 | 1 | 150 | 60 W t5b A | drop | 10% bursty | 3584 | no |
| 150 W laptop adapter cap (already used in §22.6) | M | 8.4 | 9.2× | 1 | 0.1343 | 1 | 150 | 60 W t5b A | drop | 10% bursty | 4096 | no |
| 150 W laptop adapter cap (already used in §22.6) | P | 10.1 | 11.1× | 1 | 0.1455 | 1 | 150 | 60 W t5b A | drop | 10% bursty | 4608 | no |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | C | 15.9 | 10.9× | 1 | 0.1908 | 1 | 240 | 60 W t5b A | drop | 10% bursty | 8192 | no |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | M | 17.9 | 12.3× | 1 | 0.204 | 1 | 240 | 60 W t5b A | drop | 10% bursty | 8704 | no |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | P | 20.1 | 13.8× | 1 | 0.2193 | 1 | 240 | 60 W t5b A | drop | 10% bursty | 9216 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | C | 90.4 | 10.3× | 1 | 1.0657 | 1 | 1440 | 60 W t5b A | drop | 10% bursty | 46592 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | M | 97.1 | 11.1× | 1 | 1.106 | 1 | 1440 | 60 W t5b A | drop | 10% bursty | 47104 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | P | 103.9 | 11.9× | 1 | 1.1489 | 1 | 1440 | 60 W t5b A | drop | 10% bursty | 47616 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | C | 137.1 | 11.7× | 1 | 1.4118 | 2 | 1440 | 60 W t5b A | drop | 10% bursty | 35328 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | M | 147.7 | 12.6× | 1 | 1.4751 | 2 | 1440 | 60 W t5b A | drop | 10% bursty | 35840 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | P | 160.9 | 13.8× | 1 | 1.5695 | 4 | 1440 | 60 W t5b A | drop | 10% bursty | 18432 | no |
| 240 V 15 A, continuous 80% | C | 194.7 | 11.1× | 1 | 1.8462 | 4 | 2000 | 60 W t5b A | drop | 10% bursty | 25088 | no |
| 240 V 15 A, continuous 80% | M | 211.1 | 12.0× | 1 | 1.9551 | 4 | 2000 | 60 W t5b A | drop | 10% bursty | 25600 | no |
| 240 V 15 A, continuous 80% | P | 227.9 | 13.0× | 1 | 2.0553 | 4 | 2000 | 60 W t5b A | drop | 10% bursty | 26112 | no |
| 240 V 20 A, continuous 80% | C | 274.1 | 11.7× | 2 | 1.4118 | 2 | 1440 | 60 W t5b A | drop | 10% bursty | 35328 | no |
| 240 V 20 A, continuous 80% | M | 295.5 | 12.6× | 2 | 1.4751 | 2 | 1440 | 60 W t5b A | drop | 10% bursty | 35840 | no |
| 240 V 20 A, continuous 80% | P | 321.8 | 13.8× | 2 | 1.5695 | 4 | 1440 | 60 W t5b A | drop | 10% bursty | 18432 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | C | 411.2 | 11.7× | 3 | 1.4118 | 2 | 1440 | 60 W t5b A | drop | 10% bursty | 35328 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | M | 443.2 | 12.6× | 3 | 1.4751 | 2 | 1440 | 60 W t5b A | drop | 10% bursty | 35840 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | P | 482.8 | 13.8× | 3 | 1.5695 | 4 | 1440 | 60 W t5b A | drop | 10% bursty | 18432 | no |

### 4.2 Existing T1 130 W / T2 600 W GPU classes only, no G2

Only the existing product GPU classes (T1 130 W and T2 600 W, SV applied). t5b 60/100/350 W assumption-A classes are excluded. Fabric may still be drop or shrink.

| Hook-up | Line | Derated box TB/s | × NVL72 | Pkgs | Per-pkg wall kW | Towers | Cap W | GPU | Fabric | Gating | Bits | G2 |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---:|---|
| USB PD SPR 100 W (20 V × 5 A) | C | — | — | — | — | — | — | — | — | — | — | no fit |
| USB PD SPR 100 W (20 V × 5 A) | M | — | — | — | — | — | — | — | — | — | — | no fit |
| USB PD SPR 100 W (20 V × 5 A) | P | — | — | — | — | — | — | — | — | — | — | no fit |
| 150 W laptop adapter cap (already used in §22.6) | C | — | — | — | — | — | — | — | — | — | — | no fit |
| 150 W laptop adapter cap (already used in §22.6) | M | 4.3 | 4.7× | 1 | 0.1454 | 1 | 150 | T1 130 W (SV) | drop | 10% bursty | 2048 | no |
| 150 W laptop adapter cap (already used in §22.6) | P | — | — | — | — | — | — | — | — | — | — | no fit |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | C | 12.9 | 8.8× | 1 | 0.2108 | 1 | 240 | T1 130 W (SV) | drop | 10% bursty | 6656 | no |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | M | 14.7 | 10.1× | 1 | 0.2243 | 1 | 240 | T1 130 W (SV) | drop | 10% bursty | 7168 | no |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | P | 16.8 | 11.5× | 1 | 0.2378 | 1 | 240 | T1 130 W (SV) | drop | 10% bursty | 7680 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | C | 90.4 | 10.3× | 1 | 1.1086 | 1 | 1440 | T1 130 W (SV) | drop | 10% bursty | 46592 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | M | 97.1 | 11.1× | 1 | 1.1489 | 1 | 1440 | T1 130 W (SV) | drop | 10% bursty | 47104 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | P | 103.9 | 11.9× | 1 | 1.1918 | 1 | 1440 | T1 130 W (SV) | drop | 10% bursty | 47616 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | C | 137.1 | 11.7× | 1 | 1.4547 | 2 | 1440 | T1 130 W (SV) | drop | 10% bursty | 35328 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | M | 147.7 | 12.6× | 1 | 1.518 | 2 | 1440 | T1 130 W (SV) | drop | 10% bursty | 35840 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | P | 158.7 | 13.6× | 1 | 1.5943 | 2 | 1440 | T1 130 W (SV) | drop | 10% bursty | 36352 | no |
| 240 V 15 A, continuous 80% | C | 190.7 | 10.9× | 1 | 1.8603 | 4 | 2000 | T1 130 W (SV) | drop | 10% bursty | 24576 | no |
| 240 V 15 A, continuous 80% | M | 206.8 | 11.8× | 1 | 1.9732 | 4 | 2000 | T1 130 W (SV) | drop | 10% bursty | 25088 | no |
| 240 V 15 A, continuous 80% | P | 223.5 | 12.8× | 1 | 2.0752 | 4 | 2000 | T1 130 W (SV) | drop | 10% bursty | 25600 | no |
| 240 V 20 A, continuous 80% | C | 274.1 | 11.7× | 2 | 1.4547 | 2 | 1440 | T1 130 W (SV) | drop | 10% bursty | 35328 | no |
| 240 V 20 A, continuous 80% | M | 295.5 | 12.6× | 2 | 1.518 | 2 | 1440 | T1 130 W (SV) | drop | 10% bursty | 35840 | no |
| 240 V 20 A, continuous 80% | P | 317.4 | 13.6× | 2 | 1.5943 | 2 | 1440 | T1 130 W (SV) | drop | 10% bursty | 36352 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | C | 411.2 | 11.7× | 3 | 1.4547 | 2 | 1440 | T1 130 W (SV) | drop | 10% bursty | 35328 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | M | 443.2 | 12.6× | 3 | 1.518 | 2 | 1440 | T1 130 W (SV) | drop | 10% bursty | 35840 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | P | 476.1 | 13.6× | 3 | 1.5943 | 2 | 1440 | T1 130 W (SV) | drop | 10% bursty | 36352 | no |

### 4.3 Fabric kept (NET_RATIO unchanged), no G2

Scale-up / board fabric kept at the existing NET_RATIO. Any GPU class in the screen may appear. Shrink and drop are excluded.

| Hook-up | Line | Derated box TB/s | × NVL72 | Pkgs | Per-pkg wall kW | Towers | Cap W | GPU | Fabric | Gating | Bits | G2 |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---:|---|
| USB PD SPR 100 W (20 V × 5 A) | C | — | — | — | — | — | — | — | — | — | — | no fit |
| USB PD SPR 100 W (20 V × 5 A) | M | — | — | — | — | — | — | — | — | — | — | no fit |
| USB PD SPR 100 W (20 V × 5 A) | P | — | — | — | — | — | — | — | — | — | — | no fit |
| 150 W laptop adapter cap (already used in §22.6) | C | 7.0 | 7.7× | 1 | 0.1316 | 1 | 150 | 60 W t5b A | keep | 10% bursty | 3584 | no |
| 150 W laptop adapter cap (already used in §22.6) | M | 8.4 | 9.2× | 1 | 0.1451 | 1 | 150 | 60 W t5b A | keep | 10% bursty | 4096 | no |
| 150 W laptop adapter cap (already used in §22.6) | P | 8.9 | 9.8× | 1 | 0.1486 | 2 | 150 | 60 W t5b A | keep | 10% bursty | 2048 | no |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | C | 15.9 | 10.9× | 1 | 0.2111 | 1 | 240 | 60 W t5b A | keep | 10% bursty | 8192 | no |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | M | 17.9 | 12.3× | 1 | 0.227 | 1 | 240 | 60 W t5b A | keep | 10% bursty | 8704 | no |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | P | 17.8 | 12.2× | 1 | 0.2265 | 4 | 240 | 60 W t5b A | keep | 10% bursty | 2048 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | C | 90.4 | 10.3× | 1 | 1.1814 | 1 | 1440 | 60 W t5b A | keep | 10% bursty | 46592 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | M | 97.1 | 11.1× | 1 | 1.2304 | 1 | 1440 | 60 W t5b A | keep | 10% bursty | 47104 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | P | 103.9 | 11.9× | 1 | 1.2819 | 1 | 1440 | 60 W t5b A | keep | 10% bursty | 47616 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | C | 137.1 | 11.7× | 1 | 1.5873 | 2 | 1440 | 60 W t5b A | keep | 10% bursty | 35328 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | M | 147.7 | 12.6× | 1 | 1.6643 | 2 | 1440 | 60 W t5b A | keep | 10% bursty | 35840 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | P | 103.9 | 8.9× | 1 | 1.2819 | 1 | 1440 | 60 W t5b A | keep | 10% bursty | 47616 | no |
| 240 V 15 A, continuous 80% | C | 194.7 | 11.1× | 1 | 2.0955 | 4 | 2000 | 60 W t5b A | keep | 10% bursty | 25088 | no |
| 240 V 15 A, continuous 80% | M | 211.1 | 12.0× | 1 | 2.2254 | 4 | 2000 | 60 W t5b A | keep | 10% bursty | 25600 | no |
| 240 V 15 A, continuous 80% | P | 227.9 | 13.0× | 1 | 2.3472 | 4 | 2000 | 60 W t5b A | keep | 10% bursty | 26112 | no |
| 240 V 20 A, continuous 80% | C | 274.1 | 11.7× | 2 | 1.5873 | 2 | 1440 | 60 W t5b A | keep | 10% bursty | 35328 | no |
| 240 V 20 A, continuous 80% | M | 295.5 | 12.6× | 2 | 1.6643 | 2 | 1440 | 60 W t5b A | keep | 10% bursty | 35840 | no |
| 240 V 20 A, continuous 80% | P | 227.9 | 9.8× | 1 | 2.3472 | 4 | 2000 | 60 W t5b A | keep | 10% bursty | 26112 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | C | 411.2 | 11.7× | 3 | 1.5873 | 2 | 1440 | 60 W t5b A | keep | 10% bursty | 35328 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | M | 443.2 | 12.6× | 3 | 1.6643 | 2 | 1440 | 60 W t5b A | keep | 10% bursty | 35840 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | P | 455.9 | 13.0× | 2 | 2.3472 | 4 | 2000 | 60 W t5b A | keep | 10% bursty | 26112 | no |

### 4.4 Ungated or 50% bursty gating only, no G2

Conservative activity: ungated or the already-modelled 50% bursty case only. The 10% bursty case is excluded. Fabric and GPU may vary.

| Hook-up | Line | Derated box TB/s | × NVL72 | Pkgs | Per-pkg wall kW | Towers | Cap W | GPU | Fabric | Gating | Bits | G2 |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---:|---|
| USB PD SPR 100 W (20 V × 5 A) | C | — | — | — | — | — | — | — | — | — | — | no fit |
| USB PD SPR 100 W (20 V × 5 A) | M | — | — | — | — | — | — | — | — | — | — | no fit |
| USB PD SPR 100 W (20 V × 5 A) | P | — | — | — | — | — | — | — | — | — | — | no fit |
| 150 W laptop adapter cap (already used in §22.6) | C | 7.0 | 7.7× | 1 | 0.1334 | 1 | 150 | 60 W t5b A | drop | 50% bursty | 3584 | no |
| 150 W laptop adapter cap (already used in §22.6) | M | 8.4 | 9.2× | 1 | 0.1473 | 1 | 150 | 60 W t5b A | drop | 50% bursty | 4096 | no |
| 150 W laptop adapter cap (already used in §22.6) | P | 4.5 | 4.9× | 1 | 0.1102 | 1 | 100 | 60 W t5b A | drop | 50% bursty | 2048 | no |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | C | 15.9 | 10.9× | 1 | 0.2162 | 1 | 240 | 60 W t5b A | drop | 50% bursty | 8192 | no |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | M | 17.9 | 12.3× | 1 | 0.2304 | 1 | 240 | 60 W t5b A | drop | 50% bursty | 8704 | no |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | P | 17.8 | 12.2× | 1 | 0.2296 | 4 | 240 | 60 W t5b A | drop | 50% bursty | 2048 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | C | 90.4 | 10.3× | 1 | 1.2141 | 1 | 1440 | 60 W t5b A | drop | 50% bursty | 46592 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | M | 97.1 | 11.1× | 1 | 1.2526 | 1 | 1440 | 60 W t5b A | drop | 50% bursty | 47104 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | P | 103.9 | 11.9× | 1 | 1.296 | 1 | 1440 | 60 W t5b A | drop | 50% bursty | 47616 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | C | 137.1 | 11.7× | 1 | 1.6282 | 2 | 1440 | 60 W t5b A | drop | 50% bursty | 35328 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | M | 147.7 | 12.6× | 1 | 1.6878 | 2 | 1440 | 60 W t5b A | drop | 50% bursty | 35840 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | P | 103.9 | 8.9× | 1 | 1.296 | 1 | 1440 | 60 W t5b A | drop | 50% bursty | 47616 | no |
| 240 V 15 A, continuous 80% | C | 194.7 | 11.1× | 1 | 2.156 | 4 | 2000 | 60 W t5b A | drop | 50% bursty | 25088 | no |
| 240 V 15 A, continuous 80% | M | 211.1 | 12.0× | 1 | 2.2724 | 4 | 2000 | 60 W t5b A | drop | 50% bursty | 25600 | no |
| 240 V 15 A, continuous 80% | P | 227.9 | 13.0× | 1 | 2.3646 | 4 | 2000 | 60 W t5b A | drop | 50% bursty | 26112 | no |
| 240 V 20 A, continuous 80% | C | 274.1 | 11.7× | 2 | 1.6282 | 2 | 1440 | 60 W t5b A | drop | 50% bursty | 35328 | no |
| 240 V 20 A, continuous 80% | M | 295.5 | 12.6× | 2 | 1.6878 | 2 | 1440 | 60 W t5b A | drop | 50% bursty | 35840 | no |
| 240 V 20 A, continuous 80% | P | 227.9 | 9.8× | 1 | 2.3646 | 4 | 2000 | 60 W t5b A | drop | 50% bursty | 26112 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | C | 411.2 | 11.7× | 3 | 1.6282 | 2 | 1440 | 60 W t5b A | drop | 50% bursty | 35328 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | M | 443.2 | 12.6× | 3 | 1.6878 | 2 | 1440 | 60 W t5b A | drop | 50% bursty | 35840 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | P | 455.9 | 13.0× | 2 | 2.3646 | 4 | 2000 | 60 W t5b A | drop | 50% bursty | 26112 | no |

### 4.5 Closest-to-existing-product: T1/T2 GPU, fabric keep, 50% bursty or ungated, no G2

Does not rely on a 60 W t5b GPU, does not drop or shrink the fabric, and does not use the 10% bursty case. This is the conservative comparison set, still not a picked SKU.

| Hook-up | Line | Derated box TB/s | × NVL72 | Pkgs | Per-pkg wall kW | Towers | Cap W | GPU | Fabric | Gating | Bits | G2 |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---:|---|
| USB PD SPR 100 W (20 V × 5 A) | C | — | — | — | — | — | — | — | — | — | — | no fit |
| USB PD SPR 100 W (20 V × 5 A) | M | — | — | — | — | — | — | — | — | — | — | no fit |
| USB PD SPR 100 W (20 V × 5 A) | P | — | — | — | — | — | — | — | — | — | — | no fit |
| 150 W laptop adapter cap (already used in §22.6) | C | — | — | — | — | — | — | — | — | — | — | no fit |
| 150 W laptop adapter cap (already used in §22.6) | M | — | — | — | — | — | — | — | — | — | — | no fit |
| 150 W laptop adapter cap (already used in §22.6) | P | — | — | — | — | — | — | — | — | — | — | no fit |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | C | 9.9 | 6.8× | 1 | 0.216 | 2 | 240 | T1 130 W (SV) | keep | 50% bursty | 2560 | no |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | M | 4.3 | 2.9× | 1 | 0.1571 | 1 | 150 | T1 130 W (SV) | keep | 50% bursty | 2048 | no |
| USB PD 3.1 EPR 240 W max (48 V × 5 A) | P | 5.6 | 3.8× | 1 | 0.1701 | 1 | 150 | T1 130 W (SV) | keep | 50% bursty | 2560 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | C | 48.7 | 5.6× | 1 | 0.9303 | 1 | 600 | T1 130 W (SV) | keep | 50% bursty | 25088 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | M | 52.8 | 6.0× | 1 | 0.9634 | 2 | 600 | T1 130 W (SV) | keep | 50% bursty | 12800 | no |
| 120 V 15 A home/office, continuous 80% (NEMA 5-15) | P | 58.1 | 6.6× | 1 | 1.0102 | 4 | 600 | T1 130 W (SV) | keep | 50% bursty | 6656 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | C | 90.4 | 7.7× | 1 | 1.3728 | 1 | 1440 | T1 130 W (SV) | keep | 50% bursty | 46592 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | M | 97.1 | 8.3× | 1 | 1.4199 | 1 | 1440 | T1 130 W (SV) | keep | 50% bursty | 47104 | no |
| 120 V 20 A home/office, continuous 80% (NEMA 5-20) | P | 103.9 | 8.9× | 1 | 1.4719 | 1 | 1440 | T1 130 W (SV) | keep | 50% bursty | 47616 | no |
| 240 V 15 A, continuous 80% | C | 190.7 | 10.9× | 1 | 2.4089 | 4 | 2000 | T1 130 W (SV) | keep | 50% bursty | 24576 | no |
| 240 V 15 A, continuous 80% | M | 206.8 | 11.8× | 1 | 2.5572 | 4 | 2000 | T1 130 W (SV) | keep | 50% bursty | 25088 | no |
| 240 V 15 A, continuous 80% | P | 214.6 | 12.2× | 1 | 2.5763 | 4 | 1920 | T1 130 W (SV) | keep | 50% bursty | 24576 | no |
| 240 V 20 A, continuous 80% | C | 190.7 | 8.2× | 1 | 2.4089 | 4 | 2000 | T1 130 W (SV) | keep | 50% bursty | 24576 | no |
| 240 V 20 A, continuous 80% | M | 206.8 | 8.8× | 1 | 2.5572 | 4 | 2000 | T1 130 W (SV) | keep | 50% bursty | 25088 | no |
| 240 V 20 A, continuous 80% | P | 223.5 | 9.6× | 1 | 2.6779 | 4 | 2000 | T1 130 W (SV) | keep | 50% bursty | 25600 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | C | 381.4 | 10.9× | 2 | 2.4089 | 4 | 2000 | T1 130 W (SV) | keep | 50% bursty | 24576 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | M | 413.6 | 11.8× | 2 | 2.5572 | 4 | 2000 | T1 130 W (SV) | keep | 50% bursty | 25088 | no |
| 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | P | 429.1 | 12.2× | 2 | 2.5763 | 4 | 1920 | T1 130 W (SV) | keep | 50% bursty | 24576 | no |

## 5. t5b small-device verify (honest difference)

A verify call with **Best-T2 stored knobs** (shape `hollow_rect4_c20`, inlet 26, and the other Best-T2 Value cell settings), 60 W GPU as in t5b assumption A, 1 tower, 150 W cap, seed 3203, returned **10.4 TB/s at 147 W package, 4608 bits, laser 32 W.**

The earlier shapes-job quote remains **9.6 TB/s at 143 W package, 3,072 bits** (`parallel-shapes-gen3/sims/t5b_small_device.py`, Gen-2 near, seed 3203, GPU 60 W, 1 tower, 150 W cap). The two figures are not the same run: this screen used the Best-T2 product-cell knobs, not t5b's raw Gen-2|near climb knobs. **10.4 TB/s at 147 W is not a replacement of the quoted 9.6 / 143 / 3,072 figure.** Both are reported. The 150 W Private speed-max in §3 (10.1 TB/s derated at 0.1455 kW wall, 4,608 bits) is the gated, derated, wall-accounted descendant of this verify family, not a third independent measurement.

## 6. What this does not decide — questions for project

1. A specific new GPU part is still a question if you want something other than the existing T1 130 W and T2 600 W classes or the already-used t5b assumptions (60 / 100 / 350 W, labelled A).
2. The 10% and 50% bursty gating cases are already in Section 23.15; a rated workstation/laptop workload is still an open choice if you want one number on the nameplate.
3. Fabric shrink is a 50% scale of the existing NET_RATIO term, not a new interconnect standard. If you want a different shrink factor, say so.
4. Laptop wall does not include the 0.3 kW tray CPU used on workstation hooks (that default would alone exceed 100–240 W). If a laptop should also host a separate high-power CPU, that is a new question.
5. A combo whose bit width is under 2,048 sits under audit G2 (claim D1 floor). Flagged, not changed.
6. Q3 was screened as keep / shrink / drop. On some hook-ups keep already matches drop on speed; on others drop is what fits the faster package. Which fabric option do you want as the preferred embodiment for each hook-up, if any?
7. The 1,440 W-cap 1-tower workstation families are model-accepted, not an existing T1 or T2 SKU. If you want a named product family (stay on the existing T1 130 W class, introduce a new mid-power class, or keep the cap-swept families as a catalogue only), say so.

A specific new GPU, a rated nameplate activity, a different shrink factor, a laptop CPU above the PD budget, and whether a G2 (< 2,048-bit) part is allowed, remain open as listed above. Nothing here is a final product pick.

## 7. What is unchanged

- Headline commercial rack figure is still Gen-2 Best T4 Private **16.8×** (7 packages, vents on). This screen does not change T3/T4 cells.
- Factory strategy in report §26 is untouched.
- Nuclear material stays only in `reactor-and-portfolio/` (pointer only elsewhere).
- Work-copy `base_v6.py` was not edited (wrapper / overlay screen only).
- G2 remains flagged, not edited, wherever bits < 2,048.
- Preferred-embodiment drawings can start under the 2:53 AM rules (Si or mirror primary; no 150×180 T4 on today's EMIB-T; one beam size per interface; C5 with F8 fallback; G1–G16 flagged). The set is **not claims-ready** and this screen does not make “everything perfect and ready.” The workstation / laptop SKU is still an open product choice, not a block on those drawing rules.
- No 5.76 kW deskside PSU was invented. No T1/T2 USD prices were invented. No new named GPU was invented.

Attribution: the ideas: Q1 smaller/fewer HBM, GPU stacks and towers for the 120 V workstation; Q2 smaller/fewer stacks for the laptop; Q3 try keep/shrink/drop of the scale-up fabric; combine 1, 2 and 3 for the best option per hook-up; latch-gated laser; C then M then P. GPU 60/100/350 W classes are existing t5b / §22.6 assumptions (A), not a newly named GPU. Fabric shrink (50% NET_RATIO) and drop (netk=0) are labelled scales of the existing fabric term. Best = maximum derated box TB/s that fits; ties prefer no G2 flag, lower wall, keep fabric, milder gating.

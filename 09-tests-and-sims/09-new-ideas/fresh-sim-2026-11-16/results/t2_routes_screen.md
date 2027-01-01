# T2 Workstation routes screen — bigger power, smaller chips, and both (PRIVATE)

CONFIDENTIAL — the project. Written 17 Nov 2026, about 3:09– (America/Los_Angeles) on the box only. **Nothing was filed, sent, uploaded, published or paid for.** Not legal, patent, electrical-code, or product-safety advice. The NEC figures below are a public sizing screen, not a wiring design.

**the direction (verbatim, 17 Nov 2026):**
[Chat quote omitted]

Logged as the in `../IDEA-PRISM-OPTICAL-STACK.md`.

**What is the:** the idea of three routes for the T2 Workstation line — (a) a bigger enclosure power budget, (b) a smaller package or chip, and (c) both — and that the work should stay the, with questions asked where a choice is still needed.

**What is not presented as the chosen design:** the specific circuit classes, vendor PSU ratings, and package-size hook-ups tabulated below. Those are **implementation options (review), pending the selection**. This file **does not pick a final design**. The open choices are listed as questions at the end.

Backups first, fixed seeds, no invented numbers. Work-copy `base_v6.py` was not edited. Enclosure × uses the same method as the published 16.8× / last night's T1–T2 screen (floor into the budget, × 0.97 derate, then vents; AC wall chain 0.88).

---

## 0. Bottom line (screen only — not a pick)

- A standard **120 V 15 A or 20 A** circuit (continuous **1.44 / 1.92 kW** under NEC 210.19(A) / 210.20(A)), and the cited **2.20–2.25 kW** deskside PSU class from last night, still **host 0 packages of the full T2 chip** at every gen, version and C/M/P line.
- The full T2 chip first fits, under this method, at a **240 V 20 A continuous 3.84 kW** class for **Gen-1 In-between / Best** and **Gen-2 In-between / Best** (1 package; Gen-2 Best Private **7.3×**). Gen-1 Cheapest Private and all **Gen-2 Cheapest** T2 lines still do not fit at 3.84 kW (the cheapest build's shelf laser / package-only links raise wall power).
- At a **240 V 30 A continuous 5.76 kW** class (circuit limit only; no deskside PSU at this rating is in our cited vendor list): Gen-1 Cheapest Private T2 finally fits (1 pkg); Gen-2 In-between / Best T2 stay at 1 package (Best Private **4.8×**, lower than at 3.84 kW because the same one package is divided by a larger budget); **Gen-2 Cheapest Military and Private T2 still do not fit** (Private needs **6.60 kW** for 1 package).
- **Smaller existing packages** (route b / c) change the picture on ordinary outlets: a **T1 Edge chip in a workstation box** already fits 1 package of Gen-2 Best Private on a **120 V 15 A continuous 1.44 kW** circuit at **6.1×**, and Gen-2 In-between / Best T1 fit 1 package from 1.44 kW up. The existing §22.6 cut-downs are listed with package kW only (wall not modelled the same way).
- Nothing here raises the commercial 16.8× rack figure. These are enclosure × for a deskside / workstation box versus the same Vera Rubin 6.17 TB/s per kW yardstick.

---

## 1. Cited enclosure budgets (implementation options, not a pick)

Continuous circuit figures use **NEC (NFPA 70) 210.19(A) and 210.20(A)**: for a continuous load (one expected to run three hours or more), the overcurrent device and the conductors must be at least 125% of that load, which is the same as saying the continuous load must stay at or under **80%** of the circuit rating. A compute box that stays on is treated as continuous (A). Vendor PSU watts are the published output ratings already cited last night. **The usable budget for a hook-up is the lower of the circuit continuous limit and the PSU rating.**

| Budget (kW) | Kind | Label | Source (short) |
|---:|---|---|---|
| 1.44 | circuit_continuous | 120 V 15 A, continuous 80% | NEC (NFPA 70) 210.19(A) and 210.20(A): continuous load ≤ 80% of the circuit rating. 15 A × 120 V × 0.80 = 1.44 kW. Typical US office/home receptacle. |
| 1.50 | vendor_psu | Dell Precision 7960 Platinum PSU at 108–180 VAC (1500 W) | Dell Precision 7960 Tower Setup and Specifications, power ratings: 1500 W at 108–180 VAC / 2200 W at 181–240 VAC, 80 PLUS Platinum. |
| 1.80 | vendor_psu | Dell PowerEdge XR5610 / XR8000r 1800 W high-line PSU (also 120 V 15 A nameplate) | Dell XR5610 spec sheet / XR8000r PSU table: 1800 W mixed-mode at 200–240 VAC. Note: a 120 V 15 A circuit's continuous limit is only 1.44 kW, so this PSU rating is not available on … |
| 1.92 | circuit_continuous | 120 V 20 A, continuous 80% | NEC 210.19(A) / 210.20(A). 20 A × 120 V × 0.80 = 1.92 kW. Typical US 20 A receptacle circuit. |
| 2.20 | vendor_psu | Dell Precision 7960 Platinum PSU at 181–240 VAC (2200 W) — last night's T2 class | Dell Precision 7960 Setup and Specifications: 2200 W at 181–240 VAC; 20 A / 240 V cord (Dell KB 000299935). Limited to the 240 V circuit, not a 120 V receptacle. |
| 2.25 | vendor_psu | HP Z8 Fury G5 dual-PSU aggregate 2250 W | HP Z8 Fury G5 QuickSpecs / product page: dual 1125 W @110 V or 1450 W @200 V, 2250 W aggregate mode (two cords). |
| 2.88 | circuit_continuous | 240 V 15 A, continuous 80% (also two 120 V 15 A circuits, 2 × 1.44 kW) | NEC 210.19(A) / 210.20(A). 15 A × 240 V × 0.80 = 2.88 kW. Dual-cord 120 V 15 A is the same arithmetic if both cords are on separate 15 A circuits; the vendor PSU must also support … |
| 3.84 | circuit_continuous | 240 V 20 A, continuous 80% (also two 120 V 20 A circuits, 2 × 1.92 kW) | NEC 210.19(A) / 210.20(A). 20 A × 240 V × 0.80 = 3.84 kW. A 2200–2250 W deskside PSU on 240 V 20 A is limited by the PSU, not this circuit. |
| 5.76 | circuit_continuous | 240 V 30 A, continuous 80% | NEC 210.19(A) / 210.20(A). 30 A × 240 V × 0.80 = 5.76 kW. A dedicated equipment circuit class. No deskside PSU at this rating is cited in our vendor list (top cited deskside PSU is… |

No 5.76 kW deskside PSU is cited. That row is the **240 V 30 A circuit limit only**, if project later chooses a supply that can use it.

---

## 2. Route (b) — existing smaller packages (no new knobs)

Only packages already in the model or already quoted in §22.6 are used. No new tower-count or lane-count run was added.

### 2.1 Commercial T1 (smaller chip) and T2 (full workstation chip)

Wall kW includes PDN, the 0.3 kW CPU share, laser and chain, same as last night. `min kW for 1 pkg` is the enclosure budget that would just floor one package (arithmetic, not a new public class).

| Gen | Version | Package | Line | Package TB/s | Package kW | TB/s per pkg kW | × NVL72 on per-kW | Wall kW | Min enclosure kW for 1 pkg |
|---|---|---|---|---:|---:|---:|---:|---:|---:|
| Gen-1 | Cheapest/fastest | T2 Workstation | C | 35.8 | 1.53 | 23.4 | 3.8× | 2.85 | 3.23 |
| Gen-1 | Cheapest/fastest | T2 Workstation | M | 42.2 | 1.72 | 24.5 | 4.0× | 3.19 | 3.63 |
| Gen-1 | Cheapest/fastest | T2 Workstation | P | 49.2 | 1.9 | 25.9 | 4.2× | 3.55 | 4.03 |
| Gen-1 | In-between | T2 Workstation | C | 35.8 | 1.53 | 23.4 | 3.8× | 2.2 | 2.43 |
| Gen-1 | In-between | T2 Workstation | M | 42.2 | 1.72 | 24.5 | 4.0× | 2.44 | 2.69 |
| Gen-1 | In-between | T2 Workstation | P | 49.2 | 1.9 | 25.9 | 4.2× | 2.67 | 2.94 |
| Gen-1 | Best-in-slot | T2 Workstation | C | 35.8 | 1.53 | 23.4 | 3.8× | 2.2 | 2.42 |
| Gen-1 | Best-in-slot | T2 Workstation | M | 42.2 | 1.72 | 24.5 | 4.0× | 2.43 | 2.68 |
| Gen-1 | Best-in-slot | T2 Workstation | P | 49.2 | 1.9 | 25.9 | 4.2× | 2.65 | 2.93 |
| Gen-2 | Cheapest/fastest | T2 Workstation | C | 109.2 | 1.78 | 61.3 | 9.9× | 4.66 | 5.29 |
| Gen-2 | Cheapest/fastest | T2 Workstation | M | 130.4 | 1.9 | 68.6 | 11.1× | 5.24 | 5.95 |
| Gen-2 | Cheapest/fastest | T2 Workstation | P | 153.5 | 1.98 | 77.5 | 12.6× | 5.8 | 6.6 |
| Gen-2 | In-between | T2 Workstation | C | 109.2 | 1.78 | 61.3 | 9.9× | 2.64 | 2.91 |
| Gen-2 | In-between | T2 Workstation | M | 130.4 | 1.9 | 68.6 | 11.1× | 2.82 | 3.11 |
| Gen-2 | In-between | T2 Workstation | P | 153.5 | 1.98 | 77.5 | 12.6× | 2.96 | 3.26 |
| Gen-2 | Best-in-slot | T2 Workstation | C | 143.1 | 1.8 | 79.5 | 12.9× | 2.69 | 2.97 |
| Gen-2 | Best-in-slot | T2 Workstation | M | 156.2 | 1.91 | 81.8 | 13.3× | 2.85 | 3.14 |
| Gen-2 | Best-in-slot | T2 Workstation | P | 169.8 | 1.99 | 85.3 | 13.8× | 2.97 | 3.28 |
| Gen-1 | Cheapest/fastest | T1 Edge | C | 9.9 | 0.4 | 24.8 | 4.0× | 0.98 | 1.11 |
| Gen-1 | Cheapest/fastest | T1 Edge | M | 12.7 | 0.47 | 27.0 | 4.4× | 1.11 | 1.26 |
| Gen-1 | Cheapest/fastest | T1 Edge | P | 15.6 | 0.56 | 27.9 | 4.5× | 1.29 | 1.46 |
| Gen-1 | In-between | T1 Edge | C | 9.9 | 0.4 | 24.8 | 4.0× | 0.81 | 0.89 |
| Gen-1 | In-between | T1 Edge | M | 12.7 | 0.47 | 27.0 | 4.4× | 0.89 | 0.98 |
| Gen-1 | In-between | T1 Edge | P | 15.6 | 0.56 | 27.9 | 4.5× | 1.01 | 1.12 |
| Gen-1 | Best-in-slot | T1 Edge | C | 9.9 | 0.4 | 24.8 | 4.0× | 0.81 | 0.89 |
| Gen-1 | Best-in-slot | T1 Edge | M | 12.7 | 0.47 | 27.0 | 4.4× | 0.89 | 0.98 |
| Gen-1 | Best-in-slot | T1 Edge | P | 15.6 | 0.56 | 27.9 | 4.5× | 1.0 | 1.11 |
| Gen-2 | Cheapest/fastest | T1 Edge | C | 29.1 | 0.52 | 56.0 | 9.1× | 1.52 | 1.73 |
| Gen-2 | Cheapest/fastest | T1 Edge | M | 34.7 | 0.56 | 62.0 | 10.1× | 1.69 | 1.92 |
| Gen-2 | Cheapest/fastest | T1 Edge | P | 40.9 | 0.59 | 69.3 | 11.2× | 1.85 | 2.1 |
| Gen-2 | In-between | T1 Edge | C | 29.1 | 0.52 | 56.0 | 9.1× | 0.98 | 1.09 |
| Gen-2 | In-between | T1 Edge | M | 34.7 | 0.56 | 62.0 | 10.1× | 1.05 | 1.15 |
| Gen-2 | In-between | T1 Edge | P | 40.9 | 0.59 | 69.3 | 11.2× | 1.09 | 1.2 |
| Gen-2 | Best-in-slot | T1 Edge | C | 43.7 | 0.51 | 85.7 | 13.9× | 0.99 | 1.09 |
| Gen-2 | Best-in-slot | T1 Edge | M | 48.5 | 0.54 | 89.8 | 14.6× | 1.03 | 1.14 |
| Gen-2 | Best-in-slot | T1 Edge | P | 53.6 | 0.57 | 94.0 | 15.2× | 1.08 | 1.19 |

### 2.2 Existing cut-downs and small-partial builds (§22.6 / shapes job)

These kW figures are **package draw**, not enclosure wall. Wall (PDN, CPU, laser, facility chain) was not modelled with `rack_line` for these rows. A package that is under a budget can still fail at the wall. Quoted rows were not rerun in the merged model.

| Package | Package TB/s | Package kW | TB/s per pkg kW | × NVL72 on per-kW | Wall kW | Source |
|---|---:|---:|---:|---:|---|---|
| Edge card (GPU 350 W, 4 towers, 1.2 kW cap) | 27.6 | 1.12 | 24.6 | 4.0× | not modelled | §22.6 merged, square and 4:1 same |
| Workstation / budget cut-down (GPU 600 W, 4 towers, 2 kW cap) | 46.1 | 1.89 | 24.4 | 4.0× | not modelled | §22.6 merged, square and 4:1 same |
| 2-tower partial, square (Gen-1 GPU, no cap) | 25.3 | 1.71 | 14.8 | 2.4× | not modelled | §22.6 merged, square |
| 2-tower partial, 4:1 rect (Gen-1 GPU, no cap) | 27.6 | 1.78 | 15.5 | 2.5× | not modelled | §22.6 merged, 4:1 rect |
| Gen-2-near half package (6 towers, 2.5 kW cap) | 163.2 | 2.49 | 65.5 | 10.6× | not modelled | §22.6 merged (shapes job had 153.6 TB/s; +6 % small-cell RNG path) |
| Small device, 150 W cap, Gen-2-near memory (quoted, not rerun) (quoted, not rerun) | 9.6 | 0.143 | 67.1 | 10.9× | not modelled | parallel-shapes-gen3, seed 3203; quoted in §22.6, not rerun in the merged model |
| Small device, 300 W cap, Gen-2-near memory (quoted, not rerun) (quoted, not rerun) | 24.0 | 0.301 | 79.7 | 12.9× | not modelled | shapes job; quoted in the ladder / §18.2, not rerun in the merged model |
| Laptop on today's Gen-1 memory, 150 W cap | — | — | — | — | — | §22.6: does not fit 150 W; needs a smaller-tower design below claim D1's 2,048-bit floor (G2, flagged) |

---

## 3. Routes (a) and (c) — enclosure grid for T1 and T2 chips

Each cell is packages fitted / × NVL72 with vents, C / M / P. **0** means the cited budget does not host that line. T1 in this table is a **smaller existing chip placed in the workstation enclosure** (route b or c), not a new invention.

### 3.1 Full T2 Workstation chip vs enclosure budget (route a)

Entries are **pkgs / ×** for C, then M, then P. All-zero rows at 1.44–2.25 kW are the same result as last night, now shown against every cited class.

| Gen / version | 1.44 kW C/M/P pkgs (P × if ≥1) | 1.50 kW C/M/P pkgs (P × if ≥1) | 1.80 kW C/M/P pkgs (P × if ≥1) | 1.92 kW C/M/P pkgs (P × if ≥1) | 2.20 kW C/M/P pkgs (P × if ≥1) | 2.25 kW C/M/P pkgs (P × if ≥1) | 2.88 kW C/M/P pkgs (P × if ≥1) | 3.84 kW C/M/P pkgs (P × if ≥1) | 5.76 kW C/M/P pkgs (P × if ≥1) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Gen-1 Cheapest/fastest | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 1/1/0 | 1/1/1 (P 1.4×) |
| Gen-1 In-between | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 1/1/0 | 1/1/1 (P 2.1×) | 2/2/1 (P 1.4×) |
| Gen-1 Best-in-slot | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 1/1/0 | 1/1/1 (P 2.1×) | 2/2/1 (P 1.4×) |
| Gen-2 Cheapest/fastest | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 1/0/0 |
| Gen-2 In-between | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 1/1/1 (P 6.6×) | 1/1/1 (P 4.4×) |
| Gen-2 Best-in-slot | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 1/1/1 (P 7.3×) | 1/1/1 (P 4.8×) |

Reading the first T2-feasible cited class for the headline Gen-2 Best Private line: **3.84 kW** (240 V 20 A continuous, or two 120 V 20 A circuits), 1 package, **7.3×** (44.2 / 44.8 TB/s per kW). At 5.76 kW it is still 1 package, **4.8×** (29.5 / 29.9 TB/s per kW). The drop is expected with the floor method when you cannot add a second package.

### 3.2 T1 Edge chip in the same enclosure (routes b / c — smaller existing chip)

Same C/M/P pkgs format, with Private × when at least one package fits.

| Gen / version | 1.44 kW C/M/P pkgs (P × if ≥1) | 1.50 kW C/M/P pkgs (P × if ≥1) | 1.80 kW C/M/P pkgs (P × if ≥1) | 1.92 kW C/M/P pkgs (P × if ≥1) | 2.20 kW C/M/P pkgs (P × if ≥1) | 2.25 kW C/M/P pkgs (P × if ≥1) | 2.88 kW C/M/P pkgs (P × if ≥1) | 3.84 kW C/M/P pkgs (P × if ≥1) | 5.76 kW C/M/P pkgs (P × if ≥1) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Gen-1 Cheapest/fastest | 1/1/0 | 1/1/1 (P 1.7×) | 1/1/1 (P 1.4×) | 1/1/1 (P 1.3×) | 1/1/1 (P 1.2×) | 2/1/1 (P 1.2×) | 2/2/1 (P 0.9×) | 3/3/2 (P 1.3×) | 5/4/3 (P 1.3×) |
| Gen-1 In-between | 1/1/1 (P 1.8×) | 1/1/1 (P 1.7×) | 2/1/1 (P 1.4×) | 2/1/1 (P 1.3×) | 2/2/1 (P 1.2×) | 2/2/2 (P 2.3×) | 3/2/2 (P 1.8×) | 4/3/3 (P 2.0×) | 6/5/5 (P 2.2×) |
| Gen-1 Best-in-slot | 1/1/1 (P 1.8×) | 1/1/1 (P 1.7×) | 2/1/1 (P 1.4×) | 2/1/1 (P 1.3×) | 2/2/1 (P 1.2×) | 2/2/2 (P 2.3×) | 3/2/2 (P 1.8×) | 4/3/3 (P 2.0×) | 6/5/5 (P 2.2×) |
| Gen-2 Cheapest/fastest | 0/0/0 | 0/0/0 | 1/0/0 | 1/1/0 | 1/1/1 (P 3.0×) | 1/1/1 (P 3.0×) | 1/1/1 (P 2.3×) | 2/2/1 (P 1.8×) | 3/3/2 (P 2.3×) |
| Gen-2 In-between | 1/1/1 (P 4.7×) | 1/1/1 (P 4.5×) | 1/1/1 (P 3.7×) | 1/1/1 (P 3.5×) | 2/1/1 (P 3.0×) | 2/1/1 (P 3.0×) | 2/2/2 (P 4.7×) | 3/3/3 (P 5.3×) | 5/4/4 (P 4.7×) |
| Gen-2 Best-in-slot | 1/1/1 (P 6.1×) | 1/1/1 (P 5.9×) | 1/1/1 (P 4.9×) | 1/1/1 (P 4.6×) | 2/1/1 (P 4.0×) | 2/1/1 (P 3.9×) | 2/2/2 (P 6.1×) | 3/3/3 (P 6.9×) | 5/5/4 (P 6.1×) |

### 3.3 Cut-downs vs budget — package-draw test only

✓ = package kW is at or under the budget; ✓c = also at or under budget × 0.88 (facility chain only, still no PDN/CPU/laser); ✗ = package kW already exceeds the budget. These marks are **optimistic** except for a hard ✗.

| Package | kW | 1.44 | 1.50 | 1.80 | 1.92 | 2.20 | 2.25 | 2.88 | 3.84 | 5.76 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Edge card (GPU 350 W, 4 towers, 1.2 kW cap) | 1.12 | ✓c | ✓c | ✓c | ✓c | ✓c | ✓c | ✓c | ✓c | ✓c |
| Workstation / budget cut-down (GPU 600 W, 4 towers, 2 kW cap) | 1.89 | ✗ | ✗ | ✗ | ✓ | ✓c | ✓c | ✓c | ✓c | ✓c |
| 2-tower partial, square (Gen-1 GPU, no cap) | 1.71 | ✗ | ✗ | ✓ | ✓ | ✓c | ✓c | ✓c | ✓c | ✓c |
| 2-tower partial, 4:1 rect (Gen-1 GPU, no cap) | 1.78 | ✗ | ✗ | ✓ | ✓ | ✓c | ✓c | ✓c | ✓c | ✓c |
| Gen-2-near half package (6 towers, 2.5 kW cap) | 2.49 | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓c | ✓c | ✓c |
| Small device, 150 W cap, Gen-2-near memory (quoted, not rerun) | 0.143 | ✓c | ✓c | ✓c | ✓c | ✓c | ✓c | ✓c | ✓c | ✓c |
| Small device, 300 W cap, Gen-2-near memory (quoted, not rerun) | 0.301 | ✓c | ✓c | ✓c | ✓c | ✓c | ✓c | ✓c | ✓c | ✓c |
| Laptop on today's Gen-1 memory, 150 W cap | — | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a |

The Gen-2-near half package (2.49 kW package) already exceeds every cited deskside PSU (2.20–2.25 kW) and every 120 V circuit; it only goes ✓ at 2.88 kW and above, and ✓c at 3.84 kW and above. The §22.6 'workstation / budget' cut-down (1.89 kW package) is under a 120 V 20 A continuous 1.92 kW circuit on package draw alone (✓) but not after the 0.88 chain (✗), so it should **not** be treated as a proven fit on that circuit until wall is modelled. Small devices at 143 W and 301 W (quoted) sit well under every budget on package draw.

---

## 4. Feasible regions (summary)

A region is **feasible** here when the model floors at least one package (T1/T2 commercial cells) or, for cut-downs, when the package draw plus the 0.88 chain is at or under the budget (still optimistic).

| Region | 120 V 15 A cont. 1.44 kW | 120 V 20 A cont. 1.92 kW | Cited deskside PSU 2.20–2.25 kW | 240 V 15 A cont. 2.88 kW | 240 V 20 A cont. 3.84 kW | 240 V 30 A cont. 5.76 kW (circuit only) |
|---|---|---|---|---|---|---|
| Full T2, Gen-2 Best / In-between, C/M/P | no | no | no | no | **yes, 1 pkg** (Best P **7.3×**; In-between P **6.6×**) | **yes, 1 pkg** (Best P **4.8×**) |
| Full T2, Gen-2 Cheapest, Private / Military | no | no | no | no | no (needs 6.60 / 5.95 kW) | no (Private still short) / Commercial yes at 5.76 |
| Full T2, Gen-1 Best / In-between Private | no | no | no | no (C/M yes, P needs 2.93–2.94 kW) | **yes, 1 pkg** | **yes, 1 pkg** |
| Full T2, Gen-1 Cheapest Private | no | no | no | no | no (needs 4.03 kW) | **yes, 1 pkg** |
| T1 chip in the workstation box, Gen-2 Best Private | **yes, 1 pkg, 6.1×** | yes, 1 pkg | yes, 1 pkg (2.20 kW) / 1 pkg (2.25 kW) | yes, 2 pkgs | yes, 3 pkgs | yes, 4 pkgs |
| T1 chip, Gen-2 Cheapest Private | no (needs 2.10 kW) | no (needs 2.10 kW) | **yes at 2.20 kW, 1 pkg** | yes | yes | yes |
| §22.6 workstation/budget cut-down 1.89 kW (package only) | no (even on package kW) | package ✓, chain ✗ — not proven | package ✓c at 2.20+ | package ✓c | package ✓c | package ✓c |
| §22.6 2-tower / edge card (package only) | edge card package ✓c; 2-tower ✗ or chain-only | 2-tower package ✓, chain tight or ✓c | package ✓c | package ✓c | package ✓c | package ✓c |
| Quoted small device 143 W / 301 W | package ✓c | package ✓c | package ✓c | package ✓c | package ✓c | package ✓c |
| Laptop on today's Gen-1 memory, 150 W cap | does not fit the cap (§22.6); G2 flagged if a < 2,048-bit tower is pursued | same | same | same | same | same |


---

## 5. Questions for project (please choose or replace)

These are asked because you said "ask anything needed." None of the answers is pre-selected. Whatever you pick, the hook-up remains an **implementation option (review) until you choose it**.

1. **Which outlet / voltage class** do you want the workstation product to live on? 120 V 15 A, 120 V 20 A, a single 240 V 15/20/30 A dedicated circuit, or a dual-cord box on two 120 V circuits (the HP aggregate-PSU style)?
2. **May the box assume a 240 V receptacle**, or must it run on an ordinary US 120 V office outlet?
3. **What package size** should the workstation use? The full T2 chip (needs at least the 3.84 kW class for Gen-2 Best/In-between Private); a T1 chip in the workstation box (fits a 120 V 15 A continuous circuit for Gen-2 Best Private); a §22.6 cut-down (workstation/budget 46.1 TB/s, 2-tower, edge card, half package, or the quoted small device); or something else from the existing catalogue?
4. **Which generation and version and C/M/P line** for that box? The cheapest T2 build is the hardest to power (Gen-2 Cheapest Private still needs 6.60 kW, above every cited circuit class here).
5. If you want the **full Gen-2 Best T2 chip on a deskside PSU we have already cited (2.20–2.25 kW)**, that combination **does not fit** under this method. Would you rather raise the enclosure class (question 1) or shrink the chip (question 3)?
6. If you want a **5.76 kW / 240 V 30 A** class, we do not yet have a cited deskside PSU at that rating — only the circuit limit. Do you want that class kept as an option, or dropped until a vendor PSU is named?
7. For cut-downs that only have package kW today, do you want a later wall-power model (same PDN/CPU/laser/chain method) before treating them as workstation SKUs?

---

## 6. Claim-scope flags (not edited)

- A laptop / smaller-than-2,048-bit tower, if you choose it, still sits under audit **G2** (claim D1's 2,048-bit floor). Flagged, not changed.
- No claim or draft file was edited. No nuclear content was added to chip files.

Machine-readable grid: `results/t2_routes_screen.json`. Script: `sims/t2_routes_screen.py`.


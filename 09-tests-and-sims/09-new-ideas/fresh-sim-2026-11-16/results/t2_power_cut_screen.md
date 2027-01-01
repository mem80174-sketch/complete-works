# T2 / T1 power-cut and hook-up screen

**project, 3:15 / 3:21 /, 17 Nov 2026. This is a screen, not a chosen design.** Times are America/Los_Angeles (PT).

The ideas, kept as the:

- **3:15:** cut T2 Workstation wall power by using one of **the** already-logged laser alternatives, and/or by removing the highest-power feature(s). ask anything still needed.
- **3:21:** hook-ups are ordinary US 120 V home/office outlets, plus a 240 V dryer outlet, plus laptop power by USB-C and/or the barrel DC jack (both are screened; USB-C is the USB PD connector, the barrel jack is a separate OEM adapter path). Workstation and edge release order is **C, then M, then P** (kept).
- **3:24:** for chip size and how many chips per box, build **all three** goals as variants, for coverage: (1) maximum speed per box, (2) lowest price per box, (3) several small swappable chips — each per outlet class and per C / M / P. selected all three, not one.

Specific circuit citations, activity cases, and package hook-ups that are not already the choices are **implementation options (review), pending the selection.** No single product design is picked. Work-copy `base_v6.py` was not edited. No numbers were invented. Nothing was filed or sent.

## 0. What fits a normal 120 V home/office outlet

Ordinary US home/office outlets, NEC 210.19(A) / 210.20(A), continuous 80%:

- **120 V 15 A (NEMA 5-15): 1.44 kW.** A full T2 chip does **not** fit, even after the latch-gated laser (Gen-2 Best Private: wall 2.97 kW as-built, **2.44 kW / 2.69 kW min AC** at the already-modelled 10% bursty case). A **T1 Edge chip does fit**, 1 package: Gen-2 Best Private **53.6 TB/s, 6.1×**, min AC 1.19 kW (as-built) or 1.04 kW with 10% bursty gating. Commercial of that T1: **43.7 TB/s, 5.0×**, min AC 1.09 kW.
- **120 V 20 A (NEMA 5-20): 1.92 kW.** Full T2 still does **not** fit (gated Private still needs 2.69 kW AC). One T1 still fits. Commercial of Gen-2 Best T1 with 10% bursty gating fits **2 packages, 87.5 TB/s, 7.5×**. Private of that T1 still fits only 1 package at 1.92 kW (min AC 1.04 kW; the floor is 1).

No wall-modelled T1 or T2 package fits a laptop USB-C PD 100 W or 240 W budget, or the already-modelled 150 W adapter cap. The quoted small device (9.6 TB/s at 143 W package draw) is package-kW only and is not a wall proof. A Gen-1 laptop on today's memory still does not fit 150 W (G2 flagged).

## 1. Cited hook-ups

| Budget | Class | Citation |
|---|---|---|
| **1.44 kW** | 120 V 15 A home/office outlet, continuous 80% (NEMA 5-15) | NEC (NFPA 70) 210.19(A) and 210.20(A): continuous load ≤ 80% of the circuit rating. 15 A × 120 V × 0.80 = 1.44 kW. Ordinary US home/office receptacle. |
| **1.92 kW** | 120 V 20 A home/office outlet, continuous 80% (NEMA 5-20) | NEC 210.19(A) / 210.20(A). 20 A × 120 V × 0.80 = 1.92 kW. A 20 A US home/office circuit (not every room has one). |
| **1.5 kW** | Dell Precision 7960 Platinum PSU 1500 W at 108–180 VAC | Dell Precision 7960 Tower Setup and Specifications: 1500 W at 108–180 VAC / 2200 W at 181–240 VAC, 80 PLUS Platinum. |
| **1.8 kW** | Dell PowerEdge XR5610 / XR8000r 1800 W high-line PSU | Dell XR5610 spec sheet / XR8000r PSU table: 1800 W mixed-mode at 200–240 VAC. A 120 V 15 A circuit's continuous limit is 1.44 kW, so this rating is not available on that circuit. |
| **2.2 kW** | Dell Precision 7960 Platinum PSU 2200 W at 181–240 VAC | Dell Precision 7960 Setup and Specifications: 2200 W at 181–240 VAC. 240 V side, not a 120 V receptacle. |
| **2.25 kW** | HP Z8 Fury G5 dual-PSU aggregate 2250 W | HP Z8 Fury G5 QuickSpecs: dual 1125 W @110 V or 1450 W @200 V, 2250 W aggregate (two cords). |
| **2.88 kW** | 240 V 15 A, continuous 80% (or two 120 V 15 A circuits) | NEC 210.19(A) / 210.20(A). 15 A × 240 V × 0.80 = 2.88 kW. |
| **3.84 kW** | 240 V 20 A, continuous 80% (or two 120 V 20 A circuits) | NEC 210.19(A) / 210.20(A). 20 A × 240 V × 0.80 = 3.84 kW. |
| **5.76 kW** | 240 V 30 A dryer outlet, continuous 80% (NEMA 14-30 / 10-30 class) | NEC 210.19(A) / 210.20(A). 30 A × 240 V × 0.80 = 5.76 kW. Typical US electric-dryer receptacle class (NEMA 14-30 or 10-30). Circuit limit only: no deskside PSU at this rating is in the cited vendor list (top cited 2.20–2.25 kW). |
| **0.1 kW** | USB Power Delivery SPR, 100 W (20 V × 5 A) | USB-IF, USB Power Delivery Specification Rev. 3.0 / 3.1 Standard Power Range: maximum 20 V × 5 A = 100 W. Common USB-C laptop cap below EPR. |
| **0.15 kW** | 150 W laptop adapter cap (already used in §22.6) | Existing model cap for the laptop / small-device screen in FRESH-SIM-REPORT §22.6 / PRODUCT-LADDER (150 W). Used here as the already-modelled barrel-jack / brick class. No new barrel-jack wattage is invented; OEM nameplates vary. |
| **0.24 kW** | USB Power Delivery 3.1 EPR, 240 W max (48 V × 5 A) | USB-IF, USB Power Delivery Specification Revision 3.1, Extended Power Range: 28 V / 36 V / 48 V at 5 A, maximum 48 V × 5 A = 240 W. USB-C is the PD connector; a barrel DC jack is a separate OEM path, also screened at the 150 W cap above. |
| **0.3 kW** | 300 W small-device cap already used in the quoted 24.0 TB/s device | Existing 300 W cap for the quoted 24.0 TB/s / 301 W small device (PRODUCT-LADDER / §18.2 / §22.6). Not a new rating. |

For AC outlets and vendor PSUs, usable packages = floor(budget × 0.88 facility chain × latch-signal feed / per-package wall kW), same method as the published 16.8× / T1–T2 screen. For USB-C PD and the 150 W / 300 W adapter caps, the cited wattage is compared to per-package wall kW **without** the 0.88 AC chain (the adapter or PD port *is* the input). Cut-downs remain package-kW only, marked as such.

## 2. T2 package power breakdown (ranked)

Gen-2 Best-in-slot T2, as-built (B2 / tray+backup / fibre_gated / L3). Wall figures are per-package, before the 0.88 chain. Ranked contributors at that wall:

| Line | Wall kW | Min AC kW (1 pkg) | GPU | Towers + on-pkg lasers (pkg − GPU) | Endpoints | Base-hop laser | Board network (wall share) | Tray CPU (wall share) | Off-pkg laser term (wall share) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C | 2.69 | 2.97 | 0.445 | 1.285 | 0.065 | 0.100 | 0.183 (6.8%) | 0.311 (11.5%) | 0.079 (2.9%) |
| M | 2.85 | 3.14 | 0.445 | 1.395 | 0.071 | 0.109 | 0.200 (7.0%) | 0.311 (10.9%) | 0.087 (3.0%) |
| P | 2.97 | 3.28 | 0.445 | 1.465 | 0.078 | 0.118 | 0.218 (7.3%) | 0.311 (10.5%) | 0.095 (3.2%) |

The largest **wall** term is the package through the PDN (about 79% on Private), which itself is mostly the GPU plus the four towers (in-stack DRAM, TX, and on-package lasers). For Private, ev at the stored 19,456-bit width (match within 0.02 kW of stored 1.91 kW package) gives **528 W** on-package tower lasers, **~860 W** in-stack, **~70 W** TX, and **445 W** GPU (600 W T2 class after already-applied GPU-loop savings SV = 25.84%). The 0.3 kW default tray CPU is about 10% of wall. The board fabric is about 7%. The tray/shelf laser *term* in `rack_line` is small here because T2 has `ext_laser=False`, so tower lasers already sit inside `pkg_kW`.

Gen-2 Cheapest T2 Private as-built wall is **5.80 kW** (min AC **6.60 kW**) — higher, not lower, than Best — because that version uses shelf light, package-only (always-on) links, and L1, not because Best added a power-hungry extra.

**Removing the highest-power feature(s):**

- The GPU is the largest single named package-internal load. There is **no existing no-GPU T2 product knob**. That is an open question, not a 'the' numeric result.
- Using the Commercial line instead of Private already lowers T2 Best wall from 2.97 to 2.69 kW (still above 120 V). That is the C < M < P design, and it is also the 3:21 release order.
- Switching Cheapest T2 to the already-chosen 16 Nov 5:28 preferred versions (tray+backup, fibre_gated, L3) drops Private wall from **5.80 to 2.96 kW** (min AC 3.27). Adding 10% bursty tower-laser gating takes that to **2.43 kW** (min AC 2.68) — still not a 120 V fit, but it does then fit a 240 V 15 A / 2.88 kW class, and two packages on the dryer class.
- Shrinking to an existing T1 chip (or a §22.6 cut-down) is the earlier smaller-package route and is in the variant tables below.

## 3. The laser alternatives (only those already logged as the)

**LED / 'normal light' instead of laser.** Cites:
- IDEA-PRISM-OPTICAL-STACK.md opening (project): 'preferably LED / light rather than laser, for less heat'
- led_screen.py header: project first preferred LED, 12 Nov 6:39 PM
- 13 Nov 12:16 AM (verbatim): ''
- FRESH-SIM-REPORT.md §17.2 LED instead of laser (alternate embodiment)

**Pulsed / change-only laser with the top latch (latch-driven gating).** Cites:
- 13 Nov 12:16–12:19 AM (verbatim):  / latch for 0/1 ticks, to lower heat/power
- Section 23.15 and prism-concept/verification/gating.py (save_frac); modelled at the 12:20 AM approval
- base_v6 fibre_gated / design_gated links (TwinPath + HoldGate + light only on change)

### 3.1 Pulsed / change-only / latch-driven gating

Section 23.15 `save_frac` (same constants as `verification/gating.py`): 10% bursty saves **72.5%** of laser electrical power; 25% bursty 58.8%; 50% bursty 35.9%; 100% bursty 0%; 10% random (iid) only 2.2%; 50% random 0%. These are already-modelled activity cases, **not a chosen workstation workload**.

Applied to tower lasers only when ev at the stored bit width matches stored package kW (within 0.05 kW; Gen-2 T2 Commercial / Military ev residual is up to 0.04 kW). Base-hop laser, which the stored cell already gates at 50% bursty, is reset to the same activity. TB/s is unchanged.

Gen-2 Best-in-slot T2:

| Line | Case | Wall kW | Min AC kW | 1.44 kW | 1.92 kW | 2.20 kW | 2.88 kW | 3.84 kW | 5.76 kW dryer |
|---|---|---:|---:|---|---|---|---|---|---|
| C | as-built | 2.69 | 2.97 | 0 | 0 | 0 | 0 | 1 pkg, 143.1 TB/s, 6.1× | 1 pkg, 143.1 TB/s, 4.1× |
| C | as-built + 10% bursty gating | 2.16 | 2.38 | 0 | 0 | 0 | 1 pkg, 143.1 TB/s, 8.2× | 1 pkg, 143.1 TB/s, 6.1× | 2 pkg, 286.1 TB/s, 8.2× |
| C | as-built + 50% bursty gating | 2.45 | 2.70 | 0 | 0 | 0 | 1 pkg, 143.1 TB/s, 8.2× | 1 pkg, 143.1 TB/s, 6.1× | 2 pkg, 286.1 TB/s, 8.2× |
| M | as-built | 2.85 | 3.14 | 0 | 0 | 0 | 0 | 1 pkg, 156.2 TB/s, 6.7× | 1 pkg, 156.2 TB/s, 4.5× |
| M | as-built + 10% bursty gating | 2.35 | 2.59 | 0 | 0 | 0 | 1 pkg, 156.2 TB/s, 8.9× | 1 pkg, 156.2 TB/s, 6.7× | 2 pkg, 312.3 TB/s, 8.9× |
| M | as-built + 50% bursty gating | 2.63 | 2.90 | 0 | 0 | 0 | 0 | 1 pkg, 156.2 TB/s, 6.7× | 1 pkg, 156.2 TB/s, 4.5× |
| P | as-built | 2.97 | 3.28 | 0 | 0 | 0 | 0 | 1 pkg, 169.8 TB/s, 7.3× | 1 pkg, 169.8 TB/s, 4.8× |
| P | as-built + 10% bursty gating | 2.44 | 2.69 | 0 | 0 | 0 | 1 pkg, 169.8 TB/s, 9.7× | 1 pkg, 169.8 TB/s, 7.3× | 2 pkg, 339.7 TB/s, 9.7× |
| P | as-built + 50% bursty gating | 2.73 | 3.01 | 0 | 0 | 0 | 0 | 1 pkg, 169.8 TB/s, 7.3× | 1 pkg, 169.8 TB/s, 4.8× |

Headline Private, 10% bursty gating: wall **2.44 kW**, min AC **2.69 kW**. Still no fit on 1.44, 1.92, 2.20 or 2.25 kW. **First AC fit is 2.88 kW** (240 V 15 A continuous, or two 120 V 15 A circuits): 1 package, **169.8 TB/s, 9.7×**. On the 5.76 kW dryer class: **2 packages, 339.7 TB/s, 9.7×**. At 50% bursty, Private still needs 3.01 kW AC and misses 2.88 kW.

Gen-2 Best T1 (same gating, for the 120 V story):

| Line | Case | Wall kW | Min AC kW | 1.44 kW | 1.92 kW | 5.76 kW dryer |
|---|---|---:|---:|---|---|---|
| C | as-built | 0.99 | 1.09 | 1 pkg, 43.7 TB/s, 5.0× | 1 pkg, 43.7 TB/s, 3.7× | 5 pkg, 218.7 TB/s, 6.2× |
| C | as-built + 10% bursty gating | 0.85 | 0.94 | 1 pkg, 43.7 TB/s, 5.0× | 2 pkg, 87.5 TB/s, 7.5× | 6 pkg, 262.5 TB/s, 7.5× |
| M | as-built | 1.03 | 1.14 | 1 pkg, 48.5 TB/s, 5.5× | 1 pkg, 48.5 TB/s, 4.2× | 5 pkg, 242.5 TB/s, 6.9× |
| M | as-built + 10% bursty gating | 0.88 | 0.97 | 1 pkg, 48.5 TB/s, 5.5× | 1 pkg, 48.5 TB/s, 4.2× | 5 pkg, 242.5 TB/s, 6.9× |
| P | as-built | 1.08 | 1.19 | 1 pkg, 53.6 TB/s, 6.1× | 1 pkg, 53.6 TB/s, 4.6× | 4 pkg, 214.6 TB/s, 6.1× |
| P | as-built + 10% bursty gating | 0.94 | 1.04 | 1 pkg, 53.6 TB/s, 6.1× | 1 pkg, 53.6 TB/s, 4.6× | 5 pkg, 268.2 TB/s, 7.7× |

### 3.2 LED / 'normal light'

The original preference and the 12:16 AM 'or used normal light' alternative, already screened in §17.2 / `led_screen.py`. On the **T2 2.0 kW package cap**, `family` with the stated LED knobs (8 colours at 5% coupling; 4 colours at 2%) does **not** cut wall power. It raises laser watts and cuts TB/s so the package still sits on the cap:

| Tag | Source | Private TB/s | Private pkg kW | Private laser W | Private bits |
|---|---|---:|---:|---:|---:|
| Gen-1 Best T2 knobs | laser/comb (same knobs, for reference) | 50.7 | 1.87 | 280 | 5632 |
| Gen-1 Best T2 knobs | LED 8 colours, 5 % coupling | 36.9 | 2.09 | 812 | 4096 |
| Gen-1 Best T2 knobs | laser/comb (same knobs, for reference) | 50.7 | 1.87 | 280 | 5632 |
| Gen-1 Best T2 knobs | LED 4 colours, 2 % coupling | 18.4 | 1.84 | 978 | 2048 |
| Gen-2 Best T2 knobs | laser/comb (same knobs, for reference) | 188.9 | 2.01 | 564 | 20992 |
| Gen-2 Best T2 knobs | LED 8 colours, 5 % coupling | 73.7 | 1.94 | 1100 | 8192 |
| Gen-2 Best T2 knobs | laser/comb (same knobs, for reference) | 188.9 | 2.01 | 564 | 20992 |
| Gen-2 Best T2 knobs | LED 4 colours, 2 % coupling | 32.3 | 1.84 | 1221 | 3584 |

Example: Gen-2 Best T2 knobs, LED 8 colours 5% coupling: Private **73.7 TB/s at 1.94 kW package and 1,100 W laser**, versus the laser/comb design **175-class TB/s at 1.87–1.91 kW and 280–528 W laser** (family vs stored). LED is still listed as the alternate embodiment. It is not a path onto a 120 V outlet for a full T2 chip. These LED rows are package-level `family` only (endpoints / rack wall not re-fitted). The optimistic 'laser-like 20% coupling' knob is labelled A in `led_screen.py` and is **not** included in the primary results.

### 3.3 Not applied as 'the' laser-alt results

- **Tray comb laser as a new source architecture (LIGHT_F tray=0.83).** Decisions log (architecture additions) labelled a single comb laser and an external/off-stack source as optional implementation options, not the conception. Shelf / tray / tray+backup are versions, with tray+backup preferred. Applying tray+backup to a build that does not already use it is included as the already-chosen preferred version, not as a new laser-alt conception.
- **Discrete DFB laser array, external ELSFP / off-stack laser (ext_laser=True) as a new T2 alt.** F6 / decisions log: DFB and the earlier external-laser addition were implementation options, not the conception. T2 TIERS already set ext=False. Not applied as a 'the' result.
- **LED 8 colours at laser-like 20% coupling.** led_screen.py labels this optimistic (A). Kept out of the primary LED results; the 8-colour 5% and 4-colour 2% knobs are the stated LED cases.

Applying tray+backup / fibre_gated / L3 to a Cheapest build that does not already use them **is** included, as the already-chosen 16 Nov 5:28 preferred versions.

## 4. Laptop USB-C and barrel jack

USB-C is the connector USB PD specifies. A barrel DC jack is a separate OEM adapter path. Both were screened, as requested.

- USB PD 3.0/3.1 SPR **100 W** and USB PD 3.1 EPR **240 W max**: no wall-modelled T1 or T2 package fits (smallest Gen-2 Best T1 Commercial, even with 10% bursty gating, is 0.85 kW wall / 0.94 kW min AC — still far above 0.24 kW).
- The already-modelled **150 W** laptop cap (§22.6): same, no wall-modelled T1/T2 fit. A Gen-1 laptop on today's memory **does not fit 150 W** and would need a < 2,048-bit tower (audit **G2**, flagged, not changed).
- Quoted small device, package draw only: **9.6 TB/s at 143 W** (150 W cap) is under 150 W and 240 W on that package-kW screen only — **not a wall proof**. **24.0 TB/s at 301 W** is over 240 W and over 150 W; it was already a 300 W cap quote.
- No new barrel-jack wattage was invented. OEM nameplates vary; this screen uses the 150 W cap already in the model and the USB-IF 100 W / 240 W limits.

## 5. All three chip-size / chip-count variants (the 3:24 choice)

project 3:24: all three as variants, not a pick. (1) Max speed per box: maximum n that fits the cited budget, then maximum derated box TB/s. (2) Lowest price per box: a single package (n=1) among packages that fit, minimum existing package cost index (cost_idx × package TB/s). USD is not modelled for T1/T2. Filling the outlet with many chips is not used for this goal, because several can cost more than one T2. (3) Several small swappable chips: T1 Edge (smallest wall-modelled commercial package), maximum n among n>=2, then maximum box TB/s.

Cost is the **existing package cost index** (`cost_idx` × package TB/s), not USD. `cost_supply_v6` never filled dollars for T1/T2 (it only prices T3/T4 racks). A Best T1 package index is about **1,665–1,668**; a Best T2 is about **5,023–5,030** (about three). Yield is 78.4% (T1 Best) / 76.9% (T2 Best). Enclosure and PSU are not in the index. Gating does not change the index (same silicon, same TB/s).

Spare / swap (no invented MTBF, no modelled hot-swap): variant 3 stocks a spare T1 module at that module's index; a one-package box stocks a spare of that larger module. A failure takes down only that module if the box is later designed that way — that design is not in the model.

| Outlet | Line | (1) Max speed per box | (2) Lowest price per box (n=1) | (3) Several small swappable |
|---|---|---|---|---|
| 1.44 kW, 120 V 15 A home/office outlet | C | **1 × Gen-2 Best T1 C**, as-built: 43.7 TB/s, 5.0×, cost index 1664.97 | **1 × Gen-2 Best T1 C**, as-built: 43.7 TB/s, 5.0×, cost index 1664.97 | Cannot fit ≥2. **1 × Gen-1 Cheapest T1 C**, as-built: 9.9 TB/s, 1.1×, cost index 1840.41 |
| 1.44 kW, 120 V 15 A home/office outlet | M | **1 × Gen-2 Best T1 M**, as-built: 48.5 TB/s, 5.5×, cost index 1668.4 | **1 × Gen-1 Best T1 M**, as-built: 12.7 TB/s, 1.4×, cost index 1666.24 | Cannot fit ≥2. **1 × Gen-1 Cheapest T1 M**, as-built: 12.7 TB/s, 1.4×, cost index 1840.23 |
| 1.44 kW, 120 V 15 A home/office outlet | P | **1 × Gen-2 Best T1 P**, as-built: 53.6 TB/s, 6.1×, cost index 1666.853 | **1 × Gen-1 Best T1 P**, as-built: 15.6 TB/s, 1.8×, cost index 1666.298 | Cannot fit ≥2. **1 × Gen-1 Cheapest T1 P**, as-built + 10% bursty gating: 15.6 TB/s, 1.8×, cost index 1840.8 |
| 1.92 kW, 120 V 20 A home/office outlet | C | **2 × Gen-2 Best T1 C**, as-built + 10% bursty gating: 87.5 TB/s, 7.5×, cost index 3329.94 | **1 × Gen-2 Best T1 C**, as-built: 43.7 TB/s, 3.7×, cost index 1664.97 | **2 × Gen-2 Best T1 C**, as-built + 10% bursty gating: 87.5 TB/s, 7.5×, cost index 3329.94 |
| 1.92 kW, 120 V 20 A home/office outlet | M | **2 × Gen-2 Cheapest T1 M**, the 5:28 preferred versions + 10% bursty gating: 69.5 TB/s, 5.9×, cost index 3685.14 | **1 × Gen-1 Best T1 M**, as-built: 12.7 TB/s, 1.1×, cost index 1666.24 | **2 × Gen-2 Cheapest T1 M**, the 5:28 preferred versions + 10% bursty gating: 69.5 TB/s, 5.9×, cost index 3685.14 |
| 1.92 kW, 120 V 20 A home/office outlet | P | **1 × Gen-2 Best T1 P**, as-built: 53.6 TB/s, 4.6×, cost index 1666.853 | **1 × Gen-1 Best T1 P**, as-built: 15.6 TB/s, 1.3×, cost index 1666.298 | Cannot fit ≥2. **1 × Gen-1 Cheapest T1 P**, as-built: 15.6 TB/s, 1.3×, cost index 1840.8 |
| 2.88 kW, 240 V 15 A | C | **1 × Gen-2 Best T2 C**, as-built + 10% bursty gating: 143.1 TB/s, 8.2×, cost index 5022.81 | **1 × Gen-2 Best T1 C**, as-built: 43.7 TB/s, 2.5×, cost index 1664.97 | **3 × Gen-2 Best T1 C**, as-built + 10% bursty gating: 131.2 TB/s, 7.5×, cost index 4994.91 |
| 2.88 kW, 240 V 15 A | M | **1 × Gen-2 Best T2 M**, as-built + 10% bursty gating: 156.2 TB/s, 8.9×, cost index 5029.64 | **1 × Gen-1 Best T1 M**, as-built: 12.7 TB/s, 0.7×, cost index 1666.24 | **3 × Gen-2 Cheapest T1 M**, the 5:28 preferred versions + 10% bursty gating: 104.2 TB/s, 5.9×, cost index 5527.71 |
| 2.88 kW, 240 V 15 A | P | **1 × Gen-2 Best T2 P**, as-built + 10% bursty gating: 169.8 TB/s, 9.7×, cost index 5028.118 | **1 × Gen-1 Best T1 P**, as-built: 15.6 TB/s, 0.9×, cost index 1666.298 | **2 × Gen-2 Best T1 P**, as-built: 107.3 TB/s, 6.1×, cost index 3333.706 |
| 3.84 kW, 240 V 20 A | C | **4 × Gen-2 Best T1 C**, as-built + 10% bursty gating: 175.0 TB/s, 7.5×, cost index 6659.88 | **1 × Gen-2 Best T1 C**, as-built: 43.7 TB/s, 1.9×, cost index 1664.97 | **4 × Gen-2 Best T1 C**, as-built + 10% bursty gating: 175.0 TB/s, 7.5×, cost index 6659.88 |
| 3.84 kW, 240 V 20 A | M | **1 × Gen-2 Best T2 M**, as-built: 156.2 TB/s, 6.7×, cost index 5029.64 | **1 × Gen-1 Best T1 M**, as-built: 12.7 TB/s, 0.5×, cost index 1666.24 | **4 × Gen-2 Cheapest T1 M**, the 5:28 preferred versions + 10% bursty gating: 138.9 TB/s, 5.9×, cost index 7370.28 |
| 3.84 kW, 240 V 20 A | P | **1 × Gen-2 Best T2 P**, as-built: 169.8 TB/s, 7.3×, cost index 5028.118 | **1 × Gen-1 Best T1 P**, as-built: 15.6 TB/s, 0.7×, cost index 1666.298 | **3 × Gen-2 Best T1 P**, as-built: 160.9 TB/s, 6.9×, cost index 5000.559 |
| 5.76 kW, 240 V 30 A dryer outlet | C | **2 × Gen-2 Best T2 C**, as-built + 10% bursty gating: 286.1 TB/s, 8.2×, cost index 10045.62 | **1 × Gen-2 Best T1 C**, as-built: 43.7 TB/s, 1.2×, cost index 1664.97 | **7 × Gen-1 Cheapest T1 C**, the 5:28 preferred versions + 10% bursty gating: 69.3 TB/s, 2.0×, cost index 12882.87 |
| 5.76 kW, 240 V 30 A dryer outlet | M | **2 × Gen-2 Best T2 M**, as-built + 10% bursty gating: 312.3 TB/s, 8.9×, cost index 10059.28 | **1 × Gen-1 Best T1 M**, as-built: 12.7 TB/s, 0.4×, cost index 1666.24 | **6 × Gen-2 Cheapest T1 M**, the 5:28 preferred versions + 10% bursty gating: 208.4 TB/s, 5.9×, cost index 11055.42 |
| 5.76 kW, 240 V 30 A dryer outlet | P | **2 × Gen-2 Best T2 P**, as-built + 10% bursty gating: 339.7 TB/s, 9.7×, cost index 10056.236 | **1 × Gen-1 Best T1 P**, as-built: 15.6 TB/s, 0.4×, cost index 1666.298 | **5 × Gen-2 Best T1 P**, as-built + 10% bursty gating: 268.2 TB/s, 7.7×, cost index 8334.265 |

On a **15 A 120 V** outlet, all three goals collapse to **one T1** (no wall-modelled package allows two). Max speed is Gen-2 Best T1 (C 43.7 / M 48.5 / P 53.6 TB/s, 5.0× / 5.5× / 6.1×). Lowest price is a single Best T1 at cost index ~1,665 (Gen-2 for C on a speed tie; Gen-1 Best T1 for M and P, same index to rounding, lower TB/s).

On a **20 A 120 V** outlet, Commercial can take **two** Gen-2 Best with 10% bursty gating (**87.5 TB/s, 7.5×**, cost index ~3,330) — that is both max speed and several-small for C. Private still fits only one T1 at this class.

On a **dryer 240 V 30 A / 5.76 kW** circuit (circuit limit only; no cited deskside PSU at that rating), max speed is **two** Gen-2 Best T2 packages with 10% bursty gating: C **286.1 TB/s, 8.2×**; M **312.3, 8.9×**; P **339.7, 9.7×**. Lowest price remains one T1 (~1,665). Several-small max-n is 5–7; the 7× Gen-1 Cheapest C option is 69.3 TB/s (many slow modules). A higher-speed several-chip alternative already in the candidate set is **5 × Gen-2 Best T1 Private with 10% bursty gating, 268.2 TB/s, 7.7×**, cost index ~8,334 — listed here as coverage, not a fourth official pick.

Laptop classes (0.10 / 0.15 / 0.24 kW): **no wall-modelled T1/T2 variant fits.** See §4.

These three columns are **the variants**, not a recommendation of one. Activity cases used in a winning row (for example 10% bursty) are implementation options pending the choice of a rated load.

## 6. Release order

C, then M, then P for workstation and edge (project 3:21, kept). Commercial also has the lowest wall of the three lines under this method, so the order ships the easier-to-power line first. No change of order.

## 7. Questions still open

- Which hook-up class should each product use (120 V 15 A, 120 V 20 A, dryer 240 V 30 A, USB-C PD 100 W or 240 W, 150 W barrel/adapter)? You chose these classes as the set to screen; a per-SKU pick is still open.
- For latch-gated lasers, which traffic/activity case should the workstation/edge be rated at? 10%/25%/50%/100% bursty and 10%/50% random are already in Section 23.15; none is chosen as the load.
- The GPU is typically the largest single package-internal load on T2 (600 W class, 445 W after already-applied GPU-loop savings). There is no existing no-GPU T2 product knob. Do you want a memory-only / no-GPU box, a smaller GPU class, or to keep the 600 W-class GPU? No no-GPU number is presented as a product result.
- The scale-up / board fabric is a modelled rack leftover (NET_RATIO). Should a workstation or edge box omit it? That is not an existing lev knob, so it was not zeroed in the results.
- Cut-down and quoted small-device wall power is not modelled with rack_line. Should those get a later wall-power pass before they are treated as laptop or multi-chip SKUs?
- T1/T2 dollars (USD) were never filled in cost_supply_v6 (that file only prices T3/T4 racks). Lowest-price variants use the existing package cost index (cost_idx × TB/s × N), not a dollar quote. Do you want a T1/T2 dollar model later?
- A Gen-1 laptop on today's memory still does not fit 150 W and would need a < 2,048-bit tower (audit G2, flagged, not changed).

Chip size / how many chips per box is **no longer an open 'which one' question**: selected all three variants (3:24).

## 8. Files and method

Same rack_line as published 16.8× / T1-T2 screen: board(cell,line), AC chain 0.88 and feed for AC outlets; DC/PD compared to per_pkg_wall_kW with no 0.88 chain. DERATE 0.97 then version vents for ×. Work-copy base_v6.py not edited. Gating uses Section 23.15 save_frac on ev laser_W only when ev reconstruct matches stored pkg_kW/bits. LED T2-capped is family only.

JSON: `results/t2_power_cut_screen.json`. Script: `sims/t2_power_cut_screen.py`.


# Prism Optical HBM Stack: Math Check and Feasibility Simulation

**Private working notes for the project (sole inventor). Do not publish. Prepared 12 Nov 2026, America/Los_Angeles (PT).**

Everything here is an **engineering estimate** from a feasibility-level model. Nothing was measured, and this is not FDTD or a circuit simulation. It checks the numbers in Sections 19 and 21 of `CONCEPT-PRISM-OPTICAL-STACK.md` and **does not change that file** or any of the inventive decisions: the 0/1 short/long split, the top latch (fire on change plus deskew), per-layer color, hybrid shaft-to-edge routing, the fiber-fed external comb, the SiN tower with TFLN in the shaft, the 9 versions, and the 3 placements. Proposed corrections are listed in Section 5 for the owner and the lawyer to accept or reject.

Scripts: `math_check.py` (Stage 1), `simulate.py` (Stage 2), `make_report.py` (tables and PDF). Raw outputs: `math_check.json`, `sim_results.json`, `verdicts.json`. The random seed is fixed, so rerunning gives the same numbers.

---

## 1. Plain-English summary

- **The arithmetic in the concept file is right.** Every bandwidth (width × rate), the 6.0 dB and 8.8 dB loss sums, the relative-energy factors (1.74 / 1.95 / 3.31 / 3.72), every external-laser figure (BF and CB), the BF in-stack watts, the 8-tower farm totals and the Section 19 "after" column all recompute to within rounding. C-8192 really is 4.0× Samsung's published HBM4E (4.096 TB/s) and P-16384 really is 9.0×.
- **Small slips:** a few shaft counts are rounded down instead of up, three Section 19 "before" values are 1.0 W low, and the statement that in-stack watts "stay in the teens either way" is untrue under the 8.8 dB budget (15–34 W by the file's own formula). See Section 2.2.
- **The real problem is the power model, not the arithmetic.** The file starts from a 5 pJ/bit *whole optical module* figure, puts 95% of it at the external laser, multiplies all of it by the loss factor, and divides it by 8 for fire-on-change. In practice the modulator drivers, receivers and deserializers sit **inside the stack** (base die and top latch). A CW comb laser also can't be switched off bit by bit. A bottom-up model puts **in-stack heat at roughly 97–218 W at the 6.0 dB budget (nominal), against 8.5–18.4 W in the file.** That is above today's ~75 W HBM4 stack envelope, and it doesn't yet count the DRAM arrays.
- **The light itself works.** Per-lane link budgets close at memory-grade error rates under the 6.0 dB budget with lasers at the top of today's 100 mW-per-line class. Total external laser power (≈117–267 W per stack at 6.0 dB, ≈225–518 W at 8.8 dB) lands **close to the file's own laser figures**, though for different reasons.
- **Timing holds up well, which supports the top-latch deskew idea.** Even without any bounce folds, worst-case skew is about 35–61% of one 16–18 Gb/s bit period. The latch must clock at the per-bit or word rate, not the 200 Gb/s shaft symbol rate (consistent with Section 17.7).
- **WDM:** 16 or 32 colors work at 200 GHz spacing with good (AWG-like, wavelength-locked) filters, with about 0.8 dB median and 2–2.6 dB worst-case penalty. **32 colors at 100 GHz do not work** at 200 Gb/s per color. Single first-order ring filters are too leaky.
- **Verdict:** under the stated rates, **only C-8192 at 6.0 dB is "marginal"**. Every other version and budget is "not feasible", mainly because of **in-stack heat**. On optics alone, all versions are feasible or marginal at 6.0 dB (all feasible with FEC). At 8.8 dB, C/P are not feasible without FEC and military is marginal.

## 2. Stage 1: Math check

### 2.1 Section 21 recomputed (formulas exactly as stated in the file)

BW = W × R / 8000 (TB/s). P_laser = 10 × (TB/s / 2) × RelE, with RelE = 10^((loss − 3.6)/10). In-stack = 0.05 × P_laser + 1.4. λ-channels = Tb/s ÷ 200 Gb/s (rounded up). Shafts = λ-channels ÷ 32 (rounded up), and military adds 20%.

| ID | TB/s (recomputed) | Doc in-stack W | Recomputed BF in-stack W | Recomputed CB in-stack W | Doc laser W BF | Recomputed BF | Doc CB | Recomputed CB | 200G λ-channels | Shafts @32λ (incl. spares) | Shafts @224G | × HBM4E |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C-8192 | 16.384 | 8.5 | 8.5 | **15.0** | 142.4 | 142.4 | 271.3 | 271.3 | 656 | 21 | 19 | 4.0 |
| C-12288 | 24.576 | 12.1 | 12.1 | **21.7** | 213.5 | 213.5 | 406.9 | 406.9 | 984 | 31 | 28 | 6.0 |
| C-16384 | 32.768 | 15.6 | 15.6 | **28.5** | 284.7 | 284.7 | 542.5 | 542.5 | 1311 | 41 | 37 | 8.0 |
| P-8192 | 18.432 | 9.4 | 9.4 | **16.7** | 160.2 | 160.2 | 305.2 | 305.2 | 738 | 24 | 21 | 4.5 |
| P-12288 | 27.648 | 13.4 | 13.4 | **24.3** | 240.2 | 240.2 | 457.8 | 457.8 | 1106 | 35 | 31 | 6.75 |
| P-16384 | 36.864 | 17.4 | 17.4 | **31.9** | 320.3 | 320.3 | 610.3 | 610.3 | 1475 | 47 | 42 | 9.0 |
| M-8192 | 17.408 | 9.9 | 9.9 | **17.6** | 169.7 | 169.7 | 323.4 | 323.4 | 697 | 27 | 20 | 4.25 |
| M-12288 | 26.112 | 14.1 | 14.1 | **25.7** | 254.6 | 254.6 | 485.1 | 485.1 | 1045 | 40 | 30 | 6.37 |
| M-16384 | 34.816 | 18.4 | 18.4 | **33.7** | 339.4 | 339.4 | 646.8 | 646.8 | 1393 | 53 | 39 | 8.5 |

All TB/s, BF laser, BF in-stack and CB laser values match the file (checks pass within 0.15 W). The **bold** CB in-stack column is new: the file doesn't give it.

### 2.2 Errors and inconsistencies found (arithmetic and internal)

| # | Where | What the file says | Recomputed / corrected | Severity |
|---|---|---|---|---|
| E1 | §21.3, last paragraph | In-stack watts "stay in the teens at the top either way" | By the file's own formula at 8.8 dB: C 15.0 / 21.7 / 28.5, P 16.7 / 24.3 / **31.9**, M 17.6 / 25.7 / **33.7** W | Minor (wording) |
| E2 | §21.1, §21.4 | ≈46 shafts at P-16384, ≈52 with military spares, ≈41 at 224 G | Rounded up: **47**, **53** (M-16384: 44 + 20%), **42** | Minor |
| E3 | §19.5, commercial table | C-2500 / C-2750 / C-3000 "before" in-stack 19.2 / 21.0 / 22.9 W | **20.2 / 22.0 / 23.9 W** (the 1.0 W detector-and-latch term was left out of these three rows only; every other row includes it) | Minor |
| E4 | §21.3 rel. cost | P = 1.23 × C exactly; M = 1.31 / 1.30 / 1.29 × C | Not derivable: a qualitative index. It's consistent enough, but should stay labeled "qualitative, not a BOM". | Note |
| E5 | §6.2 Example B (inherited by the fold design) | 45° incidence is "well above the SiN-to-air critical angle of 30°" | True against air. But if the SiN is clad in silica (n = 1.444, critical angle 46.2°, the file's own §6.1 table), **45° is below the critical angle and the bounce leaks**. Folds need air or low-index trenches, or ≥ ~50° incidence. | Physics note |

Other checks passed: HBM4E 2,048 × 16 / 8000 = 4.096 TB/s. 6.0 dB = 0.2 × 16 + 0.8 + 2.0; 8.8 dB = 0.3 × 16 + 1.0 + 3.0. CB/BF = 1.905. The 8-tower farm is 2,562 W (BF) / 4,883 W (CB). P-16384 at 20 Gb/s is 356 W / 678 W. Light left at the top is 25% (6.0 dB) / 13% (8.8 dB). The 5 pJ/bit × 16 Tb/s ÷ 8 anchor = 10 W.

### 2.3 Physically doubtful assumptions (these matter more than E1–E5)

1. **Where the watts go.** The 10 W anchor is Marvell's "< 5 pJ/bit *including laser*" module figure, so it covers lasers, modulator drivers, TIAs and SerDes together. Sections 19 and 21 then count 95% of it as *external laser* heat. Drivers, modulators, photodiodes, TIAs, deserializers and latches are physically in the base die and top layers, so their heat stays **in the stack**. The 1.4 W fixed term can't cover ~650–1,500 receivers at 200 Gb/s.
2. **Loss scaling.** RelE multiplies the whole module energy. Only *laser* power scales with optical path loss, while electronics energy per bit doesn't.
3. **The 1/8 fire-on-change duty.** A CW comb laser runs whether or not a bit changes, so fire-on-change can't cut its wall-plug power. It can cut switching energy in drivers and latches. D = 8 also assumes a held value lasts 8 bit-times on average. Random or compressed AI data toggles about half the time (D ≈ 2).
4. **"A few TFLN switches in the shaft."** At 200 Gb/s per color, each λ-channel needs its own modulator: **656 (C-8192) to 1,475 (P-16384)**, plus spares on military. The EO switching energy itself is tiny (≈4.5 fJ/bit published, so ≈0.6–1.3 W total), but the count isn't "a few". Claim angle 23 recites "a few fast switching points", which a lawyer should reconcile with the Section 21 counts (written-description consistency). This element is an *implementation option*, not the conception, so rewording it doesn't touch the decisions.
5. **The energy benefit of the short path is tiny in guided SiN.** At 0.157 dB/cm, a 1.5 mm longer arm costs only **0.024 dB**. The Section 6.5 example (T0 = 0.8 vs T1 = 0.6, about 1.2 dB apart) only happens if the long arm has extra surfaces or bounces. The idea of putting the common bit on the cheaper path is still valid. The saving is just only as big as the real loss difference between the arms.
6. **DRAM array power is excluded.** 16–37 TB/s per stack is 4–9× HBM4E. The DRAM itself has to supply that data. See Section 3.3.

## 3. Stage 2: Simulation

### 3.0 Assumptions (all engineering estimates; sources in Section 7)

- Lanes: 200 Gb/s PAM4 (106.25 GBd) per color, 32 colors per shaft waveguide (as in §21.1), 16 layers. Military lights the active lanes and can route around its worst 20% using spares (optimistic: spares are really there for failures).
- Losses in dB, mean ± σ per lane: laser→fiber 1.5±0.3, fiber→base coupler 1.5±0.4, split excess 0.5±0.2, WDM mux 1.0±0.2, TFLN modulator plus SiN↔TFLN transitions 1.5±0.3, PAM4 quadrature modulation 3.0, detector coupling 0.5±0.2, aging/temperature 1.0, per-stack systematic σ 0.3.
- Path, 6.0 dB (BF): 16 × (0.2±0.05) + redirect 0.8±0.2 + demux 2.0±0.3. Path, 8.8 dB (CB): 16 × (0.3±0.07) + 1.0±0.25 + 3.0±0.4. Military adds 0.5±0.1. These are the file's own budgets with variation added.
- Receiver: −7.0 ± 0.5 dBm average power at pre-FEC BER 2.4×10⁻⁴. This is in the middle of the IEEE 802.3df/dj 200G-per-lane baseline figures (−4.9 to −7.3 dBm), and a lab demo reached about −8 dBm OMA. Thermal-noise-limited scaling to a **memory-grade BER of 10⁻¹² (no FEC) adds 3.1 dB**. The "with FEC" column removes that 3.1 dB, though KP4-class FEC adds latency a memory bus may not accept.
- Laser: per-lane power trimmed to each lane's need. Wall-plug efficiency is 15% nominal (12% published for a 16-λ DFB array at 100 mW, 21% for a single high-power DFB). Ceiling of 100 mW (20 dBm) per lane line, the published CW-WDM/ELSFP class.
- In-stack electronics (**assumed, not sourced**, bounded by the < 5 pJ/bit module total): TX serializer/driver 0.5 (0.3–1.0) pJ/bit, RX TIA/CDR/deserializer 0.7 (0.4–1.5) pJ/bit. 50% of that is static and 50% scales with activity. Nominal activity is the file's 1/8, and the high case uses 1/2. TFLN EO energy is 4.49 fJ/bit (published). All light entering the base is counted as heat in the stack (upper bound).
- Verdict rules: **link** is feasible if worst-lane need ≤ 17 dBm (≥ 3 dB below the 100 mW ceiling), marginal up to 20 dBm, and not feasible above. **Thermal** is feasible if in-stack optics plus I/O is ≤ 40 W (leaving room for DRAM inside a 75–160 W stack envelope), marginal up to 100 W, and not feasible above. Overall = the worse of the two (timing and WDM pass, see below).

### 3.1 (a) Optical link-budget Monte Carlo (300 stacks per version and budget, every lane sampled)

| ID | Budget | Lit lanes | Worst-lane launch needed, dBm (95th pct stack) | Margin vs 100 mW/lane, median / 5th pct (dB) | Laser optical W (per-lane trim) | **Laser electrical W, nominal 15% WPE** (range 12–21%) | Concept-file laser W |
|---|---|---:|---:|---:|---:|---:|---:|
| C-8192 | BF | 656 | 19.67 | 1.63 / 0.33 | 17.6 | **117.3** (84–147) | 142.4 |
| C-12288 | BF | 984 | 19.85 | 1.28 / 0.15 | 27.0 | **179.8** (129–225) | 213.5 |
| C-16384 | BF | 1311 | 19.84 | 1.15 / 0.16 | 35.9 | **239.3** (171–299) | 284.7 |
| P-8192 | BF | 738 | 19.81 | 1.5 / 0.19 | 19.9 | **132.9** (95–166) | 160.2 |
| P-12288 | BF | 1106 | 19.93 | 1.28 / 0.07 | 30.0 | **200.1** (143–250) | 240.2 |
| P-16384 | BF | 1475 | 20.11 | 1.15 / -0.11 | 40.0 | **266.5** (190–333) | 320.3 |
| M-8192 | BF | 697 | 15.72 | 4.82 / 4.28 | 19.2 | **128.0** (91–160) | 169.7 |
| M-12288 | BF | 1045 | 15.7 | 4.79 / 4.3 | 28.7 | **191.5** (137–239) | 254.6 |
| M-16384 | BF | 1393 | 15.7 | 4.81 / 4.3 | 38.3 | **255.2** (182–319) | 339.4 |
| C-8192 | CB | 656 | 22.79 | -1.38 / -2.79 | 33.8 | **225.4** (161–282) | 271.3 |
| C-12288 | CB | 984 | 22.89 | -1.59 / -2.89 | 51.3 | **341.9** (244–428) | 406.9 |
| C-16384 | CB | 1311 | 22.87 | -1.71 / -2.87 | 68.2 | **454.8** (325–568) | 542.5 |
| P-8192 | CB | 738 | 22.8 | -1.51 / -2.8 | 38.3 | **255.5** (182–319) | 305.2 |
| P-12288 | CB | 1106 | 23.05 | -1.74 / -3.05 | 56.9 | **379.2** (271–474) | 457.8 |
| P-16384 | CB | 1475 | 23.08 | -1.74 / -3.08 | 77.6 | **517.5** (370–647) | 610.3 |
| M-8192 | CB | 697 | 18.53 | 1.92 / 1.47 | 36.1 | **241.0** (172–301) | 323.4 |
| M-12288 | CB | 1045 | 18.57 | 1.91 / 1.43 | 54.6 | **363.8** (260–455) | 485.1 |
| M-16384 | CB | 1393 | 18.52 | 1.94 / 1.48 | 72.1 | **481.0** (343–601) | 646.8 |

![Chart 1](chart1_laser_power.png)

![Chart 2](chart2_link_margin.png)

**Reading it:** a typical lane needs about 13 dBm (20 mW) at 6.0 dB. The worst of ~650–1,500 lanes needs about 20 dBm, right at the 100 mW ceiling. At 8.8 dB the worst lane needs about 23 dBm (200 mW), beyond today's per-line class, unless FEC is accepted or the design adds spares. Military's 20% spares (rerouting around the worst lanes) are what make the military rows close more easily. That benefit is real but optimistic. **Corrected external laser power (per-lane trim, 15% WPE):** BF C 117 / 180 / 239 W, P 133 / 200 / 267 W, M 128 / 192 / 255 W. CB C 225 / 342 / 455 W, P 256 / 379 / 518 W, M 241 / 364 / 481 W. Without per-lane trim (every lane set to the worst lane's power), laser power is about 3.5× higher.

### 3.2 (b) Timing / skew through a 16-layer stack

Model: n_g = 2.0 SiN (delay 6.67 ps/mm). The 0/1 arms differ by 1.5 mm (the file's Example A, 10 ps). Lateral shaft-to-edge routes on an ~11 mm die vary by 0–2.5 mm if not length-matched. Electrical clock-tree skew is ±5 ps uniform plus 2 ps rms CDR/latch jitter (assumed). Equalized case: 2 µm length tolerance, n_g ± 0.005, a 0–40 K gradient (on-GPU worst case), dn/dT = 2.45×10⁻⁵ /K. 200,000 samples.

| Case | Median skew ps | 99.9th pct ps | ÷ 18 Gb/s bit (55.6 ps) | ÷ 16 Gb/s bit (62.5 ps) | ÷ 200G PAM4 UI (9.4 ps) | ÷ 8:1 word clock (500 ps) |
|---|---:|---:|---:|---:|---:|---:|
| unequalised 0/1 only | 10.0 | 19.4 | 35% | 31% | 206% | 3.9% |
| unequalised 0/1 + lateral | 18.4 | 33.6 | 61% | 54% | 357% | 6.7% |
| fold-equalised | 2.6 | 9.9 | 18% | 16% | 105% | 2.0% |

![Chart 3](chart3_timing_skew.png)

**Verdict: the top-latch deskew holds within one clock period for all nine versions** at the 16, 17 and 18 Gb/s per-bit clock, even with no folds, and has large margin on an 8:1 word clock. It does **not** hold at the 200 Gb/s PAM4 symbol rate (9.4 ps), even after equalization, so latch and readout must come after deserialization (as Section 17.7 already says). Once lengths are matched, the optical contributions are sub-picosecond (index tolerance ≈0.12 ps, 40 K gradient ≈0.02 ps). Electrical clocking dominates. Folds to equalize 1.5 mm cost 6 crossings at 200 µm spacing (0.3–1.2 dB) up to 22 crossings at 50 µm (1.1–4.4 dB). Since the latch absorbs the skew anyway, **the latch-only deskew project chose is the lower-loss option**, and folds are optional.

### 3.3 (c) Thermal sanity check (excluding GPU heat; die area 121 mm²)

| ID / budget | Optical heat in stack W | I/O electronics W (nominal) | **In-stack total W, nominal** (low–high) | Doc in-stack W | W/cm² (121 mm² die) | DRAM+I/O at 0.83–4.7 pJ/bit (W) | pJ/bit allowed for 40 W |
|---|---:|---:|---:|---:|---:|---:|---:|
| C-8192/BF | 7.9 | 88.5 | **96.9** (60.1–254.2) | 8.5 | 80 | 109–616 | 0.305 |
| C-12288/BF | 12.1 | 132.7 | **145.7** (90.4–381.6) | 12.1 | 120 | 163–924 | 0.203 |
| C-16384/BF | 16.0 | 176.9 | **194.2** (120.4–508.7) | 15.6 | 160 | 218–1232 | 0.153 |
| P-8192/BF | 8.9 | 99.5 | **109.1** (67.6–286.0) | 9.4 | 90 | 122–693 | 0.271 |
| P-12288/BF | 13.4 | 149.3 | **163.7** (101.5–429.1) | 13.4 | 135 | 184–1040 | 0.181 |
| P-16384/BF | 17.9 | 199.1 | **218.3** (135.3–572.2) | 17.4 | 180 | 245–1386 | 0.136 |
| M-8192/BF | 8.6 | 94.0 | **103.2** (64.0–270.3) | 9.9 | 85 | 116–655 | 0.287 |
| M-12288/BF | 12.8 | 141.0 | **154.8** (96.0–405.4) | 14.1 | 128 | 173–982 | 0.191 |
| M-16384/BF | 17.1 | 188.0 | **206.4** (128.0–540.6) | 18.4 | 171 | 231–1309 | 0.144 |
| C-8192/CB | 15.1 | 88.5 | **104.2** (67.3–261.4) | 8.5 | 86 | 109–616 | 0.305 |
| C-12288/CB | 22.9 | 132.7 | **156.5** (101.2–392.4) | 12.1 | 129 | 163–924 | 0.203 |
| C-16384/CB | 30.5 | 176.9 | **208.6** (134.9–523.2) | 15.6 | 172 | 218–1232 | 0.153 |
| P-8192/CB | 17.1 | 99.5 | **117.3** (75.8–294.3) | 9.4 | 97 | 122–693 | 0.271 |
| P-12288/CB | 25.4 | 149.3 | **175.7** (113.5–441.1) | 13.4 | 145 | 184–1040 | 0.181 |
| P-16384/CB | 34.7 | 199.1 | **235.1** (152.1–588.9) | 17.4 | 194 | 245–1386 | 0.136 |
| M-8192/CB | 16.1 | 94.0 | **110.8** (71.6–277.9) | 9.9 | 92 | 116–655 | 0.287 |
| M-12288/CB | 24.4 | 141.0 | **166.3** (107.6–417.0) | 14.1 | 137 | 173–982 | 0.191 |
| M-16384/CB | 32.2 | 188.0 | **221.5** (143.1–555.7) | 18.4 | 183 | 231–1309 | 0.144 |

![Chart 4](chart4_thermal.png)

**Reading it:** the file's 7–15 W/cm² would be trivially coolable. The bottom-up in-stack figure (light absorbed in the stack, modulators, TX/RX electronics, nominal) is **97–218 W (6.0 dB) / 104–235 W (8.8 dB)**, or about 80–195 W/cm². For comparison, a published HBM4 stack envelope is ~75 W (≈62 W/cm² over 121 mm²), with direct-to-chip liquid cooling. To keep optics plus I/O at 40 W, **all-in I/O energy must be ≤ 0.14–0.31 pJ/bit**, which is several times better than any published 200G-class optical I/O. **DRAM core power is separate and also large:** moving 131–295 Tb/s out of the arrays costs 109–245 W per stack even at KAIST/TERA's *2035 HBM7 projection* (0.83 pJ/bit, whole stack), and 616–1,386 W at today's HBM4 ratio (~4.7 pJ/bit whole stack). The on-GPU placement (Section 22.3) adds GPU heat on top. Thermal is the binding limit of the family, not light.

### 3.4 (d) WDM crosstalk / per-layer color

Model: 106 GBd PAM4 spectrum with a 50 GHz transmitter band limit. The victim is the center color (worst case). Laser grid error is ±50 GHz (CW-WDM typical accuracy). Incoherent crosstalk with worst-case PAM4 eye penalty −10·log(1 − 3X), plus filter capture loss. "Locked" means the demux is servo-locked to its own laser (±5 GHz). "Unlocked" means it is fixed and drifts 2.8 GHz/K over 20 K.

| Configuration (106 GBd PAM4, ±50 GHz laser grid error) | Median penalty dB | 95th pct dB | Share of trials with eye closed |
|---|---:|---:|---:|
| 16λ@200GHz/AWG-like/locked | 0.82 | 2.05 | 0% |
| 16λ@200GHz/AWG-like/unlocked | 1.41 | 3.75 | 0% |
| 16λ@200GHz/1st-order ring/locked | 22.90 | closed | 49% |
| 16λ@200GHz/1st-order ring/unlocked | closed | closed | 70% |
| 16λ@400GHz/AWG-like/locked | 0.20 | 0.33 | 0% |
| 16λ@400GHz/AWG-like/unlocked | 0.35 | 0.93 | 0% |
| 16λ@400GHz/1st-order ring/locked | 8.14 | 12.43 | 0% |
| 16λ@400GHz/1st-order ring/unlocked | 9.36 | closed | 9% |
| 32λ@100GHz/AWG-like/locked | 5.85 | closed | 34% |
| 32λ@100GHz/AWG-like/unlocked | 7.84 | closed | 36% |
| 32λ@100GHz/1st-order ring/locked | closed | closed | 96% |
| 32λ@100GHz/1st-order ring/unlocked | closed | closed | 99% |
| 32λ@200GHz/AWG-like/locked | 0.80 | 2.58 | 0% |
| 32λ@200GHz/AWG-like/unlocked | 1.32 | 3.15 | 0% |
| 32λ@200GHz/1st-order ring/locked | closed | closed | 63% |
| 32λ@200GHz/1st-order ring/unlocked | closed | closed | 82% |

![Chart 5](chart5_wdm_crosstalk.png)

**Verdict:** 16 colors per layer (the per-layer color) are fine at 200–400 GHz with AWG-like or higher-order filters. The 32-color packing of Section 21 needs **≥ 200 GHz spacing**, which is about a 6.4 THz (~36 nm) O-band span. Single first-order ring drops are too leaky at these symbol rates. The link Monte Carlo above uses the 32 λ @ 200 GHz, locked, AWG-like case.

### 3.5 Verdict per version

| Version | 6.0 dB (BF): link / link+FEC / thermal → **overall** | 8.8 dB (CB): link / link+FEC / thermal → **overall** |
|---|---|---|
| C-8192 | marginal / feasible / marginal → **marginal** | not feasible / marginal / not feasible → **not feasible** |
| C-12288 | marginal / feasible / not feasible → **not feasible** | not feasible / marginal / not feasible → **not feasible** |
| C-16384 | marginal / feasible / not feasible → **not feasible** | not feasible / marginal / not feasible → **not feasible** |
| P-8192 | marginal / feasible / not feasible → **not feasible** | not feasible / marginal / not feasible → **not feasible** |
| P-12288 | marginal / feasible / not feasible → **not feasible** | not feasible / marginal / not feasible → **not feasible** |
| P-16384 | not feasible / feasible / not feasible → **not feasible** | not feasible / marginal / not feasible → **not feasible** |
| M-8192 | feasible / feasible / not feasible → **not feasible** | marginal / feasible / not feasible → **not feasible** |
| M-12288 | feasible / feasible / not feasible → **not feasible** | marginal / feasible / not feasible → **not feasible** |
| M-16384 | feasible / feasible / not feasible → **not feasible** | marginal / feasible / not feasible → **not feasible** |

**Overall:** C-8192 at 6.0 dB is **marginal**. All others are **not feasible** as specified, driven by in-stack heat (and at 8.8 dB also by the link without FEC). On optics and timing alone, the architecture is credible. The open engineering problem is energy per bit in the stack at these bandwidths. Ways a buyer or engineer could step down, all options from Sections 20–21 and none a change to the invention: lower per-bit rate, narrower width, or a much lower-energy receiver/latch circuit.

## 4. Top 3 risks

1. **In-stack heat at these bandwidths.** Optics plus I/O electronics come to about 97–218 W per stack at the nominal assumptions, against 8.5–18.4 W in the file and a ~75 W HBM4 envelope. DRAM array power is extra: 109–245 W even at a 2035 projection. Closing it needs ≤ 0.14–0.31 pJ/bit all-in.
2. **Laser count and link budget.** There are 656–1,475 modulated 200G lanes per stack. The worst lane sits at the 100 mW-per-line limit at 6.0 dB and over it at 8.8 dB (memory-grade BER, no FEC). The external laser is ≈117–267 W per stack at 6.0 dB and ≈225–518 W at 8.8 dB. The 6.0 dB budget is still unmeasured.
3. **Dense-WDM filtering and wording.** 32 colors at 200 Gb/s need ≥ 200 GHz spacing and locked high-order filters. The "few TFLN switches" wording doesn't match the hundreds of modulators the Section 21 family needs, which the lawyer should reconcile. TIR folds clad in silica at 45° would leak (E5).

## 5. Proposed corrections for the concept file (NOT applied; for project and the lawyer)

1. §21.3: replace "stay in the teens … either way" with the CB in-stack values from 2.1 (15.0–33.7 W by the file's model). Also note the bottom-up estimate of about 97–235 W (Section 3.3).
2. §21.1 / §21.4: shaft counts 47 (P-16384), 53 (M-16384 with spares), 42 (224 G).
3. §19.5: C-2500 / C-2750 / C-3000 "before" in-stack values should be 20.2 / 22.0 / 23.9 W.
4. §19.4 / §21.3 power model: add a caveat that the 5 pJ/bit module figure includes in-stack electronics, that only laser power scales with RelE, and that a CW comb gets no fire-on-change saving. Optionally add the bottom-up laser and in-stack tables from Sections 3.1 and 3.3 as an alternative estimate.
5. §19.1 / §21 and claim angle 23: state that the shaft modulator bank is roughly 650–1,500 TFLN modulators at 200 Gb/s per color (it is a bank of modulators, not "a few"). This is an implementation option, so it is the lawyer's call.
6. §6.2 Example B: note that 45° TIR needs an air or low-index boundary. Against silica cladding the critical angle is 46.2°.
7. §6.5: note that in guided SiN the short-vs-long loss difference over mm lengths is about 0.02 dB, so the energy saving depends on how many extra surfaces or bounces the long arm has.
8. Add a line that DRAM array power at 16–37 TB/s is excluded and likely dominant.

## 6. Limits of this work

This is a feasibility-level model: Gaussian loss variations, a thermal-noise-limited receiver, incoherent crosstalk, and lumped thermal power with no thermal-resistance network. It has no FDTD, beam-propagation, or mode-solver results, and no SPICE. Free-space prism coupling, beam divergence, misalignment, polarization, nonlinearity and RIN aren't modeled. The I/O electronics energies, electrical clock skew and DRAM energy are assumptions or secondary-source projections. The verdict thresholds are this report's own choices, stated above. Change any assumption in `simulate.py` and rerun to see its effect.

## 7. Sources (device parameters)

- Samsung HBM page (HBM4E 2,048 bits, 16 Gbps, 4 TB/s, 16-high): https://semiconductor.samsung.com/dram/hbm/ (as cited in the concept file §13, confirmed there 12 Nov 2026; not reopened in this run).
- SiN loss 0.157 dB/cm at 1,550 nm: Yang et al., *Appl. Sci.* 13, 3660 (2023) (concept file §13).
- TFLN modulators, CMOS-compatible voltages, 210 Gb/s, on-chip loss < 0.5 dB: Wang et al., *Nature* (2018), https://www.nature.com/articles/s41586-018-0551-y
- TFLN folded MZM, 100 GBd PAM4, < 5 fJ/bit (4.49 fJ/bit), Vπ < 0.7 V: *Optics Express* 30(14), 25309 (2022), https://doi.org/10.1364/oe.458431
- 200G-per-lane receiver figures: IEEE P802.3df, Ingham et al., https://www.ieee802.org/3/df/public/22_10/22_1011/ingham_3df_01_221011.pdf. P802.3dj, Dudek, https://www.ieee802.org/3/dj/public/24_11/dudek_3dj_01a_2411.pdf. Welch et al. (pre-FEC BER 2.4e-4, RS(544,514)), https://www.ieee802.org/3/dj/public/23_05/welch_3dj_01b_2305.pdf. Lab Rx OMA −8 dBm: Kuschnerov et al., https://www.ieee802.org/3/df/public/22_10/22_1012/kuschnerov_3df_02_221012.pdf
- Laser efficiency: 16-λ DFB array, > 12% PCE at 100 mW, SPIE, https://doi.org/10.1117/12.3058532. 21% PCE at 200 mW high-power DFB for external laser sources, JJAP, https://iopscience.iop.org/article/10.35848/1347-4065/ae5c11. ELSFP 8 × 100 mW: Casela, https://www.caselatech.com/news/11.html
- CW-WDM MSA grids (8/16/32 λ), with typical ±50 GHz wavelength accuracy noted in Sivers' insight paper: https://www.sivers-semiconductors.com/wp-content/uploads/2025/07/CW-MDM-MSA-Insight-Paper.pdf
- HBM4 ~75 W per stack; KAIST/TERA HBM7 projection 8,192 bits, 24 TB/s, 160 W (secondary, roadmap): TechPowerUp, https://www.techpowerup.com/338048/
- HBM4 core die ~11 × 11 mm (121 mm², estimated, prospective dataset): https://reellci.com/d/hbm4-16hi/
- Module energy < 5 pJ/bit incl. laser: Marvell 1.6T light engine, 31 Mar 2025 (concept file §13).
- SiN thermo-optic coefficient ≈2.45×10⁻⁵ /K: Arbabi & Goddard, *Opt. Lett.* 38, 3878 (2013). Taken from reference knowledge and **not reopened in this run, so verify before relying on it.**
- Critical angle, delay t = nL/c, Fresnel: standard optics, as in concept file §6.

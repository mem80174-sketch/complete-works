## 23. Thermally corrected family (headline numbers; supersedes Section 21's table)

This section records the directions on **12 November 2026, America/Los_Angeles**:

- **:** "Can we get 8 and bring the heat down somehow?" and "At 2% we could finish this."
- **:** "."

In the numbering, **1** = move receivers and deserializers out of the memory layers (into the base die or the GPU-side interlayer die), **2** = slower lanes (**rejected by project**; per-bit rates stay at Commercial 16, Private 18 and Military 17 Gb/s), and **3** = beside-GPU placement with liquid or two-sided cooling.

**All of the inventive elements are unchanged:** the 0/1 short/long split with the common bit on the short path, the top latch (fire on change and deskew), per-layer color claimed only in combination, the hybrid shaft-to-edge route with a mid-stack transition, the high-aggregate-rate shaft fanning out to edge channels, the fiber-fed external comb (base only), and the SiN tower. **Everything in Sections 23.2–23.8 is an implementation option or engineering note, not the conception.** Every number is an **engineering estimate** from the feasibility model in `verification/` (scripts `simulate.py`, `redesign.py`). Nothing has been measured.

### 23.1 Why Section 21's heat numbers were replaced

The private verification report (`verification/REPORT.pdf`, 12 Nov 2026) found that Section 21's arithmetic is correct but its power model is not physical. A 5 pJ/bit whole-module figure was booked 95% at the external laser, scaled entirely by path loss, and cut to 1/8 for fire-on-change, even though a CW comb can't be switched bit by bit. Counted bottom-up, Section 21 in-stack heat was about **97–218 W** (6.0 dB), not 8.5–18.4 W, because 200 Gb/s receivers, CDRs and deserializers sat in the stack. DRAM array power, which Section 21 excluded, is also large at these bandwidths.

### 23.2 What changed (implementation options, speed-neutral)

1. **Lever 1, taken in full: no SerDes, TIA or CDR anywhere in the memory layers.** Each logical bit gets its own optical channel at its native per-bit rate (16 / 18 / 17 Gb/s). The *shaft* still carries a high aggregate rate: 32 colors × one logical bit each = about 512–576 Gb/s per shaft waveguide, in a 2-D array of vertical shaft paths (≈256 for 8,192 bits, e.g. 16 × 16 at 50 µm pitch, about 0.8 × 0.8 mm). At the transition (710) a **passive** wavelength demultiplexer fans each shaft path out to 32 edge channels. This is the "faster in the shaft, side by side at the edges" fan-out, done optically instead of electronically. There are no deserializers to move, because none are needed.
2. **The top latch is the receiver.** the 0/1 split sends *all* of a bit's light down either the short 0-path or the long 1-path. A photodiode at the end of each path can set or reset the top latch directly (photodiode-driven latch, no TIA). This removes the 3 dB intensity-modulation penalty of the earlier PAM4 model and puts only photodiodes, latches and a readout clock in the top layers.
3. **The electro-optic path-select bank sits on the base die** (or, in placement 2, on the GPU-side interlayer die): one switch per optical channel, driven directly by CMOS at the per-bit rate.
4. **One comb for all colors.** A single comb's lines share one spacing, so 32 colors at 100 GHz carry 16–18 Gb/s NRZ with ≈0.16 dB median and 0.48 dB worst-case (95th percentile) crosstalk penalty (Monte Carlo). The earlier 200 Gb/s PAM4 lanes needed ≥ 200 GHz spacing.
5. **Lever 3, as a secondary argument only:** beside-GPU placement with liquid or two-sided cooling raises the stack envelope from ~75 W (HBM4-class) toward the ~160 W that KAIST/TERA project for HBM7 with advanced cooling (a roadmap projection, not a product).
6. **Lever 2 (slower lanes) was not used**, per project.

### 23.3 Model assumptions (engineering estimates)

- **DRAM layers.** The energy left in the DRAM dies once optics replace TSV/base data movement and electrical I/O is taken as row activation plus on-die data movement.
  - Today's class: 1.21 + 1.51 = **2.72 pJ/bit** (HBM2 breakdown, O'Connor & Chatterjee, MICRO 2017).
  - Research class: ≈0.30 + 0.98 = **1.28 pJ/bit** (Fine-Grained DRAM figures from the same paper; the 0.30 is derived by scaling activation energy at the same access size).
  - **Roadmap class, used for the verdicts:** KAIST/TERA's 2035 HBM7 projection of 0.83 pJ/bit whole-stack × the HBM2 core share 2.72/3.97 = **0.57 pJ/bit**.
- **Base-die drivers:** 0.10 pJ per toggle, with random-data toggle probability 0.5 (more conservative than the file's earlier 1/8).
- **Top latch:** ≈0.005 pJ/bit, plus a readout clock tree of ≈0.4 W per 1,024 latches.
- **Received power:** −10 ± 1 dBm average per photodiode-driven latch (includes ~10 dB margin over the charge needed to flip a ~2 fF node). This is an **assumption, not a measured or sourced receiver figure**, and it is the biggest new technical risk.
- **Link losses:** the same as the verification report (laser→fiber 1.5, fiber→base 1.5, split 0.5, mux 1.0, EO switch 1.5, detector 0.5, aging 1.0 dB, with process variation), plus the 6.0 dB or 8.8 dB stack path. Laser wall-plug efficiency is 15% (range 12–21%). Lasers are trimmed per lane, and military spares are unlit.
- **Light:** all light entering the base is counted as stack heat (upper bound).
- **Thermal verdict:** feasible ≤ 75 W in-stack; marginal 75–160 W (needs lever 3 cooling); not feasible > 160 W. The overall verdict is the worse of link and thermal. Timing and WDM pass for all versions (23.6).

### 23.4 The nine headline versions (Section 23 family)

Widths were chosen at unchanged per-bit rates as the largest 1,024-bit steps that keep every tier at or under 160 W at 6.0 dB: **8,192 / 10,240 / 12,288 bits**.

| ID | Bits | Per-bit rate (Gb/s) | TB/s | In-stack W (memory layers + base die) | of which DRAM layers | Ext. laser W | Total package W (in-stack + laser) | Verdict, 6.0 dB | Verdict, 8.8 dB |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| C-8192 | 8,192 | 16 | 16.384 | **95.0** | 74.5 | 149.9 | 244.9 | **marginal** | marginal (104.3 W) |
| C-10240 | 10,240 | 16 | 20.480 | **118.6** | 93.2 | 186.0 | 304.6 | **marginal** | marginal (130.2 W) |
| C-12288 | 12,288 | 16 | 24.576 | **142.4** | 111.8 | 224.0 | 366.4 | **marginal** | marginal (155.9 W) |
| P-8192 | 8,192 | 18 | 18.432 | **105.2** | 83.9 | 149.2 | 254.4 | **marginal** | marginal (114.6 W) |
| P-10240 | 10,240 | 18 | 23.040 | **131.4** | 104.8 | 185.6 | 317.0 | **marginal** | marginal (143.2 W) |
| P-12288 | 12,288 | 18 | 27.648 | **158.0** | 125.8 | 227.6 | 385.6 | **marginal** | not feasible (171.6 W) |
| M-8192 | 8,192 | 17 | 17.408 | **100.2** | 79.2 | 152.2 | 252.4 | **marginal** | marginal (109.4 W) |
| M-10240 | 10,240 | 17 | 21.760 | **125.1** | 99.0 | 186.9 | 312.0 | **marginal** | marginal (136.7 W) |
| M-12288 | 12,288 | 17 | 26.112 | **150.2** | 118.8 | 226.2 | 376.4 | **marginal** | not feasible (163.9 W) |

Detail (6.0 dB budget):

| ID (6.0 dB) | Lit optical channels | Shaft waveguides @32 λ | Worst-lane launch dBm | Link | Link +FEC | Light absorbed in stack W | Top latch + clock W | Base-die drivers W | In-stack at research DRAM (1.28 pJ/b) W | In-stack at today's HBM2-class DRAM (2.72 pJ/b) W |
|---|---:|---:|---:|---|---|---:|---:|---:|---:|---:|
| C-8192 | 8,192 | 256 | 9.37 | feasible | feasible | 10.1 | 3.9 | 6.6 | 188.2 | 377.0 |
| C-10240 | 10,240 | 320 | 9.46 | feasible | feasible | 12.5 | 4.8 | 8.2 | 235.2 | 471.1 |
| C-12288 | 12,288 | 384 | 9.55 | feasible | feasible | 15.0 | 5.8 | 9.8 | 282.3 | 565.4 |
| P-8192 | 8,192 | 256 | 9.34 | feasible | feasible | 10.0 | 3.9 | 7.4 | 210.1 | 422.4 |
| P-10240 | 10,240 | 320 | 9.52 | feasible | feasible | 12.4 | 4.9 | 9.2 | 262.5 | 527.9 |
| P-12288 | 12,288 | 384 | 9.58 | feasible | feasible | 15.2 | 5.9 | 11.1 | 315.3 | 633.8 |
| M-8192 | 9,831 | 308 | 5.96 | feasible | feasible | 10.2 | 3.9 | 7.0 | 199.3 | 399.8 |
| M-10240 | 12,288 | 384 | 5.9 | feasible | feasible | 12.5 | 4.9 | 8.7 | 248.9 | 499.6 |
| M-12288 | 14,746 | 461 | 5.92 | feasible | feasible | 15.1 | 5.8 | 10.4 | 298.8 | 599.6 |

**FEC isn't needed in this model.** The photodiode-driven latch is sized for memory-grade error rates, so the "+FEC" column matches the link column.

### 23.5 Can 8,192 bits reach ≤ 75 W? (honest answer)

**Not with any sourced DRAM energy at 16 Gb/s.** Lever 1 removes the I/O electronics from the memory layers: C-8192 drops from ~97 W of optics and I/O to **≈21 W of optics, latch, clock and base drivers**. The DRAM arrays still have to deliver 131 Tb/s, though.

At the roadmap DRAM energy, C-8192 is **≈95 W in-stack**, so it is **marginal: feasible with lever 3 cooling (beside-GPU, liquid or two-sided)**. At research-class DRAM it is ≈188 W, and at today's HBM2-class ≈377 W, both not feasible.

To hit ≤ 75 W at 16 Gb/s, the DRAM layers would need **≤ ≈0.42 pJ/bit**, better than the 2035 projection.

**Sensitivity only (not the verdict):** if a buyer's thermal design point were 75% of peak sustained bandwidth, C-8192 would be ≈75 W. That utilization figure is an assumption a buyer would have to confirm.

The levers in the invention that *do* cut heat are real (no wires, no SerDes and no 3 dB modulation loss in the stack). The DRAM array energy itself is outside this invention.

### 23.6 Timing and WDM on the new family

- **Timing:** the top latch now clocks at the per-bit rate (period 62.5 / 58.8 / 55.6 ps at 16 / 17 / 18 Gb/s). The 16-layer skew model (verification report §3.2) gives a 99.9th-percentile skew of 34 ps with no folds and no lateral length matching (61% of an 18 Gb/s period), and 10 ps when length-matched (18%). **The top-latch deskew holds within one period for all nine versions.** No 200 Gb/s symbol clock exists in this family, so the earlier "deserialize first" caveat no longer applies.
- **WDM:** 32 colors at 100 GHz from one comb, NRZ at 16–18 Gb/s, give ≈0.16 dB median and 0.48 dB 95th-percentile penalty. **Pass.**
- **Link:** the worst lane needs ≈9.4–9.6 dBm (C/P) and ≈5.9–6.0 dBm (M, with spares) at 6.0 dB, and ≈12.4–12.7 / 8.8 dBm at 8.8 dB, all under the 100 mW (20 dBm) per-line class. **Pass at both budgets.**

### 23.7 Future / roadmap embodiments (not headline)

project asked about **14,000** and **15,000** bits. At unchanged per-bit rates they exceed 160 W in-stack even with lever 1 at roadmap DRAM energy. They are kept as **future / roadmap embodiments**, together with 16,384 bits from Section 21:

| ID | TB/s | In-stack W (roadmap DRAM, 6.0 dB) | Total package W | Status |
|---|---:|---:|---:|---|
| C-14000 | 28.000 | 162.2 | 416.1 | future / roadmap embodiment (over 160 W) |
| C-15000 | 30.000 | 173.9 | 447.9 | future / roadmap embodiment (over 160 W) |
| C-16384 | 32.768 | 190.3 | 496.0 | future / roadmap embodiment (over 160 W) |
| P-14000 | 31.500 | 179.6 | 432.6 | future / roadmap embodiment (over 160 W) |
| P-15000 | 33.750 | 192.7 | 468.3 | future / roadmap embodiment (over 160 W) |
| P-16384 | 36.864 | 210.1 | 504.9 | future / roadmap embodiment (over 160 W) |
| M-14000 | 29.750 | 170.8 | 422.9 | future / roadmap embodiment (over 160 W) |
| M-15000 | 31.875 | 183.5 | 461.6 | future / roadmap embodiment (over 160 W) |
| M-16384 | 34.816 | 200.3 | 502.6 | future / roadmap embodiment (over 160 W) |

**Note on the military filing plan (decision):** the trimmed military set used 12,288 and 16,384 bits. Under Section 23, M-12288 is marginal (≈150 W at 6.0 dB), and M-16384 becomes a roadmap embodiment (≈200 W). the decision is unchanged here. The lawyer should know the 16,384-bit military rows are now roadmap figures.

### 23.8 Claim-wording correction ("a few TFLN switches")

Angle 23 recites thin-film lithium niobate "confined to a few fast switching points in the shaft". Both the Section 21 family (≈650–1,500 modulators) and the Section 23 family (one EO path-select per optical channel, 8,192–14,746 per stack) need many switches. **Proposed replacement wording, for the lawyer (implementation option, not the conception):**

[Chat quote omitted]

**Optional dependent:** "...wherein the number of electro-optic switching elements in the path-select stage is at least the number of logical data bits presented by the stack." The phrase "a few" should be dropped from angles 23–25 and from Sections 19.1 and 22.3.

### 23.9 The eight verification corrections, and their status

| # | Correction (verification report §5) | Status |
|---|---|---|
| 1 | §21.3: in-stack is not "in the teens either way"; 15.0–33.7 W at 8.8 dB by the old model; ~97–235 W bottom-up | **Accepted**: Section 21 numbers superseded by this section |
| 2 | Shaft counts 47 / 53 / 42 (not 46 / 52 / 41) | **Accepted** (recorded here; Section 21 left as history) |
| 3 | §19.5 C-2500 / C-2750 / C-3000 "before" = 20.2 / 22.0 / 23.9 W | **Accepted** (recorded here) |
| 4 | Power model: module energy includes in-stack electronics; only laser scales with loss; CW comb gets no fire-on-change saving | **Accepted**: replaced by the Section 23 bottom-up model |
| 5 | "A few TFLN switches" wording | **Proposed** wording in 23.8; **pending project and the lawyer** |
| 6 | 45° TIR folds leak against silica cladding (critical angle 46.2°); need air or low-index trench or ≥ ~50° | **Accepted** as an engineering note |
| 7 | Short-vs-long loss difference in guided SiN is ~0.02 dB over 1.5 mm; the saving depends on the long arm's extra surfaces | **Accepted** as an engineering note. the split is unchanged and now also does the job of the modulator (23.2 item 2) |
| 8 | DRAM array power must be counted | **Accepted**: counted in 23.4–23.5 |

### 23.10 Remaining risks and limits

1. **DRAM array energy** decides the thermal verdict. Every headline version is "marginal" only at roadmap-class DRAM energy plus lever 3 cooling. None is feasible at today's DRAM energy.
2. **The photodiode-driven top latch** (−10 dBm assumption) has not been sourced or demonstrated here. If a TIA is needed per channel at the top, heat in the top layers rises again.
3. **Channel and switch count:** 8,192–14,746 EO path-select switches on the base die and a matching photodiode/latch array at the top. That raises yield, area and fiber/laser-farm cost (≈150–228 W of external laser per stack at 6.0 dB; ≈289–431 W at 8.8 dB). The 6.0 dB path budget is still unmeasured.
4. **Model limits:** feasibility level only (no FDTD, no thermal-resistance network, no SPICE). It counts one direction at full bandwidth, and readout from the top latch to the processor is outside the model. DRAM figures are a 2017 measured breakdown plus a secondary-source 2035 projection.

FIG. 12 (in-stack heat breakdown of the Section 23 family) and FIG. 13 (width vs in-stack heat, with 14,000 and 15,000 marked) are new. Private written-concept material only. Not filed, not for publication, not a legal opinion.

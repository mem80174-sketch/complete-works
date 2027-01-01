
### 23.12 Buildable-today family (direction)

**the question (verbatim):** "Please do, are mine better?" This section checks the **older** families with **today's** DRAM energy, not 2035 projections. It uses the same corrected power and thermal models as Sections 23 and 23.11 (`verification/today.py`, `today_results.json`). Everything here is an **engineering estimate**, not a measurement.

**Assumptions**

- **DRAM energy today: 2.72 pJ/bit in the stack.** This is published HBM2 (2017) data: activation 1.21 + on-die data movement 1.51 pJ/bit, from O'Connor et al., MICRO 2017. It is conservative, because a 2025–2026 HBM4E core is probably better.
- **Cooling ceilings:**
  - (i) Single-sided, MR-MUF: about 75 W.
  - (ii) Two-sided cooling + hybrid bonding: about 125 W.
  - Lever (d), the off-stack switch die, is used in both cases because it always lowers in-stack heat. Levers a and b are used in case (ii).
- **"Feasible"** means ≤ 85 % of the ceiling. "Marginal" means between 85 % and 100 % of the ceiling.
- **Optics:** 6.0 dB budget. Implementation option 1: no SerDes, TIA or CDR in the memory layers, and a photodiode-driven top latch.

**Table 23.12-A. Section 18/19 family (C 8 / P 11 / M 10 Gb/s) at today's DRAM energy**

| Version | TB/s | In-stack W | (i) 1-sided ~75 W | (ii) 2-sided + HB ~125 W | Package W (incl. laser) |
|---|---|---|---|---|---|
| C-2000 / 2250 / 2500 / 2750 | 2.00–2.75 | 45.8–63.0 | **feasible** | **feasible** | 94–129 |
| C-3000 | 3.00 | 68.7 | marginal | **feasible** | 141 |
| P-2000 | 2.75 | 62.1 | **feasible** | **feasible** | 110 |
| P-2250 | 3.09 | 69.9 | marginal | **feasible** | 124 |
| P-2500 / 2750 / 3000 | 3.44–4.13 | 77.7–93.2 | not feasible | **feasible** | 138–166 |
| M-2000 / 2250 | 2.50–2.81 | 56.6–63.7 | **feasible** | **feasible** | 103–116 |
| M-2500 | 3.13 | 70.8 | marginal | **feasible** | 129 |
| M-2750 / 3000 | 3.44–3.75 | 77.9–85.0 | not feasible | **feasible** | 142–155 |

**Section 20 family (4,096–8,192 bits at 16 / 20 / 18 Gb/s):** none of these is feasible today. In-stack heat is 183–455 W, which is above even the ~125 W ceiling.

**Table 23.12-B. Largest version feasible today (width found by a 128-bit sweep)**

| Cooling | C | P | M |
|---|---|---|---|
| (i) 1-sided, ~75 W | 2,688 b @ 8 Gb/s = 2.69 TB/s (61.5 W) | 2,048 b @ 11 = 2.82 TB/s (63.6 W) | 2,176 b @ 10 = 2.72 TB/s (61.6 W) |
| (ii) 2-sided + HB, ~125 W | 4,608 b @ 8 = 4.61 TB/s (105.5 W) | 3,328 b @ 11 = 4.58 TB/s (103.4 W) | 3,712 b @ 10 = 4.64 TB/s (105.1 W) |

At today's DRAM energy, heat limits **total bandwidth**, not the per-bit rate:

- Single-sided cooling caps out at about 2.6–2.8 TB/s at any lane rate.
- Two-sided cooling + hybrid bonding caps out at about 4.5–4.6 TB/s. Examples: C 2,304 b @ 16, P 2,048 b @ 18, M 2,176 b @ 17.

**Comparison with Samsung HBM4E**

HBM4E reference: 2,048 bits, 16 Gb/s, about 4.1 TB/s, about 75–80 W per stack. The wattage is a secondary-source envelope, not a measured product figure. It implies about 2.3–2.4 pJ/bit for the whole stack.

- **Bandwidth.**
  - Single-sided: the buildable-today stacks (≈2.7–2.8 TB/s) are **below** HBM4E.
  - Two-sided + hybrid bonding: they reach ≈4.6 TB/s, which is **about 12 % above** HBM4E. That gain comes from cooling HBM4E does not need.
- **Heat per bit in the stack.**
  - With the 2017 DRAM core, the stack is ≈2.8 pJ/bit, which is **worse** than HBM4E. That is unfair to project, because the core is older.
  - Like-for-like, giving the stack the same core HBM4E implies (≈1.6–1.7 pJ/bit, estimated), the in-stack energy is ≈1.64 pJ/bit. A 2,048 b × 16 Gb/s stack would then dissipate **≈54 W in the stack versus ≈75–80 W**, which is **about 30 % cooler memory**.
  - With that modern core, the same thermal model gives ≈4.4–4.9 TB/s single-sided and ≈7.4–7.9 TB/s with two-sided cooling + hybrid bonding.
- **Total energy per bit (package, including the external laser).** **HBM4E is better.**
  - the stack needs about 3.2 pJ/bit with a modern core (≈104 W at 4.1 TB/s), versus about 2.3–2.4 pJ/bit for HBM4E.
  - The continuous-wave laser costs about 1.5 pJ/bit at 16 Gb/s and about 2.9 pJ/bit at 8 Gb/s. Slower lanes therefore cost more energy per bit.
  - The design **moves** heat out of the stack. It does not reduce total energy.
- **Where HBM4E is clearly better:**
  - It is shipping, standardized, and qualified.
  - It has lower total energy and no external laser or fiber.
  - It has a known yield and cost.
  - It has a mature test and repair infrastructure.
- **Plausible advantages for the stack (qualitative, unproven):**
  - Cooler DRAM layers, which may mean less refresh and better retention.
  - Optical reach to the GPU, so less beachfront limit and possibly more stacks per GPU.
  - Data TSVs replaced by light, so fewer data TSVs. The count is not quantified.
  - Fire-on-change latching, which saves switching energy in the latch and drivers, but not DRAM or continuous-wave laser energy.
  - Tamper-evidence through optical path monitoring (Military).
  - A per-layer color and route structure that is distinct from HBM claims.

**Do the inventive elements still add value at these speeds?** Yes, but the value is structural rather than about raw speed:

- **0/1 short/long split and the top latch with deskew:** at 8–11 Gb/s the bit period is 91–125 ps, so the deskew margin is large and timing is easy.
- **Per-layer color:** this is what makes the passive WDM fan-out with one channel per bit possible.
- **Hybrid shaft-to-edge route:** this sets the optical path budget.
- **Fire-on-change:** its energy value is small, because DRAM and laser energy dominate.

**Verdict:**

- **Today, single-sided:** the Section 18/19 designs up to about 2,000–2,700 bits are buildable. Those are C-2000 to C-2750, P-2000 and M-2000/2250. They are not faster than HBM4E.
- **With two-sided cooling + hybrid bonding:** all 15 Section 18/19 versions are feasible today. The top versions (P-3000 at 4.1 TB/s) match HBM4E, and the best widths reach about 4.6 TB/s.
- **The Section 20 family and the Section 23 headline widths** need a better-than-today DRAM core.
- **Honest summary:** the design is **not better than HBM4E today on total energy or maturity**. It is **plausibly better on in-stack heat** with the same DRAM core and on placement reach. These are the claimable differentiators.

Private written-concept material only. Not filed, not published, not a legal opinion.


### 23.15 Latch-coordinated laser gating (the inventive element)

**the inventive element** (12:16–, logged in the decision log): pulse or gate the external laser **in coordination with the top latch**. Light is emitted only for 0/1 transitions or data changes. The source stays dark while the data holds, because the top latch keeps the last value until the next change.

The gating hardware and parameters below are **implementation options, not the conception**. All numbers are **engineering estimates** (`verification/gating.py`, `gating_results.json`), applied to the tiered family of Section 23.14 (`rebalance_results.json`).

**Implementation assumptions (flagged):**
- **A shared comb cannot be gated per lane.** Per-lane gating therefore uses a per-lane SOA booster or a gate at the base. Blocking light with a modulator alone saves nothing, because the comb still burns the power.
- **Power split (assumption):** electrical laser power is 35 % shared comb and 65 % per-lane SOA.
- **SOA gate time ≈1 ns (assumption).** That gives 32-bit gate windows at 16–18 Gb/s, plus a 15 % guard and burst overhead. Bit-by-bit gating at 55–62 ps is not realistic.
- **Whole-comb gating:** only during stack-idle periods of at least 100 µs, with ≈5 µs wake and settling (assumption; comb wavelength and soliton re-lock is slow).
- **Bursty traffic:** stack-idle fraction is 0.5 × (1 − activity).
- **Random (iid) traffic:** no idle periods.
- **In stack:** only the light entering the stack is reduced. DRAM, latch and driver heat are unchanged.

**Table 23.15-A. Total package power (W, including laser) for the top (Premium) models, before → after gating, bursty traffic**

| Model | Before | 10 % activity | 25 % | 50 % | 100 % | In-stack change (10 % activity) |
|---|---|---|---|---|---|---|
| Gen-1 C-3584 (S5) | 245 | 183 (−25 %) | 195 (−20 %) | 214 (−12 %) | 245 (0) | −2.2 W of 160 |
| Gen-1 M-4096 (S6) (sep. app.) | 294 | 222 (−25 %) | 235 (−20 %) | 258 (−12 %) | 294 (0) | −2.5 W of 194 |
| Gen-1 P-4608 (P1) | 340 | 261 (−23 %) | 276 (−19 %) | 301 (−12 %) | 340 (0) | −2.8 W of 231 |
| Gen-2 C-16384 (S5) | 557 | 275 (−51 %) | 328 (−41 %) | 417 (−25 %) | 557 (0) | −10.0 W of 168 |
| Gen-2 M-16896 (S6) (sep. app.) | 588 | 295 (−50 %) | 350 (−41 %) | 443 (−25 %) | 588 (0) | −10.4 W of 183 |
| Gen-2 P-17408 (P1) | 618 | 315 (−49 %) | 372 (−40 %) | 468 (−24 %) | 618 (0) | −10.7 W of 199 |

Savings are larger in Gen-2 because the laser is the larger share of package power there. In Gen-1, today's DRAM dominates.

**Caveats:**
- With **random, non-bursty** data changes, a 32-bit gate window is almost always lit. Savings fall to ≤1.6 % at 10 % activity and ≈0 % at 25 % or more. The benefit depends on bursty, idle-heavy memory traffic.
- In-stack heat falls by ≤6 % (2–11 W), so the thermal verdicts and margins of Section 23.14 are unchanged.
- A fast SOA (well under 1 ns) or a per-lane source would raise the savings. Neither is assumed here.
- Comb restart time, SOA noise and patterning, and burst-mode receiver/latch timing at the first bit after wake are unverified.

**Suggested dependent claim (general wording, for counsel review):**
[Chat quote omitted]

Optional further dependent claim (implementation, general):
[Chat quote omitted]

Private written-concept material only. Not filed, not published, not a legal opinion. FIG. 17 is new.

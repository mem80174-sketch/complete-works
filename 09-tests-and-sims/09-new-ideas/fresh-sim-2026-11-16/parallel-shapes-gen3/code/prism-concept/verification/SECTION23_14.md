
### 23.14 Maximum-width families at full lane rates (direction)

**project (verbatim):** ""

**Rules for this section:**
- Lane rates are at full speed and are not slowed: Commercial 16, Private 18, Military 17 Gb/s.
- **"Feasible" means at least 15 % thermal margin** below the cooling ceiling and a feasible link at the 6.0 dB budget. "Marginal" versions are excluded.
- Widths are in steps of 512 bits.
- Results come from `verification/maxw.py`, `headline14.py`, `maxw_results.json` and `headline14_results.json`.
- Cooling combinations (S0–S5, Section 23.13) are **implementation options**, not the conception.
- Every number is an **engineering estimate**.

**All embodiments kept.** Every version in Sections 18–23.13 stays in this document as a licensable embodiment. That includes:
- every line, width and lane-rate tier;
- every cooling combination S0–S5;
- the diamond options (CVD diamond, Cu-diamond composite, S3) and the no-diamond options (S2; lidless liquid S4/S5);
- the premium and research options P1/P2.

Section 23.14 adds headline choices only. Nothing is withdrawn.

**Checks repeated on the new maxima:**
- **Link:** worst-lane launch ≈9.9–10.7 dBm (C/P) and ≈6.9–7.0 dBm (M), all feasible.
- **Timing:** unchanged by width, because skew depends on path length, not lane count. Fold-equalised skew is 9.9 ps at p99.9, which is 16–18 % of a 16–18 Gb/s bit. That is feasible.
- **WDM:** 32 colors at 100 GHz from one comb, unchanged.
- **Edge density:** the widest version needs 512 waveguides (32 colors each) on a ≈44 mm die edge. That is a ≈86 µm pitch, versus a few-µm SiN capability.
- **Heat flux:** ≤140 W/cm², below the ≈250 W/cm² uniform figure TSMC reports for IMC-Si.

**Table 23.14-A. Maximum feasible width per line (≥15 % margin, full lane rates)**

| DRAM | Cooling | Commercial @16 | Private @18 | Military @17 (separate app.) |
|---|---|---|---|---|
| Today (2.72 pJ/b) | S3 recommended | **3,072 b**: 6.14 TB/s, 137 W (16.6 %) | **2,560 b**: 5.76 TB/s, 128 W (22 %) | 2,560 b: 5.44 TB/s, 121 W |
| Today | S5 premium | **3,584 b**: 7.17 TB/s, 160 W (20 %) | **3,072 b**: 6.91 TB/s, 154 W (23 %) | 3,584 b: 7.62 TB/s, 170 W (15.6 %) |
| 2035 roadmap | S3 recommended | **13,312 b**: 26.6 TB/s, 137 W (17 %) | **12,288 b**: 27.6 TB/s, 140 W (15.2 %) | 12,800 b: 27.2 TB/s, 139 W |
| 2035 roadmap | S5 premium | **16,384 b**: 32.8 TB/s, 168 W (17 %) | **14,848 b**: 33.4 TB/s, 169 W (16 %) | 15,360 b: 32.6 TB/s, 166 W (18 %) |

Each cell shows width, bandwidth, in-stack heat, and thermal margin in brackets. The next 512-bit step up in every cell is only marginal (3–15 % margin). Ceilings are ≈165 W (S3) and ≈201 W (S5).

**Proposed headline family: main application (Commercial + Private only)**

| Generation | Line | Standard (S3) | Premium (S5) | TB/s range | In-stack W | Package W incl. laser |
|---|---|---|---|---|---|---|
| Gen-1 (today's DRAM) | Commercial | 2,048 / 2,560 / 3,072 | 3,584 | 4.1–7.2 | 92–160 | 141–244 |
| Gen-1 (today's DRAM) | Private | 1,536 / 2,048 / 2,560 | 3,072 | 3.5–6.9 | 77–154 | 114–227 |
| Gen-2 (2035 DRAM) | Commercial | 10,240 / 12,288 / 13,312 | 16,384 | 20.5–32.8 | 105–168 | 347–569 |
| Gen-2 (2035 DRAM) | Private | 8,192 / 10,240 / 12,288 | 14,336 (max 14,848) | 18.4–33.4 | 93–169 | 282–525 |

Gen-1 C-2048 matches HBM4E's 2,048-bit width and bandwidth (4.1 TB/s).

*A hardened version of the same stack is possible. It is described in a separate application.*

**Main-family risks:**
1. Gen-2 depends on roadmap DRAM energy (Section 23).
2. The S3/S5 lever factors are assumptions (Section 23.13).
3. Package power, mostly the external laser, reaches 525–569 W per stack at the Gen-2 maxima. That heat is outside the stack but still has to be paid for and cooled, which limits sellability of the top widths.
4. P-12288 under S3 sits right at the 15 % line (15.2 %).
5. 16,384 lanes per stack is a 64× larger optical count than today's co-packaged optics engines (qualitative). Yield and test cost are unquantified.

Private written-concept material only. Not filed, not published, not a legal opinion. FIG. 16 is new.

---

### 23.14-M MILITARY LINE: FOR THE SEPARATE MILITARY APPLICATION ONLY

*This subsection is kept separate from the main Commercial + Private family and is intended for the separate military application (see filing plan). It uses general wording only and contains no sensitive specifics.*

The military line is the same prism optical stack with these differences:
- 17 Gb/s lanes;
- about 20 % spare optical lanes for redundancy;
- a larger loss margin per path;
- general hardening and tamper-evidence features, described in general terms only.

the inventive elements are unchanged: the 0/1 short/long split, the top latch with fire-on-change and deskew, per-layer color, and the hybrid shaft-to-edge route.

| Generation | Standard (S3) | Premium (S5) | TB/s range | In-stack W | Worst-lane launch |
|---|---|---|---|---|---|
| M Gen-1 (today's DRAM) | 2,048 / 2,560 | 3,072 / 3,584 | 4.4–7.6 | 97–170 | ≈6.9–7.0 dBm, feasible |
| M Gen-2 (2035 DRAM) | 8,192 / 10,240 / 12,288 / 12,800 | 14,336 / 15,360 | 17.4–32.6 | 89–166 | ≈6.9–7.0 dBm, feasible |

All military rows meet the ≥15 % thermal margin. The tightest is M-3584 under S5 at 15.6 %. Military-specific environmental figures are intentionally not stated here.

Private written-concept material only. Not filed, not published, not a legal opinion.

# v3 — Upgraded lineup, specs, power-supply sensitivity, 64-colour crosstalk (PRIVATE; engineering estimates)
**Scripts:**
- `sims/lineup_v3.py` → `sims/lineup_v3.json` (all checks pass: C<M<P on bits and TB/s; Value<Middle<Best; ≥15 % margins beside and on top; links feasible; pitch OK; package caps; no row worse than §23.19)
- `sims/power_sensitivity.py` → `sims/power_sensitivity.json`
- `sims/xt64.py` → `sims/xt64_results.json`

All three use sandboxed model copies, so the original files are never rewritten.

**Upgrades per level (implementation options on the design):**
- **Value (today):**
  - 2 edge rows;
  - AR coatings + sealed glass pillars (−1.5 dB loss);
  - 20 % WPE lasers;
  - 32 colours;
  - 16/17/18 Gb/s.
- **Middle (near term):**
  - 64 comb-locked colours at 100 GHz with AWG/flat-top demux;
  - 2 edge rows;
  - −3 dB loss;
  - 25 % WPE;
  - Gen-2 at 22/23/25 Gb/s (Gen-1 stays 16/17/18 because it is heat-bound);
  - latch ≤3.6 fF, or an amplifier.
- **Best:** Middle, plus:
  - interlayer cavities every 2 dies (C3+);
  - on-top towers over a graded cooling die (6 mm²K/W average, ≤3 over hotspots).

**Table 23.20-A. v3 lineup at the SAME package power as the §23.19 lineup (headline).** Bits / Gb/s / package TB/s (× eight HBM4E) / package kW incl. laser / thermal margin beside (on top).

| Gen | Level | Commercial | Military (sep. app.) | Private | §23.19 Private TB/s |
|---|---|---|---|---|---|
| Gen-1 | Value | 3,584 / 16 / 57 (1.8×) / 2.64 kW / 42.7 % | 4,096 / 17 / 70 (2.2×) / 2.98 kW / 30.5 % | 4,608 / 18 / 83 (2.6×) / 3.32 kW / 17.3 % | 83 |
| Gen-1 | Middle | 6,144 / 16 / 148 (4.6×) / 4.83 kW / 36.2 % | 6,656 / 17 / 170 (5.3×) / 5.39 kW / 26.6 % | 7,168 / 18 / 194 (6.0×) / 5.96 kW / 16.3 % | 194 |
| Gen-1 | Best | 10,752 / 16 / 344 (10.8×) / 9.94 kW / 50.2 % (63.6 %) | 11,264 / 17 / 479 (15.0×) / 13.37 kW / 44.6 % (59.5 %) | 11,776 / 18 / 636 (19.9×) / 17.26 kW / 38.7 % (55.2 %) | 581 |
| Gen-2 | Value | 19,968 / 16 / 320 (10.0×) / 4.88 kW / 28.5 % | 20,480 / 17 / 348 (10.9×) / 5.07 kW / 22.3 % | 20,992 / 18 / 378 (11.8×) / 5.27 kW / 15.9 % | 313 |
| Gen-2 | Middle | 22,528 / 22 / 743 (23.2×) / 7.3 kW / 29.5 % | 23,040 / 23 / 795 (24.8×) / 7.66 kW / 24.6 % | 23,552 / 25 / 883 (27.6×) / 8.17 kW / 16.5 % | 470 |
| Gen-2 | Best | 17,408 / 22 / 766 (23.9×) / 7.49 kW / 75.7 % (82.3 %) | 17,920 / 23 / 1,030 (32.2×) / 9.54 kW / 73.9 % (81.0 %) | 18,432 / 25 / 1,382 (43.2×) / 12.11 kW / 70.9 % (78.8 %) | 940 |

**Table 23.20-B. v3 lineup uncapped (needs more package power / cooling).** Bits / Gb/s / package TB/s (× eight HBM4E) / package kW incl. laser / thermal margin beside (on top).

| Gen | Level | Commercial | Military (sep. app.) | Private | §23.19 Private TB/s |
|---|---|---|---|---|---|
| Gen-1 | Value | 3,584 / 16 / 57 (1.8×) / 2.65 kW / 42.7 % | 4,096 / 17 / 70 (2.2×) / 2.98 kW / 30.5 % | 4,608 / 18 / 83 (2.6×) / 3.32 kW / 17.2 % | 83 |
| Gen-1 | Middle | 6,144 / 16 / 148 (4.6×) / 4.84 kW / 36.2 % | 6,656 / 17 / 170 (5.3×) / 5.39 kW / 26.6 % | 7,168 / 18 / 194 (6.0×) / 5.96 kW / 16.3 % | 194 |
| Gen-1 | Best | 14,848 / 16 / 475 (14.8×) / 13.4 kW / 31.2 % (49.7 %) | 15,360 / 17 / 653 (20.4×) / 17.81 kW / 24.4 % (44.7 %) | 15,872 / 18 / 857 (26.8×) / 22.9 kW / 17.4 % (39.6 %) | 581 |
| Gen-2 | Value | 19,968 / 16 / 320 (10.0×) / 4.9 kW / 28.4 % | 20,480 / 17 / 348 (10.9×) / 5.14 kW / 22.2 % | 20,992 / 18 / 378 (11.8×) / 5.3 kW / 15.8 % | 313 |
| Gen-2 | Middle | 22,528 / 22 / 743 (23.2×) / 7.32 kW / 29.4 % | 23,040 / 23 / 795 (24.8×) / 7.68 kW / 24.6 % | 23,552 / 25 / 883 (27.6×) / 8.2 kW / 16.4 % | 470 |
| Gen-2 | Best | 52,736 / 22 / 2,320 (72.5×) / 20.25 kW / 26.4 % (46.4 %) | 53,248 / 23 / 3,062 (95.7×) / 26.07 kW / 22.4 % (43.5 %) | 53,760 / 25 / 4,032 (126.0×) / 33.33 kW / 15.1 % (38.0 %) | 940 |

**Table 23.20-C. More package power → more speed (Private, v3 upgrades).** Package TB/s at each package power limit.

| Model | 4 kW | 6 kW | 8 kW | 10 kW | 12 kW | 15 kW | 20 kW | 25 kW | 35 kW |
|---|---|---|---|---|---|---|---|---|---|
| Gen-1 Middle Private | 111 | **194** | **194** | **194** | **194** | **194** | **194** | **194** | **194** |
| Gen-1 Best Private | 111 | 193 | 249 | 332 | 415 | 525 | 719 | **857** | **857** |
| Gen-2 Middle Private | 346 | 595 | 845 | **883** | **883** | **883** | **883** | **883** | **883** |
| Gen-2 Best Private | 346 | 576 | 845 | 1,075 | 1,344 | 1,728 | 2,342 | 3,034 | **4,032** |

Bold = no longer limited by package power (tower heat / link / lane pitch takes over).

**Table 23.20-D. 64-colour crosstalk (sims/xt64.py).** Penalty median / p95 dB, fraction of closed eyes.

| Case | median | p95 | closed |
|---|---|---|---|
| repro 32λ@200GHz 106 GBd (sim_results: 0.80 / 2.58) | 0.82 | 2.03 | 0.0 |
| 64λ@100GHz 18 GBd NRZ, independent lasers ±50 GHz, AWG/flat-top | 0.66 | 99.0 | 0.18 |
| 64λ@100GHz 18 GBd NRZ, independent lasers ±50 GHz, 1st-order ring | 99.0 | 99.0 | 0.515 |
| 64λ@100GHz 18 GBd NRZ, comb-locked ±5 GHz, AWG/flat-top | 0.17 | 0.39 | 0.0 |
| 64λ@100GHz 18 GBd NRZ, comb-locked ±5 GHz, 1st-order ring | 9.29 | 14.19 | 0.01 |
| 64λ@100GHz 25 GBd NRZ, independent lasers ±50 GHz, AWG/flat-top | 0.68 | 99.0 | 0.155 |
| 64λ@100GHz 25 GBd NRZ, independent lasers ±50 GHz, 1st-order ring | 99.0 | 99.0 | 0.59 |
| 64λ@100GHz 25 GBd NRZ, comb-locked ±5 GHz, AWG/flat-top | 0.26 | 0.53 | 0.0 |
| 64λ@100GHz 25 GBd NRZ, comb-locked ±5 GHz, 1st-order ring | 10.45 | 15.62 | 0.025 |
| 64λ@50GHz 25 GBd NRZ, independent lasers ±50 GHz, AWG/flat-top | 5.2 | 99.0 | 0.45 |
| 64λ@50GHz 25 GBd NRZ, independent lasers ±50 GHz, 1st-order ring | 99.0 | 99.0 | 0.82 |
| 64λ@50GHz 25 GBd NRZ, comb-locked ±5 GHz, AWG/flat-top | 1.01 | 2.17 | 0.0 |
| 64λ@50GHz 25 GBd NRZ, comb-locked ±5 GHz, 1st-order ring | 99.0 | 99.0 | 0.93 |
| 64λ@100GHz 25 GBd comb-locked AWG, UNLOCKED filter (20 K drift) | 0.94 | 3.06 | 0.0 |
## Does a better power supply make it better? Yes, up to a point
- **Gen-1 Middle and Value:** extra power doesn't help. They hit the tower heat limit at about 6 kW (Middle) and about 3.3 kW (Value).
- **Gen-1 Best** keeps gaining up to about 25 kW (719 TB/s at 20 kW, then 857 TB/s capped by tower heat).
- **Gen-2 Middle** maxes out at about 10 kW (883 TB/s).
- **Gen-2 Best** scales almost linearly: about 120 TB/s per extra kW. It gives 1,344 TB/s at 12 kW, 2,342 at 20 kW and 4,032 at 35 kW.

So the limit is the **rack's power and cooling**, not the chip. A better supply and liquid cooling let Best models run faster.

## Are they still usable now?
- **Gen-1 Value** uses only shipping-class parts. On paper it gives 83 TB/s (2.6× eight HBM4E) at 3.3 kW.
- **Gen-1 Middle** needs near-term parts (top-die microchannels).
- **Still unproven by anyone:** the prism split itself, the ≤5 fF latch and 16-high optical stacking. A bench demo is the next proof (01-GAP §3).

## 64-colour crosstalk result: PASS if comb-locked
- **Pass:** 64 colours at 100 GHz with **comb-locked lines and AWG/flat-top filters** have a penalty of p95 0.39 dB at 18 GBd and 0.53 dB at 25 GBd. That is better than the 2.5 dB assumed for 32 colours.
- **Still OK:** with filters not tracked (20 K drift), p95 is 3.06 dB.
- **Fail:** **independent lasers** (±50 GHz) close 15–18 % of eyes. **First-order ring filters** fail.
- **At 50 GHz spacing:** comb-locked AWG still passes (p95 1.84–2.17 dB).
- **Claim impact:** D4 must require locked lines plus flat-top demux.
- **Supply note:** one QD comb has shown 16–23 usable lines (2026 papers), so 64 colours need about 3–4 combs or a wider comb.

## Spec sheet (fits/sizes)
- The v2 SPEC-SHEET-FITS.md values still hold: 11 × 11 mm tower, 12 mm site pitch, shaft 0.5–1.0 mm, beam pitch 39 µm.
- **Height:** Value about 0.66 mm; Middle about 0.96 mm; Best with C3+ about 1.8 mm.
- **Package fit:** GPU + 12 around-towers ≈ 3,330 mm², which fits the 5.5× CoWoS-L (4,720 mm²).
- **v3 edge lane pitch:** 88–917 µm, all at or above the 69.4 µm rule. v3 Gen-2 Best uncapped has 53,760 bits per tower at about 105 µm pitch (64 colours, 2 rows).

# Closed-Loop Coal-Stack & Sub-Furnace Refinery Retrofit - Step 4 v3 Results (Master Row #451)

- v3 trigger: project approved "" , folding 3 final low-CapEx tweaks into #451.
- v1 and v2 files are kept unchanged (checksums re-verified by unit test 21; copies in v1-baseline/ and v2-baseline/).
- First-order physics, chemistry and economics pointers, not proof. Conservation of mass, heat, acid, carbon and ash enforced; no over-unity. Syldrun stays out of all commercial savings models . Trade secrets, sealed and nuclear items kept separate.
- Provenance: the 3 v3 tweaks (cenosphere skimming, activated-carbon compliance shield, lean starter pod) were included as an optional configuration and adopted by project with.
- Logging note: was appended verbatim. The text of and was not available to this run, so those two messages were not reconstructed; a note in records this.

## 1. The 3 v3 tweaks

1. v3-1 Floating cenosphere skimming from the top of the existing hydrocyclone/leach tank before geopolymer mixing. Recoverable cenospheres 0.5% / 1.2% / 2.0% of fresh fly ash; price $1,000 / $1,600 / $2,400 per t; skimmer + drying/bagging CapEx $2.0M / $1.5M / $1.0M at 500 MW. Skimmed mass is subtracted from ash solids going to blocks.
2. v3-2 Self-supplied activated-carbon Hg/heavy-metal injection plus wet oxidizing NOx/SO2 compliance shield. A 2% / 2.5% / 3% metered slip of the site coal-to-carbon output is used as PAC and subtracted from carbon sales. Avoided utility chemical spend $1.0M / $2.0M / $3.0M per yr at 500 MW, minus injection/oxidizer CapEx and OpEx. Tier C ash-only has no carbon line, so it buys PAC.
3. v3-3 Lean 5% containerized slip-stream starter pod (~25 MW_e): ash-only + fail-open damper + on-site SO2 acid + cenosphere skimmer + mixed REO + geopolymer blocks, no carbon line, no CO2 regenerator, no REO polishing. Same 0.7 scaling exponent + 15% container factor as the v2 pod.

## 2. v1 vs v2 vs v3 economics, 500 MW Full Hub (Worst / Mid / Best)

| Metric | v1 | v2 | v3 |
|---|---|---|---|
| Ash processed (t/yr) | 114,261 / 131,477 / 147,518 | 114,261 / 131,477 / 147,518 | 114,261 / 131,477 / 147,518 |
| Geopolymer blocks (M 20-kg/yr) | 8.17 / 9.20 / 10.10 | 7.94 / 8.64 / 9.06 | 7.90 / 8.55 / 8.89 |
| CapEx ($M) | 145.00 / 115.00 / 90.00 | 168.35 / 147.54 / 127.87 | 172.85 / 151.04 / 130.37 |
| OpEx ($M/yr) | 19.50 / 23.00 / 29.50 | 20.78 / 25.40 / 32.52 | 21.21 / 25.75 / 32.85 |
| Net cash flow ex-45Q ($M/yr) | 6.58 / 35.46 / 88.32 | 7.07 / 37.35 / 92.88 | 7.87 / 40.07 / 98.52 |
| Net cash flow incl-45Q ($M/yr) | n/a | 8.86 / 44.72 / 108.81 | 9.66 / 47.44 / 114.45 |
| Payback ex-45Q (yr) | 22.02 / 3.24 / 1.02 | 23.81 / 3.95 / 1.38 | 21.96 / 3.77 / 1.32 |
| Payback incl-45Q (yr) | n/a | 19.01 / 3.30 / 1.18 | 17.89 / 3.18 / 1.14 |

## 3. All scenarios side by side (Worst / Mid / Best)

| Scenario | Version | CapEx ($M) | Net ex-45Q ($M/yr) | Net incl-45Q ($M/yr) | Payback ex-45Q (yr) | Payback incl-45Q (yr) |
|---|---|---|---|---|---|---|
| 500 MW Full Hub | v1 | 145.00 / 115.00 / 90.00 | 6.58 / 35.46 / 88.32 | n/a | 22.02 / 3.24 / 1.02 | n/a |
| 500 MW Full Hub | v2 | 168.35 / 147.54 / 127.87 | 7.07 / 37.35 / 92.88 | 8.86 / 44.72 / 108.81 | 23.81 / 3.95 / 1.38 | 19.01 / 3.30 / 1.18 |
| 500 MW Full v3 Hub | v3 | 172.85 / 151.04 / 130.37 | 7.87 / 40.07 / 98.52 | 9.66 / 47.44 / 114.45 | 21.96 / 3.77 / 1.32 | 17.89 / 3.18 / 1.14 |
| 500 MW Tier C Ash-Only | v1 | 65.00 / 50.00 / 38.00 | 7.39 / 22.87 / 46.88 | n/a | 8.80 / 2.19 / 0.81 | n/a |
| 500 MW Tier C Ash-Only + ZLD + Polishing | v2 | 88.35 / 82.54 / 75.87 | 7.87 / 24.76 / 51.45 | 9.66 / 32.13 / 67.38 | 11.22 / 3.33 / 1.47 | 9.15 / 2.57 / 1.13 |
| 500 MW Tier C Ash-Only + Cenospheres + ZLD + Polishing | v3 | 92.85 / 86.04 / 78.37 | 8.64 / 27.66 / 58.12 | 10.43 / 35.03 / 74.05 | 10.75 / 3.11 / 1.35 | 8.91 / 2.46 / 1.06 |
| 5% 25 MW_e Starter Pod (full-featured) | v2 | 23.07 / 19.24 / 15.96 | 0.35 / 1.86 / 4.64 | 0.44 / 2.23 / 5.44 | 65.89 / 10.32 / 3.44 | 52.50 / 8.62 / 2.93 |
| Lean 5% 25 MW_e Starter Pod | v3 | 11.06 / 8.87 / 7.13 | 0.42 / 1.37 / 2.93 | 0.42 / 1.37 / 2.93 | 26.23 / 6.49 / 2.43 | 26.23 / 6.49 / 2.43 |
| 500 MW + 100 kt/yr Legacy Pond (#383) | v1 (mid) | 127.00 | 57.69 | n/a | 2.20 | n/a |
| 500 MW + 100 kt/yr Legacy Pond (#383) | v2 (mid) | 157.04 | 61.47 | 67.63 | 2.55 | 2.32 |
| 500 MW + 100 kt/yr Legacy Pond (#383) | v3 (mid) | 160.54 | 64.20 | 70.36 | 2.50 | 2.28 |
| 1,000 MW Full Hub | v1 (mid) | 200.23 | 70.92 | n/a | 2.82 | n/a |
| 1,000 MW Full Hub | v2 (mid) | 258.75 | 74.71 | 89.44 | 3.46 | 2.89 |
| 1,000 MW Full v3 Hub | v3 (mid) | 264.44 | 80.17 | 94.91 | 3.30 | 2.79 |

## 4. v3-1 Cenospheres and v3-2 compliance shield (500 MW Full v3, Worst / Mid / Best)

| Item | Worst | Mid | Best |
|---|---:|---:|---:|
| Fresh fly ash (t/yr) | 85,696 | 98,607 | 110,638 |
| Cenospheres skimmed (t/yr) | 428 | 1,183 | 2,213 |
| Cenosphere revenue ($M/yr) | 0.43 | 1.89 | 5.31 |
| Geopolymer revenue given up by skimming ($M/yr) | 0.06 | 0.25 | 0.66 |
| Coal-to-carbon output (t/yr) | 5,999 | 12,550 | 21,513 |
| Activated-carbon share made (t/yr) | 1,800 | 4,392 | 8,605 |
| Internal PAC slip (t/yr) | 120 | 314 | 645 |
| Carbon sold after slip (t/yr) | 5,879 | 12,236 | 20,868 |
| Forgone carbon sales ($M/yr) | 0.14 | 0.56 | 1.68 |
| Avoided compliance chemical spend ($M/yr) | 1.00 | 2.00 | 3.00 |
| Shield net benefit ($M/yr) | 0.46 | 1.14 | 1.07 |
| Shield CapEx ($M) | 2.50 | 2.00 | 1.50 |
| Tier C ash-only purchased PAC (t/yr) | 120 | 314 | 645 |
| Tier C ash-only purchased PAC cost ($M/yr) | 0.18 | 0.38 | 0.65 |

Honest notes: cenospheres are usually well under a few percent of fly ash, and recovery depends on wet lagoons vs dry handling; pond-ash cenospheres are not credited. The compliance savings are avoided-spend assumptions, not quotes. Spent PAC is captured with the fly ash downstream and ends up in the ash stream; its small mass is not credited as a product.

## 5. Lean 5% starter pod vs v2 full-featured pod (Worst / Mid / Best)

| Pod metric | v2 full pod | v3 lean pod |
|---|---|---|
| CapEx ($M) | 23.07 / 19.24 / 15.96 | 11.06 / 8.87 / 7.13 |
| OpEx ($M/yr) | 1.04 / 1.27 / 1.63 | 0.61 / 0.68 / 0.78 |
| Net ex-45Q ($M/yr) | 0.35 / 1.86 / 4.64 | 0.42 / 1.37 / 2.93 |
| Payback ex-45Q (yr) | 65.89 / 10.32 / 3.44 | 26.23 / 6.49 / 2.43 |
| Ash processed (t/yr) | 5,713 / 6,574 / 7,376 | 5,713 / 6,574 / 7,376 |
| Net incl-45Q ($M/yr) | 0.44 / 2.23 / 5.44 | 0.42 / 1.37 / 2.93 (no CO2 capture, so no 45Q) |
| Cenospheres (t/yr) | n/a | 21 / 59 / 111 |
| Mixed REO (kg/yr) | 943 / 2,130 / 4,075 | 943 / 2,130 / 4,075 |

The lean pod roughly halves CapEx, but it also drops the carbon-line revenue, so its mid net cash flow ($1.37M/yr) is below the v2 pod ($1.86M/yr ex-45Q). Its mid payback (6.49 yr) is better than the v2 pod (10.32 yr ex-45Q).

## 6. Updated Step 4 combine and NO-MISSES counts

| Count | v1 run | v3 run |
|---|---:|---:|
| Items combined | 3,108 | 3,111 |
| Directed two-way pairs (0 skipped) | 9,656,556 | 9,675,210 |
| Master rows (unique) | 445 | 445 |
| entries checked | 7,505 | 7,508 |
| Ideas / instructions found | 7,231 | 7,233 |
| Chat-only entries | 274 | 275 |
| Bottom-2% pairs cycled back | 605,174 | 606,619 |
| Hub-fair top10_concentration | 0.1346 | 0.1345 |
| Max hub share of top-10 lists | 24.42% | 24.40% |
| Hubs above 40% | 0 | 0 |

Top numbered master-row partners for #451 in v3: #317 (1.798), #152 (1.752), #153 (1.75), #395 (1.733), #167 (1.729), #396 (1.727), #394 (1.714), #163 (1.713), #191 (1.713), #321 (1.69).

New synergies: the scorer is tag-based, so the three new v3 knobs did not surface a new physical synergy on their own; their top partners were unrelated tag overlaps (for example GPU/latch items for cenospheres and hull items for the lean pod). The real links are by design: cenosphere skimming sits in the existing hydrocyclone/leach sorting stage, the PAC slip comes from the coal-to-carbon line, and the lean pod uses #152/#153 container packaging. #152/#153 remain among the top partners for #451.

## 7. Updated tier options

### Tier C - Commercial
- C1: Stack side-stream + fail-open damper + ash-only pod with on-site acid leach, ZLD, starter REO polishing, cenosphere skimmer, and purchased-PAC compliance shield (optional add-on).
- C2: Lean 5% containerized starter pod (~25 MW_e) with cenosphere skimmer and fail-open damper.
- C3: Brownfield substation grid-buffer pack (#3 Wellspring, #353, #379, #384).

### Tier M - Middle / rugged industrial
- M1: Full 4-angle v3 hub with cenosphere skimming and self-supplied activated-carbon compliance shield.
- M2: M1 plus 100 kt/yr legacy pond remediation (#383 Flash-Joule, off-peak).
- M3: Surplus-acid route switched to ammonium-sulfate fertilizer where markets beat gypsum (alternate, not additive).

### Tier P - Private / top-end best
- P1: Full modular compute/power campus co-location in site-cast geopolymer panels.
- P2: Oxy-fuel / syngas upgrade with concentrated CO2 stream.
- P3: Future Syldrun control-layer hook, excluded from commercial outreach .

## 8. Unit tests

test_sim_coal_stack_v3.py: 21 of 21 test methods PASS (15 carried forward from v2, re-applied to v3 outputs, plus 6 new: cenosphere mass subtracted from geopolymer solids, internal PAC subtracted from carbon sales, Tier C ash-only buys PAC, lean pod excludes carbon/CO2/polishing, carbon balance, v1/v2 files unchanged).

Next per the filing order: prior-patent search, then prior-art screen, then drawings, then claims. Nothing filed, sent, paid or published.

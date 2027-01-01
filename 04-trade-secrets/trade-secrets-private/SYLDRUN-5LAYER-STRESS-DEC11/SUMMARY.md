CONFIDENTIAL - TRADE SECRET OF the project

# SUMMARY - SYLDRUN 5-LAYER STRESS TEST AND TRUST-ROOT INDEPENDENCE AUDIT (DEC 11)

PRIVATE. Sole inventor the project. Never into any packet, safe summary or public file. No claim text. Not legal advice; counsel confirms. Nothing filed, signed, paid, sent or posted. Written (America/Los_Angeles), asked in /. Labels: [PUBLISHED] source figure as printed, [DERIVED] math on published figures, [MODELED] generic model output, [ASSUMED] placeholder input. Every score here is a [MODELED] pointer, never a measured catch rate. Syldrun has never been red-teamed. Code: sims/syldrun_5layer_stress.py; every number is in sims/SYLDRUN_5LAYER_STRESS.json.

## What was run
the 5 new Syldrun layers (L1 VERIFY, L2 CLOUDTEMP, L3 CUSTODY, L4 LIVINGLOGS, L5 SPECOPS) plus the chaos architecture, added to the 9 earlier layers and tested against 5 real attack classes with three combining models (independent, beta-factor, Gaussian copula 200000 draws seed 41), at rho 0 / 0.05 / 0.10 / 0.30 and a structured shared-pair matrix. Files: TRUST-ROOT-INDEPENDENCE.md, STRESS-TEST-RESULTS.md, TRADEOFFS-AND-OPEN-NOTES.md, sims/.

## Headline numbers (mid detect 0.5 [ASSUMED]; all residuals [MODELED] pointers)
| Class | Baseline -> after, rho 0.05 copula | rho 0.10 copula | rho 0.30 copula | Gain at 0.05 / 0.30 (copula) |
|---|---|---|---|---|
| K1 insider / stolen creds | 0.042695 -> 0.009475 | 0.057975 -> 0.018295 | 0.12413 -> 0.0717 | 4.50607x / 1.73124x |
| K2 split-step dwell | 0.12466 -> 0.030365 | 0.149775 -> 0.04702 | 0.247625 -> 0.1293 | 4.10538x / 1.91512x |
| K3 supply chain / sleeper | 0.201035 -> 0.05586 | 0.224805 -> 0.07625 | 0.313385 -> 0.16311 | 3.59891x / 1.92131x |
| K4 side channel / 1-bit | 0.08592 -> 0.021045 | 0.10716 -> 0.034845 | 0.192585 -> 0.10651 | 4.08268x / 1.80814x |
| K5 sub-22 s hand-off | 0.156795 -> 0.03682 | 0.18124 -> 0.054865 | 0.27491 -> 0.137895 | 4.25842x / 1.99362x |

- Most improved: K1 insider / stolen credentials (8.428x if fully independent; 4.50607x at rho 0.05), then K5 and K2.
- Still weakest after: K3 supply chain / day-one sleeper (0.05586 at rho 0.05).
- Harsh beta-factor caution: K1 gains only 1.87626x at rho 0.05, because its common-shock floor (rho x 0.5) was already set by baseline layers; only lower rho moves it.
- Learning-loop worst-case ceiling: from 0.7 to 1.0 in every class with middle or strong layers; lowest row 0.898032 (K3, weak layers, rho 0.30).
- K5 race: 5 min human response lets the hand-off win 0.999921 of the time; 5 s bots 0.145752 (6.86043x better); 1 s bots 0.0310155. Jail instead of shutoff: 0.01 of service lost per forced trigger at 1 of 100 sessions vs 1.0 for a global shutoff.
- K4: chaos jitter at flip chance 0.3 shrinks a 1 bit/s, 14-day leak from 151,200 to 17948.8 bytes [DERIVED/MODELED]; it never reaches zero alone.

## Shared-dependency cautions (keep apart)
1. Same phone for 2FA and the out-of-band confirmation device (L1 x L3).
2. Cloud temp and the jail on the same host / hypervisor / tenant (L2 x L5).
3. Spec ops bots firing only from the L4 feed (L4 x L5).
4. Rolling memory and living logs on the same store and clock (L2 x L4).
5. One entropy source feeding chaos in every layer.
6. Jail release relying on the same identity the attacker holds (L1 x L5).
Leaving the flagged pairs at rho 0.30 inside an otherwise 0.05 build costs 1.2867x to 1.46828x more residual.

## Top practical trade-offs
- 1-bit lockdown at 1 Gbit/s: 86.4 false lockdowns per day at a 1e-12 per-bit false-alarm chance; about 1e-15 is needed for under one a day at 10 Gbit/s.
- 2-way verify on everything: 16.6667 min/day at 200 actions x 5 s; 166.667 min/day at 1000 x 10 s.
- 1-bit log storage: 86.4 TB/day at 1 Gbit/s with 8 tag bits per bit.
- Day-one bootstrap of the first confirmation device stays open.
- Real detect chances, real rho and sensor floors need red-team and hardware prototype tests.

No claim text. Nothing filed, sent or posted. Public folders, the master words file and earlier private folders untouched (see LEAK-CHECK.txt).

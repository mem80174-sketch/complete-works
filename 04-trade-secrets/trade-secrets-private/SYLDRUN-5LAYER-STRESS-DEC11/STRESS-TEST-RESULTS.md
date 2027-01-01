CONFIDENTIAL - TRADE SECRET OF the project

# SYLDRUN 5-CLASS STRESS TEST - BEFORE vs AFTER the 5 NEW LAYERS

PRIVATE. Sole inventor the project. Never into any packet, safe summary or public file. No claim text. Not legal advice; counsel confirms. Nothing filed, signed, paid, sent or posted. Written (America/Los_Angeles), asked in /. Labels: [PUBLISHED] source figure as printed, [DERIVED] math on published figures, [MODELED] generic model output, [ASSUMED] placeholder input. Every score here is a [MODELED] pointer, never a measured catch rate. Syldrun has never been red-teamed. Code: sims/syldrun_5layer_stress.py; every number is in sims/SYLDRUN_5LAYER_STRESS.json.

## Model (same family as PRIVATE-DEEP-DEC10 and PRIVATE-NARROWING-SIMS-DEC10)
- Baseline: the 9 earlier layers (marking, one-way gates, decoys, quarantine, owner-only kill, tamper-evident record, #327 baits, #302 learning observer, SYL-SEC shadow cloud) with the same [ASSUMED] coverage weights. K1 to K4 use the earlier rows C5, C2, C3, C4 unchanged (so the rho 0 baselines match the earlier files exactly: 0.0296631 / 0.100113 / 0.177979 / 0.0667419). K5 is a new [ASSUMED] row (owner-only kill weight 0, because it is human speed and is itself a lever; record weight 0, because it acts after the fact).
- After: baseline + L1 VERIFY, L2 CLOUDTEMP, L3 CUSTODY, L4 LIVINGLOGS, L5 SPECOPS + CHAOS, each with [ASSUMED] weights per class (1 applies, 0.5 partial, 0 none; table in the JSON under _inputs). Detect chance per layer [ASSUMED] 0.3 / 0.5 / 0.7.
- Three ways to combine layers: independent product (exact); beta-factor common-shock (harsh: with chance rho every layer fails together); Gaussian copula Monte Carlo, 200000 draws, seed 41 (softer; standard errors in the JSON, about 0.0001 to 0.001).
- rho 0.05 to 0.10 = real physical and operational separation; rho 0.30 = poorly separated.

## Published bars per class [PUBLISHED]
| Class | Bar |
|---|---|
| K1 insider / stolen admin credentials | credential abuse 22% of initial vectors (Verizon DBIR 2025, 12,195 confirmed breaches); malicious insider average 4.92 million USD (IBM Cost of a Data Breach 2025) |
| K2 split-step multi-day dwell | 14-day global median dwell, 122-day espionage median (Mandiant M-Trends 2026) |
| K3 supply chain / firmware / sleeper | third-party vendor and supply chain compromise 4.91 million USD (IBM 2025); third-party involvement 30% (DBIR 2025) |
| K4 timing / resource / 1-bit side channel | TCSEC: below 1 bit/s acceptable, audit above 0.1 bit/s; 1 bit/s x 14 days = 151,200 bytes [DERIVED] |
| K5 sub-22 s hand-off + DoS hijack | 22 s median access-to-hand-off in 2025, more than 8 hours in 2022 (M-Trends 2026) |

## Main table: residual miss at mid detect 0.5 [MODELED], baseline -> after (beta / copula)
| Class | eff layers before -> after | rho 0.00 indep (exact) | rho 0.05 beta / copula | rho 0.10 beta / copula | rho 0.30 beta / copula |
|---|---|---|---|---|---|
| K1 insider / stolen admin credentials | 5.5 -> 9 | 0.0296631 -> 0.00351959 | 0.0531799 / 0.042695 -> 0.0283436 / 0.009475 | 0.0766968 / 0.057975 -> 0.0531676 / 0.018295 | 0.170764 / 0.12413 -> 0.152464 / 0.0717 |
| K2 split-step allowed-looking multi-day dwell | 4 -> 7 | 0.100113 -> 0.0158382 | 0.132607 / 0.12466 -> 0.0400463 / 0.030365 | 0.165102 / 0.149775 -> 0.0642544 / 0.04702 | 0.295079 / 0.247625 -> 0.161087 / 0.1293 |
| K3 supply-chain / firmware / day-one sleeper chip | 3 -> 5.5 | 0.177979 -> 0.0375423 | 0.20658 / 0.201035 -> 0.0606652 / 0.05586 | 0.235181 / 0.224805 -> 0.0837881 / 0.07625 | 0.349585 / 0.313385 -> 0.17628 / 0.16311 |
| K4 timing / resource / 1-bit side-channel exfiltration | 4.5 -> 7.5 | 0.0667419 -> 0.0105588 | 0.0884048 / 0.08592 -> 0.0350308 / 0.021045 | 0.110068 / 0.10716 -> 0.0595029 / 0.034845 | 0.196719 / 0.192585 -> 0.157391 / 0.10651 |
| K5 sub-22 s hand-off + attacker-triggered DoS shutoff hijack | 3.5 -> 6.5 | 0.133484 -> 0.0211176 | 0.16431 / 0.156795 -> 0.0450617 / 0.03682 | 0.195135 / 0.18124 -> 0.0690058 / 0.054865 | 0.318439 / 0.27491 -> 0.164782 / 0.137895 |

## Improvement factor, baseline / after (beta / copula) [MODELED]
| Class | rho 0.00 | rho 0.05 | rho 0.10 | rho 0.30 |
|---|---|---|---|---|
| K1 insider / stolen admin credentials | 8.428 / 8.59475 | 1.87626 / 4.50607 | 1.44255 / 3.1689 | 1.12003 / 1.73124 |
| K2 split-step allowed-looking multi-day dwell | 6.32098 / 6.15318 | 3.31134 / 4.10538 | 2.5695 / 3.18535 | 1.8318 / 1.91512 |
| K3 supply-chain / firmware / day-one sleeper chip | 4.74076 / 4.72032 | 3.40525 / 3.59891 | 2.80685 / 2.94826 | 1.98312 / 1.92131 |
| K4 timing / resource / 1-bit side-channel exfiltration | 6.32097 / 6.33719 | 2.52363 / 4.08268 | 1.84979 / 3.07533 | 1.24987 / 1.80814 |
| K5 sub-22 s hand-off + attacker-triggered DoS shutoff hijack | 6.32098 / 6.31798 | 3.64633 / 4.25842 | 2.82781 / 3.30338 | 1.93249 / 1.99362 |

Reading:
- With truly independent layers (rho 0), K1 insider / stolen credentials improves most (8.428x exact), because L1 is a full-coverage layer aimed straight at it and four other new layers also bite.
- At real-world separation (rho 0.05 to 0.10, copula) all five classes improve about 2.94826x to 4.50607x. K1 still leads under the copula (4.50607x at 0.05), K5 sub-22 s hand-off and K2 multi-day dwell follow (4.25842x / 4.10538x at 0.05).
- Under the harsh beta-factor model, K1 improves least (1.87626x at 0.05, 1.12003x at 0.30). Reason: the baseline already had full-coverage layers on K1 (decoys, record, baits), so the common-shock floor rho x 0.5 does not move. New layers cannot lower that floor; only lower rho can. K3 is the opposite: the baseline had no full layer on it (floor rho x 0.75), L3 adds one (floor rho x 0.5), so K3 holds 3.40525x at 0.05 and 1.98312x at 0.30.
- K3 supply chain / sleeper stays the weakest class after the new layers in every row (0.05586 copula at rho 0.05, 0.16311 at 0.30): only L3 fully applies to it.
- Poor separation (rho 0.30) wipes out most of the gain: every class falls to 1.12003x to 1.99362x.

## Low and high detect chance [MODELED]
| Class | detect | baseline indep | after indep | baseline copula 0.05 / 0.10 / 0.30 | after copula 0.05 / 0.10 / 0.30 | after structured |
|---|---|---|---|---|---|---|
| K1 | low | 0.152191 | 0.0472695 | 0.17833 / 0.203695 / 0.29944 | 0.07224 / 0.098605 / 0.205905 | 0.08844 |
| K1 | high | 0.00313278 | 0.000109048 | 0.00617 / 0.010675 / 0.039135 | 0.00058 / 0.00201 / 0.018775 | 0.001195 |
| K2 | low | 0.272491 | 0.0995692 | 0.300035 / 0.326545 / 0.425405 | 0.132405 / 0.16343 / 0.28417 | 0.16144 |
| K2 | high | 0.0318645 | 0.0017064 | 0.04695 / 0.06328 / 0.139065 | 0.00544 / 0.01149 / 0.05314 | 0.010315 |
| K3 | low | 0.37715 | 0.162132 | 0.39928 / 0.420165 / 0.49645 | 0.19414 / 0.224345 / 0.33398 | 0.219685 |
| K3 | high | 0.0754189 | 0.00621357 | 0.09414 / 0.11327 / 0.19084 | 0.01305 / 0.021625 / 0.070775 | 0.01941 |
| K4 | low | 0.224404 | 0.0819982 | 0.251335 / 0.27759 / 0.376025 | 0.11193 / 0.141585 / 0.25729 | 0.135675 |
| K4 | high | 0.0147067 | 0.00078757 | 0.022915 / 0.03388 / 0.08731 | 0.002735 / 0.006335 / 0.036675 | 0.00524 |
| K5 | low | 0.320577 | 0.11714 | 0.344355 / 0.367725 / 0.45702 | 0.15015 / 0.180665 / 0.29798 | 0.18027 |
| K5 | high | 0.0490223 | 0.00262523 | 0.06534 / 0.08333 / 0.16129 | 0.00698 / 0.013685 / 0.05797 | 0.01321 |

## What the chaos layer adds on its own (mid detect) [MODELED]
| Class | no chaos indep / copula 0.05 / 0.10 | with chaos indep / copula 0.05 / 0.10 |
|---|---|---|
| K1 | 0.00469279 / 0.01148 / 0.02095 | 0.00351959 / 0.009475 / 0.018295 |
| K2 | 0.0211176 / 0.03697 / 0.05482 | 0.0158382 / 0.030365 / 0.04702 |
| K3 | 0.0500565 / 0.069605 / 0.09063 | 0.0375423 / 0.05586 / 0.07625 |
| K4 | 0.0140784 / 0.02582 / 0.040645 | 0.0105588 / 0.021045 / 0.034845 |
| K5 | 0.0281568 / 0.04518 / 0.06413 | 0.0211176 / 0.03682 / 0.054865 |
6.86043 5.82489 32.2394


Chaos is modeled here only as one extra partial layer (weight 0.5 everywhere). Its bigger value is as a de-correlator, which this table does not credit; its biggest risk is being one shared entropy source across all layers (see TRUST-ROOT-INDEPENDENCE.md).

## Learning-loop worst-case ceiling [MODELED]
Baseline (PRIVATE-DEEP-DEC10, 24-pass 0.699948, 100-pass analytic ceiling 0.7). Adding the new layers as k_eff = sum of new-layer weights x (1 - rho) [ASSUMED discount], floor = 0.8 x r^k_eff:
- Middle (r 0.70) and strong (r 0.50) layers: worst-case ceiling 1.0 in every class at every rho tested (0 to 0.30).
- Weak layers (r 0.85): K1 1.0 / 1.0 / 1.0 / 0.962762 at rho 0 / 0.05 / 0.10 / 0.30; K2, K4, K5 1.0 / 0.996576 / 0.984153 / 0.931318; K3 0.96711 / 0.956174 / 0.945013 / 0.898032.
- So under this generic loop, the 0.7 ceiling lifts in every case tested; K3 with weak, poorly separated layers is the only row below 0.9 (0.898032).

## Class-specific side models

### K5: race against the 22 s hand-off [MODELED; exponential shape ASSUMED, 22 s median PUBLISHED]
Chance the hand-off finishes before containment:
| Responder | Containment time [ASSUMED] | Chance hand-off wins |
|---|---|---|
| Human owner | 1 / 5 / 15 / 60 min | 0.848989 / 0.999921 / 1.0 / 1.0 |
| Spec ops bots | 1 / 2 / 5 / 10 / 22 s | 0.0310155 / 0.0610691 / 0.145752 / 0.27026 / 0.5 |
A 5 s bot intercept vs a 5 min human cuts the hand-off win chance 6.86043x (0.999921 -> 0.145752); a 1 s intercept cuts it 32.2394x.

DoS hijack exposure, share of live service lost per attacker-forced trigger [MODELED, session counts ASSUMED]: global shutoff 1.0; the jail design 1 of 100 sessions 0.01, 1 of 1000 sessions 0.001, 10 of 1000 sessions 0.01; but 10 of 10 sessions 1.0 (a small system, or a flood that jails everything, behaves like a shutoff again).

### K4: chaos timing as channel noise [DERIVED / MODELED]
Shannon capacity of a bit-flip channel, chaos jitter as flip chance p [ASSUMED], at TCSEC 1 bit/s [PUBLISHED]:
| p | capacity fraction | bytes in 14 days | bytes in 122 days |
|---|---|---|---|
| 0.00 | 1.0 | 151200 | 1317600 |
| 0.10 | 0.531004 | 80287.9 | 699651 |
| 0.20 | 0.278072 | 42044.5 | 366388 |
| 0.30 | 0.118709 | 17948.8 | 156411 |
| 0.40 | 0.0290494 | 4392.27 | 38275.5 |
| 0.45 | 0.00722555 | 1092.5 | 9520.38 |
| 0.49 | 0.000288558 | 43.63 | 380.204 |
Chaos alone never reaches zero; it shrinks the channel. The 1-bit sorter then shortens the leak window. Mean bytes leaked at 1 bit/s if the sorter catches it each day with chance d [ASSUMED]: d 0.1 -> 108000 (no chaos) / 12820.6 (p 0.3); d 0.5 -> 21600 / 2564.12; d 0.9 -> 12000 / 1424.51.

### K2: random surprise checks vs dwell [DERIVED, cadence ASSUMED]
Chance at least one surprise check lands inside the window: every 2 years -> 0.0189954 (14 days), 0.153905 (122 days), 0.416293 (393 days); every 1 year -> 0.0376299 / 0.284123 / 0.659286. So for the 14-day median dwell the daily comparison checks and rolling memory carry the load (14 checks inside the window); the "every few years" surprise checks mostly bite on long espionage-style dwell.

### K3: tamper surviving the build chain [MODELED, all inputs ASSUMED]
Inputs: share of compromised staff c, checker catch 0.9, coordination chance k (1.0 known / repeat crews, 0.1 blind fresh crews), covert-watcher catch 0 or 0.5.
| c | steps | known crews, no covert | blind fresh, no covert | known, covert 0.5 | blind fresh, covert 0.5 |
|---|---|---|---|---|---|
| 0.01 | 20 | 0.0215757 | 0.0198111 | 0.0108437 | 0.00995264 |
| 0.01 | 50 | 0.0530696 | 0.0487944 | 0.0268893 | 0.0246962 |
| 0.05 | 20 | 0.135434 | 0.0953895 | 0.0700568 | 0.0488301 |
| 0.05 | 50 | 0.304984 | 0.221687 | 0.166048 | 0.117641 |
Reading: blind fresh crews matter most when the compromised share is higher (0.304984 -> 0.221687 at c 0.05, 50 steps); at c 0.01 the leftover is mostly one bad builder slipping past one checker, so checker skill and the covert watchers carry more of the load there. More build steps add exposure.

## Honest limits
All weights, detect chances, response times and staff shares are [ASSUMED]. These are pointers that rank where independence pays, not catch rates. Nothing here says Syldrun would have stopped any named real breach.

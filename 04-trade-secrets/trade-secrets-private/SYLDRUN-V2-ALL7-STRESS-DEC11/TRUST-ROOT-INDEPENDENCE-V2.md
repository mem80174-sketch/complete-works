CONFIDENTIAL - TRADE SECRET OF the project

# SYLDRUN TRUST-ROOT INDEPENDENCE MATRIX V2 - ALL 7 FIXES + ADDITIONS

PRIVATE. Sole inventor the project. Never into any packet, safe summary or public file. No claim text. Not legal advice; counsel confirms. Nothing filed, signed, paid, sent or posted. Written (America/Los_Angeles), asked in. Labels: [PUBLISHED] source figure as printed, [DERIVED] math on published figures, [MODELED] generic model output, [ASSUMED] placeholder input. Every score here is a [MODELED] pointer, never a measured catch rate. Syldrun has never been red-teamed and no hardware bench test has been run. Code: sims/syldrun_v2_all7_stress.py; every number is in sims/SYLDRUN_V2_ALL7_STRESS.json.

Designs are 100% the, from SYLDRUN-EXTRA-LAYERS-project-ANSWERS-DEC10.md (read-only). This file maps what each pair trusts and how V2 separates it. rho values are [ASSUMED] model bands: 0.05 to 0.10 well separated, 0.30 poorly separated.

## 1. The 15-pair matrix

| # | Pair | V1 shared weak point | V2 separation (the answer) | V1 rho | V2 rho band [ASSUMED] |
|---|---|---|---|---|---|
| 1 | L1 x L3 | same phone for 2FA and the out-of-band confirmation device | strictly separate phones for 2FA codes vs confirmation device; extra screen-lock passkey + email from a third device ; first device from the 3-lockbox bootstrap | 0.30 | 0.05 (0.02 to 0.10) |
| 2 | L2 x L5 | cloud temp and jail on same host / hypervisor / tenant | separate hosts, hypervisors and cloud accounts, both with endless cores  | 0.30 | 0.05 (0.02 to 0.10) |
| 3 | L4 x L5 | spec ops triggered only by L4 feed | dedicated Police / FBI / Spec Ops security brain + observer triads, so L5 has its own sensing  | 0.30 | 0.05 (0.02 to 0.10) |
| 4 | L2 x L4 | rolling memory and living logs same store and clock | Cloud Temp keeps its own living logs; real Syldrun logs locked in the vault room; separate independent clocks (2:09 /) | 0.30 | 0.05 (0.02 to 0.10) |
| 5 | L3 x L4 | sensors bought through the supply chain they watch | sensors through their own custody chain; burn-in clone in RF-shielded, separate-power facility (12:41 to) | 0.30 | 0.05 (0.02 to 0.10) |
| 6 | L1 x L5 | jail release via the same identity checks | release card: 3 separate devices + 3 separate ways, clean jail / 1-bit / living log evidence, 7 to 30 day review, single-use in-person card, rotating challenge-response code (2:21 /) | 0.30 | 0.05 (0.02 to 0.10) |
| 7 | CHAOS x L1 | one shared entropy source | one chaos source per source with its own mini-brain and one-way observer (2:21 /) | 0.30 | 0.05 (0.02 to 0.10) |
| 8 | CHAOS x L2 | one shared entropy source | same per-source chaos | 0.30 | 0.05 (0.02 to 0.10) |
| 9 | CHAOS x L3 | one shared entropy source (crew draws) | same per-source chaos; crew draws offline | 0.30 | 0.05 (0.02 to 0.10) |
| 10 | CHAOS x L4 | one shared entropy source (timing jitter) | same per-source chaos | 0.30 | 0.05 (0.02 to 0.10) |
| 11 | CHAOS x L5 | one shared entropy source | same per-source chaos | 0.30 | 0.05 (0.02 to 0.10) |
| 12 | SHADOW x L2 | shadow cloud and cloud temp same provider | different providers / accounts | 0.30 | 0.05 (0.02 to 0.10) |
| 13 | QUAR x L5 | old quarantine and jail same sandbox engine | different sandbox engines / isolation methods | 0.30 | 0.05 (0.02 to 0.10) |
| 14 | RECORD x L4 | record and living logs same storage | separate storage and write keys; logs locked in vault room | 0.30 | 0.05 (0.02 to 0.10) |
| 15 | KILL x L1 | owner kill and tier-top verification same device | kill path on its own device and channel | 0.30 | 0.05 (0.02 to 0.10) |

Pairs L1 x L2, L1 x L4, L2 x L3 and L3 x L5 were already at background 0.05 in V1 and stay there in V2.

Weak point mapping: WP1 = row 1, WP2 = row 2, WP3 = row 3, WP4 = row 4, WP5 = rows 7 to 11, WP6 = row 6.

## 2. Additions beyond the 6 weak points
| Item | the design | Effect in model |
|---|---|---|
| 1-year Cloud Temp probation | all new software, apps, updates and incoming items spend 365 days in Cloud Temp  | stage model PROBATION-* |
| Sacrificial burn-in clone | full Syldrun clone in RF-shielded backroom vault, scaled to its own underground facility (12:41 AM to) | stage model PROBATION-*; supports L3 x L4 separation |
| Bonus #7 day-one bootstrap | 3 independent lockbox builds, US-made from vetted US sources, bit-for-bit match; independent read-only hash tester checked by 2 to 3 people; offline video, M-of-N witnesses, shadow watcher, multiple seal types and seal checks (2:21 /) | stage model BOOTSTRAP-3-LOCKBOX; roots L3 |
| Security triad | Police / FBI / Spec Ops brains, observers strictly one-way | separation of L4 x L5 and chaos pairs |
| Crypto-agility | day-one swappable NIST ML-KEM / ML-DSA + AES-256; future QRNG and QKD slots (3:00 /) | not scored; keeps a future algorithm break from forcing a vault rebuild |

## 3. Common-mode items
Shared power, shared time source, shared update pipeline, shared staff, shared entropy. V2 answers time (separate clocks), entropy (per-source chaos) and staff (blind rotating crews, shadow watchers). Shared power for the burn-in clone is answered by a separate power feed; the update pipeline separation for all layer software is still a decision to record.

## 4. Model result [MODELED]
Mid detect 0.5 [ASSUMED], copula residual miss, V1 structured -> V2 at rho 0.05: K1 0.013805 -> 0.009475 (1.45699x), K2 0.044365 -> 0.030365 (1.46106x), K3 0.071875 -> 0.05586 (1.2867x), K4 0.0309 -> 0.021045 (1.46828x), K5 0.053365 -> 0.03682 (1.44935x). At V2 rho 0.10 the ratios fall below 1 (0.754578x to 0.997814x). Real rho is unmeasured until hardware and red-team testing.

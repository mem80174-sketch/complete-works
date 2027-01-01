CONFIDENTIAL - TRADE SECRET OF the project

# SUMMARY - SYLDRUN V2 ALL-7 STRESS RE-RUN (DEC 11)

PRIVATE. Sole inventor the project. Never into any packet, safe summary or public file. No claim text. Not legal advice; counsel confirms. Nothing filed, signed, paid, sent or posted. Written (America/Los_Angeles), asked in. Labels: [PUBLISHED] source figure as printed, [DERIVED] math on published figures, [MODELED] generic model output, [ASSUMED] placeholder input. Every score here is a [MODELED] pointer, never a measured catch rate. Syldrun has never been red-teamed and no hardware bench test has been run. Code: sims/syldrun_v2_all7_stress.py; every number is in sims/SYLDRUN_V2_ALL7_STRESS.json.

## What was run
V1 = the 5 new layers + chaos with the 15 flagged shared pairs left at rho 0.30 (background 0.05), as in SYLDRUN-5LAYER-STRESS-DEC11 (read-only). V2 = the same layers and same [ASSUMED] weights, with all 7 of the fixes and additions folded in: the 6 shared weak points separated (L1xL3 separate phones, L2xL5 separate hosts / hypervisors / accounts with endless cores, L4xL5 security brain triads, L2xL4 separate logs and separate clocks, one chaos source per source with observer, L1xL5 jail release card), plus baseline-to-new pairs, brought to rho 0.05 (sensitivity 0.02 / 0.10). The 1-year Cloud Temp probation with sacrificial burn-in clone, the 7 to 30 day jail release, and the 3-lockbox bootstrap are modeled as separate stage models below. The copula gives V2 no extra detection credit for those stages, so the copula gain is separation only. Same Gaussian copula (200000 draws, seed 41, same draws) and same beta-factor model as V1. The script recomputes the stored V1 numbers and they match exactly (V1 reproduction check: all_match = true).

## Apples-to-apples V1 vs V2 (residual miss, mid detect 0.5 [ASSUMED], copula) [MODELED]
| Class | Baseline 9 layers, rho 0.05 | V1 (15 pairs at 0.30) | V2 rho 0.02 | V2 rho 0.05 | V2 rho 0.10 | V1 / V2 at 0.02 / 0.05 / 0.10 | Baseline / V2 at 0.05 |
|---|---|---|---|---|---|---|---|
| K1 insider / stolen creds | 0.042695 | 0.013805 | 0.00545 | 0.009475 | 0.018295 | 2.53303x / 1.45699x / 0.754578x | 4.50607x |
| K2 split-step dwell | 0.12466 | 0.044365 | 0.02149 | 0.030365 | 0.04702 | 2.06445x / 1.46106x / 0.943535x | 4.10538x |
| K3 supply chain / sleeper | 0.201035 | 0.071875 | 0.04466 | 0.05586 | 0.07625 | 1.60938x / 1.2867x / 0.942623x | 3.59891x |
| K4 side channel / 1-bit | 0.08592 | 0.0309 | 0.014225 | 0.021045 | 0.034845 | 2.17223x / 1.46828x / 0.886784x | 4.08268x |
| K5 sub-22 s hand-off | 0.156795 | 0.053365 | 0.027145 | 0.03682 | 0.054865 | 1.96592x / 1.44935x / 0.97266x | 4.25842x |

Beta-factor [MODELED], mid detect: V2 at rho 0.05 gives K1 0.0283436, K2 0.0400463, K3 0.0606652, K4 0.0350308, K5 0.0450617 (V2 at 0.02: 0.0134492 / 0.0255214 / 0.0467915 / 0.0203476 / 0.0306952; at 0.10: 0.0531676 / 0.0642544 / 0.0837881 / 0.0595029 / 0.0690058). The beta-factor model uses one rho for all pairs, so it has no structured V1 value; the all-pairs rho 0.30 reference is K1 0.152464, K2 0.161087, K3 0.17628, K4 0.157391, K5 0.164782.

Reading:
- If the fixes really bring every pair to rho 0.05, V2 cuts residual miss 1.2867x to 1.46828x vs V1; at rho 0.02 the cut is 1.60938x to 2.53303x. K4 and K2 gain most, K3 least.
- Honest caution: if the fixes only reach rho 0.10 on every pair, V2 is slightly worse than V1 (0.754578x to 0.997814x at mid detect), because V1 had rho 0.05 on all the unflagged pairs. Separation quality, not the count of fixes, decides the gain.
- K3 supply chain / sleeper stays the weakest class (0.05586 at rho 0.05).
- Low and high detect rows are in the JSON. At high detect 0.7, V1 / V2 at rho 0.05 is K1 2.06034x, K2 1.89614x, K3 1.48736x, K4 1.9159x, K5 1.89255x.
- Learning-loop worst-case ceiling, weak layers (r 0.85): K3 0.898032 at rho 0.30 -> 0.956174 at rho 0.05 -> 0.962762 at rho 0.02; K2, K4, K5 0.931318 -> 0.996576 -> 1.0; K1 0.962762 -> 1.0. Middle and strong layers stay at 1.0.

## 1-year Cloud Temp probation + sacrificial burn-in clone [MODELED]
Chance the payload triggers inside the window (fires in the clone, never reaches live Syldrun). Trigger delay exponential with the [PUBLISHED] dwell figure as median (shape and dwell-as-trigger equivalence [ASSUMED]); assumes the payload cannot tell the clone from live Syldrun.
| Dwell stand-in | 14-day window | 122-day window | 365-day window | still dormant after 365 days |
|---|---|---|---|---|
| 14 days global median [PUBLISHED] | 0.5 | 0.997619 | 0.9999999858186371 | 1.41814e-08 |
| 122 days espionage median [PUBLISHED] | 0.0764603 | 0.5 | 0.874288 | 0.125712 |
| 393 days upper-tail average [PUBLISHED] | 0.0243899 | 0.1936 | 0.474688 | 0.525312 |
365 vs 14 days catches 11.4345x more of the 122-day payloads and 19.4625x more of the 393-day ones; 365 vs 122 days is 1.74858x and 2.4519x.

Patient sleeper that never self-triggers before promotion, caught only by checks [MODELED, d and cadence ASSUMED]:
- Daily checks within 365 days: d 0.001 -> 0.30593; d 0.005 -> 0.839519; d 0.01 -> 0.974482; d 0.02 -> 0.999373.
- Surprise checks inside 365 days [DERIVED]: every 1 year 0.632121; every 2 years 0.393469; every 3 years 0.283469 (inside 14 days: 0.0376299 / 0.0189954 / 0.012704; inside 122 days: 0.284123 / 0.153905 / 0.105433).
- Daily + surprise within 365 days: d 0.005 with surprise every 2 years -> 0.902663; d 0.01 every 2 years -> 0.984523.
So the year helps most against payloads that act on their own; against a patient sleeper the daily checks carry the load, and surprise checks add less.

## Jail release: stolen-credential / coerced release [MODELED, every gate bypass chance ASSUMED]
| Case | V1 identity-only, immediate | + 3 devices / 3 ways + 2-3 day card | V2 all gates, 7 days | V2 all gates, 30 days | coerced user, V2 7 days / 30 days |
|---|---|---|---|---|---|
| best (low) | 0.5 | 0.005 | 1.04858e-09 | 6.1897e-12 | 1.04858e-07 / 6.1897e-10 |
| mid | 0.8 | 0.04 | 2.39148e-06 | 2.11956e-07 | 4.78297e-05 / 4.23912e-06 |
| worst (high) | 0.95 | 0.19 | 0.000698337 | 0.000214639 | 0.00349169 / 0.00107319 |
V2 gates: 3 separate devices + 3 separate ways + clean Spec Ops jail behavior, 1-bit log and living log + 7 to 30 day review + single-use jail-ID-bound in-person card + rotating challenge-response code. Gates are multiplied as independent, which is [ASSUMED]; real gates can share weaknesses (one insider, one coerced staff member), so the tiny best-case numbers are optimistic floors, not predictions. Mid-case V1 / V2 is 334521x at 7 days and 3774370x at 30 days, driven by those assumptions.

## Bonus #7: 3-lockbox US-sourced day-one bootstrap [MODELED, c ASSUMED]
| per-build compromise c | single build (open bootstrap) | 3 builds match bit-for-bit, k 1.0 | + 2 read-only testers (miss 0.1 each) + witnesses / shadow / seals (miss 0.3) | common upstream u 0.1 |
|---|---|---|---|---|
| 0.01 | 0.01 | 1e-06 | 3e-09 | 0.0010009 |
| 0.05 | 0.05 | 0.000125 | 3.75e-07 | 0.0051125 |
| 0.10 | 0.10 | 0.001 | 3e-06 | 0.0109 |
Three independent builds cut a single-vendor sleeper by 1 / c^2 (10000x / 400x / 100x) only if the three sources are truly independent. If the vetted US sources share one compromised upstream root, the gain shrinks sharply (u 0.1 column). US-made and vetted lowers c and u but does not make them zero.

## Security triad and crypto-agility (design, not scored)
- Police / FBI / Spec Ops security brain triads, one chaos source per source with its own mini-brain and observer, every observer feeding the air-gapped triad strictly one-way. Counted only as separation (chaos pairs from rho 0.30 to 0.05).
- Day-one crypto-agility: swappable post-quantum modules (NIST ML-KEM / ML-DSA) with AES-256, plus future plug-in slots for QRNG per-source entropy and QKD inter-facility fiber. Not scored; no quantum-break timeline assumed.

## Key wins on paper
1. Separation removes the 1.2867x to 1.46828x penalty V1 paid for the 15 joined pairs (if rho 0.05 is reached).
2. 365-day probation catches 0.874288 of 122-day-median payloads in the clone vs 0.5 at 122 days.
3. Jail release no longer rests on identity alone.
4. Day-one bootstrap gets a cross-check instead of a single build.

## Honest remaining limits
- Hardware bench tests: 1-bit sorter false-alarm floor at real link speeds, power / heat sensor noise floor.
- Live adversarial red-teaming of a prototype, including jail release social engineering and clone-aware sleepers.
- Real-world rho measurement on the actual hosts, devices, clocks and entropy sources; every rho here is [ASSUMED].
- All stage gate chances, daily-check chances and compromise rates are [ASSUMED].

No claim text. Nothing filed, sent or posted. Public folders, the master words file and SYLDRUN-5LAYER-STRESS-DEC11 untouched (see LEAK-CHECK.txt).

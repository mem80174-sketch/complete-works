CONFIDENTIAL - TRADE SECRET OF the project

# SUMMARY - SYLDRUN V3 ALL-7 STRESS RUN (DEC 11)

PRIVATE. Sole inventor the project. Never into any packet, safe summary or public file. No claim text. Not legal advice; counsel confirms. Nothing filed, signed, paid, sent or posted. Written (America/Los_Angeles). Labels: [PUBLISHED] source figure as printed, [DERIVED] math on published figures, [MODELED] generic model output, [ASSUMED] placeholder input. Every score is a [MODELED] pointer, never a measured catch rate. Syldrun has never been red-teamed and no hardware bench test has been run. Code: sims/syldrun_v3_all7_stress.py (model) and sims/build_v3_report.py (this file); every number is in sims/SYLDRUN_V3_ALL7_STRESS.json and V1_V2_V3_RESIDUAL_MISS.csv.

## What was run

V3 = V2 unchanged (same 15 layers, same [ASSUMED] weights, same detect chances 0.3 / 0.5 / 0.7, same 200000 seed-41 draws, same rho 0.02 / 0.05 / 0.10, same bootstrap c grid 0.01 / 0.05 / 0.10) plus the two additions: L6-VAULTROOM (human air-gapped blind-quarter vault build room: multi-spectrum optical / IR / RF / EMI / tamper cameras, RF-shielded air-gapped room, vetted US-only workers with full ID records, NDAs and counsel-structured garden-leave / reporting / liquidated-damages covenants, blind partial builds in quarters) and L7-TIMEBUBBLE (suspected sleepers from real and Cloud Temp entries routed into an accelerated-clock sandbox overseen by the Police / FBI / Spec Ops triad, replaying the full expected pathway at 10 / 20 / 50 virtual years with spoofed NTP, TLS cert / CRL / OCSP epochs and peer timestamps). The two new layers get two extra independent latent columns (seed 4141). V2 reproduction check (V2 copula recomputed from the same draws vs stored V2 JSON): all_match = True. V1 and V2 have five attack families K1-K5 ("all-7" = the 7 fixes and additions); V3 keeps K1-K5 apples-to-apples and adds the build-room insider and time-shift sleeper as stage models. the message ended at "It can easily stop all"; the model treats the bubble as strong against clock triggers and shows where it is not.

New layer weights [ASSUMED]: K1 L6 0.5 / L7 0; K2 L6 0 / L7 0.5; K3 L6 1 / L7 1; K4 L6 0.5 / L7 0; K5 0 / 0.

## V1 vs V2 vs V3 residual miss, mid detect 0.5 [MODELED], copula

| Class | Baseline 9, rho 0.05 | V1 | V2 rho 0.02 | V3 rho 0.02 | V2 rho 0.05 | V3 rho 0.05 | V2 rho 0.10 | V3 rho 0.10 | V2 / V3 at 0.02 / 0.05 / 0.10 | V1 / V3 at 0.02 / 0.05 / 0.10 |
|---|---|---|---|---|---|---|---|---|---|---|
| K1 insider / stolen creds | 0.042695 | 0.013805 | 0.00545 | 0.00421 | 0.009475 | 0.007735 | 0.018295 | 0.015895 | 1.29454x / 1.22495x / 1.15099x | 3.2791x / 1.78474x / 0.868512x |
| K2 split-step dwell | 0.12466 | 0.044365 | 0.02149 | 0.01715 | 0.030365 | 0.02524 | 0.04702 | 0.040675 | 1.25306x / 1.20305x / 1.15599x | 2.58688x / 1.75773x / 1.09072x |
| K3 supply chain / sleeper | 0.201035 | 0.071875 | 0.04466 | 0.01323 | 0.05586 | 0.019265 | 0.07625 | 0.0315 | 3.37566x / 2.89956x / 2.42063x | 5.43273x / 3.73086x / 2.28175x |
| K4 side channel / 1-bit | 0.08592 | 0.0309 | 0.014225 | 0.011225 | 0.021045 | 0.01737 | 0.034845 | 0.03033 | 1.26726x / 1.21157x / 1.14886x | 2.75278x / 1.77893x / 1.01879x |
| K5 sub-22 s hand-off | 0.156795 | 0.053365 | 0.027145 | 0.027145 | 0.03682 | 0.03682 | 0.054865 | 0.054865 | 1.0x / 1.0x / 1.0x | 1.96592x / 1.44935x / 0.97266x |

K3 delta (V2 minus V3 residual miss) [MODELED]: 0.03143 at rho 0.02, 0.036595 at rho 0.05, 0.04475 at rho 0.10.
All-5 sum of residual miss at rho 0.05: V2 0.153565, V3 0.10643 [DERIVED from the rows above].
V3 stress, the 3 new shared pairs left joined at rho 0.30 (L6 x L3 same custody staff pool, L7 x L2 fed by Cloud Temp images, L7 x L5 same triad), rho 0.05 elsewhere: K1 0.00799; K2 0.02715; K3 0.022625; K4 0.017835; K5 0.03682.
V2 / V3 at rho 0.05, low detect 0.3 / high detect 0.7: K1 1.12078x / 1.31818x; K2 1.1307x / 1.30612x; K3 1.7861x / 5.82589x; K4 1.12498x / 1.29009x; K5 1.0x / 1.0x.
Beta-factor V3 mid detect at rho 0.05: K1 0.0275077; K2 0.0362847; K3 0.0339163; K4 0.0325231; K5 0.0450617.

Reading:
- K3 gains most (V2 / V3 2.89956x at rho 0.05), because both new layers aim at it. K1, K2, K4 gain 1.14886x to 1.29454x at mid detect across rho (1.12078x to 1.31818x across low / high detect at rho 0.05). K5 is unchanged (1.0x): neither new layer acts on sub-22 s hand-offs.
- With V3, K3 is no longer the weakest copula class at rho 0.05; K5 sub-22 s hand-off is (0.03682), then K2 (0.02524).
- Unlike V2 (separation only), V3 gives L6 / L7 detection credit at the same [ASSUMED] detect chance as every other layer. If the new layers detect less than assumed, the K3 gain shrinks toward the low-detect figure 1.7861x.

## Blind-quarter vault build room vs V2 [MODELED, all parameters ASSUMED]

Params: vetting factor v 0.25 / 0.5 / 0.8; single-quarter implant feasibility s 0.1 / 0.25 / 0.5; multi-spectrum + RF camera miss m 0.1 / 0.3 / 0.6; blind-pair coordination g 0.02 / 0.1 / 0.3; next-team cross-check miss 0.3 (as V2); 4 quarters; insider share of per-build c 0.5; incoming inspection miss on upstream parts i 0.5 / 0.8 / 1.0 (best / mid / worst).

| c | case | V2 single insider | V3 single insider | reduction | V2 colluding pair | V3 colluding 2 quarters | V3 all 4 quarters | V3 per-build c | V2 3-lockbox, u 0.1 | V3 3-lockbox, u 0.1 | reduction | V3 upstream floor | floor share |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | best | 0.003 | 7.5e-06 | 400.0x | 2e-06 | 1.97642e-13 | 1.5625e-21 | 0.0025125 | 0.0010009 | 0.000500014 | 2.00174x | 0.0005 | 0.999971 |
| 0.01 | mid | 0.003 | 0.0001125 | 26.6667x | 1e-05 | 1.875e-10 | 9.375e-17 | 0.0041875 | 0.0010009 | 0.000800066 | 1.25102x | 0.0008 | 0.999917 |
| 0.01 | worst | 0.003 | 0.00072 | 4.16667x | 3e-05 | 1.95501e-08 | 1.59252e-13 | 0.0062 | 0.0010009 | 0.00100021 | 1.00069x | 0.001 | 0.999786 |
| 0.05 | best | 0.015 | 3.75e-05 | 400.0x | 5e-05 | 2.47053e-11 | 4.88281e-18 | 0.0125625 | 0.0051125 | 0.00250178 | 2.04354x | 0.0025 | 0.999287 |
| 0.05 | mid | 0.015 | 0.0005625 | 26.6667x | 0.00025 | 2.34375e-08 | 2.92969e-13 | 0.0209375 | 0.0051125 | 0.00400826 | 1.27549x | 0.004 | 0.997939 |
| 0.05 | worst | 0.015 | 0.0036 | 4.16667x | 0.00075 | 2.44376e-06 | 4.97664e-10 | 0.031 | 0.0051125 | 0.00502681 | 1.01705x | 0.005 | 0.994666 |
| 0.10 | best | 0.03 | 7.5e-05 | 400.0x | 0.0002 | 1.97642e-10 | 1.5625e-16 | 0.025125 | 0.0109 | 0.00501427 | 2.17379x | 0.005 | 0.997153 |
| 0.10 | mid | 0.03 | 0.001125 | 26.6667x | 0.001 | 1.875e-07 | 9.375e-12 | 0.041875 | 0.0109 | 0.00806609 | 1.35134x | 0.008 | 0.991807 |
| 0.10 | worst | 0.03 | 0.0072 | 4.16667x | 0.003 | 1.95501e-05 | 1.59252e-08 | 0.062 | 0.0109 | 0.0102145 | 1.06711x | 0.01 | 0.979001 |

Design-spec leakage (chance a worker gets the whole design, pulling s and g toward 1): at c 0.05 mid, single-insider reduction 26.6667x at leak 0 -> 23.1884x at 0.05 -> 20.5128x at 0.10; 2-quarter collusion reduction 10666.7x -> 4730.9x -> 2591.49x.
Shared upstream root u 0.5, c 0.05: V2 0.0250625, V3 0.0200046 (mid), reduction 1.25284x; floor 0.02.

Reading:
- The room hits insiders hard: single-insider build compromise falls 4.16667x (worst) to 26.6667x (mid) to 400x (best); multi-quarter collusion falls 153.452x to more than 10^6x because blind workers who do not know each other must all turn and coordinate.
- It barely moves the shared upstream root: with u 0.1, the 3-lockbox risk falls only 1.00069x to 2.17379x, and 97.9001%%-99.9971%% of what is left is the upstream floor u x c x i (foundry, components, toolchain before parts enter the room). The floor drops only if incoming inspection improves (i below 1) or the 3 sources really have different roots (u toward 0).
- Blind quarters work only while the design stays compartmentalized; spec leakage is the lever that erodes them fastest.

## Time Bubble vs V2 365-day real-time burn-in [MODELED]

Pure clock trigger reach (no awareness, no anchor checks):

| Delay distribution | V2 365 d real | 10 y | 20 y | 50 y |
|---|---|---|---|---|
| exp_median_14d [PUBLISHED median, exp ASSUMED] | 0.9999999858186371 | 1.0 | 1.0 | 1.0 |
| exp_median_122d [PUBLISHED median, exp ASSUMED] | 0.874288 | 0.9999999990281347 | 1.0 | 1.0 |
| exp_median_393d [PUBLISHED avg as median, exp ASSUMED] | 0.474688 | 0.998407 | 0.999997 | 0.9999999999999898 |
| SUNBURST_uniform_12_14d [PUBLISHED range] | 1.0 | 1.0 | 1.0 | 1.0 |
| lognormal_median_3y_sigma1 [ASSUMED] | 0.135819 | 0.8857 | 0.971094 | 0.997549 |
| lognormal_median_10y_sigma1 [ASSUMED] | 0.0106318 | 0.5 | 0.755891 | 0.94624 |
| loguniform_1d_to_50y [ASSUMED] | 0.601257 | 0.835983 | 0.906621 | 1.0 |
| loguniform_1d_to_100y [ASSUMED] | 0.561587 | 0.780826 | 0.846804 | 0.934022 |

[PUBLISHED] anchors: SUNBURST had "an initial dormant period of up to two weeks" and ran only if its file write time was "at least 12 to 14 days prior to the current time"; Stuxnet's LNK spreading stopped on a coded date, 2012-06-24. Both are plain clock triggers that V2's 365 days already reach; the bubble matters for multi-year delays.

All sleeper classes, mid awareness (clone-aware 0.05, bubble-aware 0.15, unforgeable-anchor check 0.10) and mid class mix (clock 0.4, event-count 0.25, external key / C2 0.25, physical aging 0.10), all [ASSUMED]:

| Delay distribution | V2 caught | V3 +10 y | V3 +20 y | V3 +50 y | V3 50 y evades |
|---|---|---|---|---|---|
| exp_median_14d [PUBLISHED median, exp ASSUMED] | 0.7125 | 0.7125 | 0.7125 | 0.7125 | 0.2875 |
| exp_median_122d [PUBLISHED median, exp ASSUMED] | 0.62293 | 0.682769 | 0.682769 | 0.682769 | 0.317231 |
| exp_median_393d [PUBLISHED avg as median, exp ASSUMED] | 0.338215 | 0.58692 | 0.587407 | 0.587408 | 0.412592 |
| SUNBURST_uniform_12_14d [PUBLISHED range] | 0.7125 | 0.7125 | 0.7125 | 0.7125 | 0.2875 |
| lognormal_median_3y_sigma1 [ASSUMED] | 0.0967712 | 0.446468 | 0.472599 | 0.480694 | 0.519306 |
| lognormal_median_10y_sigma1 [ASSUMED] | 0.00757518 | 0.227253 | 0.305556 | 0.363802 | 0.636198 |
| loguniform_1d_to_50y [ASSUMED] | 0.428396 | 0.536716 | 0.558331 | 0.586905 | 0.413095 |
| loguniform_1d_to_100y [ASSUMED] | 0.400131 | 0.501304 | 0.521493 | 0.548182 | 0.451818 |

Range across best params + optimistic mix and worst params + pessimistic mix, 50 y, log-uniform 1 d to 50 y: V3 caught 0.374063 to 0.795558 (V2 0.332194 to 0.500847).

What still evades at 50 y (share of all sleepers, mid params, mid mix):

| Delay distribution | clock (bubble-aware or unforgeable anchor) | event-count | external key / C2 | physical aging | total |
|---|---|---|---|---|---|
| exp_median_14d [PUBLISHED median, exp ASSUMED] | 0.02 | 0.0125 | 0.25 | 0.005 | 0.2875 |
| exp_median_122d [PUBLISHED median, exp ASSUMED] | 0.0293027 | 0.0209856 | 0.25 | 0.0169427 | 0.317231 |
| exp_median_393d [PUBLISHED avg as median, exp ASSUMED] | 0.0588731 | 0.0488146 | 0.25 | 0.0549047 | 0.412592 |
| SUNBURST_uniform_12_14d [PUBLISHED range] | 0.02 | 0.0125 | 0.25 | 0.005 | 0.2875 |
| lognormal_median_3y_sigma1 [ASSUMED] | 0.0846994 | 0.0975096 | 0.25 | 0.0870972 | 0.519306 |
| lognormal_median_10y_sigma1 [ASSUMED] | 0.109664 | 0.177544 | 0.25 | 0.09899 | 0.636198 |
| loguniform_1d_to_50y [ASSUMED] | 0.049507 | 0.0707076 | 0.25 | 0.0428806 | 0.413095 |
| loguniform_1d_to_100y [ASSUMED] | 0.0726318 | 0.0825369 | 0.25 | 0.0466492 | 0.451818 |

Physical aging: a virtual clock cannot age silicon. Arrhenius [DERIVED, Ea 0.7 eV, 55 C use, 125 C stress, 1000 h all ASSUMED; Boltzmann constant 8.617333262e-5 eV/K PUBLISHED]: AF 77.6454, so 1000 h of stress equals about 3235.22 field days (8.85756 years), short of the 10 / 20 / 50 y horizons, and it wears the part and is sample-based.

Reading:
- The bubble is a large add for multi-year clock triggers: e.g. lognormal median 3 y goes from 0.0967712 caught (V2) to 0.446468 at 10 y and 0.480694 at 50 y with all classes in the mix; pure clock reach goes 0.135819 -> 0.997549.
- It adds nothing for short delays (14 d, SUNBURST 12-14 d): V2's real 365 days already reach them, and real time needs no spoofed anchors.
- Keep the real-time 365-day burn-in and run the bubble on top. A bubble alone loses to unforgeable third-party anchors (pinned keys, signed timestamps, CT log heads, chain headers) that real time passes for free.
- External key / C2 activation is the largest evading class in every case (0.25 of all sleepers in the mid mix): no clock, horizon or replay fires it, only the attacker's signed message. It has to be caught by other layers (static review, 1-bit sorter, RF room blocking the channel), not by the bubble.
- Event-count triggers are capped by replay speed: mid 100x replay over 30 wall days reaches only 3000 days (8.21355 y [DERIVED]) of traffic, whatever the virtual clock says.

## K3 composed with the probation stage [MODELED, independence ASSUMED]

| rho | delay | V2 K3 copula x burn-in evade | V3 K3 (L6 copula) x burn-in + 50 y bubble evade | V2 / V3 |
|---|---|---|---|---|
| 0.02 | exp_median_393d | 0.0295553 | 0.00992284 | 2.97851x |
| 0.02 | lognormal_median_3y_sigma1 | 0.0403382 | 0.0124893 | 3.22982x |
| 0.02 | loguniform_1d_to_50y | 0.0255278 | 0.00993493 | 2.5695x |
| 0.05 | exp_median_393d | 0.0369673 | 0.0133742 | 2.76408x |
| 0.05 | lognormal_median_3y_sigma1 | 0.0504544 | 0.0168333 | 2.99729x |
| 0.05 | loguniform_1d_to_50y | 0.0319298 | 0.0133905 | 2.38452x |
| 0.10 | exp_median_393d | 0.0504611 | 0.0199839 | 2.52509x |
| 0.10 | lognormal_median_3y_sigma1 | 0.0688712 | 0.0251526 | 2.73814x |
| 0.10 | loguniform_1d_to_50y | 0.0435848 | 0.0200083 | 2.17834x |

## What V3 improves, and the weakest link

1. K3 supply chain / sleeper residual miss falls 3.37566x / 2.89956x / 2.42063x vs V2 at rho 0.02 / 0.05 / 0.10.
2. Build-room insider risk falls 4.16667x to 400x (single) and 153.452x to above 10^6x (collusion).
3. Multi-year clock sleepers become reachable before promotion (bubble on top of the real 365 days).
Weakest links after V3: (a) external crypto-key / C2-activated sleepers (no stage trigger at any horizon); (b) shared upstream root u before parts enter the room (97.9001%% to 99.9971%% of remaining 3-lockbox risk at u 0.1); (c) K5 sub-22 s hand-off, now the weakest copula class and untouched by V3.

## Leftovers to watch (exact gaps)

- Clock class at 50 y, mid: residual 0.0846994 (lognormal 3 y) of all sleepers evade via bubble-awareness or unforgeable anchors; aa 0.10 and ab 0.15 are [ASSUMED] and unmeasured.
- External key / C2 share: 0.15 / 0.25 / 0.35 of sleepers evade every stage (optimistic / mid / pessimistic mix, [ASSUMED]).
- Upstream floor u x c x i: 0.004 at c 0.05, u 0.1, i 0.8 (mid); 0.005 at i 1.0; only i or u can move it.
- Aging triggers beyond 8.85756 y of HTOL-equivalent stress (sample-based) stay out of reach.
- Event-count triggers beyond 3000 days of replayed traffic (mid) stay out of reach in the bubble.
- Joined-pair stress: K3 0.022625 at rho 0.05 vs 0.019265 separated, gap 0.00336 if L6/L7 share staff, images or triad with L3/L2/L5.
- K5 unchanged at 0.03682 (rho 0.05); V3 adds nothing there.
- the message cut off at "It can easily stop all"; the rest of that thought is open.

## Honest remaining limits

- Every rho, weight, detect chance, gate chance, class share and awareness chance here is [ASSUMED]; nothing is measured.
- Bubble fingerprint resistance (TSC vs wall clock rate, entropy, hardware IDs) and anchor spoofing need a real red-team test on a prototype.
- Counsel must structure the garden-leave / reporting / NDA penalty covenants; enforceability varies by state (California limits non-competes), so the 2-12 month restriction is a counsel item, not modeled as legal certainty.
- No claim text. Nothing filed, sent or posted. Public folders, the master words file and V1 / V2 folders untouched (see LEAK-CHECK.txt).

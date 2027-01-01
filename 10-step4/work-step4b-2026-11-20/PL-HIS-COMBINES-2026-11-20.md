# focused combines: public-lever cards + the optical memory

**Date:** 20 Nov 2026, (Pacific Time / America/Los_Angeles), with this write-up finished the same afternoon.  
**Asked (verbatim):** ""

**This is not the full step-4 max.** ("Just don't run step4") remains in force. `s4b_ready_to_max.py --run` was not invoked. These are focused, physics-based combines that reuse the existing `s4b_bwlevers.py` energy and store-feed model (worst / middle / best). Public-lever cards were not auto-applied and were not added to `FUTURE_MAX_DEFAULT`. noted the owner will still try to answer the cards. added no inventive content.

Model only — not proof. Nothing was filed, sent, or paid.

## Honesty (read this first)

- **Public levers** (wide-and-slow no-SerDes, PAM-4, DWDM, polarization mux, comb-laser / wall-plug efficiency, athermal tuning, lower-loss couplers, and the published HBM4 2.8 TB/s mid-peak comparison) use the model's already-coded published-direction figures. Those figures are solid *as a model of public facts*, not as a lab measurement of the hardware.
- **The optical-memory inputs are unmeasured:** coupling and path loss, packing / lane counts, and store hardware (banks, width, access rate, energy per bit, store power cap). Every number below is a modeled estimate **with a range**: *if it performs like X, the result is Y.* Lab tests still pin down X.
- The standing worst / mid / best cases move many public *and* the inputs together. A second sweep holds public-direction settings at mid and varies only the unmeasured loss, packing, and store fields across the model's worst / mid / best assumptions. That second sweep is the cleaner "if the hardware performs like X" range.
- Unquantified knobs (HS1, HS2, HD1A–HD1K) have **no numeric effect** here. optional design options S1–S5 were not applied. No perpetual-motion claim. No new invention.
- Prior-run mid figures (the-only 1.973, baseline 1.712, and the older mid-clearing sets) were **recomputed** in this focused run and matched. They are still model estimates, not proven results.

## 1. Main combine: PL1 (wide-and-slow, no SerDes) + the optical memory

The quantified stack here is H1–H7 only (pillar / prism shapes, TwinPath, HoldGate layered store, the cooling, TS-M02 spacer, scheduling, energy-saving combos).

| Stack | worst TB/s | mid TB/s | best TB/s | mid limiter |
|---|---:|---:|---:|---|
| Baseline (no extra levers) | 0.403 | 1.712 | 4.997 | link power |
| PL1 / P8 alone (public) | 0.543 | 2.007 | 4.997 | store feed |
| The optical memory (H1–H7) alone | 0.445 | 1.973 | 9.994 | link power |
| **The H1–H7 + PL1 / P8** | **0.607** | **2.500** | **9.994** | store feed |

Under mid assumptions, the combine (2.500) is better than either part alone (1.973 or 2.007), but it **does not clear 2.8**. It becomes store-feed limited: the public wide-and-slow cut in SerDes energy helps the link, then the store's modeled feed cap is the wall.

**If the unmeasured optical-memory inputs vary, with public-direction settings held at mid:**

- If they perform like the model's *worst* loss / packing / store assumptions: **0.938 TB/s** (store-feed limited). Does not clear 2.8.
- If they perform like the model's *mid* assumptions: **2.500 TB/s** (store-feed limited). Does not clear 2.8.
- If they perform like the model's *best* loss / packing / store assumptions, while the link still sits at mid public figures: **3.363 TB/s** (link-power limited). That *would* clear 2.8 in the model — only if the hardware really lands at that optimistic end. Lab tests still pin that down.

Important contrast: the standalone "best" 9.994 for the stack moves *everything* at once (link budget, laser efficiency, SerDes energy, *and* the store). If only the store / loss / packing get better and the link stays at mid public figures, the stack alone tops out at about **2.09 TB/s** and still does not clear 2.8. The public wide-and-slow lever is what opens the higher mid range in this model.

## 2. Other public-lever and D-family combines (the H1–H7 + each card)

Mid, unless noted. "Clears 2.8 in mid?" is under mid assumptions only, not a proof.

| Card / combine | worst | mid | best | Mid past 2.8? | Honest note |
|---|---:|---:|---:|---|---|
| The + PL2 / P1 (more lanes) | 0.445 | 1.973 | 9.994 | no | No mid move; already link-power limited. |
| The + PL3 / P3 (more colours) | 0.460 | 2.008 | 9.994 | no | Small mid help only. |
| The + PL4 / P4 (PAM-4) | 0.327 | 1.500 | 7.579 | no | Hurts mid (higher energy per bit). |
| The + PL5 / P5 (polarization mux) | 0.425 | 1.930 | 9.932 | no | Slightly worse mid. |
| The + PL6 / P6 (comb laser / efficiency) | 0.503 | 2.092 | 9.994 | no | Helps mid; still under 2.8. |
| The + PL7 / P7 (athermal tuning) | 0.455 | 1.997 | 9.994 | no | Small mid help only. |
| The + PL8 / P9 (lower-loss couplers) | 0.492 | 2.070 | 9.994 | no | Helps mid; still under 2.8. |
| The + PL9 / P12 (more store banks, generic on the store) | 0.445 | 1.973 | 10.116 | no | No mid move (link-power limited without P8). Helps best. |
| The + PL10 / P13 (lower store energy, generic on the store) | 0.445 | 1.973 | 9.994 | no | Same mid wall without P8. |
| The + D2 / P11 (higher link budget) | 0.636 | 2.500 | 9.994 | no | Mid hits the store-feed cap at 2.5, same as the+PL1. |
| The + D4 (P12+P13) | 0.445 | 1.973 | 10.116 | no | No mid move without P8. |
| **The + PL1 + PL10/P13** | 0.607 | **3.046** | 9.994 | **yes, if mid assumptions hold** | Store-energy lever plus wide-and-slow plus the stack (which already includes layered store and the energy-saving combos). |
| The + PL1 + D4 | 0.607 | 3.046 | 15.139 | yes, if mid assumptions hold | Extra banks do not move mid here (already link-power limited after P13); they lift best. |
| The + PL1 + PL6 + D4 | 0.728 | 3.368 | 16.500 | yes, if mid assumptions hold | Mid-clearing pattern with public efficiency as the extra power lever. |
| The + PL1 + D2 + D4 | 0.869 | 4.355 | 19.988 | yes, if mid assumptions hold | Mid-clearing pattern with the bigger link budget. |
| Generic PL1+PL6+D4, no H1–H7 | 0.649 | 2.886 | 9.994 | yes, if mid assumptions hold | Comparison only; the store model is still the. |
| Generic PL1+D2+D4, no H1–H7 | 0.777 | 3.737 | 9.994 | yes, if mid assumptions hold | Comparison only. |

**If the unmeasured inputs vary, public settings held at mid, for the mid-clearing combines:**

| Combine | if the inputs like worst | like mid | like best |
|---|---:|---:|---:|
| The + PL1 | 0.938 | 2.500 | 3.363 |
| The + PL1 + D4 | 1.875 | 3.046 | 3.363 |
| The + PL1 + PL6 + D4 | 1.875 | 3.368 | 3.575 |
| The + PL1 + D2 + D4 | 1.875 | 4.355 | 4.809 |

Even the "winning" mid-public sets drop to **1.875 TB/s** and miss 2.8 if the store / loss / packing perform like the model's worst assumptions. That is why these are ranges, not proof.

## 3. Which of the are genuinely better enough?

Conservative, against raw mid-2.8 peak, and only where there is already a quantified approach. "Better enough" here means: a real mid-case role in this model, or a substitute that can stand in for a public/generic term in a mid-clearing set, *if* mid assumptions hold. It does not mean proven hardware.

**Yes — better enough to matter (as modeled, with the range above):**

1. **The optical store itself** (HoldGate, including H3 layered store). This is the distinctive the part. The generic "more banks" lever (PL9 / P12) is a *peer* capacity term, not something the owner is shown to beat on mid peak alone (H3 and P12 match: mid unchanged at 1.712 when used alone, best 8.412). The layered store *is* better enough to stand in for the "more store capacity" term in mid-clearing sets. The store remains the; lab tests still have to measure feed rate and energy per bit.
2. **The energy-saving combos (H7)** as a power lever. Alone, mid 1.969 vs public/engineering P11 at 2.007 and P6 at 1.817. H7 is not way better than a bigger link budget, but it is close enough that **H3 + H7 + PL1 + P13** reaches mid **3.005** in this model without P6 or P11. That is the cleanest "the version is better enough" on the mid-gate pattern: the capacity + the power-freeing, plus public wide-and-slow, plus generic lower store energy.
3. **The combined H1–H7 stack as an add-on** to public/generic mid-clearing sets. If mid assumptions hold, the stack lifts PL1+PL6+D4 from 2.886 to **3.368**, and PL1+D2+D4 from 3.737 to **4.355** (about +0.5 mid TB/s). Worth keeping in a future max as the quantified add-on, not as a replacement for PL1.
4. **PL1 combined with the stack** is the public lever that matters most with the memory. Every older mid-clearing set needed wide-and-slow no-SerDes. The+PL1 mid 2.500 is better than either alone, still under 2.8 unless the unmeasured inputs land optimistic (3.363) or a store-energy lever is also on (3.046).

**No — not better enough as a raw-peak substitute for the matching public lever:**

- **H1 pillar / prism shapes:** mid 1.686, slightly *below* the 1.712 baseline in this model. They are still the coupling path, and larger spots have better alignment tolerance, but they are not a raw mid-peak win versus a public edge array.
- **H2 TwinPath:** latency only; no bandwidth.
- **H5 spacer vs PL8 / P9 lower-loss couplers:** H5 mid stays 1.712; P9 mid 1.797. The public lower-loss cut is the stronger peak lever. They can stack; the spacer does not beat P9.
- **H4 cooling vs PL7 athermal tuning:** H4 mid 1.716 vs P7 1.736. Public athermal is slightly stronger for peak TB/s. The cooling still matters for temperature and reliability; it is not a peak substitute.
- **H6 scheduling:** burst / effective throughput only; does not move peak TB/s.
- **PL2, PL3, PL4, PL5, PL7** with the stack: not mid-clearing, and PAM-4 (PL4) hurts mid. No separate quantified "the version" of PAM-4, DWDM, or polarization mux was used, and none was invented here.
- **PL9 / PL10 or D4 without PL1:** no mid move while the link is power-limited.
- **D2 without a store-energy lever and PL1:** mid caps at 2.5 (store feed).
- **HS1, HS2, and HD1A–HD1K** (including extra pathways and the optical spinner): unquantified. They were not given invented multipliers.

D6 (scheduling as burst margin) stays a non-peak card. D5 (cooling headroom vs more link power) is the H4 vs P11 trade-off above: the cooling is not the bigger mid-peak lever; a higher budget is, and only if the heat is actually removed.

## 4. Plain read

If the optical memory performs like the mid model assumptions, **PL1 + the stack is better than either alone (mid 2.5) but does not crush 2.8.** To clear mid 2.8 in this model the owner still needs a store-energy step (generic P13 / PL10 / D4) on top of PL1, or the unmeasured store / loss / packing would have to land at the optimistic end of the mid-public range. The layered store and energy-saving combos are better enough to stand in for the capacity and power terms of that mid-gate pattern. PAM-4 is not a mid help here. Nothing here is proven in hardware. Lab tests still pin down the loss, packing, and store energy / feed.

Public-lever cards remain unanswered and are not auto-applied. Config and raw numbers are staged so a later step-4 go can pick these combines up *if on record then chosen them*.

## Files

- Runner (focused; not `--run`): `s4b_pl_his_combines_.py`
- Raw numbers: `ck/pl_his_combines_.json`
- Config pointer: `combine/PL-the-COMBINES--CONFIG.json`

---
*Mode 600. Model only — not proof. Adds no invention. Step 4 was not run.*

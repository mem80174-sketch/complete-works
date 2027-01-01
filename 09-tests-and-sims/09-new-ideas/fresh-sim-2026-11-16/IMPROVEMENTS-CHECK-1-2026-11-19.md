# IMPROVEMENTS CHECK 1, ALL OF the INVENTIONS, 19 Nov 2026

PRIVATE. For the project only (mode 600). Asked for in (19 Nov 2026). Steering at 9:33 and: "." **This is a check and report only. No baseline, results, claims or sealed file was changed.** Every number is a model result (A), worst / middle / best, not lab or market data. Nuclear was checked only in its own secure file. Labels: **the** (the or derived from the), **COMMON** (a standard public material or method, now allowed), **CARD** (needs the answer first).

## Short plain summary

- **Biggest buildable-now gain, the parts:** put the AlN film with copper pillars between the memory layers and the TS-M01 flake paste on top. The tower then carries +6% more heat today (C1) and +15% in the near-term build (C2). These parts were already the; they had just never been tried together inside the tower model.
- **Graphite wrap:** 50 um beats the saved 25 um by about 12% (middle). Gains flatten at 50-70 um, and 100 um is worse than 70 um. That choice is a card.
- **Biggest model gain overall (COMMON):** an ultra-thin vapor-chamber side wall instead of graphite gives +82% tower heat (middle), +42% worst and +150% best. Nobody makes one in this shape yet, so it needs a maker check before it can count. That's a card.
- **Together, the parts plus a thicker wrap raise package bandwidth** by +18% (Gen-1 today), +5% (Gen-1 near) and +4% (Gen-2 near).
- **The AI rack's next bottleneck isn't memory any more.** At the top tier, the delay of messages between GPUs limits speed. Halving that delay would add +19% to +33% to decode speed, while more memory bandwidth past 8x adds only +2% to +6%. That's a card.
- **The original six and the materials** gain from going past the edges of the tested ranges. Lifehaven +14% to +28% (more battery and insulation), Pykrete +27% to +53% (thicker envelope), Sunreach +13% to +25% (lighter solar array), cover +48% to +96% (thicker). Each one trades room, weight or supplier level, so each is a card.
- **Checked and flat (no action):**
  - deeper freezer cooling, up to 0.4%;
  - BAs film instead of the AlN film, 0.0-0.2%, and it's lab-only;
  - memory attach power, which barely matters;
  - Wellspring, M4 surface and M7 link, already at their best;
  - Swiftforge mold reuse, under 1%.
- **Buildability warning:** if a 5 mm Cu-diamond plate can't be made, the M6 plate result drops from +379% to +310% at 4 mm and +235% at 3 mm. That's a card.
- 12 cards are in CARDS-ROUND-IMPROVE-1-2026-11-19.md.

## 1. Ranked improvements (middle-case gain; worst / middle / best)

| # | Improvement | Label | Gain (worst / mid / best) | Buildable | Status | Tree flag |
|---|---|---|---|---|---|---|
| 1 | Vapor-chamber side wall on the tower instead of the graphite sheet | COMMON | tower heat C1 +42% / +82% / +150%; C2 +51%; C3 +33% (mid) | near: not a stock part at tower size, ~0.3 mm thick, contact-limited, model extrapolated | CARD W3 (needs a maker check before counting) | Flagship candidate if confirmed |
| 2 | Cover (M3) thicker than 200 mm: 300 / 400 mm | the (the knob, sizing) | +48% / +48% / +49% (300); +95% / +96% / +96% (400) | today; needs room (the model counts weight and cost, not space) | CARD C1 | Flagship where room allows; all-the tree |
| 3 | Pykrete module (PPA-2) envelope 400 / 500 mm (300 tested) | the | +27% (400); +53% (500), all cases | today; bigger footprint | CARD I1 | Flagship; all-the |
| 4 | Lifehaven (PPA-1) battery and insulation: 800 kWh + 250 mm / 900 kWh + 300 mm | the | +16% / +15% / +14%; +31% / +28% / +27% | today (sodium-ion cells); stays under the 24 t limit in the model; interior room not modeled | CARD V1 | Flagship; all-the |
| 5 | Sunreach (PPA-5) solar array class 140 / 160 W/kg (120 tested) | COMMON (supplier technology level) | +14% / +13% / +13%; +27% / +25% / +25% | near: lighter arrays exist at smaller scale; supply is the limit | CARD S1 | Flagship if a supplier confirms |
| 6 | The AlN film + 20% Cu pillars as the bond between memory layers, plus the TS-M01 flake paste on top, at the saved 25 um wrap | the | tower C1 +4.6% / +6.0% / +6.5%; C2 +15.2% / +14.6% / +14.3%; C3 +2.0% / +1.9% / +1.9% | AlN film near-term (sputtering exists; needs process work); Cu pillars today; TS-M01 is lab or near | **(a) can apply after the go** | All-the and flagship |
| 7 | Graphite wrap 50 um (or 70 um, or 3 x 25 stacked) | COMMON material in the wrap | C1 +7% / +12% / +16% (50 um); 3 x 25: +8% / +14% / +28% | today (catalog sheet) | CARD W1 + W2 | Flagship (or the common-replacement tree) |
| 8 | Items 6 + 7 together (50 um + AlN/Cu + TS-M01) | the + COMMON | tower C1 +12.0% / +17.8% / +22.3%; C2 +22.1% (mid); package TB/s: Gen-1 today +18.1%, Gen-1 near +5.1%, Gen-2 near +4.0% | near | after W1 | Flagship |
| 9 | Decode at the top tier: faster messages between GPUs | CARD (the light lanes) or COMMON (standard network methods) | if the per-step message delay halves: +33% / +26% / +19% decode tokens/s; more memory bandwidth (10-16x) adds only +6% / +5% / +3% | model sensitivity only; the real gain depends on the method | CARD L1 | Flagship |
| 10 | Heat store (M2) window 50 / 60 K (40 tested) | the | +7% / +4% / +3% (50); +14% / +7% / +7% (60); with 12 h charge and no foam: +0.4% / +14.4% / +13.8% | today; needs a hotter source | CARD T1 | All-the |
| 11 | Hull (PPA-3) faces 1.5 mm and 60% composite | the | +10.6% (all cases); either alone +5% | today; dent, puncture and fatigue not modeled | CARD H1 | All-the |
| 12 | M6 base plate if 5 mm Cu-diamond can't be made | COMMON (in the cooling stack) | vs the 5 mm result: 4 mm -14.5%, 3 mm -30%, 2 mm -47%, copper 5 mm -67% to -72% (all still above the 3 mm copper baseline except copper) | 3-4 mm Cu-diamond is more likely buildable; maker check needed | CARD P1 | Flagship = thickest confirmed; common-replacement = copper + vapor plate |
| 13 | Counting security value in the AI score | CARD | changes ranking, not speed: secure link and timing cost ~0.2% speed today | - | CARD Q1 | - |
| 14 | BAs film instead of the AlN film (now allowed) | COMMON | tower +0.0% / +0.1% / +0.2% | lab-only today (no wafer-scale supply) | report only | Not flagship now (adds nothing measurable) |
| 15 | Freezer-style cooling deeper than 20 K (25, 30 K) | the | +0.4% worst (train / prefill only), 0 elsewhere | today | report only | No |
| 16 | Memory attach power at half or double | model gap | -0.5% to 0 | - | report only | - |
| 17 | Swiftforge (PPA-6) mold reuse 400 / 500 | the | +0.5% / +0.9% | today | report only | No |
| 18 | Wellspring (PPA-4), M4 surface, M7 link: past the edges | the | 0.0-0.2% | - | at their best already | - |

**Two checks were run on every simulated item.** Lane A is Syldrun coordinate descent, started from the saved best and from the baseline. It was cross-checked by an exhaustive scan of the extended space (group-2 items) or a local exhaustive scan (combine: freezer x paste x base x pykrete x memory multiple, around the saved best). Lane A equaled the exhaustive best on every combine cell and on 10 of 12 group-2 items. On M1 and M2, Lane A from the saved start missed the jump to a new fluid or window that the exhaustive scan found, so the exhaustive value is reported. That's a note for Syldrun (more multi-start points for these two).

## 2. Model gaps and weak spots found (no gain claimed)

- **M1 coolant.** The +95% (middle) in the extended space needs water with a 30 K rise at 4 m/s. Each change alone gives 0 or a loss. The score doesn't limit chip temperature or channel wear, so this is a model gap, not a result. The next check adds a chip-side temperature limit before any card.
- **Tower model above 3 W/K side conductance** is extrapolated (calibrated at 2 W/K). This applies to the vapor-chamber wall and the best-case stacked sheets.
- **Range-edge items (2-5, 10, 11)** are bigger-is-better within the model. Room, interior space, dents and supplier limits aren't scored, which is why each one is a card.
- **TS-M08 switching paste** works as a thermal switch (cold start, reverse mode). No score counts that yet. Next check.
- **Lock pass** for the game-board mazes (#1021) and cipher encasing (#0965) as their own layers isn't simulated yet; they're still covered only by the generic maze and key-store layers. Worst attack classes now: insider / key theft and denial of service (light profile, worst case 91.8% hold). Next check.
- **Qubit and quantum parts.** Only linked holders add throughput (up to +1.5% worst). The photon source, selectors and sensing have no throughput mapping in the words, and nothing new was found there.
- **CPU core and brains** are worth 0-6% and sit at their plateau. No untried combo moved them.
- **5 mm Cu-diamond plate** still has no maker confirmation (item 12).

## 3. Supply-chain and build-speed notes (A)

| Item | Supply | Build speed |
|---|---|---|
| Graphite sheet 25-100 um | catalog parts from Japanese makers (allied); synthetic film, not mined graphite | weeks (stock sizes 10, 17, 25, 40, 50, 70, 100 um) |
| Stacked graphite | same sheets + thin bonding | weeks; bond quality sets the result |
| Vapor-chamber side wall | thin vapor chambers are made in volume for phones (mostly Taiwan / China); tower-shaped parts would be custom | months (custom tooling) |
| AlN film + Cu pillars | AlN sputter targets and copper pillar processes are widely available (US, Japan, EU) | months (process tuning in a bonding line) |
| TS-M01 aligned-flake paste | flakes + paraffin are cheap; field alignment is custom | weeks to months (lab batch) |
| BAs film | lab-only, no commercial supply | years |
| Cu-diamond plate 3-5 mm | a few specialist makers; 5 mm at full area unconfirmed | months; maker check first |
| Sodium-ion cells (PPA-1) | growing supply, mostly Asia; some allied lines starting | months |
| Lighter solar arrays (PPA-5) | few suppliers at >140 W/kg | year-scale |
| Aerographite / aerogel covers | aerogel blankets in volume; aerographite small-scale | aerogel weeks; aerographite slow |

## 4. Tree flags (for later; no tiers built now)

- **Flagship (best of the best, the or COMMON):**
  - vapor-chamber side wall if a maker confirms, otherwise 3 x 25 um stacked or 50-70 um graphite;
  - the AlN film + Cu pillars;
  - TS-M01 top paste;
  - thickest confirmed Cu-diamond plate;
  - aerographite cover at the thickness the owner allows;
  - Pykrete envelope at the thickness the owner allows;
  - Lifehaven 900 kWh + 300 mm if the owner allows;
  - the lightest confirmed solar array class;
  - faster GPU-to-GPU messages if card L1 opens it.
- **All-the lesser tree:**
  - the saved 25 um wrap (note: the 25 um figure first appeared in an optional draft and was saved in the files);
  - AlN film + Cu pillars;
  - TS-M01 and [REDACTED media A] pastes;
  - the cover, envelope and battery sizes as picked;
  - BAs stays out.
- **Common-replacement lesser tree (from just under to a bit over today's level, still worth it):**
  - 40-50 um catalog graphite sheet (+7% to +12%);
  - copper 25 um + graphite 25 um laminate (+6% C1 middle, about a 40 um sheet);
  - 100 um copper foil wrap (1.64 W/K, just under today's 2.0 W/K: only where graphite supply is a problem);
  - copper + vapor base plate in place of Cu-diamond;
  - standard liquid-metal paste in place of TS-M01 (-1.5% C1 middle);
  - catalog aerogel in place of aerographite (cover +160% vs +280%).

## 5. Optional-only ideas

Two placement ideas that came only from me went into the new sealed numbered-choice file SEALED-IMPROVE-1-CHOICES-2026-11-19.md. They aren't in any baseline. Everything else above is the or a standard COMMON material or method.

## 6. What can still be improved after this (for check 2)

1. Add a chip-temperature limit to M1 and re-run the coolant (model gap).
2. Score TS-M08 as a thermal switch (cold start, reverse mode).
3. Run the lock pass with game-board mazes and cipher encasing as their own layers.
4. After cards W1 to W3 and P1: re-run the final combine with the picked wrap, film, paste and plate, so the memory tiers carry the new tower heat into tokens/s.
5. After card L1: model the GPU-to-GPU message path (the lanes or the common method) with worst / middle / best.
6. Add room and interior-space limits to the PPA-1, PPA-2 and M3 scores so the range edges stop being bigger-is-better.
7. Give Syldrun more multi-start points on M1 and M2.

## 7. Files

- Scripts and data: work-improve-2026-11-19/ (graphite_test.py, tower_pkg.py, common_wrap.py, combine_ext.py, g2_ext.py, card_opts.py; ck/*.json)
- GRAPHITE-THICKNESS-TEST-2026-11-19.md
- CARDS-ROUND-IMPROVE-1-2026-11-19.md
- IMPROVEMENTS-CHECK-1-SUMMARY-2026-11-19.pdf (one page)
- Nuclear: NUCLEAR-IMPROVE-CHECK-1-SECURE-2026-11-19.md (separate)
- Sealed: SEALED-IMPROVE-1-CHOICES-2026-11-19.md

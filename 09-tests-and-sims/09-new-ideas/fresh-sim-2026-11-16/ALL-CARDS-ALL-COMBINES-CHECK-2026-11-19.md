# All cards, all combines: check 2 (19 Nov 2026)

Private to the project. Check only: no baseline, results or claims file changed. Labels: **the** (the words or the parts), **COMMON** (public material or method, allowed 19 Nov), **optional-engineering** (an optional idea or value; details only in the sealed file). (A) marks a stand-in assumption. Nuclear is kept in its own secure files and isn't in this report.

## Plain summary

- **Your best is not hurt by anything.** Every optional-engineering or uncertain item was run on its own, added on top of your the-only best. None of them lowers any the-only score. Where one would raise a score, it goes into a tree as a choice (see the iffy table). Your own best stays the same.
- **Flagship (best of the best, the or common): decode-70B, free tier, middle case is x6.40 vs today's x4.60 (+39%).** Worst and best cases: x5.17 / x8.18 (+20% / +55%). The the-only best is x5.13 (+12%). Adding the iffy items doesn't raise the flagship at all, and neither does leaving out [REDACTED media A].
- **The new flagship gains come from two commons:**
  - the vapor-chamber wall on 4 sides (W3-B, COMMON, maker-unconfirmed);
  - message path D (L1-D: the light lanes plus a common in-network method). This one needs a prior-art check against MOSAIC.
- **Best pick per card** (gains are worst / middle / best vs today's option):

| Card | Best option | Gain | Label | Note |
|---|---|---|---|---|
| W1 graphite sheet | 50 µm (3×25 stacked only adds in the best case) | combine +5.9 / +12.0 / +18.7% (median over workloads) | COMMON + the | 70 µm = 50 µm; 40 µm about half |
| W2 sides | keep all 4 sides | 2 sides -6.4 / -6.6 / 0% | the | don't take 2-side |
| W3 wall | vapor-chamber wall, 4 sides | +25.8 / +50.7 / +77.6% median; decode-70B free +4.3 / +10.3 / +21% | COMMON | maker check |
| P1 baseplate | 5 mm Cu-diamond | +200 / +235 / +259% vs the 5 mm Cu | uncertain provenance (sealed) | the-only stays Cu 5 mm |
| L1 message path | D (both) | decode-70B free +15.3 / +28.7 / +34.5%; B alone +5.5 / +12.2 / +16.3% | the (B) + COMMON (C) | MOSAIC, in-network prior art |
| C1 cover (with room limit) | 300 mm | -4.8 / +11.8 / +24.4% | the | 400 mm loses in worst and middle now |
| V1 PPA-1 (with room limit) | 800+250 | +4.4 / +3.1 / +2.4% (900+300: +5.2 / +3.3 / +2.3%) | the | gain shrank from +16% once the room limit was added |
| I1 PPA-2 (with room limit) | 500 mm | +41.9 / +41.9 / +41.9% (400: +22%) | the | still best |
| H1 PPA-3 | D (1.5 mm, 60%) | +10.6 / +10.6 / +10.6% | the | |
| S1 PPA-5 | 160 | +26.3 / +24.9 / +24.3% (140: about +13%) | the | |
| T1 PPA-4 / heat store | 60 | +14.2 / +12.0 / +11.2% the-only (50: +7 / +6 / +6%) | the | |
| Q1 weighting | speed: no secure link; equal and security-first: secure link + timing | secure link costs 0.2% speed and cuts risk to 0.45x (A) | the | all three weightings scored |

- **Room limits now in (A):**
  - M3 cover best is aerogel 300 mm in the middle case (200 / 300 / 400 across the cases);
  - PPA-1 best is Na-ion, 900, PIR 100 mm;
  - PPA-2 keeps 500 mm;
  - M1 with chip-temperature and speed limits picks K-formate at 20 K and 2 m/s in the middle case (water at 25 K and 4 m/s in the best case).
- **TS-M08 as a thermal switch:** at its 138 °C switch point it never turns on in normal use, so it scores 0 there. It only fits as an over-temperature release. A common 62 °C alloy version scores +5.9 / +5.2 / +2.8% PPA-1 hours.
- **Lock pass with game-board mazes (#1021, #1022) and cipher encasing (#0965) as separate layers:**
  - Encasing helps: +0.2 / +3.5 / +3.3% (max-hold), 0 / +4.3 / +5.3% (balanced), 0 / +1.2 / +7.2% (light).
  - Unlock-only-from-main-servers wins in the best case.
  - The worst case is limited by denial of service, so neither layer helps there.
  - Game boards are never picked: they overlap with the mazes already in the stack and add overhead (A).
- **What can still be improved:**
  1. a real maker quote for the vapor-chamber wall;
  2. measured k for 50 / 70 µm sheets in the stack;
  3. a measured message-path latency split;
  4. room limits taken from the real enclosure drawing;
  5. a lower switch point for TS-M08 (the alloy choice);
  6. a game-board layer that doesn't overlap the mazes;
  7. the M7 and M3 scores without the optional-engineering items (the-only stays at Al wire and aerogel).
- **For a lawyer to check:** see section 6. The main ones are inventorship of the optional-engineering items and picks, MOSAIC and in-network prior art, and the maker-unconfirmed items.

## 1. Combine (all knobs, all card options): top results vs today

Settings: Syldrun Lane A multi-start (saved best, baseline, 10 random) plus an exhaustive local scan over tower × message path × secure link × memory × multiple × base. That's 216 cells per run. Lane A matched the exhaustive best in 216 / 216 cells, 216 / 216 (the-only), 215 / 216 (iffy) and 215 / 216 (no [REDACTED media A]).

| Run | decode-70B free (w / m / b) | vs today | train / prefill (free, m) |
|---|---|---|---|
| Flagship (the + common) | x5.17 / x6.40 / x8.18 | +20 / +39 / +55% | x2.88 (+4%) |
| The only | x4.61 / x5.13 / x6.01 | +7 / +12 / +14% | x2.78 (0%) |
| With iffy items too | x5.17 / x6.40 / x8.18 | same as flagship | same |
| No [REDACTED media A] | x5.17 / x6.40 / x8.18 | same as flagship | x2.88 |

- **Other workloads at the flagship** (free tier, middle case): decode-405B x4.02 (+30%), MoE-671B x5.13 (+53%).
- **Weightings** (decode-70B, free, middle):
  - speed: x6.40, energy per token +87%;
  - energy: x6.39, +12%;
  - equal: x6.39, risk 0.023;
  - security-first: x6.31, risk 0.023.
- **Model note (A):** a better tower raises package bandwidth, and that raises the delivered multiple even in the "m = 1" tier (x2.10 middle). This needs a check on real hardware.

## 2. Group 2 with room limits (exhaustive truth; Lane A matched it on 39 / 39 items in every run; M1 and M2 got 40 extra starts)

The-only bests:

| Item | Best (middle case) | Score w / m / b |
|---|---|---|
| M1 coolant | K-formate, 20 K, 2 m/s | 62.7 / 81.0 / 257.4 |
| M2 heat store | NaAc 60 | 450 / 523 / 560 |
| M3 cover | aerogel 300 | 65.1 / 162 / 374 |
| M4 surface | basalt dust 70 | 707.6 |
| M5 structure | CFRP | 0.45 / 0.51 / 0.54 |
| M6 baseplate | Cu 5 mm | 0.027 / 0.034 / 0.038 |
| M7 superconductor link | Al 40 | 0.074 / 0.093 / 0.106 |
| PPA-1 | 900, Na-ion, PIR 100, zeolite | 73.5 / 116 / 153 |
| PPA-2 | nanocellulose 10, aerogel 500, ammonia | 4.72 / 10.99 / 17.94 |
| PPA-3 | Al 1.5, foam glass 100 | 2.25 / 2.56 / 2.73 |
| PPA-4 | 55 / 1.0 / 70 / 5 / 2 | 1.27 / 1.28 / 1.28 |
| PPA-5 | 65, white paint, 160 | 0.101 / 0.120 / 0.129 |
| PPA-6 | 4–6 / 0.95 / 500 | 0.217 / 0.323 / 0.403 |

## 3. Iffy items: the best affected? and tree

| Item | Label | The best affected? | Would it raise the flagship? | Tree |
|---|---|---|---|---|
| SI1-1 sealed placement | optional-engineering | No | No (the common vapor wall beats it) | common-replacement lesser |
| SI1-2 sealed placement | optional-engineering | No | No (the common vapor wall beats it) | common-replacement lesser |
| Aerographite | optional-engineering pick | No | Yes, in one item | common-replacement lesser (flagship only if you choose it) |
| BAs film | COMMON (lab-only) | No | No (ties AlN) | common-replacement lesser |
| Old diamond-like stand-in | optional-engineering value | No | No (ties) | none (drop) |
| [REDACTED media A] | optional-engineering pick | No | No (flagship same without it) | common-replacement lesser |
| [REDACTED media B] | optional-engineering pick | No | Slightly | common-replacement lesser |
| Radiative film | optional-engineering pick | No | Tiny | common-replacement lesser |
| Superconductor wire (3 kinds) | optional-engineering pick | No | Yes, in one item | common-replacement lesser (flagship only if you choose it) |
| Cu-diamond | uncertain provenance | No | Yes, in one item | flagship candidate as a COMMON, after a lawyer check; else common-replacement lesser |
| Cold-stage placement B | derived from the | No | Already in (earlier result) | all-the lesser (lawyer check) |
| TS-M-media recipes | derived | No | Not in the combine | all-the lesser (lawyer check, trade secret) |
| Nanofluids | optional-engineering | No | Comparison only | none |
| 25 µm value | first drafted, saved in the files | No | No (50 µm is better) | flagship uses 50 µm (COMMON) |

Details are only in SEALED-IFFY-CHECK-2026-11-19.md.

## 4. Tree candidates (to build later)

| Tree | Candidates | Supply chain and build speed |
|---|---|---|
| Flagship | vapor-chamber wall (4 sides); 50 µm graphite; the AlN+Cu + TS-M01 parts; message path D; C1 300; I1 500; S1 160; T1 60; H1 D; secure link + timing for the security weightings | vapor-chamber walls are custom (long lead, maker check); graphite sheet is off the shelf; the in-network method is common switch firmware |
| All-the lesser | T1 the parts at 25 µm; message path B; the-only group 2 bests; cold-stage placement B; TS-M-media | the parts; fastest to file |
| Common-replacement lesser | SI1-1, SI1-2, 70 µm and 3×25 graphite, BAs, [REDACTED media A], [REDACTED media B], radiative film, superconductor wires, aerographite; Cu-diamond if not flagship; a common 62 °C switch alloy | BAs is lab-only; Cu-diamond is a specialty supplier; aerographite is small-batch |

## 5. Still to improve
Same as the summary list (items 1–7).

## 6. LAWYER-CHECK

| Topic | Items | Check |
|---|---|---|
| Inventorship | SI1-1, SI1-2, stand-in value, 25 µm draft value, [REDACTED media A], [REDACTED media B], aerographite, radiative film, superconductor wires, TS-M-media recipes, cold-stage B, picks made from optional design choice lists | who conceived each; keep the sealed list |
| Prior art | MOSAIC (optical GPU-to-GPU links, message path B); in-network reduction methods (path C); Maia / Microsoft rack power control; microfluidic chip cooling (Microsoft, TSMC, IBM); copper sidewall heat paths (JSTS 2025 FEA); vapor chambers; Field's-metal switches (TS-M08 common version) | novelty and obviousness |
| Trade secret vs patent | TS-M-media recipes; lock layers (encasing, server-only unlock, mazes) | which to keep secret |
| Maker-unconfirmed | vapor-chamber wall, 5 mm Cu-diamond, BAs film, solar > 140 W/kg, 50 / 70 µm k in the stack | quotes and datasheets |
| Safety | ammonia (PPA-2), M1 chip and speed limits, TS-M08 over-temperature use, cipher encasing must sit on top of vetted modern encryption (classical ciphers alone are broken) | margins and codes |

## 7. Files
- Work folder: work-check2-2026-11-19/ (pkg_variants.py, g2_check2.py, combine_all.py, combine_cards.py, lock_pass.py, g2_analyze.py; ck/*.json)
- Sealed: SEALED-IFFY-CHECK-2026-11-19.md
- PDF: ALL-CARDS-ALL-COMBINES-CHECK-SUMMARY-2026-11-19.pdf

# RESULTS- — full everything run (all items #1–#381, Q1–Q57, Q-HEAT-SPLIT)

**PRIVATE. the project, sole inventor. NOT A FILING. Nothing filed, sent, paid or contacted.** Written (America/Los_Angeles).

Labels: **BENCH** = measured on this box (CPU, Qwen2.5-0.5B-Instruct; indicative, not full scale). **quote** = public source. **derived** = arithmetic on quotes. **sim** = first-order model with ASSUMED inputs (flagged). **tag model** = combine score, a pointer, not performance. No over-unity; Carnot applies. Secrets, military and nuclear stay private as pointers only. optional suggestions are only in `sealed/OPTIONAL-IMPLEMENTATIONS-.md`.

## The words (verbatim)


## 1. Plain summary
- The full run covered all 381 inventions rows (all in the combine), every registered sim, the whole (3102 entries through), and queue items Q1–Q57 plus Q-HEAT-SPLIT. Combine: 2,576 items, 6,633,200 pairs both ways, all scored, 0 skipped, 314,581 low pairs cycled back.
- **CUDA (Q57, BENCH):** see §2. The hybrid/gap versions beat PUBLIC query-aware on perplexity in 2 of 4 wikitext settings, both at lookahead 4 and by small margins (0.03–0.12 perplexity). At lookahead 1 neither beats it. On GSM8K: hybrid 39.5%, gap 41.0%, query-aware 40.0%; gap+KV3 42.0% vs query-aware+KV3 43.5%. All of these are inside noise, so this bench shows no clear win and no clear loss.
- **Memory sticks #378 (derived/sim):** path C (public DDR5 stick + the towers on the package) is the only one that fits as-is. Path B (CXL plug-in) is closest for the store: the smallest modeled parts need about a 1.6–5× power cut for a 75 W add-in-card slot, or 1.8–5.7× for E3.L 2T (70 W). Path A (standard DDR5 stick) needs about a 21–68× cut. With Syldrun gating at an ASSUMED 50–70% duty, those cuts shrink by 30–50%, but Syldrun cannot raise the slot limit. Every stick path is link-limited (31.5–63 GB/s), so the sticks are capacity/buyer tiers, not bandwidth tiers.
- **Heat split cells #379 (derived/sim), both heat types equally:** chip/rack heat (40–100 °C) has a Carnot ceiling of 4.8–20.1% and about 0.5–4.9% with a thermoelectric skin (sim). Engine/exhaust heat (250–600 °C) has a ceiling of 43–66% and about 5.4–19.9% (sim). Recovery pays its own overhead only above about 100 W–10 kW of chip heat, or 25–930 W of exhaust heat. So **larger, steadier, hotter things benefit most** (holds). Items under the best can close only a gap of a few percent with chip heat (rack mid +2.3%), but up to about 12–20% with exhaust heat.
- **Paths :** full-pipe top-vented stacking gives the best recovery outlet (2.6–3.8% TE, sim). The all-light path and jumping make less heat to begin with, and that still beats recovering it.
- **All the mats for ion steering:** 99 mat entries screened. 26 are possible low-temperature ion/proton hosts (chip-heat lane), 3 are oxide hosts that only work in the exhaust lane, 1 already carries ions, 18 are electrode/spreader/skin roles, 2 are magnetic, 8 are film/coating, 23 are unknown, and 18 are named only (private). All of these are class flags, not measurements, and all need bench.
- **#379 applied to every row:** across rows #1–#381, 41 have a recovery lane that pays at sim-mid, 161 pay only in the best case, 15 do not pay (capsule/gate modes only), 134 make little waste heat (gates as modes only), and 30 are private. #380 rooms and #381 magnetism are modes on every row. I found no public work on altermagnets steering ions; it stays a long shot.
- **Re-runs:** 797 registered sims were pulled in. 723 library functions and 70 sandboxed scripts re-ran, and 22 outputs reproduced exactly. 3 differed only by later text or key additions (no shared number changed). 4 CPU benches were reused, and their baselines reproduced again here (query-aware 15.442 / 17.447).
- **No-misses:** 3102 messages checked; 2541 ideas, instructions or card answers found; 2534 already correct; 4 fixes; 6 messages newly logged, plus Q57 and 28 new knobs; 561 question/chat only. **138 message ids since were never logged in the words master.** I can't backfill them from here (see the cards section).

## 2. CUDA: Q57 hybrid and gap-targeted training vs PUBLIC query-aware (BENCH)
Same bench as (CPU, Qwen2.5-0.5B-Instruct, fp32; wikitext-2 6 train / 8 test windows of 1,024 tokens; GSM8K 200 test questions, seed 0; equal memory C + 32 recall slots). WITHOUT the whole Syldrun = PUBLIC methods only. WITH the whole Syldrun = the learned recall, used alone, as a hybrid, or gap-trained. The rest of Syldrun (control layer, observer, catch-net) has no measurable software effect on this CPU bench and stays needs_sim. No GPU was rented. Large-model and long-context tests are unbudgeted and need the OK for money.

Headlines (pre-picked = the variants chosen on the GSM8K TRAIN hold-out before any test result, so this is the fair comparison; negative = better than query-aware). Noise note: learned-alone re-measured 15.559 at C=128, d=1 vs 15.534 in with the same seed (thread-count float differences), so gaps under ~0.03 perplexity are noise:
- C=128, d=1: query-aware 15.442 | pre-picked hybrid HYB_A_m8 15.528 (+0.086) | pre-picked gap GAP_mass_m8 15.475 (+0.032) | learned alone 15.559
- C=128, d=4: query-aware 17.447 | pre-picked hybrid HYB_A_m8 17.382 (-0.065) | pre-picked gap GAP_mass_m8 17.354 (-0.093) | learned alone 17.750
- C=256, d=1: query-aware 14.091 | pre-picked hybrid HYB_A_m8 14.140 (+0.049) | pre-picked gap GAP_mass_m8 14.100 (+0.010) | learned alone 14.172
- C=256, d=4: query-aware 15.496 | pre-picked hybrid HYB_A_m8 15.469 (-0.028) | pre-picked gap GAP_mass_m8 15.509 (+0.012) | learned alone 15.690
- (best-of-12 on the test windows, optimistic because chosen after seeing the test result) C=128, d=1: query-aware 15.442; learned alone 15.559; best hybrid RRF_lag_A 15.508; best gap GAP_mass_m8 15.475
- (best-of-12 on the test windows, optimistic because chosen after seeing the test result) C=128, d=4: query-aware 17.447; learned alone 17.750; best hybrid HYB_C_m8 17.359; best gap GAP_top16_m8 17.325
- (best-of-12 on the test windows, optimistic because chosen after seeing the test result) C=256, d=1: query-aware 14.091; learned alone 14.172; best hybrid RRF_lag_A 14.096; best gap GAP_mass_m8 14.100
- (best-of-12 on the test windows, optimistic because chosen after seeing the test result) C=256, d=4: query-aware 15.496; learned alone 15.690; best hybrid HYB_A_m8 15.469; best gap GAP_mass_m8 15.509
- GSM8K HYB_A_m8: 39.5% (79/200) vs PUBLIC query-aware 40.0% (1 won / 2 lost, p=1.00)
- GSM8K GAP_mass_m8: 41.0% (82/200) vs PUBLIC query-aware 40.0% (3 won / 1 lost, p=0.62)
- GSM8K GAP_mass_m8+KV3: 42.0% (84/200) vs PUBLIC query-aware 40.0% (24 won / 20 lost, p=0.65) — fair comparison is PUBLIC query-aware+KV3 at 43.5%, so this is -1.5 points (inside noise)

### 2a. Wikitext-2 perplexity

**Budget C=128 of 1,024 tokens + 32 recall slots, lookahead 1** (BENCH, wikitext-2, 8 test windows; lower perplexity is better)

| Policy | Syldrun side | Perplexity | Lost attention mass recovered | Hit rate |
|---|---|---|---|---|
| lag | WITHOUT Syldrun (PUBLIC query-aware) | 15.442 | 35.2% | 38.9% |
| A_mass | WITH Syldrun (learned recall alone) | 15.559 | 35.5% | 40.3% |
| RRF_lag_A **(best hybrid)** | WITH Syldrun (hybrid / gap, Q57) | 15.508 | 35.4% | 39.7% |
| HYB_A_m8 | WITH Syldrun (hybrid / gap, Q57) | 15.528 | 35.5% | 39.9% |
| HYB_A_m16 | WITH Syldrun (hybrid / gap, Q57) | 15.557 | 35.5% | 40.2% |
| HYB_A_m24 | WITH Syldrun (hybrid / gap, Q57) | 15.558 | 35.5% | 40.3% |
| HYB_C_m8 | WITH Syldrun (hybrid / gap, Q57) | 15.537 | 35.4% | 39.7% |
| HYB_C_m16 | WITH Syldrun (hybrid / gap, Q57) | 15.661 | 35.3% | 40.1% |
| HYB_C_m24 | WITH Syldrun (hybrid / gap, Q57) | 15.672 | 35.3% | 40.3% |
| GAP_mass_m8 **(best gap)** | WITH Syldrun (hybrid / gap, Q57) | 15.475 | 35.4% | 39.7% |
| GAP_mass_m16 | WITH Syldrun (hybrid / gap, Q57) | 15.599 | 35.4% | 40.0% |
| GAP_mass_m24 | WITH Syldrun (hybrid / gap, Q57) | 15.688 | 35.2% | 40.2% |
| GAP_top16_m8 | WITH Syldrun (hybrid / gap, Q57) | 15.566 | 35.3% | 39.5% |
| GAP_top16_m16 | WITH Syldrun (hybrid / gap, Q57) | 15.732 | 35.0% | 39.8% |
| GAP_top16_m24 | WITH Syldrun (hybrid / gap, Q57) | 15.964 | 34.5% | 39.9% |

**Budget C=128 of 1,024 tokens + 32 recall slots, lookahead 4** (BENCH, wikitext-2, 8 test windows; lower perplexity is better)

| Policy | Syldrun side | Perplexity | Lost attention mass recovered | Hit rate |
|---|---|---|---|---|
| lag | WITHOUT Syldrun (PUBLIC query-aware) | 17.447 | 27.7% | 32.3% |
| A_mass | WITH Syldrun (learned recall alone) | 17.750 | 30.0% | 36.9% |
| RRF_lag_A | WITH Syldrun (hybrid / gap, Q57) | 17.394 | 29.5% | 35.4% |
| HYB_A_m8 | WITH Syldrun (hybrid / gap, Q57) | 17.382 | 29.0% | 34.3% |
| HYB_A_m16 | WITH Syldrun (hybrid / gap, Q57) | 17.550 | 29.6% | 35.6% |
| HYB_A_m24 | WITH Syldrun (hybrid / gap, Q57) | 17.663 | 29.9% | 36.5% |
| HYB_C_m8 **(best hybrid)** | WITH Syldrun (hybrid / gap, Q57) | 17.359 | 28.9% | 34.3% |
| HYB_C_m16 | WITH Syldrun (hybrid / gap, Q57) | 17.484 | 29.5% | 35.5% |
| HYB_C_m24 | WITH Syldrun (hybrid / gap, Q57) | 17.612 | 29.8% | 36.4% |
| GAP_mass_m8 | WITH Syldrun (hybrid / gap, Q57) | 17.354 | 28.9% | 34.2% |
| GAP_mass_m16 | WITH Syldrun (hybrid / gap, Q57) | 17.531 | 29.4% | 35.4% |
| GAP_mass_m24 | WITH Syldrun (hybrid / gap, Q57) | 17.730 | 29.7% | 36.3% |
| GAP_top16_m8 **(best gap)** | WITH Syldrun (hybrid / gap, Q57) | 17.325 | 28.8% | 34.1% |
| GAP_top16_m16 | WITH Syldrun (hybrid / gap, Q57) | 17.501 | 29.2% | 35.2% |
| GAP_top16_m24 | WITH Syldrun (hybrid / gap, Q57) | 17.650 | 29.2% | 35.9% |

**Budget C=256 of 1,024 tokens + 32 recall slots, lookahead 1** (BENCH, wikitext-2, 8 test windows; lower perplexity is better)

| Policy | Syldrun side | Perplexity | Lost attention mass recovered | Hit rate |
|---|---|---|---|---|
| lag | WITHOUT Syldrun (PUBLIC query-aware) | 14.091 | 37.4% | 24.5% |
| A_mass | WITH Syldrun (learned recall alone) | 14.172 | 37.8% | 24.9% |
| RRF_lag_A **(best hybrid)** | WITH Syldrun (hybrid / gap, Q57) | 14.096 | 37.7% | 24.7% |
| HYB_A_m8 | WITH Syldrun (hybrid / gap, Q57) | 14.140 | 37.7% | 24.8% |
| HYB_A_m16 | WITH Syldrun (hybrid / gap, Q57) | 14.175 | 37.8% | 24.9% |
| HYB_A_m24 | WITH Syldrun (hybrid / gap, Q57) | 14.172 | 37.8% | 24.9% |
| HYB_C_m8 | WITH Syldrun (hybrid / gap, Q57) | 14.127 | 37.6% | 24.6% |
| HYB_C_m16 | WITH Syldrun (hybrid / gap, Q57) | 14.202 | 37.5% | 24.8% |
| HYB_C_m24 | WITH Syldrun (hybrid / gap, Q57) | 14.223 | 37.5% | 24.8% |
| GAP_mass_m8 **(best gap)** | WITH Syldrun (hybrid / gap, Q57) | 14.100 | 37.7% | 24.7% |
| GAP_mass_m16 | WITH Syldrun (hybrid / gap, Q57) | 14.172 | 37.6% | 24.8% |
| GAP_mass_m24 | WITH Syldrun (hybrid / gap, Q57) | 14.267 | 37.4% | 24.9% |
| GAP_top16_m8 | WITH Syldrun (hybrid / gap, Q57) | 14.171 | 37.4% | 24.6% |
| GAP_top16_m16 | WITH Syldrun (hybrid / gap, Q57) | 14.271 | 37.1% | 24.7% |
| GAP_top16_m24 | WITH Syldrun (hybrid / gap, Q57) | 14.346 | 36.6% | 24.7% |

**Budget C=256 of 1,024 tokens + 32 recall slots, lookahead 4** (BENCH, wikitext-2, 8 test windows; lower perplexity is better)

| Policy | Syldrun side | Perplexity | Lost attention mass recovered | Hit rate |
|---|---|---|---|---|
| lag | WITHOUT Syldrun (PUBLIC query-aware) | 15.496 | 29.5% | 22.2% |
| A_mass | WITH Syldrun (learned recall alone) | 15.690 | 31.9% | 24.3% |
| RRF_lag_A | WITH Syldrun (hybrid / gap, Q57) | 15.522 | 31.2% | 23.5% |
| HYB_A_m8 **(best hybrid)** | WITH Syldrun (hybrid / gap, Q57) | 15.469 | 30.8% | 22.9% |
| HYB_A_m16 | WITH Syldrun (hybrid / gap, Q57) | 15.588 | 31.3% | 23.5% |
| HYB_A_m24 | WITH Syldrun (hybrid / gap, Q57) | 15.624 | 31.7% | 24.0% |
| HYB_C_m8 | WITH Syldrun (hybrid / gap, Q57) | 15.481 | 30.6% | 22.9% |
| HYB_C_m16 | WITH Syldrun (hybrid / gap, Q57) | 15.629 | 31.2% | 23.4% |
| HYB_C_m24 | WITH Syldrun (hybrid / gap, Q57) | 15.735 | 31.5% | 23.9% |
| GAP_mass_m8 **(best gap)** | WITH Syldrun (hybrid / gap, Q57) | 15.509 | 30.7% | 22.9% |
| GAP_mass_m16 | WITH Syldrun (hybrid / gap, Q57) | 15.682 | 31.2% | 23.4% |
| GAP_mass_m24 | WITH Syldrun (hybrid / gap, Q57) | 15.714 | 31.5% | 23.9% |
| GAP_top16_m8 | WITH Syldrun (hybrid / gap, Q57) | 15.527 | 30.5% | 22.8% |
| GAP_top16_m16 | WITH Syldrun (hybrid / gap, Q57) | 15.626 | 31.0% | 23.3% |
| GAP_top16_m24 | WITH Syldrun (hybrid / gap, Q57) | 15.763 | 31.2% | 23.7% |

### 2b. GSM8K (online decoding)
| Config | Syldrun side | Accuracy (BENCH, n=200) | vs PUBLIC query-aware: won / lost, sign-test p | Source |
|---|---|---|---|---|
| full | no eviction | 38.5% (77/200) | 1 / 4, p=0.38 | (reused, same seed/questions) |
| lag | WITHOUT Syldrun (PUBLIC) | 40.0% (80/200) | — | (reused, same seed/questions) |
| learned:A_mass | WITH Syldrun (learned) | 39.5% (79/200) | 1 / 2, p=1.00 | (reused, same seed/questions) |
| learned:C_topR | WITH Syldrun (learned) | 40.5% (81/200) | 1 / 0, p=1.00 | (reused, same seed/questions) |
| lag+KV3 | WITHOUT Syldrun + KV3 | 43.5% (87/200) | 26 / 19, p=0.37 | (reused, same seed/questions) |
| learned:A_mass+KV3 | WITH Syldrun + KV3 | 43.5% (87/200) | 26 / 19, p=0.37 | (reused, same seed/questions) |
| HYB_A_m8 | WITH Syldrun (Q57 hybrid) | 39.5% (79/200) | 1 / 2, p=1.00 | new |
| GAP_mass_m8 | WITH Syldrun (Q57 gap-trained) | 41.0% (82/200) | 3 / 1, p=0.62 | new |
| GAP_mass_m8+KV3 | WITH Syldrun (Q57 gap-trained + KV3) | 42.0% (84/200) | 24 / 20, p=0.65 | new |

### 2c. Offline held-out check used to pick the GSM8K configs
| Policy (offline, 8 held-out GSM8K-TRAIN sequences) | Hit rate | Lost attention mass recovered |
|---|---|---|
| lag | 50.53% | 64.42% |
| A_mass | 50.67% | 64.50% |
| C_topR | 50.68% | 64.12% |
| RRF_lag_A | 50.62% | 64.50% |
| HYB_A_m8 | 50.64% | 64.51% |
| HYB_A_m16 | 50.66% | 64.50% |
| HYB_A_m24 | 50.67% | 64.50% |
| HYB_C_m8 | 50.63% | 64.27% |
| HYB_C_m16 | 50.65% | 64.17% |
| HYB_C_m24 | 50.68% | 64.14% |
| GAP_mass_m8 | 50.62% | 64.51% |
| GAP_mass_m16 | 50.67% | 64.39% |
| GAP_mass_m24 | 50.69% | 63.90% |
| GAP_top16_m8 | 50.00% | 63.86% |
| GAP_top16_m16 | 49.42% | 62.94% |
| GAP_top16_m24 | 48.95% | 60.92% |

Picked on this TRAIN hold-out (never the test set): hybrid **HYB_A_m8**, gap **GAP_mass_m8**.

## 3. #378 plug-in memory stick: paths A/B/C, each with and without Syldrun (derived / sim)
| Path / slot | Slot budget (label) | Cut needed WITHOUT Syldrun (worst / mid / best) | Cut needed WITH Syldrun (ASSUMED duty) |
|---|---|---|---|
| A: DDR5 DIMM, ~5.9 W (derived) | | 67.8× / 24.2× / 20.8× | 67.8× / 17.0× / 10.4× |
| B: CXL E3.S, 25 W (quote) | | 16.0× / 5.7× / 4.9× | 16.0× / 4.0× / 2.5× |
| B: CXL E3.S 2T, 40 W (quote) | | 10.0× / 3.6× / 3.1× | 10.0× / 2.5× / 1.5× |
| B: CXL E3.L 2T, 70 W (quote) | | 5.7× / 2.0× / 1.8× | 5.7× / 1.4× / 0.9× |
| B: EDSFF connector max, 79.2 W (quote) | | 5.1× / 1.8× / 1.5× | 5.1× / 1.3× / 0.8× |
| B: add-in card slot, 75 W (quote; more with aux power) | | 5.3× / 1.9× / 1.6× | 5.3× / 1.3× / 0.8× |
| C: public DDR5 stick + the towers on the package | public stick unchanged | 1.0× (fits as-is) | 1.0× (Syldrun does placement/prefetch; needs bench) |

Max tower footprints by bare board area (derived, upper bound, one face): DIMM 24, E3.S 49, E3.L 62, AIC half-height 107, AIC full-height 301 (tower footprint 172.9 mm², sim). Tower height is not modelled (needs_sim). Link ceilings: PCIe 5.0 x8 31.5 GB/s, DDR5-5600 44.8 GB/s, PCIe 5.0 x16 63 GB/s (derived).
**Tier placement (test-chosen, all kept):** C tier = path A (DDR5 stick + bridge; biggest power cut). M tier = path B on EDSFF (E3.S/E3.L). P tier = path B on an add-in card, with path C (public stick + the on-package towers) kept as the fits-now option. Each path has a with-Syldrun and a without-Syldrun version, kept as separate tiers. Sources: Micron module guide Rev M 03/26; SNIA SFF-TA-1008 / KIOXIA E3 table; SMART/Microchip CXL form-factor brief; §8.

## 4. Heat-activated split cells #379, both heat types equally (derived / sim)
| Heat type | T hot (worst / mid / best) | Carnot ceiling | Thermoelectric skin (sim, ZT 0.5/1.0/1.5 ASSUMED) |
|---|---|---|---|
| Chip / rack | 40 / 70 / 100 °C | 4.79% / 13.11% / 20.1% | 0.49% / 2.38% / 4.91% |
| Engine / exhaust | 250 / 400 / 600 °C | 43.01% / 55.71% / 65.85% | 5.39% / 12.43% / 19.91% |

Cross-check: the FIT-MAP quotes off-the-shelf Bi2Te3 modules at 1.6% (ΔT 35 K), 2.3% (55 K) and 3.0% (75 K), and a lab thermally regenerative cell at 3.7–5.7% (10–60 °C).

** small vs large (sim; fixed recovery overhead 50/20/5 W ASSUMED):** breakeven heat load for chip/rack heat is 10110 / 841 / 102 W, and for exhaust heat 928 / 161 / 25 W. Net share of heat recovered, chip/rack mid: small device -17.621%, laptop -10.954%, 40 kW rack (ASSUMED) 2.329%, 1 MW site (ASSUMED) 2.377%. Exhaust mid: rack-size 12.375%.
**Re-score rule:** an item under the best can tie only if its energy gap is no bigger than the net recovery share. That means a few percent with chip heat, and about 5–20% with exhaust heat. Bigger gaps stay under the best but are kept as a new lane or coverage tier, as noted.
**Paths (sim, chip mid 70 °C + ASSUMED outlet rise):** all-light [2.38, 2.62, 2.86]%, full-pipe top-vented stacking [2.62, 3.09, 3.76]%, jumping [2.38, 2.52, 2.67]% (worst/mid/best). Ranking: stacking is best for recovery. The all-light path and jumping cut the heat at the source, which saves more than recovering it would.
**Gates:** heat (real); field / light / strain (real lab effects; a design tweak, not a switch at chip heat); new magnetism (#381, long shot, no public work on it). Ceramic ion cells below 100 °C are still not possible.

## 5. #380 Rubik's-cube rooms and #381 new magnetism
These were re-run from their registered runs (run-cube-all-cuda-crush-; run-altermag-c2c-), and the shared numbers reproduced exactly. Combine top partners (tag model) for #380: INV317, INV148, PSTACKROT1, PTHROTL1. For #381: INV275, INV261, HSYSCOOL1, PICK10. Room scavenger heat is a C-tier mode (chip heat only).

## 6. Combine and families (tag model, pointers only)
Hub-fair scorer used. top10 concentration 0.395 before, 0.161 after (no item above the ~40% flag). New-knob hub concentration is 0.571; the top hub is INV275, at 16 of 28 new knobs (below the 40% flag).
Whole-Syldrun sides (tag model): the ON knob has partner sum 3908.03 vs OFF 2061.83, with 2298 vs 1864 non-zero partners. Stick A with/without: 5493.41 / 4600.31; B: 4931.42 / 4600.31; C: 5030.53 / 4723.74. These come from tag overlap. They show coverage, not measured gain.

| Family | Rows | Best pick (tag-model pointer) | Score P (tag model) | Next 3 kept as modes |
|---|---|---|---|---|
| other | 218 | INV348 Backup tapped into the grid itself, double-connected, to han… | 27.261 | INV100, INV321, INV148 |
| cooling / heat | 36 | INV317 SEE-THROUGH + LOW-HEAT CRAFT AND ADAPTIVE SKINS (civilian si… | 25.368 | INV153, INV154, INV167 |
| light / optical | 36 | INV218 Inputs  photodiod… | 23.256 | INV380, INV236, INV235 |
| memory / store | 29 | INV247 Silicon applied to a storecell-feed or store-feed concept, o… | 23.799 | INV260, INV259, INV261 |
| Syldrun / security | 26 | INV295 FOOD SECURITY + SELF-SUFFICIENT FARMS: "Concepts to make sur… | 25.186 | INV275, INV192, INV258 |
| batteries / cells | 13 | INV269 BATTERIES, every type: each type usable as the-power sto… | 23.358 | INV284, INV279, INV340 |
| spider / hex family | 10 | INV331 Spider-family cleanup reused as biodiesel, fertilizer, or br… | 25.637 | INV072, INV322, INV305 |
| superunit / superlink | 4 | INV290 SURROUNDINGS MESH + OPT-IN OUTSIDE-SYSTEM HELP: the units in… | 21.423 | INV286, INV266, INV271 |
| CPU core | 3 | INV140 Hybrid of the CPU core, the hypervisor layer, and the virtua… | 23.355 | INV214, INV138 |
| GPU side | 2 | INV104 System-wide distributed cooling network: build the cooling s… | 21.891 | INV265 |
| qubit side | 1 | INV036 CPU plus core, and qubits invented from the words rel… | 19.517 | |

Full per-row table: `Q20-TABLE-.md` (rows #1–#381: best pick, modes, tier placement, heat lane, spec flags).

## 7. What changed vs the last run (full run, and the  bench)
- Rows: 377 → 381 (#378 sticks, #379 heat split cells, #380 cube rooms, #381 new magnetism). Items 2,536 → 2,576. Pairs 6,428,760 → 6,633,200. Words entries 2,951 → 3102.
- New: Q57 CUDA hybrid and gap training (BENCH); whole-Syldrun ON/OFF on every software item; sticks A/B/C × Syldrun; #379 on every row with both heat types; all mats screened; re-score rule.
- Every registered sim was re-run this pass (797). only listed them.
- CUDA vs: see §2. The baselines reproduced exactly.
- Errata appended (with backups): FIT-MAP.md (card answers) and RESULTS-.md (A/B/C answer).

## 8. Limits
One small model on CPU, one seed, n=200. Gaps under about 6 points on GSM8K are inside noise. Stick figures use public slot limits, and the part watts come from earlier screens/sims. Heat figures are Carnot plus a thermoelectric formula with ASSUMED ZT, loads and overhead. The mats screen is keyword-class only. The combine is a tag model. Nothing here is a claim figure.

## 9. Files
RESULTS-.md/.pdf; Q20-TABLE-.md; INCLUSION-MATRIX-.md +.csv; SIM-COVERAGE-.md; NO-MISSES-.md; SKIPPED-AND-LOW-RANKED-.md; SAFE-SUMMARY-.md; CHANGELOG-.md; sealed/OPTIONAL-IMPLEMENTATIONS-.md; step4/*.json; bench/ (Q57 scripts, data, logs); CHECKSUMS-START/END; SNAPSHOT tarball.

Nothing was filed, sent, paid or contacted.

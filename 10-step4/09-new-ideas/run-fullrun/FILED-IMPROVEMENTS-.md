# FILED-IMPROVEMENTS- — did filed items improve with the new additions?

**PRIVATE. the project, sole inventor. NOT A FILING. Nothing filed, sent, paid or contacted.** Written (America/Los_Angeles). Answers: "?"

No figures were invented. Every before/after below is taken from existing run outputs. Where the same metric was not measured in an earlier run, that is stated. Filing map is from `chain-coverage-/CHAIN-LEDGER-.csv` (rows #1–#377; `filed_status` is auto term-match, counsel to confirm). Later extracts in `run-gpu-block-/scratch/filedtxt/` were used only to confirm app families. The ledger does not include rows #378–#381 (those are unfiled new rows). Some later PN-8 family packets may cover items the ledger still marks GENERAL; that is noted, not re-judged here.

Labels: **BENCH** = measured on this box (CPU, Qwen2.5-0.5B-Instruct; indicative, not full scale). **sim** / **derived** = model with ASSUMED inputs (flagged). **tag model** = combine overlap score, a pointer, not performance. Carnot applies; no over-unity.

New additions in the run: #378 memory stick, #379 heat split cell, #380 Rubik's-cube rooms, #381 new magnetism, CUDA hybrid and gap-trained recall (Q57), all-mats ion screen, heat paths, and). Bloom-type fuel-cell thinking is what led to #379; this run did not produce a separate Bloom-combo metric on filed items.

## Short answer

Existing scored sims and benches for already-filed items were **not improved**. 797 registered sims were re-run; shared numbers that already existed, including #210's heat-recovery sim, **reproduced exactly**.

What is new is mostly **add-on models**, not a better score on the same old test:

- For **large** filed items, a new #379 thermoelectric-skin model says recovery can pay at mid: about **2.329%** of chip/rack heat, or about **12.375%** of exhaust heat (sim, net of ASSUMED overhead). That is a new figure, not a re-score of an earlier per-item sim, except as compared with the older #210 model below.
- For **mid-size and small** filed items, that same new model says chip-heat recovery **does not pay at mid** (net −10.954% mid-size, −17.621% small). Under this stricter net-of-overhead model, mid-size filed items look **worse** than the older #210 sim, which did not subtract recovery overhead.
- **CUDA hybrid / gap-trained recall** (BENCH) beats the earlier Syldrun learned-alone numbers in some long-look-ahead settings, and twice edges the public method, but every gap is inside noise.
- **#378 sticks** are a new unfiled buyer form. Filed Syldrun can shrink the modeled power cut (sim, ASSUMED 50–70% duty). Path C already fitted without that. Existing #7 package scores were not re-measured as improved.
- **#380 / #381**, the mats screen, and tag-model partner scores are **not** performance improvements.

## 1. What did not change (reproduced exactly)

| Item | Filed app (ledger) | Metric | Earlier run | | Kind |
|---|---|---|---|---|---|
| #210 heat-helps-conversions | PPA-FS-D 64/205,065 | % of waste heat turned back into work | allsims- LIB-heat_recover: **3.15 / 7.16 / 14.78** (worst/mid/best). Inputs: T_hot 60/90/150 °C, T_cold 25 °C, real fraction 0.3/0.4/0.5, "Carnot x real fraction." | Same **3.15 / 7.16 / 14.78** (REGISTRY-RERUN-.json) | sim |
| #85 shared power buffer | Ledger: GENERAL in PPA-17 64/206,028 (later extract PN-8D also names this family; counsel to confirm) | Share of buffer size saved by pooling | LIB-pooled_buffer: **0.5 / 0.75 / 0.88** | Same **0.5 / 0.75 / 0.88** | sim |
| Other registered library sims (harvest density, site recapture, waste-heat reuse as cabin/de-ice heat, and the rest of the 797) | various filed families | their original units | prior library / script values | 723 library functions and 70 scripts re-ran; **22 outputs reproduced exactly**; 3 differed only by later text or key additions (**no shared number changed**) | sim / script |
| #380 cube rooms and #381 new magnetism | unfiled new rows; earlier registered runs only | shared numbers from run-cube-all-cuda-crush- and run-altermag-c2c- | those runs | reproduced exactly | sim (pointers) |
| CUDA baselines | Syldrun software bench; learned recall is the method from /. Control layer #40 is filed in PPA-FS-F 64/205,084. Whether learned recall itself is in a filed claim is for counsel. | Public query-aware perplexity | C=128 d=1 **15.442**; C=128 d=4 **17.447** | same baselines reused | BENCH |

So the full run did **not** raise the already-on-file scores for #210, #85, #380, #381, or the older CUDA public/learned-alone baselines.

## 2. Real before/after on the same metric

### 2a. CUDA hybrid and gap-trained recall vs earlier Syldrun learned-alone, and vs the public method (BENCH)

Same small CPU model as (Qwen2.5-0.5B-Instruct, fp32, wikitext-2, 8 test windows; GSM8K n=200, seed 0). New piece = Q57 hybrid and gap training. Fair comparison uses the pre-picked variants (HYB_A_m8 and GAP_mass_m8), chosen on a train hold-out before test. Lower perplexity is better. Gaps under about **0.03** perplexity, and under about **6 points** on GSM8K, are inside noise (RESULTS-.md §2 and §8).

**Wikitext-2 perplexity (pre-picked):**

| Setting | Public query-aware (WITHOUT Syldrun) | Filed-side prior: learned recall alone (/) | New hybrid HYB_A_m8 | New gap GAP_mass_m8 | Better than public? | Better than learned-alone? |
|---|---|---|---|---|---|---|
| C=128, lookahead 1 | 15.442 | 15.559 | 15.528 | 15.475 | No (hybrid +0.086, gap +0.032) | Yes, small (gap −0.084 vs learned) |
| C=128, lookahead 4 | 17.447 | 17.750 | 17.382 | 17.354 | Yes, small (hybrid −0.065, gap −0.093) | Yes (about −0.37 to −0.40 vs learned) |
| C=256, lookahead 1 | 14.091 | 14.172 | 14.140 | 14.100 | No (hybrid +0.049, gap +0.010) | Yes, tiny |
| C=256, lookahead 4 | 15.496 | 15.690 | 15.469 | 15.509 | Hybrid only, tiny (−0.027); gap is slightly worse (+0.012) | Yes vs learned |

**GSM8K accuracy (n=200):**

| Config | Score | vs public 40.0% (80/200) | vs learned A_mass 39.5% (79/200) | Kind |
|---|---|---|---|---|
| Public query-aware (reused) | 40.0% (80/200) | — | — | BENCH |
| Learned alone A_mass (reused) | 39.5% (79/200) | 1 won / 2 lost, p=1.00 | — | BENCH |
| Learned alone C_topR (reused) | 40.5% (81/200) | 1 won / 0 lost, p=1.00 | — | BENCH |
| New HYB_A_m8 | 39.5% (79/200) | 1 / 2, p=1.00 (no gain) | equal to A_mass | BENCH |
| New GAP_mass_m8 | 41.0% (82/200) | 3 / 1, p=0.62 | +1.5 points vs A_mass, +0.5 vs C_topR | BENCH |
| Public + KV3 (reused) | 43.5% (87/200) | — | — | BENCH |
| New GAP_mass_m8 + KV3 | 42.0% (84/200) | vs public alone 24 / 20, p=0.65; **vs public+KV3: −1.5 points** | +2.5 vs A_mass | BENCH |

Honest read: the new training can beat learned-alone, and twice slightly beats the public method on long lookahead, but **nothing here is a clear win**. Gap+KV3 is slightly worse than public+KV3.

### 2b. #378 stick power-cut, with vs without Syldrun (sim / derived)

This compares two new sides of the **unfiled** #378 stick. "Without Syldrun" matches the earlier finding that the already-modeled parts do not fit a standard DDR5 slot as-is (no ×-cut was published in §8; the × figures were first computed in). With-Syldrun uses an **ASSUMED 50–70% duty**. Syldrun cannot raise the slot watt limit. Unit = power cut still needed to fit the slot (×; ≤1.0 means it fits). Path C is 1.0× either way (fits as-is).

| Path / slot | Cut WITHOUT Syldrun (worst / mid / best) | Cut WITH Syldrun (worst / mid / best) | Change at mid / best | Kind |
|---|---|---|---|---|
| A: DDR5 DIMM, ~5.9 W (derived) | 67.8× / 24.2× / 20.8× | 67.8× / 17.0× / 10.4× | mid 24.2→17.0; best 20.8→10.4; worst unchanged | sim |
| B: CXL E3.S, 25 W (quote) | 16.0× / 5.7× / 4.9× | 16.0× / 4.0× / 2.5× | mid 5.7→4.0; best 4.9→2.5 | sim |
| B: CXL E3.S 2T, 40 W | 10.0× / 3.6× / 3.1× | 10.0× / 2.5× / 1.5× | mid 3.6→2.5; best 3.1→1.5 | sim |
| B: CXL E3.L 2T, 70 W | 5.7× / 2.0× / 1.8× | 5.7× / 1.4× / 0.9× | mid 2.0→1.4; best 1.8→0.9 (best fits) | sim |
| B: EDSFF connector max, 79.2 W | 5.1× / 1.8× / 1.5× | 5.1× / 1.3× / 0.8× | mid 1.8→1.3; best 1.5→0.8 (best fits) | sim |
| B: add-in card slot, 75 W | 5.3× / 1.9× / 1.6× | 5.3× / 1.3× / 0.8× | mid 1.9→1.3; best 1.6→0.8 (best fits) | sim |
| C: public DDR5 stick + the towers on the package | 1.0× (fits) | 1.0× (fits; Syldrun placement/prefetch needs bench) | no cut change | sim |

Filed memory this would attach to, if used as a buyer option: **#7 optical memory / light-path stack, PPA-FS-A 64/205,038**, plus package/board **#11, PPA-16 64/205,358**. The earlier package figures (DRAM latency cut 13–22% with DDR5 kept, 18–28% with on-package towers; Gen-1 bandwidth 4.61 TB/s at 128 W in the towers — all sim) were **not re-scored** as higher in. Path C is that already-modeled "keep public DDR5, put the towers on the package" option.

## 3. New #379 heat model on filed items — not a re-score of LIB-heat_recover

New thermoelectric-skin model (sim, ZT 0.5/1.0/1.5 ASSUMED; recovery overhead 50/20/5 W ASSUMED). Gross TE: chip/rack 40/70/100 °C → **0.49 / 2.38 / 4.91%**; exhaust 250/400/600 °C → **5.39 / 12.43 / 19.91%**. Net share of heat, after overhead, is what was applied to each row (HEAT-ALL-ROWS-.json). paths, same chip mid + ASSUMED outlet rise: all-light **2.38 / 2.62 / 2.86%**, full-pipe top-vented stacking **2.62 / 3.09 / 3.76%**, jumping **2.38 / 2.52 / 2.67%** (sim). Stacking is best for recovery; the results still say cutting heat at the source beats recovering it.

These numbers are **not** the same model as #210's 3.15 / 7.16 / 14.78 (different temperatures, Carnot×fraction vs TE+overhead). A loose unit comparison ("% of waste heat to work") is possible only with that caveat.

- Chip-heat TE mid **2.38%** (gross) or large-item net **2.329%** is **below** the older #210 mid **7.16%**.
- Exhaust TE mid **12.43%** gross / large-item net **12.375%**, and best **19.91% / 19.893%**, are **above** the older #210 mid/best, because the old sim stopped at 150 °C and had no exhaust lane.
- For **#210 itself** (ledger: FILED, PPA-FS-D 64/205,065), the new model classifies it as mid-size chip/rack, so net mid is **−10.954%** (does not pay at mid; pays only in the best case at **+1.574%**). That is not an improvement on 7.16%. It is a stricter model with overhead.
- For **#106** (FILED, PPA-17 64/206,028, "waste heat into a phase-change store and then a thermoelectric harvester"), the new model classifies it as large chip/rack: net **0.37 / 2.329 / 4.895%**. That is a first net-of-overhead TE figure for this row, not a re-run of a prior #106-specific sim. It is still below the old #210 7.16% mid, and #106's filing already names a thermoelectric harvester.

### 3a. Filed items where the new model says recovery pays at mid (new metric; "before" = no #379 net figure)

Same net triplet for every large chip/rack row: **0.37 / 2.329 / 4.895%**. Same net triplet for every large exhaust row: **5.261 / 12.375 / 19.893%**. Kind: sim. Caused by #379 + re-score rule.

**Large chip/rack, filed (ledger), net mid +2.329%:**

| # | Plain name (short) | Filed app (ledger) |
|---|---|---|
| 1 | Self-propelled service and care vehicle (Starhitch / Lifehaven) | PPA-1 64/204,907 |
| 3 | Co-located power island and modular compute campus (Wellspring) | PPA-4 64/204,991 |
| 12 | Rack power, cooling, and backup light sources | PPA-20A 64/209,196 |
| 50 | D1 part 1: a second stack in that spot | PPA-20A 64/209,196 |
| 87 | Syldrun archive, library and storage rooms | PPA-15 64/205,101 |
| 88 | Syldrun inventorship-preservation rule | PPA-15 64/205,101 |
| 106 | Waste-heat harvest + storage + reuse loop | PPA-17 64/206,028 |
| 135 | Stamp-and-archive check of destinations and names | PPA-15 64/205,101 |
| 152 | Optimal-shape racks and containers | PPA-FS-G 64/205,090 |
| 153 | Container-as-rack and volumetric fill | PPA-FS-G 64/205,090 |
| 199 | Mix of fiber and wire for cost, heat or bits | PPA-FS-C 64/205,061 |
| 249 | Straight-through connection to the rack | PPA-FS-E 64/205,075 |
| 265 | SUPERUNIT rack board | PPA-16 64/205,358 |
| 266 | RACKLINK upgraded rack board | PPA-16 64/205,358 |
| 279 | Unified one-or-few cell | PPA-20C 64/209,170 |
| 284 | Waves for messages + power | PPA-18 64/206,175 |
| 286 | H-tree Superlink | PPA-19 64/209,179 |
| 371 | Roman-way heating and cooling mixed with the methods | PN-7 64/209,246 |

**Large exhaust, filed (ledger), net mid +12.375% (largest new modeled add-on):**

| # | Plain name (short) | Filed app (ledger) |
|---|---|---|
| 260 | Store-feed / everywhere application of stacked-cup and related packing | PPA-FS-C 64/205,061 |
| 301 | Self-building autonomous factory | PPA-20D 64/209,236 |

Seven mid-pay rows are ledger GENERAL (not counted as FILED here): #72, #105, #147, #243, #253, #258, #316. Twelve mid-pay rows are GAP or not-a-product, so they are not "filed improved."

### 3b. Filed items where the new model does not pay at mid, or only in the best case

Of ledger-FILED rows: **90** "pays only in best case," **6** "does not pay" (small chip/rack; heat-triggered capsule/gate modes only), **73** "gates as modes only" (little waste heat; no recovery lane), **5** private (named only; no public metric).

Typical net figures (sim):

| Class | Example filed items | Net worst / mid / best | Pays at mid? |
|---|---|---|---|
| Mid-size chip/rack | #7 PPA-FS-A 64/205,038; #13 PN-4 64/209,213; #40 PPA-FS-F 64/205,084; #86 PPA-17 64/206,028; **#210 PPA-FS-D 64/205,065**; #247 PPA-FS-E 64/205,075; #269 PPA-17 64/206,028 | **−32.839 / −10.954 / +1.574%** | No. Best case only, and only +1.574% |
| Small chip/rack | #11 PPA-16 64/205,358 | **−49.505 / −17.621 / −0.093%** | No, not even in the best case |
| Mid-size exhaust | #149 PPA-20B 64/209,206; #241 PPA-16 64/205,358; #273 PPA-17 64/206,028; #319 PPA-19 64/209,179 | **−27.947 / −0.908 / +16.572%** | No at mid. Best-case +16.572% is large, but it is the best case only, with ASSUMED ZT and overhead |
| Small exhaust | #154 PPA-FS-G 64/205,090 (filed); #259 is ledger GENERAL | **−44.614 / −7.575 / +14.905%** | No at mid. Best case only |

#379, #380 and #381 themselves are mid or small in this model and do **not** pay at mid.

## 4. What is not an improvement, or cannot be compared

- **Tag-model combine scores** (RESULTS §6): whole-Syldrun ON partner sum 3908.03 vs OFF 2061.83; stick A/B/C with vs without 5493.41 / 4600.31, 4931.42 / 4600.31, 5030.53 / 4723.74. Family "Score P" values (for example INV348 at 27.261) are tag overlap. The results file says they "show coverage, not measured gain." The run did not publish the same per-family Score P table, so those scores have **no comparable before value**. Not treated as performance improvements.
- **#380 rooms and #381 magnetism as modes on every filed row:** modes only. Earlier run numbers reproduced; no new performance metric.
- **All-mats ion-steering screen:** 99 entries classified (26 possible low-temperature ion/proton hosts, and so on). Keyword class flags only, **not measurements**. No before/after score.
- **Bloom-type items:** no separate filed-item Bloom-combo score was produced beyond the #379 heat model above.
- **Path C memory and existing #7 package bandwidth/latency:** no new higher score vs.
- Ceramic ion cells below 100 °C remain not possible (RESULTS §4).

## 5. For counsel counsel — is any of this big enough for a continuation or new filing?

This is a facts note, not a filing decision and not legal advice. Nothing should be filed, paid, sent or unsealed without the go.

- **No.** There is no measured (BENCH) result large enough, on its own, to be a clear "filed item now beats its prior score." The CUDA hybrid/gap gains are inside noise, and one fair comparison (gap+KV3 vs public+KV3) is slightly worse.
- The **largest new modeled number** on filed items is exhaust-heat recovery on large filed rows **#260 (PPA-FS-C 64/205,061)** and **#301 (PPA-20D 64/209,236)**: about **12.375%** net mid and **19.893%** best (sim, ASSUMED ZT and overhead). Mid-size exhaust filed items (#149, #241, #273, #319) can show **+16.572%** only in the best case, and do not pay at mid. The older #210 sim never modeled 250–600 °C. Whether exhaust-temperature thermoelectric harvest is already covered by #106 in PPA-17 (it already names a thermoelectric harvester) and by #210 in PPA-FS-D is a coverage question for counsel, not something this sim settles. I would **show her these figures**, but I would **not** treat this sim-only, assumption-heavy add-on as a sufficient reason to start a continuation or a new provisional by itself.
- **#378** is an unfiled new buyer form. Counsel coverage was already marked OPEN in the queue (ref-item). Syldrun shrinking the cut is sim with an assumed duty; path A still needs a large cut; path C already fitted. That is a product-option / coverage question, not a measured performance leap on a filed item.
- **#379, #380, #381** are new unfiled rows. This run did not produce a new measured improvement that would, by itself, justify filing them. Coverage of the rows (as opposed to scores) remains for counsel.
- Most of what looks like a gain is **sim-only**. The honest split is: one small CPU bench (inside noise), and models with assumed ZT, overhead, duty cycle, and rack/site loads.

Sources: RESULTS-.md; Q20-TABLE-.md; step4/HEAT-ALL-ROWS-.json; step4/SIM-RESULTS-.json; step4/REGISTRY-RERUN-.json; step4/COMBINE-.json; allsims- LIB-heat_recover / STEP4-SIM-LIBRARY/simlib.py heat_recover; bench-sw-cuda- baselines; run-micron-ddr5- RESULTS-.md; run-heat-split-cell- FIT-MAP.md; CHAIN-LEDGER-.csv.

Nothing was filed, sent, paid or contacted.


---

## 6. — today's packets (Dec 1, 2026), not the already-filed families

**The words (verbatim):** "?"

Written (America/Los_Angeles). **No packet was edited. Nothing was filed, sent, paid or contacted.** This section only compares the full-run numbers to the packets for today and to their receipts.

### 6a. Which packets are "today," and are they filed?

USPTO receipts use Eastern Time, so the PN-8 family received on 12/01/2026 early AM ET was actually filed **Monday, November 30, 2026, 9:06–**. They already have application numbers. They cannot be edited. The only remaining draft built for the GPU / crystal / altermagnet work, and still unfiled this afternoon, is **PN-9A**.

| Packet | Docket | Status | Receipt (source) |
|---|---|---|---|
| PN-8A | JX-PPA-030 | **FILED** | 64/209,401, conf 5272, PC# 85443611, received 12/01/2026 12:06:40 AM ET (****), $65 micro. `chain-coverage-/FILED-LOG-.md` |
| PN-8BC | JX-PPA-031 | **FILED** | 64/209,404, conf 9960, PC# 85443891, 12:11:57 AM ET (** Nov 30**), $65 |
| PN-8D | JX-PPA-033 | **FILED** | 64/209,407, conf 5321, PC# 85444032, 12:17:33 AM ET (** Nov 30**), $65 |
| PN-8E1 (GPU-v5 partial, cube floorplan, own-GPU concept) | JX-PPA-034 | **FILED** | 64/209,409, conf 8938, PC# 85444270, 12:22:45 AM ET (** Nov 30**), $65 |
| PN-8E2 | JX-PPA-035 | **FILED** | 64/209,410, conf 3190, PC# 85444274, 12:27:42 AM ET (** Nov 30**), $65 |
| PN-8H | JX-PPA-036 | **HELD, not for filing** until counsel finishes the export / secrecy-order review . No filing card on purpose. No receipt. | — |
| **PN-9A** (crystal unit + GPU build-chain ladder + altermagnetic layers) | **JX-PPA-037** | **NOT FILED.** Draft packet dated, from the – runs. Folder `packet-JX-PPA-037-PN-9A/`. README and filing card say draft only. Claims 1–18 are **not approved yet** (approve in chat before Submit). | **No receipt found.** |

There is no separate "GPU block" upload packet besides PN-9A. The GPU-block / package / crystal numbers live in `run-gpu-block-/` and were copied into the PN-9A specification (ladder tables, package saved-% ranges). PN-8E1 already filed the earlier GPU-v5 wrap and cube floorplan. Held items in `HELD-FOR-COUNSEL.md` (wafer-scale P-max, qubits, CUDA cache HAMCUDA1, military, recipes) are **not** in the PN-9A PDFs.

### 6b. Did the full run improve those packets' numbers?

**GPU block: no.** The hardware / package / ladder figures already in PN-9A were re-run in and **reproduced exactly**. RESULTS-.md: 70 sandboxed scripts re-ran, 22 outputs identical, 3 differed only by later text or keys (**no shared number changed**). That includes `package_compare_`, `gpu_block_design_`, `gpu_eff_vs_public_`, `gpu_same_power_vs_rubin_`, and `gpu_block_improved_`.

So the GPU numbers for today's draft stay what was already written from the morning runs (all **sim** / model-only), including:

- GPU-v5 partial around a vendor GPU: power saved **15.6 / 25.8 / 29.3%** (C lead / wrap; also already in filed PN-8E1 as numeral 4866)
- Package options: 2.5D C lead **15.6 / 25.8 / 29.3** saved %; hybrid 3.5D M lead **18.1 / 31.1 / 37.0**; 4-layer stack P lead **18.1 / 31.6 / 38.1**
- T3-M (1.2 kW): **6.59 / 9.69 / 18.53 PF**; T4-P (3.6 kW): **19.78 / 29.26 / 56.50 PF** vs Rubin 17.5 PF dense FP8 (absolute; per-watt comparison is the honest one)
- Altermagnet idle-hold: average power **0.25 / 3.6 / 14.25%** (already in PN-9A §6.9 and the options table)

There is no after-value that is higher than those before-values.

**#381 new magnetism:** already described in PN-9A (claims 10–13, FIG. 13). re-ran `run-altermag-c2c-` and the shared numbers **reproduced exactly**. Nothing new to add for a better score.

**#380 Rubik's-cube rooms:** also reproduced the earlier numbers exactly (sim). Those results are **not** in the PN-9A specification (searched: no "Rubik's-cube rooms," no "light-trap" rooms). The packet was frozen; the cube-rooms run was written about ****. The "water cube" already in PN-9A is the gelled-water burst buffer, a different thing. Representative reproduced figures (sim, not bench): rooms+mirror+funnel at prism edges, stray light caught **52 / 74 / 83%**, neighbour leak **−20 / −31 / −42 dB** (vs about −3 dB with clear walls); hex door mesh **10.4%** fewer hops than cube rooms; capsule mid capture **74%** vs cube **66%**. CUDA "crush" in that same run stayed **LEVEL** with the best public setup on paper; a modeled +14–17% speed / +4–13% memory lead was only if three unconfirmed bench assumptions held. Later benches (/) did **not** confirm a clear lead (see §2 above; inside noise).

**CUDA hybrid / gap-trained recall (Q57, BENCH):** not a GPU-hardware result. Not in PN-9A. CUDA cache (HAMCUDA1) is **held for counsel** and is not in the upload PDFs. The new bench gaps are inside noise (and gap+KV3 is slightly worse than public+KV3). Do not add these numbers to today's packet as a "GPU got better" claim.

**#378 memory stick, #379 heat split cell, paths, mats screen:** all from the afternoon run, **not** in PN-9A (counsel already noted PN-9A has no DIMM / stick language). They did not raise the GPU ladder or package-saved figures. A mid-size chip/rack item, which is the class a GPU package falls in under the #379 model, **does not pay at mid** (net **−10.954%**; best only **+1.574%**, sim). The mats screen is class flags only.

**Already-filed PN-8A/BC/D/E1/E2:** the afternoon run cannot change those filings. No before/after against the filed text is available as an edit, and none should be made.

### 6c. Already in the packet vs would need to be added (only with the go)

| Item | In PN-9A draft now? | change | Add before filing? |
|---|---|---|---|
| GPU package / ladder / GPU-v5 wrap numbers from – | **Yes** (spec ladder tables and options table) | No change (reproduced) | No numeric update needed |
| #381 altermagnetic hold / record / sense | **Yes** (spec §6.9, claims 10–13, FIG. 13) | No change (reproduced) | No |
| #380 Rubik's-cube / light-trap rooms  | **No** (only the earlier gelled-water "water cube") | No better score; numbers already existed and were reproduced | Optional coverage only, and only with the go and a packet update. Not a GPU score increase. I have not edited the packet. |
| CUDA hybrid / gap benches | **No** (CUDA held) | Inside noise; one comparison slightly worse | **No** — do not add |
| #378 plug-in memory stick | **No** | New unfiled buyer form; not a GPU metric | **No** for this GPU filing; coverage already marked open for counsel (ref-item) |
| #379 heat split cell / paths / mats | **No** | New sim; mid-size chip recovery does not pay at mid | **No** required for this filing. Not a GPU peak improvement |

**Before the owner files PN-9A, as the filing card already says:** approve or change claims 1–18 in chat; confirm held items stay out of the upload; then the owner files. I have not changed the packet and I have not filed it.

Sources for this section: `packet-JX-PPA-037-PN-9A/README.md`, `PN-9A-filing-card.md`, `PN-9A-claim-review.md`, `src/PN-9A-spec.md`, `HELD-FOR-COUNSEL.md`; `chain-coverage-/FILED-LOG-.md`; `run-gpu-block-/RESULTS-.md` and `IMPROVE-.md`; `run-cube-all-cuda-crush-/RESULTS-.md`; RESULTS-.md §2, §5, §8 and SIM-COVERAGE-.md; counsel note that PN-9A is today's upcoming packet and has no DIMM language.

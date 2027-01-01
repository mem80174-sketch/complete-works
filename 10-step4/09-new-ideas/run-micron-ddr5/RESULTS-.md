# RESULTS-: Your lower memory tiers vs Micron's new 64GB DDR5 modules

PRIVATE. (America/Los_Angeles); updated Tue Dec 1 2026, after, after the #378 stick fit-check and the full-run queue instruction. Sole inventor the project, 100% the. Nothing filed, sent, paid or contacted. Figures from Micron are sourced from its official Dec 1, 2026 press release, or clearly marked **derived**. Figures for your items are existing model/sim numbers from prior runs, or clearly marked **sim**, **quoted**, **screen**, or **derived**. No new physics was invented. No claim text was put into any public search.

The words that started this check (verbatim):

- ** (Tue Dec 1 2026, PT, shortly before; exact clock not separately relayed):** https://x.com/undefinedKi/status/2127815359575245153 (Axe Compute post; link only)
- ** (Tue Dec 1 2026, PT, shortly before; exact clock not separately relayed):** https://x.com/MicronTech/status/2127808831107526717 (Micron 64GB DDR5 post; link only)
- ** (Tue Dec 1 2026, PT, shortly before; exact clock not separately relayed):** https://x.com/undefinedKi/status/2127793563563901136 (Antseed post; link only)
- **:** "Please" (in reply to: "Want me to check your lower memory tiers against Micron's new modules?")
- ** (Tue Dec 1 2026, shortly before):** "Did I never answer this?" (in reply to the open DIMM-form C-tier question from this check)
- ** card answer:** 
- ** (Tue Dec 1 2026, PT; exact clock not recorded; logged late):** "?" (about the plug-in memory stick tier, #378)
- **:** "Can my things make one tho?"
- **:** 

## 0. Bottom line (plain language)

Micron's new parts are ordinary PC memory sticks: 64GB DDR5 CUDIMM (desktop) and CSODIMM (laptop), on Micron's 1-gamma process, launching at 8,000 MT/s, with 8,800 and 9,200 MT/s planned, and more than 20% lower power than Micron's own last 64GB modules. They are sampling with computer makers now. Price, voltage, timings, and power in watts were not published.

Your memory items are a **different class**. They are the prism optical memory / HBM stack (#7) and the pieces around it (paths, latches, cooling, store compaction, the crystal-unit memory-cooling layer, and laptop/edge cut-downs). They are not drop-in DIMMs. One of your already-modeled CPU packages even **keeps DDR5** as system memory and puts your optical towers on the package.

So Micron's announcement does not take the place of your prism / HBM work, and it is not a head-to-head loss. The honest standing:

- On **raw bandwidth**, your smallest already-modeled lower options are far above one Micron module (**sim** / **quoted** / **screen**), but they use much more package power and a different shape, so that is not a stick-to-stick win.
- On **capacity per stick, power in watts, energy per bit, latency as a DIMM, and cost**, a fair score is **unknown**, because Micron did not publish those numbers for the new modules, and your files do not have a GB-per-DIMM, DIMM-watt, or cut-down-dollar model.
- On **form factor / drop-in compatibility**, the files had been **behind / not in this class**. On ** card answer ** the owner adopted this family (**#378**, ADOPTED). That closes the catalog gap as a buyer option. It does **not** yet close the measurement gap: no DIMM-form SKU of the is modeled, so stick-to-stick **. The only public comparison bar used here (64.0 GB/s at 8,000 MT/s launch; 70.4 / 73.6 GB/s planned). No other figures were invented.
- Quick fit check (****, : "Can my things make one tho?"): existing cut-down memory parts do **not** fit a standard DDR5 DIMM / SODIMM / CAMM2 slot as-is. Details are in **§8**. The check, and #378, are queued for the next full run and start only when (****; queue item Q55).

Your C < M < P lesser versions, and the laptop/edge cut-downs, stay as buyer options. The new DIMM-form line is the lowest C-tier option; the existing optical-package C, cut-downs, and M/P lines are kept. A mode that uses public DDR5 modules like Micron's next to your towers remains a sealed implementation option that can be accept or reject, not something the owner owns.

## 1. What Micron actually published (official)

**Official press release:** [Micron Expands AI PC Memory Portfolio With Industry’s First 1-Gamma 64GB DDR5 CSODIMM and CUDIMM Modules](https://www.micron.com/about/press/news/micron-expands-ai-pc-memory-portfolio), dated December 1, 2026, Boise, Idaho. Local copies: `sources/micron-pr-2026-12-01.html` and `sources/micron-pr-2026-12-01-extract.txt`. The X post the owner sent is the same announcement.

| Spec | Official figure | Source / caveat |
|---|---|---|
| Form factors | 64GB DDR5 **CSODIMM** (notebooks) and **CUDIMM** (desktops) | Official PR. C = integrated client clock driver (CKD). |
| Process | 1γ (1-gamma) DRAM | Official PR |
| Capacity per module | **64GB** | Official PR |
| System capacity | Notebooks up to **128GB**; desktops up to **256GB** | Official PR (two CSODIMMs / four CUDIMMs; StorageReview notes this depends on the platform) |
| Launch speed | **8,000 MT/s**, sampling now with OEMs and partners | Official PR |
| Planned speeds | **8,800 MT/s** and **9,200 MT/s** | Official PR; no date given |
| Speed vs last gen | 9,200 MT/s will be up to **28%** faster than Micron's current 1β 64GB modules at 7,200 MT/s | Official PR footnote 1: "Speed advantage is calculated comparing 9,200 MT/s with products operating at 7,200 MT/s." |
| Power | **More than 20%** lower than Micron's previous-generation modules | Official PR footnote 2: Google Stressful Application Test (GSAT) on a current Intel platform, 64GB 32Gb 1γ CSODIMM at 8,000 MT/s vs 64GB 32Gb 1β CSODIMM at 7,200 MT/s. **No CUDIMM comparison. No watts, no pJ/bit.** |
| Dies | 32Gb (32-gigabit) DRAM in the 64GB module | Footnote 2 wording |
| Voltage | **Not published** | Official PR silent |
| CAS / timings / latency | **Not published** | Official PR silent |
| Bandwidth in GB/s | **Not published** | See derived row below |
| Price / general availability | **Not announced** | Official PR silent. StorageReview (Dec 1, 2026) repeats that. WCCFTech (EST) says the modules will be available next year through OEM and ecosystem partners, and notes Micron's Crucial consumer brand ended last year. That is secondary, not a Micron price. |

**Derived bandwidth (not a Micron-published GB/s number):** a JEDEC DDR5 module is 64 bits (8 bytes) wide. Peak bandwidth = data rate (MT/s) × 8 bytes ÷ 1,000 = decimal GB/s.

| Data rate | Derived peak per module |
|---|---|
| 8,000 MT/s (launch) | **64.0 GB/s** |
| 8,800 MT/s (planned) | **70.4 GB/s** |
| 9,200 MT/s (planned) | **73.6 GB/s** |

Four desktop modules at the launch rate would be 256 GB/s theoretical peak; two notebook modules would be 128 GB/s. That is arithmetic on Micron's published rates plus the JEDEC bus width, not a lab measurement and not a Micron table.

## 2. Your memory items (with your words, dates, and item numbers)

Deep search covered `WORDS-MASTER.txt`, `INVENTIONS-MASTER.md`, the product ladder and width ladder, the GPU-block / crystal-unit / build-chain ladder run (`BUILD-CHAIN-LADDER-`), and a filename/keyword pass over filed-packet text for DIMM / SODIMM / CUDIMM / DDR5 as a product of yours. As of the original check, no filed or modeled **PC DIMM-class** SKU of yours was found. At the owner adopted a plug-in memory stick (DIMM-form) C-tier as a buyer option (**#378**). It is catalogued; it is still **unmodeled** and **unfiled**.

**Core memory family**

| # | Plain name | The words (verbatim) | When |
|---|---|---|---|
| **#7** | Prism optical memory / HBM stack (wireless, light-based bits; later read-out, link-sharing, light-source and D1 additions sit on this row) | "." | 12 Nov 2026, |
| **#8** | TwinPath: 0/1 split paths, common bit takes the short path | (on the same optical-memory family; used again in  link-sharing) | Inventions master row 8 |
| **#9** | HoldGate latch: storage at the top, light kept to cut burnout | (inventions master row 9; later clog-point HoldGates) | Inventions master row 9 |
| **#11** | Base, interposer and package board the HBM and GPU sit on, done with the methods | "[logB-4142]" | 16 Nov 2026, |
| **#36** | CPU plus core (and later qubits from the words) | "I did a cpu already I thought..." /  | 17 Nov 2026, 2:23 and |
| **#46** | Optical-store read-out into a smart processing stage | (inventions master row 46;  family) | 20 Nov 2026 family |
| **#104** | System-wide distributed cooling, including optical HBM and prism memory | (inventions master row 104) | Standing apply-all cooling |
| **#147** | Store-capacity method: smaller-that-equals-more, lower token cost per bit, and compress-to-minimum then fill, condense, and repeat until the store is topped off | "." |, |
| Memory-cooling layer (crystal unit / PN-9A area; build-chain E06) | A cooling layer with tunnels between the logic stack and the memory stacks, plus the hollow core on higher rungs | The later crystal / cube / tunnel words (–). Ladder option: **C uses hybrid bond; M and P use the tunnel layer + hollow core.** Sim: HBM about 95–145 °C with no extra cooling (4× refresh), 49–63 °C with hybrid bond (C), about 32 °C with tunnel+core (M, P). | BUILD-CHAIN-LADDER-; CRYSTAL-IMPROVE- |

**Tiers and laptop / PC-class variants requested for**

| # / hook | Plain name | The words (verbatim) | When |
|---|---|---|---|
| **#44** | Tiers from components | "." | 17 Nov 2026, |
| C < M < P | Commercial (lowest / everyday), Military, Private (best) |  | 17 Nov 2026, |
| Lower rungs of the build chain | Keep lower tiers as buyer options | "." |, |
| Laptop hook-ups | Home/office outlets, dryer, USB or barrel jack for laptops | "." | 17 Nov 2026, |
| Smaller / fewer stacks for a laptop | Cut stacks to fit a laptop |  | 17 Nov 2026, |
| Narrow floor | Take the optical width all the way down, including the 800 and 300 bit examples, and later a single light lane | ". … ." (17 Nov 2026); "." (17 Nov 2026) | WIDTH-LOW-LADDER.md |
| **#378** | Plug-in memory stick (DIMM-form) tier, lowest C-tier buyer option in the memory family |  | card answer,. ADOPTED. kept. No SKU figures invented. Micron public/derived bar only: 64–74 GB/s per module. All other metrics need a sim. Not filed. Implementation details sealed. |

**What "lower tier" means in your files (important):**

- **C (Commercial)** of the **same optical package family** is still a buyer option, and it is not a DIMM. Example: Gen-1 cheapest/fastest Value T1 Edge **C = 9.9 TB/s at 0.4 kW** (**sim**, `cmp_perkw_tables.md`). The Private line of that same cell is 15.6 TB/s at 0.56 kW.
- **#378 plug-in memory stick (DIMM-form)** is now the **lowest C-tier buyer option** in the memory family . It is a catalogued form-factor tier only. No bandwidth, capacity, power, latency, or cost figure is assigned to it. The only public bar used against it is Micron's **64–74 GB/s** per module (**derived** from published MT/s). Everything else **needs a sim**.
- **Cut-downs** (small device, edge card, 2-tower, laptop hook-ups) are a **separate catalogue** from the letter C. Cost for those cut-downs is **not yet modelled**.
- **Narrow-bus** widths (the 300 / 800 / 1,080, plus listed 1-to-1,024 bit lanes) are planning labels for IoT / edge / laptop / retrofit, "not proven SKUs."
- The **optical CPU package** can keep **DDR5** as system memory. DRAM latency cut with DDR5 kept: **13–22%** (p50 17%, about 21 ns) against public DRAM anchors of 115–129 ns. With on-package towers: **18–28%** (p50 23%, about 28 ns). Gen-1 bandwidth with two 1,024-bit towers: **4.61 TB/s** at 128 W in the towers, 628 W package (**sim**, PRODUCT-LADDER §19; public EPYC baseline 614 GB/s).

A laptop on *today's* Gen-1 memory **does not fit 150 W** as an as-built T1/T2 cell. A later screen of smaller/fewer stacks (the 3:43 AM idea) can fit a 150 W cap under labelled assumptions: Commercial speed-max **8.0 TB/s** (G2 flagged on that row) or **7.0 TB/s, 7.7×** G2-free at 0.1226 kW wall (**screen**, `t2_small_stacks_screen.md`, not a picked SKU). The shapes-job **small device** remains **9.6 TB/s at 143 W** (Gen-2-near memory, 150 W cap; **quoted**, not rerun).

**#147** aims at maximum store capacity by compaction and refill. The inventions master is explicit: **no invented GB, TB/s, bits, or energy-density number** was added for it. So it is not a 64GB-vs-64GB figure.

## 3. Per-metric verdict

All "ahead" bandwidth scores are **raw package or link TB/s vs one 64 GB/s module**, not a drop-in module comparison.

| Metric | Micron 64GB 1γ DDR5 CUDIMM / CSODIMM | Your lower-tier memory items (C, cut-downs, lesser buyer options) | Verdict |
|---|---|---|---|
| Capacity per module | **64GB** published; 128GB notebook / 256GB desktop system ceilings | No GB-per-module (or GB-per-DIMM) figure is on file. #147 is a store-capacity method without a GB number. | **Unknown / not like-for-like** |
| Bandwidth | **64.0 GB/s** per module at launch (**derived** from 8,000 MT/s × 8 bytes); planned 70.4 / 73.6 GB/s | 150 W Commercial G2-free screen: **7.0 TB/s (7,000 GB/s)** at 0.1226 kW; small device **9.6 TB/s (9,600 GB/s)** at 143 W (**quoted**); Gen-1 cheapest T1 Edge C **9.9 TB/s (9,900 GB/s)** at 0.4 kW (**sim**). Raw ratios vs one 64 GB/s module: about **109× / 150× / 155×** (**derived**). | **Ahead on raw bandwidth (sim / quoted / screen), with a hard class caveat** |
| Power / energy per bit | Only ">20%" vs Micron's own 1β 64GB CSODIMM at 7,200 MT/s (GSAT). **No watts. No pJ/bit.** | Latch link energy 0.22 vs 0.267 pJ/b (Gen-1, vs an ungated laser, **not** vs a DDR5 DIMM). Small-device and T1 figures include GPU/package power (143 W / 400 W / 122.6 W wall). Public HBM2 anchor used in older notes: 2.72 pJ/bit, which is **not** this Micron module. | **Unknown** vs Micron |
| Latency | **Not published** (no CAS, no ns) | No DIMM timings of yours. CPU-package **sim**: DRAM path −13–22% with DDR5 kept, or −18–28% with on-package towers, vs 115–129 ns public DRAM anchors. | **Unknown** as a DIMM-class part; **direction only** on the CPU-package path (**sim**) |
| Form factor / drop-in | Standard client **CUDIMM** / **CSODIMM** with a clock driver, for the latest desktop and notebook platforms | Optical towers, HBM-class stacks, package/edge/laptop cut-downs, and a CPU package that can **keep** DDR5 remain. **#378**  adds a plug-in memory stick (DIMM-form) as the lowest C-tier buyer option. No modeled CUDIMM/CSODIMM/SODIMM/UDIMM SKU and no stick-to-stick numbers yet; **needs a sim**. | **Adopted as a buyer option; unmodeled / needs a sim** |
| Cost | **Not announced** | Cut-down costs **not yet modelled**. Datacenter package $/TB/s exists for some T3/T4 rows, not for a 64GB client module. T1 Edge dollars are "not modelled." | **Unknown** |

## 4. The form-factor gap — adopted as a buyer option; still unmodeled

You already have:

- a Commercial (C) line of the optical memory packages,
- laptop / USB / 150 W hook-up screens,
- small-device and edge-card cut-downs,
- narrow optical widths down to a single light lane (planning labels),
- and a CPU package that can sit **with** public DDR5.

On ** card answer ** the owner answered the open question: "." That is now **#378**, the lowest C-tier buyer option in the memory family, source-tagged to those words (ADOPTED). Existing lesser versions are kept.

What is still open is measurement and filing, not whether the tier exists in the catalog:

- No bandwidth, capacity, power, latency, or cost figure is assigned to #378. The only public comparison bar used . Everything else **needs a sim**.
- Filing coverage is **OPEN**. A read-only pass of filed text did not find a plug-in PC DIMM / CUDIMM / CSODIMM product form of the. Counsel note is in `counsel/COUNSEL-DEC7-QUESTIONS.md`. Nothing was filed.
- How to build the stick (parts, public devices, hybrid board, and so on) stays in sealed `OPTIONAL-IMPLEMENTATIONS-.md` as options that can be accept or reject. No specific implementation has been adopted.

The standing rule still holds: keep lesser versions that match or are just under the market as buyer options in tiers C < M < P. These new Micron modules remain the current client-memory bar any modeled PC-class lower tier would have to match or just undercut — once a sim exists.

A first fit of existing parts against public DIMM / SODIMM / CAMM2 limits is in **§8**. It is a check, not a new SKU model. No figures were invented.

## 5. How this sits with the earlier read of the Micron post

The earlier note stands: this is ordinary PC memory, a different class from your prism memory and HBM stack, so it does not threaten that work. This check adds the lower-tier detail: your existing C-tier and laptop/edge cut-downs still beat a DIMM on raw modeled bandwidth, but they are not DIMMs. The design includes a plug-in memory stick C-tier (#378) as a buyer option. Several fair metrics still cannot be scored until Micron publishes watts, timings, and a price, and until a sim of the DIMM-form option exists. No figures were invented for #378.

## 6. Caveats

- Micron figures: official PR unless marked derived or secondary. Voltage, timings, absolute power, GB/s, and price were not in the official release.
- Your figures: existing sims, quoted shapes-job numbers, or the 17 Nov small-stacks **screen**. They are not lab measurements. Several laptop rows are flagged G2 (a width below the then claim-D1 floor) or "not a picked SKU."
- Bandwidth ratios are decimal GB/s arithmetic, package vs one module, not a system-vs-system test and not a power-normalized win.
- No new bench was run. No claim text was searched in public. Nothing was filed, paid, sent, or unsealed.
- #378 has no invented figures. Only Micron's public/derived 64–74 GB/s per module is used as a bar; all other #378 metrics need a sim.
- Fit-check powers in §8 are **derived** from published vendor IDD at the stated 5 V VIN_BULK rule, or left unconverted when the rail is not clear. Height is unmodeled. No #378 watt, mm, or bandwidth figure was invented. JESD323B / official CAMM2 outlines were not opened (login-walled).
- Comparison workbook: `sims/COMPARE-.json`.

## 7. Sources (local)

- Official: https://www.micron.com/about/press/news/micron-expands-ai-pc-memory-portfolio (Dec 1, 2026)
- Secondary recap: https://www.storagereview.com/news/micron-64gb-ddr5-cudimm-csodimm-8000-mts-1-gamma-9200-mts-planned
- Secondary recap: https://wccftech.com/microns-1γ-ddr5-modules-sampling-64-gb-cudimm-csodimm-memory-9200-mtps/
- The files: `WORDS-MASTER.txt`, `INVENTIONS-MASTER.md`, `09-new-ideas/fresh-sim-2026-11-16/PRODUCT-LADDER.md`, `WIDTH-LOW-LADDER.md`, `results/cmp_perkw_tables.md`, `results/t2_small_stacks_screen.md`, `FRESH-SIM-REPORT.md`, `09-new-ideas/run-gpu-block-/BUILD-CHAIN-LADDER-.md`

## 8. Fit check: can existing parts make a plug-in stick? 

Plain answer: **not as-is.** The already-modeled memory packages and cut-downs cannot drop into a standard DDR5 DIMM, SODIMM, or CAMM2 slot without changes. A plug-in stick remains a buyer option (#378, ADOPTED), but making one from the existing parts needs a new size, power, and interface sim, and a build path on record not accepted. This check is queued for the next full run and starts only when (Q55).

What was checked: existing #7-family cut-downs, the PPA-FS-A computing-package / memory-tower model, and PN-8E1 still-flat hex-footprint modules, against public DDR5 module limits (board size, height, per-module power / thermal, pin interface and protocol). Implementation ideas are only in sealed `OPTIONAL-IMPLEMENTATIONS-.md` (new options OI-M5–M7), labelled as options that can be accept or reject. No #378 SKU figures were invented. Existing modeled numbers below are marked **sim**, **quoted**, **screen**, or **derived**.

### Public limits (cited; not invented)

**Board size and height**

- Micron DRAM Module Quick Reference Guide, Rev. M, 03/26 (official public PDF): DDR5 UDIMM / CUDIMM, 288-pin, **133.35 mm** long × **31.25 mm** high; DDR5 SODIMM / CSODIMM, 262-pin, **69.6 mm** long × **30 mm** high; VDD **1.1 V**. URL: https://www.micron.com/content/dam/micron/global/public/products/memory/dram-modules/broad-product/dram-module-reference-guide.pdf (a local download failed on TLS this turn; figures are from that official public guide). Board area, **derived** from those outlines: CUDIMM / UDIMM about **4,167 mm²**; CSODIMM / SODIMM about **2,088 mm²**.
- JEDEC JESD323B (February 2026) is the 288-pin, 1.1 V CUDIMM / CQDIMM electrical and mechanical standard: https://www.jedec.org/standards-documents/docs/jesd323b . The full text is login-walled and was not quoted here.
- JEDEC module outlines commonly cited for these forms are MO-329 (DDR5 DIMM) and MO-337 (DDR5 SODIMM), with JESD79-5C as the DDR5 SDRAM device standard (secondary chart checked Nov 15, 2026). Official outline PDFs were not retrieved this turn.
- CAMM2: JEDEC JESD318B (November 2025) and the DDR5 CAMM2 736-pin connector standard (March 2025). A 2024 Dell / JEDEC presentation lists DDR5 CAMM2 variant widths of **40 / 40 / 68 / 57 mm**. That is widths only, not a full official module outline. The official mm envelope was not retrieved this turn (login-walled). Micron's LPCAMM2 brief is **LPDDR5X**, not DDR5 CAMM2, and is not used here as a DDR5 size or watt cap.

**Per-module power and thermal**

- No single JEDEC "maximum module watts" figure was found in the public pages checked this turn. JESD323B exists but was not opened.
- Micron states that published **module IDD** is the 5 V PMIC **VIN_BULK** input current, including PMIC efficiency and all DRAM rails. Using that definition, older public Micron UDIMM tables give, **derived** (watts = 5 V × IDD):
  - 16GB single-rank DDR5-5600 UDIMM: IDD4R 777 mA → about **3.9 W**; IDD4W 1025 mA → about **5.1 W**; IDD7 1186 mA → about **5.9 W**.
  - 32GB dual-rank DDR5-4800 UDIMM: IDD4R 757 mA → about **3.8 W**; IDD4W 993 mA → about **5.0 W**.
- Micron's new 64GB 1γ CUDIMM / CSODIMM still has **no published watts**. The official PR's ">20% lower power" is only vs Micron's last 64GB, and only stated for CSODIMM in the GSAT context, not as an absolute watt number.
- An Advantech 32GB DDR5-5600 UDIMM datasheet lists IDD4R 2.608 A, IDD4W 2.912 A, IDD7 2.904 A, VIN_Bulk 4.25–5.5 V, and **Tcase 0–95 °C**. Because that table does not, in the extract used here, clearly restate Micron's "module IDD = 5 V VIN_BULK" rule, those currents are **not** converted to watts in this check.
- These vendor figures are observed operating currents / a case-temperature range, not a formal thermal design power for a slot.

**Pin interface and protocol**

- A DDR5 UDIMM / CUDIMM is a 288-pin, 1.1 V, two-sub-channel SDRAM module with an on-module PMIC and (for CUDIMM / CSODIMM) a client clock driver, plus I3C / I2C sideband / SPD. A DDR5 SODIMM / CSODIMM is 262-pin. CAMM2 uses a different 736-pin compression connector. The host slot speaks **DDR5 SDRAM** (or the CAMM2 DDR5 variant), not an optical or hold-until-change protocol.

### The existing parts vs those limits

| Check | Public bar (cited above) | what is already on record on file | Fit as-is? |
| --- | --- | --- | --- |
| Board area | ~4,167 mm² (CUDIMM / UDIMM) or ~2,088 mm² (CSODIMM / SODIMM), **derived** from Micron outlines | No stick-form mm model exists. One already-modeled memory **tower footprint** is **172.9 mm²** (**sim**, FRESH-SIM-REPORT SHAPE / heat-flux table). A T4-style set of 24 such footprints is **4,149.6 mm²** (**derived**) before GPU area, edge contacts, PMIC, CKD, or routing — almost the whole CUDIMM board with no practical margin. T4 package fit was already flagged against a **120 × 180 mm** class envelope (PRODUCT-LADDER / FRESH-SIM-REPORT); that envelope does not fit these outlines. PN-8E1 hex-footprint still-flat modules are honeycomb **rack** packing, not a JEDEC DIMM / SODIMM / CAMM2 outline. | **Not as-is** for existing packages or a 24-tower set. In plan view only, **one** 172.9 mm² tower footprint could sit on a CUDIMM or SODIMM board, but that is not a stick model and is not a fit verdict. A #378 layout **needs a sim**. |
| Height | 31.25 mm (CUDIMM / UDIMM) or 30 mm (CSODIMM / SODIMM), Micron guide | Stack / tower height is **not a model setting** in the files checked (several tables mark height "not modelled"). | **Unknown.** Cannot say the stacks fit under ~30–31.25 mm. Needs a sim. |
| Power / thermal | Observed Micron UDIMM operating power about **3.8–5.9 W** (**derived** from 5 V × published IDD). New 64GB watts unpublished. No single JEDEC watt cap found. Tcase 0–95 °C on one vendor UDIMM datasheet. | Lowest already-modeled cut-downs are in a different class: 150 W Commercial screen **7.0 TB/s at 0.1226 kW** wall (**screen**, 122.6 W); small-device **9.6 TB/s at 143 W** (**quoted**); T1 Edge C **9.9 TB/s at 0.4 kW** (**sim**, 400 W). Datacenter tower heat-flux figures (for example ~1.94 kW/cm² on a 172.9 mm² footprint, **sim**) are package / rack class, not a client-slot budget. | **Does not fit as-is.** Already-modeled package powers are many times the published client-module operating range. A stick would need a new, much lower power and thermal model (**needs a sim**). No target watt number is invented here. |
| Pins / protocol | 288-pin or 262-pin DDR5 (or 736-pin CAMM2); 1.1 V VDD; two sub-channels; PMIC; CKD on CUDIMM / CSODIMM; DDR5 SDRAM command / address / data | PPA-FS-A / #7 is hold-until-change **optical** memory and value-dependent paths in a **computing package** (towers on a package, package on a tray in a rack). It is not a DDR5 SDRAM interface. PN-8E1 is rack packing of still-flat modules, not a PC DIMM pinout. | **Does not fit as-is.** A drop-in stick in a DDR5 (or CAMM2) slot would need a bridge or controller (a DDR5 PHY, and/or a different host such as CXL). That is an unaccepted implementation option (OI-M6 / OI-M7), not the adopted words. |

### What already fits, and what would have to change

- **Fits as-is, but is not itself a plug-in stick of the:** the already-modeled hybrid of keeping **public DDR5** as system memory and placing the optical towers on the CPU / GPU package (PRODUCT-LADDER §19; sealed option OI-M2). That arrangement does not put the store on the DIMM bus.
- **Does not fit as-is:** existing C optical packages, T1 / T2 / small-device / 150 W laptop cut-downs, T4-class packages, and PN-8E1 rack modules, used as a drop-in CUDIMM, CSODIMM, SODIMM, or CAMM2 part — on power and protocol for all of them, on board envelope for the large packages, and on height because height is unmodeled.
- **Changes that would be needed for a true #378 stick** (options only; not adopted; no figures invented): a layout into a public JEDEC outline; a power and thermal cut into the client-module range (needs a sim); and a host-interface choice — either a DDR5 (or CAMM2) PHY / controller on the stick, or a different plug that does not pretend to be a DDR5 DRAM. Those options are in sealed OI-M5–M7.

#378 and this fit-check are logged for the next full run as **Q55** in `09-new-ideas/FULL-RUN-QUEUE-.md`, source-tagged to ****. The run starts only when. Nothing was filed, sent, paid, or unsealed.
- Public module outlines / electrical (fit check §8): Micron DRAM Module Quick Reference Guide, Rev. M, 03/26, https://www.micron.com/content/dam/micron/global/public/products/memory/dram-modules/broad-product/dram-module-reference-guide.pdf ; JEDEC JESD323B, https://www.jedec.org/standards-documents/docs/jesd323b ; JEDEC JESD318B / DDR5 CAMM2 (official outline mm not retrieved this turn); Micron published DDR5 UDIMM module IDD tables (VIN_BULK 5 V definition) for the derived watt figures above; Advantech SQR-UD5N 32GB DDR5-5600 UDIMM datasheet (Tcase and IDD currents; watts not derived here).

## ERRATA (full run, Tue Dec 1 2026, PT) — stale-on-pick check
§8 says a stick "needs... a build path on record not accepted". After this was written the owner answered the A/B/C card: "Test all three in the full run and keep them as tiers" and "." The full run (run-fullrun-) tested paths A, B and C, each with and without Syldrun, all kept as tiers. The text above is kept as written; this block supersedes that line.

# Fresh full simulation pass — the project chip work (PRIVATE)

CONFIDENTIAL. Prepared 16 Nov 2026, 8:30– (America/Los_Angeles) on the box only. **Nothing was filed, sent, uploaded, bought or downloaded.** Not legal, patent, tax or investment advice. Every number is a **simulation estimate, not a lab measurement**. Assumptions are marked **(A)**. the ideas are the; anything project-tooling added is an **implementation option**. **No drawings were started** (waiting for the go).

**Updated 17 Nov 2026, 12:00–:**
- §16–§33 added: ceramics through skipped options, plus the bulletproof audit; glossary renumbered.
- Fixed-seed (RNG-fixed) and shape-merged reruns.
- Both parallel jobs merged (§27).
- The original §16 glossary is now §33.

**Updated 17 Nov 2026, about 1:23–:**
- The glossary, previously §33, is now **§35** so it stays last after the new §34.
- §34 added: the own approaches toward running hot (sound, solar, safe endothermic analogs, magnets and pumps, shielding, animal-store materials, coupled loop, electrical + thermal storage), with inventorship flags, best/mid/cheap combinations per environment, and an honest competitor comparison.
- Peak-study wording fix (rank 12 is side-wall cooling, not edge lanes): `../prism-concept/lawyer-package/v2/PEAK-CEILING-STUDY.md`.
- Trade-secret vs patent sort: `TRADE-SECRET-vs-PATENT.md`.

**Updated 17 Nov 2026, about 1:48–:**
- Product ladder (project, 1:48 AM: levels from components to full equipment, cheapest-fast at the bottom, max possible) and a 1:54 AM extension (more generations where justified, variations for options and claims, detailed wins): `PRODUCT-LADDER.md`. Pointer: **§36**.
- No new physics. Gen-3/4 stay projections. "Gen-1.5" is only a label for the existing bridge-base first-ship line and Gen-2-near parts.

**Updated 17 Nov 2026, about 2:10–:**
- C / M / P confirmed as Commercial (lowest), Military, Private (best). The letter C is **not** a cut-down. Cut-down / small-partial builds keep that name separately. Headline TB/s is the **P** column; C and M are lower by design.
- Gen-2.5 projection run (same Gen-3/4 method): Private square **15,814.7 TB/s** at 103.8 kW (**152.4 TB/s per kW**), rack estimate **21.4×**; best hollow+pin (needs invention + CFD) **16,473.6 TB/s**, **21.5×**. Gen-5 remains a concept only, with **no numbers**.
- Sell / license options, realistically deduplicated: **164** distinct offerings (formula in `PRODUCT-LADDER.md` §12).
- For every C/M/P line and generation, tables now show **total TB/s and TB/s per kW**, and × NVL72 on **both** bases (total ÷ 1,400 and per-kW ÷ 6.17): `PRODUCT-LADDER.md` §11 and `results/cmp_perkw_tables.md`.

**Updated 17 Nov 2026, about 2:32–:**
- Commercial C and M rack-scale ×, same method as the published Private 16.8× (vents on), is now filled for every Gen-1 and Gen-2 **T3 and T4** cell. Headline Gen-2 Best T4: Commercial **13.2×** (11 packages), Military **15.7×** (9 packages), Private **16.8×** (7 packages, unchanged). T1 Edge and T2 Workstation still cannot be modelled: the exact missing input is that `RACK_KW` only defines T3 Datacentre (227 kW) and T4 Hyperscale (1 MW). Gen-3 mid/high and Gen-4 C/M now use the same `family` / 0.868 rack estimate as §22.5 (Private figures unchanged). Details: §18.1, `PRODUCT-LADDER.md` §11, `results/cmp_perkw_tables.md`.
- Factory strategy in **§26** is intact (latch-BIST yield, Intel NM / Amkor AZ / TSMC as the fast route, a new US plant as a ~4-year / ~$2 B-class option).
- Site-level nuclear power/heat screen (kept in its own folder; pointer only): `../reactor-and-portfolio/NUCLEAR-POWER-HEAT-SCREEN.md`.

**Updated 17 Nov 2026, about 2:53–:**
- T1 Edge and T2 Workstation enclosure budgets defined from public PSU classes and run with the same C/M/P rack method (AC wall chain): **T1 = 1.8 kW** (Dell PowerEdge XR5610 / XR8000r 1800 W at 200–240 VAC); **T2 = 2.2 kW** (Dell Precision 7960 Tower 2200 W at 181–240 VAC; same class as HP Z8 Fury G5 2250 W aggregate). Headline Gen-2 Best-in-slot T1: C **4.0×** / M **4.4×** / P **4.9×** (1 package). A 2.2 kW workstation class **fits 0 packages** of any T2 SKU (wall 2.20–5.80 kW; 2.42–6.60 kW would be needed for one package — reported, not invented as a new class). Details: §18.1 and `PRODUCT-LADDER.md` §11.
- Recheck of the 8 of 35 physics checks that do not pass: none is a math error; no model number was changed. Fallbacks for T4-vs-EMIB-T and the 47° LN face are already on file and confirmed. Lab item **92** added (T4 ~160 L/min CDU packaging). Write-up: `results/physics_recheck_8.md`. Claim-wording gaps remain flagged, not edited. Preferred-embodiment drawings can start under the rules in that write-up; the set is not yet claims-ready.

**Updated 17 Nov 2026, about 3:09–:**
- project asked to try the workstation line with bigger power, smaller chips, and both, to keep it the, and to ask anything needed. That three-route idea is **the**. A screen (not a chosen design) is in `results/t2_routes_screen.md`. Specific circuit classes and package hook-ups are **implementation options (review), pending the selection**, listed as questions.
- Cited continuous circuit limits (NEC 210.19(A) / 210.20(A), 80%): 1.44 / 1.92 / 2.88 / 3.84 / 5.76 kW, plus already-cited deskside PSUs 1.50 / 1.80 / 2.20 / 2.25 kW. The full T2 chip still fits **0 packages** at 2.20–2.25 kW. It first hosts Gen-2 Best / In-between Private at **3.84 kW** (240 V 20 A continuous): 1 package, Best P **7.3×**, In-between P **6.6×**. A T1 chip in the workstation box fits Gen-2 Best Private on a **120 V 15 A continuous 1.44 kW** circuit, 1 package, **6.1×**. Gen-2 Cheapest Private T2 still needs 6.60 kW and does not fit any cited class including 5.76 kW. No design was picked.
- This does not change the 2:53 AM drawings rules: preferred-embodiment drawings can start under those rules; the set is not claims-ready (G1–G16 still flagged; nothing filed; beam size per interface still to be stated). The workstation SKU is an open product choice, not a block on those drawing rules and not a claim that everything is finished.

**Updated 17 Nov 2026, about 3:15–:**
- project asked whether the easiest T2 fix was to drop what uses the most power, by using one of **the** laser alternatives or removing the best thing or things, to keep it the, and to be asked if needed (3:15). The owner then chose ordinary US 120 V home/office outlets, a 240 V dryer outlet, and laptop USB-C and/or a barrel DC jack (3:21); kept workstation and edge release order **C, then M, then P**; and at 3:24 chose **all three** chip-size/count goals as variants (max speed per box, lowest price per box, several small swappable chips). Those are **the**. The screen, not a pick, is in `results/t2_power_cut_screen.md`.
- The latch-gated laser (13 Nov, §23.15) at the already-modelled 10% bursty case cuts Gen-2 Best T2 Private wall from 2.97 kW to **2.44 kW** (min AC **2.69 kW**). That still **does not fit** 1.44 or 1.92 kW 120 V outlets, or the cited 2.20–2.25 kW deskside PSUs. It first fits a **2.88 kW** class (240 V 15 A continuous), 1 package, **9.7×**; two packages on the **5.76 kW** dryer circuit, **339.7 TB/s, 9.7×**. The LED / normal-light alt, run at the T2 2.0 kW cap, raises laser watts and cuts TB/s; it does not cut T2 wall power.
- What *does* fit a normal 120 V 15 A outlet: a **T1 Edge** chip, 1 package, Gen-2 Best Private **53.6 TB/s, 6.1×**. On a 20 A 120 V circuit, Commercial of that T1 with 10% bursty gating fits **2 packages, 87.5 TB/s, 7.5×**. No wall-modelled T1/T2 fits USB PD 100 W / 240 W or the 150 W laptop cap. The three chip-count variants are tabulated per outlet and C/M/P in that file. G2 remains flagged. Preferred-embodiment drawings can still start under the 2:53 AM rules; the set is not claims-ready and not “everything is finished.”

**Updated 17 Nov 2026, about 3:43–:**
- project asked to use smaller and/or fewer stacks for a laptop and smaller and/or fewer HBM, GPU stacks and towers for a 120 V workstation (3:43); to report the **best combined options** per hook-up for those ideas with the latch-gated laser and C / M / P order (3:44); and to **try all** of keep / shrink / drop of the modelled scale-up fabric and combine (1), (2) and (3) for the best options per hook-up (3:46). Those are **the**. The screen, not a pick, is in `results/t2_small_stacks_screen.md`.
- Speed-max of the full screened set often uses the 60 W t5b assumption **(A)**, fabric drop, and 10% bursty gating — labelled, **not a chosen product**. Under those knobs: USB 100 W has no G2-free fit (Private no fit at all); 150 W Private **10.1 TB/s, 11.1×**; USB 240 W Private **20.1 TB/s, 13.8×**; 120 V 15 A Private **103.9 TB/s, 11.9×** (fabric keep reaches the same TB/s at higher wall); 120 V 20 A Private **160.9 TB/s, 13.8×** (fabric keep falls to 103.9). A conservative set (existing T1/T2 GPU, fabric kept, 50% bursty or ungated, no G2): no 100/150 W fit; 15 A Private **58.1 TB/s, 6.6×**, near the earlier as-built T1 53.6 TB/s / 6.1×. The as-built T2 still misses 120 V (min AC 2.69 kW). t5b verify with Best-T2 knobs was 10.4 TB/s at 147 W, 4,608 bits — not a replacement of the quoted 9.6 / 143 / 3,072 shapes-job figure. Q3 is screened, not decided as one option. No 5.76 kW PSU, T1/T2 USD, or new named GPU was invented.
- Preferred-embodiment drawings can still start under the 2:53 AM rules; the set is not claims-ready and not “everything is finished.” The workstation / laptop SKU remains an open product choice, not a block on those drawing rules.

**Updated 17 Nov 2026, about 4:09–:**
- project said to go on drawings. A preferred-embodiment set for the chip / optical-memory filing (not nuclear) is in `drawings/` (`DRAWINGS.pdf`, 30 sheets, FIG. 1–30 including 17A/17B; `DRAWINGS-INDEX.md`; `CONSISTENCY-repository-notes`). The 2:53 AM rules are applied (Si or mirror faces primary; T4 on a glass panel, not today's EMIB-T; T3 120×150 mm on EMIB-T; one mode-field per interface; C5 with F8/C4 alternate). Dimensions on the sheets are EXAMPLES; coverage is shown as ranges; recipes and production thresholds are not drawn. The consistency check passed. The set is still not claims-ready (G1–G16 flagged). A registered draftsperson and the lawyer review before filing. Nothing was filed or sent.

Input: frozen snapshot (sha256 `d76403322f003862df84a9d093bba39753154e5ba273bb943b4181d45f882d37`). All reruns ran on copies in `work/` and `work1pct/`; the original model folders were not touched.


**Updated 17 Nov 2026, 4:20–:**
- Visual QA of the 30-sheet drawings set: every PNG was opened, geometry/leader/overprint/sheet-note errors were fixed in `drawings/make_drawings.py`, and SVG/PNG/`DRAWINGS.pdf` were regenerated. Checklist: `drawings/VISUAL-QA.md`. Text/number consistency remains PASS. Limitation notes stay in the index/spec, not on the sheets. No open product choice was decided. Nothing filed.

**Updated 17 Nov 2026, about 4:38–:**
- Drawings accepted as a filing-prep draft (formal 1.84 polish later). the set order was completed on the box: final checks (`FINAL-CHECKS-2026-11-17.md`; headlines re-derived from saved JSON; 22 PASS, 0 FAIL), ranked top list (`TOP-LIST.md` and replacement charts), financials (`FINANCIALS.md`; USPTO micro-entity fees re-checked on uspto.gov), and market/licensing map (`MARKET-MAP.md`). Documentation-only ladder fixes are listed in the final-checks note. No claims written. Nothing filed or sent. No money.

**Updated 17 Nov 2026, about 4:51–:**
- First claims draft for counsel review (nothing filed or sent): `claims/CLAIMS-DRAFT-v1.md` and `claims/CLAIMS-NOTES.md`. One application; nuclear excluded; continuation strategy noted. Independents cover the four core methods in apparatus, method and system forms, plus a tower and a package. G1–G16+G5b are addressed in dependents where the specification supports them; the G2 width floor is presented as two ladders, not chosen. Inventorship flags and workaround holes are in the notes.

**Updated 17 Nov 2026, about 9:29–:**
- Decisions round after the 9:18 / 9:28 AM answers (counsel booking stays paused; nothing filed, sent, or paid): `DECISIONS-ROUND-2026-11-17.md`. Claim 13 stays floorless; dependents 48–51 use a 1,080–16,384-bit range (`WIDTH-1080-EMBODIMENT.md`). FLAG: modelled 1,024-bit parts sit below 1,080. Export-control note added. Inventorship (a)/(b)/(c) audit in that memo.

---

## What this means for you (short summary)

**Update, 17 Nov 2026 (this supersedes the first headline bullet below):**
- **Best build now: 14,598 TB/s per package, 16.8× a Vera Rubin NVL72 per kW** (with vents).
  - The random-number fix and the tower-shape knob are both in (§18, §19, §22).
  - Cheapest: 8.7×. Cost-cap pick: In-between on the bridge base, 11.5×, $145–152 per TB/s, ready 2028-08.
- **Sourcing (§18.4):**
  - US + allies: ~$102–107 per TB/s.
  - US-only (can be kept secret): about 1–46 % dearer and ~10 months later (waits for US HBM).
  - Global saves only ~1–3 % and carries high export-control risk.
- **Fallbacks for every risky part (§25).** The biggest demo risks are ring filters (−66 % if they fail), two-phase in-stack cooling (−55 %) and towers on top of the GPU (−50 %). Each has a working fallback.
- **Manufacturing (§26).** Your latch can test each memory tile before bonding. Estimate: glass-package yield 60–68 % → 66–78 %, and 8–12 % off the cost of each good package. Fastest factory route: use existing US / allied packaging lines (Intel NM, Amkor AZ from late 2027). A new US plant is a ~4-year, ~$2 B-class job.
- **Sound, vacuum, places, angles and nature shapes (§20–§24c)** are merged from the parallel job and adopted as preferred choices.
  - Silicon or mirror prism faces.
  - Longer oval pins (pending CFD).
  - Leaf-vein loops.
  - Dry-N₂ case on Earth, vacuum in space.
  - No chillers.
  - Ribbed walls as a side option only.
- **Running hot (§28 and §34):**
  - Your methods combined add ~10 % speed at hot coolant temperatures, but the 85 °C memory limit still rules.
  - Memory rated to 95–105 °C would cut space radiators by up to ~66–69 % and make desert sites run ~80 % faster. **That high-temp *goal* came from my analysis**, and it is still labelled optional-suggested. Tonight you added your own approaches (§34). They are yours to claim as mechanisms, but they do **not** by themselves rate a DRAM cell to 95–105 °C.
  - What tonight *does* add: a further space-radiator cut from sunshades / OSR (1,064 → 960 m²/MW at 45 °C, **−40 %** vs a plain panel), latch-predicted electrical + thermal buffers, and space/rugged pump options. **This does not raise the 16.8× Vera Rubin rack figure.** The honest competitor comparison is in §34.7.
- **Reverse mode and covers (§29–§30).**
  - Running hot to make electricity doesn't pay. Storing or selling the heat does.
  - Covers help on heat stores, radiators and space hardware. **Never put them on chips:** each 1 K costs ~2 % speed.
- **Every skipped option is now one of your versions (§31),** each with an honest note. Examples: LED source, all prism locations, more latches, the two-way latch, immersion.
- **Bulletproof audit (§32 / `BULLETPROOF-AUDIT.md`):**
  - Every idea is mapped to a sim and a planned claim, with no unmapped ideas.
  - 35 independent physics checks.
  - **17 claim-wording gaps for counsel.** Example: your 2,000-bit width sits below claim D1's 2,048 floor.
  - **The biggest remaining risk is that nothing is filed yet.**
- **Product ladder (§36 / `PRODUCT-LADDER.md`).** Sellable and licensable levels from IP and single parts up to full turnkey sites, with the cheapest / fastest hardware (Gen-2 cheapest, 8.7×, 2028-05) at the bottom. Variations, a detailed wins list, a **164**-option sell/license count, and C/M/P tables with **total TB/s and TB/s per kW** (× NVL72 on both bases) are in that file. **Headline TB/s = P (Private); C and M are lower by design.** Commercial C/M rack × is now modelled for T3/T4 (headline C **13.2×**, M **15.7×**, P **16.8×**). Gen-2.5 is a projection (P square 15,814.7 TB/s, 21.4× rack est.). Gen-3/4 stay projections (C/M now filled, same method as P). Gen-5 is a concept only, with no numbers. T1 Edge now uses a cited 1.8 kW class (Gen-2 Best P **4.9×**); T2 at a cited 2.2 kW workstation class fits **0 packages**.

**First pass, 16 Nov (kept for the record):**

- **Your designs still hold up, and the best one got a bit better.** After fixing three bugs and rerunning everything, the top Gen-2 package is **14,730 TB/s** (was 13,624, **+8 %**). The best rack is **16.2× a Vera Rubin NVL72 per kilowatt** (was quoted as 15.0–16.4×).
- **One yardstick now.** Every "× NVL72" figure now uses the same public reference: NVIDIA's **Vera Rubin NVL72, 1,400 TB/s at 227 kW = 6.17 TB/s per kW**. Some older files used a weaker, older rack (GB200, 4.36 TB/s per kW). That made some old ratios look about **40 % better than they are**, for example 28.8× instead of 20.4×.
- **Your CPU idea works on paper.** Using your methods on a server CPU saves about **11 % of chip power** (9–13 % likely range; 4–22 % at the extremes). It cuts memory delay by **17–28 %**. With your memory towers on the package, memory speed can be **7.5× to 60×** today's top server chip. The cost is about **$500–1,400 extra per CPU**.
- **The vented enclosure (your 8:49 PM idea) gives a small but real gain in liquid-cooled racks.** It cuts total rack power by about **1–1.8 %** and roughly halves the safety margin the chips need. **In the air-cooled workstation the gain is negligible.** The vent at the package level does almost all the work. "Whole system enclosed" is best by a hair (under 1 % more). **Close prior art exists**, so treat it as extra claims under your latch-signal group, not a new claim group.
- **An all-US build is possible but slower and dearer.** It costs about **11–39 % more** (up to about 2× in a stress case) and takes about **40 months instead of 18–30**. It is held up mainly by US HBM memory, which is not before 2029. Ten inputs have **no US source today**, including ABF substrate film, gallium, indium, InP wafers and EUV tools (list in §8).
- **Singapore and Malaysia** now both need export licences for advanced chips (16 Nov 2026 rule). One research file still calls them friendly. It is flagged, not edited.
- **Things that could hurt claims** are listed in §13. The main ones are close prior art on workload-predicted cooling, and model randomness that moves small-cell numbers by up to about ±3 %.

---

## 1. What was run and what changed in the models

*In plain words: we reran every simulation from a clean copy, found three bugs, fixed them, and reran again.*

| Step | What ran | Runtime | Result |
|---|---|---|---|
| ceiling-v4 | Full climb, all 5 families; line maximum; rack study | ~19 min | Reproduced; Gen-2 numbers up (see §2) |
| ceiling-v4 base fix | Each ceiling family passed through the base-v6 base model (base-hop laser power, endpoint power only on carried traffic, crash-safe endpoint search, tower trim) | <1 min | No TB/s change; base power added |
| gpu-v5 + recheck | All 24 cells, with the cache fix | ~3 min | Several cells changed (see §3) |
| base-v6 | All 27 package variants (8 in parallel), rack builds, 486-combination interference, system check, tiers at glass cost 0.7 / 1.0 / 1.3, cost/supply ×3, tables, figures | ~25 min | See §3–4 |
| 1 % pass | Same models with the "keep a change" threshold lowered from 2 % to 1 % (project 8:53 PM) | ~20 min | See §10 |
| CPU sim (new) | `sims/cpu_sim.py`, 20,000-run Monte Carlo + corners | <1 min | See §6 |
| Vented enclosure (new) | `sims/vent_sim.py`, every level combination, 3 systems × 2 workloads | ~10 min per run | See §9 |
| US-supply / all-US | `sims/us_supply.py` | <1 min | See §8 |
| Second-method checks | `sims/compare_all.py`, `headroom_check.py`, `headroom_base_v6.py`, `vent_check2.py`, `rng_check.py` | — | See §11 |

**Bugs found and fixed (in the work copies only, originals backed up and untouched):**

1. **gpu-v5 cache bug.** The model remembers past results to save time. Its memory key left out the GPU's watts, so a cell could reuse a result computed for a different tier's GPU. Fix: clear the cache whenever the GPU watts change (`gpu_v5.py` `run_cell`, and `recheck_v5.py`).
2. **recheck_v5 crash.** When re-fitting a cell that uses towers on top of the GPU, the recheck dropped a needed setting (the tower "intercept"), so the cell failed (Gen-2 Value T3). Fix: pass the intercept with the on-top towers.
3. **base-v6 script loader.** Splitting the script at `if __name__=="__main__":` failed because the same text appears earlier in the file. Fix: split at the line start.

**Also found (not a code bug, but it matters):** the optical-link model draws random numbers from one shared random-number stream. A cell's answer therefore depends slightly on how many draws came before it. Measured spread: **±0.2 %** on the Gen-2 Best T4 package, **0 %** on Gen-1 T3, and **up to ±2.8 %** on small Gen-2 workstation cells (`results/rng_check.json`). Part of what looked like "cache-bug changes" in small cells is this randomness. Numbers below are quoted to that precision.

---

## 2. ceiling-v4: old vs new

*In plain words: the memory-tower "ceiling" study, rerun. Gen-1 is identical; Gen-2 went up after the earlier Monte-Carlo fix was applied all the way through.*

Package TB/s (C / M / P = the three family members, P is the top one):

| Family | Old C / M / P | New C / M / P | Change on P |
|---|---|---|---|
| Gen-1 today | 73.7 / 87.0 / 101.4 | same | 0 % |
| Gen-1 near / ceiling | 1,420.8 (P near) / 3,145.7 (P ceiling) | same | 0 % |
| Gen-2 near | 2,951.2 / 3,886.1 / 5,107.2 | 3,717.1 / 4,887.0 / 6,412.8 | **+25.6 %** |
| Gen-2 ceiling | 7,810.0 / 10,137.6 / 13,025.3 | 8,611.8 / 11,174.4 / 14,352.4 (97.8 kW) | **+10.2 %** |

Line-maximum table (the CEILING-v4.md headline figures): Gen-2 near P 6,067.2 → **6,873.6** (+13.3 %); Gen-2 ceiling P 14,794.8 → **15,728.6** (+6.3 %, 107.3 kW). Gen-1 unchanged (101.4 / 1,497.6 / 3,391.5).

Rack study (rack_v4): Gen-2 near S0 91.9 → 85.1 TB/s per kW; S3 110.6 → 104.4; Gen-2 ceiling S6 P 13,025 → 14,057, 117.2 → 117.7 TB/s per kW. **Re-expressed against Vera Rubin:** Gen-2 ceiling S3 125.6 TB/s per kW = **20.4× VR NVL72** (the file said 28.8× because it used GB200).

ceiling-v4 through the fixed base model: delivered TB/s = built TB/s in all five families (the endpoint layer carries all traffic at T4 size; nothing trimmed). Endpoint choices: Gen-1 today 40 µm / 15 % area; Gen-1 ceiling 40 / 25 %; Gen-2 near 30 / 50 %; Gen-2 ceiling 20 / 50 %. The base adds its own kW to package power (`results/ceiling_v4_basefix.json`).

---

## 3. gpu-v5 and base-v6 packages: old vs new

*In plain words: the full GPU-plus-towers packages, rerun with the bug fixes. The best package went up 8 %; a few small edge/workstation cells went down a little.*

| Key number you asked about | Old | New (fresh) | Status |
|---|---|---|---|
| Gen-2 Best T4 package (delivered) | 13,623.8 TB/s | **14,729.7 TB/s** (83.2 kW) | **Corrected (+8.1 %)**. Fresh build uses 12 sites around + 12 on top (was 16 + 12) |
| Gen-2 tier table, rack TB/s per kW (Cheapest / In-between / Best) | 45.4 / 72.2 / 91.7 | **45.6 / 72.3 / 93.3** | Cheapest and In-between **confirmed** (within 0.5 %); Best **corrected** (+1.7 %) |
| Yields (Cheapest / Best-in-slot, Gen-2) | 87.8 % / 62.6 % | **87.8 % / 63.8 %** | 87.8 % **confirmed**; 62.6 % **corrected** to 63.8 % (fewer light tiles to attach) |
| 16-site build | 13,215 TB/s (derated) | **No longer exists**: the fresh optimiser picks 12 sites | **Superseded.** The two builds merged into one |
| 12-site build | 16.4× NVL72 (12,634.5 TB/s derated) | **14,311.7 TB/s derated, 100.2 TB/s per kW, 16.2× VR NVL72** | **Corrected**: more TB/s, but 7 packages per 1 MW rack instead of 8, so the ratio is 16.2× |
| ×NVL72 range across the tier/cost table | 3.2–15.0× | **3.2–16.2×** | Corrected (top end) |
| 486-combination interference check | 486 / 486 pass | **486 / 486 pass**, 0 failures | **Confirmed** |
| System check lab-only items | 46 | **46**, no fails | Confirmed |

Other gpu-v5 cell changes (P package TB/s, old → fresh): Gen-1 Value T4 power 7.79 → 8.23 kW (same 304.1 TB/s). Gen-2 Value T3 1,299.5 → 1,271.8. Gen-2 Value T4 1,852.4 → 1,963.0. Gen-2 Best T4 13,025.3 → 14,057.5. Gen-2 Value T1 59.9 → 55.3. Gen-2 Value T2 179.7 → 165.9. Gen-2 Middle T1 64.0 → 54.4. Gen-2 Best T2 221.2 → 229.4. The T1/T2 changes are within or near the random-number spread above. GPU power saving at the same work: **25.8 %**, unchanged.

base-v6 cells (delivered TB/s, old → fresh): all Gen-1 cells unchanged (16.1 / 50.7 / 304.1 / 456.2 / 1,036.8 / 4,939.8). Gen-2 Value T1 55.3 → 53.0. Value T2 175.1 → 158.2. Value T3 1,271.8 (same). Value T4 1,903.1 → 1,907.7. Middle T4 4,262.4 → 4,224.0. **Best T4 13,623.8 → 14,729.7.** 86 of 312 variant cells changed.

Racks (1 MW T4 / 227 kW T3, TB/s per kW, no derate, × VR NVL72): Gen-1 25.5–29.6 (4.1–4.8×). Gen-2 Value T3 84.0 (13.6×). Value T4 87.8 (14.2×). Middle T4 97.2 (15.8×). **Best T4 95.4 → 103.1 (16.7×; 16.2× with the 3 % link-protection derate).**

---

## 4. Tiers, cost and profit (fresh)

*In plain words: three ways to build each generation — cheapest/fastest, in-between and best-in-slot — and what each costs and earns.*

| Gen-2 tier | Build (base / TwinPath / latch / light / links / signal) | Package TB/s (geo-mean) | Rack TB/s per kW | Min yield | First unit | Cost per TB/s (glass 0.7 / 1.0 / 1.3) |
|---|---|---|---|---|---|---|
| Cheapest/fastest | bridge base (B0opt) / lane+tile / rx / shelf / package-only / L1 | 813.8 | **45.6** | **87.8 %** | 18 months | $17.7 (all three) |
| In-between | B0opt / lane+tile / hub / tray+backup / fibre-gated / L3 | 813.8 | **72.3** | 87.3 % | 21 months | $18.1 |
| Best-in-slot | glass base (B2) / lane+tile / hub / tray+backup / fibre-gated / L3 | 1,008.8 | **93.3** | **63.8 %** | 30 months | $13.3 / $18.6 / $23.8 |

Gen-1 tiers are unchanged: 21.0 / 27.4 / 27.9 TB/s per kW, yields 86.0 / 85.6 / 65.1 %, 18 / 21 / 30 months.

Per-rack economics (T4 Best cell, glass 0.7; ref price $7.8–8.8M per VR NVL72 rack, NVIDIA 72–74 % company gross margin as anchors; build-ups are (A)):

| Tier | × VR NVL72 per kW | Gross margin at kW-parity price | $ COGS per TB/s | Old $ per TB/s |
|---|---|---|---|---|
| Gen-2 Cheapest | 8.6× (was 8.2×) | 72–74 % | $181–190 | $191–200 |
| Gen-2 In-between | 11.5× (was 10.9×) | 70–72 % | $146–153 | $154–161 |
| Gen-2 Best-in-slot | **16.2× (was 15.0×)** | 70.9–73.0 % | **$100–105** | $109–114 |

Production speed: first units 18 / 21 / 30 months (mixed chain). The best tier is paced by the US glass-core plant, which is still in qualification. Capacity caps and royalty lines are unchanged from base-v6 (`work/prism-concept/base-v6/results/cost_supply_v6*.json`).

---

## 4a. Improve list re-sorted strictly by score (task 4)

*In plain words: the top-50 list is now in pure score order (Money × Ease × Claim), with each use keeping its old number as its ID.*

Rule: Score = M × E × C, highest first. Ties go to higher Money, then higher Ease, then the old rank. **No M/E/C score changed.** The fresh numbers moved by at most ~8 %, and the CPU sim narrowed use 8's benefit without changing its band. The IMPROVE/REINVENT marks are kept. The 14 REINVENT picks are kept: uses 2, 3, 4, 8, 22, 24, 35, 36, 37, 42, 43, 44, 47, 50. The chart was regenerated as bars by score.

| New rank | Use # | Use | Score | Path |
|---|---|---|---|---|
| 1 | 1 | GPUs and AI accelerators | 5×3×4 = 60 | IMPROVE |
| 2 | 2 | HBM-class stacked AI memory | 5×3×4 = 60 | REINVENT |
| 3 | 10 | Optical transceivers and co-packaged optics | 4×4×3 = 48 | IMPROVE |
| 4 | 3 | Data-centre campuses and grid-tied power islands | 5×3×3 = 45 | REINVENT |
| 5 | 4 | Data-centre racks (power, cooling and shared light shelf) | 4×3×3 = 36 | REINVENT |
| 6 | 8 | CPUs | 4×3×3 = 36 | REINVENT |
| 7 | 9 | Custom AI ASICs and non-GPU accelerators | 4×3×3 = 36 | IMPROVE |
| 8 | 11 | Network switches | 4×3×3 = 36 | IMPROVE |
| 9 | 14 | Supercomputers and HPC systems | 4×3×3 = 36 | IMPROVE |
| 10 | 15 | PCs and workstations | 3×3×3 = 27 | IMPROVE |

Biggest moves: use 10 (optical transceivers, 48) rises from 10th to **3rd**. Uses 5, 6, 7 (cars, phones, power plants; 24 each) fall from 5–7 to 18–20. Uses 11, 14 (36 each) and 15 (PCs, 27) move into the top 10.

## 5. One NVL72 reference (and where the files differed)

*In plain words: every "times better than NVIDIA" figure now uses the same, current NVIDIA rack.*

**Reference used everywhere in this pass:** NVIDIA **Vera Rubin NVL72**: 72 GPUs, **20.7 TB HBM4, 1,400 TB/s**, **227 kW (MaxP)**; MaxQ 187 kW; 45 °C liquid inlet; 100 % liquid-cooled, fanless trays. That is **6.17 TB/s per kW**. Sources: [NVIDIA VR NVL72 datasheet (PDF)](https://dam-cdn.nvd.orangelogic.com/AssetLink/v5rf2icnf86o26e464tf6djn23r8ibhe.pdf); [nvidia.com VR NVL72 page](https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/); [NVIDIA VR tuning guide](https://docs.nvidia.com/dccpu/vera-mn-perf-tuning-guide/power-thermals.html).

| Where | What it used | Effect |
|---|---|---|
| ceiling-v4 `rack_v4` | GB200 NVL72: 576 TB/s at 132 kW = 4.36 TB/s per kW | Ratios ~41 % too high vs VR (e.g. 28.8× → 20.4×) |
| gpu-v5 | Rubin per-GPU 19.2 TB/s (package comparison, not rack) | Fine as a package comparison; not a rack ratio |
| base-v6 | VR NVL72 1,400 TB/s / 227 kW | Matches the reference |
| Public sources | Supermicro states 1.6 PB/s; launch material said 22 TB/s per GPU (= 1,584 TB/s); one site says NVIDIA gives no kW | We use the datasheet 1,400 TB/s and 227 kW MaxP; other figures noted, not used |

---

## 6. New CPU simulation (REINVENT use 8)

*In plain words: we put the methods into a server CPU and compared it with today's best public server chips.*

**Baselines (public):** AMD EPYC 9965 (192 cores, 500 W, 12-channel DDR5-6400 = 614 GB/s, $11,988 per 1k units; launch $14,813). Intel Xeon 6980P (128 cores, 500 W, MRDIMM-8800 = 844.8 GB/s, $13,955). Latency anchors (Chips and Cheese): DRAM 115–129 ns; core-to-core 150 ns across chiplets and 45 ns within one; +31–39 ns under load. Die-to-die links: AMD ISSCC 2020 about 2 pJ/b; modern about 0.3 pJ/b (JSSC).

**What the simulated CPU uses (the methods):**
- TwinPath short/long optical paths on the long die-to-die and cross-chip routes.
- HoldGate latches at the ends.
- Light only on change (latch-driven laser gating).
- The latch activity signal driving voltage, cooling and routing.
- Optional memory towers on the package.

Core logic itself is unchanged (implementation option: open or licensed cores).

| Result (20,000-run Monte Carlo, seed 20261116) | Today | Near (2028–30) | Ceiling |
|---|---|---|---|
| Chip power saved at the same work, p10 / p50 / p90 | 9.1 / **11.0** / 13.1 % | 9.7 / 11.6 / 13.7 % | 10.3 / 12.2 / 14.4 % |
| Corners (all-low / all-high assumptions) | 3.7–21.8 % | 4.1–22.4 % | 4.7–23.1 % |
| Same power → more work | 1.14–1.21× (p50 1.17×) | 1.15–1.23× | — |
| DRAM latency cut, DDR5 kept | 13–22 % (p50 17 %, about 21 ns) | same | same |
| DRAM latency cut, on-package towers | **18–28 %** (p50 23 %, about 28 ns) | same | same |
| Core-to-core latency cut (cross-chiplet) | 21–36 % | same | same |

**Memory bandwidth with towers on the package:**

| Build | Bandwidth | vs EPYC | Tower W | Package W |
|---|---|---|---|---|
| Gen-1 today, 2 × 1,024-bit towers | **4.61 TB/s** | 7.5× (5.5× Xeon) | 128 | 628 |
| Gen-1 today, 4 × 4,096 | 36.9 TB/s | 60× | 1,015 | — |
| Gen-2 near, 2 × 1,024 | 6.4 TB/s | 10.4× | 53 | — |
| Gen-2 near, 4 × 4,096 | 51.2 TB/s | 83× | 425 | — |

**Cost, yield and time (A):**

| Base | Package yield | Added cost per CPU | Per good unit (incl. scrapped dies) | First unit | Ramp |
|---|---|---|---|---|---|
| Bridge base | **90.4 %** (vs 98.5 % baseline) | **$470–1,410** | $981–2,069 | 18 months | +6–12 months |
| Glass base | 73.8 % | $520–1,610 | $2,456–4,150 | 30 months | +6–12 months |

Against a $12k–14k chip price and a 50–56 % CPU gross margin (A), the bridge-base version pays for itself if the 11 % power cut or the 17 % more work at the same power is worth about 10 % in price.

**Supply/export:** same chain as the GPU tiers (§8). Server CPUs above the BIS performance thresholds are licence-controlled for China/D:5 and, since 16 Nov 2026, for Indonesia, Malaysia, Singapore, Thailand and Brazil (unless a US-parent end user).

**Second check:** the Monte-Carlo medians sit between the low and high corners for all three horizons. The old un-simulated estimate (9–28 %) was too high at the top. The use-8 entry in the improve list is updated.

---

## 7. Costs, profit, production speed, tariffs, trade deals, export controls, friendly vs restricted countries

*In plain words: what the chips cost to make, how fast they can be made, what taxes and rules apply, and where they can be made and sold.*

- **Costs and profit:** see §4 (packages and racks) and §6 (CPU). Gross margin at kilowatt-parity pricing stays about **70–74 %** in every tier. The best tier has the lowest cost per TB/s ($100–105).
- **Production speed:** 18 / 21 / 30 months to the first unit for cheapest / in-between / best. The best tier waits on the US glass-core plant (Absolics, Covington GA; mass production targeted end-2026, after missed 2024–25 targets). Bridge-base assembly is capacity-limited in Taiwan (one foundry dominates).
- **Tariffs:**
  - Section 232 chip duty (from 15 Jan 2026): 25 % on two narrow H200/MI325X-class bands; broader tariffs "may follow".
  - US–Taiwan deal (15 Jan 2026): reciprocal tariff capped at 15 %; duty-free import quotas for firms building US capacity.
  - US–Korea (Nov 2025): terms no worse than Taiwan's on future 232 chip tariffs.
  - China-origin integrated circuits: Section 301 at 50 % since 1 Jan 2025 (counsel to confirm).
  - The plan makes nothing in China, so no duty enters the tier costs (sources in `work/prism-concept/base-v6/BASE-v6.md` §tariffs).
- **Export controls:**
  - China/Macau: case-by-case review only below TPP 21,000 and 6,500 GB/s, so **all tiers here stay under the strict policy** (FR 2026-00789).
  - **BIS interim final rule, 16 Nov 2026:** licence needed for advanced chips to **Indonesia, Malaysia, Singapore, Thailand and Brazil**, unless the end user's ultimate parent is US-headquartered (with reporting). Effective on Federal Register publication ([BIS](https://www.bis.gov/media/documents/rin-0694-ak50.pdf); [KPMG](https://kpmg.com/us/en/taxnewsflash/news/2026/11/commerce-advanced-semiconductor-export-controls.html)). One summary listed only four countries; the BIS text governs.
  - Licensing the methods to foreign persons can be a deemed export: counsel first.
  - **The US-specific gallium/germanium/antimony export-ban suspension by China runs only to 27 Nov 2026 (11 days).**
- **Friendly vs restricted (making / selling):**
  - Core allied, deal-covered: US, Taiwan, Korea, Japan (make: yes; sell: yes, with EAR licence checks).
  - Other allies: EU, UK, Canada, Australia (partial making: lasers and photonics).
  - **Licence-required since 16 Nov 2026:** Indonesia, **Malaysia, Singapore**, Thailand, Brazil (assembly/test only with licence diligence).
  - Restricted: China, Macau, D:5 countries (no make, no sell above thresholds). These are also the main source of indium, gallium and germanium.
- **Correction carried into the improve list (task 4):** Singapore and Malaysia both now need licences. `research/MARKET-SUPPLY-2026-11-16.md` still lists both as friendly. It was **not edited** (outside scope) — flagged in §12.

---

## 8. US vs foreign and all-US option

*In plain words: which parts can be made in the US today, which cannot, and what an all-American version would cost and how long it would take, assuming Asian and other foreign sources could be cut off.*

**Assumption (project, 8:09 PM):** treat Asian and other foreign sources as possibly unavailable (geopolitical risk). The all-US variant puts every fab, assembly and test step in the US. Materials with no US source are flagged as gaps, not assumed away.

### 8.1 Every component and material, US or foreign

| Component / material | Used in | Main suppliers and fabs (country) | US source today? | Gap? |
|---|---|---|---|---|
| Logic dies (GPU, CPU) | all | TSMC (Taiwan); **TSMC Arizona (US, N4 in volume)**; **Intel Arizona/Oregon (US, 18A/Intel 3)**; Intel Ireland; **Samsung Taylor TX (US, ramping)** | **Yes** (TSMC AZ sold out to late 2027) | No |
| HBM-class DRAM stacks | GPU tiers | SK hynix, Samsung (Korea); Micron (US company; fabs Japan/Taiwan; HBM packaging Taiwan, Singapore 2027) | **No** (SK hynix Indiana HBM Q3 2029; Micron Idaho DRAM wafers mid-2027, US HBM packaging after ID2, late 2028+) | **GAP** |
| DDR5 DIMMs | CPU | Micron (Japan/Taiwan fabs), SK hynix, Samsung (Korea) | Partial (Idaho 2027+) | **GAP** |
| Bridge interposer / 2.5D assembly (B0opt) | Cheapest, In-between | TSMC CoWoS-L (Taiwan); **Intel EMIB Rio Rancho NM (US)** / Penang (Malaysia); **Amkor Peoria AZ (US, early 2028)** | **Yes** (Intel EMIB now) | No |
| Organic substrate (ABF film) | B0opt tiers, CPU | Ajinomoto (Japan, >95 %); Ibiden, Shinko (Japan); Unimicron, Nan Ya, Kinsus (Taiwan); SEMCO (Korea); AT&S (Austria/China) | **No** | **GAP** |
| Low-expansion glass cloth (T-glass) | B0opt cores | Nittobo (Japan) | **No** | **GAP** |
| Glass-core base (B2) | Best-in-slot | **Absolics, Covington GA (US, qualifying)**; Intel AZ pilot / NM (~2030); Korean lines 2027–28 | Yes (qualifying) | No |
| Glass waveguides | B2 | **Corning (US, NY/KY)** | Yes | No |
| Silicon-photonics light tiles | all | TSMC COUPE (Taiwan); **GlobalFoundries Malta NY**; **Intel NM**; **Tower Newport Beach CA** (Israeli-owned); **AIM Photonics NY** | Yes (a generation behind Taiwan) | No |
| Germanium (photodetectors) | light tiles | imports: Belgium, Canada, China, Germany | Partial (no US primary refinery; >50 % imported, USGS 2026) | **GAP** |
| InP laser chips | all | **Coherent Sherman TX (US, 6-inch, in production)**, Sweden; Lumentum Japan/UK (US fab ~2028); Broadcom; Chinese makers | Yes | No |
| InP substrates (wafers) | lasers | AXT (US company, made in Beijing); Sumitomo, JX (Japan) | **No** (none found; China licence since Feb 2025) | **GAP** |
| Indium | InP, solder | China ~70 %; Korea, Japan, Canada | **No** (100 % imported, USGS 2026) | **GAP** |
| Gallium | GaN power, GaAs | China ~99 % of primary; Canada, Japan, Germany | **No** (100 % imported, USGS 2026) | **GAP** |
| SiC power (800 VDC) | rack | **Wolfspeed NC/NY**, **onsemi (US/Czech)**, Infineon (Germany) | Yes | No |
| VRMs / power stages | board, base | **TI Dallas/Lehi (US)**; Infineon, MPS (Asian foundries) | Yes | No |
| Fibre and connectors | all | **Corning NC**, **US Conec NC**; Fujikura, Sumitomo (Japan) | Yes | No |
| Silicon wafers / polysilicon | dies, tiles | **GlobalWafers Sherman TX**, **Hemlock MI**; Shin-Etsu, SUMCO (Japan); SK Siltron (Korea) | Yes (300 mm ramping) | No |
| EUV / DUV lithography | logic | ASML (Netherlands; light source Cymer San Diego, US, ASML-owned); Nikon, Canon (Japan) | **No** | **GAP** |
| Photoresists / wet chemicals | dies, tiles | JSR, TOK, Shin-Etsu (Japan); **DuPont, Entegris (US)** | Partial (EUV resists mostly Japan) | **GAP** |
| Coolant distribution, pumps, cold plates | rack | **Vertiv, Boyd, Motivair (US)**; CoolIT (Canada); quick-connects **Parker, CPC (US)**, Stäubli (Switzerland), Danfoss (Denmark) | Yes | No |
| NdFeB magnets (pump, fan and valve motors) | rack, vents | China >90 %; **MP Materials Fort Worth TX (US, in production since Dec 2025, ~1,000 t/yr design, <0.4 % of world)** | Partial | **Partial gap** |

### 8.2 All-US variant: cost, yield and time vs the mixed chain (A)

Assumed US cost premiums (A): logic +5–20 % (a stress case of +140 % follows SemiAnalysis's 2.4×). Memory +10–30 %. Packaging +10–40 %. Rack subsystem +5–20 %. Public anchors for the logic premium: TechInsights about 10 %; AMD CEO 5–20 %; Macquarie up to 30 %. Yield −0 to −5 points (new US lines). Timing is set by the slowest US step: US HBM about Q3 2029 + 6 months.

| Tier (T4 Best cell) | Mixed COGS per rack | All-US COGS per rack | Stress | Gross margin at parity: mixed → US | Yield: mixed → US | First unit: mixed → US |
|---|---|---|---|---|---|---|
| Gen-2 Cheapest/fastest | $9.6–10.1M | **$10.7–14.1M (+11–39 %)** | $19.5M | 72–74 % → 64–69 % | 87.8 % → 82.8–87.8 % | 18 → **40 months (+22)** |
| Gen-2 In-between | $10.3–10.8M | $11.4–15.1M | $20.9M | 70–72 % → 61–67 % | 87.3 % → 82.3–87.3 % | 21 → 40 (+19) |
| Gen-2 Best-in-slot | $10.0–10.5M | $11.1–14.6M | $20.3M | 71–73 % → 62–68 % | 63.8 % → 58.8–63.8 % | 30 → 40 (+10) |
| Gen-1 tiers | $9.6–10.8M | $10.6–15.1M | $19.4–20.9M | similar | similar | 18–30 → 40 |
| **CPU, bridge base** | $6,256–8,063 per CPU | **$6,631–9,998** | — | — | 90.4 % → 85.4–90.4 % | 18 → 18 (DDR5 kept, US DDR5 mid-2027) or **40 with towers** |
| CPU, glass base | $7,731–10,144 | $8,195–12,579 | — | — | 73.8 % → 68.8–73.8 % | 30 → 30 / 40 |

The T3 Datacentre cells show the same percentages (`results/us_supply.json`). An all-US build is possible for logic, photonics, lasers, glass, power and fibre today. **US HBM sets the timeline.**

### 8.3 Items with no US source today, and whether a new invention or process could remove the dependence (candidates only — none started)

| Gap | Could a new invention/process remove it? | Candidate (list only) |
|---|---|---|
| HBM-class DRAM stacks | **Possibly** | the towers already replace in-stack wires with light. A stacking/attach method that lets a US DRAM fab (Idaho) build towers without foreign TSV-stacking lines |
| DDR5 DIMMs (CPU) | **Yes, by design** | On-package towers (CPU option B) remove the DIMM dependence |
| ABF build-up film / organic substrates | **Possibly** | A non-ABF US polymer build-up on a glass core; or direct glass routing that needs fewer build-up layers |
| T-glass cloth | **Yes** | The glass-core base (B2) removes the woven-glass core |
| Germanium | Possibly | All-silicon or other US-sourced detectors; Ge reclaim from scrap |
| InP substrates | Partly | Fewer laser chips per rack (gating already cuts laser power); lasers grown on US silicon or GaAs; a laser source that avoids InP |
| Indium | Partly | Recycling/recovery; indium-free solders and laser materials |
| Gallium | Partly | Silicon-only or SiC power stages at the base (SiC is US-made); gallium recovery |
| EUV/DUV tools | No (outside this field) | — |
| EUV photoresists | No (outside this field) | — |
| NdFeB magnets (partial) | Possibly | Ferrite or reluctance motors for pumps/valves; magnet-free vent actuators (shape-memory or electrostatic) |

---

## 9. New embodiment: vented cooling enclosure (the idea, 8:49 PM)

*In plain words: vents, flaps or coolant valves that open just before the chip heats up, because the latch activity signal says the heat is coming. We tested every level alone, every mix, and the whole system enclosed together.*

**Bottom line:** in liquid-cooled racks, predictive vents/valves cut **total rack power by about 1.0–1.8 %**. They also let the chips run with about **half the thermal margin (10 % → 5 %)**. That is worth **+3 % package TB/s** in the real base-v6 Gen-2 Best T4 model, at +5.6 % kW (§10), and +5–6 % in the ceiling-v4 families. **In the air-cooled workstation the gain is negligible** (−0.2 to +0.6 % power; it can even be worse). **Sensor-driven vents (the prior-art style) are worse than the current design.** The prediction is what makes the vents pay.

**What was modelled (all (A) unless cited):**
- **Systems and workloads:** three systems (Gen-2 Best T4 liquid rack, 7 packages; Gen-2 Value T4 liquid rack, 46 packages; Gen-2 T2 air-cooled workstation) × two workloads (synchronised training; mixed inference).
- **Layout:** 4 heat zones per package. Rows of 4 racks share one coolant unit.
- **Response times:** valve/flap response package 0.2 s, board 0.5 s, tray 1 s, rack 3 s; pump 2 s; fan 3 s.
- **Thermal model:** die-to-coolant time constant 1 s (liquid) / 8 s (air). Thermal budget 45 K from 40 °C inlet to the 85 °C tower limit (same as ceiling-v4).
- **Cooling power:** the current design's cooling overhead is 2.5 % of IT (base-v6 L1 assumption) or 4 % for air. Public anchors for air: modern server fans 2–4 % ([ASME/NSF](https://par.nsf.gov/servlets/purl/10058020)), 5–15 % ([SIGARCH](https://www.sigarch.org/to-measure-is-to-know-breaking-down-datacenter-power-consumption/)). Vera Rubin NVL72 trays are 100 % liquid-cooled and fanless (NVIDIA); one vendor reports 96 % liquid / 4 % air heat capture ([Lenovo](https://lenovopress.lenovo.com/lp2527-lenovo-nvidia-vera-rubin-nvl72)).
- **Margin rule:** today's 10 % margin equals the current design's transient guard. Margin scales with the guard and has a 5 % floor.
- **Costs:** valve $20–80 per package zone set, $30–100 per board, $50–200 per tray, $500–3,000 per rack. Shared sealed enclosure $2–10k per rack. Electricity $0.08/kWh.
- **Wear-out rules:** Arrhenius 0.7 eV; Coffin–Manson exponent 2.

**How each combination was tested:** for every option (each level alone, all 11 mixes, all four with separate controllers, and the whole system enclosed under one controller with 0.1 / 0.2 / 0.5 / 1.0 s look-ahead), the simulation searched for the smallest guard that never exceeds 85 °C. It stops when the step is below 0.05 K, which is the iterate-to-limit loop. Each option was then scored for temperature, cooling power, total power, margin, cost and wear-out.

**Ranking (liquid racks; same order in both liquid systems and both workloads):**

| Tier | Combination | Δ total rack power | Margin | Cost per rack | Payback | Why |
|---|---|---|---|---|---|---|
| **Best-in-slot (winner)** | **Whole system enclosed: package + board + tray + rack vents under one controller, latch signal + 0.2 s look-ahead** | **−1.33 to −1.79 %** | 5 % (guard ≈ 0) | $3.2k–15.7k (7 pkgs) / $5.3k–23.6k (46 pkgs) | 0.3–2.5 years | The fastest valve sits at the heat (package). The short look-ahead removes the last guard. It beats package-only by only **0.1–0.35 points (< 1 %)** |
| **Cheapest / fastest** | **Package-level vents only** | −1.00 to −1.69 % | 5 % | **$140–560** (7 pkgs) / $920–3,680 (46) | < 0.1–0.5 years | Does 74–95 % of the winner's job. The package valve is the fastest actuator, closest to the heat |
| **In-between** | **Package + rack** | −1.18 to −1.69 % | 5 % | $640–3,560 / $1,420–6,680 | 0.1–0.8 years | Same power as package-only, but the **smallest temperature swings** (3.9–11.5 K vs 8.8–16 K), so the best solder-fatigue life |
| Avoid | Rack only | **+0.5 to +1.1 % (worse)** | 11–17 % | $500–3,000 | never | Slow valve plus extra pressure drop; adds nothing over the predictive pump already in the design |
| Avoid | Vents at all levels but sensor-driven | +3.9 to +5.2 % (worse) | 17–27 % | as above | never | Reacts after the heat. Shows the value is in the prediction |

**Why the package level wins:** the second-method check (§11) shows almost all of the saving comes from **speed** (a 0.2 s valve right at the heat lets the loop run with a thinner guard). Very little comes from sending coolant only where it is needed. Within one rack the packages' loads move together (training), and even in mixed inference the zoning effect is under 0.05 points. Higher levels add pressure drop and are slower, so each added level gains under 1 %.

**Change vs the current design at each level (Gen-2 Best T4 liquid; training / mixed inference):**

| Level alone | Δ peak temp | Δ mean temp | Cooling (% of IT): 2.50 now → | Δ total power | Margin |
|---|---|---|---|---|---|
| Package | peak held at the 85 °C limit, as in the current design (the guard is what shrinks) | +8.2 / +4.6 K | 0.77 / 1.41 | −1.69 / −1.06 % | 5 % |
| Board | to the limit | +5.1 / +2.5 K | 1.04 / 1.70 | −1.43 / −0.78 % | 5 % |
| Tray | to the limit | +2.5 / +1.3 K | 1.56 / 2.05 | −0.91 / −0.44 % | 7.1–7.4 % |
| Rack | — | +0.2 / +1.2 K | 3.04 / 3.65 | +0.53 / +1.12 % | 11–17 % |
| Whole system enclosed | to the limit | +10.2 / +10.8 K | 0.66 / 1.13 | −1.79 / −1.33 % | 5 % |

**Performance from the thermal headroom:** the margin falls from 10 % to 5 %. Checked in the real tower models (§11):
- ceiling-v4 Gen-2 ceiling: +6.2 % (14,352 → 15,237 TB/s).
- Gen-2 near: +5.4 %.
- Gen-1 ceiling: +4.7 %.
- base-v6 Gen-2 Best T4: +3.0 % delivered (14,754 → 15,197 TB/s) but +5.6 % kW, so TB/s per kW −2.5 %.
- Power-capped cells (Gen-2 Value T4, Gen-1 T3): **0 %**.

**Cost, yield, reliability:**
- **Cost and payback:** valves cost $140–23,600 per rack, i.e. 0.002–0.3 % of a $7.8–8.8M rack. Energy saved is about $7k–12.5k per 1 MW rack-year at $0.08/kWh.
- **Yield:** none. Vents sit on the cold plate or manifold, not inside the package. Building them into the package lid would add an attach step (×0.995–0.999, A).
- **Reliability (A):** valve failures 0.06–4 per rack-year (MTBF 200k–1M h). With fail-open valves a failure only loses the saving. Mean temperature rises 1–12 K, so wear-out life is ×0.47–0.92. Temperature swings fall, so cycling life is ×1.2–21. **Net reliability depends on which failure mode dominates — a lab question.** Holding mean temperature at today's level and taking a smaller power saving is an option.

**Air-cooled workstation (T2):**
- Package-only: −0.24 % (mixed) to +0.60 % (training) total power. Whole system enclosed: +1.3 to +2.4 % (worse).
- Second method: −0.5 to −0.7 points. **Negligible.**
- The current design's guard is already only 0.8–1.3 K, because air-cooled chips heat slowly.

**US vs foreign supply for the vent hardware:**
- Coolant valves, quick-connects and CDUs: US makers exist — Parker (OH/CT), CPC/Dover, Motivair (NY, "Made in USA"), Vertiv, Boyd, LiquidStack (TX). Foreign: Stäubli (Switzerland/France), Danfoss (Denmark/Germany), CoolIT (Canada). Sources: [Motivair](https://www.motivaircorp.com/products/quick-connects/), [connector supply chain](https://www.jaredwatkins.com/research/datacenters/cooling/liquid-cooling-connector-supply-chain/).
- Fans: mostly Taiwan/Japan/Germany makers.
- **Gap:** the NdFeB magnets in pump, fan and valve motors are >90 % Chinese. The only US source is MP Materials, Fort Worth TX (in production since Dec 2025, about 1,000 t/yr, under 0.4 % of world supply) ([MP Q3 2026](https://investors.mpmaterials.com/investor-news/news-details/2026/MP-Materials-Reports-Third-Quarter-2026-Results/default.aspx)).
- An all-US vent build is feasible for valves and plumbing now. Motors depend on magnet supply. A magnet-free actuator (shape-memory, electrostatic or ferrite) is a listed candidate only.

**Is it a new claim group?** **Probably not on its own.** Close prior art covers load- or workload-predicted fans and vents (§13). It fits best as **dependent claims under the existing latch-activity-signal group (F)**. The distinguishing features to keep:
- (a) the trigger is the HoldGate latch data-change count;
- (b) a fast flow element at the package, opened ahead of the heat;
- (c) any one or more of the four levels;
- (d) air or liquid flow elements;
- (e) optional one-controller enclosure with scheduler look-ahead;
- (f) fail-open.

Counsel should decide.

**Every combination, Gen-2 Best T4 liquid rack** (all three systems are in `results/vent_tables.md` and `results/vent_sim.json`):
**Gen-2 Best T4 (liquid, 7 pkgs/rack) — training (synchronised)**

| Option | Guard K | Peak °C | Mean °C (Δ) | Swing K | Cooling % of IT | Δ total power | Margin | Perf if thermal-bound | Cost $/rack | Energy $/rack/yr | Wear-out life × | Cycling life × |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| industry reactive (no vents, sensor-driven) | 17.09 | 85.0 | 66.3 (-4.9) | 26.55 | 12.14 | +9.40 % | 18.1 % | -9.0 % | 0–0 | -65,903 | 1.406 | 0.717 |
| CURRENT DESIGN (latch-signal predictive pump, no vents) | 9.44 | 85.0 | 71.2 (+0.0) | 22.48 | 2.50 | +0.00 % | 10.0 % | +0.0 % | 0–0 | 0 | 1.0 | 1.0 |
| vents all levels, sensor-driven (prior-art style) | 15.6 | 85.0 | 69.4 (-1.8) | 23.02 | 7.54 | +4.92 % | 16.5 % | -7.2 % | 1,200–5,660 | -34,493 | 1.132 | 0.954 |
| vents: package | 2.0 | 85.0 | 79.4 (+8.2) | 8.75 | 0.77 | -1.69 % | 5.0 % | +5.6 % | 140–560 | 11,830 | 0.578 | 6.6 |
| vents: board | 4.4 | 85.0 | 76.3 (+5.1) | 13.14 | 1.04 | -1.43 % | 5.0 % | +5.6 % | 210–700 | 9,986 | 0.709 | 2.927 |
| vents: tray | 6.95 | 85.0 | 73.7 (+2.5) | 18.12 | 1.56 | -0.91 % | 7.4 % | +2.9 % | 350–1,400 | 6,405 | 0.844 | 1.539 |
| vents: rack | 10.47 | 85.0 | 71.4 (+0.2) | 22.54 | 3.04 | +0.53 % | 11.1 % | -1.2 % | 500–3,000 | -3,721 | 0.986 | 0.995 |
| vents: package+board | 2.0 | 85.0 | 79.4 (+8.2) | 8.75 | 0.81 | -1.65 % | 5.0 % | +5.6 % | 350–1,260 | 11,563 | 0.578 | 6.6 |
| vents: package+tray | 2.0 | 85.0 | 79.4 (+8.2) | 8.75 | 0.81 | -1.65 % | 5.0 % | +5.6 % | 490–1,960 | 11,563 | 0.578 | 6.6 |
| vents: package+rack | 2.29 | 85.0 | 81.3 (+10.1) | 6.13 | 0.76 | -1.69 % | 5.0 % | +5.6 % | 640–3,560 | 11,865 | 0.511 | 13.448 |
| vents: board+tray | 4.4 | 85.0 | 76.3 (+5.1) | 13.14 | 1.09 | -1.38 % | 5.0 % | +5.6 % | 560–2,100 | 9,643 | 0.709 | 2.927 |
| vents: board+rack | 5.05 | 85.0 | 77.0 (+5.8) | 12.92 | 1.13 | -1.34 % | 5.3 % | +5.2 % | 710–3,700 | 9,377 | 0.677 | 3.027 |
| vents: tray+rack | 7.83 | 85.0 | 74.1 (+2.9) | 17.95 | 1.80 | -0.69 % | 8.3 % | +1.9 % | 850–4,400 | 4,800 | 0.821 | 1.568 |
| vents: package+board+tray | 2.0 | 85.0 | 79.4 (+8.2) | 8.75 | 0.84 | -1.61 % | 5.0 % | +5.6 % | 700–2,660 | 11,304 | 0.578 | 6.6 |
| vents: package+board+rack | 2.29 | 85.0 | 81.3 (+10.1) | 6.13 | 0.80 | -1.66 % | 5.0 % | +5.6 % | 850–4,260 | 11,619 | 0.511 | 13.448 |
| vents: package+tray+rack | 2.29 | 85.0 | 81.3 (+10.1) | 6.13 | 0.80 | -1.66 % | 5.0 % | +5.6 % | 990–4,960 | 11,619 | 0.511 | 13.448 |
| vents: board+tray+rack | 5.05 | 85.0 | 77.0 (+5.8) | 12.92 | 1.18 | -1.29 % | 5.3 % | +5.2 % | 1,060–5,100 | 9,019 | 0.677 | 3.027 |
| vents: package+board+tray+rack | 2.29 | 85.0 | 81.3 (+10.1) | 6.13 | 0.83 | -1.62 % | 5.0 % | +5.6 % | 1,200–5,660 | 11,367 | 0.511 | 13.448 |
| WHOLE SYSTEM ENCLOSED (all levels, one controller, 0.2 s look-ahead) | 0.01 | 85.0 | 81.4 (+10.2) | 7.93 | 0.66 | -1.79 % | 5.0 % | +5.6 % | 3,200–15,660 | 12,537 | 0.507 | 8.036 |

**Gen-2 Best T4 (liquid, 7 pkgs/rack) — mixed inference**

| Option | Guard K | Peak °C | Mean °C (Δ) | Swing K | Cooling % of IT | Δ total power | Margin | Perf if thermal-bound | Cost $/rack | Energy $/rack/yr | Wear-out life × | Cycling life × |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| industry reactive (no vents, sensor-driven) | 9.91 | 85.0 | 69.7 (-2.9) | 19.11 | 4.94 | +2.38 % | 18.9 % | -9.9 % | 0–0 | -16,679 | 1.22 | 0.9 |
| CURRENT DESIGN (latch-signal predictive pump, no vents) | 5.25 | 85.0 | 72.6 (+0.0) | 18.13 | 2.50 | +0.00 % | 10.0 % | +0.0 % | 0–0 | 0 | 1.0 | 1.0 |
| vents all levels, sensor-driven (prior-art style) | 11.93 | 85.0 | 73.1 (+0.5) | 14.73 | 6.44 | +3.85 % | 22.7 % | -14.1 % | 1,200–5,660 | -26,988 | 0.967 | 1.515 |
| vents: package | 1.15 | 85.0 | 77.2 (+4.6) | 15.95 | 1.41 | -1.06 % | 5.0 % | +5.6 % | 140–560 | 7,457 | 0.735 | 1.292 |
| vents: board | 2.35 | 85.0 | 75.1 (+2.5) | 16.66 | 1.70 | -0.78 % | 5.0 % | +5.6 % | 210–700 | 5,480 | 0.845 | 1.184 |
| vents: tray | 3.73 | 85.0 | 73.9 (+1.3) | 17.32 | 2.05 | -0.43 % | 7.1 % | +3.2 % | 350–1,400 | 3,048 | 0.916 | 1.096 |
| vents: rack | 8.65 | 85.0 | 73.8 (+1.2) | 15.38 | 3.65 | +1.12 % | 16.5 % | -7.2 % | 500–3,000 | -7,849 | 0.922 | 1.39 |
| vents: package+board | 1.15 | 85.0 | 77.2 (+4.6) | 15.95 | 1.48 | -1.00 % | 5.0 % | +5.6 % | 350–1,260 | 6,987 | 0.735 | 1.292 |
| vents: package+tray | 1.15 | 85.0 | 77.2 (+4.6) | 15.95 | 1.48 | -1.00 % | 5.0 % | +5.6 % | 490–1,960 | 6,987 | 0.735 | 1.292 |
| vents: package+rack | 1.97 | 85.0 | 82.7 (+10.1) | 3.93 | 1.24 | -1.22 % | 5.0 % | +5.6 % | 640–3,560 | 8,571 | 0.513 | 21.282 |
| vents: board+tray | 2.35 | 85.0 | 75.1 (+2.5) | 16.66 | 1.78 | -0.70 % | 5.0 % | +5.6 % | 560–2,100 | 4,913 | 0.845 | 1.184 |
| vents: board+rack | 3.99 | 85.0 | 78.4 (+5.8) | 10.91 | 1.76 | -0.72 % | 7.6 % | +2.7 % | 710–3,700 | 5,018 | 0.679 | 2.762 |
| vents: tray+rack | 6.37 | 85.0 | 76.0 (+3.4) | 13.16 | 2.54 | +0.04 % | 12.1 % | -2.3 % | 850–4,400 | -301 | 0.795 | 1.898 |
| vents: package+board+tray | 1.15 | 85.0 | 77.2 (+4.6) | 15.95 | 1.54 | -0.93 % | 5.0 % | +5.6 % | 700–2,660 | 6,524 | 0.735 | 1.292 |
| vents: package+board+rack | 1.97 | 85.0 | 82.7 (+10.1) | 3.93 | 1.30 | -1.17 % | 5.0 % | +5.6 % | 850–4,260 | 8,185 | 0.513 | 21.282 |
| vents: package+tray+rack | 1.97 | 85.0 | 82.7 (+10.1) | 3.93 | 1.30 | -1.17 % | 5.0 % | +5.6 % | 990–4,960 | 8,185 | 0.513 | 21.282 |
| vents: board+tray+rack | 3.99 | 85.0 | 78.4 (+5.8) | 10.91 | 1.84 | -0.64 % | 7.6 % | +2.7 % | 1,060–5,100 | 4,464 | 0.679 | 2.762 |
| vents: package+board+tray+rack | 1.97 | 85.0 | 82.7 (+10.1) | 3.93 | 1.36 | -1.11 % | 5.0 % | +5.6 % | 1,200–5,660 | 7,786 | 0.513 | 21.282 |
| WHOLE SYSTEM ENCLOSED (all levels, one controller, 0.2 s look-ahead) | 0.01 | 85.0 | 83.4 (+10.8) | 4.83 | 1.13 | -1.33 % | 5.0 % | +5.6 % | 3,200–15,660 | 9,342 | 0.491 | 14.09 |



---

## 10. Iterate-to-the-limit pass (project, 8:53 PM): where each design stopped and why

*In plain words: we kept tweaking until a round gained under 1 %, or hit a physical or manufacturing wall.*

The models' own improvement loops normally keep a change only if it gains ≥ 2 %. We reran them at ≥ 1 % (and the "trim" rules at 99 % instead of 98 %) on a separate copy (`work1pct/`).

| Design | Gain in the 1 % round | Where it stopped and why |
|---|---|---|
| Gen-1 today (101.4 TB/s) | 0 % | Stopped at today's hard limits: 18 Gb/s lane rate, 32 colours, 1 cooling stack (C1), 15 % margin. Today's parts allow nothing more |
| Gen-1 near | 0 % | Converged at 1 % |
| Gen-1 ceiling | **+1.6 %** (3,145.7 → 3,194.9; loss cut 3 → 4 dB) | Then stopped. Optical loss at its 4 dB limit (A) |
| Gen-2 near | 0 % (wall power trimmed) | Stopped at the near-term knob limits (25 Gb/s, 64 colours, cooling C4, 30 °C inlet) |
| Gen-2 ceiling (14,352 TB/s) | 0 % | **Every knob at its allowed limit:** 32 Gb/s lane (latch capacitance limit, A), 128 colours, best cooling C5, 30 °C inlet, 10 % margin, 4 dB loss cut, 30 % laser efficiency. Next limit is physics/engineering (A), not search |
| gpu-v5 / base-v6 Gen-2 Best T4 | +0.17 % (14,729.7 → 14,754.3) | **Stopped: the endpoint layer cannot carry more around-site traffic** (built 15,286 vs delivered 14,754). Within the random-number spread |
| base-v6 Gen-2 Middle T4 | +0.9 % (4,224.0 → 4,262.4) | Stopped at the 25 kW package cap |
| base-v6 Gen-2 Value T2 | **+10.7 %** (158.2 → 175.1; warmer 41 °C inlet, 8 sites) | Stopped at the 2 kW workstation cap. Within ~±3 % random spread |
| base-v6 Gen-2 Value T1 | **+4.3 %** (53.0 → 55.3) | Stopped at the 0.6 kW edge cap |
| Gen-1 cells, Gen-2 Value T3/T4 | 0 % | Stopped at power caps (8 / 12 kW) |
| Tiers / interference (27 variants, 486 combos) | Not rerun at 1 % | The 2 % chain already reports "no feasible move left in the 486-combination space". The 1 % pass moved the T4 inputs by < 1 % |
| CPU | — | Stopped at assumption ranges; next step is lab data on optical die-to-die energy |
| Vented enclosure | Look-ahead tried 0.1 / 0.2 / 0.5 / 1.0 s; guard found to 0.05 K | Stopped at **actuator speed** (0.2 s package valve) and the **5 % margin floor** (sensor accuracy and ageing). Adding more levels beyond the package gains < 1 % |
| Vented enclosure + towers at 5 % margin (base-v6 Gen-2 Best T4) | +3.0 % delivered TB/s (14,754 → 15,197) at +5.6 % kW | Stopped at the endpoint layer. TB/s per kW goes **down** 2.5 %, so it is only worth it where TB/s per package matters more than per kW |

**Small tweaks kept because they broaden a claim or block a workaround (project, 8:54 PM), even when they gain under 1 %:** see §12.

---

## 11. Second-method checks and cross-checks

*In plain words: each key number was worked out a second, separate way to ensure it is right.*

| Number | First method | Second method | Agree? |
|---|---|---|---|
| Built TB/s (every cell) | model output | towers × bits × Gb/s ÷ 8,000 | Yes, all cells exact (e.g. 24 × 158,720 × 32 ÷ 8,000 = 15,237.1) |
| Delivered TB/s, Gen-2 Best T4 | 14,729.7 | built − around + min(around, endpoint cap) = 14,729.6 | Yes |
| Rack × VR NVL72 | model 16.7× | 103.1 ÷ 6.167 = 16.7×; × 0.97 = 16.2× | Yes |
| Rack floor (7 packages) | 103.1 TB/s per kW | 7 × 14,729.7 ÷ 1,000 kW = 103.1 | Yes |
| Yields | model 87.8 % / 63.8 % | 0.98 or 0.80 base yield × 0.995 per tile attach | Yes (tier script's own second method, max deviation recorded) |
| Gross margin | model | (price − COGS) ÷ price from totals | Yes (max deviation ~1e-16) |
| Interference (486 combos) | model 0 failures | worst in-band crosstalk −25.6 dB, WDM −25.9 dB, reflection −45.6 dB, all inside limits | Yes |
| ceiling-v4 fixed result | rerun | FINAL-RECHECK F1 predictions | Exact match |
| CPU power saving | Monte Carlo median 11.0 % | low/high corners 3.7–21.8 % bracket it | Yes |
| Vent margin → TB/s | proportional rule: +5.6 % | real tower model at 5 % margin: Gen-2 ceiling +6.2 %, Gen-2 near +5.4 %, Gen-1 ceiling +4.7 % | Yes, within 1 point |
| Vent cooling saving (liquid) | dynamic sim, package vents: 0.77–1.46 % of IT | static split: guard effect 0.55–1.29 % + zoning 0–0.03 % | Yes, within ~0.2 points. **The saving comes from speed, not zoning** |
| Vent cooling (air workstation) | dynamic +0.6 to −0.24 points | static −0.5 to −0.7 points | Opposite sign but both small: **negligible** |
| Random-number spread | — | 6 seeds | ±0.2 % (T4 Best), ±2.8 % (T2), 0 % (Gen-1 T3) |
| Cross-check base-v6 vs isolated rerun | 14,729.7 (chain) | 14,754.3 (fresh process; also the rack-build value) | 0.17 % apart: random-number path, not a model error |

---

## 12. Bugs, contradictions and claim-broadening tweaks

*In plain words: what was wrong, what disagrees between files, and which small options to keep in the claims.*

**Bugs / contradictions:**
1. gpu-v5 cache key omitted GPU watts (fixed in the work copy).
2. recheck_v5 dropped the on-top tower intercept and crashed (fixed).
3. base-v6 loader split bug (fixed).
4. Shared random-number stream in the link model: results depended on call order (±0.2–2.8 %). **Fixed 16 Nov night** (per-call seeds; §19).
5. NVL72 references differ across files (§5). ceiling-v4's GB200 ratios are about 41 % too high vs VR.
6. The "16-site build 13,215 TB/s" and "12-site 16.4×" no longer exist as separate builds. Fresh: one 12-site build, 14,311.7 TB/s derated, 16.2×.
7. `research/MARKET-SUPPLY-2026-11-16.md` lists Singapore and Malaysia as friendly. That contradicts the 16 Nov 2026 BIS rule. Not edited (outside scope).
8. One public summary lists four licence countries, BIS lists five.
9. Old CPU estimate 9–28 % overstated the top end (sim: 4–22 %, median 11 %).
10. Vent sim run 1 had three model errors: the rack valve was allowed to be slower than the pump; look-ahead closed valves early; and the margin was mis-calibrated. Fixed in runs 2–3 (backups in `_backups/`). Run 2 also overstated the peak temperature in rows with a negative guard (fixed in run 3).

**Update 17 Nov (all logged in `CORRECTIONS-LOG.md`, rows 1–15):**
- **Fixed:**
  - random-number stream (§19)
  - Singapore / Malaysia wording (flagged)
  - ceiling-v4 GB200 → Vera Rubin ratios
  - 16-site and 12-site builds listed separately again (§17)
  - zero-division crash in base_v6 tile cells
  - per-cell tower shape
  - sourcing $/TB/s scaling for power-limited racks
  - abundant variant split into practical / strict
  - a shell-variable slip that briefly ran one screen on the pre-shape model (rerun)
- **Still open:**
  - the merged shape knob lowers some Value cells, so the headline uses the best of the two runs per row; a base-aware shape re-check is pending
  - the 2 % keep-rule drops small gains (near-miss scan: 25 Gb/s rate +1.0 % TB/s but −1.9 % per kW)

**Small tweaks to keep because they broaden a claim or block a competitor's workaround (each is an implementation option unless noted):**
- **Vents at any one or more of package, board, tray or rack.** Each level alone works (except rack-only in liquid systems). So claiming "one or more levels" blocks a level-shift workaround.
- **Any flow-changing element:** air vent, flap, louver, damper, coolant valve or flow diverter. This blocks an air-vs-liquid workaround.
- **Whole system under one controller with a 0.1–1 s scheduler look-ahead,** combined with the latch signal. It gains < 1 % over package-only, but covers a single-enclosure product.
- **Fail-open valves** (failure falls back to full flow). Blocks a safety-based design-around and supports reliability claims.
- **Margin anywhere from 5 % to 10 %** (the 7 % intermediate also tested); claim a range, not one value.
- **Latch placement rx / both / hub and TwinPath lane / tile / lane+tile:** all 27 combinations and all 486 tier combinations pass. Claim every placement.
- **External or on-package laser, shelf / tray / tray+backup light, package-only or fibre-gated links:** all feasible. Claim all.
- **Gen-1 ceiling loss cut 4 dB** (+1.6 %); warmer 41 °C inlet for workstations (+10.7 % in that cell, partly noise).
- **CPU with or without towers** (DDR5 kept still gives 9–13 % power): claim both.
- **The activity signal as a hardware data-change count at the latches.** This is the feature that separates it from instruction-rate or utilisation prior art (see §13). Keep this wording in every cooling claim.

---

## 13. Anything that could hurt claims (stop-and-report; nothing acted on)

1. **Close prior art on predictive, workload-driven cooling and vents.** These may also be cited against the existing latch-signal cooling group (group F), not just the new vent embodiment:
   - [US 8,909,383 (IBM)](https://www.freepatentsonline.com/8909383.html): workload monitor senses a rate/type of instructions to forecast heat and proactively adjust cooling.
   - [US 6,996,441 (AMD)](https://www.freepatentsonline.com/6996441.html): forward-looking fan control from utilisation.
   - [US 8,634,952 (Fujitsu)](https://www.freepatentsonline.com/8634952.html): fan set from predicted job load.
   - [US 11,147,186](https://exa.ai/library/legal/patent/cz8dnkzsvd9): predictive fan profiles.
   - [US 10,595,446](https://exa.ai/library/legal/patent/0pzl52sv7nn): per-node adjustable air vents set by processing load, with fan control.
   - [US 2016/0324037](https://patentsdb.com/patent/US2016324037A1): louvered vents using projected workload.
   - [US 7,031,154](https://exa.ai/library/legal/patent/6n9gf1qxwcd): louvered rack.
   - HP "Kratos" adaptive vent tiles with model-predictive control.

   The remaining hook is the signal source (HoldGate latch change counts at the optical links) combined with latch-gated light and the package-level fast valve. **Counsel should review before any filing.**
2. **The vent's main gain comes from a faster actuator near the heat, not from zoning.** Fast valves near the heat source are generic, so the claim must tie the timing to the latch signal.
3. **Reliability trade-off.** With vents, chips run closer to their limit on average: mean temperature +1–12 K, so wear-out life ×0.47–0.92 (Arrhenius, A). Temperature swings shrink, so solder-fatigue life rises ×1.2–21. Do not write "improves reliability" without the condition that the controller holds mean temperature. Spending part of the saving on cooler running is an option.
4. **Model randomness** (±0.2–2.8 %). Quote ranges, not exact figures, in any filing text.
5. **Delivered < built at Gen-2 Best T4** (about 3.4 % of built towers not carried). At a 5 % margin the gap grows (16,171 built vs 15,197 delivered). That is overbuilding the endpoint layer cannot use.
6. **Older documents quoting GB200-based ratios** (e.g. 28.8×) overstate the advantage vs the current NVIDIA rack.
7. **Singapore/Malaysia friendly-country wording** in the research file conflicts with the new BIS rule.
8. **Ga/Ge/Sb suspension expiry 27 Nov 2026** could hit laser, power and detector inputs.
9. **Ownership:** the vented enclosure is logged as the idea (8:49 PM). Implementation details here (valve speeds, look-ahead values, fail-open, actuator types) are project-tooling implementation options.

10. **Added 17 Nov (details in §32 and `BULLETPROOF-AUDIT.md`):**
   - **Prism faces:** glass 45° faces next to coolant or underfill get no TIR, and LN fails above underfill n ≈ 1.5. Claim A4 names glass, so counsel should consider Si / mirror dependents (G1).
   - **Prior art:**
     - US 2020/0049388 (piezo / predictive cooling actuators)
     - Microsoft Natick / Lefdal / HiCloud (underwater and underground data centres)
     - ISS / APC-type spacecraft radiators and louvres
     - tester active thermal control and BIST / loopback (manufacturing claims)
     - PCM stores and heat reuse
   - **Inventorship:**
     - project-tooling implementation options throughout.
     - **Hot-tolerant (95–105 °C) towers are optional-suggested, not the conception** (§28.1).
     - The 12:47 AM hot-loop combination is the direction, but the goal came from project-tooling's analysis.
   - **PEAK-CEILING-STUDY row 12 wording:** the correction is proposed, NOT applied (needs the OK).
   - **Oval-pin gains** rest on a 2-D model. Don't claim numbers before 3-D CFD.
   - **Claim range gaps:**
     - D1 floor 2,048 bits vs the 2,000-bit width
     - D4 colours, D6 shapes, E3 tower count, A8 / A9 rates and C7 outlet temperatures exclude some current or future builds
     - C6 "non-fluorinated" may conflict with two-phase fluids
   - **T4 package (150×180 mm) exceeds Intel's announced EMIB-T maximum** (120×180 mm). This matters for the US-only contract path.
   - **Predictive margin cut** conflicts with base-v6's droop check unless decoupling is added.
   - **Nothing is filed.** First-to-file exposure is the largest risk. project should confirm the chip work was never shown publicly.

---

## 14. What still needs lab proof (neutral list, updated)

*In plain words: things the computer models assume but only a real lab test can prove.*

Full list: `LAB-PROOF-LIST.md` (now **92 items**; items 62–91 were added 16–17 Nov, and item 92 on the 2:53 AM recheck; items 62–85 were added 16–17 Nov for TIR faces, two-phase C5, athermal rings, hollow core, oval pins, sub-30 °C inlets, beam entry, the 25 Gb/s latch, Gen-3/4, radiator ε, the piezo valve, ribbed walls, LN index, light budget, ceramic radiator life, the micro-aligner, elongated pins, leaf-vein clogs, hot-tolerant towers, predictive margin, more latches and PCM stores. Originally 61 items: the same 46 from the fresh base-v6 system check, plus 15 new ones for the CPU, the vented enclosure, the endpoint layer, model randomness and US supply milestones).

---

## 15. Files written

All under `09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16` unless noted.

- `FRESH-SIM-REPORT.md` (this file), `LAB-PROOF-LIST.md`
- `sims/`: `run_chain.sh`, `run_1pct.sh`, `ceiling_v4_basefix.py`, `cpu_sim.py`, `us_supply.py`, `compare_all.py`, `vent_sim.py`, `vent_check2.py`, `headroom_check.py`, `headroom_base_v6.py`, `rng_check.py`, `resort_improve.py`
- `results/`:
  - `compare_all.json`, `ceiling_v4_basefix.json`, `cpu_sim.json`, `us_supply.json`
  - `vent_sim.json`, `vent_table.txt`, `vent_check2.json`
  - `headroom_check.json`, `headroom_base_v6.json`, `rng_check.json`, `improve_resort.json`
  - `logs/`, `logs1pct/`
- `work/prism-concept/` (fresh reruns of all models, with results, docs and figures) and `work1pct/prism-concept/` (1 % pass)
- `_backups/` (pre-edit copies of the patched work scripts and vent-sim runs)
- **Improve list (task 4, edited after backup to `improve-list/backups/*.pre-freshsim-20261116-2059.*`):**
  - `improve-list/MASTER-IMPROVE-LIST.md`: strict score sort, Use # column, fresh numbers, CPU sim, Singapore/Malaysia correction, vent note
  - `improve-list/make_top50_chart.py`, `improve-list/top50-money-potential.png` (regenerated)

---

**Added 16–17 Nov night:**
- **Docs:**
  - `OPTIONS-COVERAGE-CHECKLIST.md` (§13–§22)
  - `MISSED-ITEMS-AUDIT.md`
  - `CORRECTIONS-LOG.md` (rows 1–15)
  - `BULLETPROOF-AUDIT.md`
  - `_handoff-env-angles.md`
  - section drafts in `_draft/`
- **Sims in `sims/`:**
  - RNG fix: `rngfix_all.sh`, `run_chain_rngfix.sh`
  - merged runs: `merged_all.sh`, `run_chain_merged.sh`, `merged_rerun2.sh`
  - tiers, spread and sourcing: `best_spread.py`, `sourcing_variants.py`, `abundant_screen.py`, `fallback_screen.py`
  - first-pass environment and angle screens (superseded): `env_screen.py`, `angle_screen.py`, `vacuum_screen.py`, `radiator_screen.py`, `location_screen.py`, `led_screen.py`, `upgrade_screen.py`
  - ceramics: `ceramic_screens.py`, `ceramic_base_run.py`
  - shapes and Gen-3: `shape_sidecheck.py`, `gen3_merged.py`, `gen3_c5_fallback.py`
  - checks: `near_miss_scan.py`, `bulletproof_checks.py`
  - manufacturing: `mfg_screen.py`
  - hot running, reverse mode and covers: `hot_tower_screen.py`, `hot_combo_screen.py`, `reverse_cover_screen.py`
  - the hot-tower approaches (17 Nov 1:23–1:43 AM): `hot_approaches_screen.py`
  - comparison: `compare_runs.py`
- **Results in `results/`:**
  - `best_spread_rngfix.*`, `best_spread_merged.*`, `best_spread_final.md`
  - `sourcing_variants*.{md,json}`
  - `mfg_screen.json`
  - `hot_tower_screen.json`, `hot_combo_screen.json`, `reverse_cover_screen.json`, `hot_approaches_screen.json`
  - `bulletproof_checks.{md,json}`, `near_miss_scan.json`, `compare_runs.md`
  - `gen3_merged.json`, `fallback_screen.json`, `abundant_screen.json`, `shape_sidecheck.json`
  - `logs_merged/`
- **Work copies (fixed seeds):** `work-rngfix/prism-concept/` and `work-merged/prism-concept/`
- **Decisions log** `../IDEA-PRISM-OPTICAL-STACK.md`: entries appended for 11:08 PM, 11:31 PM, 11:50 PM, 12:10 AM (from the parallel job), 12:14 AM, 12:29 AM, 12:34 AM, 12:47 AM, 12:51 AM, and 17 Nov 1:12–1:43 AM (trade-secret rule, peak-study fix, running-hot approaches, magnets, animal materials, shielding, magnetic energy, coupled loop, storage, pumps, spinning parts and competitor question). Each was backed up first.
- **Added 17 Nov ~1:23–1:45 AM:**
  - `TRADE-SECRET-vs-PATENT.md`
  - `sims/hot_approaches_screen.py` → `results/hot_approaches_screen.json`
  - §34 of this report; CORRECTIONS-LOG row 16
  - `lawyer-package/v2/PEAK-CEILING-STUDY.md` **was edited** (project directed the wording fix). Backup:
- **Added 17 Nov ~1:48–2:05 AM:**
  - `PRODUCT-LADDER.md` (component-to-turnkey ladder, generation map, variations catalog, detailed WINS, C/M/P total + per-kW tables, 164 sell/license options)
  - §36 of this report
  - Decisions log entries for 1:48 AM and 1:54 AM
  - CORRECTIONS-LOG row 17; BULLETPROOF-AUDIT coverage rows 62–63
- **Not edited:**
  - `parallel-shapes-gen3/` (read-only)
  - `parallel-env-angles/` (owned by the parallel job)

---

## 16. Ceramic options (the idea, 9:28 PM)

*In plain words: today's ceramics do not beat glass as the main AI base, but they are the best choice for rugged, military and space versions, and they widen your claims.*

project asked (9:28 PM, verbatim): " 🤔". It is logged as the idea.

Scripts: `sims/ceramic_base_run.py`, `sims/spreader_sim.py`, `sims/ceramic_screens.py`. RNG-fixed results are in `results/ceramic_rngfix/`; the first, pre-fix run is in `results/ceramic/` (same conclusions, within 0.3 %).

Assumptions **(A)**:
- **Cost per area (relative to glass):**
  - AlN 1.2 (range 0.9–1.6)
  - LTCC 0.9 (range 0.7–1.2)
- **Base yield:**
  - AlN 0.82
  - LTCC 0.78
- **Time to first unit:**
  - AlN 24 months
  - LTCC 18 months
- **Panel and wiring limits** come from public data:
  - LTCC fired size is at most about 100 × 100 mm (TTM)
  - LTCC lines/spaces are 100/150 µm (DuPont 951)
  - glass panels are 300 × 400 mm with 2/2 µm lines

### 16.1 (a) Ceramic as the base / interposer, next to glass and silicon

Gen-2 Best T4, RNG-fixed, preferred towers. Rack figures are not derated.

| Base | Package TB/s | Rack TB/s per kW (× VR NVL72) | Min yield (A) | Cost per TB/s index (A) | Months to first unit (A) | Link pJ/b at ceiling |
|---|---|---|---|---|---|---|
| **B2 glass core (preferred)** | **14,754.3** | **103.3 (16.7×)** | 63.8 % | **2.26** | 30 | **0.160** |
| B1 large silicon | 9,727.4 | 68.1 (11.0×) | 11.6 % | 63.6 | 24 | 0.38 |
| B0opt bridges | 9,162.1 | 73.3 (11.9×) | 87.3 % | 3.64 | 18 | 0.196 |
| **AlN co-fired, today's sheet** | 9,727.4 | 68.1 (11.0×) | 73.1 % | 4.89 (3.70–6.49) | 30 | 0.196 |
| **LTCC** | 8,794.0 | 61.6 (10.0×) | 69.5 % | 4.30 (3.37–5.69) | 24 | 0.196 |
| AlN if panels reach glass size (sensitivity) | 14,705.2 | 102.9 (16.7×) | 65.4 % | 3.69 (2.81–4.87) | 30 | 0.196 |

**Other cells:**
- Gen-2 Middle T4: glass 4,262.4, AlN 3,693.7, LTCC 3,107.1.
- Gen-2 Value T3: glass 1,271.8, AlN 1,244.2, LTCC 973.4.
- Gen-1 T3 and T1 Edge are the same on every base, because those cells are heat-bound, not base-bound.

**Why ceramics lose here.**
- The loss comes from **sheet size and wiring density** (I/O area and sites), not from the optics.
- An AlN panel the size of a glass panel almost matches glass (14,705 vs 14,754), but costs about **+63 % per TB/s**.
- **Second check:** with sites and I/O area set equal to glass, the AlN run matches glass within 0.3 %. That confirms the gap is all geometry.

### 16.2 (b) Heat spreaders

3-D finite-volume sim, checked by a 2-D axisymmetric run (agree within ~3 %). Hot spot 1 mm², 3 W/mm² on a 1 W/mm² background, h = 30k W/m²K.

| Spreader | Peak °C | vs Cu + indium (60.24) |
|---|---|---|
| Embedded die microchannels (already in C4/C5) | 48.13 | −12.1 K |
| Bare die + liquid-metal TIM | 48.93 | −11.3 |
| CVD diamond 0.5 mm | 54.50 | −5.7 |
| Cu-diamond | 56.29 | −4.0 |
| SiC | 59.44 | −0.8 |
| BeO (toxic dust; not recommended) | 59.66 | −0.6 |
| AlN 0.5 mm insert | 60.30 | ≈ 0 |
| AlN 1 mm | 62.58 | +2.3 |
| Vapour chamber + indium | 63.27 | +3.0 |
| Si₃N₄ | 70.28 | +10 |
| AlSiC | 80.50 | +20 |
| Alumina / LTCC with vias | 102.4 | +42 |
| Glass / plain LTCC | 994 / 375 | fails |

At h = 100k, every value is about 24 K lower and the order is the same.

**In the tower model:**
- A diamond-class spreader (−6 °C inlet-equivalent, upper bound) raises Gen-2 Best to **15,589.8 TB/s (+5.7 %)**, but at 92.3 kW. Rack TB/s per kW **falls about 9 %**.
- SiC (−1 °C) gives 14,877.1 (+0.8 %), which is inside the noise.

**Verdict:** ceramic spreaders do not beat Cu + indium. Diamond buys package TB/s, not efficiency.

### 16.3 (c) Vented-case material

| Material | Wall leak (tray 126.5 kW) | Cost of a 0.6 m² skin | EMI shield |
|---|---|---|---|
| Aluminium 2 mm | 45 W (0.036 %) | $13–26 | Yes |
| AlN | 45 W | $792–2,376 | No, unless metallised |
| CMC (SiC/SiC) | 45 W | $6,480–32,400 | No |

**Verdict:** the material does not matter thermally, because the heat leaves with the coolant. Ceramics only add cost, unless the case needs heat or fire resistance (military / space).

### 16.4 (d) Rugged, space and military versions — where ceramics win

Fatigue life vs an organic (ABF) base, Coffin–Manson / Engelmaier (A: 15 mm die DNP, 30 µm bumps; 40 mm package DNP, 0.4 mm BGA):

| Joint | Glass | AlN | Si₃N₄ | LTCC | Alumina / HTCC |
|---|---|---|---|---|---|
| Die to base | 190× / 336–630× | **43× / 64–100×** | **615×** | 15× | 8× |
| Package to an organic board | **0.02–0.04× (worse)** | same | same | same | same |

- **Ceramic and glass bases protect the die joints**, which matters for military temperature cycling (−55 to 125 °C).
- **They hurt the package-to-board joint.** Pair them with a ceramic column grid array (CCGA), a ceramic or LTCC board, or an interposer socket.
- **Hermetic sealing:** AlN and HTCC can be sealed hermetically for space and harsh sites. Glass needs a lid.
- **High temperature:** ceramics are fine above 200 °C; organics are not.
- **In space:** the vents are irrelevant (vacuum), and ceramic radiator coatings are the stable choice (§21).

### 16.5 Tiers for ceramics

| Tier | Build | Why |
|---|---|---|
| **Best-in-slot (data centre)** | Glass core (B2) with a CVD-diamond or Cu-diamond insert under hot spots only | Highest TB/s and TB/s per kW. Diamond only where the hot spot is |
| **In-between** | Glass core + AlN inserts / AlN laser-and-latch carrier with a TEC hold | Better laser and latch temperature stability; small cost |
| **Cheapest / fastest** | B0opt bridges on organic, no ceramics | 18 months; highest yield |
| **Rugged / military** | **AlN or Si₃N₄ co-fired base + CCGA + hermetic lid**, M-line derating | Joint life 43–615× on the die side |
| **Space** | AlN / HTCC hermetic base, ceramic-coated radiators, two-phase loop with acoustic bubble control (§20) | Hermetic, rad-tolerant, stable emissivity |

### 16.6 US vs foreign supply, and an all-US ceramic option

| Input | US source | Foreign leaders | Note |
|---|---|---|---|
| AlN substrates | **CoorsTek** (principal US supplier) | Kyocera, Maruwa, Nippon Precision Ceramics (>80 % of high-end DPC, Japan) | US capacity exists, but is small at high end |
| AlN powder | Surmet, Accumet (US) | **Tokuyama >70 % of high-end powder (Japan)**; H.C. Starck (DE); Toyo Aluminium (JP) | Powder is the choke point |
| Alumina / bauxite | Some US refining | Net import reliance 71 % (alumina), >75 % (bauxite); 71 % of alumina imports from Brazil (USGS MCS 2026) | Brazil is now a licence-country for chips (not for alumina) |
| LTCC foundry | **TTM, Johanson (US)** | Kyocera, Murata (JP) | US-capable |
| SiC fibre / CMC | **GE Aerospace, Huntsville AL** (first US high-volume plant, NGS licence) | NGS (JP) | US-capable |
| AlN price | — | 114 mm AlN $46–52 (China listing) to $109 (made in Japan, MSE) | Indicative only |

**All-US ceramic option:**
- CoorsTek AlN + TTM / Johanson LTCC + GE CMC is buildable.
- It still depends on imported high-end AlN powder or on the small US powder makers (Surmet, Accumet).
- Estimate (A): +20–40 % cost for the ceramic parts, and about +6–12 months while US powder and substrate capacity is qualified.

### 16.7 Do ceramics broaden the claims?

**Yes**, as alternates — not as a new claim group.
- **Base:** claim "a glass, glass-ceramic or ceramic (e.g. AlN, LTCC, HTCC, Si₃N₄) core". This blocks a "same idea on ceramic" workaround.
- **Laser / latch carrier:** an AlN carrier with temperature hold driven by the latch signal (a TEC set ahead of load). This is an implementation option tied to the signal.
- **Spreaders:** "diamond, Cu-diamond, SiC or AlN insert under the hot spot". Diamond, Cu-diamond and SiC are well-known prior art, so they are alternates only.
- **Rugged / space:** "hermetic ceramic package version with CCGA attach and ceramic-coated radiator".

**Where ceramics do not help (honest):**
- the case thermally
- spreaders other than diamond / SiC
- the base at today's AlN / LTCC panel sizes and line widths
- the package-to-organic-board joint (it is worse)

---

## 17. Options checklist and missed items (project, 9:32 PM and 9:48 PM)

**In plain words:** we went back over everything from the first design days to now and checked that every option was tested or written down. The full list is in `OPTIONS-COVERAGE-CHECKLIST.md`, and the audit is in `MISSED-ITEMS-AUDIT.md`. Four items had been dropped, and they are now back.

### 17.1 Both rack builds again (16 sites and 12 sites)
`sims/upgrade_screen.py` → `results/upgrade_screen.json`, Gen-2 Best T4 on the glass base (B2), RNG-fixed models.

| Build | Endpoints | Delivered TB/s per package | After 3 % derate | Package kW | Packages per 1 MW rack | Rack TB/s per kW (derated) | × Vera Rubin NVL72 |
|---|---|---|---|---|---|---|---|
| **12 sites** (main build) | 20 µm, 50 % area | 15,286.3 | 14,827.7 | 83.54 | 7 | 103.8 | **16.8×** |
| 16 sites | 30 µm | 14,754.2 (17,834 built) | 14,311.6 | 96.88 | 6 | 85.8 | 13.9× |
| 20 or 24 sites | — | — | — | — | — | 71.6 | 11.6× |
| Bridge base (B0opt), 12 sites | — | 9,162.1 | — | — | — | — | 11.5× |
| Bridge base (B0opt), 16 sites | — | — | — | — | — | — | 10.1× |

**Honest reading:**
- **More sites lose.** The extra towers are built but not carried, because the endpoint layer caps them, and they add power.
- **12 sites with 20 µm endpoints is the best rack.** It beats the earlier 30 µm endpoint by 3.6 %.
- **Do not stack the two upgrades.** Adding the 5 % margin on top of 20 µm ("both" run) gave 14,991.4 TB/s at 81.96 kW (104.9 rack). That is lower than 20 µm alone, so the two upgrades do not add up.

### 17.2 LED instead of laser (alternate embodiment)
`sims/led_screen.py`. LED light is wider in colour and spreads more, so fewer colours fit and less light gets through (A, optimistic for LED).

| Design | Laser | LED, 8 colours, 5 % coupling | LED, 4 colours, 2 % |
|---|---|---|---|
| Gen-1 today | 101.4 TB/s | 82.9 (−18 %) | 36.9 (−64 %) |
| Gen-2 near | 6,374.4 | 960 (−85 %) | 499.2 (−92 %) |

**LED loses.** Keep it only as a claim alternate ("laser, LED or other light source"), because it would still work for small edge parts.

### 17.3 Where the prism sits (alternate embodiments)
`sims/location_screen.py`. Location is modelled only as a change in light loss (A).

| Case | Hybrid (current) | In the shaft only, +1 dB | In the shaft only, +4 dB | At the edge only, −1 dB | Inside the layer, −2 dB |
|---|---|---|---|---|---|
| Gen-2 ceiling | 14,352.4 | 14,499.8 (+1.0 %) | 14,893.1 (+3.8 %) | 14,155.8 (−1.4 %) | 13,860.9 (−3.4 %) |
| Gen-2 near | 6,374.4 | 6,451.2 | 6,604.8 | 6,297.6 | 6,220.8 |

- **Gen-1 today:** TB/s does not change; only power does.
- **Shaft-only:** looks better, but **only if** the transition loss really goes away. The model does **not** check whether the columns fit. The concept write-up (§17.8) says 375–480 shaft columns do **not** fit. So shaft-only is unproven.
- **Recommendation:** claim all three locations.

### 17.4 GB200 ratio fixes
`ceiling-v4/CEILING-v4.md` now uses Vera Rubin NVL72 ratios. The old GB200 figures are kept in brackets (for example S3 20.3× (28.6×)). The backup and the details are in `CORRECTIONS-LOG.md`. No other file had GB200 rack ratios.

---

## 18. Tiers rebuilt: cheapest, in-between and best, with the spread, sourcing variants and higher/lower versions (project, 9:35–9:48 PM and 11:50 PM)

**In plain words:** every product line now comes in three builds:
- **Cheapest / fastest to make:** bridge base, ready 2028-05.
- **In-between:** bridge base + tray lasers, 2028-08.
- **Best-in-slot:** glass core, 2029-05.

Each build also comes in US-only, US + allies and global versions, plus abundant-materials and cost-capped versions.

**Headline best-in-slot build:**
- **14,598 TB/s per package** (after the 3 % derate)
- **16.8× Vera Rubin NVL72 per kW** at the rack, including vents
- about **$102–107 per TB/s** with US + allies sourcing

**US-only** costs about 1–46 % more and is about 10 months later (it waits for US-made HBM). **Global** sourcing saves only ~3 % and carries high export-control risk.

### 18.1 Spread table (fixed seeds; best row of the RNG-fixed and shape-merged runs)

**Headline package TB/s and rack × in this table are the Private (P) line — the best of the family. Commercial (C) and Military (M) are lower by design** (project, 12 Nov and 17 Nov 2:13 AM: C lowest, M middle, P best). They are **not** cut-downs. Cut-down / small-partial builds are in §18.2 / §22.6. **Total TB/s and TB/s per kW, with × NVL72 on both bases, for every C/M/P line and generation, are in `PRODUCT-LADDER.md` §11** and `results/cmp_perkw_tables.md`. Commercial C and M rack ×, same method as the published P 16.8×, is in the notes after this table and in that same §11.

`sims/best_spread.py` → `results/best_spread_rngfix.md`, `results/best_spread_merged.md`, `results/best_spread_final.md`.

*Best per row of two valid runs evaluated by the same base-v6 model: RNG-fixed (square towers) and merged (tower-shape knob).
Rule: higher rack × VR NVL72 per kW where the row has a rack; otherwise higher package TB/s. Why: the gpu-level climb picks wide hollow towers that the base's
endpoint limit can't feed in some Value cells (Gen-2 Value T3: 944 → 327 TB/s), so the shape knob is used only where it wins at the base level (CORRECTIONS row 13).*

| Gen | Version | Cell | Build (base/TwinPath/latch/light/links/signal) | Package TB/s (derated) (**P / Private**) | Package kW | Rack TB/s per kW: model / with vents (A) | × VR NVL72 per kW with vents | Min yield (A) | Cost per TB/s index (A) | Months to first unit (A) | First unit | Commercial C / Military M TB/s (lower by design; not cut-downs) | Run used |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gen-1 | Cheapest/fastest | Value|T1 Edge | B0opt/lane+tile/rx/shelf/package_only/L1 | 15.6 | 0.56 | 8.6 / 8.7 | 1.4 | 96.5 % | 118.0 | 18 | — | 9.9 / 12.7 | RNG-fixed |
| Gen-1 | Cheapest/fastest | Value|T2 Workstation | B0opt/lane+tile/rx/shelf/package_only/L1 | 49.2 | 1.90 | 0 pkgs / 0 pkgs | 0 pkgs | 94.6 % | 115.5 | 18 | — | 35.8 / 42.2 | RNG-fixed |
| Gen-1 | Cheapest/fastest | Value|T3 Datacentre | B0opt/lane+tile/rx/shelf/package_only/L1 | 295.0 | 7.89 | 19.5 / 19.7 | 3.2 | 90.0 % | 73.6 | 18 | 2028-05 | 143.1 / 211.1 | RNG-fixed |
| Gen-1 | Cheapest/fastest | Value|T4 Hyperscale | B0opt/lane+tile/rx/shelf/package_only/L1 | 375.5 | 10.26 | 20.7 / 20.9 | 3.4 | 86.0 % | 90.7 | 18 | — | 198.7 / 278.6 | merged (shape knob) |
| Gen-1 | Cheapest/fastest | Middle|T4 Hyperscale | B0opt/lane+tile/rx/shelf/package_only/L1 | 1,005.7 | 24.96 | 20.1 / 20.3 | 3.3 | 87.8 % | 33.2 | 18 | — | 546.3 / 742.4 | RNG-fixed |
| Gen-1 | Cheapest/fastest | Best|T4 Hyperscale | B0opt/lane+tile/rx/shelf/package_only/L1 | 3,642.6 | 87.06 | 21.8 / 22.0 | 3.6 | 86.0 % | 9.5 | 18 | 2028-05 | 1,961.2 / 2,714.4 | merged (shape knob) |
| Gen-1 | In-between | Value|T1 Edge | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 15.6 | 0.56 | 8.6 / 8.7 | 1.4 | 96.1 % | 120.8 | 21 | — | 9.9 / 12.7 | RNG-fixed |
| Gen-1 | In-between | Value|T2 Workstation | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 49.2 | 1.90 | 0 pkgs / 0 pkgs | 0 pkgs | 94.1 % | 116.8 | 21 | — | 35.8 / 42.2 | RNG-fixed |
| Gen-1 | In-between | Value|T3 Datacentre | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 295.0 | 7.90 | 24.7 / 25.0 | 4.1 | 89.5 % | 75.6 | 21 | — | 143.1 / 211.1 | RNG-fixed |
| Gen-1 | In-between | Value|T4 Hyperscale | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 375.5 | 10.26 | 25.1 / 25.4 | 4.1 | 85.6 % | 93.1 | 21 | — | 198.7 / 278.6 | merged (shape knob) |
| Gen-1 | In-between | Middle|T4 Hyperscale | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 1,005.7 | 24.96 | 28.1 / 28.4 | 4.6 | 87.3 % | 34.0 | 21 | — | 546.3 / 742.4 | RNG-fixed |
| Gen-1 | In-between | Best|T4 Hyperscale | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 3,642.6 | 87.06 | 29.1 / 29.4 | 4.8 | 85.6 % | 9.8 | 21 | — | 1,961.2 / 2,714.4 | merged (shape knob) |
| Gen-1 | Best-in-slot | Value|T1 Edge | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 15.6 | 0.56 | 8.6 / 8.7 | 1.4 | 78.4 % | 106.8 | 30 | — | 9.9 / 12.7 | RNG-fixed |
| Gen-1 | Best-in-slot | Value|T2 Workstation | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 49.2 | 1.90 | 0 pkgs / 0 pkgs | 0 pkgs | 76.9 % | 102.3 | 30 | — | 35.8 / 42.2 | RNG-fixed |
| Gen-1 | Best-in-slot | Value|T3 Datacentre | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 295.0 | 7.90 | 24.7 / 25.0 | 4.1 | 73.1 % | 65.7 | 30 | 2029-05 | 143.1 / 211.1 | RNG-fixed |
| Gen-1 | Best-in-slot | Value|T4 Hyperscale | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 442.5 | 11.89 | 25.7 / 26.0 | 4.2 | 67.1 % | 72.4 | 30 | — | 250.3 / 337.8 | RNG-fixed |
| Gen-1 | Best-in-slot | Middle|T4 Hyperscale | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 1,005.7 | 24.96 | 28.1 / 28.5 | 4.6 | 71.3 % | 29.5 | 30 | — | 546.3 / 742.4 | RNG-fixed |
| Gen-1 | Best-in-slot | Best|T4 Hyperscale | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 5,077.7 | 119.89 | 30.5 / 30.9 | 5.0 | 65.1 % | 6.7 | 30 | 2029-05 | 2,997.4 / 3,952.9 | merged (shape knob) |
| Gen-2 | Cheapest/fastest | Value|T1 Edge | B0opt/lane+tile/rx/shelf/package_only/L1 | 40.9 | 0.59 | 0 pkgs / 0 pkgs | 0 pkgs | 96.5 % | 45.0 | 18 | — | 29.1 / 34.7 | RNG-fixed |
| Gen-2 | Cheapest/fastest | Value|T2 Workstation | B0opt/lane+tile/rx/shelf/package_only/L1 | 153.5 | 1.98 | 0 pkgs / 0 pkgs | 0 pkgs | 94.6 % | 37.0 | 18 | — | 109.2 / 130.4 | RNG-fixed |
| Gen-2 | Cheapest/fastest | Value|T3 Datacentre | B0opt/lane+tile/rx/shelf/package_only/L1 | 944.2 | 7.88 | 29.1 / 29.4 | 4.8 | 90.0 % | 23.2 | 18 | 2028-05 | 407.6 / 658.2 | RNG-fixed |
| Gen-2 | Cheapest/fastest | Value|T4 Hyperscale | B0opt/lane+tile/rx/shelf/package_only/L1 | 1,823.7 | 11.85 | 47.4 / 47.9 | 7.8 | 87.8 % | 18.4 | 18 | — | 1,048.9 / 1,414.2 | RNG-fixed |
| Gen-2 | Cheapest/fastest | Middle|T4 Hyperscale | B0opt/lane+tile/rx/shelf/package_only/L1 | 3,013.9 | 24.97 | 48.2 / 48.7 | 7.9 | 87.8 % | 11.2 | 18 | — | 1,246.5 / 2,032.3 | RNG-fixed |
| Gen-2 | Cheapest/fastest | Best|T4 Hyperscale | B0opt/lane+tile/rx/shelf/package_only/L1 | 8,887.2 | 76.11 | 53.4 / 53.9 | 8.7 | 87.8 % | 3.9 | 18 | 2028-05 | 3,545.5 / 5,992.3 | RNG-fixed |
| Gen-2 | In-between | Value|T1 Edge | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 40.9 | 0.59 | 22.7 / 23.0 | 3.7 | 96.1 % | 46.1 | 21 | — | 29.1 / 34.7 | RNG-fixed |
| Gen-2 | In-between | Value|T2 Workstation | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 153.5 | 1.98 | 0 pkgs / 0 pkgs | 0 pkgs | 94.1 % | 37.4 | 21 | — | 109.2 / 130.4 | RNG-fixed |
| Gen-2 | In-between | Value|T3 Datacentre | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 944.2 | 7.88 | 62.4 / 63.1 | 10.2 | 89.5 % | 23.8 | 21 | — | 407.6 / 658.2 | RNG-fixed |
| Gen-2 | In-between | Value|T4 Hyperscale | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 1,823.7 | 11.86 | 82.1 / 83.1 | 13.5 | 87.3 % | 18.9 | 21 | — | 1,048.9 / 1,414.2 | RNG-fixed |
| Gen-2 | In-between | Middle|T4 Hyperscale | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 3,013.9 | 24.97 | 66.3 / 67.1 | 10.9 | 87.3 % | 11.5 | 21 | — | 1,246.5 / 2,032.3 | RNG-fixed |
| Gen-2 | In-between | Best|T4 Hyperscale | B0opt/lane+tile/hub/tray+backup/fibre_gated/L3 | 9,125.6 | 78.75 | 63.9 / 64.7 | 10.5 | 87.3 % | 3.9 | 21 | — | 3,617.4 / 6,141.3 | merged (shape knob) |
| Gen-2 | Best-in-slot | Value|T1 Edge | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 53.6 | 0.57 | 29.8 / 30.2 | 4.9 | 78.4 % | 31.1 | 30 | — | 43.7 / 48.5 | RNG-fixed |
| Gen-2 | Best-in-slot | Value|T2 Workstation | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 169.8 | 1.99 | 0 pkgs / 0 pkgs | 0 pkgs | 76.9 % | 29.6 | 30 | — | 143.1 / 156.2 | RNG-fixed |
| Gen-2 | Best-in-slot | Value|T3 Datacentre | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 1,233.6 | 7.98 | 81.5 / 82.6 | 13.4 | 72.0 % | 16.2 | 30 | 2029-05 | 699.3 / 949.8 | RNG-fixed |
| Gen-2 | Best-in-slot | Value|T4 Hyperscale | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 1,850.5 | 11.97 | 85.2 / 86.3 | 14.0 | 71.3 % | 16.1 | 30 | — | 1,064.8 / 1,435.3 | RNG-fixed |
| Gen-2 | Best-in-slot | Middle|T4 Hyperscale | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 4,134.5 | 24.97 | 95.1 / 96.4 | 15.6 | 66.8 % | 7.9 | 30 | — | 2,089.4 / 3,013.4 | RNG-fixed |
| Gen-2 | Best-in-slot | Best|T4 Hyperscale | B2/lane+tile/hub/tray+backup/fibre_gated/L3 | 14,597.7 | 86.55 | 102.1 / 103.5 | 16.8 | 63.8 % | 2.4 | 30 | 2029-05 | 7,312.4 / 10,617.5 | merged (shape knob) |

**Honest reading:**
- **The shape knob helps the big builds** (Gen-2 Best T4: +2.0 %, 16.5 → 16.8×; Gen-1 Best T4: +6.0 %). It **hurts Gen-2 Value T3**: the GPU-level climb picks 12 wide hollow towers that the base's endpoint layer can't feed. Those rows keep the square-tower design. A proper base-aware shape re-check is pending (CORRECTIONS row 13).
- **Cheapest vs best:**
  - Best-in-slot gives 1.3–2.8× more rack speed per kW than cheapest (Gen-1 1.3–1.4×, Gen-2 1.9–2.8×).
  - It costs 12 months more and 18–24 points of package yield (glass panel, A).
  - **Cost-cap plan = In-between on the bridge base (B0opt):** 11.5×, $145–152 per TB/s, 87.3 % yield, ready 2028-08. The glass core moves to the next generation if it can't hit cost.
- **Previously blank rack cells, now filled (Private, same 16.8× method, vents on).** Value T4 and Middle T4, and the In-between T3/T4 rows, were omitted from the old `cost_supply_v6.json` extract — they were not infeasible. T4 is in `RACK_KW`. Those Private figures are now in the table. **T1 Edge and T2 Workstation** remain "—": the exact missing input is that `RACK_KW` only defines T3 Datacentre (227 kW) and T4 Hyperscale (1 MW).
- **Gen-2 In-between Best T4, 10.5× vs 11.5×.** The table row uses the merged package (9,125.6 TB/s) and now shows **63.9 / 64.7** TB/s per kW and **10.5×** with vents. The published **11.5×** cost-cap figure in §18.4 is the RNG-fixed, no-vents economics row and is **not overwritten**.

**Commercial (C) and Military (M) rack ×, same method as the published 16.8× (17 Nov 2:32 AM):**

They were previously unmarked because `best_spread.py` only copied a Private `rack_TBs_kW` from `cost_supply_v6.json` (T3 Value and T4 Best only), and In-between Private rows were also dropped by a name mismatch (`"In-between 1"` vs `"In-between"`). The rack math (`board(cell, line)`, derate 0.97, then vents) already supported C and M; it had just not been run for those rows. All previously published Private × values matched.

Headline Gen-2 Best-in-slot Best T4 (1 MW, vents on):

| Line | Packages in 1 MW | Rack TB/s per kW (model / vents) | × NVL72 per kW | At 1 MW, total TB/s and × on total (A) |
|---|---:|---:|---:|---|
| C Commercial | 11 | 80.4 / 81.5 | **13.2×** | 81,500 TB/s = 58.2× |
| M Military | 9 | 95.5 / 96.8 | **15.7×** | 96,800 TB/s = 69.1× |
| P Private (unchanged) | 7 | 102.1 / 103.5 | **16.8×** | 103,500 TB/s = 73.9× |

C and M fit more packages into the same 1 MW because package wall power is lower — this is not a simple scale of package efficiency.

Other Gen-2 Best T4 and Value T3 (and the six main commercial cells now modelled) are in `results/cmp_rack_x.json` and the compact matrix in `results/cmp_perkw_tables.md`. Examples, Gen-2 Best-in-slot: Value T3 C 11.6× / M 12.4× / P 13.4× (P matches published); Value T4 C 12.2× / M 13.2× / P 14.0×; Middle T4 C 12.7× / M 14.4× / P 15.6×. Gen-2 Cheapest Best T4: C 4.6× / M 6.9× / P 8.7× (P matches). Gen-2 In-between Best T4 on the merged+vents basis: C 7.1× (12 pkgs) / M 9.1× (9 pkgs) / P 10.5× (7 pkgs) — not the 11.5× cost-cap basis.

**Gen-3 mid/high and Gen-4 C/M**, same `family` and 0.868 rack estimate as §22.5 (Private unchanged; shape `hollow_rect4_c30`):

| Build | C package TB/s @ kW (rack est.) | M package TB/s @ kW (rack est.) | P package TB/s @ kW (rack est.) |
|---|---|---|---|
| Gen-3 mid (A) | 29,030.4 @ 141.02 (29.0×) | 34,556.9 @ 167.4 (29.1×) | 42,497.3 @ 200.74 (29.8×) |
| Gen-3 high (A) | 38,905.5 @ 167.11 (32.8×) | 48,061.4 @ 205.52 (32.9×) | 57,344.0 @ 241.05 (33.5×) |
| Gen-4 low (A) | 60,883.0 @ 230.79 (37.1×) | 74,165.8 @ 280.58 (37.2×) | 91,621.4 @ 341.63 (37.7×) |
| Gen-4 high (A) | 75,081.7 @ 244.55 (43.2×) | 95,549.4 @ 311.23 (43.2×) | 118,554.6 @ 383.95 (43.5×) |

Gen-4 high hollow 20 % remains **infeasible** (same as the earlier Private run). No number was invented. Source: `results/gen34_cmp_projection.json`.

**T1 Edge and T2 Workstation enclosure × (17 Nov 2:53 AM), same method, AC wall chain (0.88):**

Budgets are cited public PSU classes, not invented: **T1 Edge = 1.8 kW** (Dell PowerEdge XR5610 / XR8000r 1800 W mixed-mode at 200–240 VAC); **T2 Workstation = 2.2 kW** (Dell Precision 7960 Tower 2200 W at 181–240 VAC; same deskside class as HP Z8 Fury G5 2250 W aggregate). Work-copy `base_v6.py` was not edited; the wrapper overlays these two keys only. This is an electrical floor-into-budget, not a promise the package thermally fits an air-cooled chassis of that SKU.

- Headline **Gen-2 Best-in-slot T1**: C **4.0×** (1 pkg, wall 0.99 kW) / M **4.4×** (1 pkg, 1.03 kW) / P **4.9×** (1 pkg, 1.08 kW, 29.8 / 30.2 TB/s per kW).
- Gen-2 In-between T1: C 2.7× / M 3.2× / P 3.7× (1 pkg each).
- Gen-1 T1 Private is **1.4×** (1 pkg) on all three versions; some Commercial rows fit 2 packages and show 1.8×.
- Gen-2 Cheapest T1: Commercial fits (2.7×, wall 1.52 kW); Military and Private **do not** (wall 1.69 / 1.85 kW; 1.92 / 2.10 kW would be needed for 1 pkg) — the cheapest build's shelf laser / package-only links raise wall power above 1.8 kW.
- **Every T2 SKU, all gens, versions and C/M/P, fits 0 packages at 2.2 kW.** Package wall is 2.20–5.80 kW; the enclosure budget that would be needed for one package is 2.42–6.60 kW (Gen-2 Best P: wall 2.97 kW, needs 3.28 kW; Gen-2 Cheapest P: wall 5.80 kW, needs 6.60 kW). Those needed figures are arithmetic from the model, **not** a new public class, and were not used as `RACK_KW`. A standard 2.2 kW workstation PSU class cannot host the T2 package under this method.

Sources and the full matrix: `results/cmp_rack_x.json` (`enclosure_cite`) and `results/cmp_perkw_tables.md`.

**T2 routes screen (project, 3:09 AM: bigger power, smaller chips, and both).** The 2.2 kW cited deskside class still hosts 0 full T2 packages. A screen of cited circuit and PSU classes, existing smaller packages, and the combined grid is in `results/t2_routes_screen.md` — **not a chosen design**. Headline modelled results, all implementation options pending the choice: full Gen-2 Best T2 Private first fits at **3.84 kW** (240 V 20 A continuous), 1 package, **7.3×**; a T1 chip in the same box fits a **1.44 kW** (120 V 15 A continuous) circuit at **6.1×**. an open question (outlet class, package size, gen/version/line) are in that file §5. G2 remains flagged if a < 2,048-bit laptop tower is later chosen. A follow-on screen of **the** laser alts and top-power removals, plus the 3:21 hook-ups (120 V home/office, 240 V dryer, USB-C PD / barrel jack) and the 3:24 all-three chip-count variants, is in `results/t2_power_cut_screen.md`. Full T2 still misses 120 V even with 10% bursty gating (needs 2.69 kW AC); a T1 chip fits 1.44 kW at 6.1× (Private) and two can fit 1.92 kW on Commercial with that gating (87.5 TB/s, 7.5×).

**Smaller/fewer stacks + fabric keep/shrink/drop (project, 3:43–).** Combined screen, not a pick: `results/t2_small_stacks_screen.md`. Speed-max (often 60 W t5b A, fabric drop, 10% bursty — labelled, not a chosen SKU): 150 W Private 10.1 TB/s, 11.1×; USB 240 W Private 20.1 TB/s, 13.8×; 120 V 15 A Private 103.9 TB/s, 11.9× (keep fabric matches that TB/s); 120 V 20 A Private 160.9 TB/s, 13.8×. USB 100 W has no G2-free fit. Conservative T1 GPU + fabric keep + 50% bursty: 15 A Private 58.1 TB/s, 6.6×. Q3 screened as keep/shrink/drop, not decided as one option. The quoted 9.6 TB/s at 143 W is unchanged (this screen's Best-T2-knob verify was 10.4 TB/s at 147 W, 4,608 bits).

### 18.2 Commercial / Military lines, and cut-down / small-partial builds
**C / M / P lines** (project, 12 Nov and 17 Nov 2:13 AM: Commercial lowest, Military middle, Private best):
- The right-hand column of the table above is **Commercial C / Military M** TB/s of the *same* SKU family. They are lower than the headline (P) figures **by design**, not because the model got worse. Full totals, TB/s per kW, and × NVL72 on both bases are in `PRODUCT-LADDER.md` §11 and `results/cmp_perkw_tables.md`. Yield, cost and dates: `results/cmp_fill.md`.
- Example, Gen-2 Best-in-slot Best T4: P **14,597.7 TB/s** at 86.55 kW (**168.7 TB/s per kW**, 10.4× on total, 27.3× on package per-kW, **16.8×** at the rack, 7 packages); M 10,617.5 TB/s at 67.82 kW (156.6 TB/s per kW, 7.6× / 25.4×, **15.7×** at the rack, 9 packages); C 7,312.4 TB/s at 52.79 kW (138.5 TB/s per kW, 5.2× / 22.5×, **13.2×** at the rack, 11 packages). Even the Commercial line of this SKU is still 5.2× an entire NVL72 in raw package TB/s.

**Cut-down / small-partial builds** (a separate catalogue, not the letter C):
- Small builds (from §22): edge card 27.6 TB/s; workstation 46.1 TB/s; 2-tower build 25.3–27.6 TB/s; Gen-2-near half build 163.2 TB/s; small device 9.6 TB/s at 143 W / 24.0 TB/s at 301 W (quoted).
- **A laptop build on today's memory does not fit 150 W** and needs smaller towers (< 2,048 bits). That size falls outside claim D1's lower bound (see BULLETPROOF-AUDIT §3). A later 3:43–3:46 screen of smaller/fewer stacks (`results/t2_small_stacks_screen.md`) shows that a Gen-2 family *can* fit the 150 W and 240 W caps under labelled knobs (60 W t5b A + 10% bursty gating: Private 10.1 TB/s at 150 W, 20.1 TB/s at 240 W, G2-free); USB 100 W still has no G2-free fit. The quoted 9.6 TB/s at 143 W / 3,072 bits remains the shapes-job package-kW figure and is not overwritten.

**Latch-only retrofit:** a link energy of 0.22 pJ/b vs 0.267 ungated (Gen-1) and 0.16 vs 0.207 (ceiling).

**Rugged / space / military:** these use the M column, ceramic AlN / LTCC options (§16) and environment builds (§23).

### 18.3 Higher versions
The Gen-3 / Gen-4 projections are in §22.5. They are **projections, not proven**:
- Gen-3: 26.2–33.6×
- Gen-4: 37.7–43.5×
- If the new C6 cooling fails, Gen-3 on C5 cooling keeps −14 to −28 % (§25 F20).

### 18.4 Sourcing variants (project, 11:50 PM)
`sims/sourcing_variants.py`:
- `results/sourcing_variants_rngfix.md` (all rows)
- `results/sourcing_variants_merged.md` (rows where the merged run is used)

Key rows:

| Build | Variant | Rack COGS $M | $ per TB/s | × VR NVL72 per kW | Min yield | First unit | Supply risk (A) |
|---|---|---|---|---|---|---|---|
| Gen-2 Best-in-slot, Best T4 (merged) | US + allies | 10.47–10.97 | 102–107 | 16.6× | 63.8 % | 2029-05 | Medium (Taiwan packaging, Korean HBM, Japanese ABF / T-glass) |
| same | US-only (secrecy-capable) | 11.09–14.62 | 108–143 | 16.6× | 58.8–63.8 % | 2030-03 (40 months) | Low geopolitical, high schedule (10 US gaps) |
| same | Global | 10.16–10.86 | 99–106 | 16.6× | 63.8 % | 2029-05 | High (export controls; final assembly must stay US / allied) |
| same | Abundant, practical | 10.47–11.19 | 104–111 | 16.3× | 63.8 % | 2029-05 | Low-medium |
| same | Abundant, strict (later gen / fallback) | 10.47–11.19 | 142–151 | 12.0× | 63.8 % | 2029-05 | Lowest materials risk; costs 26 % per kW |
| Gen-2 In-between 1, Best T4 (**cost cap**) | US + allies | 10.32–10.82 | 145–152 | 11.5× | 87.3 % | 2028-08 | Medium |
| same | US-only | 11.44–15.09 | 161–212 | 11.5× | 82.3–87.3 % | 2030-03 | Low geopolitical, high schedule |

**Second check:**
- Rack $/TB/s scales with 1/(TB/s per kW), because the racks are power-limited (CORRECTIONS row 11).
- 16.6× vs 16.5× moves $/TB/s by ~1 %, as expected.

The sourcing table's × column has no vents, so it reads 16.6×; the spread table includes vents, so it reads 16.8×.

**Too costly → next generation:**
- The glass core moves to the next generation under the cost cap.
- The strict abundant variant is a later-generation / fallback option.
- Gen-3 C6 cooling waits on lab proof.

**Claim alternates:** each variant is a materials / sourcing embodiment in the spec. None of them changes the claims (§26.3 covers trade-secret vs patent for US-only process know-how).

### 18.5 Environment and manufacturing columns
- Per-place speed is in §23 (merged numbers from parallel-env-angles). The tier tables stay at the 30 °C baseline (MERGE-NOTES M2d).
- The manufacturing yield and cost effects per tier are in §26 (latch-BIST known-good-tile sorting: Gen-2 Best glass package yield 60–68 % → 66–78 %).

---

## 19. Random-number fix: old vs new

**In plain words:** the light-link model used one shared stream of random numbers, so an answer could change slightly depending on what ran before it. Each link now gets its own fixed stream, so the same design always gives the same answer. We reran everything. Almost nothing moved; small cells moved the most.

- **Fix:** in `work-rngfix/prism-concept/verification/redesign.py`, `link` now wraps the original `_link` and gives each call its own generator, `np.random.default_rng([23, crc32(repr(key))])`. Originals are untouched.
- **Rerun:** full chain (ceiling-v4 → gpu-v5 → base-v6 27 variants → tiers → cost/supply → tables), 21:55–22:40 PST.

| Number | Before | After | Change |
|---|---|---|---|
| Gen-2 near package (ceiling-v4) | 6,412.8 | 6,374.4 | −0.6 % (climb picked laser efficiency 0.25 instead of 0.2) |
| Gen-2 ceiling package | 14,352.4 | 14,352.4 | 0 |
| Gen-2 ceiling rack S3 / S6 (per kW) | 125.6 / — | 125.2 / 117.7 | −0.3 % (20.3× / 19.1× VR) |
| Gen-2 Best T4 delivered | 14,729.7 | 14,754.3 | +0.2 % |
| Gen-2 Middle T4 | 4,224.0 | 4,262.4 | +0.9 % |
| Gen-2 Value T2 workstation | 158.2 | 175.1 | +10.7 % |
| Gen-2 Value T1 edge | 53.0 | 55.3 | +4.3 % |
| Tiers, Gen-2 Best package geo-mean | 1,008.8 | 1,035.2 | +2.6 % |
| Tiers, Gen-2 In-between rack geo-mean (per kW) | 71.1 | 70.1 | −1.4 % |
| All Gen-1 cells | — | — | 0 % |

The large changes in the small T1/T2 cells match the ±2.8 % randomness measured earlier, plus a different climb path. **Use the RNG-fixed numbers from now on.** The full table, including the shape-merged column, is in `results/compare_runs.md`.

---

## 20. Sound, frequency and vibration

*Merged from `parallel-env-angles/ENV-VACUUM-SOUND-ANGLES-REPORT.md` §1 (fixed seeds in `parallel-env-angles/SEEDS.md`), per MERGE-NOTES M1. This supersedes the main job's first pass, which is kept for the record in `_draft/s20_*.md`.*


*One line: sound loses as a data or heat carrier. Three latch-driven helpers and one new alignment helper are worth claiming.*

**Carried from the first pass (re-checked here):** the full table is in `../_draft/s20_acoustic.md`. Results by level:

| Level | Option | Result (re-checked) | Verdict |
|---|---|---|---|
| Package / tray | **Piezo fast valve, latch-timed** (0.2 s → 5–50 ms, A) | Rack power, Gen-2 Best T4: training −1.69 → −1.82 % (seed 20261116), −1.71 → −1.85 % (seed 1116101); inference −1.06 → −1.22 % / −1.20 → −1.34 %. Gain **+0.12–0.16 points**, stable across seeds | **Keep** (claim alternate; below 1 %, but broadens claims) |
| Package (air) | Synthetic jets, vibrating (piezo) fans, acoustic streaming | First pass 0.3–2.9 W/cm². **Second method** (Martin impinging-jet correlation, 1–2 mm orifice, 10–40 m/s): h 150–440 W/m²K → **0.7–2.0 W/cm²** at 45 K. Both methods are **37–110× short** of 75 W/cm² | Loses as main cooling. Small booster in the T2 air workstation only |
| Package, two-phase / space | Ultrasonic boiling enhancement (latch-timed) | Public: critical heat flux +31 to +106 % | Keep for two-phase or space variants only |
| Optics | Acousto-optic modulator / switch / filter | Rise 1.04 ns (GaP, 10 µm), **second method** 0.35/t_r → NRZ ≈ 0.7 Gb/s vs 25–32 Gb/s lanes | Loses as a data path. Slow spare-colour or route swap only |
| Latch | Brillouin acoustic storage, MEMS bistable latch | 3.5–40 ns hold; 10⁴–10⁶× too slow | Loses to HoldGate |
| Clock | MEMS / BAW resonator | 7 fs jitter = 0.02 % of a bit, same as quartz | Equal alternate |
| Board | SAW / BAW signal paths | 50 MHz–1 GHz | Loses; management radios only |
| Tray / rack | Vibration energy harvesting | 4×10⁻⁹ to 1×10⁻⁷ of tray power | Useless for energy; can power wireless sensors |
| Pump, valve, fan | **Vibration health check against the latch-predicted command** | Valve failures 0.06–2 per rack-year | **Keep** (reliability) |

**New in this pass:**

| Option | Result | Verdict |
|---|---|---|
| **Vibration vs beam alignment** | A 0.5 dB coupling loss needs only **0.88 µm** lateral offset (2.6 µm mode radius). A board shaking at 0.5 g (A) moves 12 µm at 100 Hz, 1.4 µm at 300 Hz and 0.12 µm at 1 kHz as a rigid body. Parts bonded into one stack move together (nm-level, A). Parts mounted **separately** (board-to-board free space) can lose light at pump or fan frequencies below about 300 Hz | Keep bonded stacks as the main design. For separately mounted hops, add the fallback below |
| **Latch-error-steered piezo/MEMS micro-aligner** (new tie to the method) | The HoldGate latch already counts mismatches and resends. Using that count (or the detector photocurrent) as the feedback signal for a piezo tip-tilt or MEMS mirror re-centres the beam. Bandwidth needed is <1 kHz (vibration above that is under 0.12 µm) | **Keep as a fallback claim.** Prior art: active alignment with received-power feedback is common in transceivers and free-space optics. The hook is that **the latch's own error/change counts** drive it |
| Ultrasonic anti-fouling on seawater or lake heat exchangers | Known marine practice (A: no gain figure computed). Keeps the 3 K approach in §3 from drifting as fouling builds | Environment option (sea, lake, fjord); prior art, so name it in a list only |

**Fallbacks (different mechanism):**
- Piezo valve: (1) solenoid or shape-memory valve at 0.2 s (current design, −1.69 %); (2) pump-speed-only predictive control (no valves).
- Vibration health check: (1) motor-current signature; (2) pressure or flow signature.
- Ultrasonic boiling: (1) passive porous or textured boiling surface; (2) stay single-phase.
- Micro-aligner: (1) bond parts into one stack (no free hop); (2) expanded 20 µm beam (alignment tolerance about 4× looser).

**Sourcing:**
- **US-only:** piezo ceramics and actuators from CTS Corp. and APC International; MEMS accelerometers from Analog Devices; valves from US industrial makers.
- **Allies:** Physik Instrumente (Germany); TDK and Murata (Japan); Bosch and ST (EU).
- **Global:** Chinese PZT and valve volume.
- PZT contains lead (RoHS exemption). A lead-free option (KNN-type ceramics, A: lower performance) supports the abundant-material version.

**Prior art to distinguish (from first pass, unchanged):**
- US 2020/0049388: piezo cooling driven by predicted heat. **Very close; the hook must be the latch signal.**
- US 12,010,816 and US 2016/0286694: ultrasonic boiling or immersion cooling.
- US 2012/0073788 and US 2015/0104310: synthetic-jet control and health tracking.
- Acousto-optic routing: US 5,173,794; US 5,002,349; US 6,016,216; US 6,052,497.

---

---

## 21. Vacuum and the radiator

*Merged from `parallel-env-angles/ENV-VACUUM-SOUND-ANGLES-REPORT.md` §2 (fixed seeds in `parallel-env-angles/SEEDS.md`), per MERGE-NOTES M1. This supersedes the main job's first pass, which is kept for the record in `_draft/s21_*.md`.*


*One line: vacuum matters in space and for glass prism faces. The radiator can't beat physics, but your latch signal plus a hotter, longer-life panel shrink it by a third to more than half.*

### 21.1 Vacuum (re-checked)

| Option | Result | Second check | Verdict |
|---|---|---|---|
| Vacuum light path / gaps | Same loss as dry air; uncoated faces 0.15 dB (glass) to 1.6 dB (Si); keeps glass TIR | — | Claim "air, dry/inert gas or vacuum" |
| Vacuum thermal break, GPU ↔ towers | Per m² across 1 mm at 25 K: air 650, aerogel 375, vacuum low-e 6.5 W/m² (A ε 0.05) | Re-derived here: low-e 0.05 → 6.0 W/m²; ε 0.03 → 3.6; bare ε 0.9 → 192 (first pass 209, A temperatures) | No TB/s gain in liquid builds |
| Vacuum case on Earth | 101 kN/m² on the walls; radiation alone ~225 W/m² | 0.9·σ(333⁴−298⁴) = **225 W/m²** ✓ | Loses vs dry N₂. **Nature shells help here** (§5): a sphere or egg needs 2.4–2.7 mm of steel vs 5.5 mm for a ring-stiffened cylinder (A) |
| Vacuum-channel transistors | 0.45 THz, but 8–100× switch energy, no logic yet | — | Far-term rad-hard option |
| Heat pipes / vapour chambers | 3 K worse than copper at the hot spot | — | Use for distance (tray → radiator) |
| Space rows (merged model, Gen-2 ceiling) | TB/s per m² of radiator: S0 95.9, S3 latch-gated 103.4, **S5 warm 45 °C loop 104.9**, S6 cold loop 82.1 | Same ranking as rngfix (95.3 / 104.0 / 104.8 / 82.4) | **Warm loop + latch gating** wins in space |

### 21.2 Radiator flux and areas

**Flux** (two-sided panel, 150 W/m² absorbed, A). The σT⁴ values were checked against a numerical Planck integral and agree to 0.01 W/m².

| Panel temperature | ε 0.90 | ε 0.92 (ceramic, A) | ε 0.95 |
|---|---|---|---|
| 25 °C | 656 | 674 | 701 |
| 45 °C | 896 | 919 | 954 |
| 60 °C | 1,107 | 1,135 | 1,177 |
| 80 °C | 1,437 | 1,473 | 1,526 |
| 95 °C | 1,725 | 1,767 | 1,829 |
| 105 °C | 1,937 | 1,984 | 2,053 |

These are W/m². Second check: Starcloud's public figure is about 633 W/m² net at 20 °C, which lies between our 15 °C and 25 °C rows.

**Area, plain panel, ε 0.9, no margins** (m²):

| Load | 25 °C | 45 °C | 60 °C | 80 °C | 95 °C | 105 °C |
|---|---|---|---|---|---|---|
| Gen-2 Best T4 package (83.15 kW) | 126.6 | 92.8 | 75.1 | 57.8 | 48.2 | 42.9 |
| Gen-2 Value T4 package (12 kW) | 18.2 | 13.4 | 10.8 | 8.3 | 6.9 | 6.2 |
| T2 workstation package (2 kW) | 3.0 | 2.2 | 1.8 | 1.4 | 1.2 | 1.0 |
| **project 1 MW rack** | 1,523 | 1,116 | 903 | 696 | 580 | 516 |
| VR NVL72 rack (227 kW), reference | 346 | 253 | 205 | 158 | 132 | 117 |

### 21.3 the radiator: the methods stacked (new)

*One line: the same panel physics, but sized smarter by your latch signal, and running hotter and longer-lived.*

The design, "latch-driven radiator":
- **Latch-predicted heat store:** wax PCM, 13–20 kg per MW. The latch change count pre-charges and drains it ahead of each burst, so the panel is sized for average heat, not peak: **−14 to −19 %** (two seeds).
- **Signal-switched emissivity or deployable sections**, so a panel sized for full load doesn't over-cool at idle (ε range needed about 0.32–0.40 to 0.9; second check with absorbed flux included gives 0.40 at 35 % idle).
- **Edge-on to the Sun, flat panels:** pointing held to ±5° instead of ±10°.
- **Ceramic high-ε coating** (SiC/AlN or Z-93-type white ceramic, ε about 0.92, A). This cuts the end-of-life margin from +40 % to about +15 % (A; the main uncertain lever).
- **Hot-tolerant towers:** a 60–95 °C loop. This is an invention target, not yet an invention.

| 1 MW rack | Plain panel (45 °C, peak-sized, +40 % EOL, ±10° pointing) | **The stack, 45 °C** | **The stack, 60 °C** | **The stack, 80 °C** | The stack, 95 °C |
|---|---|---|---|---|---|
| Area m² | 1,605 | **1,064 (−34 %)** | 861 (−46 %) | **664 (−59 %)** | 553 (−66 %) |
| Panel mass t (4–8 kg/m², A) | 6.4–12.8 | 4.3–8.5 | — | 2.7–5.3 | — |
| Per Gen-2 Best T4 package | 133 | 88 | 72 | 55 | 46 |
| Per T2 workstation | 3.2 | 2.1 | 1.7 | 1.3 | 1.1 |

Where the 34 % comes from (multiplying):
- store ×0.839
- ceramic end-of-life ×0.821 **(A, largest uncertainty)**
- ε ×0.975
- pointing ×0.986

**Without the ceramic assumption, the latch methods alone give −17 %.**

TB/s per m² of radiator (space build, 45 °C loop):
- project rack about 105 TB/s per kW. With the same plain panel that is **17× NVL72**; with the stack it is about **25×** (96 vs 3.9 TB/s per m²).
- The 17× is just the per-kW advantage. The extra comes from the latch-driven sizing.

**Does project need to invent something better?**
1. **The panel itself cannot be beaten.** Stefan–Boltzmann fixes the W/m² at a given temperature and emissivity.
2. **Yes, two inventions would beat today's radiators:**
   - **(a) Hot-tolerant memory towers and HoldGate latches (95–105 °C).** This is the biggest lever: −40 to −66 % area. It needs DRAM or another memory and photodetectors rated hotter. It also helps warm-water heat reuse on Earth.
   - **(b) The latch-driven radiator system** above. The parts exist separately; the latch signal as the controller of store, emissivity and deployment is the hook.
3. **Not worth it:**
   - a heat pump: it never beats a plain 25 °C panel once the solar-array area is counted (first pass, confirmed)
   - fractal, nautilus or V-folded radiators: they see themselves; a fold costs 8.5 % at 120° (§4)
   - liquid-droplet radiators: a 1980s NASA concept with lower mass per kW but unproven in orbit. Name it in a list only

**Fallbacks:**
- signal-switched ε → (1) fixed panels sized for peak heat plus a latch-predicted bypass valve or heater (+16–23 % area, F19); (2) mechanical louvres (spacecraft standard)
- PCM store → (1) sensible-heat coolant tank; (2) run the latch-gated light harder at low activity
- ceramic coat → white silicone paint with a +40 % EOL margin
- hot towers → a 45 °C loop with today's DRAM

**Sourcing:**
- **US-only:** AZ Technology (AZ-93 white coatings, US), Eclipse Energy Systems (electrochromic VED, US), CoorsTek (US ceramics), Advanced Cooling Technologies (US heat pipes), US space primes for deployables.
- **Allies:** Airbus and Thales (EU); Japanese AlN (Tokuyama) and SiC.
- **Global:** Chinese SiC and AlN volume.
- Paraffin PCM and ammonia or propylene-glycol loops are commodities in all three.

**Prior art:** Boeing US 7,691,284; MPB US 7,761,053; US 2011/0111147; EclipseVED; Starcloud / Google Suncatcher / SpaceX orbital compute; PCM storage is common spacecraft practice; NASA liquid-droplet radiator studies.

---

---

## 22. Tower shapes merged in (parallel job) + prism TIR flag + Gen-3/Gen-4 projection

**In plain words:**
- **Longer, flatter towers win because their bigger outer wall sheds more heat** into the side coolant. It is not about having more room for light lanes.
- **Today's buildable win:** a 4:1 rectangle tower. It gives +9 % on the Gen-1 today package and +1–2 % on Gen-2.
- **A hollow tower with a coolant core** gives +4–8 %, but nobody can make it yet. It needs an invention.
- **One real design risk was found:** a 45° glass prism face stops reflecting if coolant, glue (underfill) or oxide sits behind it.

### 22.1 What was merged (MERGE-NOTES M1–M7)
- **M1 tower shape knob**, in the work-merged copy of ceiling-v4 only (backup in `_backups/`):
  - square 44 mm wall
  - 4:1 rectangle 55 mm
  - 8:1 rectangle 70 mm
  - hollow 4:1 with a 20 % / 30 % coolant core (89.0 / 101.7 mm wall)
  - Side-wall cooling scales with the wall length.
  - A post-polish "shape re-check" fixes a climb-order problem: the climb had tried shape before inlet and laser settings settled, and so had missed the 4:1 rectangle.
- **M2 (sun-ray layout):** a label only. It is needed above 16 towers around (Gen-3).
- **M3 (hex endpoint lattice):** gives 0 % at the current best 20 µm endpoint. Not merged; kept as an alternate.
- **M4 (oval pins, H-tree manifolds, hot-spot spreading):** recorded as options, not put into the model's R values. My own angle screen (§24) gives oval pins about 1.36× heat transfer. The parallel job's 2-D result is +26–39 %. **Both need a 3-D check.**
- **M5 Gen-3/4:** projection table below.
- **M6 cut-downs:** table below.
- **M7 TIR flag:** §22.4.

### 22.2 Where the gain comes from (own second check, `sims/shape_sidecheck.py`)
Each shape was run three ways on the RNG-fixed chosen settings:
- full shape
- **side-wall cooling only** (lane edge kept square)
- **lane edge only** (cooled wall kept square)

| Package | Square | 4:1 rect | 8:1 rect | Hollow 20 % core | Hollow 30 % core | Lane-edge-only, any shape |
|---|---|---|---|---|---|---|
| Gen-1 today | 101.4 | 110.6 (+9.1 %) | 119.8 | 129.0 | 138.2 | 101.4 (0 %) |
| Gen-2 near | 6,374.4 | 6,489.6 (+1.8 %) | 6,681.6 | 6,835.2 (+7.2 %) | 6,988.8 | 6,374.4 (0 %) |
| Gen-2 ceiling | 14,352.4 | 14,499.8 (+1.0 %) | 14,598.1 | 14,794.8 | 14,942.2 (+4.1 %) | 14,352.4 (0 %) |

"Side only" equals "full" in every case, and "edge only" equals square in every case. **So 100 % of the gain is side-wall cooling.** The parallel job's own runs give the same Gen-2 ceiling values (14,352.4 / 14,499.8 / 14,794.8), which is an independent match.

**PEAK-CEILING-STUDY correction (proposed, NOT applied):**
- `lawyer-package/v2/PEAK-CEILING-STUDY.md` row 12 says rectangles are better "for edge lanes".
- **Proposed wording (needs the OK):** "Rectangles are better because the longer outer wall carries more heat to the side coolant (4:1 rectangle: 25 % more cooled wall). The longer edge also gives more lane room, but in the current models lane room is not the limit. Round only helps corner stress."
- The file was not edited. The proposal is logged in `CORRECTIONS-LOG.md` #7.

### 22.3 Buildable vs needs invention (full re-climb, `work-merged`)
| Package | RNG-fixed (square) | Merged pick | Merged TB/s | kW | Buildable today? | Buildable-only best (4:1 rect) |
|---|---|---|---|---|---|---|
| Gen-1 today | 101.4 | 4:1 rect | **110.6 (+9.1 %)** | 4.12 | **Yes** | 110.6 |
| Gen-1 near | 1,420.8 | hollow 20 % | 1,536.0 (+8.1 %) | 39.65 | No (needs invention) | — (not run) |
| Gen-1 ceiling | 3,145.7 | hollow 20 % | 3,244.0 (+3.1 %) | 80.29 | No | — |
| Gen-2 near | 6,374.4 | hollow 20 % | 6,835.2 (+7.2 %) | 54.69 | No | 6,489.6 (+1.8 %) |
| Gen-2 ceiling | 14,352.4 | hollow 30 % | 14,942.2 (+4.1 %) | 102.51 | No | 14,499.8 (+1.0 %; under the 2 % keep rule) |

TB/s per package kW barely moves: Gen-2 ceiling 144.6 → 145.8 (+0.8 %), Gen-1 today 26.3 → 26.8. **The hollow core mostly lets each package run harder.** It is not more efficient.

### 22.4 Prism TIR flag (MERGE M7; checked again in §24)

A 45° glass face has only 1.3° of total-internal-reflection margin in air. A 5 µm beam spreads ±3.3°, so it leaks **0.58 dB per turn**. With coolant (n 1.29–1.33), oxide (1.447) or underfill (1.50) behind the face, **the turn fails**: 20–24 dB, or the light passes straight through.

**Before any drawing, use one of these:**
- a mirror-coated face (0.02–0.09 dB)
- a silicon or LN face (0 dB with any backing)
- a 2-reflection turn (0 dB in air or dielectric coolant)

This is a claim risk if the filed text shows only bare 45° glass faces against coolant (§13).

### 22.5 Gen-3 / Gen-4: PROJECTION, not proven

Rerun on the fixed-seed shape-merged model. The setting values are copied from the parallel job and are all (A). The model is outside its tested range.

| Concept | Square | 4:1 rect | Hollow 20 % | Hollow 30 % | Best TB/s per package kW | Rack estimate × VR NVL72 (×0.868 rack/package, A) |
|---|---|---|---|---|---|---|
| Gen-2 ceiling (reference) | 14,352.4 @ 99.3 kW | 14,499.8 @ 99.3 kW | 14,794.8 @ 100.7 kW | 14,942.2 @ 102.5 kW | 146.9 | 20.7× |
| Gen-3 low (A) | 25,088.0 @ 134.7 kW | 25,303.0 @ 136.8 kW | 25,661.4 @ 137.6 kW | 25,948.2 @ 139.7 kW | 186.5 | 26.2× |
| Gen-3 mid (A) | 41,322.2 @ 196.7 kW | 41,518.1 @ 197.1 kW | 42,301.4 @ 201.8 kW | 42,497.3 @ 200.7 kW | 211.7 | 29.8× |
| Gen-3 high (A) | 55,936.0 @ 236.3 kW | 56,064.0 @ 235.2 kW | 57,216.0 @ 242.5 kW | 57,344.0 @ 241.1 kW | 238.4 | 33.6× |
| Gen-4 low (A) | 89,886.7 @ 336.4 kW | 90,044.4 @ 336.1 kW | 91,148.3 @ 342.2 kW | 91,621.4 @ 341.6 kW | 268.2 | 37.7× |
| Gen-4 high (A) | 115,802.1 @ 374.9 kW | 116,391.9 @ 376.7 kW | infeasible (model) | 118,554.6 @ 383.9 kW | 308.9 | 43.5× |

- **Agreement with the parallel job:** these match its seeds-3201/3202 results within 0.5 % (e.g. Gen-3 high hollow 20 % = 57,216.0 in both; Gen-4 low square 89,886.7 vs 89,729.0).
- **Shape adds little at Gen-3/4:** +1–3 %. Sun-ray (radial) layout is needed because these use 16–24 towers around (M2).
- **Model quirk:** "Gen-4 high, hollow 20 %" came back infeasible while 30 % works. This is a search-edge effect, not physics.
- **What Gen-3 needs:** about 7 inventions or lab proofs (parallel report §T2.4). If the new C6 cooling fails, Gen-3 low/mid drop 14–28 % (§25 F20).

### 22.6 Cut-down versions (MERGE M6; fixed-seed merged model, (A) caps and GPU watts)

| Version | Square | 4:1 rect |
|---|---|---|
| Edge server card (GPU 350 W, 4 towers, 1.2 kW cap) | 27.6 TB/s @ 1.12 kW | 27.6 TB/s @ 1.12 kW |
| Workstation / budget (GPU 600 W, 4 towers, 2 kW cap) | 46.1 TB/s @ 1.89 kW | 46.1 TB/s @ 1.89 kW |
| Partial build: 2 towers on a Gen-1 GPU (no cap) | 25.3 TB/s @ 1.71 kW | 27.6 TB/s @ 1.78 kW |
| Gen-2 near, half package (6 towers, 2.5 kW cap) | 163.2 TB/s @ 2.49 kW | 163.2 TB/s @ 2.49 kW |
| Laptop / small device (GPU 60 W, 1 tower, 150 W cap) | does not fit | does not fit |

These match the parallel job, except the Gen-2-near half package: 163.2 here vs 153.6 there (+6 %, random-number path difference in a small cell).

**Laptop on today's Gen-1 memory does not fit 150 W.** It needs a smaller-tower design (fewer dies, under 2,048 bits). The parallel job's small device on Gen-2-near memory (9.6 TB/s at 143 W) is quoted from its report and was not rerun here. Its "Gen-2-near edge card 96 TB/s" figure is also quoted, not rerun.

---

## 23. Places and climates

*Merged from `parallel-env-angles/ENV-VACUUM-SOUND-ANGLES-REPORT.md` §3 (fixed seeds in `parallel-env-angles/SEEDS.md`), per MERGE-NOTES M1. This supersedes the main job's first pass, which is kept for the record in `_draft/s23_*.md`.*


*One line: the place sets how fast each package can run, not how efficient it is. Use the coldest free sink you can get, and avoid chillers.*

**Method:** the merged model rerun at a 15–55 °C coolant inlet (below 30 °C is extrapolated, A). Each place picks the best of free cooling or a chiller (COP = 50 % of Carnot, A). Rack TB/s per IT kW is scaled from the package ratio (A); the base rack is Gen-2 Best T4 at 103.1 TB/s per kW.

| Place (sink, A) | Best cooling | Gen-2 ceiling pkg TB/s (merged) | vs baseline | TB/s per kW incl. cooling | Rack × VR NVL72 (IT) | Cooling energy (% of IT; × baseline) |
|---|---|---|---|---|---|---|
| Baseline data centre | 30 °C inlet | 14,942 | — | 142.2 | 16.7× | 2.5 % (1.0×) |
| Hot desert, no water (46 °C) | 55 °C dry cooler | 7,471 | **−50 %** | 139.5 | 16.6× | 3.5 % (1.4×) |
| Hot desert, chiller to 20 °C | chiller | 17,891 | +20 % | 111.5 (**−22 %**) | — | ~24 % (~10×) |
| Hot desert, evaporative (uses water) | 30 °C | 14,942 | 0 % | 141.5 | 16.7× | 3.0 % (1.2×) + water |
| Tropical (35 °C, dew 26 °C) | 45 °C | 10,469 | −30 % | 140.1 | 16.5× | 3.0 % (1.2×) |
| Temperate (32 °C) | 40 °C | 11,944 | −20 % | 141.4 | 16.6× | 2.5 % (1.0×) |
| Arctic (20 °C summer) | 30 °C + heat reuse | 14,942 | 0 % | 142.9 | 16.7× | 2.0 % (0.8×) |
| High altitude 3,000 m | 35 °C, liquid only | 13,419 | −10 % | 138.5 | 16.7× | 5.1 % (2.0×) |
| Underground, dry rock | 40 °C (surface cooler) | 11,944 | −20 % | 140.7 | 16.6× | 3.0 % |
| Underground + fjord water 8 °C (Lefdal-type) | 15 °C (A) | 19,415 | **+30 %** | 143.6 | 16.8× | 2.0 % (0.8×) |
| Underwater, sea 12 °C (Natick-type) | 15 °C (A) | 19,415 | **+30 %** | 144.4 | 16.8× | 1.5 % (0.6×) |
| Underwater, deep lake 6 °C | 15 °C (A) | 19,415 | +30 % | 144.4 | 16.8× | 1.5 % (0.6×) |
| Pool (finite) | thermal store only | — | — | — | — | 1 MW heats 1,000 m³ by 0.861 K/h (hand check ✓) |
| Space / orbital | 45 °C loop + radiator (§2) | 10,469 | −30 % | 142.9 | 16.5× | 1.0 % (0.4×) |

Gen-1 today (merged) runs 110.6 TB/s at baseline and 138.2 with cold water (+25 %).

**Second checks:**
- **Natick:** the sea row's cooling-only 1.015, plus about 5 % electrical losses (A), gives about 1.065. Microsoft reported PUE 1.07 for Natick ✓.
- **Context:** the industry-average PUE is **1.56** (Uptime Institute 2024 survey, flat five years). The model counts cooling only, so its 1.5–5 % overhead is not a full PUE.
- **Seeds:** link-model seed 23 vs 1116104 gave identical curves.

**Honest reading:**
1. Efficiency hardly moves (±2 %) without a chiller.
2. A hot place halves speed per package, so it needs about 2× the packages (and cost) for the same total speed.
3. NVL72 is a fixed product with a 45 °C maximum inlet. the design trades speed for inlet temperature, so it keeps running in a 55 °C desert at half speed with no chiller. That flexibility is a selling point, not a claim.

**Best combination per place** (all tied to the latch-predicted cooling; materials per §16 ceramics; shapes per §5 and the shapes job):

| Place | Cooling | Materials | Shapes | Enclosure / vents | Sound / vacuum | Fallback |
|---|---|---|---|---|---|---|
| Space / orbital | 45 °C loop (60–80 °C if hot towers), latch-driven radiator §2.3 | AlN/SiC base and spreaders, ceramic radiator coat, rad-hard drivers | hollow 4:1 tower (sealed core loop), flat panels edge-on | Sealed, no vents | Ultrasonic bubble control (two-phase), vibration health checks for launch; vacuum allows glass TIR | Fixed peak-sized panels + louvres |
| Hot desert | Dry cooler 55 °C, or evaporative if water exists; **no chiller** | Ceramic case (sand, UV) | rect/hollow 4:1 | **Fish-scale overlapping louvres** for sand/rain (new, §5; costs ~0.85 % of IT at 30°) plus hex honeycomb filter | Vibration health checks (dust in fans) | Evaporative + sealed dry case |
| Tropical | 45 °C free cooling; below 26 °C dew point only in a sealed dry-N₂ case | Corrosion-resistant coatings | same | Sealed dry case or hex vents with louvres | — | Desiccant dryer |
| Temperate | 40 °C free cooling | standard | same | Hex honeycomb vents | Piezo valves | Standard dry cooler |
| Arctic | 30 °C + heat reuse (district heat) | glycol loop | same | Hex vents, inlet heating | — | Same as temperate |
| High altitude | Liquid only (fans ×2 in thin air) | standard | same | Sealed liquid trays | — | Larger dry cooler |
| Underground | Fjord/aquifer water where available; dry rock alone sheds only ~20 W/m² (A) | standard | same | Sealed rooms | — | Surface dry cooler |
| Underwater (sea/lake) | 15 °C seawater heat exchanger (3 K approach) | Cu-Ni or titanium heat exchangers; ultrasonic anti-fouling | **Cylinder hull for racks**; sphere/egg only for small single-package pods (§5) | Dry N₂ at 1 atm (Natick) | Vibration health (no service visits) | Shore-side lake/sea intake |
| Pool | Store for latch-predicted peaks | — | — | — | — | Normal cooler |

**Sourcing:** subsea vessels from naval yards (Naval Group built Natick, France = allies); US shipyards for US-only. Titanium has global supply risk (Russia/China), so Cu-Ni is the allies option. Dry N₂, glycol and dry coolers are available in all three tiers.

**Prior art:** Microsoft Natick (subsea, dry N₂, PUE 1.07, ~1/8 failure rate); Lefdal Mine (PUE ~1.08–1.15); HiCloud Hainan subsea; Starcloud / Suncatcher; arctic free cooling; evaporative cooling. **The place alone carries no claim.** Value comes only from combining it with the latch-predicted cooling and speed setting.

---

---

## 24. Angles

*Merged from `parallel-env-angles/ENV-VACUUM-SOUND-ANGLES-REPORT.md` §4 (fixed seeds in `parallel-env-angles/SEEDS.md`), per MERGE-NOTES M1. This supersedes the main job's first pass, which is kept for the record in `_draft/s24_*.md`.*


*One line: get the prism turn right and point oval pins along the flow. Every other angle moves results by well under 1 % and only needs a claim range.*

### 24.1 Prism turn: independent 3-D check plus tolerances (new)

**3-D ray Monte Carlo** (seed 1116106, 200,000 rays, true vector reflections; second method for the first pass's 1-D average), 5 µm beam waist, 1.31 µm:

| Turn | Behind the face | 1-D (first pass) dB/turn | **3-D (here)** dB/turn |
|---|---|---|---|
| glass 45° | air / vacuum | 0.58 | **0.57** |
| glass 45° | coolant n 1.29 | fails (20–24) | **20.5 (fails)** |
| glass 2 × 67.5° | coolant n 1.29 | 0.015 | **0.015** |
| glass 2 × 67.5° | water n 1.33 | 2.1 | **2.47** (out-of-plane rays add loss) |
| glass 3 × 75° | coolant | 0 | **0** |
| Si 45° | underfill / oxide | 0 | **0** |
| LN 45° | underfill n 1.50 | 0.84 | **0.83** |
| SiN 45° / 2 × 67.5° | oxide | 4.65 / 0 | **4.63 / 0** |

**Tolerance Monte Carlo** (A: face angle σ 0.3°, beam waist 4.5–5.5 µm, backing index ranges below, 300 builds):

| Turn | Backing index range | Median | 95th pct | 99th pct |
|---|---|---|---|---|
| Si 45° | underfill 1.45–1.60 | 0 | **0** | 0 |
| glass 2 × 67.5° | coolant 1.27–1.31 | 0.02 | **0.23** | 0.37 dB |
| glass 45° | air | 0.59 | 0.93 | 1.08 dB |
| **LN 47°** | underfill 1.45–1.60 | **2.2** | **7.5** | 8.0 dB |

**New warning: LN faces need underfill n ≤ 1.50 or a face angle of 50° or more.** Silicon is the robust choice.

**Effect on speed (merged model, new):**
- Gen-2 ceiling loses 1.3 % per dB (14,942 → 14,746).
- **Gen-1 today loses 8.3 % (110.6 → 101.4) once extra loss reaches 1 dB.** In the merged model Gen-1 sits on a light-budget step.
- So a bare glass 45° design (2 turns ≈ 1.14 dB) would cost Gen-1 today 8.3 %. **Si faces, a mirror coat or a 2 × 67.5° turn are worth +8.3 % at Gen-1 today and about +1.4 % at the ceiling.**

### 24.2 Other angles (first pass re-checked, plus new items)

| Where | Best angle | Tolerance band | Effect | Claim range |
|---|---|---|---|---|
| Prism face (Si) | 45° | 30–60° | 0 dB with any backing | 40–80° incidence; 1–3 reflections per 90° turn |
| Prism face (glass, air/vacuum only) | ≥50° | 47–80° | 0 dB at ≥50° (path turns 80°, tilt the tower 10°) | as above |
| Two-reflection turn (glass) | 67.5° | ±1° with coolant ≤1.31 (95th pct 0.23 dB); ±3° in air | ~0 dB | as above |
| Mirror coat | any | any | 0.02–0.09 dB | any |
| TwinPath split / delay | n/a | — | delay set by length; no angle gain | any |
| Beam entry | 0° | ±1.6–3.8° for 0.5 dB | none inside the band | ±4° |
| Facet against back-reflection | 8° | 6–10° | ≤ −40 dB (APC prior art) | 4–12° |
| Latch detector incidence | 5–10° | 0–20° | ≤0.003 dB | 0–40° |
| **Tower tilt / sun-ray fan-out** (new) | ≤10° | ≤15° | extra path 1/cos θ: 1.5 % at 10°, 3.5 % at 15°, 15 % at 30°. The beam's Rayleigh range in glass is only 87 µm, so any hop over ~175 µm needs a lens or taper whatever the tilt | 0–30° |
| **Cooling-pin attack angle** | 0° (long axis along the flow) | ±10° (≥96 % of best) | merged model: +5 % cooling → **+3.9 %** ceiling, +3.4 % near. **Second method** (drag + perimeter estimate): oval 2:1 at 0° ≈ 1.2× (crude) vs 1.36× (first pass); the LBM gives 1.26–1.39× merit | aspect 1.5–4, attack 0–30° |
| Coolant branch | 37.5° per side (Murray) | — | ≤0.25 % | half-angle 20–60° |
| Vent louvres | 0° | ≤10° | 10°: +0.07 % IT; 30°: +0.85 %; 45°: +2.8 % | 0–30° (fish-scale louvres for sand/rain at 20–35°) |
| Rack inlet | straight | ±10° | ≤0.1 % | 0–30° |
| Space radiator sun angle | edge-on | ±5° (+1.3–3.4 % area) | face-on needs 1.18–1.61× area | 0–30° |
| Radiator fold | flat | ≥150° (+2 %) | 120°: +8.5 % | 120–180° |

**Fallbacks:**
- Prism: Si face → mirror coat → 2 × 67.5° glass (coolant ≤1.31) → grating turn (−5.8 % at ceiling).
- Pins: oval → teardrop or longer ellipse (§5) → straight tall channels.
- Entry: passive alignment → expanded beam → latch-error-steered micro-aligner (§1).

**Sourcing:**
- Si prisms: US fabs (Intel, GlobalFoundries, SkyWater) / allies / global.
- Dielectric mirror stacks: Si/SiO₂ or TiO₂/SiO₂ are abundant (avoid Ta₂O₅ for the abundant version); several US coating houses (A).
- LN wafers are mostly Japan and China (Shin-Etsu, Sumitomo Metal Mining), so there is no reliable US-only LN. That's another reason to prefer Si.

**Prior art:** APC facets, TIR micro-prisms, turning mirrors, oval pin fins, Murray branching and ISS radiator pointing are all known. **Value comes only from tying them to the prism/TwinPath/HoldGate methods**, plus the design rule "incidence exceeds critical angle by at least the beam half-angle plus tolerance for the actual backing index."

---


**Restated by the merge (MERGE-NOTES M1):** the prism-turn gain is **+8.3 % at Gen-1 today and +1.4 % at the Gen-2 ceiling** (merged loss map). The pin map changes to +5 % cooling → +3.9 % at the ceiling and +3.4 % at near. **Claims item (flagged):** draft claim A4 names *SiN / glass* passive prisms. Glass faces with coolant or underfill behind them get no total internal reflection, and LN at 47° fails above an underfill index of about 1.5. **Si or mirror-coated faces are now primary and LN is an alternate with its index limit.** Counsel should consider dependents along the lines of parallel claim suggestion 7. Not edited.

---

## 24b. Nature shapes, egg, shells and golden ratio (project, 12:10 AM, new)

*Merged from `parallel-env-angles/ENV-VACUUM-SOUND-ANGLES-REPORT.md` §5 (fixed seeds in `parallel-env-angles/SEEDS.md`), per MERGE-NOTES M1. This supersedes the main job's first pass, which is kept for the record in `_draft/s24_*.md`.*


*One line: nature's packing and branching tricks mostly match what we already chose. Shell ribs on cooled walls, a longer leaf-shaped pin and leaf-vein loops help. Eggs, golden rectangles and golden angles don't, except as hulls.*

Same solvers as the shapes job (tower model, 2-D lattice-Boltzmann pins, 2-D finite-volume spreader) plus new geometry, hydraulics and shell screens. Current winners were re-run as controls in each sim.

### 24b.1 Results by component

**Towers (merged model, seed 1116107; package TB/s; side-wall cooling scaled linearly, A = optimistic for ribs and spirals):**

| Footprint | Gen-1 today | Gen-2 near | Gen-2 ceiling | Verdict |
|---|---|---|---|---|
| Current choice (today rect4 / near hollow c20 / ceiling hollow c30) | 110.6 | 6,835 | 14,942 | control |
| Square | 101.4 | 5,107 | 13,025 | loses |
| **Egg / ovoid 1.3:1** | 92.2 (−17 %) | 4,570 (−33 %) | 11,747 (−21 %) | **loses** (shortest outline) |
| Egg / ovoid 2:1 | 101.4 | 4,954 | 12,632 | loses |
| **Golden rectangle 1.618:1** | 101.4 (−8 %) | 5,222 (−24 %) | 13,369 (−11 %) | **loses** to 4:1 |
| Golden² 2.618:1 | 101.4 | 5,683 | 14,352 | loses to 4:1 |
| **Scallop-shell ribbed sides, rect 4:1** (outer wall ×1.3, A) | **119.8 (+8.3 %)** | 6,374 | 14,647 | **win for Gen-1 today** (buildable now if die edges can be scalloped by plasma dicing, A) |
| Hollow c20 + ribbed (turbinate) core, inner ×1.5 | 138.2* | 6,989 (+2.2 %) | 14,942 | small win |
| Hollow c30 + ribbed core | — | 7,142 (+4.5 %) | 15,090 (+1.0 %) | small win |
| **Scallop outer + ribbed core, hollow c30** | — | **7,334 (+7.3 %)** | **15,335 (+2.6 %)** | **win (needs lab test)** |
| Hollow c30 + nautilus spiral septum, inner ×3 (upper bound) | — | 7,603 (+11 %) | 15,680 (+4.9 %) | upper bound only. The spiral's flow resistance is not modelled; a claim embodiment |

\*Hollow towers aren't in the Gen-1 "today" menu (the core needs invention #6).

**Cooling pins (2-D LBM, equal area, merit = heat at equal pumping power vs a circle):**

| Pin shape | Re 60: heat / pressure drop / **merit** | Re 150: heat / pressure drop / **merit** | Merit vs 2:1 oval (Re 60 / 150) |
|---|---|---|---|
| Circle (reference) | 1.00 / 1.00 / **1.00** | 1.00 / 1.00 / **1.00** | -21 % / -28 % |
| Ellipse 1.618:1 (golden ratio) | 1.05 / 0.71 / **1.18** | 1.02 / 0.54 / **1.25** | -7 % / -10 % |
| **Ellipse 2:1 (current winner)** | 1.08 / 0.63 / **1.26** | 1.05 / 0.43 / **1.39** | +0 % / +0 % |
| Ellipse 2.618:1 (golden²) | 1.13 / 0.55 / **1.37** | 1.11 / 0.35 / **1.57** | +9 % / +13 % |
| Ellipse 3:1 (honesty check) | 1.15 / 0.54 / **1.41** | 1.14 / 0.34 / **1.63** | +11 % / +17 % |
| Ellipse 4:1 (honesty check) | 1.21 / 0.51 / **1.52** | 1.22 / 0.30 / **1.81** | +20 % / +31 % |
| Egg 1.3:1, blunt end to flow | 1.00 / 0.83 / **1.06** | 0.97 / 0.74 / **1.08** | -16 % / -22 % |
| Egg 1.3:1, pointed end to flow | 1.03 / 0.82 / **1.10** | 1.02 / 0.70 / **1.15** | -13 % / -17 % |
| Egg-oval 2:1, blunt end to flow | 1.08 / 0.63 / **1.26** | 1.03 / 0.44 / **1.36** | -1 % / -2 % |

- **Reproduction:** the 2:1 control gives 1.26 / 1.39, the same as the shapes job ✓.
- **Honest reading:** merit keeps rising with length (1.618 → 2 → 2.618 → 3 → 4:1). **The golden numbers aren't special.** "Longer and slimmer along the flow" is what helps.
- **Eggs lose** (−13 to −22 %). An egg-oval at 2:1 equals the plain 2:1 oval.
- This 2-D, single-row, Pr 1 model doesn't capture what will stop the trend:
  - pin strength and fin efficiency (thin pins conduct less)
  - streamwise pitch in real arrays
  - clogging
- **Recommendation:** treat **2.5:1–3:1** as the likely sweet spot to test (+9 to +17 % merit over 2:1). Claim aspect 1.5–4. Run 3-D CFD before any number goes into a model.
- **Grid refinement (second method):** the 2.618:1 ellipse at D30 gives merit 1.369 vs 1.373 at D20 (converged within 0.3 %). Against the shapes job’s D30 2:1 value (1.27), it is +8 %.


**Heat spreader (2-D FV, 15 % diamond area, peak rise above coolant):**

| Pattern | Peak rise °C | vs copper | vs 8-arm star (winner) |
|---|---|---|---|
| uniform copper | 20.76 | — | +1.98 |
| **8-arm star (current winner)** | 18.78 (refined 18.86) | −1.98 | — |
| **Diatom (hex pores + 8 radial ribs)** | 18.91 (refined 18.93) | −1.85 | **+0.07 (tie, alternate)** |
| radiolarian (6 spokes + 2 rings) | 19.16 | −1.60 | +0.38 |
| nautilus golden spiral, 4 / 8 arms | 19.53 / 19.58 | −1.2 | +0.75 / +0.80 |
| sunflower phyllotaxis dots (137.5°) | 19.78 | −0.98 | +1.00 |
| fish-scale arcs | 19.79 | −0.97 | +1.01 |
| Voronoi / bone-trabecular (seeds 1116109 / 1116110) | 19.92 / 19.87 | −0.86 | +1.1 (seed spread 0.05) |
| leaf-vein, honeycomb (shapes job) | 19.71 / 20.03 | −1.05 / −0.73 | +0.9 / +1.3 |

Straight radial veins from the hot spots win. Spirals are longer paths to the same place. **The diatom pattern ties the star and is a valid alternate.**

**Light shaft beam packing (same minimum spacing, circular shaft):**

| Shaft radius / spacing | Hex | Square | Sunflower (golden angle) |
|---|---|---|---|
| 5 | **91** | 81 | 59 |
| 10 | **367** | 317 | 238 |
| 20 | **1,459** | 1,257 | 954 |

The golden angle spreads points evenly but packs **35 % fewer** beams than hex. **Hex (the current winner) is the densest.** Diatom and radiolarian lattices are hex-based, so they are the same as the winner.

**Coolant network (16 outlets, equal channel volume, zones at 1× / 4× the tree's resistance, A):**

| Network | Pumping vs equal-pipe H-tree | Imbalance | One branch clogged: worst 4 zones get |
|---|---|---|---|
| H-tree, equal pipes | 1.00 | 1.00 | **0 %** |
| **Leaf-vein / Murray-sized tree** | **0.74 / 0.90** | 1.00 | 0 % |
| **Leaf-vein Murray + cross-loops** | 0.82 / 0.93 | 1.00 | **16–28 % / 46–54 %** |

- Murray sizing cuts pumping 10–26 %, but pumping is ≤2.5 % of power, so the total saving is ≤0.65 %. Keep it as a claim alternate.
- **Cross-loops keep clogged zones alive.** This is a reliability fallback worth claiming with the latch-predicted valves, since the valves can reroute through the loops.

**Shells / hulls (steel, safety factor 1.5, buckling knock-down 0.25, A):**

| Case | Sphere R 1.5 m | Egg 1.3:1 | Cylinder R 1.4 m, ring bays 1 m |
|---|---|---|---|
| Earth vacuum case (1 atm) | 2.4 mm | 2.7 mm | 5.5 mm |
| 30 m depth | 4.1 mm | 4.7 mm | 8.5 mm |
| 100 m | 7.5 mm | 8.6 mm | 13.5 mm |
| 1,000 m | 32 mm | 37 mm | 60 mm |
| Hull steel per m³ enclosed (100 m) | 0.12 t | — | 0.15 t |

- A sphere or egg uses **20–40 % less steel per m³**. But one rack fills only **20 %** of the smallest sphere that holds it, against about 35–45 % for a cylinder (A). **Per rack, the cylinder wins** (about 0.38 vs 0.60 t of hull per m³ of rack at 100 m).
- **Egg or sphere wins only for small single-package pods**, deep sensors or edge nodes, and as an Earth vacuum case for a single device. Claim it as an embodiment.

**Golden ratio (1.618) and golden angle (137.5°), honestly:**
- As a tower or channel aspect ratio, 1.618 loses to 4:1.
- As a pin aspect, φ² ≈ 2.6 does well, but 3:1 and 4:1 do better still. It's "longer is better," not the golden number.
- The golden angle loses to hex for packing and to straight veins for spreading.
- No radiator benefit (W/m² doesn't depend on aspect).
- **Golden ratios don't help on their own.** They can be named as one value inside broader claim ranges.

**Other levels:**
- **Case:** rounded bellmouth entries are already chosen. A shell-like rounded case is negligible (<1 Pa).
- **Vents:** hex honeycomb stays. **Fish-scale overlapping louvres** cost ~0.85 % of IT at 30° but shed sand and rain: an environment option for desert and tropical.
- **Die:** dies must stay rectangular for dicing. Scalloped edges by plasma dicing are possible (A).
- **Radiator:** flat panels win. Leaf-vein heat-pipe layouts inside a flat panel could raise fin efficiency (not simulated; claim only).

### 24b.2 Winners vs current winners

| Part | Current winner | Nature result | Keep |
|---|---|---|---|
| Tower | hollow 4:1 with coolant core | **+ scallop/turbinate ribbed walls** (+1–7 % Gen-2, +8 % Gen-1 today, A upper bound) | **Yes, add as an option; needs a lab test** |
| Arrangement | sun-ray (sunburst) | phyllotaxis: no gain | No (claim embodiment only) |
| Pins | oval 2:1 | longer ellipse 2.5–3:1: +9 to +17 % merit (2-D); eggs −13 to −22 %; golden ratio not special | **Yes, as the next option to test (CFD)** |
| Shaft beams | hex | sunflower −35 % | No |
| Spreader | 8-arm radial diamond strips | diatom ties; others lose | Diatom as alternate |
| Channels / manifolds | H-tree / centre-fed | **leaf-vein Murray + loops**: −7 to −18 % pumping, clog-tolerant | **Yes** (reliability) |
| Vents | hex honeycomb | fish-scale louvres for sand/rain | Environment option |
| Case / hull | box / Natick cylinder | sphere/egg for small pods and the Earth vacuum case | Embodiment |
| Radiator | flat, edge-on | no nature shape wins | No |

### 24b.3 Fit / integration check (new; `results/nature/fit_check.json`)

*One line: the winners fit together. A few combinations must be avoided.*

- **Towers around the GPU (sunburst, 1 mm gaps):**
  - T4: rect4 34 first-ring sites, hollow c20 31, hollow c30 29.
  - T3: 24 / 22 / 21.
  - The models use 12 sites, so **all fit**. The hollow core only costs first-ring room above about 21 (T3) or 29 (T4) sites.
  - The ring's outer square grows from 103 to 111 mm (T4).
- **Coolant core:** 2.75 mm (c20) or 3.6 mm (c30) wide, 11–14 mm long, with flow along the tower's height. **Use axial ribs (scallop/turbinate) in the core, not pins.** Oval pins belong in the base cold plate, where flow is in-plane. At 0.2 mm pins and 4D pitch, 3–4 rows would fit across the core if pins were wanted (A).
- **Light shaft:** sits at the tower edge (shaft-to-edge), not in the core. Light-core plus coolant-core splits lose (shapes job). Hex beams fit inside the shaft.
- **Prism faces next to coolant or underfill:** Si faces only, or mirror-coated. Never bare glass 45°. LN only with underfill ≤1.50 or faces ≥50°.
- **Manifold:** an equal-path H-tree needs 2ⁿ outlets. With 24–36 towers, use 32 + centre-fed, 3-way splits, or the leaf-vein loop network (balance 1.00 in the model).
- **Spreader:** the 8-arm star or diatom sits under the GPU hot spots. The towers have their own core cooling, so there is no clash.
- **Environments:**
  - Space: sealed, no vents, flat radiator.
  - Subsea: cylinder hull with dry N₂, no vents.
  - Desert and tropical: fish-scale louvres + hex filter.
  - Air workstation: hex vents, louvres ≤10°.
  - Ribbed walls are inside the sealed package, so they work in every place.

**Fallbacks:**
- ribbed walls → plain hollow core
- leaf-vein loops → H-tree + spare valve
- diatom → 8-arm star
- egg pod → cylinder

**Sourcing:** all nature shapes are geometry. They use the same Si, Cu, diamond and steel supply as the winners, so the US-only / allies / global options are unchanged. Plasma dicing for scalloped edges: US tool makers exist (A: e.g. Plasma-Therm, US); allies: SPTS (UK), Disco (Japan).

**Prior art:**
- biomimetic leaf-vein, Murray and fractal cold plates (many papers and patents)
- TPMS or Voronoi lattice heat sinks
- elliptical and airfoil pin fins
- ribbed microchannels
- spherical pressure hulls (submersibles)
- phyllotaxis antenna arrays
- **Value only comes from combining these with the towers and latch methods.**

---

---

## 24c. Design choices adopted (project, 12:34 AM: "Implement what you said in the list above")

**In plain words:** the winners from the sound, vacuum, place, angle and nature-shape work are now the *preferred* design. The old choices stay as alternates or fallbacks, so nothing is dropped.

| Part | Now preferred | Kept as alternate / fallback | Number behind it | Where in the models |
|---|---|---|---|---|
| Light-turning faces (45° prism / tap) | **Silicon faces or mirror-coated faces**; 2-reflection tilt-proof turn at the base→shaft turn | LN faces only with underfill n ≤ 1.50 or face ≥ 50°; bare glass only in air / vacuum / dry gas (margin 1.4°) | Turn gain +8.3 % Gen-1 today / +1.4 % ceiling; 2-reflection turn saves 0.4–1.6 dB at 0.5–1° tilt | Design rule. The merged model already assumes no bare-glass loss (M2b) |
| Cooling pins | **Elongated oval pins along the flow, 2.5–4:1** (2.5–3:1 preferred test range) | Round pins (model baseline); 1.5–2.5:1 | 2-D: +26–39 % heat at equal pumping (A). Cooling multiplier **not raised until 3-D CFD** (M2c) | Not in the model (screened option) |
| Tower walls | Smooth (headline) | **Ribbed / scalloped / spiral walls as an optional side row** | Gen-1 today 110.6 → 119.8; Gen-2 near 6,835 → 7,334; ceiling 14,942 → 15,335 (upper bound; linear side-cooling assumption; lab item 73) | Side row only (M2a) |
| Coolant network | **Leaf-vein branched network with cross-loops** + latch-predicted valves reroute around a clog | Straight manifold; H-tree | Clog tolerance (Poiseuille, zones lumped; lab item 79) | Screened option |
| Enclosure, Earth | **Sealed dry-N₂ case** (lets coolant run below dew point in the tropics) | Vented case (§9); hex vents + fish-scale louvres for sand / rain | Louvres cost ~0.85 % of IT at 30° | Environment option |
| Enclosure, space | **Vacuum** (keeps glass TIR, no convection) + latch-driven radiator (§21) | Fixed panels + latch-predicted bypass; mechanical louvres | 1 MW rack 1,605 → 1,064 m² (−34 %); latch methods alone −17 % | §21 tables |
| Chillers | **Avoid chillers; use the coldest free sink** | Chiller only where speed per package matters more than per-kW efficiency | Chiller: ceiling 17,891 TB/s but 111.5 TB/s per kW vs 142.2 baseline | §23 |
| Coolant temperature | **Set from the site's sink** (sea / lake / fjord / dry / evaporative / radiator) | Fixed 30 °C baseline (tier tables) | Sea / lake +30 % package speed; desert −50 %; rack × VR 16.5–16.8× everywhere | §23; parallel claim 6 |
| Helpers | **Latch-timed piezo valves, ultrasonic bubble control (two-phase / space), vibration health check against the latch-predicted command** | Standard valves (F15); no ultrasonics | Piezo: rack power −0.13 to −0.15 points (two seeds) | §20 |
| Beam alignment | **Bonded single stack (rigid body)**; for separately mounted parts, **latch-error-steered piezo / MEMS micro-aligner** | Passive alignment only | 0.5 dB needs only 0.88 µm offset; 0.5 g moves 12 µm at 100 Hz | §20; parallel claim 2 |

**Not adopted (MERGE-NOTES "do not merge"):**
- golden-ratio values as headline choices (they tie or lose; they are named only inside ranges)
- egg / sphere hulls for racks (the cylinder wins; egg / sphere only for small pods)
- nautilus spiral septum numbers as gains (upper bound only)

**Who thought of what:**
- **project:** the direction to adopt these, and the underlying ideas the owner raised (sound 10:40 PM, vacuum 10:43, radiator 10:44, places 10:55, angles 11:08, nature shapes 12:10).
- **project-tooling (implementation options):** the specific values above (pin ratios, louvre angles, face materials).

---

## 25. Fallbacks if a demo fails (project, 11:31 PM)

**In plain words:** for every part that a lab demo could fail on, here is at least one backup version that works a different way, with its cost in speed or power. If a demo fails, you swap in the backup and still have a working product. Each backup is also listed as a claim alternate, so a competitor can't take the backup route around the claims.

*the idea (11:31 PM, 16 Nov 2026, logged in the decisions log). Specific fallbacks and values are implementation options. Inventorship is for counsel.*

**Where the numbers come from:**
- **Model runs:** `sims/fallback_screen.py` → `results/fallback_screen.json`. These rerun the RNG-fixed model with the fallback's setting.
- **base-v6 variants:** the RNG-fixed `base-v6/results/variants/*.json` files (base, TwinPath, latch placement, standard base).
- **Earlier sections:** §17, §20, §21 and §24.
- "Not modelled" means the model has no setting for it. In those rows, the backup is listed for claims and lab planning only.

| # | Part that could fail in a demo (LAB-PROOF-LIST items) | Design | Backup 1 (different mechanism) | Backup 2 / 3 | What the backup costs (simulated unless noted) |
|---|---|---|---|---|---|
| F1 | **Prism turn by total internal reflection (TIR)** (§22 TIR flag) | TIR face | **Mirror-coated face** (gold or dielectric stack) | **Silicon / LN face** (TIR works with any backing); **2-reflection turn**; **grating-coupler turn** | Mirror 0.02–0.09 dB per turn (~0.1 %); Si/LN/2-reflection 0 dB; grating turns (2 × 1.5 dB, A): Gen-2 ceiling 13,516.8 TB/s (−5.8 %), wall power +16 % |
| F2 | **Prism split / TwinPath (bit picks the path)**, lane + tile | 14,754.3 delivered (Gen-2 Best T4) | TwinPath on lanes only: 11,643.1 (−21 %) | Tiles only: 7,594.0 (−49 %). **No TwinPath (standard base, same towers): 7,817.0 (−47 %)** | Even with no TwinPath the product still works, at about half the speed |
| F3 | **HoldGate latch speed** (latch capacitance, items 8–10, 46) | 32 Gb/s lanes | **Slower latch 25 Gb/s: 14,515.2 (+1.1 %, see note)** | 18 Gb/s: 10,976.3 (−23.5 %). **Electronic latch** (CMOS flip-flop after the photodiode, not modelled) | Note: at Gen-2 ceiling the 25 Gb/s latch is slightly *faster* in total (more bits fit). The climb skipped it because +1.1 % is under its 2 % rule. **This is a good backup** |
| F4 | **Latch-driven laser gating** (item 44) | Gated laser | **Ungated (always-on) laser with an electronic latch** | Latch-only retrofit on standard links | Link energy +21–29 % (base-v6 link model: today 0.267 vs 0.22 pJ/b; ceiling 0.207 vs 0.16) |
| F5 | **Latch placement** | Receive end | Both ends: 11,643.1 (−21 %) | Hub tile | All placements pass interference checks (§12) |
| F6 | **Comb laser** (item 4) | On-package comb | **Discrete DFB laser array** (laser efficiency 0.20, A): same 14,352.4 TB/s, wall power +11.4 % | **Laser shelf off-package** (+1.5 dB): 14,057.5 (−2.1 %), power +5.8 %. **LED**: Gen-2 near 960 TB/s (−85 %, §17.2), edge parts only | Gen-1 today: no TB/s change for any light source except LED (−18 %) |
| F7 | **Ring filters drifting with heat** (items 1–3) | Athermal rings, 64 colours | **Fewer colours (32): 4,915.2 (−66 %)**. Gen-2 near: 3,840.0 (−40 %) | **Heater-tuned rings** or a **grating demux (AWG / echelle)** instead of rings (not modelled) | Biggest single risk to the Gen-2 ceiling number. Lab-test athermal rings early |
| F8 | **Two-phase in-stack cooling (C5)** | C5 | **Single-phase microfluidic (C4): 6,389.8 (−55 %)** | Simpler cavities (C3+): 4,866.0 (−66 %). Ultrasonic-assisted boiling (§20) as a different way to reach two-phase | Gen-2 near already uses C4, so it is unaffected. **Lab-prove C5 before quoting the Gen-2 ceiling** |
| F9 | **Hollow coolant-core tower** (needs invention, §22) | Hollow 30 % core: 14,942.2 | **4:1 rectangle, side-wall cooled: 14,499.8 (−3.0 %)** | Square: 14,352.4 (−3.9 %) | Buildable now |
| F10 | **Tall stacks / towers on top of the GPU** (intercept layer) | 12 around + on top | **Towers around the GPU only: 7,176.2 (−50 %)**. Gen-2 near: 3,187.2 | More, shorter towers: 16-site build 14,311.6 derated (13.9×, §17.1). Stack height itself is not a model setting | |
| F11 | **Oval cooling pins** (§24) | Oval, 0° | Round pins (model baseline) | Straight microchannels | 0 % vs model (the model never assumed oval pins) |
| F12 | **Glass-core base B2** (items 22–23, 29, 45, 60) | 14,754.3 | **Silicon interposer B1: 9,727.4 (−34 %)** | Bridge base B0opt: 9,162.1 (−38 %). Ceramic AlN base (§16): rugged/space only | |
| F13 | **20 µm endpoints** (item 48) | 15,286.3 (12-site) | **30 µm endpoints: 14,754.2 (−3.5 %)** | Hex lattice at 30 µm (M3, +3.6 % back) | |
| F14 | **Coupler alignment / die shift** (items 22–28) | Couplers on the Si bridge + CTE-matched fibre block (fix) | **Expanded-beam (lens) coupling** (20 µm beam spreads only ±0.8°, §24) | Adiabatic / evanescent couplers (not modelled) | |
| F15 | **Fast package valves** (items 53–59) | 0.2 s valves | **Piezo valves** (0.005 s, §20: +0.12–0.16 points) | **No vents, pump speed only**: loses the 1–1.8 % rack power saving (§9) | Fail-open valves also fall back to this |
| F16 | **Hub-tile feed-forward power control** (items 5–7, 13–14) | Hub tile | **Local sensing at the receive end** | Both ends | Included in the system check (items 6–7) |
| F17 | **Ge photodiode / latch ageing** (item 46) | Ge on Si | Bonded InGaAs detectors (not modelled) | Spare lanes (rugged M line: +20 % lanes) | |
| F18 | **Optical CPU die-to-die** (items 49–51) | Optical | **Electrical die-to-die (UCIe-class), DDR5 kept** | — | CPU power saving falls from ~11 % to the 9–13 % no-tower band (§6). It still works |
| F19 | **Space variable-emissivity radiator** (§21) | Signal-switched ε | **Fixed panels sized for peak heat** | Deployable louvers | Radiator area +23 % (training) / +16 % (inference) |
| F20 | **Gen-3 new cooling (C6a/C6b)** | C6 | **Keep Gen-2's C5 cooling** | — | Gen-3 low 21,647.4 TB/s (−14 % vs 25,088.0); Gen-3 mid 29,669.8 (−28 % vs 41,322.2), square towers (`results/gen3_c5_fallback.json`) |

### 25.1 Take-aways
- **Three demos matter most, because their backups cost the most:**
  - athermal ring filters (F7, −66 %)
  - two-phase in-stack cooling (F8, −55 %)
  - towers on top of the GPU (F10, −50 %)
  
  Test these first.
- **Cheap backups:**
  - mirror / silicon prism faces
  - DFB laser array
  - 4:1 rectangle towers
  - 30 µm endpoints
  - 25 Gb/s latch (which is actually a hair faster)
- **Even the worst case still works:** standard base, no TwinPath, single-phase cooling.

### 25.2 Claim alternates to carry (draft for counsel)
Each design element above should be claimed broadly enough to cover its backups. Examples:
- "a reflective turning element (total internal reflection, metal or dielectric mirror, or diffraction grating)"
- "a hold-until-change latch (optical, opto-electronic or electronic)"
- "a light source (frequency comb, laser array, external laser shelf, or LED)"
- "wavelength separation by ring, grating or interferometer filters"
- "in-stack cooling (single-phase, two-phase, or acoustically assisted), via side walls, a core channel or both"
- "a base of glass, silicon, organic with bridges, or ceramic"
- "towers beside and/or above the processor"
- "flow control by valves, louvers, pumps, or any combination"

Each backup is listed in `OPTIONS-COVERAGE-CHECKLIST.md` §18.

### 25.x Merged from parallel-env-angles (MERGE-NOTES M5/M6)
- **F1 (prism turn):**
  - LN faces only with underfill n ≤ 1.50 or a face angle ≥ 50° (at 47° with underfill 1.45–1.60 the loss reaches 7.5 dB).
  - Silicon faces are the robust choice; mirror-coat any glass face; consider the 2-reflection tilt-proof turn.
  - With the merged loss map, the prism-turn gain is **+8.3 % at Gen-1 today and +1.4 % at the Gen-2 ceiling**. This replaces any larger first-pass figure.
- **F19 (radiator):** add (2) mechanical louvres, the spacecraft standard, as a further fallback to emissivity switching. Ceramic high-ε coat (ε ≈ 0.92, A) cuts the end-of-life margin from +40 % to ~15 %.
- **Sound / vibration:**
  - vibration-induced misalignment fallback: bond parts into one stack (rigid body), or use the latch-error-steered piezo / MEMS micro-aligner (new tie to the latch)
  - other mechanism fallbacks: parallel report §1
- **Nature shapes (§24b):** leaf-vein cross-loops keep clogged zones alive. This is a reliability fallback for the cooling manifold, paired with latch-predicted valves.
- **Sourcing (M6):** there is no reliable US-only LN supply (Japan / China: Shin-Etsu, Sumitomo Metal Mining). That is another reason to prefer Si faces in US-only builds. Per-item US-only / allies / global notes are in parallel report §1–§5 "Sourcing".

---

## 26. Making it: packaging steps and factories (project, 12:14 AM)

**In plain words:**
- **Your latch can test each memory tile itself before it is glued in.** Throwing out bad tiles early is the biggest saving: about 4–12 % off the cost of each good package, plus tens to hundreds of dollars less tester time.
- **Fastest and cheapest factory route:** rent existing US and allied packaging lines (Intel New Mexico, Amkor Arizona from late 2027, TSMC Taiwan). Don't buy land.
- **A dedicated new US plant** is a roughly 4-year, $2 billion-class project. It only makes sense for the US-only / secret version or at large volume.

*the idea (12:14 AM, 17 Nov 2026, logged in the decisions log). Process details below are implementation options. Inventorship is for counsel. No NVIDIA-confidential information was used; every outside figure is public and cited. Estimates are marked (A).*

### 26.1 Where your methods make packaging faster, easier or cheaper
Script: `sims/mfg_screen.py` → `results/mfg_screen.json`. Yields use the base-v6 model's own structure: base/panel yield × 99.5 % per tile attach. 44 tiles on glass (Gen-2 Best T4) or 22 on the bridge base. Second check: 0.80 × 0.995⁴⁴ = 64.2 %, which matches the model's 64 %.

| Packaging step (public cost data) | Your method used | How | Effect (estimate) | Claim? |
|---|---|---|---|---|
| **Known-good-die test before bonding.** KGD costs $5–15 per chiplet; chiplet designs add 15–30 % test cost; once bonded, a part can't be reworked ([Silicon Analysts](https://siliconanalysts.com/analysis/cowos-packaging-cost-chiplet-vs-monolithic-2026)) | **HoldGate latch + change counts as a built-in self-test (BIST).** Write a pattern, read it back through TwinPath short/long paths, and compare latch change counts (the same count-mismatch check the design already uses for error recovery) | Bad tiles are sorted out before attach (A: per-attach yield 99.5 → 99.7–99.8 %) | **Gen-2 Best glass: package yield 60–68 % → 66–78 %. Cost per good package −8.5 to −12.4 %** (packaging + tile share). Bridge base: 88 → 92–94 % (−4 to −6 %) | **Yes: method-of-manufacture embodiment** |
| Tester time: wafer sort $5–15/die, final $20–50+, burn-in $15–30+, system-level $10–50+ (same source) | Same BIST, run in parallel on every tile | External tester time −30–50 % (A) | **$50–245 per package (24 chiplets); $82–410 (46 chiplets)**, on a test bill of $165–490 / $275–820 | Yes (BIST via latch counts) |
| **Rework** (impossible once bonded in CoWoS-class flows) | **Modular towers on a light-coupled seat** (light crosses an optical gap, so fewer bonds per tower), plus the tile-rework option already in base-v6 | Swap a failed tower or tile | Yield with rework: glass 73–83 % (vs 60–68 %); bridge 97 % (model system check: 64 → 78 %, 88 → 97 %) | **Yes** (replaceable optical tower module) |
| **Burn-in / test heat control.** 1 kW+ parts in test need active thermal control; a failed package is worth $30k–50k at rack stage ([SemiEngineering](https://semiengineering.com/test-struggles-to-keep-pace-with-ai/)) | **Latch-activity signal as feed-forward to the test handler's thermal head** (the same signal used for predictive cooling in service) | Less temperature overshoot → fewer false fails, shorter soaks | Not quantified (needs a handler model); small but real | Yes (test-flow embodiment); **prior art likely** (active thermal control in testers): counsel |
| Laser power during test / burn-in | **Latch-driven laser gating** | Lasers are on only when bits change, so test-cell power and heat fall | Link energy −18–23 % (0.22 vs 0.267 pJ/b, base-v6) | Covered by the existing gating claims |
| Interposer / substrate | **Ceramic AlN / LTCC carriers** (§16) | LTCC co-fires cavities, vents and coolant channels in one firing; AlN matches Si expansion | Rugged / space line only. Loses as the main base at today's sheet sizes (§16) | Yes (co-fired carrier with integrated coolant / vent channels) |
| Warpage / thermal steps | **Shapes (§22): 4:1 rectangle towers, sun-ray layout**; CTE-matched glass / AlN | Lower stress along the long axis (A); more sites against the GPU | Not quantified | Alternate only |
| Optical co-packaging (fibre attach, alignment) | Glass waveguides + glass fibre attach (base-v6: +0.5 dB); expanded-beam coupling (handed to the parallel angle job) | Passive alignment instead of active | Faster attach (A); not quantified | Alternate |
| Vented case | — | Adds valves and assembly steps | **Makes assembly slightly harder**. Honest: no manufacturing gain | — |

### 26.2 Factory strategy by sourcing variant and tier
Sourced facts:
- **Amkor Peoria AZ:**
  - CHIPS award up to $407M on $1.7B expected capital spend
  - mass production expected end-2027; 14,500 wafers and 3.7M units per month ([NIST](https://www.nist.gov/chips/amkor-technology-inc-arizona-peoria))
  - now ~$12B over two phases, 170 acres, 93,000 m² cleanroom; phase 2 done by end-2029 ([Amkor](https://ir.amkor.com/news-releases/news-release-details/amkor-technology-announces-phase-2-arizona-advanced-packaging))
- **Intel Rio Rancho NM (Fab 9):** operational since January 2024 with $500M CHIPS; EMIB-T in production 2026; external packaging customers include Amazon and Cisco ([Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/intel-reportedly-in-talks-with-google-and-amazon-over-advanced-packaging), [CNBC](https://www.cnbc.com/2026/04/08/tsmc-nvidia-advanced-packaging-intel.html))
- **TSMC Arizona packaging:** CoWoS / 3D-IC opening by 2029 ([Reuters](https://www.reuters.com/world/asia-pacific/tsmc-plans-open-chip-packaging-plant-arizona-by-2029-executive-says-2026-04-22/))
- **TSMC Taiwan CoWoS:** ~120–130k wafers per month in 2026, with NVIDIA taking ~60 % (Silicon Analysts)
- **Land:**
  - North Phoenix next to TSMC: ~$239k per acre (June 2026 state auction)
  - Casa Grande: ~$231k per acre (40 acres, Jan 2026) ([Colliers](https://www.colliers.com/en/news/phoenix/the-phoenix-cre-brief-jul-9-2026), [Pinal Post](https://pinalpost.com/sunlit-arizona-purchases-40-acres-for-manufacturing-facility-in-casa-grande-for-9-2m/))
  - Texas LAMP campus: power 60 MW (Oct 2026) → 240 MW (2027) → 600–1,000 MW+ (2028–30); 50M+ gallons of water storage ([LAMP](https://lamptx.com/site-selection/))

| Variant | Fastest / cheapest path | Middle path | Best path | Land / site | Time to first unit |
|---|---|---|---|---|---|
| **US-only (secrecy-capable)** | Contract Intel EMIB / EMIB-T (NM, AZ) for the bridge-base tiers; Amkor Peoria from end-2027. No capital spend; NDAs + US-person-only lines (deemed-export rules) | Lease a dedicated cleanroom bay at Amkor / Intel and add tower-attach, optical-alignment and latch-BIST test cells (brownfield; cost needs quotes) | **Greenfield US plant** for glass-core + tower assembly near Absolics (GA) or the Arizona corridor. Benchmark: Amkor phase 1 ≈ $1.7–2B, CHIPS share ~20–24 % | Packaging-scale sites run 100–170 acres (Amkor). At $150–239k per acre that is **≈ $15–41M of land**. Power and water must be confirmed in writing (Texas / Arizona checklists) | Contract: as the US-only tier (40 months, waiting for US HBM). Greenfield: ~4 years (Amkor: announced Nov 2023 → production end-2027) |
| **US + allies** | TSMC CoWoS-L (Taiwan) / Intel EMIB; allied OSATs (Japan, Korea) | Same + a US tower-attach / test cell | TSMC Arizona packaging (2029) + Absolics glass | No land | 18–30 months (tier table) |
| **Global** | Allied lines + licensed Malaysia / Singapore / Vietnam assembly and test (licences needed after the 16 Nov 2026 BIS rule). **No advanced assembly in D:5 countries** | — | — | No land | Like allies, plus licence time |
| **Cost-capped** | Existing contract capacity only. Bridge base (B0opt) tiers; no glass core | — | Glass core moves to Gen-3 if its yield stays < 80 % | None | 18–21 months |
| **Abundant materials** | Same lines. Si power stages, ferrite motors, Al / dielectric mirrors, Si prism faces, AlN / LTCC (Al, Si, N are plentiful) | — | — | — | Unchanged |

**Honest notes:**
- **Capacity:** CoWoS access is the real bottleneck (NVIDIA holds most of it). Intel EMIB and Amkor are the realistic US doors for a new entrant.
- **Greenfield risk:** it is slow. It also carries water and power permitting risk in Arizona (local concerns about Intel's NM water use are on record, WIRED).
- **What's not here:** no capital or land numbers beyond the sources above. Brownfield cell costs need supplier quotes.

### 26.3 Flags for project (claims / legal; nothing acted on)
1. **New method-of-manufacture embodiments** (draft for counsel):
   - (a) latch-count BIST and known-good-tile sorting before bonding
   - (b) TwinPath short/long paths used as a built-in optical loopback for calibration at test
   - (c) activity-signal feed-forward thermal control during test / burn-in
   - (d) replaceable optically-coupled tower modules
   - (e) co-fired ceramic tower carrier with integrated coolant / vent channels
2. **Prior art is likely** for generic BIST / loopback, tester active thermal control and co-fired ceramic channels. Value comes only from tying them to the HoldGate latch, TwinPath and the activity signal.
3. **Secrecy vs patents:** a US-only secret line can keep *process* know-how as a trade secret. Anything put in a patent becomes public. **Counsel and project need to decide which manufacturing methods to patent and which to keep secret** before any filing.
4. **Export / deemed-export:** sharing process details with foreign staff or allied plants may need licences.
5. **NVIDIA:** all packaging facts above are public. No NVIDIA-specific process is assumed or claimed.

---

## 27. Parallel jobs merged: status

**In plain words:** both side jobs are finished and their results are folded in. A few of their suggestions were kept as options only, on purpose.

### 27.1 parallel-env-angles (sound, vacuum, radiator, places, angles, nature shapes)
Source: `parallel-env-angles/MERGE-NOTES.md`. Snapshot:.

| Step | What | Status |
|---|---|---|
| M0 | the 12:10 AM nature-shapes idea appended to the decisions log | **Done** (backup `pre-parallel-M0-*`) |
| M1 | §20 / §21 / §23 / §24 replaced by the merged sections; new §24b | **Done** (my first passes kept in `_draft/s20–s24_*.md` for the record) |
| M2a | Ribbed walls | **Side row only** (§24c, §28; never headline) |
| M2b–d | No model change (prism rule, pins until CFD, places don't change tiers) | **Followed** |
| M3 | Checklist §13–§17 marked superseded; new §21 nature shapes | **Done** (backup `pre-parallel-M3-*`) |
| M4 | LAB-PROOF items 73–79 | **Done** (backup `pre-parallel-M4-*`) |
| M5 | Fallbacks: F1 LN limit + 3-D numbers; F19 louvres; sound / nature fallbacks | **Done** (§25.x) |
| M6 | Sourcing notes; no reliable US-only LN | **Done** (§25.x, §18.4) |
| Do-not-merge | Golden ratio as headline, egg / sphere rack hulls, nautilus septum gains | **Respected** |
| Claims item | LN at 47° fails above underfill n ≈ 1.5 → Si / mirror faces primary | **Flagged** (§24, audit G1) |

### 27.2 parallel-shapes-gen3 (tower shapes, arrangement, Gen-3 / 4, cut-downs)
Source: `parallel-shapes-gen3/MERGE-NOTES.md` (folder read-only; nothing written there).

| Step | What | Status |
|---|---|---|
| M1 | Shape knob in work-merged ceiling-v4 (+ per-cell shape in gpu_v5 / recheck_v5 / base_v6) | **Done** (CORRECTIONS 6, 9). Rerun2 finished 00:40:53 AM. The headline uses the best of RNG-fixed and merged per row (CORRECTIONS 13) |
| M2 | Sunburst required when more than 16 towers sit around the GPU | **Applied as a constraint** in the Gen-3 projections (§22.5); no change at today's 12 around |
| M3 | Hex endpoint lattice | **Not merged** (optional; 0 % at the current 20 µm best). Embodiment |
| M4 | Oval pins, H-tree manifolds, hot-spot spreading | **Options / embodiments only**; R values not lowered |
| M5 | Gen-3 / Gen-4 projection table | **Done** (§22.5, labelled projection) |
| M6 | Cut-downs | **Done** (§22, §18.2) |
| M7 | Glass TIR design check | **Done** (TIR flag §22; design rule §24c) |
| Text fix | PEAK-CEILING-STUDY row 12 (rectangles win from side-wall cooling, not edge lanes) | **Proposal only. NOT applied** (needs the OK on the wording) |

### 27.3 Things the merge turned up
- The merged shape knob **lowers** some Value / cheapest cells, so the headline uses a per-row best (CORRECTIONS 13). The proper fix, a base-aware shape re-check, is pending.
- The near-miss scan of the Gen-2 ceiling found one tradeoff the 2 % rule drops: **25 Gb/s rate gives +1.0 % TB/s but −1.9 % TB/s per kW**. It stays a fallback (F3).
- Seeds:
  - main job: per-call `[23, crc32(key)]`
  - parallel-env-angles: `SEEDS.md` (20261116 and 1116101; two-seed agreement)
  - parallel-shapes-gen3: seeds 3101 / 3102 / 3201 / 3202 (±0.6 %)

---

## 28. Running hot: hot-tolerant towers (optional-suggested) and a hot loop using only the methods (12:34 AM and 12:47 AM)

**In plain words:**
- **Running the coolant hotter shrinks space radiators and avoids chillers on Earth, but each package then runs slower.**
- **Your methods alone** can't stop the 85 °C memory limit from biting:
  - The best combination of your methods keeps about **6,340 TB/s per package at a 60 °C loop** (vs 15,778 at 30 °C).
  - Efficiency per kW stays about the same (131–144 TB/s per kW).
  - Nothing runs at an 80 °C loop.
- **What would really change the picture** is memory towers and latches that are *rated* hotter (95–105 °C). In the model, +20 K of chip tolerance makes a 55 °C desert loop run at 13,418 TB/s instead of 7,471 (+80 %). It also cuts a space radiator by up to ~66–69 %.
- **That hotter rating is an idea from my analysis, not yours yet.** It is labelled "optional-suggested", and you would need to add your own way of doing it before it could be claimed as yours.

### 28.1 Hot-tolerant (95–105 °C) memory towers and latches: **optional-suggested implementation option (projection, needs lab proof)**

**INVENTORSHIP FLAG FOR COUNSEL:**
- This concept came from project-tooling's radiator analysis (parallel-env-angles §2.3), **not from project**.
- It must **not** be claimed as the conception unless the owner contributes the specific approach (counsel to confirm).
- the 12:47 AM direction (§28.2), to combine the methods for this goal, is recorded separately as the.

**Model** (`sims/hot_tower_screen.py` → `results/hot_tower_screen.json`):
- work-merged fixed-seed ceiling-v4, with the tower / DRAM limit raised from 85 °C to 95 °C (+10 K) or 105 °C (+20 K) (A)
- GPU limit unchanged at 105 °C

| Build | Inlet | 85 °C towers (today) | 95 °C towers | 105 °C towers |
|---|---|---|---|---|
| Gen-1 today | 30 °C | 110.6 | 129.0 | 147.5 |
| Gen-1 today | 45 °C (hot climate / space loop) | 73.7 | 92.2 | 119.8 |
| Gen-1 today | 55 °C (desert dry cooler) | 55.3 | 73.7 | 92.2 |
| Gen-2 ceiling | 30 °C | 14,942.2 | 17,891.3 | 19,415.0 |
| Gen-2 ceiling | 45 °C | 10,469.4 | 13,418.5 | 16,416.8 |
| Gen-2 ceiling | 55 °C | 7,471.1 | 10,469.4 | 13,418.5 |

**Second check:**
- The +10 K tower at 55 °C equals the 85 °C tower at 45 °C (10,469.4 both). The model treats chip tolerance as pure headroom, as expected.
- TB/s per kW stays 144–147 throughout, so the gain is speed per package, not efficiency.

**Radiator** (σT⁴, two-sided, the radiator stack; `results/hot_combo_screen.json` and `hot_tower_screen.json`):

| Loop / panel °C | Plain panel m² per MW | With the radiator methods m² per MW | Cut |
|---|---|---|---|
| 30 | 2,021 | 1,338 | −17 % vs plain 45 °C |
| 45 | 1,607 | 1,064 | −34 % vs plain 45 °C |
| 60 | 1,300 | 861 | −46 % vs plain 45 °C |
| 70 | 1,138 | 754 | −53 % vs plain 45 °C |
| 80 | 1,001 | 664 | −59 % vs plain 45 °C |
| 95 (hot-tolerant towers, §28.1) | — | 552 | −66 % |
| 105 (hot-tolerant towers, §28.1) | — | 491 | −69 % |

**Range:**
- Radiator area cut: **−46 % at 60 °C to −66 % at 95 °C** (−69 % at 105 °C), against the plain 45 °C panel.
- Without the ceramic coat, the latch methods alone give −17 % (store × pointing; corrected from my first label of −19 %, which wrongly included the ceramic ε).

**Earth benefits:**
- Desert (55 °C dry cooler, no chiller and no water): 7,471 → 10,469–13,418 TB/s.
- Tropical: no need to cool below the dew point.
- Fewer sites need chillers.
- Hotter waste heat for reuse (§29).

**Candidate approaches** (all textbook classes; **implementation options**, none proven here):
- wide-bandgap or high-temperature logic for the latch / driver (SiC, GaN; SOI CMOS rated to 175–225 °C exists for automotive / downhole use, A)
- DRAM alternatives that keep data hot: SRAM / MRAM-style hold cells; refresh-rate scaling with the latch holding values so fewer cells are rewritten (ties to the HoldGate)
- phase-stable latch media
- ceramic (AlN / LTCC) packaging and high-temperature solders / sintered silver
- thermally hardened lasers (InP quantum-dot lasers tolerate heat better, A) or keeping lasers on the tray (the tray lasers)
- Ge or InGaAs detectors with dark-current limits checked at 105 °C

**Fallbacks:**
- keep 85 °C towers and use the radiator methods (−34 %)
- 60–80 °C loop with slower packages
- dry-N₂ case + free cooling on Earth

**Lab-proof items 80–82** (to add): DRAM / latch retention at 95–105 °C; laser and detector life at 105 °C; solder and bond fatigue at 105 °C cycling.

### 28.2 Hot loop using ONLY the existing methods (project, 12:47 AM: "full combination my things")

**Inventorship note for counsel:**
- The **problem / goal** (run hot to shrink radiators and avoid chillers) came from project-tooling's analysis.
- The **combination and direction** came from project.
- The **mechanisms** are the existing methods.
- Generic textbook materials are implementation options.

**Model** (`sims/hot_combo_screen.py` → `results/hot_combo_screen.json`):
- work-merged fixed-seed ceiling-v4 (crc32-keyed RNG, deterministic)
- **chip limits unchanged** (DRAM 85 °C, GPU 105 °C)

**Each of the methods alone, and combined:**

| Combo (the methods only; chip limits unchanged) | Gen-1 today 30 / 45 / 60 °C TB/s | Gen-2 ceiling 30 / 45 / 60 / 70 °C TB/s | Gen-2 TB/s per kW at 60 °C |
|---|---|---|---|
| none (square, no the extras) | 101.4 / 73.7 / 46.1 | 13,025.3 / 10,076.2 / 5,750.8 / 2,900.0 | 143.71 |
| the shapes | 110.6 / 73.7 / 46.1 | 14,942.2 / 10,469.4 / 5,996.5 / 2,998.3 | 143.58 |
| ribbed walls | 119.8 / 82.9 / 46.1 | 15,335.4 / 10,666.0 / 6,144.0 / 3,096.6 | 144.28 |
| predictive margin | 101.4 / 73.7 / 46.1 | 13,025.3 / 10,616.8 / 6,094.8 / 3,047.4 | 143.76 |
| tray lasers | 101.4 / 73.7 / 46.1 | 13,025.3 / 9,830.4 / 5,603.3 / 2,801.7 | 129.71 |
| cheapest (rect4 + tray lasers) | 101.4 / 73.7 / 46.1 | 14,106.6 / 9,879.6 / 5,652.5 / 2,850.8 | 130.11 |
| mid (the shapes + predictive + tray) | 110.6 / 82.9 / 46.1 | 15,433.7 / 10,813.4 / 6,144.0 / 3,096.6 | 130.9 |
| best (all: ribbed the shapes + predictive + tray) | 119.8 / 92.2 / 55.3 | 15,777.8 / 11,059.2 / 6,340.6 / 3,194.9 | 131.57 |

**What each method does at a hot loop (honest):**
- **The shapes and ribbed walls** (nature shapes): +3–4 % (shapes) and +6–7 % (ribbed) at 45–70 °C. Ribbed is an upper bound.
- **Latch-activity predictive cooling** (margin −5 points, A): +5–6 % at 45–70 °C.
  - **Caution:** base-v6's power check advised keeping the 15 % tower margin (core droop 3 % at a 50 % activity step), so this is conditional on on-base decoupling.
- **Tray lasers:** move laser heat off the package, but in this model they cost about 2–3 % package TB/s at hot inlets and ~10 % TB/s per kW (the laser power is counted at the wall).
  - Keep them for laser life and reliability, not speed.
- **Best combination:** about +10 % at 45 °C and at 60 °C over no extras; 55.3 TB/s at 60 °C for Gen-1 today, where every other combo gives 46.1.
- **No combination runs at an 80 °C loop** (Gen-1: none above 60 °C). The methods add about 10 % speed at any hot inlet. They don't move the memory limit. That needs §28.1.

**Methods with no model handle here (named, not scored):**
- leaf-vein loops (evenness / clog tolerance)
- ceramic AlN spreader under towers (§16 rugged line)
- sound helpers (piezo −0.13 to −0.15 points of rack power, §20)
- vacuum / radiator (area table above)
- vented case (rack power −1.0 to −1.3 %, §9)
- TwinPath and laser gating (already in every row; removing gating costs +21–29 % link energy, F4)

**Builds:**
- **Best:** all of the methods. 60 °C loop: 6,341 TB/s; space radiator 861 m² per MW.
- **Mid:** the shapes + predictive + tray. 6,144 TB/s.
- **Cheapest:** rect4 + tray. 5,653 TB/s.

**Fallbacks:**
- If ribbed walls fail → mid.
- If the predictive margin is not allowed → shapes only (5,997 at 60 °C).
- If the hot loop is not worth it → 45 °C loop + the radiator methods (−34 %).

**Claim note:** a "method of operating at an elevated coolant temperature using latch-predicted cooling, shaped / ribbed tower walls and remote lasers" is a combination embodiment of the methods. **Flag:** each element is either the existing method or a known class, so its strength rests on the combination (counsel).

---

## 29. "Reverse" mode: run hot on purpose and store or reuse the heat (project, 12:51 AM)

**In plain words:**
- **Running hot to harvest heat doesn't pay for itself in electricity.** Chip-grade heat is too cool: at a 60 °C loop the best heat engine returns about 5–7 % as power, while each package runs about 60 % slower.
- **Where it does help:**
  - selling or reusing the heat (district or greenhouse heating, warming buildings in cold climates)
  - smoothing peaks with a heat store
  - in space, where a hotter loop shrinks the radiator

  So keep the reverse mode as a **heat-reuse and storage embodiment**, not a power source.

**Model:** `sims/reverse_cover_screen.py` → `results/reverse_cover_screen.json`, using the fixed-seed hot-combo results (best combination of the methods).

**Assumptions:**
- recovery at loop + 10 K against 25 °C ambient (A)
- heat engine / ORC at 40–50 % of Carnot (A)
- thermoelectric at 10–20 % of Carnot (A)

| Build | Loop °C | Package TB/s (vs 30 °C) | TB/s per kW, no recovery | Carnot limit | ORC 40–50 % of Carnot: net TB/s per kW | Thermoelectric: net TB/s per kW | Net vs 30 °C without recovery (best ORC) |
|---|---|---|---|---|---|---|---|
| Gen-1|today | 30 | 119.8 (+0 %) | 26.07 | 4.8 % | 26.55–26.68 (1.9–2.4 % recovered) | 26.17–26.3 | +2.3 % |
| Gen-1|today | 45 | 92.2 (-23 %) | 24.31 | 9.1 % | 25.25–25.49 (3.7–4.6 % recovered) | 24.55–24.78 | -2.2 % |
| Gen-1|today | 60 | 55.3 (-54 %) | 20.64 | 13.1 % | 21.78–22.08 (5.2–6.6 % recovered) | 20.91–21.19 | -15.3 % |
| Gen-1|today | 70 | infeasible (memory limit) | — | — | — | — | — |
| Gen-1|today | 80 | infeasible (memory limit) | — | — | — | — | — |
| Gen-2|ceiling | 30 | 15,777.8 (+0 %) | 134.06 | 4.8 % | 136.68–137.35 (1.9–2.4 % recovered) | 134.71–135.36 | +2.5 % |
| Gen-2|ceiling | 45 | 11,059.2 (-30 %) | 132.13 | 9.1 % | 137.14–138.46 (3.7–4.6 % recovered) | 133.35–134.59 | +3.3 % |
| Gen-2|ceiling | 60 | 6,340.6 (-60 %) | 131.57 | 13.1 % | 138.86–140.81 (5.2–6.6 % recovered) | 133.32–135.12 | +5.0 % |
| Gen-2|ceiling | 70 | 3,194.9 (-80 %) | 127.96 | 15.6 % | 136.45–138.75 (6.2–7.8 % recovered) | 129.97–132.06 | +3.5 % |
| Gen-2|ceiling | 80 | infeasible (memory limit) | — | — | — | — | — |

**Honest reading:**
- **Gen-2 ceiling:** TB/s per kW is nearly flat with temperature, so recovery adds +3 to +5 % net per kW at 45–60 °C.
  - But each package delivers 30–60 % less, so the same total speed needs 1.4–2.5× more packages (capital cost).
- **Gen-1 today loses** at any hot loop (−2 to −15 % net).
- **Thermoelectric recovery** is about a quarter of a heat engine's.
- **Verdict:**
  - **Earth:** run at the normal 30–45 °C loop and sell the warm water as heat (heat pumps lift it for district heating).
  - **Space:** run as hot as the memory allows (§28) to shrink the radiator.
  - **Reverse mode for power is an honest loser.** It stays as an embodiment.

**Storage units** (typical textbook properties, A):

| Store medium | Tonnes per MWh | m³ per MWh | Works at | Supply |
|---|---|---|---|---|
| water (ΔT 30 K) | 28.7 | 28.7 | <100 °C | all |
| paraffin wax PCM (latent ~200 kJ/kg, melts 40–70 °C) | 18.0 | 22.5 | 40–70 °C | US / allies / global |
| salt hydrate PCM (~150–250 kJ/kg, 30–90 °C) | 18.0 | 12.0 | 30–90 °C | US / allies / global |
| sand (cp ~0.8, ΔT 30 K) | 150.0 | 93.8 | any | everywhere |
| basalt / volcanic rock (cp ~0.84, ΔT 30 K) | 142.9 | 49.3 | any | US (Pacific NW, HI) / allies / global |
| molten nitrate salt | — | — | freezes ~220 °C: does NOT work with ≤105 °C chip loops | — |

**Second check:** water at 4.18 kJ/kg·K × 30 K = 125 kJ/kg → 3.6 GJ / 125 kJ = 28.7 t per MWh ✓.

**Reading:**
- **Salt-hydrate or wax PCM is the most compact** for a 40–90 °C loop.
- **Sand and basalt are cheapest and plentiful** (volcanic rock in the US Pacific Northwest and Hawaii) but 5–8× heavier.
- **Molten salt does not work** with chip loops: it freezes near 220 °C.
- **Latch link:** the latch-predicted heat store (the radiator stack's PCM pre-charge) uses the same media on Earth to shave peaks (parallel P4).

**Claim note:** "latch-predicted charging of a thermal store from the chip coolant, with heat export" is a dependent embodiment under the latch-activity control (B7 / E1(ii)). Heat reuse and PCM stores are prior art by themselves.

---

## 30. Covers and blankets: foil, space blankets, powders, volcanic, gases, water, solar (project, 12:51 AM)

**In plain words:**
- **Never put an insulating cover on anything that must shed chip heat.** In the model every 1 K hotter costs about **-1.99 % speed** (Gen-2 ceiling, best combination, 30 → 45 °C).
- **Covers help in three places:**
  - wrapping heat stores so they keep their heat
  - steering a radiator's colour and emissivity (white ceramic or black faces out, foil and blankets on the back and sun side)
  - keeping space hardware and stores warm in eclipse or arctic cold
- **Cheap volcanic powders** (perlite, pumice, ash) and **mineral wool** do the store job nearly as well as aerogel, for far less.

| Cover / blanket material | k W/m·K (typical, A) | Emissivity (A) | Where it HELPS | Where it HURTS |
|---|---|---|---|---|
| MLI space blanket (vacuum) | ~0.0001 effective | 0.03 outer | space: sunshield for radiator backs, battery / storage blankets | hurts if wrapped on chips or radiator faces |
| aluminium foil (low-ε) | — | 0.03–0.05 | Earth: wrap hot storage tanks (cuts radiant loss); space: back of panels | hurts on any surface meant to shed heat |
| black coating / paint | — | 0.90–0.95 | radiator faces (raise ε); solar absorber for heating mode in arctic start-up | hurts in sun-facing spots in the desert (absorbs sun) |
| white ceramic coat (Z-93 / AZ-93 type) | — | 0.90–0.92 IR, low solar α | space radiator (the ceramic coat); desert roof / enclosure skin | none found |
| mineral wool / fibreglass | 0.035–0.045 | — | storage tank insulation (Earth) | on chips: traps heat |
| perlite / volcanic ash / pumice powder | 0.04–0.06 | — | cheap loose-fill insulation for sand / rock / water stores; plentiful (US: NM, OR) | on chips: traps heat |
| basalt fibre / basalt powder | 0.03–0.04 (fibre) | — | high-temperature store insulation; fire-safe | on chips: traps heat |
| silica aerogel blanket | 0.013–0.02 | — | thin insulation where space is short (pods, space) | cost; on chips: traps heat |
| organic: cork / wool / cellulose / straw | 0.04–0.05 | — | low-cost store insulation (Earth, dry) | fire / moisture risk near electronics |
| still air / dry N₂ / argon gap | 0.026 / 0.026 / 0.018 | — | the dry-N₂ case; double-wall store | none (already used) |
| vacuum gap (Dewar) | ~0 | — | space; best Earth store insulation (vacuum panels) | walls must carry 101 kN/m² on Earth |
| water jacket | 0.6 (but it carries heat away) | — | heat CAPTURE around the case (reverse mode feed) | raises nothing; it is a coolant, not a cover |
| solar-assisted (collector + store) | — | — | arctic / space: add heat to stores; desert: no | adds heat you then must reject in hot sites |
| combos (MLI + Al foil + perlite, etc.) | layered | — | storage tanks and space hardware | same rule: never on surfaces that must shed chip heat |

**Store heat leak** (cube tank; outside h 10 W/m²K; typical k, A):

| Store insulation (1 MWh water tank, 60 °C in, 20 °C out) | Heat leak W | Loss per day |
|---|---|---|
| bare (h~10 W/m2K) | 22,497 | 54.0 % |
| 10 cm mineral wool | 865 | 2.1 % |
| 10 cm perlite | 1,071 | 2.6 % |
| 2 cm aerogel | 1,570 | 3.8 % |

**Second check:** 10 cm mineral wool gives U = 1/(0.1 + 0.1/0.04) = 0.38 W/m²K. On 56.2 m² with ΔT 40 K that is 865 W, about 2 % of 1 MWh per day ✓.

**By environment:**

| Environment | Use covers for | Avoid |
|---|---|---|
| Space | MLI on the backs of radiators, stores and electronics boxes; white ceramic / black faces on radiators; latch-switched ε or louvres (§21) | Any blanket on radiator faces or towers |
| Hot desert | White ceramic skins on enclosures and roofs (low solar gain); insulated stores | Black or insulating covers on hardware in the sun |
| Tropical | Sealed dry-N₂ case; insulated stores | Covers that trap moisture |
| Temperate | Insulated heat-reuse stores | — |
| Arctic | Insulate enclosures for cold start; solar-assisted store warming; heat reuse | Over-insulating running racks |
| Underwater / underground | Not needed (the sink is the cover's opposite) | Fouling-prone wraps |

**Sourcing:**
- Perlite, pumice and basalt: US (NM, OR, HI), allies and global.
- Aluminium foil and mineral wool: everywhere.
- Aerogel: US makers exist (A).
- MLI: US space suppliers.

**Claim note:** covers are known by themselves. Only "latch-signal-switched emissivity / louvres" (parallel P4) and "store insulated and charged on latch prediction" tie to the methods. Everything else goes in range language only (parallel P11).

---

## 31. Every previously skipped option, now included as a variant or embodiment (project, 12:51 AM: "I choose them all")

**In plain words:** every option we ever skipped, marked "not tested" or left "partial" is now listed as one of your versions. Each row says where it fits (place / climate), where it can be made (US-only / allies / global), what it does to cost and build speed, who would buy it, and the geopolitics.
- Options that lose are kept anyway as **embodiments with an honest note**, so they can sit in the patent and catch a competitor's workaround.
- Numbers come from the fixed-seed models where a model exists. Otherwise the row says "not modelled".

**Sources swept:**
- `OPTIONS-COVERAGE-CHECKLIST.md`: all NT and "NT → missed" rows, plus §12 "still not covered"
- `MISSED-ITEMS-AUDIT.md`: all PARTIAL / NOT DONE design items
- `prism-concept/base-v6/BASE-v6.md`: the non-preferred choices
- `CONCEPT-PRISM-OPTICAL-STACK.md` FIG. 4 and §10–§19 alternates
- this report's §17 / §25

**Key to the table:**
- **Place:** S space, D desert, Tr tropical, Te temperate, Ar arctic, UW underwater, UG underground, All
- **Make:** US = US-only possible; Al = needs allies; Gl = global commodity

### 31.1 Optical core alternates
| # | Option | Source | Result (fixed seeds) | Place | Make | Cost / build speed | Buyer angle | Geopolitics | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **LED / incoherent base source** (D03 / D28) | MISSED D03 / D28; §17.2 | Gen-1 today 82.9 TB/s (−18 %) at 8 colours / 5 %; Gen-2 near 960 (−85 %) | All; best for small edge / consumer parts | US (microLED makers), Al, Gl | Cheaper emitters; same packaging speed | Low-cost edge, consumer, "no laser" safety | Low (GaN LEDs need Ga: import risk) | Embodiment; **also blocks the competitor microLED workaround** (checklist) |
| 2 | **Prism in the layer** (D10) | §17.3 | Gen-2 ceiling 13,860.9 (−3.4 %) | All | US / Al | Simplest stack (no shaft) | Mid-range | — | Embodiment |
| 3 | **Prism in the shaft only** | §17.3 | +1.0 to +3.8 % **only if** columns fit (they don't per concept §17.8) | All | US / Al | — | — | — | Embodiment, unproven fit |
| 4 | **Prism at the edge only** | §17.3 | −1.4 % | Hot sites (edges sit next to coolant) | US / Al | Easier inspection | Rugged | — | Embodiment |
| 5 | **Hybrid shaft→edge** (preferred) | concept §17 | 14,352.4 reference (RNG-fixed) | All | — | — | — | — | Preferred |
| 6 | **Many parallel channels vs one fast serialized beam** (FIG. 4 throughput options) | concept §9 / FIG. 4 | Model uses parallel lanes at 18–32 Gb/s; fully serialized single beam not modelled (limited by latch speed, F3: 25 Gb/s +1.1 %) | All | US / Al | Serial: fewer optics, harder timing | Serial for small parts | — | Both kept |
| 7 | **0/1 gap closed by the flip** vs **by bounces on the short path** (FIG. 4 gap options) | concept §10 | Skew 19.4 ps = 0.349 UI (both) | All | — | Flip: logic; bounce: optics | — | — | Both kept (claims A2, A3) |
| 8 | **Latch cell structures:** optical latch / photonic SRAM / photoswitchable material / phase-change cell | IDEA log engineering notes | Not modelled (the model uses an electronic hold-until-changed latch at the detector) | Phase-change: S / Ar (holds without power); photoswitchable: lab only | PCM (GST) US / Al; photonic SRAM US | PCM slow writes (A) | Non-volatile option for space | — | Embodiments named in the spec; claim the "hold until changed" use, not a cell circuit (IDEA log advice) |
| 9 | **More latches per path** (project, 12:51 AM) | new | Not modelled directly. Two latches per lane (both ends) cost −21 % at Gen-2 Best T4 (14,754.3 → 11,643.1), because each latch adds ~0.005 pJ/b to the endpoint layer at its 1.0 W/mm² limit. **More latches at the endpoint would cost at least as much**; extra latches *inside the tower* (re-timing for tall Gen-3 stacks) avoid the endpoint limit (A) | S / military (redundancy); Gen-3 tall towers | US | Small area | Rugged / space: stuck-lane read-back, spares | — | Embodiment: "one or more latches per path; at the receiver, the transmitter and / or inside the tower" |
| 10 | **Two-way / bidirectional latch** (both ends of each lane; read-back) | base-v6 choice 3b; project 12:51 AM | 11,643.1 (−21 %) at Gen-2 Best T4; up to −23 % on other cells | M line, S | US | Same build | Military / space: stuck-lane detection + spare remap (BASE-v6 rugged line) | — | Embodiment; preferred for the rugged line |
| 10b | **Bidirectional lanes** (one lane carries both directions, time-shared) | new reading of "two way" | **Not modelled**: the model treats lanes as one-way | All | US | Fewer lanes for mixed read / write (A) | — | — | Embodiment; needs a model pass |
| 11 | **TwinPath in lanes only / tiles only / none** | base-v6 choice 2 | lane 11,643.1 (−21 %); tile 7,594.0 (−49 %); none 7,817 (−47 %) | All | — | — | Retrofit / licensing tiers | — | Embodiments (F2) |
| 12 | **Latch at the receiving end only** (no hub) | base-v6 | 14,754.3 (equal to the hub) | All | US | Simpler | Cheapest tier | — | Kept (cheapest tier) |

### 31.2 Base, board, package and builds
| # | Option | Source | Result | Place | Make | Cost / speed | Buyer | Geopolitics | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| 13 | **16-site max build** (D46) | §17.1 | 14,311.6 derated, 96.88 kW, 13.9× | Sites with spare power | as tier | More towers | "Most per package" | — | Listed separately |
| 14 | **12-site rack-best build** (D46) | §17.1 | 14,827.7 derated, 83.54 kW, **16.8×** | All | as tier | — | "Most per rack / kW" | — | Listed separately; preferred |
| 15 | **c / m / p × best / mid / cheapest** (D35) | §18 | Spread table §18.1 (36 rows) | All | §18.4 | 18 / 21 / 30 months | Per buyer | §18.4 | Done |
| 16 | **Copper to absorb, store and relay heat between towers** (D25) | MISSED D25 | Spreader sims (§23.17 concept). Tower-to-tower relay not modelled as a network | Hot sites, bursty loads | US (Cu) | Cheap | — | Cu: low risk | Embodiment; G7 claim gap |
| 17 | **Big silicon base (B1)** | project 6:18 PM (claim breadth) | 9,727.4 (−34 %); yield 13 % (A) | — | Al (TSMC) | Costly | — | Taiwan | Claim breadth only |
| 18 | **Bridge base B0opt** | base-v6 | 9,162.1 at 12 sites; 11.5× | All | US (Intel EMIB) | Cheapest, 2028-05 | Cost-cap | US-capable | Cost-cap tier |
| 19 | **Glass-ceramic / photo-structurable glass core** | checklist NT | Between glass and LTCC (reasoned) | S / M | US (Corning, A) | — | — | — | Claim wording "glass, glass-ceramic or ceramic core" |
| 20 | **Panel-level vs wafer-level** | checklist NT | Inside the glass cost multiplier | — | US (Absolics GA) / Al | Panel: cheaper at volume | — | — | Process embodiment (§26) |
| 21 | **Metal-core (IMS) substrate** | checklist NT | Can't carry µm wiring or optics | Laser / board only | Gl | Cheap | — | — | Board / laser embodiment only |
| 22 | **Glass-core boards / Megtron laminates** | checklist NT | ≤1 % (inside the I²R term) | All | Al (Japan) / US glass | — | — | Japan laminates | Embodiment |
| 23 | **Ceramic inserts in the board under the GPU** | checklist "NT → missed" | Not modelled | Rugged / hot | US (CoorsTek) / Al | — | Rugged | — | Embodiment |
| 24 | **Wafer-scale integration** (towers on a wafer-scale engine) | checklist NT | New product class; not modelled | Data centre | Al (TSMC) | — | Wafer-scale buyers (licensing) | Taiwan | Embodiment / licensing field |
| 25 | **3-D logic-on-logic / backside power** | checklist NT | Changes GPU watts only; not the method | All | Al | — | — | — | Compatible-with embodiment |
| 26 | **Sintered silver; Cu-Mo / Cu-W composites** | checklist NT | Same class as tested AuSn / AlSiC | Rugged | US / Al | — | — | Mo / W: China share (A) | Range language |
| 27 | **GaN vs SiC power stages** | checklist NT | GaN needs imported Ga; SiC US-made | All | SiC US | — | US-only line | Ga export controls | SiC for US-only; GaN for allies / global |
| 28 | **Polymer waveguides** | checklist "NT → missed" | Not modelled (~0.05–0.1 dB/cm, A) | Ceramic-base builds | US / Al | Cheap | — | — | Embodiment (light on an opaque base) |
| 29 | **TEC temperature hold for lasers / latches** (latch-signal pre-cool) | checklist "NT → missed" | Not modelled | D / S / hot loops (§28) | US (AlN TEC base) | Adds power | Rugged | — | Embodiment, tied to the latch signal |

### 31.3 Cooling alternates (checklist NT)
| # | Option | Result | Place | Make | Notes | Verdict |
|---|---|---|---|---|---|---|
| 30 | Single-phase immersion (dielectric) | Lower h than cold plates above 1 W/mm² (reasoned) | Te / Ar, edge sites | US / Gl | Easy retrofit for low-power tiers | Embodiment (T1 / T2 tiers) |
| 31 | Two-phase immersion (HFO / fluoroketone) | Not modelled | — | Al | PFAS phase-out; fluid supply risk; **conflicts with claim C6 (non-fluorinated)** | Embodiment with a PFAS note |
| 32 | Liquid-metal loops | Not modelled | S (no gravity sensitivity, A) | US (Ga alloys need Ga: import) | Niche; Ga risk | Embodiment |
| 33 | Rear-door heat exchanger | Room level, not the method | Te retrofit | Gl | Sells into existing halls | Compatible-with embodiment |

### 31.4 Still-not-covered technologies (checklist §12)
Quantum-dot lasers on Si, plasmonic modulators, cryogenic optics, optical computing in the tower, photonic wire bonds and 2-D-material spreaders (hBN):
- **None was modelled.** None looked likely to gain ≥1 % by 2030.
- **Each goes into claim-range language.**
- QD lasers also appear in §28.1 as heat-tolerant lasers.
- Cryogenic optics fit space or quantum buyers only.

### 31.5 Process items from MISSED-ITEMS-AUDIT that are not design options
These are tracked, not variants:
- D31: concept PDF rebuild waits for the OK
- D42: final recheck
- D51: all-US option (now §18.4)
- TFLN claim wording (G-list)
- PEAK-CEILING wording

**Marketing and buyer map:**

| Buyer | Lines |
|---|---|
| Hyperscale | Best-in-slot 12-site, global / allies |
| Government / defence | US-only secret line, rugged M with two-way latches |
| Space | Hot loop + latch radiator + non-volatile PCM latch option |
| Edge / consumer | LED-source, single-phase immersion, cut-downs |
| Licensing | TwinPath / latch IP into wafer-scale, CPO and HBM makers |

**Geopolitics, in short:**
- Ga, Ge and rare earths push toward SiC and the abundant variants.
- Taiwan concentration pushes toward Intel EMIB and Amkor AZ (§26).
- PFAS rules push away from two-phase fluorinated fluids.

---

## 32. Bulletproof audit (also saved as `BULLETPROOF-AUDIT.md`)


**Updated 17 Nov 2026,:** coverage rows 55–61 (tonight's approaches), the trade-secret file, and the G13 inventorship split are in the standalone `BULLETPROOF-AUDIT.md` and in report §34. The copy of the matrix below was frozen at the 1:10 AM audit; use the standalone file plus §34 as the current coverage list (61 rows).


**What this is:** project asked at 12:29 AM, 17 Nov 2026: "…"
- **Written:** 17 Nov 2026, about 12:45 AM–.
- **Not legal advice.** Nothing was filed, sent or published.
- the ideas are the. project-tooling additions are implementation options. Inventorship is for counsel.

### 32.0 What this means for you
- **Nothing is filed yet.** In the US, the first person to file wins. No sim, check or audit protects an idea until a patent application that describes it is filed. **The single biggest step toward "bulletproof" is getting counsel to file soon**, with everything below in the spec.
- **No claim can be made truly "untouchable".** Examiners, prior art and courts decide what holds. What we *can* do is close gaps: describe every idea and range, back each range with numbers, and keep fallbacks as claim alternates. That is what this audit checks.
- **Coverage:** every idea you raised from 12 Nov to now is mapped below to a sim result and a planned claim or embodiment. There are **17 claim-wording gaps** (G1–G16 plus G5b, §3). They are easy to close, but only counsel should change claim wording. Example: your 2,000-bit width sits below claim D1's 2,048-bit floor.
- **Math and physics:** 35 independent second checks. 27 pass and 3 are order-of-magnitude reports. The 5 that "fail" are real design limits, not math errors:
  - 3 cases: glass prism faces get no TIR next to coolant or underfill
  - 1 case: LN faces fail with underfill at 1.6
  - 1 case: the T4 package is bigger than Intel's announced EMIB-T maximum

  One more note: two beam sizes in the parallel job need one stated value per interface.

---

### 32.1 Coverage matrix: every idea → sim result → planned claim / embodiment

**Sources searched:**
- the decisions log `../IDEA-PRISM-OPTICAL-STACK.md` (12 Nov – 17 Nov)
- `improve-list/project-DECISIONS.md`
- `prism-concept/CONCEPT-PRISM-OPTICAL-STACK.md`
- `lawyer-package/v3/01-CLAIMS-v3.md`
- this report
- `parallel-env-angles` and `parallel-shapes-gen3`

**Gap column:**
- "none" = in the spec plan and a claim or embodiment.
- "G#" = a claim-wording item in §3.

**Owner key:**
- **J** = the conception or direction.
- **A** = optional implementation option.
- **J+A** = the direction, project-tooling's specifics.

#### 32.1a Core optical memory (12–13 Nov)
| # | When (PT) | Idea | Owner | Sim / check result | Planned claim / embodiment | Gap |
|---|---|---|---|---|---|---|
| 1 | 12 Nov | Light replaces stack wires; angled prisms per layer; no fibre in the stack; LED preferred | J | ceiling-v4 / gpu-v5 / base-v6; LED −18 % / −85 % (§17) | D1 (tower), A4 (prism); LED as a source alternate (microLED alone is prior art) | G3 (LED wording) |
| 2 | 12 Nov 6:30 | Default / unfocused light = 0, focused = 1 | J | superseded by the 6:47 path split; not simulated | Spec alternate only (two-level intensity is old: Lightmatter US11367711B2) | G4 |
| 3 | 6:30–6:31 | Side / top latching storage that holds until changed | J | latch sims (base-v6 latch placements; F3 / F5) | B1, D1 top storage | none |
| 4 | 6:39 | Source at the base shining up; latch on the top layers | J | tower model | D1 | none |
| 5 | 6:47 | One laser, split on entry: one path for 0s, one for 1s; best materials | J | TwinPath (F2: lane −21 %, tile −49 %, none −47 %) | A1, A4–A6 | G1 (glass / LN faces) |
| 6 | 6:53 / 7:12 | Bounce more for delay; or bounces on the shorter path | J | skew 19.4 ps = 0.349 UI (§2 check 2) | A2, A8 | none |
| 7 | 7:10 | Flip 0 / 1; parallel channels vs one fast beam | J | flip in the link model | A3; D4 / A9 | none |
| 8 | 7:27 | Top storage as the deskew buffer | J | link model | A1 (common clock), B1 | none |
| 9 | 7:29 | Best of best + top-secret versions; "no moving parts" (LN) | J | tiers; LN index limit (§24) | Spec; A5 (TFLN) | G1 |
| 10 | 7:41 | Colour per layer | J | 64 colours; 32-colour fallback F7 (−66 %) | D3 / D4 (combination only; Samsung US9449653B2) | G5 (33–128 range excludes 32) |
| 11 | 7:48 | 3,000-bit base | J | 3.00 TB/s at 8 Gb/s (§2 check 1) | D2 3,000–24,000 | none |
| 12 | 8:07 / 8:10 | Shaft for the lower third, then edges; faster laser on short / common paths, fewer side-by-side | J | hybrid route (Section 17) | D5; **no dependent for the faster short-path laser** | G6 |
| 13 | 8:19 | Five widths 2,000–3,000 + advanced tiers | J | family tables | D1 2,048–65,536 | **G2 (2,000 below the floor)** |
| 14 | 8:52 / 8:57 | Keep speed, less cooling, easier, unique | J (+A specifics) | Section 19 / 23 | Spec | none |
| 15 | 9:10 | Fibre only to the stack base | J | base-v6 light options | E4 | none |
| 16 | 9:16 / 9:28 | Bits as high as possible; on or near the GPU | J | ceiling-v4 | D1 upper range; E1 placements | none |
| 17 | 9:43 | Three placements: separate stack, on-GPU, beside-GPU | J | gpu-v5 | E1 (beside / on top / both); standalone = D1 | none |
| 18 | 9:52–9:56 | Military as a separate filing (4 versions) | J | M column | 07-MILITARY-OUTLINE-v3 | counsel (export / secrecy) |
| 19 | 10:43–10:45 | Get to 8, bring heat down; methods 1 and 3 | J | Section 23 thermal family | C group | none |
| 20 | 11:23 | More copper / thickness, relay heat to other towers, change the base | J | base-v6; spreader sims | C3 / C5; spec | G7 (tower-to-tower heat relay not claimed) |
| 21 | 11:36–11:51 | Keep all versions; widths high; tier order C<M<P | J | tiers | spec-only | none |
| 22 | 13 Nov 12:16 | Pulsed / change-only laser with the top latch | J | gated vs ungated link (F4: +21–29 % energy if ungated) | B1, B3, B6 | none |

#### 32.1b Base, package, rack (16 Nov)
| # | When | Idea | Owner | Sim / check result | Planned claim / embodiment | Gap |
|---|---|---|---|---|---|---|
| 23 | 4:17 | Base designed with the methods, pushed to the ceiling | J | base-v6 (27 variants; B0opt / B1 / B2 / C_AlN / LTCC) | **not in v3 claims** | **G8** |
| 24 | 4:21 | All four: base, board, tray, rack | J | rack builds, system check | E1 / E2 partly; rack latch-signal control not claimed | G8 |
| 25 | 5:11 | Rugged / vehicle / ship / air / unmanned; satellite; consumer; reactor split | J | M column; space (§21) | outline; separate filings | counsel |
| 26 | 5:28 | Base all three (glass preferred); paths in every lane + endpoint tiles; latch three placements; light three; links both; rack signal three levels | J | base-v6 variants; spread table | **TwinPath-in-base, latch placements, rack signal levels: not in v3** | G8 |
| 27 | 5:41 / 5:42 | Light must not interfere with itself; make everything work | J | interference_v6; system_check_v6 | spec | none |
| 28 | 6:13 / 6:18 | Best-in-slot + cheapest / fastest; 16- and 12-site builds | J | §17 / §18 (12-site 16.8×; 16-site 13.9×) | spec + dependents | G9 (site counts / endpoint pitch) |
| 29 | 6:46 | Both latch versions in cheapest; three pricing models | J | tiers | spec / licensing memo | none |
| 30 | 7:09 | Reinvent-vs-improve marking; CPU | J | §6 CPU sim; F18 | **no CPU claim group** | G10 |
| 31 | 8:49 | Vented cooling case | J | §9 (rack −1.00 to −1.33 %) | embodiment drafted §9; not in claims | G8 |
| 32 | 9:28 | Ceramics (heat-shield type) | J | §16 (AlN / LTCC rugged; loses as main base) | embodiment; co-fired carrier (§26) | G8 |
| 33 | 9:35–9:48 | Tier rebuild, spread, missed items, LED, prism locations | J | §17 / §18 | spec | none |

#### 32.1c Environment, physics and process ideas (16–17 Nov)
| # | When | Idea | Owner | Sim / check result | Planned claim / embodiment | Gap |
|---|---|---|---|---|---|---|
| 34 | 10:40 / 10:42 | Sound / frequency / vibration everywhere | J | §20 (piezo −0.13 to −0.15 points; aligner) | parallel claims 1, 2, 3 | G8 |
| 35 | 10:43 | Vacuum | J | §21 (space only; keeps glass TIR) | parallel claim 11 (range language) | G8 |
| 36 | 10:44 | Radiator with the methods | J | §21 (1,605 → 1,064 m²; latch alone −17 %) | parallel claim 4 | G8 |
| 37 | 10:55 | Optimise per place / climate | J | §23 (sea +30 %; desert −50 %; per-kW ±3 %) | parallel claim 6 | G8 |
| 38 | 11:08 | Angles | J | §24 (Si / mirror faces; tolerance MC; LN limit) | parallel claim 7 | **G1** |
| 39 | 11:31 | Fallbacks if a demo fails | J | §25 F1–F20 | claim alternates per row | G11 (fallbacks need spec support) |
| 40 | 11:50 | Sourcing / abundant / cost-cap variants | J | §18.4 | spec embodiments | none |
| 41 | 11:51 | Improve logic | J | CORRECTIONS rows 6–15 | — | none |
| 42 | 12:10 | Egg / shells / nature / golden ratio | J | §24b (ribbed upper bound; leaf-vein; golden ratio ties or loses) | parallel claims 8, 9, 10, 11 | G8 |
| 43 | 12:14 | Manufacturing / packaging / factories with the methods | J | §26 (latch-BIST: yield 60–68 → 66–78 %; −8.5 to −12.4 % cost) | method-of-manufacture embodiments (a)–(e) | **G12** |
| 44 | 12:29 | Bulletproof audit | J | this file | — | — |
| 45 | 12:34 | Adopt the parallel results; include the "strong invention" | J (direction) | §24c; §28 | see #46 | — |
| 46 | (analysis) | Hot-tolerant (95–105 °C) towers and latches | **A** (optional-suggested) | §28: radiator −46 to −69 %; desert speed +80 % at +20 K (projection) | **not the conception unless the owner contributes an approach** | **G13** |
| 47 | 12:47 | full combination the methods to run a hot loop | J (combination / direction); goal from A | §28.2: best combo +10 % at hot inlets; nothing runs at 80 °C; predictive margin conditional (droop) | method-combination embodiment | **G13** |

| 52 | 12:51 | Reverse mode: run hot and feed heat stores / recovery | J | §29: Gen-2 ceiling net +3 to +5 % per kW with ORC at 45–60 °C, but −30 to −60 % per package; Gen-1 loses; molten salt fails | Dependent: latch-predicted store charging + heat export (B7 / E1(ii)) | G15 |
| 53 | 12:51 | Covers / blankets (foil, MLI, powders, volcanic, gases, water, solar, combos) | J | §30: help on stores, radiator backs / faces, space; hurt on chips (−1.99 % per K) | Range language (P11) + latch-switched ε (P4) | G15 |
| 54 | 12:51 | All skipped options chosen (more latches, two-way latch, etc.) | J | §31 (33 rows + groups); two latches per lane −21 %; LED −18 / −85 %; prism locations −3.4 to +3.8 % | Embodiments in the spec; dependents where the | G16 |

#### 32.1d Tower shapes and Gen-3/4 (parallel-shapes-gen3; logged earlier as the shapes work)
| # | Idea | Sim / check result | Planned claim / embodiment | Gap |
|---|---|---|---|---|
| 48 | Tower footprint shapes (rect4 / rect8 / hollow core) | Gen-1 rect4 +9.1 %; Gen-2 ceiling hollow c30 +4.1 %; all from side-wall cooling | D6 covers only 1:1–4:1 rectangles | **G5b** (rect8 / hollow outside D6) |
| 49 | Sunburst arrangement (>16 towers) | first ring T3 24–32, T4 32–48 | spec | G14 (E3 4–24 towers) |
| 50 | Gen-3 / Gen-4 | projection 26–44× VR | spec (projection; enablement risk) | G14 |
| 51 | Cut-downs (edge, workstation, 2-tower, laptop) | 25–163 TB/s; laptop doesn't fit | spec | G2 |

#### 32.1e The 11 parallel-env-angles claim suggestions (§6 of their report) and where they land
| # | Suggestion | project idea it rests on | Evidence | Status |
|---|---|---|---|---|
| P1 | Latch-signal-driven piezo valve / synthetic jet / ultrasonic transducer | sound 10:40 + latch | §20 | Draft; distinguish from US 2020/0049388 by the signal source |
| P2 | Latch-error-steered alignment (piezo / MEMS) | sound + latch | 0.88 µm / 0.5 dB check (§2 #27) | Draft; lab item 77 |
| P3 | Vibration health check vs the latch-predicted actuator command | sound | §20 | Draft; health monitoring is prior art in general |
| P4 | Latch-driven radiator (PCM pre-charge, ε / louvre / deploy switching); ceramic high-ε dependent | radiator 10:44 + ceramics 9:28 | −34 % (−17 % without ceramic) | Draft; lab items 71, 76 |
| P5 | Hot-tolerant towers 95–105 °C | **optional-suggested goal**; project later directed specific mechanisms (§34) | §28 projection; §34 does not enable a DRAM cell rating | **File only with a real means; inventorship split (G13): goal = A, mechanisms = J** |
| P6 | Environment-set operating point (inlet from the site's sink) + latch heat routing | places 10:55 | §23 | Draft |
| P7 | Turning-element design rule (critical angle + half-angle + tolerance; n ≥ 1.9 or mirror; 1–3 reflections; 40–80°) | angles 11:08 | §2 checks 12–23 | Draft; **fixes G1** |
| P8 | Ribbed / scalloped / turbinate walls (+ nautilus septum) with latch-steered flow | nature 12:10 | upper bound | Draft; lab item 73 |
| P9 | Leaf-vein network with cross-loops + latch-predicted rerouting; Murray dependent | nature 12:10 | Poiseuille | Draft; lab item 79 |
| P10 | Elongated pins 1.5–4, attack 0–30°, 2.5–3 preferred (golden² as one value) | nature / angles | 2-D LBM +26–39 % | Draft; needs CFD (lab item 78) |
| P11 | Range language: air / dry gas / vacuum paths; gas / aerogel / vacuum breaks; sphere / ovoid / cylinder enclosures; diatom / star inserts; fish-scale louvres | vacuum / nature | §21 / §24b | Draft |

**Result:** no idea is unmapped (54 rows + 11 parallel suggestions). Every idea has a sim result or a written reason why it can't be simulated (#2 superseded; #46 projection). Gaps are claim-wording only, and they are listed next.

---

### 32.2 Independent second checks (math, physics, units, sizes)

**Updated 17 Nov, 2:53 AM:** the 8 checks that do not pass (5 fails + 3 info) were recomputed independently. None is a math error; no model number was changed. Fallbacks for T4-vs-EMIB-T and the 47° LN face are confirmed. Write-up: `results/physics_recheck_8.md`. Claim-wording gaps remain flagged, not edited.
`sims/bulletproof_checks.py` → `results/bulletproof_checks.md / .json`. Every check uses a different method from the model that produced the number.
- **"info"** = no pass/fail limit, but the order of magnitude is reported.
- **"no"** = a real design limit, now written into the design rules.

| # | Check | Second method | Result | Compared with | Pass | Note |
|---|---|---|---|---|---|---|
| 1 | 3,000-bit base at 8 Gb/s | bits×rate/8 | 3.00 TB/s | decisions log 7:48 PM: ~3 TB/s | yes |  |
| 2 | Path skew 19.4 ps at 18 Gb/s | skew/UI | 0.349 UI | claim A8: ≤0.35 UI | yes |  |
| 3 | VR NVL72 TB/s per kW | 1,400 TB/s / 227 kW | 6.167 | model 6.17 | yes | inputs are NVIDIA yardstick figures cited in rack_v4.py |
| 4 | 12-site rack ×VR | 103.8/6.167 | 16.8× | report 16.8× | yes |  |
| 5 | Energy per bit, Gen-2 Best T4 | pkg W / (TB/s×8) | total 0.671 pJ/b; minus GPU and base laser 0.620 pJ/b | ceiling knob E 0.569 pJ/b + link energy | yes | power and bandwidth consistent within ~10 %; no free energy |
| 6 | Tower heat flux (footprint basis) | (pkg−GPU)/24 / 172.9 mm² | 3.36 kW/tower; 1.94 kW/cm² | lab embedded two-phase / microfluidic cooling demos reach ~1–1.7 kW/cm² (Van Erp et al., Nature 2020: 1.7 kW/cm²) | info | Ceiling is at the edge of published lab cooling; heat leaves via side walls + core (larger wetted area), so not impossible, but this is the top physics risk (lab item 63) |
| 7 | Coolant flow per Gen-2 Best package (wall 111.4 kW) | Q=m·cp·ΔT water, ΔT 10 K | 2.66 kg/s ≈ 160 L/min | rack-scale CDU flows | info | Large per package; consistent with a rack-module class part, not a socketed chip |
| 8 | T4 package area fit | GPU 3,200 + 24×172.9 mm² towers | 7,350 of 27,000 mm² (27 %) | must be <100 % with room for base tiles/routing | yes |  |
| 9 | T4 package vs Intel EMIB-T max (120×180 mm) | area compare | T4 150×180 = 27,000 mm² vs 21,600 mm² | EMIB-T announced max | **no** | T4 does NOT fit today's EMIB-T max; US-only contract path needs glass panel / larger substrate, or T3 size (120×150 fits) |
| 10 | Towers around GPU (T4) | sunburst 4:1 first ring 36 (parallel-shapes-gen3 G1) | 24 used | ≤36 | yes |  |
| 11 | Endpoint flux | model output | 0.89 W/mm² | EP_FLUX_MAX 1.0 | yes |  |
| 12 | TIR glass vs air/vacuum | Snell critical angle | 43.6° | 45–47° face | yes | marginal: <3° left for beam half-angle + tolerance |
| 13 | TIR glass vs water | Snell critical angle | 66.5° | 45–47° face | **no** |  |
| 14 | TIR glass vs underfill 1.5 | Snell critical angle | 90.0° | 45–47° face | **no** |  |
| 15 | TIR glass vs underfill 1.6 | Snell critical angle | 90.0° | 45–47° face | **no** |  |
| 16 | TIR LN (ne≈2.14 @1.3 µm, A) vs air/vacuum | Snell critical angle | 27.9° | 45–47° face | yes |  |
| 17 | TIR LN (ne≈2.14 @1.3 µm, A) vs water | Snell critical angle | 38.4° | 45–47° face | yes |  |
| 18 | TIR LN (ne≈2.14 @1.3 µm, A) vs underfill 1.5 | Snell critical angle | 44.5° | 45–47° face | yes | marginal: <3° left for beam half-angle + tolerance |
| 19 | TIR LN (ne≈2.14 @1.3 µm, A) vs underfill 1.6 | Snell critical angle | 48.4° | 45–47° face | **no** |  |
| 20 | TIR Si vs air/vacuum | Snell critical angle | 16.6° | 45–47° face | yes |  |
| 21 | TIR Si vs water | Snell critical angle | 22.3° | 45–47° face | yes |  |
| 22 | TIR Si vs underfill 1.5 | Snell critical angle | 25.4° | 45–47° face | yes |  |
| 23 | TIR Si vs underfill 1.6 | Snell critical angle | 27.2° | 45–47° face | yes |  |
| 24 | Radiator net flux 45 °C ε0.9 | 2εσT⁴−150 | 896 W/m²; 1 MW → 1,116 m² | parallel table 896/1,116 m² (45 °C); 1,437/696 (80 °C) | yes |  |
| 25 | Radiator net flux 80 °C ε0.9 | 2εσT⁴−150 | 1438 W/m²; 1 MW → 696 m² | parallel table 896/1,116 m² (45 °C); 1,437/696 (80 °C) | yes |  |
| 26 | Radiator stack product | multiply factors | 0.662 (−34 %) | −34 % | yes |  |
| 27 | Lateral offset for 0.5 dB | Gaussian: dB=4.343(d/w)² | 0.88 µm | 0.88 µm | yes |  |
| 28 | Rigid-body motion 0.5 g @ 100 Hz | a/(2πf)² | 12.42 µm | 12 / 1.4 / 0.12 µm | yes |  |
| 29 | Rigid-body motion 0.5 g @ 300 Hz | a/(2πf)² | 1.38 µm | 12 / 1.4 / 0.12 µm | yes |  |
| 30 | Rigid-body motion 0.5 g @ 1000 Hz | a/(2πf)² | 0.12 µm | 12 / 1.4 / 0.12 µm | yes |  |
| 31 | Rayleigh range 87 µm in glass | w0=√(zR λ/(π n)) | implies w0 ≈ 5.0 µm at 1.31 µm | offset check (row above) uses a 2.6 µm mode radius | info | Two parallel-job numbers assume different beams (5 µm waist in glass vs 2.6 µm mode at coupling); both fine on their own, but drawings must state one beam size per interface |
| 32 | Glass package yield | 0.80×0.995^44 | 64.2 % | model 63.8 % | yes |  |
| 33 | Latch-gating link energy | 1−0.22/0.267; 1−0.16/0.207 | 17.6 % / 22.7 % | −18–23 % | yes |  |
| 34 | Land price | $9.2M/40 acres | $230,000/acre | ~$230k | yes |  |
| 35 | Shape: rect4 vs square wall | perimeter of 121 mm² at 4:1 vs 1:1 | 55.0 vs 44.0 mm (25 %) | +25 % (PEAK-CEILING proposal) | yes |  |

**Reading:**
- **Units / dimensions:** bit rates, UI, TB/s per kW, W/mm², m² per MW and µm motion all reduce to consistent SI units (checks 1–5, 24–31).
- **Conservation:**
  - Package power ÷ bandwidth = 0.62–0.67 pJ/b, against the model's 0.57 pJ/b memory energy plus link energy. No energy appears from nowhere.
  - Radiator σT⁴ reproduces the parallel job's table exactly (checks 24–26).
- **Orders of magnitude:**
  - The Gen-2 ceiling tower runs **~1.9 kW/cm² on a footprint basis**. That is at the edge of published lab cooling (≈1–1.7 kW/cm²), so **two-phase in-stack cooling is the top physics risk** (lab item 63; fallback F8 −55 %).
  - Coolant flow of ~160 L/min per package makes it a rack-module-class part.
- **Fit and tolerance:**
  - The T4 package uses 27 % of its 150×180 mm area for GPU + towers.
  - 24 towers fit a 36-site sunburst first ring.
  - Endpoint flux 0.89 ≤ 1.0 W/mm².
  - **The T4 package exceeds Intel's announced EMIB-T maximum (120×180 mm).** The US-only contract path for T4 needs a glass panel / larger substrate, or the T3 size (§26).
  - Prism faces: Si passes with every backing. Glass passes only against air / vacuum, with a thin 1.4° margin. LN passes against underfill 1.5 with only 0.5° margin at 45°.
- **Seeds:** all main-job models use the fixed per-call RNG ([23, crc32(key)]). The parallel jobs used their own fixed seeds (SEEDS.md files) and two-seed agreement (±0.6 %; piezo +0.135 / +0.144 points).

---

### 32.3 Claim-readiness list (drawings and claims phase; for counsel; nothing edited)
**Claim-wording gaps found (G1–G16).** Changing claim wording affects scope, so these are **flagged, not applied**:

| ID | Gap | Why it matters | Suggested direction (counsel decides) |
|---|---|---|---|
| G1 | A4 names SiN / glass passive prisms; glass faces next to coolant or underfill get no TIR; LN fails above underfill n ≈ 1.5 at 47° | A claim to a non-working embodiment invites enablement attacks | Add dependents: Si or mirror-coated faces; the design rule (parallel P7); keep glass "in air / dry gas / vacuum" |
| G2 | D1 floor 2,048 bits excludes the 2,000-bit commercial width and the < 2,048-bit laptop cut-down | A rival at 2,000 bits sits outside D1 | Lower the floor (e.g. 1,000 or 1,536) if the spec supports it |
| G3 | LED as the source is only a spec alternate | The first idea preferred LED | Dependent "source is an LED / microLED array" in combination only |
| G4 | Original intensity encoding (unfocused 0 / focused 1) | Old by itself | Keep as a spec alternate in combination with the per-layer prism |
| G5 | D4 33–128 wavelengths excludes Gen-1 today (32) and fallback F7 | Gen-1 builds sit outside D4 | Range 16–128 or 32–128 |
| G5b | D6 rectangles 1:1–4:1 only; rect8 and hollow-core towers outside | parallel-shapes-gen3 flagged this | 1:1–8:1; hollow coolant-core dependent |
| G6 | Faster laser on short / common-bit paths (8:07 PM) has no dependent | The specific idea | Dependent claim |
| G7 | Tower-to-tower heat relay (11:23 PM) not claimed | The idea | Spec + dependent under C |
| G8 | Base-v6 (TwinPath in base lanes / endpoint tiles, latch placements, glass core), rack latch-signal levels, vented case, ceramics, sound, vacuum, radiator, environment and nature shapes: **all newer than claims v3** | Unclaimed = unprotected if not in the first filing | Claims v4 / extra groups, or a second application / CIP. **Must be in the spec at first filing** |
| G9 | 12- vs 16-site builds, 20 µm endpoints | Supports dependents | Dependent ranges: 20–40 µm pitch; 12–24 sites |
| G10 | CPU (optical die-to-die) has no claim group | REINVENT item | Separate group or application |
| G11 | Fallbacks F1–F20 need written description | Alternates must be in the spec to be claimable later | Put the §25 table in the spec |
| G12 | Method-of-manufacture (latch-BIST, TwinPath loopback, test thermal feed-forward, replaceable optical towers, co-fired carrier) | New claim category | Method claims; decide trade secret vs patent first |
| G13 | Hot-tolerant towers (optional-suggested *goal*) and the later mechanisms (§34) plus the hot-loop combination | **Inventorship** | Claim the mechanisms (shade/OSR, MHD/bearings, latch-predicted buffers, Earth CHP, etc.) applied to the towers. Do **not** claim those methods as a complete 95–105 °C cell rating. The goal alone is not the conception. Counsel splits inventorship |
| G14 | E3 4–24 towers and A8 / A9 16–32 Gb/s exclude Gen-3 / 4 (sunburst 32–48 towers; 40–64 Gb/s latches); C7 outlet 40–70 °C excludes hot-loop builds; **C6 non-fluorinated coolant may conflict with two-phase C5 fluids** | Future designs fall outside the ranges; C5 vs C6 conflict | Widen ranges where the spec supports them; check the C5 fluid against C6 |
| G15 | Reverse-mode and cover ideas: only the latch-tied parts are the-method claims; the rest is known | Prior art | Claim only latch-predicted store charging and latch-switched emissivity; covers in range language |
| G16 | Skipped options now embodiments: "one or more latches per path; at receiver / transmitter / inside the tower"; bidirectional lanes; latch-cell alternatives (optical latch, photonic SRAM, photoswitchable, phase-change); LED source; three prism locations | Written description for later claims | Put §31 into the spec; claim the hold-until-changed *use*, not a cell circuit |

**General readiness items (enablement, written description, definiteness):**
1. **Every range must have a supported example.** Each claimed range needs at least one modelled point and, ideally, end-point examples. Spread tables §17 / §18 / §22 / §23 / §28 supply them. Mark all as model results, not measurements.
2. **Drawings must state units and one value per interface:**
   - beam size (G-note: 2.6 µm mode vs 5 µm waist)
   - face angle and backing index
   - tower footprint mm² and side mm (SHAPE table)
   - package mm (TIER_PKG_MM)
   - endpoint pitch, coolant inlet range
   - radiator panel temperature
3. **Lab-proof list items 1–79.** Gen-3 / Gen-4 and hot-tolerant towers are projections. Present them as alternatives with stated assumptions, not as working examples. This is an enablement risk if they are claimed broadly.
4. **Definiteness:** "more frequently occurring value" (window 8–4,096 bits is stated ✓); "about"; "high-ε" (state ε ≥ 0.85); "hot-tolerant" (state a temperature).
5. **Inventorship per claim:**
   - the conception list (v3 header + decisions log).
   - project-tooling specifics are implementation options.
   - USPTO Nov 2025 guidance: AI is a tool; only humans are inventors. Counsel should tie each independent claim to the conception.
6. **Best mode:** the preferred builds are stated (glass core, tray lasers + rack backup, receive-end hub latch, 12-site, Si faces).
7. **Prior-art map** (v3 03-PRIOR-ART-MAP + this pass): Lightmatter US11367711B2; TSMC US12210188B2; Samsung US9449653B2; Avicena WO2025207532A1; US 2020/0049388 (piezo / cooling); Stan & Burleson 1995 bus-invert; Natick / Lefdal / HiCloud (underwater / underground); APC / ISS radiators; tester active thermal control; BIST / loopback.
8. **Figures needed** (DRAWINGS-v3-KEY + new):
   - turning-element design rule
   - tower shapes + sunburst
   - base-v6 cross-section with TwinPath lanes / endpoint tiles
   - latch-driven radiator
   - leaf-vein network
   - latch-BIST test flow
   - hot-loop combination block diagram

---

### 32.4 Residual risks that cannot be removed
1. **Unfiled.** Every day without a filing is exposure: first inventor to file, and others work in this field (Lightmatter, Ayar Labs, Celestial AI, Avicena, TSMC, Samsung). *Only filing fixes this.*
2. **Earlier public disclosures:**
   - The patent-strategy file records SPLITBAY (7–12 Nov) and X posts (11–12 Nov) touching NP-1 / NP-4 (maybe NP-2 / 3).
   - **Nothing recorded shows the chip / prism work was disclosed.** Confirm that it has not been shown to anyone (US 1-year grace; most other countries give none).
3. **Prior art and obviousness.** Many single pieces are known: two-level light, WDM per layer, burst lasers, BIST, two-phase cooling, radiators, louvres. An examiner can combine references (KSR). Strength rests on the specific combinations (latch-gated light + TwinPath + per-layer prism) and the measured advantages.
4. **Lab unknowns.** Everything is modelled; nothing is measured. Top risks:
   - in-stack two-phase cooling at ~1.9 kW/cm²
   - athermal rings (−66 % if they fail)
   - towers on top of the GPU (−50 %)
   - glass panel yield
   - 32 Gb/s latch
   - ribbed-wall gain (upper bound)
   - Gen-3 / 4 assumptions

   Broad claims to unproven builds risk enablement rejections.
5. **Examiner practice.** Expect a restriction requirement with five or more groups (fees / divisionals), §112 definiteness rejections on terms like "high-ε" or "hot-tolerant", and possible §101 issues for the pure method / control claims.
6. **Inventorship.** Mixing the conception with project-tooling's specifics (and the analysis-suggested hot-tolerant *goal*) must be handled per claim. As of 1:43 AM, project has directed specific mechanisms toward that goal (§34); those mechanisms are the direction, but they do not by themselves enable a 95–105 °C DRAM cell rating. Wrong inventorship can invalidate a patent.
7. **Export control and secrecy.** Military versions, US-only secret lines and process details may need licences or trigger a secrecy-order review. Allied manufacturing shares technical data.
8. **Trade secret vs patent.** Anything patented becomes public. US-only process know-how may be better kept secret. This is a counsel decision before filing (§26.3).
9. **Detectability / enforcement.** Latch-gating inside a chip is hard to see from outside. Prefer claims to observable structure (prism faces, tower shapes, package layouts) alongside method claims.
10. **Model limits.** The 2 % climb rule can drop small gains (near-miss scan: rateP 25 gives +1.0 % TB/s but −1.9 % per kW). Merged shape choices need a base-aware re-check (CORRECTIONS row 13). Environment inlets below 30 °C are extrapolated.
11. **PEAK-CEILING wording.** The proposed correction (rectangle gain = side-wall cooling, not lane edge) is still not applied, pending the OK.

---

## 34. the own approaches toward running hot (1:23–1:43 AM, 17 Nov 2026)

**In plain words:**
- You gave specific ways to try to make the towers, latches, lasers and detectors work in a 95–105 °C-class world (mainly space, also hot climates): sound and frequency, solar, safe heat-absorbing materials (not explosives), magnets and pumps, shielding, animal-derived store materials if they fit, a coupled heat-and-power loop, and a battery / storage buffer.
- **Space benefits most** from the ideas that actually work (sunshades and solar-selective coats, your existing radiator stack, no-lube bearings or MHD pumps, vacuum, latch-predicted electrical and heat stores).
- **Nothing tonight, by itself, rates a DRAM cell to 95–105 °C.** These are cooling, pumping, shading, storing and shielding methods. The 85 °C memory limit still caps the loop: no combination runs at 80 °C with today's chip limit (§28.2).
- **Do we beat all competitors with this?** Honest answer below (§34.7): the big modelled lead versus Vera Rubin NVL72 (16.8× per kW) was already there from the optical design. Tonight adds a real but smaller space-radiator area cut, better latch-predicted buffers, and rugged pump options. A lot of the rest is claim breadth, and some ideas fail.

**INVENTORSHIP FLAG FOR COUNSEL:**
- The *high-temperature goal* (towers / latches rated 95–105 °C to shrink radiators and avoid chillers) came from project-tooling's analysis (§28.1). It remains optional-suggested as a goal.
- The *specific mechanisms directed tonight* (sound / vibration / frequency; solar; safe endothermic analogs of "gunpowder"; magnets and pumps; shielding; animal-store materials; field-to-energy; the coupled loop; the electrical + thermal buffer; spinning parts and power-line harvesting in the combinations) came from project.
- Generic textbook device classes used to implement those directions are implementation options of the direction, not a new conception by project-tooling.
- These approaches can support claims to *those mechanisms* applied to the towers, latches, radiators and loop. They are **not** a complete enabling means for "memory towers rated 95–105 °C." Counsel should split inventorship that way and not over-claim.

**Also done in this pass (the 1:23 AM direction):**
- Peak-study wording fix: the 4:1 rectangle gain is side-wall cooling, not light-lane edge (`prism-concept/lawyer-package/v2/PEAK-CEILING-STUDY.md`; CORRECTIONS-LOG row 16).
- Trade-secret standing rule implemented for counsel in `TRADE-SECRET-vs-PATENT.md`.

**Model:** `sims/hot_approaches_screen.py` → `results/hot_approaches_screen.json`. Closed-form screens on top of the fixed-seed `hot_combo_screen.json`, `hot_tower_screen.json` and `radiator_screen.json`. No new random draws. Estimates marked **(A)**. Second check: the 45 °C radiator at ENV 150 recomputes to 1,064 m²/MW, matching `hot_combo_screen` exactly.

---

### 34.1 Sound, frequency, solar, and safe endothermic materials (1:23 AM)

| Idea | Result | Verdict |
|---|---|---|
| Phononic structures that *steer* heat toward the cooled wall | Research-stage at 300 K. Room-temperature phononic crystals in Si more often *lower* conductivity, which would trap heat. If steering works, it is a weaker or complementary version of the already-modelled ribbed / shaped walls. Not scored as extra TB/s (would invent or double-count a gain). (A) | Optional research embodiment only |
| Phononic *insulation* in the die | Traps heat in the devices | **SKIP — hurts** |
| Thermoacoustic package cooling | Resonators are centimetres to metres; published chip-scale devices are mW-class vs a 12–80 kW package. Shortfall ~10³–10⁶× (A, order of magnitude) | **SKIP** |
| Ultrasonic / piezo heat pumping (streaming) | Piezo micropumps already ~100× short of package flow (§20). Streaming maybe +0–2 % package cooling (A, upper bound). Not enough to open an 80 °C loop | Small booster only |
| Ultrasonic boiling (latch-timed) | Already kept in §20: CHF +31 to +106 % in two-phase / space variants. Does not raise the DRAM retention limit | **KEEP** (two-phase / space only) |
| Frequency / wavelength choice for the light or latch | Can protect link margin at high T. Does **not** make a DRAM cell hold data at 95–105 °C | **KEEP** as a small optical-margin embodiment |
| Piezo valves, vibration health check, latch-error-steered aligner | Already kept in §20. Complementary to magnetic bearings | **KEEP** |
| Sunshades + solar-selective / OSR coatings on the radiator (not on chips) | Lowers the ENV term in q = 2εσT⁴ − ENV. At 45 °C, the stack 1,064 m²/MW (ENV 150) → **960 m²/MW** at ENV 50 (A), **−40 %** vs a plain 45 °C panel (1,607). At 60 °C with shade: **792 m²/MW (−51 %)**. Does not change chip TB/s or the 85 °C limit | **KEEP for space** (and Earth roofs / enclosure skins) |
| Solar-powered heat pump to run a hotter radiator | Already computed: radiator shrinks but the extra array never wins on total area (§21 / radiator_screen.py) | **SKIP** as a space-area play |
| Safe PCM / salt-hydrate / reversible heat stores (the honest reading of "gunpowder") | **Actual explosives or propellants are unsafe and unsuitable** in or next to chips and are not recorded as a design. Safe stores absorb heat only until they are spent; continuous cooling is just the existing loop. The 0.839 latch-store factor already sizes the space radiator for mean heat, not peak (training −18.7 %, inference −13.6 %). Do not double-count | **KEEP** as the thermal store already in §29 and the radiator stack |

---

### 34.2 Magnets, pumps, rotors, and a combustion ring (1:25, 1:29, 1:41 AM)

**Four magnetic uses, each alone and all 15 non-empty combinations:**

| Use | Alone | Verdict |
|---|---|---|
| Magnetocaloric (magnetic-refrigeration) cooling | Lab/appliance-scale magnet assemblies for watts-to-low-kW cooling (A, order of magnitude) vs a 12–80 kW package. Does not raise DRAM retention temperature | **SKIP** on the tower / package |
| MHD liquid-metal pumping | No moving parts. Proven class in nuclear and some electronics pumps. Risks: Ga corrosion of Al, Ga supply, stray field near optics | **KEEP** as a space / rugged embodiment of the already-listed liquid-metal loop. Fallback: mag-bearing pumps, then ordinary pumps |
| Magnetic bearings / levitation | Lower vibration (helps the 0.88 µm optical-alignment budget on separately mounted hops), no lubricant (space). The design's **optical microrings do not mechanically spin**; bearings apply to pumps and to a mechanical spinning part only if one is used | **KEEP** for pumps / rotating machinery, especially space. Optional on Earth |
| Induction / power-line harvesting | Energy comes from the drive or the AC line you already paid for, at low coupler efficiency. Same order as vibration harvest if fields are well confined (~10⁻⁸ to 10⁻⁷ of tray power, §20). If the stray field is large enough to harvest useful power, the pump is inefficient and the optics are at risk | **SKIP** as a package / rack power source. Optional mW sensor power only |

**Combinations:** magnetocaloric and harvest stay skipped even when paired. MHD and magnetic bearings **complement** different machines (do not stack them on the same pump: MHD has no impeller shaft). The useful pair is MHD on a liquid-metal loop **and** bearings on other rotating machines, with field control. All 15 rows are in the JSON.

**Pumps and spinning-magnet rotors, alone and with the loop + storage (1:41 AM):**

| Idea | With the loop and storage | Verdict |
|---|---|---|
| Ordinary liquid pumps | Earth default. The electrical buffer covers start-up and latch-predicted peaks; the thermal store covers heat peaks | **KEEP** as the cheapest Earth pump |
| Magnetic bearings on those pumps | Pairs with the electrical buffer and the latch-error-steered aligner | **KEEP** for space / optics; optional Earth |
| MHD liquid-metal pumps | Best no-wear space / rugged pump. Needs distance + yoke + Halbach, and the buffer for drive-current pulses | **KEEP** (space / rugged) |
| Piezo / acoustic *pumps* | Still ~100× short as a main pump. Piezo *valves* stay in the loop; the buffer can feed the valve drive | **SKIP** as main pumps. **KEEP** piezo valves |
| Spinning-magnet rotor, *pulsed-electric* drive | A known electric-motor class. The hook is latch-timed pulses (HoldGate forecast pre-drives the rotor). A good pair with the electrical buffer, which supplies the pulse current. No free energy | **KEEP** as a latch-timed drive embodiment. Fallback: ordinary continuous drive |
| Spinning-magnet rotor, acoustic or resonant drive | Fine for small, precise actuators; not a kW-class pump (same shortfall class as piezo pumps, A) | **SKIP** as the main rotor. Small-actuator alternate only |
| Combustion ring | **Not found** in earlier legal files. Combustion of any kind is unsafe and unsuitable in or next to chips, packages, racks or spacecraft electronics. Not recorded as a design | **SKIP** |

**Spinning parts and power-line harvesting are in every environment combination (1:43 AM):** each combo has a spinning-part choice (MHD, or a spinning pump with mag bearings, or an ordinary spinning pump, optionally with the latch-pulsed rotor drive) and has power-line harvesting *evaluated*. Harvest does not change the ranking and stays a skip as a power source in every combo.

---

### 34.3 Animal materials, covers, and magnetic shielding (1:29–1:30 AM)

**Animal-derived materials — use if they fit, otherwise skip honestly:**

| Material | Fit | Verdict |
|---|---|---|
| Down feathers as store insulation | Dry k ~0.03–0.045 W/m·K (A), similar to wool or loose mineral fibre. Outgasses and sheds in vacuum; fire, moisture and pest risk | **Earth-store only**, optional organic alternate. **SKIP** on chips and in space. Mineral wool / perlite is usually better behaved |
| Lard / tallow as PCM (melt ~30–50 °C) | Melt range is real. Latent heat ~150–180 kJ/kg (A) vs paraffin ~200. Mass for 1 MWh: tallow ~22 t vs paraffin ~18 t (A). Rancidity, odor, flammability, variable melt point | **Earth-store alternate only**, and only if sealed and stabilised. **SKIP** in space, on packages, unsealed, or for loops hotter than the melt range. Paraffin or salt hydrates are the cleaner defaults |
| Skins / leather / collagen | Leather is a cover, not a heat store or a magnetic shield. Collagen denatures around typical wet-heat cooking temperatures (~60–70 °C, A) and is not a 95–105 °C material | **SKIP** for towers, packages, space, stores and shielding |

**Covers and heat capture:** already in §29–§30. Covers help stores, radiator *backs* and space hardware. **Never on chips** (~2 % speed lost per K). Heat capture into the thermal store is the cold-climate win. Do not use eddy-current or magnetic "heating" on purpose — chip waste heat is the store's source.

**Shielding, to lower / disperse / absorb stray fields when magnets are used** (cost, mass, abundance, US sourcing):

| Option | Cost | Mass in space | US / abundance | Verdict |
|---|---|---|---|---|
| Distance and geometry (dipole field falls ~1/r³, A) | Free if magnets sit on the tray, not the tower | Best (no added mass) | n/a | **KEEP as the first move** |
| Flux return (Si steel or nanocrystalline yokes) | Low–mid | Adds mass; usually worth it | Cleveland-Cliffs electrical steel (US); Metglas Conway SC | **KEEP** on MHD or bearing magnets |
| Halbach arrays (field kept on one side) | Mid (more NdFeB) | Can cut shield mass on the quiet side | NdFeB still China-heavy; US: MP Materials Fort Worth (partial, §8) | **KEEP** as a design option |
| Silicon steel | Low | Heavy — use as a yoke, not a package can | US, plentiful | **KEEP** for strong / DC flux return (saturation ~1.8 T, A, handbook) |
| Nanocrystalline / amorphous alloys | Mid–high | Lighter than Si steel for AC | Metglas Conway SC; allies JP / EU | **KEEP** for AC / PWM and as a lighter yoke |
| Soft ferrites | Low–mid | Lighter; poor for strong DC | Fair-Rite (NY); TDK / Ferroxcube | **KEEP** for high-frequency EMI, not as the main MHD DC shield |
| Mu-metal / permalloy | High | Dense; **saturates at relatively low B (~0.7 T, A)** so it fails next to a strong MHD magnet | Carpenter (PA), Magnetic Shield Corp. | **KEEP only** as a thin local can around lasers / latches *after* distance + yoke have weakened the field. **SKIP** as the primary strong-magnet shield |
| Cu / Al eddy shields | Low | Light; AC only | Plentiful US Cu and Al | **KEEP** for AC / switching. No help against a static DC field |
| Active cancellation coils (optionally latch-timed) | Mid | Coil mass + power | US / allies | **KEEP** as a fallback if residual *varying* field remains. Hook: the latch signal can pre-drive the coil. Consumes power; not a net generator |
| Superconducting shields | Very high | Cryocooler mass and power dominate | Speciality, US / allies exist | **SKIP** — conflicts with running hot |

---

### 34.4 Magnetic energy, the coupled loop, and storage (1:32, 1:37, 1:38 AM)

**Magnetic fields to energy (1:32 AM).** A static magnetic field is not a source of free energy. Only a changing field or relative motion yields energy, and that energy comes from whatever already drives the change (the pump, the AC line, a spinning shaft).

| Option | Net vs simply not wasting the power | Verdict |
|---|---|---|
| Induction coils near pumps, a mechanical spinning part, or AC power lines | A low-efficiency load on power you already paid for. Does not beat a tighter magnetic circuit and a more efficient drive | **SKIP** as a power source. Optional sensor power only |
| Eddy-current heating of shields into a heat store | That heat is a drive/inverter loss, a rounding error next to chip waste heat (kW vs likely watts or less, A). In space or desert, extra heat is a burden | Do not design for this |
| SMES | A real grid/facility technology you *charge* from the grid or array. Needs cryogenics, which conflicts with a hot loop | **SKIP** for towers / packages. Site-level storage is prior art; do not claim SMES as the invention |
| Recovering energy "absorbed" by shields | DC shields redirect flux; they are not a continuous power tap. Active cancellation consumes power | **SKIP** — no meaningful electrical recovery |

**Coupled loop, one side heat and one side power (1:37 AM).** Every conversion loses energy. There is no perpetual loop. The heat recovered as electricity came from electricity already used to run the chips.

Pump power is 2.5 % of IT on the liquid racks (`vent_sim.py`), so **25 kW of pumps per MW of IT**. An ORC at 40–50 % of Carnot (A), same assumptions as §29:

| Loop | Recovered kW per MW of IT heat | Covers the 25 kW pumps? |
|---|---|---|
| 30 °C | 19–24 | No (marginal) |
| 45 °C | 37–46 | Yes |
| 60 °C | 52–66 | Yes |

- **Earth cogeneration / cold climate:** **KEEP.** Latch-predicted combined heat-and-power dispatch can send heat to buildings and skim a little electricity for pumps when that is useful. Selling or reusing the heat is usually more valuable than converting it all to electricity (§29).
- **Off-grid Earth:** optional small ORC to run pumps. The compute still needs a full external supply. Do not size the site as if the loop were self-powered.
- **Space:** **SKIP the heat-engine coupling.** A heat engine needs a colder sink, so the radiator runs cooler and must grow (area scales ~1/T⁴). In steady state, all used electricity becomes heat that must still be radiated. Power the pumps from the array; radiate the loop hot. The latch signal can still coordinate pumps, louvres and stores (control, not a heat engine).
- **Desert:** skip the heat engine; keep the store for peaks only.

**" (1:38 AM).**

**Search result — honest, nothing invented:** no verbatim project quote was found that places an *electrical battery or supercapacitor on the HBM chips themselves.* Closest documented items, with dates:

- **12 Nov 2026, **, the words: "..." — this is the HoldGate / side-of-stack *optical data latch*, not a battery.
- **12 Nov,:** latching hold-until-changed storage on the **top layers** of the stack — again, data storage, not a battery.
- **13 Nov, **, verbatim: "?" — same top latch, used with a pulsed laser.
- **16 Nov, **, verbatim: "[logB-4067]." The three levels, as presented to the owner in base-v6 Q6, are (L1) coolant + power; (L2) L1 + **energy storage** + grid smoothing; (L3) L2 + light routing + job placement. **This is the closest electrical-storage decision**, and it is at **rack / tray** level, steered by the latch signal — not a battery on the HBM chips. The BASE-v6 wording "hold-up storage sized from the HoldGate forecast" is implementation language, not the verbatim.
- **16 Nov peak-study question:** "charging the top piece" — leftover optical power / PV harvesting, judged not worth it for power.
- **17 Nov, **, verbatim: "feed storage unit/s" — *heat* storage (reverse mode, §29).

**What is added to the loop, in that 5:28 PM style:** a tray/rack electrical buffer (supercapacitor, or a small battery where temperature allows) **plus** the existing thermal store, both scheduled by the latch signal.

| Buffer (A, per MW of rack IT) | Size |
|---|---|
| 10 s pump / rotor hold-up | 69 Wh |
| 1 s compute swing (idle 0.35 → full, vent-sim factor) | 181 Wh |
| 10 s compute swing | 1.81 kWh |
| Thermal store already on file (600 s traces) | 2.6–3.8 MJ (13–19 kg paraffin) |

**Benefit:** the latch forecast can pre-charge both buffers ahead of a burst, so they can be smaller than a dumb UPS or a peak-sized radiator. The electrical buffer covers pump transients and the core-droop concern (lab item 83) and can take a trickle from an Earth-side ORC when one is used. It does **not** make the chips self-powered. **A chemical battery inside the HBM stack or on an 85–105 °C tower is a poor fit** (heat, volume, fire). Package-level supercapacitors for droop are a modest extension of ordinary decoupling; the main store stays at tray/rack.

---

### 34.5 Best, mid and cheapest combinations by environment, with fallbacks

Chip limits unchanged (DRAM 85 °C) except where a still-open cell-rating gap is named. Spinning parts and power-line harvest are in every combo as stated in §34.2.

**Space (benefits most from what works):**
- **Best:** the best hot-loop methods (ribbed shapes + predictive + tray lasers) + the radiator stack (ceramic high-ε, latch-predicted PCM store already in the 0.839 factor, pointing) + sunshade and low-α OSR (ENV ~50, A) + vacuum around glass prism faces + pumps: MHD liquid-metal *or* mag-bearing spinning pumps + latch-predicted tray/rack electrical hold-up + field control (distance, flux return, Halbach; local can around optics if needed; Cu/Al for AC) + latch-timed piezo valves and the aligner. Optional latch-timed pulsed-electric rotor drive on the conventional-pump path. Optional latch-timed cancellation only if residual varying field remains.
  - Radiator: **960 m²/MW at 45 °C (−40 % vs plain)**; **792 m²/MW at 60 °C (−51 %)**.
- **Mid:** the mid methods + radiator stack + sunshade/OSR + spinning pumps with magnetic bearings (skip MHD/Ga if supply or corrosion is a concern) + distance + Si-steel flux return + electrical hold-up.
- **Cheapest:** rect4 + tray lasers + sunshade or at least a low-α coat + distance/geometry only + ordinary spinning pumps + electrical hold-up.
- **Fallbacks:** MHD/Ga fails → mag-bearing pumps → ordinary pumps. Halbach/NdFeB tight → yoke + distance only. Ribbed walls fail → mid shapes. Predictive margin not allowed → shapes only.
- **Skip here:** heat engine, combustion, animal materials, magnetocaloric, harvest as power, SMES, superconducting shields, covers on chips, a battery in the HBM stack.

**Desert / hot climate:**
- **Best:** the best methods on a 55–60 °C dry-cooler loop (Gen-2 **6,341 TB/s at 60 °C** vs 15,778 at 30 °C — slower, but no chiller and no water) + thermal store (paraffin or salt hydrate) + mineral wool / perlite + white ceramic / OSR on roofs and skins, **never on chips** + ordinary or mag-bearing spinning pumps + latch-predicted electrical hold-up. Heat capture into the store for peaks only — no heat engine.
- **Mid:** the mid methods + paraffin PCM + mineral wool + standard spinning pumps.
- **Cheapest:** rect4 + tray + water tank if the loop stays under 100 °C + perlite / mineral wool.
- **Fallbacks:** if the hot loop is not worth the TB/s drop → 45 °C + the radiator methods. If animal-fat PCM is unwanted → paraffin or water (the default anyway). Nothing here opens an 80 °C loop or rates DRAM to 95–105 °C.

**Temperate datacentre:**
- **Best:** stay near a **30 °C loop for speed (15,778 TB/s best combo)** + latch-predicted tray/rack electrical hold-up for grid smoothing and droop (the 16 Nov 5:28 PM style) + ordinary spinning pumps (mag bearings only if they earn their keep). Thermal store optional for facility peaks.
- **Mid / cheapest:** the mid or cheapest methods; no new magnet or animal features required.
- **Skip:** running hot for its own sake, magnetocaloric, harvest, combustion, animal materials, heat engine.

**Cold climate / cogeneration (the one place a coupled loop can beat two uncoordinated systems):**
- **Best:** reverse-mode heat reuse into water / PCM stores + mineral wool / perlite (down only as an optional Earth organic alternate, fire and moisture controlled) + latch-predicted CHP dispatch: prefer selling or using the heat; optional ORC at 45–60 °C covers pumps (37–66 kW recovered vs 25 kW pumps per MW IT, A) and can charge the electrical buffer + the methods, at 45–60 °C only when the heat sale is worth the TB/s drop + electrical hold-up and the thermal store as the two buffers + ordinary or mag-bearing spinning pumps; latch-timed pulsed drive optional.
- **Mid:** 45 °C loop, paraffin or water store, mineral wool, no ORC.
- **Cheapest:** water store + mineral wool / perlite + the cheapest methods.
- **Fallbacks:** if ORC is not worth it → heat reuse only (usually the better use). If 60 °C costs too much TB/s → 45 °C. Thermoelectrics are a weaker alternate to ORC.

**Also worth including as claim embodiments (not necessarily "best"):** MHD no-moving-parts loop; magnetic bearings; latch-timed pulsed-electric rotor drive; latch-timed active cancellation (dependent, only if residual field remains); sunshade + OSR; wavelength / frequency plan as a high-T optical-margin alternate; ultrasonic boiling for two-phase; tallow / lard as a *sealed* Earth-store PCM alternate and down as optional Earth-store insulation; MRAM-style high-T hold cell as an implementation option of the "magnets" direction for the *latch only* (known memory class; hook is use with HoldGate — this still does not rate the DRAM array, lasers or detectors to 105 °C); latch-predicted tray/rack electrical hold-up plus the thermal store; latch-predicted Earth CHP dispatch.

---

### 34.6 What to skip outright

- Explosives, propellants, gunpowder, or a combustion ring in any form near the hardware
- Magnetocaloric cooling of the towers or package
- Induction / power-line harvest as a package or rack power source; SMES as a tower store; recovering a static field as free energy; a perpetual heat/power loop
- Superconducting shields (cryo vs a hot loop)
- Mu-metal as the primary shield on a strong MHD magnet (it saturates)
- Phononic insulation inside the die; thermoacoustic package coolers; piezo / acoustic *pumps* as the main loop pump
- Covers or foil on chips
- Animal materials in space, vacuum, on packages, or unsealed; skins / leather / collagen for any thermal or magnetic role
- Deliberate eddy-current heating to feed stores
- A battery inside the HBM stack claimed as if it were an earlier documented project design (it was not found)
- Claiming these methods, by themselves, as a complete way to rate DRAM cells at 95–105 °C

---

### 34.7 Do we beat the competitors? (1:43 AM)

Yardstick, unchanged: NVIDIA **Vera Rubin NVL72, 1,400 TB/s at 227 kW = 6.17 TB/s per kW**.

| Comparison | What was already true | What tonight changes | Real edge or claim breadth? |
|---|---|---|---|
| **Vera Rubin NVL72** | Best rack **16.8× per kW**; best package **14,598 TB/s** (spread table, with vents) | Tonight does **not** raise that 16.8× figure at the 30 °C sweet spot. Pump, rotor, shield, shade and store choices do not add package TB/s there. A 60 °C loop is much slower per package (6,341 vs 15,778 TB/s) even with the best methods | The lead versus VR was already there from the optical memory system. **Tonight does not widen it in a material way.** Do not advertise a new "× Vera Rubin" from this pass |
| **ISS-type / APC spacecraft radiators** | The radiator stack already cut a plain 45 °C panel from 1,607 to **1,064 m²/MW (−34 %)** | Sunshade + OSR (ENV 50, A) takes that to **960 m²/MW (−40 %)**; at 60 °C, **792 m²/MW (−51 %)**. A 95–105 °C cell rating would go further (524–469 m²/MW) but is **not enabled** tonight | **A real, modest area/mass edge** on top of the existing stack. OSR, sunshades, louvres and the T⁴ law are known. The hook that is the is the latch-predicted store and the combination with the loop, not the coat or shade alone |
| **Natick-type / Lefdal-type sites** | Already in §23: sea / fjord ~**+30 %** package speed, rack still 16.8×, PUE check ~1.065 vs Microsoft's reported Natick 1.07 | Tonight's harvest, magnetocaloric, animal materials, combustion and heat-engine ideas do **not** beat putting the rack in cold water | **No new cooling edge** over Natick-type sites. The place itself is prior art; value remains the already-recorded combination with the latch-predicted cooling |

**Plain answer to "do we beat all comp":** No — not on the strength of tonight's work alone, and not "all competitors" in every category. You already have a strong modelled lead versus Vera Rubin NVL72 on TB/s per kilowatt. Tonight adds a real but smaller space-radiator area improvement, better latch-predicted electrical and thermal buffering, and space/rugged pump options (MHD, magnetic bearings). Much of the rest is useful claim breadth (fallbacks and alternates) or a clear miss (power-line harvest as a power source, magnetocaloric on the package, combustion, a battery inside the HBM stack, a perpetual loop, and a 95–105 °C DRAM cell rating).

---

### 34.8 Lab-proof items to add

Sunshade / OSR ENV reduction on orbit or in thermal-vac (A: ENV 150→50); stray-field map at the lasers / latches with MHD or bearing magnets plus yoke, Halbach and distance; GaInSn MHD pump compatibility, barriers against Al attack, and optical bit-error rate in the residual field; if an MRAM-style HoldGate cell is pursued, retention at 95–105 °C and field immunity of neighbouring optics; sealed tallow PCM aging only if that Earth-store alternate is actually used; electrical-buffer droop response versus the 3 % core-droop note (lab item 83).


## 35. Glossary

| Term | Plain meaning |
|---|---|
| TB/s | Terabytes per second: how much data moves each second (1 TB/s = 1,000 GB/s) |
| TB/s per kW | Data moved per second for each kilowatt of power: the efficiency score |
| NVL72 / Vera Rubin NVL72 | NVIDIA's current 72-GPU rack, used as the yardstick (1,400 TB/s at 227 kW) |
| GB200 NVL72 | NVIDIA's previous-generation rack (576 TB/s at 132 kW) |
| HBM | High-bandwidth memory: stacked memory chips next to a GPU |
| Tower | the stacked memory that uses light instead of vertical wires |
| TwinPath | the short/long light paths, where the value of the bit picks the path |
| HoldGate / latch | the hold-until-change storage at the end of a light path |
| Latch-driven laser gating | Light fires only when a bit changes |
| Activity signal | How often the latches change. project uses it to steer power, cooling and routing ahead of time |
| Package | The chip plus everything mounted with it, before it goes on a board |
| Base (B0opt / B1 / B2) | What the chips sit on: bridge interposer (B0opt), large silicon interposer (B1), glass core (B2) |
| Tier (Cheapest / In-between / Best-in-slot) | Three ways to build the same design, from fastest-to-market to highest-performance |
| T1–T4 | Edge, workstation, data-centre and hyperscale sizes |
| Gen-1 / Gen-2 | Buildable-now parts vs about-2028-30 parts |
| Margin / guard | Spare temperature room kept so a sudden load cannot overheat the chip |
| Derate (3 %) | Holding back 3 % of link capacity for protection |
| Yield | Share of built packages that work |
| COGS | Cost of goods sold: what it costs to build |
| Gross margin | (Price − cost) ÷ price |
| Monte Carlo | Running the model thousands of times with random assumptions to get a likely range |
| p10 / p50 / p90 | 10 % / 50 % (median) / 90 % points of that range |
| pJ/b | Picojoules per bit: energy to move one bit |
| CPO | Co-packaged optics: light I/O built into the chip package |
| ABF | A Japanese build-up film used in most chip substrates |
| InP | Indium phosphide, used for lasers |
| EUV | Extreme-ultraviolet lithography, used to print the finest chip features |
| Section 232 / 301 | US tariff laws (national security / unfair trade) |
| BIS / EAR / IFR | US export agency / its rules / a rule that takes effect before comments |
| D:5 | US list of arms-embargoed countries (e.g. China, Russia, Iran) |
| Deemed export | Sharing controlled technology with a foreign person inside the US |
| CDU | Coolant distribution unit: the rack pump and heat exchanger |
| Actuator lag | How long a valve, flap or pump takes to respond |
| Arrhenius / Coffin–Manson | Standard rules for how heat level and heat swings wear out parts |
| Implementation option | Detail added by project-tooling, not the invention |
| Fixed seeds / RNG fix | Every model call now gets its own random stream keyed to what it computes, so results don't depend on run order |
| Spread table | One table with cheapest, in-between and best-in-slot builds for every size, with speed, cost, yield and timing |
| Merged run | The fixed-seed models after adding the tower-shape knob from the parallel shapes job |
| rect4 / hollow core | 4:1 rectangular tower / tower with a coolant channel through its middle |
| Ribbed walls | Tower walls with ridges for more cooled surface (upper-bound estimate) |
| Leaf-vein loops | Branched coolant channels with cross-links, like a leaf, so a blockage can be bypassed |
| TIR (total internal reflection) | Light bouncing off a face with no mirror, which only works if the material behind the face has a low enough index |
| Critical angle | The angle beyond which TIR happens; set by the two materials' indices |
| LN | Lithium niobate, a crystal used for fast light switches |
| Underfill | Glue-like filler under chips; its index can spoil TIR |
| MLI | Multi-layer insulation: the shiny "space blanket" layers used on spacecraft |
| Emissivity (ε) | How well a surface radiates heat (0 to 1) |
| PCM | Phase-change material (wax or salt) that stores heat by melting |
| ORC / thermoelectric | Ways to turn waste heat into electricity (heat engine / solid-state) |
| Carnot limit | The physics ceiling on turning heat into work between two temperatures |
| KGD / BIST | Known-good die / built-in self-test: checking parts before they are bonded |
| OSAT | Outsourced assembly and test company (e.g. Amkor) |
| CoWoS / EMIB | TSMC's and Intel's advanced packaging methods |
| CHIPS Act award | US federal funding for chip factories |
| Sourcing variants | US-only (secrecy-capable), US + allies, global |
| Abundant (practical / strict) | Builds that avoid scarce materials, partly or fully |
| Fallback | A different way to make a part work if its lab demo fails |
| Hot-tolerant towers | Memory towers rated to run at 95–105 °C (optional-suggested idea) |
| Reverse mode | Running hot on purpose to store or reuse the heat |
| Near-miss scan | A check for small gains the 2 % keep-rule throws away |
| Claim-readiness | Whether each claim and range has written support and examples |
| Enablement / written description | Patent rules that the filing must teach how to make the thing and show possession of the invention |
| Restriction requirement | An examiner splitting an application into separate inventions |
| CIP | Continuation-in-part: a later filing adding new matter to an earlier one |


## 36. Product ladder (pointer)

**In plain words:** project asked at 1:48 AM for sellable levels from the smallest component up to full equipment, with the cheapest / fastest product at the bottom, and for "max possible." At 1:54 AM requested to add more generations where appropriate, as many variations as improve options or claims, and a detailed list of the wins.

The ladder, the generation map, the variations catalog, the wins, the C/M/P total-and-per-kW tables, and the sell/license count are in **`PRODUCT-LADDER.md`**. Nothing in that file is a new physics claim. Numbers are copied from this report, the parallel jobs, `results/cmp_fill.json`, `results/cmp_rack_x.json`, `results/gen34_cmp_projection.json`, and the Gen-2.5 projection (`results/gen25_projection.json`).

**Headline TB/s = P (Private); C and M are lower by design.**

**Headlines, so you do not have to open two files:**
- Fastest commercial step: license the core IP after a filing (nothing is filed yet).
- First hardware: **Gen-2 Cheapest / fastest**, bridge base, **8.7×**, **2028-05**.
- T1 Edge (cited 1.8 kW class): Gen-2 Best-in-slot Private **4.9×** (1 package). T2 Workstation at a cited 2.2 kW class fits **0 packages** of any SKU; see §18.1. A screen of bigger enclosure classes and smaller existing packages (not a pick) is in `results/t2_routes_screen.md`: full Gen-2 Best T2 Private first fits at 3.84 kW (**7.3×**, 1 pkg); a T1 chip in that box fits 1.44 kW (**6.1×**).
- Cost-cap: **Gen-2 In-between**, **11.5×**, **$145–152 / TB/s**, **2028-08**.
- Best modelled SKU (Private): **Gen-2 Best T4**, **14,597.7 TB/s** at 86.55 kW (**168.7 TB/s per kW**), **16.8×** at the rack, **10.4×** on total vs NVL72's 1,400 TB/s, **27.3×** on package per-kW, **2029-05**. Same SKU Commercial / Military: 7,312.4 / 10,617.5 TB/s (5.2× / 7.6× on total; 22.5× / 25.4× on package per-kW; rack **13.2×** / **15.7×** with vents, 11 / 9 packages).
- A 1 MW 12-site rack of that SKU, with vents: Private **103,500 TB/s = 73.9×** on total (per-kW **16.8×**, 7 packages); Military **96,800 TB/s = 69.1×** (15.7×, 9 packages); Commercial **81,500 TB/s = 58.2×** (13.2×, 11 packages).
- Gen-2.5 (**projection**): Private square **15,814.7 TB/s** at 103.8 kW (152.4 TB/s per kW; 11.3× on total, 24.7× on package per-kW, rack est. **21.4×**). Best hollow+pin: **16,473.6 TB/s**, **21.5×** (needs invention + CFD).
- Highest figure in the files: **Gen-4 high, 43.5×**, 118,554.6 TB/s — a **projection**. C/M for Gen-3 mid/high and Gen-4 are now filled with the same method (Gen-4 high C 75,081.7 TB/s, 43.2× est.; M 95,549.4 TB/s, 43.2× est.). Gen-4 high hollow 20 % remains infeasible.
- "Gen-1.5" is only a label for the existing bridge first-ship line and Gen-2-near parts. **Gen-5 is a concept only; no numbers.**
- Sell / license options, realistically deduplicated: **164** distinct offerings (`PRODUCT-LADDER.md` §12). An inflated multiply of SKUs × sourcing × sites × license terms (17,280) is not a real catalogue.
- The detailed wins (vs Vera Rubin NVL72, vs server CPUs, vs a plain space panel, and vs our own baselines), each with a source and a confidence tag, are in `PRODUCT-LADDER.md` §10.


# Missed-items audit — beginning design through 16 Nov 2026, 

**Private.** the project chip / prism / tower / GPU / CPU / base / board / tray / rack work. Not a legal opinion. Nothing filed, sent or paid for. This file is an audit only; no design files were edited.

**What this means for you:** most of the early design choices were written down and simulated, but several beginning-design checks were skipped or only done in one place. Those gaps are already in the running job, or are listed below as still open. Drawings and final claims correctly wait for your go.

**Audit time:** Monday, 16 Nov 2026, (America/Los_Angeles).

**Method.** Read-only review of:
- the dated decisions log `10-step4/09-new-ideas-root/IDEA-PRISM-OPTICAL-STACK.md`
- `improve-list/` (`project-DECISIONS.md`, `MASTER-IMPROVE-LIST.md`, `EMBODIMENT-USES.md`)
- `prism-concept/` (concept write-up and PDF, `SECTION23_16`–`20`, `gpu-v5/`, `ceiling-v4/`, `base-v6/`, lawyer-package v1/v2/v3, materials / placement / heat-reuse studies)
- `fresh-sim-2026-11-16/FRESH-SIM-REPORT.md` and `LAB-PROOF-LIST.md`
- `FINAL-RECHECK-2026-11-16.md`, `CHANGELOG.md`, `CHECK-2026-11-16.md`
- profile/journal memory of the wording and the later chat turns after (ceramics, randomness, Gen-3, shapes, versions)

**Transcript-tool note.** SearchTranscripts / ReadTranscript from this audit run could not open the live 1,650-message session (the tool returned no messages). Requests after that were not yet copied into the decisions log were taken from the parent conversation and from memory. If a later pass can open the live transcript, this list should be cross-checked for anything not logged.

**Scope.** Design, sim, material, shape, method, version and use requests about the chips, towers, CPU, GPU, base, board, tray, rack, cooling, lasers, power and enclosure. Bible-app, film, trailer and reactor work is ignored except where project split the reactor out of the chip filing. Process rules that affect the design (work order, claims after drawings, all-US plan, list every use) are included. Purely administrative items (counsel booking, phone-backup Drive step, usage reports) are noted only at the end.

**Status key.**
- **DONE** — carried out, with file evidence.
- **PARTIAL** — started, but incomplete, stale, or narrower than requested.
- **NOT DONE** — requested and not carried out.
- **QUEUED** — already in the running job (ceramics, options checklist, randomness fix and rerun, tier rebuild, best-option spread, Gen-3/Gen-4, higher and lower versions, full shape screen).
- **WAITING** — correctly deferred (needs the go, or sits later in the agreed work order).
- **OPEN QUESTION** — no choice has been made yet; not a missed "please do" item.

---

## 1. Already queued in the running job

These are not missed any more; they must finish, then feed the rerun, before drawings.

| # | Request (the words or standing rule) | When (PT) | Status | What the job must produce |
|---|---|---|---|---|
| Q1 | Ceramic materials in the inventions and/or mixed with the methods, as base, spreader, enclosure, and rugged/space versions, with a second-method check, US supply, and claim breadth | 16 Nov, 9:28 PM | QUEUED | Results in a separate folder (e.g. `fresh-sim-2026-11-16/ceramic/`), not mixed with other jobs' files |
| Q2 | Full options-coverage checklist of all material classes (ceramics, glass, silicon, organics, diamond, metals, composites), plus cooling, packaging, optics and supply; skip only with a written reason | 16 Nov, 9:32 PM (after "We can't keep missing things") | QUEUED | Checklist at the start of the round; also flag any other untested option |
| Q3 | "Yes, fix the randomness and rerun" — every number must repeat exactly; then an old-vs-new table of every main number and a new snapshot | 16 Nov, 9:32 PM | QUEUED | After ceramics, not in parallel on the same files |
| Q4 | Rebuild the best version of every tier, plus mid and fastest/cheapest, and a best-option spread table | 16 Nov, 9:35–9:41 PM | QUEUED | One side-by-side table after the rerun |
| Q5 | Add a Gen-3 concept, and Gen-4 when it helps claims or money; numbers as projected ranges, not proven sims | 16 Nov, 9:35 PM | QUEUED | Roadmap / claim-breadth write-up, ~2031–35 for Gen-3 |
| Q6 | " … max money in all the options." | 16 Nov, 9:43 PM | QUEUED (standing rule) | Add higher generations and cut-down / budget / small-device / partial builds where they open buyers or claims |
| Q7 | Full shape screen of every part, not just tower outlines: prism, light paths, latch, towers, chips, base, wiring, heat spreaders, cooling channels, vents, case, board, tray and rack; keep the winner; claim other good shapes as alternates (hexagon, honeycomb, hollow hexagon, round, etc.) | 16 Nov, 9:47 PM (and the 6:47 PM 12 Nov "shape appropriate prism") | QUEUED | Per-component winners + alternate-embodiment list |

Related standing rule, already saved: every later design or sim round starts with the options-coverage checklist (materials, shapes, versions, newest competitor reference).

---

## 2. Complete request list (chronological)

File paths are abbreviated from `09-tests-and-sims/09-new-ideas` unless noted.

### 2.1 12 Nov 2026 — original conception and first design evening

| ID | Time (PT) | The request (short; quotes are verbatim) | Status | Evidence / what is still needed |
|---|---|---|---|---|
| D01 | 6:30 PM | Replace ~1,000–2,000 stack data wires with light; unfocused/default light = 0, focused through prism angles = 1; side-of-stack optical storage of 0s/1s so emitters fire only when needed | DONE | Core of the concept, `prism-concept/CONCEPT-PRISM-OPTICAL-STACK.md`, later sims and draft claims |
| D02 | 6:31 PM | Side storage **holds until changed** (latching, not refreshed): "…" | DONE | HoldGate / top latch in concept §§, gpu-v5, base-v6, fresh sim |
| D03 | 6:39 PM | Light/LED source at the **base**, shining upward; latching storage on the **top** layers | PARTIAL | Base source + top latch are the design. The owner first preferred LED / "light rather than laser." The working design uses a laser/comb because LED/"normal light" was later judged too slow/broad for per-layer colors (13 Nov, 12:16–12:19 AM note). Draft claims mention microLEDs mainly as prior art to distinguish, not as a kept alternate source embodiment. **Need:** keep an LED / incoherent-source embodiment in the claims and drawings as an alternate, or write a short reasoned skip on the checklist. |
| D04 | 6:47 PM | " … ." | PARTIAL + QUEUED | Split 0/1 paths, common-bit-on-short, and some materials (glass vs silicon nitride vs TFLN) are in the concept (D05–D08). A systematic **prism-body shape** screen and a full "best materials, including ceramics and anything better than glass" screen were not done at the start. That is exactly the beginning-design gap the owner pointed to at 9:47–9:48 PM. Covered by Q1, Q2 and Q7. |
| D05 | 6:53 PM | "…"; compare the material/path-select options plus bounce; pick the best; **keep the other two as options** | DONE | Concept figs 2–3; bounce kept; alternatives A/B/C kept as options |
| D06 | 7:10 PM | "." (many parallel channels **and** one fast serialized beam, plus 0/1 assignment flip) | DONE | Concept fig4, later architecture; both throughput options kept |
| D07 | 7:12 PM | "Or bounces on the shorter path." | DONE | The conception; concept fig4 |
| D08 | 7:27 PM | Use the top storage on the unequal-path option for "perfect timing and cooler cheaper" (latch as deskew buffer) | DONE | Concept; verification noted the top-latch deskew works (`prism-concept/verification/`) |
| D09 | 7:29 PM | "." | DONE | Best-mode merge in concept §10 and fig5; advanced private/military family in §18 onward; "no moving parts" explained as the lithium niobate / electro-optic option vs passive silicon-nitride paths in §§10–11 |
| D10 | 7:41 PM | "Color coding for each layer"; prism location was also an open choice (in-layer / central shaft / stack edge) | PARTIAL | Per-layer color is in the design, claimed only in combination (Samsung US9449653B2). No single location is selected; at 8:07 PM proposed the hybrid (D12). In-layer, shaft-only and edge-only should stay as alternate embodiments. Confirm they are all in the post-drawings claims. |
| D11 | 7:48 PM | "**." | DONE as a kept earlier family | Later superseded as the headline width when requested to go much higher (D18–D19), but the 2,000–3,000-bit family remains in the concept as an alternative / licensable set |
| D12 | 8:07–8:10 PM | Hybrid route: central shaft for the lower ~1/3, then edges for the upper 2/3; faster laser on the short paths up the elevator, few or no side-by-side channels below, fan-out at the top; keep the prior design as fallback | DONE | Concept §17, fig6; shaft-to-edge kept as a project method in gpu-v5 / ceiling-v4 / base-v6 |
| D13 | 8:19 PM | Combine everything; five commercial widths (2000 / 2225 / 2500 / 2750 / 3000; 2,250 used); five advanced widths split **private and military**; private slightly better, or vice versa, whichever is best | DONE, later evolved | Concept §18, fig7; later retiered to C < M < P (D29) with more widths. Older families kept as alternatives |
| D14 | 8:52 PM | "" | DONE | Led to D15 improvements |
| D15 | 8:57 PM | " … " | DONE | Concept §19, fig8: external comb, fiber only to the base, SiN in the tower, TFLN only at a few shaft switches, high-rate shaft/edge fan-out. Those four adds are implementation options, not the conception |
| D16 | 9:10 PM | Approved fiber **only** for source delivery to the stack base: "Yes it's ok it's better." Intra-stack path stays fiber-free | DONE | Concept §§3 and 20; still the rule in later packages |
| D17 | 9:16 PM | "" | DONE, later raised again | Concept §20, 4,096–8,192-bit family, then D18 |
| D18 | 9:28 PM | "**" | DONE | 16,384-bit top logical width in §§21–22; on-GPU and beside-GPU placements added |
| D19 | 9:31 PM | "**" | DONE | Headline cut to three widths × C/P/M (later grew again as Gen-1/Gen-2 and Value/Middle/Best, which the owner also asked for) |
| D20 | 9:43–9:44 PM | "" — standalone, on-GPU, and beside-GPU as co-equal main placements; "Please" to update the write-up | DONE | Concept §22, fig11; still in later packages |
| D21 | 9:52–9:56 PM | Separate the military ones (""); then approved trimming military to 4 versions ("Perfect") | DONE as a filing plan, later widened | Military stays a separate application / outline (`lawyer-package/v3/07-MILITARY-OUTLINE-v3.md`; base-v6 general uses). Version counts changed again as the family was rebuilt; older counts stay as history. **Need (later, counsel):** timing of same-day vs follow-on filing — already in counsel questions, not a sim gap |
| D22 | 10:43–10:45 PM | "Can we get 8 and bring the heat down somehow?" "Try **1 and 3** methods … …" | DONE | Method 2 (slower lanes) rejected and not used. §23 thermally corrected family; electronics moved out of the memory layers; beside-GPU cooling kept; rates stay C16 / P18 / M17 |
| D23 | 11:02 PM | "Can we improve the 3 designs" / "Try please" | DONE | §23.11 (two-sided cooling, hybrid bonding, fine-grained banks, switch die off the stack) |
| D24 | 11:14 PM | "Please do, are mine better?" — recheck older families at **today's** DRAM energy vs HBM4E | DONE | §23.12; honest comparison written (HBM4E better on energy/maturity; the stack ~30% cooler in-stack at a matched core, plus optical reach) |
| D25 | 11:23–11:25 PM | "**" | PARTIAL | §23.13 evaluated combos S0–S5, Cu pillars, Cu/vapor base, Cu-diamond spreader, lidless liquid, sidewalls. Heat **storage / relay to other towers** was found not useful at steady state (all heat must reach the coolant). Sellable combos recommended. Later requested again about heat reuse (D40) and ceramics (Q1). Cost/sellable work exists in base-v6 and the fresh sim, but the full buyer/financial package is later in the work order (W5). Ceramic and other material classes were not in this first materials pass. |
| D26 | 11:36 PM | "**" | DONE (standing) | All older versions and cooling combos kept as licensable embodiments; §23.14 max width at ≥15% margin; military in 23.14-M. The later "increase and decrease versions" rule (Q6) extends this |
| D27 | 11:48–11:51 PM | "?" "Yes please make.it correct" then "**" | DONE | Standing tier order **Commercial < Military < Private**, held in later lineups and the fresh sim |

### 2.2 13 Nov 2026, 12:16–12:29 AM

| ID | Time (PT) | The request | Status | Evidence / what is still needed |
|---|---|---|---|---|
| D28 | 12:16–12:20 AM | Pulse/gate the laser with the top storage so light fires only on 0/1 changes; also asked about "normal light"; "Let's run it now" | DONE | §23.15, fig17, gating model; savings large on bursty traffic, tiny on random; in-stack heat almost unchanged. "Normal light"/LED judged unsuitable for per-layer colors — see D03 for the leftover alternate-embodiment gap |
| D29 | 12:29 AM | "" | DONE | Math recheck + optional gated step-up variants in §23.15; backups `prism-concept/backups/20261113-0030/` |

No further dated design decisions appear in the log until 16 Nov, 2:07 PM. Work in between (verification, lawyer-package v1, etc.) followed these decisions.

### 2.3 16 Nov 2026 — upgrades, GPU, ceiling, base, uses, fresh sim

| ID | Time (PT) | The request | Status | Evidence / what is still needed |
|---|---|---|---|---|
| D30 | 2:07 PM | "Can you think of any improvements …  … .?" | PARTIAL + QUEUED | v2/v3 peak-ceiling, 64 colors, power study, lawyer-package v2/v3, `SECTION23_20.md`. A **better shape** was only partly done: v2 compared tower outlines (4:1 rectangle won; hex −7%, round −11%). That is the beginning-design miss requested about at 9:47 PM. Full shape screen is Q7. Ceiling numbers were later refreshed in ceiling-v4 and the fresh sim. |
| D31 | 2:24 PM | "Implement all upgrades changes fixes everything." | PARTIAL | PDF patched and §§23.16–23.20 appended (`CHANGELOG.md`; backup `prism-concept/backups/20261116-pre-v3/`). **The main PDF is still stale** vs ceiling-v4, gpu-v5 and base-v6 (`FINAL-RECHECK` F3). Leftover PDF issues were partly fixed (margin typo, superseded "none is feasible today" text) but a later rebuild is still needed after the queued rerun, and only with the OK. |
| D32 | (same afternoon, §23.16) | Placement: towers **on top of the GPU vs around it** (follows "on the gpu or closer") | DONE | `prism_placement.py`, fig18, `SECTION23_16.md`; later packages use around + on-top mixes |
| D33 | (afternoon, §23.17) | "…" | PARTIAL + QUEUED | `SECTION23_17.md`, `prism_materials.py`, fig19. The named categories were screened. Diamond/Cu-diamond already in S3. **Bulk ceramics** (AlN, alumina, Si3N4, BeO, SiC packages, ceramic bases/spreaders/enclosures) were not treated as a class — only AlN/BN/diamond as filler powder. Shape work here was about material forms (foil, channels), not a component-shape screen. Q1, Q2, Q7. |
| D34 | (afternoon, §23.18) | " … Crestation shells … volcanic glass obsidian etc … ." | DONE for the question as asked; ceramics still a gap | `SECTION23_18.md`, `prism_heatreuse.py`, fig20. Honest result: very little power recovered at chip temperatures (Carnot ~12.6%, real TE ~2%). Outside-the-box list was screened. Gating (the idea) remains the big power cut. Ceramics still missed (Q1). |
| D35 | (afternoon, §23.19) | "" | PARTIAL + QUEUED | First lineup in `SECTION23_19.md` / `prism_lineup.py`; later rebuilt in base-v6 tiers and the fresh sim. requested again at 9:35–9:41 PM to rebuild after the new checks. Q4. |
| D36 | (afternoon) | " … ." | DONE, pending the queued rerun | `prism-concept/gpu-v5/GPU-v5.md` + sims; rechecked in the fresh sim §3. Will be refreshed by Q3. |
| D37 | (afternoon) | "." | DONE, pending the queued rerun | `prism-concept/ceiling-v4/CEILING-v4.md` + rack study; that rerun (D54) is in `FRESH-SIM-REPORT.md` §2. Will be refreshed again by Q3. |
| D38 | 4:17–4:21 PM | "[logB-4142]"; ""; "Yes **all 4 including rack**" (base, board, tray, rack) | DONE, pending the queued rerun | `prism-concept/base-v6/BASE-v6.md` and sims; fresh sim §3. Q3 will refresh. |
| D39 | 4:26–4:36 PM and later | Naming brainstorm (better names, memory+light, speed/ingenuity, cancel tachyon, company name not solely product-related; Wardlyte good for the chips) | WAITING / not a sim gap | `naming/NAMING-CHECK.md`. Chip-name pick still pending. Out of this audit's "do the missed design work" list except: brand names stay out of patent text (already followed in claim files). |
| D40 | 5:11 PM | [card@1609]"; keep a short satellite/orbital version; [logB-4157, logB-4148] | DONE | `improve-list/project-DECISIONS.md`; folded into `MASTER-IMPROVE-LIST.md` and `EMBODIMENT-USES.md` at the final recheck; base-v6 military outline updated in general wording |
| D41 | 5:28 PM (card; supersedes 5:23–5:26) | [card@1660]. Latch: all three placements as versions. [logB-4064]. Links: both as versions, everywhere preferred. [logB-4067] | DONE | Logged and applied in base-v6; 6:18 PM confirmed the preferred picks (D46) |
| D42 | 5:30 PM | Once all is said and done, recheck everything — maths, designs, cost and profit, the chart, sims, tests, manufacturing, all angles | PARTIAL + WAITING | `FINAL-RECHECK-2026-11-16.md` done for the pre-fresh-sim state. Fresh sim is a further recheck. A **final** all-angles recheck is still later in the work order, after drawings, claims, final prior art and the full breakdown package. |
| D43 | 5:41 PM | "" | DONE | base-v6 interference check; fresh sim carried it |
| D44 | 5:42 PM | "" | DONE as a whole-system check; some items remain lab-only | base-v6 `system_check_v6` (thermal, power, timing, latch, BER, failover, control, mechanical, manufacturing, yield, test, reliability). 46 lab-only items remain on `LAB-PROOF-LIST.md` — that is expected, not a missed sim. |
| D45 | 6:13 PM | Whenever selection open "choose all": do them all, **and** find best-in-slot (no feasible room for improvement), the cheapest/fastest tier, and as many in-between layers as are warranted | PARTIAL + QUEUED | Applied in base-v6 combination tiers. Rebuild after ceramics/shapes/rerun is Q4. Standing rule remains. |
| D46 | 6:18 PM | [card@1721, logB-4088]. **[logB-4070].** [logB-4082] | PARTIAL | Preferences applied in base-v6 (both builds listed there). **Fresh sim dropped the 16-site build as a separate listed option** ("no longer exists"; optimizer picked 12 sites; `FRESH-SIM-REPORT.md` §§3 and 12 item 6). That conflicts with the "list both." **Need:** in the queued rebuild, list both again as embodiments — 16-site package maximum and 12-site rack-best — even if 12-site is preferred. Big silicon base stays claim-breadth only. |
| D47 | 6:46 PM | "[card@1764]"; LLC signs deals directly, LOI only if necessary | DONE for this pass | Applied in `FINAL-RECHECK` §3.1 and BASE-v6.md. Pricing model per buyer type is still the to confirm later (recheck §6). Not a beginning-design miss. |
| D48 | 7:09 PM | Mark every improve-list item IMPROVE vs REINVENT; save that as a standing rule; "**" | DONE | `MASTER-IMPROVE-LIST.md` (14 REINVENT picks kept, D55); CPU is use 8, REINVENT; CPU sim in fresh sim §6 (D54) |
| D49 | (also standing, from the improve-list request) | List of things the methods can improve, " a top 10/20/50; "**always list each use explicitly**" | DONE | `MASTER-IMPROVE-LIST.md`, `EMBODIMENT-USES.md`, `top50-money-potential.png`. Older top10/top20 charts are stale (`FINAL-RECHECK` F6) but the top50 chart is current as of the fresh sim re-sort. |
| D50 | 7:55 PM | "[card@1817] all 14 reinvent picks"; "**Wait for my go before drawings**" | DONE, plus WAITING on drawings | Fresh sim §§2, 6, 4a; improve list re-sorted. Drawings have not started — correctly waiting. Do not start drawings until go, and not until Q1–Q7 and the rerun are in. |
| D51 | 8:09 PM | Treat Asian and other foreign sources as possibly unavailable; plan an **all-US option** wherever possible; flag needed inventions | PARTIAL + WAITING | Fresh sim §8 has a component-by-component US/foreign table, all-US cost/yield/time, and a list of gap-closing invention *candidates* (none started, correctly). The fuller all-US plan belongs in the pre-lawyer breakdown package (W5). Nov 27, 2026 gallium/germanium deadline is flagged in the fresh sim, not yet on a reminder list in this audit. |
| D52 | 8:49 PM | "?" | DONE | Fresh sim §9; vents at package/board/tray/rack; claim "one or more levels." Ceramic enclosure versions are Q1. Enclosure *shapes* are Q7. |
| D53 | 8:53–8:54 PM | Iterate each design to the limit; keep small tweaks that broaden a claim or block a workaround, even under 1% | DONE | Fresh sim §§10 and 12 |
| D54 | (fresh sim pass itself, the earlier rule) | A complete fresh sim, nothing reused, with second-method checks, before drawings | DONE, but see Q3 | `FRESH-SIM-REPORT.md`, snapshot `FRESH-SIM-output-snapshot-20261116-212755.tgz`. Second-method checks in §11. Shared RNG stream found, not fixed — Q3. |
| D55 | 9:32–9:48 PM | Ceramics; checklist so things are not missed; fix randomness and rerun; best/mid/cheapest of every tier and a spread table; Gen-3/Gen-4; increase and decrease versions; shape check for everything, because that belonged at the beginning; "" | QUEUED + this audit | Q1–Q7, plus the PARTIAL / NOT DONE list in §3 |

### 2.4 Standing process requests that affect the design (not beginning-sim gaps)

| ID | Request | Status |
|---|---|---|
| W1 | Work order: (1) prior art — first pass done; (2) thorough sims + second-method checks, before drawings — in progress, Q1–Q7 still open; (3) drawings, maxed — WAITING for the go; (4) strongest/broadest claims — WAITING, after drawings; (5) final fuller prior-art search on finished claims — WAITING; (6) full breakdown package (specs, schematics, cost/profit every component and tier, licensing, sales, marketing, buyers, US vs foreign, geopolitical risk, all-US option, flag needed inventions, easy language) — PARTIAL progress in fresh sim §§4, 7, 8, WAITING for the formal package; (7) final all-angles recheck and plan revision — WAITING; (8) book counsel at the earliest Calendly slot and add reminders — WAITING | See status column |
| W2 | No demo required; file first, then buyers under NDA; buyers fund lab proof | Standing; lab-proof list exists (`LAB-PROOF-LIST.md`) |
| W3 | Brand names out of patent text; military general wording; the ideas vs "implementation options"; log decisions verbatim; nothing filed/paid/sent without OK; never mention health in outgoing messages; free/cheap first; backup before edits; accuracy over speed | Standing; followed in the files reviewed, with the backup miss in M7 below |
| W4 | Claims strongest and broadest, but only after drawings | WAITING — v3 draft claims exist (`lawyer-package/v3/01-CLAIMS-v3.md`) and must be rebuilt after the queued work and drawings, not treated as final |
| W5 | Smart milestones: snapshot + encrypted phone backup only after sims, drawings, claims, and the lawyer package | WAITING — sim-pass snapshot exists; phone-backup refresh needs the OK on the Drive step |
| W6 | Professional prior-art follow-ups already flagged: full MEMSYS 2019 (Werner et al.; full text blocked), open US12019354B2, counsel to see US4497068A and US4236256A, final search after claims | WAITING / counsel; not a beginning-design sim miss |

---

## 3. PARTIAL and NOT DONE — what each needs

This is the action list, not counting items already finished or correctly waiting for drawings/counsel.

### 3.1 Must be done in (or immediately after) the running job

1. **Ceramics (Q1) — QUEUED.** Test ceramic classes for base, spreaders, enclosure, and rugged/space versions; second-method check; US supply; claim breadth. This was a beginning-design materials miss.

2. **Options-coverage checklist (Q2) — QUEUED.** All material classes, cooling, packaging, optics, supply. Write a reason for anything skipped. Flag any other untested option the checklist turns up and test or queue it.

3. **Randomness fix and full rerun (Q3) — QUEUED.** Independent streams (or equivalent) so every number repeats exactly. Old-vs-new table of every main number. New output snapshot. Do this after ceramics so the rerun includes ceramic results. Then fold in the shape-screen and tier rebuild, or rerun once all of those are in — do not leave two conflicting "final" number sets.

4. **Rebuild every tier, best / mid / fastest-cheapest, plus a best-option spread table (Q4) — QUEUED.** Apply the 6:13 PM standing rule on the *new* numbers.

5. **Gen-3 and, if useful, Gen-4 (Q5, Q6) — QUEUED.** Projected ranges, not proven sims. For claim breadth and a buyer roadmap.

6. **Higher and lower versions (Q6) — QUEUED.** Add cut-down / budget / small-device / partial builds, and any extra mid or premium steps that open money or claims. Keep older families as licensable embodiments (D26).

7. **Full shape screen of every component (Q7, and the leftover of D04 and D30) — QUEUED.** Prism body, light paths, latch, towers (including honeycomb arrangements, hollow cores, honeycomb cooling), chips, base, wiring, spreaders, cooling channels, vents, case, board, tray, rack. Keep the winner; write other good shapes (hexagon, honeycomb, hollow hexagon, round, etc.) into the claims as alternates. No shape is selected; do not invent a selection — recommend and wait.

8. **[logB-4070] (D46) — PARTIAL, not currently queued by name.** The fresh sim merged them into one 12-site build. The rebuild must **list both as embodiments** again, even if 12-site is the preferred rack build.

9. **LED / "normal light" as an alternate source embodiment (D03, D28) — PARTIAL, not currently queued by name.** Keep a laser/comb preferred path if that is still best, but do not drop the original LED preference from the embodiment set without a written checklist reason. Add this to the options-coverage checklist.

10. **Prism location alternates (D10) — PARTIAL, confirm in the running job.** Hybrid shaft-then-edge is the preferred route. In-layer, shaft-only and edge-only should stay claimed as alternates.

11. **Correct the Singapore/Malaysia supply note and the old GB200 ratios in the source documents — PARTIAL / awaiting the OK to edit those files.** The fresh sim itself uses Vera Rubin NVL72 (6.17 TB/s per kW) and treats Singapore and Malaysia as licence-required since the 16 Nov 2026 BIS rule. These two source files were only flagged, not edited: `research/MARKET-SUPPLY-2026-11-16.md` still calls Singapore/Malaysia friendly; ceiling-v4 / some older docs still use GB200 NVL72 (4.36 TB/s per kW, ratios ~41% too high). Both corrections were going to be requested in the same decision as the randomness fix; only the randomness fix was expressly answered "Yes, fix the randomness and rerun." **Need:** the OK, then edit those files (backup first), or include the edits in the post-rerun doc update if the owner already meant "fix the leftover flags too."

### 3.2 Still open, but later in the agreed order (do not jump the queue)

12. **Main concept PDF leftover / stale vs later work (D31) — PARTIAL.** Rebuild only after the queued sims and only with the OK. Also leftover: older top10/top20 charts are stale; keep or replace at the next chart milestone.

13. **TFLN claim wording ("a few TFLN switches" vs hundreds of modulators) — PARTIAL.** Flagged in the 12 Nov verification report; a wording fix was pending the owner and the lawyer. Handle in the claims phase after drawings, not by silently changing the invention.

14. **Latch-cell physical structure — OPEN QUESTION.** it is not specified how each hold-until-changed cell is built (optical latch, photonic SRAM, photoswitchable, phase-change, etc.). Safer to claim placement and "emit only when the held value changes," and list cell types as implementation options, unless selection open one.

15. **Full breakdown package, final prior art, final claims, final recheck, book counsel, milestone backup — WAITING.** Some cost, profit, all-US and buyer-pricing work is already in the fresh sim and base-v6; the formal package comes after drawings and claims.

16. **Chip / company name pick — WAITING** on the owner (`naming/NAMING-CHECK.md`).

17. **Reminders for the 27 Nov 2026 gallium/germanium supply deadline** (11 days from the fresh-sim write-up). Not a design miss, but it was flagged and should be scheduled if not already.

---

## 4. Mistakes so far

Each entry is a process miss found in the transcript record, the decisions log, or the files. The aim is to stop repeats, not to relitigate numbers.

| # | Mistake | What went wrong | Cause | Safeguard that prevents it |
|---|---|---|---|---|
| M1 | **Ceramics never tested** in the first materials/sims passes, even after a materials question that named metals, dust, liquids, foils, mud, dirt, shells, obsidian, etc. | A known class for hot, rugged chips (AlN, alumina, Si3N4, SiC, BeO, ceramic packages/bases/spreaders/enclosures) was left off the list. Only ceramic *powders* as fillers appeared in §23.17. | The materials screen followed the named examples instead of a complete material-class checklist. "Maxed" was declared without a coverage pass. | **Options-coverage checklist at the start of every design/sim round** (all material classes, cooling, packaging, optics, supply). Skip only with a written reason. Plausible gains must be screened before calling a design maxed. (Standing rule, 16 Nov 9:32 PM.) |
| M2 | **Shapes tested only as tower outlines, and not at the start of design.** | The first design sentence asked for a "shape appropriate prism." The 2:07 PM ask included "even if a better shape." Only single tower outlines were compared (4:1 rectangle +25% edge; hex −7%; round −11%). Honeycomb arrangements, hollow cores, and shapes of the prism, latch, base, board, tray, rack, spreaders, channels, vents and case were not done. No shape had actually been selected; that was not logged clearly until requested. | Shape was treated as a later optional study, not as a beginning-design step for every part. | Checklist includes **shapes of every component** as step one of every design round. Recommend a winner; claim alternates; do not imply the owner already chose. |
| M3 | **No Gen-3 (or higher) family.** | Only Gen-1 and Gen-2 (today / near-term / ceiling) existed. The owner reasonably asked "why no Gen 3 etc anymore?" — it had never been added, not dropped. | Version map stopped at two generations without a "future claim-breadth / roadmap" slot. | **Version checklist:** at least one forward generation (Gen-3/Gen-4 concepts as projections) and cut-down / mid / premium SKUs whenever they widen claims or buyers (the 9:43 PM rule). |
| M4 | **Ratios used the outdated GB200 NVL72 rack** (576 TB/s at 132 kW = 4.36 TB/s per kW) after a newer public rack existed. | ceiling-v4 (and some downstream "× NVL72" figures) were ~41% too high vs Vera Rubin NVL72 (1,400 TB/s at 227 kW = 6.17 TB/s per kW). base-v6 already used Vera Rubin; files disagreed. | No "newest competitor reference" check at the start of a pass. Two references lived in different folders. | Checklist item: **name the current public competitor reference and use it everywhere**, or label each figure with its reference. Re-verify at the start of every sim pass. |
| M5 | **Shared random-number stream** in the optical-link model. | A cell's result depended on how many random draws came before it (~±0.2–2.8%, some cells up to ~±3%). Numbers were not strictly repeatable or independent. Found in the fresh sim; not fixed there because fixing it shifts every number. | Seed/stream handling was not part of the second-method checklist. | **Second-method / repeatability check:** every cell uses an independent stream (or a fixed key); rerun must bit-match. Fix and rerun before drawings (Q3). |
| M6 | **Wrong Singapore / Malaysia supply note.** | `research/MARKET-SUPPLY-2026-11-16.md` still lists both as friendly assembly. The 16 Nov 2026 BIS rule requires licences for advanced chips to Indonesia, Malaysia, Singapore, Thailand and Brazil (unless a US-parent end user). Flagged in the recheck and fresh sim; **source file still not edited**. | Research file had a different owner/scope; a same-day rule change was noted in later docs but the original file was left stale. | When a legal/supply fact changes, **update every file that states it** (backup first), or put a single dated "current rule" note that all docs point to. Do not leave a known-wrong file as the research home. |
| M7 | **Lineup (and other model outputs) regenerated in place without a backup.** | On 16 Nov, between 2:08 and, lawyer-package scripts imported model modules that write on import. These were overwritten in place, with **no backup**: `prism_lineup.json` and fig21, `prism_materials_results.json` and fig19, `verification/combos_results.json` and chart9, `maxw_results.json`, `gating_results.json` and fig17. No git, no `.bak`, no snapshot of those originals. A later isolated rerun showed the nine files were byte-identical (seeded models, unchanged scripts), so **values did not change — only timestamps**. That was luck, not a guarantee. | Import side effects; backup-before-edit rule was not applied to script outputs; no write-on-import guard. | **Backup before any regeneration.** Models must not write on import. Lawyer scripts now import through `lawyer-package/v3/sandbox.py` (a /tmp copy). One owner per file; no two jobs share an output path. (`CHANGELOG.md`; mistake-prevention protocol.) |
| M8 | **Main concept PDF left stale, with leftover wrong text.** | After many later passes (ceiling-v4, gpu-v5, base-v6, fresh sim), `CONCEPT-PRISM-OPTICAL-STACK.pdf` still predates them (`FINAL-RECHECK` F3). Earlier leftovers included a 15.6% vs 15.5% military margin typo and stale "None is feasible at today's DRAM energy" wording on older pages. Some of those were patched 16 Nov afternoon; the PDF is still not the live number set. | Incremental section files were faster than rebuilding the long PDF; "do not edit the PDF" constraints in later jobs left it behind. | After each **milestone** (sims, drawings, claims, lawyer package), rebuild or clearly stamp the main PDF "superseded by [folder]." Never leave superseded headline numbers in the public-facing private package without a warning on page 1. |
| M9 | **File-attachment / zip delivery to the phone.** | The phone app cannot save zips from chat, so an encrypted backup could not be delivered in-thread. Workaround: two password-locked zips (inventions and legal) via a temporary private Drive folder, then the folder was moved to Drive trash (auto-empties in ~30 days). That is a process stumble, not a design error, but it blocked a standing backup path until it was figured out. | Assumed chat file attach would work on the Android phone. | For future milestone phone backups: **temporary Drive folder, then trash it, with the OK on the Drive step first.** Do not send invention zips in chat. |
| M10 | **ceiling-v4 results were saved before a 15:31 Monte-Carlo fix, then used downstream.** | `ceiling_v4.json` is from 15:28. Current code changes Gen-2 ceilings by about +10% and some rack cells by up to 4.6%. gpu-v5 and base-v6 were built on the older, more conservative saved chain, which is internally consistent but not the current ceiling code. Found in `FINAL-RECHECK` F1. A later ceiling-v4 rerun was made in the fresh sim. | Results were treated as frozen while the script was still being fixed; no "code and saved JSON must match" gate. | After any model fix, **re-run the whole downstream chain** or pin the exact script version next to the JSON. A hash/version stamp in the report. Fresh-sim-style one-chain runs. |
| M11 | **First power model was non-physical; DRAM array power was left out.** | Section 21 headline heat (~8.5–18.4 W) did not match a bottom-up check (~97–218 W at 6.0 dB). Found in `verification/REPORT.pdf` the same evening (12 Nov, ~10:21 PM) and corrected in §23 after requested to bring the heat down. | The headline model was not given a second-method / bottom-up check before being written into the family. | **Second-method check before any number becomes a headline.** Mistake-prevention protocol: frozen snapshot, one owner per file, second-method checks, cross-checks, decisions logged first. |
| M12 | **"A few TFLN switches" wording overran the real count** (hundreds to more than a thousand modulators). | Verification flagged it; a claim-wording fix is still pending the owner and the lawyer. | Engineering shorthand was left in text that could be read as a claim limitation. | Do not put unverified quantity words ("a few," "simple") in claim-facing text. Flag and fix in the claims phase (item 13 above). |
| M13 | **Small number and doc slips that had to be cleaned in the recheck.** | Examples: Private premium 14,336 bits quoted as 33.4 TB/s (only the 14,848 max is 33.4); tiers_v6 tie-break picked the rx latch over the preferred hub latch on rounding noise; second-method rack check used floored values; figB5 stale; `|` inside markdown tables; improve-list "3.2–16.4×" mixed a rack-best figure into the tier span; use 20 dropped out of the plant list; top-50 labels clipped; 5:11 PM use decisions and IMPROVE/REINVENT marks applied late; two NVL72 references in different folders (see M4). | Fast iteration; generators and hand text drifted; decisions applied after, not before, some writes. | Log the decisions **before** work uses them. Generated tables must trace to JSON. Cross-check before a number reaches the owner. One current chart; label or retire stale ones. |
| M14 | **Declaring the design "at the ceiling" or "maxed" while whole option classes were still untested.** | Ceramics, full shapes, and later generations were still open when peak/ceiling language was already in use. termed this out: those checks "were supposed to be in the beginning design part." | No mandatory coverage gate before "best" / "ceiling" / "zero room for improvement" language. | Do not use "best in slot" or "ceiling" until the checklist in M1–M3 is complete for that round, or clearly say "ceiling within the options tested, with these classes still open." |

**Safeguards already in force (keep using them):** frozen snapshot at the start of a job; one owner per file; no two jobs on the same path; backup before edits; second-method checks; cross-checks before the owner sees numbers; decisions logged verbatim first; implementation options labelled; options-coverage checklist at the start of every design round; sandbox imports for lawyer scripts; wait for the go before drawings; nothing filed, paid or sent without OK.

---

## 5. Short answer to the 9:48 PM question

"Is there anything else from then [the beginning design phase] not being done? If so please do."

**Yes — and most of it is already in the running job.** The beginning-design gaps are: ceramics and a full material-class list; a shape check for every part, not just tower outlines, including the "shape appropriate prism"; Gen-3/Gen-4 and other higher/lower versions; then a rebuild of best / mid / fastest-cheapest with a spread table; plus the randomness fix and rerun so the new work has clean numbers.

**Also restore or confirm, because they are not named in the queued list:** list both the 16-site and 12-site builds again; keep LED/normal-light and the three prism locations as alternate embodiments; and, with the OK, correct the Singapore/Malaysia research file and the old GB200 ratios in the leftover source docs.

**Correctly not started yet:** final drawings, final claims, final prior-art pass, full lawyer breakdown package, booking counsel. Those wait for this job, then the go.

---

*End of audit. No design files were modified.*

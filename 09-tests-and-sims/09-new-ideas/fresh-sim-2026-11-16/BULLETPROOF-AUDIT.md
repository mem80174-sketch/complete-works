# Bulletproof audit: coverage, second checks, claim-readiness and residual risks (PRIVATE)

**What this is:** project asked at 12:29 AM, 17 Nov 2026: "…"
- **Written:** 17 Nov 2026, about 12:45 AM–. **Updated:** 17 Nov 2026, (§34 approaches, inventorship split, trade-secret file). **Updated:** 17 Nov 2026, (product ladder, rows 62–63). **Updated:** 17 Nov 2026, (Gen-2.5 projection, Gen-5 concept, C/M/P labels and fill, sell/license count, total + per-kW tables; rows 64–66). **Updated:** 17 Nov 2026, about 2:32– (C/M commercial rack × and Gen-3 mid/high + Gen-4 C/M; factory §26 confirmed intact; rows 67). **Updated:** 17 Nov 2026, about 2:53– (T1/T2 cited enclosure budgets; recheck of the 8 non-passing physics checks; lab item 92; row 68). **Updated:** 17 Nov 2026, about 3:09– (T2 bigger-power / smaller-chip / both screen, not a pick; row 69). **Updated:** 17 Nov 2026, about 3:15– (the laser alts / top-power drop; 120 V, dryer, USB/barrel; all three chip-count variants; row 70). **Updated:** 17 Nov 2026, about 3:43– (smaller/fewer stacks + fabric keep/shrink/drop combined screen; row 71). **Updated:** 17 Nov 2026, about 4:09– (drawings phase started; preferred-embodiment set FIG. 1–30; row 72). **Updated:** 17 Nov 2026, about 9:29– (decisions round after 9:18 / 9:28 AM; 1,080-bit range; inventorship (a)/(b)/(c); counsel booking paused; row 77). **Updated:** 17 Nov 2026, about 9:36– (D3 transcript amend: hollow shape (a), claim 20 (b), claim 21 timing note; row 78). **Updated:** 17 Nov 2026, about 9:49– (recheck, low-width ladder, US/allies/global counts; row 79). **Updated:** 17 Nov 2026, (full-text inventorship: claim 20 to (a); row 80). **Updated:** 17 Nov 2026, about 12:13– (v5 claims 153–165, combo sweep, FIG. 37–39; row 87).
- **Not legal advice.** Nothing was filed, sent or published.
- the ideas are the. project-tooling additions are implementation options. Inventorship is for counsel.

## What this means for you
- **Nothing is filed yet.** In the US, the first person to file wins. No sim, check or audit protects an idea until a patent application that describes it is filed. **The single biggest step toward "bulletproof" is getting counsel to file soon**, with everything below in the spec.
- **No claim can be made truly "untouchable".** Examiners, prior art and courts decide what holds. What we *can* do is close gaps: describe every idea and range, back each range with numbers, and keep fallbacks as claim alternates. That is what this audit checks.
- **Coverage:** every idea you raised from 12 Nov to now is mapped below to a sim result and a planned claim or embodiment. There are **17 claim-wording gaps** (G1–G16 plus G5b, §3). They are easy to close, but only counsel should change claim wording. Example: your 2,000-bit width sits below claim D1's 2,048-bit floor.
- **Math and physics:** 35 independent second checks. 27 pass and 3 are order-of-magnitude reports. The 5 that "fail" are real design limits, not math errors. **Rechecked 17 Nov 2:53 AM** (`results/physics_recheck_8.md`): the arithmetic of all 8 non-passing checks was recomputed independently and matches; no model number was changed. Fallbacks for T4-vs-EMIB-T (T3 size or glass panel) and the 47° LN face (Si or mirror primary; F1; lab 62/74) are confirmed. Preferred-embodiment drawings can start under the rules in that write-up; the set is not claims-ready until counsel closes G1–G16.
  - 3 cases: glass prism faces get no TIR next to coolant or underfill
  - 1 case: LN faces fail with underfill at 1.6
  - 1 case: the T4 package is bigger than Intel's announced EMIB-T maximum

  One more note: two beam sizes in the parallel job need one stated value per interface.

---

## 1. Coverage matrix: every idea → sim result → planned claim / embodiment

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

### 1a. Core optical memory (12–13 Nov)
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

### 1b. Base, package, rack (16 Nov)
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

### 1c. Environment, physics and process ideas (16–17 Nov)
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
| 55 | 1:12 / 1:23 AM | Trade-secret vs patent standing rule | J | `TRADE-SECRET-vs-PATENT.md`; §26.3 | Counsel confirms the line before filing | G12 |
| 56 | 1:23 AM | Peak-study wording fix (rectangle gain = side-wall cooling) | J (direction) | PEAK-CEILING-STUDY rank 12; CORRECTIONS row 16 | Spec wording only | — |
| 57 | 1:23 AM | Sound / frequency, solar, safe endothermic analogs (not explosives) as *the* approaches toward 95–105 °C towers | J (mechanisms); goal from A | §34.1: shade/OSR 1,064→960 m²/MW at 45 °C (−40 % vs plain); PCM already in 0.839 factor; phononic insulation / thermoacoustic / explosives skipped | Claim the mechanisms; do **not** claim them as a complete 95–105 °C cell rating | **G13** |
| 58 | 1:25 / 1:29 / 1:41 AM | Magnets, all 15 combos, pumps/rotors (MHD, bearings, piezo pumps, pulsed-electric rotor); combustion ring | J (direction) | §34.2: MHD and mag bearings kept; magnetocaloric, harvest-as-power, piezo *pumps*, combustion skipped | Embodiments (MHD, bearings, latch-timed rotor drive) | G13 |
| 59 | 1:29 / 1:30 AM | Animal-store materials; magnetic shielding options and worthwhile combos | J | §34.3: down/tallow Earth-store only; skins skipped; distance+yoke+Halbach kept; superconducting shields skipped | Range / embodiment language; Earth-only animal alternates | — |
| 60 | 1:32 / 1:37 / 1:38 AM | Field-to-energy; coupled heat/power loop; battery/storage "like on the HBM chips" | J | §34.4: static fields are not free energy; Earth CHP can cover pumps at 45–60 °C (37–66 vs 25 kW/MW, A); space heat-engine skipped; **no prior on-HBM-chip battery quote found**; tray/rack hold-up kept in the 5:28 PM style | Earth CHP + latch-predicted hold-up; do not invent an on-HBM battery claim | G13 / G15 |
| 61 | 1:43 AM | Spinning parts and power-line harvest in all combos; "do we beat all competitors?" | J | §34.7: 16.8× VR unchanged by tonight; space radiator −40 % vs plain at 45 °C is a modest real edge; no new edge over Natick | Honest comparison in the spec; no new × VR claim | — |
| 62 | 1:48 AM | Product ladder: levels from components to full equipment, cheapest-fast at the bottom, max possible | J | `PRODUCT-LADDER.md`; report §36 | Commercial / licensing plan; not a new claim group | — |
| 63 | 1:54 AM | Add more gens where appropriate; as many variations as improve options or claims; tell the wins in detail | J | `PRODUCT-LADDER.md` §§8–10: existing horizons only; later 2:10–2:18 AM work added Gen-2.5 as a projection and Gen-5 as a concept (rows 64–66); variations catalog; WINS W1–W18 and B1–B22 | Same; claim-range value of alternates already in G-list / §31 / §25 | — |
| 64 | 2:10 / 2:13 AM | Add Gen-2.5 and/or Gen-5 if worth it; confirm C/M/P = Commercial / Military / Private, worst to best | J | Gen-2.5 projection (`sims/gen25_projection.py`, same Gen-3/4 method): P square 15,814.7 TB/s @ 103.8 kW, 152.4 TB/s per kW, rack est. 21.4×; best hollow+pin 16,473.6 TB/s, 21.5× (needs invention + CFD). Gen-5 concept only, **no numbers**. C/M fill for the 36 commercial SKUs in `results/cmp_fill.md`. Label fix: C is not a cut-down | Projection / concept / labelling; not a new physics claim | — |
| 65 | 2:15 AM | Max combo of sell/license options from the whole stack down to components; why do TB/s look low? | J | `PRODUCT-LADDER.md` §12: formula + realistically deduplicated **164** offerings. Inflated 108 × 5 × 8 × 4 = 17,280 is not a catalogue. Headline TB/s = P; C/M lower by design. 14,597.7 / 16.8× unchanged | Commercial count only; no new claim group | — |
| 66 | 2:18 AM | Per kW and the total as well, for each C/M/P and every gen including Gen-2.5 | J | `PRODUCT-LADDER.md` §11 and `results/cmp_perkw_tables.md`: total TB/s, TB/s per kW, × NVL72 on total (÷ 1,400) and on per-kW (÷ 6.17), plus rack × where modelled. C/M for Gen-3 mid/high and Gen-4 remain not modelled | Arithmetic on existing sim outputs; no new physics | — |
| 67 | 2:32 / 2:35 AM | Why aren't C/M rack and Gen-3/4 C/M modelled yet; what happened to the earlier reactor and factory work; add nuclear as heat or power to the methods if it helps; keep nuclear separate and ensure it's all the | J | C/M commercial rack × now run with the same method as published P 16.8× (`sims/cmp_rack_x.py`): headline Gen-2 Best T4 C **13.2×** / M **15.7×** / P **16.8×** (11 / 9 / 7 pkgs). T1/T2 still unmodelled — missing input: `RACK_KW` has only T3 and T4. Gen-3 mid/high and Gen-4 C/M filled via `family` / 0.868 (`gen34_cmp_projection.json`); P matches `gen3_merged.json`; Gen-4 high hollow 20 % still infeasible. Factory §26 intact. Site-level power/heat screen (pointer only): `../reactor-and-portfolio/NUCLEAR-POWER-HEAT-SCREEN.md`. No wording added to claims or chip drafts. | Commercial rack math and existing projections only; no new physics; nuclear stays in its own folder | — |
| 68 | 2:53 AM | do: define T1/T2 enclosure power budgets from public references and compute C/M/P ×; recheck the 8 of 35 physics checks that do not pass, including T4-vs-EMIB-T and the 47° LN face; flag claim-scope rather than changing it | J | T1 = 1.8 kW (Dell XR5610 / XR8000r 1800 W at 200–240 VAC); T2 = 2.2 kW (Dell Precision 7960 2200 W at 181–240 VAC; HP Z8 Fury G5 2250 W class). Same rack method, AC wall chain. Gen-2 Best T1 C/M/P **4.0× / 4.4× / 4.9×** (1 pkg). T2 fits **0 pkgs** at 2.2 kW (needs 2.42–6.60 kW for 1 pkg, arithmetic only). 8-check recheck: no math errors, no model changes; fallbacks confirmed; lab item **92** added; `results/physics_recheck_8.md`. G1–G16 still flagged. | Enclosure classes cited, not invented; physics recheck only; claim wording not edited | — |
| 69 | 3:09 AM |  | J | Three-route idea is the. Screen (not a pick) in `results/t2_routes_screen.md`. Cited NEC continuous 1.44/1.92/2.88/3.84/5.76 kW plus already-cited deskside PSUs. Full T2 still 0 pkgs at 2.20–2.25 kW; Gen-2 Best T2 Private first fits at **3.84 kW, 1 pkg, 7.3×**. T1 chip in the box: Gen-2 Best Private fits **1.44 kW, 1 pkg, 6.1×**. Questions listed for the owner (outlet class, package size). Hook-ups are implementation options (review) until choice open. G2 still flagged. | Existing packages and cited public limits only; no new physics; no design picked; claim wording not edited | — |
| 70 | 3:15–3:24 AM | Drop what causes the most power with my laser alts or remove the best thing(s); keep it mine; ask if need be. Then: normal office/home outlets, dryer, USB or power jack for laptops; chip size/count — all 3 for coverage; workstation and edge C M P, keep mine | J | Power-cut idea, hook-up set, C-then-M-then-P order, and all-three chip-count variants are the. Screen in `results/t2_power_cut_screen.md`. Only already-logged the laser alts applied (LED; 13 Nov pulsed/gating). Gen-2 Best T2 Private + 10% bursty gating: wall 2.44 kW, min AC 2.69 kW — still no 120 V fit; first AC fit 2.88 kW at 9.7×. T1 fits 1.44 kW at 6.1× (P); two can fit 1.92 kW on C with that gating (87.5 TB/s, 7.5×). LED does not cut T2 wall at the 2.0 kW cap. No wall-modelled T1/T2 fits USB PD 240 W or the 150 W cap. GPU-removal has no product knob (question). USD not modelled for T1/T2 (cost index used). G2 flagged. | Existing knobs and saved cells only; ev gating only when reconstruct matches stored pkg kW; no design picked; claim wording not edited | — |
| 71 | 3:43–3:46 AM | Laptop: smaller and/or fewer stacks for USB-C PD and the 150 W cap; workstation: smaller and/or fewer HBM, GPU stacks and towers for 120 V; then best combos of those ideas; then try all of keep / shrink / drop of the fabric and combine 1, 2 and 3 | J | Combined screen, not a pick, in `results/t2_small_stacks_screen.md`. Speed-max of the full set is often 60 W t5b A + fabric drop + 10% bursty (labelled, not a chosen SKU): USB 100 W no G2-free fit; 150 W P **10.1 TB/s, 11.1×**; USB 240 W P **20.1 TB/s, 13.8×**; 15 A P **103.9 TB/s, 11.9×** (keep fabric matches TB/s); 20 A P **160.9 TB/s, 13.8×**. Conservative T1 GPU + fabric keep + 50% bursty: 15 A P **58.1 TB/s, 6.6×**. t5b verify with Best-T2 knobs: 10.4 TB/s @ 147 W, 4,608 bits — not a replacement of 9.6 / 143 / 3,072. Q3 screened, not decided. G2 flagged. | Existing knobs plus labelled NET_RATIO scale / netk=0 and t5b A GPU cases; no design picked; claim wording not edited | — |
| 72 | 4:09 AM | Go on drawings | J | Preferred-embodiment filing-prep set in `drawings/` (`DRAWINGS.pdf`, 30 sheets, FIG. 1–30 including 17A/17B; SVG + PNG + index + consistency check). 2:53 AM rules applied. Dimensions are EXAMPLES; ranges for coverage; trade-secret recipes and thresholds not drawn. Nuclear not drawn. Consistency check **PASS** (`drawings/CONSISTENCY-repository-notes`). G1–G16 still flagged. No claims written. Nothing filed. | DRAWINGS-v3-KEY figures needed, plus later embodiments (radiator, BIST, environments, small-stack variants, C/M/P). Lawyer / draftsperson review before filing. | G1–G16 still open; not claims-ready |
| 73 | 4:20–4:35 AM | Visual QA of the 30-sheet drawings set: proportions, leaders, overlaps, overprints, sheet notes, 1.84 | J (drawings already authorised 4:09 AM); visual errors caught on review | First consistency check was text/number only. Visual pass in `drawings/VISUAL-QA.md`. FIG. 4 / 5 / 13 and the rest of the 30 PNGs were opened and fixed in `make_drawings.py`. Limitation notes live in the index/spec, not on the sheets. Residuals listed in VISUAL-QA.md. G1–G16 still flagged. No claims written. Nothing filed. | Existing specification numbers only; no new millimetre sizes; no fabric/GPU/SKU pick | G1–G16 still open; not claims-ready |
| 74 | 4:38–4:49 AM | Final checks, ranked top list, financials, market/licensing map (set order cited as 2:42 AM) | J (set order; 4:06 NDA-only trade secrets; 4:07 nuclear pointer — substance recorded, verbatim not recovered) | Write-up: `FINAL-CHECKS-2026-11-17.md` (22 PASS / 0 FAIL / 1 FLAG / 3 INFO). Ranked list: `TOP-LIST.md` (177 rows = 164 + 5 factory sub-licenses + 8 NDA TS packages). Fees and royalty neighbourhoods: `FINANCIALS.md`. Path and field/territory menu: `MARKET-MAP.md`. Documentation-only ladder fixes (no model change). G1–G16 still flagged. No claims written. Nothing filed. | JSON re-derivation; USPTO fee schedule opened 17 Nov 2026; cited draftsperson and royalty sources in FINANCIALS.md | G1–G16 still open; not claims-ready |
| 75 | 4:51–5:00 AM | Claims draft for counsel review (one application; nuclear excluded) | J (2:42 / 2:44 / 4:07 AM verbatim now in the idea log) | Draft in `claims/CLAIMS-DRAFT-v1.md` + `claims/CLAIMS-NOTES.md`. Independents 1–14 on HoldGate, latch-driven gating, latch-activity predictive control, and TwinPath (apparatus, method, system) plus tower and package. Dependents close G1–G16+G5b where the spec supports them; G2 floors are both presented, not chosen. Manufacturing methods at teaching level only. Inventorship flags and workarounds are in the notes. Nothing filed. | Spec + drawings + audit §3 only; no new matter invented | Draft for counsel; not filed; G2 and several implementation-option elements left as questions |
| 76 | 5:00–5:05 AM | Covered-enough readout prior to counsel (intake, not the lawyer) | J (2:42 / 2:44 AM verbatim) | `COVERED-ENOUGH-READOUT.md`. Honest strength ratings; fee/restriction/provisional options not chosen; workarounds; inventorship framed as problems; lab vs paper; legal flags; counsel cheat sheet. counsel not contacted. Nothing filed. | Existing claims draft, 16 Nov preliminary prior-art pass, LAB-PROOF-LIST, FINANCIALS, TRADE-SECRET, REACTOR-CONCEPTS flags | Final professional search still pending; not a filing |
| 77 | 9:29–9:35 AM | Decisions round (drawings pro bono, royalty >5%, full licence menu, fee paths, 1,080-bit width, inventorship audit, manufacturing options, US-first foreign) | J (9:18 AM: wait for decisions, counsel paused; 9:28 AM verbatim in the idea log) | `DECISIONS-ROUND-2026-11-17.md`; `WIDTH-1080-EMBODIMENT.md`; claims 48–51 now 1,080–16,384, claim 13 floorless; MARKET-MAP §11; FINANCIALS §§2.2a/2.4/2.5/3.4. 1,024-below-1080 FLAG. Export-control note. Inventorship (a)/(b)/(c) with problem statements only for (c). Nothing filed, sent, or paid. | Idea-log verbatim; USPTO / CIAP / TILE / PCT / royalty pages opened or already cited 17 Nov; interface arithmetic same method as audit check 1 | counsel still paused; (c) problems and fee / manufacturing options still unchosen; professional search still pending |
| 78 | 9:36–9:37 AM | D3 inventorship amend after chat-transcript check | J (16 Nov ~9:45 PM hollow-hexagon question; 16 Nov afternoon leftover-light / charge-the-top-piece; 13 Nov change-fired latch lines up the timing) | `DECISIONS-ROUND-2026-11-17.md` §D3 and `claims/CLAIMS-NOTES.md` §5: hollow shape (a), claim 56 as written (b); claim 20 (b); claim 21 still (c) for one-window-early only; polarization / SOA / MEMS shutter / 20–40 µm stay (c). Problem statements narrowed. Joint vs sole on (b) left for counsel. Nothing filed. | Transcript quotes as supplied by the parent check | counsel still paused |
| 79 | 9:49–9:55 AM | Recheck of claims 1–100, original-6 read-only pass, low-width floor, full count with US / allies / global | J (9:48 AM floor as low as needed, keep 1,080, recheck before inventorship answers; 9:50 AM check original-6 on hold; 9:55 AM US only, allies, and global for all things) | `RECHECK-2026-11-17.md`; `WIDTH-LOW-LADDER.md`; claims 48–52; ladder and market-map §12 (173 base, 527 geo-applied). Fee typo 78→100 fixed. No (c)→(a) change. Original-6 drafts marked not filed; not edited. Export carve-out kept. Nothing filed. | Chat extracts, idea log, read-only PPA/NP headers and keyword pass, audit-check-1 arithmetic | counsel still paused; six inventorship problems still for the owner; professional search still pending |
| 80 | 9:58 AM | Full-text check of truncated positions; claim 20 reclassified | J (12 Nov 6:30– light-holds-so-you-don't-always-fire; 6:53 PM bounce delay; 8:07 PM faster short path; 17 Nov  battery like on HBM chips) | Claim 20 **(a)** for the core concept; problem #1 retired. Claims 26 and 30 confirmed/recorded **(a)**. Claim 89 recorded **(a)** for the battery/storage direction. Claims 21, 25, 32, 63 stay **(c)**; 56 coolant use stays the review part of **(b)**. Five problems remain. Nothing filed. | `project-WORDS-FULLTEXT-CHECK.txt` and timestamped extracts | Photocurrent wording still not in the words (counsel note only) |
| 81 | 10:04–10:10 AM | Single-lane width floor; stringent all-round check before inventorship answers 1–5 | J (10:04 AM: ; most stringent checks; save; backup) | `STRINGENT-CHECK-2026-11-17.md` (52 checks: 42 PASS, 10 INFO, 0 FAIL; 11 paper fixes). Claims 48–52; width ladder + JSON; notes G2; D2; ladder/map counts 178 / 542. 1-lane is (a). Five problems unchanged. `final_checks` re-run 23/0/0/3. Nothing filed. | Width arithmetic (audit check 1 method + independent script); stored USPTO fee table; re-run of `final_checks_2026_11_17.py` vs stored JSON; claims parse for numbering / deps / antecedent | Lab, prior-art search, formal 1.84, claim 35 / 56 enablement, and the five inventorship problems remain open |
| 82 | 10:18–10:30 AM | Cost options for items paper cannot close (cheapest, in-between, pay-all) | J (10:18 AM: pay-all if someone fronts the cash, cheapest, and in-between; full breakdowns and grand totals) | `COST-OPTIONS-OPEN-ITEMS.md`. Priced-line totals: A $65 floor / $65–$1,465 (optional search); B about $48.6k–$92.4k; C about $130k–$318k. Labs grouped from the 92-item list. Sources cited. Design/TAP/OSAT/national phase/FTO/production COGS omitted from totals on purpose. Nothing filed or paid. | USPTO and PCT tables already verified 17 Nov 2026; AIM, Europractice, UCSD Nano3, UMass CRF, USPTO TM fees, CA SOS/FTB, and published attorney/search/NDA pages opened this pass | Hour counts and shuttle counts are stated assumptions, not quotes; a real first-silicon bid can exceed the lab subtotal once design and TAP are quoted |
| 83 | 10:38–10:45 AM | Inventorship answers 1–5; v2 claims 101–116; free-university cost path; CHOICES held back from claims | J (10:38 AM answers; 10:39 keep it mine always; 10:40 ask me [, ]) | v2: 14 independent, 116 total; office fees $5,560 / $5,920. Claim 21 still needs the words (explainer + CHOICE 1). Design-option gaps named. COST-OPTIONS §2.11 added. Nothing filed. | Idea log, project-WORDS extracts, claim 76 vs Section 17 / FIG. 6, claim parse of 1–116, fee re-derivation from the stored USPTO schedule | Claim 21 remains open. Optional-enumerated nature species stay in CHOICE 6 until selection open. |
| 84 | 11:05–11:12 AM | Eight CHOICE answers; v3 claims 117–137; BEST-OPTIONS-8Q; timing-quote harvest | J (11:05 AM: all/alphabet shapes; other timing options?; all switch types plus combos; get back to #3; endpoints 0-max or leave out; hollow all; nature all; named non-prism selectors; combine everything; keep all mine) | v3: 14 independent, 137 total; office fees $6,400 / $6,760. Claim 21 still (c) for the one-window-early rule only; the other timing options claimed as the combinations. CHOICE 3 left open. Nothing filed. | project-WORDS extracts, idea log, stored pitch and nature-screen results (seed 1116107), claim parse of 1–137, fee re-derivation | Legal inventorship of adopted species is for counsel. Nautilus spiral number kept as an upper bound. |
| 85 | 11:52 AM–12:20 PM | v4 claims 138–152; nautilus ΔP and flood-gate bounds; FIG. 31–36; MARKET-MAP §13 | J (11:52 AM: every alphabet letter; all materials and combos; shutters + phoropter-like cycler; endpoint placements from the prior elements; excess power/heat coolant drive; keep non-nautilus shapes; gravity/flood-gate media; strongest broadest claims; market split US/allies/global; drawings if needed; final check; keep all mine) | v4: 14 independent, 152 total; office fees $7,000 / $7,360. Composition now a genus adoption. Nautilus pumping ~3× first-order; short thermosiphon physics-limited. Flood-gate not a per-bit selector. Nothing filed. | Verbatim log, claim parse of 1–152, stored models plus new labelled bounds JSON, sourced market pages, drawing visual check and one regen of FIG. 31/35 | Formal 1.84 and sheet-count rebase still for a draftsperson. Counsel confirms adopted material species. |
| 86 | 12:02–12:10 PM | Bankroll licence/sale prices; free prior-art search after drawings | J (12:02 PM: licence and selling prices to bankroll pro art, searches, and unpaid fees; prior-art search after drawings) | `BANKROLL-PRICING.md`; `PRIOR-ART-SEARCH-2026-11-17.md`. Cost tiers reused. Comparables sourced. Claims not changed. Nothing filed or contacted. | HTTP 200 checks on cited patent and fee pages; 404s dropped; generic keywords only | Free search is not an FTO. US 2026/0299193 A1 needs an official pull. |

| 87 | 12:13–12:25 PM | v5 claims 153–165; hybrid-pump space/power; flood-gate uses; pruned combo/SKU sweep; FIG. 37–39; downstream memos; FULL-REPORT-v5 | J (12:13 PM: keyboard symbols; #3 do all; heat+reg power pump if space; flood-gate everywhere it fits; combine and run all combinations; max/middle/cheapest for max money; full report; keep mine) | v5: 14 independent, 165 total; office fees $7,520 / $7,880. Claim 21 still (c) for the early-window rule only. Catalogue stays 178/542. Nothing filed. | Verbatim log, claim parse of 1–165, stored gating/CDU figures, combo JSON, HTTP 200 prior-art links, drawing regen, fee re-derivation | Formal 1.84 and n/39 rebase still for a draftsperson. Counsel confirms named pump-drive species. |

| 88 | 12:26–12:35 PM | Decision charts for fees, licences, sales, buyers, stage value, bankroll path, and strategy; standing non-monetary buyer rule | J (12:26 PM: HoldGate / Foundholt / Wardlyte questions; LLC worth billions?; charts of fees, licence and selling prices, rankings, strategies; non-monetary buyer value, e.g. a Musk-company example; keep needed parts; max money; legal) | `charts-v5/CHARTS-v5.pdf` and NOTES. Valuation kept stage-based and honest. No invented billions or sale ASP. Nothing filed or contacted. | Stored COST-OPTIONS / BANKROLL / PRODUCT-LADDER figures; AST IP3 2025 (200); IAM 2024 market size $158 M (200); Carta Q4 2025 medians cited with 403 caveat | Charts are planning aids, not a valuation or an offer |
| 89 | 12:32–12:40 PM | v6 claims 166–174; best-combo rerank; fee recount; chart 1 fee update | J (12:32 PM: do all pump species and combos; taller loop + package/CDU hybrid as options with combos; one-window-early gate as the with all timing combos; combine) | v6: 14 independent, 174 total; office fees $7,880 / $8,240. Claim 21 adopted as the (wording unchanged). Counsel confirms adopted species. Nothing filed. | Verbatim log, claim parse of 1–174, fee re-derivation, stored pump bounds reused | Formal 1.84 and a taller-loop figure still for a draftsperson |

### 1d. Tower shapes and Gen-3/4 (parallel-shapes-gen3; logged earlier as the shapes work)
| # | Idea | Sim / check result | Planned claim / embodiment | Gap |
|---|---|---|---|---|
| 48 | Tower footprint shapes (rect4 / rect8 / hollow core) | Gen-1 rect4 +9.1 %; Gen-2 ceiling hollow c30 +4.1 %; all from side-wall cooling | D6 covers only 1:1–4:1 rectangles | **G5b** (rect8 / hollow outside D6) |
| 49 | Sunburst arrangement (>16 towers) | first ring T3 24–32, T4 32–48 | spec | G14 (E3 4–24 towers) |
| 50 | Gen-3 / Gen-4 | projection 26–44× VR | spec (projection; enablement risk) | G14 |
| 51 | Cut-downs (edge, workstation, 2-tower, laptop) | 25–163 TB/s; laptop doesn't fit | spec | G2 |

### 1e. The 11 parallel-env-angles claim suggestions (§6 of their report) and where they land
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

**Result:** no idea is unmapped (66 rows + 11 parallel suggestions). Every idea has a sim result or a written reason why it can't be simulated (#2 superseded; #46 projection; #60 no on-HBM battery quote found). Gaps are claim-wording only, and they are listed next. the 1:23–1:43 AM approaches are in report §34; the 95–105 °C *goal* remains optional-suggested (G13).

---

## 2. Independent second checks (math, physics, units, sizes)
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

## 3. Claim-readiness list (drawings and claims phase; for counsel; nothing edited)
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

## 4. Residual risks that cannot be removed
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
| 90 | 12:48–1:05 PM | Outreach how-to; self-fund vs buyer-fund split; min-sell path; know-how answer; FIG. 40 for the taller loop + hybrid; Simple version boxes (12:55) | J (12:48 PM: how to connect with people, CEOs, company owners; add to market materials; separate what buyers can fund from what the owner must fund; breakdowns; best path for max money and fewest hits, most moneymakers left; my know-how?; add drawing. 12:55 PM: make it all super easy to understand) | `OUTREACH-GUIDE.md`; MARKET-MAP §15; `MIN-SELL-PATHWAY.md`; `charts-v5/CHARTS-v6.pdf` (pages 8–9); `drawings/FIG40.png`. Nothing sent or contacted. | COST-OPTIONS §4 envelopes; BANKROLL comparables (NASA eval $2,500; options $1k–$25k; non-ex $5k–$15k start; IEEE $175–$235/hr; Kemmerer & Lu 3.5% vs 4.4%); official portal HTTP checks this pass | Formal 1.84 and an n/40 rebase still for a draftsperson. Several official sites 403/503 from this box (labelled). Tesla/xAI have no verified invention-submission portal this pass. |
| 91 | 1:10–1:20 PM | Public competitor / roadmap / 2025–2026 patent scan; urgency to file the $65 provisional | J (1:10 PM) | `THREAT-SCAN-2026-11-17.md`. Keyword-only; no claim text in queries; nothing contacted. | NVIDIA newsroom 18 Mar 2025 and product page 17 Nov 2026 PT (200); Broadcom 8 Oct 2025 (200); Ayar 31 Mar 2025 (200); Marvell Celestial close 2 Feb 2026 (200); SK hynix Nature Electronics roadmap 20 Aug 2026 (200); AMD Enosemi 28 May 2025 (200); IEDM 2025 photonic latch DOI (202); Apple US 2025/0094093 A1 (200); US 2026/0299193 A1 via Justia (body retrieved) | Secret internal prototypes cannot be seen. This is not a professional prior-art search. Formal 1.84 and the $65 filing remain open. |

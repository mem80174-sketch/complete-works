# CLAIMS-NOTES — support, inventorship, workarounds, fees (PRIVATE)

**17 Nov 2026, 4:51– (America/Los_Angeles).** Companion to `CLAIMS-DRAFT-v1.md`. **DRAFT FOR COUNSEL REVIEW. NOT A FILING. NOT LEGAL ADVICE.** Nothing was filed, sent, or published. Nuclear is excluded from this application (pointer only to `reactor-and-portfolio/`).

---

## 1. What this draft is, and what it is not

- It is a first claim set for **one** optical-memory / package utility application, written to project’s 2:42– order (claims next; “strongest broadest”; counsel's booking paused until the claims are done).
- It is **not** a restriction election, a filing, or a complete specification. Counsel must confirm that the as-filed specification includes, at teaching level, the ranges and alternates these claims rely on — especially report §25 (F1–F20), §31 (skipped options now embodiments), §22 (shapes / sunburst), §24 (faces and angles), §26 (manufacturing ideas), §34 (the later mechanisms, not a 95–105 °C cell rating), and the 30-sheet drawing set.
- Exact recipes, tool set-points, bin maps, supplier lists, production tooling millimetres, and measured field maps stay trade secret (`TRADE-SECRET-vs-PATENT.md`). They are not in the claims and must not be added to the specification.

**Continuation strategy (plan only):** file this matter as one application (provisional first is a form choice). Keep a **continuation** pending throughout prosecution, and a **divisional** if a restriction issues, so later inventions and claims aimed at real products can take this date to the extent they are disclosed here. New matter belongs in a CIP and does not get the original date. Nuclear, if filed, is a **separate** family.

---

## 2. Claim counts and 35 U.S.C. 112

| Item | Count |
|---|---:|
| Numbered claims | **100** (claims 1–100) |
| Independent claims as drafted (1–14) | **14** |
| Dependent claims (15–100, including manufacturing methods 96–100 that depend from claim 13 or 14) | **86** |
| If the Office treats method claims 96, 99, and 100 as additional independents | **17** independents / 100 total |
| Basic fee includes | **3** independents and **20** total |

**Written description / enablement.** Independents 1–14 and the dependent ladders are limited to matter already in the specification and drawings. Two enablement flags are called out in the draft itself:

- Claim 35 (40–64 Gb/s) is a Gen-3 / Gen-4 **projection**. Confirm support or cancel and reserve to a continuation.
- Claim 56 (hollow coolant core) is described, but the specification also says it needs invention and further test.

**Definiteness.** The word “about” is not used in any claim (the specification has no claim-term definition of “about”). “More frequently occurring value” is tied to “a window of bits or a predetermined assignment,” with a supported window of 8 to 4,096 bits in claim 28 (report claim-readiness note, 112 definiteness row). “High-ε” is not used; coatings are named by class (sunshade, solar-selective, optical solar reflector). No “hot-tolerant” cell rating is claimed.

**Antecedent basis (counsel should still walk every claim).** Independents introduce “a storage element,” “a data value,” “an incoming bit” / “an outgoing bit,” “a light source,” “a gate,” “an activity signal,” “a path selector,” “a first optical path,” “a second optical path,” “a processor,” “a memory tower,” “stacked memory dies,” “a vertical optical channel.” Dependents use “the” with those terms. Manufacturing claims 96–100 refer to “the memory tower of claim 13” or “the computing package of claim 14,” and claim 97 refers to “the first optical path and the second optical path,” which are introduced in claim 13. Multiple-dependent claims were avoided (no “claim 13 or claim 14” in a single claim). If counsel wants the product-line limitation of claim 93 on the package of claim 14 as well, add a separate single-dependent claim rather than a multiple dependent (multiple-dependent fee 37 CFR 1.16(j), micro-entity **$185**).

**Consistent terms.** HoldGate = “storage element configured to hold a data value until the data value is changed.” TwinPath = first and second optical paths of unequal delay, more frequent value on the shorter path. Gating = emit or pass light only when a bit differs from the held value. Predictive control = an “activity signal” from changes of the storage element, used to adjust power, cooling, or routing in anticipation of a condition. “A processor,” never a brand.

---

## 3. Mapping table (claim → specification → figure → test / sim → audit)

| Claim(s) | Subject | Specification | Figure(s) | Test / sim (or written model result) | Audit / gap |
|---|---|---|---|---|---|
| 1–3 | HoldGate apparatus, method, system | IDEA log 12 Nov 6:31 PM (hold until changed); report glossary §35; §18 | FIG. 6, 10, 24 | base-v6 latch placement and interference checks, report §12; F3 latch-speed screen in `fallback_screen.json` | Core; G16 (claim the use, not a cell circuit) |
| 4–6 | Latch-driven laser gating | IDEA log 13 Nov; report §23.15; glossary | FIG. 2, 11, 24 | `gating` / F4 link-energy model (today 0.267 vs 0.22 pJ/b; ceiling 0.207 vs 0.16) | Core; G3, G6 |
| 7–9 | Latch-activity predictive control | report §9, §20, §28.2; TRADE-SECRET §1 | FIG. 20, 22, 23 | items 5–7, 13–14; F16 local-sensing fallback | Core; G8, G12, G15 |
| 10–12 | TwinPath | IDEA log 12 Nov (0/1 split, more-common on short path); report §18.2, glossary | FIG. 5, 7 | F2: full TwinPath 14,754.3 TB/s; lanes only −21 %; none −47 % (`fallback_screen.json`) | Core; G4, G6 |
| 13 | Memory tower | report §18, §22; concept §17–§18 | FIG. 3–6, 12, 14 | Gen-2 Best T4 Private package 14,597.7 TB/s, 16.8× (`cmp_rack_x.json`) | D; G2, G5, G5b, G8 |
| 14 | Computing package | report §17–§18, §26; PRODUCT-LADDER §11 | FIG. 1–5, 15, 26, 27 | 12-site 1 MW rack, 7 packages, 16.8× | E; G8, G9, G14 |
| 15–19 | One or more latches; placements; cell-agnostic use; deskew; bidirectional | report §31 | FIG. 10, 24 | F5 placement screen; §12 interference | G16 |
| 20 | Photocurrent hold during dark | claims v3 B4; confirm paragraph in as-filed spec | FIG. 10 | not a fresh-sim numeric row | Inventorship review (implementation option) |
| 21–22 | Early gate window; source down after predicted idle | claims v3 B2–B3; report §9 / §20 if carried into spec | FIG. 23, 24 | predictive-control loop at teaching level | Inventorship review for the “one window early” timing |
| 23–25 | LED; comb / array / shelf; gate types | report §25 F6; §31 (LED); project’s first source idea was LED | FIG. 11 (LED is a spec alternate, not drawn as primary) | F6: LED Gen-2 near −85 %; Gen-1 LED −18 %; DFB array same TB/s, wall +11.4 % | G3 |
| 26 | Faster / earlier gate on the short path | IDEA log 13 Nov 8:07 PM; report G6 | FIG. 7, 24 | qualitative timing; not a second beam size | G6 |
| 27 | Always-on + electronic latch, or retrofit | report §25 F4 | — | F4 energy cost +21–29 % | Workaround closer |
| 28–31, 33–34 | Window 8–4,096; flip flag; folds; prism; 8–32 Gb/s (18 / 25 / 32) | report 112 note (window stated); concept (flip, bounces); F3 | FIG. 7, 10 | skew 19.4 ps at 18 Gb/s = 0.349 UI (audit check 2); F3 25 and 18 Gb/s screens | G14 (rate floor/ceiling of v3 A8/A9 closed on the enabled band) |
| 32 | Polarization rotator + beam splitter | DRAWINGS-v3-KEY / FIG. 13 (labelled alternate) | FIG. 13 | no separate fresh-sim row | Inventorship review (review / v3 alternate) |
| 35 | 40–64 Gb/s | report G14 (Gen-3/4 projection) | — | projection only | G14; **enablement flag** |
| 36 | Intensity / focus encoding, only in combination with the turning element | IDEA log original encoding; report G4 | FIG. 7 (path split is primary) | not modelled as a standalone product | G4 |
| 37–41 | Faces: TIR / mirror / grating; Si or mirror primary; glass only in air / dry gas / vacuum; LN limited; 30–60° face / 40–80° incidence, 1–3 reflections | report §24, §25 F1, 25.x; physics_recheck_8 | FIG. 6, 7, 9, 29 | Snell checks 12–23; 47° LN into n≈1.6 fails (not claimed) | **G1 closed** in the dependents |
| 42–47 | Colour count 16–128, with 32, 33–128, and 64-on-a-grid; ring / grating / interferometer | report §25 F7; Gen-1 today uses 32 colours; Gen-2 ceiling 128 | FIG. 11 | F7: 64 → 32 colours, −66 % at the ceiling | **G5 closed** |
| 48–52 | Broad dependent: at least one optical lane, or 1–16,384 bits (the 10:04 AM single-light-lane decision). Claim 49 names 1,080 / 800 / 300. Claim 50 names 1 / 2 / 4 / 8 / 16 / 32 / 64. Claim 51 commercial + mid widths. Claim 52: narrower 64–16,384 fallback. | `WIDTH-LOW-LADDER.md`; the 10:04 / 9:48 / 9:28 AM decisions | FIG. 27 | Interface arithmetic same method as audit check 1 (`results/width_low_ladder.json`). Claim 13 stays floorless. Single-lane enablement in the width note. | G2: single-lane dependent floor (the 10:04 AM); 1,080 / 800 / 300 named; 64–16,384 fallback |
| 53–57 | Planform 1:1–8:1; 4:1; 1:1–4:1; hollow core; ribbed / scalloped wall | report §22, §24b; PEAK-CEILING-STUDY (gain is side-wall cooling) | FIG. 14, 16, 18 | Gen-1 rect4 +9.1 % class; hollow flagged as needing invention | **G5b closed** as a range; hollow enablement flagged |
| 58–63 | 1–48 towers; 1/2/4; 4–24; sunburst 24–48; sites 12–24; pitch 20–40 µm | report §17.1, §22; G9; G14; PRODUCT-LADDER | FIG. 1, 3, 15, 27 | 12-site preferred, 16-site listed; sunburst first ring T3 24–32, T4 32–48 (≤36 used in one check) | **G9 and E3 / G14 tower-count closed** where the spec supports them |
| 64–73 | Pillar; C5 two-phase; C4 single-phase; non-fluorinated single-phase; ultrasonic assist; outlet 40–70 °C and 30–80 °C (loop, not a cell rating); side wall; leaf-vein; heat relay | report §25 F8, F20; §20; §22; 11:23 PM heat-relay idea; environment table §23 | FIG. 5, 16, 17A, 17B, 18, 22 | F8: C4 −55 %, C3+ −66 % vs C5 | **G14 C6/C5 split** (65 and 67 not combined); **G7** in 73; outlet widened in 70 |
| 74–80 | Bases; beside and/or above the processor; shaft-to-edge; fibre to the base; optical path between processors; electrical die-to-die alternate; fabric keep / shrink / drop as unpicked alternatives | report §18, §25 F10, F12, F18; §6 CPU; 3:43 AM fabric screen (not a pick) | FIG. 3–5, 12, 27, 30 | F10 around-only −50 %; F12 silicon −34 %, bridge −38 %; F18 electrical die-to-die still works at the 9–13 % no-tower band | G8, **G10** (in this same application, not a second filing), F18 |
| 81–92 | Space / vacuum; dry gas / vented case; underwater or underground sealed loop; climates; latch-predicted store; latch-switched emissivity / louver; sunshade / OSR; MHD or magnetic-bearing pump; tray/rack hold-up; Earth CHP; ceramic; covers not on chips | report §21, §23, §28–§30, §34 | FIG. 19–22, 28 | shade/OSR 1,064→960 m²/MW at 45 °C; Earth CHP 37–66 vs 25 kW/MW pumps (A); covers on chips cost ~2 %/K | **G8, G13, G15** (mechanisms claimed; 95–105 °C cell **not** claimed) |
| 93–95 | C / M / P family lines; rugged options; reduced-stack cut-downs | PRODUCT-LADDER §11; report §18.2, §31 | FIG. 26, 27 | C/M/P package TB/s C ≤ M ≤ P in `cmp_rack_x.json` | Product lines, not a new core invention |
| 96–100 | Latch-count sort before bonding; TwinPath loopback at test; activity feed-forward to test thermal control; replaceable optically coupled tower; co-fired ceramic carrier (arrangement only) | report §26.3 (a)–(e); TRADE-SECRET §§1–3 | FIG. 25, 30 | yield teaching 60–68 % → 66–78 % (A), not a production gate | **G12**, teaching level only |

Audit coverage rows that correspond to the core conceptions are in `BULLETPROOF-AUDIT.md` §1 (for example TwinPath row 5, HoldGate / gating in the 12–13 Nov block, predictive control and manufacturing in the 16–17 Nov block, shapes in §1d, G1–G16 in §3). Historical audit row 67 remains a dated snapshot and was not rewritten.

---

## 4. Gaps G1–G16 + G5b: closed in this draft vs still open

| Gap | Closed in this draft? | How, or what remains |
|---|---|---|
| G1 face materials | **Closed in dependents** | Claims 37–41: Si or mirror primary; glass only in air / dry gas / vacuum; LN only within the stated index or angle; TIR / mirror / grating as alternates. The non-working 47° LN + high-n underfill combination is not claimed. |
| G2 width floor | **Single-lane dependent floor (10:04 AM); 1,080 / 800 / 300 named; independent stays floorless** | Claim 13 remains floorless (broadest). Claim 48: at least one optical lane, or 1–16,384 bits. Claim 49: 1,080, 800, or 300. Claim 50: 1 / 2 / 4 / 8 / 16 / 32 / 64. Claim 51: commercial family plus mid named widths. Claim 52: narrower 64–16,384 fallback. Single-lane enablement is in `WIDTH-LOW-LADDER.md`. 2 / 4 / 8 / 16 / 32 are implementation-option fills under the single-lane direction. |
| G3 LED source | **Closed** | Claim 23, in combination with gating / HoldGate, not as a bare LED claim. |
| G4 original intensity encoding | **Closed as a combination alternate** | Claim 36, only with the turning element, not standalone. |
| G5 colour range | **Closed** | Claims 43–46: 16–128, with 32 (Gen-1 / F7) and 33–128 as narrower falls. |
| G5b shapes | **Closed as a range; hollow flagged** | Claims 53–57: 1:1–8:1; 4:1; old 1:1–4:1; ribbed/scalloped; hollow core with an enablement flag. |
| G6 faster laser on the short path | **Closed** | Claim 26. |
| G7 tower-to-tower heat relay | **Closed** | Claim 73. |
| G8 newer embodiments vs claims v3 | **Closed as dependents in this one application** | Bases, fibre-to-the-base, shaft-to-edge, vented case, ceramics, environments, radiators, nature-shape manifolds, fabric alternatives: claims 72, 74–77, 80–91. |
| G9 sites and 20 µm endpoints | **Closed** | Claims 62–63: 12–24 sites; 20–40 µm. |
| G10 optical CPU / die-to-die | **Closed in this same application** (not a second filing) | Claim 78, generic “processor” to “second processor” or dies of a processor package; electrical fallback in 79. |
| G11 fallbacks F1–F20 | **Closed as claim alternates, provided the §25 table is in the as-filed spec** | See claims 23–27, 37, 47, 65–68, 74–75, 79, 86. Counsel must actually put the §25 table in the specification. That is a spec task, not a claim-text task. |
| G12 manufacturing methods | **Closed at teaching level; still a project / counsel patent-vs-secret choice** | Claims 96–100. Recipes stay out. |
| G13 95–105 °C goal vs the mechanisms | **Closed in the intended way** | Claims 81–92 claim the mechanisms. A 95–105 °C cell rating is **not** claimed. Inventorship split remains for counsel (goal = optional-suggested; mechanisms = project). |
| G14 E3 / rates / outlet / C6 vs C5 | **Mostly closed; one enablement flag** | Towers 1–48, including 4–24 and sunburst 24–48 (58–61). Enabled rates 8–32 Gb/s (33–34). 40–64 Gb/s is claim 35, flagged. Outlet 40–70 °C (69) and 30–80 °C loop temperature (70), not a cell rating. C5 and non-fluorinated C6 are **separate** claims (65 vs 67). |
| G15 reverse mode and covers | **Closed as latch-tied parts** | Claims 85–86, 90, 92. Generic covers on chips are not claimed as an invention. |
| G16 skipped options now embodiments | **Closed** | Claims 15–19, 23, 31 (placement of the turning element is per-layer in 13 and 31). Cell circuits are not claimed alone. |

**Still open after this draft (not claim-wording gaps in the old G-list, but real leftovers):**

- Enablement of claim 35 and claim 56, as flagged.
- Whether 65,536 bits has written-description support (not used).
- Whether a 1,536-bit floor should ever be used (not supported as a bit width in the files that were opened).
- G11 is closed in the claims only if counsel actually inserts the fallback table into the specification.
- G12 is closed as draft method claims, but project and counsel still choose what is patented vs kept secret.
- Open **product** choices listed in §7 are still unpicked, by design.
- Residual risks that a claim cannot remove (prior art, enablement of projections, unbuilt hollow core, close art on workload-predicted cooling) remain in `BULLETPROOF-AUDIT.md` §4.

---

## 5. Inventorship review (for project and counsel — not silently treated as the)

Claims 1–14 were built from project’s conceived core: HoldGate / hold-until-change, latch-driven laser gating, latch-activity predictive control, TwinPath (including the more-common bit on the shorter path, deskew, per-layer turning, colour, the 3,000-bit base and the 2,000–3,000-bit commercial widths, shaft-to-edge, LED as a source idea, fallbacks as a direction, manufacturing methods as a direction, C/M/P lines, environments, and the later §34 mechanisms).

A double-check after the 9:28 AM request (“”) is in `DECISIONS-ROUND-2026-11-17.md` §D3, with verbatim dates. A further amendment at the same day folded in two transcript quotes that were not in the idea log. A 9:50 AM recheck also read `project-WORDS-FROM-CHAT.txt`, `project-WORDS-ORIGINAL6-ERA.txt`, and (read-only) the on-hold original-6 drafts (`PPA-1`–`PPA-6`, `NP-1`–`NP-7`); see `RECHECK-2026-11-17.md`. A full-text check of the previously truncated messages reclassified **claim 20 to (a)** for the core hold-so-the-laser-need-not-keep-firing concept, and recorded bounce-delay (claim 30), faster short-path firing (claim 26), and a battery or storage device like on the HBM chips (claim 89) as the. An earlier timing-alignment quote, 12 Nov 2026 (era position 1001, 2026-11-13T03:27:09Z): “.” That supports timing alignment as the; it does not supply the one-window-early rule. **(a)** the owner conceived (fabric keep/shrink/drop; 12- and 16-site builds; manufacturing *direction*; nature/shell shapes; **hollow tower shape**, 16 Nov: “?”; **claim 20** light-holds-the-value so the laser is not always fired, 12 Nov 6:30–, quotes in the table; **claim 26** faster firing on the short path; **claim 30** bounce/folds for delay; **claim 89** battery or storage device like on the HBM chips). **(b)** the owner conceived the concept, review quantified or wrote the embodiment (40–64 Gb/s numbers; 12–24 *range*; ribbed-wall wording; the five teaching-level manufacturing claims; **claim 56 as written** — hollow shape is the, coolant-in-core is review’s). Whether a (b) item is joint or sole inventorship is for counsel. **(c)** review-originated, and still (c) after the full-text check: claim 21 *one-window-early rule only* (the timing-alignment function itself is the); SOA-as-gate and MEMS *optical shutter* on the claim 25 list; claim 32 polarization path selector; 20–40 µm pitch *bounds*. Problem statements — no solution hints — are in the decisions memo. Claim 20’s problem is **retired**. Five problems remain (claims 21, 25, 32, 63, and the coolant use in 56). review’s ideas are not reworded as the.

The following **claim elements** were originally flagged as review / project-tooling implementation options, earlier v3 drafting choices, or mixed. The §D3 classes above supersede a blanket “not the” reading where the double-check found the words. Counsel may cancel, recast, move to a continuation, or take an inventorship decision.

| Claim element | Why it is flagged |
|---|---|
| Claim 13 / 14 as *product* independents on top of the 12 core method forms | Organisation by the drafter, to cover the sellable tower and package in the same application. The elements inside are the. The extra independents are a fee / structure choice (see §8). |
| Claim 20 (holding the stored value when no updating light is received) | **(a)** for the core concept. 12 Nov 2026, (pos. 968): “.” About: “.” (pos. 977): “.” The word “photocurrent” is not in the words (implementation language for counsel). The 16 Nov leftover-light / charge-the-top-piece line sits with the same family. Problem #1 is retired. |
| Claim 21 (“at least one timing window” early) | **(c)** for that specific rule only. The timing-alignment function itself is the: 12 Nov, era position 1001, “perfect timing”; and 13 Nov, a latch that “fires only on change and lines up the timing.” The predictive / activity-signal work (claims 7–9, 22) is also the. The one-window-early wording was claims-v3 B2. No words of the for that rule were found in the later chat extract, the original-6-era extract, the on-hold PPA/NP drafts, or the 11:05 AM answers. The other timing options (hold / fire-on-change, top-storage perfect timing, bounce delay, faster short-path laser, pulse-with-storage) are claimed as the, including combinations in v3 claims 117–118. Claim 21 is not reclassified as the. |
| Claim 26 (higher photon rate or earlier gate timing on the short path) | **(a)** 12 Nov 2026, (pos. 1021): “?” Already the G6. |
| Claim 30 (folds or reflectors on a path) | **(a)** 12 Nov 2026, (pos. 985): “.” |
| Claim 89 (electrical hold-up store / G15) | **(a)** for adding a battery or storage device, including as in the HBM chips. 17 Nov 2026, (pos. 2283): “.” Claim 89 already recites a tray/rack hold-up store and currently says it is not required to be in a memory stack; counsel can broaden from this quote. The old “not claimed without a further conception record: an on-stack battery” caution is superseded as to *conception*; adding an in-stack embodiment is still a drafting choice. |
| Claim 25 list (SOA used as a gate, MEMS shutter) | **(c)** for those listed devices. No words of the were found in the log, the later transcript check, or the full-text check. Current or power modulation of the source is the natural reading of the gating idea. The 16 Nov sound / MEMS *acoustic* resonators are not a MEMS optical shutter. |
| Claim 32 (polarization rotator and beam splitter) | **(c)** FIG. 13 is labelled an review / v3 **alternate**. No polarization / beam-splitter quote was found in the log, the later transcript check, or the full-text check. |
| Claim 35 (40–64 Gb/s) | **(b)** requested for later generations / max-possible coverage; the 40–64 numbers are a model / lab-item-70 assumption. Enablement still flagged. |
| Numeric endpoint pitch 20–40 µm (claim 63) | **(c)** Those exact micron bounds were not in the words (log, later transcript check, or  full-text check). Model / G9 numbers written into a claim. |
| Site counts 12 and 16; claim range 12–24 (claim 62) | **(a)** for 12- and 16-site builds (16 Nov 6:18 PM: “[logB-4070].”). **(b)** for writing 12–24 as a single claim range (the 24 end is model / G9 coverage). |
| Claim 56 hollow core as a claim | **(a)** for the hollow tower shape (16 Nov, : “?”). **(b)** for the claim as written: coolant carried inside that hollow is review’s implementation, not in the words. The specification says the coolant-core structure needs invention. Counsel decides joint vs sole inventorship. |
| Claim 57 ribbed / scalloped walls | **(b)** 17 Nov 12:10 AM: “any shell shapes… and nature in general.” Scallop/shell sits in that conception; “ribbed walls as an optional side row” was on the list the owner then directed to implement (12:34 AM). |
| Claim 64 sealed optical pillar, and any leftover cooling-layer conductor details **not** used here (old v3 C3 “≤3 mm²K/W” / “10 W/mm²” were **not** copied into this draft for that reason) | Pillar is in the drawings and spec as a way to cross a coolant layer. The old numeric thermal-resistance claim was an implementation option and was omitted. |
| Claim 70 30–80 °C upper end | Widened from environment / hot-loop *loop* temperatures in the spec, to close G14. It is not a cell rating and must not be argued as one. |
| Claim 78 optical path between processors | The methods applied to a processor package (requested about CPU). The “second processor / dies of a processor package” wording is generic drafting, not a brand, and not a new physics claim. |
| Claim 80 fabric present, reduced, or omitted | **(a)** 17 Nov 3:46 AM: “.” Recited as alternatives; not a product pick. |
| Claim 88 MHD / magnetic-bearing pumps | The direction; field maps and yoke millimetres stay secret and are not claimed. |
| Manufacturing claims 96–100 | **(a)** for the direction (17 Nov 12:14 AM: use the methods to make manufacturing or packaging faster, easier, or cheaper, including factories). **(b)** for the five teaching-level embodiments. Exact sequences remain implementation or trade secret. |
| Any model number that appears only in the notes (16.8×, pJ/b, dB penalties) | Simulation results, not claim limits. |

**Not claimed as a 95–105 °C cell rating, and not to be added as the without a further conception record:** a 95–105 °C DRAM / cell rating; nuclear / reactor subject matter; a named commercial processor; a single picked fabric; a single picked width under 2,048 bits; a 1,440 W one-tower named SKU; a picked T2 2.2 kW hook-up. ” is now recorded as the (17 Nov 2026); claim 89 exists; an in-stack embodiment is a counsel drafting choice, not a missing conception.

---

## 6. Workaround analysis

Likely design-arounds, which claim is meant to catch each, and holes that remain. This is a planning table, not a clearance opinion.

| Competitor move | Claim(s) that should catch it, if valid and infringed | Remaining hole |
|---|---|---|
| Ship at **2,000 bits** (or another commercial width in 2,000–3,000) | 13 (no floor) + 50–51. Missed if only the old D1 2,048 floor had been used. | If counsel elects *only* the 2,048 floor in an independent and cancels 50–52, this hole re-opens. |
| Ship a **laptop / edge part under 2,048 bits** (including 1,024) | 13 + 52, and 59 / 95 | Same hole if the lower ladder is cancelled. 1,536 bits is not used, because it was not found as a supported bit width. |
| Use **32 colours** (Gen-1 or F7 fallback) | 43–44. Missed by old D4 33–128. | A 16-colour or 8-colour part is inside 43 only down to 16. Below 16 is a hole unless claim 42 (one or more wavelengths) is kept. |
| Use an **8:1** rectangle or a **hollow** core | 53, 56 | Hollow may be hard to enforce if not enabled. Square and 4:1 are clearly in 54–55. |
| Use a **mirror** face, or **glass in air / vacuum**, or a **grating** turn, instead of SiN/glass TIR next to coolant | 37–39, 41 | A glass-TIR-into-underfill device is deliberately not claimed (it is a bad embodiment). A non-TIR waveguide tap with **no** value-dependent two-path split and **no** HoldGate may miss the core claims — see last rows. |
| Use **LN** at a safe index or a steeper face | 40 | LN at 47° into n>1.50 is not claimed (non-working). |
| Use an **LED** source | 23 + 4–6 | Bare LED I/O without HoldGate / TwinPath / gating is known and is not claimed alone. |
| Put a **faster source on the short path** only, or skip it | 26 catches the first; skipping it still sits in 10–13 | — |
| **Always-on laser** plus an electronic latch, or a **latch-only retrofit** on a standard link | 1–3 and 27; retrofit is an intended licence path (bundle 0d) | A device with **no** hold-until-change storage at all is not caught by 1–6. |
| **Omit TwinPath** (standard base still ran at about half speed in F2) | Still caught by 1–9 (HoldGate, gating, predictive) and by 13 if a per-die tap + hold element remain | A competitor who omits HoldGate **and** TwinPath **and** activity-signal control, and ships only optical vias or wavelength-selective mirrors, may miss the core set. That is the oldest crowded field (Samsung / Freescale / Micron-style vias and mirrors). |
| **Lanes-only** or **tiles-only** TwinPath | 10–12 are not limited to “lanes and tiles.” Narrower model rows are embodiments, not required. | — |
| Use a **polarization** splitter instead of a prism | 32 (alternate) and the generic “path selector” of 10–13 | If 32 is cancelled as an implementation option, the generic path selector of 10 still reads on a polarization implementation *if* it directs 0 and 1 onto unequal-delay paths. |
| Use **intensity encoding** instead of delay | 36 only in combination with the turning element | Intensity encoding **alone** is old and is not claimed alone. |
| Run at **18 or 25 Gb/s** instead of 32 | 33–34 | Rates outside 8–32, other than the flagged 40–64 claim, are a hole if 35 is cancelled. |
| Put **more than 24 towers** in a sunburst | 58 and 61 (up to 48 / first ring 24–48) | Above 48 is a hole. |
| Use **30 µm** endpoints, or **16 sites**, or a **bridge / silicon** base instead of glass | 63, 62, 74 | — |
| Put towers **only around** the processor, not on top (F10) | 75 (“beside, above, or both”) | — |
| Use **single-phase** cooling, or **non-fluorinated** water-glycol, instead of two-phase C5 | 66–67; 64 (pillar) still applies if present | A two-phase **fluorinated** fluid is not forced into the non-fluorinated claim. A cooling scheme with **no** pillar, **no** side-wall claim, and no activity-driven cooling may miss the cooling dependents and still hit 1–14 if the core methods are used. |
| Outlet temperature **outside 40–70 °C** | 70 (30–80 °C loop) | Above 80 °C loop, or claiming a 95–105 °C *cell*, is not covered (by design). |
| **Fixed** radiator panels or **louvers** instead of switched emissivity | 86 includes louver / shade; F19 mechanical louvers | A plain fixed radiator with no latch tie may be ordinary packaging. |
| **Local sensing** instead of a latch activity signal (F16) | May miss 7–9 if there is truly no activity signal | Deliberate: close art exists on workload-predicted cooling. The hook is the **latch-change** source. |
| **Electrical die-to-die** instead of an optical CPU path (F18) | 79 is the fallback embodiment; 1–14 still apply to the memory side | An electrical-only processor with **no** licensed memory tower and no HoldGate / TwinPath / gating is not caught. |
| Copy **BIST / loopback / tester thermal control / co-fired channels** without the latch, TwinPath, or activity signal | 96–100 are written to require those ties | Generic BIST and co-fired ceramics are likely prior art (report §26.3). |
| **Military or space** only, or a ruggedized line | 81, 87, 91, 93–94 | — |
| Use a **cover** on a store or radiator, or skip covers | 92 is limited the way G15 requires | Covers as such are known. |
| Wait out this filing and use only **recipes and tool settings** | Not claimed, by design (trade secret) | Protected only if actually guarded under NDA (see the market map). Not a patent hook. |
| Practise the **nuclear** portfolio | **Not in this application** | Separate filing only. |

**Principal remaining holes, in plain language:**

1. An optical-via or wavelength-mirror memory stack that does **not** use hold-until-change storage, does **not** split 0 and 1 onto unequal-delay paths, and does **not** use a latch-change activity signal.
2. Cancellation of the lower width ladder (50–52), which would recreate the 2,000-bit and laptop holes.
3. Unenabled edges (hollow core, 40–64 Gb/s) if left in and then attacked, or if cancelled with nothing behind them in a continuation.
4. Workload-predicted cooling that is **not** sourced from latch changes (close prior art; do not over-claim).
5. Process know-how, which is secret rather than patented.
6. Open product picks (named processor, one fabric, one sub-2,048 width as a preferred SKU) — not claimed as a single election, so they are not a hole so much as matter left for a continuation or a later product claim.

---

## 7. Open questions (project and counsel; not decided here)

1. **Width floor (G2).** At 10:04 AM the owner directed: “.” Claim 13 stays floorless. Claim 48 is at least one optical lane, or 1–16,384 bits. Claim 52 keeps 64–16,384 as a narrower fallback. 1,080, 800 and 300 stay named. The single-lane floor is now the decision, not only an implementation option. Counsel should confirm this reading with the owner.
2. **Fee posture.** Keep all 14 (or 17) independents for strongest coverage in one filing, or recast method and system forms (claims 2–3, 5–6, 8–9, 11–12) as dependents of the apparatus claims to move closer to three independents?
3. **Claims 35 and 56.** Keep, cancel, or move to a continuation?
4. **Manufacturing claims 96–100.** Patent the teaching-level ideas, keep some secret, or split (idea in the patent, numbers secret)?
5. **Implementation-option elements in §5 / §D3.** The remaining (c) items, and the coolant-in-core part of claim 56, still need *the* solutions if required those *parts* to be the. Claim 20’s hold-so-the-laser-need-not-keep-firing concept is now recorded as the (problem #1 retired). The hollow shape, bounce delay, faster short-path firing, a battery or storage device like on the HBM chips, and timing alignment on a change-fired latch are already recorded as the. Adopt, cancel, or assign inventorship? Joint vs sole on (b) items is for counsel. Problem statements only — no hints — are in the decisions memo.
6. **Still-unpicked product choices:** a named processor; fabric keep / shrink / drop as a *single product pick* (the claim already recites all three as alternatives); a 1,440 W-cap one-tower named SKU; a T2 hook-up at the cited 2.2 kW enclosure. The width *claim* ladder is the 9:48 AM decision; a preferred *product SKU* width is still not picked.
7. **Entity, micro-entity status (37 CFR 1.29), and when to say go** on a filing. Provisional versus direct utility. Foreign / PCT and who pays.
8. **Whether the as-filed specification** will include, in so many words, the §25 table, the §31 embodiments, the face-pairing limits, and the width families. The claims assume that it will.

---

## 8. Fee impact (USPTO micro-entity, verified 17 Nov 2026 PT)

Source: [USPTO fee schedule](https://www.uspto.gov/learning-and-resources/fees-and-payment/uspto-fee-schedule), “Effective January 19, 2025 (Last revised November 1, 2026),” opened 17 Nov 2026 PT and already recorded in `FINANCIALS.md`. The 1 Nov 2026 revision did not change these utility amounts.

| Fee | 37 CFR | Micro-entity | This draft |
|---|---|---:|---|
| Electronic utility filing + search + examination | 1.16(a), (k), (o) | **$400** | Due at filing, if project qualifies and files electronically |
| Excess independent claim, each over 3 | 1.16(h) | **$120** | 14 − 3 = **11 × $120 = $1,320**; or 17 − 3 = **14 × $120 = $1,680** if 96, 99, and 100 are counted as independents |
| Excess claim, each total claim over 20 | 1.16(i) | **$40** | 152 − 20 = **132 × $40 = $5,280** (was 117 × $40 = $4,680 at 137 claims; 96 × $40 = $3,840 at 116) |
| Multiple dependent claim | 1.16(j) | **$185** | **$0** in this draft (none written) |
| Application size, each extra 50 sheets over 100 | 1.16(s) | **$90** | Only if the as-filed specification is that long; not a claim-count fee |
| Issue, if allowed | 1.18(a) | **$258** | Later |
| **Excess-claim subtotal at filing (intended 14 / 152)** | | | **$6,600** ($1,320 + $5,280) |
| **Excess-claim subtotal (if 17 / 152)** | | | **$6,960** ($1,680 + $5,280) |
| **Office fees at electronic filing, with 14 / 152 and no size fee** | | | **$400 + $1,320 + $5,280 = $7,000** (14/152). If 17 independents: $400 + $1,680 + $5,280 = **$7,360**. Historical 14/137 was $6,400 / $6,760. |

A recast that kept **3 independents and 20 total** would avoid the $4,520–$4,880 excess, but would be a much thinner set than project’s “strongest broadest” direction. A middle path — for example **3–5 independents and ~40 total**, with method/system forms rewritten as dependents, and some range ladders reserved to a continuation — is a **counsel / project choice**, not made here.

Attorney and draftsperson fees are on top of these office fees (`FINANCIALS.md`). Micro-entity status can be lost if rights are assigned or licensed to a party that does not qualify; counsel should confirm before each fee is paid.

An improved path set (not chosen) is in `FINANCIALS.md` §2.5 and `DECISIONS-ROUND-2026-11-17.md` §D1: a **$65** provisional that attaches this specification, the 30-sheet filing-prep drawings, and this 100-claim draft as free-form disclosure (P0); Track One at **$903** micro extra (P4); licensee-funded utility / divisionals / foreign fees (P5). The 9:28 AM foreign decision is US first, with buyers ideally paying the 12-month PCT / national-phase window.

---

## 9. Files

- This note: `claims/CLAIMS-NOTES.md`
- Draft claims: `claims/CLAIMS-DRAFT-v1.md`, `v2.md`, `v3.md`, `v4.md`, and live `CLAIMS-DRAFT-v5.md`; `../BEST-OPTIONS-8Q.md`, `../BEST-OPTIONS-V4.md`, `../FULL-REPORT-v5.md`
- 9:28 AM decisions, inventorship (a)/(b)/(c), 1,080-bit support: `../DECISIONS-ROUND-2026-11-17.md`, `../WIDTH-1080-EMBODIMENT.md`
- Support: `FRESH-SIM-REPORT.md`, `BULLETPROOF-AUDIT.md` §3, `TRADE-SECRET-vs-PATENT.md`, `drawings/DRAWINGS-INDEX.md`, `PRODUCT-LADDER.md`, `results/t2_small_stacks_screen.md`, `results/physics_recheck_8.md`, `../IDEA-PRISM-OPTICAL-STACK.md`
- Earlier outline, not this draft: `../prism-concept/lawyer-package/v3/01-CLAIMS-v3.md` (G1–G16 were flagged against that outline; this draft is written to close those gaps)

## 10. v3 update (17 Nov 2026, after)

project answered the eight CHOICES. `CLAIMS-DRAFT-v3.md` adds dependents 117–137 from the words and from choices the owner adopted. Independents 1–14 stay floorless. Intended fee posture: **14 independent, 137 total**; office fees **$6,400** (or **$6,760** if 17 independents). Claim 21 remains (c) for the one-window-early rule only. The owner deferred composition materials (“I'll get back to #3”). Species the owner adopted that previously appeared as implementation options (switch types in claim 122, polarization steering in claim 130, coolant-in-core among the hollow uses, the analysis-enumerated nature list) are flagged for counsel. Details, ranks, and questions: `BEST-OPTIONS-8Q.md`. Stringent check: `STRINGENT-CHECK-v3-2026-11-17.md`. Nothing filed.

## 11. v4 update (17 Nov 2026, after)

project’s instructions are in the idea log and `DECISIONS-ROUND-2026-11-17.md` §D3. `CLAIMS-DRAFT-v4.md` adds dependents **138–152**. Independents 1–14 stay floorless. Intended fee posture: **14 independent, 152 total**; office fees **$7,000** (or **$7,360** if 17 independents). Composition is now the genus adoption (counsel confirms). Claim 21 remains (c) for the one-window-early rule only. New figures: FIG. 31–36 (`drawings/DRAWINGS-V4-ADDENDUM.pdf`). Ranks and honest bounds: `BEST-OPTIONS-V4.md`. Markets: `MARKET-MAP.md` §13. Nothing filed.


## 12. v5 update (17 Nov 2026, after)

project’s instructions are in the idea log and `DECISIONS-ROUND-2026-11-17.md` §D3. `CLAIMS-DRAFT-v5.md` (copied from v4; v1–v4 not overwritten) adds dependents **153–165**. Independents 1–14 stay floorless. No multiple dependents. The word “about” is not used in claim text. Nuclear / reactor subject matter is not in this draft.

“#3 do all” adopts every shutter and cycler form (mechanical, MEMS, electro-optic) and their combinations with the earlier timing. It does **not** adopt claim 21’s one-window-early rule, which was never in the words and remains an implementation alternate.

Intended fee posture: **14 independent, 165 total**. Office fees **$7,520** (or **$7,880** if 17 independents). Derivation: $400 + 11 × $120 + (165 − 20) × $40 = $400 + $1,320 + $5,800 = $7,520; or $400 + 14 × $120 + $5,800 = $7,880. Historical: 14/152 = $7,000 / $7,360; 14/137 = $6,400 / $6,760; 14/116 = $5,560 / $5,920.

New figures: FIG. 37–39 (`drawings/DRAWINGS-V5-ADDENDUM.pdf`). Combination sweep and SKU ladder: `PRODUCT-LADDER.md` §13, `FULL-REPORT-v5.md`. Prior-art notes for the new features: `PRIOR-ART-SEARCH-2026-11-17.md` addendum. Nothing filed.


## 13. v6 update (17 Nov 2026, after)

project’s instructions (“.”) are in the idea log. `CLAIMS-DRAFT-v6.md` (copied from v5; v1–v5 not overwritten) adds dependents **166–174**.

- **166, 173:** named pump-drive species (thermoelectric, thermoacoustic, thermosiphon-assist, vapor/bubble, regular electrical power) and combinations, adopted as the. Counsel confirms (these were previously labelled implementation options of the “heat plus regular power” direction in claim 160).
- **167–168, 173:** taller external heat-driven loop and the package/CDU hybrid, as options, with their combination.
- **169–172:** claim 21’s one-window-early rule adopted as the, with combinations with gated/pulsed light, shutters/cycler, and TwinPath earlier/higher-on-short-path timing. Claim 21’s wording is unchanged.
- **174:** package-level cross-combo of the 12:32 elements.

Independents 1–14 stay floorless. No multiple dependents. Intended fee posture: **14 independent, 174 total**; office fees **$7,880** (or **$8,240** if 17 independents). Derivation: $400 + $1,320 + (174 − 20) × $40 = $7,880. Best-combo rerank: `BEST-COMBOS-V6.md`. Nothing filed.

---

## 14. v7 update (17 Nov 2026, after 2:23–)

project’s 2:20 PM card answer and 2:23 PM direction (Option D, keep trade secrets out) are in the idea log and in `DECISIONS-ROUND-2026-11-17.md`. `CLAIMS-DRAFT-v7.md` (copied from v6; v1–v6 not overwritten) adds dependents **175–183**.

- **175:** names the three lines of claim 93 as Commercial, Military, and Private, with the worst-to-best order.
- **176–179:** the same three lines on the computing package of claim 14; claim **178** (Military line) is generic only (rugged, ceramic, hermetic, or climate-hardened feature) and is flagged for counsel and export review, including 35 U.S.C. 181. No named platform, weapon, or defense field is claimed.
- **180–183:** manufactured or sourced in the United States; the United States and one or more allied countries; or a global region. Region only. Recipes, settings, cutoffs, supplier lists, cost models, and US-only factory-line setups are not claimed.

Independents 1–14 stay floorless. No multiple dependents. No “about” in claim text. Placement, fiber-to-base, and spinning wording was not tightened (counsel list). Intended fee posture: **14 independent, 183 total**; office fees **$8,240** (or **$8,600** if 17 independents). Derivation: $400 + 11 × $120 + (183 − 20) × $40 = $400 + $1,320 + $6,520 = $8,240; or $400 + 14 × $120 + $6,520 = $8,600. Nothing filed.

Live draft is now `CLAIMS-DRAFT-v7.md`. v6 remains frozen at md5 `3d513f95a40a0d46bf7c466e32c4818b`.

## 15. v8 update (17 Nov 2026, after)

project’s direction is in the idea log and in `DECISIONS-ROUND-2026-11-17.md`. `CLAIMS-DRAFT-v8.md` (copied from v7; v1–v7 not overwritten) adds dependents **184–195**. These restate already-described scales only. Independents 1–14 stay floorless. No multiple dependents. No “about” in claim sentences. No named product wattage is claimed. Placement, fiber-to-base, and spinning wording was not tightened (counsel list).

- **184:** computing package of claim 14 at a handheld or wearable, laptop / workstation / edge, tray or rack, multi-rack campus, or vacuum / space-facing / orbital form or place of use.
- **185–186:** handheld or wearable, and laptop / workstation / edge, with 1, 2, or 4 towers; handheld or wearable also has at least one optical lane and package-or-base cooling without a rack CDU.
- **187–188:** tray or rack sites 12 to 24; campus or vacuum / space-facing / orbital use.
- **189–190:** cooling-path and power-source scales already described (USB, barrel or jack, home or office outlet, dryer outlet, tray / rack / campus / space-facing facility power). Modelled hook-up caps stay out of the claims.
- **191:** single storage element on a single optical lane (smallest component).
- **192–193:** factory method of claim 96 at a single tile or a bonded tower; method of claim 99 on a package with 1, 2, or 4 towers, or with 1 to 48 towers.
- **194–195:** computing system of claim 9 at a tray, a 12-to-24-site rack, or a multi-rack campus; memory tower of claim 13 in a 1 / 2 / 4-tower package or a 1-to-48-tower package.

Intended fee posture: **14 independent, 195 total**; office fees **$8,720** (or **$9,080** if 17 independents). Derivation: $400 + 11 × $120 + (195 − 20) × $40 = $400 + $1,320 + $7,000 = $8,720; or $400 + 14 × $120 + $7,000 = $9,080. Increment versus v7 is 12 dependents × $40 = **$480**. That was the mid-v8 count, before dependents 196–199. v7 remains at md5 `a2a314f2a90d7d891d2949161bdbed0e`. The live count after 2:47– is in §16. Nothing filed.

## 16. v8 addendum (17 Nov 2026, after 2:47–)

project’s 2:47– directions are in the idea log and in `DECISIONS-ROUND-2026-11-17.md`. The same live draft, `CLAIMS-DRAFT-v8.md` (v1–v7 not overwritten), adds dependents **196–199** after the 2:42 PM scale-range set 184–195. These combine already-described cooling, spare-volume, quantum-rack *use*, and form-factor elements only. Independents 1–14 stay floorless. No multiple dependents. No “about” in claim sentences. No processor core, qubit, error-correction method, or fridge is claimed. Placement, fiber-to-base, and spinning wording was not tightened (counsel list).

- **196:** computing package of claim 14 cooled by already-described hybrid pump, taller external loop, and/or flood-gate flow control, without requiring an air fan.
- **197:** volume not occupied by an air fan used for already-named or already-described elements (heat-to-energy recovery, charging or powering a top piece, a hybrid pump or hollow-core micro-assist, an additional tower or lane, a shutter, a cycler, or a flood-gate).
- **198:** package of claim 14 used as a control or memory package in a quantum-computing rack or other quantum-computing apparatus, with already-described HoldGate, gating, TwinPath, activity signal, shutter or cycler, and pump or flood-gate features. Place of use only. No qubit claimed. Written so as not to depend from claim 196.
- **199:** fanless package of claim 196 at the already-described handheld or wearable, laptop / workstation / edge, tray or rack, campus, or vacuum / space-facing / orbital scales, written so as not to be a multiple dependent of claim 184.

Intended fee posture: **14 independent, 199 total**; office fees **$8,880** (or **$9,240** if 17 independents). Derivation: $400 + 11 × $120 + (199 − 20) × $40 = $400 + $1,320 + $7,160 = $8,880; or $400 + 14 × $120 + $7,160 = $9,240. Increment versus the 2:42 PM 14/195 count is 4 dependents × $40 = **$160**. Increment versus v7 (14/183) is 16 dependents × $40 = **$640**. Live draft remains `CLAIMS-DRAFT-v8.md`. Nothing filed.

## 17. v9 update (17 Nov 2026, after)

Copied from frozen v8 (md5 `5f18d012d2c0dc4b7f8144237cb844ac`) after the improvement / tiers / generations write-up, organized sims, math, pre-drawing check, and FIG. 49–50. **No new numbered claims.** Live draft is `CLAIMS-DRAFT-v9.md`, still **14 independent / 199 total**. Fees unchanged: **$8,880** (or **$9,240** if 17 independents). The embodiments (cheapest / in-between / best-in-slot × Commercial / Military / Private, five selling generations) are in CONCEPT §30 and already within dependents 175–199. Independents 1–14 stay floorless. v8 was not overwritten.


## 18. v10 update (17 Nov 2026,  all-ways pass)

Copied from frozen v9 (md5 `66a68b41822707b683d1d50b45e4b952`). Claims 1–199 unchanged. **New optional dependents 200–210** (11) come from CONCEPT §31 items R1, R2, R4, R5, R6, R10, R16, R22, R39, R12, R13. Each depends from one earlier claim and adds no new element beyond "may use X with Y" of pieces already in the drafts. Four rest on the chat words (basis W: 202, 203, 204, 208); seven rest on older-draft details whose chat origin was not found, marked [origin to confirm] (choice A12): 200, 201, 205, 206, 207, 209, 210. Claim 204's sandwich-panel alternative carries an export flag from PPA-3 (choice A11). Independents 1–14 stay floorless. Live draft is `CLAIMS-DRAFT-v10.md`: **14 independent / 210 total**. Fees: **$9,320** (or **$9,680** if 17 independents). Derivation: $400 + 11 × $120 + (210 − 20) × $40 = $9,320; $400 + 14 × $120 + $7,600 = $9,680. Increment versus v9: 11 × $40 = **$440**. If counsel trims all 11, the count returns to 14/199 ($8,880 / $9,240). Strict check: `STRINGENT-CHECK-v10-claims-2026-11-17.md` (13 PASS / 0 FAIL). Nothing filed.

### 18.1 Origin and export decisions (17 Nov 2026)

project, verbatim: “1. Yes 2. Yes go” (1 = A12, were all the ideas in the original 6 drafts the: yes; 2 = A11, keep the export-flagged cooling and hull pieces for the lawyer to review: yes, kept). In `CLAIMS-DRAFT-v10.md` the seven notes on claims 200, 201, 205, 206, 207, 209 and 210 now read “origin confirmed by inventor, (verbatim "1. Yes 2. Yes go")”. Claim 204's sandwich-panel alternative and the other export-flagged items read “kept; counsel export review”. No claim text, numbering, count, or fee changed (still 14 independent / 210 total; $9,320, or $9,680 at 17 independents). Counsel still decides inventorship and export treatment. Nothing filed.

## 19. v11 update (17 Nov 2026,  refresh, inventor picks)

Copied from frozen v10 (md5 `1db53e092f737cdc07fc9c4b201daad5`); v1–v10 untouched. Claims 1–210 unchanged. **New optional dependents 211–218** (8) come from the picks: A1 (211), A2 (212), A5 (213), A6 (214), A8 (215), A9 (216), A7 default (217) and A7 optional distinct build (218). Each depends from one earlier claim (14, 207, 14, 96, 184, 198, 14, 217), is generic, carries no numeric setting (the default of six ratings stays in the source note, not the claim), and has a dated source note (“” or “”). Export flags: 213 (PPA-3 source) and 216 (PPA-5 source), both “kept; counsel export review”. A3, A4 and A10 are written in the PPA addenda only (the original-6 applications have no claim drafts in this folder). Military use (claim 215) stays the generic line, flagged for counsel.

Fee (micro-entity electronic): 14 independents, 218 total = $400 + 11 × $120 + (218 − 20) × $40 = $400 + $1,320 + $7,920 = **$9,640**; with 17 independents = $400 + 14 × $120 + $7,920 = **$10,000**. Versus v10 (14/210, $9,320 / $9,680): +8 × $40 = **+$320**. Without the 19 optional dependents added since v9 (200–218): 14/199 = $8,880, or $9,240 at 17. Strict check: `../STRINGENT-CHECK-v11-claims-2026-11-17.md` (21 PASS / 0 FAIL).

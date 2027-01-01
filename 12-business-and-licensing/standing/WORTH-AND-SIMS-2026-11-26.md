# Worth filing + sims — Thu Nov 26 2026, ~2:05– (America/Los_Angeles)

PRIVATE. the project, sole inventor, 100% the. Answers (verbatim): "." Folds in: all 16 choices picked ("Ok yes, all please") — tagged "picked " in sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md.
Nothing filed, paid or sent. No claims or drawings touched. Sims are first-order pointers on public constants, not hardware proof. Secrets/sealed are named only. Not legal advice; counsel/counsel confirms.

Checks: start — protected tree 124/124 OK; backup backups/pre-worth-sims--20261126-140516.tgz (sha256 f4298f69…a4340). End — see bottom.

## 1. The 19 not filed
| Group | Rows | What |
|---|---|---|
| Rules — Syldrun | #41 (name Syldrun), #88 (inventorship-preservation), #90 (cards-and-solve) | 3 Syldrun rules |
| Rules — general standing process | #120 (ingest-all into step 4), #124 (apply materials ideas to all) | 2, not Syldrun-specific |
| Trade secret | #30, #43 | named only |
| Sealed | #294, #303, #304 | named only |
| TS candidates | #296, #297, #298, #299 | named only |
| Open, fileable | #295, #300, #301, #302, #305 | below |
So the owner guessed mostly right: 3 of the 5 rules are Syldrun; 2 are general working rules. Rules are not patentable products; nothing to file.

## 2. The 5 open inventions — sims, prior art, worth, verdict
Scores 1–5 (5 = best). Filing cost: one PPA-19 at the micro fee ($65 if under 100 sheets, per STANDING-2026-11-26 / USPTO fee table) covers all of them; adding a row costs ~$0 extra.

### #305 Hexagon spider self-driving factory (+ picks #6–#8, #11–#16)
- Sims: HX9 wind 25 m/s safety factor 3.6–24.7 (weakest: 20 t, raised 6 m, tripod 3.6; six-down 6.2) PASS. HX10 split speed-up with 15% shared work: 2→2.0x, 4→3.9x, 6→5.7x, 12→10.1x PASS (real c still OPEN). HX11 omni speed: legs ~1–5 km/h public → road travel must be on the split-trailer wheels; needs_sim. HX5 random interlock rerun 3/3 PASS.
- **New failures (stand-in code, not the design):** HX7 — the interlock lets the body drive while still lifted (no "lower" state). HX8 — rejoin accepted when not parked/levelled. Fix offered as sealed choice #19 (not picked).
- Prior art (Google Patents): US11989009B2 NASA stacked-hexapod "Assemblers" with swappable end-effectors and reconfiguration; CN113073866B mobile construction robot with quick-swap process packs; CN113911229B deformable hexapod; modular drive units that join into a road vehicle (TREA app, CN112373597A). None found combining road-legal split-trailer travel + legged hex factory + split into autonomous worker sections + rejoin under park/level interlocks.
- Novelty 3, value 4, claim risk medium. **Verdict: FILE in PPA-19 (lead invention).**

### #301 Self-building factory that drives to site and unpacks (+ pick #9)
- Sims: A2 days to grow 100x — closure 0.9, doubling 30 d: p50 300 d; closure 0.5, doubling 365 d: p50 3,282 d. Doubling time dominates and is OPEN. A3/pick #9: 40 ft HC module fits width, sits at 4.1 m height (needs drop-deck), and a full 30 t box breaks 80,000 lb gross → ~21 t per module cap. PASS with limits.
- Prior art: Machina Labs US2025/0135664 (folds to container, unfolds into robot cell); US2008/0178537 (auto-expanding modular plant); US12774614 (container factory); US11767680; NASA 1980 seed factory. Drive-itself-to-site + self-unpack + self-build is close to these.
- Novelty 2, value 4. **Verdict: FILE in PPA-19, only as part of the #305 family** (alone it is weak).

### #302 Ask-first + all-undoable learning observer (+ self-diag, pick #5)
- Tests: full suite 173/173 PASS (run in place, no bytecode written); kit S7 24/24; O8 gate/undo 3 seeds PASS. Pick #5: random label noise to 30% still learned (1.0); habit-approving a band of bad actions drops accuracy to 0.90/0.82 → labels need audits. O7: approval waits fine at 10–50 asks/hr vs a 60/hr human; stalls above.
- **New failures:** O5 — the stand-in gate trusts a caller-passed "approved" flag (anyone can pass True). O6 — "all-undoable" can't hold for motion, sends or burned material. Fixes offered as sealed choices #17, #18 (not picked).
- Prior art is heavy: US12688323 (Jul 2026, AI pre-execution governance, hold + human oversight + default-deny); US20260244749 (approval token bound to action + tamper-evident log); US12732509 (rollback/remediation); GB2608800.5 (compensating undo); CN122285067A (agent rollback).
- Novelty 2 (generic) / 3 (the learning-from-approvals + tiers + CUDA-side channel + cross-hardware use), value 4, claim risk high. **Verdict: FILE in PPA-19, narrowed to the specific combos.** Generic ask-first/undo is not ownable.

### #295 Food security / self-sufficient farms
- Sims: F2 calories need ~300 m²/person (potato field) to ~770 (wheat); greenhouse tomato ~100 m², stacked lettuce ~60 floor-m² give vitamins, not enough calories → needs a staple-crop lane. F3: 1 MW compute heat warms ~2.0–3.9 ha of greenhouse. F4: ~178 people/MW on a staple greenhouse (yield assumption OPEN). PASS.
- Prior art: Penn State US20260302791 (pub Oct 1 2026: CEA + data-centre waste heat + CHP); Indian app on data-centre heat for hydroponics. Staffing/immigration questions go to counsel.
- Novelty 1–2, value 2 (social value high). **Verdict: fold in as a short rider in PPA-19** tied to the waste heat + ice water + #301/#305 delivery. Not worth its own filing.

### #300 Old-TV (CRT) mechanisms applied
- Sims: C2 a 2–5 mT yoke turns 10–25 kV electrons 11–48° → steering works for electron beams only, not light or neutral parts. C3 shadow mask passes only 15–25%. C4 degauss reset ~0.3–1 s. PASS as known physics.
- Prior art: 50+ years of CRT patents (EP0335245, US5198960, US5270753); e-beam steering in welding/lithography.
- Novelty 1, value 1–2. **Verdict: FOLD IN LATER**, only where a specific use is new. The shadow-mask use goes with the TS lane (pick #1).

## 3. Secrets and TS candidates (named only)
- #296, #297, #298, #299: **keep secret** (better than filing). Picks #1–#4 go with them, also secret.
- #30, #43: **keep secret.**
- Caveat for counsel: a secret only stays protected if it can't be learned from a sold product. Check this before any sale.
- #294, #303, #304: sealed, not filed.

## 4. PPA-19 recommendation
One PPA-19, about $65 micro:
- Lead: #305 with #301 as one family, plus picks #6–#9 and #11–#16.
- #302 narrowed, with self-diag and pick #5.
- Pick #10 (ring buildup for RV1) if RV1's filed text lacks it; counsel to check new matter.
- #295 as a rider.
- Hold: #300.
- Exclude: #1–#4 (secret), #303/#304, #30/#43/#294.
- Pick #6 is a gait layered on the leg-count options, not a replacement. Alternating half-set works on any even count ≥6: margins 0.50/0.71/0.87 R for 6/8/12 legs; all-down 0.87/0.92/0.97 R.
- Timing: before showing any of it to anyone; target around counsel, Dec 7. counsel to settle sealed choices #17–#20 first if selection open them.

## 5. Picks — pass/fail
| # | Parent | Result |
|---|---|---|
| 1, 3, 4 | #296/#297/#299 | PASS (named only) |
| 2 | inspection | PASS feasible; lab access/cost OPEN |
| 5 | #302 | PASS |
| 6 | #305 | PASS (margins above) |
| 7 | #305 | PASS with rule: fast changers pay on minute tasks; ~10-min heavy swaps only on hour-scale tasks |
| 8 | #305 | PASS (≤~10 kg; rigid hand above) |
| 9 | #301/#153 | PASS with weight/height limits |
| 10 | RV1 | PASS: buildup 16–318x; bandwidth/thermal lock limits; RV1 still needs_sim |
| 11 | #305 | PASS: outriggers hold ~1.06 R with 2 legs as arms |
| 12 | #305 | PASS: 10 t counterweight fits one road section |
| 13 | #262/#305 | PASS, light duty (1–5 kg) |
| 14 | #305 | PASS: role pipeline makespan 305 vs 702 generalist |
| 15 | #305 | PASS (geometry) |
| 16 | #305 | PASS on smooth panels (294–1,472 cm² for 50 kg, SF 3); fails dusty/rough |
16/16 pass, 0 fail.

## 6. Top needs_sim rows (ranked by catalog planning mid value + claim risk)
| Row | Sim | Result |
|---|---|---|
| #3 campus | LFP peak shave to 80 MW | 0.5 h→11%, 4 h→91% shaved; buffer only, loses 8–15% round trip. PASS |
| #2 Pykrete-X | melt at 15 °C water, U 0.5 | ~2 mm/day, ~7.5 W/m² cooling to hold. PASS with cooling |
| #264 super cable | one vs ten cables, equal copper | 6,880 W both. **FAIL: no loss gain**; gain only from more copper, shorter run or higher voltage (sealed choice #20) |
| #147 store fill | fill-gaps-with-smaller | 0.41→0.61→0.70. PASS |
| #168 jam divert | ρ 0.95 | p99 72→13 (K8)/8 (K4); diverts 9–18%. PASS |
| #169 priority | 5% priority | priority wait 0.87 vs normal 5.83 (baseline 5.58). PASS |
| #152/#153 container-as-rack | 40 ft HC | 756 U racked vs ~1,110 U filled (1.5x volume) but power/cooling binds. PASS on volume |
| #107 Syldrun heat scheduling | RC model | peak rise 56.5→33.3 °C, same work. PASS |
| #286 H-tree (PPA-18) | 6 levels, 1% link fail | 0 skew; reach 94.5%→99.95% with alt branch. PASS |
| #92 converter pair | — | peak ¼, average unchanged. PASS peak / FAIL average (already in row) |
| #81/#97 coatings | 10 surfaces / 50 bounces | 0.665→0.975; 0.605→0.951. PASS |
| #155 pinhole lasers | energy/bit | 4–100 fJ/bit; drivers/receivers OPEN. PASS |
| #165 hollow pipes | beam spread | 2 mm waist ≈6.4 mm at 10 m; 100 m needs relay. PASS |
| #187 dual-path sync | skew | ~1.8 ns/m to deskew. PASS |
| #148 split/rejoin | k pieces | best ~k4 (0.88 vs 1.30), worse at k8. PASS until jitter |
| #174 shoulder lanes | ρ 0.98 | p99 145→10.5. PASS |
| #80 branching | — | geometry/timing only, no energy gain. PASS |
| #78 grating | 600 lp/mm, 1550 nm | 68.4° first order; 1000 lp/mm gives no first order at 1550 nm. PASS |
| #156 add-drop | no-return | saves ~0.98 µs/100 m. PASS |
- **Count of the 161:** 26 done this run (21 above + 5 open new). 135 remain. #108 (secret piece), #43, #294 and #296–#299 skipped as named-only.
- **All sims this run:** 53 records. 45 PASS, 7 FAIL or partial, 1 needs_sim (HX11).
- New failures: 5 (O5, O6, HX7, HX8, ROW264). O7 is a load limit; ROW92 was already known.

## Sources
- INVENTIONS-MASTER.md
- WORDS-MASTER.txt
- STANDING-2026-11-26.md
- supermax-step4- (SIM-COVERAGE, SUPERMAX-RESULTS, sealed file)
- CATALOG-PER-ITEM-BREAKDOWN-PRIVATE.md (planning mids)
- 10-software-code/swstack (askfirst.py, interlocks.py, selfdiag.py)
- Google Patents/Justia items cited above, web searched Nov 26 2026
- NASA CP-2255 (1980)
- 23 CFR 658
- Public yield/optics/queue constants as tagged in standing/worth-sims-/sims.py and RESULTS.json

## End checks 
Protected tree 124/124 OK. 10-filing-packet 54/54 unchanged. Inventions master unchanged. Words master changed during the run (the parent logged –); this run did not write to it. Files 600, folders 700. Backup: backups/post-worth-sims--20261126-141328.tgz (sha256 ee07b643…128ab), tar listing OK.

---
# ADDENDUM — Thu Nov 26 2026, ~2:19– (America/Los_Angeles)
The words (2:18 PM, verbatim): "?"
Nothing filed, paid or sent. No claims, drawings or filed packets changed. Secrets are named only.

Checks: start — protected tree 124/124 OK, 10-filing-packet 54/54 OK; backup backups/pre-audit--20261126-141859.tgz (sha256 baac63ae…dd198). End — see the bottom.

## A. Fixes #17–#20 (picked , the) applied and re-tested
- Code (backups *.pre--*):
  - swstack/askfirst.py: #17 one-time approval token bound to the exact action, checked by the gate; #18 tiers (critical or irreversible always ask; reversible non-critical runs undoable; irreversible is never shown as undoable).
  - swstack/interlocks.py: #19 "lower" state before drive; rejoin needs park + level.
  - tests/test_all.py: 3 new tests.
- Wording notes: standing/audit-/CLAIM-WORDING-NOTES-.md (#302, #305, #264 with #20). No filed claims changed.
- Full suite **176/176 PASS** (was 173); kit S7 24/24.

| Test | Before | After |
|---|---|---|
| O5 caller-asserted approval | FAIL | **PASS** (bare True, wrong-action token, other-approver token, reused token all refused; 0 of 20,000 forged tokens accepted) |
| O6 irreversible actions | FAIL | **PASS** (always asks; undo honestly leaves it done) |
| O7 approval backlog | FAIL above human rate | **PASS with a limit**: only critical/irreversible asks reach the owner. At 120 actions/hr with 30% critical, that's 36 asks/hr, p90 wait 4.1 min. At 200/hr with 30% critical (60 asks/hr), p90 is 14.8 min, so the real mix is OPEN. |
| HX7 drive after lift | FAIL | **PASS** |
| HX8 rejoin when unparked | FAIL | **PASS** |
| ROW264 super cable | FAIL (no gain at equal copper) | **PASS under #20 wording**: equal copper gives 6,880 W either way; doubling voltage gives 1,720 W; doubling copper or halving length gives 3,440 W |
| HX5 random interlock trials | PASS | PASS (now also checks "raised and not parked") |

## B. Coverage audit — mats, secrets, making methods
**the owner is right: the standing under-counted.** Sources checked:
- WORDS-MASTER.txt (1,893 entries; 132 matched mats/secret/making words)
- Master §1 and §2
- trade-secrets-private (TS catalog, S01–S12 list, MAKING-METHODS- pointer, reservations), named only
- nuclear-private (named only)
- STEP4 registry and supermax- run.py
- Catalogs (full private, per-item, tier catalog with the 129-material palette)
- Screenshots INDEX (public references only, no new mats)
- notebook transcript and –

### Every item, by name (secrets named only)
| Item | In master? | Filed / kept |
|---|---|---|
| TS-M01 to TS-M10 new media (N1–N10, 771 candidates) | yes, bundled in row #30 (counted as 1) | TRADE SECRET |
| Reserved liquid-metal paste base (media A) | yes, §2 item 6 (not counted) | recipe TRADE SECRET; dual-use idea row #105 |
| Reserved heat-store medium (media B) | yes, §2 item 8 (not counted) | recipe TRADE SECRET |
| BAs growth / making chamber (S01) | **MISSED** → row #306 | TRADE SECRET |
| Boron-seeded BAs method (S11) | **MISSED** → row #307 | TRADE SECRET |
| Multi-chamber + recapture + ported-mold methods (S12) | **MISSED** → row #308 | TRADE SECRET |
| Better / new boron target (reservation) | **MISSED** → row #309 | TRADE SECRET (reserved); OPEN |
| Diamond-replacement the-only blend-film methods (DM) | **MISSED** → row #310 | TRADE SECRET |
| Counter-agent and coated-channel recipes | **MISSED** → row #311 | recipes TRADE SECRET (the coated-channel use is in PPA-17 open text) |
| The reserved new semiconductors  | **MISSED** (folded, no row) → row #312 | TRADE SECRET |
| The reserved superconductor invent  | **MISSED** → row #313 | TRADE SECRET |
| The reserved low-cost better conductors  | **MISSED** → row #314 | TRADE SECRET |
| Secure contract-fab strategy (TS-STRAT) | **MISSED** as a row → row #315 | TRADE SECRET / sealed strategy |
| The ideas as crystal-growth process ideas | §2 item 12 (not counted) | not filed; kept with #306–#308 |
| TS-MC1, TS-MC2, TS-LY1, TS-TR1, TS-ST1 (today) | rows #296–#299 (5 methods counted as 4) | TRADE SECRET |
| TC1 paste fallback, TC2 making-method niche | sealed cards | SEALED |
| Nuclear track | row #43 | separate, sealed |
| Iron-based SC wire use | §2 item 1 | in filed text of PPA-16, 17, 18, FS-E |
| CFRP | §2 item 2 | PPA-3 (claim 7) |
| Aerographite | §2 item 3 | **not named in any filed text** (aerogel is, in PPA-17/18); fold in later |
| BAs film use / blends | §2 item 4 | PPA-17 (#274) |
| Sodium-ion line | §2 item 5 | PPA-17 text |
| Cold stage in cold liquid | §2 item 7 | PPA-3, PPA-17, PPA-FS-G |
| Radiative film, the coated-channel variant | §2 item 9 | PPA-17 |
| Cooling stack: Cu pillars, Cu-diamond | §2 item 10 | Cu pillars in PPA-17; Cu-diamond not named |
| Molecule-design families | §2 item 11 | PPA-14 |
| Pykrete-X | row #2 | PPA-2/3 |
| Materials redesign, stretch/breathe materials | rows #122, #123 | per their rows |
| Open making combos | rows #274, #282 | PPA-17 |
| Self-building factory, spider factory | rows #301, #305 | PPA-19 plan |
| 129-material palette (127 public substances plus the 2 reserved media) | tier catalog only (not counted) | a library, not inventions; ~24 named by exact name in filed text, the rest used through general classes |

**Added to the master:** 10 rows, #306–#315, with the words and dates as source tags. The master also gets a canonical register section, MS-01 to MS-43 plus LIB. Backup: INVENTIONS-MASTER.md.bak-*-pre--audit.

### New totals (from standing/audit-/count_register.py)
- Master rows: **315** (was 305): 286 filed, 5 rules, **16 trade-secret rows** (was 2 + 4), 3 sealed, 5 open new.
- **Named trade-secret items: 29** (was 6):
  - 10 TS-M media
  - 2 reserved media
  - 10 new rows (#306–#315)
  - 5 of today's methods
  - 1 crystal-growth ideas
  - 1 nuclear track
- 7 filed rows keep a secret piece (unchanged).
- **The materials: 26**:
  - 10 TS-M
  - 2 reserved media
  - 3 reserved (semis, SC, conductors)
  - better boron
  - 9 open §2 materials
  - Pykrete-X
- Plus the **129-material library**.
- **Making methods: 16.**
  - 11 secret methods: #306, #307, #308, #310, #311, crystal growth, and the 5 from today.
  - 1 secret strategy: #315.
  - 2 filed open making combos: #274 and #282.
  - 2 open new (PPA-19): #301 and #305.

### Why they were missed
1. The standing counted only numbered §1 rows. §2 (materials) restarts at 1–13, so the row parser skipped it as duplicates.
2. Secret items lived only in private catalogs as pointers. Under the "folded in, not a new unique row" rule (and others), they never got rows.
3. Bundled rows (#30 = 10 media; #296 = 2 methods) counted as one each.
4. Step 4 (run.py) used 14 private catalog section headings and 11 material IDs as stand-in items, not the items themselves. The ingest registry is stale (260 rows, Nov 21).
5. 's verbatim was pending until today.
**Fix:** one canonical register in the master plus count_register.py, which counts §1 rows, §2 materials and each named secret once, and asserts that the totals add up. Headings are not items.

### File vs secret for the newly counted items
- **Keep secret:** #306–#311 and #315, plus the crystal-growth ideas. These are processes and a strategy used inside the operation, which buyers can't see in a product.
- **Flag for counsel:** compositions that would be sold (TS-M media, media A/B, and #312–#314 once real) can be analysed by buyers. A secret only holds while unsold. Before any sample kit or sale (the private catalog lists sample kits), decide whether to file or accept that risk. Structure-type media that show in a product should be filed before they're sold.
- #309 stays reserved (OPEN, not shown to exist).
- **PPA-19 scope:** unchanged by the secrets. Aerographite gets folded in later. The CRT pairings (C below) go in only if selection open sealed choices #21–#25.

### Sims for newly counted items (public physics only, no recipes)
| Item | Result |
|---|---|
| #313 superconductor vs copper | Pays only at high current: copper loses 17 W/m at 1 kA and 69 W/m at 2 kA per 1,000 mm², vs 10–40 W/m cryo cost. PASS at high current only |
| #312 semis as mover vs switch | Semis lose ≥581× copper as movers. PASS (switch role) |
| #314 cheap conductors | Aluminium baseline to beat: 1.64× area, 0.49× mass. PASS (baseline) |
| #315 split-secret | Full leak odds p^k, e.g. 4 partners at p 0.05 → 6e-06 (collusion breaks it). PASS |
| #309 better boron | needs_sim (OPEN): no structure defined |
| #306–#308, #310, #311 | Private sims stand (TS catalog §1: worst case trails the strongest public design, mid and best beat it). Not re-run |

## C. #300 old TVs — what was inside and what was special
**The words (Page D):** "Older tv's had something inside like a reactor or whatever was used before newer tv's can be applied to my stuff. Take those mechs, techs, and principles. Apply to all."
**Honest note:** No TV model or part is named. The "reactor-like" thing is the picture tube (CRT), a glass vacuum bottle with an electron gun. Row #300 lists the parts the analysis mapped from the words. What was special about each:
- **Electron gun:** a hot cathode boils off electrons, which are sped up by ~25,000 V into a fine beam. It isn't a reactor, and nothing nuclear.
- **Deflection yoke:** copper coils whose magnetic field sweeps the beam across the screen about 15,700 lines a second, with no moving parts.
- **Flyback transformer:** makes the ~25 kV and recycles the coil energy every line instead of wasting it.
- **Shadow mask / aperture grille (Sony Trinitron):** a metal sheet with hundreds of thousands of holes or slots so each beam hits only its own colour dot. Later masks were Invar so heat didn't misalign them.
- **Phosphor screen:** glows where electrons hit; the glow fades over µs to ms.
- **Degaussing coil:** a fading AC field at power-on that wipes stray magnetism.
- **Getter:** a barium film that soaks up stray gas, keeping the vacuum for decades.
- **Leaded glass:** blocks the soft X-rays the beam makes.
- **Pre-1970s sets also had vacuum tubes (valves):** electron flow in a vacuum, very tough against radiation.

**Sims:**
- CRT1 flyback recycle: ~71 W circulating, ~64 W saved at 90% recovery
- CRT2 getter life: 3–3,000 years, depending on leak rate and getter size
- CRT3 phosphor as a data buffer: **FAIL** (200 b/s to 2 Mb/s max); fine as a slow latch or indicator
- CRT4 mask drift: steel ~120 µm vs Invar ~12 µm over 20 K and 500 mm
- C2 yoke: steers electrons only
- C4 degauss: ~0.3–1 s reset
- CRT5 vacuum-channel parts: radiation-hard (NASA)

**What could still be fileable in combination** (novelty OPEN; all are sealed choices, not picked):
- **#21 flyback-style recapture in the path drivers / energy door:** the best candidate, tied to the energy-door and recapture rows.
- **#23 Invar-class holed mask placing pinholes in the pinhole light store (RV6):** candidate.
- **#22 getter in the sealed vacuum pockets / bubbles / stores:** weak alone (VIP getters are public, US5505810A); only in the combination.
- **#24 degauss reset for the magnetic latches and float steering:** candidate in combination.
- **#25 vacuum-channel control for the space lanes:** weak (US9147755B1, NASA).
- The mask used in making stays with the trade secret (pick #1).
- Alone, every TV part is public. Only the pairings could be new; counsel should run a search before claiming them.

## D. End checks
(Appended at the end of the run.)

End: protected tree 124/124 OK; 10-filing-packet 54/54 unchanged; files 600 / folders 700; suite 176/176; backup backups/post-audit--20261126-143104.tgz (sha256 1beb1ee5bc26c8f3), tar listing OK.

---
## ADDENDUM — PPA-19 plan of record (card)

The card (verbatim, all four options) and the IN NOW / COUNSEL-GATED lists are recorded in standing/STANDING-2026-11-26.md (addendum of the same date and time) and in 09-new-ideas/ppa19-fill-/PPA19-FILL-LIST-.md. This supersedes §4 of this file. Pages (best / mid / worst): IN NOW 56 / 76 / 103; IN NOW + gated 69 / 94 / 128..

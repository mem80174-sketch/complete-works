
---
# ADDENDUM — Thu Nov 26 2026, ~2:20– (America/Los_Angeles)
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

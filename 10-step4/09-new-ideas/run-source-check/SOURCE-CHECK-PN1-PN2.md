# SOURCE CHECK — PN-1 and PN-2 (read-only)

**PRIVATE. Read-only check.** Nothing was filed, sent, paid, or contacted. No existing file was edited. Drawings stay HELD. This is not a legal opinion and not an inventorship determination; counsel decides that. Date of this check: Sunday, November 29, 2026, America/Los_Angeles (started).

**The request (, verbatim):** "."

**Short answer.** The 18 filed provisionals themselves were not rewritten. This check is of the unfiled drafts that add the parts lists, sub-assemblies and assembly steps those 18 do not have: **PN-1** (PPA-19 v4 plus later addenda) and **PN-2** (PPA-20A, 20B, 20C and the – addenda). Most numbered parts in PN-2 restate the filed texts or filed drawings. Most numbered parts in PN-1 are source-tagged to the rows, picks and messages. A defined set of **optional-engineering** items (implementation details, proposed assembly sequences, new numerals, and optional claim wording) is listed in §5 so the owner can accept or reject them. The 55 problem cards do not cover PN-1 or PN-2; those stay for when get everything file-ready.

Checksums at the start of this run: **protected 54/54, packets 132/132** (0 bad). End checksums are recorded in `CHECKSUMS-END.txt`.

---

## 1. Current versions used (newest assembled set)

Later runs did not rebuild the PN-1 or PN-2 bodies (their `pn1/` and `pn2/` folders are empty). The current texts are the protected packets plus the /// addenda sitting beside them.

| Piece | Path | Role | Date |
|---|---|---|---|
| PN-1 body (protected) | `03-unfiled/ppa-19-packet-2026-11-27` (src: `spec-body.md`, `claims.md`) | PPA-19 v4 specification and 80 claims | |
| PN-1 strength addendum | `09-new-ideas/run-pick5-/strength/PN-1-STRENGTH-ADDENDUM-.md` | OPTIONS only; body not edited | Sat Nov 28, 2026 |
| PN-1 narrowing addendum | `09-new-ideas/run-pick5-/strength/PN-1-NARROWING-ADDENDUM-.md` | OPTIONS only; body not edited | Sat Nov 28, 2026 |
| PN-2 20A (protected) | `03-unfiled/ppa-20-build-detail-draft` | Parts and assembly for PPA-1 to PPA-6 and FS-A; 10 claims | |
| PN-2 20B (protected) | `03-unfiled/ppa-20b-build-detail-draft` | Parts and assembly for FS-B to FS-G; 4 claims | |
| PN-2 20C draft | `09-new-ideas/run-pick4-/ppa-20c/PPA-20C-DRAFT.md` | Parts, sub-assemblies and proposed assembly for PPA-14 to PPA-18 | Sat Nov 28, 2026 |
| Template-fix addendum | `09-new-ideas/run-pick4-/ppa-20c/PPA-20-TEMPLATE-FIX-ADDENDUM-.md` | 57 new numerals 1101–1157; assembly-drawing lists | Sat Nov 28, 2026 |
| Named numeral sentences | `09-new-ideas/run-pick5-/numerals/NUMERAL-NAMES-.md` (and SENTENCES) | 99 FS-A drawing names; 7 optional names accepted | Sat Nov 28, 2026 |
| Drawing-item list (HELD) | `09-new-ideas/run-pick5-/drawings/EIGHT-MISSING-DRAWING-ITEMS-.md` | 7 new figures proposed; drawings not built | Sat Nov 28, 2026 |
| PN-2 strength / narrowing | `run-pick5-/strength/PN-2-STRENGTH-APPENDIX-.md`; `run-pick5-/strength/PN-2-NARROWING-APPENDIX-.md` | OPTIONS only | Sat Nov 28, 2026 |
| Combined upload-set draft | `run-pick5-/pn2/PN-2-PPA-20-COMBINED-upload-set-DRAFT-.pdf` | 77-sheet combined draft (not filed) | Sat Nov 28, 2026 |

Word sources used for tracing: (current through, Nov 29, 2026), `10-step4/STEP4-MASTER-INGEST-REGISTRY.json` (last mapped through / the lag fix, Fri Nov 27, 2026 — it does not yet include later messages), and the 18 filed specification texts under `09-new-ideas/run-pick14-/scratch/filetxt/`. Existing private source-trace notes for PPA-19, 20A and 20B were read, not edited.

**Note on a later recheck.** The filed-18 recheck said PPA-14 to PPA-18 had “no draft.” That is stale. PPA-20C is the draft for those five, and it is item 3 of the combined PN-2 set.

---

## 2. Counts (primary inventory)

A “part row” is one numbered row in a parts table, or a clearly enumerated kit or flying-unit part. Rows are counted once in the document that first lists them. The 99 FS-A names are counted only where they are not already a 20A row (39 additional). 20B §6 commanded-part rows (9) are included. Strength and narrowing addenda are counted as added features, not as part rows.

| Bucket | Count |
|---|---|
| **Total unique part rows (PN-1 + PN-2)** | **1,179** |
| PN-1 (PPA-19): §17 table + §16 flying-unit numerals + kits 1001–1009 | 83 + 20 + 9 = **112** |
| PN-2 20A table rows (PPA-1–6 and FS-A) | **253** |
| PN-2 20B table rows (FS-B–G), including 9 §6 commanded parts | 68 + 9 = **77** |
| PN-2 20C rows (PPA-14–18) | **641** |
| PN-2 template-fix new numerals 1101–1157 | **57** |
| PN-2 FS-A named drawing numerals not already in 20A | **39** |
| PN-1 claims (protected) | **80** (18 independent / 62 dependent, as of v4) |
| PN-2 claims (protected 20A + 20B) | **14** (10 + 4) |
| Added claim / definition / SA features in strength + narrowing addenda | OPTIONS only (see §5) |

### Trace classes (how to read the numbers)

A part can be both “project” and “filed.” “optional-engineering” is reserved for something in PN-1 or PN-2 that is **not** in the words master and **not** in the 18 filed texts or filed drawing labels. Proposed assembly *sequences* and new *numerals* for already-described parts are listed separately so they are not mixed with new invented parts.

| Class | Part-row count | What it means |
|---|---|---|
| Traced to the 18 filed texts or filed drawings | **1,067** (all PN-2 primary rows: 253+77+641+57+39) | The part is named or drawn in a filed provisional, or is a restatement / new numeral / sheet-label name for one. This includes the 57 new numerals and the 7 optional *names* on already-drawn shapes (those extras are also in the analysis list). |
| Traced to the words (section-level tags; message ids in §3) | **112** PN-1 parts, all section-tagged; plus the 20A split-body / opening-option rows and the picks that feed 20A §2, §4, §5, §6 (PICK196–200 and the  /  /  /  messages) | The words, picks, or invention rows. The 18 filed texts themselves were drafted from the earlier descriptions; those filed sentences were not re-matched word-for-word to the master in this check (see limits in §8). |
| optional-engineering **parts or names** (list in §5A) | **7** optional-named FS-A numerals (accepted on) + **57** new 1101–1157 numerals (the *concepts* come from 20B / filed text; the *numeral assignment* is optional) + suffix formalization 48A/B/C and 60A/B/C | Not new machines. Names or numbers added. |
| optional-engineering **implementation details** inside protected 20A (list in §5B) | **14 items** called out (materials, tolerances, process steps) | Present in 20A; not found in the 18 filed texts or the words master. |
| optional-engineering **proposed procedures and optional claim wording** (list in §5C–D) | 20C: 42 sub-assembly groupings, 47 assembly steps, tier labels; 20A/20B assembly orders where the filed text had none; strength/narrowing OPTIONS | Organization and claim options, not new part rows. |

---

## 3. Parts traced to the words (message ids and picks)

These ids come from the existing PPA-19 / 20A / 20B source-trace notes, confirmed against the current drafts. They are section-level, not a unique id on every single row.

### PN-1 (PPA-19 v4) — all 112 parts

| Where (spec / claims) | The source |
|---|---|
| §1–2, FIG. 1–2, claims 1–7 (factory, road-legal sections, park-and-level) | Rows #305, #301; pick #6 (tripod gait / all feet down); pick #19 (park/level before rejoin, lower state before drive) |
| §2 unpack, FIG. 3, claims 8–11 | #301; picks #9, #12, #14, #15 |
| §3 print method, FIG. 4, claims 12–15 | #301, #305; pick #174 (/ , speed-first) |
| §4 size family / hive / coupler, FIG. 5–6, claims 16–21 | Picks #7, #8, #11, #13, #16; #305 expansions |
| §5 space cluster, FIG. 7, **claims 22–24** | Row #318 (the card,  Nov 27, 2026: add #318; sealed space-dangerous lane out) |
| §6 aerial carrier, FIG. 8, claims 25–28 | #324; wind-standoff pick #169 |
| §7 observer, FIG. 9, claims 29–32 | #302; picks #5, #17, #18 |
| §8 memory packages, FIG. 10, claims 33–37 | Picks #170–#173; pick #179 (“For C. Yes”); claim 36 micro-rings = pick #10 (flagged as possible new matter vs 64/205,038) |
| §9 mechanical stop, FIG. 11, claims 38–44 | Picks #175–#178; “let’s have both”; all printers as the default |
| §10 fuel/power, FIG. 12, claims 45–46 | #319 rider |
| §11 nearshore, FIG. 13, claims 47–49 | #316 rider |
| §12 coastal sliver, FIG. 14, claims 50–51 | #320 civilian sliver only |
| §13 growing structures, FIG. 15, claims 52–53 | #295 rider |
| Recapture / claim 55 | The standing recapture rule |
| §14 waste-feedstock loop, claims 56–62 | (spiders doing garbage); picks #180–#184, #187, #189 |
| §15 mobile kits, claims 63–64 | (“all larger kits mobile”) |
| §15 driver units, claims 65–67 |, corrected |
| §6 ground-drive, claims 68–69 | (basis) |
| §10 no-petroleum, claim 70 | / (“No oil”) + pick #183 |
| §16 small flying work units, claims 71–78 | The small flying spider drones (Nov 27, 2026, key HSPYDRONE1); picks #97, #98, #117, #324; perch #191, climber-back dock #192, line-carry #193, tether #194, search planner #195 |
| Terrain kits 1001–1009, FIG. 21, claim 79 | kit table; #305, #318 |
| Site making order, claim 80 | v3 §2–§3 + speed-first order |

The PPA-19 private source-trace states that no new optional-engineering embodiment was added unless it had already been picked. This check did not find a PN-1 *part* that contradicts that. The later strength and narrowing addenda are optional OPTIONS and are not in the protected 80 claims (see §5D).

### PN-2 — rows that go to the later words, not only the filed 18

| Where | The source |
|---|---|
| 20A §2 split body, making order, opening options A–E, claims 9–10 | (the messages 1, 2, 3, 4, 6, 8);; (“The trailer had the split tech”);; #0023, #0045 (Nov 8), #0143 (Nov 12, “split bay”); PICK196, PICK199; opening options A–E = PICK200 (-card, “”) |
| 20A §4 tiers | PICK199; filed PPA-3 embodiments |
| 20A §5 site order | PICK197; filed PPA-4 numerals |
| 20A §6 integration order | PICK198; filed PPA-5 numerals |
| 7 FS-A P-basis names | Drawn shapes on filed FS-A sheets; **names written and accepted on ** (changeable) |
| Numeral suffixes 48A/B/C, 60A/B/C | (“”); applied in the numeral key, not in the filed sheets |

All other PN-2 part *concepts* are traced to the corresponding filed provisional (see §4). That is the right source for a build-detail draft. It is not a new word-for-word proof that every filed sentence was first spoken by the owner; the filed 18 are already on file.

---

## 4. Coverage of the 18 filed provisionals

None of the 18 filed texts has a parts-list table. Only PPA-2 (FIG. 3), PPA-3 (FIG. 5) and PPA-17 (FIG. 59) have a making-method figure. **PN-2 is the draft that supplies the lists.** “Full” below means a parts table covering the filed drawing numerals (or a documented remainder), plus sub-assemblies and an assembly order in PN-2. Assembly *drawings* A-1 to A-4 are listed but HELD for every filing.

| Filed provisional | App. no. | Parts list in PN-2 | Formal sub-assemblies | Assembly steps in PN-2 | Gaps |
|---|---|---|---|---|---|
| PPA-1 | 64/204,907 | **Yes** — 20A §2, 33 rows (20A lists 36 including split-body add) | No SA table in 20A (optional SA list only in the  strength appendix) | **Yes** — order of use + making/assembly order (split body, 8 steps) | Drawings HELD; numerals 55 and 58 not on filed sheets (DI-N2, DI-N3); 48/60 collisions (fixed only in the addendum as 48B / 60A) |
| PPA-2 | 64/204,951 | **Yes** — 20A §3, 21 rows | No SA table in 20A | **Yes** — 7-step making of module 100; filed FIG. 3 already shows a making flow | Drawings HELD |
| PPA-3 | 64/204,976 | **Yes** — 20A §4, 21 rows (29 of 32 found on drawings) | No SA table in 20A | **Yes** — yard and assembly order (shipyard 400). The template-fix heuristic that said “0 steps” was **wrong**. | Drawings HELD; 2 spec-only numerals in the filed text |
| PPA-4 | 64/204,991 | **Yes** — 20A §5, 24 rows (all 24 drawing numerals) + site-build paragraph | No SA table in 20A | **Yes** — site build and commissioning order (6 steps), plus connection order of use. Template-fix “0 steps” was **wrong**. | Drawings HELD; **optional materials** in the site-build sentence (busway, glycol, stainless/coated carbon steel — §5B) |
| PPA-5 | 64/205,008 | **Yes** — 20A §6, 17 rows (all 17 drawing numerals) | No SA table in 20A | **Yes** — integration order (6 steps) + return-pack order of use. Template-fix “0 steps” was **wrong**. | Drawings HELD; numerals 150 and 180 not on filed sheets (DI-N5, DI-N6) |
| PPA-6 | 64/205,021 | **Yes** — 20A §7, 20 rows (all 20 drawing numerals) | No SA table in 20A | **Yes** — building order S1–S6 | Drawings HELD; 48C / 60C collision fix only in the addendum |
| FS-A | 64/205,038 | **Partial** — 20A §8 about 117–132 rows + 39 added named numerals in the list. Filed drawings carry about 195 numerals; the filed spec text has almost none. | No SA table in 20A | **Yes** for one package (§8.7, 11 steps); not a figure-by-figure assembly of all 60 sheets | Largest remaining parts-list hole among PPA-1–6 / FS-A; 7 P-basis names; several process/material details from FRESH-SIM / the manufacturing guide are not in the filed FS-A text (§5B); drawings HELD |
| FS-B | 64/205,050 | **Yes** — 20B §2, 11 rows + 10 new rows 1101–1110 | No SA table in 20B | **Yes** — short assembly order | New numerals 1101–1110 are not on filed drawings; drawings HELD |
| FS-C | 64/205,061 | **Yes** — 20B §3, 18 rows + 15 new 11xx rows | No SA table in 20B | **Yes** | New numerals not on filed drawings; this section is **claim 20B-2A** (see §6) |
| FS-D | 64/205,065 | **Yes** — 20B §4, 10 rows + 2 new | No SA table in 20B | **Yes**, thin | Thin assembly; new numerals not on filed drawings |
| FS-E | 64/205,075 | **Yes** — 20B §5, 12 rows + 8 new | No SA table in 20B | **Yes** | New numerals not on filed drawings |
| FS-F | 64/205,084 | **Partial** — 20B §6, 9 commanded-part rows + 21 new 11xx rows, versus about 236 drawing numerals (many sheets are the repeated FS base set, not unique FS-F parts) | No SA table in 20B | **Yes**, thin (connect, commission one command at a time) | Biggest “thin list vs drawing count” gap; 21 new numerals formalize the old “further parts, unnumbered” list |
| FS-G | 64/205,090 | **Yes** — 20B §7, 17 rows + 1 new (1157); 14 of 17 found on drawings | No SA table in 20B | **Yes**, thin | Numeral 956 not on filed sheets (DI-N8); thin assembly |
| PPA-14 | 64/205,094 | **Yes** — 20C, 86 rows from the filed text/drawings | **Yes** — 8 | **Yes** — 9 steps, **proposed** (the filing states no order) | 11 spec-only numerals (some may be quantities); assembly drawings listed, HELD |
| PPA-15 | 64/205,101 | **Yes** — 20C, 198 rows | **Yes** — 10 | **Yes** — 11 steps, **proposed** | The filed spec has **no reference numerals**; 193 drawing-only numbers; “What it does” is taken from figure descriptions; assembly proposed |
| PPA-16 | 64/205,358 | **Yes** — 20C, 73 rows | **Yes** — 8 | **Yes** — 9 steps, **proposed** | 1 drawing-only, 4 spec-only; some drawing numbers are view labels, not parts; stats still mark 6 “left” |
| PPA-17 | 64/206,028 | **Yes** — 20C, 212 rows | **Yes** — 8 | **Yes** — 9 steps, **proposed**, and the filing already has FIG. 59 (11-step making method) | 3 drawing-only, 15 spec-only (some may be quantities); numerals 20 and 32 belong to an incorporated application |
| PPA-18 | 64/206,175 | **Yes** — 20C, 72 rows | **Yes** — 8 | **Yes** — 9 steps, **proposed** | 3 drawing-only (722, 724, 726), 1 spec-only (420) |

**Coverage summary.** All 18 now have a parts list in an unfiled PN-2 draft. Formal sub-assembly tables exist for PPA-14–18 only (42 SAs in 20C). Assembly *orders* exist for all 18 in PN-2, but for PPA-14–18 (and for any of PPA-1, 4, 5, 6 and FS-A–G that had no filed making order) those orders are **optional sequences of already-described parts**. No assembly drawing has been built (HELD).

---

## 5. optional-engineering list (each item, and where it is)

### 5A. Names and numerals added

| Item | Where | Notes |
|---|---|---|
| 732 “row headers of the matrix (source filings)” | FS-A FIG. 51; `NUMERAL-NAMES-.md`, basis **P** | Optional-named from the drawn shape; **accepted the name on **. The shape is on a filed drawing. |
| 734 “column headers of the matrix (target builds)” | FS-A FIG. 51; same file, basis **P** | Same. |
| 792 “remote package enclosure (outer box)” | FS-A FIG. 54; basis **P** | Same. |
| 800 “upper face sheet of the sandwich wall” | FS-A FIG. 55; basis **P** | Same. |
| 802 “lower face sheet of the sandwich wall” | FS-A FIG. 55; basis **P** | Same. |
| 824 “standard-rating line (dashed vertical)” | FS-A FIG. 56; basis **P** | Same. |
| 828 “distinct-width tier bar” | FS-A FIG. 56; basis **P** | Same. |
| Numerals **1101–1157** (57 rows) | Template-fix addendum §5 | New numbers, **not** on the filed drawings. The part concepts are restated from 20B paragraphs and filed claim elements (FS-B 10, FS-C 15, FS-D 2, FS-E 8, FS-F 21, FS-G 1). |
| Suffixes **48A / 48B / 48C** and **60A / 60B / 60C** | PN-2 narrowing appendix, numeral key; drawing-item list DI-N1 and DI-N4 | Optional formalization to fix one-numeral-three-parts collisions in 20A. Filed sheets are not edited. |

The other 92 of the 99 FS-A names are basis **S** (printed on the sheet) or **C** (sheet caption). Those names trace to the filed drawings, not to optional invention.

### 5B. Implementation details in protected PPA-20A not found in the 18 filed texts or the words master

These are the most important “optional-engineering” hits for inventorship review. They sit in the protected 20A specification (not an optional addendum). The v0.1 20A source-trace said nine unsourced kinds (including “busway”) were removed before build; **busway is still in the current text.**

| Item | Where in 20A (`src/spec-body.md`) | Why flagged |
|---|---|---|
| “DC bus 24 in copper or aluminium **busway**” | §5 site build and commissioning order (about line 193) | “Busway” is not in the 18 filed texts or the words master. It was on the unsourced-kinds removal list and remains. |
| Loop 60 in “**stainless or coated carbon steel** piping with treated water or **glycol**” | Same sentence | Not found in the 18 filed texts or the words master. |
| Split-body shells as “a frame of **steel or aluminium extrusions** with **composite or aluminium skin panels**” | §2 making and assembly order, step (1) (about line 96) | The split body itself is the (and earlier). This material/section recipe is not in the filed 18 or the words master. |
| Level-sensor tolerance “**0.5 to 3 degrees**” | §2 parts table, part 45 (about line 68) | “Inclinometer” is in filed PPA-1; the numeric band is not. |
| “**die-to-wafer copper-to-copper hybrid bonding**, **8 to 16 high**” | §8.7 step (7) (about line 419) | Not in the 18 filed texts or the words master. Run-2 trace points at the prism manufacturing guide / FRESH-SIM report (optional work product). |
| “**2.5D or 3D** assembly”; “**light-coupled seat**” | §8.7 step (8) | Same. |
| “**Dry-gas fill**” / dry nitrogen (part 240) | §8.3 table; §8.7 step (11) | “Dry nitrogen” not in the 18 filed texts or the words master. |
| Coolants of “**non-PFAS** kinds such as **water-glycol**, **synthetic esters** or **mineral oil**” | §8.3, part 244 | Not in the 18 filed texts or the words master. |
| “**Thin-film lithium niobate** on the base or interposer die only, at **room temperature**” | §8.7 step (2); part 114 | “Lithium niobate” and “room temperature” appear in filed PPA-17; this limited-use recipe in the FS-A package build is not in filed FS-A or the words master. |
| Related §8 process/material words also not in the filed 18 or the words master (from the “Made of” scan) | §8 tables: **through-vias**, **pin-fin**, **glass-core**, **co-fired**, **anti-reflection**, **pluggable** (lasers) | Same FRESH-SIM / manufacturing-guide source. Treat as optional implementation detail unless the owner adopts them in the words. |

Other “Made of” wording that merely repeats a class already in the filed text (for example HSLA / HY-80 / 450 MPa in PPA-3, 5 MWh and 800 V in PPA-4, 6 to 12 months of photoresist in PPA-6) is **filed**, not optional-engineering, even if those words are not in the chat master.

### 5C. Proposed procedures (optional-authored sequences of existing parts)

| Item | Where | Notes |
|---|---|---|
| All 20C assembly orders (47 steps), sub-assembly groupings (42), and tier labels | `PPA-20C-DRAFT.md`, each of §§14–18 | The draft itself says these are **PROPOSED** because none of the five filings states them. Part names and functions come from the filed text/drawings. |
| 20A/20B assembly or site/integration/building orders for filings that had no filed making order | 20A §§2, 5, 6, 7, 8.7; 20B §§2–7 | PPA-2, PPA-3 and PPA-17 already have a making-method figure; the PN-2 orders still add wording. |
| Proposed assembly drawings A-1 to A-4 (52 for the first 13 filings + 57 listed for PPA-14–18) | Template-fix §6; 20C assembly-drawing lists | **HELD.** Lists only. No drawing was built this run. |
| 8 missing-drawing items / proposed FIG. 90–96 | `EIGHT-MISSING-DRAWING-ITEMS-.md` | **HELD.** |

### 5D. Optional claim wording (optional; not in the protected claims)

The and addenda state that every item is an OPTION and that added claim wording is optional. Nothing in these files edits the protected PPA-19 or 20A/20B claims.

**PN-1 strength addendum :** definitions (work unit, park-and-level interlock, and the rest); mirrored apparatus claims 8A, 12A, 29A, 77A, 80A; means claims 1M, 16M, 22M, 25M; fallback 1F; optional SA list SA-1 to SA-5.

**PN-1 narrowing addendum :** proposed dependents 1N, 80N, 77N, 29N, and the instruction not to lead with crowded coupler or probability-per-area search. The addendum left claim 22 unscreened; that screen was done later (§6).

**PN-2 strength appendix :** definitions; mirrored apparatus claims 20A-1A, 20A-3A, 20A-4A, 20A-6A, 20B-1A, **20B-2A**, 20B-3A, 20B-4A; means backups; optional SA lists.

**PN-2 narrowing appendix :** keep-the-combination instructions; proposed dependents 3N (temperature sensors drive the backup chiller) and 6N (corridors sized for full build-out before the first tool).

---

## 6. The two near-art items (status unchanged; texts not edited)

### PN-1 claim 22 — space-capable cluster — **NEAR**

**Where:** PPA-19 claims, claim 22 (and §5 of the specification). Source of the idea: the row #318 (card).

**As drafted:** a plurality of modules that detach from and reconnect to the cluster; a grappler group of two or more grappler arms on a module; and one or more corner tanks holding a liquid and serving as ballast and as a radiation shield.

**Latest deep screen:** `09-new-ideas/run-pick5-/screen/DEEP-SCREEN-PN1-CLAIM22-PN2-20B2A-.md` (Sat Nov 28, 2026). Verdict: **NEAR**. Each element has a named analogue (among them US 2026/0054859 A1, US 5,145,130, US 4,929,011, US 3,659,541 for ballast-plus-water-shield on a *ship*, and NASA water-wall pages). No single document found showed all three in a space cluster. Risk is obviousness. Suggested reserve in that screen: keep 22 in the provisional; narrow later to the corner-tank dual function. The narrowing addendum did not add a 22N option. **Re-screen two days before any claims are filed or finalized.** This is not an FTO opinion.

### PN-2 20B-2A — path system in a computing package — **CROWDED / NEAR**

**Where:** PPA-20B claim 2 (path system); mirrored as 20B-2A in the strength appendix. The narrowing appendix left it unscreened; the deep screen covers it.

**As drafted:** laying path pairs and stacked paths; mapping nodes and placing a selected element at the tightest node; sizing lanes to spots; a trunk to a switchable midpoint with branches and a depot; connecting midpoint and depot to a control layer.

**Latest deep screen (same  file).** Verdict: **CROWDED** on node and element placement; **NEAR** overall. Named art includes US 8,151,232 B2, US 2002/0184607 A1, US 6,910,196 B2, US 6,389,581 B1, US 6,832,362 B2 (repeater placement along paths in chip design). The combination with the recycle-at-loss-node and remainder cap lives in neighboring claims (20B-3A), not in 2A itself. **Re-screen two days before filing.** Claims work on this pair is still held, per the later instruction that PN-1 and PN-2 claims wait until “get all ready to file.”

---

## 7. What can still improve (when go)

1. **Accept or reject the §5B 20A implementation details**, especially “busway” (it was supposed to have been removed), the glycol / coated-steel piping sentence, the split-body extrusion/skin recipe, the 0.5–3° band, and the FS-A process materials (hybrid bonding, 8-to-16 stack, light-coupled seat, dry nitrogen, non-PFAS coolants). Pressing “yes” on an optional design choice is not what makes a solution the; the words are.
2. **Review the 20C proposed assembly orders, SA groupings and tier labels** (the draft already marks them PROPOSED) and the 57 new 1101–1157 numerals.
3. **Fill the remaining parts-list holes:** FS-A drawing numerals still unnamed after 20A + the 99-name list; FS-F unique hardware versus the repeated base-set sheets.
4. **Add formal sub-assembly tables for PPA-1–6 and FS-A–G** (only PPA-14–18 have them in 20C; 20A/20B have only the optional strength-appendix lists).
5. **Build drawings only when “get all ready to file”:** A-1 to A-4, and DI-N1 to N6 and N8 (proposed FIG. 90–96), with the 48/60 suffix key.
6. **Finish / narrow PN-1 claim 22 and PN-2 20B-2A** only in that later filing pass, after a fresh screen two days before.
7. **Counsel** should still look at pick #10 (micro-rings, claim 36) as possible new matter versus 64/205,038, and at inventorship on every §5 item.
8. Housekeeping already on the filed-18 board (not part of this source check, but still open): PPA-17 size fee; stale README lines; PPA-4 receipt not in the Nov 26 table.

---

## 8. Limits of this check (honest)

- Read-only. Protected packets were hashed, not edited.
- Tracing is from existing source-trace tags, table extraction, and searches of the words master and the 18 filed text extracts. It is **not** a line-by-line inventorship audit of every sentence of the 18 already-filed PDFs against the chat log. If the question is “were the filed 18 themselves good on the in-depth descriptions,” that was the job of those earlier drafting passes; this pass confirms that **PN-2 restates those filed texts/drawings** and flags what added on top.
- The ideas registry last maps through (Nov 27, 2026). The words master is current through.
- Filed FS drawings were not re-OCRed this run; numeral counts for FS-A–G come from the / work already on file (those notes warn that OCR can misread digits).
- Keyword misses are possible on paraphrases; the optional-engineering list is therefore built from explicit labels (P-basis, “PROPOSED,” “OPTION,” “optional”) plus specific 20A phrases confirmed absent from the filed 18 and the words master.
- Performance or process numbers in the drafts remain estimates, not test results.

Checksums at the start: protected **54/54**, packets **132/132**. End checksums follow in `CHECKSUMS-END.txt`.

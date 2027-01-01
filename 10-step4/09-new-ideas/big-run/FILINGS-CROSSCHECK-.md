# FILINGS CROSS-CHECK — (big run vs all filing drafts/packets)

As of | America/Los_Angeles. 100% the project (sole inventor). Read-only audit of the big master inventions run at against every filing draft/packet found on the box. **Nothing filed, sent, or paid.** No filing and no prior run file was edited except this audit file (plus a verbatim log of in `WORDS-MASTER.txt`, backed up first). Sealed, nuclear and military items are named only. This is not legal advice; counsel/counsel confirms.

**The question (verbatim):** "And this checks against all filings?"

## Verdict

**Mostly.** The big run is consistent with the filings on the numbers that actually appear in filing text. It does **not** treat the 102 °C HBM figure as a filed value. It is framed as a stripped worst case (no #171 channels). There is **no number contradiction** with the filed or draft specification text checked.

It does **not** fully "check against all filings" in the stronger sense that every run placement is already in a filing, or that every filing paragraph was re-validated. Several run items are **new matter** not yet in any filed packet or current draft, and one filing-placement line over-assigns the physical nation/world shield to PPA-15 / PPA-17. Those items need a new provisional or a continuation, not an edit to a filed document. Claims were not changed (claims come last).

## Method and checksums

- Inventory was built from the filesystem (not assumed PPA-1…PPA-21 counts). There is **no PPA-7 through PPA-13 folder** and **no PPA-21 packet** on the box. The 7–13 range is the filed FS-A…FS-G family. PPA-21 is only a planned docket in run reports.
- Filed specification text was read from the extracted filed-txt set at `ppa-20-build-detail-draft/work/filedtxt/` (PPA-1…PPA-18 and FS-A…FS-G) plus the live draft sources for PPA-19, PPA-20A and PPA-20B, the `10-filing-packet` index, NP-1…NP-6 ADS/specs, and packet READMEs / cover sheets.
- Start protected-checksum verify (| America/Los_Angeles): big-run `scratch/protected.sha` **54/54 OK**; packet `SHA256SUMS.txt` **132/132 OK** (10-filing-packet 30, PPA-16 57, PPA-17 10, PPA-18 9, PPA-19 9, PPA-20A 10, PPA-20B 7). Zero failures. End verify is recorded at the bottom after this file was written.
- ALL-WORDS backup before logging:.

## 1. Filings checked (the real set on the box)

### A. Filed provisionals (18 families)

Status from Patent Center receipt review, standing, and later packet covers. Times below are America/Los_Angeles unless noted. The Nov 26 inbox-review table lists 17 receipts and does **not** list 64/204,991 (PPA-4); later covers and standing treat PPA-4 as filed. Counsel can confirm that receipt.

| Filing | App no. | Filed (PT) | Docket | Title (short) | Packet on box |
|---|---|---|---|---|---|
| PPA-1 | 64/204,907 | | JX-PPA-001 | Self-propelled long-body service and care vehicle with interlocked deployable work bay | `10-filing-packet/PPA-1/` |
| PPA-2 | 64/204,951 | | JX-PPA-002 | Floating fibre-reinforced ice module… and foam-cored cementitious pontoon | `10-filing-packet/PPA-2/` |
| PPA-3 | 64/204,976 | | JX-PPA-003 | Lightweight hull structure for large floating structures… | `10-filing-packet/PPA-3/` |
| PPA-4 | 64/204,991 | Nov 23, 2026 (standing; receipt not in the Nov 26 inbox table) | JX-PPA-004 | Co-located power island and modular compute campus… | `10-filing-packet/PPA-4/` (nuclear/SMR wording held out of the filed PDF only) |
| PPA-5 | 64/205,008 | | JX-PPA-005 | Orbital solar compute blocks in a dawn-dusk orbit… and rechargeable energy return packs | `10-filing-packet/PPA-5/` |
| PPA-6 | 64/205,021 | | JX-PPA-006 | Multi-fab industrial park with standard modular fab-shell kit… | `10-filing-packet/PPA-6/` |
| PPA-FS-A | 64/205,038 | | JX-PPA-FS-A | Optical memory hold-until-change and value-dependent path system | `10-filing-packet/PPA-FS-A/` |
| PPA-FS-B | 64/205,050 | | JX-PPA-FS-B | Intake cone, inner door, and indexing release | `10-filing-packet/PPA-FS-B/` |
| PPA-FS-C | 64/205,061 | | JX-PPA-FS-C | Multi-lane path family, loss-map placement, and branching | `10-filing-packet/PPA-FS-C/` |
| PPA-FS-D | 64/205,065 | | JX-PPA-FS-D | Edge-length store, front buffer, and local recycle | `10-filing-packet/PPA-FS-D/` |
| PPA-FS-E | 64/205,075 | | JX-PPA-FS-E | Function-placed material regions, sectioned unit, and functional rack frame | `10-filing-packet/PPA-FS-E/` |
| PPA-FS-F | 64/205,084 | | JX-PPA-FS-F | Control layer coordinating the foregoing apparatus | `10-filing-packet/PPA-FS-F/` |
| PPA-FS-G | 64/205,090 | | JX-PPA-FS-G | Container and rack enclosures, wall-and-floor racks, housings, and flood / empty / seal | `10-filing-packet/PPA-FS-G/` |
| PPA-14 | 64/205,094 | | JX-PPA-014 | Compatibility-bridging GPU software platform with a sealed-zone instruction translator… | `10-filing-packet/PPA-14/` (source also under `09-new-ideas/translator-provisional-/`) |
| PPA-15 | 64/205,101 | | JX-PPA-015 | Marking, one-way containment, sealed-bubble hand-off, and owner-controlled stopping of malicious software agents and swarms | `10-filing-packet/PPA-15/` (source also under `09-new-ideas/syldrun-safety-provisional-/`) |
| PPA-16 | 64/205,358 | | JX-PPA-016 | Chambered energy and signal cable paths with full-volume carrier packing… | `ppa-16-packet-2026-11-24/` |
| PPA-17 | 64/206,028 | | JX-PPA-017 | Light-decoded hybrid processor core, multi-lane three-way signal converter body, and controlled energy-conversion and recapture arrangements | `ppa-17-packet-2026-11-24/` (read-only; watch for USPTO size-fee notice, code 3085) |
| PPA-18 | 64/206,175 | (receipt 11/25/2026 12:18:24 AM ET) | JX-PPA-018 | Equal-length branching Superlink with shared spare capacity, unit energy accounting, energy-loss follower recapture, and crystal test cores | `ppa-18-packet-2026-11-24/` — **packet README and cover sheet still say "DRAFT, NOT FILED"**; inbox/standing/PPA-19 cover treat it as filed. Stale packet label, not a run-number issue. |

### B. Unfiled provisional drafts (current)

| Filing | Status | Docket | Title (short) | Packet on box |
|---|---|---|---|---|
| PPA-19 | DRAFT, NOT FILED, NOT PAID, NOT SENT | JX-PPA-019 | Modular self-building factory system with road-legal split sections, additive construction, multi-size work units, aerial carrier, and coastal protection arrangements | `ppa-19-packet-2026-11-27/` (v1–v3 backups beside it) |
| PPA-20A | DRAFT v0.1, NOT FILED | JX-PPA-020A | Build detail, parts lists and assembly order for service/care vehicles, floating modules and hulls, power/compute campuses, orbital compute blocks, multi-fab parks, and optical memory packages | `ppa-20-build-detail-draft/` |
| PPA-20B | DRAFT v0.1, NOT FILED | JX-PPA-020B | Build detail, parts lists and assembly order for intake/release, path families, edge stores, function-placed regions, rack frames, control layers, and container/rack enclosures | `ppa-20b-build-detail-draft/` |
| PPA-21 | **No draft on the box** | (planned in run reports as a creatures family) | — | Not present |

### C. Unfiled nonprovisional drafts

| Filing | Status | Notes |
|---|---|---|
| NP-1…NP-6 | DRAFT, NOT FILED | Same titles as PPA-1…PPA-6. Sources under `03-nonprovisionals/`. Dated around Nov 16, 2026 — earlier than later provisional addenda and the filed PPA-4 nuclear holdout. |
| NP-7 | ARCHIVED, do not file | Window-vented renter battery charging chest; the Nov 12, 2026 decision: not the idea. |

### D. Related draft / staging material checked by name, not as live packets

- `02-patents/` source markdown for PPA-1…PPA-6 (source may still contain wording held out of the filed PDFs, especially PPA-4 nuclear/SMR).
- Pre-filing staging: PPA-15 and PPA-FS-C supplement folders, `ppa1-6-packet-clean-`, `packet-addenda-`, `ppa-18-candidates/` (own-power unit later merged into filed PPA-17).
- Sealed / nuclear / trade-secret trees: named only (NUC-PTR / NUC-TRACK / NUC-REGEN and the sealed set). No public filing packet for the nuclear track.
- Counsel memo: `10-filing-packet/COUNSEL-MEMO--F5-SILICON-OPTICS.md`.

**Count:** 18 filed provisionals + 3 live unfiled provisional drafts (19, 20A, 20B) + 6 live NP drafts + 1 archived NP. No PPA-21 file. That is the complete filing set found.

## 2. Number consistency (run vs filings)

### HBM heat — 102 °C vs the designed-with-#171 case (the known question)

**No contradiction.** The run frames 102 °C as a stripped worst case, not as a filed value.

- **Big run** (`RESULTS-.md` §§5, 7; Lean Certificates 10 pass / 9 refuted): bare 16-high HBM **~102 °C** (over a 95 °C mark); shaped 24-high worst **144 °C**; cleaner-alone, no channels **157 °C**. It says the interleaved channels (#171) + immersion do the real work; shaping/cleaner/prisms add little at worst.
- **Filed PPA-1…PPA-18 text:** those absolute stack temperatures (**102 / 48–75 / 144 / 157 °C**) do **not** appear. Standing already records that real hardware values are "not yet measured" in the filings.
- **PPA-19 draft only** (not filed), §8: interleaved cooling channels in or beside a hex-footprint memory stack; "a stack with interleaved channels has a much lower thermal rise than a solid flat stack of the same footprint (on the order of one-half, in a mid case, of the solid-stack rise)." No 102 °C and no 48–75 °C are written in the draft.
- **Where 48–75 °C actually lives:** the sim `hbm_stack_thermal_`, carried forward — 24-high with #171 channels mid/best **64.5 / 48.6 °C**; 32-high with channels mid **about 75 °C**; 16-high with no channels worst **about 102 °C**; 24-high with no channels worst **about 157 °C**. So "~48–75 °C" is the designed-with-#171 mid/best sim band, not a number cited in a filing PDF.

The run keeps both stories on the record and does not present 102 °C as what was filed. That matches the filings.

### Other run numbers vs filing text

| Run number | In the filings? | Consistent? |
|---|---|---|
| Warpage 22 / 4.1 / 0.73 µm vs ~10 µm bond target; free 20 µm die ~288 µm | Not in filed or PPA-19/20 draft text (sim-only, from the light-cut run) | No contradiction; not a filed value |
| #250 C-tier 1.62 < 2.0, needs the tether | Not in filing text as 1.62; tether kept per the instruction in the run/Lean | No contradiction |
| Debt/GDP worst 1.31 (#216) | Business/strategy row; not a filed technical claim | No contradiction; already an counsel inventorship / weak-spot flag |
| Prisms shed 0.2–3.9% of stack heat in a data center | Filed prisms (FS-A, PPA-17, PPA-20A) are optical path/turning elements, not this heat-shed figure | No contradiction; the heat-shed use and number are sim/new, not a filed cooling claim |
| e-fuels still ~1.2–4× fossil at mid | Not found as that ratio in the filing text checked | No contradiction |
| Lean: SPLITBAY 1.55 m reaches 224 in, 1.38 m falls short | Filed PPA-1: closed width up to 102 in; deployed width with wall sections extended **about 224 inches (5.69 m)**. 1.55 m is not written as a wall-travel number. Arithmetic: (224−102)/2 = 61 in ≈ 1.55 m | Consistent with the filed 224 in figure; 1.55 m is derived, not a second filed number |

No run number was found that **contradicts** a number written in a filing.

## 3. New matter (in the run, not yet in any filing)

These would need a **new provisional or a continuation**, not an edit to a filed document. The run itself says nothing was filed.

**Already in the PPA-19 draft (still unfiled, so new vs the 18 filed families, but not new vs the current PPA-19 draft):** factory / spider-print / hive / carrier / drones / hex-footprint HBM + #171 channels + optional stepped stack / high-level mechanical stop / #295 farms rider / #316/#319/#320 civilian coastal sliver, and related IN-NOW rows. counsel-gated rows (#322, #323, #321 v2, #317 civilian) are supposed to stay out of PPA-19 until counsel's OK.

**Not found in any filed packet or in the current PPA-19 / PPA-20A / PPA-20B draft text:**

1. **Creature/insect hybrid combinations** (HHYBRID1, HHYB01–16). PPA-19 mentions gecko or trunk arms on the carrier and a size family of work units; it does not describe the 16-job hybrid combinations. The run correctly points these at a future PPA-19/PPA-21 creatures family. There is no PPA-21 draft yet.
2. **Space-unit retrieve / intercept-and-divert reroute / deep-space toss**, including the end-to-end non-explosive decision tree (HSHIELDSPC1, HSHIELDREROUTE1, HSHIELDTOSS1). The existing filed support is narrower than the run's placement line (see §4).
3. **Afternoon chip making-methods and stack additions from –:** super-fine light-cut / dotting-through, waves, injection/exfoliation, chemical or molecular-level removal, material-swap and hollow-hexagon lattice, inline cleaner for heat/degradation/warpage, transistor gate-size ladder (both ends), in-chip nesting / polar-cup stacking, and prisms/eye techs used to spread or bounce heat. PPA-19 expressly holds thinning recipes out. Filed "prism" text is optical memory/processor, not this heat-spreading use.
4. **Lean proof files** — correctly kept private / trade-secret-adjacent; not for filing.

Making-method recipes that are already trade-secret (named only: #296–#299 and related pointers) should stay out of any new filing unless the owner and counsel decide otherwise.

## 4. Filing items the run did not cover, or over-placed

- **All 327 master rows** are marked in the combine (`NO-MISSES-AUDIT-.md`, `ROW-INCLUSION-.md`). That is an inventions-row combine, not a paragraph-by-paragraph recitation of every filing.
- **Physical nation/world shield — placement is too broad.** The run says the shield + space units go to "existing Syldrun families PPA-15 / PPA-17" and the #320 family, and that only the retrieve/toss option is new. Filed text is tighter:
  - **PPA-15** is owner-controlled stopping of *malicious software agents and swarms* (Switchoff / kill switches / containment). It is not a physical nation/world intercept shield.
  - **PPA-17** incorporates that software stopping and covers the light-decoded processor / converter / energy arrangements.
  - **PPA-18** (not 15/17) is the closest filed support: a deep-space relay mesh for *mapping and early warning*, and through-pass / radar-like mapping and health warning, expressly "a sensing and relay arrangement only."
  - **PPA-19 draft** has a #320 civilian coastal sliver, radiation-shield corner tanks, and energy reroute around a failed source — not intercept, retrieve, or toss of a physical threat.
  - So: mapping/warning and software Switchoff are already filed; the **physical intercept / trajectory change / retrieve / toss** options are new matter. Counsel should not treat PPA-15 or PPA-17 as already covering a physical nation/world shield.
- **NP-1…NP-6** were not re-checked against the later filed provisional PDFs or addenda (including the PPA-4 nuclear holdout in the packet PDF vs the source draft). They remain unfiled and may be stale.
- **PPA-20A / PPA-20B** parts-list build detail was not the subject of this combine (those drafts break down already-filed rows).
- **PPA-21** does not exist on disk yet, though the run names it as a destination.
- Sealed / nuclear / trade-secret content was included in the combine by **name only**, which matches the filing rule that those stay out of open packets.

## 5. Claims scope (flag only — not changed)

- Filed and draft packets already contain optional claims. The run correctly stays content-only and says the next formal steps are prior-art checks → drawings → **claims last**.
- This audit did not edit any claims, claim counts, or independent-claim lists.
- Known counsel flags already on the record (standing): several provisionals have at least one High prior-art flag (PPA-3, 4, 5, 17, 18); PPA-18 independents 1, 9, 15 and 21 are flagged as broad. Leave those for counsel and the nonprovisional.
- Lean `InventionRules.lean` encodes filing gates and geometry; that is a private proof, not a claims draft.

## 6. Needs counsel / counsel

Already flagged in the run, still open:

- **#210–217 inventorship** (AI-origin text); **#216** fails worst-case (debt/GDP 1.31). Most of that batch is business/strategy, not patent material.
- **GPU gate-size claims** — larger is not always better; pick size to the job.
- **Making-methods:** new provisional / continuation vs keep as trade secret.
- **Shield prior art** (the run names gravity tractor, ion-beam shepherd, ADR) plus the placement issue in §4: physical intercept/retrieve/toss is new matter; military/hostile uses stay sealed (S-SH-SPACE), names only.
- **PPA-19 counsel-gated rows** still wait on her OK before they go into that draft: #322, #323, #321 v2, #317 civilian. Also pick #10 if she confirms new matter.
- **PPA-18 packet README/cover still say not filed** despite receipt 64/206,175 — update the label when the owner asks; do not treat the stale README as the legal status.
- **PPA-4 receipt 64/204,991** is missing from the Nov 26 inbox-review table; confirm it in Patent Center.
- **PPA-17** size-fee watch (code 3085, $90) if a USPTO notice arrives.
- **PPA-4** nuclear/SMR wording was held out of the filed packet PDF; the source draft still has it. Counsel already has this.
- **Micro-entity cap** on nonprovisionals (provisionals do not count; the 6th NP may not qualify) — plan consolidations with counsel.
- **#320 / storm and coastal work:** legal flags already noted in the master (ENMOD, Outer Space Treaty, 15 CFR 908, export). Civilian sliver only is what PPA-19 is supposed to carry.

## 7. What was not changed

No filing PDF, source, claim, or prior big-run report was modified. This file is additive. Nothing was filed, sent, or paid. Unsure items stay unfiled.

## 8. End checksums

End protected-checksum verify (| America/Los_Angeles): big-run `scratch/protected.sha` **54/54 OK**; packet `SHA256SUMS.txt` **132/132 OK**, failures **0**. Protected filing hashes unchanged from the start of this audit. This audit file is new and is not in those manifests.

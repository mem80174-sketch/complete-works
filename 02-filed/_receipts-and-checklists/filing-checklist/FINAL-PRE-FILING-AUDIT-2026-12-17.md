# Final Independent Pre-Filing Verification Audit (2026-12-17)

- **Audit date:** Thursday, Dec 17, 2026 (America/Los_Angeles, UTC-8)
- **Scope:** Strict, independent, read-only verification from files on disk across all 38 active unfiled and follow-on patent packets, plus a scan of for unfiled packet directories outside the 38.
- **Checklist baseline:** `02-filed/_receipts-and-checklists/filing-checklist/MASTER-FILING-CHECKLIST.md` (including mandatory rules `7`, `9`, `10c`, `10d`, `10e`, `13a`, `14`, `15a`, `15b`, `16`, `20`, `20a`, `21`, `22`, `23`, `24b`, `25a`).
- **Read-only boundary:** Zero packet files, PDFs, filing cards, original filed USPTO archive PDFs, receipts, sealed files, or master logs were modified.

## 1. Overall Verdict and Summary Counts

- **Verdict:** **HOLD ON SPECIFIC DEFECTS BEFORE FILING** - 38 of 38 active packets open cleanly with zero corrupt PDFs, zero claims in any provisional upload specification PDF, zero birth-date leaks, and 100% drawing-to-spec reference-numeral presence, **however** this independent audit caught real, actionable defects in upload PDFs, companion files, technical sections, and permissions that must be resolved before submitting the affected packets.
- **Active packets audited:** 38 (14 Wave 2 provisionals, 16 Wave 1 provisionals and nonprovisionals, 5 `MYSTERIUM-*` unfiled packets, 3 filed follow-on fix packets)
- **PDF integrity (`pdfinfo` + `pdftotext`):** 38/38 clean (0 PDF errors; 0 blank/corrupt drawing sheets)
- **Provisional zero-claims check (Rule 9):** 32/32 provisional upload spec PDFs have 0 `CLAIMS` / `WHAT IS CLAIMED` sections (all 32 also have private draft claims stored in `private-claims-and-counsel/`; `NP-1`..`NP-6` are nonprovisional drafts and intentionally contain claims)
- **Sheet counts (`<= 100` sheets for $65 micro provisionals):** 31/31 active $65 provisionals are at or below 100 total sheets (range 8 to 98 sheets); `MYSTERIUM-HX6-002` is the untouched 220-sheet parent superseded by `MYSTERIUM-HX6-002A` (88 sheets) and `MYSTERIUM-HX6-002B` (97 sheets)
- **Checksums (`sha256sum -c`):** 32 PASS, 6 MISSING (`NP-1`..`NP-6`), 0 FAIL
- **Drawing-to-spec numeral match (Rule 10d):** 0 unmatched drawing numerals found across all 36 packets with separate drawing PDFs (`MYSTERIUM-FIL-FS1519` and `MYSTERIUM-FIL-PN8-343` are 98-page text-only follow-on fix packets keyed to already-filed drawings)
- **Sealed-vault leak sweep (Rule 15b, pattern list built in memory, terms never echoed):**
  - **1 upload specification PDF has real hits:** `filed-follow-on-fixes-2026-12-17/MYSTERIUM-FIL-PN8-343/MYSTERIUM-FIL-PN8-343-specification.pdf` - **2 hits on page 37** (MUST scrub before filing).
  - **Non-upload companion files with hits:** `09-new-ideas/packet-B2-chaos-uses/FILING-CARD.md` (line 71, 1 hit), `FILING-CARD.pdf` (1 hit), `README.md` (line 38, 1 hit); and `PN-5A` through `PN-5D` `PN-5*-filing-card.md` (line 52, 2 hits each) + `PN-5*-filing-card.pdf` (2 hits each).
- **Birth-date sweep (`1985`, `July 18`, `07/18`, `07-18`):** 0 actual birth-date leaks (all `1985` matches in `JX-PPA-044`, `JX-PPA-048`, `MYSTERIUM-HX6-002`, and `MYSTERIUM-HX6-002B` are published 1985 journal citation years or a decimal digit string).
- **Extra unfiled packet found outside the 38:** 1 unfiled legacy packet (`09-new-ideas/ppa-386-lanes-draft`, docket `JX-PPA-040`) plus 1 intentionally held unbuilt idea (`09-new-ideas/HELD-B2-rocket-engine`).

## 2. Every Defect, Gap, Leak, and Permission Issue Found

### A. Critical - Upload Specification PDF Content Defects (Fix Before Filing Affected Packet)
1. **`MYSTERIUM-FIL-PN8-343`** (`filed-follow-on-fixes-2026-12-17/MYSTERIUM-FIL-PN8-343/MYSTERIUM-FIL-PN8-343-specification.pdf`):
   - **Sealed-vault leak (Rule 15b):** 2 hits on **page 37** (terms redacted; scrub from `.docx`/`.pdf` and rebuild checksums before filing).
   - **Internal optional/model name leak:** 4 hits of `project-tooling` (`p.76` x1, `p.80` x1, `p.89` x2 - e.g. `Hunger model (project-tooling's)`, `project-tooling Build`, `Water model (project-tooling's)`). Remove before filing.
2. **`JX-PPA-050`** (`09-new-ideas/packet-B2-earth-sheltered-data-center/PPA-B2-DC-specification.pdf`):
   - **Third-party brand names (Rule 13a):** Contains `Google` (`Google best campus 1.04`, `Google fleet 1.09`) and `Microsoft` (`Microsoft Natick 1.07`) in the upload spec PDF. Replace with generic benchmark wording (or move named comparisons to private counsel notes).
3. **`JX-PPA-062`** (`09-new-ideas/packet-385-ai-vision/PPA-385-specification.pdf`):
   - **Third-party brand/trademark term (Rule 13a):** Contains `USB` (`built-in or USB camera`). Rule 13a specifies replacing `USB` with `wired serial data port`.
4. **`PN-5A`, `PN-5B`, `PN-5C`, `PN-5D`** (`09-new-ideas/run-file-packets-/packets/JX-PPA-024A-PN-5A`..`JX-PPA-024D-PN-5D`, `PN-5*-specification.pdf`):
   - **Internal counsel note + em-dash in upload spec PDF (Rule 14 & Rule 15a):** All 4 upload spec PDFs contain the internal note `Civilian-only license terms to raise with counsel.` AND an ASCII-forbidden em-dash (`U+2014`) in the subtitle line.
   - **Missing mandatory tamper protection (Rule 7):** 0 potting/encapsulation mentions and 0 tamper-detector / key-erasure mentions in all 4 spec PDFs.
   - **Missing numbered step-by-step physical assembly sequence (Rule 10e):** Specs list sub-assemblies but lack a numbered step-by-step physical assembly sequence.
   - **Export-control hold:** All 4 remain on hold pending counsel's export-control review.
5. **`NP-2`, `NP-3`, `NP-6`** (`03-nonprovisionals/pdf/NP-2-specification-claims-abstract.pdf`, `NP-3-...pdf`, `NP-6-...pdf`):
   - **Missing mandatory tamper protection (Rule 7):** 0 tamper-detector / potting / key-erasure mentions in `NP-2`, `NP-3`, and `NP-6`. (`NP-1`, `NP-4`, and `NP-5` each have potting + tamper-detector + key-erasure mentions.)
   - **Missing numbered step-by-step physical assembly sequence (Rule 10e):** `NP-2` and `NP-6` lack a step-by-step assembly sequence (`NP-3` has flow steps S2 etc. in FIG. 5 text, but lacks a dedicated Rule 10e assembly section).

### B. Medium - Companion File Leaks, Stale Totals, and Missing Checksums/Cards
1. **Sealed-vault references in non-upload companion files (Rule 15b hygiene):**
   - `JX-PPA-053`: `09-new-ideas/packet-B2-chaos-uses/FILING-CARD.md` (line 71, 1 hit), `FILING-CARD.pdf` (1 hit), `README.md` (line 38, 1 hit).
   - `PN-5A`..`PN-5D`: `PN-5*-filing-card.md` (line 52, 2 hits each) and `PN-5*-filing-card.pdf` (2 hits each).
2. **Stale top `## Totals` blocks on filing cards (18 packets):**
   - All 14 Wave 2 packets (`JX-PPA-041`..`048`, `050`..`055`) still show pre-Wave-2 page counts and old claim counts (e.g., `14 claims`, `35 claims`, `13 claims`) in the top `## Totals` block of `FILING-CARD.md` / `FILING-CARD.pdf`, even though the actual PDFs have 0 claims and updated sheet counts (for example `JX-PPA-053` top block says `22 pages, 13 claims + 8 sheets = 30 sheets`, while actual PDFs are `21 + 10 = 31 sheets, 0 claims`).
   - `PN-5A`..`PN-5D` top `## Totals` blocks show old spec page counts (`6`, `5`, `4`, `6`) instead of the post-scrub counts (`4`, `4`, `3`, `4`).
   - Wave 1 cards (`JX-PPA-039`, `049`, `057`, `062`, `063`, `064`) still mention historical claim counts in a note line (actual PDFs have 0 claims).
3. **Missing filing companions on `NP-1`..`NP-6` (`03-nonprovisionals/NP-1`..`NP-6`):**
   - All 6 lack `FILING-CARD`, `README.md`, and `SHA256SUMS.txt` (`sha256sum` status: `MISSING`).
4. **Missing `README.md` on 8 newer packets:**
   - `MYSTERIUM-4MOD-001`, `MYSTERIUM-TAMP-001`, `MYSTERIUM-HX6-002`, `MYSTERIUM-HX6-002A`, `MYSTERIUM-HX6-002B`, `MYSTERIUM-FIL-PN3467`, `MYSTERIUM-FIL-FS1519`, and `MYSTERIUM-FIL-PN8-343` each have a filing card and passing `SHA256SUMS.txt` / `CHECKSUMS.txt`, but no `README.md`.
5. **Minor internal text in non-upload companion files:**
   - Chat tags in `README.md`: `JX-PPA-050` (``, ``, ``, ``), `JX-PPA-062` (``, ``), `JX-PPA-063` (``).
   - Local paths in non-upload filing cards: `MYSTERIUM-4MOD-001`, `MYSTERIUM-TAMP-001`, `MYSTERIUM-HX6-002`, `MYSTERIUM-HX6-002A`, `MYSTERIUM-HX6-002B` (`FILING-CARD-*.txt`).
   - Filename reference `EDN-PLACEHOLDER.md` in `JX-PPA-057/README.md` (benign historical filename reference, not an unfilled template field).
6. **Legacy `JX-PPA-*` docket prefix on older packets (Rule 20):**
   - All 24 legacy unfiled provisional packets (`JX-PPA-039`, `041`..`055`, `057`, `062`..`064`, `PN-5A`..`5D`) still carry legacy `JX-PPA-*` dockets on their filing cards rather than the new `MYSTERIUM-*` prefix (confirm before filing whether to keep legacy `JX-PPA-*` or assign `MYSTERIUM-*` dockets in Patent Center).
7. **Drawing text layer note on `MYSTERIUM-HX6-002` / `002A` / `002B`:**
   - `pdftotext` extracts `Docket MYSTERIUM-HX6-002*` and `SHEET n OF M` headers, while the figure bodies (including `FIG. N` labels) are embedded images/vector paths. Visual inspection of rendered pages is required per Rule 10c if not already signed off.
8. **Non-upload `PRIOR-ART-CHECK.pdf` files in Wave 1 / Wave 2 folders:**
   - `PRIOR-ART-CHECK.pdf` files sit in the packet root of `JX-PPA-039`, `041`..`055`, `057`, `062`..`064` and contain third-party assignee names (`Google`, `Microsoft`, `Sony`, `AMD`) as expected for prior-art reports. Do NOT upload `PRIOR-ART-CHECK.pdf` to Patent Center (Rule 13a: prior-art lists stay private for counsel).

### C. Permissions Issues (Required: `700` for Directories, `600` for Files)
- **Non-`700` directories (`0o755`):** Found in **27 of 38** active packet trees: all 14 Wave 2 packets (`JX-PPA-041`..`055`), 6 Wave 1 provisionals (`JX-PPA-039`, `049`, `057`, `062`, `063`, `064`), all 6 nonprovisionals (`NP-1`..`NP-6`), and `MYSTERIUM-4MOD-001` (1 directory).
- **Non-`600` files (`0o644`):** Found in **1** active packet (`JX-PPA-048`, `09-new-ideas/packet-B2-hyperid-gel-medium`):
  - `LEAK-CHECK.txt` (`0o644`)
  - `RUNS-DEC11-GEL.md` (`0o644`)
  - `src/PHYSICS-CHECK-DEC11.json` (`0o644`)
- **Clean `700`/`600` permissions:** `PN-5A`..`PN-5D`, `MYSTERIUM-TAMP-001`, `MYSTERIUM-HX6-002`, `002A`, `002B`, and all 3 `MYSTERIUM-FIL-*` follow-on packets.

## 3. Packet-by-Packet Verification Matrix (All 38 Active Packets)

| Packet | Group | Spec+Draw=Total | Docket on Card | Claims in Spec PDF | Priv Claims | Parts / Asm / Tamper | Checksum | Prior-Art File | Flags |---|---|---:|---|---|---|---|---|---|---| `JX-PPA-041` | Wave2-Prov | 13+10=23 | `JX-PPA-041` | 0 | yes | Y/Y/Y | PASS | legacy/yes | stale-card, perm(d=17,f=0) | `JX-PPA-042` | Wave2-Prov | 14+9=23 | `JX-PPA-042` | 0 | yes | Y/Y/Y | PASS | legacy/yes | stale-card, perm(d=17,f=0) | `JX-PPA-043` | Wave2-Prov | 19+12=31 | `JX-PPA-043` | 0 | yes | Y/Y/Y | PASS | legacy/yes | stale-card, perm(d=31,f=0) | `JX-PPA-044` | Wave2-Prov | 12+9=21 | `JX-PPA-044` | 0 | yes | Y/Y/Y | PASS | legacy/yes | stale-card, perm(d=11,f=0) | `JX-PPA-045` | Wave2-Prov | 10+8=18 | `JX-PPA-045` | 0 | yes | Y/Y/Y | PASS | legacy/yes | stale-card, perm(d=14,f=0) | `JX-PPA-046` | Wave2-Prov | 11+9=20 | `JX-PPA-046` | 0 | yes | Y/Y/Y | PASS | legacy/yes | stale-card, perm(d=13,f=0) | `JX-PPA-047` | Wave2-Prov | 8+8=16 | `JX-PPA-047` | 0 | yes | Y/Y/Y | PASS | legacy/yes | stale-card, perm(d=11,f=0) | `JX-PPA-048` | Wave2-Prov | 19+14=33 | `JX-PPA-048` | 0 | yes | Y/Y/Y | PASS | legacy/yes | stale-card, perm(d=14,f=3) | `JX-PPA-050` | Wave2-Prov | 25+19=44 | `JX-PPA-050` | 0 | yes | Y/Y/Y | PASS | legacy/yes | brands(Google/MS), stale-card, chat-README, perm(d=16,f=0) | `JX-PPA-051` | Wave2-Prov | 16+11=27 | `JX-PPA-051` | 0 | yes | Y/Y/Y | PASS | legacy/yes | stale-card, perm(d=16,f=0) | `JX-PPA-052` | Wave2-Prov | 8+8=16 | `JX-PPA-052` | 0 | yes | Y/Y/Y | PASS | legacy/yes | stale-card, perm(d=8,f=0) | `JX-PPA-053` | Wave2-Prov | 21+10=31 | `JX-PPA-053` | 0 | yes | Y/Y/Y | PASS | legacy/yes | sealed-card/README, stale-card, perm(d=13,f=0) | `JX-PPA-054` | Wave2-Prov | 13+12=25 | `JX-PPA-054` | 0 | yes | Y/Y/Y | PASS | legacy/yes | stale-card, perm(d=15,f=0) | `JX-PPA-055` | Wave2-Prov | 10+11=21 | `JX-PPA-055` | 0 | yes | Y/Y/Y | PASS | legacy/yes | stale-card, perm(d=13,f=0) | `JX-PPA-039` | Wave1-Prov | 24+13=37 | `JX-PPA-039` | 0 | yes | Y/Y/Y | PASS | legacy/yes | perm(d=30,f=0) | `JX-PPA-049` | Wave1-Prov | 13+10=23 | `JX-PPA-049` | 0 | yes | Y/Y/Y | PASS | legacy/yes | perm(d=8,f=0) | `JX-PPA-057` | Wave1-Prov | 9+7=16 | `JX-PPA-057` | 0 | yes | Y/Y/Y | PASS | legacy/yes | perm(d=9,f=0) | `JX-PPA-062` | Wave1-Prov | 13+7=20 | `JX-PPA-062` | 0 | yes | Y/Y/Y | PASS | legacy/yes | brand(USB), chat-README, perm(d=8,f=0) | `JX-PPA-063` | Wave1-Prov | 9+7=16 | `JX-PPA-063` | 0 | yes | Y/Y/Y | PASS | legacy/yes | perm(d=9,f=0) | `JX-PPA-064` | Wave1-Prov | 16+7=23 | `JX-PPA-064` | 0 | yes | Y/Y/Y | PASS | legacy/yes | perm(d=8,f=0) | `NP-1` | Wave1-NP | 14+6=20 | `NONE` | NP-yes | n/a | Y/Y/Y | MISSING | held/none | no-card/README/SHA, perm(d=2,f=0) | `NP-2` | Wave1-NP | 10+6=16 | `NONE` | NP-yes | n/a | Y/N/N | MISSING | held/none | no-tamper, no-card/README/SHA, perm(d=2,f=0) | `NP-3` | Wave1-NP | 11+7=18 | `NONE` | NP-yes | n/a | Y/N/N | MISSING | held/none | no-tamper, no-card/README/SHA, perm(d=2,f=0) | `NP-4` | Wave1-NP | 10+5=15 | `NONE` | NP-yes | n/a | Y/Y/Y | MISSING | held/none | no-card/README/SHA, perm(d=2,f=0) | `NP-5` | Wave1-NP | 8+5=13 | `NONE` | NP-yes | n/a | Y/Y/Y | MISSING | held/none | no-card/README/SHA, perm(d=2,f=0) | `NP-6` | Wave1-NP | 8+5=13 | `NONE` | NP-yes | n/a | Y/N/N | MISSING | held/none | no-tamper, no-card/README/SHA, perm(d=2,f=0) | `PN-5A` | Wave1-Prov-Hold | 4+9=13 | `JX-PPA-024A` | 0 | yes | Y/N/N | PASS | held/none | em-dash+counsel-note, no-tamper/asm, sealed-card, stale-card, export-hold | `PN-5B` | Wave1-Prov-Hold | 4+9=13 | `JX-PPA-024B` | 0 | yes | Y/N/N | PASS | held/none | em-dash+counsel-note, no-tamper/asm, sealed-card, stale-card, export-hold | `PN-5C` | Wave1-Prov-Hold | 3+5=8 | `JX-PPA-024C` | 0 | yes | Y/N/N | PASS | held/none | em-dash+counsel-note, no-tamper/asm, sealed-card, stale-card, export-hold | `PN-5D` | Wave1-Prov-Hold | 4+9=13 | `JX-PPA-024D` | 0 | yes | Y/N/N | PASS | held/none | em-dash+counsel-note, no-tamper/asm, sealed-card, stale-card, export-hold | `MYSTERIUM-4MOD-001` | MYSTERIUM-Prov | 24+12=36 | `MYSTERIUM-4MOD-001` | 0 | yes | Y/Y/Y | PASS | live-yes | perm(d=1,f=0) | `MYSTERIUM-TAMP-001` | MYSTERIUM-Prov | 12+4=16 | `MYSTERIUM-TAMP-001` | 0 | yes | Y/Y/Y | PASS | held/none | none | `MYSTERIUM-HX6-002` | MYSTERIUM-Prov-Parent | 198+22=220 | `MYSTERIUM-HX6-002` | 0 | yes | Y/Y/Y | PASS | live-yes | 220sh-parent(superseded) | `MYSTERIUM-HX6-002A` | MYSTERIUM-Prov | 75+13=88 | `MYSTERIUM-HX6-002A` | 0 | yes | Y/Y/Y | PASS | live-yes | none | `MYSTERIUM-HX6-002B` | MYSTERIUM-Prov | 86+11=97 | `MYSTERIUM-HX6-002B` | 0 | yes | Y/Y/Y | PASS | live-yes | none | `MYSTERIUM-FIL-PN3467` | FollowOn-Prov | 42+49=91 | `MYSTERIUM-FIL-PN3467` | 0 | yes | Y/Y/Y | PASS | held/none | none | `MYSTERIUM-FIL-FS1519` | FollowOn-Prov | 98+0*=98 | `MYSTERIUM-FIL-FS1519` | 0 | yes | Y/Y/Y | PASS | held/none | none | `MYSTERIUM-FIL-PN8-343` | FollowOn-Prov | 98+0*=98 | `MYSTERIUM-FIL-PN8-343` | 0 | yes | Y/Y/Y | PASS | held/none | SEALED(p.37 x2), project-tooling(x4) |

*Note: `MYSTERIUM-FIL-FS1519` and `MYSTERIUM-FIL-PN8-343` are 98-page text-only follow-on fix packets keyed to already-filed drawings (0 new drawing sheets, documented on their filing cards).*

## 4. Other Packet Directories Found Outside the 38 Active Packets

### Unfiled / Active-Draft Outside the 38
- **`09-new-ideas/ppa-386-lanes-draft` (`JX-PPA-040`, `#386 lanes`):** Unfiled legacy provisional draft (22 PDFs in directory). Prior portfolio audit noted stale `FILING-CARD` pointing to old `v5`, unversioned spec/drawings differing from `v8`/`v5`, legacy claims still in spec, and no blank `PTO/SB/15A`. Decide whether to clean and add to the active queue or archive.

### Intentionally Held (Not Built)
- **`09-new-ideas/HELD-B2-rocket-engine`:** Intentionally held (`README.md`: `#22 rocket engine, docket not assigned, HELD, not built`).

### Archived, Superseded, or Already-Filed Local Copies (Do Not Re-File)
- `03-nonprovisionals/NP-7`: Archived (`ARCHIVED.md`, the decision 2026-11-12).
- `09-new-ideas/ppa-385-vision-draft`: Superseded by `09-new-ideas/packet-385-ai-vision` (`JX-PPA-062`, see `POINTER-DEC11.md`).
- `private-concepts/rev6-utility-provisional-packet-2026-12-13`: Superseded (`SUPERSEDED.txt`) by filed `64/219,979`.
- `09-new-ideas/packet-JX-PPA-037-PN-9A` (`64/210,233`), `09-new-ideas/packet-JX-PPA-038-PN-9B` (`64/210,235`), `09-new-ideas/PHASE2-PUBLIC-REBUILD-DEC11/COMBINED-FOLLOWON-PROVISIONAL` (`64/218,343`), `09-new-ideas/STANDALONE-CATCHUP-PARTS-ASSEMBLY-FIRMWARE-2026-12-12` (`64/218,617`), and `ppa-16`..`ppa-20b` draft folders: local copies of already-filed provisionals.

## 5. Genuine Pre-Filing Prerequisites Still Required Before Submitting Any Packet

1. **Fix upload-PDF defects first** on any affected packet before submitting it: scrub `MYSTERIUM-FIL-PN8-343` (page 37 sealed hits + 4 `project-tooling` hits), scrub `JX-PPA-050` (`Google`/`Microsoft`), scrub `JX-PPA-062` (`USB`), and hold/rebuild `PN-5A`..`PN-5D` (em-dash, `counsel` note, missing tamper protection and assembly sequence) and `NP-2`/`NP-3`/`NP-6` (missing tamper protection and assembly sequence).
2. **Refresh stale filing-card `## Totals` blocks** on Wave 2 (`JX-PPA-041`..`055`) and `PN-5A`..`PN-5D` so the owner sees exact current sheet counts and `0 claims` when filling Patent Center, and scrub the non-upload sealed-reference lines on `JX-PPA-053` and `PN-5A`..`5D` cards.
3. **Tighten permissions** (`chmod 700` on directories in 27 packets; `chmod 600` on the 3 `0o644` files in `JX-PPA-048`).
4. **Run a fresh live prior-art screen (Rule 16)** when each legacy packet heads to filing (per the Dec 17 instruction), and run one for `MYSTERIUM-TAMP-001` and the 3 `MYSTERIUM-FIL-*` follow-on packets if not yet logged.
5. **Wait for counsel's export-control review** before filing `PN-5A`..`PN-5D`.
6. **Patent Center execution (the owner files the owner):**
   - Sign and attach a fresh **`PTO/SB/15A` Micro Entity certification** with every submission (Rule 23).
   - Enter **Customer Number ``** (Rule 21) and confirm **Attorney Docket Number** (`MYSTERIUM-*` prefix per Rule 20).
   - Complete **Cover Sheet (`PTO/SB/16`) or Web ADS (`PTO/AIA/14`)** with exact title (ASCII hyphens only), inventor name/residence, correspondence address, and government-interest status (Rule 20a).
   - Select **Micro Entity** on the fee page (under Large/Small near total sheet count), check the red-asterisk box, and verify fee math (`$65` base + `$90` per 50-sheet block over 100) before paying (Rules 22, 24b).
   - Save both the **Electronic Acknowledgement Receipt** (before paying) and the **Payment Receipt** (after paying) into with application number in the filename (mode `600`), confirm Micro Entity status post-filing, and log the 12-month nonprovisional/PCT deadline (Rules 25, 25a, 26, 27).

---

## Post-Fix Verification 

- **Scope:** Full independent post-fix verification across all **39 active packets** (the 38 packets audited above plus cleaned legacy draft `JX-PPA-040` at `09-new-ideas/ppa-386-lanes-draft`).
- **Backups:** Every modified packet was backed up prior to editing under `<packet>/backups/pre-final-fix-20261217-*/` (directories mode `700`, files mode `600`).
- **Immutable archives untouched:** Zero original filed USPTO archive PDFs, USPTO receipts, `04-trade-secrets/trade-secrets-private`, were modified. Nothing was filed, signed, submitted, paid, or emailed.

### Before vs. After Verification Counts (39 Active Packets)

| Check | Before Fix (38 Active + 1 Uncleaned) | After Fix (39 Active) |---|---:|---:| Clean PDFs (`pdfinfo` + `pdftotext`, 0 errors) | 38 / 38 | **39 / 39** | Active $65 provisionals `<= 100` sheets | 31 / 31 | **32 / 32** (plus 220-sheet parent `MYSTERIUM-HX6-002`) | Provisional upload spec PDFs with 0 `CLAIMS` sections | 32 / 32 (`JX-PPA-040` had claims) | **33 / 33** (all 33 have private claims in `private-claims-and-counsel/`) | Mandatory tamper protection (potting + detector + key erasure) | 31 / 38 | **39 / 39** | Numbered physical assembly sequence | 32 / 38 | **39 / 39** | Unmatched drawing reference numerals | 0 | **0** (across all 37 packets with drawing PDFs) | `FILING-CARD` present and refreshed | 32 / 38 (18 stale) | **39 / 39** (all refreshed with exact counts & `MYSTERIUM-*` dockets) | `README.md` present | 24 / 38 | **39 / 39** | `SHA256SUMS.txt` passing (`sha256sum -c`) | 32 PASS, 6 MISSING | **39 / 39 PASS** (0 missing, 0 failed) | Sealed-vault hits (upload PDFs / cards / READMEs) | 1 upload PDF (2 hits) + 5 companions | **0** | Third-party brand/trademark hits in upload spec PDFs (`Google`, `Microsoft`, `USB`) | 2 upload PDFs | **0** | Internal optional-name hits in upload spec PDFs (`project-tooling`) | 1 upload PDF (4 hits) | **0** | Internal counsel notes (`counsel`) or em-dashes in upload spec PDFs | 4 upload PDFs (`PN-5A`..`5D`) | **0** | Internal chat tags (`tNNNNu`) in upload PDFs / cards / READMEs | 3 READMEs | **0** | Local paths in upload PDFs or filing cards | 5 filing cards | **0** | Permission violations (non-`700` dirs or non-`600` files) | 27 packet trees (dirs) + 3 files | **0** (`650` dirs mode `700`, `3,973` files mode `600`) |

### Packet-by-Packet Fixes Applied
- **`MYSTERIUM-FIL-PN8-343`:** Removed numeral `5868` row (page 37 sealed-vault hits) and 4 internal optional-name hits (`p.76`, `p.80`, `p.89` x2) from `.docx`/`.pdf`; rebuilt 98-page spec PDF (0 hits); added `README.md`; rebuilt packet and parent `SHA256SUMS.txt` (PASS).
- **`JX-PPA-050` (`MYSTERIUM-PPA-050`):** Replaced `Google` and `Microsoft` with generic hyperscale/marine benchmark wording in spec source and rebuilt 25-page spec PDF (25+19=44 sheets, 0 brand hits); scrubbed chat tags from `README.md`; refreshed filing card and `SHA256SUMS.txt` (PASS).
- **`JX-PPA-062` (`MYSTERIUM-PPA-062`):** Replaced `USB` with `wired serial data port` in spec source and rebuilt 13-page spec PDF (13+7=20 sheets, 0 trademark hits); scrubbed chat tags from `README.md`; refreshed filing card and checksums (PASS).
- **`PN-5A`..`PN-5D` (`MYSTERIUM-PN5A-001`..`PN5D-001`):** Moved counsel/counsel note to `private-claims-and-counsel/`; replaced em-dashes with ASCII hyphens; added mandatory tamper protection (`2010`, `2012`, `2014`, `2016`, `2018`), numbered 8-step physical assembly sequence, and visually verified new drawing sheet (`FIG. 9` on 5A/5B/5D, `FIG. 5` on 5C; totals 5+10=15, 5+10=15, 4+6=10, 5+10=15 sheets); scrubbed sealed lines from filing cards; refreshed totals and checksums (PASS); preserved counsel export-control hold notice on filing cards and READMEs.
- **`NP-1`..`NP-6` (`MYSTERIUM-NP1-001`..`NP6-001`):** Added mandatory tamper protection (`910`, `912`, `914`, `916`, `918`, `920`), numbered 8-step physical assembly sequence, and visually verified new drawing sheets (`FIG. 7` on `NP-2` 11+7=18s, `FIG. 8` on `NP-3` 12+8=20s, `FIG. 6` on `NP-6` 10+6=16s); added `FILING-CARD.md`, `README.md`, and passing `SHA256SUMS.txt` to all 6 nonprovisionals (`NP-1` 14+6=20s, `NP-4` 10+5=15s, `NP-5` 8+5=13s).
- **`JX-PPA-040` (`MYSTERIUM-PPA-040`, `ppa-386-lanes-draft`):** Moved superseded drafts to `backups/`; extracted legacy claims verbatim to `private-claims-and-counsel/`; stripped claims from active spec; added mandatory tamper protection (`910`, `912`, `914`, `916`, `918`), final numbered assembly sequence, and visually verified `FIG. 19` (16+19=35 sheets, 0 claims in spec); rebuilt `FILING-CARD`, `README.md`, and `SHA256SUMS.txt` (PASS).
- **Companion, card, README, docket, and permission updates:** Scrubbed sealed lines from `JX-PPA-053` card/README; refreshed top `## Totals` blocks and added suggested `MYSTERIUM-*` dockets + Customer Number `` across all 20 Wave 1/Wave 2 provisionals; removed chat tags from `JX-PPA-050`/`062`/`063` READMEs and stale filename from `JX-PPA-057/README.md`; removed paths from 5 `MYSTERIUM-*` filing cards; added `README.md` to all 8 newer `MYSTERIUM-*` packets; rebuilt all `SHA256SUMS.txt` (39/39 PASS); locked all 39 packet trees to `700`/`600`.

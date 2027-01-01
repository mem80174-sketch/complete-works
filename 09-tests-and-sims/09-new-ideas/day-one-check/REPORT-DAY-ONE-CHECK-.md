# Day-one integrity + 24-post comparison — (READ-ONLY)
Checked – (America/Los_Angeles). No run, loop, combine or sim started. Nothing written outside this folder except scratch in /tmp/d1c (deleted at end).

## Part A — integrity
| Check | Source list (recorded) | Result now |
|---|---|---|
| Protected set | 09-new-ideas/big-run-/scratch/protected.sha (54 entries, the list behind verify.sh / raw) | 52 OK + same 2 documented index-only exceptions (10-filing-packet/FILING-PACKET-INDEX.md/.pdf). Raw output byte-identical (sorted) to end raw. |
| Packets (7 dirs SHA256SUMS.txt) | 10-filing-packet, ppa-16/17/18/19 packets, ppa-20, ppa-20b | 132/132 OK |
| Filed packet folders | full-run-/scratch/filed-packets-start.sha (same file as copy) | 178/178 OK |
| ppa-385/386 drafts | full-run-/scratch/drafts-donotedit-start.sha | 108/108 OK |
| Sent PDFs + picture + master | full-run-/scratch//sent-and-masters-start.sha | 13/13 OK differs (expected parent appends) |
| / sent PDFs | CHECKSUMS-END-.txt + notes | 6/6 OK (4 recorded + b7fabbd5…; 16d53d0f… has no separate recorded sha found) |
| RESULTS--FULL-RUN.pdf | given | a66b6e33… OK |
| Q20-TABLE-.pdf | given (header-fixed after run) | b7735255… OK (END file still lists pre-fix dd04a537… — allowed, documented) |
| Q20 V4 / ADDENDUM- / adding-picture-.png / master | given | all OK |
| newk_.py / newk_.py (full-run-/step4) | given | OK / OK (an older different newk_.py lives in full-run-/step4 — separate older file) |
| Live NEWK | parsed statically (ast, no import) | 91 + 73 = 164 unique ids |
| REGISTRY.json | given | sha b496774c… OK, mtime, 4035 unique / 3992 executed |
| PENDING-ADDS-.json | given | sha e65000c6… OK, mtime |
| Snapshot tarballs (*.tgz.sha256 249 lists, *.tar.gz.sha256 52) | sidecar shas | 247 OK + 52 OK; 2 sidecars in ppa-19 v1/v2 backup folders point to BACKUP-START- tgz that is not in those folders; same tgz (59439a04…) exists OK in ppa-19-packet and v3 backup |
| Early claims record (pre-Nov 18) | md5 | 13/13 OK (CLAIMS-DRAFT v1–v11, notes, check script in fresh-sim-2026-11-16/claims) |
| 4 close-ups | attachment originals | all 4 present, byte-identical to the uploaded attachments |
| Build templates | reference/build-templates/ | 2 jpg present; not in any full-run- / output (sha search). One template copy, bt2-regen-nozzle.jpg, sits in rocket-engine- since (pre-existing, not a run output) |

: current sha 0f007546…, 12,384 lines, starts at #0001. 1,377 of 1,435 backups are an exact byte-prefix of the current file (incl. every backup since the Nov 19 rebuild except documented in-place fixes). Oldest backup: backups/WORDS-MASTER.txt.bak-20261118-231341 (pre-full-chat partial record); 2nd/3rd oldest 231348 and pre-fullchat-232050. The pre-fullchat file: 0 lines missing in current. The 2 earliest partial files differ only in renumbered header lines and 6 metadata lines (no message text lost). Documented in-place edits seen: renamed t1808ua0; placeholder lines replaced by verbatim text (–, –, –, – parent summary → verbatim, –, –); sketch line corrected "Hexagonal…upside" → "Hexagon…capsule" with CORRECTION note at line 11769.
Master: 525 backups; none lost any numbered row (current rows 1–394). Master is edited in place by design (status banners), so no backup is a byte prefix; oldest: backups/INVENTIONS-MASTER.md.pre-improve1-20261119-094042 and trade-secrets-private copies of pre-partA-20261118.

Writes after under : only Q20 header fix files (01:28:05–06) pre-…pre- + log (12:03:47), clipboard-/*, email-checks/google-workspace-invoice pdf, this folder. No other regular file. Many directory mtimes/ctimes changed 10:45– and box uptime starts: the box was moved/restored this morning (65,702 of 89,146 workspace entries have ctime 10:40–10:55). No snapshot entry, recorded file, or protected file is missing after it. Unknown whether any rebuildable cache folder (__pycache__, build, out,.cache) was dropped; none is recorded in any list.

Older recorded-list differences, all explained (no frozen filed file changed after its final record): 10-filing-packet oldest SHA256SUMS bak differs for PPA-1–6 and FS-A–G — index documents pre-filing regenerations on the Nov 22 instructions; current matches the final list. PPA-19 v1/v2/v3 drafts → final; current matches every protected list since Nov 27. PPA-20A Nov 27 run2 → run3 final. PN-9A/9B packets (held, unfiled) edited Dec 1 with.bak files; match Dec 2 178 list. ppa-386 CLAIM-REVIEW.md edited with.bak pre-; matches 108 list. Card sheets / SYLDRUN cards (Nov 20–21) later edited; originals in verified snapshot tars. REGISTRY/simlib/loader and old run outputs changed by later runs (working files).
Permission-denied (not forced): 09-new-ideas/run-p13-check-/step4/__pycache__/sims_.cpython-313.pyc; 09-new-ideas/run-ppa20d-/scratch/__pycache__/ppa20d_data.cpython-313.pyc.

### Not covered from day one (gaps)
- No checksum exists from Nov 7–17 for most files. Earliest records: claims md5 (pre-Nov 18), PERMS manifest Nov 18, card manifests Nov 20, filing packet Nov 22, protected set Nov 27.
- No recorded checksums at all for: 10-software-code (80 files), 12-card-explainers (156), private-log (47), reference/ (6), 01-trademarks, 06-copyright, 12-nuclear-energy-only-review, most of trade-secrets-private (1,526 files, 9 recorded) top-level folders (cards/, notes/, pa/, scripture-film-production/, sketch-*.jpg, vehicle-videos/, etc.).
- secure-backup/ Nov 16 zips are passphrase-encrypted; not opened.
- Bot attachments (941 files at the /cursor/stores/.../attachments path does not exist): no recorded checksum list; 704 of 909 hash-named files match their name (names are not always content hashes), so not a loss signal.
- File mtimes before Nov 26 13:26 PT were reset by an earlier box move, so mtime cannot date older edits.

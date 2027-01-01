# SECURITY AND DIAGNOSTICS CHECK, 18 Nov 2026 about 11:05 to (file date 2026-11-19)

PRIVATE. For the project. Trigger (verbatim): "".

Scope: read-only check of the box and plus read-only looks at Gmail, X and X Money. The only changes made were file-permission fixes (backed up first, listed in section 1). Nothing was sent, posted, paid, filed or deleted. Other workers' folders (`work-final-2026-11-19/`, `work-race2-2026-11-19/`) were not touched. The final combine was still running while this check ran (8 `final_g2.py` processes).

## Result in one line
**No security issue found.** No leak, no outside access, nothing sent, posted or paid today. Integrity is clean. The problems from today were quality problems (wrong "the" labels, partial stale card counts), listed in section 5.

## 1. Secrets
| Check | Result |
|---|---|
| DESIGN_BACKUP_PASSPHRASE value appears in any file or log | **No.** Scanned 40,917 files under `/tmp`, `/var/log` and the agent store (value read from the environment, never printed): 0 hits. 0 hits in any running process command line. 8 scripts mention the variable **name** only (`secure-backup/aeszip.py` plus 7 stringent-check scripts); that is fine. |
| Sealed files are mode 600 | Yes for `SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md`, its `.pre-*` backups and `SEALED-REVIEW-2026-11-18.md`. Other sealed-named files were 644 and are fixed below. |
| World-readable trade-secret, sealed, claim or nuclear files | **Found 234, all fixed to 600 (files) or 700 (4 folders).** Now 0 remaining in scope. |
| in a public or shared path | No. It is a normal private folder. No symlinks out of it, no world-writable files, no web server for it. The only listening ports are box services (noVNC 6080/6081 with tokens, local daemons); none serve. |
| Public share links on canvases | **None.** All 9 pages in the Library are listed as private ("only its owner can open it"). |

### Permission changes made (all reversible)
- Backup of the old modes: `backups/PERMS-MANIFEST-pre-secfix-*.txt` (mode + path for all 234) and a restore script `backups/PERMS-RESTORE-pre-secfix-*.sh` (mode 600 each). Contents were not changed, so every md5 is the same.
- To 600: `claims/` (CLAIMS-DRAFT-v1 to v11, CLAIMS-NOTES, check_claims_v11.py); all `*sealed*` files outside the running workers' folders (SEALED-25-ANSWERED, SEALED-25-WINNING-COMBOS md/html/pdf, sealed25 visuals, `rb_sealed.py` and `.orig`, sealed25 scripts and logs, `SEALED.before`); all `*nuclear*` files (NUCLEAR-RACE, TIER-CATALOG-NUCLEAR-SEPARATE, DRAWINGS-NUCLEAR, reactor notes); `TRADE-SECRET-vs-PATENT.md`; all copies of the lawyer-package claims files (03-CLAIMS-DRAFT, claims-suggestions-v2, 01-CLAIMS-v3, 33 copies across work folders); 132 backup `.tgz` files in `backups/`; the 2 encrypted zips in `secure-backup/`.
- To 700: folders `claims/`, `visuals-sealed25-2026-11-18/`, `work-sealed25-2026-11-18/`, `drawings/PROVISIONAL-2-NUCLEAR/`.
 **Optional next step:** `chmod -R go-rwx ` would lock everything, but I did not execute the step, because I could not rule out that some box tool reads files as a different user, and a worker was mid-run.

## 2. Integrity
- **Claims v9, v10, v11 md5: unchanged.** v9 66a68b41822707b683d1d50b45e4b952, v10 1db53e092f737cdc07fc9c4b201daad5, v11 bf97ece11552815f8a1fc79c07d5f85e. These match `backups/claims-v9-v11-md5-PRE-race-g1-20261119.txt`. All 13 entries in `claims_md5_before.txt` (v1 to v11, CLAIMS-NOTES, check script) match, after my permission changes too.
- **Sealed file:** md5 now a673214511e3eae89be527c98b699ec4. The baseline in `/tmp/sealed_md5_before.txt` (4ae52385...) no longer matches because the file was **appended to ** (C5 step, backup `.pre-c5-215556` kept; the new file begins with the old content exactly). That is an expected edit with a backup, not tampering. `rb_sealed.py` was not rerun (its mtime is from before today's runs).
- **Snapshots:** 82 `.sha256` files in `backups/`, 87 listed checksums, **all 87 match** (0 mismatches, 0 missing). Includes the latest `RACE-ALL-pre-finalcombine-20261118-225433.tgz` (22:54) and `RACE-ALL-c7--20261118-222611.tgz`. 5 BRIEF `.tgz` files have no `.sha256` of their own but are covered inside the combined `.sha256` lists.
- **Backups:** 93 `.tgz` files, 708 entries in `backups/`, 5.7 GB (backups) of 6.6 GB total for.
- **Free disk:** 111 GB free of 128 GB (14% used). Memory 16 GB total, about 7.4 GB available, no swap.

## 3. Outbound (email, posts, payments)
- **Email:** Gmail sent folder: **no messages sent on 17 or 18 Nov** (search `in:sent newer_than:2d` returned 0; the newest sent item is 13 Nov , to the lawyer-for-the-arts address, an earlier day and the own reply thread). **Drafts: 0** in the Gmail account. No script in contains any send, post or payment call. The bot's own inbox is switched off, so nothing could go from there.
- **Posts:** public search of social-[REDACTED] since 17 Nov shows **one** item: a friendly reply to @teslaownersSV on 16 Nov ("That's amazing!!! Congratulations"). That is before today and was a short reply, not an invention post. Ask project to confirm made it the owner. Nothing today.
- **Payments:** X Money transactions since 17 Nov: **none**.

## 4. System
- **Processes:** nothing unexpected. Box services (exec daemons, Xvfb and x11vnc, noVNC, session and cookie helpers, store mount) and the combine worker's 8 `final_g2.py` Python processes (user `box`, started 23:05).
- **Listening ports:** 6080 and 6081 (noVNC, token), 5900 and 5902 (VNC, localhost only), 1337, 1338, 14002, 13602 (exec daemons), 1339 and 1340 (window router and proxy), 2375, 50052, 8790, 8791 and 26500 (box platform; they do not answer plain web requests). These are the box's own; I did not change them. The VNC and exec ports are the platform's, not the files.
- **Logins:** `last` is not installed and `/var/log/wtmp` and `btmp` are empty (0 bytes), so there are no login records to show. No `~/.ssh`, no sshd running, no failed-login log.
- **Cron and startup:** no crontab, no `/etc/cron.d`; only the stock apt, dpkg and chrome jobs. Autostart is the stock desktop set (gnome-keyring, picom, pulseaudio). Files changed in `/etc` and `/usr/local/bin` today are the box's own provisioning (hosts, resolv, sudoers for the box users, Chrome policies, sand-* helpers).

## 5. Today's quality problems (not security)
1. **Provenance mislabels: optional-added items shown as "the".** Full list with evidence is in `09-new-ideas/fresh-sim-2026-11-16/PROVENANCE-SWEEP-2026-11-19.md` (12 items). Two of them were then **restored as the** after the owner pointed them out with records in the project files: sodium-ion cells (Wellspring "LFP now, sodium-ion next") and carbon-fibre epoxy (hull design). Still unresolved: boron arsenide film, "the molecule designs", the ideas reused as crystal-growth ideas, aerographite foam, iron-based superconductor wire, radiative-cooling film, galinstan, pyrolytic graphite sheet, "saved diamond-like film plus copper pillars", erythritol, cold-liquid placement B.
2. **Partial.** `project-WORDS-FROM-CHAT.txt` (last written 22:17) holds only 57 turn ids, ** to **, so the audit and sweep checked against a partial record. `WORDS-MASTER.txt` does not exist yet; a worker is building one.
3. **Missed quantum and materials items** (from `AUDIT-MISSED-2026-11-19.md`): the 771 new-media candidates and the six gel, paste and solid ideas; superfluids, supersolids and supergases ("invent new or better"); quantum parts inside the AI/SI combine; the qubit (Q14, none on file); quantum-secure links and timing; ceramic base families; vanishing-ink principles; the pykrete chip-cooling question.
4. **Stale card counts.** `FINAL-REPORT-ALL-PHASES-2026-11-19.md` line 230 (and its source script `work-race-g1-2026-11-19/final_report.py`) still says "the 2 open cards (S4-4, SWi)", but PROGRESS records all cards answered ("CARD COUNT FINAL (REVISED 2): 0 open"), and the provenance sweep later reopened up to 11 provenance cards, to be sent last. The folder `visuals-c2-2026-11-19/` still has two "open" card images. The card count must be recomputed after the final combine.
5. **Turn ids.** I found no leftover invented ids. These ids appear in the 2026-11-19 files but not in I could not check them against the chat from here:, (no other file mentions them), plus and and (real, quoted in chat). Whoever builds the master words file should confirm and. Note is "relayed, not in the box log".
6. **Contradictions in the tier catalog:** line 883 says boron arsenide is "not tiered" but Line DM tiers it (30 DM tiers rest on it).
7. **Files still carrying wrong "the" labels (paths under `09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16`):** `ALL-INVENTIONS-RACE-GROUP1-2026-11-19.md` (section 8, line 372 and U2 rows), `ALL-INVENTIONS-RACE-GROUP2-2026-11-19.md` (section 1, M2 to M7, PPA-1, PPA-2, PPA-5, flag 8), `C2-SOLVED-QUESTIONS-2026-11-19.md`, `C3-BEST-VERSIONS-2026-11-19.md` (lines 65 to 71), `C6-CARD-ANSWERS-2026-11-19.md` (lines 19 to 92), `SEALED-25-ANSWERED-2026-11-18.md` (lines 108 to 122 and item 22), `SEALED-25-WINNING-COMBOS-2026-11-19.*`, `SYLDRUN-SCORECARD-2026-11-19.*` (rank 2 superconductor wire, M5, M3, rows 8 and 18), `TIER-CATALOG-2026-11-19.*` (Line DM, TH-B02, MAT-galinstan, MAT-erythritol, MT-B08 to B10), `MARKET-STRATEGY-2026-11-19.md`, `FINAL-REPORT-ALL-PHASES-2026-11-19.*`, `COMBINE-AI-SI-2026-11-19.md` ("the thermal compound (saved)"), plus sources `work-sealed25-2026-11-18/data25.py` (line 41) and `work-race-g1-2026-11-19/diamond_race.py`, `diamond_lanes.py`. All were written 22:22 or earlier; the final-combine worker is rebuilding with the-only flags (`work-final-2026-11-19/`), so these should be regenerated, not hand-edited.
8. **Headline numbers that fall without the analysis-added items** (middle case): iron superconductor wire +636% to +255% with aluminium; carbon-fibre +243% to +101% (reversed once restored); aerographite M3 +280% to +160%; sodium-ion PPA-1 +98.5% to +61.9% (reversed once restored); boron arsenide film 166 to 220 against the saved film 68 to 70.

## 6. What I did not do
Did not rerun `rb_sealed.py`, did not edit any claim, sealed, report or worker file, did not read `DESIGN_BACKUP_PASSPHRASE` out loud, and did not change ports, processes or platform files.

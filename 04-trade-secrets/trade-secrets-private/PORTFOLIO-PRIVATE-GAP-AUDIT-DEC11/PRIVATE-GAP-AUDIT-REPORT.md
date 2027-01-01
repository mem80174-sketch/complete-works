# PRIVATE - TRADE SECRET - DO NOT SHARE
# Portfolio Private Gap Audit - Dec 11, 2026 (ref-item)

Prepared (America/Los_Angeles). Strictly read-only on every existing file. The master words file was not opened. Companion public report: 09-tests-and-sims/09-new-ideas/PORTFOLIO-GAP-AUDIT-DEC11/GAP-AUDIT-REPORT.md (holds the filed and unfiled detail; this file holds the sealed side).

Snapshot note: ref-item is locking permissions and saving today's private V4-plus notes at the same time. Permission counts below are from; recheck after ref-item finishes.

Scope read: 04-trade-secrets/trade-secrets-private (56 top-level files plus 19 subfolders) (2 files), 06-nuclear/nuclear-private (4 top-level files plus 20 subfolders). Total regular files walked: 1,949 (1,419 of them in the two Nov 20 backup trees).

## Counts
- Tier 1 Crucial: 4 (new 3, ref-item 1)
- Tier 2 Medium: 6 (new 5, ref-item 1)
- Tier 3 Minor: 4 (new 2, Day-1 open 2)

## Tier 1 - Crucial (4)

P1-1 [NEW] Sealed and working names inside filed provisionals. Filed text cannot change, but each provisional becomes viewable when a nonprovisional claiming its benefit publishes. 16 of 34 filed specs carry at least one sealed or working term:

| Filing | Sealed or working terms in the filed spec (counts) |
|---|---|
| PPA-FS-A | capsule 2 (generic degradable-layer wording) |
| PPA-FS-C | capsule 36 (capsule carrier figures 80 to 82) |
| PPA-16 | capsule 19 |
| PPA-17 | capsule 3, holdgate 1 (defined term [0018]) |
| PPA-20C | capsule 8, nuclear 3 (named-only exclusion lines) |
| PPA-19 | capsule 2 (faceted capsule outline) |
| PPA-20A | holdgate 1, nuclear 1 (named-only exclusion line) |
| PPA-20B | capsule 3, holdgate 1, nuclear 1 (named-only exclusion line) |
| PN-7 | Syldrun 1 ("not named in the claims") |
| PN-8A | Syldrun 12, capsule 10, holdgate 7, blast 1 |
| PN-8BC | Syldrun 11, holdgate 2 |
| PN-8D | Syldrun 17, capsule 14 |
| PN-8E1 | Syldrun 28, capsule 11, holdgate 3, blast 1 |
| PN-8E2 | Syldrun 6, capsule 1, stun 1 |
| PN-9A | Syldrun 1, capsule 29, holdgate 7 |
| PN-9B | Syldrun 2 ("with and without Syldrun") |

Action for counsel and project: (a) decide per family whether a nonprovisional should claim benefit of PN-7, PN-8A to PN-8E2, PN-9A or PN-9B, or whether the needed subject matter can be carried by a cleaner provisional in the same family; (b) write every nonprovisional text with 0 sealed names; (c) note that the PN-8 and PN-9 specs also carry most of the 1,924 verbatim chat turn ids. The word "capsule" in the FS-A, FS-C, 16, 17 and 19 specs is generic carrier or outline wording, not the sealed project, but it will still match a keyword search.

P1-2 [NEW] Hardware root of trust, immutable signed firmware and measured boot: 0 hits in every active private folder (root, PRIVATE-DEEP-DEC10, PRIVATE-MAX-DEC10, PRIVATE-NARROWING-SIMS-DEC10, SYLDRUN-V2, V3, V4-CEILING, 5LAYER-STRESS, VAULTED-056, DAY1-PRIVATE-AUDIT). The parent plan adds immutable signed-firmware language to V4-plus; it should also name a root-of-trust part (secure element or TPM-class chip), a measured-boot chain and an anti-rollback counter, plus a dual-image recovery path.

P1-3 [NEW] Key lifecycle: key generation, rotation, escrow and zeroization have 0 hits in active folders (1 hit only inside the Nov 20 backup trees). For a security system this is a core block: where keys are born, how often they rotate, who can never see them, and how a tamper event wipes them (zeroize on tamper trip, on enclosure open, on out-of-envelope temperature or voltage).

P1-4 [ref-item] Permissions: 263 loose items (directories 755, files 644), led by trade-secrets-private itself (755) and the two Nov 20 backup trees. ref-item is applying 700 and 600 now; recheck with: find 04-trade-secrets/trade-secrets-private 06-nuclear/nuclear-private \( -type d -perm /077 -o -type f -perm /077 \) | wc -l (target 0).

## Tier 2 - Medium (6)

P2-1 [NEW] Safe decommissioning and disposal (media sanitization, key destruction, physical destruction of sealed parts, end-of-life chain of custody): 0 hits in active folders; present only in the Nov 20 backup trees (29 files) and nuclear-private step4-nuclear-2026-11-20 (2 files). Carry it forward into V4-plus.

P2-2 [NEW] Environmental envelopes (operating temperature, humidity, shock, vibration limits): stated in only 2 of 9 active Dec 10 to 11 folders (SYLDRUN-5LAYER-STRESS-DEC11 and PRIVATE-NARROWING-SIMS-DEC10). The tamper sensors in V4 need these limits to tell an attack from weather.

P2-3 [NEW] Failure-mode and recovery procedures: light in active work (V4-CEILING 3 files, VAULTED-056 3, root 3, NARROWING 1, DEEP 0, V2 0, V3 0, 5LAYER 0). A short FMEA table for V4-plus (each layer: failure, detection, safe state, recovery, who is told) would close it. Supply-chain or second-source notes do exist in 7 active folders (V2 4, V3 5, V4 4, 5LAYER 5, DEEP 4, NARROWING 4, root 1); dual-vendor naming per critical part is still worth one line each.

P2-4 [ref-item] Today's physical-site notes for V4-plus are not yet in the vault at snapshot time: egg or sphere rooms on a double-helix (Da Vinci) lift with separate up and down paths, the same non-crossing layout inside the hardware, active chaos-keyed masking noise, non-contact multi-band entry screening, dead single-use non-conductive gowns, spoke-from-hub isolation, escorts and 1-week shuffled shifts, size-band energy filters with observers and logs, 2-up 1-down random checks with golden-ratio and logistic timing, micro shaking and tilting, reverse-prism tamper trigger. Also the life-safety exit and seam-gasket constraints. Confirm they land with a dated entry and a checksum line.

P2-5 [NEW] nuclear-private checksums: only 1 of 20 subfolders has a manifest (step4-nuclear-2026-11-20 SNAPSHOT, passes). The other 19 step4 folders (3 files each) and the 4 top-level pointer files, plus PRIVATE-MAX-DEC10, have no manifest. Add one manifest for the folder.

P2-6 [NEW] Trade-secret legend: 123 Markdown files in active private folders (backup trees excluded) carry no confidential or trade-secret legend in their first lines (root 37, VAULTED-056 9, sealed-historical 6, DEEP 5, MAX 5, 5LAYER 4, NARROWING 4, card-sheets 4, V2 2, nuclear-private 42, others 1 each). A one-line header on each file helps prove reasonable secrecy measures if a trade secret is ever disputed.

## Tier 3 - Minor (4)

P3-1 [NEW] VAULTED-056-heat-spreading-seed-DEC11/backups/pre-phase3-claims-20261211/CHECKSUMS.txt fails 27 lines ("FAILED open or read"): it was copied from the packet and lists files that are not inside the backup folder. Main CHECKSUMS.txt and VAULT-CHECKSUMS.txt pass. Mark the backup copy as a copy, or regenerate it for the files present.

P3-2 [DAY-1 OPEN] SNAPSHOT-SHA256-IMPROVE--TS-20261120-152016.txt fails on 1 file (TIER-CATALOG-TRADE-SECRETS-PRIVATE-2026-11-20.md, updated later). Expected; add a dated superseded note.

P3-3 [DAY-1 OPEN] Boundary items on the public side: 7 helper scripts (gap_common.py in 057, 062, 063, 064; finish_packet.py in 057, 062, 063) are byte-identical to private copies and each contain 1 or 2 sealed terms in their scan lists. Not upload files. Move them to the private folder or swap the lists for encoded ones before any packet folder is shared. The other 51 byte-identical matches are the blank SB/15A form, which is public.

P3-4 [NEW] Retention decision: the two Nov 20, 2026 trees backups-before-open-redaction (711 files) and open-tree-unredacted-copies (708 files) still hold full unredacted copies. Keep, compress into one encrypted archive, or prune; project decides (nothing was deleted).

## Containment checks that came back clean (reported as counts, not verdicts)
- Manifests run: 13 private manifests; 10 pass in full, 1 Nov snapshot fails 1 file (P3-2), 1 vault backup copy fails 27 (P3-1), 1 nuclear snapshot passes.
- Byte-identical private files inside the 20 public packets: 58 matches, all blank SB/15A forms (51) or the 7 helper scripts in P3-3.
- 20 public upload specs: sealed-term hits 0 in 19; JX-PPA-050 has 3 lines of public civil-defense text with the word nuclear (Kearny, ORNL), the decision.
- Public markers: VAULTED-056-MARKER.txt is one neutral sentence; JX-PPA-052 has no marker yet (public report U3-6).
- private/ holds 2 files (prism belief note and 1 sketch), both outside every public folder.

Work files: (counts and loose-permission list).

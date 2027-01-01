# Complete Works Technical Repository

A self-contained technical repository of patent filings, unfiled invention designs, trade-secret documentation, materials and manufacturing methods, bills of materials, physics simulations, full-catalog Step 4 combination runs, software, licensing records, and theoretical physics notes.

> **Repository Status:** Local Git repository with no remote configured. Nothing is uploaded automatically.

## How to Navigate

1. **Start with the Master Catalog:** `03-unfiled/day-one-rebuild-meta/REGISTER.csv` lists all 187 invention entries across 14 families.
2. **Read the Improved Design Write-Ups:** `03-unfiled/improved-designs/` contains one `IMPROVED-DESIGN.md` per family (all 14 families), preserving every original option, variant, choice, and tier while adding engineering upgrades, weak-spot fixes, named industry comparisons, build notes, and open lab tests. Dedicated dossier syntheses also live in `03-unfiled/dossiers/IMPROVED-DESIGN.md`, `04-trade-secrets/dossiers/IMPROVED-DESIGN.md`, `06-nuclear/dossiers/IMPROVED-DESIGN.md`, and `07-materials-and-making-methods/dossiers/IMPROVED-DESIGN.md`.
3. **Inspect Verified Test Data:** `10-step4/step4-dayone-2026-12-31/` holds the 2,451-item / 2,970,703-pair combine (`SAFE-SUMMARY.md`, `TESTED.csv`, `PREDICTIONS-COMPARE.csv`, `SECOND-CHECK.csv`, `LEFT-OUT.csv`).
4. **Review Legal Filing Texts:** `02-filed/` holds all 61 filed provisional specifications and USPTO receipts verbatim as originally filed.
5. **Browse Theories:** `13-theories/THEORIES.md` covers 52 theoretical physics and cosmology entries across 7 topics with test outcomes and misses.

## Folder Index

| Folder | Description | Files | Size (MB) |
| --- | --- | ---: | ---: |
| [`02-filed/`](02-filed/README.md) | Filed patent applications (61 provisionals: text-only specifications, filing info, USPTO eAck receipts, checklists, filed dossiers). | 516 | 88.48 |
| [`03-unfiled/`](03-unfiled/README.md) | Unfiled invention dossiers, REGISTER. | 885 | 25.02 |
| [`04-trade-secrets/`](04-trade-secrets/README.md) | Trade secret dossiers, Trade Secrets Vault, private trade-secret records, Step 4 private summaries, and improved design write-ups. | 908 | 70.51 |
| [`05-weapons-and-defense/`](05-weapons-and-defense/README.md) | Existing defense and protective records (wording and organization only; no new weapon capability, performance, or lethality content). | 19 | 0.10 |
| [`06-nuclear/`](06-nuclear/README.md) | Peaceful nuclear containment dossier, nuclear-private runs, nuclear energy-only review, and civilian/safety-only design notes. | 131 | 1.35 |
| [`07-materials-and-making-methods/`](07-materials-and-making-methods/README.md) | All 30 materials and making methods dossiers, private-science records, ceramic/boron/shielding runs, and improved design write-ups. | 277 | 150.97 |
| [`08-parts/`](08-parts/README.md) | Parts lists, bills of materials (BOMs), build chains, and assembly notes (text only; no drawings or images). | 112 | 5.35 |
| [`09-tests-and-sims/`](09-tests-and-sims/README.md) | Day-one rebuild tests, fair retests, STEP4-SIM-LIBRARY, audits, and individual simulation folders. | 13,257 | 2208.12 |
| [`10-step4/`](10-step4/README.md) | Step 4 day-one results (2,451 items; 2,970,703 unordered pairs), gapfill runs, and earlier Step 4 combine runs. | 21,696 | 5415.76 |
| [`11-software/`](11-software/README.md) | Software code, vbench repository, private tensor-lane code, legal scripts, and application utilities. | 193 | 6.35 |
| [`12-business-and-licensing/`](12-business-and-licensing/README.md) | Go-to-market materials, trademarks, novelty searches, grants, counsel research, outreach templates, and site snapshots. | 2,058 | 196.36 |
| [`13-theories/`](13-theories/README.md) | Theoretical physics and cosmology collection: 52 theories across 7 topics (THEORIES. | 2 | 0.06 |
| **Total (folders)** | | **40,054** | **8168.42** |

## Test Status Conventions

Every claim in the improved design write-ups and Step 4 tables uses strict evidence labels:

| Label | Meaning |
| --- | --- |
| **Wins / Beats** | Outperforms the named industry baseline in an executed simulation or benchmark (`TESTED.csv`). |
| **About even / Matches** | Within parity of the named industry baseline under the tested assumptions. |
| **Mixed** | Beats the baseline on some metrics (e.g., power, modularity, security) and trails on others (e.g., cost, mass, thermal margin, or unverified seals). |
| **Loses** | Trails the named industry baseline in executed tests; kept visible alongside root-cause fixes or scope limits. |
| **Depends on an unmeasured property** | Requires laboratory measurement of an uncharacterized material, dielectric, magnetic, or cryogenic property; intentionally not scored. |
| **Not yet tested** | Engineering improvement or combination added during design synthesis that has not yet been simulated or physically tested. |

## Options, Choices, and Tiers Policy

All original options, variants, choices, and tiers are preserved side by side so implementers can select the configuration that fits their budget, tooling, and constraints. Engineering improvements are added as recommended configurations or upgrade options rather than replacing original designs.

## Repository Hygiene and Scope Rules

- **Neutral, Attribution-Free:** No personal names, credit labels, or origin tags appear outside the verbatim legal filing records in `02-filed/`.
- **Text-Only:** No images, drawings, or CAD files are included.
- **No Chat Transcripts:** Conversational logs and message-quote blocks are excluded.
- **Filed Records Intact:** `02-filed/` specifications, `filed-pages.json`, and USPTO receipts remain untouched.
- **Safety Boundaries:** `05-weapons-and-defense/` is limited to wording and organizational clarity with no new weapon capability, performance, or lethality additions; `06-nuclear/` improvements are strictly civilian energy and safety/containment.
- **Licensing-Neutral Overview:** This repository is structured for technical inspection and open evaluation. Publication, licensing, patent prosecution, and export-control decisions remain separate from the technical archive.

## Root Files

- `MANIFEST.csv`: Complete file manifest with repository path, SHA-256 hash, byte size, and category.
- `CHECK.md`: Automated completeness, hygiene, JSON validity, and exclusion verification report.
- `UPLOAD-NOTES.md`: Repository size, GitHub 100 MB file-limit notice, and public vs. private publication notes.

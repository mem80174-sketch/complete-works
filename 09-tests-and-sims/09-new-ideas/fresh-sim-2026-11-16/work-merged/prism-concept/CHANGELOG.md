# Prism concept — change log (PRIVATE)
Times are America/Los_Angeles (PT).

## 16 Nov 2026 — timestamp slip, investigated and fixed
**What happened.** Between 14:08 and 14:14 PT, project-tooling's v1/v2 lawyer-package scripts imported the existing model modules. Those modules write their outputs when imported, so the following files were regenerated in place:
- prism_lineup.json and fig21-lineup.png (14:10)
- prism_materials_results.json and fig19-materials.png (14:13)
- verification/combos_results.json and chart9_sec23_13_combos.png (14:09)
- verification/maxw_results.json (14:09)
- verification/gating_results.json and fig17-laser-gating.png (14:13)

**Backups searched.** None of these files had a backup or earlier copy:
- no git repository;
- no .bak files;
- backups/20261112-2352, 20261113-0021 and 20261113-0030 hold only the PDF/MD/log and older maxw files from before later model changes;
- no filesystem snapshots.

The original modification times therefore can't be restored exactly. They were not guessed.

**Content check.** The full model chain was rerun in an isolated copy (/tmp/pcsb). All 9 regenerated files are **byte-identical** to the reruns: the models are seeded and the scripts haven't changed since they produced the originals. **Only the timestamps changed; every value is the same.**

**Fix.** All lawyer-package scripts now import the models through lawyer-package/v3/sandbox.py (a /tmp copy), so this can't happen again. Checked: rerunning lawyer_sims.py leaves every original untouched.

## 16 Nov 2026 — PDF patch (project pt473u: "Implement all upgrades changes fixes everything")
- **Backup:** backups/20261116-pre-v3/ (PDF + MD, original timestamps kept).
- **Page fixes (patched pages only):**
  - p.102: S5 Military 3,584 margin changed from 15.6 % to 15.5 % (computed value in rebalance_results.json). S3 ceiling changed from "≈165 W" to "≈164–165 W".
  - p.104: tightest military margin changed from 15.6 % to 15.5 %.
  - p.94 and p.96: the stale "None is feasible at today's DRAM energy" text is marked superseded by §§23.11–23.14.
- **Appended:** §§23.16–23.19 (from SECTION23_16–19.md), new §23.20 (v2/v3 upgrades), figures 18–21, and v3 patent-style FIG. 1–11.
- The MD got the same fixes and appended sections, so a future rebuild matches the PDF.

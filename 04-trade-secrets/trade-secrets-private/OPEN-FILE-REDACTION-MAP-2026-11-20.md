# Open-file redaction map (2026-11-20)

Private mapping so the X1 redaction of OPEN files under is reversible. Do not copy this file out of `trade-secrets-private/`.

Unredacted originals of every edited OPEN file are in:

- `04-trade-secrets/trade-secrets-private/open-tree-unredacted-copies-20261120-154806`

Private trees (`trade-secrets-private/`, `nuclear-private/`) were not redacted and still contain the real names. Sealed card files, claims drafts, and `WORDS-MASTER.txt` (and its backups) were not edited.

## Media aliases

| Alias in OPEN files | Real identifier |
|---|---|
| `[REDACTED media A]` | galinstan / Galinstan |
| `[REDACTED media B]` | erythritol / Erythritol |

These are public chemical names. project listed them as trade secrets for this work, so they were removed from OPEN files only.

## Material-family aliases (the N1–N10 codes)

| Alias in OPEN files | Real identifier |
|---|---|
| TS-M01 | N1 |
| TS-M02 | N2 |
| TS-M03 | N3 |
| TS-M04 | N4 |
| TS-M05 | N5 |
| TS-M06 | N6 |
| TS-M07 | N7 |
| TS-M08 | N8 |
| TS-M09 | N9 |
| TS-M10 | N10 |
| TS-M-family | N-family |
| TS-M-media | N-media |
| TS-M01–TS-M10 | N1–N10 / N1 to N10 / N1-N10 |
| TS-M01–TS-M08 | N1-N8 |
| TS-M01–TS-M08/TS-M10 | N1-N8/N10 |

Phrases such as `NM-N1` became `NM-TS-M01`. Analysis rows and keys were kept; only the secret identifier was replaced.

## Tokens left in place (not the material codes)

These standalone `N1`…`N10` forms were inspected and left unchanged:

- Nuclear idea IDs (plant steam, ice store, fibre sensing, etc., including `N1-extraction-cooling`, `N2-ice-store`, `N3-fibre-sensing`, and section numbers in nuclear site notes)
- Inclusion-sim / TwinPath modules N1–N3 (lanes, latches; `s4b_inclusion_adds.py`)
- IDS / prior-art citation labels (IDS-SB08, “non-patent literature N1 on the NP-1 IDS”)
- Chemical nitrogen (`compressed N2`, `dry-N2`, `UHP N2`, forming gas `95 N2 / 5 H2`)
- Semiconductor process nodes (TSMC N3/N4/N5, “N5–N3 class”, “N4 in volume”)
- Ladder / slot / choice IDs N1–N12 from the space-and-recombine pass (not the material family)
- Verbatim-audit / registry row IDs (keyboard-symbol sim N4, ease-of-making N5, HAND maps in `build_matrix.py`)
- Random hits inside base64 embedded images (not rewritten)
- A Wikipedia-citation false positive in a silicon-nitride knowledge-source scrape

## What was not edited

- `04-trade-secrets/trade-secrets-private` existing contents (this map and the new backup dirs were added only)
- `06-nuclear/nuclear-private` contents
- Sealed card files (`SEALED*`)
- Claims drafts (md5s must stay: v9 `66a68b41822707b683d1d50b45e4b952`, v10 `1db53e092f737cdc07fc9c4b201daad5`, v11 `bf97ece11552815f8a1fc79c07d5f85e`)
- backups matching `WORDS-MASTER*`

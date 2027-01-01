# PRIMARY-SOURCES-5-DEC11 - SUMMARY

Run: Fri Dec 11, 2026, started (America/Los_Angeles), as project approved in ("")..
Scope: pull and verify the 5 primary datasheets/papers flagged in ../PUBLIC-20-AND-WORLDBEST-DEC11/. Public sources only. No claim text. Nothing filed, sent or posted.
Read-only: ../PUBLIC-20-AND-WORLDBEST-DEC11/ (its CHECKSUMS.txt still matches, see below), every filing packet, trade-secrets-private/ were not modified.
Labels: [PUBLISHED] read directly from the named source, [DERIVED] arithmetic on published values, [UNVERIFIED/PAYWALLED] not readable from an open primary.

## Status of the 5 sources
| # | Source | Status | Did any Dec 11 number change? |
|---|---|---|---|
| 1 | Conde (2004) LiCl specific heat | Verified Primary (author's own M. Conde Engineering 2004 report, archived official PDF; Table X and equation images read). The IJTS journal article itself is [UNVERIFIED/PAYWALLED]. | Coefficients: no, all 8 match exactly (delta 0). One side note: the run used NIST water cp in place of Conde's own water cp equation, which shifts regenerator efficiency by +0.000243863 to +0.00136779 (see DELTA-repository-notes). |
| 2 | INNIO Jenbacher J620 biogas electrical efficiency | Verified Primary (official INNIO Type 6 datasheets 2020, 2021 DE, 2023 US, 2025 EN) | The "43.2-43.4 %" snippet is not a J620 pair. 43.2 % is J620 biogas, 250 mg NOx, 50 Hz on the 2020 sheet; 43.4 % is the J612 (not J620) biogas, 500 mg NOx, 60 Hz on the same sheet. Current 2025 J620 biogas: 44.8 % / 44.5 % (500 mg, 50 / 60 Hz) and 43.8 % / 43.5 % (250 mg, 50 / 60 Hz). Best-case 045 output moves only if a different eta is chosen: 655.488 to 679.765 kWh_e/t against 658.523. |
| 3 | SCHOTT N-BK7 | Verified Primary (official SCHOTT datasheet, "As of 01-Dec-2023") | No. nd 1.51680 equals the run's 1.5168; uncoated face R 0.0421646 unchanged. The run's [ASSUMED] tau 0.998 per 10 mm matches the published 546 nm value 0.998. |
| 4 | Beris et al. (1985) | Partial: publisher abstract of the primary is open and states the critical value 0.143; full text is [UNVERIFIED/PAYWALLED] (Unpaywall: closed). The Yg definition was read from the open Kashani et al. 2015 accepted manuscript. | No. Critical 0.143 confirmed from the primary abstract; definition unchanged. |
| 5 | Fong and Glover (1984) steel spacings | Paywalled, no open equivalent with spacing values found. Publisher abstract is open and confirms the temperatures only. | No change possible: no steel spacing value was ever used, and none could be read here. Gap stays open. |

## Key exact published numbers
- Conde Table X, LiCl-H2O: A 1.439 80, B -1.243 17, C -0.120 70, D 0.128 25, E 0.629 34, F 58.522 5, G -105.634 3, H 47.794 8 [PUBLISHED].
- Jenbacher J620 biogas electrical efficiency: 2025 sheet 44.8 / 44.5 / 43.8 / 43.5 %; 2020 sheet 44.1 / 43.8 / 43.2 / 42.9 % [PUBLISHED].
- SCHOTT N-BK7: nd 1.51680, vd 64.17, ne 1.51872, internal transmittance at 546 nm 0.998 (10 mm) and 0.996 (25 mm), density 2.51 g/cm3 [PUBLISHED].
- Beris et al. 1985 abstract: "The sphere will fall only when Yg is below 0.143" [PUBLISHED].
- Fong and Glover 1984: Metallurgical Transactions A 15(9), 1643-1651, September 1984, doi 10.1007/BF02666348 [PUBLISHED citation]; spacing values [UNVERIFIED/PAYWALLED].

## Files
SOURCES-VERIFIED.md (per-source detail, URLs, citations), DELTA-repository-notes (recomputation), sims/delta_check.py, sims/DELTA_CHECK.json, sources/ (downloaded primary copies and text extracts), CHECKSUMS.txt.

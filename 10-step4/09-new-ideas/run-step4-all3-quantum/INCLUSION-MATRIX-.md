# Inclusion Matrix - Step 4 All 3 Quantum Types vs Full Portfolio 

| Idea ID | Verbatim Words (Quoted) | Earliest ID & Date | Where Included | Sims & Tests | Status | PUBLIC Flag | Wording Fixes |
|---|---|---|---|---|---|---|---|
| Q-R2-BOUNCE-RECAP-1 | "... coat those spots with deflector dots" | (2026-12-17) | Type 1 Solid Hybrid (Part I, Module B) + All-vs-All | run_type1_solid_hybrid (R0-R4) | Converged | the | None |
| Q-R2-PARITY-ROUTER-1 | "... lowest first amount each time" | (2026-12-17) | All 3 Quantum Types (bundle Parts I, V, VI; Q4K Parts I, II, III) + All-vs-All | run_type1/2/3 (R2-R4) | Converged | the | Added explicit 0/1 & 2 parity gate across all 3 types |
| Q-R2-4K-SPECIES-MAG-1 | " asterisk... ?" | (2026-12-17) | All 3 Quantum Types (bundle Parts I, V, VI; Q4K Parts I, II, III) + All-vs-All | run_type1/2/3 (R3-R4) | Converged | the | None |
| Q-R2-TRIPOD-SHOTTY-1 | "?" | (2026-12-17) | All 3 Quantum Types (bundle Parts I, V, VI; Q4K Parts I, II, III) + All-vs-All | run_type1/2/3 (R2-R4) | Converged | the | None |
| Q-R2-FADING-WAVE-1 |  | (2026-12-17) | Type 1 Solid Hybrid + Type 2 Ion micromotion | run_type1/2 (R3-R4) | Converged | the | None |
| Q-ION-OPENMID-TRAP-1 | "the target is all 3 for options... Solid hybrid, 2d ion, and 3d pure... taper cone the connecting edge" | // | Type 2 Trapped-Ion (bundle Part V; Q4K Part II) + All-vs-All | run_type2_trapped_ion (R0-R4) | Converged | the | Restored missing Option 3 into filing packet |
| Q-ION-POLAR-TIMING-012 | "?" | (2026-12-17) | Type 2 Trapped-Ion (bundle Part V; Q4K Part II) + All-vs-All | run_type2_trapped_ion (R2-R4) | Converged | the | Restored polarization/shaking/distance + 0/1/2 parity |
| Q-ION-PRISM-RECAP-1 | "... sacrifice some prisms during manufacturing" | / (2026-12-17) | Type 2 Trapped-Ion (bundle Part V; Q4K Part II) + Type 3 Photonic (bundle Part VI; Q4K Part III) | run_type2/3 (R1-R4) | Converged | the | None |
| Q-ION-MAG-CRYO-SHIELD-1 | "twist wrap it with another cooling thing... foaming cooling for shock issues... syldrun is quantum ready" | / (2026-12-17) | Type 2 Trapped-Ion (bundle Part V; Q4K Part II) + HSYLCTL1 | run_type2_trapped_ion (R3-R4) | Converged | the | None |
| Q-PHOT3D-ZEROVAC-1 | "we're going 3d...... 2 4 6 8 and more" | / (2026-12-17) | Type 3 Pure 3D All-Photonic (bundle Part VI; Q4K Part III) + All-vs-All | run_type3_pure_photonic (R0-R4) | Converged | the | Restored missing Option 1 into filing packet |
| Q-PHOT3D-FUSION-GOLDEN-1 | "... golden-ratio loops" | / (2026-12-17) | Type 3 Pure 3D All-Photonic (bundle Part VI; Q4K Part III) + All-vs-All | run_type3_pure_photonic (R2-R4) | Converged | the | None |
| Q-PHOT3D-SNSPD-PARITY-1 | "... syldrun is quantum ready... mandatory tamper protection" | / (2026-12-17) | Type 3 Pure 3D All-Photonic (bundle Part VI; Q4K Part III) + All-vs-All | run_type3_pure_photonic (R3-R4) | Converged | the | None |
| Q-ALL3-INTEROP-TIE-1 |  | (2026-12-18) | All 3 Quantum Types x Domes x Crater-Sea x Data Centers x HSYLCTL1 | Full 2-way matrix (n=3113) | Converged | the | Added cross-type interop & full-portfolio tie-ins |
| HSYLCTL1 | "Syldrun as a control layer... Now syldrun is quantum ready as well" | / | Standing control layer in all 3 quantum types | run_type1/2/3 (R3-R4) | Converged | the | Standing rule applied to all 3 types |

**Portfolio-wide rows:** All 450 numbered rows of INVENTIONS-MASTER.md (INV001-INV450) and all 3113 open catalog entries were tested two-way against every quantum knob (0 unmapped rows, 0 skipped open pairs).

**Part labels (corrected December 18, 2026):** In MYSTERIUM-BUNDLE-001, Part I is the 4 K solid-state hybrid, Part V is the 2D/3D open-middle trapped-ion type, and Part VI is the pure 3D all-photonic type. In MYSTERIUM-Q4K-001, Part I is the 4 K solid-state hybrid, Part II is the 2D/3D open-middle trapped-ion type, and Part III is the pure 3D all-photonic type. Earlier labels "Part IV" for trapped-ion and "Part V" for all-photonic did not match either packet and have been replaced.

**Traceability note:** step4/COMBINE-ALL3-QUANTUM-.json saves only the aggregate counts (catalog_items 3113, inventions_master_rows_checked 450, inventions_master_unmapped 0, directed_pairs_skipped 0) plus group summaries and top partners. The per-row records computed in memory by step4/run_step4_all3_quantum.py were not written to any file, so the statement above that all 450 inventions-master rows and all 3113 catalog entries were tested is supported only by those aggregate counts, not by saved item-level records.

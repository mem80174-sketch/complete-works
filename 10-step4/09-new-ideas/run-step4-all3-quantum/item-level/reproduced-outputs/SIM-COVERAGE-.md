# Sim Coverage Table - Step 4 All 3 Quantum Types 

| Group / Knob | Dedicated Sim Function | Cases Modeled | Rounds Run | Converged (Delta = 0.0%) | Gaps Found & Fixed |
|---|---|---|---|---|---|
| Type 1: Solid-State Hybrid (Q-R2-*) | run_type1_solid_hybrid | Worst / Middle / Best | R0 -> R4 (5 passes) | Yes (0.0000%) | Verified 0/1 & 2 parity gate + HSYLCTL1 + 4 K dome cascade |
| Type 2: 2D/3D Open-Middle Trapped-Ion (Q-ION-*) | run_type2_trapped_ion | Worst / Middle / Best | R0 -> R4 (5 passes) | Yes (0.0000%) | Restored full Option 3 physics (open-middle NA, polarization/shaking/distance, cryo-UHV heating, 0/1/2 parity) |
| Type 3: Pure 3D All-Photonic (Q-PHOT3D-*) | run_type3_pure_photonic | Worst / Middle / Best | R0 -> R4 (5 passes) | Yes (0.0000%) | Restored full Option 1 physics (zero vacuum, multiplexed fusion M=6, golden-ratio collision drop, cryo-SNSPD) |
| Cross-Type & Full Portfolio (Q-ALL3-INTEROP-TIE-1, HSYLCTL1, INV001-INV450) | Two-way hub-fair combine matrix | All 3113 items (9,687,656 directed pairs) | Full matrix | Complete | Zero unmapped inventions-master rows; zero skipped open pairs |

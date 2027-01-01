# LEAN PROOF REPORT — big run (PRIVATE; trade-secret-adjacent; no public push)

As of | America/Los_Angeles. 100% the project (sole inventor). Content only — no drawings, no claims; nothing filed, sent or paid.

Lean 4.36.0 core (public, Apache-2.0). All files kernel-checked, **0 `sorry`**, **91 theorems**. Files at big-run-/lean/ (mode 600).

## Proved
- **SyldrunSafety.lean** — Syldrun safety/switchoff/containment/control rules (20 theorems). See RESULTS §5.
- **CoreSoftware.lean** — CUDA-translator / key-mesh / shielded-volley software logic (14).
- **InventionRules.lean** — run rules, filing gate, tiers, geometry/ledgers, climber tether, hybrids, shield (38).
- **Certificates.lean** — 19 sim-claim certificates: 10 PASS, 9 REFUTED.

## Certificates (sim numbers checked against targets)
| Claim | Source sim | Value | Target | Result |
|---|---|---|---|---|
| #250 P tier (pads+hooks+gecko+fan) worst safety factor ≥ 2.0 | suction_hook_feet_ | 2.47 | ≥ 2.0 | PASS |
| #250 C tier (no fan) worst safety factor ≥ 2.0 | TIERS | 1.62 | ≥ 2.0 | REFUTED |
| held warp worst ≤ 10 µm bonding target | warp_hold_cleaner_ | 22.02 | ≤ 10.0 | REFUTED |
| held warp mid ≤ 10 µm | warp_hold_cleaner_ | 4.14 | ≤ 10.0 | PASS |
| held warp best ≤ 10 µm | warp_hold_cleaner_ | 0.73 | ≤ 10.0 | PASS |
| bare 16-high worst ≤ 95 °C | hbm_height_by_tier_ | 102.0 | ≤ 95.0 | REFUTED |
| P 32-high with the channels mid ≤ 95 °C | hbm_height_by_tier_ | 74.9 | ≤ 95.0 | PASS |
| shaped channels 24-high worst ≤ 95 °C | shape_cooling_room_ | 144.3 | ≤ 95.0 | REFUTED |
| shaped channels 24-high mid ≤ 95 °C | shape_cooling_room_ | 55.7 | ≤ 95.0 | PASS |
| nested shell every 16 dies worst ≤ 95 °C | nested_packing_ | 55.0 | ≤ 95.0 | PASS |
| cleaner alone, no channels, worst ≤ 95 °C | inline_cleaner_ | 157.0 | ≤ 95.0 | REFUTED |
| #216 debt/GDP worst does not rise (≤ 1.00) | debt_path_216 | 1.31 | ≤ 1.0 | REFUTED |
| #216 debt/GDP best does not rise (≤ 1.00) | debt_path_216 | 0.77 | ≤ 1.0 | PASS |
| prisms/eye techs shed ≥ 10% of stack heat (data center, mid) | prism_eye_heat_ | 0.0119 | ≥ 0.1 | REFUTED |
| SPLITBAY opening worst ≤ 32 s | split_drive_202_rev_ | 31.6 | ≤ 32.0 | PASS |
| hull cleaning: hybrid beats octopus alone (mid) | creature_hybrids_ | -0.002 | ≥ 0.001 | REFUTED |
| regolith dig: mole+tardigrade beats mole alone (mid) | creature_hybrids_ | 0.21 | ≥ 0.001 | PASS |
| pipe inspection: hybrid beats spider alone (worst) | creature_hybrids_ | 0.029 | ≥ 0.001 | PASS |
| demolition: hybrid beats beetle alone (worst) | creature_hybrids_ | -0.02 | ≥ 0.001 | REFUTED |

## Failed to compile
None (0).

## Refuted (Lean proved the claim FALSE — honest worst-case failures)
- #250 C tier (no fan) worst safety factor ≥ 2.0 (TIERS): value 1.62 misses target ≥ 2.0.
- held warp worst ≤ 10 µm bonding target (warp_hold_cleaner_): value 22.02 misses target ≤ 10.0.
- bare 16-high worst ≤ 95 °C (hbm_height_by_tier_): value 102.0 misses target ≤ 95.0.
- shaped channels 24-high worst ≤ 95 °C (shape_cooling_room_): value 144.3 misses target ≤ 95.0.
- cleaner alone, no channels, worst ≤ 95 °C (inline_cleaner_): value 157.0 misses target ≤ 95.0.
- #216 debt/GDP worst does not rise (≤ 1.00) (debt_path_216): value 1.31 misses target ≤ 1.0.
- prisms/eye techs shed ≥ 10% of stack heat (data center, mid) (prism_eye_heat_): value 0.0119 misses target ≥ 0.1.
- hull cleaning: hybrid beats octopus alone (mid) (creature_hybrids_): value -0.002 misses target ≥ 0.001.
- demolition: hybrid beats beetle alone (worst) (creature_hybrids_): value -0.02 misses target ≥ 0.001.

## Could not be expressed in Lean
- first-order physics magnitudes (heat W, delta-v, forces) — only their inequalities/arithmetic are checked
- market/cost numbers ($/kWh, $/AF, $/L)
- learning-curve and probabilistic sim outputs
- anything needing real measurement (needs real tests)

Lean checks logic and arithmetic/inequalities only — it is not a physics or market proof. Sims remain first-order pointers; real tests still needed where noted.


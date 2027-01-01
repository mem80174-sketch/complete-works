/-! Sim-claim certificates — big run . Lean checks each simmed number against its target:
    PASS ⇒ theorem `v ≥ t` / `v ≤ t`; FAIL ⇒ Lean proves the NEGATION (claim refuted).
    Checks the arithmetic of the sim outputs only; the sim physics itself is a first-order pointer.
    Signed values are shifted by +1000 (scaled) so Nat arithmetic applies. PRIVATE. -/
namespace Cert
/-- #250 P tier (pads+hooks+gecko+fan) worst safety factor ≥ 2.0 [suction_hook_feet_]: value 2.47 → PASS -/
theorem climberP_worst_SF : 247 ≥ 200 := by decide
/-- #250 C tier (no fan) worst safety factor ≥ 2.0 [TIERS ]: value 1.62 → FAIL (refuted) -/
theorem climberC_worst_SF : ¬ (162 ≥ 200) := by decide
/-- held warp worst ≤ 10 µm bonding target [warp_hold_cleaner_]: value 22.02 → FAIL (refuted) -/
theorem warp_worst : ¬ (2202 ≤ 1000) := by decide
/-- held warp mid ≤ 10 µm [warp_hold_cleaner_]: value 4.14 → PASS -/
theorem warp_mid : 414 ≤ 1000 := by decide
/-- held warp best ≤ 10 µm [warp_hold_cleaner_]: value 0.73 → PASS -/
theorem warp_best : 73 ≤ 1000 := by decide
/-- bare 16-high worst ≤ 95 °C [hbm_height_by_tier_]: value 102.0 → FAIL (refuted) -/
theorem hbm_bare_worst_C : ¬ (1020 ≤ 950) := by decide
/-- P 32-high with the channels mid ≤ 95 °C [hbm_height_by_tier_]: value 74.9 → PASS -/
theorem hbm_P_mid_C : 749 ≤ 950 := by decide
/-- shaped channels 24-high worst ≤ 95 °C [shape_cooling_room_]: value 144.3 → FAIL (refuted) -/
theorem shaped24_worst_C : ¬ (1443 ≤ 950) := by decide
/-- shaped channels 24-high mid ≤ 95 °C [shape_cooling_room_]: value 55.7 → PASS -/
theorem shaped24_mid_C : 557 ≤ 950 := by decide
/-- nested shell every 16 dies worst ≤ 95 °C [nested_packing_]: value 55.0 → PASS -/
theorem nested16_worst_C : 550 ≤ 950 := by decide
/-- cleaner alone, no channels, worst ≤ 95 °C [inline_cleaner_]: value 157.0 → FAIL (refuted) -/
theorem cleaner_nochan_worst_C : ¬ (1570 ≤ 950) := by decide
/-- #216 debt/GDP worst does not rise (≤ 1.00) [debt_path_216]: value 1.31 → FAIL (refuted) -/
theorem debt216_worst : ¬ (131 ≤ 100) := by decide
/-- #216 debt/GDP best does not rise (≤ 1.00) [debt_path_216]: value 0.77 → PASS -/
theorem debt216_best : 77 ≤ 100 := by decide
/-- prisms/eye techs shed ≥ 10% of stack heat (data center, mid) [prism_eye_heat_]: value 0.0119 → FAIL (refuted) -/
theorem prism_mid_share : ¬ (119 ≥ 1000) := by decide
/-- SPLITBAY opening worst ≤ 32 s [split_drive_202_rev_]: value 31.6 → PASS -/
theorem split_worst_s : 316 ≤ 320 := by decide
/-- hull cleaning: hybrid beats octopus alone (mid) [creature_hybrids_]: value -0.002 → FAIL (refuted) -/
theorem hyb_hull_mid_gain : ¬ (998 ≥ 1001) := by decide
/-- regolith dig: mole+tardigrade beats mole alone (mid) [creature_hybrids_]: value 0.21 → PASS -/
theorem hyb_regolith_mid_gain : 210 ≥ 1 := by decide
/-- pipe inspection: hybrid beats spider alone (worst) [creature_hybrids_]: value 0.029 → PASS -/
theorem hyb_pipe_worst_gain : 29 ≥ 1 := by decide
/-- demolition: hybrid beats beetle alone (worst) [creature_hybrids_]: value -0.02 → FAIL (refuted) -/
theorem hyb_demo_worst_gain : ¬ (980 ≥ 1001) := by decide
end Cert

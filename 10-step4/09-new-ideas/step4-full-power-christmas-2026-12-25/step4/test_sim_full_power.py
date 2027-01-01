#!/usr/bin/env python3
"""Unit tests for sim_full_power_xmas.py verifying mass, sodium, chlorine,
energy, thermal self-heating, round-trip honesty, and no over-unity."""
import os, sys, json, unittest
sys.path.insert(0, os.path.dirname(__file__))
import sim_full_power_xmas as S

class TestFullPowerXmasSim(unittest.TestCase):
    def test_01_sodium_mass_conservation(self):
        for tier in ("Tier_C", "Tier_M", "Tier_P"):
            for case in ("worst", "middle", "best"):
                r = S.run_tier(tier, case)
                self.assertTrue(r["mass_balance_check"]["sodium_closure_ok"], f"Na balance failed {tier} {case}")

    def test_02_chloralkali_cl2_stoichiometry(self):
        r = S.run_tier("Tier_M", "middle")
        nacl = r["feedstocks_t_yr"]["nacl_salt"]
        cl2 = r["outputs_t_yr"]["cl2_coproduct_for_als"]
        self.assertGreater(cl2, 50_000.0)
        self.assertLess(cl2, nacl)

    def test_03_monotonic_worst_middle_best_full_ebitda(self):
        for tier in ("Tier_C", "Tier_M", "Tier_P"):
            w = S.run_tier(tier, "worst")["margins_m_yr"]["ebitda_full_with_ag_and_siox"]
            m = S.run_tier(tier, "middle")["margins_m_yr"]["ebitda_full_with_ag_and_siox"]
            b = S.run_tier(tier, "best")["margins_m_yr"]["ebitda_full_with_ag_and_siox"]
            self.assertLess(w, m)
            self.assertLess(m, b)

    def test_04_tier_m_exceeds_tier_c_full_ebitda(self):
        for case in ("worst", "middle", "best"):
            ec = S.run_tier("Tier_C", case)["margins_m_yr"]["ebitda_full_with_ag_and_siox"]
            em = S.run_tier("Tier_M", case)["margins_m_yr"]["ebitda_full_with_ag_and_siox"]
            self.assertGreater(em, ec, f"Tier M should beat Tier C when aerogel+SiOx counted ({case})")

    def test_05_net_profit_always_below_ebitda(self):
        for tier in ("Tier_C", "Tier_M", "Tier_P"):
            for case in ("worst", "middle", "best"):
                m = S.run_tier(tier, case)["margins_m_yr"]
                self.assertLess(m["net_profit_full_with_ag_and_siox"], m["ebitda_full_with_ag_and_siox"])
                self.assertLess(m["net_profit_floor_ex_ag_ex_siox"], m["ebitda_floor_ex_ag_ex_siox"])

    def test_06_sofc_waste_heat_strictly_bounded(self):
        c = S.super_battery_cascade()
        for case, d in c.items():
            s3 = d["stage3_sofc"]
            self.assertAlmostEqual(s3["rated_kw"] + s3["waste_heat_total_kw"], s3["fuel_input_kw"], places=1)
            self.assertLess(s3["waste_heat_recoverable_kw"], s3["waste_heat_total_kw"])

    def test_07_aerogel_jacket_self_heating_margin(self):
        c = S.super_battery_cascade()
        for case, d in c.items():
            s1 = d["stage1_als"]
            self.assertGreater(s1["thermal_self_heating_margin_x"], 25.0)
            self.assertTrue(s1["idle_self_heating_ok"])
            self.assertLess(s1["outer_jacket_surface_c"], 45.0)

    def test_08_alair_honest_round_trip_efficiency(self):
        c = S.super_battery_cascade()
        for case, d in c.items():
            rt = d["stage2_alair"]["honest_round_trip_eff_pct"]
            self.assertGreater(rt, 10.0)
            self.assertLess(rt, 35.0, "Al-Air Hall-Heroult RT eff must stay honestly below 35%")
            self.assertTrue(d["combined_3_1_2_system"]["over_unity_check_ok"])

    def test_09_h2_recapture_strictly_bounded(self):
        c = S.super_battery_cascade()
        for case, d in c.items():
            self.assertLess(d["stage2_alair"]["h2_recaptured_via_sofc_kwh"], 30.0)
            self.assertGreater(d["stage2_alair"]["h2_recaptured_via_sofc_kwh"], 2.0)

    def test_10_system_energy_density_beats_ev_pack(self):
        c = S.super_battery_cascade()
        for case, d in c.items():
            self.assertGreater(d["combined_3_1_2_system"]["effective_system_wh_kg"], 600.0)
            self.assertGreater(d["combined_3_1_2_system"]["vs_200wh_kg_ev_pack_mult"], 3.0)

    def test_11_hex_lock_beats_spline_and_unsprung_saved(self):
        hub, uns = S.mechanical_hex_vs_spline()
        for case in ("worst", "middle", "best"):
            self.assertLess(hub[case]["hex_filleted_nominal_mm"], hub[case]["spline_nominal_mm"])
            self.assertGreater(hub[case]["fillet_stress_reduction_x"], 2.0)
            self.assertGreaterEqual(uns[case]["saved_kg_4wheels"], 80.0)

    def test_12_needs_measurement_flags_preserved(self):
        c = S.super_battery_cascade()
        self.assertEqual(c["middle"]["stage1_als"]["als_cycle_life_cycles"], "needs_measurement")
        self.assertEqual(c["middle"]["stage2_alair"]["depot_swap_time_s"], "needs_measurement")


class TestV2Fixes(unittest.TestCase):
    TIERS = ("Tier_C", "Tier_M", "Tier_P")
    CASES = ("worst", "middle", "best")
    MODES = ((False, True), (True, True), (False, False), (True, False))

    def test_13_h2_heat_offset_conservation(self):
        for tier in self.TIERS:
            for case in self.CASES:
                x = S.run_tier_v2(tier, case, False, True)
                h = x["h2"]
                base = S.run_tier(tier, case)
                self.assertTrue(h["offset_within_bill"])
                self.assertTrue(h["h2_balance_ok"])
                self.assertLessEqual(h["heat_offset_m"], base["opex_m_yr"]["drying_calcining_heat"] + 1e-9)
                self.assertAlmostEqual(h["useful_gj"], h["h2_t"] * 120.0 * 0.85, places=0)
                # chlor-alkali H2 stoichiometry: H2 / Cl2 = 2.016 / 70.90
                self.assertAlmostEqual(h["h2_t"] / x["cl2"]["cl2_t"], 2.016 / 70.90, places=3)

    def test_14_h2_stoichiometric_tonnage_matches_brief(self):
        self.assertAlmostEqual(S.run_tier("Tier_C", "worst")["outputs_t_yr"]["h2_ca_coproduct"], 4308.0, delta=1.0)
        self.assertAlmostEqual(S.run_tier("Tier_P", "worst")["outputs_t_yr"]["h2_ca_coproduct"], 2531.0, delta=1.0)
        self.assertAlmostEqual(S.run_tier("Tier_C", "worst")["outputs_t_yr"]["cl2_coproduct_for_als"], 151518.0, delta=2.0)
        self.assertAlmostEqual(S.run_tier("Tier_P", "worst")["outputs_t_yr"]["cl2_coproduct_for_als"], 89017.0, delta=2.0)

    def test_15_colocation_savings(self):
        # worst: slag $25/t -> $5/t (80% cut); Tier C acid 70% replaced
        x = S.run_tier_v2("Tier_C", "worst", True, False)
        b = S.run_tier("Tier_C", "worst")
        self.assertAlmostEqual(x["colocation"]["slag_saving_m"], b["opex_m_yr"]["slag_handling"] * 0.80, places=1)
        self.assertAlmostEqual(x["colocation"]["acid_saving_m"], b["opex_m_yr"]["purchased_h2so4"] * 0.70, places=1)
        m = S.run_tier_v2("Tier_C", "middle", True, False)
        bm = S.run_tier("Tier_C", "middle")
        self.assertAlmostEqual(m["colocation"]["slag_saving_m"], bm["opex_m_yr"]["slag_handling"] * 0.80, places=1)
        self.assertAlmostEqual(m["colocation"]["acid_saving_m"], bm["opex_m_yr"]["purchased_h2so4"] * 0.80, places=1)
        # Tier M / P buy no H2SO4 (BMED regenerates it), so no acid saving
        for tier in ("Tier_M", "Tier_P"):
            for case in self.CASES:
                self.assertEqual(S.run_tier_v2(tier, case, True, False)["colocation"]["acid_saving_m"], 0.0)
        # standalone never gets co-location savings; co-located never worse
        for tier in self.TIERS:
            for case in self.CASES:
                st = S.run_tier_v2(tier, case, False, True)
                co = S.run_tier_v2(tier, case, True, True)
                self.assertEqual(st["colocation"]["slag_saving_m"], 0.0)
                self.assertGreaterEqual(co["colocation"]["slag_saving_m"], 0.0)
                self.assertGreaterEqual(co["margins_m_yr"]["net_full_with_ag_and_siox"], st["margins_m_yr"]["net_full_with_ag_and_siox"])

    def test_16_tier_p_ethylene_removed(self):
        trims = dict(worst=35.0, middle=25.0, best=20.0)
        for case in self.CASES:
            b = S.run_tier("Tier_P", case)
            x = S.run_tier_v2("Tier_P", case, False, False)
            e = x["ethylene_removed"]
            self.assertTrue(e["removed"])
            self.assertEqual(e["capex_trim_m"], trims[case])
            self.assertAlmostEqual(x["capex_m"]["total_full"], b["capex_m"]["total_full"] - trims[case], places=2)
            self.assertGreater(e["ethanol_feed_saved_m"], e["revenue_removed_m"])
            self.assertGreater(x["margins_m_yr"]["net_full_with_ag_and_siox"], b["margins_m_yr"]["net_profit_full_with_ag_and_siox"])
        for tier in ("Tier_C", "Tier_M"):
            self.assertFalse(S.run_tier_v2(tier, "middle", False, False)["ethylene_removed"]["removed"])

    def test_17_v2_baseline_reproduces_v1(self):
        for tier in self.TIERS:
            for case in self.CASES:
                b = S.run_tier(tier, case)["margins_m_yr"]
                x = S.run_tier_v2(tier, case, False, False)["margins_m_yr"]
                if tier != "Tier_P":
                    self.assertAlmostEqual(x["net_full_with_ag_and_siox"], b["net_profit_full_with_ag_and_siox"], places=2)
                    self.assertAlmostEqual(x["net_floor_ex_ag_ex_siox"], b["net_profit_floor_ex_ag_ex_siox"], places=2)

    def test_18_credits_never_reduce_and_net_below_ebitda(self):
        for tier in self.TIERS:
            for case in self.CASES:
                for co in (False, True):
                    nc = S.run_tier_v2(tier, case, co, False)["margins_m_yr"]
                    wc = S.run_tier_v2(tier, case, co, True)["margins_m_yr"]
                    self.assertGreaterEqual(wc["net_full_with_ag_and_siox"], nc["net_full_with_ag_and_siox"])
                    self.assertLess(wc["net_full_with_ag_and_siox"], wc["ebitda_full_with_ag_and_siox"])
                    self.assertLess(wc["net_floor_ex_ag_ex_siox"], wc["ebitda_floor_ex_ag_ex_siox"])
            for co, cr in self.MODES:
                vals = [S.run_tier_v2(tier, c, co, cr)["margins_m_yr"]["net_full_with_ag_and_siox"] for c in self.CASES]
                self.assertLess(vals[0], vals[1]); self.assertLess(vals[1], vals[2])


class TestV3NewItems(unittest.TestCase):
    CASES = ("worst", "middle", "best")

    def test_19_basalt_rebar_specific_strength(self):
        b = S.basalt_hex_rebar()
        for c in self.CASES:
            x = b[c]
            self.assertGreater(x["specific_strength_ratio"], 8.0)
            self.assertGreater(x["tensile_strength_ratio_vs_steel_yield"], 2.0)
            self.assertLess(x["tensile_strength_ratio_vs_steel_yield"], 3.0)
            self.assertLess(x["weight_ratio_vs_steel_equal_strength"], 0.30)
            self.assertLess(x["mass_ratio_equal_tensile_capacity"], 0.12)
            self.assertAlmostEqual(x["mass_ratio_equal_tensile_capacity"],
                                   (x["steel_yield_mpa"] / x["basalt_tensile_mpa"]) * x["basalt_density_g_cm3"] / x["steel_density_g_cm3"], places=3)

    def test_20_basalt_stiffness_caveat(self):
        b = S.basalt_hex_rebar()
        for c in self.CASES:
            x = b[c]
            self.assertLess(x["stiffness_ratio_equal_area"], 0.30)
            self.assertGreater(x["deflection_ratio_equal_tensile_capacity"], 5.0)
            self.assertEqual(x["deflection_and_code_acceptance"], "needs_measurement")
            self.assertEqual(x["braid_translation_efficiency"], "needs_measurement")

    def test_21_furnace_453_basalt_melt(self):
        f = S.furnace_453_basalt_melt()
        for c in self.CASES:
            x = f[c]
            self.assertGreaterEqual(x["electric_energy_mwh_per_t"], 1.2)
            self.assertLessEqual(x["electric_energy_mwh_per_t"], 1.8)
            self.assertTrue(x["furnace_above_liquidus"])
            self.assertTrue(x["furnace_covers_drawing_range"])
            self.assertLess(x["sensible_heat_to_1450c_mwh_per_t"], x["electric_energy_mwh_per_t"])
            self.assertEqual(x["fiber_quality_viscosity"], "needs_measurement")
        self.assertGreater(f["worst"]["melt_electricity_cost_usd_per_t"], f["best"]["melt_electricity_cost_usd_per_t"])
        self.assertLessEqual(f["thermal_ranges_c"]["hybrid_bond_low_temp"][1], 250.0)

    def test_22_cushion_wall_areal_density(self):
        p = S.cushion_wall_panel()
        for c in self.CASES:
            x = p[c]
            self.assertLess(x["hybrid_areal_density_kg_m2"], x["reference_areal_density_kg_m2"])
            self.assertGreater(x["areal_density_saving_pct"], 40.0)
            self.assertAlmostEqual(x["hybrid_areal_density_kg_m2"],
                                   x["steel_skin_mm"] * 7.85 + x["basalt_backing_mm"] * 2.05 + x["adhesive_kg_m2"], places=1)
            self.assertEqual(x["crash_sled_intrusion"], "needs_measurement")
            self.assertEqual(x["adhesive_peel_strength"], "needs_measurement")
        self.assertLess(p["worst"]["areal_density_saving_pct"], p["best"]["areal_density_saving_pct"])

    def test_23_vertical_integration_routes(self):
        v = S.vertical_integration_feedstocks()
        self.assertEqual(v["route_count"], 5)
        names = " ".join(r["feedstock"] for r in v["routes"]).lower()
        for k in ("waste glass", "lignin", "petcoke", "soybean", "phosphoric"):
            self.assertIn(k, names)
        for r in v["routes"]:
            self.assertEqual(r["status"], "needs_measurement")


class TestV4RebarUpgrades(unittest.TestCase):
    CASES = ("worst", "middle", "best")

    def test_24_hybrid_rule_of_mixtures(self):
        h = S.steel_basalt_hybrid_rebar()
        for c, fs in zip(self.CASES, (0.30, 0.40, 0.50)):
            x = h[c]
            self.assertAlmostEqual(x["E_eff_gpa"], fs * 200.0 + (1 - fs) * 50.0, places=2)
            self.assertAlmostEqual(x["stretch_ratio_vs_steel_equal_area"], 200.0 / x["E_eff_gpa"], places=3)
            self.assertAlmostEqual(x["ultimate_tensile_capacity_mpa"], fs * 420.0 + (1 - fs) * 1100.0, places=1)
            self.assertLess(x["stretch_ratio_vs_steel_equal_ultimate_capacity"], 10.48)
            self.assertGreater(x["mass_saving_equal_ultimate_capacity_pct"], 50.0)
        self.assertLess(h["worst"]["E_eff_gpa"], h["middle"]["E_eff_gpa"])
        self.assertLess(h["middle"]["E_eff_gpa"], h["best"]["E_eff_gpa"])

    def test_25_pretension_offset_bounded(self):
        p = S.pretensioned_basalt_rebar()
        for c, fr in zip(self.CASES, (0.25, 0.30, 0.35)):
            x = p[c]
            self.assertAlmostEqual(x["pretension_stress_mpa"], fr * 1100.0, places=1)
            self.assertAlmostEqual(x["pretension_strain_pct"], fr * 1100.0 / 500.0, places=3)
            self.assertLessEqual(x["service_strain_offset_pct"], 100.0)
            self.assertEqual(x["long_term_creep_relaxation"], "needs_measurement")
            self.assertEqual(x["bond_transfer_length"], "needs_measurement")
        self.assertLess(p["worst"]["service_strain_offset_pct"], p["best"]["service_strain_offset_pct"])


class TestV5MobilityStack(unittest.TestCase):
    CASES = ("worst", "middle", "best")

    def test_26_wheel_well_braking_recapture_below_100pct(self):
        w = S.wheel_well_subsystem()
        for c in self.CASES:
            x = w[c]
            self.assertLess(x["recapture_fraction_of_braking_energy"], 1.0)
            self.assertTrue(x["recapture_strictly_below_100pct"])
            self.assertLessEqual(x["delivered_via_264_cable_kj"], x["braking_energy_kj"])
            self.assertLessEqual(x["braking_energy_kj"], x["kinetic_energy_kj"])
            self.assertAlmostEqual(x["regen_to_battery_kj"] + x["brake_heat_remaining_kj"], x["braking_energy_kj"], delta=0.2)
            self.assertLessEqual(x["cruise_net_recapture_fraction"], 0.0)
            self.assertEqual(x["foam_272_expansion_and_fire_rating"], "needs_measurement")

    def test_27_ball_socket_latch_capacity_and_platform_split(self):
        b = S.ball_socket_drive_joint()
        for c in self.CASES:
            x = b[c]
            self.assertGreater(x["latch_torque_capacity_nm"], 0.0)
            self.assertLessEqual(x["articulation_envelope_deg"], x["conventional_cv_typical_max_deg"])
            self.assertEqual(x["magnetic_direct_drive_gain"], "needs_measurement")
        self.assertLess(b["worst"]["latch_torque_capacity_nm"], b["best"]["latch_torque_capacity_nm"])
        split = b["platform_traction_split"]
        self.assertEqual(len(split), 3)
        self.assertIn("silica-nanoclay tires", split[0]["traction"])
        self.assertIn("spherical ball wheels", split[1]["traction"])
        self.assertIn("tracks", split[2]["traction"])

    def test_28_base_bleed_drag_bound(self):
        d = S.base_bleed_rear_wake()
        for c in self.CASES:
            x = d[c]
            self.assertAlmostEqual(x["gross_total_drag_cut_pct"], 100.0 * x["base_drag_share_of_total_drag"] * x["fraction_of_base_drag_removed"], places=2)
            self.assertLess(x["net_total_drag_cut_pct"], x["gross_total_drag_cut_pct"])
            self.assertGreater(x["net_total_drag_cut_pct"], 0.0)
            self.assertLessEqual(x["net_total_drag_cut_pct"], 3.5)
            self.assertTrue(x["within_1_to_3pct_bound"])
            self.assertEqual(x["exact_cfd"], "needs_measurement")
        self.assertLess(d["worst"]["net_total_drag_cut_pct"], d["middle"]["net_total_drag_cut_pct"])
        self.assertLess(d["middle"]["net_total_drag_cut_pct"], d["best"]["net_total_drag_cut_pct"])


class TestV6HexformerGrid(unittest.TestCase):
    CASES = ("worst", "middle", "best")

    def test_29_hexformer_lead_time_cost_and_n_minus_1(self):
        h = S.hexformer_modular_transformer()
        for c in self.CASES:
            x = h[c]
            self.assertGreaterEqual(x["new_custom_lead_time_months"], 24.0)
            self.assertLessEqual(x["new_custom_lead_time_months"], 48.0)
            self.assertGreaterEqual(x["rolling_spare_swap_days"], 2.0)
            self.assertLessEqual(x["rolling_spare_swap_days"], 5.0)
            self.assertGreaterEqual(x["regional_reman_days"], 28.0)
            self.assertLessEqual(x["regional_reman_days"], 56.0)
            self.assertLess(x["rolling_spare_swap_days"], x["regional_reman_days"])
            self.assertLess(x["regional_reman_days"], x["new_custom_lead_time_days"])
            self.assertGreaterEqual(x["unit_cost_saving_pct"], 30.0)
            self.assertLessEqual(x["unit_cost_saving_pct"], 50.0)
            self.assertGreater(x["total_loss_reduction_from_nonmagnetic_shell_pct"], 0.0)
            self.assertLess(x["total_loss_reduction_from_nonmagnetic_shell_pct"], 100.0 * x["stray_tank_loss_share_of_total_loss"] + 1e-9)
            self.assertAlmostEqual(x["n_minus_1_capacity_6_pods_pct"], 83.3, places=1)
            self.assertAlmostEqual(x["n_minus_1_capacity_9_pods_pct"], 88.9, places=1)
        self.assertLess(h["worst"]["unit_cost_saving_pct"], h["best"]["unit_cost_saving_pct"])

    def test_30_dc_rod_feed_door_and_beamed_loss(self):
        d = S.dc_rod_spine_feed_door()
        for c in self.CASES:
            x = d[c]
            self.assertEqual(x["pods_online_after_one_blind_mate_swap"], x["pod_count"] - 1)
            self.assertGreater(x["open_air_beamed_power_loss_fraction"], x["underground_wired_feed_loss_fraction"])
            self.assertGreaterEqual(x["open_air_beamed_power_loss_fraction"], 0.40)
            self.assertLessEqual(x["open_air_beamed_power_loss_fraction"], 0.65)
            self.assertIn("emergency", x["beamed_power_role"])

    def test_31_dual_wall_dielectric_safety(self):
        w = S.dual_wall_hex_jacket()
        for c in self.CASES:
            x = w[c]
            self.assertTrue(x["salt_isolated_from_live_windings"])
            self.assertLess(x["inner_dielectric_conductivity_s_m"], 1e-9)
            self.assertGreater(x["conductivity_ratio_salt_to_ester"], 1e9)
            self.assertGreater(x["heat_flux_across_wall_kw_m2"], 0.0)
            self.assertGreaterEqual(x["system_voltage_kv"], 69.0)
            self.assertLessEqual(x["system_voltage_kv"], 500.0)
            self.assertEqual(x["wall_dielectric_strength_and_leak_integrity"], "needs_measurement")

    def test_32_surge_recapture_below_100pct(self):
        g = S.surge_overvoltage_recapture()
        for c in self.CASES:
            x = g[c]
            self.assertLess(x["recapture_fraction_of_swell_energy"], 1.0)
            self.assertTrue(x["recapture_strictly_below_100pct"])
            self.assertAlmostEqual(x["recapture_fraction_of_swell_energy"], x["swell_energy_diverted_fraction"] * x["sic_bridge_efficiency"] * x["buffer_store_efficiency"], places=4)
            self.assertEqual(x["lightning_microsecond_energy_stored_fraction"], 0.0)
        self.assertLess(g["worst"]["recapture_fraction_of_swell_energy"], g["best"]["recapture_fraction_of_swell_energy"])

if __name__ == "__main__":
    unittest.main(verbosity=2)

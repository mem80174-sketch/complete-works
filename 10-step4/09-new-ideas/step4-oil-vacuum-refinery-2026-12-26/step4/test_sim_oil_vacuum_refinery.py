#!/usr/bin/env python3
"""Unit test suite verifying physics conservation, thermodynamics, no over-unity,
and zero Syldrun leakage for sim_oil_vacuum_refinery.py."""
import os, sys, json, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sim_oil_vacuum_refinery as S

class TestOilVacuumRefineryPhysics(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.res = S.run_all()
        cls.sims = cls.res["sims"]

    def test_01_mass_balance_and_staged_vacuum_beats_single_vacuum(self):
        s1 = self.sims["sim_01"]
        self.assertGreater(s1["mass_flow_kg_s"], 200.0)
        for c in ("worst", "middle", "best"):
            d = s1["cases"][c]
            self.assertGreater(d["coking_safety_margin_c"], 35.0)
            self.assertLess(d["staged_vac_pump_mw"], d["single_vac_pump_and_chill_mw"])
            self.assertGreater(d["vapor_vol_reduction_x"], 1.3)
            self.assertTrue(d["ambient_naphtha_condensation_ok"])
            self.assertLess(d["staged_furnace_mw"], d["baseline_furnace_mw"])

    def test_02_reversed_naphtha_reflux_bounded_by_second_law(self):
        s2 = self.sims["sim_02"]["cases"]
        self.assertLess(s2["worst"]["thermal_duty_saved_mw"], s2["middle"]["thermal_duty_saved_mw"])
        self.assertLess(s2["middle"]["thermal_duty_saved_mw"], s2["best"]["thermal_duty_saved_mw"])
        for c in ("worst", "middle", "best"):
            self.assertTrue(s2[c]["second_law_compliant"])
            self.assertGreater(s2[c]["reversed_staged_loop_mw"], 0.0)

    def test_03_tapered_cup_and_heating_rods_stay_below_coke_onset(self):
        s3 = self.sims["sim_03"]["cases"]
        for c in ("worst", "middle", "best"):
            self.assertTrue(s3[c]["below_coke_onset_380c"])
            self.assertGreater(s3[c]["coking_reduction_pct"], 60.0)
            self.assertGreaterEqual(s3[c]["steam_velocity_boost_x"], 2.5)

    def test_04_sealed_fcc_twin_tray_beats_single_tray_availability(self):
        s4 = self.sims["sim_04"]["cases"]
        for c in ("worst", "middle", "best"):
            self.assertTrue(s4[c]["zero_open_air_vapor_exposure"])
            self.assertGreater(s4[c]["twin_lock_chamber_availability_pct"], s4[c]["single_tray_availability_pct"])

    def test_05_fcc_heat_loop_strictly_obeys_first_and_second_law(self):
        s5 = self.sims["sim_05"]["cases"]
        for c in ("worst", "middle", "best"):
            d = s5[c]
            self.assertLess(d["orc_efficiency_pct"], d["carnot_ceiling_pct"])
            self.assertLessEqual(d["oven_thermal_supplied_mw"] + d["surplus_thermal_to_orc_mw"], d["fcc_thermal_available_mw"] + 1e-6)
            self.assertLess(d["orc_electric_mw"], d["surplus_thermal_to_orc_mw"])

    def test_06_zero_vs_few_moving_parts_tradeoff_consistent(self):
        s6 = self.sims["sim_06"]["cases"]
        for c in ("worst", "middle", "best"):
            self.assertGreater(s6[c]["zero_moving_parts_uptime_pct"], s6[c]["few_moving_parts_uptime_pct"])
            self.assertGreater(s6[c]["few_moving_parts_net_power_mw"], s6[c]["zero_moving_parts_net_power_mw"])

    def test_07_domestic_nanofilter_beats_russian_pnbi_and_zero_o2_mixing(self):
        s7 = self.sims["sim_07"]
        pnbi = next(x for x in s7["candidates"] if x["name"] == "Russian_PNBI_Baseline")
        win = next(x for x in s7["candidates"] if x["name"] == s7["winner"])
        self.assertTrue(win["domestic_us"])
        self.assertGreater(win["max_temp_c"], pnbi["max_temp_c"])
        self.assertLess(win["alkali_loss_pct"], 5.0)
        self.assertLess(win["acid_loss_pct"], 5.0)
        for c in ("worst", "middle", "best"):
            self.assertEqual(s7["cases"][c]["indirect_flue_gas_o2_oil_mixing_pct"], 0.0)

    def test_08_shape_footprint_and_parallel_skid_savings(self):
        s8 = self.sims["sim_08"]
        self.assertEqual(s8["winner"], "Design_Sawtooth_Horizontal_over_Tapered_Cup_Base")
        for c in ("worst", "middle", "best"):
            self.assertGreater(s8["cases"][c]["downtime_days_avoided"], 30)
            self.assertGreater(s8["cases"][c]["height_reduction_pct"], 80.0)

    def test_09_tiers_cmp_have_multiple_options_and_zero_syldrun_credit(self):
        s9 = self.sims["sim_09"]
        self.assertFalse(self.res["syldrun_in_commercial_models"])
        self.assertEqual(s9["syldrun_credit_usd"], 0.0)
        for tname, tdata in s9["tiers"].items():
            self.assertGreaterEqual(len(tdata["options"]), 2, f"{tname} must have multiple options")
            for opt in tdata["options"]:
                self.assertGreater(opt["payback_yr"]["worst"], opt["payback_yr"]["middle"])
                self.assertGreater(opt["payback_yr"]["middle"], opt["payback_yr"]["best"])
                self.assertGreater(opt["payback_yr"]["best"], 0.5)

    def test_10_combine_json_zero_skipped_and_hub_fair(self):
        cpath = os.path.join(S.RUN, "step4", "COMBINE-RESULTS.json")
        self.assertTrue(os.path.exists(cpath))
        with open(cpath, encoding="utf-8") as cf:
            cdata = json.load(cf)
        self.assertEqual(cdata["skipped_for_volume_or_budget"], 0)
        self.assertLess(cdata["top10_concentration_hub_fair"], cdata["top10_concentration_old"])
        self.assertLess(cdata["max_single_hub_share_hub_fair"], 0.40)


    def test_11_electrostatic_purification_spark_free_and_induction_trim(self):
        s10 = self.sims["sim_10"]
        self.assertEqual(s10["source_id"], "")
        for c in ("worst", "middle", "best"):
            d = s10["cases"][c]
            self.assertTrue(d["spark_free_class1_div1"])
            self.assertLess(d["breakdown_safety_ratio"], 0.30)
            self.assertTrue(d["works_without_main_electric_furnace"])
            self.assertGreater(d["polar_sn_asphaltene_knockdown_pct"], 20.0)
            self.assertGreater(d["water_and_catalyst_mist_capture_pct"], 65.0)
            self.assertLess(d["electrostatic_parasitic_mw"], 1.0)


    def test_12_v2_hybrid_naphtha_piping_beats_layout_a_and_avoids_layout_b_penalty(self):
        s11 = self.sims["sim_11"]
        self.assertEqual(s11["winner"], "C_Hybrid_Metered_R_Diag")
        for c in ("worst", "middle", "best"):
            A = s11["cases"][c]["A_Direct_BYOR"]
            B = s11["cases"][c]["B_Full_R_First_Diag"]
            C = s11["cases"][c]["C_Hybrid_Metered_R_Diag"]
            self.assertGreater(B["vac_pump_mw"], 3.5 * A["vac_pump_mw"])
            self.assertLess(C["vac_pump_mw"], 4.5)
            self.assertLess(C["startup_to_steady_min"], A["startup_to_steady_min"])
            self.assertGreater(C["sour_water_reduction_pct"], A["sour_water_reduction_pct"])
            self.assertGreater(C["added_ebitda_musd_yr"], 0.0)
            self.assertTrue(C["sealed_bulkhead_y_o"])

    def test_13_frontend_brine_prestripper_conservation_and_honest_metal_split(self):
        s12 = self.sims["sim_12"]
        self.assertEqual(s12["source_id"], "")
        for c in ("worst", "middle", "best"):
            d = s12["cases"][c]
            self.assertGreaterEqual(d["wash_water_recycle_pct"], 95.0)
            self.assertGreaterEqual(d["salt_chloride_sediment_strip_pct"], 99.0)
            self.assertTrue(d["hcl_overhead_corrosion_eliminated"])
            self.assertAlmostEqual(d["front_door_accessible_v_ni_pct"] + d["back_door_porphyrin_v_ni_la_ce_pct"], 100.0, places=6)
            self.assertGreaterEqual(d["front_door_accessible_v_ni_pct"], 15.0)
            self.assertLessEqual(d["front_door_accessible_v_ni_pct"], 35.0)
            self.assertGreater(d["total_base_ebitda_add_musd_yr"], 0.0)
        # Worst case Li upside must be 0.0 (conservative when brine has no Li)
        self.assertEqual(s12["cases"]["worst"]["optional_oilfield_li_upside_musd_yr"], 0.0)

    def test_14_modular_needle_coke_stop_point_p1a_p1b_p2_ordering(self):
        opts = {o["id"]: o for o in self.sims["sim_09"]["tiers"]["Tier_P_Zero_Waste_Refinery_and_Byproducts_Hub_150k_bpd"]["options"]}
        self.assertIn("P1a", opts)
        self.assertIn("P1b", opts)
        self.assertIn("P2", opts)
        for c in ("worst", "middle", "best"):
            self.assertLess(opts["P1a"]["capex_wmb_musd"][c], opts["P1b"]["capex_wmb_musd"][c])
            self.assertLess(opts["P1b"]["capex_wmb_musd"][c], opts["P2"]["capex_wmb_musd"][c])
            self.assertLess(opts["P1a"]["ebitda_wmb_musd_yr"][c], opts["P1b"]["ebitda_wmb_musd_yr"][c])
            self.assertLess(opts["P1b"]["ebitda_wmb_musd_yr"][c], opts["P2"]["ebitda_wmb_musd_yr"][c])

    def test_15_v2_combine_includes_all_16_dec26_anchors(self):
        cpath = os.path.join(S.RUN, "step4", "COMBINE-RESULTS.json")
        with open(cpath, encoding="utf-8") as cf:
            cdata = json.load(cf)
        self.assertGreaterEqual(len(cdata["new_oil_anchors"]), 16)
        for k in ("HOILNCOK26", "HOILDIAG26", "HOILBRIN26", "HOILELEC26"):
            self.assertIn(k, cdata["new_oil_anchors"])


    def test_16_sloped_tooth_floors_volume_and_optimal_angle(self):
        s13 = self.sims["sim_13"]
        self.assertEqual(s13["knob"], "HOILSLOPE26")
        self.assertEqual(s13["inventor"], "the project")
        self.assertTrue(s13["volume_preserved"])
        self.assertEqual(set(s13["angle_study"]), {"3.0", "5.5", "8.0"})
        for a in s13["angle_study"].values():
            self.assertEqual(a["volume_ratio_vs_flat"], 1.0)
            self.assertGreater(a["drainage_time_reduction_pct"], 0.0)
            self.assertGreater(a["dead_puddle_reduction_pct"], 0.0)
        self.assertEqual(s13["optimal_slope_deg"], 5.5)
        self.assertGreater(s13["angle_study"]["5.5"]["angle_balance_score"], s13["angle_study"]["3.0"]["angle_balance_score"])
        self.assertGreater(s13["angle_study"]["5.5"]["angle_balance_score"], s13["angle_study"]["8.0"]["angle_balance_score"])

    def test_17_slope_direction_crude_entry_and_furnace_energy_conservation(self):
        s13 = self.sims["sim_13"]
        h = s13["direction_head_to_head"]
        self.assertEqual(h["winner"], "A_LeftLow_RightHigh")
        self.assertGreater(h["A"]["composite_score"], h["B"]["composite_score"])
        self.assertGreater(h["B"]["bottoms_delivery_to_fcc_index"], h["A"]["bottoms_delivery_to_fcc_index"])
        self.assertIn("Direction B applies", h["reverse_applies_when"])
        for c in ("worst", "middle", "best"):
            d = s13["cases"][c]
            self.assertTrue(d["crude_entry"]["smooth_entry_into_flash_train"])
            self.assertGreater(d["crude_entry"]["sediment_asphaltene_knockout_pct"], 0.0)
            self.assertTrue(d["energy_conserved"])
            self.assertTrue(d["alternative_credits_not_summed"])
            self.assertLess(d["furnace_duty_saved_mwth"], d["staged_furnace_duty_mw"])
            self.assertLessEqual(d["avoided_electric_import_mwe"], d["furnace_duty_saved_mwth"] + 1e-9)
            self.assertLess(d["surplus_heat_to_orc_export_mwe"], d["furnace_duty_saved_mwth"])
            self.assertGreater(d["incremental_ebitda_musd_yr"], 0.0)
        self.assertLess(s13["cases"]["worst"]["incremental_ebitda_musd_yr"], s13["cases"]["middle"]["incremental_ebitda_musd_yr"])
        self.assertLess(s13["cases"]["middle"]["incremental_ebitda_musd_yr"], s13["cases"]["best"]["incremental_ebitda_musd_yr"])

    def test_18_v3_combine_includes_slope_anchor(self):
        cpath = os.path.join(S.RUN, "step4", "COMBINE-RESULTS.json")
        with open(cpath, encoding="utf-8") as cf:
            cdata = json.load(cf)
        self.assertIn("HOILSLOPE26", cdata["new_oil_anchors"])
        self.assertGreaterEqual(len(cdata["new_oil_anchors"]), 17)

if __name__ == "__main__":
    unittest.main(verbosity=2)

"""Unit tests for sim_coal_stack_v2.py (Master Row #451 v2). Run: python3 test_sim_coal_stack_v2.py"""
import json, os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sim_coal_stack_v2 as m

ORDER = m.ORDER
SC = m.scenarios()
V1 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "COAL-STEP4-SUMMARY.json")))["sims"]
V1MAP = {"full_500_v2": "plant_500mw_full4", "tierC_500_v2": "plant_500mw_ash_only_tierC",
         "pond_500_v2": "plant_500mw_plus_100kt_pond", "full_1000_v2": "plant_1000mw_full4"}

class TestV2(unittest.TestCase):
    def test_01_v1_baseline_reproduced(self):
        for s, v1k in V1MAP.items():
            for c in ORDER:
                d = SC[s][c]; v = V1[v1k][c]
                self.assertAlmostEqual(d["coal_tpy"], v["coal_tpy"], delta=2)
                self.assertAlmostEqual(d["ash_processed_tpy"], v["total_ash_proc_tpy"], delta=2)
                self.assertAlmostEqual(d["acid_produced_tpy"], v["h2so4_eq_tpy"], delta=2)
                self.assertAlmostEqual(d["reo_mixed_kg"], v["reo_kg_yr"], delta=2)
                self.assertAlmostEqual(d["flue_heat_mw"], v["flue_heat_mw_th"], delta=0.06)
                self.assertAlmostEqual(d["bin_heat_mw"], v["bin_heat_mw_th"], delta=0.06)

    def test_02_heat_partition_conserved(self):
        for s, d in SC.items():
            for c in ORDER:
                x = d[c]
                parts = x["bin_heat_mw"] + x["whr_heat_mw"] + x["zld_heat_mw"] + x["co2_heat_mw"] + x["unallocated_heat_mw"]
                self.assertLessEqual(parts, x["flue_heat_mw"] + 0.03, (s, c))
                self.assertGreaterEqual(min(x["bin_heat_mw"], x["whr_heat_mw"], x["zld_heat_mw"], x["co2_heat_mw"]), 0)

    def test_03_whr_below_carnot(self):
        for s, d in SC.items():
            for c in ORDER:
                x = d[c]
                self.assertLessEqual(x["whr_mw_e"], x["whr_heat_mw"] * 0.30 + 1e-9)
                self.assertAlmostEqual(x["whr_mw_e"], x["whr_heat_mw"] * m.CASES[c]["whr_eta"], delta=0.011)

    def test_04_net_aux_power_positive(self):
        for s, d in SC.items():
            for c in ORDER:
                self.assertGreater(d[c]["net_aux_mw_e"], 0.0, (s, c))

    def test_05_co2_regeneration_duty_honest(self):
        for s, d in SC.items():
            for c in ORDER:
                x = d[c]; cf = m.CASES[c]["cf"]
                duty = x["co2_captured_tpy"] * x["co2_regen_gj_t"] / (m.HRS * cf * 3.6)
                self.assertAlmostEqual(duty, x["co2_heat_mw"], delta=0.02, msg=(s, c))
                self.assertTrue(2.3 <= x["co2_regen_gj_t"] <= 3.0)
                self.assertLess(x["co2_captured_tpy"], x["stack_co2_tpy"])
                # mineralization is a storage destination of captured CO2, never added on top
                self.assertLessEqual(x["co2_mineralized_stored_tpy"], x["co2_captured_tpy"] + 1e-6)
                self.assertEqual(x["co2_removed_tpy"], x["co2_captured_tpy"])

    def test_06_acid_partition_conserved(self):
        for s, d in SC.items():
            for c in ORDER:
                x = d[c]
                used = min(x["acid_leach_total_tpy"], x["acid_produced_tpy"]) + x["acid_surplus_tpy"]
                self.assertLessEqual(used, x["acid_produced_tpy"] + 1.5, (s, c))
                self.assertAlmostEqual(x["acid_leach_total_tpy"], x["acid_primary_leach_tpy"] + x["acid_alumina_tpy"], delta=1.5)
                if x["acid_surplus_tpy"] > 0:
                    self.assertEqual(x["acid_short_tpy"], 0)

    def test_07_gypsum_stoichiometry(self):
        for s, d in SC.items():
            for c in ORDER:
                x = d[c]
                self.assertAlmostEqual(x["gypsum_tpy"], x["acid_surplus_tpy"] * 172.17 / 98.08, delta=2)
                self.assertLessEqual(x["limestone_tpy"], x["acid_surplus_tpy"] * 100.09 / 98.08 * 1.05 + 2)

    def test_08_mineral_recovery_bounded_by_content(self):
        for s, d in SC.items():
            for c in ORDER:
                x = d[c]; ash = x["ash_processed_tpy"]; cc = m.CASES[c]
                self.assertLessEqual(x["ga_kg"], ash * cc["ga_ppm"] * 1e-3 + 1)
                self.assertLessEqual(x["ge_kg"], ash * cc["ge_ppm"] * 1e-3 + 1)
                self.assertLessEqual(x["li_kg"], ash * cc["li_ppm"] * 1e-3 + 1)
                self.assertLessEqual(x["al2o3_t"], ash * cc["al_frac"] + 1)
                self.assertLessEqual(x["al2o3_t"], x["al2o3_target_t"] + 1)
                self.assertLessEqual(x["reo_separated_kg"], x["reo_mixed_kg"] + 1)
                self.assertTrue(0.80 <= cc["sep_recovery"] <= 0.92)
                # scandium reported only as a subset of the REE basket
                self.assertLess(x["sc_subset_of_reo_kg"], ash * 60e-3)

    def test_09_solids_mass_balance(self):
        for s, d in SC.items():
            for c in ORDER:
                x = d[c]
                self.assertLessEqual(x["clean_ash_tpy"] + x["fe_tpy"], x["ash_processed_tpy"] + 1)
                self.assertGreater(x["clean_ash_tpy"], 0)
                self.assertAlmostEqual(x["geo_tpy"], x["clean_ash_tpy"] / m.CASES[c]["geo_share"], delta=2)
                self.assertAlmostEqual(x["fly_ash_tpy"] + x["bottom_ash_tpy"], x["ash_fresh_tpy"], delta=2)

    def test_10_water_balance(self):
        for s, d in SC.items():
            for c in ORDER:
                x = d[c]
                self.assertAlmostEqual(x["water_recycled_tpy"] + x["zld_evap_tpy"], x["wash_water_tpy"], delta=3)
                self.assertTrue(0.95 <= x["recycle_frac"] <= 0.99)
                self.assertLessEqual(x["zld_salt_tpy"], x["zld_evap_tpy"])

    def test_11_no_double_counting_revenue(self):
        for s, d in SC.items():
            for c in ORDER:
                x = d[c]
                parts = (x["avoided_m"] + x["reo_rev_m"] + x["fe_rev_m"] + x["c_rev_m"] + x["geo_rev_m"] + x["ga_rev_m"]
                         + x["ge_rev_m"] + x["li_rev_m"] + x["al_rev_m"] + x["gypsum_rev_m"] + x["zld_salt_rev_m"])
                self.assertAlmostEqual(parts, x["gross_val_m"], delta=0.06, msg=(s, c))
                self.assertAlmostEqual(x["net_incl45q_m"] - x["net_ex45q_m"], x["credit_45q_m"], delta=0.06)
                self.assertAlmostEqual(x["net_ex45q_m"], x["gross_val_m"] - x["opex_m"], delta=0.06)

    def test_12_monotonic_worst_mid_best(self):
        for s, d in SC.items():
            for k in ["reo_separated_kg", "ga_kg", "ge_kg", "li_kg", "geo_tpy", "co2_captured_tpy", "net_ex45q_m", "net_incl45q_m"]:
                vals = [d[c][k] for c in ORDER]
                self.assertTrue(vals[0] < vals[1] < vals[2], (s, k, vals))

    def test_13_pod_is_five_percent_slip(self):
        for c in ORDER:
            p = SC["pod_25_v2"][c]; f = SC["full_500_v2"][c]
            self.assertAlmostEqual(p["ash_processed_tpy"] / f["ash_processed_tpy"], 0.05, delta=0.001)
            self.assertAlmostEqual(p["flue_heat_mw"] / f["flue_heat_mw"], 0.05, delta=0.001)
            self.assertLess(p["capex_m"], f["capex_m"])

    def test_14_damper_in_every_case(self):
        for s, d in SC.items():
            for c in ORDER:
                self.assertGreater(d[c]["capex_breakdown_m"]["damper"], 0)

    def test_15_payback_consistent(self):
        for s, d in SC.items():
            for c in ORDER:
                x = d[c]
                if x["net_ex45q_m"] > 0:
                    self.assertAlmostEqual(x["payback_ex45q_yr"], x["capex_m"] / x["net_ex45q_m"], delta=0.15)
                if x["net_incl45q_m"] > 0:
                    self.assertAlmostEqual(x["payback_incl45q_yr"], x["capex_m"] / x["net_incl45q_m"], delta=0.15)

if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestV2)
    res = unittest.TextTestRunner(verbosity=2).run(suite)
    n_methods = suite.countTestCases()
    print(f"TEST METHODS: {n_methods}, FAILURES: {len(res.failures)}, ERRORS: {len(res.errors)}")
    sys.exit(0 if res.wasSuccessful() else 1)

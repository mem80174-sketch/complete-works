"""Unit tests for sim_coal_stack_v3.py: the 15 v2 checks re-applied to v3 outputs + new v3 conservation checks."""
import json, os, sys, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "step4"))
import sim_coal_stack_v3 as m
import sim_coal_stack_v2 as v2

O = m.ORDER
S3 = m.scenarios()
S2 = json.load(open(os.path.join(os.path.dirname(HERE), "step4", "SIM-V2-RESULTS.json")))
ALL = [(s, c) for s in S3 for c in O]

class TestV3(unittest.TestCase):
    # ---- v2 suite carried forward (15) ----
    def test_01_v2_baseline_reproduced_where_untouched(self):
        pairs = {"full_500_v3": "full_500_v2", "tierC_500_v3": "tierC_500_v2", "pond_500_v3": "pond_500_v2", "full_1000_v3": "full_1000_v2"}
        for s3, s2 in pairs.items():
            for c in O:
                for k in ["ash_processed_tpy", "acid_produced_tpy", "reo_mixed_kg", "flue_heat_mw", "co2_captured_tpy", "gypsum_tpy"]:
                    self.assertAlmostEqual(S3[s3][c][k], S2[s2][c][k], delta=2, msg=(s3, c, k))

    def test_02_heat_partition_conserved(self):
        for s, c in ALL:
            x = S3[s][c]
            parts = x["bin_heat_mw"] + x["whr_heat_mw"] + x["zld_heat_mw"] + x["co2_heat_mw"] + x["unallocated_heat_mw"]
            self.assertLessEqual(parts, x["flue_heat_mw"] + 0.03, (s, c))

    def test_03_whr_below_carnot(self):
        for s, c in ALL:
            x = S3[s][c]
            self.assertLessEqual(x["whr_mw_e"], x["whr_heat_mw"] * 0.30 + 1e-9)

    def test_04_net_aux_power_positive(self):
        for s, c in ALL:
            self.assertGreater(S3[s][c]["net_aux_mw_e"], 0.0, (s, c))

    def test_05_co2_not_double_counted(self):
        for s, c in ALL:
            x = S3[s][c]
            self.assertLessEqual(x["co2_mineralized_stored_tpy"], max(x["co2_captured_tpy"], x["co2_min_potential_tpy"]) + 1e-6)
            if x["co2_captured_tpy"] > 0:
                self.assertEqual(x["co2_removed_tpy"], x["co2_captured_tpy"])

    def test_06_acid_partition_conserved(self):
        for s, c in ALL:
            x = S3[s][c]
            used = min(x["acid_leach_total_tpy"], x["acid_produced_tpy"]) + x["acid_surplus_tpy"]
            self.assertLessEqual(used, x["acid_produced_tpy"] + 1.5, (s, c))

    def test_07_gypsum_stoichiometry(self):
        for s, c in ALL:
            x = S3[s][c]
            self.assertAlmostEqual(x["gypsum_tpy"], x["acid_surplus_tpy"] * 172.17 / 98.08, delta=2)

    def test_08_mineral_recovery_bounded(self):
        for s, c in ALL:
            x = S3[s][c]; ash = x["ash_processed_tpy"]; cc = v2.CASES[c]
            self.assertLessEqual(x["ga_kg"], ash * cc["ga_ppm"] * 1e-3 + 1)
            self.assertLessEqual(x["ge_kg"], ash * cc["ge_ppm"] * 1e-3 + 1)
            self.assertLessEqual(x["reo_separated_kg"], x["reo_mixed_kg"] + 1)

    def test_09_solids_mass_balance(self):
        for s, c in ALL:
            x = S3[s][c]
            self.assertLessEqual(x["clean_ash_after_ceno_tpy"] + x["fe_tpy"] + x["cenospheres_tpy"], x["ash_processed_tpy"] + 1)
            self.assertGreater(x["clean_ash_after_ceno_tpy"], 0)

    def test_10_water_balance(self):
        for s, c in ALL:
            x = S3[s][c]
            self.assertAlmostEqual(x["water_recycled_tpy"] + x["zld_evap_tpy"], x["wash_water_tpy"], delta=3)

    def test_11_no_double_counting_revenue(self):
        for s, c in ALL:
            x = S3[s][c]
            self.assertAlmostEqual(x["net_ex45q_m"], x["gross_val_m"] - x["opex_m"], delta=0.02, msg=(s, c))
            self.assertAlmostEqual(x["net_incl45q_m"] - x["net_ex45q_m"], x["credit_45q_m"], delta=0.02)
            self.assertAlmostEqual(x["c_rev_m"], x["c_sold_tpy"] * v2.CASES[c]["c_price"] / 1e6, delta=0.01)

    def test_12_monotonic(self):
        for s in S3:
            for k in ["cenospheres_tpy", "net_ex45q_m", "net_incl45q_m", "geo_tpy"]:
                vals = [S3[s][c][k] for c in O]
                self.assertTrue(vals[0] < vals[1] < vals[2], (s, k, vals))

    def test_13_lean_pod_is_five_percent(self):
        for c in O:
            self.assertAlmostEqual(S3["lean_pod_25_v3"][c]["ash_processed_tpy"] / S3["full_500_v3"][c]["ash_processed_tpy"], 0.05, delta=0.001)

    def test_14_damper_in_every_case(self):
        for s, c in ALL:
            self.assertGreater(S3[s][c]["capex_breakdown_m"]["damper"], 0)

    def test_15_payback_consistent(self):
        for s, c in ALL:
            x = S3[s][c]
            if x["net_ex45q_m"] > 0:
                self.assertAlmostEqual(x["payback_ex45q_yr"], x["capex_m"] / x["net_ex45q_m"], delta=0.15)
            if x["net_incl45q_m"] > 0:
                self.assertAlmostEqual(x["payback_incl45q_yr"], x["capex_m"] / x["net_incl45q_m"], delta=0.15)

    # ---- new v3 checks ----
    def test_16_cenosphere_mass_subtracted_from_geopolymer(self):
        for s, c in ALL:
            x = S3[s][c]
            self.assertAlmostEqual(x["clean_ash_v2basis_tpy"] - x["clean_ash_after_ceno_tpy"], x["cenospheres_tpy"], delta=1.5, msg=(s, c))
            self.assertAlmostEqual(x["geo_tpy"], x["clean_ash_after_ceno_tpy"] / v2.CASES[c]["geo_share"], delta=2)
            self.assertLessEqual(x["cenospheres_tpy"], x["fly_ash_tpy"] * 0.025 + 1)

    def test_17_internal_pac_subtracted_from_carbon_sales(self):
        for s in ["full_500_v3", "pond_500_v3", "full_1000_v3"]:
            for c in O:
                x = S3[s][c]
                self.assertGreater(x["pac_internal_tpy"], 0)
                self.assertAlmostEqual(x["c_prod_tpy"] - x["c_sold_tpy"], x["pac_internal_tpy"], delta=1.5)
                self.assertLessEqual(x["pac_internal_tpy"], x["activated_carbon_made_tpy"])
                self.assertEqual(x["pac_purchased_tpy"], 0)

    def test_18_tierC_ash_only_no_free_site_pac(self):
        for c in O:
            x = S3["tierC_500_v3"][c]
            self.assertEqual(x["activated_carbon_made_tpy"], 0)
            self.assertEqual(x["pac_internal_tpy"], 0)
            self.assertGreater(x["pac_purchased_tpy"], 0)
            self.assertGreater(x["pac_purchased_cost_m"], 0)

    def test_19_lean_pod_excludes_carbon_co2_polishing(self):
        for c in O:
            x = S3["lean_pod_25_v3"][c]
            self.assertTrue(x["lean"])
            self.assertEqual(x["c_prod_tpy"], 0)
            self.assertEqual(x["co2_captured_tpy"], 0)
            self.assertEqual(x["credit_45q_m"], 0)
            self.assertEqual(x["reo_separated_kg"], 0)
            self.assertEqual(x["capex_breakdown_m"]["co2_capture"], 0)
            self.assertEqual(x["shield_capex_m"], 0)
            self.assertGreater(x["reo_mixed_kg"], 0)
            self.assertLess(x["capex_m"], S2["pod_25_v2"][c]["capex_m"])

    def test_20_carbon_balance(self):
        for s, c in ALL:
            x = S3[s][c]
            self.assertAlmostEqual(x["c_sold_tpy"] + x["pac_internal_tpy"], x["c_prod_tpy"], delta=1.5)

    def test_21_v1_v2_files_unchanged(self):
        import hashlib
        run = os.path.dirname(HERE)
        for line in open(os.path.join(run, "V1-V2-BASELINE-SHA256.txt")):
            h, fn = line.split()
            self.assertEqual(hashlib.sha256(open(os.path.join(run, fn), "rb").read()).hexdigest(), h, fn)

if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestV3)
    res = unittest.TextTestRunner(verbosity=2).run(suite)
    print(f"TEST METHODS: {suite.countTestCases()}, FAILURES: {len(res.failures)}, ERRORS: {len(res.errors)}")
    sys.exit(0 if res.wasSuccessful() else 1)

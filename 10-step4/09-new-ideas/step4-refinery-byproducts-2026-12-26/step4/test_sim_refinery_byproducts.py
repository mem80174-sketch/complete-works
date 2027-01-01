#!/usr/bin/env python3
"""Unit tests for Refinery Byproducts Recovery Line Step 4 simulations (strict conservation & zero double-counting)."""
import unittest
import sim_refinery_byproducts as S

CASES = ["worst", "middle", "best"]


class TestRefineryByproducts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.res = S.run_all()
        cls.sims = cls.res["sims"]

    def test_01_zero_private_control_layer_credit(self):
        self.assertFalse(self.res["private_control_layer_in_commercial_models"])
        self.assertEqual(self.res["private_control_layer_credit_usd"], 0)
        self.assertEqual(self.sims["sim_B5"]["private_control_layer_credit_usd"], 0)

    def test_02_aromatic_pool_partition_exact(self):
        split = self.res["aromatic_pool_split"]
        self.assertAlmostEqual(sum(split.values()), 1.0, places=9)
        self.assertLessEqual(split["route_a_needle_coke_graphite"] + split["route_b_pitch_carbon_fiber"], 1.0)

    def test_03_b1_graphite_mass_conservation(self):
        for c in CASES:
            d = self.sims["sim_B1"]["cases"][c]
            self.assertTrue(d["mass_balance_conserved"])
            self.assertLess(d["ev_anode_graphite_t_yr"], d["nc_diverted_to_graphite_t_yr"])
            self.assertAlmostEqual(
                d["nc_diverted_to_graphite_t_yr"] + d["nc_retained_for_direct_sale_t_yr"],
                d["calcined_needle_coke_total_t_yr"],
                places=0,
            )

    def test_04_b1_graphite_purity_and_power_budget(self):
        for c in CASES:
            d = self.sims["sim_B1"]["cases"][c]
            self.assertGreaterEqual(d["graphite_purity_pct"], 99.95)
            self.assertGreaterEqual(d["graphitization_kwh_per_kg"], 5.0)
            self.assertLessEqual(d["graphitization_kwh_per_kg"], 10.0)
            self.assertTrue(d["powered_within_fcc_whr_budget"])

    def test_05_b1_graphite_no_double_count_forgone_coke(self):
        for c in CASES:
            d = self.sims["sim_B1"]["cases"][c]
            expected = round(
                d["graphite_gross_rev_musd_yr"]
                - d["forgone_needle_coke_rev_musd_yr"]
                - d["graphite_proc_opex_musd_yr"],
                2,
            )
            self.assertAlmostEqual(d["incremental_graphite_ebitda_excl_45x_musd_yr"], expected, places=1)
            self.assertGreater(d["incremental_graphite_ebitda_excl_45x_musd_yr"], 0.0)
            self.assertGreater(d["ira_45x_domestic_credit_musd_yr"], 0.0)

    def test_06_b2_pitch_cf_mass_conservation_and_disjoint(self):
        for c in CASES:
            d = self.sims["sim_B2"]["cases"][c]
            self.assertTrue(d["mass_balance_conserved"])
            self.assertTrue(d["zero_overlap_with_graphite_pool"])
            self.assertLess(d["finished_pitch_cf_t_yr"], d["mesophase_pitch_t_yr"])
            self.assertLess(d["mesophase_pitch_t_yr"], d["disjoint_decant_oil_feed_t_yr"])

    def test_07_b2_pitch_cf_realistic_scale_and_energy(self):
        for c in CASES:
            d = self.sims["sim_B2"]["cases"][c]
            self.assertGreaterEqual(d["finished_pitch_cf_t_yr"], 500.0)
            self.assertLessEqual(d["finished_pitch_cf_t_yr"], 3000.0)
            self.assertGreaterEqual(d["energy_kwh_per_kg"], 20.0)
            self.assertGreater(d["standalone_ebitda_musd_yr"], 0.0)

    def test_08_b3_vni_dual_door_split_and_mass_conservation(self):
        for c in CASES:
            d = self.sims["sim_B3"]["cases"][c]
            self.assertTrue(d["mass_conserved"])
            self.assertLessEqual(d["total_raw_capture_pct"], 100.0)
            self.assertGreaterEqual(d["front_door_capture_pct"], 15.0)
            self.assertLessEqual(d["front_door_capture_pct"], 35.0)
            self.assertGreater(d["back_door_capture_pct"], d["front_door_capture_pct"])
            self.assertGreater(d["v2o5_battery_grade_t_yr"], 0.0)
            self.assertGreater(d["niso4_6h2o_battery_grade_t_yr"], 0.0)

    def test_09_b3_b4_shared_onsite_h2so4_conservation(self):
        for c in CASES:
            b3 = self.sims["sim_B3"]["cases"][c]
            b4 = self.sims["sim_B4"]["cases"][c]
            self.assertTrue(b4["onsite_acid_pool_respected"])
            self.assertLessEqual(
                b3["h2so4_supplied_onsite_t_yr"] + b4["h2so4_supplied_from_remaining_onsite_pool_t_yr"],
                b3["onsite_h2so4_leach_pool_t_yr"] + 1e-5,
            )

    def test_10_b4_lace_honest_ecat_tonnage_and_no_fantasy_billions(self):
        for c in CASES:
            d = self.sims["sim_B4"]["cases"][c]
            self.assertTrue(d["mass_conserved"])
            self.assertGreaterEqual(d["spent_ecat_t_yr"], 1000.0)
            self.assertLessEqual(d["spent_ecat_t_yr"], 2500.0)
            self.assertLessEqual(d["total_reo_recovered_t_yr"], d["contained_reo_t_yr"])
            self.assertLess(d["standalone_ebitda_musd_yr"], 5.0)  # honest critical-mineral bonus, not fantasy billions
            self.assertGreater(d["standalone_ebitda_musd_yr"], 0.0)

    def test_11_b5_monotonic_wmb_economics(self):
        for sim_k, field in [
            ("sim_B1", "p1a_stop_point_ebitda_musd_yr"),
            ("sim_B1", "incremental_graphite_ebitda_excl_45x_musd_yr"),
            ("sim_B2", "standalone_ebitda_musd_yr"),
            ("sim_B3", "standalone_ebitda_musd_yr"),
            ("sim_B4", "standalone_ebitda_musd_yr"),
        ]:
            vals = [self.sims[sim_k]["cases"][c][field] for c in CASES]
            self.assertLess(vals[0], vals[1])
            self.assertLess(vals[1], vals[2])

    def test_12_b5_tier_progression_and_zero_double_count(self):
        b5 = self.sims["sim_B5"]
        self.assertTrue(b5["zero_double_counting_verified"])
        tiers = b5["reconciled_v3_tiers"]
        for c in CASES:
            self.assertLess(tiers["M2"]["ebitda_wmb_musd_yr"][c], tiers["P1a"]["ebitda_wmb_musd_yr"][c])
            self.assertLess(tiers["P1a"]["ebitda_wmb_musd_yr"][c], tiers["P1b"]["ebitda_wmb_musd_yr"][c])
            self.assertLess(tiers["P1b"]["ebitda_wmb_musd_yr"][c], tiers["P2"]["ebitda_wmb_musd_yr"][c])
            # Exact additive identity: P2 = M2 + 4 byproduct modules + non-byproduct 45Q/power-park
            expected_p2 = round(
                tiers["M2"]["ebitda_wmb_musd_yr"][c]
                + b5["standalone_4_modules_summary"][c]["total_4_byproduct_modules_ebitda_excl_45x_musd_yr"]
                + b5["p2_non_byproduct_45q_powerpark_ebitda_musd_yr"][c],
                2,
            )
            self.assertAlmostEqual(tiers["P2"]["ebitda_wmb_musd_yr"][c], expected_p2, places=1)

    def test_13_b5_electric_mesh_p2_reconciled(self):
        mp2 = self.sims["sim_B5"]["reconciled_electric_mesh_p2_at_45_mwh"]
        for c in CASES:
            self.assertGreater(mp2[c]["ebitda_musd_yr"], 100.0)
            self.assertGreater(mp2[c]["payback_yr"], 0.5)
            self.assertLess(mp2[c]["payback_yr"], 4.5)

    def test_14_b4_ceramic_nanofilter_tied_to_hoilnano26(self):
        for c in CASES:
            self.assertIn("HOILNANO26", self.sims["sim_B4"]["cases"][c]["ceramic_nanofilter_used"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

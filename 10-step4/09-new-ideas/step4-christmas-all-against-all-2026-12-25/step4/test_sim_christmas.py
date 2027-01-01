#!/usr/bin/env python3
"""Unit tests for Christmas Day All-Against-All Step 4 simulation (sim_christmas_all.py)."""
import os, json, math, unittest, sys
sys.path.insert(0, "/workspace/legal/09-new-ideas/step4-christmas-all-against-all-2026-12-25/step4")
import sim_christmas_all as s

with open(s.OUT, encoding="utf-8") as f:
    RES = json.load(f)

class TestChristmasAllSim(unittest.TestCase):
    def test_co2_mass_conservation(self):
        for k, v in RES["refinery"].items():
            bal = v["co2_balance_t"]
            self.assertAlmostEqual(
                bal["locked_in_mineral_caco3"] + bal["stored_in_soda_ash_products"],
                bal["pure_co2_used"], places=5, msg=k
            )
            self.assertLessEqual(bal["pure_co2_used"], s.CO2_CAPTURED_T * s.CO2_PURITY + 1e-6)

    def test_bmed_sodium_balance_no_overunity(self):
        for k, v in RES["refinery"].items():
            inp = v["inputs_t"]
            bmed_naoh = v["bmed_t"]["naoh"]
            # Makeup + BMED regenerated >= gross NaOH used (equality when makeup_loss=0, strictly > when loss>0)
            self.assertGreaterEqual(inp["naoh_makeup_or_purchased"] + bmed_naoh + 1e-6, inp["naoh_consumed_gross"], k)
            # In Tier C (no BMED), makeup equals gross consumed
            if k.startswith("Tier_C"):
                self.assertAlmostEqual(inp["naoh_makeup_or_purchased"], inp["naoh_consumed_gross"], places=5)
                self.assertEqual(bmed_naoh, 0.0)

    def test_verified_dec26_prices_increase_gross_revenue(self):
        for k, v in RES["refinery"].items():
            ec = v["economics_usd_per_yr"]
            self.assertGreater(ec["added_from_dec26_prices"], 0.0, k)
            self.assertAlmostEqual(
                ec["gross_dec24_basis"] + ec["added_from_dec26_prices"],
                ec["gross_priced_revenue_plus_45q"], places=2, msg=k
            )
            self.assertAlmostEqual(
                ec["gross_priced_revenue_plus_45q"] - ec["electricity_cost"],
                ec["partial_after_electricity"], places=2, msg=k
            )

    def test_worst_middle_best_monotonicity_refinery(self):
        for tier in ("Tier_C", "Tier_M", "Tier_P"):
            w = RES["refinery"][f"{tier}_worst"]["economics_usd_per_yr"]["partial_after_electricity"]
            m = RES["refinery"][f"{tier}_middle"]["economics_usd_per_yr"]["partial_after_electricity"]
            b = RES["refinery"][f"{tier}_best"]["economics_usd_per_yr"]["partial_after_electricity"]
            self.assertLess(w, m, tier)
            self.assertLess(m, b, tier)

    def test_hex_sizing_meets_sf_2_0_all_cases(self):
        for case, hv in RES["hex_vs_spline"].items():
            c = s.CASE[case]
            for vn, block in hv.items():
                if vn == "reference_torques":
                    for lbl, r in block.items():
                        st = s.hex_polygon_stress(r["torque_nm"], r["hex_min_across_flats_mm"], c)
                        self.assertGreaterEqual(st["sf_min_filleted"], 2.0, f"{case}/{lbl}")
                        # One mm smaller should fail SF >= 2.0
                        st_prev = s.hex_polygon_stress(r["torque_nm"], r["hex_min_across_flats_mm"] - 1.0, c)
                        self.assertLess(st_prev["sf_min_filleted"], 2.0, f"{case}/{lbl} minimality")
                else:
                    for ln in ("nominal", "extreme"):
                        r = block[ln]
                        st = s.hex_polygon_stress(r["design_torque_nm"], r["hex_min_across_flats_mm"], c)
                        self.assertGreaterEqual(st["sf_min_filleted"], 2.0, f"{case}/{vn}/{ln}")

    def test_spline30_sizing_meets_sf_2_0(self):
        for case, hv in RES["hex_vs_spline"].items():
            tau_allow = s.CASE[case]["tau_allow_mpa"]
            for lbl, r in hv["reference_torques"].items():
                st = s.spline30_stress(r["torque_nm"], r["spline30_min_pitch_d_mm"], tau_allow)
                self.assertGreaterEqual(st["sf_min"], 2.0, f"{case}/{lbl}")

    def test_filleted_hex_beats_sharp_hex_kt(self):
        for case, hv in RES["hex_vs_spline"].items():
            for lbl, r in hv["reference_torques"].items():
                self.assertGreater(r["kt_advantage_ratio"], 2.0, f"{case}/{lbl}")
                self.assertGreater(r["hex_sf_socket_fillet"], r["hex_sf_socket_sharp_at_same_size"] * 2.0)

    def test_unsprung_mass_advantage_positive(self):
        for case in ("worst", "middle", "best"):
            u = RES["unsprung_mass_comparison"][case]
            self.assertGreater(u["unsprung_mass_saved_kg_per_wheel"], 15.0)
            self.assertAlmostEqual(u["unsprung_mass_saved_kg_4wheels"], u["unsprung_mass_saved_kg_per_wheel"] * 4.0, places=1)
            self.assertEqual(u["fatigue_life_cycles"], "needs_measurement")
            self.assertEqual(u["planetary_gear_nvh_db"], "needs_measurement")

    def test_limestone_molasses_aerogel_bounds_and_flags(self):
        for case in ("worst", "middle", "best"):
            x = RES["limestone_molasses_aerogel"][case]
            self.assertGreater(x["cost_reduction_vs_pure_aerogel_pct"], 50.0)
            self.assertEqual(x["thermal_conductivity_W_per_mK"], "needs_measurement")
            self.assertEqual(x["optimal_molasses_binder_ratio"], "needs_measurement")

    def test_extreme_4500lb_torque_matches_10453nm(self):
        t_ext = RES["hex_vs_spline"]["worst"]["EV_4500lb"]["extreme"]["design_torque_nm"]
        self.assertAlmostEqual(t_ext, 10453.0, delta=2.0)

    def test_tire_radii(self):
        self.assertAlmostEqual(s.tire_radius_m(215, 60, 18), 0.3576, places=4)
        self.assertAlmostEqual(s.tire_radius_m(225, 60, 21), 0.4017, places=4)

    def test_unmeasured_flags_present(self):
        for k, v in RES["refinery"].items():
            self.assertGreaterEqual(len(v["energy"]["excluded_needs_measurement"]), 5)
            self.assertGreaterEqual(len(v["economics_usd_per_yr"]["unmeasured_cost_flags"]), 5)

    def test_no_dash_characters_in_outputs(self):
        for root, _, files in os.walk(s.RUN):
            for fn in files:
                if fn.endswith((".md", ".txt", ".json", ".csv")):
                    p = os.path.join(root, fn)
                    with open(p, encoding="utf-8", errors="ignore") as fh:
                        t = fh.read()
                    self.assertNotIn("\u2014", t, p)
                    self.assertNotIn("\u2013", t, p)

    def test_combine_hub_fair_and_zero_skipped(self):
        cpath = os.path.join(s.RUN, "step4", "COMBINE-RESULTS.json")
        if os.path.exists(cpath):
            with open(cpath, encoding="utf-8") as fh:
                cb = json.load(fh)
            self.assertEqual(cb["skipped_combinations"], 0)
            self.assertEqual(cb["master_rows_mapped"], cb["master_rows"])
            self.assertFalse(cb["hub_over_40pct_flag"])
            self.assertLessEqual(cb["max_hub_share"], 0.40)

if __name__ == "__main__":
    unittest.main(verbosity=2)

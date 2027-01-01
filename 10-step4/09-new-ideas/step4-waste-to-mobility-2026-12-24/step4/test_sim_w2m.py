#!/usr/bin/env python3
"""Unit tests for sim_waste_to_mobility.py (Step 4 Waste-to-Mobility, Dec 24, 2026)."""
import os, sys, json, unittest
os.umask(0o077)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sim_waste_to_mobility as s

RES = json.load(open(os.path.join(HERE, "SIM-RESULTS.json")))

class T(unittest.TestCase):
    def test_molar_mass_conservation(self):
        M = s.MW
        self.assertAlmostEqual(M["SiO2"] + 2 * M["NaOH"], M["SiO2"] + M["H2O"] + 2 * M["NaOH"] - M["H2O"], places=6)
        # Na2SiO3 + CO2 -> SiO2 + Na2CO3 : Na2SiO3 = 2Na + Si + 3O
        na2sio3 = 2 * 22.990 + 28.085 + 3 * 15.999
        self.assertAlmostEqual(na2sio3 + M["CO2"], M["SiO2"] + M["Na2CO3"], delta=0.01)
        self.assertAlmostEqual(2 * M["NaOH"] + M["CO2"], M["Na2CO3"] + M["H2O"], delta=0.01)
        self.assertAlmostEqual(M["Na2SO4"] + 2 * M["H2O"], 2 * M["NaOH"] + M["H2SO4"], delta=0.02)
        self.assertAlmostEqual(M["Fe"] + M["H2SO4"], M["FeSO4"] + M["H2"], delta=0.01)
        self.assertAlmostEqual(M["EtOH"], M["C2H4"] + M["H2O"], delta=0.01)
        self.assertAlmostEqual(M["CaO"] + M["CO2"], M["CaCO3"], delta=0.01)
        # gypsum route: Na2CO3 + CaSO4.2H2O -> CaCO3 + Na2SO4 + 2H2O
        caso4 = 40.078 + 32.06 + 4 * 15.999
        self.assertAlmostEqual(M["Na2CO3"] + M["CaSO4_2H2O"], M["CaCO3"] + M["Na2SO4"] + 2 * M["H2O"], delta=0.05)
        self.assertAlmostEqual(caso4 + 2 * M["H2O"], M["CaSO4_2H2O"], delta=0.05)

    def test_ethylene_theoretical_ratio(self):
        self.assertAlmostEqual(s.MW["C2H4"] / s.MW["EtOH"], 0.609, delta=0.001)
        e = s.ethylene(1.0, 1.0, 1.0)
        self.assertLessEqual(e["yield_kg_per_kg"], 0.609 + 1e-9)
        for case in s.CASE:
            c = s.CASE[case]
            self.assertLess(s.ethylene(1.0, c["eth_conv"], c["eth_sel"])["yield_kg_per_kg"], 0.609)

    def test_co2_balance_closes(self):
        for k, v in RES["results"].items():
            b = v["co2_balance_t"]
            self.assertAlmostEqual(b["locked_in_mineral_caco3"] + b["stored_as_carbonate_in_soda_ash_products"], b["pure_co2_used"], places=6, msg=k)
            self.assertLessEqual(b["pure_co2_used"], s.CO2_CAPTURED_T * s.CO2_PURITY + 1e-9)

    def test_allocation_sums_to_one(self):
        for tier, a in s.ALLOC.items():
            self.assertAlmostEqual(sum(a.values()), 1.0, places=9, msg=tier)

    def test_silica_yield_bounds_mass(self):
        r = s.silica_route(1000.0, 0.95)
        self.assertLessEqual(r["precip_silica"], r["silica_sand"] + 1e-9)
        mass_in = r["silica_sand"] + r["naoh"] + 1000.0
        mass_out = r["precip_silica"] + r["unrecovered_silica_in_liquor"] + r["soda_ash_coproduct"] + r["water"]
        self.assertAlmostEqual(mass_in, mass_out, places=6)

    def test_naoh_balance_tier_mp(self):
        for k, v in RES["results"].items():
            tier, case = k.split("|")
            if tier == "Tier C":
                continue
            i = v["inputs_t"]; rg = v["regen_t"]
            # makeup must at least cover sodium exported as soda ash
            self.assertGreaterEqual(i["naoh_makeup_or_purchased"] + 1e-6, rg["naoh_exported_as_soda_ash_product"], msg=k)
            self.assertAlmostEqual(rg["naoh_regenerated"], rg["na2so4_to_bmed"] * 2 * s.MW["NaOH"] / s.MW["Na2SO4"], places=6)

    def test_chloralkali_bounds(self):
        for case in s.CASE:
            x = s.chloralkali_kwh_per_kg_naoh(case)
            self.assertGreater(x, 1.8); self.assertLess(x, 2.8)

    def test_electricity_nonnegative_and_price_order(self):
        for k, v in RES["results"].items():
            self.assertGreaterEqual(v["energy"]["total_electric_mwh"], 0.0)
            self.assertAlmostEqual(v["energy"]["total_electric_mwh"], v["energy"]["bmed_mwh"] + v["energy"]["chloralkali_mwh"], places=6)

    def test_partial_below_gross(self):
        for k, v in RES["results"].items():
            e = v["economics_usd_per_yr"]
            self.assertLessEqual(e["partial_contribution_after_electricity"], e["gross_priced_revenue_plus_45q"] + 1e-6)
            self.assertGreaterEqual(e["electricity_cost"], 0.0)

    def test_no_over_unity_products(self):
        # carbon in mineral CaCO3 cannot exceed CO2 allocated to mineralization
        for k, v in RES["results"].items():
            caco3 = v["products_t"]["caco3_mineralized"]
            self.assertLessEqual(caco3 * s.MW["CO2"] / s.MW["CaCO3"], v["co2_balance_t"]["locked_in_mineral_caco3"] + 1e-6)

    def test_hub_torque_positive_and_extreme_ge_nominal(self):
        for case, hv in RES["hub"].items():
            for vn, r in hv.items():
                self.assertGreater(r["nominal"]["design_torque_nm"], 0)
                self.assertGreaterEqual(r["extreme"]["design_torque_nm"], r["nominal"]["design_torque_nm"])

    def test_hub_worst_torque_ge_best(self):
        for vn in RES["hub"]["worst"]:
            self.assertGreaterEqual(RES["hub"]["worst"][vn]["extreme"]["design_torque_nm"], RES["hub"]["best"][vn]["extreme"]["design_torque_nm"])

    def test_spline_sizing_meets_target(self):
        import math
        for case, hv in RES["hub"].items():
            tau_allow = s.CASE[case]["tau_allow_mpa"]
            for vn, r in hv.items():
                for ln in ("nominal", "extreme"):
                    x = r[ln]
                    for key, z in x["min_spline_for_sf"].items():
                        target = float(key.split("_")[1])
                        d = z["pitch_d_mm"]; N = 30; face = z["face_mm"]
                        T = x["design_torque_nm"]
                        Ft = T / (d / 2000)
                        thick = math.pi * (d / N) / 2 / 1000
                        area = s.LOAD_SHARE * N * face / 1000 * thick
                        tau = Ft / area / 1e6
                        root_d = (d - 1.25 * d / N) / 1000
                        tau_root = 16 * T / (math.pi * root_d ** 3) / 1e6
                        self.assertGreaterEqual(tau_allow / tau, target - 0.02)
                        self.assertGreaterEqual(tau_allow / tau_root, target - 0.02)

    def test_tire_radii(self):
        self.assertAlmostEqual(s.tire_radius_m(215, 60, 18), 0.3576, places=4)
        self.assertAlmostEqual(s.tire_radius_m(225, 60, 21), 0.4017, places=4)

    def test_needs_measurement_flags_present(self):
        self.assertEqual(RES["quick_click_cycle_time"], "needs_measurement")
        self.assertEqual(RES["siox_cycle_life"], "needs_measurement")
        for v in RES["results"].values():
            self.assertTrue(v["energy"]["excluded_needs_measurement"])

    def test_no_dash_characters_in_outputs(self):
        for fn in os.listdir(os.path.join(s.RUN)):
            p = os.path.join(s.RUN, fn)
            if os.path.isfile(p) and fn.endswith((".md", ".txt", ".json", ".csv")):
                t = open(p, encoding="utf-8", errors="ignore").read()
                self.assertNotIn("\u2014", t, fn); self.assertNotIn("\u2013", t, fn)

if __name__ == "__main__":
    unittest.main(verbosity=2)

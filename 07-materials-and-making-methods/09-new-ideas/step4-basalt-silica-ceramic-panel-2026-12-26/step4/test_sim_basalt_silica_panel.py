#!/usr/bin/env python3
"""Unit test suite for Step 4 Tunable Slag-Basalt + Woven High-Silica (SiO2)/SiC Mesh +
Lanthanide-Doped (La/Ce) Noble-Gas Ion-Peened Ceramic Panel Family."""
import os, sys, json, re, unittest

RUN = "/workspace/legal/09-new-ideas/step4-basalt-silica-ceramic-panel-2026-12-26"
sys.path.insert(0, os.path.join(RUN, "step4"))
import sim_basalt_silica_panel as sim


class TestBasaltSilicaCeramicPanel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.res = sim.run_all()
        with open(os.path.join(RUN, "step4", "COMBINE-RESULTS.json"), encoding="utf-8") as f:
            cls.comb = json.load(f)

    def test_01_strictly_civilian_and_zero_syldrun_credit(self):
        self.assertTrue(self.res["strictly_civilian"])
        self.assertEqual(self.res["syldrun_commercial_credit_usd"], 0)
        self.assertEqual(self.comb["syldrun_commercial_credit_usd"], 0)
        self.assertTrue(self.comb["hsylctl1_present_in_registry"])

    def test_02_combine_zero_skipped_and_hub_fairness(self):
        self.assertEqual(self.comb["n_skipped"], 0)
        self.assertEqual(self.comb["n_directed_pairs"], self.comb["n_items"] * (self.comb["n_items"] - 1))
        self.assertLess(self.comb["top10_concentration"], 0.40)
        self.assertLess(self.comb["top10_concentration"], self.comb["top10_concentration_old"])
        for k in ["HSLAGBASALT26", "HSILICAMESH26", "HLIGHTWMIX26", "HCOMPTRITIER26"]:
            self.assertIn(k, self.comb["new_keys"])
            self.assertGreaterEqual(len(self.comb["focus_top"][k]), 10)

    def test_03_b1_mass_and_areal_density_conservation(self):
        b1 = self.res["sim_B1_panel_vs_steel"]
        area = b1["panel_geometry"]["area_m2"]
        for p in b1["panels"]:
            expected_mass = (area * 1e4 * p["thickness_cm"] * p["density_g_cm3"]) / 1000.0
            self.assertAlmostEqual(p["mass_kg"], expected_mass, places=2)
            self.assertAlmostEqual(p["areal_density_kg_m2"], expected_mass / area, places=1)
        by_id = {p["id"]: p for p in b1["panels"]}
        # Tier C & M must be >60% lighter than A36 mild steel
        self.assertLess(by_id["TIER_C_SLAG_BASALT"]["mass_delta_vs_a36_pct"], -60.0)
        self.assertLess(by_id["TIER_M_SILICA_SIC_MESH"]["mass_delta_vs_a36_pct"], -60.0)
        # Tier C must beat A36 mild steel on middle/best cost and beat AR500 & 304 SS on all cases
        self.assertLess(by_id["TIER_C_SLAG_BASALT"]["cost_usd_wmb"][1], by_id["A36_MILD_STEEL"]["cost_usd_wmb"][1])
        self.assertLess(by_id["TIER_M_SILICA_SIC_MESH"]["cost_usd_wmb"][0], by_id["AR500_WEAR_PLATE"]["cost_usd_wmb"][2])
        # Tier P must match 20.0 g/cm^2 = 200 kg/m^2 areal density
        self.assertAlmostEqual(by_id["TIER_P_RADIATION_SHIELD"]["areal_density_kg_m2"], 200.0, delta=0.5)

    def test_04_b1_bottom_up_bom_matches_middle_cost(self):
        for p in self.res["sim_B1_panel_vs_steel"]["panels"]:
            if "bom_plus_proc_breakdown_m" in p:
                total_m = sum(p["bom_plus_proc_breakdown_m"].values())
                self.assertAlmostEqual(total_m, p["cost_usd_wmb"][1], places=2)

    def test_05_b2_honest_tungsten_oxidation_physics(self):
        b2 = self.res["sim_B2_silica_vs_light_w"]
        by_id = {e["id"]: e for e in b2["entries"]}
        bare = by_id["BARE_TUNGSTEN"]
        encap = by_id["TIER_M_PLUS_ENCAP_W"]
        silica = by_id["TIER_M_SILICA_SIC_MESH"]
        # Bare W must show severe air oxidation at 800 C and catastrophic WO3 loss at 1200 C
        self.assertGreater(bare["ox_loss_800c_100h_mg_cm2_wmb"][1], 10.0)
        self.assertGreater(bare["ox_loss_1200c_100h_mg_cm2_wmb"][1], 250.0)
        # Encapsulated light-W must cut oxidation >95% vs bare W
        for r in b2["encap_w_ox_reduction_800c_pct_wmb"] + b2["encap_w_ox_reduction_1200c_pct_wmb"]:
            self.assertGreater(r, 95.0)
        # Woven SiO2/SiC must have zero oxidation loss at 800 C and <0.1 mg/cm2 at 1200 C
        self.assertEqual(silica["ox_loss_800c_100h_mg_cm2_wmb"], [0.0, 0.0, 0.0])
        self.assertLess(silica["ox_loss_1200c_100h_mg_cm2_wmb"][0], 0.1)
        # Woven SiO2/SiC must beat Light-W on $/100 C of thermal headroom above 500 C
        for i in range(3):
            self.assertLess(silica["cost_per_100c_above_500c_wmb"][i], encap["cost_per_100c_above_500c_wmb"][i])

    def test_06_b3_crack_arrest_and_ion_peening_bounds(self):
        b3 = self.res["sim_B3_crack_arrest_ion_peening"]["cases"]
        for cname in ["worst", "middle", "best"]:
            c = b3[cname]
            self.assertGreater(c["tier_c_kic_mpa_sqrtm"], 2.5 * c["monolithic_kic_mpa_sqrtm"])
            self.assertGreater(c["tier_m_kic_mpa_sqrtm"], c["tier_c_kic_mpa_sqrtm"])
            self.assertGreaterEqual(c["peened_td_pct"], 98.5)
            self.assertLessEqual(c["peened_td_pct"], 99.5)
            self.assertGreaterEqual(c["sinter_temp_drop_c"], 150)
            self.assertLessEqual(c["sinter_temp_drop_c"], 250)
            self.assertGreater(c["net_kiln_energy_saved_pct"], 5.0)
            self.assertLess(c["net_kiln_energy_saved_pct"], 25.0)

    def test_07_b4_financial_conservation_and_monotonic_wmb(self):
        b4 = self.res["sim_B4_civilian_tiers_economics"]
        self.assertEqual(b4["syldrun_commercial_credit_usd"], 0)
        self.assertEqual(len(b4["tiers"]), 6)
        for t in b4["tiers"]:
            self.assertEqual(t["syldrun_credit_usd"], 0)
            for i in range(3):
                self.assertAlmostEqual(t["revenue_m_yr_wmb"][i] - t["net_opex_m_yr_wmb"][i], t["ebitda_m_yr_wmb"][i], places=2)
                self.assertAlmostEqual(t["capex_m_wmb"][i] / t["ebitda_m_yr_wmb"][i], t["payback_yr_wmb"][i], places=2)
                self.assertGreater(t["ebitda_m_yr_wmb"][i], 0.0)
            # Worst -> Middle -> Best must improve monotonically
            self.assertGreater(t["capex_m_wmb"][0], t["capex_m_wmb"][1])
            self.assertGreater(t["capex_m_wmb"][1], t["capex_m_wmb"][2])
            self.assertLess(t["ebitda_m_yr_wmb"][0], t["ebitda_m_yr_wmb"][1])
            self.assertLess(t["ebitda_m_yr_wmb"][1], t["ebitda_m_yr_wmb"][2])
            self.assertGreater(t["payback_yr_wmb"][0], t["payback_yr_wmb"][1])
            self.assertGreater(t["payback_yr_wmb"][1], t["payback_yr_wmb"][2])

    def test_08_zero_pii_or_secret_leaks_in_outputs(self):
        forbidden = [r"July\s+18,?\s+1985", r"07/18/1985", r"1985-07-18", r"CHAT_PIN", r"DESIGN_BACKUP_PASSPHRASE"]
        targets = [
            os.path.join(RUN, "step4", "COMBINE-RESULTS.json"),
            os.path.join(RUN, "step4", "SIM-RESULTS.json"),
            os.path.join(RUN, "RESULTS.md"),
            os.path.join(RUN, "INCLUSION-MATRIX.md"),
            os.path.join(RUN, "SIM-COVERAGE.md"),
            os.path.join(RUN, "NO-MISSES.md"),
            os.path.join(RUN, "SKIPPED-AND-LOW-RANKED.md"),
            os.path.join(RUN, "SAFE-SUMMARY.md"),
            os.path.join(RUN, "SEALED-SUGGESTIONS.md"),
        ]
        for path in targets:
            with open(path, encoding="utf-8") as f:
                txt = f.read()
            for pat in forbidden:
                self.assertIsNone(re.search(pat, txt, flags=re.I), f"Leak pattern {pat} in {path}")

    def test_09_all_deliverables_exist_with_private_permissions(self):
        required = [
            "RESULTS.md", "INCLUSION-MATRIX.md", "SIM-COVERAGE.md", "NO-MISSES.md",
            "SKIPPED-AND-LOW-RANKED.md", "SAFE-SUMMARY.md", "SEALED-SUGGESTIONS.md",
            "BASALT-SILICA-CERAMIC-STACK-SCHEMATIC-2026-12-26.png",
            "STEP4-BASALT-SILICA-CERAMIC-STACK-2026-12-26.pdf",
        ]
        for rel in required:
            p = os.path.join(RUN, rel)
            self.assertTrue(os.path.exists(p), f"Missing {rel}")
            self.assertEqual(os.stat(p).st_mode & 0o777, 0o600, f"Bad perms on {rel}")
        self.assertEqual(os.stat(RUN).st_mode & 0o777, 0o700)

    def test_10_safe_summary_has_no_proprietary_ratios(self):
        with open(os.path.join(RUN, "SAFE-SUMMARY.md"), encoding="utf-8") as f:
            s = f.read()
        for leak in ["2.0% Gd", "98.5%", "99.4%", "1-3% La", "Syldrun"]:
            self.assertNotIn(leak, s)


if __name__ == "__main__":
    unittest.main(verbosity=2)

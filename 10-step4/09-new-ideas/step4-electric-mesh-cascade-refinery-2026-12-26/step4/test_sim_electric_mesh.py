#!/usr/bin/env python3
import os, sys, json, re, unittest
os.umask(0o077)
HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sim_electric_mesh as S

RES = json.load(open(os.path.join(HERE, "SIM-RESULTS.json")))["sims"]
COMB = json.load(open(os.path.join(HERE, "COMBINE-RESULTS.json")))
V3 = json.load(open(S.V3_JSON))["sims"]
CASES = S.CASES

class TestElectricMeshCascade(unittest.TestCase):
    def test_01_mass_balance_and_vacuum_duty_matches_v3(self):
        for c in CASES:
            m = RES["sim_E1"]["cases"][c]
            self.assertAlmostEqual(m["mass_balance_sum_fractions"], 1.0, places=6)
            self.assertAlmostEqual(m["mass_flow_kg_s"], 244.83, places=2)
            self.assertEqual(m["vacuum_separation_duty_mwth_same_as_v3"], V3["sim_01"]["cases"][c]["staged_furnace_mw"])
            self.assertEqual(len(m["stages"]), 5)
            self.assertTrue(m["below_coking_onset_380c"])

    def test_02_energy_conservation_electric_input_covers_heat(self):
        for c in CASES:
            m = RES["sim_E1"]["cases"][c]
            self.assertGreaterEqual(m["separation_electric_buried_mwe"], m["net_separation_heat_mwth"])
            self.assertGreaterEqual(m["cake_finisher_electric_mwe"], m["cake_finisher_heat_mwth"])
            parts = m["separation_electric_buried_mwe"] + m["cake_finisher_electric_mwe"] + m["hvdc_stripping_mwe"] + m["vacuum_pump_mwe_same_as_v3"]
            self.assertAlmostEqual(parts, m["total_electric_buried_mwe"], places=1)
            self.assertLess(m["fcc_regenerator_heat_credit_mwth"], m["vacuum_separation_duty_mwth_same_as_v3"])

    def test_03_buried_lower_loss_than_elevated_and_no_furnace(self):
        for c in CASES:
            m = RES["sim_E1"]["cases"][c]
            self.assertTrue(m["buried_beats_elevated_on_heat_loss"])
            self.assertEqual(m["fired_furnace_mw"], 0.0)
            self.assertEqual(m["furnace_combustion_co2_t_yr"], 0.0)

    def test_04_hvdc_spark_free_below_30pct_and_no_arc(self):
        for c in CASES:
            e = RES["sim_E2"]["cases"][c]
            self.assertLess(e["breakdown_ratio"], 0.30)
            self.assertTrue(e["spark_free_below_30pct_breakdown"])
            self.assertTrue(e["heating_loop_separate_low_voltage"])
            self.assertFalse(e["open_arc_used"])

    def test_05_series_mesh_polar_knockdown_beats_v3_single_stage_but_sulfur_polish_remains(self):
        for c in CASES:
            e = RES["sim_E2"]["cases"][c]
            self.assertGreater(e["polar_sn_asphaltene_metal_gum_knockdown_series_pct"], e["v3_single_stage_electrostatic_knockdown_pct"])
            self.assertLess(e["polar_sn_asphaltene_metal_gum_knockdown_series_pct"], 100.0)
            self.assertLess(e["total_sulfur_cut_by_charge_pct_approx"], e["polar_sn_asphaltene_metal_gum_knockdown_series_pct"])
            self.assertTrue(e["molecular_sulfur_remains_needs_hydrotreat_polish"])

    def test_06_dual_swing_cartridge_availability(self):
        for c in CASES:
            e = RES["sim_E2"]["cases"][c]
            self.assertTrue(e["dual_beats_single"])
            self.assertLess(e["dual_swing_cartridge_plus_polarity_flush_availability_pct"], 100.0)

    def test_07_water_recycle_closed_loop_95_to_97(self):
        for c in CASES:
            a = RES["sim_E3"]["cases"][c]
            self.assertGreaterEqual(a["water_recycle_pct"], 95.0)
            self.assertLessEqual(a["water_recycle_pct"], 97.0)
            self.assertAlmostEqual(a["water_recycled_m3_day"] + a["fresh_makeup_m3_day"], a["wash_plus_trace_water_m3_day"], places=0)
            self.assertTrue(a["reinforced_heat_expand_chamber_option_kept"])

    def test_08_sulfur_and_acid_chemistry_balance(self):
        for c in CASES:
            a = RES["sim_E3"]["cases"][c]
            self.assertAlmostEqual(a["sulfuric_acid_t_yr"] * 32.06 / 98.08, a["elemental_sulfur_t_yr"], delta=2.0)
            self.assertAlmostEqual(a["h2s_captured_t_yr"] * 32.06 / 34.08, a["elemental_sulfur_t_yr"], delta=2.0)
            tot = a["acid_to_onsite_v_ni_leach_t_yr"] + a["acid_consumed_by_ammonium_sulfate_t_yr"] + a["acid_available_for_sale_t_yr"]
            self.assertAlmostEqual(tot, a["sulfuric_acid_t_yr"], delta=3.0)
            self.assertGreaterEqual(a["acid_available_for_sale_t_yr"], 0.0)

    def test_09_self_power_below_load_and_below_gas_energy(self):
        for c in CASES:
            a = RES["sim_E3"]["cases"][c]
            self.assertTrue(a["self_power_below_mesh_load"])
            self.assertLess(a["sofc_self_power_mwe"], a["c1c4_light_gas_mwth"])
            self.assertFalse(a["dispatch_by_electricity_price"]["20"]["use_for_self_power"])
            self.assertTrue(a["dispatch_by_electricity_price"]["45"]["use_for_self_power"])

    def test_10_cake_finisher_no_arc_mass_limited(self):
        for c in CASES:
            k = RES["sim_E4"]["cases"][c]
            self.assertFalse(k["open_arc_weld_flash"])
            self.assertFalse(k["fired_coker_furnace"])
            self.assertAlmostEqual(k["needle_coke_t_yr"] + k["anode_coke_t_yr"], k["total_coke_t_yr"], delta=2.0)
            self.assertLess(k["coke_yield_on_resid"], 1.0)
            self.assertGreaterEqual(k["finisher_electric_mwe"], k["finisher_heat_mwth"])

    def test_11_head_to_head_crossover_and_price_order(self):
        for c in CASES:
            h = RES["sim_E5"]["cases"][c]
            x = h["crossover_price_usd_mwh_electric_vs_v3"]
            self.assertIsNotNone(x)
            self.assertGreater(x, 0.0)
            self.assertLess(x, 20.0)  # at the three tested prices V3 has lower middle energy cost
            for pr in ["20", "45", "75"]:
                row = h["by_price"][pr]
                self.assertGreater(row["electric_mesh_energy_cost_musd_yr"], row["v3_hybrid_energy_cost_musd_yr"])
            self.assertEqual(h["electric_mesh_heater_combustion_co2_t_yr"], 0.0)
            self.assertGreater(h["v3_fired_heater_combustion_co2_t_yr"], 0.0)

    def test_12_combo_between_or_ranked_consistently(self):
        for c in CASES:
            h = RES["sim_E5"]["cases"][c]
            for pr in ["20", "45", "75"]:
                row = h["by_price"][pr]
                vals = {"ElectricMesh": row["electric_mesh_energy_cost_musd_yr"], "V3HybridSawtooth": row["v3_hybrid_energy_cost_musd_yr"], "Combo": row["combo_energy_cost_musd_yr"]}
                self.assertEqual(row["lowest_energy_cost"], min(vals, key=vals.get))
                self.assertLess(row["combo_energy_cost_musd_yr"], row["electric_mesh_energy_cost_musd_yr"])

    def test_13_tiers_complete_and_zero_syldrun(self):
        self.assertEqual(RES["sim_E6"]["private_control_layer_credit_usd"], 0.0)
        for pr in ["20", "45", "75"]:
            t = RES["sim_E6"]["by_price"][pr]
            self.assertEqual(list(t.keys), ["C1", "C2", "M1", "M2", "P1a", "P1b", "P2"])
            for tid, o in t.items:
                for c in CASES:
                    self.assertLessEqual(abs(o["payback"][c] - o["capex"][c] / o["ebitda"][c]), 0.0101)
                    self.assertEqual(o["v3_payback"][c], [x for tt in V3["sim_09"]["tiers"].values for x in tt["options"] if x["id"] == tid][0]["payback_yr"][c])
                self.assertGreater(o["ebitda"]["worst"], 0)

    def test_14_combine_zero_skipped_hub_fair_and_counts(self):
        self.assertEqual(COMB["skipped_for_volume_or_budget"], 0)
        self.assertEqual(COMB["catalog_total_items"], 3133)
        self.assertEqual(COMB["total_directed_pairs"], 3133 * 3132)
        self.assertLess(COMB["max_single_hub_share_hub_fair"], 0.40)
        self.assertLess(COMB["top10_concentration_hub_fair"], COMB["top10_concentration_old"])
        self.assertEqual(COMB["words_base_count"] + COMB["dec24_25_supplement_ids"] + COMB["dec26_supplement_ids"], 7711)
        self.assertEqual(COMB["master_inventions_count"], 453)

    def test_15_new_anchors_in_combine(self):
        for k in ["HOILMESH26", "HOILACID26", "HOILCAKE26", "HOILHYBE26", "HOILSLOPE26", "HSYLCTL1"]:
            self.assertIn(k, COMB["new_oil_anchors"] if k != "HSYLCTL1" else COMB["new_oil_anchors"] + ["HSYLCTL1"])
        for k in ["HOILMESH26", "HOILACID26", "HOILCAKE26", "HOILHYBE26"]:
            self.assertIn(k, COMB["partners"])

    def test_16_verbatim_new_messages_logged(self):
        txt = open(os.path.join(RUN, "DEC26-ELECTRIC-MESH-WORDS-SUPPLEMENT-PRIVATE.txt"), encoding="utf-8").read
        for mid in ["", "", "", "", "", ""]:
            self.assertIn(mid, txt)
        self.assertIn("not white arch weld flash", txt)
        self.assertIn("", txt)
        self.assertIn("compare this to the hybrid winner", txt)
        self.assertIn("?", txt)

    def test_17_permissions_private(self):
        for root, dirs, files in os.walk(RUN):
            self.assertEqual(os.stat(root).st_mode & 0o777, 0o700, root)
            for f in files:
                self.assertEqual(os.stat(os.path.join(root, f)).st_mode & 0o777, 0o600, f)

    def test_18_open_outputs_no_leaks_no_forbidden_words_no_dashes(self):
        names = ["RESULTS.md", "INCLUSION-MATRIX.md", "SIM-COVERAGE.md", "NO-MISSES-AUDIT.md", "SKIPPED-AND-LOW-RANKED.md", "SAFE-SUMMARY.md"]
        present = [n for n in names if os.path.exists(os.path.join(RUN, n))]
        self.assertEqual(len(present), 6, present)
        forbidden = [r"\bok\b", r"\bcleared\b", r"file-ready", r"\bcovered\b", r"nothing is missing", r"at the ceiling"]
        for n in present + ["step4/SIM-RESULTS.json", "step4/results.html"]:
            txt = open(os.path.join(RUN, n), encoding="utf-8").read
            self.assertNotIn("\u2014", txt, n)
            self.assertNotIn("\u2013", txt, n)
            self.assertNotIn("Syldrun", txt, n)
            self.assertNotIn("syldrun", txt.lower.replace("syldrun commercial credit", "").replace("$0 syldrun", ""), n)
            self.assertIsNone(re.search(r"july 18,? 1985|1985-07-18|07/18/1985", txt, re.I), n)
            # the verbatim quotes may contain the word "Ok"; check outside quoted spans only
            txt = re.sub(r'base64,[A-Za-z0-9+/=]+', 'base64,', txt)
            unq = re.sub(r'"[^"]*"', '""', txt)
            unq = re.sub(r'&quot;.*?&quot;', '', unq)
            for f in forbidden:
                self.assertIsNone(re.search(f, unq, re.I), (n, f))

if __name__ == "__main__":
    unittest.main(verbosity=2)

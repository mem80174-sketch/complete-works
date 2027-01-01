#!/usr/bin/env python3
"""Unit tests for the Cybercab Step 4 physics sim (Dec 24, 2026)."""
import os, sys, unittest, json
os.umask(0o077)
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import sim_cybercab_physics as s

class T(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.res, cls.pick = s.run_physics()

    def test_cycle_lengths(self):
        self.assertEqual(len(s.CYC["city"]), 1370)
        self.assertEqual(len(s.CYC["hwy"]), 766)

    def test_cycle_distances(self):
        for c, mi in (("city", 7.4504), ("hwy", 10.2567)):
            v = s.CYC[c]; d = ((v[:-1] + v[1:]) / 2).sum() / 1609.344
            self.assertAlmostEqual(d, mi, places=3)

    def test_charging_efficiency(self):
        self.assertAlmostEqual(s.ETA_CHG, 47.6 / 53.365, places=9)
        self.assertTrue(0.89 < s.ETA_CHG < 0.895)

    def test_label_consistency(self):
        self.assertAlmostEqual(s.RECHARGE_KWH * 1000 / s.EPA_RANGE_MI, s.GAL_WH / 176, delta=0.3)
        self.assertAlmostEqual(1 / (0.55 / 185 + 0.45 / 166), 176, delta=0.1)

    def test_baseline_reproduced(self):
        for n, b in self.pick.items():
            e = s.evaluate(b, {}, s.ETA_CHG)
            self.assertAlmostEqual(e["mpge"]["city"], 185, delta=0.05)
            self.assertAlmostEqual(e["mpge"]["hwy"], 166, delta=0.05)
            self.assertAlmostEqual(e["mpge"]["comb"], 175.94, delta=0.05)

    def test_breakdown_sums_to_wall(self):
        for n, b in self.pick.items():
            bd = s.evaluate(b, {}, s.ETA_CHG)["breakdown_comb_dc"]
            parts = bd["inertia_accel_net_of_regen"] + bd["rolling"] + bd["aero"] + bd["aux_fsd_hvac"]
            self.assertAlmostEqual(parts, bd["dc_total"], places=6)
            self.assertAlmostEqual(bd["dc_total"] + bd["charging_loss"], bd["wall_total"], places=6)

    def test_no_over_unity(self):
        for n, b in self.pick.items():
            for key, v in self.res["tracks"][n].items():
                self.assertLessEqual(v["track1_eta_chg"], 1.0)
                self.assertLess(v["track1_mpge"]["comb"], self.res["charging_ceiling"]["mpge_if_charging_lossless"] + 1e-6)

    def test_worst_equals_baseline(self):
        for n in self.pick:
            for ch in ("wireless", "dc_plug"):
                self.assertAlmostEqual(self.res["tracks"][n][f"worst|{ch}"]["track1_mpge"]["comb"], 175.94, delta=0.05)

    def test_monotone_cases(self):
        for n in self.pick:
            for ch in ("wireless", "dc_plug"):
                w = self.res["tracks"][n][f"worst|{ch}"]["track1_mpge"]["comb"]
                m = self.res["tracks"][n][f"middle|{ch}"]["track1_mpge"]["comb"]
                b = self.res["tracks"][n][f"best|{ch}"]["track1_mpge"]["comb"]
                self.assertLessEqual(w, m); self.assertLessEqual(m, b)

    def test_pad_only_helps_wireless(self):
        for n in self.pick:
            for case in ("middle", "best"):
                w = self.res["tracks"][n][f"{case}|wireless"]["track1_mpge"]["comb"]
                d = self.res["tracks"][n][f"{case}|dc_plug"]["track1_mpge"]["comb"]
                self.assertGreaterEqual(w, d)

    def test_mass_monotone(self):
        b = self.pick["mid_aero"]
        base = s.evaluate(b, {}, s.ETA_CHG)["wall"]["comb"]
        lighter = s.evaluate(b, {"dm_kg": -10}, s.ETA_CHG)["wall"]["comb"]
        heavier = s.evaluate(b, {"dm_kg": 10}, s.ETA_CHG)["wall"]["comb"]
        self.assertLess(lighter, base); self.assertGreater(heavier, base)

    def test_lower_cda_lowers_energy(self):
        b = self.pick["mid_aero"]
        self.assertLess(s.evaluate(b, {"cda_factor": 0.95}, s.ETA_CHG)["wall"]["comb"], s.evaluate(b, {}, s.ETA_CHG)["wall"]["comb"])

    def test_track2_credited_equals_track1(self):
        for n in self.pick:
            for key, v in self.res["tracks"][n].items():
                self.assertEqual(v["track1_mpge"], v["track2_mpge_credited"])

    def test_200_gap(self):
        self.assertAlmostEqual(self.res["target_200"]["wall_wh_mi_for_200"], 168.5, places=3)
        for n in self.pick:
            self.assertLess(self.res["tracks"][n]["best|wireless"]["track1_mpge"]["comb"], 200)

if __name__ == "__main__":
    unittest.main(verbosity=1)

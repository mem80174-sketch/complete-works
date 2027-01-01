import unittest
from sim_catcher_v2 import (
    sim_split_arched_geometry,
    sim_optional_hexpad_mars_moon,
    sim_mars_mission_v2,
    sim_moon_mission_v2,
    sim_solar_orbital_tanker_t8163u,
    sim_fleet_economics_v2,
    sim_feedstock_mini_lander_t8164u,
)


class TestCatcherV2Sims(unittest.TestCase):
    def test_01_split_arch_plume_clearance_beats_closed_ring(self):
        r = sim_split_arched_geometry()
        for c in ["worst", "mid", "best"]:
            self.assertGreater(r["split_2half"][c]["plume_clearance_m"], r["closed_ring"][c]["plume_clearance_m"])
            self.assertGreaterEqual(r["split_3third"][c]["outer_heat_reduction_pct"], 55.0)

    def test_02_split_arch_augers_prevent_arch_spread_mars_and_moon(self):
        r = sim_split_arched_geometry()
        for topo in ["split_2half", "split_3third"]:
            for c in ["worst", "mid", "best"]:
                self.assertGreaterEqual(r[topo][c]["sf_spread_auger_mars"], 2.2)
                self.assertGreaterEqual(r[topo][c]["sf_spread_auger_moon"], 4.0)

    def test_03_split_arch_docking_reliability_beats_closed_ring(self):
        r = sim_split_arched_geometry()
        for c in ["worst", "mid", "best"]:
            self.assertGreater(r["split_3third"][c]["dock_reliability_pct"], r["split_2half"][c]["dock_reliability_pct"])
            self.assertGreater(r["split_2half"][c]["dock_reliability_pct"], r["closed_ring"][c]["dock_reliability_pct"])

    def test_04_split_arch_open_cargo_corridors(self):
        r = sim_split_arched_geometry()
        self.assertGreaterEqual(r["split_2half"]["mid"]["gap_width_gnd_m"], 8.0)
        self.assertGreaterEqual(r["split_3third"]["mid"]["gap_width_gnd_m"], 5.0)
        self.assertEqual(r["closed_ring"]["mid"]["gap_width_gnd_m"], 0.0)

    def test_05_split_arch_hex_tiles_lighter_than_closed_ring(self):
        r = sim_split_arched_geometry()
        self.assertLess(r["split_2half"]["mid"]["hex_tile_mass_kg"], r["closed_ring"]["mid"]["hex_tile_mass_kg"])
        self.assertLess(r["split_2half"]["mid"]["hex_tile_mass_kg"], 1200.0)

    def test_06_optional_hexpad_mars_pressure_drop(self):
        r = sim_optional_hexpad_mars_moon()
        for c in ["worst", "mid", "best"]:
            self.assertGreaterEqual(r[c]["mars_pressure_reduction_x"], 15.0)
        self.assertTrue(r["mid"]["mars_no_hexpad_initial_ok"])

    def test_07_optional_hexpad_moon_vacuum_pressure_drop(self):
        r = sim_optional_hexpad_mars_moon()
        for c in ["worst", "mid", "best"]:
            self.assertGreaterEqual(r[c]["moon_pressure_reduction_x"], 25.0)
            self.assertTrue(r[c]["moon_no_hexpad_single_ok"])

    def test_08_mars_single_starship_manifest_fits_one_third_bay(self):
        r = sim_mars_mission_v2()
        for c in ["worst", "mid", "best"]:
            self.assertGreaterEqual(r[c]["catcher_v2_manifest_t"], 15.0)
            self.assertLessEqual(r[c]["catcher_v2_manifest_t"], 35.0)
            self.assertLessEqual(r[c]["cargo_bay_vol_pct"], 36.0)

    def test_09_mars_honest_solo_direct_return_hits_thin_air_wall(self):
        r = sim_mars_mission_v2()
        self.assertFalse(r["worst"]["solo_direct_feasible"])
        self.assertFalse(r["mid"]["solo_direct_feasible"])
        self.assertGreater(r["mid"]["solo_heavy_entry_mass_t"], 550.0)
        self.assertGreater(r["mid"]["solo_prop_deficit_t"], 0.0)

    def test_10_mars_moon_slingshot_savings_honest_bounds(self):
        r = sim_mars_mission_v2()
        self.assertGreaterEqual(r["worst"]["moon_slingshot_save_mps"], 150.0)
        self.assertLessEqual(r["best"]["moon_slingshot_save_mps"], 450.0)

    def test_11_mars_mor_2ship_trip1_zero_isru_works(self):
        r = sim_mars_mission_v2()
        self.assertTrue(r["mid"]["mor_2ship_trip1_feasible"])
        self.assertTrue(r["best"]["mor_2ship_trip1_feasible"])
        self.assertGreaterEqual(r["mid"]["mor_tei_prop_from_solar_tanker_t"], 60.0)
        self.assertLessEqual(r["mid"]["mor_tei_prop_from_solar_tanker_t"], 140.0)

    def test_12_moon_solo_trip1_roundtrip_works_all_cases(self):
        r = sim_moon_mission_v2()
        for c in ["worst", "mid", "best"]:
            self.assertTrue(r[c]["solo_trip1_roundtrip_feasible"])
            self.assertLessEqual(r[c]["total_catcher_v2_llo_t"], 25.0)
            self.assertLessEqual(r[c]["tank_utilization_pct"], 35.0)

    def test_13_solar_tanker_zbo_feasible_mars_and_moon(self):
        r = sim_solar_orbital_tanker_t8163u()
        self.assertTrue(r["mars_orbit"]["mid"]["zbo_zero_boiloff_feasible"])
        self.assertTrue(r["mars_orbit"]["best"]["zbo_zero_boiloff_feasible"])
        for c in ["worst", "mid", "best"]:
            self.assertTrue(r["lunar_orbit"][c]["zbo_zero_boiloff_feasible"])

    def test_14_solar_tanker_propellant_processor_conservation_of_mass(self):
        r = sim_solar_orbital_tanker_t8163u()
        for body in ["mars_orbit", "lunar_orbit"]:
            for c in ["mid", "best"]:
                self.assertGreater(r[body][c]["hydrolox_from_water_t_yr"], 0.0)
                self.assertGreater(r[body][c]["methalox_from_feedstock_t_yr"], 0.0)
                self.assertGreater(r[body][c]["tierP_heliomesh_methalox_t_yr"], r[body][c]["methalox_from_feedstock_t_yr"])
                self.assertIn("0 fuel created from vacuum", r[body][c]["mass_conservation_note"])

    def test_15_solar_tanker_electric_station_keeping_low_prop(self):
        r = sim_solar_orbital_tanker_t8163u()
        for body in ["mars_orbit", "lunar_orbit"]:
            for c in ["worst", "mid", "best"]:
                self.assertGreaterEqual(r[body][c]["ep_sk_prop_t_yr"], 0.1)
                self.assertLessEqual(r[body][c]["ep_sk_prop_t_yr"], 2.0)

    def test_16_fleet_economics_legs_win_at_1_catcher_wins_at_10_and_100(self):
        r = sim_fleet_economics_v2()
        for c in ["worst", "mid", "best"]:
            self.assertLess(r[c]["mars_net_mass_saved_t"]["n_1"], 0.0)
            self.assertLess(r[c]["moon_net_mass_saved_t"]["n_1"], 0.0)
            self.assertGreater(r[c]["mars_net_mass_saved_t"]["n_10"], 0.0)
            self.assertGreater(r[c]["moon_net_mass_saved_t"]["n_10"], 0.0)
            self.assertGreaterEqual(r[c]["mars_net_mass_saved_t"]["n_100"], 320.0)
            self.assertGreaterEqual(r[c]["moon_net_mass_saved_t"]["n_100"], 320.0)


    def test_17_mini_lander_moon_hydrolox_net_positive_vs_methalox_negative(self):
        r = sim_feedstock_mini_lander_t8164u()
        self.assertGreater(r["mid"]["moon_hydrolox_net_surplus_t"], 0.0)
        self.assertGreater(r["best"]["moon_hydrolox_net_surplus_t"], 5.0)
        self.assertLess(r["mid"]["moon_methalox_net_surplus_t"], 0.0)
        self.assertGreater(r["mid"]["moon_surface_refueled_net_t"], 25.0)

    def test_18_mini_lander_mars_dry_haul_honest_negative_vs_isru_positive(self):
        r = sim_feedstock_mini_lander_t8164u()
        for c in ["worst", "mid", "best"]:
            self.assertTrue(r[c]["mars_dry_haul_net_negative"])
            self.assertGreater(r[c]["mars_isru_base_shuttle_net_t"], 10.0)

    def test_19_mini_lander_phobos_hopper_high_net_positive(self):
        r = sim_feedstock_mini_lander_t8164u()
        for c in ["worst", "mid", "best"]:
            self.assertGreater(r[c]["phobos_hopper_net_feedstock_t"], 14.0)
            self.assertGreaterEqual(r[c]["phobos_hopper_net_ratio"], 0.75)


if __name__ == "__main__":
    unittest.main(verbosity=2)

import unittest
import sim_catcher_v5 as sim
import sim_catcher_v5 as sim
from sim_catcher_v5 import (
    sim_split_arched_geometry,
    sim_optional_hexpad_mars_moon,
    sim_mars_mission_v2,
    sim_moon_mission_v2,
    sim_solar_orbital_tanker_t8163u,
    sim_fleet_economics_v2,
    sim_feedstock_mini_lander_t8164u,
    sim_trip1_regolith_builders_t8166u,
    sim_tier_manifests_v3,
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




class TestCatcherV21(unittest.TestCase):
    def test_20_trip1_builders_fit_spare_margin(self):
        r = sim_trip1_regolith_builders_t8166u()
        for c in ["worst", "mid", "best"]:
            self.assertTrue(r[c]["kits_fit_spare_margin"])

    def test_21_trip1_builders_mars_window_honest(self):
        # Honest result: at 5-15 kW only the best (small, thin, low-energy) sintered shell fits 760 sols.
        r = sim_trip1_regolith_builders_t8166u()
        self.assertFalse(r["worst"]["P_Now"]["mars_fits_760_sol_window"])
        self.assertFalse(r["mid"]["P_Now"]["mars_fits_760_sol_window"])
        self.assertFalse(r["mid"]["P_Full"]["mars_fits_760_sol_window"])
        self.assertTrue(r["best"]["P_Now"]["mars_fits_760_sol_window"])
        self.assertTrue(r["best"]["P_Full"]["mars_fits_760_sol_window"])

    def test_25_loose_regolith_cover_fits_window(self):
        r = sim_trip1_regolith_builders_t8166u()
        for c in ["worst", "mid", "best"]:
            for tier in ["P_Now", "P_Full"]:
                self.assertLess(r[c][tier]["mars_loose_cover_sols"], r[c][tier]["mars_print_sols"])
        self.assertLessEqual(r["mid"]["P_Now"]["mars_loose_cover_sols"], 760.0)

    def test_26_moon_single_sunlit_window_not_enough_for_sintered_shell(self):
        r = sim_trip1_regolith_builders_t8166u()
        for c in ["worst", "mid", "best"]:
            self.assertFalse(r[c]["P_Now"]["moon_fits_one_sunlit_window"])

    def test_22_trip1_builders_full_not_slower_than_now(self):
        r = sim_trip1_regolith_builders_t8166u()
        for c in ["worst", "mid", "best"]:
            self.assertLessEqual(r[c]["P_Full"]["mars_print_sols"], r[c]["P_Now"]["mars_print_sols"])

    def test_23_shell_mass_energy_positive_and_ordered(self):
        r = sim_trip1_regolith_builders_t8166u()
        self.assertGreater(r["worst"]["shell_mass_t"], r["mid"]["shell_mass_t"])
        self.assertGreater(r["mid"]["shell_mass_t"], r["best"]["shell_mass_t"])
        for c in ["worst", "mid", "best"]:
            self.assertGreater(r[c]["sinter_energy_MWh"], 0.0)

    def test_24_tier_manifests_fit_and_split(self):
        r = sim_tier_manifests_v3()
        self.assertEqual(set(r), {"C_NASA", "M_Military", "P_Now", "P_Full"})
        for t in r:
            for c in ["worst", "mid", "best"]:
                self.assertTrue(r[t][f"fits_{c}_margin"], (t, c))



    def test_27_dual_unloading_arch_cable_hoist_passes(self):
        r = sim.sim_dual_trip1_unloading_t8170u()
        for c in ("worst", "mid", "best"):
            for body in ("mars", "moon"):
                b = r[c][body]
                self.assertGreaterEqual(b["hoist_cable_sf"], 4.0)
                self.assertGreater(b["hoist_power_kW"], 0.0)
                self.assertLess(b["hoist_cycle_min"], 15.0)

    def test_28_dual_unloading_screw_jack_ship_lowering_passes(self):
        r = sim.sim_dual_trip1_unloading_t8170u()
        for c in ("worst", "mid", "best"):
            for body in ("mars", "moon"):
                b = r[c][body]
                self.assertTrue(b["passes_all_safety_factors"])
                self.assertTrue(b["jack_self_locking_acme"])
                self.assertGreaterEqual(b["column_buckling_sf"], 3.0)
                self.assertGreaterEqual(b["tipping_sf_during_lowering"], 3.5)
                self.assertLess(b["jack_stroke_time_min"], 12.0)

    def test_29_mars_ship_weight_reduced_by_038g(self):
        r = sim.sim_dual_trip1_unloading_t8170u()["mid"]["mars"]
        self.assertGreater(r["ship_weight_earth_tforce"], 55.0)
        self.assertLess(r["ship_weight_earth_tforce"], 75.0)
        self.assertLess(r["per_pod_earth_tforce"], 16.0)

    def test_30_compacted_crust_cuts_sinter_mass_and_energy(self):
        r = sim.sim_compacted_crust_habitat_t8172u()
        for c in ("worst", "mid", "best"):
            self.assertGreater(r[c]["sinter_mass_reduction_pct"], 80.0)
            self.assertGreater(r[c]["energy_reduction_pct"], 80.0)
            self.assertGreaterEqual(r[c]["target_proctor_pct"], 85.0)

    def test_31_compacted_crust_mars_passes_760_sols_all_cases(self):
        r = sim.sim_compacted_crust_habitat_t8172u()
        for c in ("worst", "mid", "best"):
            for tier in ("P_Now", "P_Full"):
                self.assertTrue(r[c][tier]["mars_fits_760_sols"], f"Failed Mars 760-sol on {c}/{tier}")
                self.assertGreater(r[c][tier]["mars_schedule_margin_sols"], 0.0)

    def test_32_compacted_crust_moon_with_night_storage_passes(self):
        r = sim.sim_compacted_crust_habitat_t8172u()
        for c in ("worst", "mid", "best"):
            for tier in ("P_Now", "P_Full"):
                self.assertTrue(r[c][tier]["moon_fits_within_1_yr"], f"Failed Moon 1-yr on {c}/{tier}")

    def test_33_shift_rotating_builders_cuts_peak_power_and_extends_battery(self):
        r = sim.sim_shift_rotating_builders_t8171u()
        for c in ("worst", "mid", "best"):
            self.assertGreater(r[c]["peak_power_reduction_pct"], 45.0)
            self.assertEqual(r[c]["actuator_thermal_duty_pct"], 50.0)
            self.assertGreater(r[c]["battery_life_multiplier"], 1.5)
            self.assertGreater(r[c]["full_shift_availability_prob"], 0.99)

    def test_34_all_4_locked_tier_manifests_fit_one_starship(self):
        r = sim.sim_tier_manifests_v4_locked()
        self.assertEqual(set(r.keys()), {"Tier_C_NASA", "Tier_M_Military", "Tier_P_Now_SpaceX", "Tier_P_Full_SpaceX"})
        for k, v in r.items():
            self.assertTrue(v["mars_fits_one_starship"], f"{k} Mars exceeds 100 t")
            self.assertTrue(v["moon_fits_one_starship"], f"{k} Moon exceeds 100 t")
            self.assertGreater(v["mars_spare_of_100t_t"], 50.0)
            self.assertGreater(v["moon_spare_of_100t_t"], 55.0)



class TestBuilderLoadoutsAndMedicsV5(unittest.TestCase):
    def setUp(self):
        self.loadouts = sim.sim_builder_modular_loadouts_t8178u()
        self.medics = sim.sim_medic_repair_bots_t8176u_t8177u()
        self.man5 = sim.sim_tier_manifests_v5_locked()

    def test_35_builder_loadouts_all_cases_pass_payload_margin(self):
        for c in ("worst", "mid", "best"):
            self.assertTrue(self.loadouts[c]["passes_payload_margin"])
            self.assertTrue(self.loadouts[c]["shared_coupler_with_medics"])

    def test_36_builder_loadout_components_sum_exactly(self):
        for c in ("worst", "mid", "best"):
            s = sum(self.loadouts[c]["components_kg"].values())
            self.assertAlmostEqual(s, self.loadouts[c]["per_bot_loadout_kg"], places=1)

    def test_37_builder_loadout_gravity_scaling_moon_less_than_mars(self):
        for c in ("worst", "mid", "best"):
            self.assertLess(self.loadouts[c]["loadout_weight_moon_N"], self.loadouts[c]["loadout_weight_mars_N"])

    def test_38_builder_swap_battery_runtime_positive_and_monotonic(self):
        self.assertLess(self.loadouts["worst"]["pack_mech_runtime_h"], self.loadouts["mid"]["pack_mech_runtime_h"])
        self.assertLess(self.loadouts["mid"]["pack_mech_runtime_h"], self.loadouts["best"]["pack_mech_runtime_h"])

    def test_39_medic_counts_and_arms_match_inventor_spec(self):
        self.assertEqual(self.medics["worst"]["n_medics"], 1)
        self.assertEqual(self.medics["mid"]["n_medics"], 2)
        self.assertEqual(self.medics["best"]["n_medics"], 3)
        for c in ("worst", "mid", "best"):
            self.assertGreaterEqual(self.medics[c]["articulated_arms_per_medic"], 1)
            self.assertGreaterEqual(self.medics[c]["carried_tools_spares_kg_per_medic"], 40.0)

    def test_40_mutual_medic_repair_eliminates_single_point_of_failure(self):
        self.assertFalse(self.medics["worst"]["mutual_medic_to_medic_repair"])
        self.assertTrue(self.medics["mid"]["mutual_medic_to_medic_repair"])
        self.assertTrue(self.medics["best"]["mutual_medic_to_medic_repair"])
        self.assertGreater(self.medics["mid"]["medic_fleet_availability_pct"], self.medics["worst"]["medic_fleet_availability_pct"] + 40.0)

    def test_41_medics_substantially_improve_300sol_fleet_uptime_and_stay_below_100pct(self):
        for c in ("worst", "mid", "best"):
            self.assertGreater(self.medics[c]["with_medic_300sol_avail_pct"], self.medics[c]["no_medic_300sol_avg_avail_pct"] + 25.0)
            self.assertLess(self.medics[c]["with_medic_300sol_avail_pct"], 100.0)

    def test_42_medic_spares_pallet_has_positive_margin(self):
        for c in ("worst", "mid", "best"):
            self.assertGreater(self.medics[c]["spares_pallet_margin_t"], 0.0)

    def test_43_medic_off_shift_power_under_5pct_solar(self):
        for c in ("worst", "mid", "best"):
            self.assertLessEqual(self.medics[c]["off_shift_power_pct_solar"], 5.0)
            self.assertTrue(self.medics[c]["passes_all_checks"])

    def test_44_medic_spider_track_lighter_than_existing_track(self):
        for c in ("worst", "mid", "best"):
            self.assertLess(self.medics[c]["total_medic_system_spider_t"], self.medics[c]["total_medic_system_existing_t"])

    def test_45_all_four_v5_manifests_fit_single_100t_starship_with_over_50t_spare(self):
        for k, m in self.man5.items():
            self.assertTrue(m["mars_fits_one_starship"], k)
            self.assertTrue(m["moon_fits_one_starship"], k)
            self.assertGreaterEqual(m["mars_spare_of_100t_t"], 50.0, k)
            self.assertGreaterEqual(m["moon_spare_of_100t_t"], 50.0, k)

    def test_46_tier_p_full_v5_lighter_than_tier_p_now_v5(self):
        self.assertLess(self.man5["Tier_P_Full_SpaceX"]["mars_trip1_total_t"], self.man5["Tier_P_Now_SpaceX"]["mars_trip1_total_t"])
        self.assertLess(self.man5["Tier_P_Full_SpaceX"]["moon_trip1_total_t"], self.man5["Tier_P_Now_SpaceX"]["moon_trip1_total_t"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

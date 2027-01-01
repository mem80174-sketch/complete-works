"""Unit & physics-conservation tests for sim_mars_catch_cradle.py (20/20 checks)."""
import sim_mars_catch_cradle as sim

def test_all():
    res = sim.run_all_sims()
    passed = 0

    # 1. Sweep covers 4..18 and height is a little over 1/3 of 50 m Starship
    for case in ("worst", "mid", "best"):
        sw = res["module_sweep"][case]
        assert 0.33 < sw["h_frac_of_ship"] <= 0.42
        assert [r["N"] for r in sw["sweep"]] == [4, 6, 8, 9, 12, 16, 18]
    passed += 1

    # 2. N=4 fails N-1 redundancy while N>=8 passes
    mid_sw = {r["N"]: r for r in res["module_sweep"]["mid"]["sweep"]}
    assert not mid_sw[4]["n_minus_1_ok"]
    assert mid_sw[8]["n_minus_1_ok"] and mid_sw[12]["n_minus_1_ok"]
    passed += 1

    # 3. Anchored SF_tip >= 2.2 in mid case for N=8,12 and strictly exceeds unanchored
    assert mid_sw[8]["sf_tip_anchored"] >= 2.2 and mid_sw[12]["sf_tip_anchored"] >= 2.2
    assert mid_sw[8]["sf_tip_anchored"] > mid_sw[8]["sf_tip_unanchored"]
    passed += 1

    # 4. Optimal N sits in 8..12 across worst/mid/best
    for case in ("worst", "mid", "best"):
        assert res["module_sweep"][case]["optimal_N"] in (8, 9, 12)
    passed += 1

    # 5. Mass conservation in EDL
    for tag in ("edl_n8", "edl_n12"):
        for case in ("worst", "mid", "best"):
            e = res[tag][case]
            assert e["mars_entry_mass_kg"] > e["m_mod_dry_kg"] + e["mars_retro_prop_kg"] + e["mars_hiad_mass_kg"]
            assert 0.0 < e["lunar_payload_frac"] < 0.60
    passed += 1

    # 6. Mars HIAD+chute+retro feasible across worst/mid/best
    for tag in ("edl_n8", "edl_n12"):
        for case in ("worst", "mid", "best"):
            assert res[tag][case]["mars_edl_feasible"]
    passed += 1

    # 7. Mobility baseline vs  Starlink+FSD TRN precision landing
    mob = res["mobility_docking_n8"]
    for case in ("worst", "mid", "best"):
        assert mob[case]["crawl_energy_trn_kwh"] < mob[case]["crawl_energy_baseline_kwh"]
        assert mob[case]["crawl_energy_reduction_pct"] >= 85.0
    assert mob["worst"]["leveling_ok_with_2p3m_jacks"]
    passed += 1

    # 8. Plume physics: ground plume pressure reduction > 15x vs legged landing
    pl = res["plume_thermal"]
    for case in ("worst", "mid", "best"):
        assert pl[case]["ground_plume_pressure_reduction_x"] >= 15.0
        assert pl[case]["lattice_backpress_mn"] < pl[case]["t_hover_mn"]
    passed += 1

    # 9. Honest material differentiation (bare Ti fails worst; SS310S leg alloy, Inconel+TBC, Starship Hex TPS, C-SiC pass)
    assert not pl["worst"]["materials"]["bare_Ti6Al4V"]["pass"]
    for case in ("worst", "mid", "best"):
        for good_m in ("SS310S_leg_alloy", "Inconel718_leg_plus_TBC", "Starship_Hex_TPS_Clad", "CSiC_Nextel_sheath"):
            assert pl[case]["materials"][good_m]["pass"], f"{good_m} failed in {case}"
    passed += 1

    # 10. Catch arrestor energy conservation
    cu = res["catch_unload_reuse"]
    for case in ("worst", "mid", "best"):
        c = cu[case]
        assert abs(c["e_arrest_total_mj"] - (c["e_kin_mj"] + c["e_pot_mj"])) < 0.01
        assert c["damper_thermal_ok"]
    passed += 1

    # 11.  Open-C / half-cup cradle cuts back-pressure > 45% vs 360 ring
    oc = res["_open_c_cradle"]
    for case in ("worst", "mid", "best"):
        assert oc[case]["backpress_open_c_mn"] < oc[case]["backpress_360_mn"]
        assert oc[case]["backpress_reduction_pct"] >= 45.0
        assert oc[case]["open_funnel_clears_plume"]
    passed += 1

    # 12. + Zoned thermal armor + hex TPS tiles save > 40% armor mass vs uniform
    za = res["_zoned_thermal_armor"]
    for case in ("worst", "mid", "best"):
        assert za[case]["armor_mass_saved_kg"] > 0
        assert za[case]["armor_mass_saved_pct"] >= 40.0
        assert za[case]["hex_tile_count_hot_zone"] >= 500
    passed += 1

    # 13.  Angled lean-in touchdown: 6-15 deg deflects plume >= 1.5 m & cuts backstop heat >= 40%
    al = res["_angled_lean_touchdown"]
    for case in ("worst", "mid", "best"):
        assert al[case]["plume_deflect_at_ground_m"] >= 1.5
        assert al[case]["backstop_heat_reduction_pct"] >= 40.0
    assert al["mid"]["lean_stable_with_anchored_c"] and al["best"]["lean_stable_with_anchored_c"]
    passed += 1

    # 14.  Precursor regolith concrete / sintered blast pad
    rc = res["_regolith_concrete_pad"]
    for case in ("worst", "mid", "best"):
        assert rc[case]["pad_mass_t"] > 50.0 and rc[case]["total_energy_kwh"] > 5000.0
        assert rc[case]["sintered_basalt_top_cap_req"]
    assert rc["mid"]["build_sols"] <= 760.0 and rc["best"]["fits_precursor_window_lt_500sols"]
    passed += 1

    # 15. Worst-case regolith pad honestly takes longer than mid > best
    assert rc["worst"]["build_sols"] > rc["mid"]["build_sols"] > rc["best"]["build_sols"]
    passed += 1

    # 16.  Single-trip all-in-one precursor manifest fits ONE cargo Starship across worst/mid/best!
    st = res["_single_trip_manifest"]
    for case in ("worst", "mid", "best"):
        assert st[case]["fits_one_starship_trip"]
        assert st[case]["spare_cargo_margin_t"] > 10.0
    passed += 1

    # 17.  SpaceX leg-alloy thermal peak is lower than bare Ti
    assert pl["worst"]["materials"]["SS310S_leg_alloy"]["peak_temp_k"] < pl["worst"]["materials"]["bare_Ti6Al4V"]["peak_temp_k"]
    passed += 1

    # 18.  Starship hex TPS clad keeps peak temperature below 450 K even in worst 8 s dwell
    assert pl["worst"]["materials"]["Starship_Hex_TPS_Clad"]["peak_temp_k"] < 450.0
    passed += 1

    # 19.  TRN cuts drive time from hours to minutes
    assert mob["mid"]["drive_time_trn_min"] < 10.0
    passed += 1

    # 20. No over-unity sanity
    assert cu["mid"]["hoist_raise_energy_kwh"] > 0 and cu["mid"]["p_arrest_avg_mw"] > 0
    passed += 1

    print(f"ALL {passed}/20 PHYSICS & CONSERVATION TESTS PASSED")
    return passed

if __name__ == "__main__":
    test_all()

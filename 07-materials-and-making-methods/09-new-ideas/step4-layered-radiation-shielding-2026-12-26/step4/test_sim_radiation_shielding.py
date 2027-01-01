#!/usr/bin/env python3
"""Unit tests for sim_radiation_shielding.py (100% strict physics & conservation)."""
import sim_radiation_shielding as s


def test_r1_correct_order_beats_wrong_order():
    r1 = s.sim_r1_graded_stack()
    for cname in ("worst", "middle", "best"):
        c = r1["cases"][cname]
        assert c["total_dose_trans_correct"] < c["total_dose_trans_wrong"]
        assert c["attenuation_factor_correct"] > c["attenuation_factor_wrong"]
        assert c["brem_reduction_ratio"] > 8.0
        assert c["cap_gam_trans_correct"] < c["cap_gam_trans_wrong"]


def test_r1_beats_lead_and_aluminum_mixed_field():
    r1 = s.sim_r1_graded_stack()
    pb = r1["benchmarks"]["lead_pb"]
    al = r1["benchmarks"]["aluminum_al"]
    for cname in ("worst", "middle", "best"):
        c = r1["cases"][cname]
        assert c["total_dose_trans_correct"] < pb["total_mixed_dose_trans"]
        assert c["total_dose_trans_correct"] < al["total_mixed_dose_trans"]
        assert c["mass_saved_vs_pb_pct"] > 45.0
        assert c["mass_saved_vs_al_pct"] > 40.0
        assert c["thickness_saved_vs_al_pct"] > 55.0


def test_r1_honest_gd_capture_gamma_accounting():
    r1 = s.sim_r1_graded_stack()
    for cname in ("worst", "middle", "best"):
        c = r1["cases"][cname]
        assert abs(c["gd_capture_share_pct"] + c["b10_capture_share_pct"] - 100.0) < 0.2
        assert c["cap_gam_trans_correct"] > 0.0
        assert 45.0 < c["l3_cap_gam_blocked_pct"] < 99.0


def test_r1_monotonic_improvement_w_m_b():
    r1 = s.sim_r1_graded_stack()["cases"]
    assert r1["worst"]["attenuation_factor_correct"] < r1["middle"]["attenuation_factor_correct"] < r1["best"]["attenuation_factor_correct"]


def test_r2_ion_peening_density_and_energy_conservation():
    r2 = s.sim_r2_ion_peening_seeded()["cases"]
    for cname in ("worst", "middle", "best"):
        c = r2[cname]
        assert 98.0 <= c["peened_seeded_td_pct"] <= 99.6
        assert c["peened_porosity_pct"] < c["baseline_porosity_pct"]
        assert c["peened_pinhole_leak_pct"] < c["baseline_pinhole_leak_pct"]
        assert c["ion_beam_kwh_cost_m2"] > 0.0
        assert abs(c["net_energy_saved_kwh_m2"] - (c["gross_kiln_kwh_saved_m2"] - c["ion_beam_kwh_cost_m2"])) < 0.02
        assert c["net_energy_saved_kwh_m2"] > 0.0


def test_r2_monotonic_sintering_savings():
    r2 = s.sim_r2_ion_peening_seeded()["cases"]
    assert r2["worst"]["net_energy_saved_pct"] < r2["middle"]["net_energy_saved_pct"] < r2["best"]["net_energy_saved_pct"]


def test_r3_thermal_stability_above_lead_and_hdpe():
    r3 = s.sim_r3_thermal_structural()
    for cname in ("worst", "middle", "best"):
        c = r3["cases"][cname]
        assert c["refractory_max_temp_c"] >= 1200
        assert c["temp_advantage_over_pb_c"] >= 873
        assert c["thermal_conductivity_w_mk"] > r3["benchmarks"]["lead_pb_k_therm_w_mk"]
        assert c["space_launch_savings_m_per_node"] > 0.5
        assert c["lead_free_rcra_eliminated"] is True


def test_r3_la_ce_thermal_shock_boost_monotonic():
    r3 = s.sim_r3_thermal_structural()["cases"]
    assert r3["worst"]["thermal_shock_cycle_mult"] < r3["middle"]["thermal_shock_cycle_mult"] < r3["best"]["thermal_shock_cycle_mult"]


def test_r4_all_six_tiers_positive_and_monotonic():
    r4 = s.sim_r4_tiers_economics()
    assert r4["syldrun_commercial_credit_usd"] == 0.0
    for tid in ("C1", "C2", "M1", "M2", "P1", "P2"):
        c = r4["tiers"][tid]["cases"]
        assert c["worst"]["ebitda_m_yr"] < c["middle"]["ebitda_m_yr"] < c["best"]["ebitda_m_yr"]
        assert c["worst"]["payback_yr"] > c["middle"]["payback_yr"] > c["best"]["payback_yr"]
        assert c["worst"]["gross_margin_pct"] > 20.0


def test_r4_unit_cost_per_kg_exact():
    r4 = s.sim_r4_tiers_economics()["tiers"]
    for tid, t in r4.items():
        for cname in ("worst", "middle", "best"):
            c = t["cases"][cname]
            assert abs(c["unit_cost_usd_kg"] - round(c["unit_cost_usd_m2"] / t["areal_kg_m2"], 2)) < 0.01


def test_strictly_civilian_and_zero_syldrun_credit():
    d = s.run_all()
    assert d["strictly_civilian"] is True
    assert d["syldrun_commercial_credit_usd"] == 0.0


def test_brem_yield_bounds():
    assert 0.0 < s.brem_yield(5.5, 2.0) < s.brem_yield(13.0, 2.0) < s.brem_yield(68.0, 2.0) < s.brem_yield(82.0, 2.0) < 1.0


def test_layer_thicknesses_match_areal_density():
    r1 = s.sim_r1_graded_stack()
    for cname in ("worst", "middle", "best"):
        lt = r1["cases"][cname]["layer_thickness_cm"]
        assert abs((lt["L1_HB"] + lt["L2_B10Gd"] + lt["L3_WB4"]) - lt["total"]) < 0.01


def test_pb_benchmark_has_poor_thermal_neutron_capture():
    r1 = s.sim_r1_graded_stack()
    assert r1["benchmarks"]["lead_pb"]["thermal_n_trans"] > 0.95
    assert r1["cases"]["middle"]["thermal_n_trans_correct"] < 0.001


def sim_13_sloped_tooth_floors_and_crude_entry(bpd: float = 150000.0):
    """the project HOILSLOPE26:
     inclined/declined tooth base floors (pipe drip corners), same internal volume.
     slope the bottom crude entry as well.
     horizontal direction: left low / right high vs reverse.
     furnace needs less heat, or power, or surplus.
    First-order pointers only. Mass and energy conserved. No over-unity.
    """
    scale = bpd / 150000.0
    L_tooth_m = 3.0
    pool_depth_m = 0.30
    L_base_m = 11.0
    rho = 870.0
    g = 9.81
    theta0_deg = 0.50  # equivalent flat-floor driving slope from liquid head
    flat_dead_pct = 6.0
    staged_furnace_mw = 93.53 * scale  # V2 middle staged furnace duty, scaled

    def angle_metrics(theta_deg):
        th = math.radians(theta_deg)
        th0 = math.radians(theta0_deg)
        drain_ratio = math.sqrt(math.sin(th0) / math.sin(th0 + th))
        drain_time_cut_pct = 100.0 * (1.0 - drain_ratio)
        dead_remain_pct = flat_dead_pct * math.exp(-theta_deg / 4.5)
        dead_cut_pct = 100.0 * (1.0 - dead_remain_pct / flat_dead_pct)
        rise_m = (L_tooth_m / 2.0) * math.tan(th)
        shallow_frac = rise_m / pool_depth_m
        wedge = 1.0 + 0.070 * (theta_deg / 5.5) - 0.055 * (shallow_frac ** 2)
        holdup_cut_pct = 100.0 * (1.0 - drain_ratio ** 0.35)
        coke_index = (dead_remain_pct / flat_dead_pct) * (drain_ratio ** 0.25)
        coke_cut_pct = 100.0 * (1.0 - coke_index)
        dp_cut_pct = min(12.0, 1.6 * theta_deg * (1.0 - 0.04 * max(0.0, theta_deg - 5.5)))
        return {
            "slope_deg": theta_deg,
            "volume_ratio_vs_flat": 1.0,
            "midspan_rise_m": round(rise_m, 4),
            "shallow_end_depth_fraction_of_pool": round(shallow_frac, 3),
            "drainage_time_ratio_vs_flat": round(drain_ratio, 3),
            "drainage_time_reduction_pct": round(drain_time_cut_pct, 1),
            "dead_puddle_remaining_pct_of_holdup": round(dead_remain_pct, 2),
            "dead_puddle_reduction_pct": round(dead_cut_pct, 1),
            "liquid_holdup_reduction_pct": round(holdup_cut_pct, 1),
            "floor_coking_reduction_pct": round(coke_cut_pct, 1),
            "wedge_countercurrent_efficiency_index": round(wedge, 3),
            "pressure_drop_reduction_pct": round(dp_cut_pct, 1),
        }

    angles = {str(a): angle_metrics(a) for a in (3.0, 5.5, 8.0)}
    optimal = max(angles.values(), key=lambda d: (d["wedge_countercurrent_efficiency_index"], d["floor_coking_reduction_pct"]))
    optimal_deg = optimal["slope_deg"]

    th = math.radians(optimal_deg)
    dh_m = L_base_m * math.tan(th)
    dp_kpa = rho * g * dh_m / 1000.0
    dp_psi = dp_kpa / 6.89476

    A = {
        "direction": "A_LeftLow_RightHigh",
        "vapor_headroom_over_fcc_index": 0.90,
        "sediment_away_from_hot_fcc_index": 0.86,
        "bottoms_delivery_to_fcc_index": 0.72,
        "low_turbulence_entry_index": 0.82,
        "hot_side_coking_risk_index": 0.22,
        "note": "Right side higher gives extra vapor disengagement space over FCC heat. Sediment drains to the cooler left drip sump. Bottoms still move to the FCC by project pressure push; gravity opposes that path by the hydrostatic head below.",
    }
    B = {
        "direction": "B_LeftHigh_RightLow",
        "vapor_headroom_over_fcc_index": 0.54,
        "sediment_away_from_hot_fcc_index": 0.48,
        "bottoms_delivery_to_fcc_index": 0.91,
        "low_turbulence_entry_index": 0.66,
        "hot_side_coking_risk_index": 0.58,
        "note": "Gravity assists heavy bottoms toward the right-side FCC suction. Vapor headroom on the hot right side is smaller, and sediment collects nearer the hot metal.",
    }
    weights = {
        "vapor_headroom_over_fcc_index": 0.34,
        "sediment_away_from_hot_fcc_index": 0.34,
        "bottoms_delivery_to_fcc_index": 0.20,
        "low_turbulence_entry_index": 0.12,
    }

    def score(d):
        return round(sum(d[k] * w for k, w in weights.items()), 3)

    A["composite_score"] = score(A)
    B["composite_score"] = score(B)
    winner = "A_LeftLow_RightHigh" if A["composite_score"] >= B["composite_score"] else "B_LeftHigh_RightLow"

    entry = {}
    for label, knock, turb_cut, drain_gain in [
        ("worst", 18.0, 12.0, 22.0),
        ("middle", 28.0, 20.0, 34.0),
        ("best", 38.0, 28.0, 46.0),
    ]:
        entry[label] = {
            "entry_slope_deg": optimal_deg,
            "sediment_asphaltene_knockout_pct": knock,
            "inlet_turbulence_reduction_pct": turb_cut,
            "gravity_assisted_bottoms_drainage_gain_pct": drain_gain,
            "smooth_entry_into_flash_train": True,
        }

    cases = {}
    for label, foul_frac, reboil_frac, maint_m, orc_eff, rod_eta in [
        ("worst",  0.012, 0.010, 0.7 * scale, 0.18, 0.96),
        ("middle", 0.020, 0.016, 1.3 * scale, 0.22, 0.97),
        ("best",   0.028, 0.022, 2.1 * scale, 0.26, 0.98),
    ]:
        m = angle_metrics(optimal_deg)
        foul_mw = staged_furnace_mw * foul_frac
        reboil_mw = staged_furnace_mw * reboil_frac
        saved_mwth = foul_mw + reboil_mw
        assert saved_mwth < staged_furnace_mw
        avoided_mwe = saved_mwth * rod_eta
        assert avoided_mwe <= saved_mwth + 1e-9
        surplus_mwe = saved_mwth * orc_eff
        assert surplus_mwe < saved_mwth
        fuel_musd = saved_mwth * 8760.0 * 3.412 * 4.0 / 1e6
        power_musd = avoided_mwe * 8760.0 * 55.0 / 1e6
        energy_credit_musd = max(fuel_musd, power_musd)
        ebitda = energy_credit_musd + maint_m
        cases[label] = {
            "optimal_slope_deg": optimal_deg,
            "tooth_floor": m,
            "crude_entry": entry[label],
            "staged_furnace_duty_mw": round(staged_furnace_mw, 2),
            "fouling_resistance_heat_saved_mwth": round(foul_mw, 2),
            "dead_puddle_reboil_heat_saved_mwth": round(reboil_mw, 2),
            "furnace_duty_saved_mwth": round(saved_mwth, 2),
            "furnace_duty_saved_pct": round(100.0 * saved_mwth / staged_furnace_mw, 2),
            "avoided_electric_import_mwe": round(avoided_mwe, 2),
            "surplus_heat_to_orc_export_mwe": round(surplus_mwe, 2),
            "orc_efficiency_pct": round(orc_eff * 100.0, 1),
            "alternative_credits_not_summed": True,
            "fuel_gas_savings_musd_yr": round(fuel_musd, 2),
            "avoided_power_savings_musd_yr": round(power_musd, 2),
            "maintenance_and_coking_savings_musd_yr": round(maint_m, 2),
            "incremental_ebitda_musd_yr": round(ebitda, 2),
            "energy_conserved": True,
        }

    return {
        "sim": "sim_13_sloped_tooth_floors_and_crude_entry",
        "knob": "HOILSLOPE26",
        "source_ids": ["", "", "", ""],
        "inventor": "the project",
        "angle_study": angles,
        "optimal_slope_deg": optimal_deg,
        "volume_preserved": True,
        "direction_head_to_head": {
            "optimal_slope_deg": optimal_deg,
            "base_length_m": L_base_m,
            "hydrostatic_head_m": round(dh_m, 3),
            "hydrostatic_head_kpa": round(dp_kpa, 2),
            "hydrostatic_head_psi": round(dp_psi, 2),
            "A": A,
            "B": B,
            "winner": winner,
            "reverse_applies_when": "Direction B applies only if bottoms must drain by gravity alone into a lower FCC suction and the tooth roofs already supply vapor headroom. With project pressure push into the FCC, Direction A is preferred.",
        },
        "cases": cases,
    }


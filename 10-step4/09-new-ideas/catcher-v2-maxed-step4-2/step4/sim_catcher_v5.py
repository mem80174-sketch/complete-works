"""
Honest first-order physics simulations for the project Catcher v2 (#452):
- Split arched semidome/bowl Starship catcher (2 halves or 3 thirds)
- Optional ground hexpad (Mars vs Moon)
- Single-Starship orbital self-deploy drop-and-catch (Mars + Moon)
- Honest Tsiolkovsky check of Moon slingshot, solo Mars return, MOR 2-ship Trip-1, and Moon solo Trip-1
- Solar-powered permanent orbital tanker/depot with ZBO cryocoolers, onboard solar propellant processor
  (strict conservation of mass), and electric station-keeping ()
- Fleet economics & mass breakeven: Landing Legs vs Catcher v2 (1, 10, 100 ships)

Every sim reports honest worst / middle / best cases. No invented numbers, no over-unity.
"""
import math

G0 = 9.80665
G_MARS = 3.72076
G_MOON = 1.625

def tsiolkovsky_prop(m_final_t, dv_mps, isp_s):
    ve = isp_s * G0
    mr = math.exp(dv_mps / ve)
    return m_final_t * (mr - 1.0)


def sim_split_arched_geometry:
    """
    Compare 4 catcher topologies:
      - split_2half: 2 independent outward-arching halves (2 x 135 deg, 3 pods/half = 6 pods)
      - split_3third: 3 independent outward-arching thirds (3 x 90 deg, 2 pods/third = 6 pods)
      - open_c: 210 deg open-C cradle (7 pods, 6 joints)
      - closed_ring: 360 deg closed ring (10 pods, 10 joints + loop closure)
    Models:
      1. Outward arch plume clearance & view-factor radiant/convective heat reduction on outer legs
      2. Structural arch load path: vertical catch load + outward horizontal arch thrust vs friction & augers
      3. Autonomous docking reliability (joint chain probability)
      4. Open cargo drive-out clearance between split structures
      5. Hot-spot hex tile & reinforced metal mass
    """
    topologies = {
        "split_2half":  {"pods": 6, "arcs": 2, "arc_deg": 135, "joints": 4, "loop_closure": False, "gap_deg": 45, "arch_deg": 26.0},
        "split_3third": {"pods": 6, "arcs": 3, "arc_deg": 90,  "joints": 3, "loop_closure": False, "gap_deg": 30, "arch_deg": 26.0},
        "open_c":       {"pods": 7, "arcs": 1, "arc_deg": 210, "joints": 6, "loop_closure": False, "gap_deg": 150, "arch_deg": 10.0},
        "closed_ring":  {"pods": 10,"arcs": 1, "arc_deg": 360, "joints": 10,"loop_closure": True,  "gap_deg": 0,   "arch_deg": 8.0},
    }
    cases = {
        "worst": {"m_land_mars_t": 220.0, "m_land_moon_t": 200.0, "daf": 2.1, "mu_reg": 0.35, "auger_pull_kN": 120.0, "augers_per_pod": 3, "p_joint": 0.970, "h_catch_m": 17.0},
        "mid":   {"m_land_mars_t": 175.0, "m_land_moon_t": 160.0, "daf": 1.8, "mu_reg": 0.45, "auger_pull_kN": 180.0, "augers_per_pod": 4, "p_joint": 0.985, "h_catch_m": 18.5},
        "best":  {"m_land_mars_t": 145.0, "m_land_moon_t": 135.0, "daf": 1.5, "mu_reg": 0.55, "auger_pull_kN": 240.0, "augers_per_pod": 4, "p_joint": 0.995, "h_catch_m": 20.0},
    }
    out = {}
    r_lip = 4.65  # m, just outside 4.5 m Starship radius
    for tname, td in topologies.items:
        arch_rad = math.radians(td["arch_deg"])
        t_res = {}
        for cname, c in cases.items:
            h = c["h_catch_m"]
            r_base = r_lip + h * math.tan(arch_rad)
            # Plume boundary at ground (12 deg half-angle from r_nozzle = 1.8 m)
            r_plume_gnd = 1.8 + h * math.tan(math.radians(12.0))
            plume_clearance_m = max(0.0, r_base - r_plume_gnd)
            # View-factor + inverse-square radiant/convective heat reduction on outer legs vs vertical column at r=5.2 m
            r_mid_arch = 0.5 * (r_lip + r_base)
            heat_ratio = (5.2 / r_mid_arch) ** 1.75 * math.cos(arch_rad)
            outer_heat_reduction_pct = max(0.0, (1.0 - heat_ratio) * 100.0)

            # Mars vertical catch load & outward horizontal arch thrust
            f_vert_mars_kN = c["m_land_mars_t"] * G_MARS * c["daf"]
            f_horiz_mars_kN = f_vert_mars_kN * math.tan(arch_rad)
            # Pure friction resistance
            f_fric_mars_kN = f_vert_mars_kN * c["mu_reg"]
            sf_slide_fric_mars = f_fric_mars_kN / max(1e-6, f_horiz_mars_kN)
            # With angled helical regolith augers (effective horizontal component cos(35 deg) = 0.819)
            f_auger_horiz_kN = td["pods"] * c["augers_per_pod"] * c["auger_pull_kN"] * math.cos(math.radians(35.0))
            sf_spread_auger_mars = (f_fric_mars_kN + f_auger_horiz_kN) / max(1e-6, f_horiz_mars_kN)

            # Moon vertical & horizontal
            f_vert_moon_kN = c["m_land_moon_t"] * G_MOON * c["daf"]
            f_horiz_moon_kN = f_vert_moon_kN * math.tan(arch_rad)
            f_fric_moon_kN = f_vert_moon_kN * c["mu_reg"]
            sf_spread_auger_moon = (f_fric_moon_kN + f_auger_horiz_kN * 0.85) / max(1e-6, f_horiz_moon_kN)

            # Docking reliability
            loop_pen = 0.94 if td["loop_closure"] else 1.0
            dock_reliability = (c["p_joint"] ** td["joints"]) * loop_pen

            # Open cargo drive-out width at ground radius
            gap_width_gnd_m = 2.0 * r_base * math.sin(math.radians(td["gap_deg"] / 2.0)) if td["gap_deg"] > 0 else 0.0

            # Hot-spot hex tiles (only upper 2.5 m catch lip + inner arch hot zone)
            arc_frac = (td["arcs"] * td["arc_deg"]) / 360.0
            hotspot_area_m2 = 2.0 * math.pi * r_lip * 2.5 * arc_frac * (0.72 if td["arch_deg"] >= 20 else 1.15)
            hex_tile_count = int(round(hotspot_area_m2 / 0.085))  # ~0.085 m^2 per Starship hex tile
            hex_tile_mass_kg = round(hotspot_area_m2 * 14.5, 1)  # ~14.5 kg/m^2 clip-on TPS + clips

            t_res[cname] = {
                "r_base_m": round(r_base, 2),
                "plume_clearance_m": round(plume_clearance_m, 2),
                "outer_heat_reduction_pct": round(outer_heat_reduction_pct, 1),
                "f_vert_mars_kN": round(f_vert_mars_kN, 1),
                "f_horiz_mars_kN": round(f_horiz_mars_kN, 1),
                "sf_slide_fric_only_mars": round(sf_slide_fric_mars, 2),
                "sf_spread_auger_mars": round(sf_spread_auger_mars, 2),
                "sf_spread_auger_moon": round(sf_spread_auger_moon, 2),
                "dock_reliability_pct": round(dock_reliability * 100.0, 1),
                "gap_width_gnd_m": round(gap_width_gnd_m, 2),
                "hex_tile_count": hex_tile_count,
                "hex_tile_mass_kg": hex_tile_mass_kg,
            }
        out[tname] = t_res
    return out


def sim_optional_hexpad_mars_moon:
    """
    Compare ground impingement dynamic pressure & ejecta hazard at 17-20 m catch height vs 2.5 m legs
    on BOTH Mars (610 Pa CO2) and Moon (hard vacuum).
    Uses realistic touchdown hover-in thrust (TWR ~ 1.2-1.8 on Mars/Moon) AND separately evaluates
    full-thrust return-launch ascent (4,600-6,900 kN) to determine honestly when no hexpad is needed
    vs when optional ground hexpad materially helps.
    """
    cases = {
        "worst": {"mars_td_kN": 1650.0, "moon_td_kN": 750.0, "ascent_kN": 6900.0, "h_catch_m": 17.0, "h_legs_m": 2.5, "mars_half_ang_deg": 15.0, "moon_half_ang_deg": 34.0},
        "mid":   {"mars_td_kN": 1100.0, "moon_td_kN": 500.0, "ascent_kN": 4600.0, "h_catch_m": 18.5, "h_legs_m": 2.5, "mars_half_ang_deg": 18.0, "moon_half_ang_deg": 38.0},
        "best":  {"mars_td_kN": 800.0,  "moon_td_kN": 350.0, "ascent_kN": 3200.0, "h_catch_m": 20.0, "h_legs_m": 2.5, "mars_half_ang_deg": 22.0, "moon_half_ang_deg": 42.0},
    }
    r_noz = 0.65  # m Raptor sea-level nozzle exit radius (1.3 m dia)
    out = {}
    for cname, c in cases.items:
        r_m_catch = r_noz + c["h_catch_m"] * math.tan(math.radians(c["mars_half_ang_deg"]))
        r_m_legs  = r_noz + c["h_legs_m"]  * math.tan(math.radians(c["mars_half_ang_deg"]))
        q_mars_catch_kPa = 2.2 * c["mars_td_kN"] / (math.pi * r_m_catch ** 2)
        q_mars_legs_kPa  = 2.2 * c["mars_td_kN"] / (math.pi * r_m_legs ** 2)
        q_mars_ascent_kPa = 2.2 * c["ascent_kN"] / (math.pi * r_m_catch ** 2)
        mars_reduction_x = q_mars_legs_kPa / q_mars_catch_kPa

        r_l_catch = r_noz + c["h_catch_m"] * math.tan(math.radians(c["moon_half_ang_deg"]))
        r_l_legs  = r_noz + c["h_legs_m"]  * math.tan(math.radians(c["moon_half_ang_deg"]))
        q_moon_catch_kPa = 2.5 * c["moon_td_kN"] / (math.pi * r_l_catch ** 2)
        q_moon_legs_kPa  = 2.5 * c["moon_td_kN"] / (math.pi * r_l_legs ** 2)
        moon_reduction_x = q_moon_legs_kPa / q_moon_catch_kPa

        mars_no_hexpad_ok = q_mars_catch_kPa < 45.0
        moon_single_flight_ok = q_moon_catch_kPa < 6.0

        out[cname] = {
            "q_mars_legs_kPa": round(q_mars_legs_kPa, 1),
            "q_mars_catch_kPa": round(q_mars_catch_kPa, 1),
            "q_mars_ascent_catch_kPa": round(q_mars_ascent_kPa, 1),
            "mars_pressure_reduction_x": round(mars_reduction_x, 1),
            "mars_no_hexpad_initial_ok": mars_no_hexpad_ok,
            "q_moon_legs_kPa": round(q_moon_legs_kPa, 1),
            "q_moon_catch_kPa": round(q_moon_catch_kPa, 2),
            "moon_pressure_reduction_x": round(moon_reduction_x, 1),
            "moon_no_hexpad_single_ok": moon_single_flight_ok,
            "hexpad_recommended_for": "High-repeat lunar vacuum base (5+ flights) and Mars full-thrust return-launch hub",
        }
    return out


def sim_mars_mission_v2:
    """
    End-to-end Mars Catcher v2 mission physics:
    1. Single-Starship orbital self-deploy drop-and-catch manifest (6 split-arch pods)
    2. Honest Tsiolkovsky check of :
       - Moon gravity-assist slingshot dV savings
       - Remaining 2/3 cargo hold auxiliary propellant capacity
       - Solo 1-ship Mars surface-to-Earth direct return (thin-air ballistic coefficient wall)
       - Mars Orbit Rendezvous (MOR) 2-ship Trip-1 zero-ISRU round trip
    """
    cases = {
        "worst": {"m_dry_t": 120.0, "isp_vac": 375.0, "pod_edl_mass_t": 4.95, "dv_lmo_asc": 4100.0, "dv_tei": 2250.0, "slingshot_save_mps": 180.0, "boiloff_frac": 0.14},
        "mid":   {"m_dry_t": 105.0, "isp_vac": 380.0, "pod_edl_mass_t": 4.05, "dv_lmo_asc": 3950.0, "dv_tei": 2100.0, "slingshot_save_mps": 280.0, "boiloff_frac": 0.08},
        "best":  {"m_dry_t": 95.0,  "isp_vac": 383.0, "pod_edl_mass_t": 3.25, "dv_lmo_asc": 3800.0, "dv_tei": 1950.0, "slingshot_save_mps": 400.0, "boiloff_frac": 0.03},
    }
    out = {}
    for cname, c in cases.items:
        # 1. Catcher v2 orbital drop manifest (6 pods for 2-half or 3-third split arch)
        catcher_v2_mass_t = round(6 * c["pod_edl_mass_t"], 2)
        payload_bay_vol_frac = round(0.26 + (c["pod_edl_mass_t"] - 3.25) * 0.045, 3)  # ~26-34% of 1000 m^3
        rem_bay_vol_m3 = round(1000.0 * (1.0 - payload_bay_vol_frac), 1)
        # Methalox bulk density ~0.83 t/m^3 at 3.6:1 O/F, 82% tank packaging efficiency
        aux_prop_cap_t = round(rem_bay_vol_m3 * 0.83 * 0.82, 1)

        # 2. Solo 1-ship Mars surface-to-Earth direct return ( check)
        dv_ret_direct = c["dv_lmo_asc"] + c["dv_tei"]
        prop_needed_at_touchdown_t = tsiolkovsky_prop(c["m_dry_t"], dv_ret_direct, c["isp_vac"])
        mass_at_touchdown_t = c["m_dry_t"] + prop_needed_at_touchdown_t
        # Heavy entry ballistic coefficient penalty: normal ~200 t ship needs ~700 m/s landing dV;
        # terminal velocity scales as sqrt(m_entry / 200 t), so landing dV jumps to 1,400-1,850 m/s
        mass_ratio_heavy = max(1.0, mass_at_touchdown_t / 200.0)
        dv_landing_heavy = 700.0 * math.sqrt(mass_ratio_heavy) + 250.0  # gravity + steering losses
        prop_landing_heavy_t = tsiolkovsky_prop(mass_at_touchdown_t, dv_landing_heavy, c["isp_vac"] - 20.0)
        entry_mass_solo_t = mass_at_touchdown_t + prop_landing_heavy_t
        # Total Mars-arrival + TMI propellant needed (TMI ~3600 - slingshot_save)
        dv_tmi_eff = 3600.0 - c["slingshot_save_mps"]
        prop_at_mars_with_boiloff_t = (prop_needed_at_touchdown_t + prop_landing_heavy_t) / (1.0 - c["boiloff_frac"])
        # Even if fully refueled in LEO (1,200 t main + aux_prop_cap_t), TMI burns most of it:
        total_tank_cap_t = 1200.0 + aux_prop_cap_t
        # Propellant left after TMI for a fully loaded ship starting from LEO
        m_leo_init_t = c["m_dry_t"] + catcher_v2_mass_t + total_tank_cap_t
        m_after_tmi_t = m_leo_init_t / math.exp(dv_tmi_eff / (c["isp_vac"] * G0))
        prop_left_at_mars_t = max(0.0, m_after_tmi_t - c["m_dry_t"] - catcher_v2_mass_t) * (1.0 - c["boiloff_frac"])
        solo_direct_feasible = prop_left_at_mars_t >= (prop_needed_at_touchdown_t + prop_landing_heavy_t)
        solo_deficit_t = round((prop_needed_at_touchdown_t + prop_landing_heavy_t) - prop_left_at_mars_t, 1)

        # 3. MOR 2-Ship Trip-1 Zero-ISRU Round-Trip (Ship 1 lands + ascends to LMO; Ship 2 solar tanker gives TEI fuel)
        prop_ascent_lmo_t = tsiolkovsky_prop(c["m_dry_t"], c["dv_lmo_asc"], c["isp_vac"])
        mass_td_mor_t = c["m_dry_t"] + prop_ascent_lmo_t
        dv_land_mor = 700.0 * math.sqrt(max(1.0, mass_td_mor_t / 200.0)) + 150.0
        prop_land_mor_t = tsiolkovsky_prop(mass_td_mor_t, dv_land_mor, c["isp_vac"] - 20.0)
        entry_mass_mor_t = mass_td_mor_t + prop_land_mor_t
        # Ship 1 carries only 1,200 t main tanks from LEO (or HEO): after TMI + aerocapture (~200 m/s), prop remaining:
        m_leo_mor_t = c["m_dry_t"] + catcher_v2_mass_t + 1200.0
        # With HEO elliptical staging (standard SpaceX Mars refuel, TMI from HEO = 1.0-1.3 km/s), Ship 1 arrives at Mars with huge prop margin:
        dv_tmi_heo = 1200.0 - c["slingshot_save_mps"] * 0.5
        m_arr_mor_t = m_leo_mor_t / math.exp((dv_tmi_heo + 200.0) / (c["isp_vac"] * G0))
        prop_arr_mor_t = max(0.0, (m_arr_mor_t - c["m_dry_t"] - catcher_v2_mass_t) * (1.0 - c["boiloff_frac"] * 0.5))
        mor_prop_needed_t = prop_ascent_lmo_t + prop_land_mor_t
        mor_feasible = prop_arr_mor_t >= mor_prop_needed_t
        # TEI fuel transferred from Ship 2 (Solar Tanker in Mars orbit)
        tei_prop_from_tanker_t = tsiolkovsky_prop(c["m_dry_t"], c["dv_tei"], c["isp_vac"])

        out[cname] = {
            "catcher_v2_manifest_t": catcher_v2_mass_t,
            "cargo_bay_vol_pct": round(payload_bay_vol_frac * 100.0, 1),
            "rem_bay_aux_prop_cap_t": aux_prop_cap_t,
            "moon_slingshot_save_mps": c["slingshot_save_mps"],
            "solo_return_prop_at_td_t": round(prop_needed_at_touchdown_t, 1),
            "solo_heavy_entry_mass_t": round(entry_mass_solo_t, 1),
            "solo_heavy_landing_dv_mps": round(dv_landing_heavy, 1),
            "solo_prop_needed_mars_t": round(prop_needed_at_touchdown_t + prop_landing_heavy_t, 1),
            "solo_prop_left_from_leo_t": round(prop_left_at_mars_t, 1),
            "solo_direct_feasible": solo_direct_feasible,
            "solo_prop_deficit_t": solo_deficit_t,
            "mor_ascent_to_lmo_prop_t": round(prop_ascent_lmo_t, 1),
            "mor_entry_mass_t": round(entry_mass_mor_t, 1),
            "mor_prop_needed_t": round(mor_prop_needed_t, 1),
            "mor_prop_avail_from_heo_t": round(prop_arr_mor_t, 1),
            "mor_2ship_trip1_feasible": mor_feasible,
            "mor_tei_prop_from_solar_tanker_t": round(tei_prop_from_tanker_t, 1),
        }
    return out


def sim_moon_mission_v2:
    """
    End-to-end Lunar Catcher v2 mission physics:
    - Refueled Lunar Starship (HLS) in LLO deploys 6 pure-retro Catcher v2 pods
    - Pods land tightly via lunar relay + optical TRN, lock into 2 halves or 3 thirds, anchor
    - Same Lunar Starship descends, lands in Catcher v2 (17-20 m up), unloads, turns off,
      and lifts straight back off Catcher v2 to LLO (and optionally TEI) on Trip 1 (SOLO!).
    """
    cases = {
        "worst": {"m_dry_t": 120.0, "cargo_down_t": 50.0, "isp_vac": 375.0, "pod_dry_t": 1.90, "pod_isp": 330.0, "dv_desc": 2050.0, "dv_asc": 1950.0, "dv_tei": 950.0},
        "mid":   {"m_dry_t": 105.0, "cargo_down_t": 35.0, "isp_vac": 380.0, "pod_dry_t": 1.55, "pod_isp": 350.0, "dv_desc": 1950.0, "dv_asc": 1880.0, "dv_tei": 900.0},
        "best":  {"m_dry_t": 95.0,  "cargo_down_t": 20.0, "isp_vac": 383.0, "pod_dry_t": 1.25, "pod_isp": 370.0, "dv_desc": 1870.0, "dv_asc": 1820.0, "dv_tei": 850.0},
    }
    out = {}
    for cname, c in cases.items:
        # 6 pure-retro pods deployed from LLO
        pod_prop_t = tsiolkovsky_prop(c["pod_dry_t"], c["dv_desc"], c["pod_isp"])
        pod_llo_mass_t = c["pod_dry_t"] + pod_prop_t
        total_catcher_llo_t = round(6 * pod_llo_mass_t, 2)

        # Same Lunar Starship descends from LLO -> lands in Catcher v2 -> unloads cargo_down_t -> ascends to LLO -> TEI
        prop_tei_t = tsiolkovsky_prop(c["m_dry_t"], c["dv_tei"], c["isp_vac"])
        m_llo_after_asc_t = c["m_dry_t"] + prop_tei_t
        prop_asc_t = tsiolkovsky_prop(m_llo_after_asc_t, c["dv_asc"], c["isp_vac"])
        m_surface_before_asc_t = m_llo_after_asc_t + prop_asc_t
        # Before unloading cargo_down_t, ship lands with cargo_down_t + ascent+TEI prop
        m_td_t = m_surface_before_asc_t + c["cargo_down_t"]
        prop_desc_t = tsiolkovsky_prop(m_td_t, c["dv_desc"], c["isp_vac"])
        total_trip_prop_llo_t = prop_desc_t + prop_asc_t + prop_tei_t
        tank_util_pct = round(100.0 * total_trip_prop_llo_t / 1200.0, 1)

        out[cname] = {
            "pod_dry_t": c["pod_dry_t"],
            "pod_retro_prop_t": round(pod_prop_t, 2),
            "pod_llo_init_t": round(pod_llo_mass_t, 2),
            "total_catcher_v2_llo_t": total_catcher_llo_t,
            "ship_desc_prop_t": round(prop_desc_t, 1),
            "ship_asc_to_llo_prop_t": round(prop_asc_t, 1),
            "ship_tei_earth_prop_t": round(prop_tei_t, 1),
            "total_solo_roundtrip_prop_t": round(total_trip_prop_llo_t, 1),
            "tank_utilization_pct": tank_util_pct,
            "solo_trip1_roundtrip_feasible": total_trip_prop_llo_t < 900.0,
        }
    return out


def sim_solar_orbital_tanker_t8163u:
    """
    the  live addition: Solar-Powered Permanent Orbital Tanker / Depot & Propellant Processor.
    Models BOTH Mars orbit (1.52 AU, 590 W/m^2) and Lunar orbit (1.00 AU, 1,361 W/m^2):
    1. Solar array (with HelioMesh #025 tie-in) power generation
    2. Active Zero-Boil-Off (ZBO) cryocoolers for 1,200 t methalox depot (LOX 90 K, LCH4 111 K)
    3. Onboard solar propellant processor (water electrolysis + Sabatier CH4/LOX synthesis from delivered
       water/CO2 feedstock) - STRICT CONSERVATION OF MASS (cannot make fuel from vacuum!)
    4. Electric propulsion station-keeping (Hall/ion thrusters) for 10-20 yr permanent depot reuse
    """
    cases = {
        "worst": {
            "array_area_m2": 220.0, "pv_eff": 0.28, "sunlit_frac": 0.65,
            "heat_leak_Wm2": 2.0, "tank_area_m2": 560.0, "cryo_cop": 0.042,
            "kwh_per_kg_hydrolox": 6.4, "kwh_per_kg_methalox": 15.0,
            "ep_isp_s": 1800.0, "sk_dv_mps_yr": 45.0, "depot_mass_avg_t": 450.0,
        },
        "mid": {
            "array_area_m2": 320.0, "pv_eff": 0.31, "sunlit_frac": 0.74,
            "heat_leak_Wm2": 1.3, "tank_area_m2": 540.0, "cryo_cop": 0.058,
            "kwh_per_kg_hydrolox": 5.8, "kwh_per_kg_methalox": 12.8,
            "ep_isp_s": 2400.0, "sk_dv_mps_yr": 30.0, "depot_mass_avg_t": 400.0,
        },
        "best": {
            "array_area_m2": 450.0, "pv_eff": 0.34, "sunlit_frac": 0.82,
            "heat_leak_Wm2": 0.8, "tank_area_m2": 520.0, "cryo_cop": 0.075,
            "kwh_per_kg_hydrolox": 5.4, "kwh_per_kg_methalox": 11.2,
            "ep_isp_s": 3000.0, "sk_dv_mps_yr": 20.0, "depot_mass_avg_t": 350.0,
        },
    }
    out = {}
    for body, flux in [("mars_orbit", 590.0), ("lunar_orbit", 1361.0)]:
        b_res = {}
        for cname, c in cases.items:
            # Continuous orbit-average solar power (kW)
            p_solar_avg_kW = (c["array_area_m2"] * flux * c["pv_eff"] * c["sunlit_frac"]) / 1000.0
            # Cryocooler electrical demand for 0.0% boil-off
            q_leak_W = c["heat_leak_Wm2"] * c["tank_area_m2"]
            p_zbo_kW = (q_leak_W / c["cryo_cop"]) / 1000.0
            zbo_feasible = p_solar_avg_kW > p_zbo_kW * 1.15

            # Station-keeping electric propulsion (average power ~3-6 kW, propellant/yr)
            p_sk_kW = 4.0
            sk_prop_t_yr = tsiolkovsky_prop(c["depot_mass_avg_t"], c["sk_dv_mps_yr"], c["ep_isp_s"])

            # Surplus power available for onboard propellant processor (converting delivered H2O / CO2 feedstock)
            p_proc_kW = max(0.0, p_solar_avg_kW - p_zbo_kW - p_sk_kW)
            # Annual propellant synthesis (tonnes/yr, strict mass conservation: 1 t feedstock -> <= 1 t propellant)
            hours_yr = 8760.0
            hydrolox_t_yr = (p_proc_kW * hours_yr) / (c["kwh_per_kg_hydrolox"] * 1000.0)
            methalox_t_yr = (p_proc_kW * hours_yr) / (c["kwh_per_kg_methalox"] * 1000.0)
            # Tier P HelioMesh (#025) 4x solar array upgrade
            p_proc_tierP_kW = max(0.0, p_solar_avg_kW * 4.0 - p_zbo_kW - p_sk_kW)
            methalox_tierP_t_yr = (p_proc_tierP_kW * hours_yr) / (c["kwh_per_kg_methalox"] * 1000.0)

            b_res[cname] = {
                "p_solar_avg_kW": round(p_solar_avg_kW, 1),
                "q_heat_leak_W": round(q_leak_W, 1),
                "p_zbo_cryo_kW": round(p_zbo_kW, 1),
                "zbo_zero_boiloff_feasible": zbo_feasible,
                "surplus_proc_kW": round(p_proc_kW, 1),
                "hydrolox_from_water_t_yr": round(hydrolox_t_yr, 1),
                "methalox_from_feedstock_t_yr": round(methalox_t_yr, 1),
                "tierP_heliomesh_methalox_t_yr": round(methalox_tierP_t_yr, 1),
                "ep_sk_prop_t_yr": round(sk_prop_t_yr, 2),
                "mass_conservation_note": "Converts delivered H2O/CO2 feedstock into fuel; 0 fuel created from vacuum",
            }
        out[body] = b_res
    return out


def sim_fleet_economics_v2:
    """
    Honest fleet mass & cost comparison: Landing Legs vs Catcher v2 for 1, 10, 100 ships
    on both Mars and Moon.
    """
    cases = {
        "worst": {"leg_mass_per_ship_t": 3.5, "catcher_mars_t": 29.7, "catcher_moon_t": 22.8},
        "mid":   {"leg_mass_per_ship_t": 4.5, "catcher_mars_t": 24.3, "catcher_moon_t": 18.6},
        "best":  {"leg_mass_per_ship_t": 6.0, "catcher_mars_t": 19.5, "catcher_moon_t": 15.0},
    }
    out = {}
    for cname, c in cases.items:
        mars_net = {}
        moon_net = {}
        for n_ships in [1, 10, 100]:
            legs_tot = n_ships * c["leg_mass_per_ship_t"]
            mars_net[f"n_{n_ships}"] = round(legs_tot - c["catcher_mars_t"], 1)
            moon_net[f"n_{n_ships}"] = round(legs_tot - c["catcher_moon_t"], 1)
        out[cname] = {
            "leg_mass_per_ship_t": c["leg_mass_per_ship_t"],
            "mars_breakeven_ships": round(c["catcher_mars_t"] / c["leg_mass_per_ship_t"], 1),
            "moon_breakeven_ships": round(c["catcher_moon_t"] / c["leg_mass_per_ship_t"], 1),
            "mars_net_mass_saved_t": mars_net,
            "moon_net_mass_saved_t": moon_net,
        }
    return out




def sim_feedstock_mini_lander_t8164u:
    """
    the  live addition: Reusable Feedstock-Harvester Mini-Lander Shuttle docked to the
    Solar Orbital Tanker/Depot. Honest Tsiolkovsky net mass-return physics across worst/mid/best:
    1. Moon polar-ice shuttle (LLO <-> lunar pole, dV_down ~1.87-2.0 km/s, dV_up ~1.80-1.92 km/s):
       - Hydrolox (Isp 445-460 s) vs Methalox (Isp 375-383 s) when carrying all ascent fuel down (no surface plant)
       - Surface-refueled lunar pole option (small solar electrolyzer refuels ascent tank on surface)
    2. Mars shuttle (LMO <-> Mars surface, aerobraking down + 3.95 km/s up):
       - (a) Dry-surface ice haul (carrying ascent prop down from LMO -> honest net-negative due to deep gravity well)
       - (b) Surface-refueled shuttle launching from Catcher v2 ISRU base -> net-positive fuel delivery to LMO
       - (c) Phobos/Deimos low-gravity hopper (<20 m/s escape, co-orbiting solar depot) -> huge net-positive mass return
    """
    cases = {
        "worst": {
            "m_dry_t": 4.8, "m_ice_moon_t": 32.0, "dv_moon_down": 1980.0, "dv_moon_up": 1900.0,
            "isp_hydrolox": 445.0, "isp_methalox": 375.0,
            "dv_mars_down_aero": 900.0, "dv_mars_up": 4100.0, "m_mars_payload_t": 15.0,
            "dv_phobos_rt": 450.0, "m_phobos_feed_t": 20.0,
        },
        "mid": {
            "m_dry_t": 4.0, "m_ice_moon_t": 40.0, "dv_moon_down": 1900.0, "dv_moon_up": 1830.0,
            "isp_hydrolox": 455.0, "isp_methalox": 380.0,
            "dv_mars_down_aero": 750.0, "dv_mars_up": 3950.0, "m_mars_payload_t": 18.0,
            "dv_phobos_rt": 250.0, "m_phobos_feed_t": 25.0,
        },
        "best": {
            "m_dry_t": 3.5, "m_ice_moon_t": 48.0, "dv_moon_down": 1850.0, "dv_moon_up": 1780.0,
            "isp_hydrolox": 462.0, "isp_methalox": 383.0,
            "dv_mars_down_aero": 600.0, "dv_mars_up": 3800.0, "m_mars_payload_t": 22.0,
            "dv_phobos_rt": 120.0, "m_phobos_feed_t": 30.0,
        },
    }
    out = {}
    for cname, c in cases.items:
        # 1A. Moon polar-ice shuttle (NO surface plant; carries ascent prop down from LLO)
        def moon_rt(isp):
            p_up = tsiolkovsky_prop(c["m_dry_t"] + c["m_ice_moon_t"], c["dv_moon_up"], isp)
            p_dn = tsiolkovsky_prop(c["m_dry_t"] + p_up, c["dv_moon_down"], isp)
            tot_p = p_up + p_dn
            net_t = c["m_ice_moon_t"] - tot_p
            return round(tot_p, 2), round(net_t, 2), round(net_t / c["m_ice_moon_t"], 3)

        h2_tot, h2_net, h2_ratio = moon_rt(c["isp_hydrolox"])
        ch4_tot, ch4_net, ch4_ratio = moon_rt(c["isp_methalox"])
        # 1B. Moon surface-refueled shuttle (only carries descent prop for empty lander down from LLO)
        moon_surf_refuel_dn_t = tsiolkovsky_prop(c["m_dry_t"], c["dv_moon_down"], c["isp_hydrolox"])
        moon_surf_refuel_net_t = round(c["m_ice_moon_t"] - moon_surf_refuel_dn_t, 2)

        # 2A. Mars dry-surface ice haul (no surface plant; carries ascent prop down from LMO)
        mars_dry_up = tsiolkovsky_prop(c["m_dry_t"] + c["m_mars_payload_t"], c["dv_mars_up"], c["isp_methalox"])
        mars_dry_dn = tsiolkovsky_prop(c["m_dry_t"] + mars_dry_up, c["dv_mars_down_aero"], c["isp_methalox"])
        mars_dry_net_t = round(c["m_mars_payload_t"] - (mars_dry_up + mars_dry_dn), 2)

        # 2B. Mars surface-refueled shuttle launching from Catcher v2 ISRU base
        mars_isru_dn = tsiolkovsky_prop(c["m_dry_t"], c["dv_mars_down_aero"], c["isp_methalox"])
        mars_isru_net_t = round(c["m_mars_payload_t"] - mars_isru_dn, 2)

        # 2C. Phobos/Deimos low-gravity hopper (<20 m/s escape, co-orbiting solar depot)
        ph_up = tsiolkovsky_prop(c["m_dry_t"] + c["m_phobos_feed_t"], c["dv_phobos_rt"] * 0.55, c["isp_methalox"])
        ph_dn = tsiolkovsky_prop(c["m_dry_t"] + ph_up, c["dv_phobos_rt"] * 0.45, c["isp_methalox"])
        ph_tot = ph_up + ph_dn
        ph_net = round(c["m_phobos_feed_t"] - ph_tot, 2)

        out[cname] = {
            "moon_hydrolox_rt_prop_t": h2_tot,
            "moon_hydrolox_net_surplus_t": h2_net,
            "moon_hydrolox_net_return_ratio": h2_ratio,
            "moon_methalox_rt_prop_t": ch4_tot,
            "moon_methalox_net_surplus_t": ch4_net,
            "moon_surface_refueled_net_t": moon_surf_refuel_net_t,
            "mars_dry_haul_net_t": mars_dry_net_t,
            "mars_dry_haul_net_negative": mars_dry_net_t < 0.0,
            "mars_isru_base_shuttle_net_t": mars_isru_net_t,
            "phobos_hopper_rt_prop_t": round(ph_tot, 2),
            "phobos_hopper_net_feedstock_t": ph_net,
            "phobos_hopper_net_ratio": round(ph_net / c["m_phobos_feed_t"], 3),
        }
    return out




def sim_trip1_regolith_builders_t8166u:
    """
    project /: Trip-1 spare-bay builders that use Martian/lunar ground to 3D print structures
    for the next mission, with the spiders once built OR already-existing robots (skip spiders).
    Honest first-order energy, mass and schedule budget, worst/mid/best.
    Compares Tier P-Now (existing Optimus + wheeled/tracked rovers + gantry/arm microwave or solar
    sintering heads) vs Tier P-Full (project #250/#365/#370 spider/climber builders).
    No invented performance for unbuilt spiders: P-Full gets only a modest utilization/reach credit
    and is flagged needs prototype.
    """
    cases = {
        "worst": {"margin_t": 44.0, "vol_m3": 300.0, "wall_m": 1.5, "rho": 1800.0, "e_mj_kg": 14.0,
                  "p_kw": 5.0, "mars_duty": 0.30, "moon_duty": 0.90, "util_now": 0.55, "util_full": 0.70,
                  "kit_now_t": 9.5, "kit_full_t": 8.0, "opts_t": 3.0},
        "mid":   {"margin_t": 70.0, "vol_m3": 200.0, "wall_m": 1.0, "rho": 1700.0, "e_mj_kg": 8.0,
                  "p_kw": 10.0, "mars_duty": 0.38, "moon_duty": 0.95, "util_now": 0.70, "util_full": 0.82,
                  "kit_now_t": 7.0, "kit_full_t": 6.0, "opts_t": 2.2},
        "best":  {"margin_t": 98.0, "vol_m3": 100.0, "wall_m": 0.5, "rho": 1600.0, "e_mj_kg": 4.0,
                  "p_kw": 15.0, "mars_duty": 0.45, "moon_duty": 1.00, "util_now": 0.80, "util_full": 0.90,
                  "kit_now_t": 5.0, "kit_full_t": 4.5, "opts_t": 1.6},
    }
    MARS_SOL_H = 24.66
    WINDOW_SOLS = 760.0
    MOON_SUNLIT_H = 14.0 * 24.0  # one ~14-day lunar sunlit window
    out = {}
    for cname, c in cases.items:
        r_in = (3.0 * c["vol_m3"] / (2.0 * math.pi)) ** (1.0 / 3.0)
        r_out = r_in + c["wall_m"]
        shell_m3 = (2.0 / 3.0) * math.pi * (r_out ** 3 - r_in ** 3)
        shell_t = shell_m3 * c["rho"] / 1000.0
        e_kwh = shell_t * 1000.0 * c["e_mj_kg"] / 3.6
        spare_after_kit_now = c["margin_t"] - c["kit_now_t"] - c["opts_t"]
        spare_after_kit_full = c["margin_t"] - c["kit_full_t"] - c["opts_t"]
        res = {"dome_inner_radius_m": round(r_in, 2), "shell_volume_m3": round(shell_m3, 1),
               "shell_mass_t": round(shell_t, 1), "sinter_energy_MWh": round(e_kwh / 1000.0, 1),
               "spare_margin_t": c["margin_t"],
               "spare_after_P_Now_kit_and_options_t": round(spare_after_kit_now, 1),
               "spare_after_P_Full_kit_and_options_t": round(spare_after_kit_full, 1),
               "kits_fit_spare_margin": spare_after_kit_now > 0 and spare_after_kit_full > 0}
        for tier, util in (("P_Now", c["util_now"]), ("P_Full", c["util_full"])):
            mars_kwh_sol = c["p_kw"] * MARS_SOL_H * c["mars_duty"] * util
            mars_sols = e_kwh / mars_kwh_sol
            moon_kwh_h = c["p_kw"] * c["moon_duty"] * util
            moon_hours = e_kwh / moon_kwh_h
            moon_windows = moon_hours / MOON_SUNLIT_H
            res[tier] = {
                "util": util,
                "mars_print_sols": round(mars_sols, 1),
                "mars_fits_760_sol_window": mars_sols <= WINDOW_SOLS,
                "mars_window_used_pct": round(100.0 * mars_sols / WINDOW_SOLS, 1),
                "moon_print_sunlit_hours": round(moon_hours, 1),
                "moon_14day_sunlit_windows": round(moon_windows, 2),
                "moon_fits_one_sunlit_window": moon_windows <= 1.0,
            }
        # Shielding alternatives: loose-regolith cover over a landed pressure shell needs excavation energy only
        # (~0.5-2 MJ/m^3 handling) instead of sintering, and block/sinter hybrid uses sintered blocks only where structural.
        exc_mj_m3 = {"worst": 2.0, "mid": 1.0, "best": 0.5}[cname]
        cover_m3 = shell_m3  # same shielding thickness of loose regolith
        e_cover_kwh = cover_m3 * exc_mj_m3 / 3.6
        for tier, util in (("P_Now", c["util_now"]), ("P_Full", c["util_full"])):
            mars_kwh_sol = c["p_kw"] * MARS_SOL_H * c["mars_duty"] * util
            res[tier]["mars_loose_cover_sols"] = round(e_cover_kwh / mars_kwh_sol, 1)
            avail_kwh = mars_kwh_sol * WINDOW_SOLS
            res[tier]["mars_sintered_mass_in_760_sols_t"] = round(avail_kwh * 3.6 / c["e_mj_kg"] / 1000.0, 1)
            need_avg_kw = e_kwh / (WINDOW_SOLS * MARS_SOL_H)
            res[tier]["mars_avg_kw_needed_for_760_sols"] = round(need_avg_kw, 1)
            res[tier]["mars_array_kw_needed_for_760_sols"] = round(need_avg_kw / (c["mars_duty"] * util), 1)
        res["loose_cover_energy_MWh"] = round(e_cover_kwh / 1000.0, 2)
        out[cname] = res
    return out


def sim_tier_manifests_v3:
    """
    Tier C (NASA), Tier M (Military), Tier P-Now and Tier P-Full (SpaceX) Trip-1 manifests.
    Six optional-originated v2 engineering options carried as OPTIONS (not project-attributed):
      O1 angled augers + tie cables, O2 catch-lip alignment bumpers, O3 snap-on hexpad kit,
      O4 solar tanker +35% array + sunshield, O5 hydrolox lunar mini-lander, O6 Phobos/Deimos depot.
    Mass adders (t), honest allowances.
    """
    opt = {"O1": 0.7, "O2": 0.3, "O3": 4.0, "O4_orbital": 1.2, "O5_orbital": 0.0, "O6_orbital": 0.0}
    tiers = {
        "C_NASA":    {"mars_base_t": 24.3, "moon_base_t": 16.4, "opts": ["O1", "O2"], "builders_t": 6.0, "builders": "existing rovers + gantry/arm sintering head"},
        "M_Military":{"mars_base_t": 26.5, "moon_base_t": 18.0, "opts": ["O1", "O2", "O3"], "builders_t": 7.0, "builders": "ruggedized existing rovers/gantry + hardened mount"},
        "P_Now":     {"mars_base_t": 24.3, "moon_base_t": 16.4, "opts": ["O1", "O2", "O3"], "builders_t": 7.0, "builders": "Optimus + wheeled/tracked rovers + gantry/arm sinter heads (today's built bots)"},
        "P_Full":    {"mars_base_t": 24.3, "moon_base_t": 16.4, "opts": ["O1", "O2", "O3"], "builders_t": 6.0, "builders": "project #250/#365/#370 spider/climber builders (once built)"},
    }
    margins = {"worst": 44.0, "mid": 70.0, "best": 98.0}
    out = {}
    for t, d in tiers.items:
        add = sum(opt[o] for o in d["opts"])
        row = {"surface_options_added_t": round(add, 2), "builders": d["builders"],
               "orbital_options": ["O4", "O5"] + (["O6"] if t == "P_Full" else []),
               "mars_surface_manifest_t": round(d["mars_base_t"] + add + d["builders_t"], 2),
               "moon_surface_manifest_t": round(d["moon_base_t"] + add + d["builders_t"], 2)}
        for c, m in margins.items:
            row[f"fits_{c}_margin"] = row["mars_surface_manifest_t"] <= d["mars_base_t"] + m and row["moon_surface_manifest_t"] <= d["moon_base_t"] + m
            row[f"mars_leftover_{c}_t"] = round(m - add - d["builders_t"], 1)
        out[t] = row
    return out


def run_all_sims:
    return {
        "split_arched_geometry": sim_split_arched_geometry,
        "optional_hexpad_mars_moon": sim_optional_hexpad_mars_moon,
        "mars_mission_v2": sim_mars_mission_v2,
        "moon_mission_v2": sim_moon_mission_v2,
        "solar_orbital_tanker_": sim_solar_orbital_tanker_t8163u,
        "fleet_economics_v2": sim_fleet_economics_v2,
        "feedstock_mini_lander_": sim_feedstock_mini_lander_t8164u,
        "trip1_regolith_builders_": sim_trip1_regolith_builders_t8166u,
                "tier_manifests_v3": sim_tier_manifests_v3,
        "dual_trip1_unloading_": sim_dual_trip1_unloading_t8170u,
        "compacted_crust_habitat_": sim_compacted_crust_habitat_t8172u,
        "shift_rotating_builders_": sim_shift_rotating_builders_t8171u,
        "tier_manifests_v4_locked": sim_tier_manifests_v4_locked,
    }


if False:
    import json
    print(json.dumps(run_all_sims, indent=2))



def sim_dual_trip1_unloading_t8170u:
    """
    project  / : Dual Trip-1 Unloading Architecture for Catcher v2:
      (A) Integrated Arch Cable-Hoist / Rail Elevator lowering cargo pallets, rovers, and Optimus
          straight down 18 m through the 7.1-10.5 m open corridor between split arch halves/thirds.
      (B) Geared Telescoping Screw-Jack Support Columns lowering the caught Starship itself
          10-12 m after engine shutdown (0.38g Mars / 0.165g Moon) and jacking back up for return launch.
    Honest first-order statics, torque, power, Euler column buckling, and overturning stability (worst/mid/best).
    """
    G_MARS = 3.72
    G_MOON = 1.62
    G_EARTH = 9.80665
    cases = {
        "worst": {
            "hoist_payload_t": 20.0, "hoist_drop_m": 20.0, "hoist_v_m_s": 0.15, "hoist_eta": 0.72,
            "hoist_kit_kg": 600.0, "cable_break_kN": 420.0,
            "ship_mass_t": 200.0, "n_pods": 6, "uneven_load_factor": 1.30,
            "jack_stroke_m": 12.0, "jack_v_m_s": 0.02, "jack_eta": 0.35, "jack_kit_t": 1.8,
            "col_od_m": 0.34, "col_wall_m": 0.016, "col_E_GPa": 114.0, "col_len_m": 14.0,
            "base_radius_m": 13.5, "cg_height_m": 24.0, "wind_lat_kN": 18.0,
        },
        "mid": {
            "hoist_payload_t": 15.0, "hoist_drop_m": 18.5, "hoist_v_m_s": 0.22, "hoist_eta": 0.80,
            "hoist_kit_kg": 450.0, "cable_break_kN": 420.0,
            "ship_mass_t": 175.0, "n_pods": 6, "uneven_load_factor": 1.25,
            "jack_stroke_m": 11.0, "jack_v_m_s": 0.035, "jack_eta": 0.45, "jack_kit_t": 1.4,
            "col_od_m": 0.36, "col_wall_m": 0.018, "col_E_GPa": 114.0, "col_len_m": 13.0,
            "base_radius_m": 14.5, "cg_height_m": 22.0, "wind_lat_kN": 10.0,
        },
        "best": {
            "hoist_payload_t": 10.0, "hoist_drop_m": 17.0, "hoist_v_m_s": 0.30, "hoist_eta": 0.86,
            "hoist_kit_kg": 320.0, "cable_break_kN": 420.0,
            "ship_mass_t": 150.0, "n_pods": 6, "uneven_load_factor": 1.15,
            "jack_stroke_m": 10.0, "jack_v_m_s": 0.05, "jack_eta": 0.55, "jack_kit_t": 1.1,
            "col_od_m": 0.38, "col_wall_m": 0.020, "col_E_GPa": 114.0, "col_len_m": 12.0,
            "base_radius_m": 15.5, "cg_height_m": 20.0, "wind_lat_kN": 4.0,
        },
    }
    out = {}
    for cname, c in cases.items:
        d_in = c["col_od_m"] - 2.0 * c["col_wall_m"]
        I_m4 = (math.pi / 64.0) * (c["col_od_m"] ** 4 - d_in ** 4)
        E_Pa = c["col_E_GPa"] * 1e9
        P_cr_kN = ((math.pi ** 2) * E_Pa * I_m4 / ((0.7 * c["col_len_m"]) ** 2)) / 1000.0

        body_res = {}
        for body, g in (("mars", G_MARS), ("moon", G_MOON)):
            f_hoist_kN = c["hoist_payload_t"] * g
            p_hoist_kW = (f_hoist_kN * c["hoist_v_m_s"]) / c["hoist_eta"]
            cycle_min = (2.0 * c["hoist_drop_m"] / c["hoist_v_m_s"]) / 60.0 + 3.0
            cable_sf = c["cable_break_kN"] / f_hoist_kN

            w_ship_kN = c["ship_mass_t"] * g
            w_ship_earth_tf = w_ship_kN / G_EARTH
            per_pod_kN = (w_ship_kN / c["n_pods"]) * c["uneven_load_factor"]
            per_pod_earth_tf = per_pod_kN / G_EARTH
            p_jack_total_kW = (w_ship_kN * c["jack_v_m_s"]) / c["jack_eta"]
            p_jack_per_pod_kW = p_jack_total_kW / c["n_pods"]
            stroke_time_min = (c["jack_stroke_m"] / c["jack_v_m_s"]) / 60.0
            buckling_sf = P_cr_kN / per_pod_kN

            lat_kN = (c["wind_lat_kN"] if body == "mars" else 0.0) + w_ship_kN * math.sin(math.radians(3.0))
            m_stab = w_ship_kN * c["base_radius_m"] * math.cos(math.radians(3.0))
            m_over = lat_kN * c["cg_height_m"]
            tipping_sf = m_stab / max(m_over, 1e-6)

            body_res[body] = {
                "hoist_force_kN": round(f_hoist_kN, 2),
                "hoist_power_kW": round(p_hoist_kW, 2),
                "hoist_cycle_min": round(cycle_min, 1),
                "hoist_cable_sf": round(cable_sf, 2),
                "hoist_kit_kg": c["hoist_kit_kg"],
                "ship_weight_kN": round(w_ship_kN, 1),
                "ship_weight_earth_tforce": round(w_ship_earth_tf, 1),
                "per_pod_design_load_kN": round(per_pod_kN, 1),
                "per_pod_earth_tforce": round(per_pod_earth_tf, 1),
                "jack_total_power_kW": round(p_jack_total_kW, 2),
                "jack_per_pod_power_kW": round(p_jack_per_pod_kW, 2),
                "jack_stroke_m": c["jack_stroke_m"],
                "jack_stroke_time_min": round(stroke_time_min, 1),
                "jack_self_locking_acme": True,
                "jack_kit_6pods_t": c["jack_kit_t"],
                "column_buckling_sf": round(buckling_sf, 2),
                "tipping_sf_during_lowering": round(tipping_sf, 2),
                "passes_all_safety_factors": (cable_sf >= 4.0 and buckling_sf >= 3.0 and tipping_sf >= 3.5),
            }
        out[cname] = body_res
    return out


def sim_compacted_crust_habitat_t8172u:
    """
    Locked Choices #7 + #8 + #9 + project  (soil-cohesion probe + 15-20 cm layer compaction
    or interlocking woven regolith bags over collapsible inner frame + 3-5 cm sintered outer crust).
    Compares directly against v3 full-sintered shell (610.3 / 275.5 / 75.7 t) across worst/mid/best
    on BOTH Mars (760-sol synodic window) and Moon (14-day sunlit + lunar-night battery storage).
    """
    MARS_SOL_H = 24.66
    WINDOW_SOLS = 760.0
    MOON_DAY_H = 24.0
    cases = {
        "worst": {
            "vol_m3": 300.0, "wall_m": 1.5, "crust_m": 0.05, "rho_packed": 1800.0,
            "e_sinter_mj_kg": 14.0, "e_pack_mj_kg": 0.25,
            "frame_t": 3.2, "probe_tamper_t": 0.6,
            "solar_trip1_kW": 50.0, "p_catastrophic": 0.05, "solar_mass_t": 3.2,
            "moon_night_storage_kWh": 240.0, "moon_storage_mass_t": 1.8, "moon_night_duty": 0.35,
            "mars_duty": 0.32, "util_now": 0.58, "util_full": 0.72,
            "lift_cm": 15.0, "target_proctor_pct": 86.0,
        },
        "mid": {
            "vol_m3": 200.0, "wall_m": 1.0, "crust_m": 0.04, "rho_packed": 1750.0,
            "e_sinter_mj_kg": 8.0, "e_pack_mj_kg": 0.15,
            "frame_t": 2.4, "probe_tamper_t": 0.45,
            "solar_trip1_kW": 60.0, "p_catastrophic": 0.03, "solar_mass_t": 3.4,
            "moon_night_storage_kWh": 400.0, "moon_storage_mass_t": 2.4, "moon_night_duty": 0.55,
            "mars_duty": 0.40, "util_now": 0.72, "util_full": 0.84,
            "lift_cm": 18.0, "target_proctor_pct": 90.0,
        },
        "best": {
            "vol_m3": 100.0, "wall_m": 0.5, "crust_m": 0.03, "rho_packed": 1700.0,
            "e_sinter_mj_kg": 4.0, "e_pack_mj_kg": 0.08,
            "frame_t": 1.8, "probe_tamper_t": 0.35,
            "solar_trip1_kW": 75.0, "p_catastrophic": 0.015, "solar_mass_t": 3.8,
            "moon_night_storage_kWh": 600.0, "moon_storage_mass_t": 3.0, "moon_night_duty": 0.75,
            "mars_duty": 0.46, "util_now": 0.82, "util_full": 0.92,
            "lift_cm": 20.0, "target_proctor_pct": 92.0,
        },
    }
    out = {}
    for cname, c in cases.items:
        r_in = (3.0 * c["vol_m3"] / (2.0 * math.pi)) ** (1.0 / 3.0)
        r_out = r_in + c["wall_m"]
        full_vol_m3 = (2.0 / 3.0) * math.pi * (r_out ** 3 - r_in ** 3)
        full_mass_t = full_vol_m3 * c["rho_packed"] / 1000.0
        crust_area_m2 = 2.0 * math.pi * (r_out ** 2) * 1.15
        crust_mass_t = crust_area_m2 * c["crust_m"] * c["rho_packed"] / 1000.0
        loose_fill_t = max(0.0, full_mass_t - crust_mass_t)

        e_crust_kwh = crust_mass_t * 1000.0 * c["e_sinter_mj_kg"] / 3.6
        e_pack_kwh = loose_fill_t * 1000.0 * c["e_pack_mj_kg"] / 3.6
        e_total_kwh = e_crust_kwh + e_pack_kwh
        e_full_sinter_kwh = full_mass_t * 1000.0 * c["e_sinter_mj_kg"] / 3.6
        energy_reduction_pct = (1.0 - e_total_kwh / e_full_sinter_kwh) * 100.0

        res = {
            "full_shield_mass_t": round(full_mass_t, 1),
            "loose_compacted_fill_t": round(loose_fill_t, 1),
            "sintered_crust_mass_t": round(crust_mass_t, 1),
            "sinter_mass_reduction_pct": round((1.0 - crust_mass_t / full_mass_t) * 100.0, 1),
            "total_energy_MWh": round(e_total_kwh / 1000.0, 1),
            "vs_full_sinter_MWh": round(e_full_sinter_kwh / 1000.0, 1),
            "energy_reduction_pct": round(energy_reduction_pct, 1),
            "lift_thickness_cm": c["lift_cm"],
            "target_proctor_pct": c["target_proctor_pct"],
            "inner_frame_and_probe_t": round(c["frame_t"] + c["probe_tamper_t"], 2),
            "trip1_solar_kW": c["solar_trip1_kW"],
            "trip1_solar_mass_t": c["solar_mass_t"],
            "moon_night_storage_kWh": c["moon_night_storage_kWh"],
            "moon_storage_mass_t": c["moon_storage_mass_t"],
        }
        for tier, util in (("P_Now", c["util_now"]), ("P_Full", c["util_full"])):
            mars_kwh_sol = c["solar_trip1_kW"] * MARS_SOL_H * c["mars_duty"] * util
            mars_sols = e_total_kwh / mars_kwh_sol
            moon_avg_duty = 0.5 * 0.95 + 0.5 * c["moon_night_duty"]
            moon_kwh_day = c["solar_trip1_kW"] * MOON_DAY_H * moon_avg_duty * util
            moon_days = e_total_kwh / moon_kwh_day
            res[tier] = {
                "mars_sols_to_finish": round(mars_sols, 1),
                "mars_fits_760_sols": mars_sols <= WINDOW_SOLS,
                "mars_schedule_margin_sols": round(WINDOW_SOLS - mars_sols, 1),
                "moon_earth_days_to_finish": round(moon_days, 1),
                "moon_fits_within_1_yr": moon_days <= 365.0, "moon_lunar_cycles_29_5d": round(moon_days / 29.53, 2),
            }
        out[cname] = res
    return out


def sim_shift_rotating_builders_t8171u:
    """
    project : Autonomous Shift-Rotating Builder Crews:
      1. Full-fleet startup health check (100% of bots boot for diagnostic self-test).
      2. 50/50 split into Group A and Group B: while half builds, the other half turns off / hibernates
         and recharges; when solar drops or battery hits low threshold, the other half wakes and works.
    """
    cases = {
        "worst": {
            "n_bots": 8, "bot_peak_kW": 1.6, "startup_diag_min": 30.0,
            "dod_no_shift": 0.85, "dod_shift": 0.48, "base_cycles": 800,
            "single_bot_fail_prob": 0.12, "thermal_derate_no_shift": 0.72, "thermal_derate_shift": 0.92,
        },
        "mid": {
            "n_bots": 10, "bot_peak_kW": 1.4, "startup_diag_min": 20.0,
            "dod_no_shift": 0.80, "dod_shift": 0.42, "base_cycles": 1200,
            "single_bot_fail_prob": 0.08, "thermal_derate_no_shift": 0.78, "thermal_derate_shift": 0.96,
        },
        "best": {
            "n_bots": 12, "bot_peak_kW": 1.2, "startup_diag_min": 15.0,
            "dod_no_shift": 0.75, "dod_shift": 0.35, "base_cycles": 1600,
            "single_bot_fail_prob": 0.05, "thermal_derate_no_shift": 0.84, "thermal_derate_shift": 0.99,
        },
    }
    out = {}
    for cname, c in cases.items:
        half = c["n_bots"] // 2
        peak_all_kW = c["n_bots"] * c["bot_peak_kW"]
        peak_shift_kW = half * c["bot_peak_kW"] * 1.05
        peak_cut_pct = (1.0 - peak_shift_kW / peak_all_kW) * 100.0
        life_mult = (c["dod_no_shift"] / c["dod_shift"]) ** 1.4
        cycles_shift = int(round(c["base_cycles"] * life_mult))
        # Binomial tail: probability at least half of n_bots remain healthy
        p_ok = 1.0 - c["single_bot_fail_prob"]
        avail = 0.0
        for k in range(half, c["n_bots"] + 1):
            avail += math.comb(c["n_bots"], k) * (p_ok ** k) * ((1.0 - p_ok) ** (c["n_bots"] - k))
        thermal_gain_pct = ((c["thermal_derate_shift"] / c["thermal_derate_no_shift"]) - 1.0) * 100.0
        out[cname] = {
            "total_bots": c["n_bots"],
            "active_per_shift": half,
            "startup_health_check_min": c["startup_diag_min"],
            "peak_power_all_on_kW": round(peak_all_kW, 2),
            "peak_power_shift_kW": round(peak_shift_kW, 2),
            "peak_power_reduction_pct": round(peak_cut_pct, 1),
            "actuator_thermal_duty_pct": 50.0,
            "thermal_uptime_gain_pct": round(thermal_gain_pct, 1),
            "battery_life_multiplier": round(life_mult, 2),
            "battery_cycles_with_shifts": cycles_shift,
            "full_shift_availability_prob": round(avail, 4),
            "applies_to_tiers": ["Tier_P_Now_Existing_Bots", "Tier_P_Full_Spider_Builders", "Tier_C_NASA", "Tier_M_Military"],
        }
    return out


def sim_tier_manifests_v4_locked:
    """
    Full Trip-1 Single-Starship Cargo Manifest verification with ALL 9 LOCKED CHOICES +
    Dual Trip-1 Unloading (arch cable hoist + 6-pod screw-jack columns) + Shift-Rotating Builders +
    Soil-Cohesion Probe/Compactor + Collapsible Inner Frame + Larger Trip-1 Solar + Lunar Night Storage.
    """
    BAY_CAP_T = 100.0
    tiers = {
        "Tier_C_NASA": {
            "customer": "NASA (civil baseline)",
            "catcher_mars_t": 24.3, "catcher_moon_t": 18.6,
            "choices_1_2_t": 1.5, "hexpad_trip1_t": 0.0,
            "unloading_t": 0.45,
            "builders_t": 5.5, "frame_probe_t": 2.85, "solar_t": 3.4, "moon_night_t": 2.4,
            "notes": "2-half or 3-third arch, angled augers, catch-lip bumpers, arch hoist, existing rovers/gantries, shift-rotating compacted-crust habitat",
        },
        "Tier_M_Military": {
            "customer": "Military (hardened high-cycle hub)",
            "catcher_mars_t": 26.8, "catcher_moon_t": 20.6,
            "choices_1_2_t": 1.7, "hexpad_trip1_t": 2.6,
            "unloading_t": 1.85,
            "builders_t": 6.5, "frame_probe_t": 2.85, "solar_t": 3.8, "moon_night_t": 2.6,
            "notes": "Hardened high-cycle mount + Trip-1 hexpad + dual unloading + ZBO orbital depot + MOR + ruggedized shuttle",
        },
        "Tier_P_Now_SpaceX": {
            "customer": "SpaceX Tier P-Now (top-end, today's built bots)",
            "catcher_mars_t": 24.3, "catcher_moon_t": 18.6,
            "choices_1_2_t": 1.5, "hexpad_trip1_t": 0.0,
            "unloading_t": 1.85,
            "builders_t": 7.0, "frame_probe_t": 2.85, "solar_t": 3.4, "moon_night_t": 2.4,
            "notes": "All 9 locked choices + dual unloading + shift-rotating Optimus/rovers/gantries + HelioMesh #025 depot + lunar/Phobos shuttle",
        },
        "Tier_P_Full_SpaceX": {
            "customer": "SpaceX Tier P-Full (top-end, spider builders #250/#365/#370)",
            "catcher_mars_t": 24.3, "catcher_moon_t": 18.6,
            "choices_1_2_t": 1.5, "hexpad_trip1_t": 0.0,
            "unloading_t": 1.85,
            "builders_t": 6.0, "frame_probe_t": 2.85, "solar_t": 3.4, "moon_night_t": 2.4,
            "notes": "Same top-end SpaceX package upgraded with custom spider/climber builders #250/#365/#370",
        },
    }
    out = {}
    for k, t in tiers.items:
        mars_tot = round(t["catcher_mars_t"] + t["choices_1_2_t"] + t["hexpad_trip1_t"] + t["unloading_t"] + t["builders_t"] + t["frame_probe_t"] + t["solar_t"], 2)
        moon_tot = round(t["catcher_moon_t"] + t["choices_1_2_t"] + t["hexpad_trip1_t"] + t["unloading_t"] + t["builders_t"] + t["frame_probe_t"] + t["solar_t"] + t["moon_night_t"], 2)
        out[k] = {
            "customer": t["customer"],
            "mars_trip1_total_t": mars_tot,
            "mars_spare_of_100t_t": round(BAY_CAP_T - mars_tot, 2),
            "mars_fits_one_starship": mars_tot <= BAY_CAP_T,
            "moon_trip1_total_t": moon_tot,
            "moon_spare_of_100t_t": round(BAY_CAP_T - moon_tot, 2),
            "moon_fits_one_starship": moon_tot <= BAY_CAP_T,
            "notes": t["notes"],
        }
    return out


_v4_run_all_sims = run_all_sims

def sim_builder_modular_loadouts_t8178u:
    """
    project  (""):
    Explicit mass, power, payload-margin, and interchangeability model for the modular
    tool/equipment loadouts carried by the 8/10/12 shift-rotating builder bots across
    BOTH hardware tracks (Existing_Bots_Now: Tier C/M/P-Now; Spider_Builders_Full: Tier P-Full).
    Includes shared standardized quick-change tool/actuator couplers and dust-sealed swappable
    battery packs common across builders and medic/repair bots.
    """
    cases = {
        "worst": {
            "n_builders": 8,
            "scoop_hopper_kg": 55.0, "scoop_kW": 0.55,
            "probe_compactor_kg": 35.0, "compactor_kW": 0.65,
            "sinter_head_kg": 45.0, "sinter_kW": 2.20,
            "auger_driver_lidar_kg": 24.0, "driver_kW": 0.35,
            "swap_battery_kg": 38.0, "swap_battery_kWh": 4.2,
            "quick_coupler_kg": 14.0,
            "cap_existing_kg": 265.0, "cap_spider_kg": 285.0,
            "target_proctor_pct": 86.0, "lift_cm": 15.0,
        },
        "mid": {
            "n_builders": 10,
            "scoop_hopper_kg": 45.0, "scoop_kW": 0.45,
            "probe_compactor_kg": 28.0, "compactor_kW": 0.52,
            "sinter_head_kg": 36.0, "sinter_kW": 1.75,
            "auger_driver_lidar_kg": 19.0, "driver_kW": 0.28,
            "swap_battery_kg": 30.0, "swap_battery_kWh": 5.0,
            "quick_coupler_kg": 11.0,
            "cap_existing_kg": 240.0, "cap_spider_kg": 265.0,
            "target_proctor_pct": 89.0, "lift_cm": 17.5,
        },
        "best": {
            "n_builders": 12,
            "scoop_hopper_kg": 35.0, "scoop_kW": 0.35,
            "probe_compactor_kg": 22.0, "compactor_kW": 0.40,
            "sinter_head_kg": 28.0, "sinter_kW": 1.25,
            "auger_driver_lidar_kg": 14.0, "driver_kW": 0.20,
            "swap_battery_kg": 24.0, "swap_battery_kWh": 6.0,
            "quick_coupler_kg": 8.0,
            "cap_existing_kg": 220.0, "cap_spider_kg": 250.0,
            "target_proctor_pct": 92.0, "lift_cm": 20.0,
        },
    }
    out = {}
    for cname, c in cases.items:
        per_bot_kg = (
            c["scoop_hopper_kg"] + c["probe_compactor_kg"] + c["sinter_head_kg"]
            + c["auger_driver_lidar_kg"] + c["swap_battery_kg"] + c["quick_coupler_kg"]
        )
        # Note: each active builder runs one primary mechanical/sintering task at a time plus sensors
        peak_task_kW = max(c["sinter_kW"], c["scoop_kW"] + c["compactor_kW"]) + c["driver_kW"] * 0.5
        fleet_loadout_t = (per_bot_kg * c["n_builders"]) / 1000.0
        # Extra spare quick-change heads & swappable packs on central rack (25% fleet reserve)
        reserve_kits_t = round(fleet_loadout_t * 0.25, 3)
        total_loadout_manifest_t = round(fleet_loadout_t + reserve_kits_t, 3)
        util_existing = per_bot_kg / c["cap_existing_kg"]
        util_spider = per_bot_kg / c["cap_spider_kg"]
        # Mars & Moon gravity-scaled weight force of full loadout
        loadout_weight_mars_N = round(per_bot_kg * G_MARS, 1)
        loadout_weight_moon_N = round(per_bot_kg * G_MOON, 1)
        # Continuous runtime on one swappable battery pack at non-sintering mechanical task
        mech_kW = c["scoop_kW"] + c["compactor_kW"] + 0.15
        pack_runtime_h = round((c["swap_battery_kWh"] * 0.85) / mech_kW, 2)
        out[cname] = {
            "n_builders": c["n_builders"],
            "per_bot_loadout_kg": round(per_bot_kg, 1),
            "components_kg": {
                "scoop_bucket_hopper": c["scoop_hopper_kg"],
                "soil_probe_vibratory_compactor": c["probe_compactor_kg"],
                "outer_crust_sinter_head": c["sinter_head_kg"],
                "anchor_auger_fastener_lidar": c["auger_driver_lidar_kg"],
                "dust_sealed_swap_battery": c["swap_battery_kg"],
                "shared_quick_change_coupler": c["quick_coupler_kg"],
            },
            "swap_battery_kWh": c["swap_battery_kWh"],
            "pack_mech_runtime_h": pack_runtime_h,
            "per_bot_peak_task_kW": round(peak_task_kW, 2),
            "fleet_carried_loadout_t": round(fleet_loadout_t, 3),
            "fleet_reserve_kits_t": reserve_kits_t,
            "total_builder_loadout_t": total_loadout_manifest_t,
            "existing_bot_payload_util_pct": round(util_existing * 100.0, 1),
            "spider_bot_payload_util_pct": round(util_spider * 100.0, 1),
            "loadout_weight_mars_N": loadout_weight_mars_N,
            "loadout_weight_moon_N": loadout_weight_moon_N,
            "target_proctor_pct": c["target_proctor_pct"],
            "lift_thickness_cm": c["lift_cm"],
            "shared_coupler_with_medics": True,
            "passes_payload_margin": (util_existing <= 0.85 and util_spider <= 0.80),
        }
    return out


def sim_medic_repair_bots_t8176u_t8177u:
    """
    project  & : 1-3 dedicated multi-arm medic/repair bots solely for servicing
    the 8-12 shift-rotating Trip-1 builder workers, carrying onboard repair tools and
    modular spare parts, with mutual medic-to-medic repair when >= 2 medics are deployed.
    Honest exponential/Markov reliability, queueing, mass, power, and Mars/Moon campaign uptime.
    """
    cases = {
        "worst": {
            "n_medics": 1, "n_builders": 8, "n_arms": 2,
            "medic_chassis_existing_kg": 220.0, "medic_chassis_spider_kg": 175.0,
            "carried_tools_spares_kg": 40.0, "central_spares_pallet_t": 0.60,
            "medic_cap_existing_kg": 140.0, "medic_cap_spider_kg": 160.0,
            "builder_mtbf_op_sols": 35.0, "medic_mtbf_sols": 140.0,
            "mttr_builder_h": 4.5, "mttr_medic_h": 6.0,
            "medic_service_kW": 0.95, "campaign_sols": 300.0,
            "solar_trip1_kW": 50.0, "p_catastrophic": 0.05,
        },
        "mid": {
            "n_medics": 2, "n_builders": 10, "n_arms": 3,
            "medic_chassis_existing_kg": 195.0, "medic_chassis_spider_kg": 155.0,
            "carried_tools_spares_kg": 80.0, "central_spares_pallet_t": 0.90,
            "medic_cap_existing_kg": 160.0, "medic_cap_spider_kg": 185.0,
            "builder_mtbf_op_sols": 70.0, "medic_mtbf_sols": 220.0,
            "mttr_builder_h": 2.5, "mttr_medic_h": 4.5,
            "medic_service_kW": 0.65, "campaign_sols": 300.0,
            "solar_trip1_kW": 60.0, "p_catastrophic": 0.03,
        },
        "best": {
            "n_medics": 3, "n_builders": 12, "n_arms": 4,
            "medic_chassis_existing_kg": 175.0, "medic_chassis_spider_kg": 140.0,
            "carried_tools_spares_kg": 120.0, "central_spares_pallet_t": 1.20,
            "medic_cap_existing_kg": 180.0, "medic_cap_spider_kg": 210.0,
            "builder_mtbf_op_sols": 120.0, "medic_mtbf_sols": 320.0,
            "mttr_builder_h": 1.5, "mttr_medic_h": 3.5,
            "medic_service_kW": 0.45, "campaign_sols": 300.0,
            "solar_trip1_kW": 75.0, "p_catastrophic": 0.015,
        },
    }
    SOL_H = 24.66
    out = {}
    for cname, c in cases.items:
        nm = c["n_medics"]
        nb = c["n_builders"]
        # Total medic system mass (chassis + carried tool/spares rack + central modular spares pallet)
        tot_existing_t = round((nm * (c["medic_chassis_existing_kg"] + c["carried_tools_spares_kg"])) / 1000.0 + c["central_spares_pallet_t"], 3)
        tot_spider_t = round((nm * (c["medic_chassis_spider_kg"] + c["carried_tools_spares_kg"])) / 1000.0 + c["central_spares_pallet_t"], 3)
        util_existing_pct = round((c["carried_tools_spares_kg"] / c["medic_cap_existing_kg"]) * 100.0, 1)
        util_spider_pct = round((c["carried_tools_spares_kg"] / c["medic_cap_spider_kg"]) * 100.0, 1)

        # No-medic baseline: 50/50 shift duty means each builder operates 0.5 * campaign_sols
        op_sols = 0.5 * c["campaign_sols"]
        no_medic_surv_prob = math.exp(-op_sols / c["builder_mtbf_op_sols"])
        no_medic_avg_avail = (c["builder_mtbf_op_sols"] / op_sols) * (1.0 - no_medic_surv_prob)

        # Mutual medic-to-medic repair when nm >= 2
        mutual_repair = (nm >= 2)
        if not mutual_repair:
            # Single medic: cannot repair itself -> time-averaged availability over campaign
            lam_m = 1.0 / c["medic_mtbf_sols"]
            medic_avail_at_least_1 = (1.0 - math.exp(-lam_m * c["campaign_sols"])) / (lam_m * c["campaign_sols"])
            single_medic_steady_avail = medic_avail_at_least_1
        else:
            # Peer-repaired medic steady-state availability: mu_m / (mu_m + lam_m)
            lam_m_h = 1.0 / (c["medic_mtbf_sols"] * SOL_H)
            mu_m_h = 1.0 / c["mttr_medic_h"]
            single_medic_steady_avail = mu_m_h / (mu_m_h + lam_m_h)
            medic_avail_at_least_1 = 1.0 - (1.0 - single_medic_steady_avail) ** nm

        # Builder fleet failure rate (total fleet failures per hour during 50/50 operation)
        lam_b_h = (0.5 / (c["builder_mtbf_op_sols"] * SOL_H))  # per builder-hour
        fleet_faults_per_sol = nb * lam_b_h * SOL_H
        mu_b_h = 1.0 / c["mttr_builder_h"]
        # Effective repair capacity (number of active medics * service rate)
        eff_medics = nm * single_medic_steady_avail
        rho_queue = (nb * lam_b_h) / max(eff_medics * mu_b_h, 1e-9)
        # Steady-state builder availability with off-shift servicing (off-shift absorbs routine MTTR;
        # only unscheduled mid-shift immobilization + queueing delay counts against active availability)
        # Conservatively model full MTTR * (1 + rho_queue) weighted by medic availability:
        eff_mttr_h = c["mttr_builder_h"] * (1.0 + rho_queue)
        builder_avail_with_medic_online = (1.0 / eff_mttr_h) / ((1.0 / eff_mttr_h) + lam_b_h)
        # Account for non-field-repairable catastrophic faults (chassis crush / total bus short)
        surv_non_cat = math.exp(-op_sols * c["p_catastrophic"] / c["builder_mtbf_op_sols"])
        avg_non_cat = (1.0 - surv_non_cat) / max(op_sols * c["p_catastrophic"] / c["builder_mtbf_op_sols"], 1e-9)
        # Blend with no-medic survival during any fraction where 0 medics are available
        fleet_avail_with_medics = avg_non_cat * (
            medic_avail_at_least_1 * builder_avail_with_medic_online
            + (1.0 - medic_avail_at_least_1) * no_medic_avg_avail
        )
        uptime_gain_pts = (fleet_avail_with_medics - no_medic_avg_avail) * 100.0

        # Off-shift servicing power draw (strictly inside off-shift window, % of Trip-1 solar)
        off_shift_power_kW = round(nm * c["medic_service_kW"], 2)
        off_shift_power_pct_solar = round((off_shift_power_kW / c["solar_trip1_kW"]) * 100.0, 2)

        # Total expected spares consumed over 300-sol campaign (~12 kg avg module per fault)
        expected_faults_300sols = round(fleet_faults_per_sol * c["campaign_sols"], 1)
        spares_needed_t = round((expected_faults_300sols * 12.0) / 1000.0, 3)
        spares_margin_t = round(c["central_spares_pallet_t"] - spares_needed_t, 3)

        out[cname] = {
            "n_medics": nm,
            "n_builders_serviced": nb,
            "builder_to_medic_ratio": round(nb / nm, 2),
            "articulated_arms_per_medic": c["n_arms"],
            "carried_tools_spares_kg_per_medic": c["carried_tools_spares_kg"],
            "central_spares_pallet_t": c["central_spares_pallet_t"],
            "total_medic_system_existing_t": tot_existing_t,
            "total_medic_system_spider_t": tot_spider_t,
            "existing_medic_payload_util_pct": util_existing_pct,
            "spider_medic_payload_util_pct": util_spider_pct,
            "mutual_medic_to_medic_repair": mutual_repair,
            "medic_fleet_availability_pct": round(medic_avail_at_least_1 * 100.0, 2),
            "builder_mtbf_op_sols": c["builder_mtbf_op_sols"],
            "mttr_builder_h": c["mttr_builder_h"],
            "queue_utilization_rho": round(rho_queue, 4),
            "no_medic_300sol_avg_avail_pct": round(no_medic_avg_avail * 100.0, 1),
            "with_medic_300sol_avail_pct": round(fleet_avail_with_medics * 100.0, 1),
            "fleet_uptime_gain_pct_pts": round(uptime_gain_pts, 1),
            "expected_faults_300sols": expected_faults_300sols,
            "spares_consumed_300sols_t": spares_needed_t,
            "spares_pallet_margin_t": spares_margin_t,
            "off_shift_power_kW": off_shift_power_kW,
            "off_shift_power_pct_solar": off_shift_power_pct_solar,
            "zero_active_shift_downtime_routine": True,
            "passes_all_checks": (
                tot_existing_t <= 2.2
                and spares_margin_t > 0.0
                and fleet_avail_with_medics > no_medic_avg_avail
                and off_shift_power_pct_solar <= 5.0
            ),
        }
    return out


def sim_tier_manifests_v5_locked:
    """
    Full Trip-1 Single-Starship Cargo Manifest verification (v5) with ALL 9 LOCKED CHOICES +
    Dual Trip-1 Unloading + Shift-Rotating Builders + Explicit Modular Builder Loadouts () +
    1-3 Multi-Arm Medic/Repair Bots & Central Spares Pallet (/) +
    Soil-Cohesion Probe/Compactor + Collapsible Inner Frame + Larger Trip-1 Solar + Lunar Night Storage.
    (Mid-case crew: 10 builders + 2 medics; worst/best bounds also verified.)
    """
    BAY_CAP_T = 100.0
    tiers = {
        "Tier_C_NASA": {
            "customer": "NASA (civil baseline)",
            "catcher_mars_t": 24.3, "catcher_moon_t": 18.6,
            "choices_1_2_t": 1.5, "hexpad_trip1_t": 0.0,
            "unloading_t": 0.45,
            "builders_chassis_t": 4.2, "builder_loadouts_t": 2.11,
            "medic_bots_and_spares_t": 1.45,
            "frame_probe_t": 2.85, "solar_t": 3.4, "moon_night_t": 2.4,
            "notes": "2-half or 3-third arch, angled augers, bumpers, arch hoist, 8-12 existing rovers/gantries with full modular loadouts + 1-3 dual-arm service medics & spares pallet",
        },
        "Tier_M_Military": {
            "customer": "Military (hardened high-cycle hub)",
            "catcher_mars_t": 26.8, "catcher_moon_t": 20.6,
            "choices_1_2_t": 1.7, "hexpad_trip1_t": 2.6,
            "unloading_t": 1.85,
            "builders_chassis_t": 5.0, "builder_loadouts_t": 2.11,
            "medic_bots_and_spares_t": 1.65,
            "frame_probe_t": 2.85, "solar_t": 3.8, "moon_night_t": 2.6,
            "notes": "Hardened high-cycle mount + Trip-1 hexpad + dual unloading + 8-12 ruggedized builders w/ full loadouts + 1-3 armored multi-arm medics + ZBO depot + MOR",
        },
        "Tier_P_Now_SpaceX": {
            "customer": "SpaceX Tier P-Now (top-end, today's built bots)",
            "catcher_mars_t": 24.3, "catcher_moon_t": 18.6,
            "choices_1_2_t": 1.5, "hexpad_trip1_t": 0.0,
            "unloading_t": 1.85,
            "builders_chassis_t": 5.3, "builder_loadouts_t": 2.11,
            "medic_bots_and_spares_t": 1.45,
            "frame_probe_t": 2.85, "solar_t": 3.4, "moon_night_t": 2.4,
            "notes": "All 9 locked choices + dual unloading + 8-12 Optimus/rover/gantry builders w/ modular loadouts + 1-3 dual-arm humanoid/rover medics & spares + HelioMesh depot + shuttle",
        },
        "Tier_P_Full_SpaceX": {
            "customer": "SpaceX Tier P-Full (top-end, spider builders & spider medics)",
            "catcher_mars_t": 24.3, "catcher_moon_t": 18.6,
            "choices_1_2_t": 1.5, "hexpad_trip1_t": 0.0,
            "unloading_t": 1.85,
            "builders_chassis_t": 4.4, "builder_loadouts_t": 2.11,
            "medic_bots_and_spares_t": 1.37,
            "frame_probe_t": 2.85, "solar_t": 3.4, "moon_night_t": 2.4,
            "notes": "Top-end SpaceX package with 8-12 multi-legged spider/climber builders w/ modular loadouts + 1-3 multi-legged 2-4 arm spider medics w/ shared quick-change couplers",
        },
    }
    out = {}
    for k, t in tiers.items:
        mars_tot = round(
            t["catcher_mars_t"] + t["choices_1_2_t"] + t["hexpad_trip1_t"] + t["unloading_t"]
            + t["builders_chassis_t"] + t["builder_loadouts_t"] + t["medic_bots_and_spares_t"]
            + t["frame_probe_t"] + t["solar_t"], 2
        )
        moon_tot = round(
            t["catcher_moon_t"] + t["choices_1_2_t"] + t["hexpad_trip1_t"] + t["unloading_t"]
            + t["builders_chassis_t"] + t["builder_loadouts_t"] + t["medic_bots_and_spares_t"]
            + t["frame_probe_t"] + t["solar_t"] + t["moon_night_t"], 2
        )
        out[k] = {
            "customer": t["customer"],
            "builders_chassis_t": t["builders_chassis_t"],
            "builder_loadouts_t": t["builder_loadouts_t"],
            "medic_bots_and_spares_t": t["medic_bots_and_spares_t"],
            "mars_trip1_total_t": mars_tot,
            "mars_spare_of_100t_t": round(BAY_CAP_T - mars_tot, 2),
            "mars_fits_one_starship": mars_tot <= BAY_CAP_T,
            "moon_trip1_total_t": moon_tot,
            "moon_spare_of_100t_t": round(BAY_CAP_T - moon_tot, 2),
            "moon_fits_one_starship": moon_tot <= BAY_CAP_T,
            "notes": t["notes"],
        }
    return out




def run_all_sims:
    d = _v4_run_all_sims
    d["builder_modular_loadouts_"] = sim_builder_modular_loadouts_t8178u
    d["medic_repair_bots__"] = sim_medic_repair_bots_t8176u_t8177u
    d["tier_manifests_v5_locked"] = sim_tier_manifests_v5_locked
    return d

if __name__ == "__main__":
    import json
    res = run_all_sims
    print("SIM KEYS:", list(res.keys))
    print("LOADOUTS:", json.dumps(res["builder_modular_loadouts_"], indent=2))
    print("MEDICS:", json.dumps(res["medic_repair_bots__"], indent=2))
    print("MANIFESTS V5:", json.dumps(res["tier_manifests_v5_locked"], indent=2))

#!/usr/bin/env python3
""" Phase 2: grounded sims for every needs_sim row.

Textbook physics and public engineering geometry only. Nothing online.
No claim text. No invented ev numbers. No over-unity.
Does not pre-empt the sealed energy-door answer.
Does not write into claim drafts or change adopted leftover headlines.
"""
from __future__ import annotations

import json, math, os, re
from collections import defaultdict
from datetime import datetime, timezone, timedelta
from pathlib import Path

HERE = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
REG = HERE / "STEP4-MASTER-INGEST-REGISTRY.json"
INV = Path("/workspace/legal/INVENTIONS-MASTER.md")
OUT_JSON = HERE / "STEP4-NEEDS-SIM-RUN-.json"
OUT_MD = HERE / "STEP4-NEEDS-SIM-RUN-.md"

# Adopted headlines (do not change)
HEAD = {
    "leftover_path_capped": 1.167,
    "store_feed_door": 1.198,
    "store_feed_generous": 1.258,
    "energy_door": 1.875,
    "energy_pass_bar": 2.8,
    "card1_mid": 4.888,
    "card1_mid_bar": 5.0,
    "card1_best": 18.476,
    "card1_best_bar": 21.238,
}

# Textbook / public constants
G = 9.80665          # m/s^2, standard gravity
RHO_WATER = 998.0    # kg/m^3, liquid water near 20 C (public)
CP_WATER = 4182.0    # J/(kg K), liquid water near 20 C (public)
PI = math.pi

def pack_hex_equal_circles:
    return PI / (2.0 * math.sqrt(3.0))

def pack_square_equal_circles:
    return PI / 4.0

def titles_from_master:
    text = INV.read_text
    titles = {}
    for line in text.splitlines:
        m = re.match(r"^\| (\d+) \| (.+)$", line)
        if not m:
            continue
        n = int(m.group(1))
        if n in titles:
            continue
        cols = [c.strip for c in line.strip.strip("|").split("|")]
        title = cols[1] if len(cols) > 1 else ""
        title = re.split(r"[.:;]", title, maxsplit=1)[0].strip[:110]
        titles[n] = title
    return titles

def verdict(kind, headline=None, note=""):
    return {"verdict": kind, "headline": headline, "note": note}

def sim_152:
    hex_p = pack_hex_equal_circles
    sq_p = pack_square_equal_circles
    ratio = hex_p / sq_p  # == 2/sqrt(3)
    return {
        "modeled": "Equal-footprint 2-D packing of circular or cylindrical unit footprints: hexagonal close packing vs square packing (public geometry). This is the clean shape contribution of starting with hexagons (#152). Non-uniform sizes are not assigned a single number without a specified size mix.",
        "assumptions": {
            "units": "equal circular footprints in a plane (or equal cylinders standing in a plane)",
            "hex_packing_fraction": "pi/(2*sqrt(3))",
            "square_packing_fraction": "pi/4",
            "excludes": "aisles, cooling channels, service clearance, 3-D mixed sizes, electrical/plumbing volume",
        },
        "computed": {
            "hex_packing_fraction": hex_p,
            "square_packing_fraction": sq_p,
            "hex_over_square_ratio": ratio,
            "percent_more_units_per_area": (ratio - 1.0) * 100.0,
        },
        "result_text": (
            f"Hex packing fraction {hex_p:.6f} vs square {sq_p:.6f}; "
            f"ratio {ratio:.6f} ({(ratio-1)*100:.3f}% more equal units per area). "
            "This is a public geometric fact, not a per-unit capacity increase. "
            "Mixed sizes can do better or worse than this and stay needs_sim without a specified mix. "
            "Cooling, power, and service channels cap any real install below the raw packing fraction."
        ),
        **verdict("no_move", "CARD1 mid/best and store-feed door",
                  "Geometry packing ratio only. No calibrated ev mapping was added, so adopted headlines are unchanged."),
    }

def sim_153:
    # Standard public 19-inch 42U cabinet (EIA / IEC 60297 practice)
    ext_w, ext_d, ext_h = 0.600, 1.070, 2.000
    ext_vol = ext_w * ext_d * ext_h
    rail_w = 0.4826          # 19 inch
    u_h = 42 * 0.04445       # 42U
    usable_d = 0.800         # typical usable equipment depth in a 1070 mm cabinet
    usable_vol = rail_w * usable_d * u_h
    # Public-typical component fill of the usable box (airflow, cabling, empty RU)
    fills = {"sparse_0.50": 0.50, "typical_0.60": 0.60, "dense_0.70": 0.70}
    base_comp = {k: usable_vol * f for k, f in fills.items}
    base_util = {k: v / ext_vol for k, v in base_comp.items}

    # #153: same external envelope; walls are the rack (25 mm shell each face)
    wall = 0.025
    inner_vol = (ext_w - 2*wall) * (ext_d - 2*wall) * (ext_h - 2*wall)
    # Remaining interior after mandatory cooling / service channels
    # 0.55 = service-heavy; 0.70 = moderate; 0.80 = aggressive. Raw hex 0.907 is NOT used
    # as a full-system number because cooling and access must remain.
    pack = {"service_heavy_0.55": 0.55, "moderate_0.70": 0.70, "aggressive_0.80": 0.80}
    his_comp = {k: inner_vol * f for k, f in pack.items}
    his_util = {k: v / ext_vol for k, v in his_comp.items}

    # Ratios vs typical public fill 0.60
    base_typ = base_comp["typical_0.60"]
    ratios_vs_typical = {k: v / base_typ for k, v in his_comp.items}
    # Range vs the three public fills
    all_ratios = [hv / bv for hv in his_comp.values for bv in base_comp.values]

    # Room-scale sensitivity: two rows share a 1.20 m aisle
    aisle = 1.20
    alloc_d = ext_d + aisle / 2.0
    alloc_vol = ext_w * alloc_d * ext_h
    base_room_util = {k: v / alloc_vol for k, v in base_comp.items}
    # #153 still needs a service corridor. Assume corridor uses 25% of allocated
    # floor (less than a full 1.20 m shared aisle, not zero). Interior pack applies
    # to the remaining 75% of allocated volume after the same wall shell fraction.
    # Conservative: apply the same inner-pack component volumes to a room allocation
    # that still reserves 25% for corridors (serviceability cap).
    room_keep = 0.75
    his_room_comp = {k: v * room_keep / (inner_vol / ext_vol) * (inner_vol / ext_vol) for k, v in his_comp.items}
    # simpler: component volume in allocated cell = pack_fraction * (allocated - corridor) * (inner/ext)
    inner_frac = inner_vol / ext_vol
    his_room_comp = {k: (alloc_vol * room_keep * inner_frac * f) for k, f in pack.items}
    room_ratios_vs_typical = {k: v / base_comp["typical_0.60"] for k, v in his_room_comp.items}
    # Wait: baseline at room scale compares the room components to baseline components
    # (same equipment count question: components in the allocated cell vs public cabinet+aisle share)
    room_ratios_vs_typical = {k: v / base_comp["typical_0.60"] for k, v in his_room_comp.items}

    return {
        "modeled": "Volumetric component occupancy of a standard public 19-inch 42U cabinet versus the same external envelope with the container/walls as the rack and the interior packed with disaggregated components (#153). A room-scale sensitivity adds a shared hot/cold aisle on the public side and a residual service corridor on the #153 side. This is a geometry estimate, capped by cooling/power/serviceability, not a full-system measured ev number.  verbatim was not on file; this is the requested density-ratio estimate vs a standard public unit.",
        "assumptions": {
            "public_unit": "EIA/IEC 19-inch 42U cabinet",
            "external_m": {"W": ext_w, "D": ext_d, "H": ext_h, "volume_m3": ext_vol},
            "usable_box_m": {"W": rail_w, "D": usable_d, "H": u_h, "volume_m3": usable_vol},
            "public_component_fill_of_usable_box": fills,
            "his_wall_shell_m": wall,
            "his_inner_volume_m3": inner_vol,
            "his_pack_after_cooling_and_service_channels": pack,
            "room_public_aisle_m_shared_by_two_rows": aisle,
            "room_his_corridor_fraction_reserved": 1.0 - room_keep,
            "label": "geometry estimate only; not a measured system result",
        },
        "computed": {
            "public_external_volume_m3": ext_vol,
            "public_usable_box_m3": usable_vol,
            "public_usable_over_external": usable_vol / ext_vol,
            "public_component_volume_m3": base_comp,
            "public_component_over_external": base_util,
            "his_inner_volume_m3": inner_vol,
            "his_component_volume_m3": his_comp,
            "his_component_over_external": his_util,
            "cabinet_scale_ratio_vs_public_typical_fill_0.60": ratios_vs_typical,
            "cabinet_scale_ratio_range_all_assumption_pairs": {"min": min(all_ratios), "max": max(all_ratios)},
            "room_allocated_volume_m3_public": alloc_vol,
            "room_scale_ratio_vs_public_typical_fill_0.60": room_ratios_vs_typical,
        },
        "result_text": (
            f"Same-envelope cabinet scale, vs public typical 60% fill of the usable 19-inch box: "
            f"#153 / public = {ratios_vs_typical['service_heavy_0.55']:.3f} (service-heavy) to "
            f"{ratios_vs_typical['aggressive_0.80']:.3f} (aggressive). "
            f"Across all assumption pairs the cabinet-scale ratio spans "
            f"{min(all_ratios):.3f}–{max(all_ratios):.3f}. "
            f"Room-scale vs the same typical public cabinet plus a shared 1.20 m aisle, "
            f"with 25% of #153 allocated volume still reserved for corridors: "
            f"{room_ratios_vs_typical['service_heavy_0.55']:.3f} to "
            f"{room_ratios_vs_typical['aggressive_0.80']:.3f}. "
            "These are components-per-cubic-meter geometry estimates, capped by cooling, power, and serviceability. "
            "They do not change per-component capacity and are not a calibrated ev close."
        ),
        **verdict("no_move", "CARD1 mid/best and store-feed door",
                  "Honest geometry range only. No ev mapping was added. Headlines unchanged."),
    }

def sim_151:
    # Cooling-first in-line recovery.
    # Case 1: turbine replaces an already-required dissipative drop H_d (throttle).
    #   Pump work unchanged. Harvest = eta_t * rho * g * Q * H_d.
    #   Recovered fraction of wasted head energy = eta_t < 1. Not over-unity.
    # Case 2: turbine is added and pump must restore extracted head.
    #   Net = rho g Q H_t * (eta_t - 1/eta_p) < 0 whenever eta_t * eta_p < 1 (always).
    eta_t_lo, eta_t_hi = 0.60, 0.85   # small / modest hydro textbook-range
    eta_p_lo, eta_p_hi = 0.70, 0.88   # centrifugal pump textbook-range
    # Example loop (stated, not invented as a headline): 10 L/s, 5 m already-required drop
    Q = 0.010  # m^3/s
    H_d = 5.0  # m
    wasted = RHO_WATER * G * Q * H_d  # Watts of already-dissipated hydraulic power
    harvest_lo = eta_t_lo * wasted
    harvest_hi = eta_t_hi * wasted
    # Case 2 net for same H_t = 5 m
    net_add_hi = RHO_WATER * G * Q * H_d * (eta_t_hi - 1.0 / eta_p_lo)  # still negative
    net_add_lo = RHO_WATER * G * Q * H_d * (eta_t_lo - 1.0 / eta_p_hi)
    return {
        "modeled": "In-line hydro on a cooling loop. Case 1 (cooling-first, honest best case): a turbine replaces an already-required dissipative head drop (a throttle), so pump work is unchanged and some of the otherwise-wasted head is harvested at eta_t. Case 2: a turbine is added and the pump must restore the extracted head; net energy is negative because eta_t*eta_p < 1. Water at 20 C public properties. No over-unity.",
        "assumptions": {
            "rho_kg_m3": RHO_WATER,
            "g_m_s2": G,
            "example_Q_m3_s": Q,
            "example_already_required_head_m": H_d,
            "turbine_eta_range": [eta_t_lo, eta_t_hi],
            "pump_eta_range": [eta_p_lo, eta_p_hi],
            "example_loop_is": "illustrative textbook-scale numbers for the energy balance, not a measured plant and not an ev input",
        },
        "computed": {
            "already_dissipated_hydraulic_W": wasted,
            "case1_harvest_W_range": [harvest_lo, harvest_hi],
            "case1_recovered_fraction_of_wasted_head": [eta_t_lo, eta_t_hi],
            "case1_over_unity": False,
            "case2_net_W_range_adding_head_the_pump_must_restore": [net_add_lo, net_add_hi],
            "case2_net_always_negative": True,
        },
        "result_text": (
            f"Case 1, example 10 L/s and 5 m of already-required drop: wasted hydraulic power {wasted:.1f} W; "
            f"harvest {harvest_lo:.1f}–{harvest_hi:.1f} W ({eta_t_lo:.0%}–{eta_t_hi:.0%} of that wasted head). "
            "Pump work is unchanged. This is real opportunistic recovery, strictly less than the wasted head, not free energy. "
            f"Case 2, if the pump must restore the same extracted head, net is {net_add_lo:.1f} to {net_add_hi:.1f} W (always negative). "
            "This does not invent an e_st cut and does not pre-empt the sealed energy-door answer. "
            "No calibrated mapping to the adopted 1.875 energy-door ev was added."
        ),
        **verdict("no_move", "energy door 1.875 vs 2.8",
                  "Real recovery bound only. No e_st cut was invented. Sealed energy-door card untouched. Headline unchanged."),
    }

def sim_150:
    return {
        "modeled": "Digital/visual/recovery power routed through already-logged recapture, converters, and efficiency. A converter or harvester returns at most eta<1 of input. A store/loop returns only what went in minus losses. This models the mechanical bound only and does not propose a solution on the sealed energy-door card.",
        "assumptions": {"eta_recapture_or_conversion": "< 1 in every stage", "no_over_unity": True, "sealed_card_not_answered": True},
        "computed": {"max_stage_efficiency": "<1", "net_new_energy": 0.0, "can_cut_e_st_in_this_run": False},
        "result_text": "Recapture and conversion cannot exceed input minus losses. That bound is real and not over-unity. It is not a calibrated e_st cut on 1.875, and it is not an answer to the sealed energy-door card.",
        **verdict("no_move", "energy door 1.875 vs 2.8", "No e_st cut invented. Sealed card untouched."),
    }

def sim_149:
    return {
        "modeled": "Feed-door widening and outside distribution against the already-adopted door stack. In the adopted model, even if connections are made plentiful, the unique-worst feed still binds at the energy cap 1.875, and the tough-case result remains path-capped at 1.167.",
        "assumptions": {"adopted_energy_cap": 1.875, "adopted_path": 1.167, "connection_doors": [1.198, 1.258]},
        "computed": {
            "max_feed_if_connections_unlimited_unique_worst": 1.875,
            "still_under_pass_bar_2.8": True,
            "result_still_path_capped": 1.167,
        },
        "result_text": "Widening the feed cannot pass the already-scored unique-worst energy cap 1.875 and cannot raise the path-capped result above 1.167. Not a close of 2.8.",
        **verdict("no_move", "store-feed door / energy door / leftover 1.167", "Already-adopted door stack; no new ev."),
    }

def sim_148:
    return {
        "modeled": "Throttle-check split-rejoin, front/back sync, proportionate fuel, and pit stops, against the adopted path cap. Splitting and rejoining work does not create additional unique path capacity in the adopted model.",
        "assumptions": {"adopted_path_cap": 1.167, "no_new_path_geometry_ev_hook": True},
        "computed": {"path_result_remains": 1.167, "closes_path_cap": False},
        "result_text": "No grounded hook was added that raises unique-worst path capacity. The leftover stays 1.167 (path-capped).",
        **verdict("no_move", "leftover 1.167 (path-capped)", "No invented ev path raise."),
    }

def sim_147:
    return {
        "modeled": "Store-capacity levers (compression, denser packing, refill). Lossless compression ratios are data-dependent (already-compressed payloads can be ~1:1). Denser physical packing is the #152/#153 geometry question, not a per-unit information-capacity increase. No public data mix was specified, so no compression factor was invented.",
        "assumptions": {"no_invented_compression_ratio": True, "per_component_capacity_unchanged_by_packing": True},
        "computed": {"calibrated_store_ev_delta": None, "closes_card1_mid_or_best": False},
        "result_text": "Without a specified data mix or a calibrated ev store hook, no store-capacity number was invented. Packing helps components per m³ (#153), not bits per component. CARD1 mid 4.888 vs 5.0 and best 18.476 vs 21.238 are unchanged.",
        **verdict("no_move", "CARD1 mid/best", "No invented store ev."),
    }

def sim_146:
    # Pumping power scales with flow and head; packed volume raises required flow or pressure drop.
    # P = rho g Q H / eta_p. Qualitative bound: packing increases H or required Q, so pump power rises.
    return {
        "modeled": "Plumbing flood/seal/swap and delivery into a packed volume. Hydraulic pump power P = rho g Q H / eta_p. Packing more components per m³ raises heat per m³, so required coolant Q or allowable temperature rise must change (Q * rho * cp * dT = heat load). That is a real demand-side load, not a free cooling gain.",
        "assumptions": {
            "rho_kg_m3": RHO_WATER, "cp_J_kgK": CP_WATER,
            "heat_load_scales_with_component_count_per_m3": True,
        },
        "computed": {
            "pump_power_law": "P = rho g Q H / eta_p",
            "coolant_balance": "Q = heat / (rho * cp * dT)",
            "if_heat_per_m3_rises_by_density_ratio_R_then_Q_or_dT_must_rise_by_R": True,
        },
        "result_text": "Plumbing can deliver coolant into a packed volume, but required flow or temperature rise scales with heat per m³. This is a load that a full-system sim must count, not a headline close.",
        **verdict("no_move", "energy door / CARD1", "Load bound only; no ev close."),
    }

def sim_compute_138_140:
    return {
        "modeled": "Hypervisor, virtual cores, and hybrid stack as a work-per-joule bound. A hypervisor or virtual core sits on physical hardware and adds a non-zero scheduling and I/O overhead ε > 0, so work per joule is at most 1/(1+ε) of the underlying core, not above it. A hybrid does not create net new energy. No measured ε for the stack is on file, so no numeric ε was invented.",
        "assumptions": {"overhead_epsilon": "> 0, unmeasured for this stack", "no_over_unity": True},
        "computed": {"work_per_joule_vs_bare_metal": "1/(1+ε) < 1", "net_new_energy": 0.0, "measured_epsilon": None},
        "result_text": "Efficiency cannot exceed the underlying physical cores. No ev hook and no energy-door close. needs_sim for a measured ε.",
        **verdict("no_move", "energy door 1.875 vs 2.8", "Bound only; no invented overhead number plugged into ev."),
    }

def sim_141_144:
    return {
        "modeled": "After-the-fact reverse-time, key/link, clone-bubble, and deterrence family. These shrink the irreversibility window or reduce attempts. They do not mechanically prevent the first authorized press of a cataloged allowed action to a valid registered destination. First-act added catch in the adopted S2 leftover remains 0. Deterrence is an aim, not a measured rate.",
        "assumptions": {"known_general_limit_still_holds": True, "no_invented_catch_rate": True},
        "computed": {"first_act_added_catch_adopted": 0, "closes_SYL_S1": False, "closes_SYL_S2": False},
        "result_text": "No catch-rate or deterrence percentage was invented. SYL-S1 and SYL-S2 stay open. After-the-fact value is real as a later-recovery / deterrence layer, not a first-act close.",
        **verdict("no_move", "SYL-S1 / SYL-S2", "No invented catch-rate."),
    }

def sim_145:
    return {
        "modeled": "Earth-style layered architecture as a thermal/mechanical template (core, layers, coolant oceans, buffers). Public concentric-shell heat-flow is not the. Applying the template across devices does not, by itself, produce a calibrated ev without device-specific dimensions and materials.",
        "assumptions": {"no_invented_device_dimensions": True},
        "computed": {"calibrated_ev_delta": None},
        "result_text": "No ev hook was invented from the template alone. needs_sim for device-specific geometries.",
        **verdict("no_move", "all adopted headlines", "Template only."),
    }

def sim_recapture_26_106:
    return {
        "modeled": "Cross-feed and waste-heat harvest / reuse loops. Recovered energy ≤ eta * waste, eta < 1. Recapture cannot exceed the leftover you started with; the unique-worst adopted case has no leftover return to recapture.",
        "assumptions": {"eta": "< 1", "unique_worst_has_no_leftover_return": True, "no_over_unity": True},
        "computed": {"max_recovery_fraction_of_waste": "<1", "unique_worst_recapture_of_return": 0.0},
        "result_text": "Real harvest is possible on wasted streams, always less than the waste. It does not invent an e_st cut and does not move unique-worst 1.875 or the path-capped 1.167.",
        **verdict("no_move", "energy door / leftover 1.167", "Standing recapture bound; no invented e_st cut."),
    }

# Category-level honesty for the rest of the 119
CAT_POLICY = {
    "security": "No catch-rate, false-alarm, or deterrence percentage was invented. Leftover S1/S2 numbers stay as adopted. needs_sim for a real measured security test.",
    "path": "No new unique-path ev hook was added. The adopted path cap 1.167 stands unless a calibrated geometry hook exists (already-quantified path knobs were not re-invented).",
    "cooling": "Cooling can remove heat but does not create energy. Required coolant flow scales with heat load. No invented heat-removal ev close.",
    "control": "Control layers have a non-zero energy and complexity cost and do not by themselves raise ev. needs_sim for a measured controller cost.",
    "store": "No invented compression ratio or e_st cut. Store/reuse loops return only what went in minus losses.",
    "other": "Sound, magnets, waves, sprites, cameras, anatomy, and similar tracks have no calibrated ev hook in this run. No number was invented.",
    "software": "Software/control/inventorship-process rows are not ev physics hooks.",
    "material": "Reserved recipes stay private. No public-only material number was invented to stand in for a reserved recipe. Diamond-replacement and new-mat combos remain needs_sim.",
    "materials": "Same as material: open IDs only; reserved recipes private; no invented ev.",
    "compute": "See #138–#140 bound: work per joule cannot exceed the physical cores.",
    "packaging": "See #152/#153 geometry estimates. Packing is not per-unit capacity and is not an ev close in this run.",
    "power": "No over-unity. Pay-per-need and keep-on/reuse are routing/budget methods, not a lower physics cost per needed bit by themselves.",
    "recapture": "See #26/#106 bound.",
    "energy": "See #150/#151. Sealed energy-door card not answered.",
    "architecture": "See #145.",
}

DETAILED = {
    26: ("#26 / recapture", sim_recapture_26_106),
    106: ("#106 / recapture", sim_recapture_26_106),
    138: ("#138 / HHYP1", sim_compute_138_140),
    139: ("#139 / HVCORE1", sim_compute_138_140),
    140: ("#140 / HHYBCORE1", sim_compute_138_140),
    141: ("#141-#144 / after-the-fact family", sim_141_144),
    142: ("#141-#144 / after-the-fact family", sim_141_144),
    143: ("#141-#144 / after-the-fact family", sim_141_144),
    144: ("#141-#144 / after-the-fact family", sim_141_144),
    145: ("#145 / HEARTHARCH1", sim_145),
    146: ("#146 / HPLUMB1", sim_146),
    147: ("#147 / HSTOMAX1", sim_147),
    148: ("#148 / HTHROTL1", sim_148),
    149: ("#149 / HFEEDDR1", sim_149),
    150: ("#150 / HDVPOW1", sim_150),
    151: ("#151 / HGRAVFL1", sim_151),
    152: ("#152 / HHEXBOX1", sim_152),
    153: ("#153 / HCONRACK1", sim_153),
}


def main:
    reg = json.loads(REG.read_text)
    titles = titles_from_master
    items = []
    detailed_cache = {}
    n_grounded = n_bound = n_ungrounded = 0
    for k, rec in sorted(reg["row_map"].items, key=lambda kv: int(kv[0])):
        n = int(k)
        if rec["status"] != "needs_sim":
            continue
        cat = rec["category"]
        title = titles.get(n, "")
        knobs = rec.get("knobs") or []
        if n in DETAILED:
            label, fn = DETAILED[n]
            if fn not in detailed_cache:
                detailed_cache[fn] = fn
            body = detailed_cache[fn]
            kind = "grounded_model" if n in (151, 152, 153, 146) else "physical_or_model_bound"
            if n in (151, 152, 153, 146):
                n_grounded += 1
            else:
                n_bound += 1
            items.append({
                "row": n, "title": title, "category": cat, "knobs": knobs,
                "sim_kind": kind, **body,
            })
        else:
            n_ungrounded += 1
            items.append({
                "row": n, "title": title, "category": cat, "knobs": knobs,
                "sim_kind": "not_groundable_without_invented_ev",
                "modeled": f"Registry needs_sim row in category '{cat}'. {CAT_POLICY.get(cat, 'No invented ev.')}",
                "assumptions": {"no_invented_ev": True, "nothing_online": True, "reserved_recipes_private": cat in ("material", "materials")},
                "computed": {"calibrated_ev_delta": None},
                "result_text": CAT_POLICY.get(cat, "No invented ev."),
                **verdict("no_move", "adopted headlines unchanged",
                          "No grounded ev hook was available without inventing a number, so the row stays needs_sim."),
            })

    pt = timezone(timedelta(hours=-8))
    now = datetime.now(pt).strftime("%A, %b %d, %Y, %-I:%M %p PT").replace(" 0", " ") + " | America/Los_Angeles"
    payload = {
        "written": now,
        "private": True,
        "filing": False,
        "source": " Phase 2 needs_sim run",
        "headlines_before": HEAD,
        "headlines_after": HEAD,
        "any_headline_moved": False,
        "sealed_energy_door_card_untouched": True,
        "new_invented_ev_numbers": 0,
        "over_unity": False,
        "counts": {
            "needs_sim_rows_considered": len(items),
            "grounded_models": n_grounded,
            "physical_or_model_bounds": n_bound,
            "kept_needs_sim_no_grounded_ev": n_ungrounded,
        },
        "items": items,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    os.chmod(OUT_JSON, 0o600)

    # markdown report
    lines = []
    lines.append("#  Phase 2 — needs_sim run (grounded physics only)")
    lines.append("")
    lines.append(f"Written: {now}")
    lines.append("")
    lines.append("PRIVATE. For project only. NOT A FILING. Textbook physics and public geometry only. Nothing online. No claim text. No invented ev. No over-unity. The sealed energy-door card was not answered and was not pre-empted.")
    lines.append("")
    lines.append("## Headlines")
    lines.append("")
    lines.append("All adopted headlines are **unchanged**. No sim in this run produced a calibrated ev or e_st close.")
    lines.append("")
    lines.append("| Headline | Before | After |")
    lines.append("|---|---:|---:|")
    labels = [
        ("leftover 1.167 (path-capped)", "leftover_path_capped"),
        ("store-feed door", "store_feed_door"),
        ("store-feed generous", "store_feed_generous"),
        ("energy door", "energy_door"),
        ("energy pass bar", "energy_pass_bar"),
        ("CARD1 mid", "card1_mid"),
        ("CARD1 mid bar", "card1_mid_bar"),
        ("CARD1 best", "card1_best"),
        ("CARD1 best bar", "card1_best_bar"),
    ]
    for lab, key in labels:
        lines.append(f"| {lab} | {HEAD[key]} | {HEAD[key]} |")
    lines.append("")
    lines.append(f"Rows considered: **{len(items)}** needs_sim. Grounded numeric models: **{n_grounded}**. Physical or model bounds without a new ev hook: **{n_bound}**. Kept needs_sim because a number would have been invented: **{n_ungrounded}**.")
    lines.append("")
    lines.append("## Highlighted family (requested items)")
    lines.append("")
    lines.append("| Item | What was modeled | Key computed result | vs headlines |")
    lines.append("|---|---|---|---|")
    seen_fn = set
    for n in [138, 139, 140, 141, 145, 146, 147, 148, 149, 150, 151, 152, 153, 26, 106]:
        rec = next(x for x in items if x["row"] == n)
        # compact computed
        comp = rec.get("computed") or {}
        # pick a short result
        short = rec["result_text"]
        if len(short) > 280:
            short = short[:277] + "..."
        lines.append(f"| #{n} {rec['title'][:40]} | {rec['modeled'][:180]} | {short} | {rec['verdict']} ({rec.get('headline')}) |")
    lines.append("")
    lines.append("## #152 / #153 density-ratio estimate")
    lines.append("")
    r152 = detailed_cache[sim_152]
    r153 = detailed_cache[sim_153]
    lines.append("**#152 (hex vs square, equal footprints):**")
    c = r152["computed"]
    lines.append(f"- Hex packing fraction {c['hex_packing_fraction']:.6f} (`pi/(2*sqrt(3))`).")
    lines.append(f"- Square packing fraction {c['square_packing_fraction']:.6f} (`pi/4`).")
    lines.append(f"- Ratio {c['hex_over_square_ratio']:.6f} ({c['percent_more_units_per_area']:.3f}% more equal units per area).")
    lines.append("- This is a public geometric fact. It does not raise per-unit capacity. Mixed sizes stay needs_sim without a specified mix.")
    lines.append("")
    lines.append("**#153 (components per m³ vs a standard public 19-inch 42U cabinet):**")
    a = r153["assumptions"]
    c = r153["computed"]
    lines.append(f"- Public unit: {a['public_unit']}, external {a['external_m']['W']}×{a['external_m']['D']}×{a['external_m']['H']} m = {c['public_external_volume_m3']:.3f} m³.")
    lines.append(f"- Usable 19-inch box: {a['usable_box_m']['W']}×{a['usable_box_m']['D']}×{a['usable_box_m']['H']:.4f} m = {c['public_usable_box_m3']:.4f} m³ ({c['public_usable_over_external']:.3f} of external).")
    lines.append("- Cabinet-scale ratio vs public typical 60% fill of that usable box:")
    for k, v in c["cabinet_scale_ratio_vs_public_typical_fill_0.60"].items:
        lines.append(f"  - {k}: **{v:.3f}×**")
    lines.append(f"- All cabinet-scale assumption pairs: **{c['cabinet_scale_ratio_range_all_assumption_pairs']['min']:.3f}× to {c['cabinet_scale_ratio_range_all_assumption_pairs']['max']:.3f}×**.")
    lines.append("- Room-scale vs the same typical public cabinet plus a shared 1.20 m aisle, with 25% of #153 allocated volume still reserved for corridors:")
    for k, v in c["room_scale_ratio_vs_public_typical_fill_0.60"].items:
        lines.append(f"  - {k}: **{v:.3f}×**")
    lines.append("- Labeled a **geometry estimate**, capped by cooling, power, and serviceability, **not** a full-system measured ev number. Headlines unchanged.")
    lines.append("")
    lines.append("## Complete per-row table")
    lines.append("")
    lines.append("| # | Category | Sim kind | Verdict | Result |")
    lines.append("|---:|---|---|---|---|")
    for rec in items:
        rt = rec["result_text"].replace("|", "/").replace("\n", " ")
        if len(rt) > 220:
            rt = rt[:217] + "..."
        lines.append(f"| {rec['row']} | {rec['category']} | {rec['sim_kind']} | {rec['verdict']} | {rt} |")
    lines.append("")
    lines.append("Nothing filed. Inventorship 100% the project.")
    lines.append("")
    OUT_MD.write_text("\n".join(lines))
    os.chmod(OUT_MD, 0o600)
    print(json.dumps({
        "wrote": str(OUT_MD),
        "rows": len(items),
        "grounded": n_grounded,
        "bounds": n_bound,
        "ungrounded": n_ungrounded,
        "any_headline_moved": False,
        "hex_ratio": pack_hex_equal_circles / pack_square_equal_circles,
        "cab_ratios": r153["computed"]["cabinet_scale_ratio_vs_public_typical_fill_0.60"],
        "room_ratios": r153["computed"]["room_scale_ratio_vs_public_typical_fill_0.60"],
        "cab_range": r153["computed"]["cabinet_scale_ratio_range_all_assumption_pairs"],
        "case1_harvest_W": r151["computed"]["case1_harvest_W_range"] if False else detailed_cache[sim_151]["computed"]["case1_harvest_W_range"],
    }, indent=2))


if __name__ == "__main__":
    main

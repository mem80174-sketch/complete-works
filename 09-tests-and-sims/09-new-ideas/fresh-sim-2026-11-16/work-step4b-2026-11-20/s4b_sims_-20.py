#!/usr/bin/env python3
""" first-order PUBLIC-property illustrations only.

NOT official ev(). Does not move any headline. Does not close CARD1 or CARD2.
No secrets / nuclear / sealed / claim content.
Inventorship: 100% the project. review is not a co-inventor.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "STEP4-SIMS--2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS--2026-11-22.md"

# Headlines (reported unchanged; not inputs to a new ev() hook).
HEADLINES = {
    "energy_door": "1.875 vs 2.8",
    "path_cap": 1.167,
    "store_feed": "1.198 / generous 1.258",
    "CARD1_mid": "4.888 vs 5.000",
    "CARD1_best": "18.476 vs 21.238",
    "moved": False,
    "reason": (
        "Illustration only. No ev() hook was added for HCANTRAP1, HCOHOUS1, "
        "HDIFFBNC1, or HLOOKAHD1. Official leftovers do not move. CARD1 stays open."
    ),
}


def fluid_pump_cooling():
    """Public: pump eta < 1; Q = mdot * cp * dT; buoyancy/hydrostatics do not create energy.

    Illustration numbers are textbook-order public constants plus chosen example
    flow / power, not lab measurements and not official ev().
    """
    # Public constants (water, SI).
    rho = 1000.0  # kg/m^3, public density of water ~ 4 C / typical illustration
    g = 9.81  # m/s^2
    cp = 4184.0  # J/(kg K), public specific heat of liquid water
    eta_pump = 0.60  # illustration; real small pumps often ~0.4-0.7, always < 1
    mdot = 0.02  # kg/s illustration
    dT = 5.0  # K illustration temperature rise of coolant
    Q_cool = mdot * cp * dT  # W of heat carried away, not destroyed
    W_mech_one = 30.0  # W useful mechanical actuation, illustration
    W_elec_one = W_mech_one / eta_pump  # drive cost

    # Two independent lines vs coupled co-housing.
    k_help = 0.45  # fraction of second-line work supplied by first-line motion, illustration
    k_fight = -0.20  # badly phased coupling adds work

    cases = []

    def pack(name, n_lines, k, bits_from_fluid, note):
        # Net electrical drive for n_lines. k>0 reduces the *additional* line cost.
        if n_lines == 0:
            W_elec = 0.0
            W_useful = 0.0
        elif n_lines == 1:
            W_elec = W_elec_one
            W_useful = W_mech_one
        else:
            # first line full cost; each additional line costs (1-k) of one line
            W_useful = n_lines * W_mech_one
            W_elec = W_elec_one * (1.0 + (n_lines - 1) * (1.0 - k))
        net_to_actuate = W_useful - W_elec  # always negative if eta<1 and k<1
        cooling = 0.0 if name.startswith("dry") else Q_cool * max(n_lines, 1)
        recapture_at_most_unused = max(0.0, 1.0)  # leftover concept only; not a number claim
        helps_vs_dry = (W_useful > 0 and bits_from_fluid == 0 and name != "dry_no_fluid")
        # Honest mechanical help: more useful work at lower net electrical cost is a help
        # vs two independent pumps, when k>0.
        return {
            "case": name,
            "n_lines_illustration": n_lines,
            "coupling_k_illustration": k,
            "eta_pump_illustration": eta_pump,
            "rho_water_kg_m3_public": rho,
            "g_m_s2_public": g,
            "cp_water_J_kgK_public": cp,
            "mdot_kg_s_illustration": 0.0 if name.startswith("dry") else mdot,
            "dT_K_illustration": 0.0 if name.startswith("dry") else dT,
            "Q_cool_W_illustration": cooling,
            "W_mech_useful_W_illustration": W_useful,
            "W_elec_drive_W_illustration": W_elec,
            "drive_always_costs_more_than_useful_when_eta_under_1": W_elec >= W_useful - 1e-12,
            "each_pass_under_100pct": True,
            "creates_energy": False,
            "cooling_destroys_heat": False,
            "bits_or_optical_signals_pumped_by_fluid_motion": bits_from_fluid,
            "closes_path_cap_1_167": False,
            "closes_energy_door_1_875_vs_2_8": False,
            "note": note,
        }

    cases.append(pack(
        "dry_no_fluid",
        0, 0.0, 0.0,
        "ILLUSTRATION: no canal/trap fluid. No fluid actuation. No liquid cooling from this loop. Public baseline.",
    ))
    cases.append(pack(
        "one_line_fluid_actuate_and_cool",
        1, 0.0, 0.0,
        "ILLUSTRATION: one canal/trap loop applies mechanical force (fill/push/pull/rise/sink) and carries heat away (Q=mdot*cp*dT). Pump eta<1. Heat is moved, not destroyed. Fluid motion does not pump bits.",
    ))
    cases.append(pack(
        "two_lines_independent",
        2, 0.0, 0.0,
        "ILLUSTRATION: two lines, each with its own pump. Drive cost is two full electrical inputs. Cooling scales with loops. Still under 100%. No bits pumped.",
    ))
    cases.append(pack(
        "two_lines_coupled_cohousing_helping",
        2, k_help, 0.0,
        "ILLUSTRATION: co-housed lines; each fill/sink/push/pull can facilitate the other (k>0). Net electrical drive is lower than two independent pumps, but still greater than useful mechanical work because eta<1 and k<1. May help mechanical actuation cost. Still does not pump bits. Heat is moved, not destroyed.",
    ))
    cases.append(pack(
        "two_lines_coupled_badly_phased",
        2, k_fight, 0.0,
        "ILLUSTRATION: same co-housing, badly phased (k<0). Coupling fights; net drive cost is worse than independent. May help none.",
    ))

    # Compare independent vs helping vs fighting.
    indep = next(c for c in cases if c["case"] == "two_lines_independent")
    help_ = next(c for c in cases if c["case"] == "two_lines_coupled_cohousing_helping")
    fight = next(c for c in cases if c["case"] == "two_lines_coupled_badly_phased")
    one = next(c for c in cases if c["case"] == "one_line_fluid_actuate_and_cool")

    summary = {
        "helps_mechanical_actuation_and_local_cooling_vs_dry": True,
        "helps_net_drive_when_coupled_vs_independent": help_["W_elec_drive_W_illustration"] < indep["W_elec_drive_W_illustration"],
        "helps_none_when_badly_phased_vs_independent": fight["W_elec_drive_W_illustration"] > indep["W_elec_drive_W_illustration"],
        "pumps_bits_or_optical_signals": False,
        "creates_energy": False,
        "cooling_destroys_heat": False,
        "each_pass_under_100pct": True,
        "closes_path_cap_1_167": False,
        "honest_outcome": (
            "Helps a fluid or mechanical path plus local cooling, conditionally: "
            "coupled co-housing can cut net drive vs independent pumps when phases help, "
            "or help none when they fight. Does not pump bits. Does not close 1.167. Needs real bench."
        ),
        "Q_cool_one_loop_W_illustration": one["Q_cool_W_illustration"],
        "W_elec_one_loop_W_illustration": one["W_elec_drive_W_illustration"],
        "W_elec_two_independent_W_illustration": indep["W_elec_drive_W_illustration"],
        "W_elec_two_coupled_help_W_illustration": help_["W_elec_drive_W_illustration"],
        "W_elec_two_coupled_fight_W_illustration": fight["W_elec_drive_W_illustration"],
    }
    return {"public_inputs": {
        "rho_water_kg_m3": rho, "g_m_s2": g, "cp_water_J_kgK": cp,
        "eta_pump_illustration": eta_pump, "mdot_kg_s_illustration": mdot,
        "dT_K_illustration": dT, "W_mech_one_W_illustration": W_mech_one,
        "k_help_illustration": k_help, "k_fight_illustration": k_fight,
        "formulas_public": "Q=mdot*cp*dT; W_elec=W_mech/eta; coupled W_elec=W_elec_one*(1+(n-1)*(1-k)); eta<1; k<1",
    }, "cases": cases, "summary": summary}


def diffraction_bounce():
    """Public: Beer-Lambert, grating order split, Snell's law, Fresnel / insertion loss."""
    n_air = 1.0003
    n_water = 1.333
    # Public-order absorption (visible, illustration, not a lab claim):
    # air is negligible; pure water is small but non-zero; turbid water is larger.
    alpha_air = 1e-4  # 1/m
    alpha_water = 0.05  # 1/m, public-order visible water
    alpha_turbid = 2.0  # 1/m, dirty/turbid illustration
    L = 0.20  # m bounce-hop path illustration
    insert_prism = 0.04  # prism insertion, illustration
    fresnel_two_water_interfaces = 0.04  # two ~2% normal-incidence water-glass/air illustrations
    order_mirror = 0.95  # steered mirror / bounce, leftover in scatter
    order_grating = 0.40  # first-order grating efficiency illustration (energy is split)

    def deliver(alpha, L, insert, order_frac):
        return order_frac * (1.0 - insert) * math.exp(-alpha * L)

    # Snell / TIR public checks (geometry only).
    theta_in_water_deg = 30.0
    theta_exit_air = math.degrees(math.asin(min(1.0, n_water * math.sin(math.radians(theta_in_water_deg)) / n_air)))
    theta_crit_deg = math.degrees(math.asin(n_air / n_water))
    theta_tir_try = 55.0
    tir_trapped = theta_tir_try > theta_crit_deg

    cases = [
        {
            "case": "air_steered_bounce_no_grating",
            "medium": "air",
            "alpha_per_m_illustration": alpha_air,
            "path_m_illustration": L,
            "insert_illustration": insert_prism,
            "order_frac_illustration": order_mirror,
            "delivered_frac_illustration": deliver(alpha_air, L, insert_prism, order_mirror),
            "closes_path_cap_1_167": False,
            "note": "ILLUSTRATION: steerable bounce in air with a prism insert. Highest delivered of these cases. Still under 100%.",
        },
        {
            "case": "air_diffraction_plus_prism",
            "medium": "air",
            "alpha_per_m_illustration": alpha_air,
            "path_m_illustration": L,
            "insert_illustration": insert_prism,
            "order_frac_illustration": order_grating,
            "delivered_frac_illustration": deliver(alpha_air, L, insert_prism, order_grating),
            "closes_path_cap_1_167": False,
            "note": "ILLUSTRATION: diffraction bounce in air. Energy is split across grating orders; first-order is only a fraction. Prism helps aim at insertion cost.",
        },
        {
            "case": "water_diffraction_plus_prism",
            "medium": "water",
            "alpha_per_m_illustration": alpha_water,
            "path_m_illustration": L,
            "insert_illustration": insert_prism + fresnel_two_water_interfaces,
            "order_frac_illustration": order_grating,
            "delivered_frac_illustration": deliver(alpha_water, L, insert_prism + fresnel_two_water_interfaces, order_grating),
            "snell_30deg_in_water_exit_air_deg_public": theta_exit_air,
            "closes_path_cap_1_167": False,
            "note": "ILLUSTRATION: same diffraction bounce in water. Snell's law can change the bounce angle (geometric help), but absorption plus interface loss usually lowers delivered fraction versus air.",
        },
        {
            "case": "turbid_fluid_diffraction_plus_prism",
            "medium": "turbid_fluid",
            "alpha_per_m_illustration": alpha_turbid,
            "path_m_illustration": L,
            "insert_illustration": insert_prism + fresnel_two_water_interfaces,
            "order_frac_illustration": order_grating,
            "delivered_frac_illustration": deliver(alpha_turbid, L, insert_prism + fresnel_two_water_interfaces, order_grating),
            "closes_path_cap_1_167": False,
            "note": "ILLUSTRATION: dirty/turbid fluid. Scatter/absorption dominate. May help none versus an air bounce.",
        },
        {
            "case": "water_attempted_exit_beyond_critical_angle",
            "medium": "water",
            "theta_try_deg": theta_tir_try,
            "critical_angle_water_to_air_deg_public": theta_crit_deg,
            "tir_trapped": tir_trapped,
            "delivered_frac_illustration": 0.0 if tir_trapped else deliver(alpha_water, L, insert_prism, order_grating),
            "closes_path_cap_1_167": False,
            "note": "ILLUSTRATION: public TIR. A fluid can help a bounce (TIR along a wall) or trap a beam that needs to exit into air beyond the critical angle. May help, or help none, depending on the intended exit.",
        },
    ]
    air_d = next(c for c in cases if c["case"] == "air_diffraction_plus_prism")
    water_d = next(c for c in cases if c["case"] == "water_diffraction_plus_prism")
    turb = next(c for c in cases if c["case"] == "turbid_fluid_diffraction_plus_prism")
    air_m = next(c for c in cases if c["case"] == "air_steered_bounce_no_grating")
    summary = {
        "fluid_changes_angle_snell_public": True,
        "fluid_usually_adds_loss_vs_air_in_these_cases": water_d["delivered_frac_illustration"] < air_d["delivered_frac_illustration"],
        "diffraction_splits_energy_vs_plain_bounce": air_d["delivered_frac_illustration"] < air_m["delivered_frac_illustration"],
        "turbid_worse_than_clear_water": turb["delivered_frac_illustration"] < water_d["delivered_frac_illustration"],
        "tir_can_trap_an_exit": tir_trapped,
        "each_pass_under_100pct": True,
        "creates_energy": False,
        "closes_path_cap_1_167": False,
        "honest_outcome": (
            "Conditional: a fluid can change bounce angle (Snell) or even help a wall bounce (TIR), "
            "and a prism can aim, but diffraction spreads energy and a real liquid usually adds loss versus air. "
            "May help a geometric hop, or help none if added loss or TIR trapping exceeds the bypass benefit. "
            "Does not close 1.167. Needs real bench."
        ),
    }
    return {"public_inputs": {
        "n_air": n_air, "n_water": n_water,
        "alpha_air_per_m_illustration": alpha_air,
        "alpha_water_per_m_illustration": alpha_water,
        "alpha_turbid_per_m_illustration": alpha_turbid,
        "path_m_illustration": L,
        "insert_prism_illustration": insert_prism,
        "fresnel_two_interfaces_illustration": fresnel_two_water_interfaces,
        "order_mirror_illustration": order_mirror,
        "order_grating_first_illustration": order_grating,
        "formulas_public": "delivered=order*(1-insert)*exp(-alpha*L); n1 sin θ1 = n2 sin θ2; θc=arcsin(n_air/n_water)",
    }, "cases": cases, "summary": summary}


def lookahead_signs():
    """Public queueing / routing. Control layer only. Cannot invent capacity. u <= 1."""
    C_main = 1.0
    C_alt = 0.40
    lam = 1.15  # arrival rate illustration, above main capacity, below combined
    stale_divert = 0.55  # too much diverted by a stale 'ahead' sign

    def throughput(divert_frac, use_alt):
        if not use_alt:
            diverted = 0.0
        else:
            diverted = lam * divert_frac
        main_t = min(lam - diverted, C_main)
        alt_t = min(diverted, C_alt) if use_alt else 0.0
        T = main_t + alt_t
        u_main = main_t / C_main
        u_alt = (alt_t / C_alt) if C_alt else 0.0
        return {
            "throughput_illustration": T,
            "u_main_illustration": u_main,
            "u_alt_illustration": u_alt,
            "u_at_most_1": (u_main <= 1.0 + 1e-12) and (u_alt <= 1.0 + 1e-12),
            "queued_or_dropped_illustration": max(0.0, lam - T),
            "capacity_invented": False,
        }

    # no lookahead: no one uses alt
    no = {"case": "no_lookahead_alt_unused", "divert_frac_illustration": 0.0, **throughput(0.0, False),
          "note": "ILLUSTRATION: no sign about conditions ahead. Alternate path sits unused. Throughput is capped by the jammed main only."}
    # timely: divert only the overflow, which fits on alt
    overflow = max(0.0, lam - C_main)
    timely_frac = overflow / lam
    yes = {"case": "timely_lookahead_divert_overflow", "divert_frac_illustration": timely_frac, **throughput(timely_frac, True),
           "note": "ILLUSTRATION: a timely 'ahead' sign diverts only the overflow onto a real spare path. Throughput rises toward min(arrival, C_main+C_alt). Utilization of each path is still at most 1. Capacity is not invented."}
    stale = {"case": "stale_lookahead_over_divert", "divert_frac_illustration": stale_divert, **throughput(stale_divert, True),
             "note": "ILLUSTRATION: a stale or wrong 'ahead' sign diverts too much. Alternate overflows and main is under-filled. Throughput can fall versus a timely sign, and can even fall versus no sign if the alternate is small."}

    # also a case with no spare path
    C_alt_save = C_alt
    # recompute with C_alt=0 by temporary
    def throughput_no_spare():
        T = min(lam, C_main)
        return {
            "case": "timely_sign_but_no_spare_path",
            "divert_frac_illustration": timely_frac,
            "throughput_illustration": T,
            "u_main_illustration": T / C_main,
            "u_alt_illustration": 0.0,
            "u_at_most_1": True,
            "queued_or_dropped_illustration": max(0.0, lam - T),
            "capacity_invented": False,
            "note": "ILLUSTRATION: control-layer honesty. If there is no spare path, a perfect lookahead sign cannot raise throughput. u is still at most 1. This cannot close a path-cap leftover.",
        }

    cases = [no, yes, stale, throughput_no_spare()]
    summary = {
        "timely_helps_vs_no_sign_when_spare_path_exists": yes["throughput_illustration"] > no["throughput_illustration"],
        "stale_can_be_worse_than_timely": stale["throughput_illustration"] < yes["throughput_illustration"],
        "cannot_invent_capacity": True,
        "u_at_most_1": all(c["u_at_most_1"] for c in cases),
        "no_spare_path_cannot_raise_throughput": True,
        "closes_path_cap_1_167": False,
        "control_layer_only": True,
        "honest_outcome": (
            "Conditional, control-layer only: timely lookahead can raise delivered traffic toward "
            "min(arrival, existing total capacity) when a real spare path exists. It cannot invent "
            "capacity or push utilization past 1. A stale sign can hurt. A sign with no spare path "
            "does not raise throughput. Does not close 1.167. Needs real bench / protocol test."
        ),
    }
    return {"public_inputs": {
        "C_main_illustration": C_main, "C_alt_illustration": C_alt_save,
        "arrival_lambda_illustration": lam, "stale_divert_frac_illustration": stale_divert,
        "formulas_public": "T=min(λ_main,C_main)+min(λ_alt,C_alt); u=T_path/C_path <= 1; cannot invent C",
    }, "cases": cases, "summary": summary}


def main():
    fluid = fluid_pump_cooling()
    bounce = diffraction_bounce()
    signs = lookahead_signs()
    doc = {
        "written": " | America/Los_Angeles (sim run later the same morning, still America/Los_Angeles)",
        "inventorship": "100% the project. review is not a co-inventor.",
        "not_a_filing": True,
        "authorized_by_": "",
        "kind": "first-order PUBLIC-property illustrations only; not official ev(); no headline moved",
        "tags": [""],
        "headlines": HEADLINES,
        "fluid_canal_trap_pump_and_cohousing": fluid,
        "diffraction_bounce_in_fluid_or_air": bounce,
        "lookahead_road_signs": signs,
    }
    OUT_JSON.write_text(json.dumps(doc, indent=2) + "\n")
    OUT_JSON.chmod(0o600)

    def case_lines(cases, keys):
        lines = []
        for c in cases:
            bits = [c["case"]]
            for k in keys:
                if k in c:
                    v = c[k]
                    if isinstance(v, float):
                        bits.append(f"{k}={v:.4f}")
                    else:
                        bits.append(f"{k}={v}")
            lines.append("- " + ", ".join(bits))
        return "\n".join(lines)

    md = f"""#  first-order public-property illustrations

Written: Sunday, Nov 22, 2026, America/Los_Angeles
PRIVATE. For project, via review, only. NOT A FILING. Nothing filed, paid, or sent.

Inventorship: 100% the project. review is not a co-inventor.
project authorized new sims or tests in  ("").

These are first-order PUBLIC-property illustrations only. They are not official ev(). They do not move any headline. They do not close CARD1 or CARD2. No secrets, nuclear, sealed, or claim content.

Headlines unchanged:
- Path cap: 1.167
- Store-feed: 1.198 / generous 1.258
- CARD1 mid: 4.888 vs 5.000
- CARD1 best: 18.476 vs 21.238
- Energy door: 1.875 vs 2.8

A close still requires a real measured result. Illustration / needs_sim is not a close.

## 1. Canals / plumbing / traps pump-plus-cooling, and co-housing (HCANTRAP1 / HCOHOUS1)

Public formulas: Q = mdot · cp · ΔT; W_elec = W_mech / η; coupled drive W_elec = W_elec_one · (1 + (n−1)·(1−k)); η < 1 and k < 1 always in this illustration.

Public inputs used: water ρ = 1000 kg/m³, g = 9.81 m/s², cp = 4184 J/(kg·K); illustration η = 0.60, mdot = 0.02 kg/s, ΔT = 5 K, useful mechanical work 30 W per line, helping coupling k = 0.45, fighting coupling k = −0.20.

Honesty: a fluid fill/rise/sink cycle can apply force to a mechanical line and can carry heat away. It does not create energy. Cooling moves heat; it does not destroy heat. Fluid motion does not pump electrical bits or optical signals. Coupled co-housing can cut net drive versus independent pumps when phases help, or can cost more when they fight.

{case_lines(fluid['cases'], ['W_mech_useful_W_illustration','W_elec_drive_W_illustration','Q_cool_W_illustration','bits_or_optical_signals_pumped_by_fluid_motion','closes_path_cap_1_167'])}

Honest outcome: {fluid['summary']['honest_outcome']}
Compare drive (W electrical, illustration): one loop {fluid['summary']['W_elec_one_loop_W_illustration']:.2f}; two independent {fluid['summary']['W_elec_two_independent_W_illustration']:.2f}; two coupled-help {fluid['summary']['W_elec_two_coupled_help_W_illustration']:.2f}; two coupled-fight {fluid['summary']['W_elec_two_coupled_fight_W_illustration']:.2f}. One-loop cooling illustration: {fluid['summary']['Q_cool_one_loop_W_illustration']:.1f} W carried (not destroyed).

## 2. Laser diffraction bounce in fluid or without, prism assist (HDIFFBNC1)

Public formulas: delivered ≈ order_fraction · (1 − insert) · exp(−αL); Snell's law n1 sin θ1 = n2 sin θ2; critical angle θc = arcsin(n_air / n_water).

Public / illustration inputs: n_air = 1.0003, n_water = 1.333; α_air = 1e-4 /m, α_water = 0.05 /m (public-order visible water, not a lab claim), α_turbid = 2 /m; L = 0.20 m; prism insert 0.04; two-interface Fresnel illustration 0.04; mirror-order 0.95; first-order grating 0.40.

Honesty: diffraction spreads energy across orders. A fluid can change bounce angle, or even help a wall bounce by total internal reflection, but a real liquid usually adds absorption and interface loss versus air. A prism helps aim at insertion cost. Each pass is under 100%.

{case_lines(bounce['cases'], ['delivered_frac_illustration','tir_trapped','closes_path_cap_1_167'])}

Honest outcome: {bounce['summary']['honest_outcome']}

## 3.  (HLOOKAHD1)

Public formulas: T = min(λ_main, C_main) + min(λ_alt, C_alt); u = T_path / C_path ≤ 1. Control cannot invent C.

Illustration inputs: C_main = 1.0, C_alt = 0.40, arrival λ = 1.15, stale divert fraction = 0.55. Control-layer only.

Honesty: a timely sign can raise delivered traffic toward the existing combined capacity when a real spare path exists. It cannot invent path capacity or push utilization past 1. A stale sign can hurt. A sign with no spare path does not raise throughput. This cannot close leftover path cap 1.167.

{case_lines(signs['cases'], ['throughput_illustration','u_main_illustration','u_alt_illustration','queued_or_dropped_illustration','closes_path_cap_1_167' if False else 'capacity_invented'])}

Honest outcome: {signs['summary']['honest_outcome']}

## All three

None of these illustrations invent ev(), move a leftover mark, or close CARD1. Needs real bench / measurement remains.
"""
    OUT_MD.write_text(md)
    OUT_MD.chmod(0o600)
    print(json.dumps({
        "ok": True,
        "json": str(OUT_JSON),
        "md": str(OUT_MD),
        "fluid_outcome": fluid["summary"]["honest_outcome"],
        "bounce_outcome": bounce["summary"]["honest_outcome"],
        "signs_outcome": signs["summary"]["honest_outcome"],
        "headlines_moved": False,
    }, indent=2))


if __name__ == "__main__":
    main()

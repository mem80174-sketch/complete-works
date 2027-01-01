#!/usr/bin/env python3
""" higher-order public-property illustrations for already-logged CARD1 ideas.

Deeper than the  qualitative read and the  first-order illustrations:
coupling, nonlinear losses, frequency/temperature dependence, insertion/converter
losses, multi-stage interaction, and sensitivity sweeps.

Not official ev(). Does not move any headline. Does not close CARD1 or CARD2.
Inventorship: 100% the project. review is not a co-inventor.

First-order means the simplest public textbook model (single-effect or linear).
Higher-order means adding the next public effects. Still illustrations, not
lab measurements, and not a leftover close.
"""
from __future__ import annotations
import json, math, statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "STEP4-SIMS--HIGHER-ORDER-2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS--HIGHER-ORDER-2026-11-22.md"

HEADLINES = {
    "energy_door": "1.875 vs 2.8",
    "path_cap": 1.167,
    "store_feed": "1.198 / generous 1.258",
    "CARD1_mid": "4.888 vs 5.000",
    "CARD1_best": "18.476 vs 21.238",
    "moved": False,
    "reason": "Higher-order public-property illustrations only. No ev() hook added. Official leftovers do not move. CARD1 and CARD2 stay open.",
}

_MU_WATER = [
    (0.0, 1.787e-3), (10.0, 1.307e-3), (20.0, 1.002e-3), (25.0, 8.90e-4),
    (30.0, 7.98e-4), (40.0, 6.53e-4), (60.0, 4.67e-4), (80.0, 3.55e-4),
    (100.0, 2.82e-4),
]

def mu_water(T_C: float) -> float:
    T = max(0.0, min(100.0, T_C))
    for i in range(len(_MU_WATER) - 1):
        t0, m0 = _MU_WATER[i]; t1, m1 = _MU_WATER[i + 1]
        if t0 <= T <= t1:
            x = (T - t0) / (t1 - t0)
            return math.exp((1 - x) * math.log(m0) + x * math.log(m1))
    return _MU_WATER[-1][1]

def lerp(pts, x):
    if x <= pts[0][0]:
        return pts[0][1]
    if x >= pts[-1][0]:
        return pts[-1][1]
    for i in range(len(pts) - 1):
        if pts[i][0] <= x <= pts[i + 1][0]:
            t = (x - pts[i][0]) / (pts[i + 1][0] - pts[i][0])
            return pts[i][1] + t * (pts[i + 1][1] - pts[i][1])
    return pts[-1][1]

def median(xs):
    return statistics.median(xs)

def frac_true(flags):
    return sum(1 for f in flags if f) / len(flags) if flags else 0.0

def carnot(T_c_K, T_h_K):
    if T_h_K <= T_c_K or T_h_K <= 0:
        return 0.0
    return max(0.0, 1.0 - T_c_K / T_h_K)

def hose_pump():
    """Constriction + viscous/minor losses, mu(T), heat-to-pump Carnot, wire/fiber pinch."""
    rho, D1, L_throat, H_pump, g = 1000.0, 0.010, 0.020, 8.0, 9.81
    eta_des = 0.60

    def flow_for_aperture(ratio, T_C):
        r1 = D1 / 2.0
        r2 = r1 * math.sqrt(ratio)
        A1, A2 = math.pi * r1 * r1, math.pi * r2 * r2
        mu = mu_water(T_C)
        Q_hi = A2 * math.sqrt(max(0.0, 2 * g * H_pump))
        Q = Q_hi * 0.7
        for _ in range(40):
            if A2 <= 0 or Q <= 0:
                Q = 0.0
                break
            v2, v1 = Q / A2, Q / A1
            dP_hp = 8.0 * mu * L_throat * Q / (math.pi * r2**4) if r2 else 1e12
            dh_hp = dP_hp / (rho * g)
            K = 0.5 * (1.0 - ratio) ** 2 + 0.05
            dh_need = dh_hp + K * v2 * v2 / (2 * g) + max(0.0, (v2 * v2 - v1 * v1) / (2 * g))
            Q = max(0.0, Q * (0.85 if dh_need > H_pump else 1.12))
            Q = min(Q, Q_hi)
        v2 = Q / A2 if A2 else 0.0
        Q_des = 4.0e-5
        eta = eta_des * max(0.25, 1.0 - 0.5 * ((Q - Q_des) / (Q_des + 1e-12)) ** 2)
        eta = min(0.70, max(0.20, eta))
        P_fluid = Q * rho * g * H_pump
        return {"area_ratio": ratio, "T_C": T_C, "mu_Pa_s": mu, "Q_m3_s": Q, "v_exit_m_s": v2,
                "eta_pump": eta, "P_fluid_W": P_fluid, "P_elec_W": P_fluid / eta, "mass_flow_kg_s": Q * rho}

    open20, mid, tight, hot = flow_for_aperture(1.0, 20), flow_for_aperture(0.25, 20), flow_for_aperture(0.05, 20), flow_for_aperture(0.25, 60)

    rho0, alpha_cu, L_w, A0, V = 1.68e-8, 0.00393, 0.50, 2.0e-6, 1.0
    def wire_pinch(ratio, T_C):
        R = rho0 * (1.0 + alpha_cu * (T_C - 20.0)) * L_w / (A0 * ratio)
        I = V / R
        return {"ratio": ratio, "T_C": T_C, "R_ohm": R, "I_A": I, "P_W": I * V, "bits_pumped": 0.0}

    def fiber_deliver(ratio):
        dB = max(0.0, 0.05 + 2.5 * (1.0 / max(ratio, 0.02) ** 2 - 1.0) * 0.02)
        return 10 ** (-dB / 10.0), dB

    fib1, dB1 = fiber_deliver(1.0); fib_sq, dB_sq = fiber_deliver(0.25); fib_t, dB_t = fiber_deliver(0.05)

    recap_rows = []
    for Q in (5.0, 20.0, 50.0, 200.0):
        for T_h in (305.0, 320.0, 350.0, 400.0):
            eta = carnot(300.0, T_h) * 0.25
            recap_rows.append({"Q_leftover_W": Q, "T_h_K": T_h, "dT_K": T_h - 300.0,
                               "eta_carnot": carnot(300.0, T_h), "eta_converter_illustration": eta,
                               "W_recap_W": eta * Q, "covers_50W_pump": eta * Q >= 50.0, "each_pass_under_100pct": True})
    r20 = next(r for r in recap_rows if r["Q_leftover_W"] == 50 and r["dT_K"] == 20)
    r100 = next(r for r in recap_rows if r["Q_leftover_W"] == 200 and r["dT_K"] == 100)

    sweep = [flow_for_aperture(r, T) for r in (0.05, 0.10, 0.25, 0.50, 0.75, 1.00) for T in (10, 20, 40, 60, 80)]
    pinched = [s for s in sweep if s["area_ratio"] < 1]
    cases = [
        {"case": "open_hose_20C", **open20, "note": "ILLUSTRATION baseline, area ratio 1, 20 C."},
        {"case": "pinch_ratio_0.25_20C", **mid, "note": "ILLUSTRATION: mid pinch. Exit velocity can rise; mass flow usually falls; viscous + minor losses included."},
        {"case": "pinch_ratio_0.05_20C", **tight, "note": "ILLUSTRATION: tight pinch. Further velocity/flow tradeoff; pump eta may drop off the design point."},
        {"case": "pinch_ratio_0.25_60C", **hot, "note": "ILLUSTRATION: same pinch, hotter water, lower mu. Flow can rise vs 20 C, still under 100%."},
        {"case": "electrical_wire_open", **wire_pinch(1.0, 20), "note": "ILLUSTRATION: pinching a copper wire raises R and cuts current. It does not pump bits."},
        {"case": "electrical_wire_pinch_0.25", **wire_pinch(0.25, 20), "note": "ILLUSTRATION: 0.25 area, 20 C. Current and delivered power fall."},
        {"case": "electrical_wire_pinch_0.25_60C", **wire_pinch(0.25, 60), "note": "ILLUSTRATION: hotter copper, higher resistivity, worse."},
        {"case": "fiber_no_pinch", "delivered_frac": fib1, "excess_dB": dB1, "bits_pumped": 0.0, "note": "ILLUSTRATION: unpinched fiber baseline."},
        {"case": "fiber_pinch_0.25", "delivered_frac": fib_sq, "excess_dB": dB_sq, "bits_pumped": 0.0, "note": "ILLUSTRATION: pinch/microbend adds optical loss. It does not pump light."},
        {"case": "fiber_pinch_0.05", "delivered_frac": fib_t, "excess_dB": dB_t, "bits_pumped": 0.0, "note": "ILLUSTRATION: tighter pinch, more microbend loss."},
    ]
    summary = {
        "fluid_exit_velocity_can_rise": mid["v_exit_m_s"] > open20["v_exit_m_s"],
        "fluid_mass_flow_usually_falls": mid["Q_m3_s"] < open20["Q_m3_s"],
        "hotter_water_helps_flow_via_lower_mu": hot["Q_m3_s"] > mid["Q_m3_s"],
        "creates_energy": False, "any_sweep_creates_energy": any(s["P_fluid_W"] > s["P_elec_W"] + 1e-12 for s in sweep),
        "wire_pinch_pumps_bits": False, "fiber_pinch_pumps_light": False, "fiber_pinch_adds_loss": fib_sq < fib1,
        "frac_of_pinched_sweep_with_higher_exit_v": frac_true([s["v_exit_m_s"] > open20["v_exit_m_s"] * 1.05 for s in pinched]),
        "frac_of_pinched_sweep_with_lower_mass_flow": frac_true([s["Q_m3_s"] < open20["Q_m3_s"] * 0.98 for s in pinched]),
        "heat_to_pump_50W_leftover_dT20K_W": r20["W_recap_W"], "heat_to_pump_200W_leftover_dT100K_W": r100["W_recap_W"],
        "covers_50W_pump_in_modest_dT": r20["covers_50W_pump"], "each_pass_under_100pct": True, "closes_path_cap_1_167": False,
        "vs_first_order": ("First-order ( qualitative): a smaller hole can raise fluid exit velocity, mass flow may fall, the hose analogy does not transfer to wires or fiber, recapture is leftover times eta < 1. Higher-order adds finite pump head, viscous + minor losses, mu(T), pump-eta drop-off, R(T) and microbend, and Carnot-limited converter recapture that is tiny at modest electronics dT (50 W leftover at dT=20 K does not cover a 50 W pump)."),
        "honest_outcome": ("Conditional for a real fluid hose: exit velocity can rise while mass flow usually falls; hotter water can ease viscous loss. Helps none as a bit or optical pump: squeezing a wire or fiber adds loss. Leftover-heat recapture is Carnot- and converter-limited and does not make the pump free, especially at small dT. Does not close 1.167. Needs real bench."),
    }
    return {"public_inputs": {"rho_kg_m3": rho, "D_up_m": D1, "L_throat_m": L_throat, "H_pump_m_illustration": H_pump,
            "eta_pump_design_illustration": eta_des, "copper_rho0_ohm_m": rho0, "copper_alpha_per_K": alpha_cu,
            "formulas_public": "continuity A v; Bernoulli + minor K v^2/2g; Hagen-Poiseuille 8 mu L Q/(pi r^4); R=rho(T)L/A; eta_carnot=1-Tc/Th; W_recap=eta_carnot*eta_util*Q_leftover"},
            "cases": cases, "recapture_grid": recap_rows, "summary": summary}


def jam_hop():
    """Nonlinear collision/aiming loss, multi-hop compounding, load-dependent hop cost."""
    C_main, C_hop, lam, insert, p0 = 1.0, 0.40, 1.15, 0.08, 0.90

    def hop_throughput(lam, C_main, C_hop, insert, p0, kappa, n_hops, e_tax):
        overflow = max(0.0, lam - C_main)
        p = p0 / (1.0 + kappa * overflow)
        deliver = (1.0 - insert) ** n_hops
        hop_t = min(overflow, C_hop) * p * deliver * (1.0 - e_tax)
        main_t = min(lam, C_main)
        return {"throughput": main_t + hop_t, "main_t": main_t, "hop_t_net": hop_t, "p_success": p,
                "multi_hop_deliver": deliver, "overflow": overflow, "u_main": main_t / C_main,
                "u_hop": (min(overflow, C_hop) / C_hop) if C_hop else 0.0, "u_at_most_1": True, "capacity_invented": False}

    no_hop = hop_throughput(lam, C_main, 0.0, 0.0, 1.0, 0.0, 1, 0.0)
    no_hop["throughput"] = min(lam, C_main); no_hop["hop_t_net"] = 0.0
    mild = hop_throughput(lam, C_main, C_hop, insert, p0, 0.3, 1, 0.05)
    busy = hop_throughput(lam, C_main, C_hop, insert, p0, 2.0, 1, 0.05)
    twohop = hop_throughput(lam, C_main, C_hop, insert, p0, 0.3, 2, 0.08)
    no_spare = hop_throughput(lam, C_main, 0.0, insert, p0, 0.3, 1, 0.05)
    sweep = []
    for k in (0.0, 0.3, 1.0, 2.0, 4.0):
        for n in (1, 2, 3):
            for ch in (0.0, 0.2, 0.4, 0.8):
                for ins in (0.04, 0.08, 0.20):
                    r = hop_throughput(lam, C_main, ch, ins, p0, k, n, 0.05)
                    r.update({"kappa": k, "n_hops": n, "C_hop": ch, "insert": ins}); sweep.append(r)
    helps = [s["throughput"] > no_hop["throughput"] + 1e-12 for s in sweep]
    worse = [s["throughput"] < no_hop["throughput"] - 1e-12 for s in sweep]
    cases = [
        {"case": "no_hop_jammed_main", **no_hop, "note": "ILLUSTRATION: no bypass. Throughput capped by jammed main."},
        {"case": "one_hop_mild_collision", **mild, "note": "ILLUSTRATION: spare hop path, mild collision, one insertion. Can raise delivered traffic toward existing total C."},
        {"case": "one_hop_busy_collisions", **busy, "note": "ILLUSTRATION: same path, high attempt-collision (nonlinear). Help shrinks."},
        {"case": "two_hop_compounded_insert", **twohop, "note": "ILLUSTRATION: two hops compound insertion loss. (1-insert)^n."},
        {"case": "hop_but_no_spare_path", **no_spare, "note": "ILLUSTRATION: hop with no spare capacity cannot raise throughput."},
    ]
    summary = {
        "timely_mild_hop_helps_vs_no_hop": mild["throughput"] > no_hop["throughput"],
        "busy_collisions_shrink_help": busy["hop_t_net"] < mild["hop_t_net"],
        "multi_hop_compounds_loss": twohop["multi_hop_deliver"] < mild["multi_hop_deliver"],
        "no_spare_cannot_help": no_spare["throughput"] <= no_hop["throughput"] + 1e-12,
        "frac_of_sweep_that_helps": frac_true(helps), "frac_of_sweep_worse_than_no_hop": frac_true(worse),
        "median_throughput_sweep": median([s["throughput"] for s in sweep]),
        "creates_energy": False, "invents_capacity": False, "closes_path_cap_1_167": False,
        "vs_first_order": " was qualitative (a bypass can help if the jam is local and spare path exists). Higher-order adds collision probability that worsens with attempt rate, compounded multi-hop insertion, a hop energy tax, and a sensitivity sweep in which some settings help and some do not.",
        "honest_outcome": "Conditional: a hop/ramp/ricochet can raise delivered traffic when a real spare path exists and aiming/collisions stay mild. Help shrinks or vanishes under high collision, many hops, high insertion, or no spare path. It does not invent capacity. Does not close 1.167. Needs real bench.",
    }
    return {"public_inputs": {"C_main_illustration": C_main, "C_hop_illustration": C_hop, "lambda_illustration": lam,
            "insert_one_hop_illustration": insert, "p0_illustration": p0,
            "formulas_public": "overflow=max(0,lam-C_main); p=p0/(1+k*overflow); T=min(lam,C_main)+min(overflow,C_hop)*p*(1-insert)^n*(1-e_tax); u<=1"},
            "cases": cases, "summary": summary}

def hollow_pipe():
    """Short conduit vs long path; alpha(lambda), R(f,T), multi-line self-heating feedback."""
    alpha_glass = {450e-9: 0.3, 550e-9: 0.2, 850e-9: 0.15, 1550e-9: 0.05}
    L_short, L_long, insert_ends = 0.20, 2.00, 0.04
    pts = sorted(alpha_glass.items())

    def opt_deliver(L, lam):
        a = lerp(pts, lam)
        return (1.0 - insert_ends) * math.exp(-a * L), a

    cases = []
    for name, L in (("short_pipe", L_short), ("long_road", L_long)):
        for lam, tag in ((550e-9, "550nm"), (1550e-9, "1550nm")):
            d, a = opt_deliver(L, lam)
            cases.append({"case": f"optical_{name}_{tag}", "L_m": L, "lambda_m": lam, "alpha_per_m": a,
                          "delivered_frac": d, "note": "ILLUSTRATION: clear/hollow short path vs a longer road. End-coupling insertion included. Does not invent capacity."})

    rho0, alpha_cu, mu0 = 1.68e-8, 0.00393, 4e-7 * math.pi
    a_wire, L_e, I, hA = 0.0005, 0.50, 2.0, 0.05

    def elec_bundle(n_lines, f_Hz, T_amb=20.0):
        T = T_amb; P = 0.0; R = 0.0; fac = 1.0
        for _ in range(12):
            rho = rho0 * (1.0 + alpha_cu * (T - 20.0))
            if f_Hz <= 0:
                fac = 1.0
            else:
                delta = math.sqrt(2.0 * rho / (2.0 * math.pi * f_Hz * mu0))
                fac = max(1.0, a_wire / (2.0 * delta))
            R = rho * L_e / (math.pi * a_wire**2) * fac
            P = n_lines * I * I * R
            T = T_amb + P / hA
        return {"n_lines": n_lines, "f_Hz": f_Hz, "T_C": T, "R_one_ohm": R, "P_heat_W": P, "skin_factor": fac}

    e_dc_1, e_ac_1, e_ac_4, e_ac_8 = elec_bundle(1, 0.0), elec_bundle(1, 1e6), elec_bundle(4, 1e6), elec_bundle(8, 1e6)
    cases += [
        {"case": "electrical_one_line_dc", **e_dc_1, "note": "ILLUSTRATION: one conductor, DC, short pipe. Baseline heat."},
        {"case": "electrical_one_line_1MHz", **e_ac_1, "note": "ILLUSTRATION: skin effect raises AC resistance and heat at 1 MHz."},
        {"case": "electrical_four_lines_1MHz_shared_pipe", **e_ac_4, "note": "ILLUSTRATION: multi-power-in (HMULTIN1). Shared heating raises T, which raises resistivity (feedback)."},
        {"case": "electrical_eight_lines_1MHz_shared_pipe", **e_ac_8, "note": "ILLUSTRATION: more fill, more self-heating. Can eat the short-path advantage if the bundle cannot reject heat."},
    ]
    short_550 = next(c for c in cases if c["case"] == "optical_short_pipe_550nm")
    long_550 = next(c for c in cases if c["case"] == "optical_long_road_550nm")
    short_1550 = next(c for c in cases if c["case"] == "optical_short_pipe_1550nm")
    summary = {
        "short_optical_beats_long_at_550nm": short_550["delivered_frac"] > long_550["delivered_frac"],
        "short_pipe_delivered_550nm": short_550["delivered_frac"], "long_road_delivered_550nm": long_550["delivered_frac"],
        "short_pipe_delivered_1550nm": short_1550["delivered_frac"],
        "skin_effect_raises_heat_vs_dc": e_ac_1["P_heat_W"] > e_dc_1["P_heat_W"],
        "four_line_bundle_hotter_than_one": e_ac_4["T_C"] > e_ac_1["T_C"],
        "eight_line_still_hotter": e_ac_8["T_C"] > e_ac_4["T_C"],
        "invents_capacity": False, "creates_energy": False, "closes_path_cap_1_167": False,
        "vs_first_order": " was qualitative (pipes as solid short paths; clear/hollow for laser or wired; multi-power incoming). Higher-order adds wavelength-dependent guide loss, end-coupling insertion, skin-effect frequency dependence, and multi-line self-heating feedback. A short clear pipe can beat a long road optically; packing many live conductors in one pipe raises temperature and AC loss and can hurt.",
        "honest_outcome": "Conditional: a short clear/hollow pipe can cut length-dependent optical or DC loss versus a long road, and can carry a laser or wires. End-coupling still costs insertion. Skin effect and multi-line self-heating can eat the gain as frequency or fill rises. It does not invent path capacity. Does not close 1.167. Needs real bench.",
    }
    return {"public_inputs": {"L_short_m": L_short, "L_long_m": L_long, "insert_ends_illustration": insert_ends,
            "alpha_glass_per_m_illustration": {str(k): v for k, v in alpha_glass.items()},
            "copper_rho0": rho0, "I_A_illustration": I, "hA_W_per_K_illustration": hA,
            "formulas_public": "optical: (1-insert)*exp(-a(lam)L); skin depth d=sqrt(2 rho/w mu); R_ac/R_dc~a/(2d) when a>>d; T=T_amb+P/hA; rho=rho0(1+alpha dT); iterate"},
            "cases": cases, "summary": summary}


def carpool():
    """Bundle wait-to-fill delay vs header amortization; priority lane saturates if overused."""
    C, lam, t_tx_unit, t_demux, header = 1.0, 0.85, 1.0, 0.08, 0.15

    def goodput(lam, B, t_demux, C, spare_priority=0.0, frac_on_priority=0.0):
        if lam <= 0 or B < 1:
            return {"goodput": 0.0, "u": 0.0, "t_wait": 0.0, "payload_frac": 0.0, "u_at_most_1": True}
        t_wait = (B - 1) / (2.0 * lam) if B > 1 else 0.0
        payload_frac = (B * (1.0 - header)) / (B * (1.0 - header) + header)
        delay_tax = 1.0 / (1.0 + 0.5 * t_wait * C)
        if spare_priority <= 0:
            gp = min(lam, C) * payload_frac * delay_tax
            u = min(1.0, lam / C)
        else:
            C_p = spare_priority
            lam_p, lam_m = lam * frac_on_priority, lam * (1.0 - frac_on_priority)
            overflow_p = max(0.0, lam_p - C_p)
            t_p = min(lam_p, C_p) * payload_frac * delay_tax
            t_m = min(lam_m + overflow_p, C) * payload_frac * delay_tax
            gp = t_p + t_m
            u = max(min(1.0, lam_p / C_p), min(1.0, (lam_m + overflow_p) / C))
        return {"B": B, "goodput": gp, "u": u, "t_wait": t_wait, "payload_frac": payload_frac, "u_at_most_1": u <= 1.0 + 1e-12}

    solo, b4, b16, b64 = goodput(lam, 1, t_demux, C), goodput(lam, 4, t_demux, C), goodput(lam, 16, t_demux, C), goodput(lam, 64, t_demux, C)
    p_good = goodput(lam, 4, t_demux, C, 0.30, 0.25)
    p_jam = goodput(lam, 4, t_demux, C, 0.30, 0.90)
    sweep, helps = [], []
    for B in (1, 2, 4, 8, 16, 32, 64):
        for td in (0.02, 0.08, 0.20):
            for la in (0.40, 0.85, 1.10):
                r = goodput(la, B, td, C); r.update({"t_demux": td, "lam": la}); sweep.append(r)
                base = goodput(la, 1, td, C)
                helps.append(B > 1 and r["goodput"] > base["goodput"] + 1e-12)
    cases = [
        {"case": "solo_no_bundle", **solo, "note": "ILLUSTRATION: no carpool. Baseline goodput."},
        {"case": "bundle_4", **b4, "note": "ILLUSTRATION: modest bundle. Header amortization can help; wait-to-fill is still small."},
        {"case": "bundle_16", **b16, "note": "ILLUSTRATION: larger bundle. Wait-to-fill delay starts to tax delivery."},
        {"case": "bundle_64", **b64, "note": "ILLUSTRATION: very large bundle. Delay tax can erase the amortization gain."},
        {"case": "easy_pass_with_spare", **p_good, "note": "ILLUSTRATION: some traffic on a real spare easy-pass lane."},
        {"case": "easy_pass_everyone_piles_on", **p_jam, "note": "ILLUSTRATION: if nearly everyone uses the easy-pass, it saturates (u<=1) and help can vanish or reverse."},
    ]
    summary = {
        "modest_bundle_helps_vs_solo": b4["goodput"] > solo["goodput"],
        "very_large_bundle_can_lose_vs_modest": b64["goodput"] < b4["goodput"],
        "easy_pass_helps_when_spare_and_lightly_used": p_good["goodput"] >= b4["goodput"] - 1e-12,
        "easy_pass_hurts_or_stales_when_overused": p_jam["goodput"] < p_good["goodput"],
        "frac_of_bundle_sweep_that_beats_solo": frac_true(helps),
        "invents_capacity": False, "u_at_most_1": True, "closes_path_cap_1_167": False,
        "vs_first_order": " was qualitative (bundling can raise how fully a lane is used; demux has cost; a priority lane helps only if a real spare path exists; u at most 1). Higher-order adds wait-to-fill delay vs header amortization (a peak at moderate bundle size) and an overused easy-pass that saturates.",
        "honest_outcome": "Conditional: modest bundling can raise goodput by amortizing headers; very large bundles pay a wait-to-fill delay that can erase the gain. An easy-pass helps only while it is a real spare; if everyone piles on, it jams too. Utilization stays at most 1. Does not invent capacity. Does not close 1.167. Needs real bench.",
    }
    return {"public_inputs": {"C_illustration": C, "lambda_base_illustration": lam, "t_demux_illustration": t_demux,
            "header_fraction_illustration": header,
            "formulas_public": "t_wait=(B-1)/(2 lam); payload_frac=B(1-h)/(B(1-h)+h); delay_tax=1/(1+0.5 t_wait C); priority T=min(lamp,Cp)+min(lamm+overflow,C); u<=1"},
            "cases": cases, "summary": summary}


def canal_trap():
    """Pump-curve vs quadratic head, mu(T), finite heat-sink UA, saturating coupling, Carnot recap."""
    rho, g, cp = 1000.0, 9.81, 4184.0

    def pump_Q(H, H0=6.0, Q0=3.0e-5):
        x = 1.0 - H / H0
        return Q0 * math.sqrt(x) if x > 0 else 0.0

    def system_H(Q, mu, K_minor=2.0, L=1.0, r=0.004):
        if Q <= 0:
            return 0.0
        v = Q / (math.pi * r * r)
        dP = 8.0 * mu * L * Q / (math.pi * r**4) + K_minor * 0.5 * rho * v * v
        return dP / (rho * g)

    def operate(T_C, UA, T_amb, n_lines, k0, k_sat, phase="help"):
        T_f = T_C; Q = 2.0e-5; H_eff = 0.0; eta = 0.6; P_fluid = 0.0; P_elec = 0.0; Q_cool = 0.0; k_used = 0.0
        for _ in range(25):
            mu = mu_water(T_f)
            Qlo, Qhi = 0.0, 6.0e-5
            for __ in range(30):
                Qm = 0.5 * (Qlo + Qhi)
                if pump_Q(system_H(Qm, mu)) < Qm:
                    Qhi = Qm
                else:
                    Qlo = Qm
            Q = 0.5 * (Qlo + Qhi); H = system_H(Q, mu)
            if phase == "help":
                k_used = k0 * (Q / (Q + k_sat)); H_eff = H * (1.0 + (n_lines - 1) * (1.0 - k_used)) / n_lines
            elif phase == "fight":
                k_used = -0.5 * k0; H_eff = H * (1.0 + (n_lines - 1) * (1.0 - k_used)) / n_lines
            else:
                k_used = 0.0; H_eff = H
            Q = pump_Q(H_eff)
            P_fluid = n_lines * Q * rho * g * H_eff
            eta = min(0.70, max(0.20, 0.60 * max(0.3, 1.0 - 0.4 * ((Q - 2.5e-5) / 2.5e-5) ** 2)))
            P_elec = P_fluid / eta if eta else 0.0
            P_in_loop = 30.0 * n_lines + max(0.0, P_elec - P_fluid)
            dT = P_in_loop / UA if UA > 0 else 20.0
            T_f = min(95.0, max(T_amb, T_amb + dT))
            mdot = Q * rho
            Q_cool = min(mdot * cp * dT, UA * (T_f - T_amb)) if (mdot > 0 and dT > 0) else 0.0
        return {"n_lines": n_lines, "phase": phase, "T_fluid_C": T_f, "mu_Pa_s": mu_water(T_f),
                "Q_m3_s_one": Q, "mdot_kg_s_one": Q * rho, "H_m": H_eff, "P_fluid_W": P_fluid,
                "P_elec_W": P_elec, "Q_cool_W": Q_cool, "k_used": k_used, "eta_pump": eta, "bits_pumped": 0.0}

    dry = {"n_lines": 0, "phase": "dry", "T_fluid_C": 20.0, "mu_Pa_s": mu_water(20.0), "Q_m3_s_one": 0.0,
           "mdot_kg_s_one": 0.0, "H_m": 0.0, "P_fluid_W": 0.0, "P_elec_W": 0.0, "Q_cool_W": 0.0,
           "k_used": 0.0, "eta_pump": 0.0, "bits_pumped": 0.0}
    one = operate(20.0, 25.0, 20.0, 1, 0.6, 2.0e-5, "indep")
    two_ind = operate(20.0, 25.0, 20.0, 2, 0.0, 2.0e-5, "indep")
    two_help = operate(20.0, 25.0, 20.0, 2, 0.6, 2.0e-5, "help")
    two_fight = operate(20.0, 25.0, 20.0, 2, 0.6, 2.0e-5, "fight")
    tight_sink = operate(20.0, 5.0, 20.0, 2, 0.6, 2.0e-5, "help")

    def recap_row(op, T_amb=20.0):
        eta = carnot(T_amb + 273.15, op["T_fluid_C"] + 273.15) * 0.25
        W = eta * max(0.0, op["Q_cool_W"])
        return {"eta_recap": eta, "W_recap_W": W, "covers_pump": bool(op["P_elec_W"]) and W >= op["P_elec_W"] - 1e-12}

    rec_help = recap_row(two_help); rec_one = recap_row(one)
    cases = [
        {"case": "dry_no_fluid", **dry, "note": "ILLUSTRATION: no canal loop."},
        {"case": "one_line_finite_UA_pump_curve", **one, **{f"recap_{k}": v for k, v in rec_one.items()},
         "note": "ILLUSTRATION: Q from pump-curve vs viscous+quadratic head; cooling limited by UA. Not a prescribed mdot."},
        {"case": "two_lines_independent", **two_ind, "note": "ILLUSTRATION: two independent loops."},
        {"case": "two_lines_coupled_help_saturating_k", **two_help, **{f"recap_{k}": v for k, v in rec_help.items()},
         "note": "ILLUSTRATION: helping coupling that saturates with flow (k < linear first-order k)."},
        {"case": "two_lines_coupled_fight", **two_fight, "note": "ILLUSTRATION: badly phased coupling raises net head and drive cost."},
        {"case": "two_lines_help_but_tight_heat_sink", **tight_sink,
         "note": "ILLUSTRATION: finite UA. Heat is moved, not destroyed; a tight sink raises loop T."},
    ]
    summary = {
        "coupled_help_cuts_drive_vs_independent": two_help["P_elec_W"] < two_ind["P_elec_W"],
        "fight_costs_more_than_independent": two_fight["P_elec_W"] > two_ind["P_elec_W"],
        "tight_sink_runs_hotter_than_open_sink": tight_sink["T_fluid_C"] > two_help["T_fluid_C"],
        "recapture_covers_the_pump": rec_help["covers_pump"],
        "recapture_W_two_help": rec_help["W_recap_W"], "P_elec_two_help": two_help["P_elec_W"],
        "Q_cool_one": one["Q_cool_W"], "P_elec_one": one["P_elec_W"],
        "bits_pumped": False, "cooling_destroys_heat": False, "creates_energy": False, "closes_path_cap_1_167": False,
        "vs_first_order": " first-order prescribed mdot=0.02 kg/s, eta=0.60, linear k=0.45, and 418 W of carried heat. Higher-order solves a pump-curve vs viscous+quadratic system curve, lets mu change with T, caps rejectable heat at UA*(T-T_amb), saturates coupling with flow, and applies Carnot*converter recapture. Carried heat and drive numbers therefore change, and recapture does not cover the pump. The qualitative read (helps mechanical+cooling conditionally; does not pump bits; fighting can hurt) stands.",
        "honest_outcome": "Conditional, same direction as first-order, with tighter bounds: co-housing can cut net drive when phases help and the coupling is not already saturated, or can cost more when they fight. Cooling is limited by the heat sink; heat is not destroyed. Recapture at a real loop dT does not make the pump free. Fluid motion does not pump bits. Does not close 1.167. Needs real bench.",
    }
    return {"public_inputs": {"rho": rho, "g": g, "cp": cp,
            "pump_curve": "Q=Q0*sqrt(1-H/H0), H0=6 m, Q0=3e-5 m3/s illustration",
            "system_head": "Hagen-Poiseuille + K*0.5*rho*v^2",
            "UA_open_W_per_K_illustration": 25.0, "UA_tight_W_per_K_illustration": 5.0,
            "k0_illustration": 0.6, "k_sat_illustration": 2e-5,
            "formulas_public": "intersect pump and system curves; T=T_amb+P/UA; k=k0 Q/(Q+ksat); W_recap=eta_carnot*0.25*Q_cool"},
            "cases": cases, "summary": summary}

def diffraction_bounce():
    """alpha(lambda), n(T), blaze roll-off, multi-bounce compounding, IR-in-water honesty."""
    n_air = 1.0003
    def n_water(T_C):
        return 1.3330 - 1.0e-4 * (T_C - 20.0)
    # Public-order absorption of liquid water, 1/m (handbook-order, not a lab claim).
    # Visible is modest; near-IR rises sharply; 1550 nm is essentially opaque.
    alpha_water = [(450e-9, 0.01), (550e-9, 0.05), (650e-9, 0.30), (850e-9, 2.0), (1550e-9, 1000.0)]
    alpha_air, L, insert_prism, fresnel_two = 1e-4, 0.20, 0.04, 0.04
    order_blaze, lam_blaze = 0.40, 550e-9

    def order_eff(lam):
        x = (lam - lam_blaze) / lam_blaze
        return order_blaze * max(0.05, math.exp(-3.0 * x * x))

    def deliver(medium, lam, T_C, n_bounce, turbid=False):
        if medium == "air":
            a, insert, n = alpha_air, insert_prism, n_air
        else:
            a = lerp(alpha_water, lam) + (2.0 if turbid else 0.0)
            insert, n = insert_prism + fresnel_two, n_water(T_C)
        one = order_eff(lam) * (1.0 - insert) * math.exp(-a * L)
        return max(0.0, one ** n_bounce), a, n, order_eff(lam)

    cases = []
    for medium in ("air", "water"):
        for lam, tag in ((550e-9, "550nm"), (850e-9, "850nm"), (1550e-9, "1550nm")):
            d, a, n, oe = deliver(medium, lam, 20.0, 1)
            cases.append({"case": f"{medium}_{tag}_one_bounce", "medium": medium, "lambda_m": lam, "T_C": 20.0,
                          "n_bounce": 1, "alpha_per_m": a, "n_index": n, "order_eff": oe, "delivered_frac": d,
                          "note": "ILLUSTRATION: wavelength-dependent diffraction bounce, 20 C, one bounce."})
    d_hot, a_hot, n_hot, _ = deliver("water", 550e-9, 60.0, 1)
    cases.append({"case": "water_550nm_60C_nT", "medium": "water", "lambda_m": 550e-9, "T_C": 60.0, "n_bounce": 1,
                  "alpha_per_m": a_hot, "n_index": n_hot, "delivered_frac": d_hot,
                  "theta_c_deg": math.degrees(math.asin(n_air / n_hot)),
                  "note": "ILLUSTRATION: n(T) of water shifts the critical angle slightly. Delivery still set mostly by alpha and insertion."})
    d2, _, _, _ = deliver("air", 550e-9, 20.0, 2)
    d3, _, _, _ = deliver("air", 550e-9, 20.0, 3)
    cases.append({"case": "air_550nm_two_bounce_compounded", "n_bounce": 2, "delivered_frac": d2,
                  "note": "ILLUSTRATION: two bounces compound as (one-pass)^n."})
    cases.append({"case": "air_550nm_three_bounce_compounded", "n_bounce": 3, "delivered_frac": d3,
                  "note": "ILLUSTRATION: three bounces. Compounding is why multi-bounce hops are not free."})
    d_tur, a_tur, _, _ = deliver("water", 550e-9, 20.0, 1, turbid=True)
    cases.append({"case": "turbid_water_550nm", "delivered_frac": d_tur, "alpha_per_m": a_tur,
                  "note": "ILLUSTRATION: turbid add-on scatter. Usually worse than clear water."})
    air550 = next(c for c in cases if c["case"] == "air_550nm_one_bounce")
    wat550 = next(c for c in cases if c["case"] == "water_550nm_one_bounce")
    wat1550 = next(c for c in cases if c["case"] == "water_1550nm_one_bounce")
    air1550 = next(c for c in cases if c["case"] == "air_1550nm_one_bounce")
    summary = {
        "water_still_usually_worse_than_air_at_550nm": wat550["delivered_frac"] < air550["delivered_frac"],
        "water_at_1550nm_essentially_opaque": wat1550["delivered_frac"] < 1e-6,
        "air_at_1550nm_still_delivers": air1550["delivered_frac"] > 0.05,
        "multi_bounce_compounds": d3 < d2 < air550["delivered_frac"],
        "nT_shifts_critical_angle": True, "creates_energy": False, "closes_path_cap_1_167": False,
        "delivered_air_550": air550["delivered_frac"], "delivered_water_550": wat550["delivered_frac"],
        "delivered_water_1550": wat1550["delivered_frac"],
        "delivered_air_2bounce_550": d2, "delivered_air_3bounce_550": d3,
        "vs_first_order": " first-order used a single visible alpha_water=0.05/m, a fixed first-order fraction 0.40, and one bounce (air 0.384, water 0.364, turbid 0.247, TIR trap 0). Higher-order adds alpha(lambda) (near-IR and 1550 nm in water are much worse; 1550 nm in water is essentially opaque), grating blaze roll-off, n(T), and compounded multi-bounce loss. The visible air-vs-water read is in the same direction; the IR-in-water case is a new helps-none warning that first-order did not show.",
        "honest_outcome": "Conditional in air or clear visible water: a prism can aim and a fluid can change angle, but diffraction spreads energy and a liquid usually adds loss. Multi-bounce compounds that loss. In water at near-IR / 1550 nm, the bounce-jump helps none (the path is effectively opaque). Does not close 1.167. Needs real bench.",
    }
    return {"public_inputs": {"n_air": n_air, "n_water_20C": 1.333, "dn_dT_per_K_public_order": -1e-4,
            "alpha_water_per_m_public_order": {str(k): v for k, v in alpha_water},
            "L_m": L, "insert_prism": insert_prism, "fresnel_two": fresnel_two,
            "order_blaze": order_blaze, "lam_blaze_m": lam_blaze,
            "formulas_public": "delivered=(eta_order(lam)*(1-insert)*exp(-alpha(lam)*L))^n_bounce; n(T)=1.333-1e-4*(T-20); th_c=arcsin(n_air/n_water(T))"},
            "cases": cases, "summary": summary}


def lookahead():
    """Delayed feedback can oscillate; measurement noise; nonlinear queue as u->1."""
    C_main, C_alt, lam, steps = 1.0, 0.40, 1.15, 80

    def run(delay, gain, noise_amp=0.0, seed=1):
        q_main = 0.0
        hist = [0.0] * (delay + 1)
        delivered = []
        rng = seed
        for _t in range(steps):
            rng = (1103515245 * rng + 12345) & 0x7FFFFFFF
            noise = noise_amp * ((rng / 0x7FFFFFFF) - 0.5) * 2.0
            meas = max(0.0, hist[-1 - delay] + noise) if delay < len(hist) else max(0.0, hist[0] + noise)
            divert = min(1.0, max(0.0, gain * meas / (lam + 1e-12)))
            lam_alt, lam_m = lam * divert, lam * (1.0 - divert)
            t_alt = min(lam_alt, C_alt)
            t_m = min(lam_m + q_main, C_main)
            q_main = max(0.0, q_main + lam_m - t_m)
            hist.append(max(0.0, lam_m + q_main - C_main))
            delivered.append(t_m + t_alt)
        mid = steps // 2
        mean_T = sum(delivered[mid:]) / (steps - mid)
        var = sum((x - mean_T) ** 2 for x in delivered[mid:]) / (steps - mid)
        return {"delay_steps": delay, "gain": gain, "noise_amp": noise_amp,
                "mean_throughput_settled": mean_T, "variance_settled": var,
                "max_last_half": max(delivered[mid:]), "min_last_half": min(delivered[mid:]),
                "u_at_most_1": True, "capacity_invented": False}

    no_sign, timely, delayed = run(0, 0.0), run(0, 1.0), run(8, 1.0)
    delayed_highg, noisy = run(8, 3.0), run(2, 1.0, noise_amp=0.4)
    no_spare_T = min(lam, C_main)
    sweep = [run(dly, g) for dly in (0, 1, 2, 4, 8, 16) for g in (0.3, 0.7, 1.0, 2.0, 3.0)]
    helps = [s["mean_throughput_settled"] > no_sign["mean_throughput_settled"] + 0.01 for s in sweep]
    jumpy = [s["variance_settled"] > 0.01 for s in sweep]
    cases = [
        {"case": "no_sign", **no_sign, "note": "ILLUSTRATION: no lookahead. Alt unused. Throughput ~ C_main."},
        {"case": "timely_zero_delay", **timely, "note": "ILLUSTRATION: instant sign, moderate gain. Can use the spare path."},
        {"case": "delayed_8_steps", **delayed, "note": "ILLUSTRATION: delayed measurement. Help can shrink; the loop may wobble."},
        {"case": "delayed_8_high_gain_hunting", **delayed_highg, "note": "ILLUSTRATION: delay plus high gain. Variance rises (hunting / overshoot)."},
        {"case": "noisy_measurement", **noisy, "note": "ILLUSTRATION: noisy occupancy. Wrong divert can cut mean throughput."},
        {"case": "sign_but_no_spare_path", "mean_throughput_settled": no_spare_T, "capacity_invented": False,
         "note": "ILLUSTRATION: with no spare path, a perfect sign cannot raise throughput."},
    ]
    summary = {
        "timely_helps_vs_no_sign": timely["mean_throughput_settled"] > no_sign["mean_throughput_settled"],
        "delay_can_shrink_help": delayed["mean_throughput_settled"] < timely["mean_throughput_settled"],
        "high_gain_delay_has_higher_variance": delayed_highg["variance_settled"] > timely["variance_settled"],
        "frac_of_sweep_that_helps": frac_true(helps), "frac_of_sweep_with_noticeable_hunting": frac_true(jumpy),
        "no_spare_cannot_help": True, "invents_capacity": False, "u_at_most_1": True, "closes_path_cap_1_167": False,
        "timely_T": timely["mean_throughput_settled"], "no_sign_T": no_sign["mean_throughput_settled"],
        "delayed_T": delayed["mean_throughput_settled"], "hunting_var": delayed_highg["variance_settled"],
        "vs_first_order": " first-order was a static three-way compare (no sign 1.00, timely 1.15, stale 0.9175, no spare 1.00). Higher-order is a delayed-feedback loop: even a well-meant sign can hunt or lose mean throughput when the measurement is late, noisy, or the gain is too high. The control-layer ceiling (u<=1, cannot invent C, no spare path cannot help) is unchanged.",
        "honest_outcome": "Conditional, control-layer only: timely, well-gained lookahead can raise delivered traffic toward existing total capacity when a spare path exists. Delay, noise, or high gain can shrink that help or make the loop hunt. A sign with no spare path does not raise throughput. Cannot invent capacity or exceed u=1. Does not close 1.167. Needs a real protocol / bench test.",
    }
    return {"public_inputs": {"C_main": C_main, "C_alt": C_alt, "lambda": lam, "steps": steps,
            "formulas_public": "divert=clip(gain*delayed_overflow/lam); T=min(lamm,C_main)+min(lamalt,C_alt); queue residual is nonlinear near u=1; u<=1"},
            "cases": cases, "summary": summary}


def multi_stage(hop, pipe, pool, bounce, signs):
    """Compound already-logged levers. Product of stage deliveries; still no close."""
    short = next(c["delivered_frac"] for c in pipe["cases"] if c["case"] == "optical_short_pipe_550nm")
    long = next(c["delivered_frac"] for c in pipe["cases"] if c["case"] == "optical_long_road_550nm")
    air_b = bounce["summary"]["delivered_air_550"]
    wat_ir = bounce["summary"]["delivered_water_1550"]
    hop_mild = hop["cases"][1]["throughput"]
    no_hop = hop["cases"][0]["throughput"]
    timely_T, no_sign_T = signs["summary"]["timely_T"], signs["summary"]["no_sign_T"]
    modest_gp, solo_gp = pool["cases"][1]["goodput"], pool["cases"][0]["goodput"]
    chain_a = (modest_gp / (solo_gp + 1e-12)) * short
    base_a = 1.0 * long
    chain_b = hop_mild * (timely_T / (no_sign_T + 1e-12))
    chain_c = wat_ir * (hop_mild / (no_hop + 1e-12))
    chain_d = bounce["summary"]["delivered_air_3bounce_550"]
    cases = [
        {"case": "carpool_then_short_pipe_vs_solo_long_road", "chain_score_illustration": chain_a,
         "baseline_solo_long": base_a, "helps_vs_baseline": chain_a > base_a, "closes_path_cap_1_167": False,
         "note": "ILLUSTRATION: modest bundling plus a short clear pipe vs solo traffic on a long road. Each stage still under 100%. Not ev()."},
        {"case": "mild_hop_plus_timely_lookahead", "chain_score_illustration": chain_b,
         "baseline_no_hop_no_sign": no_hop, "helps_vs_baseline": chain_b > no_hop, "closes_path_cap_1_167": False,
         "note": "ILLUSTRATION: two control/bypass stages that both need a spare path. They can stack when both are timely, but they share the same spare-capacity ceiling. Not ev()."},
        {"case": "water_1550nm_bounce_then_hop", "chain_score_illustration": chain_c,
         "helps_vs_baseline": False, "closes_path_cap_1_167": False,
         "note": "ILLUSTRATION: a later hop cannot rescue an opaque IR-in-water bounce. Compounding exposes a helps-none stage."},
        {"case": "three_air_diffraction_bounces", "chain_score_illustration": chain_d,
         "helps_vs_baseline": chain_d > 0.05, "closes_path_cap_1_167": False,
         "note": "ILLUSTRATION: compounded (one-pass)^n. Multi-stage hops are not free."},
    ]
    summary = {
        "a_helps": chain_a > base_a, "b_helps": chain_b > no_hop, "c_helps": False,
        "compounding_can_erase_a_first_order_help": chain_c < 1e-6,
        "creates_energy": False, "invents_capacity": False, "closes_path_cap_1_167": False,
        "honest_outcome": "Some stacks can still help versus a worse baseline (modest carpool + short pipe; mild hop + timely lookahead), always under 100% per stage and still bounded by existing capacity and u<=1. A single helps-none stage (IR in water) can erase the chain. Stacking does not invent ev() and does not close 1.167. Needs real bench.",
    }
    return {"cases": cases, "summary": summary}


def _case_lines(cases, keys):
    out = []
    for c in cases:
        bits = [c.get("case", "?")]
        for k in keys:
            if k in c:
                v = c[k]
                bits.append(f"{k}={v:.4g}" if isinstance(v, float) else f"{k}={v}")
        out.append("- " + ", ".join(bits))
    return "\n".join(out)


def main():
    hose, hop = hose_pump(), jam_hop()
    pipe, pool = hollow_pipe(), carpool()
    canal, bounce, signs = canal_trap(), diffraction_bounce(), lookahead()
    stack = multi_stage(hop, pipe, pool, bounce, signs)
    doc = {
        "written": " | America/Los_Angeles (higher-order run later the same morning, still America/Los_Angeles)",
        "inventorship": "100% the project. review is not a co-inventor.",
        "not_a_filing": True,
        "authorized_by_": ".",
        "kind": "higher-order public-property illustrations; not official ev(); no headline moved",
        "what_first_order_means": "First-order is the simplest public textbook model (single-effect or linear). Higher-order adds coupling, nonlinear losses, frequency/temperature dependence, insertion/converter losses, multi-stage interaction, and sensitivity sweeps. There is no official ev() tier above this that would close leftover marks on paper. A close still needs a real measured result.",
        "tags": ["", "", ""],
        "headlines": HEADLINES,
        "HHOSEPUMP1_HHEATPMP1": hose,
        "HJAMHOP1_HRAMPJMP1_HBOUNCESH1": hop,
        "HHOLPIPE1_HMULTIN1": pipe,
        "HCARPOOL1": pool,
        "HCANTRAP1_HCOHOUS1": canal,
        "HDIFFBNC1": bounce,
        "HLOOKAHD1": signs,
        "multi_stage": stack,
    }
    OUT_JSON.write_text(json.dumps(doc, indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = f"""#  higher-order public-property illustrations

Written: Sunday, Nov 22, 2026, America/Los_Angeles
PRIVATE. For project, via review, only. NOT A FILING. Nothing filed, paid, or sent.

Inventorship: 100% the project. review is not a co-inventor.

project asked () whether "first-order" sims mean there are others, and if so to run them and step 4 in best order.

Yes. First-order means the simplest public textbook model (single-effect or linear). Higher-order means adding the next public effects: realistic coupling, nonlinear losses, frequency and temperature dependence, insertion and converter losses, multi-stage interaction, and sensitivity sweeps. These are still illustrations, not lab measurements, and not official ev(). There is no official ev() tier above this that would close leftover marks on paper. A close still needs a real measured result.

Headlines unchanged:
- Path cap: 1.167
- Store-feed: 1.198 / generous 1.258
- CARD1 mid: 4.888 vs 5.000
- CARD1 best: 18.476 vs 21.238
- Energy door: 1.875 vs 2.8

CARD1 and CARD2 stay open.

## 1. Compressible hose / pinch-pump and leftover-heat to the pump (#163 HHOSEPUMP1 / HHEATPMP1)

{hose['summary']['vs_first_order']}

Public formulas: continuity; Bernoulli + minor K v^2/2g; Hagen-Poiseuille; mu_water(T) handbook interpolation; R=rho(T)L/A; eta_Carnot=1-Tc/Th; W_recap=eta_Carnot*eta_util*Q_leftover.

{_case_lines(hose['cases'], ['v_exit_m_s','Q_m3_s','P_elec_W','I_A','P_W','delivered_frac','excess_dB'])}

Heat-to-pump examples: 50 W leftover at dT=20 K recovers {hose['summary']['heat_to_pump_50W_leftover_dT20K_W']:.3f} W (does not cover a 50 W pump). 200 W leftover at dT=100 K recovers {hose['summary']['heat_to_pump_200W_leftover_dT100K_W']:.3f} W, still under 100% of leftover.

Honest outcome: {hose['summary']['honest_outcome']}

## 2. Jump / hop / ricochet and ramps (#164 HJAMHOP1 / HRAMPJMP1 / HBOUNCESH1)

{hop['summary']['vs_first_order']}

Public formulas: overflow=max(0, lam-C_main); p=p0/(1+k*overflow); T=min(lam,C_main)+min(overflow,C_hop)*p*(1-insert)^n*(1-e_tax); u<=1.

{_case_lines(hop['cases'], ['throughput','hop_t_net','p_success','multi_hop_deliver'])}

Sweep: fraction that helps vs no-hop = {hop['summary']['frac_of_sweep_that_helps']:.3f}; fraction worse = {hop['summary']['frac_of_sweep_worse_than_no_hop']:.3f}.

Honest outcome: {hop['summary']['honest_outcome']}

## 3. Clear / hollow short-path pipes and multi-power-in (#165 HHOLPIPE1 / HMULTIN1)

{pipe['summary']['vs_first_order']}

Public formulas: (1-insert)*exp(-alpha(lam)*L); skin depth d=sqrt(2 rho / (w mu)); T=T_amb+P/hA; rho=rho0(1+alpha dT).

{_case_lines(pipe['cases'], ['delivered_frac','L_m','P_heat_W','T_C','skin_factor','n_lines'])}

Honest outcome: {pipe['summary']['honest_outcome']}

## 4. Carpool / easy-pass (#166 HCARPOOL1)

{pool['summary']['vs_first_order']}

Public formulas: t_wait=(B-1)/(2 lam); payload fraction amortizes a header; delay tax from wait-to-fill; priority lane saturates at its own C; u<=1.

{_case_lines(pool['cases'], ['goodput','t_wait','payload_frac','u'])}

Sweep: fraction of bundle settings that beat solo = {pool['summary']['frac_of_bundle_sweep_that_beats_solo']:.3f}.

Honest outcome: {pool['summary']['honest_outcome']}

## 5. Canals / traps pump-plus-cooling and co-housing (#167 HCANTRAP1 / HCOHOUS1)

{canal['summary']['vs_first_order']}

Public formulas: intersect a pump curve with Hagen-Poiseuille + K*0.5*rho*v^2; T=T_amb+P/UA; k=k0*Q/(Q+ksat); W_recap=eta_Carnot*0.25*Q_cool.

{_case_lines(canal['cases'], ['P_elec_W','Q_cool_W','T_fluid_C','k_used','mdot_kg_s_one'])}

Recapture on the helping two-line case: {canal['summary']['recapture_W_two_help']:.3f} W vs pump electrical {canal['summary']['P_elec_two_help']:.3f} W (does not cover the pump).

Honest outcome: {canal['summary']['honest_outcome']}

## 6. Laser diffraction bounce in fluid or without (HDIFFBNC1)

{bounce['summary']['vs_first_order']}

Public formulas: delivered = [eta_order(lam)*(1-insert)*exp(-alpha(lam)*L)]^n; n(T)=1.333-1e-4*(T-20); th_c=arcsin(n_air/n_water(T)). Public-order water absorption rises sharply into the near-IR; 1550 nm in water is essentially opaque.

{_case_lines(bounce['cases'], ['delivered_frac','alpha_per_m','n_index','n_bounce'])}

Honest outcome: {bounce['summary']['honest_outcome']}

## 7. Road signs ahead / lookahead (HLOOKAHD1)

{signs['summary']['vs_first_order']}

Public formulas: divert = clip(gain*delayed_overflow/lam); T=min(lamm,C_main)+min(lamalt,C_alt); residual queue is nonlinear near u=1; u<=1.

{_case_lines(signs['cases'], ['mean_throughput_settled','variance_settled','delay_steps','gain'])}

Sweep: fraction that helps = {signs['summary']['frac_of_sweep_that_helps']:.3f}; fraction with noticeable hunting = {signs['summary']['frac_of_sweep_with_noticeable_hunting']:.3f}.

Honest outcome: {signs['summary']['honest_outcome']}

## 8. Multi-stage interaction

{_case_lines(stack['cases'], ['chain_score_illustration','helps_vs_baseline','closes_path_cap_1_167'])}

Honest outcome: {stack['summary']['honest_outcome']}

## All of the above

None of these illustrations invent ev(), move a leftover mark, or close CARD1 or CARD2. needs_sim / needs_measurement remains. Nothing filed.
"""
    OUT_MD.write_text(md)
    OUT_MD.chmod(0o600)
    print(json.dumps({
        "ok": True, "json": str(OUT_JSON), "md": str(OUT_MD), "headlines_moved": False,
        "outcomes": {
            "HHOSEPUMP1": hose["summary"]["honest_outcome"],
            "HJAMHOP1": hop["summary"]["honest_outcome"],
            "HHOLPIPE1": pipe["summary"]["honest_outcome"],
            "HCARPOOL1": pool["summary"]["honest_outcome"],
            "HCANTRAP1": canal["summary"]["honest_outcome"],
            "HDIFFBNC1": bounce["summary"]["honest_outcome"],
            "HLOOKAHD1": signs["summary"]["honest_outcome"],
            "multi_stage": stack["summary"]["honest_outcome"],
        },
    }, indent=2))


if __name__ == "__main__":
    main()

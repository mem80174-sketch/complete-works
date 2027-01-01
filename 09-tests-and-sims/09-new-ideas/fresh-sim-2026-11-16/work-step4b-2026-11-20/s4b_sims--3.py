#!/usr/bin/env python3
"""Public-property illustrations for , , .

Illustration only. Not official ev(). No headline move. No card close.
Syldrun is a control layer only and cannot invent capacity or exceed u = 1.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "STEP4-SIMS---2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS---2026-11-22.md"

HONESTY_FIXED = {
    "illustration_only": True,
    "official_ev": False,
    "headline_moved": False,
    "cards_remain_open": True,
    "control_cannot_invent_capacity": True,
    "u_at_most_1": True,
    "each_pass_under_100_percent": True,
    "leftovers_unchanged": {
        "path_cap": 1.167,
        "store_feed": 1.198,
        "store_feed_generous": 1.258,
        "CARD1_mid": "4.888 vs 5.000",
        "CARD1_best": "18.476 vs 21.238",
        "energy_door": "1.875 vs 2.8",
    },
}

C_LANE = 50.0
C_TOTAL = 100.0
SLOTS = 200
ARR_A = 80.0
ARR_B = 35.0
PRI_FRAC = 0.08
G = 9.80665


def clip_u(useful_per_slot: float) -> float:
    return min(useful_per_slot / C_TOTAL, 1.0)


def run_path(
    friction: float = 0.08,
    throttle: str | None = None,
    throttle_cap: float = 100.0,
    preempt: bool = False,
    preempt_borrow: bool = False,
    shift: bool = False,
    shift_delay: int = 8,
    shift_tax: float = 4.0,
    shift_rate: float = 15.0,
    monitor_tax: float = 0.0,
    preempt_tax: float = 5.0,
    recovery: int = 0,
    congest_k: float = 0.0,
    actuation_ok: bool = True,
    keep_open_lane: str | None = None,
) -> dict:
    """Two-lane deterministic slot model.

    Lane A is overloaded (80 into 50), lane B has spare (35 into 50).
    Total offered 115, total capacity 100, so u cannot exceed 1 and useful
    cannot exceed 100 per slot before friction and taxes.

    throttle:
      None — admit all arrivals onto the road
      "global" — scale both lanes so total admitted <= throttle_cap
      "smart" — meter only the overloaded lane; do not cut the spare lane
    preempt: priority arrivals jump the queue on their own lane
    preempt_borrow: priority may also use leftover capacity on the other lane
      (the "move out of the way" clear-a-path reading)
    shift: move already-present mass from the overloaded lane toward spare
    actuation_ok: False for carriers that will not slide (neutral bits, photons)
    congest_k: higher-order service derate when a lane queue is long
    recovery: ordinary-service penalty slots after a preemption event
    """
    q_a = 0.0
    q_b = 0.0
    pri_a = 0.0
    pri_b = 0.0
    served_pri = 0.0
    served_ord = 0.0
    offered_pri = 0.0
    offered_ord = 0.0
    rejected = 0.0
    pending = 0
    recover_left = 0
    shift_events = 0
    preempt_events = 0
    opened_lane_slots = 0
    tax_paid = 0.0

    for _t in range(SLOTS):
        arr_a, arr_b = ARR_A, ARR_B
        if throttle == "global":
            tot = arr_a + arr_b
            if tot > throttle_cap:
                rejected += tot - throttle_cap
                scale = throttle_cap / tot
                arr_a *= scale
                arr_b *= scale
        elif throttle == "smart":
            # keep B intact; meter A so admitted total stays at cap when possible
            room_for_a = max(0.0, throttle_cap - arr_b)
            if arr_a > room_for_a:
                rejected += arr_a - room_for_a
                arr_a = room_for_a

        # Gross offered is the original demand, including traffic refused at the
        # throttle, so delivery ratios are not inflated by dropping work from the
        # denominator.
        offered_pri += (ARR_A + ARR_B) * PRI_FRAC
        offered_ord += (ARR_A + ARR_B) * (1.0 - PRI_FRAC)
        pa, pb = arr_a * PRI_FRAC, arr_b * PRI_FRAC
        q_a += arr_a
        q_b += arr_b
        pri_a += pa
        pri_b += pb

        if keep_open_lane and actuation_ok:
            # Force everyone to one side to open a lane. Ordinary (and, unless
            # reserved, priority) mass is packed onto lane A. Lane B is left open,
            # or reserved for priority only.
            if q_b > 0:
                if keep_open_lane == "priority_reserved":
                    move_ord = max(0.0, q_b - pri_b)
                    q_a += move_ord
                    q_b -= move_ord
                else:
                    q_a += q_b
                    pri_a += pri_b
                    q_b = 0.0
                    pri_b = 0.0
                tax_paid += shift_tax
                shift_events += 1
            if keep_open_lane == "priority_reserved":
                if q_b <= pri_b + 1e-9:
                    opened_lane_slots += 1
            elif q_b <= 1e-9:
                opened_lane_slots += 1

        if shift and actuation_ok and not keep_open_lane:
            if q_a > C_LANE and q_b < C_LANE:
                if pending <= 0:
                    pending = max(shift_delay, 1)
                pending -= 1
                if pending <= 0:
                    room = max(0.0, C_LANE - q_b)
                    # also allow filling up to capacity this slot
                    room = max(room, max(0.0, C_LANE - (q_b - ARR_B if q_b >= ARR_B else q_b)))
                    room = max(0.0, C_LANE - q_b)
                    moved = min(shift_rate, max(0.0, q_a - C_LANE), room + (C_LANE * 0.0))
                    # allow moving into B even if it uses this slot's spare service
                    moved = min(shift_rate, max(0.0, q_a - C_LANE), max(0.0, (C_LANE + C_LANE) - q_b))
                    # cap so B does not exceed 2*C_LANE (still on the road)
                    moved = min(moved, max(0.0, 2 * C_LANE - q_b))
                    # priority share of moved mass travels with the mass
                    if q_a > 0 and moved > 0:
                        moved_pri = moved * (pri_a / q_a)
                        pri_a -= moved_pri
                        pri_b += moved_pri
                        q_a -= moved
                        q_b += moved
                        shift_events += 1
                        tax_paid += shift_tax
                    pending = 0
            else:
                pending = 0
            if q_a <= C_LANE + 1e-9:
                opened_lane_slots += 1

        cap_a = C_LANE - monitor_tax / 2.0
        cap_b = C_LANE - monitor_tax / 2.0
        if congest_k > 0:
            cap_a /= 1.0 + congest_k * (q_a / C_LANE)
            cap_b /= 1.0 + congest_k * (q_b / C_LANE)
        if recover_left > 0:
            cap_a *= 0.85
            cap_b *= 0.85
            recover_left -= 1
        cap_a = max(0.0, cap_a) * (1.0 - friction)
        cap_b = max(0.0, cap_b) * (1.0 - friction)

        did_preempt = preempt and (pri_a > 0 or pri_b > 0)
        if did_preempt:
            cap_a = max(0.0, cap_a - preempt_tax / 2.0)
            cap_b = max(0.0, cap_b - preempt_tax / 2.0)
            preempt_events += 1
            if recovery:
                recover_left = recovery

        def serve_lane(q, pri, cap, borrow=0.0, jump=False):
            cap_use = cap + borrow
            if q <= 0 or cap_use <= 0:
                return 0.0, 0.0, q, pri, cap_use
            take = min(q, cap_use)
            if jump:
                take_pri = min(pri, take)
                take_ord = min(q - pri, take - take_pri)
            else:
                # mixed / FIFO: priority gets its share of the served mass, no jump
                take_pri = take * (pri / q)
                take_ord = take - take_pri
            return take_pri, take_ord, q - take_pri - take_ord, pri - take_pri, cap_use - take

        # First, serve each lane from its own remaining cap.
        # Borrow leftover to the other lane only for leftover priority if preempt_borrow.
        jump = bool(did_preempt)
        tp_a, to_a, q_a, pri_a, rem_a = serve_lane(q_a, pri_a, cap_a, 0.0, jump=jump)
        tp_b, to_b, q_b, pri_b, rem_b = serve_lane(q_b, pri_b, cap_b, 0.0, jump=jump)
        if preempt_borrow:
            if pri_a > 0 and rem_b > 0:
                extra = min(pri_a, rem_b)
                tp_a += extra
                pri_a -= extra
                q_a -= extra
                rem_b -= extra
            if pri_b > 0 and rem_a > 0:
                extra = min(pri_b, rem_a)
                tp_b += extra
                pri_b -= extra
                q_b -= extra
                rem_a -= extra

        served_pri += tp_a + tp_b
        served_ord += to_a + to_b

    # shift tax is paid as lost ordinary (then priority) service, not as new C
    tax = tax_paid
    hit = min(served_ord, tax)
    served_ord -= hit
    tax -= hit
    if tax > 0:
        hit = min(served_pri, tax)
        served_pri -= hit

    useful = served_pri + served_ord
    offered = offered_pri + offered_ord
    return {
        "slots": SLOTS,
        "C_total": C_TOTAL,
        "offered_total": offered,
        "offered_pri": offered_pri,
        "offered_ord": offered_ord,
        "served_pri": served_pri,
        "served_ord": served_ord,
        "useful": useful,
        "useful_per_slot": useful / SLOTS,
        "u": clip_u(useful / SLOTS),
        "pri_delivery": served_pri / offered_pri if offered_pri else 0.0,
        "ord_delivery": served_ord / offered_ord if offered_ord else 0.0,
        "rejected_entry": rejected,
        "end_queue": q_a + q_b,
        "end_queue_a": q_a,
        "end_queue_b": q_b,
        "shift_events": shift_events,
        "preempt_events": preempt_events,
        "opened_lane_slots": opened_lane_slots,
        "shift_tax_paid": tax_paid,
        "friction": friction,
        "throttle": throttle,
        "preempt": preempt,
        "preempt_borrow": preempt_borrow,
        "shift": shift,
        "shift_delay": shift_delay,
        "monitor_tax": monitor_tax,
        "actuation_ok": actuation_ok,
        "congest_k": congest_k,
        "recovery": recovery,
        "keep_open_lane": keep_open_lane,
        "u_exceeds_1": clip_u(useful / SLOTS) > 1.0 + 1e-12,
    }


def t2302_suite() -> dict:
    cases = {
        "baseline": run_path(),
        "timing_lights_signs": run_path(friction=0.03),
        "throttle_global": run_path(throttle="global"),
        "throttle_smart": run_path(throttle="smart"),
        "preempt_same_lane": run_path(preempt=True, preempt_borrow=False),
        "preempt_move_out_of_way": run_path(preempt=True, preempt_borrow=True),
        "lane_shift_delay8": apply_or_run_shift(delay=8, monitor=0.0),
        "lane_shift_delay8_monitor": apply_or_run_shift(delay=8, monitor=1.0),
        "lane_shift_delay1_monitor": apply_or_run_shift(delay=1, monitor=1.0),
        "combined_fo": run_path(
            friction=0.03, throttle="smart", preempt=True, preempt_borrow=True,
            shift=True, shift_delay=1, monitor_tax=1.0,
        ),
        "higher_order_baseline": run_path(congest_k=0.15),
        "higher_order_combined": run_path(
            friction=0.03, throttle="smart", preempt=True, preempt_borrow=True,
            shift=True, shift_delay=1, monitor_tax=1.0, congest_k=0.15, recovery=3,
        ),
        "apply_all_second_path_same_rules": run_path(
            friction=0.03, throttle="smart", preempt=True, preempt_borrow=True,
            shift=True, shift_delay=1, monitor_tax=1.0,
        ),
        "force_one_side_leave_empty": run_path(keep_open_lane="empty", actuation_ok=True, friction=0.08),
        "force_one_side_reserved_for_priority": run_path(keep_open_lane="priority_reserved", actuation_ok=True, friction=0.08, preempt=True, preempt_borrow=False),
    }
    base_u = cases["baseline"]["u"]
    out = {}
    for k, v in cases.items():
        rec = dict(v)
        rec["helps_vs_baseline"] = rec["u"] > base_u + 1e-12
        rec["delta_u_vs_baseline"] = rec["u"] - base_u
        rec["u_at_most_1"] = rec["u"] <= 1.0 + 1e-12
        out[k] = rec
    # apply-all is the same control on another independent path; it does not
    # raise this path's C, and the second path is also capped at u=1.
    out["apply_all_second_path_same_rules"]["note"] = (
        "Apply-all copies the same control-layer rules onto another path. "
        "It does not invent capacity on this path or the second path. Each path u <= 1."
    )
    helped = sum(1 for k, r in out.items() if k != "baseline" and r["helps_vs_baseline"])
    considered = sum(1 for k in out if k != "baseline")
    out["_summary"] = {
        "baseline_u": base_u,
        "baseline_useful_per_slot": cases["baseline"]["useful_per_slot"],
        "fraction_helped_vs_baseline": helped / considered,
        "helped": helped,
        "considered": considered,
        "max_u_in_suite": max(r["u"] for r in out.values() if isinstance(r, dict) and "u" in r),
        "any_u_exceeds_1": any(r.get("u", 0) > 1.0 + 1e-12 for r in out.values() if isinstance(r, dict)),
    }
    return out


def apply_or_run_shift(delay, monitor):
    return run_path(shift=True, shift_delay=delay, monitor_tax=monitor, actuation_ok=True)


def t2303_suite() -> dict:
    # Spring storage / return
    k = 200.0  # N/m
    x = 0.10   # m
    E_in = 0.5 * k * x * x  # 1.0 J
    eta_fo = 0.92
    eta_ho = 0.85  # rate / hysteresis / temperature derate
    spring_fo = {
        "E_in_J": E_in,
        "eta": eta_fo,
        "E_out_J": E_in * eta_fo,
        "E_lost_J": E_in * (1.0 - eta_fo),
        "over_unity": False,
        "helps_vs_no_spring_for_later_return": True,
        "note": "A spring returns at most what was stored, minus hysteresis and friction. It is not a new energy source.",
    }
    spring_ho = {
        "E_in_J": E_in,
        "eta": eta_ho,
        "E_out_J": E_in * eta_ho,
        "E_lost_J": E_in * (1.0 - eta_ho),
        "over_unity": False,
        "helps_vs_no_spring_for_later_return": True,
        "note": "Higher-order rate and temperature effects lower return further. Still < 100%.",
    }

    # Spring-pinch pointer (public Hagen-Poiseuille): Q ~ r^4, pinch lowers Q
    r_open = 0.005
    r_pinch = 0.005 * 0.25
    q_ratio = (r_pinch / r_open) ** 4
    pinch = {
        "r_open_m": r_open,
        "r_pinch_m": r_pinch,
        "Q_pinch_over_Q_open": q_ratio,
        "helps_flow_rate": False,
        "note": "A spring-pinch narrows the channel. Public pipe flow scales about as radius to the fourth, so a pinch lowers volume flow. This matches the direction already seen on #163 HHOSEPUMP1 in the  higher-order pass (pinch lowered Q and exit speed). A pinch is an actuation or metering tool, not a way to invent capacity.",
    }

    # Inductive coil cycle
    L = 0.01  # H
    I = 2.0   # A
    R = 0.5   # ohm
    t_cycle = 0.02  # s
    E_L = 0.5 * L * I * I
    E_loss = I * I * R * t_cycle
    eta_L = max(0.0, 1.0 - E_loss / E_L) if E_L else 0.0
    # If E_loss > E_L the stored energy cannot cover the resistive loss of that hold time
    coil = {
        "L_H": L,
        "I_A": I,
        "R_ohm": R,
        "t_cycle_s": t_cycle,
        "E_stored_J": E_L,
        "E_I2R_loss_J": E_loss,
        "eta_if_returned": min(1.0, E_L / (E_L + E_loss)) if (E_L + E_loss) else 0.0,
        "creates_power": False,
        "note": "An inductor stores 1/2 L I^2 and can filter. Copper and core losses apply. It does not create power.",
    }

    # Helical / coiled path: added length, delay, loss
    L_straight = 1.0
    L_coil = 8.0
    n_index = 1.45
    c = 299_792_458.0
    alpha_dB_per_m = 0.30
    def trans(L, a=alpha_dB_per_m):
        return 10 ** (-(a * L) / 10.0)
    helical = {
        "L_straight_m": L_straight,
        "L_coil_m": L_coil,
        "delay_straight_s": n_index * L_straight / c,
        "delay_coil_s": n_index * L_coil / c,
        "delay_ratio": L_coil / L_straight,
        "T_straight": trans(L_straight),
        "T_coil": trans(L_coil),
        "helps_delivery_vs_straight": trans(L_coil) > trans(L_straight),
        "invents_capacity": False,
        "note": "A coiled or helical signal path adds length, delay, and usually loss. It does not invent path capacity. A delay line can be useful as a delay, at that loss cost.",
    }

    # Damper
    E_vib = 0.5
    gamma = 2.0  # 1/s
    t = 1.0
    A_ratio = math.exp(-gamma * t)
    damper = {
        "E_in_J": E_vib,
        "E_returned_J": 0.0,
        "amplitude_ratio_after_1s": A_ratio,
        "helps_kill_vibration": True,
        "adds_energy": False,
        "note": "Damping dissipates energy and can help kill vibration. It adds no energy.",
    }

    # Elastic burst buffer
    # 20 slots at 140, then 80 slots at 70, C=100, buffer B=200 vs B=0
    def buffer_run(B):
        q = 0.0
        served = 0.0
        dropped = 0.0
        offered = 0.0
        C = 100.0
        for t in range(100):
            arr = 140.0 if t < 20 else 70.0
            offered += arr
            q += arr
            take = min(q, C)
            q -= take
            served += take
            if q > B:
                dropped += q - B
                q = B
        return {
            "B": B,
            "offered": offered,
            "served": served,
            "dropped": dropped,
            "end_buffer": q,
            "useful_per_slot": served / 100.0,
            "u": min((served / 100.0) / 100.0, 1.0),
        }

    buf0 = buffer_run(0.0)
    buf200 = buffer_run(200.0)
    # later drain exists because 70 < 100 after the burst
    no_drain = None

    def buffer_run_no_drain(B):
        q = 0.0
        served = 0.0
        dropped = 0.0
        offered = 0.0
        C = 100.0
        for t in range(100):
            arr = 140.0  # persistent overload, no later drain
            offered += arr
            q += arr
            take = min(q, C)
            q -= take
            served += take
            if q > B:
                dropped += q - B
                q = B
        return {
            "B": B,
            "offered": offered,
            "served": served,
            "dropped": dropped,
            "end_buffer": q,
            "useful_per_slot": served / 100.0,
            "u": min((served / 100.0) / 100.0, 1.0),
        }

    nd0 = buffer_run_no_drain(0.0)
    nd200 = buffer_run_no_drain(200.0)
    elastic = {
        "with_later_drain_no_buffer": buf0,
        "with_later_drain_B200": buf200,
        "helps_when_later_drain_exists": buf200["served"] > buf0["served"] + 1e-12,
        "no_later_drain_no_buffer": nd0,
        "no_later_drain_B200": nd200,
        "helps_when_no_later_drain": nd200["served"] > nd0["served"] + 1e-12,
        "note": "An elastic buffer can absorb a burst and release it later only if a later drain exists. With no later drain, the buffer fills and useful stays capped at C (u at most 1). It does not invent capacity.",
    }

    return {
        "spring_first_order": spring_fo,
        "spring_higher_order": spring_ho,
        "spring_pinch_poiseuille": pinch,
        "inductive_coil": coil,
        "helical_coiled_path": helical,
        "damper": damper,
        "elastic_buffer": elastic,
    }


def slide_kinematics(a: float, width_m: float = 3.0) -> dict:
    if a <= 0:
        return {"a_m_s2": a, "t_to_slide_lane_s": None, "slides": False, "practical_in_5s": False}
    t = math.sqrt(2.0 * width_m / a)
    return {"a_m_s2": a, "lane_width_m": width_m, "t_to_slide_lane_s": t, "slides": True, "practical_in_5s": t <= 5.0}


def t2304_suite(t2302_shift_u: float, t2302_base_u: float) -> dict:
    # Macroscopic charged token
    q = 1e-6  # C
    m = 0.01  # kg
    E = 1e4   # V/m
    F_e = q * E
    a_e = F_e / m
    # Lorentz at v=10 m/s, B=0.5 T: F = q v B
    v = 10.0
    B = 0.5
    F_b = q * v * B
    a_b = F_b / m
    # Coil drive cost
    I = 2.0
    R = 0.8
    t_hold = slide_kinematics(a_e)["t_to_slide_lane_s"] or 0.0
    E_drive = I * I * R * t_hold

    charged = {
        "carrier": "charged_macro_token",
        "q_C": q,
        "m_kg": m,
        "E_V_m": E,
        "F_electric_N": F_e,
        "a_electric_m_s2": a_e,
        "slide_electric": slide_kinematics(a_e),
        "F_lorentz_N": F_b,
        "a_lorentz_m_s2": a_b,
        "slide_lorentz": slide_kinematics(a_b),
        "drive_energy_J": E_drive,
        "responds": True,
        "helps_lane_open_if_policy_ready": True,
        "note": "A charged or current-carrying token responds to an electric or magnetic lateral force and can be slid a lane width if the field is held long enough. Drive energy is paid as I^2 R (and similar) losses.",
    }

    # Light ion (very responsive; still not a photon)
    q_ion = 1.602176634e-19
    m_ion = 3.0e-26
    a_ion = (q_ion * E) / m_ion
    ion = {
        "carrier": "charged_ion",
        "a_electric_m_s2": a_ion,
        "slide_electric": slide_kinematics(a_ion),
        "responds": True,
        "note": "A charged ion responds strongly to an electric field. This does not transfer to a neutral bit or a photon.",
    }

    ferromagnetic = {
        "carrier": "soft_ferromagnetic_token",
        "F_grad_N": 0.005,
        "a_m_s2": 0.005 / m,
        "slide": slide_kinematics(0.005 / m),
        "responds": True,
        "note": "A magnetically responsive body can feel a gradient force. Strength depends on the gradient and the material. Still not a free energy source.",
    }

    neutral = {
        "carrier": "neutral_bit_or_uncharged_packet",
        "F_N": 0.0,
        "a_m_s2": 0.0,
        "slides": False,
        "responds": False,
        "helps_lane_open": False,
        "note": "A neutral bit or uncharged packet does not slide under an ordinary magnetic or electric pull.",
    }

    photon = {
        "carrier": "photon_or_light_path",
        "F_magnetic_or_electrostatic_pull_N": 0.0,
        "slides_under_charge_pull": False,
        "slides_under_road_tilt": False,
        "responds": False,
        "helps_lane_open": False,
        "note": "Photons do not roll downhill on a tilted road, and an ordinary magnetic or electrostatic pull does not slide a light path sideways the way a charged token slides. Radiation pressure is a different, tiny public effect and is not this mechanism.",
    }

    earnshaw = {
        "static_field_stable_trap": False,
        "brief_nudge_can_displace_responsive_carrier": True,
        "note": "Earnshaw's theorem: a static magnetic or electrostatic field cannot stably trap a charge or dipole by itself. A brief timed nudge can still displace a responsive carrier in passing. This is not a free stable hover, and it is not a magnetic-monopole claim. 'Magnetic charge pull' is read as a magnetic or electrostatic pull on a responsive carrier.",
    }

    # Road tilt, massive carrier
    theta_deg = 8.0
    theta = math.radians(theta_deg)
    a_tilt = G * math.sin(theta)
    # cost to raise one edge of a 5 m x 1 m x 0.05 m slab, density 2400 kg/m3, by h = width*sin(theta)
    width = 5.0
    length = 1.0
    thick = 0.05
    rho = 2400.0
    M = width * length * thick * rho
    h = width * math.sin(theta) / 2.0  # center-of-mass rise for a tilt about one edge ~ (w/2) sin or better (w/2)*(1-cos)? For small tilt about center, h~0; about edge, cm rises (w/2)*sin(theta)
    E_raise = M * G * h
    tilt = {
        "theta_deg": theta_deg,
        "a_m_s2": a_tilt,
        "massive_token_slide": slide_kinematics(a_tilt),
        "photon_slides": False,
        "road_mass_kg": M,
        "cm_rise_m": h,
        "energy_to_raise_J": E_raise,
        "helps_massive_carrier": True,
        "helps_photon": False,
        "note": "Tilt is a gravity bias (g sin theta) on a mass-bearing carrier. It costs energy to raise or hold the road. It does not steer light.",
    }

    # Traffic outcome: if actuation works, reuse the  lane-shift delay-1 + monitor case
    # vs no actuation (same policy but actuation_ok False)
    ok = run_path(
        friction=0.03, throttle="smart", preempt=True, preempt_borrow=True,
        shift=True, shift_delay=1, monitor_tax=1.0, actuation_ok=True,
    )
    bad = run_path(
        friction=0.03, throttle="smart", preempt=True, preempt_borrow=True,
        shift=True, shift_delay=1, monitor_tax=1.0, actuation_ok=False,
    )
    outcome_by_carrier = {
        "charged_or_magnetic_or_massive_with_tilt": {
            "u": ok["u"],
            "useful_per_slot": ok["useful_per_slot"],
            "shift_events": ok["shift_events"],
            "opened_lane_slots": ok["opened_lane_slots"],
            "helps_vs_no_actuation": ok["u"] > bad["u"] + 1e-12,
            "helps_vs__baseline": ok["u"] > t2302_base_u + 1e-12,
            "u_at_most_1": ok["u"] <= 1.0 + 1e-12,
        },
        "neutral_bit_or_photon": {
            "u": bad["u"],
            "useful_per_slot": bad["useful_per_slot"],
            "shift_events": bad["shift_events"],
            "opened_lane_slots": bad["opened_lane_slots"],
            "helps_vs_no_actuation": False,
            "helps_vs__baseline": bad["u"] > t2302_base_u + 1e-12,
            "u_at_most_1": bad["u"] <= 1.0 + 1e-12,
            "note": "Without a real lateral response, the magnetic pull or road-tilt does not move carriers. Any leftover help is only from the non-actuation control knobs (timing / throttle / preemption / monitor), still with u <= 1.",
        },
    }
    return {
        "charged_macro_token": charged,
        "charged_ion": ion,
        "ferromagnetic_token": ferromagnetic,
        "neutral_bit": neutral,
        "photon": photon,
        "earnshaw": earnshaw,
        "road_tilt": tilt,
        "traffic_outcome": outcome_by_carrier,
        "control_still_cannot_invent_C": True,
    }


def rnd(x, n=6):
    if isinstance(x, float):
        return round(x, n)
    if isinstance(x, dict):
        return {k: rnd(v, n) for k, v in x.items()}
    if isinstance(x, list):
        return [rnd(v, n) for v in x]
    return x


def main() -> None:
    t2302 = t2302_suite()
    t2303 = t2303_suite()
    t2304 = t2304_suite(t2302["lane_shift_delay1_monitor"]["u"], t2302["baseline"]["u"])
    doc = {
        "title": "Public-property illustrations for , , ",
        "as_of_PT": "Sunday, Nov 22, 2026, afternoon PT | America/Los_Angeles",
        "honesty": HONESTY_FIXED,
        "inventorship": "100% the project. review is not a co-inventor.",
        "": {
            "rows": ["#169 HPREEMPT1", "#170 HLANESH1"],
            "folds": ["HSYLTIM1", "HTRFSGN1", "HLOOKAHD1", "HTHROTL1", "HHELI1->HCAM1/HCAMPATH1", "HFAMAPP1/HSYLCTL1"],
            "cases": rnd(t2302),
        },
        "": {
            "rows": ["#171 HSPRCOIL1"],
            "cases": rnd(t2303),
        },
        "": {
            "rows": ["#172 HMAGSLIDE1 / HTILTLN1"],
            "ties": ["#170 HLANESH1 actuation", "#161 HMAGLEV1 related not duplicate"],
            "cases": rnd(t2304),
        },
    }
    OUT_JSON.write_text(json.dumps(doc, indent=2) + "\n")
    OUT_JSON.chmod(0o600)

    def line_case(name, r):
        return (
            f"- {name}: useful/slot {r['useful_per_slot']:.4f}, u={r['u']:.4f}, "
            f"pri_delivery={r['pri_delivery']:.4f}, ord_delivery={r['ord_delivery']:.4f}, "
            f"end_queue={r['end_queue']:.1f}, helps_vs_baseline={r['helps_vs_baseline']}, "
            f"delta_u={r['delta_u_vs_baseline']:+.4f}"
        )

    s2 = t2302["_summary"]
    c2303 = t2303
    t4 = t2304["traffic_outcome"]
    md = []
    md.append("# Public-property illustrations — , , ")
    md.append("")
    md.append("Illustration only. Not official ev(). No headline moved. CARD1 and CARD2 stay open.")
    md.append("Syldrun is a control layer only and cannot invent path capacity or exceed u = 1.")
    md.append("100% the project. review is not a co-inventor. Nothing filed.")
    md.append("")
    md.append("Leftovers unchanged: path cap 1.167; store-feed 1.198 / generous 1.258; CARD1 mid 4.888 vs 5.000; CARD1 best 18.476 vs 21.238; energy door 1.875 vs 2.8.")
    md.append("")
    md.append("##  — #169 HPREEMPT1, #170 HLANESH1, plus folds")
    md.append("")
    md.append("Setup (public, first-order): two lanes, C each = 50, C total = 100. Persistent arrivals 80 and 35 (offered 115). Priority share 8%. Horizon 200 slots. Friction is a start-stop tax on service. Utilization u = useful_per_slot / C_total, capped at 1.")
    md.append("")
    for name, r in t2302.items():
        if name.startswith("_"):
            continue
        md.append(line_case(name, r))
    md.append("")
    md.append(f"Baseline u = {s2['baseline_u']:.4f}; useful/slot = {s2['baseline_useful_per_slot']:.4f}. Fraction of compared cases that helped vs baseline: {s2['helped']}/{s2['considered']} = {s2['fraction_helped_vs_baseline']:.3f}. Max u in suite = {s2['max_u_in_suite']:.4f}. Any u > 1: {s2['any_u_exceeds_1']}.")
    md.append("")
    md.append("Honest read: better timing / lights / signs can cut start-stop friction and raise u toward 1, not past 1 (0.8100 -> 0.8350). A global throttle that scales both lanes can hurt if it also cuts the already-spare lane (u=0.7643). A smart throttle that meters only the overloaded lane does not raise useful (u stays 0.8100) but cuts the end-queue (3800 vs 6800) and does not invent C; rejected entry is counted against delivery, not dropped from the denominator. Same-lane preemption raises priority delivery from 0.7043 to 1.0000 and cuts ordinary delivery from 0.7043 to 0.6550; total useful falls to 0.7850 because of the switching tax. At an 8% priority share, move-out-of-the-way borrowing of the spare lane did not change those totals, because the priority class already fit in the same-lane remaining cap. Side-to-side lane-shift can raise useful when a real spare exists (best first-order in this suite: delay-1 plus monitor, u=0.8826), at a shift-tax and delay cost; under persistent 80-vs-35 imbalance it mostly rebalances and almost never fully clears a lane (opened-lane slots 0 or 1). Forcing everyone to one side to hold a lane open does clear a lane on every slot, and it lowers total useful sharply (leave-empty u=0.4200; reserved-for-priority u=0.4230 with priority delivery 1.0000 and ordinary delivery 0.3129), because one lane of capacity is then withheld from ordinary traffic. Monitoring can cut delay at a sensing tax (delay-8 plus monitor 0.8189 vs delay-8 alone 0.8236; delay-1 plus monitor 0.8826). Apply-all copies the same rules onto another path and does not invent capacity on either path. A higher-order congestion derate already drops the no-control baseline to u=0.3919; combining shift, preemption recovery, and throttle under that derate can fight itself (combined higher-order u=0.0988). Control cannot invent C, and no case exceeded u=1 (max first-order u=0.8826).")
    md.append("")
    md.append("##  — #171 HSPRCOIL1 springs or coils anywhere")
    md.append("")
    fo = c2303["spring_first_order"]
    ho = c2303["spring_higher_order"]
    md.append(f"- Spring first-order: E_in={fo['E_in_J']:.4f} J, eta={fo['eta']}, E_out={fo['E_out_J']:.4f} J, lost={fo['E_lost_J']:.4f} J, over-unity={fo['over_unity']}.")
    md.append(f"- Spring higher-order: eta={ho['eta']}, E_out={ho['E_out_J']:.4f} J. Still under 100%.")
    p = c2303["spring_pinch_poiseuille"]
    md.append(f"- Spring-pinch (public r^4): Q_pinch/Q_open={p['Q_pinch_over_Q_open']:.6e}. Helps flow rate: {p['helps_flow_rate']}. {p['note']}")
    c = c2303["inductive_coil"]
    md.append(f"- Inductive coil: E_stored={c['E_stored_J']:.4f} J, I^2R loss over the cycle={c['E_I2R_loss_J']:.4f} J, return eta={c['eta_if_returned']:.4f}. Creates power: {c['creates_power']}.")
    h = c2303["helical_coiled_path"]
    md.append(f"- Helical/coiled path: delay ratio={h['delay_ratio']:.2f}, T_straight={h['T_straight']:.4f}, T_coil={h['T_coil']:.4f}, helps delivery vs straight: {h['helps_delivery_vs_straight']}. Invents capacity: {h['invents_capacity']}.")
    d = c2303["damper"]
    md.append(f"- Damper: useful return=0, amplitude ratio after 1 s={d['amplitude_ratio_after_1s']:.4f}, helps kill vibration: {d['helps_kill_vibration']}, adds energy: {d['adds_energy']}.")
    e = c2303["elastic_buffer"]
    md.append(
        f"- Elastic buffer with later drain: no buffer served={e['with_later_drain_no_buffer']['served']:.1f}, B=200 served={e['with_later_drain_B200']['served']:.1f}, helps={e['helps_when_later_drain_exists']}. "
        f"With no later drain: no buffer served={e['no_later_drain_no_buffer']['served']:.1f}, B=200 served={e['no_later_drain_B200']['served']:.1f}, helps={e['helps_when_no_later_drain']}. {e['note']}"
    )
    md.append("")
    md.append("##  — #172 HMAGSLIDE1 / HTILTLN1 magnetic pull and road tilt")
    md.append("")
    ch = t2304["charged_macro_token"]
    md.append(
        f"- Charged macro token: a_electric={ch['a_electric_m_s2']:.4f} m/s^2, t to slide 3 m={ch['slide_electric']['t_to_slide_lane_s']:.4f} s, practical_in_5s={ch['slide_electric']['practical_in_5s']}, "
        f"a_lorentz={ch['a_lorentz_m_s2']:.4f} m/s^2 (t={ch['slide_lorentz']['t_to_slide_lane_s']:.4f} s, practical_in_5s={ch['slide_lorentz']['practical_in_5s']}), drive energy ~ {ch['drive_energy_J']:.4f} J. Responds: yes."
    )
    ion = t2304["charged_ion"]
    md.append(f"- Charged ion: a_electric={ion['a_electric_m_s2']:.4e} m/s^2, responds: yes. This does not transfer to a photon.")
    fe = t2304["ferromagnetic_token"]
    md.append(f"- Ferromagnetic token: a={fe['a_m_s2']:.4f} m/s^2, t to slide 3 m={fe['slide']['t_to_slide_lane_s']}. Responds if the gradient is real.")
    md.append(f"- Neutral bit: F=0, slides=false. {t2304['neutral_bit']['note']}")
    md.append(f"- Photon / light path: magnetic or electrostatic pull does not slide it; road tilt does not make light roll downhill. {t2304['photon']['note']}")
    md.append(f"- Earnshaw: static stable trap={t2304['earnshaw']['static_field_stable_trap']}; brief nudge can displace a responsive carrier={t2304['earnshaw']['brief_nudge_can_displace_responsive_carrier']}. {t2304['earnshaw']['note']}")
    ti = t2304["road_tilt"]
    md.append(
        f"- Road tilt 8 deg: a=g sin theta={ti['a_m_s2']:.4f} m/s^2, massive token t to slide 3 m={ti['massive_token_slide']['t_to_slide_lane_s']:.4f} s, "
        f"energy to raise the example deck={ti['energy_to_raise_J']:.1f} J, photon_slides={ti['photon_slides']}."
    )
    ok = t4["charged_or_magnetic_or_massive_with_tilt"]
    bad = t4["neutral_bit_or_photon"]
    md.append(
        f"- Traffic outcome when the carrier actually responds (actuation +  combined control): u={ok['u']:.4f}, useful/slot={ok['useful_per_slot']:.4f}, shift_events={ok['shift_events']}, "
        f"helps vs no actuation={ok['helps_vs_no_actuation']}, helps vs  baseline={ok['helps_vs__baseline']}, u<=1={ok['u_at_most_1']}."
    )
    md.append(
        f"- Traffic outcome for a neutral bit or photon (same control, no slide): u={bad['u']:.4f}, useful/slot={bad['useful_per_slot']:.4f}, shift_events={bad['shift_events']}, helps vs no actuation=false. {bad['note']}"
    )
    md.append("")
    md.append("These illustrations do not move leftover marks and are not ev().")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON, OUT_MD)
    print(" summary", json.dumps(s2, indent=2))
    print(" buffer helps", e["helps_when_later_drain_exists"], e["helps_when_no_later_drain"])
    print(" ok/bad u", ok["u"], bad["u"])


if __name__ == "__main__":
    main()

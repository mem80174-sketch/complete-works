#!/usr/bin/env python3
"""Public-property illustrations for  and , included in the running full step4.

Illustration only. Not official ev(). No headline move. No card close.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "STEP4-SIMS---2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS---2026-11-22.md"

HONESTY = {
    "illustration_only": True,
    "official_ev": False,
    "headline_moved": False,
    "cards_remain_open": True,
    "u_at_most_1": True,
    "each_pass_under_100_percent": True,
    "recapture_at_most_unused_leftover": True,
    "leftovers_unchanged": {
        "path_cap": 1.167,
        "store_feed": "1.198 / generous 1.258",
        "CARD1_mid": "4.888 vs 5.000",
        "CARD1_best": "18.476 vs 21.238",
        "energy_door": "1.875 vs 2.8",
    },
}

SLOTS = 200


def clip_u(ups, cap):
    return min(ups / cap, 1.0) if cap > 0 else 0.0


def run(lam, cap, tax=0.0):
    q = 0.0
    served = 0.0
    use = max(0.0, cap * (1.0 - tax))
    for _ in range(SLOTS):
        q += lam
        take = min(q, use)
        q -= take
        served += take
    return {
        "useful_per_slot": served / SLOTS,
        "u_vs_modeled_cap": clip_u(served / SLOTS, use if use else cap),
        "u_vs_old_unit_door": clip_u(served / SLOTS, 1.0),
        "end_queue": q,
        "cap": cap,
        "tax": tax,
        "use": use,
    }


def t2312_suite():
    lam = 1.20  # store-feed style overload of a unit door
    base = run(lam, 1.0, 0.0)
    # four straight feeders, 0.40 each, 8% split tax; completely open side (aperture large)
    n, c_f, tax = 4, 0.40, 0.08
    cap_feeders = n * c_f * (1.0 - tax)  # 1.472
    open_side = run(lam, cap_feeders, 0.0)
    # giant door aperture only 1.10, feeders would allow 1.472: limited by aperture
    giant_narrow = run(lam, min(1.10, cap_feeders), 0.0)
    # painted / virtual open side: no real added resource
    painted = run(lam, 1.0, 0.0)
    # inner regulator caps at 1.00 (safe), no added C
    regul = run(lam, 1.0, 0.0)
    # tighter regulator cap 0.90
    regul_tight = run(lam, 0.90, 0.0)
    # fuse: trips for 20 of 200 slots when overload persists (protection)
    def fuse_run(lam, cap, trip_slots=20):
        q = 0.0
        served = 0.0
        tripped = 0
        for t in range(SLOTS):
            q += lam
            open_ = cap if t >= trip_slots or q <= cap * 1.05 else 0.0
            if open_ == 0.0:
                tripped += 1
                # after trip, stay out for this illustration's remaining trip window
            take = min(q, open_)
            q -= take
            served += take
        return {
            "useful_per_slot": served / SLOTS,
            "u": clip_u(served / SLOTS, cap),
            "end_queue": q,
            "tripped_slots": tripped,
        }
    # simpler honest fuse: for last 20 slots of a persistent overload, fuse is open (0 service)
    def fuse_end(lam, cap, out=20):
        q = 0.0
        served = 0.0
        for t in range(SLOTS):
            q += lam
            use = 0.0 if t >= (SLOTS - out) else cap
            take = min(q, use)
            q -= take
            served += take
        return {"useful_per_slot": served / SLOTS, "u": clip_u(served / SLOTS, cap), "end_queue": q, "open_slots": out}

    fuse = fuse_end(lam, 1.0, 20)
    # open side + regulator at the new cap (metered to 1.20 would pass all; meter to 1.0 wastes added width)
    open_then_reg_1 = run(lam, min(cap_feeders, 1.0), 0.0)
    open_then_reg_allow = run(lam, cap_feeders, 0.0)
    return {
        "lambda": lam,
        "baseline_single_door": base,
        "open_side_four_straight_feeders": open_side,
        "giant_door_aperture_limited_1_10": giant_narrow,
        "painted_or_virtual_open_side": painted,
        "regulator_at_old_cap": regul,
        "regulator_tight_0_90": regul_tight,
        "fuse_trips_last_20_slots": fuse,
        "open_side_then_regulator_holds_old_cap": open_then_reg_1,
        "open_side_regulator_allows_real_added": open_then_reg_allow,
        "helps_vs_baseline": {
            "open_side_four_feeders": open_side["useful_per_slot"] > base["useful_per_slot"] + 1e-12,
            "aperture_limited_giant": giant_narrow["useful_per_slot"] > base["useful_per_slot"] + 1e-12,
            "painted_only": painted["useful_per_slot"] > base["useful_per_slot"] + 1e-12,
            "regulator_at_old_cap": regul["useful_per_slot"] > base["useful_per_slot"] + 1e-12,
            "regulator_tight": regul_tight["useful_per_slot"] > base["useful_per_slot"] + 1e-12,
            "fuse_trip": fuse["useful_per_slot"] > base["useful_per_slot"] + 1e-12,
        },
        "note": "A giant or completely open side with many straight parallel feeders raises throughput only by real added aperture or real added feeder capacity, up to the narrower of those two, minus split tax. No free capacity. u at most 1 on the then-real cap. A regulator or fuse box is flow control and protection, not a throughput multiplier; a tight cap or a trip can lower useful delivered.",
    }


def t2313_suite():
    # Converter on an unused leftover L
    L = 0.20
    eta_fo, eta_ho = 0.25, 0.15
    rec_fo = min(eta_fo * L, L)
    rec_ho = min(eta_ho * L, L)
    # illegal over-unity attempt would be eta>1; we forbid it
    conv = {
        "unused_leftover": L,
        "eta_first_order": eta_fo,
        "recapture_first_order": rec_fo,
        "eta_higher_order": eta_ho,
        "recapture_higher_order": rec_ho,
        "recapture_exceeds_leftover": rec_fo > L or rec_ho > L,
        "over_unity": False,
        "each_pass_under_100": eta_fo < 1 and eta_ho < 1,
        "invents_free_capacity": False,
        "note": "A converter transforms or recaptures a form of energy or signal. Each pass is under 100%. Recapture cannot exceed the unused leftover. No free capacity. No over-unity.",
    }
    # Meter: sensing tax 0.02 on a C=1 door, demand 1.20; does not raise useful vs no meter
    no_meter = run(1.20, 1.0, 0.0)
    meter = run(1.20, 1.0, 0.02)
    # meter can inform a regulator to avoid a worse unmetered overshoot tax 0.10 vs metered 0.03
    unmetered_overshoot = run(1.20, 1.0, 0.10)
    metered_control = run(1.20, 1.0, 0.03)
    meter_d = {
        "no_meter": no_meter,
        "meter_sensing_tax": meter,
        "meter_raises_raw_throughput_vs_no_meter": meter["useful_per_slot"] > no_meter["useful_per_slot"] + 1e-12,
        "unmetered_overshoot_control": unmetered_overshoot,
        "metered_tighter_control": metered_control,
        "metered_control_helps_vs_overshoot": metered_control["useful_per_slot"] > unmetered_overshoot["useful_per_slot"] + 1e-12,
        "is_throughput_multiplier": False,
        "note": "A meter is measurement and instrumentation. It is not a throughput multiplier. A sensing tax can slightly lower useful delivered. If it informs control, it can reduce a worse overshoot tax, still with u at most 1, and still not a new door.",
    }
    return {"converter": conv, "meter": meter_d}


def combos(t12, t13):
    lam = 1.20
    # open side feeders 1.472 plus converter recapture of leftover that still did not fit? 
    # If open side already serves all 1.20, leftover at door is 0. Converter has nothing extra to recapture at the door.
    cap = 4 * 0.40 * 0.92
    open_ = t12["open_side_four_straight_feeders"]
    leftover_after_open = max(0.0, lam - open_["useful_per_slot"])
    rec = min(0.25 * leftover_after_open, leftover_after_open)
    # baseline door leftover 0.20, converter 0.05, plus meter tax on door
    base_plus_conv = {
        "door_useful": 1.0,
        "converter_recapture": 0.25 * 0.20,
        "combined_useful_like": 1.0 + 0.05,  # recapture is energy, not a second path-C; do not add as invented path cap
        "note": "Converter recapture is of leftover energy or unused return, not an added store-feed door. It is not summed into official ev() path or store-feed marks.",
    }
    # open side + meter tax
    open_meter = run(lam, cap, 0.02)
    # open side + tight fuse/regulator holding old cap: useful back to 1.0
    return {
        "open_side_leftover_after_serving_demand": leftover_after_open,
        "converter_recapture_if_any_leftover": rec,
        "baseline_door_plus_converter_energy_recapture": base_plus_conv,
        "open_side_plus_meter_tax": open_meter,
        "closes_store_feed_1_198_or_1_258": False,
        "closes_CARD1_mid_or_best": False,
        "note": "Even when a real open side serves the illustration demand, that is not a measured close of official leftovers 1.198 / 1.258 or CARD1 4.888 vs 5.000 and 18.476 vs 21.238. Converter recapture stays a bounded energy return. A meter does not multiply throughput.",
    }


def main():
    t12 = t2312_suite()
    t13 = t2313_suite()
    co = combos(t12, t13)
    def rnd(x, n=6):
        if isinstance(x, float):
            return round(x, n)
        if isinstance(x, dict):
            return {k: rnd(v, n) for k, v in x.items()}
        if isinstance(x, list):
            return [rnd(v, n) for v in x]
        return x
    doc = {
        "title": " and  public-property illustrations in the running full step4",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": HONESTY,
        "_giant_open_door_feeders_fuse": t12,
        "_converter_or_meter": t13,
        "combos": co,
        "any_combo_closes_CARD1_or_store_feed_on_paper": False,
        "all_still_need_bench_measurement": True,
    }
    OUT_JSON.write_text(json.dumps(rnd(doc), indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = []
    md.append("# Public-property illustrations —  and ")
    md.append("")
    md.append("Illustration only. Not official ev(). No headline moved. CARD1 and CARD2 stay open.")
    md.append("100% the project. review is not a co-inventor. Nothing filed.")
    md.append("")
    md.append("##  — giant or open-side door, many straight feeders, inner regulator or fuse")
    md.append("")
    md.append(t12["note"])
    b = t12["baseline_single_door"]
    md.append(f"- Baseline single door C=1, λ=1.20: useful/slot {b['useful_per_slot']:.4f}, u=1.0000, end-queue grows.")
    o = t12["open_side_four_straight_feeders"]
    md.append(f"- Completely open side, four straight feeders 0.40 each, 8% split tax (C_eff={o['use']:.4f}): useful/slot {o['useful_per_slot']:.4f}, helps={t12['helps_vs_baseline']['open_side_four_feeders']}. u vs the new cap={o['u_vs_modeled_cap']:.4f}. Not a measured close of 1.198 / 1.258.")
    g = t12["giant_door_aperture_limited_1_10"]
    md.append(f"- Giant door limited by aperture 1.10: useful/slot {g['useful_per_slot']:.4f}, helps={t12['helps_vs_baseline']['aperture_limited_giant']}.")
    md.append(f"- Painted or virtual open side: useful/slot {t12['painted_or_virtual_open_side']['useful_per_slot']:.4f}, helps={t12['helps_vs_baseline']['painted_only']}.")
    md.append(f"- Regulator holding the old cap: useful/slot {t12['regulator_at_old_cap']['useful_per_slot']:.4f}, no added throughput.")
    md.append(f"- Tighter regulator 0.90: useful/slot {t12['regulator_tight_0_90']['useful_per_slot']:.4f}, helps={t12['helps_vs_baseline']['regulator_tight']} (hurts).")
    md.append(f"- Fuse trips last 20 slots: useful/slot {t12['fuse_trips_last_20_slots']['useful_per_slot']:.4f}, helps={t12['helps_vs_baseline']['fuse_trip']} (protection can lower useful).")
    md.append(f"- Open side then regulator holds old cap: useful/slot {t12['open_side_then_regulator_holds_old_cap']['useful_per_slot']:.4f} (added width unused).")
    md.append("")
    md.append("##  — converter or meter, inner, paths, or anywhere")
    md.append("")
    c = t13["converter"]
    md.append(c["note"])
    md.append(f"- Unused leftover L={c['unused_leftover']:.2f}. First-order eta={c['eta_first_order']}, recapture={c['recapture_first_order']:.4f}. Higher-order eta={c['eta_higher_order']}, recapture={c['recapture_higher_order']:.4f}. Exceeds leftover={c['recapture_exceeds_leftover']}. Over-unity={c['over_unity']}.")
    m = t13["meter"]
    md.append(m["note"])
    md.append(f"- No meter, C=1, λ=1.20: useful/slot {m['no_meter']['useful_per_slot']:.4f}. Meter sensing tax 2%: useful/slot {m['meter_sensing_tax']['useful_per_slot']:.4f}, raises raw throughput={m['meter_raises_raw_throughput_vs_no_meter']}.")
    md.append(f"- Unmetered overshoot tax 10%: useful/slot {m['unmetered_overshoot_control']['useful_per_slot']:.4f}. Metered tighter control tax 3%: useful/slot {m['metered_tighter_control']['useful_per_slot']:.4f}, helps vs overshoot={m['metered_control_helps_vs_overshoot']}. Still not a multiplier and not a leftover close.")
    md.append("")
    md.append("## Combos")
    md.append("")
    md.append(co["note"])
    md.append(f"- Leftover at the door after a real open side serves λ=1.20: {co['open_side_leftover_after_serving_demand']:.4f}; converter recapture of that leftover={co['converter_recapture_if_any_leftover']:.4f}.")
    md.append(f"- Open side plus meter tax: useful/slot {co['open_side_plus_meter_tax']['useful_per_slot']:.4f}.")
    md.append(f"- Closes store-feed 1.198 / 1.258 on paper: {co['closes_store_feed_1_198_or_1_258']}. Closes CARD1 mid or best on paper: {co['closes_CARD1_mid_or_best']}.")
    md.append("")
    md.append("All still need bench measurement. Headlines unchanged.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print(" helps", t12["helps_vs_baseline"])
    print("open useful", t12["open_side_four_straight_feeders"]["useful_per_slot"], "fuse", t12["fuse_trips_last_20_slots"]["useful_per_slot"])
    print("conv rec", c["recapture_first_order"], c["recapture_higher_order"])
    print("meter helps raw", m["meter_raises_raw_throughput_vs_no_meter"], "vs overshoot", m["metered_control_helps_vs_overshoot"])
    return doc

if __name__ == "__main__":
    main()

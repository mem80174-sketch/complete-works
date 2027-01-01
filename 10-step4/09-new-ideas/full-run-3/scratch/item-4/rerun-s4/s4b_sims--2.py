#!/usr/bin/env python3
"""Public-property illustrations for  and .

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
    "energy_conservation": True,
    "no_free_capacity": True,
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


def run_queue(lams, cap, qmax=None, wall_max=0.0, eta_return=0.85, photon=False):
    """Road of capacity cap. Optional finite road queue and half-pipe wall buffer.

    Wall buffer is a temporary kinetic overflow: store excess, return later minus loss.
    Photons / unchargeable neutrals get no wall (they do not roll or climb).
    eta_return < 1: what goes up comes back minus loss. No free capacity.
    """
    if photon:
        wall_max = 0.0
    q = 0.0
    wall = 0.0
    served = 0.0
    spilled = 0.0
    returned = 0.0
    lost_on_return = 0.0
    if isinstance(lams, (int, float)):
        lams = [lams] * SLOTS
    for lam in lams:
        q += lam
        # return from wall only when the road has spare
        spare = max(0.0, cap - min(q, cap))
        # actually: first serve from road demand, then fill spare from wall
        take = min(q, cap)
        q -= take
        served += take
        spare = cap - take
        if spare > 0 and wall > 0 and not photon:
            give = min(wall, spare)
            # returning pays the loss: only eta of what leaves the wall is useful
            useful = give * eta_return
            lost_on_return += give - useful
            wall -= give
            served += useful
            returned += useful
        # remaining road queue: excess that could not be served this slot
        # climb the wall if there is room (kinetic overflow)
        if q > 0 and wall_max > 0 and not photon:
            room = wall_max - wall
            climb = min(q, room)
            wall += climb
            q -= climb
        if qmax is not None and q > qmax:
            spilled += q - qmax
            q = qmax
    return {
        "useful_per_slot": served / SLOTS,
        "u": clip_u(served / SLOTS, cap),
        "end_queue": q,
        "end_wall": wall,
        "spilled": spilled,
        "returned": returned,
        "lost_on_return": lost_on_return,
        "eta_return": eta_return,
        "wall_max": wall_max,
        "photon": photon,
    }


def burst_lams(jam=1.40, quiet=0.70, jam_slots=40):
    return [jam] * jam_slots + [quiet] * (SLOTS - jam_slots)


def t2314_suite():
    eta = 0.85
    B = 8.0
    qmax = 4.0
    # steady at ceiling
    steady_eq_base = run_queue(1.00, 1.00, qmax=None, wall_max=0.0)
    steady_eq_pipe = run_queue(1.00, 1.00, qmax=None, wall_max=B, eta_return=eta)
    # overload: ceiling must stay 1.00
    over_base = run_queue(1.20, 1.00, qmax=None, wall_max=0.0)
    over_pipe = run_queue(1.20, 1.00, qmax=None, wall_max=B, eta_return=eta)
    # burst with finite road queue: half-pipe should reduce spill
    bl = burst_lams()
    burst_base = run_queue(bl, 1.00, qmax=qmax, wall_max=0.0)
    burst_pipe = run_queue(bl, 1.00, qmax=qmax, wall_max=B, eta_return=eta)
    burst_photon = run_queue(bl, 1.00, qmax=qmax, wall_max=B, eta_return=eta, photon=True)
    # real outward shoulder adds C while open (contrast, not a half-pipe)
    burst_shoulder = run_queue(bl, 1.15, qmax=qmax, wall_max=0.0)
    # painted widen: no added C, no wall
    painted = run_queue(bl, 1.00, qmax=qmax, wall_max=0.0)
    return {
        "eta_return": eta,
        "wall_max": B,
        "steady_equal_demand": {"base": steady_eq_base, "halfpipe": steady_eq_pipe,
                                "raises_ceiling": steady_eq_pipe["useful_per_slot"] > steady_eq_base["useful_per_slot"] + 1e-12},
        "steady_overload_1_20": {"base": over_base, "halfpipe": over_pipe,
                                 "raises_ceiling": over_pipe["useful_per_slot"] > over_base["useful_per_slot"] + 1e-12,
                                 "both_capped_at_1": abs(over_base["useful_per_slot"] - 1.0) < 1e-9 and abs(over_pipe["useful_per_slot"] - 1.0) < 1e-9},
        "burst_finite_queue": {"base": burst_base, "halfpipe": burst_pipe, "photon": burst_photon,
                               "real_shoulder_C_1_15": burst_shoulder, "painted_only": painted,
                               "halfpipe_reduces_spill": burst_pipe["spilled"] < burst_base["spilled"] - 1e-12,
                               "halfpipe_helps_useful": burst_pipe["useful_per_slot"] > burst_base["useful_per_slot"] + 1e-12,
                               "photons_same_as_base": abs(burst_photon["useful_per_slot"] - burst_base["useful_per_slot"]) < 1e-12
                               and abs(burst_photon["spilled"] - burst_base["spilled"]) < 1e-12,
                               "painted_same_as_base": abs(painted["useful_per_slot"] - burst_base["useful_per_slot"]) < 1e-12},
        "note": "Curved half-pipe side walls on a slight decline are a temporary lateral buffer or overflow using the carrier's own momentum as a gravity or kinetic reservoir. Real for charged or massive carriers that can climb the wall and return. What goes up comes back minus loss (each pass under 100%). No free capacity. Not for photons or unchargeable neutrals. Surge headroom during jams without permanent widening. Does not raise the steady-state throughput ceiling.",
    }


def t2315_suite():
    # mix: 40% already-electrical (steerable), 60% optical (photons cannot be charged)
    f_e, f_o = 0.40, 0.60
    u_jam = 0.88          # mixed / unsteered useful fraction of offered in a jam
    u_steer = 0.97        # charged-lane useful fraction for steerable electrical
    cap = 1.00
    offered = 1.00        # offered per slot in this illustration (unit stream)

    def delivered(f_e_eff, f_o_eff, tax=0.0, u_o=None):
        # tax applies only to the converted (optical-origin) stream
        uo = u_steer if u_o is None else u_o
        de = f_e_eff * u_steer * offered
        do = f_o_eff * uo * offered * (1.0 - tax)
        total = min(de + do, cap)  # u at most 1, no free C
        return {"useful": total, "u": clip_u(total, cap), "electrical": de, "optical_or_converted": do, "tax": tax}

    no_steer = {"useful": (f_e + f_o) * u_jam * offered, "note": "no charged-lane steering"}
    marks_only = delivered(f_e, f_o, tax=0.0, u_o=u_jam)  # photons still unsteerable
    # convert all optical at jam, one-way O-E tax, then steer; optional O-E-O with second tax
    taxes = [0.00, 0.02, 0.04, 0.05, 0.08, 0.10, 0.15, 0.20, 0.25]
    oe = []
    oeo = []
    baseline_opt = f_o * u_jam * offered
    for t in taxes:
        one = delivered(f_e, f_o, tax=t, u_o=u_steer)
        two = delivered(f_e, f_o, tax=(1.0 - (1.0 - t) ** 2), u_o=u_steer)  # two passes, each (1-t)
        # clearer: do = f_o * u_steer * (1-t)**2
        two = {
            "useful": min(f_e * u_steer * offered + f_o * u_steer * offered * (1.0 - t) ** 2, cap),
            "tax_each_pass": t,
            "two_pass_keep": (1.0 - t) ** 2,
        }
        one["helps_vs_marks_only"] = one["useful"] > marks_only["useful"] + 1e-12
        two["helps_vs_marks_only"] = two["useful"] > marks_only["useful"] + 1e-12
        oe.append({"tax": t, **{k: one[k] for k in one}})
        oeo.append(two)

    def first_break(rows, key="helps_vs_marks_only"):
        # first tax at which conversion stops helping (break-even is last helping tax, or interpolate)
        helps = [r for r in rows if r[key]]
        hurts = [r for r in rows if not r[key]]
        return {
            "last_helping_tax": helps[-1]["tax"] if helps and "tax" in helps[-1] else (helps[-1].get("tax_each_pass") if helps else None),
            "first_hurting_tax": hurts[0]["tax"] if hurts and "tax" in hurts[0] else (hurts[0].get("tax_each_pass") if hurts else None),
        }

    # analytical one-way break-even: u_steer * (1-t) > u_jam => t < 1 - u_jam/u_steer
    t_break_oe = 1.0 - (u_jam / u_steer)
    # two-way: u_steer * (1-t)**2 > u_jam => t < 1 - sqrt(u_jam/u_steer)
    t_break_oeo = 1.0 - (u_jam / u_steer) ** 0.5

    no_jam_convert = delivered(f_e, f_o, tax=0.10, u_o=1.00)  # converting when no jam (u_o already 1) only pays tax
    no_jam_base = delivered(f_e, f_o, tax=0.0, u_o=1.00)

    return {
        "mix": {"electrical_already_charged": f_e, "optical_photons": f_o},
        "u_jam_unsteered": u_jam,
        "u_steer_electrical": u_steer,
        "no_steering": no_steer,
        "road_marks_or_charged_lanes_only": marks_only,
        "photons_cannot_be_charged": True,
        "electrical_already_steerable": True,
        "oe_sweep": oe,
        "oeo_sweep": oeo,
        "analytical_breakeven_one_way_tax": t_break_oe,
        "analytical_breakeven_oeo_tax_each_pass": t_break_oeo,
        "oe_numeric": first_break(oe),
        "oeo_numeric": first_break(oeo),
        "convert_when_no_jam_tax_0_10_hurts": no_jam_convert["useful"] < no_jam_base["useful"] - 1e-12,
        "no_jam_base": no_jam_base,
        "no_jam_convert": no_jam_convert,
        "note": "Bits are patterns on carriers. Electrical carriers are already charged and can be steered on charged lanes. Photons cannot be charged. Using a converter (HCONVMTR1) for optical-to-electrical conversion at a jam point, then charged-lane steering, has a real energy and latency penalty. Optional electrical-to-optical return adds a second pass under 100%. Conversion helps only where the jam cost is greater than the conversion cost. No free capacity. u at most 1.",
    }


def combos(t14, t15):
    # half-pipe helps massive/charged electrical during a burst; photons need conversion first, then pay tax, then can use walls if now massive/electrical
    bl = burst_lams()
    elec_frac, opt_frac = 0.40, 0.60
    # approximate: run electrical with half-pipe, optical without, then optional convert optical at tax 0.10 and allow half-pipe
    qmax, B, eta = 4.0, 8.0, 0.85
    # scale offered by fraction by running combined lams? simpler split:
    # We report qualitative combo from the two suites plus a split burst.
    # Electrical portion of burst:
    def scale(lams, f):
        return [x * f for x in lams]
    # Use cap share proportional? Honest: one shared C=1 road, fractions of arrivals.
    # Combined slot model:
    def split_run(lams, convert_opt=False, tax=0.10, use_pipe=True):
        q_e = q_o = 0.0
        wall = 0.0
        served = 0.0
        spilled = 0.0
        wall_max = B if use_pipe else 0.0
        for lam in lams:
            q_e += lam * elec_frac
            # converted optical becomes electrical-like after tax (arrivals reduced)
            arr_o = lam * opt_frac * ((1.0 - tax) if convert_opt else 1.0)
            q_o += arr_o
            # serve FIFO mixed up to cap, electrical and converted can use wall
            demand = q_e + q_o
            take = min(demand, 1.00)
            if demand > 0:
                te = take * (q_e / demand)
                to = take * (q_o / demand)
            else:
                te = to = 0.0
            q_e -= te
            q_o -= to
            served += te + to
            spare = 1.00 - take
            if spare > 0 and wall > 0:
                give = min(wall, spare)
                served += give * eta
                wall -= give
            # climb: only electrical (and converted, treated as electrical) may use wall
            climbers = q_e + (q_o if convert_opt else 0.0)
            if climbers > 0 and wall_max > 0:
                room = wall_max - wall
                climb = min(climbers, room)
                # take climb from e first then converted o
                from_e = min(q_e, climb)
                q_e -= from_e
                rem = climb - from_e
                if convert_opt:
                    from_o = min(q_o, rem)
                    q_o -= from_o
                wall += climb
            # spill from road queues
            for name, q in (("e", q_e), ("o", q_o)):
                if q > qmax / 2:
                    # simple per-class cap share
                    pass
            if q_e + q_o > qmax:
                spill = (q_e + q_o) - qmax
                # proportional spill
                tot = q_e + q_o
                q_e -= spill * (q_e / tot)
                q_o -= spill * (q_o / tot)
                spilled += spill
        return {"useful_per_slot": served / SLOTS, "spilled": spilled}

    base = split_run(bl, convert_opt=False, use_pipe=False)
    pipe_only = split_run(bl, convert_opt=False, use_pipe=True)
    conv_only = split_run(bl, convert_opt=True, tax=0.10, use_pipe=False)
    both = split_run(bl, convert_opt=True, tax=0.10, use_pipe=True)
    both_high_tax = split_run(bl, convert_opt=True, tax=0.25, use_pipe=True)
    return {
        "burst_base": base,
        "halfpipe_electrical_only": pipe_only,
        "oe_convert_tax_0_10": conv_only,
        "halfpipe_plus_oe_tax_0_10": both,
        "halfpipe_plus_oe_tax_0_25": both_high_tax,
        "closes_store_feed_1_198_or_1_258": False,
        "closes_CARD1_mid_or_best": False,
        "note": "Half-pipe overflow and converter-plus-charged-lane steering can be stacked. Photons still cannot be charged as photons, and they do not climb a half-pipe. Conversion remains taxed. Neither lever raises a steady-state ceiling or invents capacity. This is not a measured close of official leftovers.",
    }


def rnd(x, n=6):
    if isinstance(x, float):
        return round(x, n)
    if isinstance(x, dict):
        return {k: rnd(v, n) for k, v in x.items()}
    if isinstance(x, list):
        return [rnd(v, n) for v in x]
    return x


def main():
    t14 = t2314_suite()
    t15 = t2315_suite()
    co = combos(t14, t15)
    doc = {
        "title": " and  public-property illustrations",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": HONESTY,
        "_halfpipe_lanes": t14,
        "_other_ideas_change_neutral": t15,
        "combos": co,
        "any_combo_closes_CARD1_or_store_feed_on_paper": False,
        "all_still_need_bench_measurement": True,
    }
    OUT_JSON.write_text(json.dumps(rnd(doc), indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = []
    a = md.append
    a("# Public-property illustrations —  and ")
    a("")
    a("Illustration only. Not official ev(). No headline moved. CARD1 and CARD2 stay open.")
    a("100% the project. review is not a co-inventor. Nothing filed.")
    a("")
    a("##  — half-pipe lanes on a slight decline")
    a("")
    a(t14["note"])
    se = t14["steady_equal_demand"]
    a(f"- Steady λ=1.00, C=1.00: base useful {se['base']['useful_per_slot']:.4f}; half-pipe {se['halfpipe']['useful_per_slot']:.4f}; raises ceiling={se['raises_ceiling']}.")
    so = t14["steady_overload_1_20"]
    a(f"- Steady overload λ=1.20: base useful {so['base']['useful_per_slot']:.4f}; half-pipe {so['halfpipe']['useful_per_slot']:.4f}; raises ceiling={so['raises_ceiling']}; both capped at 1={so['both_capped_at_1']}.")
    b = t14["burst_finite_queue"]
    a(f"- Burst λ=1.40 then 0.70, finite road queue 4, wall max 8, return eta=0.85: base useful {b['base']['useful_per_slot']:.4f} spill {b['base']['spilled']:.4f}; half-pipe useful {b['halfpipe']['useful_per_slot']:.4f} spill {b['halfpipe']['spilled']:.4f}; reduces spill={b['halfpipe_reduces_spill']}; helps useful={b['halfpipe_helps_useful']}.")
    a(f"- Photons on the same half-pipe: useful {b['photon']['useful_per_slot']:.4f} spill {b['photon']['spilled']:.4f}; same as base={b['photons_same_as_base']}.")
    a(f"- Real outward shoulder C=1.15 (contrast): useful {b['real_shoulder_C_1_15']['useful_per_slot']:.4f}. Painted-only same as base={b['painted_same_as_base']}.")
    a("")
    a("##  — other ideas ")
    a("")
    a(t15["note"])
    m = t15["road_marks_or_charged_lanes_only"]
    a(f"- Mix 40% already-electrical, 60% optical. Unsteered jam useful {t15['no_steering']['useful']:.4f}. Charged lanes / road marks only (photons still unsteerable): useful {m['useful']:.4f}.")
    a(f"- Analytical one-way O-E break-even tax (jam 0.88 vs steered 0.97): {t15['analytical_breakeven_one_way_tax']:.4f}. O-E-O tax each pass: {t15['analytical_breakeven_oeo_tax_each_pass']:.4f}.")
    a("- One-way O-E sweep (tax, useful, helps vs marks-only): " + ", ".join(f"{r['tax']:.2f}->{r['useful']:.4f} ({r['helps_vs_marks_only']})" for r in t15["oe_sweep"]) + ".")
    a("- O-E-O sweep (tax each pass, useful, helps): " + ", ".join(f"{r['tax_each_pass']:.2f}->{r['useful']:.4f} ({r['helps_vs_marks_only']})" for r in t15["oeo_sweep"]) + ".")
    a(f"- Convert when there is no jam (tax 0.10): hurts={t15['convert_when_no_jam_tax_0_10_hurts']}.")
    a("")
    a("## Combos")
    a("")
    a(co["note"])
    a(f"- Burst base useful {co['burst_base']['useful_per_slot']:.4f}. Half-pipe on electrical only {co['halfpipe_electrical_only']['useful_per_slot']:.4f}. O-E tax 0.10 {co['oe_convert_tax_0_10']['useful_per_slot']:.4f}. Both at tax 0.10 {co['halfpipe_plus_oe_tax_0_10']['useful_per_slot']:.4f}. Both at tax 0.25 {co['halfpipe_plus_oe_tax_0_25']['useful_per_slot']:.4f}.")
    a(f"- Closes store-feed 1.198 / 1.258 on paper: {co['closes_store_feed_1_198_or_1_258']}. Closes CARD1 mid or best on paper: {co['closes_CARD1_mid_or_best']}.")
    a("")
    a("All still need bench measurement. Headlines unchanged.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print(" ceiling raise overload", so["raises_ceiling"], "capped", so["both_capped_at_1"])
    print(" burst helps", b["halfpipe_helps_useful"], "spill", b["halfpipe_reduces_spill"], "photon same", b["photons_same_as_base"])
    print(" breakeven OE", t15["analytical_breakeven_one_way_tax"], "OEO", t15["analytical_breakeven_oeo_tax_each_pass"])
    print("no jam hurts", t15["convert_when_no_jam_tax_0_10_hurts"])
    print("combo closes", False)
    return doc

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Public-property illustrations and combos for  ideas, included in the  full step4.

Illustration only. Not official ev(). No headline move. No card close.
Syldrun is a control layer only. u at most 1. Each pass under 100%.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "STEP4-SIMS---2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS---2026-11-22.md"

HONESTY_FIXED = {
    "illustration_only": True,
    "official_ev": False,
    "headline_moved": False,
    "cards_remain_open": True,
    "u_at_most_1": True,
    "each_pass_under_100_percent": True,
    "leftovers_unchanged": {
        "path_cap": 1.167,
        "store_feed": "1.198 / generous 1.258",
        "CARD1_mid": "4.888 vs 5.000",
        "CARD1_best": "18.476 vs 21.238",
        "energy_door": "1.875 vs 2.8",
    },
}

SLOTS = 200
C = 1.0


def clip_u(ups, cap=C):
    return min(ups / cap, 1.0) if cap > 0 else 0.0


def run(lam, cap, tax=0.0):
    q = 0.0
    served = 0.0
    offered = 0.0
    use_cap = max(0.0, cap * (1.0 - tax))
    for _ in range(SLOTS):
        offered += lam
        q += lam
        take = min(q, use_cap)
        q -= take
        served += take
    return {
        "offered_per_slot": offered / SLOTS,
        "useful_per_slot": served / SLOTS,
        "u": clip_u(served / SLOTS, cap if cap > 0 else C),
        "end_queue": q,
        "cap": cap,
        "tax": tax,
    }


def charged_lane_suite():
    lam = 1.15
    # two unsigned lanes poorly used when signs do not sort (friction 0.08)
    base = run(lam, C, tax=0.08)
    # chargeable tokens, signed lanes sort them; less conflict, tax 0.03
    signed_charged = run(lam, C, tax=0.03)
    # neutrals with no mark: no sort, same as baseline
    neutral = dict(base)
    neutral["responds"] = False
    # marks flip chargeable neutrals, flip energy tax 0.05 plus residual 0.03
    marked = run(lam, C, tax=0.08)
    # wait, that equals baseline. After flip they sort: tax = flip 0.05 (capacity/energy) so cap*0.95, plus low conflict 0.03 -> 0.08? 
    # Better: useful = C * (1-0.05) * (1-0.03) = 0.9215 if demand >= that, vs baseline C*0.92=0.92. Almost a wash.
    # If baseline conflict is worse (0.12) and marks enable sort:
    base_mixed = run(lam, C, tax=0.12)
    marked_sort = run(lam, C, tax=0.05 + 0.03)
    # photons: no response, and marks do not charge them
    photon = run(lam, C, tax=0.12)
    photon["responds"] = False
    photon["marks_work"] = False
    return {
        "unsigned_mixed_conflict_12pct": base_mixed,
        "signed_lanes_chargeable_tokens": signed_charged,
        "neutral_unmarked": {**base_mixed, "responds": False, "marks_work": False},
        "neutral_marked_and_chargeable": marked_sort,
        "photon_or_unchargeable": photon,
        "helps": {
            "signed_vs_mixed_for_chargeable": signed_charged["useful_per_slot"] > base_mixed["useful_per_slot"] + 1e-12,
            "marks_help_chargeable_neutral": marked_sort["useful_per_slot"] > base_mixed["useful_per_slot"] + 1e-12,
            "marks_help_photon": False,
        },
        "note": "A signed electric field steers a charged carrier. A road mark can flip a chargeable neutral to pos or neg at an energy or capacity cost. Photons and unchargeable neutrals do not become pos or neg and do not roll downhill. This is not a close of 1.167.",
        "worst_mid_best_chargeable": {
            "worst": run(lam, C, tax=0.15),
            "mid": signed_charged,
            "best": run(lam, C, tax=0.01),
        },
    }


def shoulder_suite():
    lam_jam = 1.15
    lam_free = 0.80
    C_full = 0.25
    C_part = 0.12
    open_tax = 0.06
    # free flow, shoulder closed
    free = run(lam_free, C, tax=0.0)
    jam_closed = run(lam_jam, C, tax=0.0)
    jam_full = run(lam_jam, C + C_full, tax=open_tax * (C_full / (C + C_full)))
    # tax only on the added part: useful = min(lam, C + C_s*(1-open_tax))
    def open_shoulder(lam, Cs, tax, delay_slots=0):
        q = 0.0
        served = 0.0
        for t in range(SLOTS):
            q += lam
            cap = C if t < delay_slots else (C + Cs * (1.0 - tax))
            take = min(q, cap)
            q -= take
            served += take
        cap_open = C + Cs * (1.0 - tax)
        return {
            "useful_per_slot": served / SLOTS,
            "u_vs_base_C": clip_u(served / SLOTS, C),  # may be 1.0 if useful>C
            "u_vs_open_cap": clip_u(served / SLOTS, cap_open),
            "end_queue": q,
            "Cs": Cs,
            "delay": delay_slots,
            "useful_exceeds_old_C": served / SLOTS > C + 1e-12,
        }
    full = open_shoulder(lam_jam, C_full, open_tax, 0)
    part = open_shoulder(lam_jam, C_part, open_tax, 0)
    delayed = open_shoulder(lam_jam, C_full, open_tax, 8)
    painted = open_shoulder(lam_jam, 0.0, 0.0, 0)
    nojam_opened = open_shoulder(lam_free, C_full, open_tax, 0)  # opening with no jam still delivers 0.80
    return {
        "free_flow_shoulder_closed": free,
        "jam_shoulder_closed": jam_closed,
        "jam_full_widen_immediate": full,
        "jam_partial_widen_immediate": part,
        "jam_full_widen_delay8": delayed,
        "jam_painted_only": painted,
        "free_flow_but_opened_anyway": nojam_opened,
        "helps_vs_jam_closed": {
            "full_immediate": full["useful_per_slot"] > jam_closed["useful_per_slot"] + 1e-12,
            "partial_immediate": part["useful_per_slot"] > jam_closed["useful_per_slot"] + 1e-12,
            "full_delay8": delayed["useful_per_slot"] > jam_closed["useful_per_slot"] + 1e-12,
            "painted_only": painted["useful_per_slot"] > jam_closed["useful_per_slot"] + 1e-12,
        },
        "note": "A real widened shoulder can raise jam throughput only while it is open, minus opening and merge tax, and only up to the added width. A painted or virtual shoulder invents no C. Delay shrinks the help. u versus the then-open cap is at most 1. This is not a close of 1.167.",
        "worst_mid_best": {
            "worst": painted,
            "mid": part,
            "best": full,
        },
    }


def combos():
    lam = 1.15
    jam_closed = run(lam, C, 0.0)
    # jam detect + full shoulder
    def combo_cap(cap, tax=0.0, delay=0):
        q = 0.0
        served = 0.0
        for t in range(SLOTS):
            q += lam
            use = cap * (1.0 - tax) if t >= delay else C
            take = min(q, use)
            q -= take
            served += take
        return {"useful_per_slot": served / SLOTS, "u": clip_u(served / SLOTS, cap), "end_queue": q}

    detect_shoulder = combo_cap(1.25, 0.05, 0)
    detect_shoulder_d8 = combo_cap(1.25, 0.05, 8)
    # signed lanes (tax 0.03) + shoulder 0.25
    signed_shoulder = combo_cap(1.25, 0.03 + 0.05 * 0.25, 0)
    # + preemption tax 0.05 (priority help, total useful may fall)
    signed_shoulder_preempt = combo_cap(1.25, 0.08, 0)
    # series feed+path, widen path only vs both, like 
    def series(Cf, Cp):
        qf = qp = 0.0
        served = 0.0
        for _ in range(SLOTS):
            qf += 1.20
            tf = min(qf, Cf)
            qf -= tf
            qp += tf
            tp = min(qp, Cp)
            qp -= tp
            served += tp
        return {"useful_per_slot": served / SLOTS, "end_feed": qf, "end_path": qp}

    ser_base = series(1.0, 1.0)
    ser_path_shoulder = series(1.0, 1.25 * 0.95)
    ser_both = series(1.20, 1.25 * 0.95)  # slight feed widen + path shoulder
    return {
        "jam_closed": jam_closed,
        "jam_detect_plus_full_shoulder": detect_shoulder,
        "jam_detect_plus_shoulder_delay8": detect_shoulder_d8,
        "signed_lanes_plus_shoulder": signed_shoulder,
        "signed_lanes_shoulder_plus_preempt_tax": signed_shoulder_preempt,
        "series_feed_path_baseline": ser_base,
        "series_path_shoulder_only": ser_path_shoulder,
        "series_feed_and_path_shoulder": ser_both,
        "helps_exit_useful": {
            "path_shoulder_only_vs_series_base": ser_path_shoulder["useful_per_slot"] > ser_base["useful_per_slot"] + 1e-12,
            "widen_feed_and_path_vs_series_base": ser_both["useful_per_slot"] > ser_base["useful_per_slot"] + 1e-12,
            "detect_shoulder_vs_jam_closed": detect_shoulder["useful_per_slot"] > jam_closed["useful_per_slot"] + 1e-12,
        },
        "note": "Combos can stack real added width and better sorting, still with taxes and u at most 1 on the open cap. In series, widening only the path does not raise exit useful if the store-feed door is still 1.0. None of these is a measured ev() close.",
    }


def fade_vs_hold_recheck():
    """: .
    Rechecked in this full pass, including in combination with stagger/prefetch-like occupancy.
    """
    lam = 1.10
    fade = run(lam, C, tax=0.30)  # leak / fade
    hold = run(lam, C, tax=0.05)
    # combo with stagger (fill tax early, then hold or fade)
    def staged(eta):
        q = 0.0
        served = 0.0
        for t in range(SLOTS):
            q += lam
            frac = 1.0 if t >= 3 else t / 3
            take = min(q, C * frac * eta)
            q -= take
            served += take
        return {"useful_per_slot": served / SLOTS, "u": clip_u(served / SLOTS), "end_queue": q}

    return {
        "verbatim__fragment": "?",
        "fade_like_dram": fade,
        "hold": hold,
        "hold_better_than_fade": hold["useful_per_slot"] > fade["useful_per_slot"] + 1e-12,
        "stagger_plus_fade": staged(0.70),
        "stagger_plus_hold": staged(0.95),
        "closes_path_cap": False,
        "note": "Recheck confirms the already-logged preference: a hold retains more than a fade/DRAM-like leak. Stagger plus hold still beats stagger plus fade. Neither closes 1.167. The hold was not dropped; the fade remains a worse option, not a new door.",
    }


def main():
    ch = charged_lane_suite()
    sh = shoulder_suite()
    co = combos()
    fh = fade_vs_hold_recheck()
    doc = {
        "title": " /  public-property illustrations and combos",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": HONESTY_FIXED,
        "charged_lanes_and_marks_HCHGLANE1": ch,
        "widen_outward_jam_shoulders_HSHLDWID1": sh,
        "combos": co,
        "_fade_vs_hold_recheck": fh,
        "any_combo_closes_CARD1_or_CARD2_on_paper": False,
        "all_still_need_bench_measurement": True,
    }
    # json-friendly
    def rnd(x, n=6):
        if isinstance(x, float):
            return round(x, n)
        if isinstance(x, dict):
            return {k: rnd(v, n) for k, v in x.items()}
        if isinstance(x, list):
            return [rnd(v, n) for v in x]
        return x
    OUT_JSON.write_text(json.dumps(rnd(doc), indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = []
    md.append("# Public-property illustrations —  ideas in the  full step4")
    md.append("")
    md.append("Illustration only. Not official ev(). No headline moved. CARD1 and CARD2 stay open.")
    md.append("100% the project. review is not a co-inventor. Nothing filed.")
    md.append("")
    md.append(ch["note"])
    md.append(f"- Mixed unsigned conflict 12%: useful/slot {ch['unsigned_mixed_conflict_12pct']['useful_per_slot']:.4f}.")
    md.append(f"- Signed lanes, chargeable tokens: useful/slot {ch['signed_lanes_chargeable_tokens']['useful_per_slot']:.4f}, helps={ch['helps']['signed_vs_mixed_for_chargeable']}.")
    md.append(f"- Neutral marked and chargeable (flip tax): useful/slot {ch['neutral_marked_and_chargeable']['useful_per_slot']:.4f}, helps={ch['helps']['marks_help_chargeable_neutral']}.")
    md.append(f"- Photon / unchargeable: useful/slot {ch['photon_or_unchargeable']['useful_per_slot']:.4f}, marks do not help.")
    md.append("")
    md.append(sh["note"])
    md.append(f"- Jam, shoulder closed: useful/slot {sh['jam_shoulder_closed']['useful_per_slot']:.4f}.")
    md.append(f"- Jam, full widen immediate: useful/slot {sh['jam_full_widen_immediate']['useful_per_slot']:.4f}, helps={sh['helps_vs_jam_closed']['full_immediate']}.")
    md.append(f"- Jam, partial widen: useful/slot {sh['jam_partial_widen_immediate']['useful_per_slot']:.4f}.")
    md.append(f"- Jam, full widen delay 8: useful/slot {sh['jam_full_widen_delay8']['useful_per_slot']:.4f}.")
    md.append(f"- Painted only: useful/slot {sh['jam_painted_only']['useful_per_slot']:.4f}, helps={sh['helps_vs_jam_closed']['painted_only']}.")
    md.append("")
    md.append(co["note"])
    md.append(f"- Detect plus full shoulder: useful/slot {co['jam_detect_plus_full_shoulder']['useful_per_slot']:.4f}.")
    md.append(f"- Signed lanes plus shoulder: useful/slot {co['signed_lanes_plus_shoulder']['useful_per_slot']:.4f}.")
    md.append(f"- Series baseline (feed 1, path 1, demand 1.20): useful/slot {co['series_feed_path_baseline']['useful_per_slot']:.4f}.")
    md.append(f"- Series, path shoulder only: useful/slot {co['series_path_shoulder_only']['useful_per_slot']:.4f}, helps={co['helps_exit_useful']['path_shoulder_only_vs_series_base']}.")
    md.append(f"- Series, feed and path: useful/slot {co['series_feed_and_path_shoulder']['useful_per_slot']:.4f}, helps={co['helps_exit_useful']['widen_feed_and_path_vs_series_base']}.")
    md.append("")
    md.append(fh["note"])
    md.append(f"- Fade like DRAM: useful/slot {fh['fade_like_dram']['useful_per_slot']:.4f}. Hold: {fh['hold']['useful_per_slot']:.4f}. Hold better={fh['hold_better_than_fade']}.")
    md.append(f"- Stagger+fade: {fh['stagger_plus_fade']['useful_per_slot']:.4f}. Stagger+hold: {fh['stagger_plus_hold']['useful_per_slot']:.4f}.")
    md.append("")
    md.append("No combo closes CARD1 or CARD2 on paper. All still need bench measurement. Leftovers unchanged.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print("charged helps", ch["helps"])
    print("shoulder helps", sh["helps_vs_jam_closed"])
    print("combo series", co["helps_exit_useful"], "shoulder", detect if False else co["jam_detect_plus_full_shoulder"]["useful_per_slot"])
    print("hold better", fh["hold_better_than_fade"], fh["hold"]["useful_per_slot"], fh["fade_like_dram"]["useful_per_slot"])
    return doc


if __name__ == "__main__":
    main()

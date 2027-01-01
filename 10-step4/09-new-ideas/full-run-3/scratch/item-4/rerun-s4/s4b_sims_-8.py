#!/usr/bin/env python3
"""Public-property illustrations for .

Cite source rows. Illustration only. Not official ev(). No headline move.
Does not fill the endpoint-electronics solving card for the owner.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "STEP4-SIMS--2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS--2026-11-22.md"
SLOTS = 200

HONESTY = {
    "illustration_only": True,
    "official_ev": False,
    "headline_moved": False,
    "cards_remain_open": True,
    "endpoint_electronics_card_filled_for_him": False,
    "u_at_most_1": True,
    "no_free_capacity": True,
    "dampener_adds_no_signal": True,
    "leftovers_unchanged": {
        "path_cap": 1.167,
        "store_feed": "1.198 / generous 1.258",
        "CARD1_mid": "4.888 vs 5.000",
        "CARD1_best": "18.476 vs 21.238",
        "energy_door": "1.875 vs 2.8",
    },
}


def shannon(snr_lin):
    return math.log2(1.0 + snr_lin)


def run(lams, cap, qmax=None, detour_slots=0):
    """Serve up to cap per slot. Optional finite queue (spill). Detour delays arrivals."""
    if isinstance(lams, (int, float)):
        lams = [lams] * SLOTS
    # detour: shift a fraction of emergency-lane arrivals later? handled by caller via delayed lams
    q = 0.0
    served = 0.0
    spilled = 0.0
    for lam in lams:
        q += lam
        take = min(q, cap)
        q -= take
        served += take
        if qmax is not None and q > qmax:
            spilled += q - qmax
            q = qmax
    return {"useful_per_slot": served / SLOTS, "end_queue": q, "spilled": spilled, "cap": cap}


def burst(jam=1.40, quiet=0.70, jam_slots=40):
    return [jam] * jam_slots + [quiet] * (SLOTS - jam_slots)


def suite_a():
    # Emergency bridge / off-ramp loop lanes. Sources: ; #182 HEMERLN1; related #174, #164.
    lam_jam = 1.20
    base = run(lam_jam, 1.00)
    # real emergency add C=0.40 only when used, minus 15% detour latency (loop/ramp extra time)
    c_em, detour = 0.40, 0.15
    c_used = 1.00 + c_em * (1.0 - detour)  # 1.34
    used = run(lam_jam, c_used)
    # painted / virtual: no added C
    painted = run(lam_jam, 1.00)
    # use emergency when there is no jam (lam=1.00) still pays detour on the extra path if traffic is forced onto it
    # honest: if unused, cap stays 1.00; if forced onto detour unnecessarily, effective cap 1.00*(1-detour) on diverted share
    forced_share = 0.40 / 1.40
    forced = run(1.00, 1.00 * (1.0 - detour * forced_share))
    idle = run(1.00, 1.00)  # emergency held unused, no tax
    # compare #174 real shoulder always-open during jam with no loop detour
    shoulder = run(lam_jam, 1.15)
    return {
        "sources": [" words", "#182 HEMERLN1", "related #174 HSHLDWID1", "related #164 HJAMHOP1"],
        "baseline_C1_lam1_20": base,
        "emergency_used_Cadd_0_40_minus_15pct_detour": used,
        "painted_or_virtual": painted,
        "forced_onto_detour_when_no_jam": forced,
        "held_unused_when_no_jam": idle,
        "real_jam_shoulder_C_1_15_contrast": shoulder,
        "helps_vs_baseline_when_used_in_jam": used["useful_per_slot"] > base["useful_per_slot"] + 1e-12,
        "painted_helps": painted["useful_per_slot"] > base["useful_per_slot"] + 1e-12,
        "forced_detour_hurts_vs_holding_unused": forced["useful_per_slot"] < idle["useful_per_slot"] - 1e-12,
        "note": "Emergency bridge or off-ramp loop lanes are real added parallel capacity only when used, minus detour latency. Painted or virtual lanes invent no capacity. Using a detour when there is no emergency can hurt. u at most 1. No free capacity.",
    }


def suite_b():
    # Side circles vs dump. Sources: ; #183 HSIDECRC1; related #168, #108, #177, #119.
    bl = burst()
    qmax = 4.0
    dump = run(bl, 1.00, qmax=qmax)  # spill is lost
    # recirculation: spill goes to a circle, returns after D slots with merge tax 0.10 of the returning amount
    def circle_run(lams, cap=1.00, qmax=4.0, delay=8, merge_tax=0.10):
        incoming = list(lams)
        ret = [0.0] * (len(lams) + delay)
        q = 0.0
        served = 0.0
        dumped_if_no_circle = 0.0
        returned = 0.0
        merge_lost = 0.0
        for t, lam in enumerate(incoming):
            q += lam + ret[t]
            take = min(q, cap)
            q -= take
            served += take
            if q > qmax:
                extra = q - qmax
                dumped_if_no_circle += extra
                useful_return = extra * (1.0 - merge_tax)
                merge_lost += extra - useful_return
                ret[t + delay] += useful_return
                q = qmax
                returned += useful_return
        # Bits still in the circle after the original window are postponed inventory,
        # not extra in-window capacity. Do not add post-window service into useful_per_slot
        # (that would dishonestly exceed cap). Report them separately.
        pending = q + sum(ret[len(incoming):])
        return {
            "useful_per_slot": served / SLOTS,
            "spilled_but_recirculated": dumped_if_no_circle,
            "returned_after_tax": returned,
            "merge_lost": merge_lost,
            "end_queue": q,
            "pending_after_window": pending,
            "delay": delay,
            "merge_tax": merge_tax,
        }

    ok = circle_run(bl, delay=8, merge_tax=0.10)
    long_detour = circle_run(bl, delay=80, merge_tax=0.10)  # detour so long it may not beat dump in-window as much
    heavy_merge = circle_run(bl, delay=8, merge_tax=0.90)  # merge into still-bad road
    # also: if jam never clears in-window (steady overload), circle just postpones
    over = [1.20] * SLOTS
    dump_over = run(over, 1.00, qmax=qmax)
    circ_over = circle_run(over, delay=8, merge_tax=0.10)
    return {
        "sources": [" words", "#183 HSIDECRC1", "related #168 dump/recycle/divert", "related #108 circular/ring roads", "related #177 HHPPIPE1", "related #119 recapture"],
        "burst_dump": dump,
        "burst_circle_delay8_tax0_10": ok,
        "burst_circle_delay80_tax0_10": long_detour,
        "burst_circle_delay8_tax0_90": heavy_merge,
        "circle_beats_dump_on_burst_short_detour": ok["useful_per_slot"] > dump["useful_per_slot"] + 1e-12,
        "steady_overload_dump": dump_over,
        "steady_overload_circle": circ_over,
        "circle_raises_steady_overload_ceiling": False,
        "steady_circle_useful_at_or_under_cap": circ_over["useful_per_slot"] <= 1.0 + 1e-9,
        "note": "Side circles are a no-loss deflection / recirculation buffer compared with dump-and-loss, with detour time and merge cost. They win only when the downstream jam cost is greater than the detour. They invent no free capacity and do not raise the steady-state ceiling. u at most 1.",
    }


def suite_c():
    # Noise dampener. Sources: ; #184 HNOISDP1; related #179, #180, #181 endpoint card topics (not filled).
    snr0 = 15.0
    # dampener reduces noise power by 3 dB (noise * 0.5), signal unchanged -> SNR 30
    snr1 = 15.0 / 0.5
    sh0, sh1 = shannon(snr0), shannon(snr1)
    # binary already well under Shannon: rate stays 1.0, SER falls (longevity / margin help, not a rate close)
    ser0, ser1 = 0.02, 0.005
    binary0, binary1 = 1.0 * (1 - ser0), 1.0 * (1 - ser1)
    # if using more levels, more bits/pulse available under new Shannon
    pam4_0 = min(2.0, sh0) * (1 - 0.02)
    pam4_1 = min(2.0, sh1) * (1 - 0.005)
    pam8_0 = min(3.0, sh0) * (1 - 0.15)  # thin margin at SNR=15
    pam8_1 = min(3.0, sh1) * (1 - 0.04)  # better margin after dampening
    # cannot exceed new Shannon; cannot add signal
    return {
        "sources": [" words", "#184 HNOISDP1", "related #179 HPATTRN1", "related #180 HPULCTRL1", "related #181 direction / endpoint-electronics leftover (card not filled)"],
        "snr_before": snr0,
        "snr_after_half_noise_signal_unchanged": snr1,
        "shannon_before": sh0,
        "shannon_after": sh1,
        "adds_signal": False,
        "binary_useful_before": binary0,
        "binary_useful_after": binary1,
        "pam4_before": pam4_0,
        "pam4_after": pam4_1,
        "pam8_before": pam8_0,
        "pam8_after": pam8_1,
        "exceeds_new_shannon": max(binary1, pam4_1, pam8_1) > sh1,
        "raises_official_leftovers": False,
        "invents_new_serdes_dac_adc": False,
        "partial_relevance_to_endpoint_card": {
            "noise_margin_and_bits_per_pulse_under_shannon": True,
            "fragility_or_longevity_via_lower_error_or_retry_stress": True,
            "fills_the_card_or_answers_the_textbook_questions_for_him": False,
            "closes_the_remaining_serdes_dac_adc_gap": False,
            "note": "A dampener can bear on public noise-margin and longevity topics already named on the card. The card is not filled in. Official leftovers are unmoved.",
        },
        "note": "A noise dampener reduces noise and can raise SNR. That can allow more bits per pulse under the Shannon capacity of the improved SNR, and it can help fragility or longevity by lowering error and retry stress. It is bounded. It removes noise and adds no signal. It does not invent a new SerDes, DAC, or ADC.",
    }


def combos(a, b, c):
    # emergency lanes + circles + dampener; still no leftover close
    # unit-door packing plus pulse SNR are different units; report honestly as stacked bounds, not a sum into ev()
    return {
        "sources": ["#182 HEMERLN1", "#183 HSIDECRC1", "#184 HNOISDP1", "related #174", "related #168", "related #179", "related #180"],
        "emergency_helps_jam": a["helps_vs_baseline_when_used_in_jam"],
        "circle_beats_dump_when_detour_short": b["circle_beats_dump_on_burst_short_detour"],
        "circle_raises_steady_ceiling": b["circle_raises_steady_overload_ceiling"],
        "dampener_raises_shannon": c["shannon_after"] > c["shannon_before"],
        "closes_CARD1_mid_or_best": False,
        "closes_store_feed_1_198_or_1_258": False,
        "note": "The three levers can be stacked. Emergency capacity is real only when used, minus detour. Circles beat dump only when jam cost exceeds detour plus merge. A dampener raises SNR without adding signal. None of this is a measured close of official leftovers, and the endpoint-electronics card is not filled in.",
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
    a, b, c = suite_a(), suite_b(), suite_c()
    co = combos(a, b, c)
    doc = {
        "title": " public-property illustrations (emergency lanes, side circles, noise dampener)",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": HONESTY,
        "a_emergency_bridge_lanes": a,
        "b_side_circles_vs_dump": b,
        "c_noise_dampener": c,
        "combos": co,
        "any_combo_closes_CARD1_or_store_feed_on_paper": False,
        "endpoint_electronics_card_filled_for_him": False,
        "all_still_need_bench_measurement": True,
    }
    OUT_JSON.write_text(json.dumps(rnd(doc), indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = []
    ap = md.append
    ap("# Public-property illustrations — ")
    ap("")
    ap("Illustration only. Not official ev(). No headline moved. CARD1 and CARD2 stay open.")
    ap("The endpoint-electronics solving card is not filled in.")
    ap("100% the project. review is not a co-inventor. Nothing filed.")
    ap("")
    ap("## (a) Emergency bridge or off-ramp loop lanes")
    ap("")
    ap("Sources: " + ", ".join(a["sources"]) + ".")
    ap(a["note"])
    ap(f"- Baseline C=1, λ=1.20: useful {a['baseline_C1_lam1_20']['useful_per_slot']:.4f}.")
    ap(f"- Emergency add 0.40 used, 15% detour: useful {a['emergency_used_Cadd_0_40_minus_15pct_detour']['useful_per_slot']:.4f}, cap {a['emergency_used_Cadd_0_40_minus_15pct_detour']['cap']:.4f}, helps={a['helps_vs_baseline_when_used_in_jam']}.")
    ap(f"- Painted or virtual: useful {a['painted_or_virtual']['useful_per_slot']:.4f}, helps={a['painted_helps']}.")
    ap(f"- Forced onto the detour when there is no jam: useful {a['forced_onto_detour_when_no_jam']['useful_per_slot']:.4f} vs held unused {a['held_unused_when_no_jam']['useful_per_slot']:.4f}; hurts={a['forced_detour_hurts_vs_holding_unused']}.")
    ap(f"- Contrast, real jam shoulder C=1.15 with no loop detour: useful {a['real_jam_shoulder_C_1_15_contrast']['useful_per_slot']:.4f}.")
    ap("")
    ap("## (b) Side circles instead of dump-and-loss")
    ap("")
    ap("Sources: " + ", ".join(b["sources"]) + ".")
    ap(b["note"])
    d, o = b["burst_dump"], b["burst_circle_delay8_tax0_10"]
    ap(f"- Burst dump: useful {d['useful_per_slot']:.4f}, spilled/lost {d['spilled']:.4f}.")
    ap(f"- Circle delay 8, merge tax 0.10: useful {o['useful_per_slot']:.4f}, recirculated {o['spilled_but_recirculated']:.4f}, returned after tax {o['returned_after_tax']:.4f}, merge lost {o['merge_lost']:.4f}; beats dump={b['circle_beats_dump_on_burst_short_detour']}.")
    ap(f"- Circle delay 80, tax 0.10: useful {b['burst_circle_delay80_tax0_10']['useful_per_slot']:.4f}. Heavy merge tax 0.90: useful {b['burst_circle_delay8_tax0_90']['useful_per_slot']:.4f}.")
    ap(f"- Steady overload λ=1.20: dump useful {b['steady_overload_dump']['useful_per_slot']:.4f}; circle useful {b['steady_overload_circle']['useful_per_slot']:.4f}; raises ceiling={b['circle_raises_steady_overload_ceiling']}.")
    ap("")
    ap("## (c) Noise dampener")
    ap("")
    ap("Sources: " + ", ".join(c["sources"]) + ".")
    ap(c["note"])
    ap(f"- SNR {c['snr_before']:.2f} -> {c['snr_after_half_noise_signal_unchanged']:.2f} (noise halved, signal unchanged). Shannon bits/symbol {c['shannon_before']:.4f} -> {c['shannon_after']:.4f}. Adds signal={c['adds_signal']}. Exceeds new Shannon={c['exceeds_new_shannon']}.")
    ap(f"- Binary useful {c['binary_useful_before']:.4f} -> {c['binary_useful_after']:.4f} (margin / fewer errors, not a new door). PAM4 {c['pam4_before']:.4f} -> {c['pam4_after']:.4f}. PAM8 {c['pam8_before']:.4f} -> {c['pam8_after']:.4f}.")
    pr = c["partial_relevance_to_endpoint_card"]
    ap(f"- Partial relevance to the endpoint-electronics leftover (card not filled): noise margin / bits per pulse under Shannon={pr['noise_margin_and_bits_per_pulse_under_shannon']}; fragility or longevity via lower error or retry stress={pr['fragility_or_longevity_via_lower_error_or_retry_stress']}; fills the card or answers the textbook questions for him={pr['fills_the_card_or_answers_the_textbook_questions_for_him']}; closes the remaining SerDes/DAC/ADC gap={pr['closes_the_remaining_serdes_dac_adc_gap']}.")
    ap("")
    ap("## Combos")
    ap("")
    ap(co["note"])
    ap(f"- Closes store-feed 1.198 / 1.258 on paper: {co['closes_store_feed_1_198_or_1_258']}. Closes CARD1 mid or best on paper: {co['closes_CARD1_mid_or_best']}.")
    ap("")
    ap("All still need bench measurement. Headlines unchanged.  was not invented.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print("A helps", a["helps_vs_baseline_when_used_in_jam"], "used", used_u := a["emergency_used_Cadd_0_40_minus_15pct_detour"]["useful_per_slot"], "painted", a["painted_helps"], "forced hurts", a["forced_detour_hurts_vs_holding_unused"])
    print("B beats dump", b["circle_beats_dump_on_burst_short_detour"], "circle", o["useful_per_slot"], "dump", d["useful_per_slot"], "ceiling", b["circle_raises_steady_overload_ceiling"])
    print("C shannon", c["shannon_before"], "->", c["shannon_after"], "pam8", c["pam8_before"], "->", c["pam8_after"])

if __name__ == "__main__":
    main()

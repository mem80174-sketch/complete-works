#!/usr/bin/env python3
"""Public-property illustrations for .

Syldrun is a control layer only. Electronics cap 32 and cable cap 20 respected
on each single path or single converter. Parallel real resources may aggregate,
and that is not a raised per-converter core and not an official leftover close.
No invented ev. No over-unity. Each pass under 100%.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve.parent
OUT_JSON = HERE / "STEP4-SIMS--2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS--2026-11-22.md"

ELECTRONICS = 32.0
CABLE = 20.0

HONESTY = {
    "illustration_only": True,
    "official_ev": False,
    "headline_moved": False,
    "raises_per_converter_conversion_rate_core": False,
    "syldrun_is_control_only": True,
    "u_at_most_1": True,
    "each_pass_under_100_percent": True,
    "recapture_at_most_unused_leftover": True,
    "no_free_capacity": True,
    "no_over_unity": True,
    "electronics_cap": ELECTRONICS,
    "cable_cap": CABLE,
    "leftovers_unchanged": {
        "path_cap": 1.167,
        "store_feed": "1.198 / generous 1.258",
        "CARD1_mid": "4.888 vs 5.000",
        "CARD1_best": "18.476 vs 21.238",
        "energy_door": "1.875 vs 2.8",
    },
}


def suite:
    # --- #205 Syldrun on codes, resolution/ENOB, jitter, any cards ---
    arrival = ELECTRONICS
    raw_code_ok = 0.90
    cal_code_ok = 0.96  # calibrate / correct already-available codes
    useful_raw_codes = min(arrival * raw_code_ok, ELECTRONICS, arrival)
    useful_cal_codes = min(arrival * cal_code_ok, ELECTRONICS, arrival)
    bits_core = 8.0
    enob_noisy = 6.0
    enob_cal = 7.2  # recover toward, not beyond, the core
    enob_cannot_invent = min(enob_cal, bits_core)
    jitter_raw = 0.85
    jitter_sched = 0.93  # avoid a known-worse window
    jitter_floor_still_there = True
    useful_jit_raw = min(arrival * jitter_raw, ELECTRONICS)
    useful_jit_sched = min(arrival * jitter_sched, ELECTRONICS)
    syl = {
        "row": 205,
        "knob": "HSYLADC1",
        "sources": [
            ": ?",
            "#205 HSYLADC1",
            "#107 / HSYLCTL1 / HSYLTIM1 control layer only, not a duplicate",
        ],
        "per_item": {
            "digital_codes": {
                "useful_raw": useful_raw_codes,
                "useful_after_calibrate_or_correct": useful_cal_codes,
                "invents_new_conversion_rate": False,
                "note": "Can map, select, or correct already-available codes. Does not invent new conversion rate.",
            },
            "resolution_and_effective_num_of_bits": {
                "core_bits": bits_core,
                "enob_noisy": enob_noisy,
                "enob_after_calibration": enob_cannot_invent,
                "adds_bits_beyond_the_core": False,
                "note": "Can help use already-available bits more cleanly. Does not add bits of true resolution beyond the converter's core (7.2 stays at or under 8.0).",
            },
            "jitter": {
                "useful_raw": useful_jit_raw,
                "useful_after_scheduling_away_from_a_worse_window": useful_jit_sched,
                "jitter_floor_removed": not jitter_floor_still_there,
                "note": "Can schedule or choose to avoid a known-worse window (useful 27.2000 -> 29.7600 of 32). Does not, by itself, remove a converter's jitter floor.",
            },
            "any_cards": {
                "invents_capacity": False,
                "note": "The same bound holds on every card: Syldrun can calibrate, schedule, correct, and choose. It invents no capacity.",
            },
        },
        "raises_per_converter_core": False,
        "verdict": "Yes, Syldrun can help as a control layer: calibrate, schedule, correct, and choose, including on ADC digital codes, resolution, effective number of bits, jitter, and on other cards. It invents no capacity and does not raise the per-converter conversion-rate core. Codes useful 28.8000 -> 30.7200 of 32. Effective bits 6.0 -> 7.2, still at or under the 8-bit core. Jitter useful 27.2000 -> 29.7600; the jitter floor remains.",
    }

    # --- #206 lens / glasses + reverse prism at converter input ---
    couple0, couple1 = 0.70, 0.88
    useful_cable0 = min(CABLE * couple0, CABLE, ELECTRONICS)
    useful_cable1 = min(CABLE * couple1, CABLE, ELECTRONICS)
    useful_end0 = min(ELECTRONICS * couple0, ELECTRONICS)
    useful_end1 = min(ELECTRONICS * couple1, ELECTRONICS)
    lens = {
        "row": 206,
        "knob": "HLENSADC1",
        "sources": [
            ": ",
            "#206 HLENSADC1",
            "#190 HREVPRISM1",
            "#202 related gatherers, not a duplicate",
        ],
        "coupling_without": couple0,
        "coupling_with_lens_or_reverse_prism": couple1,
        "useful_on_cable_cap_without": useful_cable0,
        "useful_on_cable_cap_with": useful_cable1,
        "useful_at_electronics_input_without": useful_end0,
        "useful_at_electronics_input_with": useful_end1,
        "raises_per_converter_core": False,
        "verdict": "A lens-like or glasses-like refocus, tied to the prism and reverse prism, can put more of an already-present input onto the converter (coupling 0.70 -> 0.88; useful 14.0000 -> 17.6000 under the cable cap of 20, or 22.4000 -> 28.1600 under the electronics cap of 32). That is better delivery to an unchanged core. It does not raise the per-converter conversion-rate core.",
    }

    # --- #207 larger or split ports keep wide cable through ---
    mid_wide = 40.0
    single_narrow_port = CABLE  # 20
    useful_narrow_port = min(mid_wide, single_narrow_port, ELECTRONICS)  # 20
    useful_one_large_port = min(mid_wide, mid_wide, ELECTRONICS)  # 32, electronics binds
    n_ports, split_tax = 3, 0.08
    assert split_tax > 0 and split_tax < 1
    # three real ports, each can pass up to the cable cap of 20, three real converters at 32
    agg_raw = min(mid_wide, n_ports * CABLE, n_ports * ELECTRONICS)
    agg_after_tax = agg_raw * (1.0 - split_tax)  # 40 * 0.92 = 36.8
    per_converter = agg_after_tax / n_ports
    painted = min(mid_wide, CABLE, ELECTRONICS)  # still 20
    ports = {
        "row": 207,
        "knob": "HSPLITPT1",
        "sources": [
            ": .",
            "#207 HSPLITPT1",
            "#200 HWIDECAB1",
            "#203 HJOINTSIP1",
        ],
        "mid_span_wide": mid_wide,
        "useful_if_a_single_port_stays_at_cable_cap_20": useful_narrow_port,
        "useful_if_one_real_larger_port_meets_a_single_converter": useful_one_large_port,
        "aggregate_three_real_split_ports_to_three_real_converters_after_8pct_tax": agg_after_tax,
        "useful_per_converter_in_that_split": per_converter,
        "per_converter_core_still": ELECTRONICS,
        "useful_if_ports_are_only_painted": painted,
        "raises_per_converter_core": False,
        "verdict": "A really larger port, or really multiple split ports like old red / white / yellow ends, can keep a wider cable from being pinched at one narrow joint. Single narrow port: useful 20.0000 (cable cap). One real larger port into one converter: useful 32.0000 (electronics cap binds; still one core). Three real ports into three real converters: aggregate 36.8000 after an 8% split tax, about 12.2667 per converter; each core stays 32. Painted ports stay 20.0000. This is parallel width, not a raised per-converter conversion-rate core. Official leftover headlines are not moved.",
    }

    # --- #208 larger and/or more efficient converter (direction) ---
    eta0, eta1 = 0.85, 0.92
    assert eta0 < 1 and eta1 < 1
    energy_limited_launch = 30.0  # below cap of 32
    useful_eta0 = min(energy_limited_launch * eta0, ELECTRONICS, CABLE if False else ELECTRONICS)
    useful_eta1 = min(energy_limited_launch * eta1, ELECTRONICS)
    useful_rate_enough_energy0 = min(ELECTRONICS, ELECTRONICS)
    useful_rate_enough_energy1 = min(ELECTRONICS, ELECTRONICS)
    hypothetical_larger = 48.0
    useful_if_a_real_larger_core_were_measured = min(hypothetical_larger, hypothetical_larger)
    official_until_measured = ELECTRONICS
    larger = {
        "row": 208,
        "knob": "HLARGCV1",
        "sources": [
            ": .",
            "#208 HLARGCV1",
        ],
        "eta_now": eta0,
        "eta_more_efficient": eta1,
        "useful_when_energy_limited_at_eta_0_85": useful_eta0,
        "useful_when_energy_limited_at_eta_0_92": useful_eta1,
        "useful_rate_when_energy_is_already_enough_either_eta": useful_rate_enough_energy0,
        "hypothetical_larger_core_if_measured": useful_if_a_real_larger_core_were_measured,
        "official_electronics_cap_until_measured": official_until_measured,
        "raises_per_converter_core_on_paper": False,
        "verdict": "This is a direction, not a measured new core. A more efficient converter (eta 0.85 -> 0.92, still under 100%) can raise useful only when energy was the limit (25.5000 -> 27.6000 of a 30 launch, still at or under 32). When energy is already enough, useful rate stays 32.0000. A really larger converter would help only up to its real measured resource; until then the official electronics cap stays 32. This does not, on paper, raise the per-converter conversion-rate core.",
    }

    # --- #209 totally new concept, still looking for the core ---
    newc = {
        "row": 209,
        "knob": "HNEWCV1",
        "sources": [
            ": ",
            "#209 HNEWCV1",
            "#195 / #197 / #208 related directions, not duplicates",
        ],
        "new_mechanism_invented_without_a_trace": False,
        "official_electronics_cap_unchanged": ELECTRONICS,
        "official_cable_cap_unchanged": CABLE,
        "raises_per_converter_core_on_paper": False,
        "verdict": "A direction to invent a totally new concept that would do this in spade is on the record. No brand-new mechanism with no trace to the words was added. Official caps stay 32 and 20. The owner is still looking for the core, and this row does not, by itself, supply that core.",
    }

    # --- #210 heat-assisted conversion + Syldrun divert ---
    useful_cool = ELECTRONICS
    useful_hot = 28.0  # noise and leakage
    leftover_heat = 0.20
    recap_eta = 0.25
    recap = min(leftover_heat, leftover_heat * recap_eta)
    assert recap <= leftover_heat and recap_eta < 1
    heat_as_speedup_gain = 0.0  # dishonest to claim a core-rate speedup from heat
    heat = {
        "row": 210,
        "knob": "HHEATCV1",
        "sources": [
            ": .",
            "#210 HHEATCV1",
            "#119 recapture",
            "HSYLCTL1 control only",
        ],
        "plain_answer": "For converters, heat is mostly a noise and leakage source, and thermal routes are slow. Heat can still drive recapture or a bias. Using rising or excess heat as if it were a free speed-up of the conversion-rate core is not honest. Syldrun can divert already-available leftover heat or energy to a recapture or bias path; it invents no capacity.",
        "useful_when_cool": useful_cool,
        "useful_when_the_converter_is_hotter": useful_hot,
        "leftover_heat": leftover_heat,
        "recapture": recap,
        "core_rate_gain_if_heat_is_treated_as_a_speedup": heat_as_speedup_gain,
        "raises_per_converter_core": False,
        "verdict": "Heat is mostly a noise and leakage source for converters, and thermal routes are slow. A hotter converter can hurt useful (32.0000 -> 28.0000 in this picture). Leftover heat 0.20 can still be recaptured at eta 0.25 to 0.0500, at most leftover, each pass under 100%, no over-unity; that is energy, not a faster core. Treating heat as a core-rate speed-up adds 0.0000. Syldrun may divert already-available leftover to this path or to others; it invents no capacity.",
    }

    return {
        "electronics_cap": ELECTRONICS,
        "cable_cap": CABLE,
        "syldrun_on_adc_and_any_cards": syl,
        "lens_like_refocus": lens,
        "larger_or_split_ports": ports,
        "larger_or_more_efficient_converter": larger,
        "totally_new_converter_concept": newc,
        "heat_assisted_conversion": heat,
        "any_combo_raises_per_converter_conversion_rate_core": False,
        "what_the_combos_add": "control around a core; better delivery of an already-present input; parallel width through larger or split ports; directions for a larger, more efficient, or totally new converter; and heat recapture or bias. Parallel width and bursts are not a raised per-converter core.",
        "what_remains": "The per-converter conversion-rate core itself — the mechanism that would raise how fast one converter can turn bits, waves, or other energy — remains. That leftover already lives on the issued SerDes, DAC, and ADC cards.",
        "any_idea_closes_CARD1_or_store_feed_on_paper": False,
        "any_idea_moves_official_headlines": False,
        "all_still_need_bench_measurement": True,
    }


def rnd(obj):
    if isinstance(obj, float):
        return round(obj, 6)
    if isinstance(obj, dict):
        return {k: rnd(v) for k, v in obj.items}
    if isinstance(obj, list):
        return [rnd(v) for v in obj]
    return obj


def main:
    data = suite
    doc = {
        "title": ": Syldrun, lens refocus, split ports, converter directions, heat, and the core",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": HONESTY,
        "sims": rnd(data),
        "new_gap_card_issued": False,
        "residual_stays_on_existing_serdes_dac_adc_cards": True,
    }
    OUT_JSON.write_text(json.dumps(doc, indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = []
    a = md.append
    a("#  — Syldrun, lens refocus, split ports, converter directions, heat, and the core")
    a("")
    a("Illustration only. Not official ev. No headline moved. CARD1 and CARD2 stay open.")
    a("100% the project. review is not a co-inventor. Nothing filed.")
    a("Syldrun is a control layer only. Electronics cap 32 and cable cap 20 are respected on each single path or single converter.")
    a("No combo raises the per-converter conversion-rate core. No new card is issued.")
    a("")
    for key in [
        "syldrun_on_adc_and_any_cards",
        "lens_like_refocus",
        "larger_or_split_ports",
        "larger_or_more_efficient_converter",
        "totally_new_converter_concept",
        "heat_assisted_conversion",
    ]:
        s = data[key]
        a(f"## #{s['row']} {s['knob']}")
        a("Sources: " + ", ".join(s["sources"]) + ".")
        if "plain_answer" in s:
            a("")
            a("Plain answer: " + s["plain_answer"])
            a("")
        a(s["verdict"])
        a("")
    a("## The core")
    a("Any combo raises the per-converter conversion-rate core: no.")
    a("What the combos add: " + data["what_the_combos_add"])
    a("What remains: " + data["what_remains"])
    a("")
    a("Any idea closes CARD1 or store-feed on paper: no.")
    a("Official headlines moved: no.")
    a("All still need bench measurement.  was not invented.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print("raises core", data["any_combo_raises_per_converter_conversion_rate_core"])
    print("agg ports", data["larger_or_split_ports"]["aggregate_three_real_split_ports_to_three_real_converters_after_8pct_tax"])
    print("recap", data["heat_assisted_conversion"]["recapture"])


if __name__ == "__main__":
    main

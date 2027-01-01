#!/usr/bin/env python3
"""Public-property illustrations for .

Electronics cap 32 and cable cap 20 respected on each single path or converter.
No invented ev. No over-unity. Each pass under 100%.
Syldrun is a control layer only.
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
    "supplies_per_converter_conversion_rate_core": False,
    "analog_to_digital_boundary_always_remains": True,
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


def useful_joint(duty, couple, cap=CABLE):
    u = cap * duty * couple
    return min(u, cap, ELECTRONICS)


def suite:
    # --- #211 connector combos ---
    combos = {
        "poorly_seated_baseline": useful_joint(0.80, 0.70),
        "plastic_snap_ethernet_like": useful_joint(0.97, 0.88),
        "metal_screw_on_tightened": useful_joint(0.99, 0.95),
        "metal_screw_on_left_loose": useful_joint(0.70, 0.95),
        "plastic_screw": useful_joint(0.90, 0.80),
        "metal_snap": useful_joint(0.94, 0.93),
        "mostly_plastic_with_metal_threads_for_energy": useful_joint(0.96, 0.93),
    }
    conn = {
        "row": 211,
        "knob": "HCONRET1",
        "sources": [
            ": ",
            "#211 HCONRET1",
            "#203 HJOINTSIP1",
            "#207 HSPLITPT1",
        ],
        "useful_on_cable_cap_20": combos,
        "raises_per_converter_core": False,
        "verdict": "All combos were tested for retention, contact, and loss on a cable cap of 20. A connector affects joint loss and stay-connected duty, not the conversion-rate core. Poorly seated baseline useful 11.2000. Plastic snap 17.0720. Metal screw-on, tightened, 18.8100; left loose, 13.3000. Plastic screw 14.4000 (threads can strip, contact can be worse). Metal snap 17.4840. Mostly plastic with metal threads in the energy path 17.8560. Metal in the actual energy or signal path can lower contact resistance; a loose joint still drops useful. Official caps and leftovers are unchanged.",
    }

    # --- #212 replace/remove analog ---
    noisy = 24.0
    improved = 29.5  # prism/lens + noise dampener + Syldrun cal + booster/recapture around unchanged 32
    improved = min(improved, ELECTRONICS)
    erased_claim = None  # cannot honestly erase the boundary
    analog = {
        "row": 212,
        "knob": "HANALOG1",
        "sources": [
            ": .",
            "#212 HANALOG1",
            "#195 HADCDIR1 related, not a duplicate",
            "boundary-improving rows: optical/light paths (public optical or photonic sampling standing alone is PUBLIC); #190 / #206 / #96 prism and lens; #184 noise dampener; #9 / #188 / #197 HoldGates; #205 / #107 Syldrun calibration; #195 / #119 / #210 booster and recapture",
        ],
        "plain_answer": "The physical world is analog, so some analog-to-digital boundary always remains when waves or other physical signals are taken in. Removing analog entirely is not an honest close. The already-logged rows can shrink, move, or improve that boundary: a more direct optical front using the light paths (public optical or photonic sampling standing alone is not the); the prism and lens refocus; the noise dampener; HoldGates; Syldrun calibration; and a booster with recapture. Those help delivery, noise, timing, energy, or control around the boundary. They do not erase it, and they do not, on paper, raise the per-converter conversion-rate core.",
        "useful_noisy_front_of_32": noisy,
        "useful_after_improving_the_boundary_still_at_or_under_32": improved,
        "boundary_erased": False,
        "raises_per_converter_core": False,
        "verdict": "The physical world is analog, so some analog-to-digital boundary always remains. Removing analog should not be counted as a close. Improving the boundary with the already-logged optics, prism and lens, noise dampener, HoldGates, Syldrun calibration, and booster or recapture can raise useful around an unchanged core (illustration 24.0000 -> 29.5000 of 32). The core stays 32. Official leftovers are unchanged.",
    }

    # --- #213 C-shape ---
    long_delay, long_through = 1.00, 0.80
    short_delay, short_through = 0.70, 0.90
    tight_through = 0.72
    useful_long = min(CABLE * long_through, CABLE, ELECTRONICS)
    useful_short = min(CABLE * short_through, CABLE, ELECTRONICS)
    useful_tight = min(CABLE * tight_through, CABLE, ELECTRONICS)
    cshape = {
        "row": 213,
        "knob": "HCSHAPE1",
        "sources": [
            ": .",
            "#213 HCSHAPE1",
            "#189 HNOMOVE1 related, not a duplicate",
        ],
        "delay_long_mechanical": long_delay,
        "delay_short_c": short_delay,
        "useful_long_path": useful_long,
        "useful_short_well_guided_c": useful_short,
        "useful_tight_c_with_bend_loss": useful_tight,
        "raises_per_converter_core": False,
        "verdict": "A really shorter, well-guided C-shaped in/out path with no moving parts can cut delay (1.00 -> 0.70) and loss (useful 16.0000 -> 18.0000 under the cable cap of 20). That is a geometry gain, not a raised conversion-rate core. A tight C can add bend loss (useful 14.4000) and can hurt. Official leftovers are unchanged.",
    }

    # --- #214 CPU core in these 3 ---
    arrival = ELECTRONICS
    raw_codes, cal_codes = 0.90, 0.96
    useful_raw = min(arrival * raw_codes, ELECTRONICS)
    useful_cpu_control = min(arrival * cal_codes, ELECTRONICS)
    wave_to_bit_from_cpu_alone = 0.0
    cpu = {
        "row": 214,
        "knob": "HCPU3IN1",
        "sources": [
            ": ?",
            "#214 HCPU3IN1",
            "#36 CPU plus core and qubits",
            "#138 hypervisor on that CPU core",
            "#139 virtual or software-defined logical cores",
            "#140 hybrid of those, Syldrun control only",
        ],
        "useful_digital_control_without_that_core_help": useful_raw,
        "useful_with_cpu_or_syldrun_on_the_digital_side": useful_cpu_control,
        "added_wave_to_bit_conversion_rate_from_the_cpu_alone": wave_to_bit_from_cpu_alone,
        "supplies_per_converter_conversion_rate_core": False,
        "verdict": "Yes, the CPU core — the only core the owner says on record — and a modified version can be used in SerDes, DAC, and ADC on the digital and control side (codes, scheduling, calibration, compute). Illustration: useful 28.8000 -> 30.7200 of 32 from cleaner digital use. The CPU alone adds 0.0000 wave-to-bit conversion rate. It does not, by itself, supply the per-converter conversion-rate core. A modified CPU is still a digital or control core unless a real conversion mechanism is also present. Citing #36, #138, #139, and #140.",
    }

    # --- #215 new new analog combo ---
    couple = 0.88
    useful_cable = min(CABLE * couple, CABLE, ELECTRONICS)
    useful_end = min(ELECTRONICS * 0.92, ELECTRONICS)  # improved boundary, still under 32
    leftover, recap_eta = 0.20, 0.25
    recap = min(leftover, leftover * recap_eta)
    newa = {
        "row": 215,
        "knob": "HNEWANLG1",
        "sources": [
            ": .",
            "#215 HNEWANLG1",
            "#212 HANALOG1",
            "#190 / #206 / #96",
            "#184",
            "#9 / #188 / #197",
            "#205 / #107",
            "#195 / #119 / #210",
            "#214 / #36 digital side",
        ],
        "useful_on_cable_with_better_front": useful_cable,
        "useful_at_electronics_with_improved_boundary": useful_end,
        "recapture_of_leftover_0_20_at_eta_0_25": recap,
        "boundary_erased": False,
        "supplies_per_converter_conversion_rate_core": False,
        "verdict": "Combining already-logged optics, prism and lens, noise dampener, HoldGates, Syldrun calibration, booster or recapture, and the CPU on the digital side can help a 'new new analog' front that takes in waves and emits bits: better delivery under the cable cap (useful 17.6000 of 20 at coupling 0.88) and a cleaner boundary under the electronics cap (useful 29.4400 of 32), plus recapture 0.0500 of leftover 0.20. Some analog-to-digital boundary remains. This combination does not, on paper, supply the per-converter conversion-rate core.",
    }

    return {
        "electronics_cap": ELECTRONICS,
        "cable_cap": CABLE,
        "connector_retention_combos": conn,
        "replace_or_remove_analog": analog,
        "c_shape_in_out": cshape,
        "cpu_core_in_these_3": cpu,
        "new_new_analog_front": newa,
        "any_combo_supplies_per_converter_conversion_rate_core": False,
        "what_remains": "The per-converter conversion-rate core itself — the mechanism that would raise how fast one converter can turn incoming waves or other physical signals into outgoing bits — remains. The physical world's analog-to-digital boundary also remains, even if it is shrunk, moved, or improved. That leftover already lives on the issued SerDes, DAC, and ADC cards.",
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
        "title": ": connector combos, analog boundary, C-shape, CPU core, and a new-new-analog front",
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
    a("#  — connectors, analog boundary, C-shape, CPU core, and a new-new-analog front")
    a("")
    a("Illustration only. Not official ev. No headline moved. CARD1 and CARD2 stay open.")
    a("100% the project. review is not a co-inventor. Nothing filed.")
    a("Syldrun is a control layer only. Electronics cap 32 and cable cap 20 are respected.")
    a("No combo supplies the per-converter conversion-rate core. No new card is issued.")
    a("")
    for key in [
        "connector_retention_combos",
        "replace_or_remove_analog",
        "c_shape_in_out",
        "cpu_core_in_these_3",
        "new_new_analog_front",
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
    a("Any combo supplies the per-converter conversion-rate core: no.")
    a("What remains: " + data["what_remains"])
    a("")
    a("Any idea closes CARD1 or store-feed on paper: no.")
    a("Official headlines moved: no.")
    a("All still need bench measurement.  was not invented.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print("combos", data["connector_retention_combos"]["useful_on_cable_cap_20"])
    print("supplies core", data["any_combo_supplies_per_converter_conversion_rate_core"])


if __name__ == "__main__":
    main

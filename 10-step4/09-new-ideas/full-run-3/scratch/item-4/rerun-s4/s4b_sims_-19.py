#!/usr/bin/env python3
"""Public-property illustrations for  / .

ADC is included in both combos (). Diodes in all combos.
Electronics cap 32 and cable cap 20 respected.
Virtual energy invents no capacity. Any boost is real stored or recaptured energy.
No invented ev. No over-unity. Each pass under 100%.
Syldrun is a control layer only.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve.parent
OUT_JSON = HERE / "STEP4-SIMS---2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS---2026-11-22.md"

ELECTRONICS = 32.0
CABLE = 20.0
DIODE_PASS = 0.98

HONESTY = {
    "illustration_only": True,
    "official_ev": False,
    "headline_moved": False,
    "supplies_per_converter_conversion_rate_core": False,
    "adc_included_in_both_combos": True,
    "virtual_energy_is_not_real_energy": True,
    "diodes_in_all_combos": True,
    "diodes_invent_no_capacity": True,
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


def with_diode(useful, cap):
    assert DIODE_PASS < 1.0
    return min(useful * DIODE_PASS, cap, ELECTRONICS)


def suite:
    # --- #223 virtual/digital cores and energy, including ADC ---
    arrival = ELECTRONICS
    raw_ok, precomp_ok = 0.85, 0.93  # digital pre-compensate / correct already-present
    useful_raw = with_diode(min(arrival * raw_ok, ELECTRONICS), ELECTRONICS)
    useful_pre = with_diode(min(arrival * precomp_ok, ELECTRONICS), ELECTRONICS)
    virtual_energy_added = 0.0
    leftover = 0.20
    recap_eta = 0.25
    recap = min(leftover, leftover * recap_eta)
    # real stored reserve dispatched as emergency boost, still under cap
    reserve = 4.0
    sagging = 24.0
    with_real_boost = with_diode(min(sagging + reserve, ELECTRONICS), ELECTRONICS)
    with_virtual_boost = with_diode(min(sagging + virtual_energy_added, ELECTRONICS), ELECTRONICS)
    virt = {
        "row": 223,
        "knob": "HVIRTBST1",
        "sources": [
            ": .",
            ": Include adc which prob is already",
            "#223 HVIRTBST1",
            "#139 / #138 / #140 / #36",
            "#107 / #205 control only",
            "#150 related digital or visual power direction, not a duplicate",
            "#182 related emergency lanes as real resource, not a duplicate",
        ],
        "plain_answer": "Virtual or digital cores can compute, predict, pre-compensate (as in public pre-emphasis or digital correction), and schedule real stored reserves. 'Virtual energy' is not real energy and invents no capacity. Any boost, including an emergency boost, must come from real stored or recaptured energy. That bound holds on SerDes, DAC, and ADC.",
        "useful_digital_raw_of_32": useful_raw,
        "useful_after_digital_precompensation_of_32": useful_pre,
        "capacity_invented_by_virtual_energy": virtual_energy_added,
        "recapture_of_leftover_0_20_at_eta_0_25": recap,
        "useful_sagging_plus_virtual_boost": with_virtual_boost,
        "useful_sagging_plus_real_stored_reserve_4": with_real_boost,
        "applies_to": ["SerDes", "DAC", "ADC"],
        "raises_per_converter_core": False,
        "adc_verdict": "On ADC, virtual or digital cores can help the digital and control side: codes, prediction, pre-compensation, and scheduling of real reserves (useful 26.6560 -> 29.1648 of 32 after the diode pass from cleaner digital use). Virtual energy adds 0.0000. A real stored reserve of 4 can raise a sagging 24 toward the cap (27.4400 after the diode pass, still at or under 32). That is not a raised ADC conversion-rate core.",
        "serdes_verdict": "On SerDes, the same bound holds: digital pre-compensation and scheduling can help margin around an unchanged core; virtual energy invents no capacity; a real reserve can emergency-boost only up to real stored or recaptured energy, still at or under the caps.",
        "dac_verdict": "On DAC, the same bound holds. Non-fading inner values can be scheduled or pre-compensated digitally; that does not invent energy and does not raise the DAC conversion-rate core.",
        "verdict": "Yes, Syldrun's virtual and digital cores can offset or compensate as computation, prediction, pre-compensation, and scheduling, including on ADC, SerDes, and DAC. 'Virtual energy' is not real energy and invents no capacity (0.0000 added). Recapture of leftover 0.20 at eta 0.25 is 0.0500, at most leftover. A real stored reserve of 4 can emergency-boost a sagging 24 to 27.4400 of 32 after the diode pass. The per-converter conversion-rate core is not supplied on SerDes, DAC, or ADC.",
    }

    # --- #224 fade-capsule, SerDes+DAC+ADC, distance-dependent timing ---
    bare = {"short": 0.90, "mid": 0.70, "far": 0.50}
    # fixed heavy shell f=0.20, protected fade better
    f_fixed = 0.20
    prot = {"short": 0.98, "mid": 0.90, "far": 0.85}
    cap_fixed = {k: (1.0 - f_fixed) * prot[k] for k in bare}
    # too-heavy shell can hurt
    f_heavy = 0.60
    prot_heavy = {"short": 0.99, "mid": 0.96, "far": 0.95}
    cap_heavy = {k: (1.0 - f_heavy) * prot_heavy[k] for k in bare}
    # distance-adaptive: f=0 on short, f=0.15 mid, f=0.20 far
    f_ad = {"short": 0.00, "mid": 0.15, "far": 0.20}
    prot_ad = {"short": 0.90, "mid": 0.88, "far": 0.85}  # short uses bare-like protection when f=0
    # when f=0, through is just bare
    cap_ad = {}
    for k in bare:
        if f_ad[k] <= 0:
            cap_ad[k] = bare[k]
        else:
            cap_ad[k] = (1.0 - f_ad[k]) * prot_ad[k]

    def u_c(through):
        return with_diode(min(CABLE * through, CABLE, ELECTRONICS), CABLE)

    def u_e(through):
        return with_diode(min(ELECTRONICS * through, ELECTRONICS), ELECTRONICS)

    capsu = {
        "row": 224,
        "knob": "HCAPSULE1",
        "sources": [
            ": .",
            ": Include adc which prob is already",
            "#224 HCAPSULE1",
            "#191 HEBITRS1 energy-per-bit / fade compensation, related not a duplicate",
            "#192 HSERCOMB1",
            "#185 HTIMGRD1 timing guard",
            "#194 HVOLSER1 volley",
            "HoldGates #9 / #188 / #197 store-and-release of a payload",
            "HSYLCTL1 schedule only",
            "Public cousins standing alone: encapsulation or framing, pre-emphasis, FEC overhead, distance-adaptive equalization (PCAPSULE1)",
        ],
        "bare_through": bare,
        "fixed_shell_0_20_through": cap_fixed,
        "heavy_shell_0_60_through": cap_heavy,
        "distance_adaptive_through": cap_ad,
        "useful_on_cable_cap_20": {
            "bare_short": u_c(bare["short"]),
            "bare_mid": u_c(bare["mid"]),
            "bare_far": u_c(bare["far"]),
            "fixed_shell_short": u_c(cap_fixed["short"]),
            "fixed_shell_mid": u_c(cap_fixed["mid"]),
            "fixed_shell_far": u_c(cap_fixed["far"]),
            "heavy_shell_far": u_c(cap_heavy["far"]),
            "adaptive_short": u_c(cap_ad["short"]),
            "adaptive_mid": u_c(cap_ad["mid"]),
            "adaptive_far": u_c(cap_ad["far"]),
        },
        "overhead_fixed_shell": f_fixed,
        "applies_to": ["SerDes", "DAC", "ADC"],
        "raises_per_converter_core": False,
        "serdes_verdict": "On SerDes (fading bits), a fade-capsule is most natural: the outer layer is allowed to fade so the inner symbols can arrive closer to full strength. Far useful under the cable cap of 20, after the diode pass: bare 9.8000; fixed 20% shell 13.3280; heavy 60% shell 7.4480 (can hurt); distance-adaptive 13.3280, while short stays at bare 17.6400 if the shell is not wasted on a short run.",
        "dac_verdict": "On DAC (non-fading), the inner payload is the non-fading part and the outer layer is the sacrificial fade. That can protect a DAC-shaped payload on a fading path at a real overhead cost. It does not raise the DAC conversion-rate core.",
        "adc_verdict": "On ADC, a capsule that arrives closer to full strength can improve the wave or charge presented to the ADC input (better margin, possibly cleaner effective bits around an unchanged core). Far useful at the electronics cap of 32, after the diode pass: bare 15.6800; fixed 20% shell 21.3248; heavy 60% shell 11.9168 (can hurt); distance-adaptive 21.3248, with short left at bare 28.2240 if the shell is reserved for longer runs. That is input-margin help, not a raised ADC conversion-rate core.",
        "verdict": "A fade-capsule can help margin and reach at a real overhead cost, including when SerDes, DAC, and ADC are combined, and when fade timing depends on distance. Public cousins, standing alone not the, are encapsulation or framing, pre-emphasis, FEC overhead, and distance-adaptive equalization. Already-logged HoldGates, volley, timing guard, Syldrun, and energy-per-bit right-sizing can store, stagger, space, schedule, and size the shell and payload; they do not invent a faster core. A fixed shell can help far and can hurt short or if the shell is too heavy. Distance-adaptive timing avoids wasting shell on a short run. This is path-and-margin, not a supplied conversion-rate core, on SerDes, DAC, or ADC.",
    }

    return {
        "electronics_cap": ELECTRONICS,
        "cable_cap": CABLE,
        "standing_diode_pass": DIODE_PASS,
        "virtual_digital_boost": virt,
        "fade_capsule": capsu,
        "any_combo_supplies_per_converter_conversion_rate_core": False,
        "adc_included": True,
        "what_remains": "The per-converter conversion-rate core itself remains, on SerDes, DAC, and ADC. Virtual or digital cores help the digital and control side and can dispatch real reserves; they invent no energy. A fade-capsule can help margin and reach at a real overhead cost; that is not a faster core. That leftover already lives on the issued SerDes, DAC, and ADC cards.",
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
    # refresh capsule cable numbers into verdicts already written with planned figures; verify
    u = data["fade_capsule"]["useful_on_cable_cap_20"]
    doc = {
        "title": " / : virtual/digital boost and fade-capsule, including ADC",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": HONESTY,
        "sims": rnd(data),
        "new_leftover_solving_card_issued": False,
        "residual_stays_on_existing_serdes_dac_adc_cards": True,
    }
    OUT_JSON.write_text(json.dumps(doc, indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = []
    a = md.append
    a("#  /  — virtual or digital boost, and a fade-capsule, including ADC")
    a("")
    a("Illustration only. Not official ev. No headline moved. CARD1 and CARD2 stay open.")
    a("100% the project. review is not a co-inventor. Nothing filed.")
    a("Syldrun is a control layer only. Electronics cap 32 and cable cap 20 are respected.")
    a("Diodes are in every combo (standing rule) and invent no capacity. ADC is included in both combos ().")
    a("No combo supplies the per-converter conversion-rate core. No new leftover-solving card is issued.")
    a("")
    a("## #223 HVIRTBST1 — virtual and digital cores or energy")
    a("Sources: " + ", ".join(data["virtual_digital_boost"]["sources"]) + ".")
    a("")
    a("Plain answer: " + data["virtual_digital_boost"]["plain_answer"])
    a("")
    a(data["virtual_digital_boost"]["verdict"])
    a("- SerDes: " + data["virtual_digital_boost"]["serdes_verdict"])
    a("- DAC: " + data["virtual_digital_boost"]["dac_verdict"])
    a("- ADC: " + data["virtual_digital_boost"]["adc_verdict"])
    a("")
    a("## #224 HCAPSULE1 — fade-capsule, SerDes + DAC + ADC")
    a("Sources: " + ", ".join(data["fade_capsule"]["sources"]) + ".")
    a(data["fade_capsule"]["verdict"])
    a("- SerDes: " + data["fade_capsule"]["serdes_verdict"])
    a("- DAC: " + data["fade_capsule"]["dac_verdict"])
    a("- ADC: " + data["fade_capsule"]["adc_verdict"])
    a("")
    a("Cable-cap useful after the diode pass, for the record: " + json.dumps(rnd(u), indent=2))
    a("")
    a("## The core")
    a("Any combo supplies the per-converter conversion-rate core, including on ADC: no.")
    a("What remains: " + data["what_remains"])
    a("")
    a("Any idea closes CARD1 or store-feed on paper: no.")
    a("Official headlines moved: no.")
    a("All still need bench measurement.  was not invented.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print("virtual raw/pre", data["virtual_digital_boost"]["useful_digital_raw_of_32"], data["virtual_digital_boost"]["useful_after_digital_precompensation_of_32"])
    print("virtual boost", data["virtual_digital_boost"]["useful_sagging_plus_virtual_boost"], "real", data["virtual_digital_boost"]["useful_sagging_plus_real_stored_reserve_4"])
    print("recap", data["virtual_digital_boost"]["recapture_of_leftover_0_20_at_eta_0_25"])
    print("capsule cable", rnd(u))
    print("adc far elec", with_diode(min(ELECTRONICS * 0.50, ELECTRONICS), ELECTRONICS), with_diode(min(ELECTRONICS * capsu["fixed_shell_0_20_through"]["far"], ELECTRONICS), ELECTRONICS))
    print("supplies core", False)


if __name__ == "__main__":
    main

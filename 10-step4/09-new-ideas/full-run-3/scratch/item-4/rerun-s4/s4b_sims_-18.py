#!/usr/bin/env python3
"""Public-property illustrations for  / .

Electronics cap 32 and cable cap 20 respected.
Diodes are included in every combo (standing rule); they invent no capacity.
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
DIODE_PASS = 0.98  # public diode in every combo; pass under 100%; invents no capacity

HONESTY = {
    "illustration_only": True,
    "official_ev": False,
    "headline_moved": False,
    "supplies_per_converter_conversion_rate_core": False,
    "core_is_separate_from_converter": True,
    "analog_to_digital_boundary_always_remains": True,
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
    return min(useful * DIODE_PASS, cap, ELECTRONICS, CABLE if cap == CABLE else ELECTRONICS)


def suite:
    # #216 prism / optics / lens converter combo
    couple0, couple1, insert_loss = 0.70, 0.88, 0.10
    through_prism = couple1 * (1.0 - insert_loss)
    u0 = min(CABLE * couple0, CABLE, ELECTRONICS)
    u1 = min(CABLE * through_prism, CABLE, ELECTRONICS)
    prism = {
        "row": 216,
        "knob": "HPRISMCV1",
        "sources": [": .", "#216 HPRISMCV1", "#96 / #190 / #206 / #7 related, not duplicates"],
        "useful_plain_delivery": with_diode(u0, CABLE),
        "useful_with_prism_or_lens_combo_after_insertion_loss_and_diode": with_diode(u1, CABLE),
        "raises_per_converter_core": False,
        "verdict": "A prism, optic, or lens combo can improve delivery (coupling 0.70, or 0.88 with 10% insertion loss). With the standing diode pass of 0.98, useful is 13.7200 without the combo and 15.5232 with it, under the cable cap of 20. That is a front or path help, not a supplied conversion-rate core.",
    }

    # #217 thin pins measure and meter
    launch_wrong, launch_right = 40.0, 30.0  # too much vs right-sized, energy side
    # when energy-limited on electronics: right-sizing can raise useful toward cap, never past
    eta = 0.85
    u_wrong = min(ELECTRONICS * 0.80, ELECTRONICS)  # waste / heat tax when amounts are wrong
    u_right = min(ELECTRONICS * 0.92, ELECTRONICS)  # better metering of already-available energy
    sense_tax = 0.02
    u_metered = u_right * (1.0 - sense_tax)
    pins = {
        "row": 217,
        "knob": "HTHINPIN1",
        "sources": [": .", "#217 HTHINPIN1", "#176 / #191 related, not duplicates"],
        "useful_when_amounts_are_wrong": with_diode(u_wrong, ELECTRONICS),
        "useful_when_metered_right_minus_2pct_sense_tax": with_diode(u_metered, ELECTRONICS),
        "raises_per_converter_core": False,
        "verdict": "Stationed thin conducting or redirecting pins can measure and meter already-present amounts. Wrong amounts useful 25.0880 of 32 after the diode pass; right-sized with a 2% sense tax 28.1190 of 32 after the diode pass. Metering does not invent capacity and does not supply the conversion-rate core.",
    }

    # #218 photodiodes and diodes in all combos
    qe = 0.80  # quantum efficiency under 100%
    optical_in = CABLE
    electrical = optical_in * qe  # still a physical / usually analog current
    u_pd = min(electrical, CABLE, ELECTRONICS)
    phot = {
        "row": 218,
        "knob": "HDIODALL1",
        "sources": [": .", "#218 HDIODALL1", "HPDTEL1 / HNEWPD1 related directions, not duplicates"],
        "quantum_efficiency": qe,
        "useful_after_photodiode_and_standing_diode_pass": with_diode(u_pd, CABLE),
        "leaves_usually_analog_electrical_signal": True,
        "diodes_in_every_combo_invent_capacity": False,
        "raises_per_converter_core": False,
        "verdict": "A photodiode can turn incoming light into electrical current at a pass under 100% (illustration QE 0.80). After the standing diode pass, useful is 15.6800 under the cable cap of 20. That current is still a physical, usually analog, signal, so some analog-to-digital boundary remains. Putting diodes in every combo invents no capacity and does not supply the conversion-rate core.",
    }

    # #219 output re-form
    arrived = 18.0
    reform_eta = 0.90
    u_ref = min(arrived * reform_eta, CABLE, ELECTRONICS)
    reform = {
        "row": 219,
        "knob": "HREFORM1",
        "sources": [": .", "#219 HREFORM1"],
        "arrived": arrived,
        "reform_eta": reform_eta,
        "useful_after_reform_and_diode": with_diode(u_ref, CABLE),
        "raises_per_converter_core": False,
        "verdict": "An output can re-form what already arrived, at a pass under 100% (eta 0.90). Useful 15.8760 of a 18 arrival under the cable cap, after the diode pass. The owner is unsure how to actually make them change forms. Re-forming is not, on paper, a supplied conversion-rate core.",
    }

    # #220 foam / gel around convertings
    couple_air, couple_gel = 0.70, 0.80
    u_air = min(CABLE * couple_air, CABLE)
    u_gel = min(CABLE * couple_gel, CABLE)
    foam = {
        "row": 220,
        "knob": "HFOAMGEL1",
        "sources": [": .", "#220 HFOAMGEL1", "#30 / #189 related, not duplicates"],
        "useful_without_foam_or_gel": with_diode(u_air, CABLE),
        "useful_if_foam_or_gel_actually_improves_coupling": with_diode(u_gel, CABLE),
        "raises_per_converter_core": False,
        "verdict": "A foam or gel can couple or hold a path around a converter. If it actually improves coupling 0.70 -> 0.80, useful after the diode pass is 13.7200 -> 15.6800 under the cable cap of 20. A material around a converter is not, by itself, the form-change mechanism or the conversion-rate core.",
    }

    # #221 type-entry filter; remainder converted
    sorted_frac, conv_eta = 0.70, 0.85
    remainder = 1.0 - sorted_frac
    through = sorted_frac + remainder * conv_eta  # 0.70 + 0.30*0.85 = 0.955
    assert conv_eta < 1
    u_unfiltered = min(CABLE * 0.80, CABLE)  # mixed types interfere some
    u_typed = min(CABLE * through, CABLE)
    typ = {
        "row": 221,
        "knob": "HTYPEENT1",
        "sources": [": .", "#221 HTYPEENT1"],
        "sorted_fraction": sorted_frac,
        "remainder_conversion_eta": conv_eta,
        "useful_mixed_without_sorting": with_diode(u_unfiltered, CABLE),
        "useful_with_type_entry_and_remainder_conversion": with_diode(u_typed, CABLE),
        "raises_per_converter_core": False,
        "verdict": "Designated entry spots can sort already-present types. What does not enter still needs a real conversion pass under 100% (eta 0.85 on the 0.30 remainder). Useful after the diode pass: mixed 15.6800, or 18.7180 if sorting plus remainder conversion actually works, under the cable cap of 20. Filtering is not a supplied conversion-rate core.",
    }

    # #222 less / improved analog
    noisy, improved = 24.0, 29.5
    lessa = {
        "row": 222,
        "knob": "HLESSANL1",
        "sources": [": . .", "#222 HLESSANL1", "#212 / #215 related, not duplicates"],
        "useful_noisy_analog_front": with_diode(noisy, ELECTRONICS),
        "useful_if_less_or_improved_analog_shrinks_the_boundary": with_diode(improved, ELECTRONICS),
        "boundary_erased": False,
        "core_is_separate_from_converter": True,
        "raises_per_converter_core": False,
        "verdict": "Using less analog, or improving it, can shrink or improve the boundary (useful 23.5200 -> 28.9100 of 32 after the diode pass). Some analog-to-digital boundary remains. The core is separate from the converter as a whole. This direction does not, on paper, supply the conversion-rate core.",
    }

    # stacked combo of  ideas + diode rule, still under caps, core unraised
    # take improved delivery * type sort * reform, then diode already in with_diode
    stack_through = through_prism * through * reform_eta
    u_stack_cable = min(CABLE * stack_through, CABLE, ELECTRONICS)
    u_stack_el = min(improved, ELECTRONICS)
    stack = {
        "sources": ["#216-#222 plus standing diode rule #218", "already-logged optics, meters, photodiodes, materials"],
        "useful_on_cable_after_stacked_front_and_diode": with_diode(u_stack_cable, CABLE),
        "useful_at_electronics_with_improved_analog_and_diode": with_diode(u_stack_el, ELECTRONICS),
        "supplies_per_converter_conversion_rate_core": False,
        "note": "A stacked front, filter, re-form, and improved analog, with diodes in the combo, still stays at or under the caps (cable illustration after diode; electronics 28.9100 of 32). The conversion-rate core is not supplied.",
    }

    return {
        "electronics_cap": ELECTRONICS,
        "cable_cap": CABLE,
        "standing_diode_pass": DIODE_PASS,
        "prism_optics_lens_converter": prism,
        "thin_metering_pins": pins,
        "photodiodes_and_diodes_in_all_combos": phot,
        "output_reform": reform,
        "foam_or_gel": foam,
        "type_entry_filter": typ,
        "less_or_improved_analog": lessa,
        "stacked_combo": stack,
        "any_combo_supplies_per_converter_conversion_rate_core": False,
        "what_remains": "The per-converter conversion-rate core itself — the part inside a converter that sets how fast form actually changes — remains. The converter as a whole is not that core. Some analog-to-digital boundary also remains. That leftover already lives on the issued SerDes, DAC, and ADC cards.",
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
    # fix pin numbers in verdict after compute
    p = data["thin_metering_pins"]
    p["verdict"] = (
        f"Stationed thin conducting or redirecting pins can measure and meter already-present amounts. "
        f"Wrong amounts useful {p['useful_when_amounts_are_wrong']:.4f} of 32 after the diode pass; "
        f"right-sized with a 2% sense tax {p['useful_when_metered_right_minus_2pct_sense_tax']:.4f} of 32 after the diode pass. "
        f"Metering does not invent capacity and does not supply the conversion-rate core."
    )
    doc = {
        "title": " / : prism/lens converter, pins, diodes, re-form, foam, type-entry, less analog",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": HONESTY,
        "sims": rnd(data),
        "new_leftover_solving_card_issued": False,
        "converter_process_card_is_teaching_only": True,
        "residual_stays_on_existing_serdes_dac_adc_cards": True,
    }
    OUT_JSON.write_text(json.dumps(doc, indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = []
    a = md.append
    a("#  /  — prism/lens converter, pins, diodes, re-form, foam, type-entry, less analog")
    a("")
    a("Illustration only. Not official ev. No headline moved. CARD1 and CARD2 stay open.")
    a("100% the project. review is not a co-inventor. Nothing filed.")
    a("Syldrun is a control layer only. Electronics cap 32 and cable cap 20 are respected.")
    a("Diodes are in every combo (standing rule) and invent no capacity.")
    a("No combo supplies the per-converter conversion-rate core. The core is separate from the converter as a whole.")
    a(" process card is teaching only. No new leftover-solving card is issued.")
    a("")
    for key in [
        "prism_optics_lens_converter",
        "thin_metering_pins",
        "photodiodes_and_diodes_in_all_combos",
        "output_reform",
        "foam_or_gel",
        "type_entry_filter",
        "less_or_improved_analog",
    ]:
        s = data[key]
        a(f"## #{s['row']} {s['knob']}")
        a("Sources: " + ", ".join(s["sources"]) + ".")
        a(s["verdict"])
        a("")
    a("## Stacked combo")
    a(data["stacked_combo"]["note"])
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
    print("supplies core", data["any_combo_supplies_per_converter_conversion_rate_core"])
    print("prism", data["prism_optics_lens_converter"]["useful_with_prism_or_lens_combo_after_insertion_loss_and_diode"])
    print("pins right", data["thin_metering_pins"]["useful_when_metered_right_minus_2pct_sense_tax"])
    print("pd", data["photodiodes_and_diodes_in_all_combos"]["useful_after_photodiode_and_standing_diode_pass"])
    print("stack cable", data["stacked_combo"]["useful_on_cable_after_stacked_front_and_diode"])


if __name__ == "__main__":
    main

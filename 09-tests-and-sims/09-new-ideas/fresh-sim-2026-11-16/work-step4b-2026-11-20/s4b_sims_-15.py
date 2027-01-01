#!/usr/bin/env python3
"""Public-property illustrations for  (and  is a claiming note, not a sim).

Diodes in all combos. Electronics cap 32 and cable cap 20 respected.
Moving-parts conflict with #189 noted. No invented ev(). No over-unity.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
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
    "moving_parts_conflict_with_189": True,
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


def rnd(obj):
    if isinstance(obj, float):
        return round(obj, 6)
    if isinstance(obj, dict):
        return {k: rnd(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [rnd(v) for v in obj]
    return obj


def main():
    # Tiny switches: poorly gated path vs clean electronic switch vs slow mechanical wall switch
    ungated_leak = with_diode(CABLE * 0.70, CABLE)          # leaky always-partly-on
    elec_switch = with_diode(CABLE * 0.95, CABLE)           # solid-state, no moving parts
    mech_switch = with_diode(CABLE * 0.93 * 0.85, CABLE)    # mechanical: slightly better contact but duty lost to slow throw

    # Filaments: modest bias vs too much heat (mirrors prior heat honesty)
    no_fil = with_diode(ELECTRONICS, ELECTRONICS)
    modest_fil = with_diode(ELECTRONICS * 0.97, ELECTRONICS)  # small insertion, small bias, still under cap
    hot_fil = with_diode(ELECTRONICS * 0.875, ELECTRONICS)    # hotter: noise/leakage, useful falls (32->28 before diode was prior)
    leftover = 0.20
    recap = leftover * 0.25  # 0.05, at most leftover

    # Piano / keys / strings for analog: baseline analog vs electronic switched analog vs mechanical piano action
    analog_base = with_diode(24.0, ELECTRONICS)
    switched_analog = with_diode(29.5, ELECTRONICS)  # discrete selection / robustness, electronic, no moving parts
    piano_mech = with_diode(24.0 * 0.70, ELECTRONICS)  # mechanical action slower; settling/ringing hurts rate
    resonant_no_move = with_diode(26.5, ELECTRONICS)  # no-moving-parts resonator/delay: modest robustness, not a faster core

    # Fuse box with buttons: protection, not a multiplier. Button vs toggle is actuation.
    unprotected_fault_useful = with_diode(12.0, CABLE)  # a fault takes a path down
    fused_saved = with_diode(18.0, CABLE)               # protection isolates the fault; remaining path continues, still under cap
    button_vs_toggle = fused_saved  # same useful; actuation style is not a rate gain
    fused_as_multiplier = 18.0 * 1.0  # honest: no multiplier; stays 18 before diode already applied above

    # Spark plug / igniter: start a burst from real stored reserve, invents no energy
    stored = 4.0
    spark_eta = 0.90
    started = with_diode(min(stored * spark_eta, ELECTRONICS), ELECTRONICS)  # 3.528 of a 4 store
    spark_invented = 0.0
    # a converter already running is not made faster by a spark; it can start a pulse
    running = with_diode(ELECTRONICS, ELECTRONICS)

    # Vehicle mechanics applied: start + protect + gear (schedule), no capacity invented
    unorganized = with_diode(ELECTRONICS * 0.85, ELECTRONICS)
    organized = with_diode(ELECTRONICS * 0.93, ELECTRONICS)  # start, shift, protect — control/organization around an unchanged core

    data = {
        "tiny_switches": {
            "row": 226, "knob": "HTINYSW1",
            "moving_parts_conflict_with_189_if_mechanical": True,
            "useful_leaky_ungated_of_20": ungated_leak,
            "useful_solid_state_switch_of_20": elec_switch,
            "useful_mechanical_wall_switch_slow_throw_of_20": mech_switch,
            "raises_core": False,
        },
        "filaments_anywhere": {
            "row": 227, "knob": "HFILANY1",
            "useful_no_filament_of_32": no_fil,
            "useful_modest_filament_of_32": modest_fil,
            "useful_too_hot_filament_of_32": hot_fil,
            "recapture_of_leftover_0_20_at_eta_0_25": recap,
            "raises_core": False,
        },
        "piano_keys_and_strings_analog": {
            "row": 228, "knob": "HPIANO1",
            "moving_parts_conflict_with_189_if_literal_piano": True,
            "useful_analog_baseline_of_32": analog_base,
            "useful_electronic_switched_analog_of_32": switched_analog,
            "useful_mechanical_piano_action_of_32": piano_mech,
            "useful_no_moving_parts_resonator_of_32": resonant_no_move,
            "faster_is_not_automatic": True,
            "raises_core": False,
        },
        "fuse_box_with_buttons": {
            "row": 229, "knob": "HBTNBOX1",
            "moving_parts_conflict_with_189_if_mechanical_button": True,
            "useful_unprotected_fault_of_20": unprotected_fault_useful,
            "useful_fused_isolated_fault_of_20": fused_saved,
            "useful_buttons_instead_of_toggles_of_20": button_vs_toggle,
            "protection_not_a_multiplier": True,
            "raises_core": False,
        },
        "sparkplug_and_igniter": {
            "row": 230, "knob": "HSPARK1",
            "useful_started_burst_from_real_store_4_of_32": started,
            "capacity_invented_by_the_spark": spark_invented,
            "useful_already_running_converter_still_of_32": running,
            "raises_core": False,
        },
        "vehicle_mechanics_across_everything": {
            "row": 231, "knob": "HVEHMEC1",
            "moving_parts_conflict_with_189_if_literal_vehicle_parts": True,
            "useful_unorganized_of_32": unorganized,
            "useful_organized_start_shift_protect_of_32": organized,
            "raises_core": False,
        },
        "any_combo_supplies_per_converter_conversion_rate_core": False,
        "_is_a_claiming_note_not_a_sim": True,
        "what_remains": "The per-converter conversion-rate core itself remains, on SerDes, DAC, and ADC, and already lives on the issued leftover cards.",
    }

    # computed verdicts
    v = {
        "tiny_switches": (
            f"Tiny wall-like switches can gate a path. Cable-cap useful after the diode pass: leaky ungated {ungated_leak:.4f} of 20; "
            f"solid-state switch (no moving parts) {elec_switch:.4f} of 20; mechanical wall switch with a slow throw {mech_switch:.4f} of 20. "
            f"A mechanical house-wall switch conflicts with #189 unless a no-moving-parts realization is used. This does not supply the conversion-rate core."
        ),
        "filaments": (
            f"Filaments placed anywhere, including in all inventions, can heat, emit, or conduct. Electronics-cap useful after the diode pass: "
            f"no filament {no_fil:.4f} of 32; modest filament {modest_fil:.4f} of 32; too-hot filament {hot_fil:.4f} of 32, which can hurt. "
            f"Recapture of leftover 0.20 at eta 0.25 is {recap:.4f}, at most leftover. Heat is mostly noise and leakage for converters. This does not supply the conversion-rate core."
        ),
        "piano": (
            f"Switches or piano keys and attached strings can help an analog front. Electronics-cap useful after the diode pass: "
            f"analog baseline {analog_base:.4f} of 32; electronic switched analog {switched_analog:.4f} of 32; "
            f"literal mechanical piano action {piano_mech:.4f} of 32, which can be slower and can add settling; "
            f"no-moving-parts resonator or delay {resonant_no_move:.4f} of 32. 'Faster' is not automatic. Literal keys, hammers, and strings conflict with #189. "
            f"Some A/D boundary remains. This does not supply the conversion-rate core."
        ),
        "fuse_buttons": (
            f"A fuse box with buttons instead of switches is protection, not a multiplier. Cable-cap useful after the diode pass: "
            f"an unprotected fault {unprotected_fault_useful:.4f} of 20; a fused, isolated fault leaving a remaining path {fused_saved:.4f} of 20; "
            f"buttons instead of toggles {button_vs_toggle:.4f} of 20, the same useful. A mechanical button conflicts with #189 unless a no-moving-parts realization is used. "
            f"This does not supply the conversion-rate core."
        ),
        "spark": (
            f"A spark plug and igniter can start or synchronize a pulse from real stored energy and invents no capacity "
            f"({spark_invented:.4f} added). A started burst from a real store of 4, after spark eta 0.90 and the diode pass, is {started:.4f} of 32. "
            f"An already-running converter stays {running:.4f} of 32; the spark does not raise its conversion-rate core."
        ),
        "vehicle": (
            f"Vehicle mechanics, concepts, and principles can organize start, shift, and protect. Electronics-cap useful after the diode pass: "
            f"unorganized {unorganized:.4f} of 32; organized {organized:.4f} of 32. Some literal vehicle parts have moving parts and conflict with #189 "
            f"unless a no-moving-parts realization is used. This does not invent capacity and does not supply the conversion-rate core."
        ),
    }

    doc = {
        "title": ": tiny switches, filaments, piano-string analog, button fuse box, spark, vehicle mechanics ( is a claiming note)",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": HONESTY,
        "sims": rnd(data),
        "verdicts": v,
        "adc_serdes_dac": "The same bounds hold on SerDes, DAC, and ADC. None of these ideas supplies the per-converter conversion-rate core.",
        "new_leftover_solving_card_issued": False,
        "residual_stays_on_existing_serdes_dac_adc_cards": True,
    }
    OUT_JSON.write_text(json.dumps(doc, indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = []
    a = md.append
    a("#  — tiny switches, filaments, piano-string analog, button fuse box, spark, vehicle mechanics")
    a("")
    a("Illustration only. Not official ev(). No headline moved. CARD1 and CARD2 stay open.")
    a("100% the project. review is not a co-inventor. Nothing filed.")
    a("Syldrun is a control layer only. Electronics cap 32 and cable cap 20 are respected.")
    a("Diodes are in every combo and invent no capacity.")
    a("Moving parts conflict with already-logged #189 unless a no-moving-parts realization is used.")
    a("No combo supplies the per-converter conversion-rate core, including on ADC, SerDes, or DAC.")
    a("No new leftover-solving card is issued.  was not invented.")
    a("")
    a("## Verdicts")
    for key, title in [
        ("tiny_switches", "#226 HTINYSW1"),
        ("filaments", "#227 HFILANY1"),
        ("piano", "#228 HPIANO1"),
        ("fuse_buttons", "#229 HBTNBOX1"),
        ("spark", "#230 HSPARK1"),
        ("vehicle", "#231 HVEHMEC1"),
    ]:
        a(f"- {title}: {v[key]}")
    a("")
    a("On SerDes, DAC, and ADC, the same bounds hold. None of these ideas supplies the per-converter conversion-rate core.")
    a("")
    a("## ")
    a("A claiming-strategy observation, not a sim and not a new unique mechanism row. See the inventions-master note and the results report. Not legal advice. Mark for the lawyer (counsel) to confirm. Nothing filed.")
    a("")
    a("Official headlines moved: no. All still need bench measurement.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print("switches", rnd(ungated_leak), rnd(elec_switch), rnd(mech_switch))
    print("fil", rnd(no_fil), rnd(modest_fil), rnd(hot_fil), recap)
    print("piano", rnd(analog_base), rnd(switched_analog), rnd(piano_mech), rnd(resonant_no_move))
    print("fuse", rnd(unprotected_fault_useful), rnd(fused_saved))
    print("spark", rnd(started), spark_invented, rnd(running))
    print("veh", rnd(unorganized), rnd(organized))


if __name__ == "__main__":
    main()

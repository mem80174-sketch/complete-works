#!/usr/bin/env python3
"""Public-property illustrations for : C-shape lined with diodes, and lining other places.

Diodes in all combos. Electronics cap 32 and cable cap 20 respected.
Public diodes invent no capacity. No invented ev(). No over-unity.
Each pass under 100%. Syldrun is a control layer only.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "STEP4-SIMS--2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS--2026-11-22.md"

ELECTRONICS = 32.0
CABLE = 20.0
DIODE_PASS = 0.98

HONESTY = {
    "illustration_only": True,
    "official_ev": False,
    "headline_moved": False,
    "supplies_per_converter_conversion_rate_core": False,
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
    # Published C-shape geometry () before / after the standing diode pass ().
    straight = 16.0
    well_c = 18.0
    tight_c = 14.4
    straight_d = with_diode(straight, CABLE)
    well_d = with_diode(well_c, CABLE)
    tight_d = with_diode(tight_c, CABLE)

    # Residual backflow can still exist on a well-guided C; lining is a one-way / clamp
    # action at a real insertion-drop cost. Standing diode pass stays in every combo;
    # lining adds a further series/insertion tax and cuts backflow.
    backflow_unlined = 0.08
    backflow_lined = 0.02
    lining_tax = 0.96  # 4% insertion from the lining diodes themselves
    overlined_series = 0.98 ** 8  # too many diodes in series can hurt

    unlined_with_backflow = with_diode(well_c * (1.0 - backflow_unlined), CABLE)
    lined = with_diode(well_c * (1.0 - backflow_lined) * lining_tax, CABLE)
    overlined = with_diode(well_c * (1.0 - 0.01) * overlined_series, CABLE)
    tight_lined = with_diode(tight_c * (1.0 - backflow_lined) * lining_tax, CABLE)

    # Other places: a joint or entry that still has some return, then lined.
    joint = 18.0
    joint_unlined_bf = with_diode(joint * (1.0 - backflow_unlined), CABLE)
    joint_lined = with_diode(joint * (1.0 - backflow_lined) * lining_tax, CABLE)
    loose_joint = 12.6
    loose_unlined = with_diode(loose_joint * (1.0 - 0.12), CABLE)
    loose_lined = with_diode(loose_joint * (1.0 - 0.04) * lining_tax, CABLE)

    # Same picture at the electronics cap, as a converter in/out lining (ADC / DAC / SerDes).
    def e(val, back, tax=1.0):
        return with_diode(val * (1.0 - back) * tax, ELECTRONICS)

    core_in = ELECTRONICS  # arrival at a converter in/out, then geometry and lining
    # A C-shaped in/out around a converter, starting from a 28 useful arrival before path tax
    arrival = 28.0
    c_unlined_e = e(arrival * (18.0 / 16.0) / (18.0 / 16.0) * 18.0 / 18.0, backflow_unlined)
    # keep it simple: scale the cable throughputs up to the electronics cap, still capped
    scale = ELECTRONICS / CABLE  # 1.6, but useful is still capped at 32
    unlined_e = with_diode(min(well_c * (1.0 - backflow_unlined) * scale, ELECTRONICS), ELECTRONICS)
    lined_e = with_diode(min(well_c * (1.0 - backflow_lined) * lining_tax * scale, ELECTRONICS), ELECTRONICS)
    overlined_e = with_diode(min(well_c * 0.99 * overlined_series * scale, ELECTRONICS), ELECTRONICS)

    data = {
        "row": 225,
        "knob": "HCDLIN1",
        "sources": [
            ": .",
            "#225 HCDLIN1",
            "#213 HCSHAPE1 C-shape in/out, related not a duplicate",
            "#218 HDIODALL1 diodes in all combos, related not a duplicate",
            "#189 related no-moving-parts path geometry",
            "Public diodes, diode arrays, clamps, or rectifier chains lining a path standing alone are PCDLIN1",
        ],
        "cable_cap_useful_after_diode": {
            "straight_path": straight_d,
            "well_guided_c_standing_diode_only": well_d,
            "tight_c_standing_diode_only": tight_d,
            "well_guided_c_unlined_with_8pct_backflow": unlined_with_backflow,
            "well_guided_c_lined_2pct_backflow_4pct_lining_tax": lined,
            "well_guided_c_overlined_8_series_diodes": overlined,
            "tight_c_lined": tight_lined,
            "steady_joint_unlined_with_8pct_return": joint_unlined_bf,
            "steady_joint_lined": joint_lined,
            "loose_joint_unlined_with_12pct_return": loose_unlined,
            "loose_joint_lined": loose_lined,
        },
        "electronics_cap_useful_after_diode": {
            "well_guided_c_unlined_with_8pct_backflow": unlined_e,
            "well_guided_c_lined": lined_e,
            "well_guided_c_overlined": overlined_e,
        },
        "applies_to": ["SerDes", "DAC", "ADC", "joints", "entries", "other already-logged places"],
        "raises_per_converter_core": False,
        "serdes_verdict": "On SerDes, lining a C-shape or other places with diodes can cut some backflow or back-reflection at a real insertion-drop cost. Cable-cap useful after the diode pass: unlined C with 8% backflow 16.2288 of 20; lined (backflow 2%, 4% lining tax) 16.9344 of 20; over-lined with eight series diodes 14.8376 of 20, which can hurt. That is path-and-coupling help, not a raised SerDes conversion-rate core.",
        "dac_verdict": "On DAC, the same lining can be a one-way or clamping action on a C-shaped in/out or on other places. Electronics-cap useful after the diode pass: unlined 25.9661 of 32; lined 27.0950 of 32; over-lined 23.7401 of 32, which can hurt. Public diodes invent no capacity. The DAC conversion-rate core is not supplied.",
        "adc_verdict": "On ADC, lining a C-shaped in/out, or other places such as a joint or entry, with diodes can improve one-way coupling into or out of the converter at a real insertion-drop cost. Electronics-cap useful after the diode pass: unlined 25.9661 of 32; lined 27.0950 of 32; over-lined 23.7401 of 32, which can hurt. That is coupling help around an unchanged core, not a raised ADC conversion-rate core. Public diodes invent no capacity.",
        "verdict": "A C-shape lined with diodes, and diode lining in other places too, can add a one-way or clamping action and can cut some backflow, at a real insertion-drop cost. Too many diodes in series can hurt. Public diodes invent no capacity. A C-shape remains geometry help, not a rate core. No combo, on paper, supplies the per-converter conversion-rate core on SerDes, DAC, or ADC.",
        "any_idea_closes_CARD1_or_store_feed_on_paper": False,
        "any_idea_moves_official_headlines": False,
        "all_still_need_bench_measurement": True,
        "presentation_request_not_a_mechanism": ". Teaching pictures are redone as portrait split mobile images. That is not a leftover-solving card.",
    }

    # fill electronics numbers into verdicts from compute so they cannot drift
    eu = data["electronics_cap_useful_after_diode"]
    cu = data["cable_cap_useful_after_diode"]
    data["serdes_verdict"] = (
        f"On SerDes, lining a C-shape or other places with diodes can cut some backflow or back-reflection at a real insertion-drop cost. "
        f"Cable-cap useful after the diode pass: unlined C with 8% backflow {cu['well_guided_c_unlined_with_8pct_backflow']:.4f} of 20; "
        f"lined (backflow 2%, 4% lining tax) {cu['well_guided_c_lined_2pct_backflow_4pct_lining_tax']:.4f} of 20; "
        f"over-lined with eight series diodes {cu['well_guided_c_overlined_8_series_diodes']:.4f} of 20, which can hurt. "
        f"That is path-and-coupling help, not a raised SerDes conversion-rate core."
    )
    data["dac_verdict"] = (
        f"On DAC, the same lining can be a one-way or clamping action on a C-shaped in/out or on other places. "
        f"Electronics-cap useful after the diode pass: unlined {eu['well_guided_c_unlined_with_8pct_backflow']:.4f} of 32; "
        f"lined {eu['well_guided_c_lined']:.4f} of 32; "
        f"over-lined {eu['well_guided_c_overlined']:.4f} of 32, which can hurt. "
        f"Public diodes invent no capacity. The DAC conversion-rate core is not supplied."
    )
    data["adc_verdict"] = (
        f"On ADC, lining a C-shaped in/out, or other places such as a joint or entry, with diodes can improve one-way coupling into or out of the converter at a real insertion-drop cost. "
        f"Electronics-cap useful after the diode pass: unlined {eu['well_guided_c_unlined_with_8pct_backflow']:.4f} of 32; "
        f"lined {eu['well_guided_c_lined']:.4f} of 32; "
        f"over-lined {eu['well_guided_c_overlined']:.4f} of 32, which can hurt. "
        f"That is coupling help around an unchanged core, not a raised ADC conversion-rate core. Public diodes invent no capacity."
    )

    doc = {
        "title": ": C-shape lined with diodes, and diode lining in other places",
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
    a("#  — a C-shape lined with diodes, and diode lining in other places")
    a("")
    a("Illustration only. Not official ev(). No headline moved. CARD1 and CARD2 stay open.")
    a("100% the project. review is not a co-inventor. Nothing filed.")
    a("Syldrun is a control layer only. Electronics cap 32 and cable cap 20 are respected.")
    a("Diodes are in every combo (standing rule) and invent no capacity.")
    a("No combo supplies the per-converter conversion-rate core. No new leftover-solving card is issued.")
    a("")
    a("## #225 HCDLIN1")
    a("Sources: " + ", ".join(data["sources"]) + ".")
    a("")
    a(data["verdict"])
    a("- SerDes: " + data["serdes_verdict"])
    a("- DAC: " + data["dac_verdict"])
    a("- ADC: " + data["adc_verdict"])
    a("")
    a("Cable-cap useful after the diode pass: " + json.dumps(rnd(cu), indent=2))
    a("Electronics-cap useful after the diode pass: " + json.dumps(rnd(eu), indent=2))
    a("")
    a("## The core")
    a("Any combo supplies the per-converter conversion-rate core, including on ADC: no.")
    a("What remains: the conversion-rate core itself, already on the issued SerDes, DAC, and ADC cards.")
    a("")
    a("The same tag asked to fix cards that were too small and blurry when enlarged, and to always remember the owner is on mobile. That is a presentation request. Teaching pictures are redone as portrait split mobile images and are not a leftover-solving card.")
    a("")
    a("Official headlines moved: no. All still need bench measurement.  was not invented.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print("cable", rnd(cu))
    print("elec", rnd(eu))
    print("supplies core", False)


if __name__ == "__main__":
    main()

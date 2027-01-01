#!/usr/bin/env python3
"""Public-property illustrations for .

Combine only the already-logged rows and words. Cite sources.
Syldrun is a control layer only. No new SerDes, DAC, ADC, or fiber mechanism is invented.
Illustration only. Not official ev. No headline move.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve.parent
OUT_JSON = HERE / "STEP4-SIMS--2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS--2026-11-22.md"

HONESTY = {
    "illustration_only": True,
    "official_ev": False,
    "headline_moved": False,
    "cards_remain_open": True,
    "new_serdes_dac_adc_or_fiber_mechanism_invented": False,
    "syldrun_is_control_only": True,
    "u_at_most_1": True,
    "each_pass_under_100_percent": True,
    "recapture_at_most_unused_leftover": True,
    "no_free_capacity": True,
    "adc_hint_added": False,
    "leftovers_unchanged": {
        "path_cap": 1.167,
        "store_feed": "1.198 / generous 1.258",
        "CARD1_mid": "4.888 vs 5.000",
        "CARD1_best": "18.476 vs 21.238",
        "energy_door": "1.875 vs 2.8",
    },
}


def coverage_check:
    return {
        "clocks_and_timing": {
            "sources": [
                " words: My things can do the clocks, maybe",
                "#33 / HCLOCK1 keys, locks, clocks",
                "HSYLTIM1 Syldrun timing, control layer only",
                "#185 HTIMGRD1 timing guard",
                "#107 Syldrun control, scheduling and ordering",
            ],
            "already_does": "Internal clocks, timing, coordination, and a timing guard so spreads do not overlap.",
            "does_not_already_show": "A SerDes clock-recovery mechanism that extracts a clock from a serial stream and raises an electronics ceiling.",
            "his_maybe_kept": True,
            "syldrun_invents_capacity": False,
        },
        "order_reorder_serialization": {
            "sources": [
                " words: ; slot machine or vending machine; or register",
                "#179 HTETRIS1 split and later reassembly",
                "#188 HHGCLG1 HoldGates, store then release",
                "#107 Syldrun prefetch and ordering",
                "#121 HVEND1 vending as energy tokens, not as a serial machine",
                "#192 HSERCOMB1 unique slot / register analog for serial / deserial ordering",
            ],
            "already_does": "Sequencing, buffering, store-and-release, split and later reassembly, with latency and reorder cost.",
            "does_not_already_show": "A new SerDes conversion mechanism, standing alone or as a finished invented SerDes.",
        },
        "dac_adc_like_conversion": {
            "sources": [
                " words: .",
                "#176 HCONVMTR1 energy-form conversion and measurement",
                "#178 charge-sign conversion of carriers",
                "#96 prism spectral split",
                "#191 HEBITRS1 energy-per-bit right-sizing versus fade",
            ],
            "already_does": "Energy-form conversion, charge-sign conversion, spectral split, and energy-per-bit right-sizing versus fade and heat.",
            "does_not_already_show": "A digital-to-analog or analog-to-digital conversion mechanism.",
            "cad_characterization_recorded_not_used_as_a_new_mechanism": True,
            "he_forgets_what_adc_is": True,
            "adc_hint_or_new_primer_added": False,
        },
        "mixed_light_and_other_energy": {
            "sources": [
                " words: ",
                "#187 HLTSYNC1 light plus a slightly slower energy method",
                "#180 HPULCTRL1 best pulse control for all or specific areas",
                "#155 pinhole lasers",
                "#165 HHOLPIPE1 pipes that can carry laser and/or wired connects",
            ],
            "already_does": "Per-region choice of light versus other methods, and pipes that can carry laser and/or wires.",
            "does_not_already_show": "A raise of an unchanged electronics ceiling, standing alone.",
        },
        "faster_fiber_or_cable": {
            "sources": [
                " words: ",
                "#165 HHOLPIPE1 clear or hollow pipes carrying laser and/or cables; public fiber in a duct standing alone is PUBLIC",
                "#163 hose / wire / cable analog",
                "#184 HNOISDP1 including on long paths",
                "#190 HREVPRISM1 prisms and reverse-prism refocus",
                "the materials, including #30",
                "#193 HFIBERND1 direction / need, not a finished mechanism",
            ],
            "already_does": "Conduit, path, a cable-analog constriction, noise dampening, and optical steering around a cable or light path.",
            "does_not_already_show": "A new faster fiber-optic cable mechanism.",
            "residual_direction_row": 193,
        },
    }


def serdes_combo_suite:
    # Proposed combo: Syldrun control + an order/reorder or slot/vending/register analog.
    # Serialization here means taking already-present parallel items and releasing them one at a time.
    # Slot cycle time limits the serial rate. Reorder tax and latency apply. u at most 1.
    # Syldrun can time releases (control) but invents no capacity and no conversion mechanism.
    electronics_ceiling = 32.0
    pulse_side = 80.0
    parallel_lanes = 4
    items_per_lane_per_window = 8.0  # already-present work in the window
    arrival = parallel_lanes * items_per_lane_per_window  # 32
    # Slot / vending / register cycle: one item per cycle. Cycle 1.00 => cap 32 per same window.
    # A tighter cycle cannot invent extra items; cap is min(arrival, window/cycle).
    window = 32.0
    cycle_ok = 1.00
    cycle_slow = 1.50
    cap_ok = min(arrival, window / cycle_ok)
    cap_slow = min(arrival, window / cycle_slow)
    reorder_tax = 0.08
    useful_ok = cap_ok * (1.0 - reorder_tax)
    useful_slow = cap_slow * (1.0 - reorder_tax)
    # Unsequenced collision tax when items overlap without an orderer
    collision_tax = 0.20
    useful_unsequenced = arrival * (1.0 - collision_tax)
    # Control-only (Syldrun timings, no added sequencer resource): can cut some collisions, invents no extra slots
    control_collision_tax = 0.12
    useful_control_only = arrival * (1.0 - control_collision_tax)
    # Best combo still cannot exceed electronics ceiling or arrival
    useful_best = min(useful_ok, electronics_ceiling, arrival)
    return {
        "sources": [
            " words: .",
            "#192 HSERCOMB1",
            "#107 / HSYLCTL1 / HSYLTIM1 control layer only",
            "#179 HTETRIS1",
            "#188 HHGCLG1",
            "#121 HVEND1 cited as an analog, not as a second energy-token row",
        ],
        "arrival_in_window": arrival,
        "electronics_ceiling_unchanged": electronics_ceiling,
        "pulse_side": pulse_side,
        "useful_unsequenced_collision_tax_0_20": useful_unsequenced,
        "useful_syldrun_control_only_collision_tax_0_12": useful_control_only,
        "slot_cycle_1_00_cap": cap_ok,
        "useful_sequenced_cycle_1_00_after_reorder_tax": useful_ok,
        "slot_cycle_1_50_cap": cap_slow,
        "useful_sequenced_cycle_1_50_after_reorder_tax": useful_slow,
        "useful_best_capped": useful_best,
        "sequencer_helps_vs_unsequenced": useful_ok > useful_unsequenced,
        "slow_slot_can_hurt_vs_unsequenced": useful_slow < useful_unsequenced,
        "syldrun_invents_capacity": False,
        "syldrun_invents_conversion_mechanism": False,
        "raises_serdes_ceiling": False,
        "amounts_to_a_finished_new_serdes": False,
        "closes_CARD1_or_store_feed": False,
        "note": (
            "A slot-machine, vending-machine, or register analog can take already-present items and "
            "release them in order, one per cycle, minus a reorder tax. That can beat an unsequenced "
            "collision tax when the cycle is fast enough, and it can hurt when the cycle is slow. "
            "Syldrun can time the releases as a control layer only; it invents no capacity and no "
            "conversion mechanism. Useful stays at or under arrival and at or under the unchanged "
            "electronics ceiling. u at most 1. No free capacity. This does not amount to a finished "
            "new SerDes."
        ),
    }


def cable_bottleneck_suite:
    # Even if electronics are good, the cable or fiber can be the narrower limit.
    # Existing conduit/noise/prism rows do not raise the cable's own bandwidth ceiling.
    electronics = 32.0
    cable_narrow = 20.0
    cable_wide = 40.0
    useful_narrow = min(electronics, cable_narrow)
    useful_wide = min(electronics, cable_wide)
    # Conduit (#165) without a faster medium: cable cap unchanged
    useful_with_pipe_same_cable = min(electronics, cable_narrow)
    return {
        "sources": [
            " words: .",
            "#193 HFIBERND1 direction / need",
            "#165 HHOLPIPE1",
            "#163 hose / wire / cable analog",
            "#184 HNOISDP1",
            "#190 HREVPRISM1",
        ],
        "electronics": electronics,
        "useful_when_cable_is_20": useful_narrow,
        "useful_when_cable_is_40": useful_wide,
        "useful_with_existing_pipe_around_unchanged_cable_20": useful_with_pipe_same_cable,
        "existing_pipe_raises_cable_ceiling": False,
        "invents_new_faster_fiber": False,
        "closes_CARD1_or_store_feed": False,
        "note": (
            "If the cable or fiber is narrower than the electronics, the useful rate is the cable. "
            "Already-logged pipes, noise dampening, and prisms can help the path around a cable or "
            "light path; they do not, in this illustration, raise an unchanged cable ceiling of 20. "
            "A wider cable of 40 would be limited by the electronics at 32. No new faster fiber "
            "mechanism was invented here. u at most 1."
        ),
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
    cov = coverage_check
    combo = serdes_combo_suite
    cab = cable_bottleneck_suite
    doc = {
        "title": " public-property illustrations: SerDes/DAC/ADC answers, coverage check, proposed SerDes combo, fiber/cable bottleneck",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": HONESTY,
        "coverage_check": cov,
        "proposed_serdes_combo": combo,
        "fiber_or_cable_bottleneck": cab,
        "neutral_record_notes_not_teaching": {
            "he_forgets_what_adc_is": True,
            "adc_card_primer_already_exists": True,
            "no_adc_hint_or_new_primer_added": True,
            "serdes_described_as_faded_charge_increasing_or_decreasing_amounts": "Recorded typo-accurately. Not used as a new SerDes mechanism.",
            "cad_described_as_solid_charge_that_does_not_fade_with_heat_plus_extra_charge_downside": "Recorded typo-accurately and cited against already-logged #191 bounds. Not used as a new DAC mechanism.",
        },
        "any_combo_closes_CARD1_or_store_feed_on_paper": False,
        "all_still_need_bench_measurement": True,
    }
    OUT_JSON.write_text(json.dumps(rnd(doc), indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = []
    a = md.append
    a("# Public-property illustrations — ")
    a("")
    a("Illustration only. Not official ev. No headline moved. CARD1 and CARD2 stay open.")
    a("100% the project. review is not a co-inventor. Nothing filed.")
    a("Syldrun is a control layer only. No new SerDes, DAC, ADC, or fiber mechanism was invented in this wrap.")
    a("noted the owner forgets what ADC is. That is recorded. The already-issued ADC card primer is not expanded here, and no hint was added.")
    a("")
    a("## Honest coverage check: do the things already do any of this?")
    for key, title in [
        ("clocks_and_timing", "Clocks and timing"),
        ("order_reorder_serialization", "Ordering, reordering, serialization"),
        ("dac_adc_like_conversion", "DAC / ADC-like conversion"),
        ("mixed_light_and_other_energy", "Mixed light and other energy per region"),
        ("faster_fiber_or_cable", "Faster fiber or cable"),
    ]:
        block = cov[key]
        a(f"### {title}")
        a("Sources: " + ", ".join(block["sources"]) + ".")
        a(f"- Already does: {block['already_does']}")
        a(f"- Does not already show: {block['does_not_already_show']}")
        a("")
    a("## Proposed SerDes combo (Syldrun control + order / reorder or slot / vending / register analog)")
    a("Sources: " + ", ".join(combo["sources"]) + ".")
    a(combo["note"])
    a(
        f"- Arrival in the window {combo['arrival_in_window']:.4f}. Unsequenced useful {combo['useful_unsequenced_collision_tax_0_20']:.4f}. Control-only useful {combo['useful_syldrun_control_only_collision_tax_0_12']:.4f}."
    )
    a(
        f"- Sequenced cycle 1.00, after 8% reorder tax, useful {combo['useful_sequenced_cycle_1_00_after_reorder_tax']:.4f} (helps vs unsequenced={combo['sequencer_helps_vs_unsequenced']}). Cycle 1.50 useful {combo['useful_sequenced_cycle_1_50_after_reorder_tax']:.4f} (slow slot can hurt={combo['slow_slot_can_hurt_vs_unsequenced']})."
    )
    a(
        f"- Best useful capped {combo['useful_best_capped']:.4f} at or under arrival and the unchanged electronics ceiling {combo['electronics_ceiling_unchanged']:.0f}. Syldrun invents capacity={combo['syldrun_invents_capacity']}. Raises SerDes ceiling={combo['raises_serdes_ceiling']}. Amounts to a finished new SerDes={combo['amounts_to_a_finished_new_serdes']}. Closes CARD1 or store-feed={combo['closes_CARD1_or_store_feed']}."
    )
    a("")
    a("## Fiber or cable bottleneck")
    a("Sources: " + ", ".join(cab["sources"]) + ".")
    a(cab["note"])
    a(
        f"- Electronics {cab['electronics']:.0f}, useful when the cable is 20: {cab['useful_when_cable_is_20']:.4f}; when the cable is 40: {cab['useful_when_cable_is_40']:.4f}. Existing pipe around an unchanged cable of 20: {cab['useful_with_existing_pipe_around_unchanged_cable_20']:.4f}. Existing pipe raises cable ceiling={cab['existing_pipe_raises_cable_ceiling']}. Invents a new faster fiber={cab['invents_new_faster_fiber']}."
    )
    a("")
    a("All still need bench measurement. Headlines unchanged.  was not invented.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print("combo unseq", combo["useful_unsequenced_collision_tax_0_20"], "seq", combo["useful_sequenced_cycle_1_00_after_reorder_tax"], "slow", combo["useful_sequenced_cycle_1_50_after_reorder_tax"])
    print("cable 20", cab["useful_when_cable_is_20"], "40", cab["useful_when_cable_is_40"])
    print("raises ceiling", combo["raises_serdes_ceiling"], "new fiber", cab["invents_new_faster_fiber"])


if __name__ == "__main__":
    main

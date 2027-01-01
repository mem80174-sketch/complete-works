#!/usr/bin/env python3
"""Public-property illustrations and SerDes leftover tally for .

Combine only the already-logged rows and words. Cite sources.
No new mechanism without a trace is invented.
Syldrun is a control layer only.
Illustration only. Not official ev. No headline move.
The SerDes tally names public blocks as COVERED, PARTIAL, or MISSING.
It does not say how to fill a missing or partial block.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

HERE = Path(__file__).resolve.parent
OUT_JSON = HERE / "STEP4-SIMS--2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS--2026-11-22.md"

HONESTY = {
    "illustration_only": True,
    "official_ev": False,
    "headline_moved": False,
    "cards_remain_open": True,
    "new_serdes_dac_adc_mechanism_invented": False,
    "syldrun_is_control_only": True,
    "u_at_most_1": True,
    "each_pass_under_100_percent": True,
    "recapture_at_most_unused_leftover": True,
    "no_free_capacity": True,
    "hints_on_how_to_fill_missing_serdes_blocks": False,
    "leftovers_unchanged": {
        "path_cap": 1.167,
        "store_feed": "1.198 / generous 1.258",
        "CARD1_mid": "4.888 vs 5.000",
        "CARD1_best": "18.476 vs 21.238",
        "energy_door": "1.875 vs 2.8",
    },
}


def shannon(snr):
    return math.log2(1.0 + snr)


def serdes_tally:
    # Public, general SerDes functional blocks. Status is COVERED, PARTIAL, or MISSING
    # relative to a finished new SerDes invention that would raise an electronics ceiling.
    # Citations only. No suggestions for how to fill a PARTIAL or MISSING block.
    blocks = [
        {
            "block": "Serializer (parallel-to-serial)",
            "status": "PARTIAL",
            "sources": [
                "#192 HSERCOMB1 slot / vending / register analog for order and serialization",
                "#179 HTETRIS1 split into pieces",
                "#76 HPL1 / #194 HVOLSER1 staggered / volley release of already-present items",
            ],
            "what_is_on_record": "Sequencing and packing of already-present items into an order.",
            "what_is_not_shown": "A finished high-speed serializer conversion core that, by itself, raises an electronics ceiling.",
        },
        {
            "block": "Deserializer (serial-to-parallel)",
            "status": "PARTIAL",
            "sources": [
                "#192 HSERCOMB1 reorder and deserialization analog",
                "#179 HTETRIS1 later reassembly",
                "#188 HHGCLG1 store then release",
            ],
            "what_is_on_record": "Reordering, reassembly, and store-and-release buffering.",
            "what_is_not_shown": "A finished high-speed deserializer conversion core that, by itself, raises an electronics ceiling.",
        },
        {
            "block": "Clocking / clock recovery",
            "status": "PARTIAL",
            "sources": [
                "#33 / HCLOCK1 keys, locks, clocks (internal clock)",
                "HSYLTIM1 / #107 Syldrun timing and control, control layer only",
                "#185 HTIMGRD1 timing guard so spreads do not overlap",
            ],
            "what_is_on_record": "Internal clocks, timing, coordination, and a timing guard.",
            "what_is_not_shown": "Clock recovery from a serial stream as a finished SerDes clock-recovery block.",
        },
        {
            "block": "Equalization",
            "status": "PARTIAL",
            "sources": [
                "#190 HREVPRISM1 prisms, angles, and a reverse prism to refocus optical pulse spread",
                "#185 HTIMGRD1 spacing so spreads do not overlap",
            ],
            "what_is_on_record": "Optical spread refocus and pulse spacing on a path.",
            "what_is_not_shown": "A finished SerDes equalizer block for the endpoint itself.",
        },
        {
            "block": "Framing / alignment",
            "status": "PARTIAL",
            "sources": [
                "#179 HTETRIS1 reassembly",
                "#192 HSERCOMB1 order / reorder / register analog",
                "#185 HTIMGRD1 timing so one unit does not overlap the next",
            ],
            "what_is_on_record": "Reassembly, ordering, and spacing of pieces or pulses.",
            "what_is_not_shown": "A finished SerDes framing or word-alignment block.",
        },
        {
            "block": "Driver / launch",
            "status": "PARTIAL",
            "sources": [
                "#155 pinhole lasers for send",
                "#180 HPULCTRL1 pulse control",
                "#191 HEBITRS1 energy-per-bit launch sizing",
                "#176 HCONVMTR1 converter or meter",
            ],
            "what_is_on_record": "Pulse or energy launch, and energy-per-bit sizing.",
            "what_is_not_shown": "A finished SerDes line-driver block that, by itself, raises an electronics ceiling.",
        },
        {
            "block": "Receiver",
            "status": "PARTIAL",
            "sources": [
                "#155 pinhole lasers for receive",
                "#184 HNOISDP1 noise dampener",
                "#190 HREVPRISM1 capture and refocus",
                "#176 HCONVMTR1 meter / converter",
                "#195 HADCDIR1 ADC direction only, not a mechanism",
            ],
            "what_is_on_record": "Receive, noise reduction, optical capture, and measurement. An ADC direction is on the record and is not a finished receiver or ADC mechanism.",
            "what_is_not_shown": "A finished SerDes receiver front end, or a finished ADC, that raises an electronics ceiling.",
        },
        {
            "block": "Line coding / modulation / pattern",
            "status": "PARTIAL",
            "sources": [
                "#179 HTETRIS1 / HPATTRN1 better pattern",
                "#180 HPULCTRL1 bits in pulses, including more bits in one pulse where that is the best control",
            ],
            "what_is_on_record": "Pattern and pulse-control choices, bounded by Shannon and noise.",
            "what_is_not_shown": "A finished SerDes codec that, standing alone, raises an electronics ceiling. Public line coding or modulation standing alone is not the.",
        },
    ]
    n = len(blocks)
    n_covered = sum(1 for b in blocks if b["status"] == "COVERED")
    n_partial = sum(1 for b in blocks if b["status"] == "PARTIAL")
    n_missing = sum(1 for b in blocks if b["status"] == "MISSING")
    return {
        "public_general_blocks_only": True,
        "hints_on_how_to_fill_partial_or_missing": False,
        "blocks": blocks,
        "counts": {
            "blocks_listed": n,
            "COVERED": n_covered,
            "PARTIAL": n_partial,
            "MISSING": n_missing,
        },
        "how_much_is_left_summary": (
            "The owner already has pieces on the record that bear on every standard block listed here, "
            "so none of those listed blocks is a blank MISSING with no related row. Every listed "
            "block is PARTIAL. None is COVERED as a finished SerDes mechanism that raises an "
            "electronics ceiling. What is left is the conversion core itself — a finished "
            "serializer, deserializer, clock recovery, equalizer, framing or alignment, driver, "
            "and receiver, in the sense that would make a new SerDes invention and move that "
            "ceiling — plus the already-open DAC and ADC leftovers for the other two. The "
            "surrounding and sequencing pieces already on record (HoldGates, order and reorder, "
            "timing, pulse and pattern, noise, energy, launch and receive, proposed Syldrun-plus-order "
            "combo) stay the and stay on the record. They do not, standing alone or together as "
            "already tested, amount to that finished SerDes invention."
        ),
    }


def holdgate_converter_suite:
    # Candidate combo: HoldGate principles + already-logged converters and environment.
    # Store-and-release, form conversion with eta < 1, timing, noise, recapture, energy-per-bit, volley.
    # Does not invent a faster conversion core. Ceiling unchanged.
    electronics_ceiling = 32.0
    pulse_side = 80.0
    eta = 0.85  # form-conversion pass under 100%
    leftover_frac = 1.0 - eta
    recap_eta = 0.25
    recap = min(leftover_frac, leftover_frac * recap_eta)
    assert eta < 1.0 and recap <= leftover_frac

    # Burst window: 40 units arrive in a window whose convert-and-release cap is 32
    arrive_burst = 40.0
    cap = electronics_ceiling
    spilled_no_hg = max(0.0, arrive_burst - cap)
    useful_no_hg = min(arrive_burst, cap)
    # HoldGate stores the overflow and releases in a later open window of the same length
    # Second window has no new burst in this illustration; release of stored 8, still at cap 32
    stored = spilled_no_hg
    useful_hg_window1 = cap
    useful_hg_window2 = min(stored, cap)
    useful_hg_avg = (useful_hg_window1 + useful_hg_window2) / 2.0
    useful_no_hg_avg = (useful_no_hg + 0.0) / 2.0  # second window empty if spilled work was lost
    # Steady arrival at 32: HoldGate adds latency, no extra useful
    useful_steady = cap
    # Shannon environment (noise dampener): signal 15, noise 1 -> 0.5, Shannon rises, still not a ceiling raise of 32
    snr_hot = 15.0
    snr_damped = 15.0 / 0.5
    sh_hot = shannon(snr_hot)
    sh_damped = shannon(snr_damped)
    useful_best_env = min(pulse_side, electronics_ceiling)  # still 32
    return {
        "sources": [
            " words: ?",
            "#197 HHGCONV1",
            "#9 HoldGate latch (H3)",
            "HIMPHG1 more or improved HoldGates",
            "HINNERHG1 inner-door HoldGate",
            "#188 HHGCLG1 clog-point store then release",
            "#176 HCONVMTR1 / #92 / #96 / HCONVCG1 converters",
            "#178 charge-sign conversion",
            "#185 HTIMGRD1",
            "#107 / HSYLCTL1 / HSYLTIM1 control layer only",
            "#179 HTETRIS1 / #180 HPULCTRL1",
            "#184 HNOISDP1",
            "#119 recapture",
            "#191 HEBITRS1",
            "#194 HVOLSER1",
            "#187 HLTSYNC1",
            "#192 HSERCOMB1",
        ],
        "electronics_ceiling_unchanged": electronics_ceiling,
        "pulse_side": pulse_side,
        "conversion_pass_eta": eta,
        "conversion_leftover_fraction": leftover_frac,
        "recapture_of_that_leftover": recap,
        "burst_arrive": arrive_burst,
        "useful_burst_no_holdgate_window1": useful_no_hg,
        "spilled_no_holdgate": spilled_no_hg,
        "useful_with_holdgate_window1": useful_hg_window1,
        "useful_with_holdgate_release_window2": useful_hg_window2,
        "useful_avg_two_windows_no_holdgate_if_spill_lost": useful_no_hg_avg,
        "useful_avg_two_windows_with_holdgate": useful_hg_avg,
        "holdgate_helps_burst_when_spill_would_be_lost": useful_hg_avg > useful_no_hg_avg,
        "useful_steady_at_ceiling": useful_steady,
        "holdgate_raises_steady_ceiling": False,
        "snr_without_dampener": snr_hot,
        "snr_with_noise_dampener_signal_unchanged": snr_damped,
        "shannon_without": sh_hot,
        "shannon_with_dampener": sh_damped,
        "useful_with_best_environment_still_at_ceiling": useful_best_env,
        "syldrun_invents_capacity": False,
        "raises_converter_ceiling": False,
        "improves_around_a_converter": True,
        "closes_CARD1_or_store_feed": False,
        "note": (
            "HoldGate principles store a burst and release when the path is open, with latency. "
            "Already-logged converters change form; each pass is under 100%, and leftover can be "
            "recaptured at most up to that leftover. Timing, noise dampening, energy-per-bit, "
            "pulse or pattern, and volley can improve conditions around the converter. In this "
            "illustration the HoldGate saves work that would have been spilled in a burst, and "
            "the average useful over two windows rises, but useful stays at or under the unchanged "
            "electronics ceiling of 32, including when the pulse side is 80 and when Shannon bits "
            "rise with a noise dampener. The combo does not raise the converter ceiling. u at most 1. "
            "No free capacity. Syldrun is a control layer only."
        ),
        "what_remains_missing_hint_free": (
            "What remains is the conversion-rate core itself: the mechanism that would raise how "
            "fast the converter can turn bits, waves, or other energy types, not only how they are "
            "held, released, timed, cleaned of noise, sized in energy, or changed in form around "
            "an unchanged ceiling. That leftover stays on the already-issued SerDes, DAC, and ADC "
            "cards. Those questions are not re-asked here, and no hint is added."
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
    tally = serdes_tally
    conv = holdgate_converter_suite
    doc = {
        "title": ": SerDes leftover tally and HoldGate-combined converter candidate",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": HONESTY,
        "serdes_gap_tally": tally,
        "holdgate_combined_converter": conv,
        "any_combo_closes_CARD1_or_store_feed_on_paper": False,
        "all_still_need_bench_measurement": True,
        "new_gap_card_issued": False,
        "residual_stays_on_existing_serdes_dac_adc_cards": True,
    }
    OUT_JSON.write_text(json.dumps(rnd(doc), indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = []
    a = md.append
    a("#  — SerDes leftover tally and HoldGate-combined converter")
    a("")
    a("Illustration only. Not official ev. No headline moved. CARD1 and CARD2 stay open.")
    a("100% the project. review is not a co-inventor. Nothing filed.")
    a("No hints are given on how to fill a PARTIAL or MISSING SerDes block.")
    a("Syldrun is a control layer only. No new SerDes, DAC, or ADC mechanism was invented in this wrap.")
    a("")
    a("## (1) ")
    a("")
    a("Standard functional blocks below are ordinary public SerDes blocks, named generally. For each: COVERED, PARTIAL, or MISSING, relative to a finished new SerDes invention that would raise an electronics ceiling. Sources are cited. This is not a hint toward a method.")
    a("")
    for b in tally["blocks"]:
        a(f"### {b['block']} — {b['status']}")
        a("Sources: " + ", ".join(b["sources"]) + ".")
        a(f"- On record: {b['what_is_on_record']}")
        a(f"- Not shown: {b['what_is_not_shown']}")
        a("")
    c = tally["counts"]
    a(
        f"Counts: {c['blocks_listed']} blocks listed; COVERED {c['COVERED']}; PARTIAL {c['PARTIAL']}; MISSING {c['MISSING']}."
    )
    a("")
    a("### Summary")
    a(tally["how_much_is_left_summary"])
    a("")
    a("## (2) HoldGate principles combined with the other rows — candidate converter")
    a("Sources: " + ", ".join(conv["sources"]) + ".")
    a(conv["note"])
    a(
        f"- Conversion pass eta {conv['conversion_pass_eta']:.2f} (under 100%); leftover fraction {conv['conversion_leftover_fraction']:.2f}; recapture {conv['recapture_of_that_leftover']:.4f} (at most leftover)."
    )
    a(
        f"- Burst arrive {conv['burst_arrive']:.0f}, ceiling {conv['electronics_ceiling_unchanged']:.0f}. No HoldGate: useful {conv['useful_burst_no_holdgate_window1']:.4f}, spilled {conv['spilled_no_holdgate']:.4f}. With HoldGate: window 1 useful {conv['useful_with_holdgate_window1']:.4f}, window 2 release {conv['useful_with_holdgate_release_window2']:.4f}; two-window average {conv['useful_avg_two_windows_with_holdgate']:.4f} vs {conv['useful_avg_two_windows_no_holdgate_if_spill_lost']:.4f} if spilled work was lost; helps burst={conv['holdgate_helps_burst_when_spill_would_be_lost']}."
    )
    a(
        f"- Steady useful at the ceiling {conv['useful_steady_at_ceiling']:.4f}. HoldGate raises steady ceiling={conv['holdgate_raises_steady_ceiling']}. Noise dampener Shannon {conv['shannon_without']:.4f} -> {conv['shannon_with_dampener']:.4f} (signal unchanged). Useful with the best environment {conv['useful_with_best_environment_still_at_ceiling']:.4f}, still at the unchanged ceiling {conv['electronics_ceiling_unchanged']:.0f} when the pulse side is {conv['pulse_side']:.0f}."
    )
    a(
        f"- Raises converter ceiling={conv['raises_converter_ceiling']}. Improves around a converter={conv['improves_around_a_converter']}. Syldrun invents capacity={conv['syldrun_invents_capacity']}. Closes CARD1 or store-feed={conv['closes_CARD1_or_store_feed']}."
    )
    a("")
    a("### What remains (hint-free)")
    a(conv["what_remains_missing_hint_free"])
    a("")
    a("A new gap card was checked against the already-issued SerDes, DAC, and ADC cards. Those cards already hold this residual. No new card is issued in this wrap. On-record answers are not re-asked.")
    a("")
    a("All still need bench measurement. Headlines unchanged.  was not invented.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print("tally", c)
    print("raises ceiling", conv["raises_converter_ceiling"], "burst help", conv["holdgate_helps_burst_when_spill_would_be_lost"])
    print("avg", conv["useful_avg_two_windows_with_holdgate"], "vs", conv["useful_avg_two_windows_no_holdgate_if_spill_lost"])
    print("recap", conv["recapture_of_that_leftover"], "shannon", conv["shannon_without"], "->", conv["shannon_with_dampener"])


if __name__ == "__main__":
    main

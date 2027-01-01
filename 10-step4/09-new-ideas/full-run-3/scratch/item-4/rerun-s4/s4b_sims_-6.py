#!/usr/bin/env python3
"""Public-property illustrations for .

Combine only the already-logged rows and words. Cite sources.
No new SerDes/DAC/ADC mechanism is invented.
Illustration only. Not official ev. No headline move.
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
    "u_at_most_1": True,
    "each_pass_under_100_percent": True,
    "recapture_at_most_unused_leftover": True,
    "no_free_capacity": True,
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


def ser_from_snr(snr):
    # Simple public binary-style illustration: 0.5 * exp(-SNR/2), clipped to [0, 0.5].
    if snr <= 0:
        return 0.5
    return min(0.5, 0.5 * math.exp(-snr / 2.0))


def launch_needed_for_target_ser(target_ser, T, N=1.0):
    # 0.5 * exp(-SNR/2) = target_ser  =>  SNR = -2 ln(2 * target_ser)
    if not (0 < target_ser < 0.5):
        raise ValueError("target_ser")
    snr = -2.0 * math.log(2.0 * target_ser)
    e_rx = snr * N
    return e_rx / T, e_rx, snr


def ebit_suite:
    # Energy-per-bit right-sizing vs fade.
    # Sources:  Q5; #191 HEBITRS1; #155 pinhole least-joules; #119 recapture; #179 clumps.
    T = 0.40  # fade along the way: 60% of launch is not received
    N = 1.0
    target_ser = 0.01
    eta = 0.25  # recapture pass under 100%
    right_launch, e_need, snr_need = launch_needed_for_target_ser(target_ser, T, N)

    def run(launch, nonlinearity_tax=0.0):
        e_rx = launch * T
        leftover = launch * (1.0 - T)  # dissipated along the path, unused at the receiver
        recap = min(leftover, leftover * eta)
        assert recap <= leftover + 1e-12
        assert eta < 1.0
        snr = e_rx / N
        ser = ser_from_snr(snr)
        useful = (1.0 - ser) * (1.0 - nonlinearity_tax)
        return {
            "launch": launch,
            "received": e_rx,
            "snr": snr,
            "ser": ser,
            "useful": useful,
            "path_leftover": leftover,
            "recapture_eta": eta,
            "recapture": recap,
            "nonlinearity_tax": nonlinearity_tax,
            "recapture_at_most_leftover": recap <= leftover + 1e-12,
            "pass_under_100_percent": eta < 1.0,
        }

    too_low = run(8.0)
    right = run(right_launch)
    # Launch only the received-energy target at the source, with no fade compensation.
    no_comp = run(e_need)
    # Extra above right-size: more leftover, more recapture opportunity, mild nonlinearity.
    extra = run(right_launch * 1.40, nonlinearity_tax=0.04)
    too_much = run(right_launch * 3.00, nonlinearity_tax=0.22)

    return {
        "sources": [
            " Q5 words",
            "#191 HEBITRS1",
            "#155 pinhole lasers / least joules / watt-to-bit",
            "#119 recapture",
            "#179 bits or clumps",
        ],
        "path_transmission_T": T,
        "target_ser": target_ser,
        "snr_needed_at_receiver": snr_need,
        "right_size_launch": right_launch,
        "too_low": too_low,
        "right_size_never_extra_for_heat": right,
        "launch_received_target_with_no_fade_compensation": no_comp,
        "extra_for_fade_with_more_recapture_and_mild_nonlinearity": extra,
        "too_much_launch_nonlinearity": too_much,
        "extra_recapture_greater_than_right_size_recapture": extra["recapture"] > right["recapture"],
        "right_size_useful_beats_too_low": right["useful"] > too_low["useful"],
        "right_size_useful_beats_no_compensation": right["useful"] > no_comp["useful"],
        "too_much_can_hurt_useful_vs_right_size": too_much["useful"] < right["useful"],
        "invents_capacity": False,
        "invents_serdes_dac_adc": False,
        "closes_CARD1_or_store_feed": False,
        "note": (
            "Size the charge to the minimum that still meets a target error rate after fade, "
            "and never add extra just to make heat. Or ; that leftover can be redirected or captured, with each "
            "pass under 100% and recapture at most the unused leftover (small gains, less loss). "
            "Too much launch can add nonlinearity and can hurt useful rate. u at most 1. "
            "No free capacity. This does not invent a new SerDes, DAC, or ADC."
        ),
    }


def noise_path_suite:
    # Noise dampening at endpoints and along long paths. Signal unchanged. Removes noise, adds no signal.
    # Sources:  Q5 placement; #184 HNOISDP1.
    signal = 15.0
    n_end = 1.0
    n_path_long = 3.0  # accumulated along a long path
    n_path_short = 0.2

    def pack(n_end_eff, n_path_eff):
        noise = n_end_eff + n_path_eff
        snr = signal / noise
        return {
            "signal_unchanged": signal,
            "noise": noise,
            "snr": snr,
            "shannon_bits": shannon(snr),
        }

    short_none = pack(n_end, n_path_short)
    short_end = pack(n_end * 0.5, n_path_short)
    long_none = pack(n_end, n_path_long)
    long_end_only = pack(n_end * 0.5, n_path_long)
    long_end_and_path = pack(n_end * 0.5, n_path_long * 0.5)

    return {
        "sources": [
            " Q5 words",
            "#184 HNOISDP1 (placement at connecting points, good spots, and long paths; not a second unique device row)",
        ],
        "short_path_no_dampener": short_none,
        "short_path_endpoint_dampener": short_end,
        "long_path_no_dampener": long_none,
        "long_path_endpoint_only": long_end_only,
        "long_path_endpoint_and_along_path": long_end_and_path,
        "along_path_helps_more_on_long_path_than_endpoint_only": (
            long_end_and_path["shannon_bits"] > long_end_only["shannon_bits"]
        ),
        "adds_signal": False,
        "invents_capacity": False,
        "invents_serdes_dac_adc": False,
        "closes_CARD1_or_store_feed": False,
        "note": (
            "A noise dampener removes noise and adds no signal. On a long path, noise accumulates, "
            "so dampening along the path helps more than an endpoint-only placement. Shannon bits "
            "can rise with SNR; the useful rate stays at or under that Shannon figure. u at most 1. "
            "This does not invent a new SerDes, DAC, or ADC."
        ),
    }


def semi_connect_suite:
    # Semis or equivalents at connecting points: thermal, slight SNR help, no invented lifetime.
    # Sources:  Q5; #9 / HSEMIENDS1; #189 thermal / packaging.
    signal = 15.0
    noise_hot = 1.00
    noise_with_semis = 0.92  # modest conduction / heat spread at the connector; signal unchanged
    snr_hot = signal / noise_hot
    snr_cool = signal / noise_with_semis
    return {
        "sources": [
            " Q5 words",
            "#9 / HSEMIENDS1",
            "#189 HNOMOVE1 / thermal packaging (already logged)",
        ],
        "signal_unchanged": signal,
        "snr_hot_at_connecting_points": snr_hot,
        "snr_with_semis_or_equivalents": snr_cool,
        "shannon_hot": shannon(snr_hot),
        "shannon_with_semis": shannon(snr_cool),
        "invented_lifetime_number": False,
        "invents_serdes_dac_adc": False,
        "closes_CARD1_or_store_feed": False,
        "note": (
            "Semis or equivalents at connecting points can spread or absorb heat. A cooler "
            "connector can raise SNR slightly with the signal unchanged. No invented lifetime "
            "number is claimed. This does not invent a new SerDes, DAC, or ADC."
        ),
    }


def prism_suite:
    # Prisms and angles steer; a reverse prism on the other end captures and refocuses spread.
    # Dispersion-compensation analog. Insertion loss each pass under 100%. No free capacity.
    # Sources:  Q2; #190 HREVPRISM1; #19 HANGLE1; HPATHDRV1; #185 HTIMGRD1 complementary.
    eta = 0.92  # insertion of one prism/angle stage
    assert eta < 1.0
    uncorr_ser = 0.40
    steer_ser = 0.22
    both_ser = 0.08
    uncorr_useful = 1.0 * (1.0 - uncorr_ser)
    steer_useful = 1.0 * eta * (1.0 - steer_ser)
    both_useful = 1.0 * (eta * eta) * (1.0 - both_ser)
    # Timing guard from , no prism loss: period 1.4, SER 0.02
    guard_useful = (1.0 / 1.40) * (1.0 - 0.02)
    # Guard plus both prisms: still pay insertion, residual spread already low so guard is optional.
    # Combined: use the two-prism useful (already low overlap) — not multiplied as free capacity.
    combined_useful = both_useful  # do not invent a second ceiling on top
    return {
        "sources": [
            " Q2 words",
            "#190 HREVPRISM1",
            "#19 HANGLE1",
            "HPATHDRV1",
            "#185 HTIMGRD1 (complementary timing guard, not a second copy)",
        ],
        "insertion_eta_each_prism_pass": eta,
        "uncorrected_ser": uncorr_ser,
        "uncorrected_useful": uncorr_useful,
        "steer_only_ser": steer_ser,
        "steer_only_useful_after_insertion": steer_useful,
        "forward_and_reverse_prism_ser": both_ser,
        "forward_and_reverse_useful_after_two_insertions": both_useful,
        "timing_guard_alone_useful": guard_useful,
        "two_prism_helps_vs_uncorrected": both_useful > uncorr_useful,
        "two_prism_helps_vs_steer_only": both_useful > steer_useful,
        "invents_capacity": False,
        "invents_serdes_dac_adc": False,
        "closes_CARD1_or_store_feed": False,
        "note": (
            "Prisms and angles can steer light and can reduce pulse-spread overlap. A reverse "
            "prism on the other end is a dispersion-compensation analog: it can capture and "
            "refocus remaining spread, minus insertion loss, with each pass under 100%. Residual "
            "uncorrected spread can remain. This invents no free capacity and does not invent a "
            "new SerDes, DAC, or ADC. u at most 1."
        ),
    }


def can_combos_make_faster_converters:
    # Direct answer to: "?"
    # Combine ONLY the rows/words. Cite sources. Do not invent a new mechanism.
    electronics_ceiling = 32.0
    optical_or_pulse_side = 80.0
    # Environment around a converter can improve (margin, heat, timing, dispersion, energy/bit)
    # but the conversion mechanism itself is unchanged, so useful stays at the electronics ceiling.
    useful_best_environment = min(optical_or_pulse_side, electronics_ceiling)
    recapture_leftover = 0.20
    recapture_eta = 0.25
    recapture = min(recapture_leftover, recapture_leftover * recapture_eta)
    parts_covered = {
        "margin": "Yes: #184 HNOISDP1, including placement near connecting points, good spots, and long paths ( Q5).",
        "heat": "Yes: #119 recapture; #191 right-sizing vs extra launch; #9 / HSEMIENDS1 at connecting points; #189 no-moving-parts, mats, non-stick fluids, gel or paste, cooling and encasing ( / ).",
        "timing": "Yes: #185 HTIMGRD1 so spreads do not overlap; HSYLTIM1 / HSYLCTL1 as a control layer only ( Q2).",
        "dispersion": "Yes: #190 HREVPRISM1 prisms and angles plus a reverse prism to capture and refocus spread ( Q2); complementary to #19, HPATHDRV1, and #185.",
        "energy_per_bit": "Yes: #155 least joules / watt-to-bit; #191 right amount of charge into bits or clumps, never extra for heat, or extra to compensate for fade, with recapture at most leftover ( Q5).",
    }
    return {
        "sources": [
            " words: ?",
            "#176 HCONVMTR1 (already-logged converter or meter; energy-form conversion and measurement, not a faster SerDes / DAC / ADC mechanism)",
            "#180 HPULCTRL1",
            "#179 HTETRIS1 / HPATTRN1",
            "#184 HNOISDP1",
            "#185 HTIMGRD1",
            "#186 direction / need for a better serdes, cad, or adc (no mechanism added)",
            "#187 HLTSYNC1",
            "#188 HHGCLG1",
            "#189 HNOMOVE1 / HNSFLUID1",
            "#190 HREVPRISM1",
            "#191 HEBITRS1",
            "#119 recapture",
            "#155 energy-per-bit",
            "#9 / HSEMIENDS1",
            "HSYLCTL1 control layer only",
        ],
        "parts_his_combos_cover": parts_covered,
        "electronics_ceiling_unchanged": electronics_ceiling,
        "optical_or_pulse_side": optical_or_pulse_side,
        "useful_with_best_environment_around_an_unchanged_converter": useful_best_environment,
        "raises_serdes_dac_adc_ceiling": False,
        "amounts_to_a_faster_converter": False,
        "core_speed_gap_remains": True,
        "new_serdes_dac_adc_mechanism_invented": False,
        "recapture_of_unused_leftover": recapture,
        "syldrun_invents_capacity": False,
        "closes_CARD1_or_store_feed": False,
        "direct_answer": (
            "No. The already-logged combos can cover margin, heat, timing, dispersion, and energy "
            "per bit around a converter, and those parts can make the environment around today's "
            "electronics better. Together they do not amount to a faster SerDes, DAC, or ADC. "
            "A faster converter is the conversion mechanism itself (how the stream is serialized "
            "or turned between numbers and a waveform, and how fast that block can go). No new "
            "mechanism of that kind with a trace to the words was found, and none was invented "
            "here. The useful rate in this illustration stays at the unchanged electronics "
            "ceiling of 32 when the pulse side is 80. The core speed gap remains."
        ),
        "note": (
            "Syldrun is a control layer only and invents no capacity. Recapture 0.0500 from "
            "unused leftover 0.20 at eta 0.25 stays at or under leftover; each pass is under 100%. "
            "u at most 1. No free capacity. Headlines are unmoved."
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
    ebit = ebit_suite
    noise = noise_path_suite
    semi = semi_connect_suite
    prism = prism_suite
    combo = can_combos_make_faster_converters
    doc = {
        "title": " public-property illustrations: Q5 and Q2 as labeled, and whether any of the combos make a faster converter",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": HONESTY,
        "energy_per_bit_rightsizing_vs_fade": ebit,
        "noise_dampening_endpoints_and_long_paths": noise,
        "semis_at_connecting_points": semi,
        "prism_angle_and_reverse_prism_refocus": prism,
        "can_any_of_my_combos_make_faster_converters": combo,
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
    a("No new SerDes, DAC, or ADC mechanism was invented in this wrap.")
    a("")
    a("## Energy-per-bit right-sizing vs fade (Q5 as labeled)")
    a("Sources: " + ", ".join(ebit["sources"]) + ".")
    a(ebit["note"])
    r = ebit["right_size_never_extra_for_heat"]
    low = ebit["too_low"]
    noc = ebit["launch_received_target_with_no_fade_compensation"]
    ex = ebit["extra_for_fade_with_more_recapture_and_mild_nonlinearity"]
    tm = ebit["too_much_launch_nonlinearity"]
    a(
        f"- Fade transmission T={ebit['path_transmission_T']:.2f}. Target SER {ebit['target_ser']:.2f} needs SNR {ebit['snr_needed_at_receiver']:.4f} at the receiver, so right-size launch {ebit['right_size_launch']:.4f}."
    )
    a(
        f"- Too-low launch {low['launch']:.4f}: useful {low['useful']:.4f}, SER {low['ser']:.4f}, recapture {low['recapture']:.4f}."
    )
    a(
        f"- Right-size (never extra for heat) launch {r['launch']:.4f}: useful {r['useful']:.4f}, SER {r['ser']:.4f}, path leftover {r['path_leftover']:.4f}, recapture {r['recapture']:.4f}."
    )
    a(
        f"- No fade compensation (launch only the received target {noc['launch']:.4f}): useful {noc['useful']:.4f}, SER {noc['ser']:.4f}."
    )
    a(
        f"- Extra for fade (1.4x right-size, mild nonlinearity): useful {ex['useful']:.4f}, recapture {ex['recapture']:.4f} (more leftover than right-size, each pass under 100%, recapture at most leftover)."
    )
    a(
        f"- Too much (3x, heavier nonlinearity): useful {tm['useful']:.4f}, which can hurt vs right-size. Invents capacity={ebit['invents_capacity']}. Closes CARD1 or store-feed={ebit['closes_CARD1_or_store_feed']}."
    )
    a("")
    a("## Noise dampening at endpoints and along long paths (Q5 as labeled, placement of #184)")
    a("Sources: " + ", ".join(noise["sources"]) + ".")
    a(noise["note"])
    a(
        f"- Short path Shannon: no dampener {noise['short_path_no_dampener']['shannon_bits']:.4f}; endpoint dampener {noise['short_path_endpoint_dampener']['shannon_bits']:.4f}."
    )
    a(
        f"- Long path Shannon: no dampener {noise['long_path_no_dampener']['shannon_bits']:.4f}; endpoint only {noise['long_path_endpoint_only']['shannon_bits']:.4f}; endpoint and along the path {noise['long_path_endpoint_and_along_path']['shannon_bits']:.4f}."
    )
    a(
        f"- Along-path helps more on a long path than endpoint-only={noise['along_path_helps_more_on_long_path_than_endpoint_only']}. Adds signal={noise['adds_signal']}. Invents SerDes/DAC/ADC={noise['invents_serdes_dac_adc']}."
    )
    a("")
    a("## Semis or equivalents at connecting points (Q5 as labeled)")
    a("Sources: " + ", ".join(semi["sources"]) + ".")
    a(semi["note"])
    a(
        f"- SNR hot {semi['snr_hot_at_connecting_points']:.4f} vs with semis {semi['snr_with_semis_or_equivalents']:.4f} (signal unchanged). Shannon {semi['shannon_hot']:.4f} -> {semi['shannon_with_semis']:.4f}. Invented lifetime number={semi['invented_lifetime_number']}. Invents SerDes/DAC/ADC={semi['invents_serdes_dac_adc']}."
    )
    a("")
    a("## Prisms, angles, and a reverse prism to refocus spread (Q2 as labeled)")
    a("Sources: " + ", ".join(prism["sources"]) + ".")
    a(prism["note"])
    a(
        f"- Uncorrected useful {prism['uncorrected_useful']:.4f} (SER {prism['uncorrected_ser']:.2f}). Steer only, after one insertion at eta {prism['insertion_eta_each_prism_pass']:.2f}: useful {prism['steer_only_useful_after_insertion']:.4f}. Forward and reverse prism, after two insertions: useful {prism['forward_and_reverse_useful_after_two_insertions']:.4f} (SER {prism['forward_and_reverse_prism_ser']:.2f}). Timing-guard alone useful {prism['timing_guard_alone_useful']:.4f}."
    )
    a(
        f"- Two-prism helps vs uncorrected={prism['two_prism_helps_vs_uncorrected']}; vs steer only={prism['two_prism_helps_vs_steer_only']}. Invents capacity={prism['invents_capacity']}. Invents SerDes/DAC/ADC={prism['invents_serdes_dac_adc']}."
    )
    a("")
    a("## Can any of my combos make this? (faster converters / SerDes / DAC / ADC)")
    a("Sources: " + ", ".join(combo["sources"]) + ".")
    a(combo["direct_answer"])
    a(combo["note"])
    a("- Parts the combos cover:")
    for k, v in combo["parts_his_combos_cover"].items:
        a(f"  - {k}: {v}")
    a(
        f"- Electronics ceiling unchanged {combo['electronics_ceiling_unchanged']:.0f}; pulse side {combo['optical_or_pulse_side']:.0f}; useful with the best environment around an unchanged converter {combo['useful_with_best_environment_around_an_unchanged_converter']:.4f}."
    )
    a(
        f"- Amounts to a faster converter={combo['amounts_to_a_faster_converter']}. Core speed gap remains={combo['core_speed_gap_remains']}. New mechanism invented={combo['new_serdes_dac_adc_mechanism_invented']}. Recapture {combo['recapture_of_unused_leftover']:.4f}. Closes CARD1 or store-feed={combo['closes_CARD1_or_store_feed']}."
    )
    a("")
    a("All still need bench measurement. Headlines unchanged.  was not invented.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print("right_launch", ebit["right_size_launch"], "right_useful", r["useful"], "too_much_useful", tm["useful"])
    print("long shannon", noise["long_path_no_dampener"]["shannon_bits"], "-> path", noise["long_path_endpoint_and_along_path"]["shannon_bits"])
    print("prism uncorr", prism["uncorrected_useful"], "both", prism["forward_and_reverse_useful_after_two_insertions"])
    print("faster converter?", combo["amounts_to_a_faster_converter"], "gap remains", combo["core_speed_gap_remains"])


if __name__ == "__main__":
    main

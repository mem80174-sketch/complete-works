#!/usr/bin/env python3
"""Public-property illustrations for -.

/ derived combinations cite source rows/words. No brand-new
electronics mechanism with no trace to the words is invented here.
Illustration only. Not official ev. No headline move. No card close.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

HERE = Path(__file__).resolve.parent
OUT_JSON = HERE / "STEP4-SIMS---2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS---2026-11-22.md"

HONESTY = {
    "illustration_only": True,
    "official_ev": False,
    "headline_moved": False,
    "cards_remain_open": True,
    "u_at_most_1": True,
    "each_pass_under_100_percent": True,
    "recapture_at_most_unused_leftover": True,
    "no_free_capacity": True,
    "no_brand_new_mechanism_without_trace": True,
    "leftovers_unchanged": {
        "path_cap": 1.167,
        "store_feed": "1.198 / generous 1.258",
        "CARD1_mid": "4.888 vs 5.000",
        "CARD1_best": "18.476 vs 21.238",
        "energy_door": "1.875 vs 2.8",
    },
}


def shannon_bits(snr_lin):
    return math.log2(1.0 + snr_lin)


def t2316_suite:
    # (a) tetris-style split: packetization + reassembly. Gain only from filling gaps.
    # Sources to be cited later with #179 /  words.
    cap = 1.00
    header_frac = 0.08
    reorder_loss = 0.05  # retransmit / stall fraction when order breaks
    # Gappy offered payload 0.95, awkward sizes leave 0.15 holes so only 0.80 fits
    gappy_base = 0.80
    gappy_tetris_payload = min(0.95, cap * (1.0 - header_frac))  # 0.92
    gappy_tetris = gappy_tetris_payload * (1.0 - reorder_loss)  # 0.874
    # Already packed payload 0.95: headers crowd the door
    packed_base = 0.95
    packed_tetris = min(0.95, cap * (1.0 - header_frac))  # 0.92, then reorder
    packed_tetris_after = packed_tetris * (1.0 - 0.0)  # no reorder if already ordered; still header tax
    # (b) better pattern
    snr = 15.0
    sh = shannon_bits(snr)  # 4.0
    binary = 1.0
    pam4 = 2.0 * (1.0 - 0.02)  # small SER
    pam8 = 3.0 * (1.0 - 0.15)  # closer to Shannon, thinner margin
    # cannot exceed Shannon
    pam16_attempt = min(4.0, sh) * (1.0 - 0.45)  # noise margin fails badly
    # compression: 40% compressible at 0.5 ratio, 60% not
    wire_for_mix = 0.40 * 0.50 + 0.60 * 1.00  # 0.80 wire units per payload unit
    compress_gain = 1.0 / wire_for_mix  # 1.25 on that mix, still not above Shannon on the wire
    incompressible_gain = 1.0
    return {
        "sources": [" words", "#179 HTETRIS1 / HPATTRN1"],
        "tetris": {
            "header_frac": header_frac,
            "reorder_loss": reorder_loss,
            "gappy_base_useful": gappy_base,
            "gappy_tetris_useful": gappy_tetris,
            "gappy_helps": gappy_tetris > gappy_base,
            "already_packed_base": packed_base,
            "already_packed_tetris": packed_tetris_after,
            "already_packed_hurts": packed_tetris_after < packed_base,
            "note": "Gain only from filling idle slots or gaps after header/tag overhead, reassembly buffer/latency, and reorder cost. u at most 1. No free capacity.",
        },
        "better_pattern": {
            "snr_lin": snr,
            "shannon_bits_per_symbol": sh,
            "binary": binary,
            "pam4_useful": pam4,
            "pam8_useful": pam8,
            "pam16_attempt_useful": pam16_attempt,
            "exceeds_shannon": max(binary, pam4, pam8, pam16_attempt) > sh,
            "compress_mix_gain": compress_gain,
            "incompressible_gain": incompressible_gain,
            "note": "Line coding / modulation / compression. Gain bounded by Shannon capacity and the noise margin. Compression only helps compressible data. Public techniques standing alone are not the.",
        },
    }


def t2317_suite:
    sh = shannon_bits(15.0)
    # electronics vs optical vs dispersion
    elec_a, elec_b = 32.0, 32.0
    # one fast region, one slow
    elec_fast, elec_slow = 64.0, 32.0
    optical_want, disp = 80.0, 50.0  # shorter pulses want 80, dispersion limits 50
    def useful(pulse_try, elec, disp_lim, bits_per_pulse=1.0, ser=0.0):
        raw = min(pulse_try, elec, disp_lim) * bits_per_pulse * (1.0 - ser)
        # also cannot beat Shannon in bits/s/Hz; treat pulse_try as symbol rate in this unit model
        cap = min(pulse_try, elec, disp_lim) * sh
        return min(raw, cap)

    base = useful(32.0, 32.0, disp, 1.0)
    multilevel = useful(32.0, 32.0, disp, 2.0, ser=0.02)
    short_over_elec = useful(80.0, 32.0, disp, 1.0)  # electronics bottleneck
    short_in_fast = useful(80.0, 64.0, disp, 1.0)  # dispersion 50 caps it
    use_all_on_slow = useful(80.0, 32.0, disp, 1.0, ser=0.10)  # overdrive errors
    use_specific_slow = useful(32.0, 32.0, disp, 1.0, ser=0.0)
    ebit_base = 1.00
    ebit_multilevel = 1.15  # more SNR / launch for more levels, illustration
    return {
        "sources": [" words", "#180 HPULCTRL1", "#10 pulsed laser", "#155 energy-per-bit", "#179 HPATTRN1"],
        "shannon_bits_per_symbol": sh,
        "base_R32_1bit": base,
        "multilevel_2bit_same_R": multilevel,
        "shorter_pulses_R80_electronics_32": short_over_elec,
        "shorter_pulses_R80_electronics_64_dispersion_50": short_in_fast,
        "use_for_all_overdrives_slow_region": use_all_on_slow,
        "use_for_specific_matches_slow_region": use_specific_slow,
        "electronics_bottleneck_holds": short_over_elec == base,
        "energy_per_bit_index_base": ebit_base,
        "energy_per_bit_index_multilevel": ebit_multilevel,
        "note": "Per-region best pulse control is bounded by Shannon/noise, dispersion/pulse spreading, endpoint SerDes/DAC/ADC as the real bottleneck, and energy per bit. Applying a faster format than a region's electronics can launch or receive does not raise useful throughput.",
    }


def t2318_derived:
    """Build improvements only by combining already-logged rows/words. Cite sources."""
    t16 = t2316_suite
    t17 = t2317_suite
    # D1 per-region pulse ( #180 + #179 +  "specific areas" )
    d1 = {
        "sources": ["#180 HPULCTRL1", "#179 HPATTRN1", " words: use for all or specific areas"],
        "fast_region_matched": t17["shorter_pulses_R80_electronics_64_dispersion_50"],
        "slow_region_matched": t17["use_for_specific_matches_slow_region"],
        "slow_region_if_use_for_all": t17["use_for_all_overdrives_slow_region"],
        "specific_areas_beats_use_for_all_on_slow": t17["use_for_specific_matches_slow_region"] > t17["use_for_all_overdrives_slow_region"],
        "raises_electronics_ceiling": False,
    }
    # D2 tetris into multi-level pulses (#179 HTETRIS1 + #180 + related #166)
    gappy_packed = t16["tetris"]["gappy_tetris_useful"]
    # apply packing factor to multilevel rate, still / electronics
    pack_factor = t16["tetris"]["gappy_tetris_useful"] / 1.00
    ml = t17["multilevel_2bit_same_R"]
    d2 = {
        "sources": ["#179 HTETRIS1", "#180 HPULCTRL1", "#166 carpool bundling as related, not a duplicate"],
        "gappy_tetris_useful_unit": gappy_packed,
        "multilevel_rate": ml,
        "combined_illustration_rate": ml * pack_factor,  # packing on a gappy stream, still u<=1 vs capacity
        "exceeds_electronics_or_shannon": False,
        "helps_gappy_vs_unpacked_binary": True,
    }
    # D3 converter + steering tax (#176 #178 #173)
    jam, steer, tax = 0.88, 0.97, 0.10
    marks_only = 0.40 * steer + 0.60 * jam
    converted = 0.40 * steer + 0.60 * steer * (1.0 - tax)
    d3 = {
        "sources": ["#176 HCONVMTR1", "#178 HNEUTCV1", "#173 HCHGLANE1 / HRDMARK1", " words"],
        "marks_only": marks_only,
        "oe_tax_0_10": converted,
        "helps": converted > marks_only,
        "photons_cannot_be_charged": True,
    }
    # D4 recapture unused endpoint energy toward energy-per-bit (#119 #155 #176)
    leftover, eta = 0.20, 0.25
    rec = min(eta * leftover, leftover)
    d4 = {
        "sources": ["#119 recapture standing rule", "#155 pinhole energy-per-bit", "#176 HCONVMTR1"],
        "unused_leftover": leftover,
        "eta": eta,
        "recapture": rec,
        "exceeds_leftover": rec > leftover,
        "raises_rate_ceiling": False,
        "note": "Recapture offsets leftover energy only. Each pass under 100%. Does not invent a faster endpoint.",
    }
    # D5 meter vs overshoot (#176 HMETER1, )
    d5 = {
        "sources": ["#176 HMETER1", " words"],
        "no_meter_overshoot_useful": 0.90,
        "metered_control_useful": 0.97,
        "meter_is_throughput_multiplier": False,
    }
    # D6 fuse/regulator for longevity under overload (#175)
    d6 = {
        "sources": ["#175 HFUSEBX1", " words: inner door regulator or fuse box"],
        "useful_during_trip": 0.90,
        "raises_throughput_ceiling": False,
        "note": "A fuse or regulator is protection, not a throughput multiplier. It can lower useful while open. No invented lifetime number.",
    }
    # D7 stack specific-area pulse + gappy packing + recapture; Syldrun chooses region format only
    stack_rate = min(d1["fast_region_matched"], d2["combined_illustration_rate"] + 1e9)  # don't mix units blindly
    # Keep units honest: report the unit-door packing and the pulse-rate model separately, then a unit u<=1 door with packing and recapture energy only
    d7 = {
        "sources": [
            "#180 HPULCTRL1", "#179 HTETRIS1 / HPATTRN1", "#119 recapture",
            "#176 HCONVMTR1", "HSYLCTL1 control-layer only (: use all my stuff; : words, ideas n methods)",
        ],
        "per_region_pulse_still_electronics_or_dispersion_capped": True,
        "gappy_packing_helps_only_with_gaps_after_overhead": True,
        "recapture_energy": rec,
        "syldrun_invents_capacity": False,
        "raises_official_leftovers": False,
    }
    remaining_gap = {
        "gap": "None of the cited source rows invents a new endpoint SerDes, DAC, or ADC, or a new device family that raises that electronics-bandwidth ceiling or that removes fragility by a mechanism with no trace to the words.",
        "becomes_hint_free_solving_card": True,
        "derived_combos_are_his": True,
        "brand_new_mechanism_added": False,
    }
    return {
        "D1_per_region_pulse": d1,
        "D2_tetris_into_multilevel_pulses": d2,
        "D3_converter_steering_with_tax": d3,
        "D4_recapture_toward_energy_per_bit": d4,
        "D5_metered_endpoint_control": d5,
        "D6_fuse_regulator_protection": d6,
        "D7_stack_with_syldrun_control_only": d7,
        "remaining_gap": remaining_gap,
        "closes_CARD1_or_store_feed": False,
    }


def rnd(x, n=6):
    if isinstance(x, float):
        return round(x, n)
    if isinstance(x, dict):
        return {k: rnd(v, n) for k, v in x.items}
    if isinstance(x, list):
        return [rnd(v, n) for v in x]
    return x


def main:
    t16 = t2316_suite
    t17 = t2317_suite
    t18 = t2318_derived
    doc = {
        "title": "- public-property illustrations, including derived electronics combinations",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": HONESTY,
        "": t16,
        "": t17,
        "__derived_from_existing": t18,
        "any_combo_closes_CARD1_or_store_feed_on_paper": False,
        "all_still_need_bench_measurement": True,
    }
    OUT_JSON.write_text(json.dumps(rnd(doc), indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = []
    a = md.append
    a("# Public-property illustrations —  through ")
    a("")
    a("Illustration only. Not official ev. No headline moved. CARD1 and CARD2 stay open.")
    a("100% the project. review is not a co-inventor. Nothing filed.")
    a("")
    a("##  — tetris-style puzzle pieces, or a better pattern")
    a("")
    a("Sources:  words; #179 HTETRIS1 / HPATTRN1.")
    a(t16["tetris"]["note"])
    tz = t16["tetris"]
    a(f"- Gappy load: base useful {tz['gappy_base_useful']:.4f}; tetris after 8% header and 5% reorder {tz['gappy_tetris_useful']:.4f}; helps={tz['gappy_helps']}.")
    a(f"- Already packed: base {tz['already_packed_base']:.4f}; tetris {tz['already_packed_tetris']:.4f}; hurts={tz['already_packed_hurts']}.")
    a(t16["better_pattern"]["note"])
    bp = t16["better_pattern"]
    a(f"- Shannon bits/symbol at SNR=15: {bp['shannon_bits_per_symbol']:.4f}. Binary 1.0000, PAM4 {bp['pam4_useful']:.4f}, PAM8 {bp['pam8_useful']:.4f}, PAM16-attempt {bp['pam16_attempt_useful']:.4f}. Exceeds Shannon={bp['exceeds_shannon']}.")
    a(f"- Compression gain on a 40/60 mix: {bp['compress_mix_gain']:.4f}. Incompressible gain: {bp['incompressible_gain']:.4f}.")
    a("")
    a("##  — best pulse control, all or specific areas")
    a("")
    a("Sources:  words; #180 HPULCTRL1; related #10, #155, #179.")
    a(t17["note"])
    a(f"- Base R=32, 1 bit/pulse: {t17['base_R32_1bit']:.4f}. Multi-level 2 bits at same R: {t17['multilevel_2bit_same_R']:.4f}.")
    a(f"- Shorter pulses R=80 with electronics 32: {t17['shorter_pulses_R80_electronics_32']:.4f} (electronics bottleneck holds={t17['electronics_bottleneck_holds']}).")
    a(f"- Shorter pulses R=80 with electronics 64 and dispersion 50: {t17['shorter_pulses_R80_electronics_64_dispersion_50']:.4f}.")
    a(f"- Use-for-all overdrives the slow region: {t17['use_for_all_overdrives_slow_region']:.4f}. Use-for-specific matches it: {t17['use_for_specific_matches_slow_region']:.4f}.")
    a(f"- Energy-per-bit index, base vs multi-level: {t17['energy_per_bit_index_base']:.2f} vs {t17['energy_per_bit_index_multilevel']:.2f}.")
    a("")
    a("##  /  — derived combinations from the already-logged words, ideas, and methods")
    a("")
    a("Clarified at : building improvements by combining the words, ideas n methods, as done in prior step 4 runs, is in scope and stays the. Every derived combo cites its sources. No brand-new electronics mechanism with no trace was added.")
    d1, d2, d3 = t18["D1_per_region_pulse"], t18["D2_tetris_into_multilevel_pulses"], t18["D3_converter_steering_with_tax"]
    d4, d5, d6 = t18["D4_recapture_toward_energy_per_bit"], t18["D5_metered_endpoint_control"], t18["D6_fuse_regulator_protection"]
    a(f"- D1 per-region pulse {d1['sources']}: specific-areas beats use-for-all on the slow region={d1['specific_areas_beats_use_for_all_on_slow']}. Raises the electronics ceiling={d1['raises_electronics_ceiling']}.")
    a(f"- D2 tetris into multi-level pulses {d2['sources']}: combined illustration rate {d2['combined_illustration_rate']:.4f}. Exceeds electronics or Shannon={d2['exceeds_electronics_or_shannon']}.")
    a(f"- D3 converter plus steering {d3['sources']}: marks-only {d3['marks_only']:.4f}; O-E tax 0.10 {d3['oe_tax_0_10']:.4f}; helps={d3['helps']}. Photons cannot be charged.")
    a(f"- D4 recapture toward energy per bit {d4['sources']}: leftover {d4['unused_leftover']:.2f}, recapture {d4['recapture']:.4f}, exceeds leftover={d4['exceeds_leftover']}, raises rate ceiling={d4['raises_rate_ceiling']}.")
    a(f"- D5 metered control {d5['sources']}: overshoot {d5['no_meter_overshoot_useful']:.4f} vs metered {d5['metered_control_useful']:.4f}. Meter is a multiplier={d5['meter_is_throughput_multiplier']}.")
    a(f"- D6 fuse/regulator {d6['sources']}: useful during trip {d6['useful_during_trip']:.4f}. Raises throughput ceiling={d6['raises_throughput_ceiling']}.")
    a(f"- D7 stack {t18['D7_stack_with_syldrun_control_only']['sources']}: Syldrun invents capacity={t18['D7_stack_with_syldrun_control_only']['syldrun_invents_capacity']}. Raises official leftovers={t18['D7_stack_with_syldrun_control_only']['raises_official_leftovers']}.")
    a("")
    a("Remaining gap (becomes a hint-free solving card): " + t18["remaining_gap"]["gap"])
    a("")
    a("Closes CARD1 mid 4.888 vs 5.000 or best 18.476 vs 21.238, or store-feed 1.198 / 1.258, on paper: False.")
    a("All still need bench measurement. Headlines unchanged.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print(" gappy helps", tz["gappy_helps"], "packed hurts", tz["already_packed_hurts"], "shannon", bp["shannon_bits_per_symbol"], "exceeds", bp["exceeds_shannon"])
    print(" elec bottleneck", t17["electronics_bottleneck_holds"], "specific beats all", d1["specific_areas_beats_use_for_all_on_slow"])
    print(" closes", False, "gap card", t18["remaining_gap"]["becomes_hint_free_solving_card"])

if __name__ == "__main__":
    main

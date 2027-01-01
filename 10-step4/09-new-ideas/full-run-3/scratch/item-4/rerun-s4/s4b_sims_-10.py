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
SLOTS = 200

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


def isi_suite:
    # Timing guard so spread does not overlap the following pulse.
    # Sources:  Q2; #185 HTIMGRD1; HSYLTIM1 / HSYLCTL1 control only; #180 HPULCTRL1.
    # Without guard: pulse period T=1, spread tail 0.4 overlaps next, SER high, useful drops.
    # With guard: period T=1.4 so no overlap, SER low, raw pulse rate lower. u<=1.
    rate_unguarded = 1.00
    rate_guarded = 1.00 / 1.40
    ser_guarded = 0.02
    useful_guarded = rate_guarded * (1.0 - ser_guarded)
    mild = rate_unguarded * (1.0 - 0.25)   # mild overlap
    severe = rate_unguarded * (1.0 - 0.40)  # severe overlap
    return {
        "sources": [" Q2 words", "#185 HTIMGRD1", "HSYLTIM1 / HSYLCTL1 control layer only", "#180 HPULCTRL1"],
        "unguarded_rate": rate_unguarded,
        "unguarded_useful_mild_overlap_ser_0_25": mild,
        "unguarded_useful_severe_overlap_ser_0_40": severe,
        "guarded_rate": rate_guarded,
        "guarded_ser": ser_guarded,
        "guarded_useful": useful_guarded,
        "guard_helps_vs_mild_overlap": useful_guarded > mild,
        "guard_helps_vs_severe_overlap": useful_guarded > severe,
        "invents_capacity": False,
        "note": "If done correctly, the spread does not overlap the following pulse. The useful rate is then limited by pulse width plus spread time. A control layer can time the launches; it invents no capacity. u at most 1.",
    }


def light_sync_suite:
    # Light faster than electronics; add a slightly slower energy method to sync.
    # Sources:  Q3; #187 HLTSYNC1; related #180, #176, #8.
    light_rate, elec_rate = 80.0, 32.0
    # light-only, unsynced: misses when electronics cannot follow
    miss = 1.0 - (elec_rate / light_rate)
    useful_light_only = light_rate * (1.0 - miss)  # = 32
    # slower companion used for sync/handshake: sync improves, useful still min(light, elec, slower)
    slower = 40.0
    useful_synced = min(light_rate, elec_rate, slower)  # 32
    # if the slower path were used as the data path, useful would be 40 only if electronics could follow; they cannot, still 32
    return {
        "sources": [" Q3 words", "#187 HLTSYNC1", "related #180 HPULCTRL1", "related #176 HCONVMTR1", "related #8 TwinPath"],
        "light_rate": light_rate,
        "electronics_rate": elec_rate,
        "slower_companion_rate": slower,
        "useful_light_only_unsynced_limited_by_electronics": useful_light_only,
        "useful_with_slower_sync": useful_synced,
        "raises_electronics_ceiling": useful_synced > elec_rate + 1e-12,
        "note": "A slightly slower companion path can improve sync when light is faster than the endpoint, but useful throughput stays limited by the endpoint electronics or by the slower path. u at most 1. No free capacity.",
    }


def holdgate_suite:
    # Modified HoldGates at clog points: quick store then release when open.
    # Sources:  Q3; #188 HHGCLG1; #9 H3, HIMPHG1, HINNERHG1.
    burst = [1.40] * 40 + [0.70] * 160
    cap = 1.00

    def run(lams, buf_max, qmax=4.0):
        q = buf = 0.0
        served = spilled = 0.0
        delayed = 0.0
        for lam in lams:
            q += lam
            take = min(q, cap)
            q -= take
            served += take
            spare = cap - take
            if spare > 0 and buf > 0:
                rel = min(buf, spare)
                buf -= rel
                served += rel
                delayed += rel
            if q > qmax:
                extra = q - qmax
                room = buf_max - buf
                to_buf = min(extra, room)
                buf += to_buf
                spilled += extra - to_buf
                q = qmax
        return {"useful_per_slot": served / SLOTS, "spilled": spilled, "end_buf": buf, "released_from_buf": delayed}

    none = run(burst, 0.0)
    hg = run(burst, 8.0)
    over = run([1.20] * SLOTS, 8.0)
    over_none = run([1.20] * SLOTS, 0.0)
    return {
        "sources": [" Q3 words", "#188 HHGCLG1", "#9 HoldGate / H3", "HIMPHG1", "HINNERHG1"],
        "burst_no_buffer": none,
        "burst_holdgate_buf8": hg,
        "holdgate_helps_burst": hg["useful_per_slot"] > none["useful_per_slot"] + 1e-12 or hg["spilled"] < none["spilled"] - 1e-12,
        "steady_overload_no_buffer": over_none,
        "steady_overload_holdgate": over,
        "raises_ceiling": over["useful_per_slot"] > 1.0 + 1e-9,
        "note": "A clog-point HoldGate is a quick store-then-release buffer. It can absorb a burst and adds latency. u at most 1. It does not raise the endpoint-electronics bandwidth ceiling. Things arriving too fast still jam if the mean exceeds cap.",
    }


def reorder_suite:
    # Out of order arrival wastes time, energy, and heat.
    # Sources:  Q3 words; related #179 HTETRIS1 reassembly; #185 timing.
    in_order = 0.95
    out_order_raw = 0.95
    reorder_tax = 0.08  # extra time/energy/heat
    out_order = out_order_raw * (1.0 - reorder_tax)
    return {
        "sources": [" Q3 words: arriving out of order", "related #179 HTETRIS1", "related #185 HTIMGRD1"],
        "in_order_useful": in_order,
        "out_of_order_after_tax": out_order,
        "reorder_tax": reorder_tax,
        "note": "Arriving out of order causes time, energy, and heat waste. A reorder or reassembly cost is a tax, not a capacity gain.",
    }


def thermal_suite:
    # No-moving-parts + the mats / non-stick fluids / encase / gel / paste: heat, wear, noise, SNR.
    # Sources:  Q4/Q5/Q6; #189; #16, #12, #13, #30, #110, #154; #184 noise dampener.
    snr_hot = 15.0
    # illustration: lower temperature reduces noise power 10% (signal unchanged)
    snr_cooler = 15.0 / 0.90
    sh0, sh1 = shannon(snr_hot), shannon(snr_cooler)
    ser_hot, ser_cool = 0.04, 0.025
    return {
        "sources": [
            " Q4/Q5/Q6 words", "#189 HNOMOVE1 / HNSFLUID1",
            "#16 vacuum", "#12 / #13 cooling", "#30 gels/pastes/fluids (the new media)",
            "#110 coolant tunnels", "#154 immersion housings",
            "related #184 HNOISDP1",
        ],
        "snr_hot": snr_hot,
        "snr_cooler_signal_unchanged": snr_cooler,
        "shannon_hot": sh0,
        "shannon_cooler": sh1,
        "ser_hot": ser_hot,
        "ser_cooler": ser_cool,
        "invents_serdes_dac_adc": False,
        "invented_lifetime_number": False,
        "note": "No-moving-parts can reduce wear from physical movement. Heat, use, spikes, hiccups, and messed-up bits also cause wear. The mats, non-stick fluids, an encasing that opens for access, and gel or paste around the casing can help heat and maybe conductivity, which can lower noise and help SNR. No invented lifetime number. This does not invent a new SerDes, DAC, or ADC.",
    }


def best_combine:
    isi, sync, hg, ro, th = isi_suite, light_sync_suite, holdgate_suite, reorder_suite, thermal_suite
    # Combined: timing guard + holdgates at clogs + light/slower sync + cooler SNR + noise dampener + recapture leftover heat.
    # Still limited by electronics ceiling 32 in the light/sync units, and by u<=1 on the unit door.
    recap_leftover, eta = 0.20, 0.25
    rec = min(eta * recap_leftover, recap_leftover)
    return {
        "sources": [
            "#185 HTIMGRD1", "#187 HLTSYNC1", "#188 HHGCLG1", "#189 HNOMOVE1 / HNSFLUID1",
            "#184 HNOISDP1", "#176 HCONVMTR1", "#179 HPATTRN1", "#180 HPULCTRL1",
            "HSYLTIM1 / HSYLCTL1 control only", "#119 recapture",
            "#9 / HIMPHG1 / HINNERHG1", "#16", "#30", "#154",
            " words",
        ],
        "isi_guard_helps_vs_severe_overlap": isi["guard_helps_vs_severe_overlap"],
        "holdgate_helps_burst": hg["holdgate_helps_burst"],
        "sync_raises_electronics_ceiling": sync["raises_electronics_ceiling"],
        "cooler_shannon": th["shannon_cooler"],
        "recapture_of_unused_heat_or_energy": rec,
        "syldrun_invents_capacity": False,
        "new_serdes_dac_adc_mechanism": False,
        "closes_CARD1_or_store_feed": False,
        "note": "Best combine from the already-logged rows and words: Syldrun-timed pulse-spread guard, modified HoldGates at clog points, light plus a slightly slower sync path, noise dampener, recapture of unused leftover, and no-moving-parts plus the mats, non-stick fluids, encasing, gel or paste for heat and maybe conductivity. All stay bounded. None invents a new SerDes, DAC, or ADC. Official leftovers are unmoved.",
    }


def existing_vs_gap:
    return {
        "question_he_asked": ".",
        "already_on_record_that_address_parts": [
            "HoldGates (#9 H3, HIMPHG1, HINNERHG1) and new #188 placement at clog points: store then release, not a SerDes",
            "HSYLTIM1 / HSYLCTL1: timing and coordination as a control layer only",
            "#185 timing guard so spreads do not overlap: ISI management, not a new ADC",
            "#179 / #180 better pattern and pulse control, bounded by Shannon and noise",
            "#176 / #178 converters and O-E, with real tax, not a SerDes",
            "#184 noise dampener: raises SNR, adds no signal",
            "#12, #13, #16, #30, #110, #154 and new #189: cooling, vacuum, gels, pastes, fluids, immersion, no-moving-parts packaging",
            "#181 direction to combine the stuff to improve electronics",
        ],
        "does_not_already_invent": "A new or better SerDes, CAD/DAC, or ADC mechanism, or a new combo piece that is that mechanism, is not present as a traced invented device on the already-logged rows.",
        "residual_gap": "Q1 as labeled remains a residual need on the existing endpoint-electronics card. No follow-up card is issued in this wrap because that card already holds the residual, and the other answers are now on the record so they are not re-asked.",
        "new_mechanism_added_this_wrap": False,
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
    isi, sync, hg, ro, th = isi_suite, light_sync_suite, holdgate_suite, reorder_suite, thermal_suite
    best = best_combine
    gap = existing_vs_gap
    doc = {
        "title": " public-property illustrations: endpoint-electronics card answers, combined from the rows and words only",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": HONESTY,
        "isi_timing_guard": isi,
        "light_plus_slower_sync": sync,
        "holdgates_at_clog_points": hg,
        "reorder_cost": ro,
        "no_moving_parts_and_thermal": th,
        "best_combine_from_his_rows": best,
        "": gap,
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
    a("## Timing guard (Q2 as labeled)")
    a("Sources: " + ", ".join(isi["sources"]) + ".")
    a(isi["note"])
    a(f"- Unguarded mild overlap (SER 0.25) useful {isi['unguarded_useful_mild_overlap_ser_0_25']:.4f}; severe overlap (SER 0.40) useful {isi['unguarded_useful_severe_overlap_ser_0_40']:.4f}. Guarded useful {isi['guarded_useful']:.4f} (rate 1/1.4, SER 0.02). Helps vs mild={isi['guard_helps_vs_mild_overlap']}; helps vs severe={isi['guard_helps_vs_severe_overlap']}. Invents capacity={isi['invents_capacity']}.")
    a("")
     (Q3 as labeled)")
    a("Sources: " + ", ".join(sync["sources"]) + ".")
    a(sync["note"])
    a(f"- Light 80, electronics 32, slower companion 40. Useful light-only {sync['useful_light_only_unsynced_limited_by_electronics']:.4f}; with sync {sync['useful_with_slower_sync']:.4f}. Raises electronics ceiling={sync['raises_electronics_ceiling']}.")
    a("")
    a("## Modified HoldGates at clog points (Q3 as labeled)")
    a("Sources: " + ", ".join(hg["sources"]) + ".")
    a(hg["note"])
    a(f"- Burst, no buffer: useful {hg['burst_no_buffer']['useful_per_slot']:.4f}, spilled {hg['burst_no_buffer']['spilled']:.4f}. HoldGate buf 8: useful {hg['burst_holdgate_buf8']['useful_per_slot']:.4f}, spilled {hg['burst_holdgate_buf8']['spilled']:.4f}. Helps burst={hg['holdgate_helps_burst']}.")
    a(f"- Steady overload: no buffer {hg['steady_overload_no_buffer']['useful_per_slot']:.4f}; HoldGate {hg['steady_overload_holdgate']['useful_per_slot']:.4f}; raises ceiling={hg['raises_ceiling']}.")
    a("")
    a("## Reorder cost (Q3 by content)")
    a("Sources: " + ", ".join(ro["sources"]) + ".")
    a(ro["note"])
    a(f"- In-order useful {ro['in_order_useful']:.4f}. Out of order after 8% tax {ro['out_of_order_after_tax']:.4f}.")
    a("")
    a("## No-moving-parts and thermal (Q4 / Q5 / Q6 by content)")
    a("Sources: " + ", ".join(th["sources"]) + ".")
    a(th["note"])
    a(f"- SNR hot {th['snr_hot']:.2f} vs cooler {th['snr_cooler_signal_unchanged']:.4f} (signal unchanged). Shannon {th['shannon_hot']:.4f} -> {th['shannon_cooler']:.4f}. SER {th['ser_hot']:.3f} -> {th['ser_cooler']:.3f}. Invents SerDes/DAC/ADC={th['invents_serdes_dac_adc']}.")
    a("")
    a("## Best combine from the rows and words only")
    a("Sources: " + ", ".join(best["sources"]) + ".")
    a(best["note"])
    a(f"- Recapture of unused leftover 0.20 at eta 0.25: {best['recapture_of_unused_heat_or_energy']:.4f}. Syldrun invents capacity={best['syldrun_invents_capacity']}. New SerDes/DAC/ADC mechanism={best['new_serdes_dac_adc_mechanism']}. Closes CARD1 or store-feed={best['closes_CARD1_or_store_feed']}.")
    a("")
    a("## \"\"")
    a(gap["does_not_already_invent"])
    a(gap["residual_gap"])
    for line in gap["already_on_record_that_address_parts"]:
        a(f"- Already on record (part, not the missing mechanism): {line}")
    a("")
    a("All still need bench measurement. Headlines unchanged.  was not invented.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print("ISI vs mild", isi["guard_helps_vs_mild_overlap"], "vs severe", isi["guard_helps_vs_severe_overlap"], "guarded", isi["guarded_useful"])
    print("sync ceiling", sync["raises_electronics_ceiling"], "hg burst", hg["holdgate_helps_burst"], "hg ceiling", hg["raises_ceiling"])
    print("thermal shannon", th["shannon_hot"], "->", th["shannon_cooler"])

if __name__ == "__main__":
    main

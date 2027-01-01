#!/usr/bin/env python3
"""Public-property illustrations for , , and .

Combine only the already-logged rows and words. Cite sources.
No new SerDes, DAC, ADC, or fiber mechanism is invented.
Syldrun is a control layer only.
Illustration only. Not official ev. No headline move.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve.parent
OUT_JSON = HERE / "STEP4-SIMS---2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS---2026-11-22.md"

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
    "leftovers_unchanged": {
        "path_cap": 1.167,
        "store_feed": "1.198 / generous 1.258",
        "CARD1_mid": "4.888 vs 5.000",
        "CARD1_best": "18.476 vs 21.238",
        "energy_door": "1.875 vs 2.8",
    },
}


def volley_suite:
    # Artillery / rifle volley / machine-gun applied to path throughput and around SerDes/DAC/ADC.
    # Sources: ; #194 HVOLSER1; #76 HPL1; #114 / HC2ANS1; HGUNMECH1.
    # #76: artillery on fast lanes (fires slower) and the rest on many slow lanes (more of them, fire faster).
    # Does not add total energy. u at most 1.
    slow_lanes = 8
    slow_rate = 1.00
    fast_artillery_lanes = 2
    fast_rate = 0.50  # fires slower
    cap = slow_lanes * slow_rate + fast_artillery_lanes * fast_rate  # 9.00
    uncoord_tax = 0.15
    volley_tax = 0.05
    useful_uncoord = cap * (1.0 - uncoord_tax)
    useful_volley = cap * (1.0 - volley_tax)
    # Around a converter: stagger/burst arrivals; ceiling unchanged
    electronics = 32.0
    ser_unseq = electronics * (1.0 - 0.20)
    ser_volley = electronics * (1.0 - 0.08)
    return {
        "sources": [
            " words: ?",
            "#194 HVOLSER1",
            "#76 HPL1 rifle volleys + artillery, stacked emitters, fire-at-will, mixed fast/slow lanes",
            "#114 / HC2ANS1 machine-gun bursts or a constant stream",
            "HGUNMECH1",
        ],
        "path_cap_slow8_plus_artillery2": cap,
        "useful_uncoordinated_tax_0_15": useful_uncoord,
        "useful_volley_or_fire_at_will_tax_0_05": useful_volley,
        "volley_helps_path_vs_uncoordinated": useful_volley > useful_uncoord,
        "adds_total_energy": False,
        "electronics_ceiling_unchanged": electronics,
        "useful_around_converter_unsequenced": ser_unseq,
        "useful_around_converter_volley_stagger": ser_volley,
        "raises_serdes_dac_adc_ceiling": False,
        "closes_CARD1_or_store_feed": False,
        "note": (
            "Stacked volley or fire-at-will scheduling, and mixed slower artillery on fast lanes with "
            "faster fire on many slow lanes, can cut an uncoordinated collision or merge tax. Useful "
            "stays at or under real lane and emitter capacity. This does not add total energy. Around "
            "a SerDes, DAC, or ADC it can stagger or burst load and does not raise that electronics "
            "ceiling. u at most 1. No free capacity."
        ),
    }


def adc_direction_suite:
    # Direction only. Do not invent a better analog or an ADC minus the analog.
    analog_limit = 20.0
    digital_or_dc_side = 32.0
    useful_now = min(analog_limit, digital_or_dc_side)
    return {
        "sources": [
            " words: .",
            "#195 HADCDIR1 direction / need",
            "#186 already-logged need for a better serdes, cad, or adc",
        ],
        "analog_part_as_weak_link_in_this_illustration": analog_limit,
        "direct_current_or_digital_side": digital_or_dc_side,
        "useful_set_by_the_narrower_limit": useful_now,
        "better_analog_mechanism_invented": False,
        "adc_minus_the_analog_mechanism_invented": False,
        "closes_CARD1_or_store_feed": False,
        "note": (
            "If the analog part is the narrower limit, useful rate is set by that analog limit. "
            "Inventing a better analog, or an ADC minus the analog, is recorded as the direction. "
            "No such mechanism was invented in this wrap, and no invented close is assigned to it."
        ),
    }


def booster_heat_suite:
    leftover = 0.20
    eta_colocated = 0.25
    eta_far_with_transport = 0.18
    recap_co = min(leftover, leftover * eta_colocated)
    recap_far = min(leftover, leftover * eta_far_with_transport)
    assert recap_co <= leftover and eta_colocated < 1.0
    assert recap_far <= leftover and eta_far_with_transport < 1.0
    return {
        "sources": [
            " words: .",
            "#195 HADCDIR1 placement",
            "#119 recapture / heat redirect",
        ],
        "unused_leftover": leftover,
        "recapture_far_eta_0_18": recap_far,
        "recapture_colocated_with_adc_eta_0_25": recap_co,
        "colocated_returns_more_than_far_in_this_illustration": recap_co > recap_far,
        "recapture_at_most_leftover": True,
        "each_pass_under_100_percent": True,
        "invents_new_adc_or_booster_mechanism": False,
        "raises_throughput_ceiling": False,
        "closes_CARD1_or_store_feed": False,
        "note": (
            "Heat redirect can recapture unused leftover, with each pass under 100% and recapture at "
            "most that leftover. Co-locating the booster with the new ADC, or whatever it would be "
            "called, can cut transport loss versus a far redirect, and can return a little more of "
            "the leftover to that spot or to other spots. This invents no new ADC and does not raise "
            "a throughput ceiling."
        ),
    }


def lob_jam_suite:
    # Lob over jam concurrently with other things clearing the jam.
    # Helps only up to real bypass capacity minus lob latency and landing-merge cost. u<=1.
    slots = 20
    jam_slots = 10
    demand = 1.20
    main_during_jam = 0.20
    main_after_clear = 1.00
    c_bypass = 0.50
    lob_tax = 0.15
    useful_bypass = c_bypass * (1.0 - lob_tax)

    def run(use_lob, use_clear, force_lob_after_clear=False, painted=False):
        total = 0.0
        spilled = 0.0
        bypass = 0.0 if painted else useful_bypass
        for t in range(slots):
            jammed = (t < jam_slots) if use_clear else True
            if jammed:
                cap = main_during_jam + (bypass if use_lob else 0.0)
            else:
                cap = main_after_clear * ((1.0 - lob_tax) if (use_lob and force_lob_after_clear) else 1.0)
            served = min(demand, cap)
            total += served
            spilled += max(0.0, demand - served)
        return {
            "useful_per_slot": total / slots,
            "spilled": spilled,
            "raises_no_jam_ceiling": False,
        }

    clear_only = run(False, True)
    lob_only_no_clear = run(True, False)
    lob_plus_clear = run(True, True)
    painted = run(True, True, painted=True)
    force_after = run(True, True, force_lob_after_clear=True)
    return {
        "sources": [
            " words: .",
            "#196 HLOBJAM1",
            "#164 HJAMHOP1 jump / hop / ricochet past a jam (related, not a second bypass capacity in this illustration)",
            "#76 HPL1",
            "#114 / HC2ANS1",
            "#168 HJAMIMM1 other things that work to clear a jam",
            "#194 HVOLSER1",
        ],
        "demand_per_slot": demand,
        "main_during_jam": main_during_jam,
        "main_after_clear": main_after_clear,
        "bypass_capacity": c_bypass,
        "lob_latency_and_merge_tax": lob_tax,
        "useful_bypass_after_tax": useful_bypass,
        "clear_only": clear_only,
        "lob_only_jam_never_clears": lob_only_no_clear,
        "lob_plus_clear_concurrent": lob_plus_clear,
        "painted_or_virtual_lob_plus_clear": painted,
        "force_lob_after_clear": force_after,
        "lob_plus_clear_helps_vs_clear_only": lob_plus_clear["useful_per_slot"] > clear_only["useful_per_slot"],
        "painted_invents_capacity": False,
        "raises_no_jam_ceiling": False,
        "closes_CARD1_or_store_feed": False,
        "note": (
            "A real artillery lob over a jam, used while other things work to clear the jam, can "
            "carry bits on a bypass up to that bypass capacity minus lob latency and landing-merge "
            "cost. In this illustration it helps versus clear-only, and a painted or virtual lob "
            "does not help. Forcing the lob after the jam is gone can hurt. The no-jam path ceiling "
            "is not raised. u at most 1. No free capacity."
        ),
    }


def best_full_stack:
    # : combine the lob-over-jam with ALL the rest. Options, not free capacity.
    # Distinct real resources during a jam, no double-counting hop and lob as two bypasses.
    # Emergency lane is a distinct real parallel resource when used (#182).
    # Volley/Syldrun cut merge tax (control / scheduling), invent no capacity.
    # After the jam, do not force detours. No-jam ceiling unchanged at 1.00 in this illustration.
    # Official leftovers are not closed.
    slots = 20
    jam_slots = 10
    demand = 1.20
    main_jam = 0.20
    main_clear = 1.00
    lob = 0.50 * (1.0 - 0.15)   # #196, related #164 not added again
    emer = 0.30 * (1.0 - 0.10)  # #182 used only during the jam
    cap_jam_raw = main_jam + lob + emer  # 0.20+0.425+0.27 = 0.895
    merge_uncoord = 0.10
    merge_coordinated = 0.03  # volley + Syldrun control only
    cap_jam_uncoord = cap_jam_raw * (1.0 - merge_uncoord)
    cap_jam_coord = cap_jam_raw * (1.0 - merge_coordinated)

    def window(cap_jam, cap_clear):
        total = 0.0
        spilled = 0.0
        for t in range(slots):
            cap = cap_jam if t < jam_slots else cap_clear
            served = min(demand, cap)
            total += served
            spilled += max(0.0, demand - served)
        return total / slots, spilled

    clear_only, spill_clear = window(main_jam, main_clear)
    lob_clear, spill_lob = window(main_jam + lob, main_clear)
    full, spill_full = window(cap_jam_coord, main_clear)
    full_uncoord, spill_uncoord = window(cap_jam_uncoord, main_clear)
    # Recapture is an energy metric, not added into throughput
    recapture = min(0.20, 0.20 * 0.25)
    return {
        "sources": [
            " words: ",
            "#196 HLOBJAM1 artillery lob over jams while others clear (this)",
            "#164 HJAMHOP1 related hop / ricochet, not a second bypass capacity here",
            "#168 HJAMIMM1 clearing",
            "#76 HPL1 / #114 / #194 HVOLSER1 volley and artillery scheduling",
            "#182 HEMERLN1 emergency lanes, used only during the jam",
            "#188 HHGCLG1 HoldGates (burst, not a ceiling raise)",
            "#185 HTIMGRD1 timing guard",
            "#119 recapture / heat redirect (energy, not path capacity)",
            "#184 HNOISDP1 (SNR / Shannon, not path capacity)",
            "HSYLCTL1 / HSYLTIM1 control layer only",
        ],
        "demand_per_slot": demand,
        "clear_only_useful": clear_only,
        "clear_only_spilled": spill_clear,
        "lob_plus_clear_useful": lob_clear,
        "lob_plus_clear_spilled": spill_lob,
        "full_stack_coordinated_useful": full,
        "full_stack_coordinated_spilled": spill_full,
        "full_stack_uncoordinated_useful": full_uncoord,
        "jam_capacity_before_merge_tax": cap_jam_raw,
        "jam_capacity_coordinated": cap_jam_coord,
        "no_jam_ceiling_in_this_illustration": main_clear,
        "full_stack_helps_vs_clear_only": full > clear_only,
        "full_stack_helps_vs_lob_plus_clear": full > lob_clear,
        "raises_no_jam_ceiling": False,
        "recapture_of_unused_leftover_energy": recapture,
        "syldrun_invents_capacity": False,
        "raises_serdes_dac_adc_ceiling": False,
        "closes_CARD1_or_store_feed": False,
        "other_metrics_this_stack_can_improve": [
            "Useful delivery during a jam, versus clear-only or versus lob-plus-clear without the extra real emergency lane and without coordination (throughput in the jam window).",
            "Spill or dump loss during the jam (less lost work in this illustration).",
            "Energy leftover via recapture / heat redirect (#119), at most unused leftover, each pass under 100% — not added into path throughput.",
            "SNR / Shannon if a noise dampener is used (#184), with the signal unchanged — not a path-capacity raise.",
            "Burst headroom from HoldGates and volley scheduling, without raising the steady no-jam ceiling.",
        ],
        "other_metrics_this_stack_does_not_improve_by_itself": [
            "Official CARD1 mid 4.888 vs 5.000 or best 18.476 vs 21.238.",
            "Official store-feed 1.198 / 1.258, path cap 1.167, or energy door 1.875 vs 2.8.",
            "A SerDes, DAC, or ADC electronics ceiling.",
            "A fiber or cable bandwidth ceiling.",
        ],
        "note": (
            "The best honest full stack in this illustration uses a real artillery lob bypass "
            "concurrent with jam clearing, plus a real emergency lane only while jammed, plus "
            "volley and control-layer coordination that cuts merge tax and invents no capacity. "
            "Related hop / ricochet (#164) is cited and is not added as a second bypass on top of "
            "the lob. After the jam, detours are not forced, so the no-jam ceiling stays 1.00 here. "
            "Useful in the 20-slot window can rise versus clear-only, and stays under demand when "
            "the jam is on. Options are not free capacity. u at most 1. Official leftovers are unmoved."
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
    vol = volley_suite
    adc = adc_direction_suite
    boost = booster_heat_suite
    lob = lob_jam_suite
    stack = best_full_stack
    doc = {
        "title": "– public-property illustrations: volley on throughput and converters, ADC direction, heat-redirect booster, lob-over-jam, best full stack",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": HONESTY,
        "dac_priority_as_he_stated": {
            "sources": [" words: ."],
            "dac_may_not_need_much_help": True,
            "serdes_and_adc_definitely_need_help": True,
            "maybe_all_three": True,
            "new_dac_mechanism_invented": False,
        },
        "volley_artillery_machine_gun": vol,
        "adc_direction": adc,
        "booster_colocated_heat_redirect": boost,
        "artillery_lob_over_jam": lob,
        "best_full_stack_": stack,
        "any_combo_closes_CARD1_or_store_feed_on_paper": False,
        "all_still_need_bench_measurement": True,
    }
    OUT_JSON.write_text(json.dumps(rnd(doc), indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = []
    a = md.append
    a("# Public-property illustrations — , , ")
    a("")
    a("Illustration only. Not official ev. No headline moved. CARD1 and CARD2 stay open.")
    a("100% the project. review is not a co-inventor. Nothing filed.")
    a("Syldrun is a control layer only. No new SerDes, DAC, ADC, or fiber mechanism was invented in this wrap.")
    a("")
    a("## Artillery / volley / machine-gun on throughput and around SerDes, DAC, and ADC ()")
    a("Sources: " + ", ".join(vol["sources"]) + ".")
    a(vol["note"])
    a(
        f"- Path cap in this mixed-lane illustration {vol['path_cap_slow8_plus_artillery2']:.4f}. Uncoordinated useful {vol['useful_uncoordinated_tax_0_15']:.4f}; volley / fire-at-will useful {vol['useful_volley_or_fire_at_will_tax_0_05']:.4f}; helps={vol['volley_helps_path_vs_uncoordinated']}. Adds total energy={vol['adds_total_energy']}."
    )
    a(
        f"- Around a converter, electronics ceiling unchanged {vol['electronics_ceiling_unchanged']:.0f}: unsequenced useful {vol['useful_around_converter_unsequenced']:.4f}; volley stagger {vol['useful_around_converter_volley_stagger']:.4f}. Raises SerDes/DAC/ADC ceiling={vol['raises_serdes_dac_adc_ceiling']}."
    )
    a("")
    a("## ADC direction () — no mechanism invented")
    a("Sources: " + ", ".join(adc["sources"]) + ".")
    a(adc["note"])
    a(
        f"- Illustration: analog weak-link limit {adc['analog_part_as_weak_link_in_this_illustration']:.0f}, other side {adc['direct_current_or_digital_side']:.0f}, useful {adc['useful_set_by_the_narrower_limit']:.4f}. Better analog invented={adc['better_analog_mechanism_invented']}. ADC minus the analog invented={adc['adc_minus_the_analog_mechanism_invented']}."
    )
    a("")
    a("## Booster co-located with the new ADC, heat redirect ()")
    a("Sources: " + ", ".join(boost["sources"]) + ".")
    a(boost["note"])
    a(
        f"- Unused leftover {boost['unused_leftover']:.2f}. Far recapture {boost['recapture_far_eta_0_18']:.4f}; co-located recapture {boost['recapture_colocated_with_adc_eta_0_25']:.4f}. Invents a new ADC or booster={boost['invents_new_adc_or_booster_mechanism']}. Raises throughput ceiling={boost['raises_throughput_ceiling']}."
    )
    a("")
    a("## Artillery lob over jams while other things clear them ()")
    a("Sources: " + ", ".join(lob["sources"]) + ".")
    a(lob["note"])
    a(
        f"- Clear only useful {lob['clear_only']['useful_per_slot']:.4f}, spilled {lob['clear_only']['spilled']:.4f}. Lob only (jam never clears) useful {lob['lob_only_jam_never_clears']['useful_per_slot']:.4f}. Lob plus clear concurrent useful {lob['lob_plus_clear_concurrent']['useful_per_slot']:.4f}, spilled {lob['lob_plus_clear_concurrent']['spilled']:.4f}; helps vs clear-only={lob['lob_plus_clear_helps_vs_clear_only']}."
    )
    a(
        f"- Painted or virtual lob useful {lob['painted_or_virtual_lob_plus_clear']['useful_per_slot']:.4f}. Forcing the lob after clear useful {lob['force_lob_after_clear']['useful_per_slot']:.4f}. Raises no-jam ceiling={lob['raises_no_jam_ceiling']}."
    )
    a("")
    a("## Best full stack — lob-over-jam combined with all the rest ()")
    a("Sources: " + ", ".join(stack["sources"]) + ".")
    a(stack["note"])
    a(
        f"- Clear only useful {stack['clear_only_useful']:.4f} (spilled {stack['clear_only_spilled']:.4f}). Lob plus clear useful {stack['lob_plus_clear_useful']:.4f}. Full stack, coordinated, useful {stack['full_stack_coordinated_useful']:.4f} (spilled {stack['full_stack_coordinated_spilled']:.4f}); uncoordinated {stack['full_stack_uncoordinated_useful']:.4f}."
    )
    a(
        f"- Jam capacity before merge tax {stack['jam_capacity_before_merge_tax']:.4f}; coordinated {stack['jam_capacity_coordinated']:.4f}. No-jam ceiling in this illustration {stack['no_jam_ceiling_in_this_illustration']:.4f}. Raises no-jam ceiling={stack['raises_no_jam_ceiling']}. Recapture of unused leftover (energy, not path capacity) {stack['recapture_of_unused_leftover_energy']:.4f}."
    )
    a("- Other metrics this stack can improve:")
    for line in stack["other_metrics_this_stack_can_improve"]:
        a(f"  - {line}")
    a("- Other metrics this stack does not, by itself, improve:")
    for line in stack["other_metrics_this_stack_does_not_improve_by_itself"]:
        a(f"  - {line}")
    a(
        f"- Syldrun invents capacity={stack['syldrun_invents_capacity']}. Raises SerDes/DAC/ADC ceiling={stack['raises_serdes_dac_adc_ceiling']}. Closes CARD1 or store-feed={stack['closes_CARD1_or_store_feed']}."
    )
    a("")
    a("The priority, recorded typo-accurately:  is earlier in chains; SerDes and ADC definitely need help; maybe all three. No new DAC mechanism was invented.")
    a("")
    a("All still need bench measurement. Headlines unchanged.  was not invented.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print("volley path", vol["useful_uncoordinated_tax_0_15"], "->", vol["useful_volley_or_fire_at_will_tax_0_05"])
    print("lob clear-only", lob["clear_only"]["useful_per_slot"], "lob+clear", lob["lob_plus_clear_concurrent"]["useful_per_slot"])
    print("stack", stack["clear_only_useful"], stack["lob_plus_clear_useful"], stack["full_stack_coordinated_useful"])
    print("closes", stack["closes_CARD1_or_store_feed"], "ceiling", stack["raises_no_jam_ceiling"])


if __name__ == "__main__":
    main

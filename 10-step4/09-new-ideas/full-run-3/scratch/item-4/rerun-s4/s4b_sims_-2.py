#!/usr/bin/env python3
"""Public-property illustrations for -.

Diodes in all combos. Caps 32/20. No invented ev(). No over-unity.
HoldGate + prism + value-assign does not supply the conversion-rate core.
Density versus heat/power per volume is tested on the one-unit cookie.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "STEP4-SIMS---2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS---2026-11-22.md"

ELECTRONICS = 32.0
CABLE = 20.0
DIODE = 0.98

HONESTY = {
    "illustration_only": True,
    "official_ev": False,
    "headline_moved": False,
    "supplies_or_moves_conversion_rate_core": False,
    "diodes_in_all_combos": True,
    "u_at_most_1": True,
    "each_pass_under_100_percent": True,
    "recapture_at_most_unused_leftover": True,
    "no_over_unity": True,
    "electronics_cap": ELECTRONICS,
    "cable_cap": CABLE,
    "all_in_one_row_tested": "#104 / HCOOKIE1,  Everything as one unit",
    "leftovers_unchanged": {
        "path_cap": 1.167,
        "store_feed": "1.198 / generous 1.258",
        "CARD1_mid": "4.888 vs 5.000",
        "CARD1_best": "18.476 vs 21.238",
        "energy_door": "1.875 vs 2.8",
    },
}


def wd(useful, cap):
    return min(useful * DIODE, cap, ELECTRONICS)


def rnd(obj):
    if isinstance(obj, float):
        return round(obj, 6)
    if isinstance(obj, dict):
        return {k: rnd(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [rnd(v) for v in obj]
    return obj


GREEN_MAP = [
    {
        "card": "Analog-parts teaching picture",
        "green_or_near_green": "1 Waveform in (green / start). 2 Sample and hold (next green).",
        "holdgate_help": "Sample-and-hold is the closest public cousin of a HoldGate: it can take a short look and hold it steady. It does not create the incoming waveform. Partial help on 1 (after the wave arrives); strong help on 2.",
    },
    {
        "card": "Conversion-core teaching picture",
        "green_or_near_green": "1 Sampling / switching rate (green). The core itself is the inside process that sets how fast form changes.",
        "holdgate_help": "A HoldGate can hold a look until the next stage is ready, and can help settling by waiting. It does not raise how often a new look can be taken, and is not the compare / quantize decision itself.",
    },
    {
        "card": "Converter-system teaching picture",
        "green_or_near_green": "1 THE CORE (green). Analog front is next.",
        "holdgate_help": "A HoldGate sits around the core, especially in the analog front as a hold. It is not the core. Already recorded on #197: HoldGate principles improve around a converter and do not raise its ceiling.",
    },
    {
        "card": "Converter process card",
        "green_or_near_green": "1 What physically happens / capture (green). 2 Sample and hold is the next process block.",
        "holdgate_help": "Strong help on sample and hold. A hold can keep a captured moment steady for compare or measure. It does not, by itself, change form, compare, quantize, encode, or reconstruct.",
    },
    {
        "card": "SerDes leftover card",
        "green_or_near_green": "1 (green) What is still open: the serializer / deserializer itself, not only the path around it.",
        "holdgate_help": "A HoldGate can store and release around a SerDes (as in #188 at clog points) and can help margin or timing. It does not itself serialize or raise the SerDes conversion-rate core. The green leftover stays open.",
    },
    {
        "card": "DAC leftover card",
        "green_or_near_green": "1 (green) What is still open: the digital-to-analog converter itself, not only the path around it.",
        "holdgate_help": "A HoldGate can hold a code or an analog level around a DAC. It does not do the switch / reconstruct core. The green leftover stays open.",
    },
    {
        "card": "ADC leftover card",
        "green_or_near_green": "1 (green) What is still open: the analog-to-digital converter itself, not only the path around it.",
        "holdgate_help": "Strongest leftover-card fit: public ADCs already use a sample-and-hold. A HoldGate can help that front and can hold a value for assignment to a number. Value-assign and a prism inside still need the compare / quantize neighborhood. The green leftover stays open.",
    },
    {
        "card": "Fiber / cable leftover card",
        "green_or_near_green": "1 (green) What is still open: the cable or fiber itself, when it is narrower than the electronics at the ends.",
        "holdgate_help": "A HoldGate sits at a node or an end, not in the medium. It does not widen the fiber or raise the cable cap of 20. A radio through-path is a different real medium, not a raised fiber cap. The green leftover stays open.",
    },
    {
        "card": "Endpoint-electronics leftover card",
        "green_or_near_green": "1 (green) What is still open: endpoint electronics that last, are less fragile, and/or move more bits, without pretending a bound is gone.",
        "holdgate_help": "Already on #188: HoldGates at clog points can store and release, which can help duty or stress around the endpoint. That is not a raised conversion-rate core. The green leftover stays open.",
    },
]


def main():
    # RF through materials
    wired = wd(CABLE * 0.90, CABLE)
    thru_dielectric = wd(CABLE * 0.70, CABLE)   # some absorption
    thru_wet = wd(CABLE * 0.35, CABLE)          # more absorption
    thru_metal = wd(CABLE * 0.05, CABLE)        # mostly blocked
    # higher frequency: more nominal BW fraction but worse absorption
    hi_f_nom = 1.20
    hi_f_abs = 0.45
    hi_f = wd(min(CABLE * hi_f_nom * hi_f_abs, CABLE), CABLE)
    lo_f = wd(CABLE * 0.80 * 0.85, CABLE)  # less BW, less absorption
    wired_power_eta = 0.90
    wireless_power_eta = 0.30
    wireless_power = min(1.0 * wireless_power_eta, 1.0)  # under 100%

    # Hold + value assign (stable input vs drooping hold)
    droop = wd(24.0, ELECTRONICS)
    held_stable = wd(29.5, ELECTRONICS)
    rate_cap = ELECTRONICS  # core rate unchanged

    # Prism inside HoldGate
    no_prism = wd(CABLE * 0.70, CABLE)
    right_prism = wd(CABLE * 0.88, CABLE)
    wrong_prism = wd(CABLE * 0.55, CABLE)

    # Coating
    no_coat = wd(ELECTRONICS * 0.70, ELECTRONICS) / ELECTRONICS * ELECTRONICS
    # redo clearly
    no_coat = wd(22.4, ELECTRONICS)  # 32*0.70
    good_coat = wd(25.6, ELECTRONICS)  # 32*0.80
    thick_coat = wd(19.2, ELECTRONICS)  # 32*0.60

    # Low-power through in cookie / close distance
    # short in-package: even weaker TX can be useful
    long_weak = wd(CABLE * 0.20, CABLE)  # weak and far: not useful enough
    short_weak = wd(CABLE * 0.55, CABLE)  # weak but short, holds up
    short_strong = wd(CABLE * 0.85, CABLE)  # more TX power, better SNR, more energy cost
    # bandwidth vs power: half TX power ~ worse SNR, useful * 0.70 after FEC/overhead
    half_power_useful = wd(CABLE * 0.85 * 0.70, CABLE)

    # Density vs heat/power per volume on one-unit cookie
    # baseline unit side L=1, power P=1, volume 1, flux ~ P/L^2 = 1, n_in_room = 1 (normalized)
    # shrink linear scale s=0.5: volume 0.125, n_in_same_room = 8 if packing follows 1/s^3
    # heat flux * 1/s^2 = 4x if P unchanged; room total heat * 8 if all 8 units keep P=1
    s = 0.5
    n_fit = 1.0 / (s ** 3)  # 8
    flux_ratio = 1.0 / (s ** 2)  # 4
    room_heat_same_P = n_fit * 1.0  # 8
    # if power per unit also drops with area or with lower-power links, say P_unit = 0.7
    p_unit_low = 0.70
    room_heat_lower_P = n_fit * p_unit_low  # 5.6, still more than baseline 1
    # wireless helps interconnect; does not remove flux
    cookie_complete_by_wireless_alone = False

    data = {
        "rf_through": {
            "wired_useful_of_20": wired,
            "thru_dielectric_of_20": thru_dielectric,
            "thru_wet_or_lossy_of_20": thru_wet,
            "thru_metal_of_20": thru_metal,
            "higher_freq_more_bw_more_absorption_of_20": hi_f,
            "lower_freq_less_bw_less_absorption_of_20": lo_f,
            "wired_power_transfer_eta": wired_power_eta,
            "wireless_power_transfer_eta": wireless_power_eta,
            "raises_fiber_cap_or_core": False,
        },
        "hold_plus_value_assign": {
            "useful_drooping_hold_of_32": droop,
            "useful_stable_hold_then_assign_of_32": held_stable,
            "conversion_rate_cap_still": rate_cap,
            "raises_core": False,
        },
        "prism_inside_holdgate": {
            "useful_no_prism_of_20": no_prism,
            "useful_correct_size_shape_of_20": right_prism,
            "useful_wrong_size_shape_of_20": wrong_prism,
            "raises_core": False,
        },
        "coating": {
            "useful_no_coating_of_32": no_coat,
            "useful_helpful_thin_coating_of_32": good_coat,
            "useful_too_thick_coating_of_32": thick_coat,
            "raises_core": False,
        },
        "low_power_thru_in_one_unit_cookie": {
            "checked_against": "#104 / HCOOKIE1,  Everything as one unit; also #72, #152, #153, #154, #37",
            "all_components_not_only_cpu_gpu": True,
            "useful_weak_and_far_of_20": long_weak,
            "useful_weak_but_short_in_package_of_20": short_weak,
            "useful_stronger_tx_short_of_20": short_strong,
            "useful_half_tx_power_with_snr_tax_of_20": half_power_useful,
            "completes_cookie_by_itself": cookie_complete_by_wireless_alone,
            "raises_core": False,
        },
        "density_vs_heat_power_per_volume": {
            "shrink_linear_scale": s,
            "units_that_fit_in_same_room": n_fit,
            "heat_flux_ratio_if_power_unchanged": flux_ratio,
            "room_total_heat_ratio_if_power_per_unit_unchanged": room_heat_same_P,
            "room_total_heat_ratio_if_power_per_unit_0_70": room_heat_lower_P,
            "wireless_removes_the_extra_heat": False,
            "more_no_moving_parts_automatic": False,
            "can_reduce_some_mechanical_connectors": True,
        },
        "holdgate_plus_prism_plus_value_assign_supplies_or_moves_core": False,
        "green_step_map": GREEN_MAP,
    }

    v_rf = (
        f"Through-material radio or other signals can pass through some materials and can hit an area slower or faster than going around, depending on frequency, bandwidth, and absorption. "
        f"Cable-cap useful after the diode pass: a wired path {wired:.4f} of 20; through a dielectric {thru_dielectric:.4f}; through a wet or lossy barrier {thru_wet:.4f}; through metal {thru_metal:.4f}, mostly blocked. "
        f"Higher frequency with more nominal bandwidth but more absorption {hi_f:.4f} of 20; lower frequency with less bandwidth and less absorption {lo_f:.4f} of 20. "
        f"Wireless power-transfer eta {wireless_power_eta:.2f} versus wired {wired_power_eta:.2f}, both under 100%. This is a different real medium, not a raised fiber cap, and not a conversion-rate core."
    )
    v_hg = (
        f"A HoldGate plus value-assigning: useful after the diode pass, a drooping hold {droop:.4f} of 32; a stable hold then assign {held_stable:.4f} of 32. The conversion-rate cap stays {rate_cap:.4f}. "
        f"The HoldGate helps the input to assignment; it does not raise the compare / quantize core."
    )
    v_pr = (
        f"A correctly sized and shaped prism inside a HoldGate: useful after the diode pass, no prism {no_prism:.4f} of 20; correct size and shape {right_prism:.4f}; wrong size or shape {wrong_prism:.4f}, which can hurt. "
        f"Spectral split is not free extra bandwidth. Turning the held signal into numbers still needs the compare / quantize neighborhood."
    )
    v_c = (
        f"A tiny coating to facilitate conversions: useful after the diode pass, no coating {no_coat:.4f} of 32; a helpful thin coating {good_coat:.4f}; too thick {thick_coat:.4f}, which can hurt. Invents no capacity."
    )
    v_lo = (
        f"If through-signals hold up and send power is low, even a weaker link can be useful at short in-package reach, on the one-unit cookie (#104 / HCOOKIE1, everything as one unit, all components, not only CPU and GPU). "
        f"Cable-cap useful after the diode pass: weak and far {long_weak:.4f} of 20; weak but short {short_weak:.4f}; stronger transmit, short {short_strong:.4f}; half transmit power with an SNR/FEC tax {half_power_useful:.4f}. "
        f"That can close some distance and help interconnects. It does not, by itself, complete the cookie."
    )
    v_d = (
        f" density: if a one-unit cookie shrinks by linear scale {s:.2f}, about {n_fit:.0f} units can fit in the same room (1/s^3). "
        f"If power per unit is unchanged, heat flux rises by about {flux_ratio:.0f}x (1/s^2) and room total heat rises by about {room_heat_same_P:.0f}x. "
        f"If power per unit falls to 0.70, room total heat is still about {room_heat_lower_P:.2f}x the baseline room. "
        f"A wireless or through-signal link does not remove that heat. More units in the room is a packing gain, not a raised conversion-rate core and not free capacity. "
        f"Through-signal interconnects can reduce some mechanical connectors or cables and so can support more no-moving-parts design (#189); they do not automatically make every part motionless."
    )

    doc = {
        "title": "-: through-material signals, HoldGate green-step map, prism-in-HoldGate, coating, low-power all-in-one density",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": HONESTY,
        "sims": rnd(data),
        "verdicts": {
            "rf_through": v_rf,
            "hold_plus_value": v_hg,
            "prism_inside": v_pr,
            "coating": v_c,
            "low_power_cookie": v_lo,
            "density_heat": v_d,
            "core": "The HoldGate + prism + value-assign combo does not, on paper, supply or move the per-converter conversion-rate core, including on ADC, SerDes, or DAC. Residual stays on the issued leftover cards.",
        },
        "new_leftover_solving_card_issued": False,
    }
    OUT_JSON.write_text(json.dumps(doc, indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = []
    a = md.append
    a("# - — through-material signals, HoldGate green-step map, prism-in-HoldGate, coating, all-in-one density")
    a("")
    a("Illustration only. Not official ev(). No headline moved. CARD1 and CARD2 stay open.")
    a("100% the project. review is not a co-inventor. Nothing filed.")
    a("Diodes in every combo, pass 0.98. Electronics cap 32, cable cap 20. Syldrun is control only.")
    a("HoldGate + prism + value-assign does not supply or move the conversion-rate core. No new leftover-solving card.")
    a("All-in-one row tested: #104 / HCOOKIE1,  Everything as one unit, all components, not only CPU and GPU.")
    a("")
    a("## Green-step map (HoldGate versus the green / start steps on all issued cards)")
    a("")
    for item in GREEN_MAP:
        a(f"- **{item['card']}.** Green: {item['green_or_near_green']} HoldGate: {item['holdgate_help']}")
    a("")
    a("## Verdicts")
    a("- #232 HRFTHRU1: " + v_rf)
    a("- #233 / #234 HHGGREEN1 / HHGVAL1: " + v_hg)
    a("- #235 HHGPRISM1: " + v_pr)
    a("- #236 HCOATCV1: " + v_c)
    a("- #237 HTHRULOW1 (-, vs #104 / HCOOKIE1): " + v_lo)
    a("- Density versus heat/power per volume (): " + v_d)
    a("- Core: " + doc["verdicts"]["core"])
    a("")
    a("Official headlines moved: no. All still need bench measurement.  and  were not invented.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print("rf", rnd(wired), rnd(thru_dielectric), rnd(thru_wet), rnd(thru_metal), rnd(hi_f), rnd(lo_f))
    print("hold", rnd(droop), rnd(held_stable))
    print("prism", rnd(no_prism), rnd(right_prism), rnd(wrong_prism))
    print("coat", rnd(no_coat), rnd(good_coat), rnd(thick_coat))
    print("low", rnd(long_weak), rnd(short_weak), rnd(short_strong), rnd(half_power_useful))
    print("dens", n_fit, flux_ratio, room_heat_same_P, room_heat_lower_P)


if __name__ == "__main__":
    main()

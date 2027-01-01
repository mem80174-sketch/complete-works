#!/usr/bin/env python3
"""Public-property illustrations for  nested core.

Diodes in all combos. Caps 32/20. No invented ev. No over-unity.
A nested glass/prism/diamond core plus inner best-shape core with optional
fluid or gel fill does not, on paper, supply the conversion-rate core.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve.parent
OUT_JSON = HERE / "STEP4-SIMS--2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS--2026-11-22.md"

ELECTRONICS = 32.0
CABLE = 20.0
DIODE = 0.98

HONESTY = {
    "illustration_only": True,
    "official_ev": False,
    "headline_moved": False,
    "supplies_or_moves_conversion_rate_core": False,
    "strongest_core_direction_candidate_if_optical_resonator_sampling_works": True,
    "diodes_in_all_combos": True,
    "u_at_most_1": True,
    "each_pass_under_100_percent": True,
    "recapture_at_most_unused_leftover": True,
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


def wd(useful, cap):
    return min(useful * DIODE, cap, ELECTRONICS)


def rnd(obj):
    if isinstance(obj, float):
        return round(obj, 6)
    if isinstance(obj, dict):
        return {k: rnd(v) for k, v in obj.items}
    if isinstance(obj, list):
        return [rnd(v) for v in obj]
    return obj


def main:
    # Too-fast arrival: some overlap / missed settling. A delay/bounce path can reduce that.
    too_fast = wd(22.4, ELECTRONICS)          # 32 * 0.70
    # Sphere / whispering-gallery-like inner core: longer photon life, more delay, less overlap
    sphere = wd(27.2, ELECTRONICS)            # 32 * 0.85
    # Egg / ellipsoid: mixed path lengths, modest help, not automatically better than a sphere
    egg = wd(25.6, ELECTRONICS)               # 32 * 0.80
    # Poorly sized inner core: scattering / mode mess, can hurt
    bad_shape = wd(19.2, ELECTRONICS)         # 32 * 0.60

    # Transparent vs opaque, on a cable-like optical useful of 20
    trans_glass = wd(CABLE * 0.80, CABLE)
    trans_diamond = wd(CABLE * 0.88, CABLE)   # lower absorption, higher index; not free bandwidth
    opaque_uncoated = wd(CABLE * 0.20, CABLE) # absorbs rather than bounces
    opaque_coated = wd(CABLE * 0.78, CABLE)   # inner reflective wall can bounce

    # Fluid / gel fill
    no_fill = wd(27.2, ELECTRONICS)
    clear_gel = wd(26.24, ELECTRONICS)        # slightly more delay and coupling, a little loss
    water_like = wd(24.32, ELECTRONICS)       # more absorption in some bands, more cooling later
    lossy_fill = wd(17.92, ELECTRONICS)       # too absorptive or bubbly, hurts
    leftover_heat = 0.20
    recapture_no_fill = min(leftover_heat * 0.10, leftover_heat)  # little cooling path
    recapture_fluid = min(leftover_heat * 0.25, leftover_heat)    # inner fluid helps reject/recapture some leftover
    # recapture cannot exceed leftover
    assert recapture_fluid <= leftover_heat

    # Solid-state vs gel/paste/liquid as the converting medium itself (speed / stability)
    solid = wd(31.36, ELECTRONICS)            # 32 * 0.98 after diode already in wd; use 32*1.0 raw? 
    # Use raw useful before diode so comparison is clear: solid high, gel slower settling
    solid = wd(32.0 * 0.95, ELECTRONICS)
    gel_core = wd(32.0 * 0.70, ELECTRONICS)   # slower, more temperature drift
    liquid_crystal = wd(32.0 * 0.78, ELECTRONICS)
    paste_unstable = wd(32.0 * 0.55, ELECTRONICS)

    # Charge-carrier conversion is public physics, not a raised core
    photoelectric_is_conversion = True
    transistor_switching_is_conversion = True
    invents_capacity = False

    data = {
        "too_fast_and_shapes": {
            "useful_too_fast_overlap_of_32": too_fast,
            "useful_sphere_inner_core_of_32": sphere,
            "useful_egg_inner_core_of_32": egg,
            "useful_poorly_sized_inner_core_of_32": bad_shape,
            "sphere_automatically_best_for_every_band": False,
        },
        "materials_transparent_or_opaque": {
            "useful_transparent_glass_of_20": trans_glass,
            "useful_transparent_diamond_of_20": trans_diamond,
            "useful_opaque_uncoated_of_20": opaque_uncoated,
            "useful_opaque_with_inner_reflective_coat_of_20": opaque_coated,
            "raises_fiber_cap_or_core": False,
        },
        "fluid_or_gel_fill": {
            "useful_no_fill_of_32": no_fill,
            "useful_clear_gel_fill_of_32": clear_gel,
            "useful_water_like_fill_of_32": water_like,
            "useful_too_lossy_or_bubbly_fill_of_32": lossy_fill,
            "leftover_heat": leftover_heat,
            "recapture_no_fill": recapture_no_fill,
            "recapture_with_inner_fluid": recapture_fluid,
        },
        "solid_state_vs_gel_paste_liquid": {
            "useful_solid_state_core_of_32": solid,
            "useful_gel_core_of_32": gel_core,
            "useful_liquid_crystal_core_of_32": liquid_crystal,
            "useful_unstable_paste_core_of_32": paste_unstable,
            "gel_or_liquid_often_slower_and_less_stable": True,
        },
        "electrons_and_conversion": {
            "adding_removing_or_moving_charge_carriers_can_cause_conversion": True,
            "examples": ["photodiode / photoelectric", "transistor switching"],
            "invents_capacity": invents_capacity,
            "is_the_missing_conversion_rate_core": False,
        },
        "nested_core_supplies_or_moves_conversion_rate_core": False,
        "strongest_core_direction_candidate_if_optical_resonator_sampling_works": True,
    }

    v_shape = (
        f"A too-fast arrival with overlap, useful after the diode pass, {too_fast:.4f} of 32. "
        f"A sphere-like inner core that delays by bouncing (a whispering-gallery or resonator cousin) {sphere:.4f} of 32. "
        f"An egg or ellipsoid, with mixed path lengths, {egg:.4f} of 32, modest help, not automatically better than a sphere. "
        f"A poorly sized or poorly shaped inner core {bad_shape:.4f} of 32, which can hurt."
    )
    v_mat = (
        f"Optical useful after the diode pass: transparent glass {trans_glass:.4f} of 20; transparent diamond {trans_diamond:.4f} of 20, which can have lower absorption and a higher index, and is not free extra bandwidth. "
        f"An opaque inner core with no reflective treatment {opaque_uncoated:.4f} of 20, mostly absorbed. "
        f"An opaque inner core with an inner reflective wall {opaque_coated:.4f} of 20, which can bounce. See-through is not automatically better than a well-coated opaque wall; an uncoated opaque body usually hurts."
    )
    v_fill = (
        f"Inner fill, useful after the diode pass: no fill {no_fill:.4f} of 32; a clear gel {clear_gel:.4f} of 32; a water-like fill {water_like:.4f} of 32, which can absorb more in some bands; a too-lossy or bubbly fill {lossy_fill:.4f} of 32, which can hurt. "
        f"Recapture of leftover heat 0.20: no fill {recapture_no_fill:.4f}; with an inner fluid {recapture_fluid:.4f}, at most the leftover. Cooling is real help around a converter, not a raised rate core."
    )
    v_med = (
        f"As the converting medium itself, useful after the diode pass: a solid-state core {solid:.4f} of 32; a gel core {gel_core:.4f} of 32, typically slower and less stable; a liquid-crystal core {liquid_crystal:.4f} of 32; an unstable paste {paste_unstable:.4f} of 32. "
        f"Solid-state is how today's converters are commonly made. Gel, paste, or liquid cores are possible, with honest speed and stability tradeoffs."
    )
    v_e = (
        "Yes. Adding, removing, or moving charge carriers (electrons or holes) is the basis of photodiode and photoelectric conversion, of transistor switching, and of many other solid-state conversions. "
        "That is public physics. It does not, by itself, invent capacity or supply the missing per-converter conversion-rate core."
    )
    v_core = (
        "The nested glass/prism/diamond outer core plus inner best-shape core, with optional fluid or gel fill, does not, on paper, supply or move the per-converter conversion-rate core, including on ADC, SerDes, or DAC. "
        "Bouncing and diffraction can delay or spread a wave, which can help a too-fast arrival. An inner fill can help cooling and can change delay or loss. Turning the result into numbers still needs a detector and the compare/quantize neighborhood. "
        "If optical-resonator sampling works, this may be the strongest core-direction candidate so far, because it is a physical sampling and delay structure rather than only control or packaging around a converter. That is still a candidate direction, not a measured close. Residual stays on the issued leftover cards."
    )

    doc = {
        "title": ": nested glass/prism/diamond core with inner best-shape core and optional fluid or gel fill; electrons; solid-state vs gel",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": HONESTY,
        "sims": rnd(data),
        "verdicts": {
            "shapes": v_shape,
            "materials": v_mat,
            "fill": v_fill,
            "solid_vs_gel": v_med,
            "electrons": v_e,
            "core": v_core,
        },
        "mosaic_note": "the claim/belief about an earlier prism design and MOSAIC is recorded as a claim/belief only, not a verified fact, and is not a unique mechanism or a leftover close. For counsel to assess. No accusation is made.",
        "new_leftover_solving_card_issued": False,
    }
    OUT_JSON.write_text(json.dumps(doc, indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = []
    a = md.append
    a("#  — nested glass/prism/diamond core with an inner best-shape core and optional fluid or gel fill")
    a("")
    a("Illustration only. Not official ev. No headline moved. CARD1 and CARD2 stay open.")
    a("100% the project. review is not a co-inventor. Nothing filed.")
    a("Diodes in every combo, pass 0.98. Electronics cap 32, cable cap 20. Syldrun is control only.")
    a("The nested core does not, on paper, supply or move the conversion-rate core. No new leftover-solving card.")
    a("Public cousins: optical resonators, whispering-gallery-mode spheres, optical delay lines, multipass cells, microfluidic or immersion cooling.")
    a("")
    a("## Electrons")
    a(v_e)
    a("")
    a("## Solid-state or gel or paste")
    a(v_med)
    a("")
    a("## Nested-core verdicts")
    a("- Shapes: " + v_shape)
    a("- Materials: " + v_mat)
    a("- Inner fill and cooling: " + v_fill)
    a("- Core: " + v_core)
    a("")
    a("The earlier-X-account / MOSAIC statements are the claim/belief only, not a verified fact, and are not a sim. For counsel to assess. No accusation is made.")
    a("")
    a("Official headlines moved: no. All still need bench measurement. , , and  were not invented.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print("shapes", rnd(too_fast), rnd(sphere), rnd(egg), rnd(bad_shape))
    print("mats", rnd(trans_glass), rnd(trans_diamond), rnd(opaque_uncoated), rnd(opaque_coated))
    print("fill", rnd(no_fill), rnd(clear_gel), rnd(water_like), rnd(lossy_fill), rnd(recapture_no_fill), rnd(recapture_fluid))
    print("med", rnd(solid), rnd(gel_core), rnd(liquid_crystal), rnd(paste_unstable))


if __name__ == "__main__":
    main

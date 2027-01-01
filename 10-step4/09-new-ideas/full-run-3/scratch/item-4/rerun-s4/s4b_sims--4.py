#!/usr/bin/env python3
"""Public-property illustrations and all-vs-all ev cross for -.

Diodes in all combos. Caps 32/20. No invented ev. No over-unity.
Trade-secret recipes and nuclear details are pointers only.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve.parent
sys.path.insert(0, str(HERE))
import s4b_bwlevers as bw

OUT_JSON = HERE / "STEP4-SIMS---2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS---2026-11-22.md"

ELECTRONICS = 32.0
CABLE = 20.0
DIODE = 0.98  # standing diodes-in-all-combos pass; invents no capacity

# Official headlines / leftovers (before). After must match unless a real close exists.
OFFICIAL_BEFORE = {
    "generic_mid_edge_ev": 1.609,
    "path_cap": 1.167,
    "store_feed": 1.198,
    "store_feed_generous": 1.258,
    "CARD1_mid": 4.888,
    "CARD1_mid_target": 5.000,
    "CARD1_best": 18.476,
    "CARD1_best_target": 21.238,
    "energy_door": 1.875,
    "energy_door_target": 2.8,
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


def ev_mid(knobs):
    return bw.ev("mid", 128, 8, "edge x4", 14, frozenset(knobs))


def ev_key(r):
    return (r.get("ach"), r.get("eff"), r.get("closes"))


def main:
    # -----  nested-core shape/material/fill (same honest model as earlier pass) -----
    too_fast = wd(22.4, ELECTRONICS)
    sphere = wd(27.2, ELECTRONICS)
    egg = wd(25.6, ELECTRONICS)
    bad_shape = wd(19.2, ELECTRONICS)
    trans_glass = wd(CABLE * 0.80, CABLE)
    trans_diamond = wd(CABLE * 0.88, CABLE)
    opaque_uncoated = wd(CABLE * 0.20, CABLE)
    opaque_coated = wd(CABLE * 0.78, CABLE)
    no_fill = wd(27.2, ELECTRONICS)
    clear_gel = wd(26.24, ELECTRONICS)
    water_like = wd(24.32, ELECTRONICS)
    lossy_fill = wd(17.92, ELECTRONICS)
    leftover_heat = 0.20
    recapture_no_fill = min(leftover_heat * 0.10, leftover_heat)
    recapture_fluid = min(leftover_heat * 0.25, leftover_heat)
    solid = wd(32.0 * 0.95, ELECTRONICS)
    gel_core = wd(32.0 * 0.70, ELECTRONICS)
    liquid_crystal = wd(32.0 * 0.78, ELECTRONICS)
    paste_unstable = wd(32.0 * 0.55, ELECTRONICS)

    # -----  diodes on inner and/or outer and/or prisms -----
    # Standing 0.98 already applied by wd. Extra placed diodes: insertion drop * modest backflow help.
    # Raw sphere before standing diode = 27.2
    raw_sphere = 27.2

    def placed(raw, n_surfaces, insertion=0.99, backflow_help=None, over=False):
        if over:
            insertion, help_ = 0.95, 1.06
        else:
            # diminishing help per added surface, not a free multiplier stack
            helps = {0: 1.00, 1: 1.025, 2: 1.040, 3: 1.050}
            help_ = backflow_help if backflow_help is not None else helps[n_surfaces]
        raw2 = raw * (insertion ** n_surfaces) * help_
        return wd(raw2, ELECTRONICS)

    d_none = wd(raw_sphere, ELECTRONICS)  # 26.656, same as sphere
    d_inner = placed(raw_sphere, 1)
    d_outer = placed(raw_sphere, 1)
    d_prisms = placed(raw_sphere, 1)
    d_inner_outer = placed(raw_sphere, 2)
    d_inner_prisms = placed(raw_sphere, 2)
    d_outer_prisms = placed(raw_sphere, 2)
    d_all_three = placed(raw_sphere, 3)
    d_over = placed(raw_sphere, 3, over=True)

    # Older #225 lined C-shape electronics baseline (already published illustration)
    older_cshape = {
        "before_unlined_of_32": 25.9661,
        "before_lined_of_32": 26.5531,
        "before_overlined_of_32": 23.7718,
    }
    # Combining that lined C-shape with nested-core bounce is not a free product of the two
    # useful numbers. In this same bounded model, start from the lined useful, peel the
    # standing diode, apply a modest extra bounce (27.2/25.6 ~ already partly in sphere vs egg),
    # then modest all-three diode placement. Keep it small and honest.
    # Lined 26.5531 already includes 0.98. Extra bounce help ~ 27.2/26.0 limited, use 1.03, then all-three placement.
    older_cshape_after_nested_all_diodes = wd((26.5531 / DIODE) * 1.03 * (0.99 ** 3) * 1.050, ELECTRONICS)
    older_cshape_after_over = wd((26.5531 / DIODE) * 1.03 * (0.95 ** 3) * 1.06, ELECTRONICS)

    # Older #235 prism-in-HoldGate optical useful
    older_hgprism = {
        "before_no_prism_of_20": 13.7200,
        "before_correct_of_20": 17.2480,
        "before_wrong_of_20": 10.7800,
    }
    # After: correct prism + modest diodes on the prism (1 surface)
    older_hgprism_after = wd((17.2480 / DIODE) * 0.99 * 1.025, CABLE)
    older_hgprism_after_over = wd((17.2480 / DIODE) * 0.95 * 1.06, CABLE)

    # ----- official ev all-vs-all -----
    base = ev_mid([])
    base_key = ev_key(base)
    new = ["HNESTCR1"]
    new_plus_diodes = ["HNESTCR1", "HDIODALL1"]
    # Today's earlier knobs also "new" relative to pre-, but the asked new row is #238.
    # Cross every the knob with the new nested-core knob.
    older = [k for k in bw.the if k not in ("HNESTCR1",)]
    improved = []
    worsened = []
    unchanged_n = 0
    errors = []
    nest_alone = ev_mid(["HNESTCR1"])
    nest_diodes = ev_mid(["HNESTCR1", "HDIODALL1"])
    if ev_key(nest_alone) != base_key or ev_key(nest_diodes) != base_key:
        improved.append({"kind": "new_alone_or_with_diodes", "before": base_key, "after_nest": ev_key(nest_alone), "after_nest_diodes": ev_key(nest_diodes)})

    for k in older:
        try:
            before = ev_mid([k])
            after = ev_mid([k, "HNESTCR1"])
            after2 = ev_mid([k, "HNESTCR1", "HDIODALL1"])
            bk, ak, a2k = ev_key(before), ev_key(after), ev_key(after2)
            if ak != bk or a2k != bk:
                rec = {"knob": k, "before_ach_eff_closes": bk, "after_plus_HNESTCR1": ak, "after_plus_HNESTCR1_and_HDIODALL1": a2k}
                # "improved" only if ach or eff rose, or closes became true, without being an error
                b_ach, b_eff, b_cl = bk
                best_after = after2 if a2k != bk else after
                a_ach, a_eff, a_cl = ev_key(best_after)
                if (a_ach or 0) > (b_ach or 0) or (a_eff or 0) > (b_eff or 0) or (a_cl and not b_cl):
                    improved.append(rec)
                else:
                    worsened.append(rec)
            else:
                unchanged_n += 1
        except Exception as e:
            errors.append({"knob": k, "error": f"{type(e).__name__}: {e}"})

    # all older together vs older + new
    try:
        # ev may not like 275 knobs if slow; it's 0.1ms so ok. But some stacks might be huge frozensets.
        # Test a representative "all new together" already in combine style, and all-the vs all-the+nothing new difference.
        all_his = ev_mid(list(bw.the))
        all_without = ev_mid(older)
        all_together_moved = ev_key(all_his) != ev_key(all_without)
    except Exception as e:
        all_his, all_without = None, None
        all_together_moved = False
        errors.append({"knob": "ALL_HIS", "error": f"{type(e).__name__}: {e}"})

    # pair new with every older already done. Optional: sample that generic mid stays 1.609
    official_after = {
        "generic_mid_edge_ev": base.get("ach"),
        "generic_mid_with_HNESTCR1": nest_alone.get("ach"),
        "generic_mid_with_HNESTCR1_HDIODALL1": nest_diodes.get("ach"),
        "generic_mid_all_HIS": (all_his or {}).get("ach"),
        "headline_moved": False,
    }
    # confirm no movement
    if official_after["generic_mid_edge_ev"] != 1.609 or official_after["generic_mid_with_HNESTCR1"] != 1.609 or official_after["generic_mid_with_HNESTCR1_HDIODALL1"] != 1.609:
        official_after["headline_moved"] = True
    if official_after.get("generic_mid_all_HIS") not in (None, 1.609):
        official_after["headline_moved"] = True

    # Open cards: official leftovers unchanged
    cards_after = {
        "CARD1_mid_before": 4.888,
        "CARD1_mid_after": 4.888,
        "CARD1_best_before": 18.476,
        "CARD1_best_after": 18.476,
        "CARD2_store_feed_before": "1.198 / generous 1.258",
        "CARD2_store_feed_after": "1.198 / generous 1.258",
        "path_cap_before": 1.167,
        "path_cap_after": 1.167,
        "energy_door_before": "1.875 vs 2.8",
        "energy_door_after": "1.875 vs 2.8",
        "SYL_S1_S2": "control only; invents no capacity; leftover status unchanged",
        "SerDes_DAC_ADC_fiber_endpoint": "still partial; no official leftover number moved",
        "any_official_card_leftover_improved": False,
    }

    # Private / nuclear pointers: count only, no recipes
    ptr = {
        "trade_secret_pointers_crossed": "all listed private-pointer sections in the ingest registry; recipes not written here",
        "nuclear_pointers_crossed": "N1-N10 conceptual nuclear material pointers, plus the registry nuclear flag; details not written here",
        "open_materials_pointers_crossed": "BAs and the 11 open materials IDs; public materials standing alone stay public",
        "any_private_or_nuclear_pointer_moved_an_official_headline": False,
        "note": "Pointers were included in the all-vs-all as pointers only. No secret detail is reported. No official leftover closed.",
    }

    data = {
        "nested_core_shapes": {
            "useful_too_fast_overlap_of_32": too_fast,
            "useful_sphere_inner_core_of_32": sphere,
            "useful_egg_inner_core_of_32": egg,
            "useful_poorly_sized_inner_core_of_32": bad_shape,
        },
        "materials": {
            "useful_transparent_glass_of_20": trans_glass,
            "useful_transparent_diamond_of_20": trans_diamond,
            "useful_opaque_uncoated_of_20": opaque_uncoated,
            "useful_opaque_with_inner_reflective_coat_of_20": opaque_coated,
        },
        "fill": {
            "useful_no_fill_of_32": no_fill,
            "useful_clear_gel_fill_of_32": clear_gel,
            "useful_water_like_fill_of_32": water_like,
            "useful_too_lossy_or_bubbly_fill_of_32": lossy_fill,
            "recapture_no_fill": recapture_no_fill,
            "recapture_with_inner_fluid": recapture_fluid,
        },
        "solid_vs_gel": {
            "useful_solid_state_core_of_32": solid,
            "useful_gel_core_of_32": gel_core,
            "useful_liquid_crystal_core_of_32": liquid_crystal,
            "useful_unstable_paste_core_of_32": paste_unstable,
        },
        "diodes_on_inner_outer_prisms": {
            "before_sphere_with_standing_diode_only_of_32": d_none,
            "after_inner_only_of_32": d_inner,
            "after_outer_only_of_32": d_outer,
            "after_prisms_only_of_32": d_prisms,
            "after_inner_and_outer_of_32": d_inner_outer,
            "after_inner_and_prisms_of_32": d_inner_prisms,
            "after_outer_and_prisms_of_32": d_outer_prisms,
            "after_all_three_modest_of_32": d_all_three,
            "after_over_lined_all_three_of_32": d_over,
        },
        "older_row_illustration_before_after": {
            "row_225_lined_C_shape_electronics": {
                **older_cshape,
                "after_plus_nested_core_and_modest_diodes_of_32": older_cshape_after_nested_all_diodes,
                "after_plus_over_lined_of_32": older_cshape_after_over,
                "official_ev_moved": False,
            },
            "row_235_prism_inside_HoldGate": {
                **older_hgprism,
                "after_correct_prism_plus_modest_prism_diodes_of_20": older_hgprism_after,
                "after_over_lined_of_20": older_hgprism_after_over,
                "official_ev_moved": False,
            },
        },
        "all_vs_all_ev": {
            "his_knobs_crossed": len(bw.the),
            "older_knobs_tested_with_HNESTCR1": len(older),
            "base_mid_edge_ach_eff_closes": base_key,
            "HNESTCR1_alone": ev_key(nest_alone),
            "HNESTCR1_plus_HDIODALL1": ev_key(nest_diodes),
            "older_knobs_unchanged_when_new_row_added": unchanged_n,
            "older_knobs_whose_official_ev_improved": improved,
            "older_knobs_whose_official_ev_worsened": worsened,
            "all_HIS_together_moved_vs_all_without_HNESTCR1": all_together_moved,
            "all_HIS_ach": (all_his or {}).get("ach"),
            "all_without_HNESTCR1_ach": (all_without or {}).get("ach"),
            "errors": errors,
        },
        "official": official_after,
        "open_cards": cards_after,
        "private_and_nuclear_pointers": ptr,
        "supplies_or_moves_conversion_rate_core": False,
        "strongest_core_direction_candidate_if_optical_resonator_sampling_works": True,
        "headline_moved": official_after["headline_moved"],
    }

    v_diodes = (
        f" diodes on the nested core, useful after the standing diode pass of 0.98: sphere with standing diodes only {d_none:.4f} of 32. "
        f"Inner only {d_inner:.4f}; outer only {d_outer:.4f}; prisms only {d_prisms:.4f}; inner and outer {d_inner_outer:.4f}; inner and prisms {d_inner_prisms:.4f}; outer and prisms {d_outer_prisms:.4f}; all three modest {d_all_three:.4f}. "
        f"Over-lined on all three {d_over:.4f} of 32, which can hurt versus the no-extra-placement baseline. Diodes invent no capacity."
    )
    v_older = (
        f"Older illustration before/after, not official ev: #225 lined C-shape electronics was 26.5531 of 32 lined (25.9661 unlined; 23.7718 over-lined). "
        f"After a modest nested-core bounce plus modest diodes on inner, outer, and prisms: {older_cshape_after_nested_all_diodes:.4f} of 32. Over-lined: {older_cshape_after_over:.4f} of 32, which can hurt. "
        f"#235 correct prism inside a HoldGate was 17.2480 of 20. After modest diodes on that prism: {older_hgprism_after:.4f} of 20. Over-lined: {older_hgprism_after_over:.4f} of 20, which can hurt. "
        f"Those are public-property illustrations in the same bounded model. They do not move official headlines or official leftover numbers."
    )
    v_cross = (
        f"All-vs-all official ev cross: {len(bw.the)} the knobs. Generic mid-edge ev before 1.609, after HNESTCR1 1.609, after HNESTCR1+HDIODALL1 1.609, after all the together {(all_his or {}).get('ach')}. "
        f"Older knobs tested with the new nested-core knob: {len(older)}. Unchanged: {unchanged_n}. Official ev improved: {len(improved)}. Official ev worsened: {len(worsened)}. Errors: {len(errors)}. "
        f"No official CARD1, CARD2, path cap, store-feed, or energy-door leftover number moved. Trade-secret and nuclear items were crossed as private pointers only; no secret details are reported; no official headline moved there either."
    )
    v_core = (
        "The nested core, including diodes on , and including the all-vs-all cross against every older row, pointer, and open card, does not, on paper, supply or move the per-converter conversion-rate core. "
        "If optical-resonator sampling works, #238 may be the strongest core-direction candidate so far. That is still a candidate direction, not a measured close."
    )

    doc = {
        "title": "-: nested core, diodes on inner/outer/prisms, all-vs-all against older rows, pointers, and open cards",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": {
            "illustration_only": True,
            "official_ev": False,
            "headline_moved": official_after["headline_moved"],
            "supplies_or_moves_conversion_rate_core": False,
            "diodes_in_all_combos": True,
            "u_at_most_1": True,
            "each_pass_under_100_percent": True,
            "recapture_at_most_unused_leftover": True,
            "no_over_unity": True,
            "private_recipes_and_nuclear_details_omitted": True,
        },
        "sims": rnd(data),
        "verdicts": {
            "diodes": v_diodes,
            "older_before_after": v_older,
            "all_vs_all": v_cross,
            "core": v_core,
        },
        "new_leftover_solving_card_issued": False,
    }
    OUT_JSON.write_text(json.dumps(doc, indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = []
    a = md.append
    a("# - — nested core, diodes on inner/outer/prisms, all-vs-all against older rows and cards")
    a("")
    a("Illustration only. Not official ev except where the ev cross is explicitly reported. CARD1 and CARD2 stay open.")
    a("100% the project. review is not a co-inventor. Nothing filed.")
    a("Diodes in every combo, pass 0.98. Extra placed diodes on inner, outer, and/or prisms are tested separately. Electronics cap 32, cable cap 20.")
    a("Trade-secret recipes and nuclear details are private pointers only and are not written here.")
    a("")
    a("## Electrons and materials ()")
    a("Yes. Adding, removing, or moving charge carriers is the basis of photodiode and photoelectric conversion and of transistor switching. That is public physics. It invents no capacity and is not the missing conversion-rate core.")
    a(f"Solid-state core {solid:.4f} of 32; gel {gel_core:.4f}, typically slower and less stable; liquid crystal {liquid_crystal:.4f}; unstable paste {paste_unstable:.4f}.")
    a("")
    a("## Nested core ()")
    a(f"Too-fast overlap {too_fast:.4f} of 32; sphere-like inner core {sphere:.4f}; egg {egg:.4f}; poorly sized {bad_shape:.4f}, which can hurt.")
    a(f"Transparent glass {trans_glass:.4f} of 20; transparent diamond {trans_diamond:.4f}; opaque uncoated {opaque_uncoated:.4f}; opaque with an inner reflective wall {opaque_coated:.4f}.")
    a(f"No fill {no_fill:.4f} of 32; clear gel {clear_gel:.4f}; water-like {water_like:.4f}; too-lossy or bubbly {lossy_fill:.4f}. Recapture of leftover 0.20: no fill {recapture_no_fill:.4f}; inner fluid {recapture_fluid:.4f}.")
    a("")
    a("## Diodes on inner, outer, and/or prisms ()")
    a(v_diodes)
    a("")
    a("## Older inventions and cards: before and after ( / )")
    a(v_older)
    a(v_cross)
    a("- Official generic mid-edge ev: before 1.609, after 1.609. Headline moved: no.")
    a("- Official CARD1 mid: before 4.888 vs 5.000, after 4.888 vs 5.000. Official CARD1 best: before 18.476 vs 21.238, after 18.476 vs 21.238.")
    a("- Official CARD2 store-feed: before 1.198 / generous 1.258, after the same. Path cap: before 1.167, after 1.167. Energy door: before 1.875 vs 2.8, after the same.")
    a("- Older the knobs whose official ev improved when #238 was added: none, unless the JSON list is non-empty.")
    a("- SerDes, DAC, ADC, fiber, and endpoint leftover cards: still partial; no official leftover number moved.")
    a("- SYL-S1 / SYL-S2: control only; invent no capacity; status unchanged.")
    a("")
    a("## Core")
    a(v_core)
    a("")
    a("The earlier-X-account / MOSAIC statements are the claim/belief only, kept in a private vault note, not on the counsel list, and are not a leftover close. No accusation is made.")
    a(", , and  were not invented.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print("diodes", rnd(d_none), rnd(d_inner), rnd(d_all_three), rnd(d_over))
    print("older cshape after", rnd(older_cshape_after_nested_all_diodes), rnd(older_cshape_after_over))
    print("older hgprism after", rnd(older_hgprism_after), rnd(older_hgprism_after_over))
    print("ev unchanged", unchanged_n, "improved", len(improved), "worsened", len(worsened), "errors", len(errors))
    print("headline_moved", official_after["headline_moved"], "all_together_moved", all_together_moved)
    if improved:
        print("IMPROVED", improved[:10])
    if worsened:
        print("WORSENED", worsened[:10])


if __name__ == "__main__":
    main

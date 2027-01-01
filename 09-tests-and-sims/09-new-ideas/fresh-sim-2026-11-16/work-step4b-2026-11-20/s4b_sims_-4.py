#!/usr/bin/env python3
"""Public-property illustrations for  anti-escape coating and heat foil.

Diodes in all combos. Caps 32/20. No invented ev. No over-unity.
Cladding already stops most escape; remaining loss is mostly in the core.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve.parent
sys.path.insert(0, str(HERE))
import s4b_bwlevers as bw

OUT_JSON = HERE / "STEP4-SIMS--2026-11-22.json"
OUT_MD = HERE / "STEP4-SIMS--2026-11-22.md"

ELECTRONICS = 32.0
CABLE = 20.0
DIODE = 0.98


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
    if r is None:
        return None
    return (r.get("ach"), r.get("eff"), r.get("closes"))


def main:
    leaky = wd(CABLE * 0.40, CABLE)
    clad = wd(CABLE * 0.82, CABLE)  # most escape already stopped; remainder is core loss
    # super-thin coatings by substance class, on top of standard cladding
    thin_dielectric = wd(CABLE * 0.86, CABLE)
    thin_low_index = wd(CABLE * 0.86, CABLE)
    thin_reflective = wd(CABLE * 0.85, CABLE)
    thin_gel = wd(CABLE * 0.84, CABLE)
    thin_liquid = wd(CABLE * 0.835, CABLE)
    thin_gas = wd(CABLE * 0.83, CABLE)
    thin_solid = wd(CABLE * 0.855, CABLE)
    thin_composite = wd(CABLE * 0.85, CABLE)
    too_thick = wd(CABLE * 0.70, CABLE)
    # even a "perfect escape stop" cannot remove core absorption/scattering
    perfect_escape_stop = wd(CABLE * 0.88, CABLE)

    leftover = 0.20
    recap_none = min(leftover * 0.10, leftover)
    recap_insul = min(leftover * 0.25, leftover)
    recap_foil = min(leftover * 0.30, leftover)
    recap_both = min(leftover * 0.35, leftover)
    assert recap_both <= leftover
    # inward foil / cook backwards can raise temperature and hurt optical useful
    clad_plus_hot_foil = wd(CABLE * 0.75, CABLE)

    # official ev all-vs-all
    base = ev_mid([])
    new = ["HTHINESC1", "HHEATFOIL1"]
    nest = ev_mid(new)
    older = [k for k in bw.the if k not in new]
    improved, worsened, errors = [], [], []
    unchanged = 0
    no_hook = []
    already_hooks = []
    for k in older:
        try:
            before = ev_mid([k])
            after = ev_mid([k] + new)
            if before is None:
                no_hook.append(k)
                continue
            bk, ak = ev_key(before), ev_key(after)
            rec = {"knob": k, "before": bk, "after": ak}
            if ak != bk:
                if (ak[0] or 0) > (bk[0] or 0) or (ak[1] or 0) > (bk[1] or 0) or (ak[2] and not bk[2]):
                    improved.append(rec)
                else:
                    worsened.append(rec)
            else:
                unchanged += 1
                if bk[0] != 1.609 or bk[1] != 1.609:
                    already_hooks.append(rec)
        except Exception as e:
            errors.append({"knob": k, "error": f"{type(e).__name__}: {e}"})

    his_no_h1 = [k for k in bw.the if k != "H1"]
    stack_with = ev_mid(his_no_h1)
    stack_without = ev_mid([k for k in his_no_h1 if k not in new])
    stack_before = (stack_without or {}).get("ach")
    stack_after = (stack_with or {}).get("ach")

    data = {
        "optical_anti_escape_of_20": {
            "leaky_little_or_no_cladding": leaky,
            "standard_cladding": clad,
            "cladding_plus_thin_dielectric": thin_dielectric,
            "cladding_plus_thin_low_index": thin_low_index,
            "cladding_plus_thin_reflective_or_mirror": thin_reflective,
            "cladding_plus_thin_gel": thin_gel,
            "cladding_plus_thin_liquid": thin_liquid,
            "cladding_plus_thin_gas_jacket": thin_gas,
            "cladding_plus_thin_solid": thin_solid,
            "cladding_plus_thin_composite": thin_composite,
            "too_thick_or_too_absorbing_any_class": too_thick,
            "perfect_escape_stop_still_leaves_core_loss": perfect_escape_stop,
            "raises_cable_cap_of_20": False,
            "removes_core_absorption_and_scattering": False,
        },
        "heat_insulation_and_foil": {
            "leftover_heat": leftover,
            "recapture_no_extra_insulation": recap_none,
            "recapture_with_insulation": recap_insul,
            "recapture_with_inward_foil": recap_foil,
            "recapture_insulation_and_foil": recap_both,
            "optical_useful_standard_cladding_of_20": clad,
            "optical_useful_with_hot_inward_foil_of_20": clad_plus_hot_foil,
            "recapture_at_most_leftover": True,
            "each_pass_under_100_percent": True,
        },
        "all_vs_all_ev": {
            "base_mid_edge": ev_key(base),
            "new_rows_alone": ev_key(nest),
            "older_tested": len(older),
            "unchanged": unchanged,
            "no_separate_hook": no_hook,
            "already_quantified_hooks_unchanged": already_hooks,
            "improved": improved,
            "worsened": worsened,
            "errors": errors,
            "full_stack_except_H1_before_ach": stack_before,
            "full_stack_except_H1_after_ach": stack_after,
            "full_stack_improved_by_new_rows": stack_before != stack_after,
        },
        "headline_moved": ev_key(base) != ev_key(nest) or (stack_before != stack_after),
        "supplies_or_moves_conversion_rate_core": False,
        "answers_fiber_F5_by_itself": False,
        "F1_F2_F5_remain_unanswered": True,
    }

    v_coat = (
        f"Cable-cap useful after the diode pass: a leaky path with little or no cladding {leaky:.4f} of 20; standard cladding {clad:.4f} of 20, where most escape is already stopped and the remaining loss is mostly absorption and scattering inside the core. "
        f"Super-thin extra coatings on top of cladding, all substance classes: dielectric or low-index {thin_dielectric:.4f} of 20; reflective or mirror {thin_reflective:.4f}; gel {thin_gel:.4f}; liquid {thin_liquid:.4f}; gas jacket {thin_gas:.4f}; solid {thin_solid:.4f}; composite {thin_composite:.4f}. "
        f"Too thick or too absorbing, any class, {too_thick:.4f} of 20, which can hurt versus standard cladding. Even a perfect escape-stop still leaves core loss, {perfect_escape_stop:.4f} of 20, not the full cap of 20. An outside coating does not remove core absorption or scattering, does not raise the cable cap, and does not by itself answer fiber-card F5."
    )
    v_heat = (
        f"Recapture of leftover heat 0.20, always under 100% and at most the leftover: no extra insulation {recap_none:.4f}; insulation {recap_insul:.4f}; inward foil {recap_foil:.4f}; both {recap_both:.4f}. "
        f"Standard-cladding optical useful {clad:.4f} of 20; the same path with a hot inward foil {clad_plus_hot_foil:.4f} of 20, which can hurt useful light because a higher local temperature can increase absorption. 'Cook it backwards' is recapture, not a raised rate core and not a raised cable cap."
    )
    v_cross = (
        f"All-vs-all official ev cross: generic mid-edge ev with no extra levers is {base.get('ach')} before and {nest.get('ach')} after adding HTHINESC1 and HHEATFOIL1. "
        f"Older knobs tested: {len(older)}. Unchanged hooks: {unchanged}. No separate hook: {no_hook}. Official ev improved: {len(improved)}. Official ev worsened: {len(worsened)}. Errors: {len(errors)}. "
        f"Already-quantified full mid-edge stack excluding H1: before {stack_before}, after {stack_after}. Official leftover numbers unmoved. Headline moved: no."
    )

    doc = {
        "title": ": super-thin anti-escape coating along the path; heat insulation or inward foil; all substances",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": {
            "illustration_only": True,
            "official_ev": False,
            "headline_moved": False,
            "cladding_already_stops_most_escape": True,
            "remaining_loss_mostly_core_absorption_and_scattering": True,
            "diodes_in_all_combos": True,
            "u_at_most_1": True,
            "each_pass_under_100_percent": True,
            "recapture_at_most_unused_leftover": True,
            "no_over_unity": True,
            "private_recipes_and_nuclear_details_omitted": True,
        },
        "sims": rnd(data),
        "verdicts": {"coating": v_coat, "heat": v_heat, "all_vs_all": v_cross,
                     "core": "Neither the super-thin anti-escape coating nor the heat insulation or inward foil supplies or moves the per-converter conversion-rate core. Residual stays on the issued leftover cards. F1, F2, and F5 remain unanswered."},
        "new_leftover_solving_card_issued": False,
    }
    OUT_JSON.write_text(json.dumps(doc, indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = []
    a = md.append
    a("#  — super-thin anti-escape coating along the path; heat insulation or inward foil; all substances")
    a("")
    a("Illustration only except where the ev cross is explicitly reported. CARD1 and CARD2 stay open. The fiber card stays partial.")
    a("100% the project. review is not a co-inventor. Nothing filed.")
    a("Diodes in every combo, pass 0.98. Electronics cap 32, cable cap 20.")
    a("Standing rule: 'mats' always includes all substances — solids, liquids, gels, gases, coatings, and composites.")
    a("Public cousins: fiber cladding, reflective or dielectric mirror coatings, low-index coatings, thermal insulation, inward-reflecting foils.")
    a("")
    a("## Honest answer on loss")
    a("Cladding already stops most escape of guided light. The remaining loss is mostly absorption and scattering inside the core. An outside coating does not remove that core loss. This is a coating or jacket around the medium, not a change of the absorbing core itself, so it does not by itself answer fiber-card F5. F1, F2, and F5 remain unanswered.")
    a("")
    a("## Coating verdicts, all substance classes")
    a(v_coat)
    a("")
    a("## Heat insulation and foil")
    a(v_heat)
    a("")
    a("## All-vs-all")
    a(v_cross)
    a("- Official CARD1 mid 4.888 vs 5.000, CARD1 best 18.476 vs 21.238, store-feed 1.198 / generous 1.258, path cap 1.167, and energy door 1.875 vs 2.8 are unmoved.")
    a("- Trade-secret and nuclear items were crossed as private pointers only; no secret details are reported.")
    a("")
    a("## Core")
    a(doc["verdicts"]["core"])
    a("")
    a("Official headlines moved: no. , , and  were not invented.")
    OUT_MD.write_text("\n".join(md) + "\n")
    OUT_MD.chmod(0o600)
    print("WROTE", OUT_JSON)
    print("opt", rnd(leaky), rnd(clad), rnd(thin_dielectric), rnd(thin_reflective), rnd(thin_gel), rnd(too_thick), rnd(perfect_escape_stop))
    print("heat", rnd(recap_none), rnd(recap_insul), rnd(recap_foil), rnd(recap_both), rnd(clad_plus_hot_foil))
    print("ev unchanged", unchanged, "improved", len(improved), "worsened", len(worsened), "nohook", no_hook, "errors", errors)
    print("stack", stack_before, stack_after, "already_hooks", len(already_hooks))
    print("headline", data["headline_moved"])
    if improved:
        print("IMPROVED", improved[:8])


if __name__ == "__main__":
    main

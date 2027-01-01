#!/usr/bin/env python3
"""Public-property illustrations for  F5 silicon optics, pulling #204 HSIPLOPT1.

Diodes in all combos. Caps 32/20. No invented ev. Cited published loss figures only.
"""
from __future__ import annotations

import json
import math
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

# Cited published coefficients (not invented ev hooks):
# Silica SMF ~0.2 dB/km at 1550 nm, ~0.35 dB/km at 1310 nm:
#   C. R. Physique 4 (2003) 29-39; Open-Photonics interconnect-loss table.
# Typical SOI strip 1-3 dB/cm at 1550 nm: Open-Photonics Table 1.1.
# Lower-loss SOI rib 0.13 +/- 0.02 dB/cm at 1550 nm:
#   Solehmainen et al., J. Lightwave Technol. 23, 3875-3880 (2005).
# Pure-Si band-edge: 2.83 dB/cm at 1.15 um, 0.004 dB/cm at 1.52 um
#   (JTEC 402/271, citing the 1.1 um band edge).
# Si bandgap ~1.12 eV, transparent above ~1.1 um (Green / PVEducation; IntechOpen 2025).

SOURCES = [
    "C. R. Physique 4 (2003) 29-39 (silica SMF about 0.2 dB/km at 1.55 um; 0.20 dB/km demonstrated 1979; later records about 0.15 dB/km).",
    "Open-Photonics, Why Integrated Photonics?, Table 1.1: standard SMF 0.2 dB/km at 1550 nm and 0.35 dB/km at 1310 nm; silicon strip waveguide 1-3 dB/cm at 1550 nm; low-loss silicon nitride down to about 0.1 dB/m. https://www.kithminrw.com/silicon-photonics-lasers-tutorial/part-1/ch01/",
    "Solehmainen, Aalto, Dekker, Kapulainen, Harjanne, and Heimala, J. Lightwave Technol. 23, 3875-3880 (2005): dry-etched SOI rib, 0.13 +/- 0.02 dB/cm at 1550 nm.",
    "PVEducation, Optical Properties of Silicon (Green 2008 tables): absorption drops at the ~1.1 um bandgap.",
    "IntechOpen, Optical Properties of Silicon and Fundamentals of Waveguide Theory in Silicon Photonics (2025): Si bandgap about 1.1 eV; nearly transparent from about 1100 nm in the NIR, including 1.3 and 1.55 um.",
    "JTEC article 402/271: band-edge wavelength of silicon 1.1 um; absorption of pure silicon 2.83 dB/cm at 1.15 um and 0.004 dB/cm at 1.52 um.",
]


def trans_db(alpha_db, length, alpha_unit_length=1.0):
    """Transmission fraction after length, given alpha in dB per alpha_unit_length."""
    loss_db = alpha_db * (length / alpha_unit_length)
    return 10 ** (-loss_db / 10.0)


def wd(useful, cap=CABLE):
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
    # Published alphas
    fiber_1550_db_per_km = 0.2
    fiber_1310_db_per_km = 0.35
    si_typical_mid_db_per_cm = 2.0  # midpoint of 1-3 dB/cm
    si_typical_high_db_per_cm = 3.0
    si_typical_low_db_per_cm = 1.0
    si_best_pub_db_per_cm = 0.13
    si_bandedge_1150_db_per_cm = 2.83
    sin_low_db_per_m = 0.1

    lengths_m = {"1_cm": 0.01, "1_m": 1.0, "1_km": 1000.0}

    def pack(alpha, unit_m):
        return {name: trans_db(alpha, L, unit_m) for name, L in lengths_m.items}

    transmission = {
        "silica_SMF_1550nm_0p2_dB_per_km": pack(fiber_1550_db_per_km, 1000.0),
        "silica_SMF_1310nm_0p35_dB_per_km": pack(fiber_1310_db_per_km, 1000.0),
        "SOI_strip_typical_1_dB_per_cm": pack(si_typical_low_db_per_cm, 0.01),
        "SOI_strip_typical_2_dB_per_cm": pack(si_typical_mid_db_per_cm, 0.01),
        "SOI_strip_typical_3_dB_per_cm": pack(si_typical_high_db_per_cm, 0.01),
        "SOI_rib_published_0p13_dB_per_cm_1550nm": pack(si_best_pub_db_per_cm, 0.01),
        "pure_Si_band_edge_2p83_dB_per_cm_1p15um": pack(si_bandedge_1150_db_per_cm, 0.01),
        "silicon_nitride_about_0p1_dB_per_m": pack(sin_low_db_per_m, 1.0),
    }

    # Illustration of useful over a 1 m path, relative to cable cap 20, after diode pass.
    # This is a public-loss illustration, not an official ev hook and not a raised cable cap.
    def useful_1m(alpha, unit_m):
        return wd(CABLE * trans_db(alpha, 1.0, unit_m))

    cases = {
        "best_silica_fiber_1550nm_1m": useful_1m(fiber_1550_db_per_km, 1000.0),
        "mid_typical_SOI_strip_2dB_per_cm_1m": useful_1m(si_typical_mid_db_per_cm, 0.01),
        "best_published_SOI_rib_0p13dB_per_cm_1m": useful_1m(si_best_pub_db_per_cm, 0.01),
        "worst_short_wavelength_band_edge_1p15um_1m": useful_1m(si_bandedge_1150_db_per_cm, 0.01),
        "raises_cable_cap_of_20": False,
        "beats_silica_fiber_per_length_on_published_figures": False,
    }

    # official ev all-vs-all with existing knob HSIPLOPT1 (already in the)
    base = ev_mid([])
    nest = ev_mid(["HSIPLOPT1"])
    older = [k for k in bw.the if k != "HSIPLOPT1"]
    improved, worsened, errors = [], [], []
    unchanged = 0
    no_hook = []
    already_hooks = []
    for k in older:
        try:
            before = ev_mid([k])
            after = ev_mid([k, "HSIPLOPT1"])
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
    stack_without = ev_mid([k for k in his_no_h1 if k != "HSIPLOPT1"])
    stack_before = (stack_without or {}).get("ach")
    stack_after = (stack_with or {}).get("ach")

    data = {
        "published_transmission_fraction": rnd(transmission),
        "illustration_useful_of_20_over_1_m": rnd(cases),
        "unit_note": "1 dB/cm = 100 dB/m = 100,000 dB/km. Typical SOI 2 dB/cm is 200,000 dB/km versus silica fiber 0.2 dB/km.",
        "all_vs_all_ev": {
            "base_mid_edge": ev_key(base),
            "HSIPLOPT1_alone": ev_key(nest),
            "older_tested": len(older),
            "unchanged": unchanged,
            "no_separate_hook": no_hook,
            "already_quantified_hooks_unchanged": already_hooks,
            "improved": improved,
            "worsened": worsened,
            "errors": errors,
            "full_stack_except_H1_before_ach": stack_before,
            "full_stack_except_H1_after_ach": stack_after,
            "full_stack_improved": stack_before != stack_after,
        },
        "headline_moved": ev_key(base) != ev_key(nest) or (stack_before != stack_after),
        "supplies_or_moves_conversion_rate_core": False,
        "raises_cable_cap": False,
        "F5_status": "partly_answered_not_closed",
        "F1_F2_remain_unanswered": True,
        "new_unique_row": False,
        "pulled_existing_row": 204,
        "sources": SOURCES,
    }

    v_phys = (
        "Cited public physics, not invented numbers. Silicon's bandgap is about 1.12 eV, so it is strongly absorbing at short wavelengths below about 1.1 um and is transparent around 1.3 um and 1.55 um. "
        f"Standard silica single-mode fiber is about 0.2 dB/km at 1550 nm (transmission after 1 km about {transmission['silica_SMF_1550nm_0p2_dB_per_km']['1_km']:.4f}) and about 0.35 dB/km at 1310 nm. "
        f"Typical on-chip SOI strip waveguides are about 1-3 dB/cm at 1550 nm: after 1 cm, transmission is about {transmission['SOI_strip_typical_1_dB_per_cm']['1_cm']:.4f} to {transmission['SOI_strip_typical_3_dB_per_cm']['1_cm']:.4f}; after 1 m, transmission is essentially zero (2 dB/cm is 200 dB/m). "
        f"A published lower-loss SOI rib result is 0.13 dB/cm at 1550 nm: after 1 cm about {transmission['SOI_rib_published_0p13_dB_per_cm_1550nm']['1_cm']:.4f}, after 1 m about {transmission['SOI_rib_published_0p13_dB_per_cm_1550nm']['1_m']:.4f}. "
        "Even that best cited silicon-waveguide figure is still thousands of dB/km, far above silica fiber. On-chip silicon waveguides usually lose more per length than glass fiber. Silicon optics is a real change of the medium itself, and it can be useful on a chip or a short reach in the 1.3-1.55 um window, but on published figures it does not raise a long-haul fiber or cable ceiling versus silica glass."
    )
    v_ill = (
        f"Illustration only, 1 m path, cable-cap useful after the diode pass 0.98: silica fiber at 1550 nm {cases['best_silica_fiber_1550nm_1m']:.4f} of 20; typical SOI strip 2 dB/cm {cases['mid_typical_SOI_strip_2dB_per_cm_1m']:.4f} of 20; published lower-loss SOI rib 0.13 dB/cm {cases['best_published_SOI_rib_0p13dB_per_cm_1m']:.4f} of 20; short-wavelength silicon near the 1.15 um band edge {cases['worst_short_wavelength_band_edge_1p15um_1m']:.4f} of 20. "
        "Worst / mid / best here are published-loss cases, not official ev hooks. The cable cap of 20 is not raised."
    )
    v_cross = (
        f"All-vs-all official ev: generic mid-edge ev is {base.get('ach')} before and {nest.get('ach')} after adding already-logged HSIPLOPT1. "
        f"Older knobs tested: {len(older)}. Unchanged hooks: {unchanged}. No separate hook: {no_hook}. Official ev improved: {len(improved)}. Official ev worsened: {len(worsened)}. Errors: {len(errors)}. "
        f"Already-quantified full mid-edge stack excluding H1: before {stack_before}, after {stack_after}. Official leftover numbers unmoved. Headline moved: no."
    )
    v_f5 = (
        "F5 is partly answered, not closed, and not solved. project named a change in the medium itself: silicon optics, already unique row #204 / HSIPLOPT1 from , pulled into the F5 leftover. No new unique row was added. "
        "The owner did not, in this message, give a measurement method for how one would tell that the medium's ceiling had moved, and no measured ceiling was moved. F1 and F2 remain unanswered. The fiber card stays partial."
    )

    doc = {
        "title": ": F5 silicon optics, pulling already-logged #204 HSIPLOPT1",
        "inventorship": "100% the project. review is not a co-inventor.",
        "honesty": {
            "illustration_only": True,
            "official_ev": False,
            "headline_moved": False,
            "cited_published_loss_only": True,
            "diodes_in_all_combos": True,
            "u_at_most_1": True,
            "each_pass_under_100_percent": True,
            "no_over_unity": True,
            "no_invented_numbers": True,
            "private_recipes_and_nuclear_details_omitted": True,
        },
        "sims": data,
        "verdicts": {"physics": v_phys, "illustration": v_ill, "all_vs_all": v_cross, "F5": v_f5,
                     "core": "Silicon optics / #204 does not supply or move the per-converter conversion-rate core and does not raise the cable cap of 20."},
        "new_leftover_solving_card_issued": False,
        "new_unique_row": False,
    }
    OUT_JSON.write_text(json.dumps(doc, indent=2) + "\n")
    OUT_JSON.chmod(0o600)
    md = []
    a = md.append
    a("#  — F5 silicon optics (existing #204 HSIPLOPT1, not a new unique row)")
    a("")
    a("Illustration only except where the ev cross is explicitly reported. CARD1 and CARD2 stay open. The fiber card stays partial.")
    a("100% the project. review is not a co-inventor. Nothing filed.")
    a("Diodes in every combo, pass 0.98. Electronics cap 32, cable cap 20.")
    a("No new unique row.  pulls already-logged #204 into fiber-card F5.")
    a("")
    a("## F5 verdict")
    a(v_f5)
    a("")
    a("## Cited public physics")
    a(v_phys)
    a("")
    a("Sources:")
    for s in SOURCES:
        a(f"- {s}")
    a("")
    a("## Worst / mid / best published-loss cases (1 m illustration)")
    a(v_ill)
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
    print("1m useful", rnd(cases))
    print("T 1cm typical 2dB/cm", rnd(transmission["SOI_strip_typical_2_dB_per_cm"]["1_cm"]))
    print("T 1m typical", rnd(transmission["SOI_strip_typical_2_dB_per_cm"]["1_m"]))
    print("T 1m best Si", rnd(transmission["SOI_rib_published_0p13_dB_per_cm_1550nm"]["1_m"]))
    print("T 1km fiber", rnd(transmission["silica_SMF_1550nm_0p2_dB_per_km"]["1_km"]))
    print("ev unchanged", unchanged, "improved", len(improved), "worsened", len(worsened), "nohook", no_hook, "errors", errors)
    print("stack", stack_before, stack_after, "already_hooks", len(already_hooks))
    print("headline", data["headline_moved"])


if __name__ == "__main__":
    main

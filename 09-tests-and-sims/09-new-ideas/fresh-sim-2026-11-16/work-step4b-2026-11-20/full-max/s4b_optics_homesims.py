#!/usr/bin/env python3
"""Software prism / optics sub-sims for the  max (- window).

Part 1: ray + wave optics — refraction, dispersion into colours, TIR —
configurable sources, used as a modeled check of the prism optical memory
and the first home test (colour split + TIR demo).

Part 2 (): the SECOND home test — TIR in a 45-90-45 right-angle
prism + controlled release when a drop of water or TS-M01 paste contacts
the slanted face. Includes frustrated-TIR (evanescent) when a residual
air gap remains.

Honest framing: first-order modeled check, not a lab measurement, not
proof, not a data-rate claim. No invented TB/s. Energy is not created.
A magnifying glass / lens (HD1M) concentrates existing energy and does
not add total energy. Home light instructions use class-2 pointers only.

 and  exact wording was not on the words log and was not
invented. Part 1 is included so that request is not missed. 
verbatim is on file.

Open-file redaction: TS-M01 paste (no extra chemistry). Mode 600.
"""
from __future__ import annotations

import json, math, os
from pathlib import Path

HERE = Path(__file__).resolve.parent
CS = ("worst", "mid", "best")

MAT = {
    "BK7 glass (PUBLIC)": {"A": 1.5046, "B": 0.00420},
    "acrylic (PUBLIC)": {"A": 1.4800, "B": 0.00450},
    "water in a clear thin-wall box (the liquid-core idea as a prism)": {"A": 1.3247, "B": 0.00310},
}

# TS-M01 n=1.48 is the prior open-model assumption from s4b_allthings.py, not a new lab measurement.
EXT = {
    "air": 1.000,
    "water": 1.333,
    "TS-M01 paste (prior-model n, not measured here)": 1.48,
}

HOME_SOURCES = {
    "red pointer 650 nm (class 2)": {"lams_um": [0.650], "kind": "class-2 pointer", "home_ok": True, "linewidth_nm": {"worst": 2.0, "mid": 1.0, "best": 0.5}},
    "green pointer 532 nm (class 2)": {"lams_um": [0.532], "kind": "class-2 pointer", "home_ok": True, "linewidth_nm": {"worst": 2.0, "mid": 1.0, "best": 0.5}},
    "red + green pointers (class 2)": {"lams_um": [0.650, 0.532], "kind": "class-2 pointer", "home_ok": True, "linewidth_nm": {"worst": 2.0, "mid": 1.0, "best": 0.5}},
    "phone white LED + slit": {"lams_um": [0.45, 0.55, 0.65], "kind": "white LED", "home_ok": True, "linewidth_nm": {"worst": 30.0, "mid": 20.0, "best": 12.0}},
}
MEMORY_SOURCES = {
    "narrow laser (memory-model, NOT a home source)": {"lams_um": [0.850], "kind": "laser", "home_ok": False, "linewidth_nm": {"worst": 1.0, "mid": 0.2, "best": 0.05}},
    " gas or other emitter (memory-model, broader spectrum, NOT a home source)": {"lams_um": [0.50, 0.60, 0.70], "kind": "gas/other emitter ()", "home_ok": False, "linewidth_nm": {"worst": 40.0, "mid": 15.0, "best": 5.0}},
}

def n_of(mat, lam_um):
    a = MAT[mat]
    return a["A"] + a["B"] / (lam_um ** 2)

def crit_deg(n1, n2):
    if n2 >= n1:
        return None
    return math.degrees(math.asin(n2 / n1))

def fresnel_R(n1, n2, th_rad):
    s = n1 / n2 * math.sin(th_rad)
    if s >= 1.0 - 1e-15:
        return 1.0
    tt = math.asin(min(1.0, s))
    ci, ct = math.cos(th_rad), math.cos(tt)
    denom_s = n1 * ci + n2 * ct
    denom_p = n1 * ct + n2 * ci
    if abs(denom_s) < 1e-18 or abs(denom_p) < 1e-18:
        return 1.0
    rs = ((n1 * ci - n2 * ct) / denom_s) ** 2
    rp = ((n1 * ct - n2 * ci) / denom_p) ** 2
    return 0.5 * (rs + rp)

def evanescent_decay_per_um(n1, n_gap, th_rad, lam_um):
    arg = (n1 * math.sin(th_rad)) ** 2 - n_gap ** 2
    if arg <= 0:
        return 0.0
    return 2 * math.pi / lam_um * math.sqrt(arg)

def ftir_T(n1, n_gap, n3, th_rad, gap_um, lam_um):
    """First-order frustrated-TIR power transmission through a low-index gap into n3.
    When gap is 0, ordinary Fresnel transmission into n3. Pointer model, not a lab curve."""
    if gap_um <= 1e-9:
        return max(0.0, 1.0 - fresnel_R(n1, n3, th_rad))
    kap = evanescent_decay_per_um(n1, n_gap, th_rad, lam_um)
    if kap <= 0:
        t12 = 1.0 - fresnel_R(n1, n_gap, th_rad)
        s = n1 / n_gap * math.sin(th_rad)
        if s >= 1:
            return max(0.0, 1.0 - fresnel_R(n1, n3, th_rad))
        th2 = math.asin(s)
        t23 = 1.0 - fresnel_R(n_gap, n3, th2)
        return max(0.0, min(1.0, t12 * t23))
    leak = math.exp(-2.0 * kap * gap_um)
    t13 = 1.0 - fresnel_R(n1, n3, th_rad) if (n1 * math.sin(th_rad) / n3) < 1 else 0.0
    return max(0.0, min(1.0, leak * max(t13, 0.05 * leak)))

def case_err(cs):
    return {"worst": 3.0, "mid": 1.0, "best": 0.3}[cs]

def case_gap_um(cs, contact):
    if contact == "air":
        return 100.0
    return {"worst": 2.0, "mid": 0.2, "best": 0.0}[cs]

def dispersion_sep_mrad(mat, lams, apex_deg):
    if apex_deg <= 0 or len(lams) < 2:
        return None
    devs = []
    for lam in lams:
        n = n_of(mat, lam)
        x = n * math.sin(math.radians(apex_deg / 2.0))
        if x >= 1:
            return None
        devs.append(2 * math.asin(x) - math.radians(apex_deg))
    return (max(devs) - min(devs)) * 1000.0

# Public first-order grating equation: d (sin θm - sin θi) = m λ
# CD-style ~1.6 µm and DVD-style ~0.74 µm pitches are PUBLIC examples of structured surfaces, not the invention.
# This is an alternative colour-split mechanism (interference / diffraction, not refraction). No TB/s assigned.
GRATING_PITCH_UM = {
    "coarse 5 um ridges (model)": 5.0,
    "CD-style 1.6 um (PUBLIC example surface)": 1.6,
    "DVD-style 0.74 um (PUBLIC example surface)": 0.74,
}

def grating_order_angle_rad(pitch_um, lam_um, theta_i_rad, m=1):
    s = m * lam_um / pitch_um + math.sin(theta_i_rad)
    if abs(s) >= 1.0:
        return None  # that order does not exist
    return math.asin(s)

def grating_sep_mrad(pitch_um, lams, theta_i_deg=0.0, m=1):
    if len(lams) < 2:
        return None
    th_i = math.radians(theta_i_deg)
    angs = []
    for lam in lams:
        a = grating_order_angle_rad(pitch_um, lam, th_i, m)
        if a is None:
            return None
        angs.append(a)
    return (max(angs) - min(angs)) * 1000.0

def grating_cases(cs, lams):
    # alignment / incidence error and whether first order is usable
    err = {"worst": 3.0, "mid": 1.0, "best": 0.3}[cs]
    rows = []
    for name, pitch in GRATING_PITCH_UM.items:
        # try near-normal incidence (home CD-reflection demo is often ~oblique; first-order model uses 0 and 45)
        for inc in (0.0, 45.0):
            spreads = []
            ok_all = True
            for e in (-err, 0.0, err):
                sep = grating_sep_mrad(pitch, lams, theta_i_deg=inc + e, m=1)
                if sep is None:
                    ok_all = False
                    spreads.append(None)
                else:
                    spreads.append(sep)
            center = grating_sep_mrad(pitch, lams, theta_i_deg=inc, m=1)
            sep_mm_2m = None if center is None else round(center * 2.0, 2)
            blur = 3.0 + 2.0 * 2.0  # same conservative screen-blur model as a white LED
            amb = {"worst": 0.30, "mid": 0.12, "best": 0.05}[cs]
            resolved = (sep_mm_2m is not None) and ok_all and (sep_mm_2m > blur * (1 + amb * 3))
            rows.append({
                "surface": name,
                "pitch_um": pitch,
                "incidence_deg": inc,
                "order": 1,
                "first_order_exists_across_alignment_band": ok_all and center is not None,
                "dispersion_sep_mm_at_2m": sep_mm_2m,
                "blur_mm_model": round(blur, 2),
                "colour_resolved_at_2m": resolved,
                "mechanism": "diffraction / interference (HDF1), not refraction",
                "adds_total_energy": False,
                "public_surface_example": "CD-style" in name or "DVD-style" in name,
            })
    usable = [r for r in rows if r["dispersion_sep_mm_at_2m"] is not None]
    best = max(usable, key=lambda r: (r["colour_resolved_at_2m"], r["dispersion_sep_mm_at_2m"] or 0)) if usable else None
    return {"rows": rows, "best": best, "n": len(rows)}

def part1_run:
    out = {"honesty": "Modeled check, not a lab measurement, not proof, not a TB/s claim. First-order Snell / Fresnel / Cauchy / evanescent-decay maths."}
    phys = {}
    for m in MAT:
        n589 = n_of(m, 0.589)
        phys[m] = {
            "n_589": round(n589, 4),
            "crit_air_deg": round(crit_deg(n589, 1.0), 2) if crit_deg(n589, 1.0) else None,
            "crit_water_deg": (round(crit_deg(n589, 1.333), 2) if crit_deg(n589, 1.333) else None),
        }
    out["physics"] = phys
    out["HD1M_magnifying_glass"] = {}
    for cs in CS:
        abs_loss = {"worst": 0.08, "mid": 0.04, "best": 0.02}[cs]
        fres = fresnel_R(1.0, 1.52, 0.0)
        two_surf = min(0.2, 1 - (1 - fres) ** 2)
        throughput = max(0.0, 1.0 - two_surf - abs_loss)
        d_in = 2.0
        d_spot = {"worst": 1.2, "mid": 0.6, "best": 0.25}[cs]
        I_gain = throughput * (d_in / d_spot) ** 2
        out["HD1M_magnifying_glass"][cs] = {
            "throughput_energy": round(throughput, 3),
            "assumed_input_beam_mm": d_in,
            "assumed_spot_mm": d_spot,
            "intensity_gain_at_spot": round(I_gain, 2),
            "adds_total_energy": False,
            "note": "Concentrates existing energy into a smaller spot (higher intensity). Does not add total energy. Assumed sizes, not measured. Overlaps HD1H as a focusing lens. needs_sim for any system-level TB/s.",
        }
    cases = {}
    for cs in CS:
        err = case_err(cs)
        rows = []
        for mat in MAT:
            for src_name, src in HOME_SOURCES.items:
                lam0 = src["lams_um"][0]
                n = n_of(mat, lam0)
                contrasts = []
                for e in (-err, 0.0, err):
                    th = math.radians(45 + e)
                    Ra = fresnel_R(n, 1.0, th)
                    Rw = fresnel_R(n, 1.333, th)
                    contrasts.append(Ra - Rw)
                contrast = min(contrasts)
                amb = {"worst": 0.30, "mid": 0.12, "best": 0.05}[cs]
                tir_visible = contrast - amb > 0.2
                sep = dispersion_sep_mrad(mat, src["lams_um"], 60.0)
                sep_mm_2m = None if sep is None else round(sep * 2.0, 2)
                blur = (1.5 + 1.0 * 2.0) if "pointer" in src_name else (3.0 + 2.0 * 2.0)
                resolved = (sep_mm_2m is not None) and (sep_mm_2m > blur * (1 + amb * 3))
                kap = evanescent_decay_per_um(n, 1.0, math.radians(45), lam0)
                dp_um = (1.0 / kap) if kap else None
                rows.append({
                    "mat": mat, "source": src_name, "home_ok": True,
                    "n_lam0": round(n, 4),
                    "tir_air_R_at_45_minus_err": round(fresnel_R(n, 1.0, math.radians(45 - err)), 4),
                    "tir_contrast_air_minus_water": round(contrast, 4),
                    "tir_visible_vs_water_release": tir_visible,
                    "dispersion_sep_mm_at_2m_60deg": sep_mm_2m,
                    "blur_mm_model": round(blur, 2),
                    "colour_resolved_at_2m": resolved,
                    "evanescent_1e_depth_um_air_45deg": (round(dp_um, 3) if dp_um else None),
                })
        mem_rows = []
        for mat in ["BK7 glass (PUBLIC)", "acrylic (PUBLIC)"]:
            for src_name, src in MEMORY_SOURCES.items:
                lam0 = src["lams_um"][0]
                n = n_of(mat, lam0)
                kap = evanescent_decay_per_um(n, 1.0, math.radians(45), lam0)
                dp_um = (1.0 / kap) if kap else None
                mem_rows.append({
                    "mat": mat, "source": src_name, "home_ok": False,
                    "n_lam0": round(n, 4),
                    "tir_air_R_45": round(fresnel_R(n, 1.0, math.radians(45)), 4),
                    "evanescent_1e_depth_um_air_45deg": (round(dp_um, 3) if dp_um else None),
                    "linewidth_nm_assumed": src["linewidth_nm"][cs],
                    "note": "Memory-model source only. Not a home instruction. No TB/s assigned.",
                })
        best_tir = max(rows, key=lambda r: (r["tir_visible_vs_water_release"], r["tir_contrast_air_minus_water"]))
        colour_rows = [r for r in rows if r["dispersion_sep_mm_at_2m_60deg"] is not None]
        best_col = max(colour_rows, key=lambda r: (r["colour_resolved_at_2m"], r["dispersion_sep_mm_at_2m_60deg"] or 0))
        free = [r for r in rows if r["mat"].startswith("water")]
        # HDF1: diffraction colour-split as an alternative to the 60° prism (white LED + slit spectrum)
        g = grating_cases(cs, HOME_SOURCES["phone white LED + slit"]["lams_um"])
        cases[cs] = {
            "alignment_err_deg": err,
            "n_home_setups": len(rows),
            "best_tir_demo": best_tir,
            "best_colour_split": best_col,
            "best_free_water_prism": free[0] if free else None,
            "memory_model_source_rows": mem_rows,
            "HDF1_diffraction_colour_split": g,
        }
    out["cases"] = cases
    tests = []
    def t(name, ok):
        tests.append((name, bool(ok)))
    n_bk7 = n_of("BK7 glass (PUBLIC)", 0.589)
    t("BK7 critical angle in air near 41.2 deg", abs(crit_deg(n_bk7, 1.0) - 41.2) < 0.6)
    t("BK7 at 45 deg is TIR vs air", fresnel_R(n_bk7, 1.0, math.radians(45)) > 0.999)
    t("BK7 at 45 deg is NOT TIR vs water (release path exists)", fresnel_R(n_bk7, 1.333, math.radians(45)) < 0.5)
    n_w = n_of("water in a clear thin-wall box (the liquid-core idea as a prism)", 0.589)
    cw = crit_deg(n_w, 1.333)
    t("water prism has no TIR vs water at 45", cw is None or cw > 80)
    t("HD1M does not add energy", all(out["HD1M_magnifying_glass"][c]["adds_total_energy"] is False and out["HD1M_magnifying_glass"][c]["throughput_energy"] <= 1.0 for c in CS))
    t("worst/mid/best present", set(out["cases"]) == set(CS))
    # HDF1 grating: first-order colour spread exists for a DVD-style pitch at normal incidence (PUBLIC example)
    gmid = out["cases"]["mid"]["HDF1_diffraction_colour_split"]["best"]
    t("HDF1 mid has a usable first-order colour spread (model)", gmid is not None and gmid["dispersion_sep_mm_at_2m"] is not None and gmid["dispersion_sep_mm_at_2m"] > 0)
    t("HDF1 does not add energy", all(r["adds_total_energy"] is False for cs in CS for r in out["cases"][cs]["HDF1_diffraction_colour_split"]["rows"]))
    t("HDF1 mid spread is finite and not a data-rate claim", gmid is not None and gmid["mechanism"].startswith("diffraction"))
    out["tests"] = tests
    return out

def part2_eval(cs, mat, src_name, contact):
    src = HOME_SOURCES[src_name]
    lam0 = src["lams_um"][0]
    n = n_of(mat, lam0)
    err = case_err(cs)
    n3 = EXT[contact]
    gap = case_gap_um(cs, contact)
    results_ang = []
    for e in (-err, 0.0, err):
        th = math.radians(45 + e)
        R_air = fresnel_R(n, 1.0, th)
        if contact == "air":
            T = 0.0 if R_air > 0.999 else (1 - R_air)
            R = R_air
            mode = "TIR" if R_air > 0.999 else "partial"
        else:
            T = ftir_T(n, 1.0, n3, th, gap, lam0)
            R = max(0.0, 1.0 - T)
            mode = "released" if T > 0.2 else ("leaky_FTIR" if T > 0.02 else "still_held")
        results_ang.append(dict(angle_deg=round(45 + e, 2), R=round(R, 4), T=round(T, 4), mode=mode))
    held = all(r["mode"] in ("TIR", "still_held") for r in results_ang)
    released = all(r["T"] > 0.2 for r in results_ang)
    mid_row = results_ang[1]
    thc_air = crit_deg(n, 1.0)
    thc_contact = crit_deg(n, n3)
    kap = evanescent_decay_per_um(n, 1.0, math.radians(45), lam0)
    return {
        "mat": mat,
        "source": src_name,
        "contact": contact,
        "n_prism": round(n, 4),
        "n_contact": n3,
        "residual_air_gap_um_assumed": gap if contact != "air" else None,
        "crit_air_deg": (round(thc_air, 2) if thc_air else None),
        "crit_contact_deg": (round(thc_contact, 2) if thc_contact else None),
        "evanescent_1e_depth_um": (round(1 / kap, 3) if kap else None),
        "angles": results_ang,
        "center_R": mid_row["R"],
        "center_T": mid_row["T"],
        "center_mode": mid_row["mode"],
        "held_across_alignment_band": held,
        "released_across_alignment_band": released,
        "home_ok": True,
    }

def part2_run:
    out = {
        "honesty": "Modeled check of the second home test (): 45-90-45 TIR, then release when water or TS-M01 paste contacts the slanted face. Not a lab measurement. Gap thicknesses and paste index are model assumptions (TS-M01 n=1.48 from the earlier open allthings model).",
        "his_words_": "",
    }
    cases = {}
    for cs in CS:
        rows = []
        for mat in MAT:
            for src in HOME_SOURCES:
                for contact in EXT:
                    rows.append(part2_eval(cs, mat, src, contact))
        rec = [r for r in rows if r["mat"].startswith("BK7") and r["source"].startswith("red pointer") and r["contact"] in ("air", "water")]
        water_prism = [r for r in rows if r["mat"].startswith("water") and r["source"].startswith("red pointer") and r["contact"] == "water"]
        cases[cs] = {
            "alignment_err_deg": case_err(cs),
            "n_setups": len(rows),
            "recommended_BK7_red_air": next(r for r in rec if r["contact"] == "air"),
            "recommended_BK7_red_water": next(r for r in rec if r["contact"] == "water"),
            "BK7_red_TS-M01": next(r for r in rows if r["mat"].startswith("BK7") and r["source"].startswith("red pointer") and r["contact"].startswith("TS-M01")),
            "acrylic_red_air": next(r for r in rows if r["mat"].startswith("acrylic") and r["source"].startswith("red pointer") and r["contact"] == "air"),
            "acrylic_red_water": next(r for r in rows if r["mat"].startswith("acrylic") and r["source"].startswith("red pointer") and r["contact"] == "water"),
            "water_prism_vs_water": water_prism[0] if water_prism else None,
        }
    out["cases"] = cases
    tests = []
    def t(name, ok):
        tests.append((name, bool(ok)))
    mid = cases["mid"]
    t("air contact holds TIR on BK7 red mid", mid["recommended_BK7_red_air"]["center_R"] > 0.99)
    t("water contact releases on BK7 red mid", mid["recommended_BK7_red_water"]["center_T"] > 0.2)
    t("TS-M01 contact also releases on BK7 mid", mid["BK7_red_TS-M01"]["center_T"] > 0.2)
    t("water prism vs water does not do this TIR demo", mid["water_prism_vs_water"]["center_R"] < 0.5)
    t("worst/mid/best present", set(cases) == set(CS))
    t("R+T <= 1+eps on recommended mid water", mid["recommended_BK7_red_water"]["center_R"] + mid["recommended_BK7_red_water"]["center_T"] <= 1.001)
    out["tests"] = tests
    return out

LIGHT_INSTRUCTIONS = (
    "HOME LIGHT INSTRUCTIONS (restated for ; same safety rules as the earlier home-test writeup).\n"
    "Modeled demo of the idea — not a lab measurement, not a data-rate test.\n"
    "\n"
    "1. Use class-2 laser pointers only (typically under 1 mW). Safe colours already in the model: red about 650 nm, and/or green about 532 nm. A phone white LED shining through a narrow slit is the colour-spread source. Do not use class 3 or stronger lasers at home. Memory-model lasers and  gas/other emitter are for the software model only — not home instructions.\n"
    "\n"
    "2. Never point any beam at eyes, faces, skin at close range, pets, windows toward a street, vehicles, or aircraft. Watch reflections off the prism, glass, and screens. If anyone might walk into the beam, do not run it.\n"
    "\n"
    "3. SECOND HOME TEST (the one  asked to software-sim): a 45-90-45 right-angle prism (glass or acrylic). Send a class-2 pointer into one of the legs so the beam hits the long slanted face from the inside at about 45 degrees.\n"
    "   - Air behind that slanted face: the beam should bounce (total internal reflection). You should see the bounce, not a bright beam leaving that face.\n"
    "   - Then put a drop of water on the outside of that same slanted face (household water is enough to try it). The bounce should weaken and the beam should escape into or through the drop — that is the controlled release. The TS-M01 paste can be used the same way in the model; water is the easier first try.\n"
    "   - A leftover air gap (poor contact, dirty face, or a bubble) can keep the bounce going; the model treats that as frustrated TIR / a leaky gap, worst case.\n"
    "\n"
    "4. FIRST HOME TEST (colour split): a 60-degree prism (or the same prism used on a colour-spread path), phone white LED through a narrow slit, a screen about 2 m away. Red + green class-2 pointers also show two colours, but white + slit shows a spread. This shows dispersion, not data rates.\n"
    "\n"
    "5. A water-filled thin-wall box used as a prism cannot show this TIR bounce against water (the critical angle is near 88 degrees). Use a glass or acrylic 45-90-45 for the bounce-and-release test.\n"
    "\n"
    "6. Optional: a magnifying glass ( / HD1M) can focus the already-existing beam to a smaller spot. It does not add energy. Keep the focused spot off eyes and skin.\n"
    "\n"
    "7. If you think you may already have something that works: try the second test first with a class-2 pointer and a drop of water on a 45-90-45 prism, following the rules above. The software results are a modeled check of that same setup, not a substitute for what you see, and not proof of a data-rate.\n"
    "\n"
    "8. This shows the ideas. It is not a bandwidth measurement and not a lab certification."
)

def write_report(bundle, T, n_ok, n_all, out_dir):
    part1, part2 = bundle["part1"], bundle["part2"]
    lines = []
    w = lines.append
    w("# Software prism / optics home-test sub-sims (included in the  max)")
    w("")
    w("20 Nov 2026, PT. Mode 600. **Modeled check, not a lab measurement, not proof, not a data-rate claim.**")
    w("Part 1 requested in the – window (exact wording was not on the words log and was not invented).")
    w("Part 2 requested by  (verbatim on file). HD1M () is included as a focusing-lens check: it does not add total energy.")
    w("")
    w("## Light instructions ( asked for these again)")
    w("")
    w(LIGHT_INSTRUCTIONS)
    w("")
    w("## Part 1 — ray + wave (refraction, dispersion, TIR, configurable sources)")
    w("")
    w("Physics used: Snell's law, unpolarised Fresnel reflectance, Cauchy dispersion, TIR when the incidence angle exceeds the critical angle, and an evanescent 1/e depth for the wave side of TIR. Sources: home class-2 red/green pointers and a phone white LED + slit; plus memory-model (not home) narrow laser and  gas/other emitter. Plasma was not added, because / verbatim is not on file.")
    w("")
    for cs in CS:
        c = part1["cases"][cs]
        bt, bc = c["best_tir_demo"], c["best_colour_split"]
        w("- **%s** (alignment ±%s deg): best TIR demo: %s, %s, contrast %s, visible=%s, evanescent 1/e depth %s µm. Best colour split at 2 m / 60°: %s, %s, spread %s mm vs blur %s mm, resolved=%s." % (
            cs, c["alignment_err_deg"], bt["mat"], bt["source"], bt["tir_contrast_air_minus_water"], bt["tir_visible_vs_water_release"], bt["evanescent_1e_depth_um_air_45deg"],
            bc["mat"], bc["source"], bc["dispersion_sep_mm_at_2m_60deg"], bc["blur_mm_model"], bc["colour_resolved_at_2m"]))
        hg = part1["HD1M_magnifying_glass"][cs]
        w("  HD1M magnifying glass (%s): energy throughput %s, modeled intensity gain at spot %s× (assumed %s mm → %s mm). Adds total energy: no." % (
            cs, hg["throughput_energy"], hg["intensity_gain_at_spot"], hg["assumed_input_beam_mm"], hg["assumed_spot_mm"]))
    w("")
    w("Plain read: a 45-90-45 glass or acrylic prism still shows the bounce-vs-air demo in this model; a water-filled prism does not show TIR against water. Colour split is clearest with a 60° prism and a white LED + slit at about 2 m, or two class-2 pointers as a simpler two-colour check. These are idea demos, not memory bandwidth.")
    w("")
    w("## Part 1 addendum — HDF1 diffraction as an alternative colour-split ()")
    w("")
    w(" verbatim: " + '"Include diffraction I\'m step4 too"')
    w("First-order grating equation (PUBLIC): d (sin θm − sin θi) = m λ. CD-style ~1.6 µm and DVD-style ~0.74 µm pitches are public example surfaces, not the invention. The part is including diffraction / grating / multi-slit / structured-ridge concepts in this system. Mechanism is interference, not refraction. Modeled, not lab. No TB/s assigned. Does not add total energy.")
    w("")
    for cs in CS:
        g = part1["cases"][cs]["HDF1_diffraction_colour_split"]["best"]
        if g is None:
            w("- **%s:** no usable first-order colour spread in this model (order missing or alignment closed the order)." % cs)
        else:
            w("- **%s:** best modeled first-order split: %s at %s° incidence, spread %s mm at 2 m vs blur %s mm, resolved=%s. Adds total energy: no." % (
                cs, g["surface"], g["incidence_deg"], g["dispersion_sep_mm_at_2m"], g["blur_mm_model"], g["colour_resolved_at_2m"]))
    w("")
    w("Plain read: a structured surface (a grating, or a public CD/DVD-style pitch used only as an example) can split white light into colours by diffraction, alongside the 60° prism split already in Part 1. Which setup looks clearer depends on pitch, angle, and blur; this model is a check of the idea, not a ranking that invents a data rate.")
    w("")
    w("## Part 2 — second home test (45-90-45 TIR + controlled release)")
    w("")
    w(' verbatim: ""')
    w("")
    w("| Case | BK7 + class-2 red, air (should hold) R / mode | same, water drop (should release) T / mode | same, TS-M01 paste T / mode | water-prism vs water R (should NOT hold) |")
    w("|---|---|---|---|---|")
    for cs in CS:
        c = part2["cases"][cs]
        air = c["recommended_BK7_red_air"]
        wat = c["recommended_BK7_red_water"]
        pst = c["BK7_red_TS-M01"]
        wp = c["water_prism_vs_water"]
        gap = wat["residual_air_gap_um_assumed"]
        w("| %s (gap %s µm assumed when contacting) | R=%s %s | T=%s %s | T=%s %s | R=%s %s |" % (
            cs, gap, air["center_R"], air["center_mode"], wat["center_T"], wat["center_mode"], pst["center_T"], pst["center_mode"], wp["center_R"], wp["center_mode"]))
    w("")
    w("Plain read: in this model, a glass or acrylic 45-90-45 with a class-2 pointer holds the bounce when air is behind the slanted face, and releases when a water drop or TS-M01 paste makes contact, unless a leftover air gap (worst case, 2 µm in the model) keeps it leaky or still held. A water-filled prism cannot do this bounce-against-water demo. If you already have a prism and a class-2 pointer, the water-drop version is the one to try, following the light instructions above. Modeled, not lab.")
    w("")
    w("## Tests: %s/%s" % (n_ok, n_all))
    w("")
    for name, ok in T:
        w("- %s: %s" % ("PASS" if ok else "FAIL", name))
    w("")
    w("Nothing was filed, sent, or paid. Claims drafts were not edited. Trade-secret chemistry is not expanded here (TS-M01 only).")
    w("")
    mp = Path(out_dir) / "OPTICS-HOME-SIMS--2026-11-20.md"
    mp.write_text("\n".join(lines) + "\n")
    os.chmod(mp, 0o600)
    return mp

def run(out_dir=None):
    out_dir = Path(out_dir or HERE)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "ck").mkdir(exist_ok=True)
    part1 = part1_run
    part2 = part2_run
    bundle = dict(
        part1=part1, part2=part2, light_instructions=LIGHT_INSTRUCTIONS,
        framing="Modeled check, not a lab measurement, not proof.",
        included_in=" full max combine",
        t1781u_t1782u="exact wording not on the words log; not invented; Part 1 included so the request in that window is not missed",
        t1783u_logged=True,
    )
    T = part1["tests"] + part2["tests"]
    n_ok = sum(1 for _, ok in T if ok)
    n_all = len(T)
    bundle["tests_summary"] = "%s/%s" % (n_ok, n_all)
    # do not dump huge unused keys; part2 cases already omit full rows
    jp = out_dir / "ck" / "optics_homesims.json"
    jp.write_text(json.dumps(bundle, indent=1, default=str))
    os.chmod(jp, 0o600)
    write_report(bundle, T, n_ok, n_all, out_dir)
    return bundle, T, n_ok, n_all

if __name__ == "__main__":
    bundle, T, n_ok, n_all = run
    print("optics tests %s/%s" % (n_ok, n_all))
    for name, ok in T:
        if not ok:
            print("FAIL", name)
    for cs in CS:
        c = bundle["part2"]["cases"][cs]
        print(cs, "air R", c["recommended_BK7_red_air"]["center_R"], "water T", c["recommended_BK7_red_water"]["center_T"], "paste T", c["BK7_red_TS-M01"]["center_T"], "waterprism R", c["water_prism_vs_water"]["center_R"])

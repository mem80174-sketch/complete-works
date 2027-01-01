#!/usr/bin/env python3
""": function-placed materials, sectioned cookie, clear vs conductive solids, distance bands.
Honest first-order PUBLIC physics illustrations, not the measurements.
 does NOT close the three leftover cards/headlines.
No invented ev. Recapture <= unused. No over-unity. Headlines unchanged.
100% the project. review is not a co-inventor. Nothing filed."""
from __future__ import annotations
import json, math
from pathlib import Path
from datetime import datetime, timezone, timedelta

HERE = Path(__file__).resolve.parent
PT = timezone(timedelta(hours=-8))
ADOPTED = {"energy_door": "1.875 vs 2.8", "path_cap": 1.167, "store_feed": "1.198 / generous 1.258"}

BASE_HOPS = 4

def eta(L_frac, hops, l0, hop_loss):
    e = (1 - l0 * L_frac) * (1 - hop_loss) ** hops
    if not 0 <= e <= 1:
        raise ValueError("eta must be in [0,1], got %s" % e)
    return e

def ohmic(I, R):
    """PUBLIC: P = I^2 R. Superconductors at DC can take R toward 0 below Tc; cryo power still counts."""
    if I < 0 or R < 0:
        raise ValueError("I and R must be >= 0")
    return I * I * R

def recapture(unused, eta_rec):
    if unused < 0 or not 0 <= eta_rec <= 1:
        raise ValueError("unused >= 0, eta_rec in [0,1]")
    rec = unused * eta_rec
    assert rec <= unused + 1e-15
    return rec

def selftest:
    # sectioning adds hops vs a tighter one-unit cookie → eta falls, always under 100%
    e_mono = eta(0.25, 2, 0.15, 0.02)
    e_sect = eta(0.40, 3, 0.15, 0.02)
    e_base = eta(1.00, 4, 0.15, 0.02)
    assert e_base < e_sect < e_mono <= 1
    # flux: same power, mono area A, sectioned 4x area (looser pack) → lower flux
    P = 2000
    A_mono = 4.0
    A_sect = 16.0
    assert (P / A_sect) < (P / A_mono)
    # SC intake: cutting R cuts I^2R, cannot go negative, cryo not free
    assert ohmic(10, 0.01) == 1.0
    assert ohmic(10, 0.0) == 0.0
    assert recapture(10, 0.2) == 2.0
    try:
        recapture(10, 1.1)
        raise AssertionError
    except ValueError:
        pass
    return True

def main:
    ok = selftest
    l0, hop = 0.15, 0.02
    cases = {
        "distributed_baseline": {"L": 1.00, "hops": 4},
        "one_unit_cookie_mid": {"L": 0.25, "hops": 2},
        "sectioned_cookie_mid": {"L": 0.40, "hops": 3},  # keep together what you can, but interfaces return
    }
    out_cases = {}
    P = 2000.0
    A0 = 64.0  # baseline area illustration
    for name, c in cases.items:
        e = eta(c["L"], c["hops"], l0, hop)
        # area scales ~ L^2 for a collapsed package; sectioned is looser than mono at same L
        area = A0 * (c["L"] ** 2) * (2.0 if name.startswith("sectioned") else 1.0)
        flux = P / area
        unused = P * (1 - e)
        rec = recapture(unused, {"distributed_baseline": 0.05, "one_unit_cookie_mid": 0.15, "sectioned_cookie_mid": 0.12}[name])
        y_mono_or_base = math.exp(-0.10 * area)  # PUBLIC Poisson illustration, not the yield
        out_cases[name] = {
            "L_frac": c["L"], "hops": c["hops"], "eta": round(e, 4),
            "area_cm2_illustration": round(area, 2), "flux_W_cm2": round(flux, 2),
            "unused_W": round(unused, 1), "recaptured_W": round(rec, 1),
            "recapture_le_unused": rec <= unused + 1e-12,
            "yield_poisson_illustration": round(y_mono_or_base, 4),
            "PUBLIC": True,
        }
    # ohmic intake illustration (PUBLIC): 10 A feed, 10 mOhm vs "SC-class" 0 (DC), 5 W cryo tax
    intake = {
        "PUBLIC": True,
        "I_A": 10.0,
        "R_normal_ohm": 0.01,
        "P_ohmic_normal_W": ohmic(10, 0.01),
        "P_ohmic_SC_DC_ideal_W": ohmic(10, 0.0),
        "cryo_tax_illustration_W": 5.0,
        "note": "Ideal DC superconductor resistance can go to zero below Tc, but refrigeration, AC loss, joints, and quench protection still cost power. Net help is avoided ohmic minus those costs, always under the avoided return. Semis at speed/heat points can switch and control; they still dissipate and do not invent cooling.",
    }
    headlines = {k: {"value": v, "moved": False, "closed": False, "status": "needs_measurement"} for k, v in ADOPTED.items}
    q_and_a = {
        "question": "?",
        "answer": "NO. The  additions (telecom/photodiode levers, UV/radio/IR long-range mix, and new-device patentable-candidates) are real directions. They do not close or move the three leftovers: energy door 1.875 vs 2.8, leftover path cap 1.167, and store-feed 1.198 / generous 1.258. Those still need a real measured close.",
    }
    written = datetime.now(PT).strftime("%A, %b %-d, %Y, %-I:%M %p PT, America/Los_Angeles")
    verdict = (
        "HMATPLC1 (semi at any speed/low-heat point, superconductors on the intakes, lasers and angles for the rest) "
        "is a real placement direction and ties to the already-logged door allocation (outside=SC, inside=semi/silver/combo) "
        "plus HPATHDRV1/HANGLE1. It does not manufacture watts. HSECTION1 (if the one-unit cookie is not best, section it, "
        "keeping whatever can stay together) is a chiplet/modular variant of HCOOKIE1: mid illustration eta is better than "
        "a long distributed baseline and worse than a tighter one-unit cookie, while heat flux and the yield/service story "
        "ease versus the one-unit pack because hops and area come back. HSOLIDWG1 solids for short runs: the right terms "
        "are an optical waveguide (clear / transparent, so light can pass through) or an electrical conductor (not clear, "
        "conducts charge). Those are different roles. HSPECMIX1 radio/UV/IR for parts that need more distance remains a "
        "propagation assignment, not new energy. Recapture stays <= the unused return. None of this moves or closes "
        "1.875 vs 2.8, 1.167, or 1.198 / 1.258. needs_measurement. No invented ev. No over-unity. Headlines unchanged."
    )
    out = {
        "written": written, "source": "", "not_a_filing": True,
        "inventorship": "100% the project. review is not a co-inventor.",
        "three_cards_question": q_and_a, "selftest": ok,
        "section_vs_cookie_PUBLIC": out_cases, "intake_ohmic_PUBLIC": intake,
        "headlines": headlines, "verdict": verdict,
    }
    (HERE / "STEP4--PLACEMENT-SECTION-SOLID.json").write_text(json.dumps(out, indent=2) + "\n")
    md = [
        "#  function-placed materials, sectioned cookie, clear vs conductive solids",
        "",
        f"Written: {written}. PRIVATE. NOT A FILING. 100% the project; review is not a co-inventor.",
        "",
        "project (, typo-accurate, including \"thst\" and \"thru\"): \".\"",
        "",
        "## Do the  additions help or solve the 3 cards?",
        "",
        "**NO.** " + q_and_a["answer"],
        "",
        "## What is the vs PUBLIC",
        "",
        "- **HMATPLC1:** place semiconductors , not only at the store; superconductors on the intakes; lasers, angles, and the rest where they already belong. Ties to the  door allocation (outside=SC, inside=semi/silver/combo) and to HPATHDRV1 / HANGLE1.",
        "- **PMATPLC1 (PUBLIC):** using a semiconductor, a superconductor, or a laser/angle because of its ordinary material properties, standing alone, not the function-by-placement map on this model.",
        "- **HSECTION1:** if the one-unit cookie (HCOOKIE1, also called one-whole-unit / HONEUNIT1 as a label only, not a second knob) is not best, section it, keeping whatever can stay together. This is a chiplet / modular variant of the cookie.",
        "- **PSECTION1 (PUBLIC):** ordinary multi-chip modules, chiplets, and partitioned packages standing alone, not the keep-together sectioning of this cookie.",
        "- **HSOLIDWG1 (already the, refined):** solids for short runs. If they are clear so light can pass through, the right term is an **optical waveguide**. If they are not clear and they conduct charge, the right term is an **electrical conductor**. Those are different physical roles.",
        "- **PSOLIDWG1 (PUBLIC):** public waveguides and conductors standing alone.",
        "- **HSPECMIX1 (already the, refined):** radio / UV / IR for parts that need more distance. Public long-range physics stays PSPECMIX1.",
        "",
        "## Sectioned cookie vs one-unit vs distributed (PUBLIC illustrations, not the measurements)",
        "",
        "| layout | L frac | hops | eta | flux W/cm2 | unused W | recaptured W |",
        "|---|---|---|---|---|---|---|",
    ]
    labels = [("distributed_baseline", "distributed baseline"), ("one_unit_cookie_mid", "one-unit cookie mid"), ("sectioned_cookie_mid", "sectioned cookie mid")]
    for key, lab in labels:
        v = out_cases[key]
        md.append(f"| {lab} | {v['L_frac']} | {v['hops']} | {v['eta']} | {v['flux_W_cm2']} | {v['unused_W']} | {v['recaptured_W']} |")
    md += [
        "",
        "Sectioning eases heat density, yield, and serviceability versus a tighter one-unit pack, and it adds back some interconnect hops and length, so eta lands between the distributed baseline and the one-unit cookie. Always under 100%. Recapture stays <= the unused return.",
        "",
        "## Intakes and placement (PUBLIC illustration)",
        "",
        f"- 10 A through 10 mOhm: {intake['P_ohmic_normal_W']} W ohmic. Ideal DC superconductor R=0: {intake['P_ohmic_SC_DC_ideal_W']} W ohmic, plus a cryo tax illustration of {intake['cryo_tax_illustration_W']} W. Net help cannot exceed the avoided ohmic minus those costs.",
        "",
        intake["note"],
        "",
        "## Headlines (unchanged)",
        "",
    ]
    for k, h in headlines.items:
        md.append(f"- {k}: {h['value']} — moved: {h['moved']}, closed: {h['closed']}, {h['status']}")
    md += ["", "## Verdict", "", verdict, "", f"Self-test: {'PASS' if ok else 'FAIL'}", "", "Nothing filed.", ""]
    (HERE / "STEP4--PLACEMENT-SECTION-SOLID.md").write_text("\n".join(md))
    for f in ("STEP4--PLACEMENT-SECTION-SOLID.json", "STEP4--PLACEMENT-SECTION-SOLID.md"):
        (HERE / f).chmod(0o600)
    print(json.dumps({"selftest": ok, "etas": {k: v["eta"] for k,v in out_cases.items}, "headlines_moved": False, "three_cards": "NO"}, indent=2))

if __name__ == "__main__":
    main

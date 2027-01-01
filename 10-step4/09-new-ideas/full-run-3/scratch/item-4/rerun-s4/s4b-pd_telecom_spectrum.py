#!/usr/bin/env python3
""": telecom/photodiode physics, UV/radio/IR + long-range mix, new-device candidates.
Honest first-order PUBLIC physics illustrations, not the measurements.
No invented watts or ev. Recapture <= unused return. Headlines unchanged.
100% the project. review is not a co-inventor. Nothing filed."""
from __future__ import annotations
import json, math
from pathlib import Path
from datetime import datetime, timezone, timedelta

HERE = Path(__file__).resolve.parent
PT = timezone(timedelta(hours=-8))

# PUBLIC constants (textbook), not the measurements
H_C_EV_UM = 1.23984193  # hc in eV*um, for R(A/W) = eta * lambda_um / this
C = 299_792_458.0

ADOPTED = {
    "energy_door": "1.875 vs 2.8",
    "path_cap": 1.167,
    "store_feed": "1.198 / generous 1.258",
}

def responsivity_A_per_W(eta: float, lam_um: float) -> float:
    """PUBLIC: R = eta * q * lambda / (h c) = eta * lambda_um / 1.23984193. QE eta in [0, 1]."""
    if not 0 <= eta <= 1:
        raise ValueError("QE must be in [0, 1]")
    if lam_um <= 0:
        raise ValueError("wavelength must be positive")
    return eta * lam_um / H_C_EV_UM

def iph_A(R: float, p_opt_W: float, eta_c: float) -> float:
    """PUBLIC: Iph = R * Popt * coupling. Coupling in [0, 1]."""
    if not 0 <= eta_c <= 1:
        raise ValueError("coupling must be in [0, 1]")
    if p_opt_W < 0 or R < 0:
        raise ValueError("power and responsivity must be >= 0")
    return R * p_opt_W * eta_c

def qe_from_R(R: float, lam_um: float) -> float:
    eta = R * H_C_EV_UM / lam_um
    return min(eta, 1.0)

def friis_Pr(Pt: float, Gt: float, Gr: float, lam_m: float, d_m: float) -> float:
    """PUBLIC Friis: Pr = Pt Gt Gr (lambda / (4 pi d))^2. Far-field free space. Does not invent watts."""
    if d_m <= 0 or lam_m <= 0:
        raise ValueError("distance and wavelength must be positive")
    return Pt * Gt * Gr * (lam_m / (4.0 * math.pi * d_m)) ** 2

def beer(P0: float, alpha_per_m: float, d_m: float) -> float:
    """PUBLIC Beer's law: P = P0 * exp(-alpha d)."""
    if P0 < 0 or d_m < 0:
        raise ValueError("P0 and d must be >= 0")
    return P0 * math.exp(-alpha_per_m * d_m)

def db(x: float) -> float:
    return 10.0 * math.log10(x) if x > 0 else float("-inf")

def recapture(unused_W: float, eta_rec: float) -> float:
    if unused_W < 0 or not 0 <= eta_rec <= 1:
        raise ValueError("unused >= 0 and eta_rec in [0,1]")
    rec = unused_W * eta_rec
    assert rec <= unused_W + 1e-15
    return rec

def pd_case(eta, lam_um, p_opt, eta_c, eta_rec):
    R = responsivity_A_per_W(eta, lam_um)
    I = iph_A(R, p_opt, eta_c)
    # electrical signal power into a mid 50 ohm illustration is not claimed as the; leave current as the PD output
    # unused optical after imperfect QE and coupling
    unused = p_opt * (1.0 - eta * eta_c)
    rec = recapture(unused, eta_rec)
    return {
        "PUBLIC": True,
        "QE": eta,
        "lambda_um": lam_um,
        "responsivity_A_per_W": round(R, 4),
        "Popt_W": p_opt,
        "coupling": eta_c,
        "Iph_A": I,
        "unused_optical_W": unused,
        "recaptured_W": rec,
        "recapture_le_unused": rec <= unused + 1e-15,
        "QE_and_coupling_under_100pct": eta * eta_c <= 1.0,
    }

def selftest:
    # 1550 nm, eta=0.8 → R ≈ 1.0001 A/W
    R = responsivity_A_per_W(0.8, 1.55)
    assert abs(R - (0.8 * 1.55 / H_C_EV_UM)) < 1e-12
    assert 0.999 < R < 1.002
    # QE cannot exceed 1: at 1.55 um, R cannot honestly exceed ~1.25 A/W
    assert responsivity_A_per_W(1.0, 1.55) == 1.55 / H_C_EV_UM
    try:
        responsivity_A_per_W(1.1, 1.55)
        raise AssertionError("QE>1 should fail")
    except ValueError:
        pass
    # coupling taxes current
    I0 = iph_A(R, 1e-6, 1.0)
    I1 = iph_A(R, 1e-6, 0.5)
    assert abs(I1 - 0.5 * I0) < 1e-18
    # Friis: 2x distance → 4x less power (6.02 dB)
    p1 = friis_Pr(1.0, 1.0, 1.0, 0.125, 100.0)
    p2 = friis_Pr(1.0, 1.0, 1.0, 0.125, 200.0)
    assert abs(p1 / p2 - 4.0) < 1e-9
    assert abs(db(p2 / p1) + 6.0205999) < 1e-4
    # recapture cannot exceed unused
    assert recapture(10.0, 0.3) == 3.0
    try:
        recapture(10.0, 1.1)
        raise AssertionError("over-unity recap should fail")
    except ValueError:
        pass
    # Beer's law: alpha=0 leaves power unchanged
    assert beer(1.0, 0.0, 1e6) == 1.0
    return True

def main:
    ok = selftest
    # PUBLIC textbook mid illustrations, not the devices
    cases = {
        "worst": pd_case(eta=0.3, lam_um=0.85, p_opt=1e-6, eta_c=0.3, eta_rec=0.05),
        "mid":   pd_case(eta=0.8, lam_um=1.55, p_opt=1e-6, eta_c=0.63, eta_rec=0.15),  # ~2 dB coupling
        "best":  pd_case(eta=0.95, lam_um=1.55, p_opt=1e-6, eta_c=0.90, eta_rec=0.30),
    }
    # PUBLIC propagation illustrations (1 W isotropic, unity gain, unless noted)
    lam_radio = C / 2.4e9  # 2.4 GHz ~ 0.125 m
    lam_ir = 1.55e-6
    lam_uv = 3.00e-7
    # order-of-magnitude clear-air alphas (PUBLIC, illustrative, not a site measurement)
    # UV-B/C is strongly absorbed; a mid 1/km-class number is already huge vs IR windows or radio
    alpha = {"radio_clear": 1e-6, "ir_window_clear": 1e-4, "uv_air": 1e-2}  # 1/m
    prop = {}
    for name, lam, al in (
        ("radio_2p4GHz", lam_radio, alpha["radio_clear"]),
        ("ir_1550nm", lam_ir, alpha["ir_window_clear"]),
        ("uv_300nm", lam_uv, alpha["uv_air"]),
    ):
        row = {}
        for d, label in ((1.0, "1m"), (1e3, "1km"), (1e6, "1000km_vacuum_friis_only")):
            pr = friis_Pr(1.0, 1.0, 1.0, lam, d)
            # atmosphere only applied on 1 m and 1 km terrestrial, not the "vacuum" label
            if label.endswith("vacuum_friis_only"):
                p_at = pr  # space: no atmosphere, but still 1/d^2
                atm = False
            else:
                p_at = pr * math.exp(-al * d)
                atm = True
            row[label] = {"Friis_Pr_W": pr, "after_atm_W": p_at, "atmosphere_applied": atm, "dB_vs_1W": db(p_at)}
        prop[name] = {"lambda_m": lam, "alpha_per_m_illustration": al if name != "radio_2p4GHz" else alpha["radio_clear"], "PUBLIC": True, "distances": row}

    # On-package vs long-range: a 1 cm SMF-class link (~0.2 dB/km * 1e-5 km ≈ 0) is coupling-dominated;
    # free-space 1 cm is also coupling/alignment dominated, not helped by "space can travel far".
    fiber_10km_db = 0.2 * 10  # PUBLIC SMF mid 0.2 dB/km
    # 10 km IR free-space Friis with 0.1 m class apertures is a different stack; we only state the honesty:
    honesty_prop = (
        "Free-space and space (vacuum) long-range propagation is real: power still falls with distance "
        "(Friis 1/d^2 in far-field), atmosphere can tax UV hard and can tax IR in weather, and radio often "
        "covers farther for a given aperture at the cost of bandwidth and antenna size. That does NOT "
        "manufacture watts, and it does NOT automatically beat on-package or short-reach solid/fiber "
        "tradeoffs, which are usually coupling-, loss-per-length-, and heat-limited rather than "
        "horizon-limited. Data-rate potential can be higher at optical carriers; delivery and pointing "
        "can be harder. needs_measurement for any the mix."
    )

    headlines = {k: {"value": v, "moved": False, "closed": False, "status": "needs_measurement"} for k, v in ADOPTED.items}
    out = {
        "written": datetime.now(PT).strftime("%A, %b %-d, %Y, %-I:%M %p PT, America/Los_Angeles"),
        "source": "",
        "inventorship": "100% the project. review is not a co-inventor.",
        "not_a_filing": True,
        "selftest": ok,
        "photodiode_PUBLIC_cases": cases,
        "propagation_PUBLIC": prop,
        "fiber_10km_SMF_mid_dB_PUBLIC": fiber_10km_db,
        "honesty_propagation": honesty_prop,
        "new_devices": (
            "Creating new diodes, photodiodes, and new telecoms is a patentable-CANDIDATE direction only. "
            "A sim cannot invent a device. Prior-art check and real fab/measurement are required. "
            "No device, material, or ev number was invented here."
        ),
        "headlines": headlines,
        "verdict": (
            "HPDTEL1 (telecom/photodiode math as levers) is a real public-physics direction: responsivity, "
            "QE, bandwidth, dark current, and coupling honestly bound a detector, always under 100% for QE "
            "and coupling, and recapture of unused optical stays <= the unused return. HSPECMIX1 (UV / radio / IR "
            "and long-distance 'space' mix into the path family) is a real propagation direction and does not "
            "make watts or cancel on-package reach tradeoffs. HNEWPD1 is a patentable-candidate only, not a "
            "sim-invented device. None of this moves or closes energy door 1.875 vs 2.8, leftover path cap 1.167, "
            "or store-feed 1.198 / generous 1.258. needs_measurement. No invented ev. No over-unity. Headlines unchanged."
        ),
    }
    (HERE / "STEP4--PD-TELECOM-SPECTRUM.json").write_text(json.dumps(out, indent=2, default=str) + "\n")
    md = [
        "#  telecom / photodiodes / UV-radio-IR mix — public-physics sim",
        "",
        f"Written: {out['written']}. PRIVATE. NOT A FILING. 100% the project; review is not a co-inventor.",
        "",
        "project (, typo-accurate): \".\"",
        "",
        "## What is the vs PUBLIC",
        "",
        "- **HPDTEL1:** using telecom and photodiode device physics/math as levers on the path / interconnect / detector family (responsivity, QE, bandwidth, dark current, coupling loss), under Syldrun as control.",
        "- **PPDTEL1 (PUBLIC):** the standard photodiode and telecom device equations standing alone (R = η λ / 1.2398 A/W with λ in µm, Iph = R Popt η_c, f_3dB vs capacitance or transit time, dark current as noise not signal). Not the.",
        "- **HSPECMIX1:** mixing UV, radio, and infrared concepts, and long-distance space/free-space travel, into the already-logged path / interconnect family.",
        "- **PSPECMIX1 (PUBLIC):** Friis free-space path loss, Beer's-law atmospheric attenuation, diffraction / aperture tradeoffs, and the usual band properties standing alone. Not the.",
        "- **HNEWPD1 (the patentable-CANDIDATE):** creating new diodes, photodiodes, and new telecoms. Prior-art check and real fab are required. A sim does not invent a device.",
        "- **PNEWPD1 (PUBLIC):** existing public diode, photodiode, and telecom device classes standing alone. Not the.",
        "",
        "## Photodiode illustrations (PUBLIC textbook cases, not the measurements)",
        "",
        "| case | QE | λ (µm) | R (A/W) | coupling | Iph at 1 µW (A) | unused optical W | recaptured W |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for k, v in cases.items:
        md.append(f"| {k} | {v['QE']} | {v['lambda_um']} | {v['responsivity_A_per_W']} | {v['coupling']} | {v['Iph_A']:.6e} | {v['unused_optical_W']:.6e} | {v['recaptured_W']:.6e} |")
    md += [
        "",
        "QE and coupling stay under 100%. Recapture stays <= the unused optical return. Dark current is a noise/offset term, not a source of bits or watts. Bandwidth vs capacitance or transit time is needs_measurement for any the device.",
        "",
        "## Propagation illustrations (PUBLIC, not the measurements)",
        "",
        "Friis received power from 1 W, unity gains. Atmosphere applied on 1 m and 1 km only, with order-of-magnitude clear-air alphas (radio ~1e-6 /m, IR window ~1e-4 /m, UV ~1e-2 /m). The 1000 km column is vacuum Friis only (space: no air, still 1/d^2).",
        "",
    ]
    for name, block in prop.items:
        md.append(f"- **{name}** (λ = {block['lambda_m']:.3e} m):")
        for label, r in block["distances"].items:
            md.append(f"  - {label}: Friis {r['Friis_Pr_W']:.3e} W, after atmosphere {r['after_atm_W']:.3e} W ({r['dB_vs_1W']:.1f} dB vs 1 W)")
    md += [
        "",
        f"Public mid SMF fiber over 10 km is about {fiber_10km_db} dB (0.2 dB/km illustration). That is a different stack from free-space.",
        "",
        "## Honesty",
        "",
        honesty_prop,
        "",
        out["new_devices"],
        "",
        "## Headlines (unchanged)",
        "",
    ]
    for k, h in headlines.items:
        md.append(f"- {k}: {h['value']} — moved: {h['moved']}, closed: {h['closed']}, {h['status']}")
    md += ["", "## Verdict", "", out["verdict"], "", f"Self-test: {'PASS' if ok else 'FAIL'}", "", "Nothing filed.", ""]
    (HERE / "STEP4--PD-TELECOM-SPECTRUM.md").write_text("\n".join(md))
    for f in ("STEP4--PD-TELECOM-SPECTRUM.json", "STEP4--PD-TELECOM-SPECTRUM.md", "s4b__pd_telecom_spectrum.py"):
        (HERE / f).chmod(0o600) if (HERE / f).exists else None
    print(json.dumps({"selftest": ok, "mid_R": cases["mid"]["responsivity_A_per_W"], "headlines_moved": False}, indent=2))

if __name__ == "__main__":
    main

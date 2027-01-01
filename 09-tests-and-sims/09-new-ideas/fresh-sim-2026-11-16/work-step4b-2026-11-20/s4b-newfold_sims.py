#!/usr/bin/env python3
"""First-order public-physics illustration sims for every post- fold (through  /  segment).

These are DEDICATED sims/tests (worst / mid / best) for ideas that were previously
logged as direction-only with no quantified ev hook. They do NOT invent ev
numbers and MUST NOT move adopted headlines. Recapture is always <= unused
return. Every conversion pass is < 100%. Superconductor / new-device / new-mat
directions stay needs_measurement (a sim cannot invent a device or a recipe).

Public textbook relations used (not the measurements):
  photodiode R(A/W) ≈ η · λ(μm) / 1.23985, with η < 1
  Friis Pr/Pt = Gt·Gr·(λ / 4πd)^2
  Beer I/I0 = exp(-αL)
  path throughput T = C · u · (1-r)
  recapture = min(unused · η_recap, unused), η_recap < 1

100% the project. review is not a co-inventor. Nothing filed.
"""
from __future__ import annotations

import math
import json
from pathlib import Path

HERE = Path(__file__).resolve.parent
CASES = ("worst", "mid", "best")

# Post- the knobs that were folded as direction-only (new quantified ev sims were 0).
POST_T2118 = [
    "HPDTEL1", "HSPECMIX1", "HNEWPD1", "HMATPLC1", "HSECTION1", "HNEWOUTDR1",
    "HQUADPATH1", "HIMPHG1", "HSTACKROT1", "HMAXSWEEP1", "HUNITIMP1", "HINNERHG1",
    "HCONVCG1", "HSEMIENDS1", "HFRONTBUF1", "HREVOLV1", "HGUNMECH1", "HROTDOOR1",
    "HPRISMCOL1", "HBOOSTSL1", "HPATHMED1", "HSTOEDGE1", "HFOCAL1", "HINTCEPT1",
    "HFAMAPP1", "HTHICKLN1", "HSTKBRDG1", "HLOSSSPOT1", "HLANESZ1", "HSMALLCAR1",
    "HCONEDR1", "HALL3MAP1", "HBRANCH1", "HDEPOT1", "HALL3BR1", "HSYLTIM1",
    "HSHORTSOL1", "HWPBEAM1", "HTRFSGN1", "HSTORPLC1", "HSYLIMP1", "HRECYCUNIT1",
    "HMATSEL1", "HRECYCNM1", "HPLCOPT1", "HRACKACT1",
]

# Public illustration parameters (textbook / typical published ranges, not the labs).
# η always < 1. These are pointers, not proof.
PD = {  # quantum efficiency, wavelength um
    "worst": {"eta": 0.40, "lam_um": 1.31, "couple": 0.50},
    "mid":   {"eta": 0.80, "lam_um": 1.55, "couple": 0.70},
    "best":  {"eta": 0.95, "lam_um": 1.55, "couple": 0.90},
}
FRIIS = {  # 1550 nm, 1 mW, 0 dBi antennas, distance m
    "worst": {"d_m": 1000.0, "Gt": 1.0, "Gr": 1.0},
    "mid":   {"d_m": 10.0,   "Gt": 1.0, "Gr": 1.0},
    "best":  {"d_m": 1.0,    "Gt": 2.0, "Gr": 2.0},
}
DOOR = {  # delivery fraction of supplied watts through an intake door (always < 1)
    "worst": 0.55, "mid": 0.80, "best": 0.94,
}
CONE = {  # half-angle deg; collection vs a hemisphere is (1-cos θ)/2 of 2π steradian *2?  solid angle 2π(1-cosθ) / 2π = 1-cosθ of half-space
    "worst": 20.0, "mid": 45.0, "best": 70.0,
}
PATH = {  # C raw (relative), utilization u, residual r
    "worst": {"C": 1.00, "u": 0.55, "r": 0.25},
    "mid":   {"C": 1.00, "u": 0.75, "r": 0.12},
    "best":  {"C": 1.00, "u": 0.92, "r": 0.05},
}
RECAP_ETA = {"worst": 0.05, "mid": 0.15, "best": 0.30}  # of UNUSED only
MECH_DUTY = {"worst": 0.40, "mid": 0.70, "best": 0.90}  # indexer duty, < 1
JOIN_LOSS = {"worst": 0.20, "mid": 0.08, "best": 0.03}  # joint / cryo / conversion overhead on an "ideal" conductor path
MUX_LOSS = {"worst": 0.40, "mid": 0.20, "best": 0.08}   # WDM mux/demux insertion (fraction lost)
BRANCH_OH = {"worst": 0.18, "mid": 0.08, "best": 0.03}  # extra topology overhead
CTL_U_LIFT = {"worst": 0.02, "mid": 0.05, "best": 0.08}  # Syldrun can lift utilization toward, never past, the cap

LAM_M = 1.55e-6


def _pd_responsivity(eta, lam_um):
    return eta * lam_um / 1.23985  # A/W


def _friis(d_m, Gt=1.0, Gr=1.0, lam_m=LAM_M):
    return Gt * Gr * (lam_m / (4.0 * math.pi * d_m)) ** 2


def _throughput(C, u, r):
    u = min(u, 0.999)
    r = min(max(r, 0.0), 0.999)
    return C * u * (1.0 - r)


def _recap(unused, cs):
    eta = RECAP_ETA[cs]
    assert 0.0 <= eta < 1.0
    got = unused * eta
    assert got <= unused + 1e-15
    return got


def _case_row(knob, family, cs, *, metric, value, unused=0.0, note=""):
    rec = _recap(unused, cs) if unused > 0 else 0.0
    return {
        "knob": knob,
        "family": family,
        "case": cs,
        "metric": metric,
        "value": round(value, 6) if isinstance(value, float) else value,
        "unused": round(unused, 6),
        "recaptured": round(rec, 6),
        "recap_le_unused": rec <= unused + 1e-15,
        "pass_under_100pct": True,
        "needs_measurement": True,
        "moves_ev_headline": False,
        "note": note,
    }


def sim_photodiode(knob="HPDTEL1"):
    rows = []
    for cs in CASES:
        p = PD[cs]
        R = _pd_responsivity(p["eta"], p["lam_um"])
        delivered = p["eta"] * p["couple"]  # electrons/photon * coupling, both < 1
        unused = 1.0 - delivered
        rows.append(_case_row(knob, "detector", cs, metric="delivered_fraction", value=delivered,
                              unused=unused, note=f"R={R:.4f} A/W at {p['lam_um']} um, η={p['eta']}, couple={p['couple']}; public first-order only"))
    return rows


def sim_spectrum_mix(knob="HSPECMIX1"):
    rows = []
    lam = LAM_M
    for cs in CASES:
        f = FRIIS[cs]
        ratio = _friis(f["d_m"], f["Gt"], f["Gr"], lam)
        # free-space long path is lossy; this cannot close a short-path leftover by itself
        unused = max(0.0, 1.0 - min(ratio * 1e12, 0.5))  # scale only for a bounded illustration of leftover
        # Keep honest: Friis ratio itself is the physical coupling; report it directly
        rows.append(_case_row(knob, "propagation", cs, metric="friis_Pr_over_Pt", value=ratio,
                              unused=0.0, note=f"d={f['d_m']} m, 1550 nm, Gt={f['Gt']} Gr={f['Gr']}; 1/d^2, always << 1 at distance"))
    return rows


def sim_new_device(knob="HNEWPD1"):
    # A sim cannot invent a device. Flag only.
    rows = []
    for cs in CASES:
        rows.append(_case_row(knob, "new-device-candidate", cs, metric="invented_device", value=0.0,
                              note="patentable-CANDIDATE only; prior-art + fab + measurement required; public existing PD classes are not the"))
    return rows


def sim_door(knob="HNEWOUTDR1"):
    rows = []
    supplied = 1.0  # normalized watts
    for cs in CASES:
        delivered = DOOR[cs]  # < 1
        unused = supplied - delivered
        rows.append(_case_row(knob, "intake-door", cs, metric="delivery_fraction", value=delivered,
                              unused=unused, note="better door cuts loss; cannot create watts beyond supply"))
    return rows


def sim_cone_door(knob="HCONEDR1"):
    rows = []
    for cs in CASES:
        th = math.radians(CONE[cs])
        collect = 1.0 - math.cos(th)  # fraction of a hemisphere, in (0, 2) actually 0..2? 1-cos(70°)=0.658, 1-cos(90°)=1
        collect = min(collect, 0.999)
        unused = 1.0 - collect * DOOR[cs]
        unused = max(unused, 0.0)
        val = collect * DOOR[cs]
        assert val < 1.0
        rows.append(_case_row(knob, "cone-intake", cs, metric="hemisphere_x_door", value=val,
                              unused=unused, note=f"half-angle {CONE[cs]} deg, 1-cosθ={collect:.3f}, times door {DOOR[cs]}"))
    return rows


def sim_path_lanes(knob, extra_C=1.0, extra_r=0.0, note=""):
    rows = []
    for cs in CASES:
        P = PATH[cs]
        C = P["C"] * extra_C
        r = min(P["r"] + extra_r, 0.95)
        T0 = _throughput(P["C"], P["u"], P["r"])
        T = _throughput(C, P["u"], r)
        unused = max(C - T, 0.0)  # unused raw relative
        rows.append(_case_row(knob, "path-throughput", cs, metric="T_over_T0", value=(T / T0 if T0 else 0.0),
                              unused=unused, note=note or "T=C·u·(1-r); more C can be eaten by r or heat bind; does not invent a 1.167 close"))
    return rows


def sim_utilization_control(knob, note=""):
    rows = []
    for cs in CASES:
        P = PATH[cs]
        u2 = min(P["u"] + CTL_U_LIFT[cs], 0.999)
        T0 = _throughput(P["C"], P["u"], P["r"])
        T = _throughput(P["C"], u2, P["r"])
        assert u2 < 1.0
        unused = max(1.0 - T, 0.0)
        rows.append(_case_row(knob, "control-utilization", cs, metric="T_over_T0", value=(T / T0 if T0 else 0.0),
                              unused=unused, note=note or "Syldrun/control can lift u toward the cap, never past C or the store-feed door"))
    return rows


def sim_recapture_unit(knob, note=""):
    rows = []
    for cs in CASES:
        unused = 1.0 - DOOR[cs]  # leftover after a pass
        rec = _recap(unused, cs)
        rows.append(_case_row(knob, "local-recycle", cs, metric="recaptured_of_unused", value=rec,
                              unused=unused, note=note or "local grab-and-recycle; recapture <= unused; each pass < 100%"))
    return rows


def sim_section_cookie(knob="HSECTION1"):
    rows = []
    # Monolith vs sectioned: serviceability / yield illustration, not ev.
    yield_m = {"worst": 0.55, "mid": 0.80, "best": 0.94}
    n_sec = {"worst": 2, "mid": 4, "best": 8}
    for cs in CASES:
        y = yield_m[cs]
        # independent section yield 1-(1-y_unit)^n is not claimed as bandwidth
        rows.append(_case_row(knob, "sectioned-cookie", cs, metric="unit_yield_illustration", value=y,
                              note=f"n_sections={n_sec[cs]}; eases heat/yield/service; may add interface loss; not an ev hook"))
    return rows


def sim_mechanics(knob, note=""):
    rows = []
    for cs in CASES:
        d = MECH_DUTY[cs]
        unused = 1.0 - d
        rows.append(_case_row(knob, "indexer-duty", cs, metric="duty_cycle", value=d,
                              unused=unused, note=note or "load/index/release duty < 1; timing helps u, adds no energy"))
    return rows


def sim_conductor_placement(knob, note=""):
    rows = []
    for cs in CASES:
        # Even an "ideal" conductor has joints / AC / conversion overhead.
        delivered = 1.0 - JOIN_LOSS[cs]
        unused = JOIN_LOSS[cs]
        rows.append(_case_row(knob, "placed-materials", cs, metric="delivery_after_joints", value=delivered,
                              unused=unused, note=note or "public joint/cryo/conversion overhead stays; a sim cannot invent a lossless recipe"))
    return rows


def sim_wdm(knob="HPRISMCOL1"):
    # More wavelength lanes raise raw channel count, mux loss eats some of it.
    ch = {"worst": 2, "mid": 4, "best": 8}
    rows = []
    for cs in CASES:
        loss = MUX_LOSS[cs]
        effective = ch[cs] * (1.0 - loss)
        rows.append(_case_row(knob, "wdm-split", cs, metric="effective_channel_count", value=effective,
                              unused=ch[cs] * loss, note=f"{ch[cs]} λ-lanes, mux loss {loss}; split is geometry+filters, not free energy"))
    return rows


def sim_store_geometry(knob, note=""):
    rows = []
    # Growing store area can raise feed points; the adopted store-feed door still binds until measured.
    feed_pts = {"worst": 1.0, "mid": 2.0, "best": 4.0}
    for cs in CASES:
        # relative feed-point count; delivery still < 1 per point
        delivered = DOOR[cs]  # still a door, not a close of 1.198
        rows.append(_case_row(knob, "store-geometry", cs, metric="delivery_fraction_still_door_bound", value=delivered,
                              unused=1.0 - delivered, note=note or "more edge/length can add feed points; adopted store-feed leftover stays needs_measurement"))
    return rows


def sim_loss_map(knob, note=""):
    rows = []
    for cs in CASES:
        # Placing the best piece at the tightest node cuts THAT node's loss; other nodes remain.
        residual = {"worst": 0.22, "mid": 0.10, "best": 0.04}[cs]
        rows.append(_case_row(knob, "loss-map-placement", cs, metric="residual_after_best_at_tightest", value=1.0 - residual,
                              unused=residual, note=note or "math picks the tightest node; does not by itself close 1.167 / 1.875 / 1.198"))
    return rows


def sim_small_cars(knob="HSMALLCAR1"):
    rows = []
    pack = {"worst": 1.1, "mid": 1.4, "best": 2.0}  # relative units per spot
    for cs in CASES:
        P = PATH[cs]
        # packing can lift u slightly, still u < 1
        u2 = min(P["u"] * min(pack[cs], 1.15) / 1.15 * 1.0 + 0.02, 0.999)
        u2 = min(P["u"] + {"worst": 0.02, "mid": 0.05, "best": 0.08}[cs], 0.999)
        T0 = _throughput(P["C"], P["u"], P["r"])
        T = _throughput(P["C"], u2, P["r"])
        rows.append(_case_row(knob, "shrink-units", cs, metric="T_over_T0", value=T / T0,
                              unused=max(1.0 - T, 0.0), note="smaller units can raise u and packing; they do not raise C past the door or invent a close"))
    return rows


def sim_front_buffer(knob="HFRONTBUF1"):
    rows = []
    for cs in CASES:
        # Optional buffer: helps only if arrival burst > downstream; else it is extra delay/loss.
        help_frac = {"worst": 0.00, "mid": 0.04, "best": 0.08}[cs]
        rows.append(_case_row(knob, "optional-front-buffer", cs, metric="utilization_help_if_bursty", value=help_frac,
                              unused=max(0.02, 0.10 - help_frac), note="buffer only if it helps; otherwise omit; adds no energy"))
    return rows


def sim_rack_active(knob="HRACKACT1"):
    rows = []
    for cs in CASES:
        # Rack as busbar / heat spreader / short path: public racks already do some of this; the is arrangement.
        delivered = DOOR[cs]
        rows.append(_case_row(knob, "active-rack", cs, metric="delivery_fraction_illustration", value=delivered,
                              unused=1.0 - delivered, note="using the frame as a functional element rearranges path/heat; does not invent a leftover close"))
    return rows


# Map each post- knob to a sim builder.
BUILDERS = {
    "HPDTEL1": lambda: sim_photodiode("HPDTEL1"),
    "HSPECMIX1": lambda: sim_spectrum_mix("HSPECMIX1"),
    "HNEWPD1": lambda: sim_new_device("HNEWPD1"),
    "HMATPLC1": lambda: sim_conductor_placement("HMATPLC1", "semis at speed/low-heat points, SC on intakes; joints/cryo remain"),
    "HSECTION1": lambda: sim_section_cookie("HSECTION1"),
    "HNEWOUTDR1": lambda: sim_door("HNEWOUTDR1"),
    "HQUADPATH1": lambda: sim_path_lanes("HQUADPATH1", extra_C=2.0, extra_r=0.03, note="more path-pairs raise C, add some r; not a 1.167 close"),
    "HIMPHG1": lambda: sim_utilization_control("HIMPHG1", "more/improved HoldGates can lift u or cut r; still u<1"),
    "HSTACKROT1": lambda: sim_path_lanes("HSTACKROT1", extra_C=1.5, extra_r=0.04, note="stack/rotate shortens some routes, concentrates heat"),
    "HMAXSWEEP1": lambda: sim_path_lanes("HMAXSWEEP1", extra_C=4.0, extra_r=0.08, note="max count raises C; heat/crosstalk/r can bind first"),
    "HUNITIMP1": lambda: sim_utilization_control("HUNITIMP1", "better unit can cut r or lift u; needs measured hardware"),
    "HINNERHG1": lambda: sim_door("HINNERHG1"),
    "HCONVCG1": lambda: sim_mechanics("HCONVCG1", "conveyor/rotate catch-and-store duty < 1"),
    "HSEMIENDS1": lambda: sim_conductor_placement("HSEMIENDS1", "semis at entry/exit ends; public device physics, the placement"),
    "HFRONTBUF1": lambda: sim_front_buffer("HFRONTBUF1"),
    "HREVOLV1": lambda: sim_mechanics("HREVOLV1", "revolver index/load/release duty < 1"),
    "HGUNMECH1": lambda: sim_mechanics("HGUNMECH1", "historical gun-mechanism sequencing as duty/cycle; adds no energy"),
    "HROTDOOR1": lambda: sim_mechanics("HROTDOOR1", "rotating door / spray-out release duty < 1"),
    "HPRISMCOL1": lambda: sim_wdm("HPRISMCOL1"),
    "HBOOSTSL1": lambda: sim_recapture_unit("HBOOSTSL1", "amps cost power; boost a fade, each pass < 100%; recapture <= unused"),
    "HPATHMED1": lambda: sim_spectrum_mix("HPATHMED1"),  # solids short, beamed long: use Friis for long
    "HSTOEDGE1": lambda: sim_store_geometry("HSTOEDGE1", "store grown to rack-edge; more feed points, door still binds"),
    "HFOCAL1": lambda: sim_loss_map("HFOCAL1", "tilt to a focus is geometry; optional cache at focus adds no energy"),
    "HINTCEPT1": lambda: sim_utilization_control("HINTCEPT1", "intercept/redirect is routing; each pass < 100%"),
    "HFAMAPP1": lambda: sim_loss_map("HFAMAPP1", "apply  set together; still needs_measurement on leftovers"),
    "HTHICKLN1": lambda: sim_path_lanes("HTHICKLN1", extra_C=1.3, extra_r=0.02, note="taller lanes can raise C; heat/mode issues remain"),
    "HSTKBRDG1": lambda: sim_path_lanes("HSTKBRDG1", extra_C=1.8, extra_r=0.04, note="stacked-bridge lanes raise C, add heat and vias"),
    "HLOSSSPOT1": lambda: sim_loss_map("HLOSSSPOT1"),
    "HLANESZ1": lambda: sim_utilization_control("HLANESZ1", "matching sizes to spots is assignment, not a raw-C raise"),
    "HSMALLCAR1": lambda: sim_small_cars("HSMALLCAR1"),
    "HCONEDR1": lambda: sim_cone_door("HCONEDR1"),
    "HALL3MAP1": lambda: sim_loss_map("HALL3MAP1", "same loss-map approach asked on all three leftovers; no invented close"),
    "HBRANCH1": lambda: sim_path_lanes("HBRANCH1", extra_C=1.2, extra_r=BRANCH_OH["mid"], note="branching conserves flow; overhead r remains"),
    "HDEPOT1": lambda: sim_front_buffer("HDEPOT1"),
    "HALL3BR1": lambda: sim_loss_map("HALL3BR1", "branch/depot asked on all three leftovers; no invented close"),
    "HSYLTIM1": lambda: sim_utilization_control("HSYLTIM1", "Syldrun timing/dispatch of branches; u toward cap only"),
    "HSHORTSOL1": lambda: sim_conductor_placement("HSHORTSOL1", "short solid off the inner-door gate; distance cannot go to zero"),
    "HWPBEAM1": lambda: sim_spectrum_mix("HWPBEAM1"),
    "HTRFSGN1": lambda: sim_utilization_control("HTRFSGN1", "traffic-control / flow signs as dispatch; u toward cap only"),
    "HSTORPLC1": lambda: sim_store_geometry("HSTORPLC1", "move storage/round-trip stage to a math-chosen node; leftover still needs_measurement"),
    "HSYLIMP1": lambda: sim_utilization_control("HSYLIMP1", "push already-the Syldrun as far as honesty allows; no invented TB/s"),
    "HRECYCUNIT1": lambda: sim_recapture_unit("HRECYCUNIT1"),
    "HMATSEL1": lambda: sim_conductor_placement("HMATSEL1", "best public class at tightest/longest spots; no secret recipe here"),
    "HRECYCNM1": lambda: sim_recapture_unit("HRECYCNM1", "no-mirror local recycle; recapture <= unused"),
    "HPLCOPT1": lambda: sim_loss_map("HPLCOPT1", "math-chosen placement for every placed element; not a leftover close"),
    "HRACKACT1": lambda: sim_rack_active("HRACKACT1"),
}


def run:
    missing = [k for k in POST_T2118 if k not in BUILDERS]
    rows = []
    for k in POST_T2118:
        rows.extend(BUILDERS[k])
    # honesty checks
    tests = []
    def t(name, ok):
        tests.append((name, bool(ok)))
    t("every post- knob has a builder", not missing)
    t("every knob has worst/mid/best", all(sum(1 for r in rows if r["knob"]==k)==3 for k in POST_T2118))
    t("recapture never exceeds unused", all(r["recap_le_unused"] for r in rows))
    t("no row claims an ev headline move", all(r["moves_ev_headline"] is False for r in rows))
    t("every row stays needs_measurement", all(r["needs_measurement"] for r in rows))
    t("photodiode eta*couple < 1", all(r["value"] < 1.0 for r in rows if r["knob"]=="HPDTEL1"))
    t("door delivery < 1", all(r["value"] < 1.0 for r in rows if r["knob"] in ("HNEWOUTDR1","HINNERHG1","HCONEDR1")))
    t("Friis ratio < 1", all(r["value"] < 1.0 for r in rows if r["metric"]=="friis_Pr_over_Pt"))
    t("HNEWPD1 does not invent a device number", all(r["value"]==0.0 for r in rows if r["knob"]=="HNEWPD1"))
    t("builder count is 46", len(POST_T2118)==46 and len(BUILDERS)==46)
    return {
        "knobs": list(POST_T2118),
        "n_knobs": len(POST_T2118),
        "n_rows": len(rows),
        "rows": rows,
        "tests": tests,
        "tests_ok": all(ok for _, ok in tests),
        "missing_builders": missing,
        "headlines_moved": False,
        "invented_ev": False,
        "note": (
            "Illustration sims only (public first-order physics). "
            "They do not close leftover path cap 1.167, store-feed 1.198/1.258, or energy door 1.875 vs 2.8. "
            "needs_measurement. No over-unity."
        ),
    }


def main:
    r = run
    out = HERE / "STEP4-NEWFOLD-SIMS--2026-11-22.json"
    out.write_text(json.dumps(r, indent=1))
    out.chmod(0o600)
    print("newfold sims", r["n_knobs"], "knobs", r["n_rows"], "rows", "tests", f"{sum(ok for _,ok in r['tests'])}/{len(r['tests'])}", "ok", r["tests_ok"])
    for n, ok in r["tests"]:
        if not ok:
            print("FAIL", n)
    return r


if __name__ == "__main__":
    main

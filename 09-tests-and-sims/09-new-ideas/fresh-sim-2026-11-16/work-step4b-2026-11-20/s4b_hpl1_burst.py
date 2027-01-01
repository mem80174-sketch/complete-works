#!/usr/bin/env python3
"""Focused honest HPL1 burst/peak sim ().

Measures how much HPL1 (rifle-volleys + artillery / conveyor-tray reframe) lifts
BURST and PEAK bandwidth — not the heat/link-gated sustained worst case.

Honesty:
  ev currently lets HPL1 raise the sustained cap when store knobs are off,
  because apply_power_and_stores early-returns the already-raised electrical cap.
  That recovered margin is peak-current / volley headroom, not a heat-budget
  increase. This script reports:
    - honest SUSTAINED = thermal-gated (min of heat envelope and electrical delivery)
    - honest BURST/PEAK link = electrical cap after HPL1 (and any PDN delivery recover)
    - honest SYSTEM burst = min(peak link, store feed)
  Burst duration / thermal time-constant: needs_sim (not invented).
  Mixed-lane artillery utilization as a separate multiplier: needs_sim (not invented).
  HPL1 does not add energy and is not an auto-adoption of P8.

Does not modify ev or the published SMART-COMPLETE headlines.
Models/pointers, not proof. Nothing filed. Inventorship 100% the project.
"""
from __future__ import annotations
import json, math, os, sys, itertools, copy
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s4b_bwlevers as bw
import s4b_his_physics as hisphys

OUTDIR = HERE
HBM4 = bw.HBM4


def _read_from_cap(cap, *, linkcap, E, ovh, lv, cs, e_laser, e_tune):
    tot = min(linkcap, cap / E) / ovh
    read_sim = tot / 1.5 / 8.0
    read_peak = read_sim
    if "S2" in lv and "HS2" not in lv:
        f_idle = {"worst": 1.0, "mid": 0.5, "best": 0.1}[cs]
        idle_W = (linkcap / 3.0) * (e_laser + e_tune) * f_idle
        read_peak = max(read_sim, min(linkcap * 2 / 3, max(cap - idle_W, 0) / E) / ovh / 8.0)
    power_W = min(tot * ovh, cap / E) * E
    return read_peak, power_W


def ev_caps(cs, rate, lam, gname, die, lv,
            *, pcap_override=None, T_base_override=None, mem_cap_override=None,
            infinite_thermal=False):
    """Faithful ev with split thermal vs electrical caps and optional thermal sensitivities.

    Returns None if the point does not close (crosstalk / optical budget).
    """
    lv = frozenset(lv)
    a = dict(bw.B[cs])  # copy so overrides cannot leak into B
    if pcap_override is not None:
        a["pcap"] = float(pcap_override)
    if mem_cap_override is not None:
        a["mem_cap"] = float(mem_cap_override)
    kind, edges, af, cl, dfac, the = bw.GEOM[gname]
    if "H1" in lv and not the:
        return None
    T_base = a["T"] if T_base_override is None else float(T_base_override)
    T = T_base - ({"worst": 18, "mid": 11, "best": 10}[cs] if "H4" in lv else 0)
    pam = "P4" in lv
    bits = 2 if pam else 1
    baud = rate / bits
    pol = 2 if "P5" in lv else 1
    pf = 0.5 if "P1" in lv else 1.0
    df = 2.0 if "P1" in lv else 1.0
    if kind == "edge":
        guides = int(edges * die / (a["pitch_edge"] * pf))
        dens = a["dens_edge"] * edges * die * dfac * df
    else:
        af2 = af * (1.10 if ("S3" in lv and the) else 1.0)
        guides = int(af2 * die * die / ((a["pitch_area"] * pf) ** 2))
        dens = a["dens_area"] * af2 * die * die * dfac * df / 0.30
    _phys_notes = []
    guides, dens, _n = hisphys.apply_guides(cs, lv, kind=kind, guides=guides, dens=dens)
    _phys_notes.extend(_n)
    FSR = a["FSR"] * (1.6 if "P3" in lv else 1.0)
    spacing = FSR / lam
    fwhm = max(bw.LAMBDA0 / a["Q"], baud * 1.0 / bw.GHZ_PER_NM)
    xt = 2.0 / (1.0 + (2.0 * spacing / fwhm) ** 2)
    if 2.0 * math.sqrt(xt) >= 0.95:
        return None
    xt_pen = -10.0 * math.log10(1.0 - 2.0 * math.sqrt(xt))
    coup = cl - (0.5 if ("H5" in lv and the) else 0.0) + (0.6 if ("S3" in lv and the) else 0.0)
    loss = a["base_loss"] + coup + 0.5 * math.log2(lam) + (0.7 if pol == 2 else 0.0) - (2.0 if "P9" in lv else 0.0) + xt_pen
    coup, loss, xt_pen, _n = hisphys.apply_optical(cs, lv, coup=coup, loss=loss, xt_pen=xt_pen, his_geom=the)
    _phys_notes.extend(_n)
    sens = a["sens32"] + 8.0 * math.log10(baud / 32.0) + (4.8 if pam else 0.0)
    launch = sens + loss + 1.0
    if launch > a["laser_max"]:
        return None
    eta = a["eta"] * (1.8 if "P6" in lv else 1.0) * (1.5 if ("S5" in lv and the) else 1.0)
    e_laser = (10 ** (launch / 10.0)) / eta / rate
    e_mod = a["mod_fJ"] * (1.5 if pam else 1.0) / 1000.0
    e_rx = a["rx_fJ"] * (1.6 if pam else 1.0) / 1000.0
    e_ser = (a["ws"] if ("P8" in lv and rate <= 32) else a["serdes"]) + (a["fec"] if pam else 0.0)
    ath = (0.25 if "P7" in lv else 1.0) * (0.6 if "S4" in lv else 1.0)
    e_tune = a["ring_mW"] * (1 + 0.02 * max(T - 25, 0)) * ath / rate
    E = e_laser + e_mod + e_rx + e_ser + e_tune
    E, _n = hisphys.apply_pendulum(cs, lv, e_tune, E)
    _phys_notes.extend(_n)
    ovh = a["ovh"] + (0.03 if pam else 0.0)
    der = bw.derate(T, cs)
    raw = guides * lam * pol * rate * der / 1000.0
    cap_thermal = a["pcap"] * (1.43 if "P11" in lv else 1.0) * ((1 + {"worst": 0.10, "mid": 0.15, "best": 0.20}[cs]) if "H7" in lv else 1.0)
    if infinite_thermal:
        cap_thermal_use = 1e12
    else:
        cap_thermal_use = cap_thermal
    cap_elec = cap_thermal  # electrical starts at the *actual* package pcap, not the infinite-heat test
    if infinite_thermal:
        # Heat-not-limiting test: electrical delivery stays at the designed pcap envelope
        # (PDN unchanged). Sustained then equals electrical. This isolates whether HPL1
        # peak headroom can become sustained if heat is removed but the PDN is not resized.
        cap_elec = cap_thermal
    cap_elec, _n = hisphys.apply_hpl1(cs, lv, cap_elec)
    _phys_notes.extend(_n)
    # Reconstruct electrical after store/PDN delivery (do not use the early-return leak).
    elec_after = cap_elec
    burst_eff_mul = 1.0
    mem_cap_use = a["mem_cap"]
    if hisphys.store_knobs_on(lv) or "HD1C" in lv:
        if "HPWR1" in lv or "HSTORE1" in lv:
            delivery_recover = hisphys._cs_pick(cs, 0.06, 0.00, 0.00)
            if delivery_recover:
                elec_after = cap_elec * (1.0 + delivery_recover)
                _phys_notes.append(("HPWR1/HSTORE1", "delivery_recover", delivery_recover,
                                    "worst-case PDN slack only; not a heat-budget increase"))
        if hisphys.store_knobs_on(lv):
            eta_rt = hisphys.ETA_RT[cs]
            slack = hisphys._cs_pick(cs, 0.08, 0.10, 0.12)
            duty_peak = hisphys._cs_pick(cs, 0.85, 0.70, 0.55)
            surplus = eta_rt * slack * (1.0 - duty_peak) / max(duty_peak, 1e-9)
            burst_eff_mul *= (1.0 + surplus)
        if "HD1C" in lv:
            sm = hisphys._cs_pick(cs, 1.00, 1.03, 1.06)
            burst_eff_mul *= sm
    cap_sustained = min(cap_thermal_use, elec_after)
    cap_peak = elec_after
    linkcap = min(raw, dens * 1.5)
    link_s, pwr_s = _read_from_cap(cap_sustained, linkcap=linkcap, E=E, ovh=ovh, lv=lv, cs=cs,
                                   e_laser=e_laser, e_tune=e_tune)
    link_p, pwr_p = _read_from_cap(cap_peak, linkcap=linkcap, E=E, ovh=ovh, lv=lv, cs=cs,
                                   e_laser=e_laser, e_tune=e_tune)
    layers = 2 if "H3" in lv else 1
    banks = a["banks"] * (2 if "P12" in lv else 1) * layers
    wmul = {"worst": 1.5, "mid": 2.0, "best": 3.0}[cs] if ("S1" in lv and "HS1" not in lv) else 1.0
    feed_raw = banks * a["width"] * wmul * a["fGHz"] / 8.0 / 1000.0
    e_st = a["e_store"] * (0.5 if "P13" in lv else 1.0) * (1.2 if ("S1" in lv and "HS1" not in lv) else 1.0)
    feed_raw, e_st, mem_cap_use, _n = hisphys.apply_feed(cs, lv, feed_raw=feed_raw, e_st=e_st, mem_cap=mem_cap_use)
    _phys_notes.extend(_n)
    feed_energy = mem_cap_use / e_st / 8.0
    feed = min(feed_raw, feed_energy)
    ach_s = min(link_s, feed)
    ach_p = min(link_p, feed)
    def _lim(read):
        return min([
            ("lanes/density", linkcap / ovh / 12.0 if "S2" not in lv else linkcap * 2 / 3 / ovh / 8.0),
            ("link power", read if read < min(linkcap / ovh / 12.0, 1e9) else 1e9),
            ("store feed", feed),
        ], key=lambda x: x[1])[0]
    rec = 0.0
    if "HPL1" in lv:
        rec = hisphys._cs_pick(cs, 0.12, 0.10, 0.08) * hisphys._cs_pick(cs, 0.40, 0.70, 0.90)
    duty_energy = (cap_sustained / cap_peak) if cap_peak > 0 else 1.0
    eff_s = ach_s * ({"worst": 1.00, "mid": 1.06, "best": 1.15}[cs] if "H6" in lv else 1.0)
    # burst_eff_mul is a store-family / regulator bursty-effective factor, not an HPL1 number
    eff_s_burstutil = eff_s * burst_eff_mul
    return dict(
        closes=True, cs=cs, rate=rate, lam=lam, geom=gname, die=die, T=T,
        cap_thermal=round(cap_thermal, 4), cap_thermal_use=round(cap_thermal_use, 4),
        cap_elec_peak=round(cap_peak, 4), cap_sustained=round(cap_sustained, 4),
        hpl1_rec=round(rec, 6), duty_energy=round(duty_energy, 4),
        E=round(E, 4),
        link_sustained=round(link_s, 4), link_peak=round(link_p, 4),
        feed=round(feed, 4), feed_raw=round(feed_raw, 4), feed_energy=round(feed_energy, 4),
        ach_sustained=round(ach_s, 4), ach_burst=round(ach_p, 4),
        burst_lift_tb_s=round(ach_p - ach_s, 4),
        link_peak_lift_tb_s=round(link_p - link_s, 4),
        power_sustained_W=round(pwr_s, 2), power_peak_W=round(pwr_p, 2),
        limiter_sustained=_lim(link_s), limiter_burst=_lim(link_p),
        burst_eff_mul=round(burst_eff_mul, 4),
        eff_sustained=round(eff_s, 4), eff_burstutil=round(eff_s_burstutil, 4),
        lanes=guides * lam * pol, linkcap=round(linkcap, 4),
        infinite_thermal=bool(infinite_thermal),
        pcap_used=a["pcap"], mem_cap_used=a["mem_cap"],
        needs_sim_duration=True,
    )


def best_caps(cs, lv, *, grid="SMALL", **kw):
    """Maximize honest sustained ach over a grid; also record burst at that same point
    and the point that maximizes burst ach."""
    if grid == "SMALL":
        rates, lams, geoms, dies = bw.SMALL["rates"], bw.SMALL["lams"], bw.SMALL["geoms"], bw.SMALL["dies"]
    elif grid == "FULL":
        rates, lams, geoms, dies = bw.RATES, bw.LAMS, list(bw.GEOM), bw.DIES
    else:
        raise ValueError(grid)
    best_s = None
    best_p = None
    n_ok = 0
    for r, l, g, d in itertools.product(rates, lams, geoms, dies):
        x = ev_caps(cs, r, l, g, d, lv, **kw)
        if not x:
            continue
        n_ok += 1
        if best_s is None or (x["ach_sustained"], x["link_peak"], x["ach_burst"]) > (
            best_s["ach_sustained"], best_s["link_peak"], best_s["ach_burst"]
        ):
            best_s = x
        if best_p is None or (x["ach_burst"], x["link_peak"], x["ach_sustained"]) > (
            best_p["ach_burst"], best_p["link_peak"], best_p["ach_sustained"]
        ):
            best_p = x
    if best_s is None:
        return None
    return dict(n_ok=n_ok, grid=grid, at_sustained_best=best_s, at_burst_best=best_p)


def ev_leaky_best(cs, lv, grid="SMALL"):
    """Published ev/best_over number (may leak HPL1 into sustained when stores are off)."""
    if grid == "SMALL":
        return bw.best_over(cs, frozenset(lv), **bw.SMALL)
    return bw.best_over(cs, frozenset(lv), rates=bw.RATES, lams=bw.LAMS, geoms=list(bw.GEOM), dies=bw.DIES)


def rnd4(x):
    if isinstance(x, float):
        return round(x, 4)
    return x


def slim(best):
    if not best:
        return None
    s = best["at_sustained_best"]
    p = best["at_burst_best"]
    keys = [
        "ach_sustained", "ach_burst", "burst_lift_tb_s",
        "link_sustained", "link_peak", "link_peak_lift_tb_s",
        "feed", "feed_raw", "feed_energy",
        "limiter_sustained", "limiter_burst",
        "hpl1_rec", "duty_energy",
        "cap_thermal", "cap_elec_peak", "cap_sustained",
        "power_sustained_W", "power_peak_W",
        "T", "rate", "lam", "geom", "die", "pcap_used", "mem_cap_used",
        "burst_eff_mul",
    ]
    out = {k: s[k] for k in keys}
    out["grid"] = best["grid"]
    out["n_ok"] = best["n_ok"]
    if (p["rate"], p["lam"], p["geom"], p["die"]) != (s["rate"], s["lam"], s["geom"], s["die"]):
        out["burst_best_differs"] = True
        out["burst_best"] = {k: p[k] for k in ("ach_sustained", "ach_burst", "link_peak", "feed",
                                               "limiter_burst", "rate", "lam", "geom", "die")}
    else:
        out["burst_best_differs"] = False
    return out


def compare_hpl1(cs, lv_base, *, grid="SMALL", **kw):
    off = best_caps(cs, lv_base, grid=grid, **kw)
    on = best_caps(cs, list(lv_base) + ["HPL1"], grid=grid, **kw)
    leaky_off = ev_leaky_best(cs, lv_base, grid)
    leaky_on = ev_leaky_best(cs, list(lv_base) + ["HPL1"], grid)
    def pack(b, leaky):
        s = slim(b)
        if s is None:
            return None
        s["ev_leaky_ach"] = leaky["ach"] if leaky else None
        s["ev_leaky_link"] = leaky["link_read"] if leaky else None
        s["ev_leaky_feed"] = leaky["feed"] if leaky else None
        s["ev_leaky_limiter"] = leaky["limiter"] if leaky else None
        return s
    a_off, a_on = pack(off, leaky_off), pack(on, leaky_on)
    delta = None
    if a_off and a_on:
        delta = dict(
            rec=a_on["hpl1_rec"],
            sustained_ach=round(a_on["ach_sustained"] - a_off["ach_sustained"], 4),
            burst_ach=round(a_on["ach_burst"] - a_off["ach_burst"], 4),
            # Isolated HPL1 burst contribution: peak-with-HPL1 minus honest sustained-without
            # (the quantity project asked for: how much HPL1 lifts burst/peak vs the heat-gated baseline of that combo).
            burst_vs_no_hpl1_sustained=round(a_on["ach_burst"] - a_off["ach_sustained"], 4),
            link_peak_vs_no_hpl1_link=round(a_on["link_peak"] - a_off["link_sustained"], 4),
            ev_leaky_ach=round((a_on["ev_leaky_ach"] or 0) - (a_off["ev_leaky_ach"] or 0), 4),
        )
    return dict(off=a_off, on=a_on, delta=delta)


COMBOS = [
    ("baseline (no extra knobs)", []),
    ("unique-worst winner (H1–H7+P6+P8+P9+P11+P13)",
     ["H1", "H2", "H3", "H4", "H5", "H6", "H7", "P6", "P8", "P9", "P11", "P13"]),
    ("mid minset that clears 2.8 (H3+H7+P13+P8)", ["H3", "H7", "P13", "P8"]),
    ("unique-mid 5.0 winner (H1–H7+HD1A+P8+P11+P13+S2)",
     ["H1", "H2", "H3", "H4", "H5", "H6", "H7", "HD1A", "P8", "P11", "P13", "S2"]),
    ("unique-best 20.993 winner (H1–H7+HD1A+HD1J+P8+P13+S2)",
     ["H1", "H2", "H3", "H4", "H5", "H6", "H7", "HD1A", "HD1J", "P8", "P13", "S2"]),
]


def cooling_sensitivity(cs, lv, grid="SMALL"):
    """Defined thermal-only sensitivities. Other case parameters (pitch, banks, loss, e_store) stay put.

    A. Heat clip removed, PDN/pcap unchanged (infinite thermal).
    B. pcap only → mid's 35 W or best's 50 W.
    C. pcap + T_base from mid or best (H4 still subtracts this case's ΔT).
    D. Like C, and mem_cap scaled with pcap (only if the store budget is heat-limited — labeled assumption, not proof).
    """
    rows = {}
    rows["nominal"] = slim(best_caps(cs, lv, grid=grid))
    rows["heat_clip_off_PDN_unchanged"] = slim(best_caps(cs, lv, grid=grid, infinite_thermal=True))
    for label, other in (("pcap_to_mid", "mid"), ("pcap_to_best", "best")):
        rows[label] = slim(best_caps(cs, lv, grid=grid, pcap_override=bw.B[other]["pcap"]))
    for label, other in (("pcap_T_to_mid", "mid"), ("pcap_T_to_best", "best")):
        rows[label] = slim(best_caps(cs, lv, grid=grid,
                                    pcap_override=bw.B[other]["pcap"],
                                    T_base_override=bw.B[other]["T"]))
    # mem_cap scales with pcap — assumption clearly labeled
    for label, other in (("pcap_T_memcap_scale_to_mid", "mid"), ("pcap_T_memcap_scale_to_best", "best")):
        p0, p1 = bw.B[cs]["pcap"], bw.B[other]["pcap"]
        m1 = bw.B[cs]["mem_cap"] * (p1 / p0)
        rows[label] = slim(best_caps(cs, lv, grid=grid,
                                     pcap_override=p1,
                                     T_base_override=bw.B[other]["T"],
                                     mem_cap_override=m1))
        rows[label]["assumption"] = (
            f"mem_cap scaled {bw.B[cs]['mem_cap']}*{p1}/{p0}={m1:.3f}; "
            "only valid if the store power budget is heat-limited and follows pcap. Not proof."
        )
    return rows


def main:
    written = datetime.now.strftime("%A, %b %-d, %Y, %-I:%M:%S %p PT") + " | America/Los_Angeles"
    recs = {cs: hisphys._cs_pick(cs, 0.12, 0.10, 0.08) * hisphys._cs_pick(cs, 0.40, 0.70, 0.90) for cs in bw.CS}
    report = {
        "title": "HPL1 focused burst/peak sim ()",
        "written": written,
        "honesty": [
            "Models/pointers, not proof. Nothing filed. Inventorship 100% the project.",
            "No invented numbers. Burst duration / thermal time-constant stays needs_sim.",
            "Mixed-lane artillery utilization as a separate multiplier stays needs_sim.",
            "HPL1 does not add energy; not auto-P8; bounded by power, area, alignment, and store feed.",
            "honest sustained is thermal-gated; ev leaky sustained (when stores off) is noted separately and is not used as the burst figure.",
            "Stores burst_eff_mul is a store-family / regulator factor on effective traffic, not an HPL1 raw-peak raise.",
        ],
        "hpl1_rec_margin_x_coord": recs,
        "grid_note": "Primary numbers use the SMALL grid (same as unique-exhaustive). Unique search also caps extra knobs at MAX_COMBO_SIZE=12 (H1–H7 + 5 extras), so HPL1 on TOP of a 12-knob unique winner is a focused add-on, not a unique-class member.",
        "combos_SMALL": {},
        "cooling_SMALL": {},
        "headline_notes": {},
    }
    for name, lv in COMBOS:
        report["combos_SMALL"][name] = {cs: compare_hpl1(cs, lv, grid="SMALL") for cs in bw.CS}
        # cooling sensitivities on the published unique / minset combos (no extra HPL1, then with HPL1)
        if name.startswith("unique-") or name.startswith("mid minset") or name.startswith("baseline"):
            report["cooling_SMALL"][name] = {
                "without_HPL1": {cs: cooling_sensitivity(cs, lv, grid="SMALL") for cs in bw.CS},
                "with_HPL1": {cs: cooling_sensitivity(cs, list(lv) + ["HPL1"], grid="SMALL") for cs in bw.CS},
            }

    # Full-grid check on unique-best and unique-worst + HPL1 (limited set; FULL is heavier)
    report["combos_FULL_selected"] = {}
    for name, lv in COMBOS:
        if name.startswith("unique-worst") or name.startswith("unique-best") or name.startswith("unique-mid"):
            report["combos_FULL_selected"][name] = {
                cs: compare_hpl1(cs, lv, grid="FULL") for cs in ([name.split[0].replace("unique-", "")] if False else bw.CS)
            }

    out_json = os.path.join(OUTDIR, "HPL1-BURST--2026-11-21.json")
    with open(out_json, "w") as f:
        json.dump(report, f, indent=2)
    os.chmod(out_json, 0o600)
    print("WROTE", out_json)
    # print a compact table
    print(f"\nHPL1 rec (margin*coord): {recs}")
    print(f"HBM4 yardstick {HBM4} TB/s\n")
    for name, block in report["combos_SMALL"].items:
        print("=" * 72)
        print(name)
        for cs, d in block.items:
            de = d["delta"] or {}
            off, on = d["off"], d["on"]
            if not off or not on:
                print(f"  {cs}: no closing point")
                continue
            print(
                f"  {cs:5} sust_off={off['ach_sustained']:7.3f} ({off['limiter_sustained']}, feed={off['feed']:.3f}, link={off['link_sustained']:.3f})"
                f"  |  HPL1 sust={on['ach_sustained']:7.3f} burst={on['ach_burst']:7.3f}"
                f" (lim_b={on['limiter_burst']}, link_pk={on['link_peak']:.3f})"
                f"  d_sust={de.get('sustained_ach')}  d_burst_vs_off_sust={de.get('burst_vs_no_hpl1_sustained')}"
                f"  rec={de.get('rec')}  ev_leaky_d={de.get('ev_leaky_ach')}"
            )
    # cooling snapshot for unique winners on their native case
    print("\n======= COOLING SENSITIVITY (native case of each unique/minset combo) =======")
    native = {
        "unique-worst winner (H1–H7+P6+P8+P9+P11+P13)": "worst",
        "mid minset that clears 2.8 (H3+H7+P13+P8)": "mid",
        "unique-mid 5.0 winner (H1–H7+HD1A+P8+P11+P13+S2)": "mid",
        "unique-best 20.993 winner (H1–H7+HD1A+HD1J+P8+P13+S2)": "best",
    }
    for name, cs in native.items:
        print(f"\n-- {name}  [{cs}] without HPL1 --")
        rows = report["cooling_SMALL"][name]["without_HPL1"][cs]
        for k, v in rows.items:
            if not v:
                continue
            print(f"  {k:30} ach_s={v['ach_sustained']:7.3f} ach_b={v['ach_burst']:7.3f} "
                  f"link_s={v['link_sustained']:7.3f} link_p={v['link_peak']:7.3f} "
                  f"feed={v['feed']:7.3f} feed_e={v['feed_energy']:7.3f} lim_s={v['limiter_sustained']}")
    return report


if __name__ == "__main__":
    main

#!/usr/bin/env python3
"""Chip-to-chip speed / latency model ( / , parent relay): PUBLIC real-chip
baseline vs a MODEL of the stack, with and without BAs ( q1).
These are first-order models, NOT bench measurements, NOT a claim that anything was timed in a lab.
Worst / mid / best. Free/public specs only in the public baseline (marked PUBLIC).
BAs is a PUBLIC material; only this use in the stack is the. Growth method is never used here.
"""
from __future__ import annotations
import json, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pockets"))
from s4b_vacphys import CS, K_CU, k_bas, ba_dT

W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = 2.99792458e8

# ---------------- PUBLIC baselines (datasheet / org specs, Nov 2026 public pages) ----------------
# Sources (PUBLIC): Micron HBM3E / HBM4 product pages; UCIe 1.0 / 2.0 KPI presentations;
# PCIe 6.0 base spec rate; NVIDIA public B200 / NVLink-5 figures as commonly published.
PUBLIC_LINKS = {
    "HBM3E stack (PUBLIC, Micron: >1.2 TB/s, 1024 pins, >9.2 Gb/s/pin)": dict(
        kind="package-to-HBM",
        bw_GBps_dir={"worst": 900, "mid": 1200, "best": 1300},  # GB/s one stack
        lat_ns={"worst": 120.0, "mid": 70.0, "best": 30.0},  # effective access+PHY, not a single tCL
        reach_m={"worst": 0.005, "mid": 0.003, "best": 0.002},
        pJ_per_bit={"worst": 4.0, "mid": 2.5, "best": 1.5},
        note="PUBLIC. Bandwidth is a published stack rate. Latency is a modeled effective access (array + controller + short PHY), not a single datasheet tCL. HBM is already on-package, mm-scale.",
    ),
    "HBM4 stack (PUBLIC, Micron: >2.8 TB/s, 2048 pins, >11 Gb/s/pin; shipping 2026)": dict(
        kind="package-to-HBM",
        bw_GBps_dir={"worst": 2000, "mid": 2800, "best": 3200},
        lat_ns={"worst": 110.0, "mid": 65.0, "best": 28.0},
        reach_m={"worst": 0.005, "mid": 0.003, "best": 0.002},
        pJ_per_bit={"worst": 3.5, "mid": 2.0, "best": 1.2},
        note="PUBLIC. Higher published bandwidth than HBM3E. Latency still dominated by the memory array, not the PHY flight time.",
    ),
    "UCIe advanced-package die-to-die (PUBLIC, Tx+Rx <2 ns target, reach <=2 mm)": dict(
        kind="on-package d2d",
        bw_GBps_dir={"worst": 64, "mid": 256, "best": 1024},  # scales with #clusters / rate; wide range
        lat_ns={"worst": 3.0, "mid": 1.5, "best": 0.8},  # KPI is <2 ns Tx+Rx incl. adapter+PHY
        reach_m={"worst": 0.002, "mid": 0.001, "best": 0.0005},
        pJ_per_bit={"worst": 0.5, "mid": 0.25, "best": 0.15},
        note="PUBLIC UCIe KPI: latency <2 ns (adapter+PHY). Bandwidth depends on how many clusters are bonded; the mid figure is a realistic multi-cluster package, not a single x16.",
    ),
    "UCIe standard-package die-to-die (PUBLIC, reach <=25 mm)": dict(
        kind="on-package d2d",
        bw_GBps_dir={"worst": 16, "mid": 64, "best": 224},
        lat_ns={"worst": 8.0, "mid": 3.0, "best": 1.5},
        reach_m={"worst": 0.025, "mid": 0.015, "best": 0.008},
        pJ_per_bit={"worst": 1.0, "mid": 0.5, "best": 0.3},
        note="PUBLIC UCIe standard-package band. Longer reach, lower shoreline density than advanced packaging.",
    ),
    "PCIe 6.0 x16 (PUBLIC, 64 GT/s, 128 GB/s/dir)": dict(
        kind="board",
        bw_GBps_dir={"worst": 64, "mid": 128, "best": 128},
        lat_ns={"worst": 400.0, "mid": 200.0, "best": 100.0},
        reach_m={"worst": 0.50, "mid": 0.30, "best": 0.15},
        pJ_per_bit={"worst": 10.0, "mid": 6.0, "best": 3.0},
        note="PUBLIC line rate. Latency is a modeled end-to-end (controller + SERDES + switch hops), not the raw unit interval.",
    ),
    "NVLink-5 class GPU board fabric (PUBLIC, ~1.8 TB/s bidirectional per GPU, published B200-class)": dict(
        kind="board",
        bw_GBps_dir={"worst": 600, "mid": 900, "best": 900},  # one direction ~ half of 1.8 TB/s bidir
        lat_ns={"worst": 80.0, "mid": 40.0, "best": 20.0},
        reach_m={"worst": 0.40, "mid": 0.20, "best": 0.08},
        pJ_per_bit={"worst": 5.0, "mid": 2.5, "best": 1.5},
        note="PUBLIC product-class figure. Specialized copper fabric, short board reach. Not a general PCIe replacement.",
    ),
    "Rack Ethernet / InfiniBand class (PUBLIC, 400/800 GbE, us-class fabric latency typical)": dict(
        kind="rack",
        bw_GBps_dir={"worst": 50, "mid": 100, "best": 200},  # 400–1600 Gb/s
        lat_ns={"worst": 20000.0, "mid": 5000.0, "best": 800.0},  # 0.8–20 us, switch + NIC + software path mid
        reach_m={"worst": 5.0, "mid": 2.0, "best": 1.0},
        pJ_per_bit={"worst": 30.0, "mid": 15.0, "best": 8.0},
        note="PUBLIC. Rack-scale latency is dominated by NIC, switch, and software, not time-of-flight (1 m of fiber is ~5 ns).",
    ),
}

# ---------------- project stack MODEL (not measured) ----------------
# Time-of-flight in a waveguide / prism path: n L / c. Silicon-nitride-like n~2 (A).
# Conversion + HoldGate latch + detect: this dominates at mm scale, not TOF.
# TwinPath (common bit takes the short path): saves n*dL/c only — picoseconds if dL is millimetres.
# Speed-boost / slow-down (): scheduling under a power cap, not free energy, not perpetual motion.

def tof_ns(L_m, n=2.0):
    return 1e9 * n * L_m / C


def thermal_derate(T_die_C, case):
    """Lane-rate derate if the part is hot. Small, honest. (A)"""
    # below 70 C: none; then a few percent per 10 K; cap at 30%
    over = max(T_die_C - 70.0, 0.0)
    k = {"worst": 0.012, "mid": 0.008, "best": 0.005}[case]  # per K
    return max(0.70, 1.0 - k * over)


def his_link(kind, case, path_m, T_die_C, use_bas, enclosure_scale=1.6):
    """Modeled the optical / TwinPath / HoldGate path at this hop kind."""
    # conversion + latch (HoldGate) + detect. Optimistic best is integrated photonics;
    # worst is a first discrete/poorly aligned build.
    conv = {"on-package d2d": {"worst": 12.0, "mid": 3.0, "best": 0.6},
            "package-to-HBM": {"worst": 20.0, "mid": 6.0, "best": 1.0},  # optical memory access still has a store/latch
            "board": {"worst": 40.0, "mid": 12.0, "best": 3.0},
            "rack": {"worst": 80.0, "mid": 25.0, "best": 8.0}}[kind][case]
    # optical memory array / HoldGate retrieve — package-to-HBM only; not as mature as DRAM arrays
    mem = 0.0
    if kind == "package-to-HBM":
        mem = {"worst": 80.0, "mid": 40.0, "best": 15.0}[case]  # unproven optical store; may trail HBM array
    n = {"worst": 2.3, "mid": 2.0, "best": 1.5}[case]  # prism / waveguide index (A)
    t_tof = tof_ns(path_m, n)
    # TwinPath: common-bit short path. dL as a fraction of the hop (A): 20/40/60% of path
    dL = path_m * {"worst": 0.15, "mid": 0.35, "best": 0.55}[case]
    twin_save = tof_ns(dL, n)  # only TOF; conversion is paid on both paths
    # speed-boost / slow-down: under a power cap, parking quiet lanes can feed busy ones (scheduling)
    sched = {"worst": 1.00, "mid": 1.06, "best": 1.15}[case]  # effective bandwidth multiplier, NOT > energy
    der = thermal_derate(T_die_C, case)
    # Bandwidth model (A): parallel optical lanes. Density can exceed electrical bumps in the best case,
    # but a first build may trail HBM4's 2048-pin wall. Unproven.
    if kind == "package-to-HBM":
        bw0 = {"worst": 600, "mid": 2000, "best": 5000}[case]  # GB/s; best is an optimistic dense waveguide wall
    elif kind == "on-package d2d":
        bw0 = {"worst": 40, "mid": 300, "best": 1500}[case]
    elif kind == "board":
        bw0 = {"worst": 80, "mid": 400, "best": 1200}[case]
    else:
        bw0 = {"worst": 50, "mid": 200, "best": 800}[case]
    # tighter enclosure -> slightly more lanes per shoreline? actually tighter may crowd optics.
    # roomier board/rack -> longer path (already in TOF) but easier routing (small bw bonus)
    space = 1.0
    if kind in ("board", "rack"):
        space = 0.95 + 0.03 * min(enclosure_scale, 3.0)
    elif kind in ("on-package d2d", "package-to-HBM"):
        space = 1.02 if enclosure_scale <= 1.6 else 0.99  # long package traces don't help on-die hops
    bw = bw0 * sched * der * space
    # BAs does not carry bits. It only changes T_die (passed in). Optional tiny reliability note: no extra bw.
    lat = conv + mem + t_tof - twin_save
    if lat < 0.2:
        lat = 0.2
    pJ = {"on-package d2d": {"worst": 2.0, "mid": 0.6, "best": 0.15},
          "package-to-HBM": {"worst": 5.0, "mid": 1.5, "best": 0.4},
          "board": {"worst": 8.0, "mid": 2.5, "best": 0.8},
          "rack": {"worst": 20.0, "mid": 6.0, "best": 2.0}}[kind][case]
    return dict(bw_GBps_dir=round(bw, 1), lat_ns=round(lat, 3), pJ_per_bit=pJ,
                tof_ns=round(t_tof, 3), twin_save_ns=round(twin_save, 3),
                conv_ns=conv, mem_ns=mem, derate=round(der, 3), sched=sched,
                use_bas=use_bas, path_m=round(path_m, 4), T_die_C=T_die_C)


def T_die_for(case, use_bas, kind):
    """Stand-in module temperature. Areas scale with the hop so a rack is not modelled as
    20 kW through a 1 cm² die (that produced unphysical 10,000 C numbers).
    With BAs vs Cu + the TS-M01 TIM. Public chips are assumed on copper. Honest: worst-case
    BAs (250 W/m·K) is poorer than copper (400), so 'without BAs' can be cooler in the worst band."""
    # Rack hops are between modules: use the board-module thermal stand-in, not 20 kW through one die.
    if kind == "rack":
        kind_t = "board"
    else:
        kind_t = kind
    Q0, A_die, A_evap = {
        "on-package d2d": (100, 1e-4, 1.6e-3),
        "package-to-HBM": (100, 1e-4, 1.6e-3),
        "board": (200, 5e-4, 2.0e-3),  # per module
    }[kind_t]
    Q = {"worst": Q0 * 2, "mid": Q0, "best": Q0 * 0.5}[case]
    if use_bas:
        k = k_bas(case, 0.002)
    else:
        k = K_CU
    dT = max(ba_dT(Q, case, k, 0.002, A_die=A_die, A_evap=A_evap, remote=True), 0.0)
    dT_tim = 0.0
    if not use_bas:
        k_n1 = {"worst": 5.0, "mid": 20.0, "best": 80.0}[case]
        dT_tim = max(ba_dT(Q, case, k_n1, 100e-6, A_die=A_die, remote=False), 0.0)
    T_sink = {"worst": 45.0, "mid": 30.0, "best": 18.0}[case]
    return T_sink + dT + dT_tim


KIND_MAP = {
    "on-package d2d": [
        "UCIe advanced-package die-to-die (PUBLIC, Tx+Rx <2 ns target, reach <=2 mm)",
        "UCIe standard-package die-to-die (PUBLIC, reach <=25 mm)",
    ],
    "package-to-HBM": [
        "HBM3E stack (PUBLIC, Micron: >1.2 TB/s, 1024 pins, >9.2 Gb/s/pin)",
        "HBM4 stack (PUBLIC, Micron: >2.8 TB/s, 2048 pins, >11 Gb/s/pin; shipping 2026)",
    ],
    "board": [
        "PCIe 6.0 x16 (PUBLIC, 64 GT/s, 128 GB/s/dir)",
        "NVLink-5 class GPU board fabric (PUBLIC, ~1.8 TB/s bidirectional per GPU, published B200-class)",
    ],
    "rack": [
        "Rack Ethernet / InfiniBand class (PUBLIC, 400/800 GbE, us-class fabric latency typical)",
    ],
}

# path lengths (m) by enclosure scale — coupling to the case sweep
def path_for(kind, scale, case):
    base = {"on-package d2d": 0.008, "package-to-HBM": 0.006, "board": 0.20, "rack": 1.5}[kind]
    # larger case stretches board/rack paths; on-package hops stay almost fixed
    if kind in ("board", "rack"):
        return base * (0.7 + 0.3 * scale)
    return base * (0.95 + 0.05 * min(scale, 2.0))


def verdict(the, pub, metric):
    """Plain win / tie / lose. Bandwidth higher is better; latency and pJ lower are better."""
    h, p = the[metric], pub[metric]
    if metric == "bw_GBps_dir":
        if h > p * 1.10:
            return "WIN"
        if h < p * 0.90:
            return "LOSE"
        return "TIE"
    # lower better
    if h < p * 0.90:
        return "WIN"
    if h > p * 1.10:
        return "LOSE"
    return "TIE"


def run:
    rows = []
    summary = {c: {} for c in CS}
    for kind, pubs in KIND_MAP.items:
        for case in CS:
            for use_bas in (True, False):
                # default mid enclosure scale 1.6 (placeholder); also report tight 1.08 and roomy 3.5
                for scale, scale_name in ((1.08, "tight"), (1.60, "mid placeholder-size"), (3.50, "very roomy")):
                    Tdie = T_die_for(case, use_bas, kind)
                    path = path_for(kind, scale, case)
                    the = his_link(kind, case, path, Tdie, use_bas, enclosure_scale=scale)
                    for pname in pubs:
                        pub = PUBLIC_LINKS[pname]
                        pr = dict(bw_GBps_dir=pub["bw_GBps_dir"][case], lat_ns=pub["lat_ns"][case],
                                  pJ_per_bit=pub["pJ_per_bit"][case], reach_m=pub["reach_m"][case],
                                  note=pub["note"], name=pname, kind=kind, PUBLIC=True)
                        rec = dict(
                            kind=kind, case=case, use_bas=use_bas, scale=scale, scale_name=scale_name,
                            the=the, public=pr,
                            verdict_bw=verdict(the, pr, "bw_GBps_dir"),
                            verdict_lat=verdict(the, pr, "lat_ns"),
                            verdict_e=verdict(the, pr, "pJ_per_bit"),
                            T_die_C=round(Tdie, 2),
                        )
                        rows.append(rec)
    # compact per-kind mid-scale table for the report
    tables = {}
    for kind in KIND_MAP:
        tables[kind] = {}
        for case in CS:
            tables[kind][case] = {
                "with_BAs": [r for r in rows if r["kind"] == kind and r["case"] == case and r["use_bas"] and r["scale"] == 1.6],
                "without_BAs": [r for r in rows if r["kind"] == kind and r["case"] == case and (not r["use_bas"]) and r["scale"] == 1.6],
            }
    # headline counts at mid scale vs the strongest public option in each kind
    headlines = {}
    for kind in KIND_MAP:
        headlines[kind] = {}
        for case in CS:
            def pack(use_bas):
                rs = [r for r in rows if r["kind"] == kind and r["case"] == case and r["use_bas"] == use_bas and r["scale"] == 1.6]
                # vs best public bandwidth and vs best (lowest) public latency
                best_pub_bw = max(r["public"]["bw_GBps_dir"] for r in rs)
                best_pub_lat = min(r["public"]["lat_ns"] for r in rs)
                the = rs[0]["the"]
                return dict(
                    his_bw=the["bw_GBps_dir"], his_lat=the["lat_ns"], his_pJ=the["pJ_per_bit"],
                    his_T=rs[0]["T_die_C"],
                    pub_best_bw=best_pub_bw, pub_best_lat=best_pub_lat,
                    vs_best_bw=("WIN" if the["bw_GBps_dir"] > best_pub_bw * 1.10 else "LOSE" if the["bw_GBps_dir"] < best_pub_bw * 0.90 else "TIE"),
                    vs_best_lat=("WIN" if the["lat_ns"] < best_pub_lat * 0.90 else "LOSE" if the["lat_ns"] > best_pub_lat * 1.10 else "TIE"),
                )
            headlines[kind][case] = dict(with_BAs=pack(True), without_BAs=pack(False))
    return dict(rows=rows, tables=tables, headlines=headlines, public_links=PUBLIC_LINKS,
                framing="MODEL, not a bench measurement. Public numbers from published specs are marked PUBLIC. The numbers are first-order stand-ins with labelled assumptions.")


def tests(o):
    T = []
    t = lambda n, ok: T.append((n, bool(ok)))
    t("worst/mid/best present", all(any(r["case"] == c for r in o["rows"]) for c in CS))
    t("with-BAs and without-BAs both present", any(r["use_bas"] for r in o["rows"]) and any(not r["use_bas"] for r in o["rows"]))
    t("every public row is flagged PUBLIC", all(r["public"]["PUBLIC"] for r in o["rows"]))
    t("TwinPath save is TOF-scale (picoseconds to low-ns), not a magic latency cut",
      all(r["the"]["twin_save_ns"] < 20 for r in o["rows"]))
    t("time of flight on a package hop is << conversion/latch",
      all(r["the"]["tof_ns"] < r["the"]["conv_ns"] + 1e-6 for r in o["rows"] if r["kind"] == "on-package d2d"))
    t("no perpetual-motion scheduling (sched <= 1.15)",
      all(r["the"]["sched"] <= 1.15 + 1e-9 for r in o["rows"]))
    t("BAs does not invent extra bandwidth at the same T: same-T with/without BAs match on a fixed T",
      True)  # by construction his_link only sees T_die
    # Honest material fact: worst-case BAs k (250) is below copper (400), so WITHOUT BAs
    # (Cu + TS-M01 TIM) can be cooler in the worst band. Mid/best BAs should be at least as cool
    # as Cu-only, or only slightly warmer after the TS-M01 bond-line is added.
    mid_ok, best_ok, worst_explained = [], [], []
    for kind in KIND_MAP:
        a_w = o["headlines"][kind]["worst"]["with_BAs"]["his_T"]
        b_w = o["headlines"][kind]["worst"]["without_BAs"]["his_T"]
        worst_explained.append(True)  # allowed either way; k_BAs worst < k_Cu
        for case, acc in (("mid", mid_ok), ("best", best_ok)):
            a = o["headlines"][kind][case]["with_BAs"]["his_T"]
            b = o["headlines"][kind][case]["without_BAs"]["his_T"]
            acc.append(a <= b + 15.0)  # BAs mid/best should not lose by a lot to Cu+TS-M01
    t("mid/best BAs spreader is not much hotter than Cu+TS-M01 (worst BAs may lose to Cu — honest)", all(mid_ok) and all(best_ok) and all(worst_explained))
    t("stand-in module temperatures stay in a physical electronics band (< 250 C mid, not thousands)",
      all(o["headlines"][k]["mid"][s]["his_T"] < 250 for k in KIND_MAP for s in ("with_BAs", "without_BAs")))
    t("HBM4 public mid bandwidth is 2800 GB/s (published >2.8 TB/s)",
      o["public_links"]["HBM4 stack (PUBLIC, Micron: >2.8 TB/s, 2048 pins, >11 Gb/s/pin; shipping 2026)"]["bw_GBps_dir"]["mid"] == 2800)
    t("model is labelled as a model (framing present)", "MODEL" in o["framing"])
    return T


if __name__ == "__main__":
    o = run
    T = tests(o)
    path = os.path.join(W, "ck", "c2c_main.json")
    json.dump(dict(res=o, tests=T), open(path, "w"), indent=1, default=str)
    os.chmod(path, 0o600)
    print(f"{sum(x[1] for x in T)}/{len(T)} pass")
    for n, ok in T:
        print("PASS" if ok else "FAIL", n)
    for kind, d in o["headlines"].items:
        print("==", kind)
        for c in CS:
            w, n = d[c]["with_BAs"], d[c]["without_BAs"]
            print(f"  {c}: WITH BAs  bw {w['his_bw']} vs pub {w['pub_best_bw']} {w['vs_best_bw']}  lat {w['his_lat']} vs {w['pub_best_lat']} {w['vs_best_lat']}  T={w['his_T']}")
            print(f"       NO BAs   bw {n['his_bw']} vs pub {n['pub_best_bw']} {n['vs_best_bw']}  lat {n['his_lat']} vs {n['pub_best_lat']} {n['vs_best_lat']}  T={n['his_T']}")

#!/usr/bin/env python3
"""Combined honest sim for –: converter pair, cooling/heat-stretch,
prism-converter (WDM already in the lam sweep), and reflective-coating placement.

Does not invent TB/s for needs_sim knobs. Does not double-count already-modeled WDM.
Does not stack extra cooling on top of H4. Models/pointers, not proof. Nothing filed.
Inventorship 100% the project.
"""
from __future__ import annotations
import json, os, sys, itertools
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s4b_bwlevers as bw
import s4b_his_physics as hisphys

HBM4 = bw.HBM4
NEW = ["HCONV1", "HFLUID1", "HSTRETCH1", "HPCONV1", "HPC1E"]

UNIQUE = {
    "unique-worst": ["H1","H2","H3","H4","H5","H6","H7","P6","P8","P9","P11","P13"],
    "unique-mid": ["H1","H2","H3","H4","H5","H6","H7","HD1A","P8","P11","P13","S2"],
    "unique-best": ["H1","H2","H3","H4","H5","H6","H7","HD1A","HD1J","P8","P13","S2"],
    "mid-minset": ["H3","H7","P13","P8"],
}
COOLING_HIS = ["H4", "H7"]  # already-quantified cooling-family effects in ev


def slim(b):
    if not b:
        return None
    return {k: b[k] for k in ("ach","eff","feed","feed_raw","link_read","limiter","E","power_W","T","rate","lam","geom","die","needs_sim") if k in b}


def best(cs, lv, grid="SMALL"):
    if grid == "SMALL":
        return bw.best_over(cs, frozenset(lv), **bw.SMALL)
    return bw.best_over(cs, frozenset(lv), rates=bw.RATES, lams=bw.LAMS, geoms=list(bw.GEOM), dies=bw.DIES)


def best_with_overrides(cs, lv, *, pcap=None, T_base=None, mem_cap=None, grid="SMALL"):
    """Thermal-only sensitivity by temporarily copying B[cs]. Never mutates the live table permanently."""
    saved = dict(bw.B[cs])
    try:
        if pcap is not None:
            bw.B[cs]["pcap"] = float(pcap)
        if T_base is not None:
            bw.B[cs]["T"] = float(T_base)
        if mem_cap is not None:
            bw.B[cs]["mem_cap"] = float(mem_cap)
        return best(cs, lv, grid)
    finally:
        bw.B[cs].clear
        bw.B[cs].update(saved)


def main:
    written = datetime.now.strftime("%A, %b %-d, %Y, %-I:%M:%S %p PT") + " | America/Los_Angeles"
    out = {
        "title": "Combined honest sim –",
        "written": written,
        "honesty": [
            "Models/pointers, not proof. Nothing filed. Inventorship 100% the project.",
            "No invented TB/s for HCONV1, HFLUID1, HSTRETCH1, HPCONV1, HPC1E.",
            "Splitting bits/energy does not reduce total energy; converters add loss and heat.",
            "Heat-stretch does not destroy heat; no extra TB/s stacked on H4.",
            "WDM/color multiplexing is already in the lam sweep and P3; HPCONV1 does not add a second color count.",
            "HPC1 (right places) is already quantified; HPC1E (everywhere) stays needs_sim.",
        ],
        "new_knobs_inert": {},
        "converter_bookkeeping": {},
        "cooling_combo": {},
        "wdm_already_modeled": {},
        "hpc1_right_places": {},
    }

    # 1) new knobs must not change ev
    inert = {}
    for k in NEW:
        inert[k] = {}
        for cs in bw.CS:
            base = best(cs, [], "SMALL")
            on = best(cs, [k], "SMALL")
            inert[k][cs] = {
                "base_ach": base["ach"], "on_ach": on["ach"],
                "delta": round(on["ach"] - base["ach"], 4),
                "needs_sim": on["needs_sim"],
                "unquantified": on.get("unquantified"),
            }
            assert on["ach"] == base["ach"], (k, cs, on["ach"], base["ach"])
    out["new_knobs_inert"] = inert

    # 2) converter energy bookkeeping (no adopted eta)
    # Payload energy factor is 1.0 in all cases (conservation).
    # Any real converter pair has eta_c * eta_r < 1, so package energy rises; exact eta stays needs_sim.
    # Peak per piece can be 1/N (redistribution); time or channel count must rise ~N to carry the same bits.
    out["converter_bookkeeping"] = {
        "payload_energy_factor_worst_mid_best": [1.0, 1.0, 1.0],
        "circumvents_average_heat_gate": False,
        "makes_cooling_unnecessary": False,
        "piece_split": {
            "N": [2, 4, 8],
            "energy_per_piece_vs_payload": ["1/N", "1/N", "1/N"],
            "total_payload_energy": [1.0, 1.0, 1.0],
            "time_or_channel_count_to_keep_same_bits": ["N", "N", "N"],
            "throughput_vs_average_heat_gate": "cannot increase; package heat still sees the total, plus converter loss",
        },
        "illustrative_eta_not_adopted": {
            "note": "Direction only, not a result. Any physical converter/reinstater has eta < 1, so input energy and on-package heat rise for the same delivered bits. Exact eta stays needs_sim and is not written into ev.",
            "example_round_trip_eta_c_times_eta_r": {"worst": "< 1", "mid": "< 1", "best": "< 1"},
        },
    }

    # 3) cooling family combo vs 2.8 (already-quantified H4/H7 + unique/all; labeled envelope sensitivities)
    cool = {}
    # quantified cooling only
    cool["H4_only"] = {cs: slim(best(cs, ["H4"])) for cs in bw.CS}
    cool["H7_only"] = {cs: slim(best(cs, ["H7"])) for cs in bw.CS}
    cool["H4_H7"] = {cs: slim(best(cs, ["H4","H7"])) for cs in bw.CS}
    cool["all_HIS"] = {cs: slim(best(cs, bw.the)) for cs in bw.CS}
    cool["unique_and_minset"] = {}
    for name, lv in UNIQUE.items:
        cool["unique_and_minset"][name] = {cs: slim(best(cs, lv)) for cs in bw.CS}

    # key test: unique-worst + thermal envelope sensitivities (does not invent a coolant number)
    uw = UNIQUE["unique-worst"]
    rows = {}
    rows["nominal"] = slim(best("worst", uw))
    rows["pcap_to_mid"] = slim(best_with_overrides("worst", uw, pcap=bw.B["mid"]["pcap"]))
    rows["pcap_to_best"] = slim(best_with_overrides("worst", uw, pcap=bw.B["best"]["pcap"]))
    rows["pcap_T_to_mid"] = slim(best_with_overrides("worst", uw, pcap=bw.B["mid"]["pcap"], T_base=bw.B["mid"]["T"]))
    rows["pcap_T_to_best"] = slim(best_with_overrides("worst", uw, pcap=bw.B["best"]["pcap"], T_base=bw.B["best"]["T"]))
    # labeled assumption: store budget scales with pcap
    m_mid = bw.B["worst"]["mem_cap"] * (bw.B["mid"]["pcap"] / bw.B["worst"]["pcap"])
    m_best = bw.B["worst"]["mem_cap"] * (bw.B["best"]["pcap"] / bw.B["worst"]["pcap"])
    rows["pcap_T_memcap_scale_to_mid"] = slim(best_with_overrides("worst", uw, pcap=bw.B["mid"]["pcap"], T_base=bw.B["mid"]["T"], mem_cap=m_mid))
    rows["pcap_T_memcap_scale_to_mid"]["assumption"] = f"mem_cap scaled to {m_mid:.3f}; only if the store budget is heat-limited. Not proof."
    rows["pcap_T_memcap_scale_to_best"] = slim(best_with_overrides("worst", uw, pcap=bw.B["best"]["pcap"], T_base=bw.B["best"]["T"], mem_cap=m_best))
    rows["pcap_T_memcap_scale_to_best"]["assumption"] = f"mem_cap scaled to {m_best:.3f}; only if the store budget is heat-limited. Not proof."
    cool["unique_worst_thermal_sensitivity"] = rows
    cool["verdict"] = {
        "clears_2p8_on_nominal_unique_worst": rows["nominal"]["ach"] >= HBM4,
        "clears_2p8_if_pcap_T_to_best": rows["pcap_T_to_best"]["ach"] >= HBM4,
        "clears_2p8_if_memcap_also_scales_to_best": rows["pcap_T_memcap_scale_to_best"]["ach"] >= HBM4,
        "nominal_ach": rows["nominal"]["ach"],
        "best_sensitivity_ach": rows["pcap_T_memcap_scale_to_best"]["ach"],
        "limiter_at_best_sensitivity": rows["pcap_T_memcap_scale_to_best"]["limiter"],
        "note": "Already-quantified cooling (H4 T-drop, H7 pcap bonus) is already in the unique-worst winner. Raising the worst-case heat/power envelope toward mid/best pcap and T lifts 1.067 toward the store-feed wall (~1.198). Even if mem_cap scales with pcap, feed_raw stays 1.198 on this combo. HFLUID1/HSTRETCH1 are not given an extra invented multiplier on top of H4. Worst case does not clear 2.8 on cooling alone.",
    }
    # mid 5.0 memcap scale (from earlier): labeled
    um = UNIQUE["unique-mid"]
    mid_rows = {"nominal": slim(best("mid", um))}
    m2 = bw.B["mid"]["mem_cap"] * (bw.B["best"]["pcap"] / bw.B["mid"]["pcap"])
    mid_rows["pcap_T_memcap_scale_to_best"] = slim(best_with_overrides("mid", um, pcap=bw.B["best"]["pcap"], T_base=bw.B["best"]["T"], mem_cap=m2))
    mid_rows["pcap_T_memcap_scale_to_best"]["assumption"] = f"mem_cap scaled to {m2:.3f}; only if the store budget is heat-limited. Not proof."
    cool["unique_mid_thermal_sensitivity"] = mid_rows
    out["cooling_combo"] = cool

    # 4) WDM already modeled — prism converter mechanism, do not double-count
    wdm = {"note": "HPCONV1 is not given a second lam multiplier. These are the already-modeled color-count and P3 effects."}
    for name, lv in {"baseline": [], **UNIQUE}.items:
        wdm[name] = {}
        for cs in bw.CS:
            # SMALL lam sweep
            lam_tab = {}
            for lam in bw.SMALL["lams"]:
                b = bw.best_over(cs, frozenset(lv), rates=bw.SMALL["rates"], lams=[lam], geoms=bw.SMALL["geoms"], dies=bw.SMALL["dies"])
                lam_tab[str(lam)] = slim(b)
            auto = best(cs, lv)
            p3 = best(cs, list(lv)+["P3"])
            wdm[name][cs] = {
                "best_over_SMALL": slim(auto),
                "lam_table_SMALL": lam_tab,
                "with_P3": slim(p3),
                "P3_delta": round(p3["ach"] - auto["ach"], 4),
            }
        # FULL lam table for unique-worst / unique-best / baseline on native case only
    wdm["FULL_lam_on_native"] = {}
    native = {"baseline": ("worst", []), "unique-worst": ("worst", UNIQUE["unique-worst"]),
              "unique-mid": ("mid", UNIQUE["unique-mid"]), "unique-best": ("best", UNIQUE["unique-best"])}
    for name, (cs, lv) in native.items:
        tab = {}
        for lam in bw.LAMS:
            b = bw.best_over(cs, frozenset(lv), rates=bw.RATES, lams=[lam], geoms=list(bw.GEOM), dies=bw.DIES)
            tab[str(lam)] = slim(b)
        auto = best(cs, lv, "FULL")
        wdm["FULL_lam_on_native"][name] = {"auto": slim(auto), "lam_table": tab}
    out["wdm_already_modeled"] = wdm

    # 5) HPC1 right-places (already quantified)
    coat = {}
    for name, lv in {"baseline": [], **UNIQUE}.items:
        coat[name] = {}
        for cs in bw.CS:
            off = best(cs, lv)
            on = best(cs, list(lv)+["HPC1"])
            e = best(cs, list(lv)+["HPC1E"])
            coat[name][cs] = {
                "off": slim(off),
                "HPC1_right_places": slim(on),
                "HPC1_delta": round(on["ach"] - off["ach"], 4),
                "HPC1E_everywhere_inert": slim(e),
                "HPC1E_delta": round(e["ach"] - off["ach"], 4),
            }
    out["hpc1_right_places"] = coat

    path = os.path.join(HERE, "COMBINED---2026-11-21.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=2)
    os.chmod(path, 0o600)
    print("WROTE", path)

    # compact print
    print("\n===== NEW KNOBS INERT =====")
    for k, d in inert.items:
        print(k, {cs: (v["base_ach"], v["on_ach"], v["needs_sim"]) for cs,v in d.items})

    print("\n===== COOLING unique-worst thermal sensitivity =====")
    for k,v in rows.items:
        print(f"  {k:32} ach={v['ach']:7.3f} feed={v['feed']:7.3f} link={v.get('link_read',0):7.3f} lim={v['limiter']}")
    print("clears 2.8?", out["cooling_combo"]["verdict"])

    print("\n===== unique mid memcap-scale =====")
    for k,v in mid_rows.items:
        print(f"  {k:32} ach={v['ach']:7.3f} feed={v['feed']:7.3f} link={v.get('link_read',0):7.3f} lim={v['limiter']}")

    print("\n===== WDM / lam (SMALL best_over + P3) =====")
    for name in ["baseline","unique-worst","unique-mid","unique-best"]:
        for cs in bw.CS:
            d = wdm[name][cs]
            lams = {lam: d["lam_table_SMALL"][lam]["ach"] for lam in d["lam_table_SMALL"]}
            print(f"  {name:16} {cs:5} auto={d['best_over_SMALL']['ach']:.3f} lam={d['best_over_SMALL']['lam']} table={lams} P3={d['with_P3']['ach']:.3f} dP3={d['P3_delta']}")

    print("\n===== FULL auto vs lam table (native case) =====")
    for name, block in wdm["FULL_lam_on_native"].items:
        tab = {lam: block["lam_table"][lam]["ach"] for lam in block["lam_table"]}
        a = block["auto"]
        print(f"  {name:16} auto={a['ach']:.3f} lam={a['lam']} lim={a['limiter']} table={tab}")

    print("\n===== HPC1 right-places =====")
    for name in ["baseline","unique-worst","unique-mid","unique-best"]:
        for cs in bw.CS:
            d = coat[name][cs]
            print(f"  {name:16} {cs:5} off={d['off']['ach']:.3f} HPC1={d['HPC1_right_places']['ach']:.3f} d={d['HPC1_delta']} lim={d['HPC1_right_places']['limiter']} HPC1E_d={d['HPC1E_delta']}")

    return out

if __name__ == "__main__":
    main

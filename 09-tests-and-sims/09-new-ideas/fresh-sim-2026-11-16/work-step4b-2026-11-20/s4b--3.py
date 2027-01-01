#!/usr/bin/env python3
"""All-states cooling super-sweep () + system-wide distributed cooling ().
No invented ev TB/s. Unsimmable stays needs_sim. Models/pointers, not proof.
"""
from __future__ import annotations
import json, os, sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s4b_bwlevers as bw

HBM4 = bw.HBM4
UW = ["H1","H2","H3","H4","H5","H6","H7","P6","P8","P9","P11","P13"]
UM = ["H1","H2","H3","H4","H5","H6","H7","HD1A","P8","P11","P13","S2"]
UB = ["H1","H2","H3","H4","H5","H6","H7","HD1A","HD1J","P8","P13","S2"]
COMBOS = {"unique-worst": (UW, "worst"), "unique-mid": (UM, "mid"), "unique-best": (UB, "best")}

INERT = ["HFLUID1","HSTRETCH1","HWAVE1","HGCOOL1","HPCM1","HSYSCOOL1",
         "PPCM1","PCASE1","PSYSCOOL1","HOW1","HAB","HS2"]
VEIN = ["HS2","HD1F","HD1J","HAB"]
COOL_HIS = ["H4","H7","HFLUID1","HSTRETCH1","HWAVE1","HGCOOL1","HPCM1","HSYSCOOL1","HS2","HD1F","HD1J","HAB"]


def slim(b):
    if not b:
        return None
    return {k: b[k] for k in ("ach","eff","feed","feed_raw","link_read","limiter","E","power_W","T","rate","lam","geom","die") if k in b}


def best(cs, lv):
    return bw.best_over(cs, frozenset(lv), **bw.SMALL)


def with_env(cs, lv, src=None, pcap=None, T=None, **extra):
    saved = dict(bw.B[cs])
    try:
        if src:
            bw.B[cs]["pcap"] = bw.B[src]["pcap"]
            bw.B[cs]["T"] = bw.B[src]["T"]
        if pcap is not None:
            bw.B[cs]["pcap"] = pcap
        if T is not None:
            bw.B[cs]["T"] = T
        for k, v in extra.items:
            bw.B[cs][k] = v
        return slim(best(cs, lv))
    finally:
        bw.B[cs].clear; bw.B[cs].update(saved)


def main:
    written = datetime.now.strftime("%A, %b %-d, %Y, %-I:%M:%S %p PT") + " | America/Los_Angeles"
    out = {"written": written, "inert": {}, "quantified": {}, "envelopes": {}, "veins": {}, "all_on": {}}

    # Inert / needs_sim knobs do not change ev ach
    for k in INERT + ["HSYSCOOL1","PSYSCOOL1"]:
        if k not in bw.LEV:
            continue
        rec = {}
        for name, (lv, cs) in COMBOS.items:
            base = best(cs, lv)
            on = best(cs, list(lv) + [k])
            rec[name] = {"base": base["ach"], "on": on["ach"], "delta": on["ach"] - base["ach"]}
        out["inert"][k] = rec

    # Quantified cooling-adjacent: H4, HD1J, HD1F, H7 already on unique
    for name, (lv, cs) in COMBOS.items:
        nom = best(cs, lv)
        rec = {"nominal": slim(nom)}
        rec["no_H4"] = slim(best(cs, [k for k in lv if k != "H4"]))
        rec["plus_HD1F"] = slim(best(cs, list(lv) + ["HD1F"]))
        rec["plus_HD1J"] = slim(best(cs, list(lv) + (["HD1J"] if "HD1J" not in lv else [])))
        rec["plus_HD1F_HD1J"] = slim(best(cs, list(dict.fromkeys(list(lv) + ["HD1F","HD1J"]))))
        rec["plus_HS2"] = slim(best(cs, list(lv) + ["HS2"]))
        rec["plus_HAB"] = slim(best(cs, list(lv) + ["HAB"]))
        rec["H4_delta_ach"] = nom["ach"] - rec["no_H4"]["ach"]
        rec["HD1J_delta_ach"] = rec["plus_HD1J"]["ach"] - nom["ach"]
        rec["HD1J_delta_feed"] = rec["plus_HD1J"]["feed"] - nom["feed"]
        out["quantified"][name] = rec

    # Labeled heat envelopes, alone and with vein access (HD1J) and system-wide knobs (inert)
    for name, (lv, cs) in COMBOS.items:
        nom = best(cs, lv)
        env = {"nominal": slim(nom)}
        for tag, src in (("like_mid_pcap_T", "mid"), ("like_best_pcap_T", "best")):
            env[tag] = with_env(cs, lv, src=src)
            env[tag + "_plus_HD1J"] = with_env(cs, list(dict.fromkeys(list(lv)+["HD1J"])), src=src)
            env[tag + "_plus_veins_and_sys"] = with_env(
                cs, list(dict.fromkeys(list(lv)+["HD1F","HD1J","HAB","HSYSCOOL1","HFLUID1","HWAVE1","HGCOOL1","HPCM1","PSYSCOOL1"])),
                src=src,
            )
            # labeled: heat envelope AND mem_cap scaled (only if someone assumes store budget is also heat-limited)
            saved = dict(bw.B[cs])
            try:
                bw.B[cs]["pcap"] = bw.B[src]["pcap"]
                bw.B[cs]["T"] = bw.B[src]["T"]
                # do not silently scale mem_cap into the main row; separate labeled
            finally:
                bw.B[cs].clear; bw.B[cs].update(saved)
            if src == "best":
                env["like_best_AND_mem_cap_scaled_to_best_labeled"] = with_env(
                    cs, lv, src="best", mem_cap=bw.B["best"]["mem_cap"]
                )
                env["like_best_AND_mem_cap_scaled_to_best_plus_HD1J_labeled"] = with_env(
                    cs, list(dict.fromkeys(list(lv)+["HD1J"])), src="best", mem_cap=bw.B["best"]["mem_cap"]
                )
        env["clears_2p8_nominal"] = nom["ach"] >= HBM4
        env["clears_2p8_best_envelope"] = env["like_best_pcap_T"]["ach"] >= HBM4
        env["clears_2p8_best_envelope_plus_HD1J"] = env["like_best_pcap_T_plus_HD1J"]["ach"] >= HBM4
        out["envelopes"][name] = env

    # Vein-focused summary numbers
    out["veins"] = {
        "honesty": (
            "HD1J is already-modeled extra parallel access paths (tree/vein geometry as *feed/access*, not a heat-transfer coefficient). "
            "HS2/HAB/HSYSCOOL1/HFLUID1 are needs_sim or can hurt when forced on. Vein *coolant* channels stay needs_sim for HTC; "
            "no invented Nu. Even with a generous heat envelope plus HD1J, unique-worst remains under 2.8."
        )
    }

    # Turning every cooling-related the knob on (can hurt; not "the right combo")
    for name, (lv, cs) in COMBOS.items:
        nom = best(cs, lv)
        allc = best(cs, list(dict.fromkeys(list(lv) + COOL_HIS)))
        out["all_on"][name] = {
            "nominal": slim(nom),
            "all_cooling_related_on": slim(allc),
            "delta": allc["ach"] - nom["ach"],
            "note": "Turning every cooling-related knob on is not the right combo; some add loss or store-energy overhead.",
        }

    # Public already in unique winners
    out["public_already_in_unique"] = {
        "unique-worst": [k for k in UW if k in bw.LEV and str(bw.LEV[k][1]).upper.startswith("PUB") or k in ("P6","P8","P9","P11","P13")],
        "note": "Unique SMALL winners already mix the with public-direction knobs. New public extras are needs_sim and do not change ev headlines.",
    }

    path = os.path.join(HERE, "COMBINED---2026-11-21.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=2)
    os.chmod(path, 0o600)
    print("WROTE", path)

    def sh(tag, r):
        if not r:
            print(" ", tag, "none"); return
        print(f"  {tag}: ach={r['ach']:.3f} feed={r['feed']:.3f} link={r.get('link_read',0):.3f} lim={r['limiter']} T={r.get('T')} P={r.get('power_W')}")

    print("\n===== INERT (expect delta 0 except HS2 which may hurt) =====")
    for k, rec in out["inert"].items:
        print(k, {n: (v["base"], v["on"], v["delta"]) for n,v in rec.items})

    print("\n===== QUANTIFIED =====")
    for name in ("unique-worst","unique-mid","unique-best"):
        q = out["quantified"][name]
        print(f"-- {name} H4_d={q['H4_delta_ach']:.3f} HD1J_dach={q['HD1J_delta_ach']:.3f} HD1J_dfeed={q['HD1J_delta_feed']:.3f} --")
        sh("nom", q["nominal"]); sh("noH4", q["no_H4"]); sh("+HD1J", q["plus_HD1J"]); sh("+HS2", q["plus_HS2"])

    print("\n===== ENVELOPES =====")
    for name in ("unique-worst","unique-mid","unique-best"):
        e = out["envelopes"][name]
        print(f"-- {name} clear_nom={e['clears_2p8_nominal']} clear_best={e['clears_2p8_best_envelope']} clear_best+HD1J={e['clears_2p8_best_envelope_plus_HD1J']} --")
        sh("nom", e["nominal"])
        sh("~mid", e["like_mid_pcap_T"])
        sh("~best", e["like_best_pcap_T"])
        sh("~best+HD1J", e["like_best_pcap_T_plus_HD1J"])
        sh("~best+veins+sys", e["like_best_pcap_T_plus_veins_and_sys"])
        sh("labeled mem_cap+best", e.get("like_best_AND_mem_cap_scaled_to_best_labeled"))
        sh("labeled mem_cap+best+HD1J", e.get("like_best_AND_mem_cap_scaled_to_best_plus_HD1J_labeled"))

    print("\n===== ALL COOLING-RELATED ON =====")
    for name, d in out["all_on"].items:
        print(name, "nom", d["nominal"]["ach"], "all_on", d["all_cooling_related_on"]["ach"], "d", d["delta"])

if __name__ == "__main__":
    main

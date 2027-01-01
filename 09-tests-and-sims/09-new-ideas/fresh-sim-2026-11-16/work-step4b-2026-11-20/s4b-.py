#!/usr/bin/env python3
"""Focused honest sim  (PCM gate-encasement / melt-refreeze buffer)
and  (public components included, marked PUBLIC).
No invented ev TB/s. Models/pointers, not proof.
HPCM1/PPCM1/PCASE1 are needs_sim in ev — published headlines must not change.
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
COMBOS = {"unique-worst": UW, "unique-mid": UM, "unique-best": UB, "baseline": []}


def slim(b):
    if not b:
        return None
    return {k: b[k] for k in ("ach","eff","feed","feed_raw","link_read","limiter","E","power_W","T","rate","lam","geom","die") if k in b}


def best(cs, lv):
    return bw.best_over(cs, frozenset(lv), **bw.SMALL)


def main:
    written = datetime.now.strftime("%A, %b %-d, %Y, %-I:%M:%S %p PT") + " | America/Los_Angeles"
    out = {"written": written, "inert": {}, "sustained": {}, "burst_heat_buffered": {}, "duty_cycle": {}, "public_included": {}}

    for k in ("HPCM1", "PPCM1", "PCASE1"):
        out["inert"][k] = {cs: {"base": best(cs, [])["ach"], "on": best(cs, [k])["ach"]} for cs in bw.CS}
        for cs in bw.CS:
            assert out["inert"][k][cs]["base"] == out["inert"][k][cs]["on"], (k, cs)

    # Public knobs already on unique winners (combo already includes public + the)
    out["public_included"] = {
        "note": "The unique SMALL winners already mix the knobs with PUBLIC / PUBLIC-direction / engineering knobs. New PPCM1 and PCASE1 are marked PUBLIC, needs_sim, and inert in ev, so they do not change published headlines. Baseline pcap/T already stand in for public package cooling. Adding public PCM/casing levers therefore adds no new ev TB/s.",
        "unique_winner_public_or_public_direction_knobs": {
            "unique-worst": [k for k in UW if k in bw.LEV and bw.LEV[k][1] != "the"],
            "unique-mid": [k for k in UM if k in bw.LEV and bw.LEV[k][1] != "the"],
            "unique-best": [k for k in UB if k in bw.LEV and bw.LEV[k][1] != "the"],
        },
        "new_public_extras": list(bw.PUBLIC_COMBO_EXTRA),
        "origins": {k: bw.LEV[k][1] for k in list(bw.PUBLIC_COMBO_EXTRA) + ["P6","P8","P9","P11","P13"]},
    }

    # Sustained: PCM on unique winners — unchanged (inert). Explicit record.
    for name, lv in COMBOS.items:
        out["sustained"][name] = {}
        for cs in bw.CS:
            nom = best(cs, lv)
            with_pcm = best(cs, list(lv) + ["HPCM1", "PPCM1", "PCASE1"])
            out["sustained"][name][cs] = {
                "nominal": slim(nom),
                "with_pcm_and_public_case": slim(with_pcm),
                "delta_ach": with_pcm["ach"] - nom["ach"],
                "clears_2p8_sustained": nom["ach"] >= HBM4,
            }

    # Burst: if the PCM fully buffers package heat until it saturates (labeled, not proof;
    # duration needs_sim), the thermal pcap can look like a higher envelope for the burst only.
    # We do NOT invent a duration or a latent-heat capacity. Two labeled bounds:
    #  (1) heat buffered enough to look like mid or best pcap/T — same envelope used earlier;
    #      unique-worst still hits store-feed.
    #  (2) HPL1 electrical peak already measured (not a PCM number; shown for comparison).
    # After the buffer saturates, you are back at the sustained number.
    burst = {}
    for name, lv in COMBOS.items:
        burst[name] = {}
        for cs in bw.CS:
            nom = best(cs, lv)
            env = {}
            for tag, src in (("like_mid_pcap_T", "mid"), ("like_best_pcap_T", "best")):
                saved = dict(bw.B[cs])
                try:
                    bw.B[cs]["pcap"] = bw.B[src]["pcap"]
                    bw.B[cs]["T"] = bw.B[src]["T"]
                    env[tag] = slim(best(cs, lv))
                finally:
                    bw.B[cs].clear; bw.B[cs].update(saved)
            hpl = best(cs, list(lv) + (["HPL1"] if "HPL1" not in lv else []))
            burst[name][cs] = {
                "sustained": slim(nom),
                "if_burst_heat_buffered_like_mid_envelope": env["like_mid_pcap_T"],
                "if_burst_heat_buffered_like_best_envelope": env["like_best_pcap_T"],
                "HPL1_electrical_peak_ev_ach": hpl["ach"],
                "HPL1_electrical_peak_link": hpl["link_read"],
                "HPL1_electrical_peak_feed": hpl["feed"],
                "note": "Labeled burst bound only: PCM can delay the temperature rise until the fill is melted. After saturation, throughput returns to the sustained number. Duration and fill mass stay needs_sim. Unique-worst still meets the store-feed wall (~1.198) if only heat is buffered. Applying a mid envelope onto unique-best is a downgrade, not a gain.",
            }
    out["burst_heat_buffered"] = burst

    # Duty cycle: average heat must still be removed. Labeled bound: during the ON window,
    # pcap_on = pcap / duty (so average heat = original pcap), T unchanged, ignoring refreeze
    # energy (refreeze costs extra, so the real net is worse than this bound). Bounded by feed/lanes.
    # duty=1 is sustained (no improvement).
    duty = {}
    for name, lv in COMBOS.items:
        duty[name] = {}
        for cs in bw.CS:
            nom = best(cs, lv)
            rows = []
            for d in (1.0, 0.5, 0.25, 0.10):
                saved = dict(bw.B[cs])
                try:
                    bw.B[cs]["pcap"] = saved["pcap"] / d
                    r = slim(best(cs, lv))
                    r["duty"] = d
                    r["assumption"] = (
                        f"ON-window pcap = base_pcap/{d} so average heat equals the current cooling cap. "
                        "Ignores refreeze energy (real net is worse). Duration must fit the unsaturating buffer (needs_sim). Not proof."
                    )
                    r["clears_2p8_peak"] = r["ach"] >= HBM4
                    r["clears_2p8_average"] = (r["ach"] * d) >= HBM4 if d < 1 else r["ach"] >= HBM4
                    r["average_ach_if_scaled"] = r["ach"] * d  # only meaningful if the on-window ach is used as peak
                finally:
                    bw.B[cs].clear; bw.B[cs].update(saved)
                rows.append(r)
            duty[name][cs] = {"sustained": slim(nom), "duties": rows}
    out["duty_cycle"] = duty

    path = os.path.join(HERE, "COMBINED---2026-11-21.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=2)
    os.chmod(path, 0o600)
    print("WROTE", path)

    def sh(tag, r):
        if not r:
            print(" ", tag, "none"); return
        print(f"  {tag}: ach={r['ach']:.3f} feed={r['feed']:.3f} link={r.get('link_read',0):.3f} lim={r['limiter']}")

    print("\n===== SUSTAINED (PCM+public inert) =====")
    for name, cs in (("unique-worst","worst"),("unique-mid","mid"),("unique-best","best")):
        d = out["sustained"][name][cs]
        print(f"-- {name} {cs} delta={d['delta_ach']} clears={d['clears_2p8_sustained']} --")
        sh("nominal", d["nominal"])
        sh("with PCM+public", d["with_pcm_and_public_case"])

    print("\n===== BURST (labeled heat-buffered envelopes) =====")
    for name, cs in (("unique-worst","worst"),("unique-mid","mid"),("unique-best","best")):
        d = burst[name][cs]
        print(f"-- {name} {cs} --")
        sh("sustained", d["sustained"])
        sh("burst~mid env", d["if_burst_heat_buffered_like_mid_envelope"])
        sh("burst~best env", d["if_burst_heat_buffered_like_best_envelope"])
        print(f"  HPL1 ev ach={d['HPL1_electrical_peak_ev_ach']} link={d['HPL1_electrical_peak_link']} feed={d['HPL1_electrical_peak_feed']}")

    print("\n===== DUTY CYCLE (labeled; refreeze cost ignored so this is an UPPER bound) =====")
    for name, cs in (("unique-worst","worst"),("unique-mid","mid"),("unique-best","best")):
        print(f"-- {name} {cs} --")
        for r in duty[name][cs]["duties"]:
            print(f"  duty={r['duty']}: peak_ach={r['ach']:.3f} feed={r['feed']:.3f} lim={r['limiter']} avg_if_scaled={r['average_ach_if_scaled']:.3f} clear_peak={r['clears_2p8_peak']} clear_avg={r['clears_2p8_average']}")

    print("\n===== PUBLIC ON UNIQUE WINNERS =====")
    print(out["public_included"]["unique_winner_public_or_public_direction_knobs"])

if __name__ == "__main__":
    main

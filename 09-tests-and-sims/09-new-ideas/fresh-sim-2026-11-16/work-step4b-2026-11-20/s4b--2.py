#!/usr/bin/env python3
"""Focused honest sim  (point-cooling at gate + dual-side boost) and
 (3D stacked/nested lanes). No invented ev() TB/s. Models/pointers, not proof.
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


def override(cs, **kw):
    saved = dict(bw.B[cs])
    try:
        for k, v in kw.items():
            bw.B[cs][k] = v
        yield
    finally:
        bw.B[cs].clear()
        bw.B[cs].update(saved)


def main():
    written = datetime.now().strftime("%A, %b %-d, %Y, %-I:%M:%S %p PT") + " | America/Los_Angeles"
    out = {"written": written, "inert": {}, "point_cool": {}, "stacks": {}}

    for k in ("HGCOOL1", "HLANE2"):
        out["inert"][k] = {cs: {"base": best(cs, [])["ach"], "on": best(cs, [k])["ach"]} for cs in bw.CS}
        for cs in bw.CS:
            assert out["inert"][k][cs]["base"] == out["inert"][k][cs]["on"]

    # ---  point cooling + max feed + dual-side (burst vs sustained) ---
    pc = {}
    for name, lv in COMBOS.items():
        pc[name] = {}
        for cs in bw.CS:
            nom = best(cs, lv)
            # labeled: if intense local cooling justified mid/best heat envelope (not an adopted Nu)
            env = {}
            for tag, src in (("like_mid_pcap_T", "mid"), ("like_best_pcap_T", "best")):
                saved = dict(bw.B[cs])
                try:
                    bw.B[cs]["pcap"] = bw.B[src]["pcap"]
                    bw.B[cs]["T"] = bw.B[src]["T"]
                    env[tag] = slim(best(cs, lv))
                finally:
                    bw.B[cs].clear(); bw.B[cs].update(saved)
            # labeled: point cooling (best envelope) PLUS feed as much as possible (2x banks, 2x width)
            saved = dict(bw.B[cs])
            try:
                bw.B[cs]["pcap"] = bw.B["best"]["pcap"]
                bw.B[cs]["T"] = bw.B["best"]["T"]
                bw.B[cs]["banks"] = int(round(saved["banks"] * 2))
                bw.B[cs]["width"] = saved["width"] * 2
                both = slim(best(cs, lv))
                both["assumption"] = "best pcap+T envelope (lab, not adopted) AND 2x banks and 2x post width (more interface area, not free). Not proof."
            finally:
                bw.B[cs].clear(); bw.B[cs].update(saved)
            # dual-side boost as already-modeled HPL1 (sustained vs burst)
            burst = best(cs, list(lv) + (["HPL1"] if "HPL1" not in lv else []))
            # honest burst using electrical peak: we already know ev leaks HPL1 into sustained when stores off.
            # Report ev HPL1 as the electrical-peak number (see  burst writeup) and state sustained stays thermal-gated.
            pc[name][cs] = {
                "nominal": slim(nom),
                "point_cool_envelope": env,
                "point_cool_plus_max_feed_labeled": both,
                "HPL1_on_ev_ach": burst["ach"],
                "HPL1_on_ev_link": burst["link_read"],
                "HPL1_on_ev_feed": burst["feed"],
                "HPL1_note": "HPL1 is already-modeled volley/peak headroom. In steady state it does not raise thermal-gated sustained throughput. Faster sides do not compensate a serial gate in steady state.",
            }
    out["point_cool"] = pc

    # ---  stacks ---
    st = {}
    for name, lv in COMBOS.items():
        st[name] = {}
        for cs in bw.CS:
            nom = best(cs, lv)
            rows = []
            for n in (2, 4, 8):
                # same pcap: more channels, same heat — if already power or feed limited, ach unchanged
                if nom["limiter"] in ("link power", "store feed"):
                    same = nom["ach"]
                    same_note = f"already {nom['limiter']}; more stacked channels on the same heat/feed budget do not raise sustained ach; stacking also concentrates heat vertically"
                else:
                    same = nom["ach"]
                    same_note = "lanes/density might be helped by stacking until power or feed binds; no invented lift assigned"
                # cooling scales with N (pcap * N), feed does not — then ach rises toward feed
                saved = dict(bw.B[cs])
                try:
                    bw.B[cs]["pcap"] = saved["pcap"] * n
                    cool = slim(best(cs, lv))
                finally:
                    bw.B[cs].clear(); bw.B[cs].update(saved)
                # cooling AND store layers/feed scale with N (like more H3-style stacks). Energy cap also needs mem_cap scale or it binds.
                saved = dict(bw.B[cs])
                try:
                    bw.B[cs]["pcap"] = saved["pcap"] * n
                    # H3 already doubles layers; additional *n on banks is a labeled extra stack of the store interface
                    bw.B[cs]["banks"] = int(round(saved["banks"] * n))
                    bw.B[cs]["mem_cap"] = saved["mem_cap"] * n  # only if each stacked store has its own heat/energy budget
                    both = slim(best(cs, lv))
                    both["assumption"] = f"pcap, banks, and mem_cap all *{n} — cooling and store budget scale with the stack. Labeled, not proof. Volumetric heat still has to be removed."
                finally:
                    bw.B[cs].clear(); bw.B[cs].update(saved)
                rows.append({
                    "stack_depth": n,
                    "same_pcap_ach": same,
                    "same_pcap_note": same_note,
                    "cooling_scales_feed_does_not": slim(cool) if isinstance(cool, dict) or cool is None else cool,
                    "cooling_and_feed_scale_labeled": both,
                    "clears_2p8_same_pcap": same >= HBM4,
                    "clears_2p8_cool_only": (cool["ach"] >= HBM4) if cool else False,
                    "clears_2p8_cool_and_feed": (both["ach"] >= HBM4) if both else False,
                })
            st[name][cs] = {"nominal": slim(nom), "depths": rows}
    out["stacks"] = st

    path = os.path.join(HERE, "COMBINED---2026-11-21.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=2)
    os.chmod(path, 0o600)
    print("WROTE", path)

    def sh(tag, r):
        if not r:
            print(" ", tag, "none"); return
        print(f"  {tag}: ach={r['ach']:.3f} feed={r['feed']:.3f} link={r.get('link_read',0):.3f} lim={r['limiter']}")

    print("\n===== POINT COOL + FEED + BOOST =====")
    for name, cs in (("unique-worst","worst"),("unique-mid","mid"),("unique-best","best")):
        d = pc[name][cs]
        print(f"-- {name} {cs} --")
        sh("nominal", d["nominal"])
        sh("cool~mid", d["point_cool_envelope"]["like_mid_pcap_T"])
        sh("cool~best", d["point_cool_envelope"]["like_best_pcap_T"])
        sh("cool~best + 2x feed", d["point_cool_plus_max_feed_labeled"])
        print(f"  HPL1 ev ach={d['HPL1_on_ev_ach']} link={d['HPL1_on_ev_link']} feed={d['HPL1_on_ev_feed']}")

    print("\n===== STACKS =====")
    for name, cs in (("unique-worst","worst"),("unique-mid","mid"),("unique-best","best")):
        d = st[name][cs]
        print(f"-- {name} {cs} nominal ach={d['nominal']['ach']} lim={d['nominal']['limiter']} --")
        for r in d["depths"]:
            c = r["cooling_scales_feed_does_not"]
            b = r["cooling_and_feed_scale_labeled"]
            print(f"  N={r['stack_depth']} same_pcap={r['same_pcap_ach']}  cool_scale ach={c['ach'] if c else None} feed={c['feed'] if c else None} lim={c['limiter'] if c else None}  cool+feed ach={b['ach'] if b else None} feed={b['feed'] if b else None} lim={b['limiter'] if b else None}  clear_same={r['clears_2p8_same_pcap']} clear_cool={r['clears_2p8_cool_only']} clear_both={r['clears_2p8_cool_and_feed']}")

if __name__ == "__main__":
    main()

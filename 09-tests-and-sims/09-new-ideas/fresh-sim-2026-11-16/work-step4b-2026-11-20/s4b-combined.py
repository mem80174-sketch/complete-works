#!/usr/bin/env python3
"""Combined honest sim –: reversed lanes, gate geometry/multi-gate,
and wave/viscosity oscillatory flow.

H* new knobs stay needs_sim in ev() (no invented TB/s). Sweeps use already-modeled
axes plus labeled sensitivities. Models/pointers, not proof. Nothing filed.
Inventorship 100% the project.
"""
from __future__ import annotations
import json, os, sys, copy
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s4b_bwlevers as bw

HBM4 = bw.HBM4
NEW = ["HLANE1", "HGATE1", "HWAVE1"]
UNIQUE = {
    "baseline": [],
    "unique-worst": ["H1","H2","H3","H4","H5","H6","H7","P6","P8","P9","P11","P13"],
    "unique-mid": ["H1","H2","H3","H4","H5","H6","H7","HD1A","P8","P11","P13","S2"],
    "unique-best": ["H1","H2","H3","H4","H5","H6","H7","HD1A","HD1J","P8","P13","S2"],
    "mid-minset": ["H3","H7","P13","P8"],
}
RATES_SW = [16, 32, 64, 128, 200]
WIDTH_MUL = [0.5, 1.0, 2.0, 4.0]
BANK_MUL = [0.5, 1.0, 2.0]
N_GATES = [1, 2, 4, 8]


def slim(b):
    if not b:
        return None
    return {k: b[k] for k in ("ach","eff","feed","feed_raw","link_read","limiter","E","power_W","T","rate","lam","geom","die","lanes","guides","needs_sim") if k in b}


def best(cs, lv, *, rates=None, lams=None, geoms=None, dies=None):
    kw = dict(bw.SMALL)
    if rates is not None:
        kw["rates"] = rates
    if lams is not None:
        kw["lams"] = lams
    if geoms is not None:
        kw["geoms"] = geoms
    if dies is not None:
        kw["dies"] = dies
    return bw.best_over(cs, frozenset(lv), **kw)


def with_B(cs, **overrides):
    saved = dict(bw.B[cs])
    try:
        for k, v in overrides.items():
            bw.B[cs][k] = v
        yield
    finally:
        bw.B[cs].clear()
        bw.B[cs].update(saved)


def main():
    written = datetime.now().strftime("%A, %b %-d, %Y, %-I:%M:%S %p PT") + " | America/Los_Angeles"
    out = {"title": "Combined honest sim –", "written": written, "new_knobs_inert": {}, "lanes": {}, "gates": {}, "waves": {}}

    # 1) new knobs inert
    for k in NEW + ["HOW1"]:
        out["new_knobs_inert"][k] = {}
        for cs in bw.CS:
            base = best(cs, [])
            on = best(cs, [k])
            out["new_knobs_inert"][k][cs] = {
                "base_ach": base["ach"], "on_ach": on["ach"],
                "delta": round(on["ach"] - base["ach"], 4),
                "needs_sim": on["needs_sim"],
            }
            assert on["ach"] == base["ach"], (k, cs, on["ach"], base["ach"])

    # 2) LANE sweep: pre-gate rate × P8 × post width_mul × bank_mul
    # Post multipliers are labeled sensitivities (area/energy still apply), not a free interface.
    lanes = {}
    for name, base_lv in UNIQUE.items():
        lanes[name] = {}
        for cs in bw.CS:
            rows = []
            best_row = None
            for rate in RATES_SW:
                for use_p8 in (False, True):
                    if use_p8 and rate > 32:
                        continue  # P8 only applies at <=32
                    lv = [x for x in base_lv if x != "P8"]
                    if use_p8:
                        lv.append("P8")
                    for wm in WIDTH_MUL:
                        for bm in BANK_MUL:
                            w0, b0 = bw.B[cs]["width"], bw.B[cs]["banks"]
                            saved = dict(bw.B[cs])
                            try:
                                bw.B[cs]["width"] = w0 * wm
                                bw.B[cs]["banks"] = max(1, int(round(b0 * bm)))
                                r = best(cs, lv, rates=[rate])
                            finally:
                                bw.B[cs].clear(); bw.B[cs].update(saved)
                            if not r:
                                continue
                            rec = slim(r)
                            rec.update({
                                "pre_rate": rate, "P8": use_p8,
                                "post_width_mul": wm, "post_bank_mul": bm,
                                "post_width": w0 * wm,
                                "family": ("reversed" if (rate >= 64 and wm >= 2.0)
                                           else ("conventional" if (rate <= 32 and use_p8 and wm <= 1.0)
                                                 else "mixed")),
                            })
                            # local-density pointers only (not TB/s)
                            rec["post_interface_units"] = (w0 * wm) * max(1, int(round(b0 * bm)))
                            rec["power_per_post_unit"] = round(r["power_W"] / max(rec["post_interface_units"], 1e-9), 6)
                            rows.append(rec)
                            key = (r["ach"], r["feed"], r["link_read"])
                            if best_row is None or key > (best_row["ach"], best_row["feed"], best_row["link_read"]):
                                best_row = rec
            nom = slim(best(cs, base_lv))
            # best among reversed-family rows
            rev = [x for x in rows if x["family"] == "reversed"]
            conv = [x for x in rows if x["family"] == "conventional"]
            def top(xs):
                return max(xs, key=lambda x: (x["ach"], x["feed"], x["link_read"])) if xs else None
            lanes[name][cs] = {
                "nominal": nom,
                "best_in_sweep": best_row,
                "best_reversed_family": top(rev),
                "best_conventional_family": top(conv),
                "n_ok": len(rows),
                "clears_2p8_in_sweep": bool(best_row and best_row["ach"] >= HBM4),
            }
    out["lanes"] = lanes

    # 3) GATE shape/size and multi-gate
    gates = {"shape_and_die": {}, "multi_gate": {}}
    all_geoms = list(bw.GEOM)
    for name, lv in UNIQUE.items():
        gates["shape_and_die"][name] = {}
        for cs in bw.CS:
            by_geom = {}
            bestg = None
            for g in all_geoms:
                r = best(cs, lv, geoms=[g], rates=bw.RATES, lams=bw.LAMS, dies=bw.DIES)
                by_geom[g] = slim(r)
                if r and (bestg is None or r["ach"] > bestg["ach"] or (r["ach"] == bestg["ach"] and r["feed"] > bestg.get("feed", 0))):
                    bestg = slim(r)
            by_die = {}
            for d in bw.DIES:
                r = best(cs, lv, dies=[d], geoms=all_geoms, rates=bw.RATES, lams=bw.LAMS)
                by_die[str(d)] = slim(r)
            gates["shape_and_die"][name][cs] = {"best": bestg, "by_geom": by_geom, "by_die": by_die}

        # multi-gate honesty from the SMALL nominal point
        gates["multi_gate"][name] = {}
        for cs in bw.CS:
            nom = best(cs, lv)
            recs = []
            for n in N_GATES:
                # Shared package heat budget: more channels, same pcap and same feed
                if nom["limiter"] == "link power":
                    shared_ach = nom["ach"]  # already power-starved; more gates do not raise per-package ach
                    shared_note = "link-power limited; more same-package gates do not raise ach"
                elif nom["limiter"] == "store feed":
                    shared_ach = nom["ach"]  # already feed-starved
                    shared_note = "store-feed limited; more same-package gates do not raise ach unless feed also scales"
                else:
                    # lanes/density: could rise toward min(power-read, feed)
                    cap = min(nom["link_read"] if nom["limiter"] != "lanes/density" else 1e9, nom["feed"])
                    # we don't have a separate unsaturated lane cap besides link_read when lane-limited
                    # conservative: cannot exceed current min(link_read, feed) without more power or feed
                    shared_ach = nom["ach"]
                    shared_note = "lanes/density: more gates could help only until power or feed binds; not assigned an invented lift"
                # Independent modules: aggregate N * per-module, each needs own cooling+feed
                indep_agg = round(nom["ach"] * n, 3)
                recs.append({
                    "N": n,
                    "shared_package_ach": shared_ach,
                    "shared_note": shared_note,
                    "independent_modules_aggregate": indep_agg,
                    "independent_clears_2p8_as_system": indep_agg >= HBM4,
                    "independent_per_module_ach": nom["ach"],
                    "independent_per_module_clears_2p8": nom["ach"] >= HBM4,
                    "independent_note": "System scale-out: N modules, N times the cooling and feed. Not a single-stack 2.8 clear unless each module already clears 2.8.",
                })
            gates["multi_gate"][name][cs] = {"nominal": slim(nom), "N_sweep": recs}
    out["gates"] = gates

    # 4) Waves: no ev() lift; labeled heat-envelope sensitivity (same family as cooling tests)
    waves = {
        "honesty": "Pulsatile/oscillatory flow can enhance convection vs steady laminar flow (real, bounded). Pumping the oscillation costs power that becomes heat, so the net is less than a gross HTC gain. Viscosity sets pressure drop / pumping energy. This does not reduce energy-per-bit. Exact enhancement stays needs_sim; no adopted eta or Nu is written into ev().",
        "pcap_sensitivity_unique_worst": {},
        "verdict": {},
    }
    uw = UNIQUE["unique-worst"]
    # reuse thermal-only pcap/T swaps (not inventing a wave multiplier)
    nom = best("worst", uw)
    def pcap_T(cs_src):
        saved = dict(bw.B["worst"])
        try:
            bw.B["worst"]["pcap"] = bw.B[cs_src]["pcap"]
            bw.B["worst"]["T"] = bw.B[cs_src]["T"]
            return slim(best("worst", uw))
        finally:
            bw.B["worst"].clear(); bw.B["worst"].update(saved)
    waves["pcap_sensitivity_unique_worst"] = {
        "nominal": slim(nom),
        "if_heat_removal_like_mid_pcap_T": pcap_T("mid"),
        "if_heat_removal_like_best_pcap_T": pcap_T("best"),
        "note": "Labeled upper-bound-style envelope only: even if oscillatory cooling were strong enough to look like the mid or best heat/power envelope (not a measured Nu, not adopted), unique-worst still hits the store-feed wall. Pumping work would reduce the net below this envelope.",
    }
    b = waves["pcap_sensitivity_unique_worst"]["if_heat_removal_like_best_pcap_T"]
    waves["verdict"] = {
        "moves_bits_by_beating_energy_per_bit": False,
        "free_energy": False,
        "clears_worst_2p8_even_under_generous_heat_envelope": bool(b and b["ach"] >= HBM4),
        "nominal_worst_unique_ach": nom["ach"],
        "generous_envelope_ach": b["ach"] if b else None,
        "limiter_under_generous_envelope": b["limiter"] if b else None,
        "meaningfully_clears_heat_gate_to_2p8": False,
        "role": "plausible bounded cooling enhancement and/or flow scheduling; magnitude needs_sim; does not by itself clear worst 2.8",
    }
    out["waves"] = waves

    path = os.path.join(HERE, "COMBINED---2026-11-21.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=2)
    os.chmod(path, 0o600)
    print("WROTE", path)

    def show(tag, rec):
        if not rec:
            print(f"  {tag}: none")
            return
        extra = ""
        if "pre_rate" in rec:
            extra = f" rate={rec['pre_rate']} P8={rec['P8']} wmul={rec['post_width_mul']} bmul={rec['post_bank_mul']} fam={rec.get('family')}"
        if "geom" in rec:
            extra += f" geom={rec.get('geom')} die={rec.get('die')}"
        print(f"  {tag}: ach={rec['ach']:.3f} feed={rec['feed']:.3f} link={rec.get('link_read',0):.3f} lim={rec['limiter']}{extra}")

    print("\n===== INERT =====")
    for k, d in out["new_knobs_inert"].items():
        print(k, {cs: (v["base_ach"], v["on_ach"]) for cs, v in d.items()})

    print("\n===== LANE SWEEP =====")
    for name, block in lanes.items():
        print(f"\n-- {name} --")
        for cs, d in block.items():
            show(f"{cs} nominal", d["nominal"])
            show(f"{cs} best_sweep", d["best_in_sweep"])
            show(f"{cs} best_reversed", d["best_reversed_family"])
            show(f"{cs} best_conventional", d["best_conventional_family"])
            print(f"    clears_2p8={d['clears_2p8_in_sweep']} n_ok={d['n_ok']}")

    print("\n===== GATE SHAPE BEST =====")
    for name, block in gates["shape_and_die"].items():
        for cs, d in block.items():
            show(f"{name} {cs} best_geom/die", d["best"])

    print("\n===== MULTI-GATE unique-worst/mid/best native =====")
    native = {"unique-worst": "worst", "unique-mid": "mid", "unique-best": "best"}
    for name, cs in native.items():
        print(f"-- {name} {cs} --")
        for rec in gates["multi_gate"][name][cs]["N_sweep"]:
            print(f"  N={rec['N']} shared={rec['shared_package_ach']} ({rec['shared_note'][:60]})  indep_agg={rec['independent_modules_aggregate']} per_mod={rec['independent_per_module_ach']} sys_clears={rec['independent_clears_2p8_as_system']} per_clears={rec['independent_per_module_clears_2p8']}")

    print("\n===== WAVES =====")
    for k, v in waves["pcap_sensitivity_unique_worst"].items():
        if k == "note":
            continue
        show(k, v)
    print("verdict", waves["verdict"])
    return out

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Builds CRUSH-2.8TBS-MAX-STEP4-SWEEP-2026-11-20.md from ck/crush28_sweep_main.json (+ ck/crush28_main.json). No claim text, no recipe."""
import json, os, itertools
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W)
D = json.load(open("ck/crush28_sweep_main.json")); o, T, dims = D["res"], D["tests"], D["dims"]; CS = ["worst", "mid", "best"]
C = json.load(open("ck/crush28_main.json"))["res"]["cases"]
import importlib.util
spec = importlib.util.spec_from_file_location("sw", "s4b_crush28_sweep.py"); sw = importlib.util.module_from_spec(spec); spec.loader.exec_module(sw)
def leanest(cs, fk, target):
    rows = [sw.one(cs, r, l, g, d, fk) for r, l, g, d in itertools.product(sw.RATES, sw.LAMS, sw.GEOM, sw.DIES)]
    ok = [x for x in rows if x["read_TBps"] > target]
    return min(ok, key=lambda x: (x["power_W"], x["lanes"])) if ok else None
L = []; A = L.append
A("# MAX STEP 4: crush-the-2.8 sweep across all sizes, shapes and dimensions ( + )")
A("20 Nov 2026, PT. Mode 600. Part of the max step-4 run (embedded in STEP4B-FULL-WRITEUP). Model values (A), worst/mid/best; PUBLIC baselines marked PUBLIC (HBM4 >2.8 TB/s per stack, Micron; Intel OCI and Ayar TeraPHY optical I/O). Model / pointer, not proof. No claim text, no recipe.\n")
n = len(dims["rates"]) * len(dims["lams"]) * len(dims["geoms"]) * len(dims["dies"])
A(f"**Swept (the 'all sizes, shapes, dimensions' rule):** {len(dims['rates'])} lane rates ({', '.join(map(str, dims['rates']))} Gb/s) x {len(dims['lams'])} WDM counts ({', '.join(map(str, dims['lams']))} wavelengths) x {len(dims['geoms'])} coupling geometries (1, 2, 4 edges; vertical through-stack array; the pillar shapes: single centre round to ~1/3 depth, many small round / square / triangle / V / hollow O) x {len(dims['dies'])} die sizes ({', '.join(map(str, dims['dies']))} mm) = **{n} configurations per case per memory source**, x 2 memory sources x 3 cases = {n*6} runs.")
A("Achieved read bandwidth = the lowest of (lane/density capacity, what the link power budget allows, what the memory behind it can feed), and zero if the optical power budget does not close. Same thermal derate as the chip-to-chip model (s4b_c2c).\n")
A("## 1. Plain result\n")
h = "the optical store (HoldGate array)"; p = [k for k in o["mid"] if k.startswith("PUBLIC")][0]
A(f"- **Worst:** no configuration beats 2.8 (best {o['worst'][h]['best']['read_TBps']} TB/s); {o['worst'][h]['limiter_counts'].get('budget does not close',0)} of {n} do not even close the optical budget.")
A(f"- **Mid:** no configuration beats 2.8 with either memory source. Best {o['mid'][h]['best']['read_TBps']} TB/s, set by the **link power budget** ({o['mid']['_extra']['link_power_cap_W']} W at ~{o['mid']['_extra']['pJ_assumed_at_64G']} pJ/bit) in {o['mid'][h]['limiter_counts'].get('power cap',0)} of {n} configs. This matches the earlier chip-to-chip mid (~1.75 TB/s). Lanes and geometry are not the wall: with power uncapped the geometry could carry ~{o['mid']['_extra']['power_uncapped_best']['link_read_TBps']} TB/s, but would burn ~{o['mid']['_extra']['power_uncapped_best']['power_W_needed']} W. Even then the mid optical store feeds only {o['mid'][h]['feed_cap_TBps']} TB/s.")
A(f"- **Best:** with the optical store, {o['best'][h]['beat_2p8']} of {n} configs beat 2.8; the ceiling is **{o['best'][h]['best']['read_TBps']} TB/s, set by the store's feed rate** (memory feed binds in {o['best'][h]['limiter_counts'].get('memory feed',0)} configs). That is ~1.8x HBM4, short of the ~2x (5.6) aim. Via the PUBLIC-direction route (optical link to standard DRAM dies) {o['best'][p]['double_5p6']} configs reach >=5.6 (ceiling {o['best'][p]['best']['read_TBps']} TB/s), but that route is public research, so only the specific combination would be the.")
A(f"- **What would move mid over the line:** link energy at or below **{o['mid']['_extra']['pJ_needed_to_beat_2p8']} pJ/bit** to beat 2.8 and **{o['mid']['_extra']['pJ_needed_to_double']} pJ/bit** to double it inside a {o['mid']['_extra']['link_power_cap_W']} W link budget (PUBLIC optical I/O today ~5 pJ/bit, roadmap ~3), **plus** an optical store that can feed >2.8 TB/s (mid model: {o['mid'][h]['feed_cap_TBps']}).")
A("- **Aim for the ~2x case:** public HBM roadmaps also push past 2.8, so a 1.1x win would not last.\n")
A("## 2. Per case and memory source\n")
A("| Case | Memory source | Configs beating 2.8 | Configs >= 5.6 | Ceiling TB/s | Main limiter counts | Leanest config that beats 2.8 (rate x WDM, geometry, die, lanes, W) |")
A("|---|---|---|---|---|---|---|")
for cs in CS:
    for f, v in o[cs].items:
        if f == "_extra": continue
        fk = sw.FEEDS[f]; ln = leanest(cs, fk, sw.HBM4)
        lt = f"{ln['rate']} Gb/s x {ln['lam']}, {ln['geom']}, {ln['die']} mm, {ln['lanes']} lanes, {ln['power_W']} W" if ln else "none"
        A(f"| {cs} | {f} | {v['beat_2p8']} / {v['configs']} | {v['double_5p6']} | {v['best']['read_TBps']} | {', '.join(f'{k}: {c}' for k, c in v['limiter_counts'].items)} | {lt} |")
A("\n## 3. Best by geometry / shape (the optical store)\n")
A("| Geometry / shape | worst | mid | best |"); A("|---|---|---|---|")
for g in dims["geoms"]:
    A(f"| {g} | " + " | ".join(str(o[cs][h]['best_by_geometry'][g]) for cs in CS) + " |")
A("\nEvery geometry ties in mid because power, not shape, is the wall. In best, edges and pillars all reach the store's feed cap; pillar and vertical arrays need far fewer edge millimetres (the edge-space blocker), at a higher coupling loss.\n")
A("## 4. Energy and power (per case)\n")
A("| Case | Link power budget (W) | pJ/bit assumed (64G) | pJ/bit needed to beat 2.8 | pJ/bit needed for 2x | Power-uncapped geometric ceiling TB/s (W it would burn) |"); A("|---|---|---|---|---|---|")
for cs in CS:
    e = o[cs]["_extra"]; u = e["power_uncapped_best"]
    A(f"| {cs} | {e['link_power_cap_W']} | {e['pJ_assumed_at_64G']} | {e['pJ_needed_to_beat_2p8']} | {e['pJ_needed_to_double']} | {u['link_read_TBps']} ({u['power_W_needed']} W) |")
A("\n## 5. Relation to the companion lane sizing (CRUSH-2.8TBS-ANALYSIS)\n")
A(f"The companion file sized the lanes needed for 3.5 TB/s (mid, ~{C['mid']['total_lambda_lanes']} lanes x {C['mid']['lane_rate_Gbps']} Gb/s x {C['mid']['wdm_lambdas']} wavelengths, ~{C['mid']['power_W']} W) and 5.6 TB/s (best, ~{C['best']['total_lambda_lanes']} lanes x {C['best']['lane_rate_Gbps']} Gb/s x {C['best']['wdm_lambdas']} wavelengths, ~{C['best']['power_W']} W). The max sweep adds the power budget and the memory feed: the mid lanes are buildable on paper but cost ~{C['mid']['power_W']} W, so inside a realistic budget the mid case does **not** beat 2.8. Best beats it (~5.0 TB/s with the store). Both files agree the real blocker is the optical memory feeding that rate, then power, edge space, alignment and ring heat-tuning.\n")
A("## 6. Testability ( classes)\n")
A("T0 (free, private, on the box): this sweep and its reruns. T1 (home, qualitative only): prism splitting laser-pointer colours shows WDM in spirit, not data rates. T3 (facility): any real data-rate or energy-per-bit measurement. Paper/sim-only for the owner now; nothing bought or submitted.\n")
A(f"Self-tests: {sum(1 for _, ok in T if ok)}/{len(T)} pass.")
open("CRUSH-2.8TBS-MAX-STEP4-SWEEP-2026-11-20.md", "w").write("\n".join(L) + "\n"); print("ok")

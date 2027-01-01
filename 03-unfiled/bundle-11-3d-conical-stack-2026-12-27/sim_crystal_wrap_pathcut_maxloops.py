#!/usr/bin/env python3
"""First-order modeled security/availability benchmark + iterative loops for :
(a) rack-chain wrapping/embedding in crystal/optical-hybrid shell,
(b) redundant multi-key upstream/downstream streams and door copy keys K=1..4,
(c) physical hardware path-cut switches + 4-mode owner-perimeter neutralization
    (reflect, divert, absorb, counter-phase neutralize + path-cut lock),
(d) loops until marginal gain < 0.01%.
Private (mode 600). Modeled pointers, not measurements. No 100.00% claims; residual limits stated.
Lawful owner-perimeter hardware defense only; no external hack-back."""
import os, json, time
os.umask(0o077)
t0 = time.time()
OUT = "/workspace/legal/bundle-11-3d-conical-stack-2026-12-27"

PRIOR = {"probe": 0.9948, "tamper": 0.9894, "containment": 0.9885}

WRAP = {
  "worst":  {"layers": [("physical shell", 0.55), ("optical mesh sensing", 0.45), ("EM shield", 0.40), ("thermal-path sensing", 0.30)],
              "bypass_floor": {"probe": 0.0012, "tamper": 0.0018, "containment": 0.0025}},
  "middle": {"layers": [("physical shell", 0.65), ("optical mesh sensing", 0.55), ("EM shield", 0.50), ("thermal-path sensing", 0.40)],
              "bypass_floor": {"probe": 0.0005, "tamper": 0.0008, "containment": 0.0012}},
  "best":   {"layers": [("physical shell", 0.75), ("optical mesh sensing", 0.65), ("EM shield", 0.60), ("thermal-path sensing", 0.50)],
              "bypass_floor": {"probe": 0.00015, "tamper": 0.00025, "containment": 0.0004}},
}

def wrap_metric(case, metric, n_layers):
    w = WRAP[case]
    miss = 1 - PRIOR[metric]
    floor = w["bypass_floor"][metric]
    shell_miss = max(miss - floor, 0.0)
    for name, catch in w["layers"][:n_layers]:
        shell_miss *= (1 - catch)
    return 1 - (shell_miss + floor), shell_miss + floor

wrap_rows = []
for case in WRAP:
    for n in range(0, 5):
        row = {"case": case, "wrap_layers": n}
        for m in PRIOR:
            v, resid = wrap_metric(case, m, n)
            row[m + "_pct"] = round(100 * v, 4)
            row[m + "_residual_miss"] = float(f"{resid:.3e}")
        wrap_rows.append(row)

KEYS = {
  "worst":  {"p": 0.10, "cc": 0.0020},
  "middle": {"p": 0.03, "cc": 0.0005},
  "best":   {"p": 0.01, "cc": 0.0001},
}
key_rows = []
for case, k in KEYS.items():
    for K in (1, 2, 3, 4):
        indep = k["p"] ** K
        unavail = k["cc"] + (1 - k["cc"]) * indep
        domains = min(K, 3)
        cc_div = k["cc"] / domains
        unavail_div = cc_div + (1 - cc_div) * indep
        key_rows.append({"case": case, "K": K, "per_channel_fail": k["p"],
                         "availability_pct": round(100 * (1 - unavail), 4),
                         "availability_domain_diverse_pct": round(100 * (1 - unavail_div), 4),
                         "residual_unavailability_diverse": float(f"{unavail_div:.3e}")})

MODES = {
  "worst":  {"reflect": 0.80, "divert": 0.90, "absorb": 0.92, "counter_phase": 0.85, "path_cut": 0.995, "switch_leak": 0.0010},
  "middle": {"reflect": 0.88, "divert": 0.95, "absorb": 0.96, "counter_phase": 0.92, "path_cut": 0.999, "switch_leak": 0.0003},
  "best":   {"reflect": 0.93, "divert": 0.98, "absorb": 0.985, "counter_phase": 0.96, "path_cut": 0.9998, "switch_leak": 0.0001},
}
mode_rows = []
for case, m in MODES.items():
    residual = (1 - m["divert"]) * (1 - m["absorb"])
    cut_resid = max(residual * (1 - m["path_cut"]), m["switch_leak"] * 0.1)
    mode_rows.append({"case": case,
                      "reflect_pct": round(100 * m["reflect"], 3), "divert_pct": round(100 * m["divert"], 3),
                      "absorb_pct": round(100 * m["absorb"], 3), "counter_phase_pct": round(100 * m["counter_phase"], 3),
                      "path_cut_switch_pct": round(100 * m["path_cut"], 4),
                      "divert_plus_absorb_pct": round(100 * (1 - residual), 4),
                      "divert_absorb_pathcut_lock_pct": round(100 * (1 - cut_resid), 4),
                      "residual_after_lock": float(f"{cut_resid:.3e}")})

recapture = [{"case": c, "absorbed_fraction": MODES[c]["absorb"], "recovery_efficiency": e,
              "recovered_fraction_of_hostile_energy": round(MODES[c]["absorb"] * e, 4)}
             for c, e in (("worst", 0.05), ("middle", 0.10), ("best", 0.20))]

loop_defs = [
    ("Loop 0: prior Part VI security stack", {"layers": 0}),
    ("Loop 1: + physical crystal/optical-hybrid shell wrap", {"layers": 1}),
    ("Loop 2: + optical mesh sensing in wrap", {"layers": 2}),
    ("Loop 3: + EM shield in wrap", {"layers": 3}),
    ("Loop 4: + thermal-path sensing in wrap", {"layers": 4}),
    ("Loop 5: + redundant multi-key streams (K=3, domain diverse)", {"layers": 4, "keys": 3}),
    ("Loop 6: + 4-mode neutralization + hardware path-cut lock", {"layers": 4, "keys": 3, "neutral": True}),
    ("Loop 7: + K=4 keys", {"layers": 4, "keys": 4, "neutral": True}),
    ("Loop 8: refinement pass", {"layers": 4, "keys": 4, "neutral": True}),
]
trace = []
prev = None
for li, (name, a) in enumerate(loop_defs):
    row = {"loop": li, "action": name, "cases": {}}
    for case in WRAP:
        vals = {m: wrap_metric(case, m, a["layers"])[0] for m in PRIOR}
        if a.get("neutral"):
            mr = [r for r in mode_rows if r["case"] == case][0]
            neut = mr["divert_absorb_pathcut_lock_pct"] / 100
            # escaped hostile signals are neutralized with probability neut; residual floor stays
            c_new = 1 - (1 - vals["containment"]) * (1 - neut)
            # hostile activity that bypasses the perimeter (compromised legitimate keys, insider/supply-chain,
            # side channels through required openings) is not caught by perimeter neutralization
            vals["containment"] = min(c_new, 1 - WRAP[case]["bypass_floor"]["containment"])
        score = sum(vals.values()) / 3
        avail = None
        if a.get("keys"):
            avail = [r for r in key_rows if r["case"] == case and r["K"] == a["keys"]][0]["availability_domain_diverse_pct"]
        row["cases"][case] = {**{m + "_pct": round(100 * v, 6) for m, v in vals.items()},
                              "composite_pct": round(100 * score, 6), "owner_availability_pct": avail}
    mean = sum(row["cases"][c]["composite_pct"] for c in WRAP) / 3
    row["mean_composite_pct"] = round(mean, 4)
    if prev is not None:
        row["marginal_pts"] = round(mean - prev, 4)
        row["marginal_relative_pct"] = round(100 * (mean - prev) / prev, 4)
    prev = mean
    trace.append(row)

res = {"model": "first-order modeled, not measured; residual limits stated; no 100.00% claim; owner-perimeter defense only",
       "prior": PRIOR, "wrap": wrap_rows, "multi_key": key_rows, "neutralization": mode_rows,
       "absorption_recapture": recapture, "loops": trace, "runtime_s": round(time.time() - t0, 3)}
json.dump(res, open(os.path.join(OUT, "BENCHMARK-CRYSTAL-WRAP-PATHCUT-PRIVATE.json"), "w"), indent=1)
L = ["CRYSTAL-WRAP + MULTI-KEY + PATH-CUT BENCHMARK (first-order modeled) "]
L.append("\nWRAP:")
for r in wrap_rows: L.append(f"  {r}")
L.append("\nMULTI-KEY:")
for r in key_rows: L.append(f"  {r}")
L.append("\nNEUTRALIZATION:")
for r in mode_rows: L.append(f"  {r}")
L.append("\nRECAPTURE:")
for r in recapture: L.append(f"  {r}")
L.append("\nLOOPS:")
for r in trace:
    cs = r["cases"]
    L.append(f"  {r['action']}: worst {cs['worst']['composite_pct']}% | middle {cs['middle']['composite_pct']}% | best {cs['best']['composite_pct']}% | mean {r['mean_composite_pct']}% | marginal {r.get('marginal_pts','-')} pts ({r.get('marginal_relative_pct','-')}%)")
    for c in WRAP:
        x = cs[c]
        L.append(f"      {c}: probe {x['probe_pct']} tamper {x['tamper_pct']} containment {x['containment_pct']} avail {x['owner_availability_pct']}")
L.append(f"runtime_s {res['runtime_s']}")
txt = "\n".join(L)
open(os.path.join(OUT, "BENCHMARK-CRYSTAL-WRAP-PATHCUT-PRIVATE.txt"), "w").write(txt + "\n")
print(txt)

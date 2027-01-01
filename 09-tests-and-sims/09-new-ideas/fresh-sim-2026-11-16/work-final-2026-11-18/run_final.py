#!/usr/bin/env python3
"""Final software tune after -. Re-runs every coupled group of the optimal-amounts run (work-optimal-2026-11-18/opt_sw.py, unchanged) until the largest
worst-case gain in a pass is under 0.1%, with ONE model change: the mesh-key rows use the shipped key-count model (swstack.translator.dmz.mesh_score: t-of-n compromise
and denial, Military/Private floor 3, ). --verify clears the cache and every checkpoint and reruns from scratch. All figures modeled stand-ins (A)."""
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-optimal-2026-11-18")
import opt_sw as S
from swstack.translator import dmz as D
verify = "--verify" in sys.argv
S.CK = os.path.join(HERE, "ck-verify" if verify else "ck"); os.makedirs(S.CK, exist_ok=True); S.CACHE_F = os.path.join(S.CK, "_cache.json"); S.CACHE.clear
PC = {"worst": 1e-2, "middle": 1e-3, "best": 1e-4}
def J_keys(k, case, prof): return D.mesh_score(k, PC[case], prof)
S.J_keys = J_keys
_orig_ck = S.clouds_keys
def clouds_keys:
    rows = [r for r in _orig_ck if not r["id"].startswith("mesh_keys|")]
    for prof in S.PROFILE:
        floor = D.KEY_PROFILES[prof]["floor"]; allowed = list(range(floor, D.MAX_KEYS + 1)); ent = {}
        for c in S.CASES:
            o, jo, _ = S.argmax(allowed, lambda k: J_keys(k, c, prof)); u = max(range(1, 7), key=lambda k: (J_keys(k, c, prof), -k))
            ent[c] = dict(opt=o, J_opt=jo, J_base=J_keys(3, c, prof), gain_pct=round(100 * (jo / J_keys(3, c, prof) - 1), 4), unrestricted_opt=u)
        rows.append(dict(id=f"mesh_keys|{prof}", label=f"Keys in the DMZ key mesh, {prof}", unit="count", baseline=3, baseline_basis="the saved winner (3 keys, any 2 mesh)", per_case=ent,
                         build_value=S.pick_robust(allowed, lambda k, c: J_keys(k, c, prof)), note=f"floor {floor} for this profile; chosen per case by D.MeshKeyPolicy at run time"))
    return rows
S.clouds_keys = clouds_keys
t0 = time.time; rows = []; hist = []; builds = {}
for name, tun in S.groups.items:
    h = []; r, cur = S.run_group(name, tun, h); rows += r; hist += h; builds.update({k: str(v) for k, v in cur.items}); S.cksave(name, dict(rows=r, hist=h))
ck_rows = S.clouds_keys; rows += ck_rows
for r in ck_rows: builds[r["id"]] = str(r["build_value"])
sens = S.sensitivity
out = dict(modeled=True, secs=round(time.time - t0, 1), rows=rows, history=hist, build=builds, sensitivity=sens, eps_pct=S.EPS)
S.cksave("verify_final" if verify else "final", out); S.save_cache
print(json.dumps(builds)); print("secs", out["secs"], "max worst gain in last pass per group:", {h["group"]: h["max_worst_gain_pct"] for h in hist if h["pass_no"] == max(x["pass_no"] for x in hist if x["group"] == h["group"])})

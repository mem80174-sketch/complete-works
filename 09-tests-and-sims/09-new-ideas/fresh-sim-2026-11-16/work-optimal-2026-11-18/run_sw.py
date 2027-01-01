#!/usr/bin/env python3
import sys, json, time, os
import opt_sw as S
verify = "--verify" in sys.argv
if verify: S.CACHE.clear()
t0 = time.time(); rows = []; hist = []; builds = {}
for name, tun in S.groups().items():
    ck = S.ckload(("verify_" if verify else "") + name)
    if ck: S.log(f"[{name}] resumed from checkpoint"); rows += ck["rows"]; hist += ck["hist"]; builds.update(ck["build"]); continue
    h = []; r, cur = S.run_group(name, tun, h); rows += r; hist += h; builds.update({k: str(v) for k, v in cur.items()})
    S.cksave(("verify_" if verify else "") + name, dict(rows=r, hist=h, build={k: str(v) for k, v in cur.items()})); S.save_cache()
ck = S.ckload(("verify_" if verify else "") + "clouds_keys")
if ck: ck_rows = ck["rows"]
else: ck_rows = S.clouds_keys(); S.cksave(("verify_" if verify else "") + "clouds_keys", dict(rows=ck_rows))
rows += ck_rows
for r in ck_rows: builds[r["id"]] = str(r["build_value"])
sens = S.sensitivity()
out = dict(modeled=True, secs=round(time.time() - t0, 1), rows=rows, history=hist, build=builds, sensitivity=sens, eps_pct=S.EPS)
S.cksave("verify_final" if verify else "final", out); S.save_cache()
print(json.dumps(builds, indent=0)); print("secs", out["secs"])

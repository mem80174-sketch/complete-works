#!/usr/bin/env python3
"""BLIND SALTING (cf. the LIGO 'Big Dog' blind injection, 2010). Three steps, run separately:
  python blind_salt.py salt     -> sealed key salt-key/SALT-KEY.json (mode 600) + its sha256, and unlabeled salted data twin-results/salted-data.json
  python blind_salt.py analyze  -> runs the frozen pipeline on the salted data WITHOUT the key -> twin-results/salt-analysis.json
  python blind_salt.py unseal   -> compares with the key: recovery rate, false-positive rate, eps recovery accuracy -> twin-results/salt-unsealed.json
0-3 fake what-if signals per session are injected at random rigs, sessions and eps. A twin exercise only; it cannot prove new physics."""
import sys, json, hashlib, os, secrets
from pathlib import Path
import numpy as np
import twins as TWN
OUT = Path("twin-results"); KEYD = Path(__file__).resolve().parents[2]/"PRIVATE-LAYER"/"twin-salt-keys"; NSESS = 20
RIGS = ["oil_lever", "smoke_piv", "dark_port", "orientation_flip", "thermal_floor", "echo_box", "node_trap", "holo_hitmap"]
def eps_hat(name, res):
    t = res["test"]
    if "eps_hat" in res: return float(np.mean(res["eps_hat"]))
    if name == "oil_lever": d = t["diff"]/np.mean(res["control"]); return float(d/(1-d)) if d < 1 else None
    if name in ("smoke_piv", "thermal_floor"): return float(t["diff"]/np.mean(res["control"]))
    return None
def salt():
    KEYD.mkdir(exist_ok=True); os.chmod(KEYD, 0o700)
    master = secrets.randbits(63); rng = np.random.default_rng(master)
    mde = json.loads((OUT/"SUMMARY.json").read_text())["mde"]; key = dict(master_seed=master, injections=[])
    data = []
    for s in range(NSESS):
        k = int(rng.integers(0, 4)); picks = rng.choice(len(RIGS), size=k, replace=False) if k else []
        inj = {RIGS[i]: float(mde[RIGS[i]]*10**rng.uniform(np.log10(0.5), np.log10(5))) for i in picks}
        for r in RIGS:
            e = inj.get(r, 0.0); seed = int(rng.integers(1 << 30)); tw = TWN.TWINS[r][0]()
            res = tw.experiment(e, seed); res.pop("hitmap", None)
            data.append(dict(session=s, rig=r, result=res))
            if e: key["injections"].append(dict(session=s, rig=r, eps=e))
    kp = KEYD/"SALT-KEY.json"; b = json.dumps(key, indent=1).encode()
    fd = os.open(str(kp), os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, b); os.close(fd)
    h = hashlib.sha256(b).hexdigest(); (KEYD/"SALT-KEY.sha256").write_text(h+"  SALT-KEY.json\n")
    (OUT/"salted-data.json").write_text(json.dumps(data, default=float)); print("salted; key sha256", h)
# NOTE: holo p is not a calibrated p (max over pixels); its own test is already global-corrected. This family-mode fix was made AFTER the first unseal and is disclosed (first pass kept as *-FIRST-PASS.json).
def analyze():
    data = json.loads((OUT/"salted-data.json").read_text()); n = len(data); fam = TWN.ALPHA/len(RIGS)
    rows = []
    for d in data:
        t = d["result"]["test"]; p = t.get("p", 1.0)
        rows.append(dict(session=d["session"], rig=d["rig"], p=p, flag_per_rig=bool(t["detected"]), flag_family=(bool(t["detected"]) if d["rig"] == "holo_hitmap" else bool(p < fam)), eps_hat=eps_hat(d["rig"], d["result"])))
    (OUT/"salt-analysis.json").write_text(json.dumps(dict(n_tests=n, family_alpha=fam, rows=rows), indent=1, default=float)); print("flags per-rig:", sum(r["flag_per_rig"] for r in rows), " family-corrected:", sum(r["flag_family"] for r in rows))
def unseal():
    key = json.loads((KEYD/"SALT-KEY.json").read_text()); A = json.loads((OUT/"salt-analysis.json").read_text())
    h = hashlib.sha256((KEYD/"SALT-KEY.json").read_bytes()).hexdigest(); ok = (KEYD/"SALT-KEY.sha256").read_text().split()[0] == h
    inj = {(i["session"], i["rig"]): i["eps"] for i in key["injections"]}; out = dict(key_hash_matches=ok, n_injections=len(inj), n_tests=A["n_tests"])
    for mode in ("flag_per_rig", "flag_family"):
        tp = [r for r in A["rows"] if r[mode] and (r["session"], r["rig"]) in inj]; fp = [r for r in A["rows"] if r[mode] and (r["session"], r["rig"]) not in inj]
        out[mode] = dict(recovered=len(tp), recovery_rate=len(tp)/max(len(inj), 1), false_positives=len(fp), false_positive_rate=len(fp)/max(A["n_tests"]-len(inj), 1))
    acc = [(r["rig"], inj[(r["session"], r["rig"])], r["eps_hat"]) for r in A["rows"] if r["flag_per_rig"] and (r["session"], r["rig"]) in inj and r["eps_hat"] is not None]
    out["eps_recovery"] = [dict(rig=a, injected=b, estimated=c, ratio=c/b) for a, b, c in acc]
    if acc: rr = np.array([c/b for _, b, c in acc]); out["eps_ratio_median"] = float(np.median(rr)); out["eps_ratio_iqr"] = [float(np.percentile(rr, 25)), float(np.percentile(rr, 75))]
    missed = [dict(session=s, rig=r, eps=e) for (s, r), e in inj.items() if not any(x["session"] == s and x["rig"] == r and x["flag_per_rig"] for x in A["rows"])]
    out["missed"] = missed; out["injections"] = key["injections"]
    (OUT/"salt-unsealed.json").write_text(json.dumps(out, indent=1, default=float)); print(json.dumps({k: v for k, v in out.items() if k not in ("eps_recovery", "missed", "injections")}, indent=1)); print("missed:", missed)
if __name__ == "__main__":
    {"salt": salt, "analyze": analyze, "unseal": unseal}[sys.argv[1]]()

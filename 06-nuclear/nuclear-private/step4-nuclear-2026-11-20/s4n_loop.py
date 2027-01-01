#!/usr/bin/env python3
"""NUCLEAR loop (same shape as step 4): combine (round 1: exhaustive enablers x knobs) -> improve (rounds 2-3: finer grids around the optimum) -> tests -> inclusion pass -> plateau check (<0.5% change twice) -> results.
Private; mode 600."""
import os, sys, json, math
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
import s4n_nuclear as N
CS = N.CS
def keyvals(r):
    v = {}
    for cs in CS:
        v[f"N1|{cs}"] = r["N1"][cs]["best_with_enablers"]["net_MWe_equiv"]; v[f"N1_20|{cs}"] = r["N1"][cs]["best_with_enablers_20MWt"]["net_MWe_equiv"]
        v[f"N2|{cs}"] = r["N2"][cs]["best_with_his"]["saved_per_1000m3"]; v[f"N3|{cs}"] = r["N3"][cs]["best_with_his"]["net_M_per_year"]
        v[f"N4eta|{cs}"] = r["N4"][cs]["his_best_eta"]["eta"]; v[f"N4mass|{cs}"] = 1 / r["N4"][cs]["his_lightest"]["specific_kg_per_kWe"]
        v[f"N5|{cs}"] = 1 / r["N5"][cs]["results"]["gamma DF 1000 + neutron DF 1000"]["best_with_his"]["areal_kg_m2"]; v[f"N6|{cs}"] = r["N6"][cs]["his_best"]["q"]
    return v
def main():
    hist = []; prev = None; flat = 0; rounds = {}
    for lvl in range(0, 5):
        r = N.main(lvl); kv = keyvals(r); rounds[lvl + 1] = r
        if prev is not None:
            ch = max(abs(kv[k] / prev[k] - 1) for k in kv if prev[k] not in (0,) and abs(prev[k]) > 1e-9); mean = sum(abs(kv[k] / prev[k] - 1) for k in kv if abs(prev[k]) > 1e-9) / len(kv)
            hist.append(dict(round=lvl + 1, max_change_pct=100 * ch, mean_change_pct=100 * mean)); flat = flat + 1 if ch < 0.005 else 0
            print("round", lvl + 1, "max change %.3f%% mean %.3f%%" % (100 * ch, 100 * mean), flush=True)
            if flat >= 2: break
        prev = kv
    json.dump(dict(history=hist, final_round=max(rounds), plateau=flat >= 2), open(W + "/ck/nuclear_plateau.json", "w"), indent=1); os.chmod(W + "/ck/nuclear_plateau.json", 0o600)
    json.dump(rounds[max(rounds)], open(W + "/ck/nuclear_final.json", "w"), indent=1, default=str); os.chmod(W + "/ck/nuclear_final.json", 0o600)
    return rounds[max(rounds)], hist
if __name__ == "__main__":
    main()

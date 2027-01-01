#!/usr/bin/env python3
"""STEP 4 (a) for the non-combine inventions: group-2 items (M1..M7, PPA-1..6 item races) and the families (PPA scenarios, qmem, cold, link2, photon2) get the security concept (best of R0..R7 per case) and the flow model (-) applied. (A) throughout.
Reads the LOOP2 results read-only (work-loop2-2026-11-19/ck)."""
import os, sys, json, collections
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
import s4_apply as A
L2 = os.path.dirname(W) + "/work-loop2-2026-11-19/ck"
MAP = {"M1-coolant": "cooling", "M2-heatstore": "materials", "M3-cover": "materials", "M4-surface": "materials", "M5-structural": "materials", "M6-baseplate": "materials", "M7-superconductor-link": "qubits",
       "PPA-1": "PPA-1 Starhitch/Lifehaven", "PPA-2": "PPA-2 Pykrete-X ice module", "PPA-3": "PPA-3 Pykrete hull", "PPA-4": "PPA-4 Wellspring campus", "PPA-5": "PPA-5 Sunreach orbital", "PPA-6": "PPA-6 Swiftforge fab",
       "qmem": "qubits", "cold": "cooling", "link2": "optical memory", "photon2": "optical memory"}
FLOWKEY = {"PPA-1 Starhitch/Lifehaven": "PPA-1 Starhitch/Lifehaven tow", "PPA-3 Pykrete hull": "PPA-3 hull", "cooling": "cooling", "materials": "materials", "qubits": "qubits", "optical memory": "optical memory"}
CS = {"worst": "worst", "middle": "mid", "mid": "mid", "best": "best"}
def sec(domkey, case, J):
    ps = A.DOMAINS[domkey.replace("optical memory", "optical-memory")]; r0 = A.avail(ps, "R0", case)[0]; best = max(A.SECN, key=lambda n: A.avail(ps, n, case)[0]); bav, bov = A.avail(ps, best, case)
    # speed objective: best by J*avail; energy objective: by avail/(1+ovh)
    be = max(A.SECN, key=lambda n: A.avail(ps, n, case)[0] / (1 + A.avail(ps, n, case)[1]))
    return dict(avail_R0=r0, best_speed=best, avail_best=bav, ovh=bov, best_energy=be, J=J, J_eff_R0=J * r0, J_eff=J * bav, gain_pct=100 * (bav / r0 - 1))
def main():
    flow = json.load(open(W + "/ck/flow_results.json")); e5 = flow["E5_net_balance"]; e7 = flow["E7_zero_input_boosts"]; out = dict(items={}, fam={})
    def fl(dk, case):
        k = FLOWKEY.get(dk, dk)
        for n in e5:
            if n == k or n.startswith(k[:5]) and dk.split()[0] in n: k = n; break
        x = e5.get(k, {}).get(case); y = e7.get(k, {}).get(case)
        return dict(flow_domain=k, cut_outside_energy=x and x["cut_in_outside_energy"], share_from_recovery=x and x["share_of_cut_from_recovery"], self_run=x and x["self_run_fraction"], boost_direct=y and y["direct_boost_net_energy"], boost_best=y and y["best_net_energy"], boost_best_subset=y and y["best_subset"])
    d = json.load(open(L2 + "/g2_f1A_r23.json"))["items"]
    for k, v in d.items():
        nm, cs = k.split("|"); dk = MAP[nm]; c = CS[cs]; out["items"][k] = dict(domain=dk, **sec(dk, c, v["A_J"]), **fl(dk, c))
    f = json.load(open(L2 + "/fam_r12.json"))["rows"]
    for k, v in f.items():
        p = k.split("|"); cls = p[0]; nm = p[1]; case = p[-1]
        dk = MAP.get(nm) or MAP.get(cls); c = CS.get(case, "mid")
        if dk: out["fam"][k] = dict(domain=dk, **sec(dk, c, v["A_J"]), **fl(dk, c))
    # summaries per domain and case
    summ = collections.defaultdict(list)
    for k, v in out["items"].items(): summ[(v["domain"], CS[k.split("|")[1]])].append(v["gain_pct"])
    out["item_gain_summary"] = {f"{a}|{b}": sum(x) / len(x) for (a, b), x in summ.items()}
    sf = collections.defaultdict(list)
    for k, v in out["fam"].items(): sf[(v["domain"], CS.get(k.split("|")[-1], "mid"))].append(v["gain_pct"])
    out["fam_gain_summary"] = {f"{a}|{b}": sum(x) / len(x) for (a, b), x in sf.items()}
    json.dump(out, open(W + "/ck/post_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/post_results.json", 0o600)
    print(len(out["items"]), "items,", len(out["fam"]), "family rows"); [print(k, round(v, 2)) for k, v in sorted(out["item_gain_summary"].items())]
main()

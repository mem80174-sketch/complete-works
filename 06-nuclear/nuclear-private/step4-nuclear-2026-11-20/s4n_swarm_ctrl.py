#!/usr/bin/env python3
"""PRIVATE: swarm load on the nuclear site's control/monitoring AI layer (conceptual;  'all my ai' +  ''). Reuses the hardware swarm engine with a stand-in target. Government-flagged control logic is NOT modeled; this is only the generic compute/availability picture."""
import sys, json, os
W = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20"; sys.path.insert(0, W); os.chdir(W)
import s4b_swarm_hw as H
NAME = "nuclear control/monitoring computer (conceptual)"; H.T[NAME] = (500, (.70, 200, .30, .30, .30), (1.0, 100, .35, .50, .40))
GR = json.load(open(W + "/syl/SWARM-GRID.json")); CS = H.CS; SIZES = (10, 100, 1000, 10000)
def gate_for(case, N, cfg):
    key = f"{case}|{N}|sketch{1 if N > 20000 else 0}"; r = GR[key]["res"]; last = max(int(k.split('.')[0]) for k in r); rows = r[f"{last}.4"]; nm = [n for n in rows if n.startswith(cfg)][0]; return rows[nm]["catch"], rows[nm]["fpr"]
res = {}
for which in ("the", "public"):
    for case in CS:
        for N in SIZES:
            g0, f0 = gate_for(case, N, "K0"); g7, f7 = gate_for(case, N, "K7"); rl = dict(worst=.05, mid=.25, best=.6)[case]
            for gate, g, f, sep in (("none", 0, 0, False), ("ratelimit", rl, .005, False), ("syl existing", g0, f0, False), ("syl full (swarm correlation)", g7, f7, False), ("syl full, separate safety compute", g7, f7, True)):
                res[f"{which}|{case}|{N}|{gate}"] = H.sim(NAME, which, case, N, "syl" if gate.startswith("syl") else gate, g, f, H.TD[case], sep) | dict(g=g, f=f)
NP = "/workspace/legal/nuclear-private/step4-nuclear-2026-11-20"; json.dump(res, open(NP + "/ck/swarm_ctrl_nuclear.json", "w"), default=float)
L = ["# PRIVATE: swarm load on the nuclear control/monitoring AI layer (conceptual), 2026-11-20\n", "Stand-in model, generic availability picture only; government-flagged control logic is flagged for the lawyer and NOT modeled. The-vs-public rows use the thermal/pulsed ideas as modest assumptions. Availability = share of legitimate requests served; swarm served = share of swarm traffic served.\n", "| case | swarm size | gate | availability | availability (public) | swarm served | energy x |", "|---|---|---|---|---|---|---|"]
for case in CS:
    for N in (100, 1000, 10000):
        for gate in ("none", "ratelimit", "syl full, separate safety compute"):
            h = res[f"the|{case}|{N}|{gate}"]; p = res[f"public|{case}|{N}|{gate}"]; L.append(f"| {case} | {N} | {gate} | {h['avail']*100:.0f}% | {p['avail']*100:.0f}% | {h['swarm_share_served']*100:.0f}% | {h['energy']:.2f} |")
L += ["\nReading (honest): in this fluid model legitimate availability stays high (88-100%) in most cases, mostly because swarm traffic is the part that gets starved (swarm served 0-21% at 1,000+ bots). The big difference shows at 10,000 bots: no gate best case 33% available, mid 90%; a plain rate limit 57% / 74%; Syldrun-style gate on SEPARATE safety compute 97% / 100% (worst case 96%, about the same as no gate). Gate on the same compute can be worse than none (29-71% at 10,000), so the separate safety compute matters. The control layer should keep the human killswitch and the endless/expel/multi-core containment from the companion reports. Stand-in numbers, not proof.\n"]
open(NP + "/SWARM-ON-NUCLEAR-CONTROL-PRIVATE-2026-11-20.md", "w").write("\n".join(L)); os.chmod(NP + "/SWARM-ON-NUCLEAR-CONTROL-PRIVATE-2026-11-20.md", 0o600); os.chmod(NP + "/ck/swarm_ctrl_nuclear.json", 0o600)
print("ok", len(res))

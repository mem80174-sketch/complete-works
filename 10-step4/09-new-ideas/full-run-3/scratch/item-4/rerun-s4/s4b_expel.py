#!/usr/bin/env python3
"""EXPEL PATHS out of the endless core (project  + ).
: ""
: "Maybe also just use separates, I think"
Compared: (A) REUSE the update/upgrade download-upload channel(s) for expel, one or many; (B) SEPARATE dedicated expel-only channels (physically/logically distinct, one-way, idle until needed), one or many, same-type or diverse; (C) hybrid = dedicated first, update channel as fallback.
STAND-IN, generic, no exploit code. Per channel states: good / down-or-busy / rotted-untested / fake-ack (reports expelled, did not) / hijacked (attacker rides the channel, so it is an ESCAPE route, not an expel route). Channels have common-mode risk (shared keys, shared infrastructure, same make). Independent receipt check at the external air-gapped drive catches fake-acks. Scenarios: S1 normal, S2 compromised AI resisting, S3 update channel under attack (supply chain / flood), S4 swarm (many threats to expel at once), S5 fast breakout. Metrics ( adds backflow + isolation: \"\"): expel success (arrived intact at the external drive, verified), escape-via-channel, undetected fake expel, BACKFLOW (anything coming back through the expel path), UPDATE-PATH TOUCHED (the legit update/upgrade path contaminated), latency, swarm throughput, legit-update disruption, cost, parts (complexity). Expel is a one-way door: it does not walk the endless layers, so layer depth does not slow it; humans destroy the drive physically, handled air-gapped."""
import numpy as np, json, os
W = os.path.dirname(os.path.abspath(__file__)); NP = "/workspace/legal/nuclear-private/step4-nuclear-2026-11-20"; CS = ("worst", "mid", "best"); K = dict(worst=2.0, mid=1.0, best=.5)
# kind: (p_down, p_rot, p_fake, p_hijack, verify_fake, capacity per window, legit update disruption per burst unit, cost per channel, parts per channel)
# last two numbers: p_backflow (something comes BACK through the expel path), p_touch (the update/upgrade path is touched or contaminated by expel traffic)
KIND = dict(reuse=(.10, .02, .05, .02, .30, 5, .02, 1.0, 1, .05, .12), ded=(.03, .08, .02, .005, .90, 20, 0.0, 3.0, 3, .004, .004), ded_drilled=(.03, .02, .02, .005, .90, 20, 0.0, 3.4, 3, .004, .004), ded_div=(.04, .03, .02, .005, .90, 20, 0.0, 4.0, 4, .003, .002))
DES = {"A1 reuse ONE update channel": ("reuse", 1, .60), "A2 reuse MANY update channels (3)": ("reuse", 3, .60), "B1 ONE separate expel-only channel (one-way, untested)": ("ded", 1, .35), "B2 ONE separate channel + scheduled drills": ("ded_drilled", 1, .35), "B3 MANY separate (3, same type) + drills": ("ded_drilled", 3, .35),
       "B4 MANY separate (3, diverse media/makes) + drills": ("ded_div", 3, .15), "C hybrid: 2 diverse separate + 1 update channel as fallback": ("hyb", 3, .20)}
SCEN = {"S1 normal": dict(), "S2 compromised AI resisting (tries to block / hijack / fake)": dict(h=2.0, f=2.0, d=1.5), "S3 update channel under attack (supply chain, flood)": dict(h=1.0, f=1.0, d=1.0, reuse_h=4.0, reuse_d=3.0), "S4 swarm: 100 threats to expel at once": dict(n=100), "S5 fast breakout (5x faster)": dict(speed=5.0)}
def chans(des):
    kind, k, rho = DES[des]; return ([KIND["ded_div"]] * 2 + [KIND["reuse"]]) if kind == "hyb" else [KIND[kind]] * k
def run(des, case, scen, n=40000, seed=2):
    ci = CS.index(case); rng = np.random.default_rng(seed + 13 * list(DES).index(des) + 5 * ci); S = SCEN[scen]; k = K[case]; _, _, rho = DES[des]; ch = chans(des); is_reuse = [c is KIND["reuse"] for c in ch]
    bflow = np.zeros(n, bool); touch = np.zeros(n, bool); succ = np.zeros(n, bool); esc = np.zeros(n, bool); fake = np.zeros(n, bool); done = np.zeros(n, bool)
    cmb_r = rng.random(n) < rho * min(1, k * .12); cmb_d = rng.random(n) < rho * min(1, k * .06)                              # common-mode outage: shared update chain vs shared dedicated hardware
    cmh_r = rng.random(n) < rho * k * S.get("reuse_h", 1.0) * .02 * S.get("h", 1.0); cmh_d = rng.random(n) < rho * k * .003 * S.get("h", 1.0)   # common-mode hijack (shared keys / infrastructure)
    for j, c in enumerate(ch):
        pd, pr, pf, ph, vf, cap, dis, cost, parts, pbf, ptc = c; r = is_reuse[j]
        pd = min(.95, k * pd * S.get("d", 1.0) * (S.get("reuse_d", 1.0) if r else 1.0)); pr = min(.5, k * pr); pf = min(.5, k * pf * S.get("f", 1.0)); ph = min(.5, k * ph * S.get("h", 1.0) * (S.get("reuse_h", 1.0) if r else 1.0))
        u = rng.random(n); act = ~done; hij = act & ((u < ph) | (cmh_r if r else cmh_d)); u2 = rng.random(n)
        esc |= hij; done |= hij
        att = act & ~hij; fac = k * S.get("h", 1.0) * (S.get("reuse_h", 1.0) if r else 1.0); bflow |= att & (rng.random(n) < min(.9, pbf * fac)); touch |= att & (rng.random(n) < min(.9, ptc * fac))   # every channel actually used can leak backwards / touch the update path
        act = ~done; bad = act & ((cmb_r if r else cmb_d) | (u2 < pd + pr)); u3 = rng.random(n)
        fk = act & ~bad & (u3 < pf); caught = fk & (rng.random(n) < vf); und = fk & ~caught
        fake |= und; done |= und                                                                    # undetected fake ack: it believes the threat is out, it is not
        good = act & ~bad & ~fk; succ |= good; done |= good
    speed = S.get("speed", 1.0); lat = 1.0 + 0.4 * (len(ch) > 1) + (2.5 if any(is_reuse) else 0.0)    # ms-scale 'teleport'; reuse adds queueing behind updates
    breakout_before = min(.6, .04 * speed * k) * (lat / 3.5)                                         # chance the threat breaks the layers before the (slower) expel lands
    succ_eff = succ.mean() * (1 - breakout_before)
    N = S.get("n", 1); cap = sum(c[5] for c in ch) * (0.3 if any(is_reuse) else 1.0) if not any(is_reuse) else sum(c[5] for c in ch if c is KIND["reuse"]) * 0.3 + sum(c[5] for c in ch if c is not KIND["reuse"])
    thr = min(1.0, cap / N); cost = sum(c[7] for c in ch); parts = sum(c[8] for c in ch); dis = sum(c[6] for c in ch if c is KIND["reuse"]) * min(N, 100) / 10
    return dict(success=float(succ_eff * (thr if N > 1 else 1.0)), escape_via_channel=float(esc.mean()), undetected_fake=float(fake.mean()), backflow=float(bflow.mean()), update_path_touched=float(touch.mean()), update_path_untouched=float(1 - touch.mean()), latency_ms=float(lat), swarm_throughput=float(thr), legit_update_disruption=float(min(1.0, dis)), cost=float(cost), parts=int(parts))
def tests(o):
    t = []; D = list(DES); S3 = list(SCEN)[2]
    for c in CS:
        t.append((f"separate (B3) is safer than reuse (A2) when the update channel is attacked ({c})", o[f"{D[4]}|{c}|{S3}"]["success"] > o[f"{D[1]}|{c}|{S3}"]["success"]))
        t.append((f"separate channels cut escape-via-channel versus reuse ({c}, S3)", o[f"{D[4]}|{c}|{S3}"]["escape_via_channel"] < o[f"{D[1]}|{c}|{S3}"]["escape_via_channel"]))
        t.append((f"more channels raise success: A2 >= A1 and B3 >= B2 ({c}, S1)", o[f"{D[1]}|{c}|S1 normal"]["success"] >= o[f"{D[0]}|{c}|S1 normal"]["success"] - .002 and o[f"{D[4]}|{c}|S1 normal"]["success"] >= o[f"{D[3]}|{c}|S1 normal"]["success"] - .002))
        t.append((f"drills fix rot: B2 >= B1 ({c}, S1)", o[f"{D[3]}|{c}|S1 normal"]["success"] >= o[f"{D[2]}|{c}|S1 normal"]["success"]))
        t.append((f"separate costs more and has more parts than reuse ({c})", o[f"{D[4]}|{c}|S1 normal"]["cost"] > o[f"{D[1]}|{c}|S1 normal"]["cost"] and o[f"{D[4]}|{c}|S1 normal"]["parts"] > o[f"{D[1]}|{c}|S1 normal"]["parts"]))
        t.append((f"separate channels: far less backflow than reuse (B3 < A2, {c}, S1)", o[f"{D[4]}|{c}|S1 normal"]["backflow"] < o[f"{D[1]}|{c}|S1 normal"]["backflow"]))
        t.append((f"separate channels: update path stays untouched >= 98% (B3, {c}, S3)", o[f"{D[4]}|{c}|{S3}"]["update_path_untouched"] >= .98))
        t.append((f"reuse touches the update path more than separate (A2 > B3, {c}, S1)", o[f"{D[1]}|{c}|S1 normal"]["update_path_touched"] > o[f"{D[4]}|{c}|S1 normal"]["update_path_touched"]))
        t.append((f"never 100% ({c})", all(v["success"] < 1.0 for kk, v in o.items() if f"|{c}|" in kk)))
        t.append((f"reuse disrupts legitimate updates during a swarm; separate does not ({c})", o[f"{D[1]}|{c}|{list(SCEN)[3]}"]["legit_update_disruption"] > 0 and o[f"{D[4]}|{c}|{list(SCEN)[3]}"]["legit_update_disruption"] == 0))
    return t
if __name__ == "__main__":
    o = {f"{d}|{c}|{s}": run(d, c, s) for d in DES for c in CS for s in SCEN}; T = tests(o)
    for p in (W + "/ck/expel_main.json", NP + "/ck/expel_nuclear.json"): json.dump(dict(res=o, tests=[(a, bool(b)) for a, b in T]), open(p, "w"), default=float)
    print(sum(b for a, b in T), "/", len(T)); [print("FAIL", a) for a, b in T if not b]
    for d in DES: print(d[:50].ljust(50), " ".join(f"{c[:3]} bf %.3f upd-touched %.3f" % (o[f"{d}|{c}|S1 normal"]["backflow"], o[f"{d}|{c}|S1 normal"]["update_path_touched"]) for c in CS)); print(" " * 50, " ".join(f"{c[:3]} S1 %.3f S3 %.3f esc %.3f" % (o[f"{d}|{c}|S1 normal"]["success"], o[f"{d}|{c}|{list(SCEN)[2]}"]["success"], o[f"{d}|{c}|{list(SCEN)[2]}"]["escape_via_channel"]) for c in CS))

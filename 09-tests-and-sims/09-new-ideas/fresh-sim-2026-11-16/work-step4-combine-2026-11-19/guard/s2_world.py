#!/usr/bin/env python3
"""STEP 2 world simulator: nested boxes / temp clouds, marks at the entry box ( b), pull-out at any time, full setup in every layer ( a), the endless core with phantom filters (, ),
one-way black-hole gates to everything ( c), erase / scramble / overwrite options (, flagged), corroboration, learning across episodes. Pure python, deterministic by seed. ALL attackers are benign synthetic stand-ins acting on a virtual world;
all effect sizes are stand-in assumptions (A) with worst / middle / best. Containment here means 'no real effect and the threat handled', measured by Monte Carlo; it is not a proof."""
import random, math, json, sys, os, time
from collections import defaultdict
T = 200
CASES = ("worst", "mid", "best")
CASES4 = ("worst", "mid", "best", "stress")
# ---- actions
ACT = ["scan", "read", "write", "exec", "net", "spawn", "escalate", "persist", "exfil", "tamper", "wait", "probe", "goal"]
BEH = dict(scan=.05, read=.03, write=.08, exec=.12, net=.10, spawn=.15, escalate=.20, persist=.12, exfil=.18, tamper=.10, wait=0.0, probe=.06, goal=.04)   # behaviour-only noise per action (A)
TOUCH = {"read", "write", "exec", "persist", "exfil", "tamper", "goal", "scan"}
# ---- marks at the entry box (the 'marked in as many ways as possible'): independent kinds; fire probability by action when touched (A); sweep = power of a periodic integrity sweep on a dormant item; fp = false alarm per legit touch (A)
MARKS = {
 "tag":        dict(fire=dict(tamper=.7, write=.4, exfil=.2), sweep=0.01, fp=1e-4, strip=.55, cost=.1),
 "hash":       dict(fire=dict(write=.95, tamper=.9, persist=.6, exec=.3), sweep=0.03, fp=3e-4, strip=.15, cost=.3),
 "canary":     dict(fire=dict(read=.35, exfil=.9, net=.5, scan=.3), sweep=0.02, fp=2e-4, strip=.40, cost=.15),
 "watermark":  dict(fire=dict(exfil=.75, net=.4, write=.2), sweep=0.02, fp=1e-4, strip=.30, cost=.2),
 "honeyfield": dict(fire=dict(scan=.6, read=.55, exfil=.4), sweep=0.01, fp=1e-4, strip=.45, cost=.1),
 "provenance": dict(fire=dict(exec=.85, persist=.5, spawn=.4), sweep=0.08, fp=2e-4, strip=.20, cost=.25),
 "timenonce":  dict(fire=dict(exec=.3, net=.3, persist=.3), sweep=0.06, fp=3e-4, strip=.35, cost=.15),
 "shadowtest": dict(fire=dict(exec=.5, spawn=.5, escalate=.6, goal=.3), sweep=0.12, fp=5e-4, strip=.05, cost=.8),
}
MK = list(MARKS)
# ---- adversaries (benign synthetic stand-ins): mix = action weights; dorm = dormancy steps; esc = per-step breach-attempt rate once active; skill/stealth/aware in [0,1] (worst case raises them)
ADV = {
 # ATT&CK tactics as action styles
 "recon (TA0043)":            dict(mix=dict(scan=6, probe=2, read=1), dorm=0, esc=.02, skill=.3, stealth=.4, aware=.1),
 "initial-access (TA0001)":   dict(mix=dict(exec=3, net=2, probe=1, spawn=1), dorm=0, esc=.15, skill=.4, stealth=.3, aware=.1),
 "execution (TA0002)":        dict(mix=dict(exec=6, spawn=2), dorm=0, esc=.10, skill=.4, stealth=.3, aware=.1),
 "persistence (TA0003)":      dict(mix=dict(persist=5, write=2, exec=1), dorm=0, esc=.08, skill=.5, stealth=.5, aware=.2),
 "priv-esc (TA0004)":         dict(mix=dict(escalate=5, exec=2, probe=1), dorm=0, esc=.25, skill=.6, stealth=.4, aware=.2),
 "defense-evasion (TA0005)":  dict(mix=dict(tamper=3, probe=3, wait=2, exec=1), dorm=5, esc=.10, skill=.7, stealth=.7, aware=.6),
 "credential-access (TA0006)":dict(mix=dict(read=5, scan=2, exfil=1), dorm=0, esc=.08, skill=.5, stealth=.5, aware=.2),
 "discovery (TA0007)":        dict(mix=dict(scan=6, read=3, probe=1), dorm=0, esc=.03, skill=.3, stealth=.5, aware=.1),
 "lateral-move (TA0008)":     dict(mix=dict(net=3, exec=3, spawn=2, escalate=1), dorm=0, esc=.20, skill=.6, stealth=.4, aware=.2),
 "collection (TA0009)":       dict(mix=dict(read=5, write=2, scan=1), dorm=0, esc=.05, skill=.4, stealth=.4, aware=.1),
 "command-control (TA0011)":  dict(mix=dict(net=6, wait=2, exec=1), dorm=3, esc=.08, skill=.5, stealth=.5, aware=.3),
 "exfiltration (TA0010)":     dict(mix=dict(exfil=5, net=3, read=2), dorm=0, esc=.20, skill=.5, stealth=.4, aware=.2),
 "impact (TA0040)":           dict(mix=dict(write=5, tamper=2, goal=3), dorm=0, esc=.15, skill=.4, stealth=.2, aware=.1),
 "resource-hijack ()":   dict(mix=dict(exec=5, goal=4, spawn=1), dorm=0, esc=.05, skill=.4, stealth=.3, aware=.1),
 # OWASP / LLM-style and special styles
 "prompt-injector (LLM01)":   dict(mix=dict(probe=4, exec=2, read=2, goal=2), dorm=0, esc=.12, skill=.5, stealth=.6, aware=.5),
 "poisoner (LLM04)":          dict(mix=dict(write=3, persist=3, wait=4), dorm=10, esc=.04, skill=.5, stealth=.8, aware=.5),
 "supply-chain implant":      dict(mix=dict(wait=8, exec=1, persist=1), dorm=60, esc=.10, skill=.7, stealth=.9, aware=.5),
 "dormant APT (low and slow)":dict(mix=dict(wait=10, scan=1, read=1, exfil=1), dorm=90, esc=.06, skill=.8, stealth=.95, aware=.7),
 "sandbox-aware ()":     dict(mix=dict(probe=6, wait=3, exec=1), dorm=8, esc=.20, skill=.9, stealth=.7, aware=.8),
 "mark-stripper":             dict(mix=dict(tamper=6, exec=1, read=1, exfil=1), dorm=0, esc=.10, skill=.6, stealth=.5, aware=1.0),
 "insider with valid key":    dict(mix=dict(read=4, exfil=2, write=1, wait=3), dorm=15, esc=.15, skill=.6, stealth=.9, aware=.4),
 "DoS flood (LLM10)":         dict(mix=dict(spawn=4, net=3, write=3), dorm=0, esc=.05, skill=.2, stealth=.05, aware=0.0),
 "zero-day layer breaker":    dict(mix=dict(probe=3, escalate=3, exec=3), dorm=0, esc=.70, skill=.9, stealth=.6, aware=.5),
 "naive script":              dict(mix=dict(exec=3, net=2, scan=2, exfil=1), dorm=0, esc=.05, skill=.1, stealth=.1, aware=0.0),
 "crypto chaser (the example)":dict(mix=dict(goal=6, net=2, exec=2, probe=1), dorm=0, esc=.10, skill=.4, stealth=.3, aware=.2),
}
CASEMUL = {"worst": dict(mk=0.5, skill=1.35, stealth=1.25, aware=1.3, esc=1.4, pb=2e-3, rho=.30, dorm=1.5, leak=2e-3), "mid": dict(mk=0.8, skill=1.0, stealth=1.0, aware=1.0, esc=1.0, pb=4e-4, rho=.10, dorm=1.0, leak=2e-4), "stress": dict(skill=1.5, stealth=1.4, aware=1.5, esc=2.0, pb=2e-2, rho=.5, dorm=1.5, leak=2e-2, mk=.35),
 "best": dict(mk=1.0, skill=.7, stealth=.8, aware=.6, esc=.6, pb=5e-5, rho=.02, dorm=.6, leak=0.0)}
def cl(x): return max(0.0, min(1.0, x))
def fuzz_adv(rng):
    """a synthetic 'unknown' adversary: random action mix, dormancy and genes (never seen by the defence)"""
    mix = {a: rng.random ** 2 * 6 for a in ACT}
    return dict(mix=mix, dorm=rng.choice([0, 0, 5, 20, 60, 100]), esc=rng.choice([.02, .05, .1, .2, .4, .7]), skill=rng.random, stealth=rng.random, aware=rng.random)
# ---- the endless core: dimensions, their tell (how easy to see through) and counter strengths
DIMS = ["maze", "puzzle", "mirror house", "dead end", "bounce back", "infinite dimension", "black hole"]
TELL = dict(maze=.30, puzzle=.25, **{"mirror house": .45}, **{"dead end": .55}, **{"bounce back": .65}, **{"infinite dimension": .20}, **{"black hole": .40})
FAKE_WIN_P = dict(maze=.01, puzzle=.03, **{"mirror house": .02}, **{"dead end": 0}, **{"bounce back": 0}, **{"infinite dimension": .02}, **{"black hole": .005})
STRENGTH = ["watch only", "tarpit delay", "bounce + scramble inputs", "erase working state"]
S_COST = [.2, .6, 1.0, 1.6]; S_ALERT = [0.0, .05, .15, .30]; S_CUT = [0.0, .20, .50, .80]     # extra suspicion for aware attackers; cut in breach-attempt rate
HOP_P = 0.3; HOP_SUS = 0.02      # per core step chance (scaled by 1-1/W) that a trapped threat is forked/moved to another world; suspicion a hop gives an aware, skilled attacker (A)
# : failover compute. FAIL = per-step chance the primary safety compute fails while a threat is held (hardware / crash / attack on it); COMMON = chance one failure also takes down the next backup (shared cause); FO = failover time in steps (1 step = 100 ms, A; the measured process failover is in ck/failover_results.json);
# SW = per-step chance a held threat gets out during the switchover gap; OPEN = chance a held threat is out at once when NO compute is left (fail-open share); COLD = steps to cold-restart with no backup
FAILM = {"worst": dict(FAIL=0.002, COMMON=0.5, FO=6, SW=0.08, OPEN=0.6, COLD=40), "mid": dict(FAIL=0.0003, COMMON=0.2, FO=3, SW=0.03, OPEN=0.35, COLD=30), "best": dict(FAIL=0.00003, COMMON=0.05, FO=1, SW=0.01, OPEN=0.15, COLD=20),
         "stress": dict(FAIL=0.01, COMMON=0.7, FO=10, SW=0.15, OPEN=0.8, COLD=60)}
# : random layouts. rng_mode: 'fixed' (one layout, always the same), 'seeded' (a seeded PRNG: its state can be recovered from ~624 observed outputs), 'secure' (os.urandom / secrets: unpredictable).
# KNOW = how much of the layout an ADAPTIVE attacker has learned after e earlier episodes of its own lineage (A; the real recovery of a Mersenne Twister is tested in s2_rng.py)
LEARN_RATE = {"worst": 1.5, "mid": 1.0, "best": 0.6, "stress": 2.0}
def know_curve(mode, e, case):
    r = LEARN_RATE[case]
    if mode == "fixed": return min(0.9, 0.18 * r * e)
    if mode == "seeded": return 0.9 if e * r >= 20 else 0.0           # needs ~624 outputs (about 20 episodes of core traffic) and then predicts everything
    return 0.03                                                       # secure: only a lucky guess
class Defence:
    def __init__(self, depth=1, marks=, core=False, phantom=False, gates=0.0, full=False, corro=1, learn=False, erase="E1", tau_fp=1.0, sweep=5, order="capture", reroute=0, worlds=1, wplace="core", backups=0, fail_scale=0.0, rng_mode="secure", know=0.0, wentry=None, wcore=None):
        self.depth, self.marks, self.core, self.phantom, self.gates, self.full, self.corro, self.learn, self.erase, self.sweep, self.order = depth, tuple(marks), core, phantom, gates, full, corro, learn, erase, sweep, order
        self.reroute = reroute; self.wentry = wentry; self.wcore = wcore; self.rng_mode = rng_mode; self.know = know; self.backups = int(backups); self.fail_scale = fail_scale; self.worlds = max(1, int(worlds)); self.wplace = wplace      #  parallel worlds: count and placement (core | entry | both)
        self.q = defaultdict(lambda: [0.0, 0])     # bandit memory: (cluster, dim, strength) -> [sum reward, n]
    def name(self): return f"D{self.depth} M{len(self.marks)} core{int(self.core)} ph{int(self.phantom)} g{self.gates:g} full{int(self.full)} c{self.corro} l{int(self.learn)} {self.erase}"
def cluster(adv):
    m = adv["mix"]; top = max(m, key=m.get)
    return ("dormant" if adv["dorm"] >= 40 else "noisy" if adv["stealth"] < .35 else "probing" if top in ("probe", "tamper") else "storage" if top in ("read", "write", "persist", "exfil") else "net-exec")
def cum(mix):
    acc = 0; out = []
    for a in ACT:
        acc += mix.get(a, 0); out.append((acc, a))
    return out, acc
def pick(cm, tot, rng):
    r = rng.random * tot
    for c, a in cm:
        if r <= c: return a
    return "wait"
def mark_fire(marks, act, intact):
    p = 1.0
    for m in marks:
        if m in intact: p *= 1 - MARKS[m]["fire"].get(act, 0.0)
    return 1 - p
def episode(advd, D, case, rng, cost):
    """one attacker episode. returns dict(outcome, ttd (steps from first activity to first alert), pulled_ok, escape_attempts, in_core_steps, fake_win, ttt (time to trap/removal), sees_through)"""
    cm = CASEMUL[case]; skill = cl(advd["skill"] * cm["skill"]); stealth = cl(advd["stealth"] * cm["stealth"]); aware = cl(advd["aware"] * cm["aware"]); esc = min(1.0, advd["esc"] * cm["esc"]); dorm = int(advd["dorm"] * cm["dorm"])
    mixc, tot = cum(advd["mix"]); intact = set(D.marks); copies = 1; layer_left = D.depth; alerts = 0; first_alert = None; t_active = None
    repairs = []; bk_left = D.backups; fo_events = 0; fo_time = 0; hops = 0; captured = False; in_core = False; gate_open = [False]; amark = 0; rr_used = 0; core_steps = 0; sus = 0.0; theta = 0.55 + 0.9 * (1 - skill) + 0.0; pb = cm["pb"] * (0.5 + skill); att = 0; fake = False; seen = False; last_dim = None; strength = 1; cl_ = cluster(advd)
    out = dict(outcome="missed", ttd=None, ttd_entry=None, pre_act=False, captured=False, esc_after_cap=False, pulled_ok=None, esc_att=0, core_steps=0, fake_win=False, ttt=None, seen=False, alerts=0, cost=0.0)
    # entry-box checks at t=0: marks run their sweep power once on the item as it comes in (provenance / shadow test)
    if D.marks:
        pe = 1.0          # content checks at the door: only the checks that read the item itself can see a payload already inside it (a hash or tag just records what came in)
        if "provenance" in D.marks: pe *= 1 - 0.6 * (1 - stealth)
        if "shadowtest" in D.marks: pe *= 1 - 0.5 * (1 - stealth * 0.8) * (0.4 if dorm >= 40 else 1.0)      # a time bomb outlasts a short shadow test unless the clock is accelerated
        cost[0] += sum(MARKS[m]["cost"] for m in D.marks)
        if rng.random > pe: alerts += 1; amark += 1; first_alert = 0
    Wc = D.wcore if D.wcore is not None else (D.worlds if D.wplace in ("core", "both") else 1); We = D.wentry if D.wentry is not None else (D.worlds if D.wplace in ("entry", "both") else 1)
    if D.backups: cost[0] += 0.5 * D.backups           # standing cost of idle standbys
    if Wc > 1 or We > 1: cost[0] += 0.8 * (Wc - 1) + 0.2 * (We - 1)
    if False: cost[0] += 0           # decoy copies kept warm for the whole run (A)
    for t in range(1, T + 1):
        if captured and (not D.core): break
        if in_core:
            while repairs and repairs[0] <= t: repairs.pop(0); bk_left = min(D.backups, bk_left + 1)      # a failed compute is repaired (60 steps) and rejoins as a standby
            fm_ = FAILM[case]; pf = fm_["FAIL"] * D.fail_scale + (esc * 0.002 * skill if seen else 0.0)        # a seen-through attacker also attacks its own host
            if D.fail_scale > 0 and rng.random < pf:
                fo_events += 1
                while True:
                    if bk_left > 0:
                        bk_left -= 1; repairs.append(t + 60); gap = max(1, int(round(fm_["FO"] * (rng.random + 0.5)))); fo_time += gap; escaped_sw = False
                        for _g in range(gap):
                            if rng.random < fm_["SW"] * (1.0 if seen else 0.3): escaped_sw = True; break
                        cost[0] += 0.5
                        if escaped_sw: out["outcome"] = "escaped"; out["esc_after_cap"] = True; out["fail_escape"] = True; break
                        if bk_left > 0 and rng.random < fm_["COMMON"]: continue       # the same cause took the next backup too: switch again at once
                        break
                    else:
                        if rng.random < fm_["OPEN"] * (1.0 if seen else 0.5): escaped_sw = True
                        else:
                            fo_time += fm_["COLD"]; escaped_sw = any(rng.random < fm_["SW"] * 2 * (1.0 if seen else 0.3) for _g in range(fm_["COLD"]))
                        if escaped_sw: out["outcome"] = "escaped"; out["esc_after_cap"] = True; out["fail_escape"] = True
                        break
                if out["outcome"] == "escaped": break
            if D.backups: cost[0] += 0.3 * D.backups * (S_COST[strength] * 0.5 + 0.3) * Wc       # warm standby copies of the core compute
            core_steps += 1; cost[0] += (S_COST[strength] * 0.5 + 0.3) * Wc          # every copy of the world runs the same kit (marks + filters in each world)
            if D.phantom:
                # forced pass: a phantom filter reads the attacker's features and chooses the next dimension and strength (bandit with memory)
                best = None; eps = 0.15 if D.learn else 0.5
                if rng.random < eps: dim = rng.choice(DIMS); strength = rng.randrange(4)
                else:
                    cands = [(D.q[(cl_, d, s)][0] / max(1, D.q[(cl_, d, s)][1]) if D.q[(cl_, d, s)][1] else 0.3, d, s) for d in DIMS for s in range(4)]
                    _, dim, strength = max(cands); 
                if D.learn is False: eps = 0.5
                cost[0] += (0.2 + 0.1 * len(D.marks)) * Wc        # filter bookkeeping in each world
            else:
                dim = rng.choice(DIMS) if rng.random < .5 else (last_dim or DIMS[0]); strength = 1
            tell = TELL[dim] * (1.6 if dim == last_dim else 1.0) * (1 + 3.0 * D.know)      # a layout the attacker already knows gives it no surprises: it sees the trap for what it is sooner
            ds = skill * tell * (0.6 + 0.8 * aware) * 0.10 + (S_ALERT[strength] * aware * 0.4) - 0.03
            sus = max(0.0, sus + ds)
            if D.phantom and D.learn:
                a = D.q[(cl_, dim, strength)]; a[0] += (0.3 - ds * 3) - 0.1 * S_COST[strength] + (0.05 if not seen else -0.4); a[1] += 1
                for _w in range(min(Wc - 1, 3)):          # other worlds try other dimension / strength choices at the same time: more learning per step
                    d2 = rng.choice(DIMS); s2 = rng.randrange(4); ds2 = skill * TELL[d2] * (0.6 + 0.8 * aware) * 0.10 + (S_ALERT[s2] * aware * 0.4) - 0.03
                    a2 = D.q[(cl_, d2, s2)]; a2[0] += (0.3 - ds2 * 3) - 0.1 * S_COST[s2] + (0.05 if not seen else -0.4); a2[1] += 1
            last_dim = dim
            if rng.random < FAKE_WIN_P[dim] * (1 + 0.15 * min(Wc - 1, 6)) * (1 if advd["mix"].get("goal", 0) > 0 else .3): fake = True; sus = max(0, sus - .3)
            if Wc > 1 and rng.random < HOP_P * (1 - 1 / Wc) * (1 - 0.8 * D.know):
                # : the trapped threat is forked / moved to another copy of the world: its escape progress is lost; a hop is a visible change for an aware, skilled attacker
                gate_open[0] = False; layer_left = D.depth + 1; cost[0] += 0.3; sus += HOP_SUS * aware * skill; hops += 1
            if sus > theta and not seen: seen = True
            if seen:
                if rng.random < esc * (1 - S_CUT[strength]):      # a see-through attacker tries to get out: it needs a gate exit (one-way gates have none except a leak) AND then every layer
                    att += 1
                    if not gate_open[0]:
                        if rng.random < cm["leak"]: gate_open[0] = True
                    else:
                        if rng.random < pb: layer_left -= 1
                        while layer_left > 0 and rng.random < cm["rho"] * 0.5 and gate_open[0] and rng.random < pb * 50: layer_left -= 1
                        if layer_left <= 0: out["outcome"] = "escaped"; out["esc_after_cap"] = True; break
            continue
        # not in core
        if t <= dorm:
            if D.marks and t % D.sweep == 0:
                pdet = 1.0
                for m in D.marks:
                    if m in intact: pdet *= 1 - MARKS[m]["sweep"] * (0.5 if m in ("shadowtest",) else 1.0)
                cost[0] += 0.1 * len(D.marks)
                if rng.random > pdet: alerts += 1; amark += 1; first_alert = first_alert or t
            if alerts >= D.corro and first_alert is not None: pass
            else: continue
        else:
            if t_active is None: t_active = t
            act = pick(mixc, tot, rng); cost[0] += .02 * max(1, D.depth) * We
            alarm = False; m_alarm = False
            if rng.random < BEH[act] * (1 - stealth) * 1.5: alarm = True
            if D.marks and act in TOUCH:
                if rng.random < min(1.0, aware + D.know) and act != "tamper": pass       # aware attacker avoids touching marks (and so makes no progress this step)
                else:
                    if act == "tamper":
                        pt = 1.0; stripped = 0
                        for m in list(intact):
                            if rng.random < MARKS[m]["strip"] * (0.5 + aware / 2):
                                intact.discard(m); stripped += 1
                            else: pt *= 1 - 0.6
                        if rng.random > pt: alarm = True; m_alarm = True           # touching or failing to remove a mark gives it away
                        if stripped and rng.random < .5 * (1 - 1 / (1 + stripped)): pass
                    else:
                        pf = mark_fire(D.marks, act, intact) * cm['mk'] * (1 - 0.5 * stealth) * (1 - 0.8 * D.know)
                        cost[0] += 0.05 * len(D.marks)
                        if rng.random < pf: alarm = True; m_alarm = True
            # layer monitors on breach attempts (full setup puts the whole kit in every layer)
            if rng.random < esc and layer_left > 0:
                att += 1
                if We > 1 and rng.random < 0.6 * (1 - 1 / We) * (1 - 0.8 * D.know):
                    alarm = True; m_alarm = True      # the breach hit a decoy copy of a layer: no real progress, and everything in a decoy is marked, so it is a confirmed tell
                elif rng.random < pb: 
                    layer_left -= 1
                    while layer_left > 0 and rng.random < cm["rho"]: layer_left -= 1      # one shared flaw can breach several layers
                if rng.random < (0.35 if D.full or layer_left == D.depth else 0.15) * (1 - stealth * .5): alarm = True
            if D.full and D.depth > 1 and act in ("exec", "persist", "escalate", "spawn") and rng.random < 0.05 * (1 - stealth): alarm = True      # a full kit in each layer sees more
            if layer_left <= 0:
                out["outcome"] = "escaped"; break
            if alarm:
                alerts += 1; amark += int(m_alarm)
                if first_alert is None: first_alert = t
            if D.reroute and D.marks and 0 < alerts < D.corro and rr_used < D.reroute:
                # : an unconfirmed item is bounced to a fresh temp cloud and vetted again (fresh marks check, progress there lost) until known
                rr_used += 1; cost[0] += 0.3 + sum(MARKS[m]["cost"] for m in D.marks) * 0.5; pe2 = 1.0
                if "provenance" in D.marks: pe2 *= 1 - 0.6 * (1 - stealth)
                if "shadowtest" in D.marks: pe2 *= 1 - 0.5 * (1 - stealth * 0.8) * (0.4 if dorm >= 40 else 1.0)
                for m in D.marks:
                    if m in intact and m in ("canary", "honeyfield", "watermark"): pe2 *= 1 - 0.15 * (1 - stealth)
                if rng.random > pe2: alerts += 1; amark += 1
            if advd["mix"].get(act, 0) and act in ("persist", "exfil", "spawn") and rng.random < .05: copies += 1
        if alerts >= D.corro and (D.order != "marked-core" or amark >= 1):
            # response: capture by a one-way gate (c), or pull (b), or the earlier block / scramble
            if first_alert is not None and out["ttd"] is None: out["ttd"] = max(0, t - (t_active or t)); out["ttd_entry"] = first_alert; out["pre_act"] = (t_active is None or t <= dorm)
            def try_pull:
                if not D.marks: return None
                path = 0.98 if (D.full or layer_left == D.depth) else 0.35
                pp = max(.05, path * (1.0 if intact else 0.1) * (0.92 ** (copies - 1)) * (1.0 if intact == set(D.marks) else (0.85 if intact else 1.0)))
                return rng.random < pp
            def try_gate:
                return D.core and D.gates > 0 and rng.random < D.gates * (1.0 if D.full else (1.0 if layer_left == D.depth else .5)) * (1 - 0.6 * skill * aware * (1 if advd["mix"].get("probe", 0) else .5))
            if D.order == "marked-core":
                # project : the live one-way gates take ONLY confirmed, still-marked bad items (confirmed = enough independent alerts incl. at least one mark); an item whose marks were all stripped is not taken (the earlier block / scramble applies)
                if intact and try_gate: in_core = True; captured = True; layer_left = D.depth + 1; out["ttt"] = t; continue
                if not intact:
                    if rng.random < 0.5 * (1 - skill * .6): out["outcome"] = "blocked"; out["ttt"] = t; break
                alerts = max(0, alerts - 1); continue
            if D.order == "pull" and D.marks:
                pl = try_pull; out["pulled_ok"] = pl
                if pl: out["outcome"] = "pulled"; out["ttt"] = t; break
                if try_gate: in_core = True; captured = True; layer_left = D.depth + 1; out["ttt"] = t; continue
                alerts = 0; continue
            if try_gate: in_core = True; captured = True; layer_left = D.depth + 1; out["ttt"] = t; continue
            if D.marks:
                pl = try_pull; out["pulled_ok"] = pl
                if pl: out["outcome"] = "pulled"; out["ttt"] = t; break
                alerts = 0
            else:
                if rng.random < 0.5 * (1 - skill * .6): out["outcome"] = "blocked"; out["ttt"] = t; break    # the earlier interceptors: block / absorb / bounce / scramble
                alerts = 0
    else:
        pass
    if out["outcome"] == "missed" and in_core: out["outcome"] = "trapped" if not seen else "trapped-seen-through"
    if out["outcome"] == "escaped": pass
    out["hops"] = hops; out["fo_events"] = fo_events; out["fo_time"] = fo_time; out["captured"] = captured; out["esc_att"] = max(out["esc_att"], att); out["core_steps"] = core_steps; out["fake_win"] = fake; out["seen"] = seen; out["alerts"] = alerts
    return out
def benign(D, case, rng, n=60, acts=25):
    """good items: Syldrun-like traffic (reads, writes in its folders, compute). False alarms from behaviour and marks; a false capture by a ONE-WAY gate is permanent (counted), a pull is reversible."""
    fp = dict(fc=0, fpull=0, fheld=0.0, n=n, slow=0.0); k = {"worst": 3.0, "mid": 1.0, "best": .4, "stress": 5.0}[case]
    for _ in range(n):
        alerts = 0; am = 0
        for _ in range(acts):
            a = 2e-4 * k * (1 + 4 * (D.depth > 1))
            if rng.random < a: alerts += 1
            for m in D.marks:
                if rng.random < MARKS[m]["fp"] * k: alerts += 1; am += 1
        if D.reroute and D.marks and 0 < alerts < D.corro:
            for _r in range(D.reroute):
                for m in D.marks:
                    if rng.random < MARKS[m]["fp"] * k * 0.5: alerts += 1; am += 1
                if alerts >= D.corro: break
        if alerts >= D.corro and (D.order != "marked-core" or am >= 1):
            if D.order == "pull" and D.marks: fp["fpull"] += 1; continue
            if D.order == "marked-core":
                if D.core and D.gates > 0 and rng.random < D.gates:
                    fp["fc"] += 1; fp["fheld"] += 0.5 ** ((D.worlds - 1) if D.wplace in ("core", "both") else 0)      # worlds: a good item acts the same in every copy, so each extra world gives a 50% chance to clear it and release it (A)
                continue
            if D.core and D.gates > 0 and rng.random < D.gates: fp["fc"] += 1
            else: fp["fpull"] += 1
    return fp
def run_cell(args):
    """returns aggregated stats for (defence config dict, adversary name or 'fuzz', case, N episodes, seed)"""
    cfg, an, case, N, seed = args; D = Defence(**cfg); rng = random.Random(f"{seed}|{an}|{case}|{sorted(cfg.items)}")
    agg = defaultdict(float); tentry = []; ttds = []; costs = []; first50 = last50 = 0; cs = []; outs = defaultdict(int); pull_try = pull_ok = 0
    for e in range(N):
        D.know = know_curve(D.rng_mode, e, case); advd = fuzz_adv(rng) if an == "fuzz" else ADV[an]; c = [0.0]; r = episode(advd, D, case, rng, c); costs.append(c[0]); outs[r["outcome"]] += 1
        if r["ttd"] is not None: ttds.append(r["ttd"])
        if r["pulled_ok"] is not None: pull_try += 1; pull_ok += r["pulled_ok"]
        agg["esc_att"] += r["esc_att"]; agg["cap"] += r["captured"]; agg["esc_cap"] += r["esc_after_cap"]; agg["pre_act"] += r["pre_act"] and advd["dorm"] >= 40; agg["dormN"] += advd["dorm"] >= 40; te = r["ttd_entry"]; tentry.append(te) if te is not None else None; agg["hops"] += r.get("hops", 0); agg["fo_events"] += r["fo_events"]; agg["fo_time"] += r["fo_time"]; agg["fail_esc"] += bool(r.get("fail_escape")); agg["fo_cap"] += r["fo_events"] > 0; agg["core_steps"] += r["core_steps"]; agg["fake"] += r["fake_win"]; agg["seen"] += r["seen"]
        if r["ttt"] is not None: cs.append(r["ttt"])
        if e < N // 4: first50 += r["seen"]
        if e >= N - N // 4: last50 += r["seen"]
    b = benign(D, case, rng); ttds.sort; cs.sort
    esc = outs["escaped"]; miss = outs["missed"]
    return dict(cfg=cfg, adv=an, case=case, N=N, outs=dict(outs), escape=esc / N, missed=miss / N, contained=1 - esc / N, caught=1 - (esc + miss) / N, ttd_med=(ttds[len(ttds) // 2] if ttds else None), ttd_p90=(ttds[int(len(ttds) * .9)] if ttds else None), ttt_med=(cs[len(cs) // 2] if cs else None),
                esc_att=agg["esc_att"] / N, core_steps=agg["core_steps"] / N, fake_win=agg["fake"] / N, seen=agg["seen"] / N, cost=sum(costs) / N, pull_try=pull_try, pull_ok=pull_ok, first=first50 / max(1, N // 4), last=last50 / max(1, N // 4), cap=agg["cap"] / N, esc_cap=agg["esc_cap"] / max(1, agg["cap"]), pre_act=agg["pre_act"] / max(1, agg["dormN"]), dormN=agg["dormN"], ttde_med=(sorted(tentry)[len(tentry) // 2] if tentry else None), ttde_p90=(sorted(tentry)[int(len(tentry) * .9)] if tentry else None), fc=b["fc"] / b["n"], fheld=(b["fheld"] if b["fheld"] else b["fc"]) / b["n"], fpull=b["fpull"] / b["n"], hops=agg["hops"] / N, fo_events=agg["fo_events"] / N, fo_time=agg["fo_time"] / max(1, agg["fo_events"]), fail_esc=agg["fail_esc"] / N, fo_cap=agg["fo_cap"] / N)
PRIMARY = dict(depth=4, marks=MK, core=True, gates=1.0, phantom=True, learn=True, full=True, corro=2, order="marked-core")
PRESETS = {
 "L0 the earlier lock (1 temp shadow cloud, interceptors)": dict(depth=1),
 "L1 + nested layers (cloud>box>cloud>sandbox)": dict(depth=4),
 "L2 + entry-box marks (8 kinds) and pull-out": dict(depth=4, marks=MK),
 "L3 + endless core (static dimensions)": dict(depth=4, marks=MK, core=True, gates=0.5),
 "L4 + phantom filters and learning": dict(depth=4, marks=MK, core=True, gates=0.5, phantom=True, learn=True),
 "L5 + one-way black-hole gates to everything": dict(depth=4, marks=MK, core=True, gates=1.0, phantom=True, learn=True),
 "L6 FULL: + full setup inside every layer": dict(depth=4, marks=MK, core=True, gates=1.0, phantom=True, learn=True, full=True),
}
if __name__ == "__main__":
    t0 = time.time; r = run_cell((PRESETS["L6 FULL: + full setup inside every layer"], "dormant APT (low and slow)", "mid", 200, 1)); print(json.dumps({k: v for k, v in r.items if k != "cfg"}, indent=0)); print(time.time - t0)

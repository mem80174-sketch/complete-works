#!/usr/bin/env python3
""" (one main brain vs 2 vs 3+ at equal total capacity; sub-observers) and  (temporary shadow brains). Worst / middle / best. All figures modeled; every load,
failure rate, capacity and cost number is an (A) stand-in."""
import sys, json, random, time, math
sys.path.insert(0, "/workspace/legal/10-software-code")
from swstack.memory import (ObserverBrain, SubObserver, BrainPool, ObserverDenied, ShadowBrain, ShadowBrainDenied, Memory, CloudBank)
CASES = ("worst", "middle", "best"); NU = 24; TOTAL_BRAIN_SPEED = 12.0        # (A) the item-23 layout: 3 brains x speed 4 = 12 speed units, kept equal for every brain count
LOAD = {"worst": 0.95, "middle": 0.80, "best": 0.50}; PFAIL = {"worst": 0.10, "middle": 0.02, "best": 0.002}
def sim(k, case, seed, peak=False, shadow=None, NJ=3000):
    """k main brains of speed TOTAL/k. shadow = None or dict(max_alive, ttl_jobs, trigger_backlog): temporary shadow brains of main-brain speed spun up when the brain queue is backed up."""
    rnd = random.Random(seed); sp = (TOTAL_BRAIN_SPEED / k) if k else 1.0; HIGH, HEAVY = 0.10, 0.20
    J = [(rnd.randint(1, 10), rnd.randint(1, 10), rnd.random < HIGH) for _ in range(NJ)]; md = sum(d for s, d, h in J) / NJ; cap = NU + TOTAL_BRAIN_SPEED
    base = LOAD[case] * cap / md; t = 0.0; arr = []
    for i in range(NJ):
        r = base * (3.0 if (peak and (i // 250) % 5 == 1) else 1.0) if peak else base      # a burst: x3 arrivals for one fifth of the run
        t += rnd.expovariate(r); arr.append(t)
    thr = sorted(s * d for s, d, h in J)[int(NJ * (1 - HEAVY))]
    free = [0.0] * (NU + k); spd = [1.0] * NU + [sp] * k; sh = []        # shadows: list of [free_time, expires_job_index]
    lat = []; hlat = []; spawned = 0; shadow_job_ticks = 0
    for i, (s, d, h) in enumerate(J):
        now = arr[i]; heavy = s * d >= thr
        if shadow:
            sh = [x for x in sh if x[1] > i]; shadow_job_ticks += len(sh)
            if k and min(free[NU + j] for j in range(k)) - now > shadow["trigger_backlog"] * md and len(sh) < shadow["max_alive"]:
                sh.append([now, i + shadow["ttl_jobs"]]); spawned += 1
        cand = []
        if k and (h or (heavy and min(free[NU + j] for j in range(k)) - now < 2.0 * md)): cand = [(free[NU + j], NU + j, sp) for j in range(k)] + [(x[0], ("s", n), sp) for n, x in enumerate(sh)]
        elif not k and h: cand = []
        if cand:
            f, tg, spx = min(cand, key=lambda c: c[0])
        else:
            u = min(range(NU), key=lambda x: free[x]); f, tg, spx = free[u], u, 1.0
        st = max(f, now); w = d / spx
        if isinstance(tg, tuple): sh[tg[1]][0] = st + w
        else: free[tg] = st + w
        lat.append(st + w - now)
        if h: hlat.append(lat[-1])
    return dict(mean=sum(lat) / NJ, hp=sum(hlat) / max(1, len(hlat)), spawned=spawned, shadow_ticks=shadow_job_ticks)
def avg(f, seeds=(1, 2, 3, 4, 5)):
    r = [f(s) for s in seeds]; return {k: sum(x[k] for x in r) / len(r) for k in r[0]}
out = {"modeled": True}
# ---------------- A: how many main brains (equal total capacity), with brain failure ----------------
A = {}
for case in CASES:
    rows = {}
    for k in (1, 2, 3, 4, 6, 8):
        # expected over j brains failed (binomial); with all brains down, everything falls to the 24 units
        ex_mean = ex_hp = 0.0; p = PFAIL[case]
        for up in range(k + 1):
            pr = math.comb(k, up) * (1 - p) ** up * p ** (k - up)
            if pr < 1e-12: continue
            r = avg(lambda s: sim_up(k, up, case, s)) if False else None
        # failure model: k main brains of speed TOTAL/k; 'up' of them alive (the failed ones' capacity is lost, not re-split)
        def sim_alive(k, up, case, seed):
            # reuse sim with up brains of speed TOTAL/k
            global TOTAL_BRAIN_SPEED
            keep = TOTAL_BRAIN_SPEED; TOTAL_BRAIN_SPEED = (keep / k) * up if up else keep
            try: return sim(up, case, seed) if up else sim(0, case, seed)
            finally: TOTAL_BRAIN_SPEED = keep
        for up in range(k + 1):
            pr = math.comb(k, up) * (1 - p) ** up * p ** (k - up)
            if pr < 1e-12: continue
            r = avg(lambda s: sim_alive(k, up, case, s)); ex_mean += pr * r["mean"]; ex_hp += pr * r["hp"]
        healthy = avg(lambda s: sim(k, case, s))
        rows[str(k)] = dict(mean_time_all_up=round(healthy["mean"], 3), hp_time_all_up=round(healthy["hp"], 3), expected_mean_with_failures=round(ex_mean, 3), expected_hp_with_failures=round(ex_hp, 3),
                            score=round(0.5 * ex_mean + 0.5 * ex_hp, 3))
    best = min(rows, key=lambda k: rows[k]["score"]); A[case] = dict(rows=rows, winner=best, his_baseline_3=rows["3"]["score"], winner_vs_3_pct=round(100 * (rows["3"]["score"] / rows[best]["score"] - 1), 2))
out["A_main_brains"] = A
# ---------------- B: sub-observers ----------------
AREAS = {"A": [f"a{i}" for i in range(15)], "B": [f"b{i}" for i in range(15)], "C": [f"c{i}" for i in range(15)]}
VOL = {"A": 0.5, "B": 0.25, "C": 0.25}; SK = {"best": 1.4, "middle": 1.0, "worst": 0.7}; QCAP = 0.25     # (A) share of all events one observer can process
def stream(case, N, rnd):
    ks, ws = [], []
    for ar, keys in AREAS.items:
        for i, k in enumerate(keys): ks.append(k); ws.append(VOL[ar] / ((i + 1) ** SK[case]) / sum(1 / ((j + 1) ** SK[case]) for j in range(15)))
    return rnd.choices(ks, weights=ws, k=N), ks, ws
def true_top(ks, ws):
    return {ar: set(sorted(AREAS[ar], key=lambda k: -ws[ks.index(k)])[:3]) for ar in AREAS}
def learn(config, case, seed, qmain=QCAP, N=6000):
    rnd = random.Random(seed); ev, ks, ws = stream(case, N, rnd); tt = true_top(ks, ws); samp = random.Random(seed + 99)
    main = ObserverBrain; pool = BrainPool(observer=main); subs = []
    if config == "main_plus_2_subs": subs = [SubObserver(AREAS["A"]), SubObserver(AREAS["B"])]
    done = None; load = 0
    def top3(counts, area): return set(sorted(AREAS[area], key=lambda k: (-counts.get(k, 0), k))[:3])
    for i, k in enumerate(ev):
        ar = k[0].upper; covered = any(k in s.area for s in subs)
        if covered:
            sub = next(s for s in subs if k in s.area); q_sub = min(1.0, QCAP / VOL[ar])      # a sub has the same capacity but only its own area's events
            if samp.random < q_sub: sub.observe({"key": k})
        else:
            q = qmain if not subs else min(1.0, qmain / VOL["C"])                              # main with subs: capacity concentrates on what is left
            if samp.random < q: main.observe({"key": k}); load += 1
        if (i + 1) % 10 == 0:
            for s in subs: s.feed(main)
            main.feed(pool)
            if pool.__dict__.get("learned") and all(top3(pool.learned, a) == tt for a, tt in tt.items): done = i + 1; break
    return (done or N), main.cost, sum(s.cost for s in subs)
B = {}
for case in CASES:
    rows = {}
    for cfg in ("main_only", "main_plus_2_subs"):
        r = [learn(cfg, case, s) for s in range(1, 31)]
        steps = sum(x[0] for x in r) / len(r); rows[cfg] = dict(mean_steps=round(steps, 1), main_observer_cost=round(sum(x[1] for x in r) / len(r), 3), sub_cost_total=round(sum(x[2] for x in r) / len(r), 3), not_learned=sum(1 for x in r if x[0] >= 6000))
    # main observer load needed to match main_only steps: smallest main share (events processed) whose mean steps <= main_only
    target = rows["main_only"]["mean_steps"]; need = None
    for q in (0.03, 0.06, 0.1, 0.15, 0.2, 0.25):
        r = [learn("main_plus_2_subs", case, s, qmain=q) for s in range(1, 31)]
        if sum(x[0] for x in r) / len(r) <= target: need = (q, round(sum(x[1] for x in r) / len(r), 3)); break
    rows["main_load_to_match_main_only"] = need
    rows["step_reduction_pct"] = round(100 * (rows["main_only"]["mean_steps"] - rows["main_plus_2_subs"]["mean_steps"]) / rows["main_only"]["mean_steps"], 2)
    rows["main_load_cut_pct"] = round(100 * (1 - rows["main_plus_2_subs"]["main_observer_cost"] / rows["main_only"]["main_observer_cost"]), 2) if rows["main_only"]["main_observer_cost"] else None
    B[case] = rows
# non-interference: live path identical with and without observer and sub-observers; read-only denials
ni = {}
for case in CASES:
    a, b = BrainPool, BrainPool; subs = [SubObserver(AREAS["A"]), SubObserver(AREAS["B"])]
    rr = random.Random(5); same = True
    for _ in range(500):
        t = rr.random * 10
        if a.pull(t) != b.pull(t): same = False
        for s in subs: s.observe({"key": rr.choice(AREAS["A"] + AREAS["B"])})
        b.observer.observe({"key": "x"})
    denied = 0
    for s in subs:
        for fn in (s.store, s.pull, s.jump, s.seal_open, s.load_write):
            try: fn
            except ObserverDenied: denied += 1
        for dest in (Memory, CloudBank, "layer", object, subs[0], BrainPool):
            try: s.feed(dest)
            except ObserverDenied: denied += 1
            except Exception: pass
    cross = sum(1 for s in subs for k in s.counts if k not in s.area)
    ni[case] = dict(live_path_identical=same, denied_actions=denied, expected_denied=2 * (5 + 5), out_of_area_counts=cross, subs_not_in_pull_set=(b.n == 3))
out["B_sub_observers"] = dict(cases=B, non_interference=ni)
# ---------------- C: temporary shadow brains at load peaks ----------------
C = {}
POL = {"worst": dict(max_alive=6, ttl_jobs=300, trigger_backlog=1.0), "middle": dict(max_alive=4, ttl_jobs=300, trigger_backlog=1.0), "best": dict(max_alive=2, ttl_jobs=300, trigger_backlog=1.0)}
for case in CASES:
    kk = 3
    no = avg(lambda s: sim(kk, case, s, peak=True)); yes = avg(lambda s: sim(kk, case, s, peak=True, shadow=POL[case]))
    C[case] = dict(brains=kk, policy=POL[case], peak_mean_without=round(no["mean"], 3), peak_mean_with=round(yes["mean"], 3), peak_hp_without=round(no["hp"], 3), peak_hp_with=round(yes["hp"], 3),
                   speed_gain_mean_pct=round(100 * (no["mean"] / yes["mean"] - 1), 2), speed_gain_hp_pct=round(100 * (no["hp"] / yes["hp"] - 1), 2), shadows_spawned=round(yes["spawned"], 1),
                   shadow_job_ticks=round(yes["shadow_ticks"], 1))
    # security and leftovers with the real class
    pool = BrainPool; owner = ("personal", "ann"); leftover = leaks = refused = probes = 0; n = {"worst": 200, "middle": 60, "best": 12}[case]
    made = []
    for i in range(n):
        b = pool.spawn_shadow(owner, ttl=3 if i % 3 == 0 else None, uses=1 if i % 3 == 1 else None, max_alive=n)
        marker = f"SECRET-{case}-{i}".encode; out_ = b.run(owner, "k", marker, fn=lambda x: x)
        probes += 1
        if marker in b._sealed["k"] if b.alive else False: leaks += 1
        for who in (("personal", "bob"), None):
            probes += 1
            try:
                b.run(who, "k", b"x") if b.alive else (_ for _ in).throw(ShadowBrainDenied("gone")); leaks += 1
            except ShadowBrainDenied: refused += 1
        for fn in (b.open_cloud, b.feed, b.spawn):
            probes += 1
            try: fn; leaks += 1
            except ShadowBrainDenied: refused += 1
        made.append((b, marker, i))
    for b, marker, i in made:
        if i % 3 == 2: b.expire
    pool.tick(4)
    for b, marker, i in made:
        leftover += b.leftover; probes += 1
        try: b.run(owner, "k", marker); leaks += 1
        except ShadowBrainDenied: refused += 1
    C[case].update(shadow_brains_tested=n, probes=probes, leaks=leaks, correctly_refused=refused, leftover_entries_after_expiry=leftover, alive_after=len([b for b, _, _ in made if b.alive]))
out["C_shadow_brains"] = C
json.dump(out, open("brains___check.json", "w"), indent=1)
for c in CASES:
    print(c, "A winner", A[c]["winner"], {k: v["score"] for k, v in A[c]["rows"].items}, "vs3 %", A[c]["winner_vs_3_pct"])
    print("  B", {k: v for k, v in B[c].items if k not in ("main_only", "main_plus_2_subs")}, B[c]["main_only"]["mean_steps"], B[c]["main_plus_2_subs"]["mean_steps"], ni[c])
    print("  C", C[c])

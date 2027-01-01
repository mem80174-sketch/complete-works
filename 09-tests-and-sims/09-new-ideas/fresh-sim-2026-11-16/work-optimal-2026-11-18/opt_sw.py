#!/usr/bin/env python3
"""Optimal amounts for every software tunable (-, software first). Worst / middle / best everywhere. Coordinate descent inside coupled groups, repeated until the
largest worst-case gain in a full pass is below 0.1%. Each result is checkpointed (ck/); a rerun resumes. Baselines = the words or the saved/tested values; every cost weight,
fault rate and workload number is (A) a modeled stand-in. Open TODO(project) items are NOT decided: they are run as sensitivity cases and reported separately."""
import sys, os, json, math, random, bisect, heapq, time, hashlib
H = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"
sys.path.insert(0, "/workspace/legal/10-software-code")
from swstack import layers as L
from swstack.memory import ObserverBrain, BrainPool
HERE = os.path.dirname(os.path.abspath(__file__)); CK = os.path.join(HERE, "ck"); os.makedirs(CK, exist_ok=True)
CASES = ("worst", "middle", "best")
EPS = 0.1                                     # percent: stop when the largest worst-case gain in a pass is below this
# ----- engine with the spare fraction as a parameter (the engine file is not edited) -----
src = open(H + "/work-match-2026-11-18/engine.py").read.replace("pgood(max(E,20),0.05,f)", "pgood(max(E,20),SPARE,f)")
E = {"__name__": "engine_param", "SPARE": 0.05}; exec(compile(src.split('if __name__=="__main__":')[0], "engine_param", "exec"), E)
EC = {"worst": "worst", "middle": "mid", "best": "best"}
TIM = json.load(open(H + "/work-match-2026-11-18/timing_check.json"))
# ---------- profiles: Commercial / Military / Private (A weights), regions (A site counts) ----------
PROFILE = {"Commercial": dict(leak_w=1.0, outage_w=20.0, cost_w=1.0), "Military": dict(leak_w=10.0, outage_w=200.0, cost_w=0.5), "Private": dict(leak_w=3.0, outage_w=50.0, cost_w=1.0)}
SITES = {"US": 5, "allies": 3, "global": 8}
# ---------- cache of tested results: reuse across passes and reruns ----------
CACHE_F = os.path.join(CK, "_cache.json"); CACHE = json.load(open(CACHE_F)) if os.path.exists(CACHE_F) else {}
def cached(key, fn):
    if key not in CACHE: CACHE[key] = fn
    return CACHE[key]
def save_cache: json.dump(CACHE, open(CACHE_F, "w"))
LOG = []
def log(msg): LOG.append(msg); print(msg, flush=True)

# =============== models: each returns J (higher is better) for (value, case) ===============
# --- G1 brains, observer, wait servers ---
def brain_sim(k, case, seed, NJ=2500):
    rnd = random.Random(seed); NU, BS, HIGH, HEAVY = 24, 4.0, 0.10, 0.20; LOAD = {"worst": 0.95, "middle": 0.80, "best": 0.50}[case]
    J = [(rnd.randint(1, 10), rnd.randint(1, 10), rnd.random < HIGH) for _ in range(NJ)]; md = sum(d for s, d, h in J) / NJ
    cap = NU + 3 * BS; lam = LOAD * cap / md; t = 0; arr = []
    for _ in range(NJ): t += rnd.expovariate(lam); arr.append(t)
    thr = sorted(s * d for s, d, h in J)[int(NJ * (1 - HEAVY))]; free = [0.0] * (NU + k); lat = []; hlat = []
    for i, (s, d, h) in enumerate(J):
        now = arr[i]; heavy = s * d >= thr; units = range(NU); brains = range(NU, NU + k)
        use_brain = k > 0 and (h or (heavy and min(free[b] for b in brains) - now < 2.0 * md))
        if use_brain: tgt = min(brains, key=lambda x: free[x]); sp = BS
        else: tgt = min(units, key=lambda x: free[x]); sp = 1.0
        st = max(free[tgt], now); w = d / sp; free[tgt] = st + w; lat.append(st + w - now)
        if h: hlat.append(lat[-1])
    return sum(lat) / NJ, sum(hlat) / max(1, len(hlat))
def J_brains(k, case):
    def f:
        r = [brain_sim(k, case, s) for s in (1, 2, 3)]; mean = sum(x[0] for x in r) / 3; hp = sum(x[1] for x in r) / 3
        return 1.0 / (0.5 * hp + 0.5 * mean) / (1 + 0.02 * k)
    return cached(f"brains|{k}|{case}", f)
def learn_steps(q, fint, case, N=4000):
    skew = {"best": 1.4, "middle": 1.0, "worst": 0.7}[case]; keys = [f"k{i}" for i in range(20)]; w = [1.0 / ((i + 1) ** skew) for i in range(20)]
    true_top = [k for k, _ in sorted(zip(keys, w), key=lambda kv: -kv[1])][:3]
    rng = random.Random(1079 + len(case)); stream = rng.choices(keys, weights=w, k=N); samp = random.Random(5)
    ob = ObserverBrain; pool = BrainPool(observer=ob); seen = 0
    def top3(c): return [k for k, _ in sorted(c.items, key=lambda kv: (-kv[1], kv[0]))][:3]
    for i, k in enumerate(stream):
        if samp.random < q: ob.observe({"key": k}); seen += 1
        if (i + 1) % fint == 0: ob.feed(pool); 
        if pool.__dict__.get("learned") and top3(pool.learned) == true_top: return i + 1
    return N
def J_observer(x, case):          # x = (q, feed_interval)
    q, fi = x
    def f:
        st = sum(learn_steps(q, fi, case) for _ in range(1)) ; over = q * 0.01 + 0.05 / fi            # background cost units per event (A)
        return 1.0 / (st * (1 + over * 10))
    return cached(f"obs|{q}|{fi}|{case}", f)
def J_wait(n, case):
    def f:
        rnd = random.Random(11); P = {"worst": (80, 0.95, 4.0), "middle": (80, 0.8, 2.0), "best": (80, 0.5, 1.0)}[case]; nn, load, dur = P; t = 0.0; cmds = []
        lay = list(L.PRIORITY)
        for i in range(nn):
            t += rnd.expovariate(max(0.1, load * 2)); cmds.append(L.WaitCmd(i, lay[i % 6], t, rnd.random * dur + 0.1))
        r = L.schedule_priority_wait(cmds, n_servers=n)
        return 1.0 / (1 + r.mean_stall) / (1 + 0.03 * n)
    return cached(f"wait|{n}|{case}", f)
# --- G2 branches, spare %, lanes ---
def pgood(n, k, p):
    lp, lq = math.log(p), math.log(1 - p); tot = 0.0
    for i in range(0, k + 1): tot += math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * lp + (n - i) * lq)
    return min(1.0, tot)
PF = {"worst": 0.04, "middle": 0.01, "best": 0.001}
def route_eval(b, s, case, penal=True):
    """penal=True: each level of a b-way switch is log2(b)/3 times the saved 8-way level's loss, error and time (a b-way switch is built from log2(b) 2-way stages; (A));
    penal=False: the engine exactly as saved (per-level numbers do not depend on b: extrapolating beyond 8 is then unvalidated)."""
    E["SPARE"] = s; k = EC[case]; sv = {n: E["SW"][n][k] for n in ("err", "loss", "lat")}
    if penal:
        f = max(math.log2(b) / 3.0, 0.2)
        for n in sv: E["SW"][n][k] = sv[n] * f
    try: return E["evaluate"](, ("veins", b, "steer"), (1, 1, 1), 4096, k)
    finally:
        for n in sv: E["SW"][n][k] = sv[n]
def J_route_lane(x, case, lanes=4096):     # x = (branches, spare fraction): successful routes per ns x lane-set yield per area
    b, s = x
    def f:
        r = route_eval(b, s, case); y = pgood(lanes, int(lanes * s), PF[case])
        return (r["success"] * y / (1 + s)) / r["latency_ns"]
    return cached(f"route2|{b}|{s}|{lanes}|{case}", f)
# --- G3 filter depth, quick-dump, retries ---
DET = {"worst": 0.90, "middle": 0.97, "best": 0.995}; BADR = {"worst": 0.15, "middle": 0.05, "best": 0.01}
def J_depth(D, case, pen=1000.0, rho=0.1):
    def f:
        d = DET[case]; m = 1 - d; miss = m; cost = 0.0
        costs = [L.NAMED_OVERHEAD[k] * 0.01 for k in L.NAMED_FILTERS] + [0.02] + [0.02] * 8     # (A) 6 named + quick-dump layer; beyond that a repeated check
        alive = 1.0; tot = 0.0; miss_k = 1.0
        for i in range(D):
            c = costs[i] * 2                                    # both directions
            tot += alive * c; same = (i >= 7)
            miss_k *= (m if i == 0 else (1.0 if same else rho + (1 - rho) * m))
            alive = (1 - BADR[case]) + BADR[case] * miss_k
        escape = BADR[case] * miss_k
        return 1.0 / (tot + escape * pen + 1e-9)
    return cached(f"depth|{D}|{case}|{pen}|{rho}", f)
def J_quickdump(x, case):        # x = (capacity, speedup)
    cap, sp = x
    def f:
        rnd = random.Random(9); rate = {"worst": 0.9, "middle": 0.5, "best": 0.1}[case]; cost = 4.0; held = 0.0; lane = []; t = 0.0; n = 4000
        for _ in range(n):
            t += rnd.expovariate(rate); lane = [u for u in lane if u > t]
            if len(lane) < cap: lane.append(t + cost); held += cost / sp
            else: held += cost
        return 1.0 / (held / n) / (1 + 0.04 * cap + 0.01 * sp)
    return cached(f"qd|{cap}|{sp}|{case}", f)
def J_retries(r, case, pen=1e6):
    def f:
        T = TIM[EC[case]]; pw = 1 - T["latch_deskew"]["p_word_exact"]; BURST = {"worst": 1e-3, "middle": 1e-5, "best": 1e-7}[case]; HIT = {"worst": .6, "middle": .4, "best": .2}[case]
        COV = 0.9999999877; p = pw + BURST * HIT * (1 - {"worst": .9, "middle": .99, "best": .999}[case]); q = p * COV
        wrong = p * (1 - COV) * sum(q ** k for k in range(r + 1)); cut = q ** (r + 1); resend = sum(q ** k for k in range(1, r + 1))
        speed = 0.0 + 11 * 0.002 / T["cost"]["word_time_ns"] + resend + cut
        return 1.0 / (1 + speed + wrong * pen)
    return cached(f"retry|{r}|{case}|{pen}", f)
# --- G4 shadows ---
def shadow_run(cap, ttl, delay, case, U=20000, N=40000):
    s, per, share = {"worst": (0.8, 8000, 0.20), "middle": (1.0, 20000, 0.05), "best": (1.3, 0, 0.0)}[case]; rnd = random.Random(54)
    w = [1 / (i ** s) for i in range(1, U + 1)]; cum = []; t = 0
    for x in w: t += x; cum.append(t)
    perm = list(range(U)); short = {}; pend = {}; hits = 0; tm = 0.0; peak = 0; SH, LG, LK, EN = 0.3, 1.0, 0.2, 0.05
    for i in range(N):
        if per and i and i % per == 0:
            idx = rnd.sample(range(U), int(U * share)); vals = [perm[j] for j in idx]; rnd.shuffle(vals)
            for j, v in zip(idx, vals): perm[j] = v
        x = perm[min(bisect.bisect_left(cum, rnd.random * t), U - 1)]
        if ttl is not None and x in short and i - short[x] > ttl: del short[x]
        if x in short: hits += 1; tm += SH; short[x] = i
        else:
            tm += LG; add = True
            if delay is not None:
                f_ = pend.setdefault(x, i); add = (i - f_) >= delay
                if add: del pend[x]
            if add:
                if cap and len(short) >= cap: del short[min(short, key=short.get)]
                short[x] = i; tm += LK + EN
        if i % 2000 == 0 and ttl is not None:
            for k in [k for k, v in short.items if i - v > ttl]: del short[k]
        peak = max(peak, len(short))
    return tm / N, peak * 80 / 1000.0, hits / N       # mean lookup time, peak kbit (64 entry + 16 timer bits), hit rate
def J_shadow(x, case, wexp=0.0):  # x = (cap or None, ttl or None, delay or None)
    cap, ttl, dl = x
    def f:
        tm, kbit, hit = shadow_run(cap, ttl, dl, case)
        # memory weight (A): 1e-4 time units per kbit; exposure weight wexp (sensitivity): per kbit of resident entries
        return 1.0 / (tm + 1e-4 * kbit + wexp * kbit * 1e-4)
    return cached(f"shadow|{cap}|{ttl}|{dl}|{case}|{wexp}", f)
# --- G5 clouds, keys ---
NODE_P = {"worst": 0.05, "middle": 0.01, "best": 0.001}
def J_repl(r, case, prof, region):
    P = PROFILE[prof]; r_eff = min(r, SITES[region]); p = NODE_P[case]
    return (1 - P["outage_w"] * p ** r_eff / 20.0 * 1.0) / (1 + 0.05 * P["cost_w"] * (r - 1)) if r <= SITES[region] else -1.0
def J_keys(k, case, prof):
    P = PROFILE[prof]; pc = {"worst": 1e-2, "middle": 1e-3, "best": 1e-4}[case]
    lat = {"worst": 14.92, "middle": 3.02, "best": 0.93}[case] * (1 + 0.12 * (k - 2) if k >= 2 else 0.85)       # (A) ns, +12% per extra key
    return (1 - P["leak_w"] * pc ** k * 1e3) / (1 + 0.02 * P["cost_w"] * k) / lat
def J_ttl_temp(ttl, case, sens):  # temp cloud timer: reopen cost vs exposure; sensitivity weight (TODO(project) timer lengths per sensitivity: sensitivity run only)
    m = {"worst": 20.0, "middle": 8.0, "best": 3.0}[case]; open_c = {"worst": 6.0, "middle": 3.0, "best": 1.0}[case]
    return 1.0 / (open_c * math.exp(-ttl / m) + sens * ttl / 1000.0 + 1e-9)

# =============== search machinery ===============
def argmax(vals, f, tie=None):
    sc = [(f(v), v) for v in vals]; best = max(sc, key=lambda t: t[0]); return best[1], best[0], dict((str(v), s) for s, v in sc)
def per_case_opt(vals, fJ, base, key):
    """returns dict case -> (optimum, J_opt, J_base). The 'all-case' pick used for the build is the value with the best worst-case J (ties: mid, best)."""
    out = {}
    for c in CASES:
        o, jo, _ = argmax(vals, lambda v: fJ(v, c)); out[c] = dict(opt=o, J_opt=jo, J_base=fJ(base, c), gain_pct=round(100 * (jo / fJ(base, c) - 1), 4) if fJ(base, c) > 0 else None)
    return out
def pick_robust(vals, fJ):
    """single value for the build: best worst-case J, then middle, then best."""
    return max(vals, key=lambda v: (round(fJ(v, "worst"), 12), round(fJ(v, "middle"), 12), round(fJ(v, "best"), 12)))
TAB = []        # optimal-amounts table rows
def ckload(name):
    p = os.path.join(CK, name + ".json"); return json.load(open(p)) if os.path.exists(p) else None
def cksave(name, obj): json.dump(obj, open(os.path.join(CK, name + ".json"), "w"), indent=1, default=str)
def run_group(name, tun, rounds_log):
    """tun: list of dict(id, label, unit, grid, base, J(value, case) factory taking the current others dict). Coordinate descent until max worst gain < EPS."""
    cur = {t["id"]: t["base"] for t in tun}; hist = []
    for ps in range(1, 8):
        maxg = 0.0; ch = {}
        for t in tun:
            fJ = lambda v, c, t=t: t["J"](v, c, cur)
            b = pick_robust(t["grid"], fJ); j0 = fJ(cur[t["id"]], "worst"); gw = 100 * (fJ(b, "worst") / j0 - 1) if j0 > 0 else 100.0
            if gw < EPS:                                   # a gain under 0.1% is not taken: keep the current value
                gw = 0.0; b = cur[t["id"]]
            if b != cur[t["id"]]: ch[t["id"]] = (cur[t["id"]], b, round(gw, 4))
            cur[t["id"]] = b; maxg = max(maxg, gw)
        hist.append(dict(group=name, pass_no=ps, max_worst_gain_pct=round(maxg, 4), changes={k: [str(a), str(b), g] for k, (a, b, g) in ch.items}))
        log(f"[{name}] pass {ps}: largest worst-case gain {maxg:.4f}% changes {ch}")
        if maxg < EPS: break
    rounds_log.extend(hist)
    rows = []
    for t in tun:
        fJ = lambda v, c, t=t: t["J"](v, c, cur)
        pc = per_case_opt(t["grid"], fJ, t["base"], t["id"])
        rows.append(dict(id=t["id"], label=t["label"], unit=t["unit"], baseline=t["base"], baseline_basis=t["basis"], build_value=cur[t["id"]], per_case=pc,
                         gain_worst_pct=round(100 * (fJ(cur[t["id"]], "worst") / fJ(t["base"], "worst") - 1), 4), gain_middle_pct=round(100 * (fJ(cur[t["id"]], "middle") / fJ(t["base"], "middle") - 1), 4),
                         gain_best_pct=round(100 * (fJ(cur[t["id"]], "best") / fJ(t["base"], "best") - 1), 4), note=t.get("note", "")))
    return rows, cur

def groups:
    G = {}
    G["G1"] = [
     dict(id="brains", label="Number of working brains", unit="count", grid=[1, 2, 3, 4, 6, 8], base=3, basis="the item-23 layout (3 brains)", J=lambda v, c, cur: J_brains(v, c)),
     dict(id="observer_share", label="Observer: share of events seen / feed every N events", unit="(share, N)", grid=[(q, f) for q in (0.0625, 0.125, 0.25, 0.5, 1.0) for f in (2, 5, 10, 25, 50, 100)], base=(1.0, 10), basis="the observer brain sees all it can (); feed interval 10 is the test value (A)", J=lambda v, c, cur: J_observer(v, c)),
     dict(id="wait_units", label="Units serving the priority wait", unit="count", grid=[1, 2, 3, 4, 6, 8, 12, 16], base=2, basis="the test value (A): not the", J=lambda v, c, cur: J_wait(v, c))]
    G["G2"] = [
     dict(id="branches", label="Veins branches per level", unit="count", grid=[2, 4, 8], base=8, basis="the saved winner (veins, 8)", J=lambda v, c, cur: J_route_lane((v, cur["spare"]), c)),
     dict(id="spare", label="Global spare share of lanes and routes", unit="fraction", grid=[round(0.005 * i, 3) for i in range(0, 41)], base=0.05, basis="the A6 spares (5%)", J=lambda v, c, cur: J_route_lane((cur["branches"], v), c))]
    G["G3"] = [
     dict(id="filter_depth", label="Checks applied per item (layers used as filters)", unit="count", grid=[6, 7, 8, 9], base=6, basis="the six layers as filters (); all six named checks are kept (each covers a different property); a 7th is the optional quick-dump layer", J=lambda v, c, cur: J_depth(v, c)),
     dict(id="quickdump", label="Quick-dump layer: lane capacity / speed-up", unit="(count, x)", grid=[(cp, sp) for cp in (0, 1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48) for sp in (2, 4, 8)], base=(3, 4), basis="the test lane (A); the layer itself is optional in the words", J=lambda v, c, cur: J_quickdump(v, c) if v[0] > 0 else 1.0 / 4.0 / (1 + 0.0)),
     dict(id="retries", label="Repeats (return fire) per word", unit="count", grid=[0, 1, 2, 3, 4, 5], base=2, basis="the winner's two repeats", J=lambda v, c, cur: J_retries(v, c))]
    G["G4"] = [
     dict(id="shadow_cap", label="Shadow entries on the short path (cap)", unit="entries", grid=[256, 1024, 4096, 16384, None], base=None, basis="the words: infinite shadows ()", J=lambda v, c, cur: J_shadow((v, cur["shadow_ttl"], cur["shadow_delay"]), c)),
     dict(id="shadow_ttl", label="Shadow expiry (lookups unused)", unit="lookups", grid=[None, 1000, 3000, 10000, 30000, 100000], base=None, basis="the words: 'small timers if need be', no value ()", J=lambda v, c, cur: J_shadow((cur["shadow_cap"], v, cur["shadow_delay"]), c)),
     dict(id="shadow_delay", label="Long-path uses before a command moves to the short side", unit="uses", grid=[None, 2, 5, 10, 30, 100], base=None, basis="the words: 'return to the short side', no value", J=lambda v, c, cur: J_shadow((cur["shadow_cap"], cur["shadow_ttl"], v), c))]
    return G
def clouds_keys:
    rows = []; tab = {}
    for prof in PROFILE:
        for region in SITES:
            if prof != "Commercial" and region != "US": continue                   # Military and Private are US only (the S9, S10 rule)
            ent = {}
            for c in CASES:
                gr = list(range(1, SITES[region] + 1)); o, jo, _ = argmax(gr, lambda r: J_repl(r, c, prof, region)); ent[c] = dict(opt=o, J_opt=jo, J_base=J_repl(1, c, prof, region), gain_pct=round(100 * (jo / J_repl(1, c, prof, region) - 1), 4))
            rows.append(dict(id=f"cloud_copies|{prof}|{region}", label=f"Sealed copies per cloud, {prof} / {region}", unit="count", baseline=1, baseline_basis="one cloud copy (: one cloud server)", per_case=ent,
                             build_value=pick_robust(list(range(1, SITES[region] + 1)), lambda r, c: J_repl(r, c, prof, region)), note=f"sites available (A): {SITES[region]}"))
    for prof in PROFILE:
        ent = {}; gr = [1, 2, 3, 4, 5, 6]
        for c in CASES:
            o, jo, _ = argmax(gr, lambda k: J_keys(k, c, prof)); ent[c] = dict(opt=o, J_opt=jo, J_base=J_keys(3, c, prof), gain_pct=round(100 * (jo / J_keys(3, c, prof) - 1), 4))
        rows.append(dict(id=f"mesh_keys|{prof}", label=f"Keys in the DMZ key mesh, {prof}", unit="count", baseline=3, baseline_basis="the saved winner (3 keys, any 2 mesh)", per_case=ent, build_value=pick_robust(gr, lambda k, c: J_keys(k, c, prof)), note=""))
    return rows
def sensitivity:
    out = {}
    # (1) timer lengths per sensitivity (TODO(project): not decided): shadow expiry and temp-cloud timer
    SENS = {"low": 0.2, "mid": 1.0, "high": 5.0}
    for nm, s in SENS.items:
        out[f"shadow_ttl|sens_{nm}"] = {c: pick_ttl(c, s) for c in CASES}
        out[f"temp_ttl|sens_{nm}"] = {c: argmax([1, 2, 3, 5, 8, 12, 20, 30, 50, 100], lambda t: J_ttl_temp(t, c, s))[0] for c in CASES}
    # (2) card 1 pad extent (TODO(project)): overhead for both readings is in card1__check.json; amounts that depend on it: vendor bits sent per 1,000,001-bit value
    c1 = json.load(open(H + "/work-allinv-2026-11-18/card1__check.json"))["cases"]["worst"][0]
    out["card1_pad_extent"] = dict(lcm_vendor_bits=c1["lcm"]["vendor_bits_sent"], slot_vendor_bits=c1["slot"]["vendor_bits_sent"], lcm_overhead_pct=c1["lcm"]["overhead_pct"], slot_overhead_pct=c1["slot"]["overhead_pct"])
    return out
def pick_ttl(case, sens):
    g = [None, 1000, 3000, 10000, 30000, 100000]; return str(max(g, key=lambda t: J_shadow((None, t, None), case, wexp=sens)))

# =============== overrides and additions (, ; reuse of the tested models in the brains check) ===============
_full = open(H + "/work-allinv-2026-11-18/brains___check.py").read
_chk = _full.split('\nout = {"modeled": True}')[0] + "\n" + _full.split("# ---------------- B: sub-observers ----------------")[1].split("\nB = {}")[0]
_ns = {"__name__": "brains_models"}; exec(compile(_chk, "brains_models", "exec"), _ns)
_sim, _avg, _learn_cfg = _ns["sim"], _ns["avg"], _ns["learn"]
import math as _m
def J_brains(k, case):
    """k main brains at EQUAL total capacity (12 speed units), expected over brain failure; lower time is better (reuses the tested sim of the brains check)."""
    def f:
        p = _ns["PFAIL"][case]; ex_m = ex_h = 0.0
        for up in range(k + 1):
            pr = _m.comb(k, up) * (1 - p) ** up * p ** (k - up)
            if pr < 1e-12: continue
            keep = _ns["TOTAL_BRAIN_SPEED"]; _ns["TOTAL_BRAIN_SPEED"] = (keep / k) * up if up else keep
            try: r = _avg(lambda s: _sim(up, case, s) if up else _sim(0, case, s))
            finally: _ns["TOTAL_BRAIN_SPEED"] = keep
            ex_m += pr * r["mean"]; ex_h += pr * r["hp"]
        return 1.0 / (0.5 * ex_m + 0.5 * ex_h)
    return cached(f"brains2|{k}|{case}", f)
def learn_avg(q, fint, case, seeds=range(1, 21), N=4000):
    skew = {"best": 1.4, "middle": 1.0, "worst": 0.7}[case]; keys = [f"k{i}" for i in range(20)]; w = [1.0 / ((i + 1) ** skew) for i in range(20)]
    true_top = [k for k, _ in sorted(zip(keys, w), key=lambda kv: -kv[1])][:3]; tot = 0
    def top3(c): return [k for k, _ in sorted(c.items, key=lambda kv: (-kv[1], kv[0]))][:3]
    for sd in seeds:
        rng = random.Random(1079 + sd); stream = rng.choices(keys, weights=w, k=N); samp = random.Random(sd); ob = ObserverBrain; pool = BrainPool(observer=ob); done = N
        for i, k in enumerate(stream):
            if samp.random < q: ob.observe({"key": k})
            if (i + 1) % fint == 0:
                ob.feed(pool)
                if pool.__dict__.get("learned") and top3(pool.learned) == true_top: done = i + 1; break
        tot += done
    return tot / len(list(seeds))
def J_observer(x, case):
    q, fi = x
    def f:
        st = learn_avg(q, fi, case); over = q * 0.01 + 0.05 / fi
        return 1.0 / (st * (1 + over * 10))
    return cached(f"obs2|{q}|{fi}|{case}", f)
def J_wait(n, case):
    def f:
        rnd = random.Random(11); nn, load, dur = {"worst": (80, 0.95, 4.0), "middle": (80, 0.8, 2.0), "best": (80, 0.5, 1.0)}[case]; t = 0.0; cmds = []; lay = list(L.PRIORITY)
        for i in range(nn):
            t += rnd.expovariate(max(0.1, load * 4)); cmds.append(L.WaitCmd(i, lay[i % 6], t, rnd.random * dur + 0.1))      # load defined against 4 units
        r = L.schedule_priority_wait(cmds, n_servers=n)
        return 1.0 / (1 + r.mean_stall) / (n / 4.0)
    return cached(f"wait2|{n}|{case}", f)
def J_repl(r, case, prof, region):
    P = PROFILE[prof]; p = NODE_P[case]
    if r > SITES[region]: return -1.0
    return 1.0 / (1 + 0.05 * (r - 1) * P["cost_w"] + P["outage_w"] * p ** r)
def J_keys(k, case, prof):
    P = PROFILE[prof]; pc = {"worst": 1e-2, "middle": 1e-3, "best": 1e-4}[case]; lat = (1 + 0.12 * (k - 3)) if k >= 3 else (1 - 0.12 * (3 - k))
    return 1.0 / (lat + P["leak_w"] * pc ** k * 1e3)
# ---  shadow brains: grid on (max alive, trigger backlog, ttl in jobs) ---
def J_shadowbrain(x, case):
    ma, tr, ttl = x
    def f:
        if ma == 0: r = _avg(lambda s: _sim(3, case, s, peak=True)); r["spawned"] = 0; ticks = 0.0
        else: r = _avg(lambda s: _sim(3, case, s, peak=True, shadow=dict(max_alive=ma, ttl_jobs=ttl, trigger_backlog=tr))); ticks = r["shadow_ticks"] / 3000.0
        return 1.0 / (0.5 * r["hp"] + 0.5 * r["mean"]) / (1 + 0.05 * ticks + 0.02 * r["spawned"] / 3000.0 * 100)        # alive cost + key set-up cost per spawn (A)
    return cached(f"sb|{ma}|{tr}|{ttl}|{case}", f)
# ---  sub-observers: count of sub-observers (areas covered in order of volume) ---
def J_subobs(n, case):
    def f:
        cfg = "main_only" if n == 0 else "main_plus_2_subs"
        if n in (0, 2):
            r = [_learn_cfg(cfg, case, s) for s in range(1, 16)]; st = sum(x[0] for x in r) / len(r); cost = sum(x[1] + x[2] for x in r) / len(r)
        else:
            return -1.0                                                          # only 0 or 2 sub-observers are modeled (the 3 brains minus 1 main)
        return 1.0 / (st * (1 + 0.1 * cost))
    return cached(f"sub|{n}|{case}", f)
_g = groups
def groups:
    G = _g
    G["G1"].append(dict(id="sub_observers", label="Read-only sub-observers beside the main observer", unit="count", grid=[0, 2], base=0, basis="no sub-observers (,  as logged); 2 = the 3 brains minus 1 main ()", J=lambda v, c, cur: J_subobs(v, c)))
    G["G5"] = [dict(id="shadow_brains", label="Temporary shadow brains: (max alive, spin-up backlog in job-times, life in jobs)", unit="(count, x, jobs)",
                    grid=[(m, tr, tl) for m in (0, 1, 2, 3, 4, 6, 8, 12) for tr in (0.1, 0.25, 0.5, 1.0, 2.0, 4.0) for tl in (10, 30, 100, 300, 1000)], base=(0, 1.0, 300), basis="none ( gives no number)", J=lambda v, c, cur: J_shadowbrain(v, c))]
    return G

def J_route_saved(x, case, lanes=4096):          # engine exactly as saved (sensitivity only)
    b, s = x
    r = route_eval(b, s, case, penal=False); y = pgood(lanes, int(lanes * s), PF[case]); return (r["success"] * y / (1 + s)) / r["latency_ns"]
_sens_old = sensitivity
def sensitivity:
    out = _sens_old
    grid = [2, 3, 4, 6, 8, 12, 16, 24, 32, 64]
    out["branches_engine_as_saved"] = {c: max(grid, key=lambda b: J_route_saved((b, 0.05), c)) for c in CASES}
    out["branches_size_penalised"] = {c: max(grid, key=lambda b: J_route_lane((b, 0.05), c)) for c in CASES}
    # spare share per lane count (worst case yield per area)
    out["spare_by_lanes"] = {str(n): {c: max([round(0.005 * i, 3) for i in range(0, 61)], key=lambda sp: pgood(n, int(n * sp), PF[c]) / (1 + sp)) for c in CASES} for n in (1024, 2048, 4096, 8192)}
    # profile weights x0.5 and x2 on replication and keys (do the picks move?)
    sw = {}
    for fac in (0.5, 2.0):
        saved = {k: dict(v) for k, v in PROFILE.items}
        for k in PROFILE: PROFILE[k]["outage_w"] *= fac; PROFILE[k]["leak_w"] *= fac
        sw[f"x{fac}"] = {f"{p}": dict(copies={c: max(range(1, 6), key=lambda r: J_repl(r, c, p, "US")) for c in CASES}, keys={c: max(range(1, 7), key=lambda k: J_keys(k, c, p)) for c in CASES}) for p in PROFILE}
        for k in PROFILE: PROFILE[k].update(saved[k])
    out["profile_weight_sensitivity"] = sw
    return out

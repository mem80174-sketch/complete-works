""" adaptive main-brain count: phased load, per-phase brain failure, switching pause. All numbers (A) stand-ins; same job model as brains___check.sim."""
import random, collections
NU = 24; TOTAL = 12.0; SUBTAX = 0.10            # the 3 x 4 speed units; a brain that becomes a sub-observer spends 10% of its capacity on observing (A)
LOADS = (0.95, 0.80, 0.50)
MIX = {"worst": (0.70, 0.20, 0.10), "middle": (0.10, 0.50, 0.40), "best": (0.02, 0.08, 0.90)}      # share of phases at each load (A)
PFAIL = {"worst": 0.10, "middle": 0.02, "best": 0.002}
def sim_phased(policy, case, seed, NJ=6000, PH=300, S=2.0, up=0.90, down=0.65, fail_hi=0.05, fail_mid=0.01, hyst=0.05, dwell=150, window=100, step=50, hot=3.0, graceful=True):
    """policy: 'fixed3' | 'fixed2' | 'fixed1' | 'adaptive' | 'oracle'. S = switching pause in mean job times (the mains are blocked while sub-observers start or retire)."""
    rnd = random.Random(seed); HIGH, HEAVY = 0.10, 0.20
    J = [(rnd.randint(1, 10), rnd.randint(1, 10), rnd.random < HIGH) for _ in range(NJ)]; md = sum(d for s, d, h in J) / NJ; cap3 = NU + TOTAL
    nph = NJ // PH; phl = [rnd.choices(LOADS, weights=MIX[case])[0] for _ in range(nph)]; u = [[rnd.random for _ in range(3)] for _ in range(nph)]
    p = PFAIL[case]; thr = sorted(s * d for s, d, h in J)[int(NJ * (1 - HEAVY))]
    arr = []; t = 0.0
    for i in range(NJ): t += rnd.expovariate(phl[i // PH] * cap3 / md); arr.append(t)
    fixed = {"fixed3": 3, "fixed2": 2, "fixed1": 1}.get(policy); k = fixed or 3
    def speed(kk): return (TOTAL * (1 - SUBTAX * (3 - kk) / 3) if policy in ("adaptive", "oracle") else TOTAL) / kk
    ramp = [0.0, 3]       # [time until which the OLD speed is kept after stepping down, old k]
    free = [0.0] * (NU + 3); switches = 0; since = 0; hist = collections.deque(maxlen=10); lat = []; hlat = []; jobs_sub = 0; pause_total = 0.0
    def do_switch(w, now):
        nonlocal k, switches, pause_total
        old = k; k = w; switches += 1
        if not graceful:                                   # hard pause: every main is blocked while sub-observers start or retire
            pause_total += S * md
            for j in range(3): free[NU + j] = max(free[NU + j], now) + S * md
        elif w > old:                                      # stepping up: only the brains that return to main are blocked while they spin up
            pause_total += S * md
            for j in range(old, w): free[NU + j] = max(free[NU + j], now) + S * md
        else:                                              # stepping down: the retiring brains finish their work; the mains keep the old speed for S job-times, then take the pooled speed
            ramp[0] = now + S * md; ramp[1] = old
    for i, (s, d, h) in enumerate(J):
        now = arr[i]; ph = i // PH
        if i % PH == 0:
            hist.append(sum(1 for j in range(3) if u[ph][j] < p) / 3.0)
            if policy == "oracle":
                want = 3 if phl[ph] >= 0.9 else (2 if phl[ph] >= 0.65 else 1)
                if want != k: do_switch(want, now)
        if policy == "adaptive" and i % step == 0 and i > 0:
            lam = (window - 1) / max(1e-9, arr[i] - arr[max(0, i - window + 1)]) if i >= 10 else 0.0
            util = lam * md / cap3; fr = sum(hist) / len(hist); backlog = min(free[NU + j] for j in range(k)) - now
            hi = up - (hyst if k == 3 else 0.0); mid = down - (hyst if k == 2 else 0.0)
            w = 3 if (util >= hi or fr >= fail_hi) else (2 if (util >= mid or fr >= fail_mid) else 1)
            if backlog > hot * md: w = 3
            since += 1
            if w > k or (w < k and since * step >= dwell):
                do_switch(w, now); since = 0
        up_mains = [j for j in range(k) if u[ph][j] >= p]
        sp = speed(k) if (not graceful or now >= ramp[0] or k >= ramp[1]) else speed(ramp[1]); heavy = s * d >= thr
        if k < 3: jobs_sub += 1
        cand = []
        if up_mains and (h or (heavy and min(free[NU + j] for j in up_mains) - now < 2.0 * md)): cand = [(free[NU + j], NU + j) for j in up_mains]
        if cand: f, tg = min(cand); spx = sp
        else:
            tg = min(range(NU), key=lambda x: free[x]); f = free[tg]; spx = 1.0
        st = max(f, now); w_ = d / spx; free[tg] = st + w_; lat.append(st + w_ - now)
        if h: hlat.append(lat[-1])
    m, hp = sum(lat) / NJ, sum(hlat) / max(1, len(hlat))
    return dict(mean=m, hp=hp, score=0.5 * m + 0.5 * hp, switches=switches, sub_job_share=jobs_sub / NJ, pause_job_times=pause_total / md)
def avg(policy, case, seeds=range(1, 11), **kw):
    r = [sim_phased(policy, case, s, **kw) for s in seeds]; return {k: sum(x[k] for x in r) / len(r) for k in r[0]}

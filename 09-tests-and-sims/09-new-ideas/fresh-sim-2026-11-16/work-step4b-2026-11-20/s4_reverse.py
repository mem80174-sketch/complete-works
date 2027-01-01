#!/usr/bin/env python3
"""STEP 4 (b): the hardware / physics / optics / biology inventions and concepts applied BACK onto Syldrun and the AI/security side. Each transfer is a real local experiment (real timings, real streams, real numerics) or, where only a model can express it, a world-model patch (A).
Cases worst / middle / best are stated per experiment. Nothing here touches the original Syldrun code; the step-2 world simulator is imported read-only and patched in memory only."""
import os, sys, json, time, math, random, hashlib, hmac, secrets, statistics, collections, itertools
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W); os.makedirs(W + "/ck", exist_ok=True)
S2 = os.path.dirname(W) + "/work-step2-security-2026-11-19"; sys.path.insert(0, S2)
import s4_options as O
OUT = {}
def stamp(n): print("PROGRESS", n, round(time.time - T0, 1), flush=True)
T0 = time.time
# ---------- R1 TwinPath cheap-check-first (the 0/1 split paths; frequency-ordered sorting): order a chain of checks by (detect prob / cost)
def r1:
    benign = O.real_benign; h = len(benign) // 2; det = O.Detector(benign[:h]); test = benign[h:h + 1500]; rr = random.Random(4); out = {}
    for case, mim in (("worst", .4), ("mid", .2), ("best", .07)):
        atk = O.attacks(benign[:h], 1400, rr, mim); items = [(0, x) for x in test] + [(1, x) for _, x in atk]
        th = det.thr(0.01)
        def c_len(l): return len(l) > 400
        def c_chars(l): return any(not (32 <= ord(ch) < 127) for ch in l) or "../" in l
        def c_rep(l, cnt=collections.Counter): cnt[l] += 1; return cnt[l] >= 5
        def c_lm(l): return det.score(l) >= th
        def c_shadow(l):                                              # a heavy stand-in 'shadow run': a real CPU-bound sandbox emulation (hash chain) of fixed length
            x = l.encode
            for _ in range(200): x = hashlib.sha256(x).digest
            return det.score(l) >= th * 0.9
        checks = dict(len=c_len, chars=c_chars, rep=c_rep, lm=c_lm, shadow=c_shadow)
        # measure each check's real cost and its marginal catch on the real stream
        cost = {}; catch = {}
        for nm, f in checks.items:
            t = time.perf_counter; hits = [f(l) for _, l in items]; cost[nm] = (time.perf_counter - t) / len(items); catch[nm] = sum(h and k for (k, _), h in zip(items, hits)) / max(1, sum(k for k, _ in items))
        def run(order):
            t = time.perf_counter; caught = fp = nc = 0
            for k, l in items:
                hit = False
                for nm in order:
                    if checks[nm](l): hit = True; break
                caught += hit and k == 1; fp += hit and k == 0
            dt = time.perf_counter - t; natk = sum(k for k, _ in items); nb = len(items) - natk
            return dict(us_per_item=dt / len(items) * 1e6, tpr=caught / natk, fpr=fp / nb)
        ratio = sorted(checks, key=lambda n: -(catch[n] / cost[n])); orders = {"fixed: heavy first (shadow,lm,chars,len,rep)": ["shadow", "lm", "chars", "len", "rep"], "ratio order (catch/cost, TwinPath frequency-ordered)": ratio, "cheapest first": sorted(checks, key=lambda n: cost[n]), "only heavy (shadow)": ["shadow"]}
        out[case] = dict(per_check_cost_us={k: v * 1e6 for k, v in cost.items}, per_check_catch=catch, orders={k: dict(order=v, **run(v)) for k, v in orders.items})
    return out
# ---------- R2 pulsed / change-only monitoring
def r2:
    import tempfile
    d = tempfile.mkdtemp(prefix="s4mon_"); n = 2000
    for i in range(n): open(f"{d}/f{i}", "wb").write(secrets.token_bytes(2000))
    def full_hash: return {f: hashlib.sha256(open(f"{d}/{f}", "rb").read).digest for f in os.listdir(d)}
    def stat_sweep: return {f: (os.stat(f"{d}/{f}").st_mtime_ns, os.stat(f"{d}/{f}").st_size) for f in os.listdir(d)}
    t = time.perf_counter; [full_hash for _ in range(3)]; c_full = (time.perf_counter - t) / 3; t = time.perf_counter; [stat_sweep for _ in range(3)]; c_stat = (time.perf_counter - t) / 3
    s0 = stat_sweep; h0 = full_hash; open(f"{d}/f7", "wb").write(b"x" * 2000); s1 = stat_sweep; ch_stat = [f for f in s1 if s1[f] != s0[f]]; ch_full = [f for f, v in full_hash.items if v != h0[f]]
    # attack that rewrites content and restores mtime (a mark-stripper trick): change-only (stat) misses it, hash sees it
    st = os.stat(f"{d}/f9"); open(f"{d}/f9", "wb").write(b"y" * 2000); os.utime(f"{d}/f9", ns=(st.st_atime_ns, st.st_mtime_ns)); s2 = stat_sweep; stat_sees_restored = s2["f9"] != s0["f9"]; hash_sees_restored = full_hash["f9"] != h0["f9"]
    import shutil; shutil.rmtree(d)
    rr = random.Random(7); res = []
    for case, bursts in (("worst", (1, 2, 4)), ("mid", (2, 5, 10)), ("best", (5, 10, 20))):
        for period in (1, 2, 5, 10, 25, 50):
            for b in bursts:
                miss = 0; N = 4000; lat = []
                for _ in range(N):
                    t0 = rr.randrange(1000); phase = rr.randrange(period); seen = None
                    for t in range(t0, t0 + b):
                        if (t - phase) % period == 0: seen = t - t0; break
                    if seen is None: miss += 1
                    else: lat.append(seen)
                res.append(dict(case=case, period=period, burst_len=b, miss=miss / N, mean_delay=(statistics.mean(lat) if lat else None), relative_check_cost=1 / period))
    return dict(measured=dict(full_hash_sweep_ms_2000files=c_full * 1e3, stat_sweep_ms_2000files=c_stat * 1e3, speedup=c_full / c_stat, stat_sees_normal_change=ch_stat == ["f7"], hash_sees_normal_change=ch_full == ["f7"], stat_sees_mtime_restored_rewrite=stat_sees_restored, hash_sees_mtime_restored_rewrite=hash_sees_restored), duty_cycle=res, reading="change-only (stat) sweeps are ~Nx cheaper but are blind to a rewrite that restores the timestamp; use stat-sweeps often and a hash sweep rarely; a pulsed monitor misses any burst shorter than its period")
# ---------- R3 3-brain vote (TMR) vs 2-alert corroboration, with three real, different detectors on the real streams
def r3:
    benign = O.real_benign; h = len(benign) // 2; lm = O.Detector(benign[:h]); test = benign[h:h + 1500]; rr = random.Random(5); out = {}
    voc = collections.Counter(w for l in benign[:h] for w in l.split)
    def b1(l): return lm.score(l)
    def b2(l):
        c = collections.Counter(l); n = len(l); e = -sum(v / n * math.log2(v / n) for v in c.values); return e + 0.5 * math.log(len(l) + 1)
    def b3(l): toks = l.split or [l]; return sum(1 for w in toks if voc.get(w, 0) == 0) / len(toks) + 3 * sum(ch in "%\\$;|&<>`.." for ch in l) / max(len(l), 1)
    for case, mim in (("worst", .4), ("mid", .2), ("best", .07)):
        atk = [x for _, x in O.attacks(benign[:h], 1400, rr, mim)]; brains = [b1, b2, b3]; thr = []
        cal = benign[h + 1500:h + 3000] or benign[:h]
        for b in brains:
            s = sorted(b(l) for l in cal); thr.append(s[int(len(s) * 0.97)])                    # each brain alone at ~3% false positive
        fb = [[b(l) >= t for b, t in zip(brains, thr)] for l in test]; fa = [[b(l) >= t for b, t in zip(brains, thr)] for l in atk]
        def rate(v, k): return sum(1 for x in v if sum(x) >= k) / len(v)
        rows = {}
        for nm, k, subset in (("1 brain alone (LM)", 1, [0]), ("2-alert: any 2 of 3 brains", 2, [0, 1, 2]), ("3-brain vote: 2 of 3", 2, [0, 1, 2]), ("all 3 must agree", 3, [0, 1, 2]), ("any of 3", 1, [0, 1, 2])):
            vb = [[x[i] for i in subset] for x in fb]; va = [[x[i] for i in subset] for x in fa]; rows[nm] = dict(tpr=rate(va, k), fpr=rate(vb, k))
        s = sorted(brains[0](l) for l in cal); t2 = s[int(len(s) * 0.979)]; rows["1 brain alone (LM) at 2.1% FPR (matched to the vote)"] = dict(tpr=sum(1 for l in atk if brains[0](l) >= t2) / len(atk), fpr=sum(1 for l in test if brains[0](l) >= t2) / len(test))
        # correlated failures: probability that two brains are wrong on the same item (real overlap)
        both = sum(1 for x, y in zip((x[0] and not x[1] for x in fa), (False for _ in fa)) if x) / len(fa)
        miss_all = sum(1 for x in fa if not any(x)) / len(fa); miss_two = sum(1 for x in fa if sum(x) <= 1) / len(fa)
        out[case] = dict(rows=rows, attacks_missed_by_all_3=miss_all, attacks_seen_by_at_most_1=miss_two)
    return out
# ---------- R4 golden-angle / hexagon layouts vs CSPRNG vs Mersenne Twister for decoy slots
def r4:
    PHI = (math.sqrt(5) - 1) / 2; out = {}
    def cover(seq, slots, n):                                      # fraction of slots visited in n placements + largest gap in the first n (circular)
        vis = set(seq[:n]); return len(vis) / slots
    def maxgap(seq, slots, n):
        pts = sorted(set(seq[:n])); 
        if len(pts) < 2: return slots
        return max((b - a) for a, b in zip(pts, pts[1:] + [pts[0] + slots]))
    for slots in (16, 64, 256):
        for n in (slots // 2, slots, 2 * slots):
            row = {}
            for nm in ("csprng", "mt19937", "golden-angle (public)", "golden-angle (secret phase)", "golden + csprng jitter (hybrid)"):
                cov = []; gap = []
                for rep in range(200):
                    if nm == "csprng": r = random.SystemRandom; seq = [r.randrange(slots) for _ in range(n)]
                    elif nm == "mt19937": r = random.Random(rep); seq = [r.randrange(slots) for _ in range(n)]
                    elif nm.startswith("golden-angle (public)"): seq = [int((i * PHI % 1) * slots) for i in range(1, n + 1)]
                    elif nm.startswith("golden-angle (secret"): ph = random.SystemRandom.random; seq = [int(((ph + i * PHI) % 1) * slots) for i in range(1, n + 1)]
                    else:
                        r = random.SystemRandom; ph = r.random; seq = [int(((ph + i * PHI + r.uniform(-.5, .5) / slots * 3) % 1) * slots) % slots for i in range(1, n + 1)]
                    cov.append(cover(seq, slots, n)); gap.append(maxgap(seq, slots, n))
                row[nm] = dict(coverage=statistics.mean(cov), max_gap=statistics.mean(gap))
            out[f"slots={slots} n={n}"] = row
    # predictability: an attacker watching k slot indices tries to predict the next
    pred = {}
    for slots in (64, 256):
        for k in (2, 3, 8, 24):
            row = {}
            for nm in ("csprng", "golden-angle (public)", "golden-angle (secret phase)", "golden + csprng jitter (hybrid)"):
                hit = 0; N = 3000
                for _ in range(N):
                    r = random.SystemRandom; ph = r.random if "secret" in nm or "hybrid" in nm else 0.0; jit = (nm.startswith("golden +"))
                    seq = []
                    for i in range(1, k + 2):
                        v = (ph + i * PHI) % 1 if nm != "csprng" else r.random
                        if jit: v = (v + r.uniform(-.5, .5) / slots * 3) % 1
                        seq.append(int(v * slots) % slots)
                    obs, nxt = seq[:k], seq[k]
                    if nm == "csprng": g = r.randrange(slots)
                    else:
                        # attacker knows the golden step; estimates the phase from the observations (circular mean of (obs_i/slots - i*PHI)) and predicts
                        ang = [((obs[i] + .5) / slots - (i + 1) * PHI) % 1 for i in range(k)]; sx = sum(math.cos(2 * math.pi * a) for a in ang); sy = sum(math.sin(2 * math.pi * a) for a in ang); est = (math.atan2(sy, sx) / (2 * math.pi)) % 1
                        g = int(((est + (k + 1) * PHI) % 1) * slots) % slots
                    hit += (g == nxt)
                row[nm] = hit / N
            pred[f"slots={slots} observed={k}"] = row
    return dict(layout=out, attacker_predicts_next_slot=pred, reading="a golden-angle layout covers slots evenly (smaller largest gap) but is predictable after 2-3 observations when the step is known; a hybrid with secret phase + CSPRNG jitter keeps most of the coverage but jitter must exceed one slot to resist")
# ---------- R5 Murray's-law sizing of the veins (core branches / DMZ links): numeric test of the optimum
def r5:
    import numpy as np
    from scipy.optimize import minimize
    out = {}
    def cost_tree(r, depth, Q0, k_metab, expo=4.0):
        # binary tree; flow splits equally; level l has 2^l branches each carrying Q0/2^l; power = Q^2 * R ; R ~ 1/r^expo (Poiseuille=4) ; metabolic = k * volume ~ r^2
        tot = 0.0
        for l in range(depth): Q = Q0 / 2 ** l; tot += 2 ** l * (Q ** 2 / r[l] ** expo + k_metab * r[l] ** 2)
        return tot
    for expo, nm in ((4.0, "Poiseuille (laminar)"), (2.5, "turbulent-ish (A)"), (3.0, "mixed (A)")):
        d = 5; x0 = np.ones(d); f = lambda lr: cost_tree(np.exp(lr), d, 1.0, 0.05, expo); res = minimize(f, np.zeros(d), method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-12, maxiter=20000)); r = np.exp(res.x)
        ratios = [r[i] / r[i + 1] for i in range(d - 1)]; fit_exp = math.log(2) / math.log(statistics.mean(ratios)) if min(ratios) > 1 else None
        uni = minimize(lambda lr: cost_tree(np.exp(np.repeat(lr[0], d)), d, 1.0, 0.05, expo), [0.0], method="Nelder-Mead"); murray = cost_tree(np.array([r[0] * 2 ** (-i / 3) for i in range(d)]), d, 1.0, 0.05, expo)
        out[nm] = dict(optimal_cost=float(res.fun), uniform_best_cost=float(uni.fun), murray_exponent3_cost=float(murray), saving_vs_uniform_pct=100 * (1 - res.fun / uni.fun), murray_vs_optimal_extra_pct=100 * (murray / res.fun - 1), fitted_exponent_of_radii=fit_exp)
    # a queueing translation to Syldrun: equal service-rate split vs weighted split for a branching vein, real simulation of waiting
    rr = random.Random(2); Lam = 1.0; mu_total = 1.6
    def sim(weights, n=200000):
        rates = [mu_total * w / sum(weights) for w in weights]; probs = [1 / len(weights)] * len(weights)
        # M/M/1 per branch analytic mean wait (arrival split by probs)
        return statistics.mean(1 / (m - Lam * p) if m > Lam * p else 1e9 for m, p in zip(rates, probs))
    out["vein_split_queue_note"] = dict(equal_split_mean_sojourn=sim([1, 1, 1, 1]), unequal_split_mean_sojourn=sim([1, 2, 3, 4]), reading="when load is equal per branch, equal capacity is best; Murray-style unequal sizing only pays when the flow really is unequal / cubic cost per width applies")
    return out
# ---------- R7 optical path-length equalisation = constant-time compare in the translator
def r7:
    from scipy.stats import mannwhitneyu
    out = {}
    def eq(a, b):                                                    # length-equalised XOR-accumulate in pure python
        r = 0
        for x, y in zip(a, b): r |= x ^ y
        return r == 0
    for L in (16, 4096):
        secret = secrets.token_bytes(L); almost = secret[:-1] + bytes([secret[-1] ^ 1]); allwrong = bytes([secret[0] ^ 1]) + secret[1:]
        for nm, f in (("python == (early exit)", lambda a, b: a == b), ("hmac.compare_digest (constant time)", hmac.compare_digest), ("pure-python XOR-accumulate", eq)):
            if nm.startswith("pure") and L > 16: continue
            reps = 3000 if L == 16 else 600; A = []; B = []
            for _ in range(250):                                      # interleaved so drift hits both equally
                for g, store in ((almost, A), (allwrong, B)):
                    t = time.perf_counter_ns
                    for _ in range(reps): f(secret, g)
                    store.append((time.perf_counter_ns - t) / reps)
            u = mannwhitneyu(A, B); out[f"{nm} | secret {L} bytes"] = dict(mean_ns_last_byte_wrong=statistics.mean(A), mean_ns_first_byte_wrong=statistics.mean(B), diff_ns=statistics.mean(A) - statistics.mean(B), p_value=float(u.pvalue), distinguishable=bool(u.pvalue < 0.001))
    return out
# ---------- R8/R9/R10 via the step-2 world with in-memory patches (A) and the analytic resource model
def r8_9_10:
    import s2_world as S, copy
    BASE = dict(S.PRIMARY, backups=1, fail_scale=1.0); res = {}
    ADV = ["dormant APT (low and slow)", "sandbox-aware ()", "zero-day layer breaker", "persistence (TA0003)", "DoS flood (LLH10)" if False else "DoS flood (LLM10)", "fuzz"]
    F0 = copy.deepcopy(S.FAILM); C0 = copy.deepcopy(S.CASEMUL)
    def run(cfg):
        rows = []
        for c in ("worst", "mid", "best"):
            vals = [S.run_cell((cfg, a, c, 150, 11)) for a in ADV]
            rows.append(dict(case=c, escape=statistics.mean(v["escape"] for v in vals), missed=statistics.mean(v["missed"] for v in vals), contained=statistics.mean(v["contained"] for v in vals), cost=statistics.mean(v["cost"] for v in vals), fail_escape=statistics.mean(v.get("fail_esc", 0.0) for v in vals)))
        return rows
    res["reference (primary + 1 backup)"] = run(BASE)
    # R8 heat-store-style time buffer: the held threat is frozen (state held) while compute switches over: escape chance during the gap x0.3 (A) and the gap itself x0.5 (A)
    for c in S.FAILM: S.FAILM[c] = dict(S.FAILM[c], SW=F0[c]["SW"] * 0.3, FO=max(1, F0[c]["FO"] * 0.5))
    res["R8 freeze buffer during failover (A: gap x0.5, escape-in-gap x0.3)"] = run(BASE); S.FAILM.clear; S.FAILM.update(copy.deepcopy(F0))
    # R9 vacuum / air-gap layer: a one-way data diode on exits cuts the leak/boundary-break chance per step x0.2 (A) and adds 0.4 cost units
    for c in S.CASEMUL: S.CASEMUL[c] = dict(S.CASEMUL[c], pb=C0[c]["pb"] * 0.2, leak=C0[c]["leak"] * 0.2)
    res["R9 air-gap / diode layer (A: boundary-break chance x0.2)"] = run(BASE); S.CASEMUL.clear; S.CASEMUL.update(copy.deepcopy(C0))
    res["R9b both R8 and R9"] = None
    for c in S.FAILM: S.FAILM[c] = dict(S.FAILM[c], SW=F0[c]["SW"] * 0.3, FO=max(1, F0[c]["FO"] * 0.5))
    for c in S.CASEMUL: S.CASEMUL[c] = dict(S.CASEMUL[c], pb=C0[c]["pb"] * 0.2, leak=C0[c]["leak"] * 0.2)
    res["R9b both R8 and R9"] = run(BASE); S.FAILM.clear; S.FAILM.update(copy.deepcopy(F0)); S.CASEMUL.clear; S.CASEMUL.update(copy.deepcopy(C0))
    # R10 Swiftforge-style fast rebuild: repair 60 -> 10 steps and long-outage (analytic) 30 -> 10
    import s4_apply as A
    base = {c: {n: A.avail(A.pscale_ai(dict(mem="HBM", m=1, msg="A")), n, c)[0] for n in ("R0", "R4", "R6")} for c in ("worst", "mid", "best")}
    d0 = A.D_LONG; A.D_LONG = 10.0; fast = {c: {n: A.avail(A.pscale_ai(dict(mem="HBM", m=1, msg="A")), n, c)[0] for n in ("R0", "R4", "R6")} for c in ("worst", "mid", "best")}; A.D_LONG = d0
    res["R10 fast rebuild: availability with long-outage 30 -> 10 steps"] = dict(normal=base, fast_rebuild=fast)
    return res
if __name__ == "__main__":
    only = sys.argv[1:] 
    for nm, fn in (("R1_twinpath_order", r1), ("R2_pulsed_monitor", r2), ("R3_three_brain_vote", r3), ("R4_golden_layouts", r4), ("R5_murray", r5), ("R7_constant_time", r7), ("R8_R9_R10_world", r8_9_10)):
        if only and nm not in only: continue
        try: OUT[nm] = fn
        except Exception as e:
            import traceback; OUT[nm] = dict(error=repr(e), tb=traceback.format_exc[-1500:])
        stamp(nm)
        f = W + "/ck/reverse_results.json"; old = json.load(open(f)) if os.path.exists(f) else {}; old.update(OUT); json.dump(old, open(f, "w"), indent=1, default=str); os.chmod(f, 0o600)

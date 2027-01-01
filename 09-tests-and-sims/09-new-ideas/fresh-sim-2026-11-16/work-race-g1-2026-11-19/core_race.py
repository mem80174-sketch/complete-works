#!/usr/bin/env python3
"""CPU-core race (): the settled software answers applied to the core, the words only. Lane A = the software flow/rules (swstack, real code where it exists, snapshot SWSTACK-refined--);
Lane B = standard core practice. All hardware constants are modeled stand-ins (A); nothing here is a measured chip. Physical circuit (how hardware adds, what brains are made of) stays the."""
import sys, os, json, math, random, time
from fractions import Fraction
import numpy as np
sys.path.insert(0, "/workspace/legal/10-software-code")
from swstack import layers as LY, commands as CM, common as CO
from swstack.translator import overflow as OV, rounding as RD, timing as TM
from swstack.timers import TimerDecider
from swstack.memory import run_class
CASES = ("worst", "middle", "best"); OUT = {}
FAULT = {"worst": 0.04, "middle": 0.01, "best": 0.001}
# ---------------- C1: order -> answer flow (translator, filter layers bouncing faults, brain-delegated decode by priority, run, round/return or pass on)
def c1(case, n):
    rng = random.Random(11); classes = list(CM.COMMAND_CLASSES); res = {}
    names = {"load": "ld.x", "store": "st.x", "add": "add.f32", "subtract": "sub.f32", "multiply": "mul.f32", "divide": "div.f32", "convert": "cvt.f32", "compare": "setp.lt", "jump": "bra", "wait": "bar.sync"}
    work = [rng.choice(classes + ["mystery_op"]) for _ in range(n)]; faults = [(rng.choice(LY.NAMED_FILTERS) if rng.random < FAULT[case] else None) for _ in range(n)]
    for lane in "AB":
        units = 0.0; bounced = 0; missed = 0; passed_on = 0; decoded = 0; seq_ok = 0
        for w, f in zip(work, faults):
            cls = CM.classify(names.get(w, w)); task = cls or "mystery"                     # 1 translator
            for attempt in range(3):
                chain = LY.chain_for_task(task) if lane == "A" else LY.all_checks_chain(None)   # A: tailored / fixed where better; B: one fixed order for everything
                ok, blk = chain.run({"faults": [f] if (f and attempt == 0) else []}, "down"); units += chain.overhead   # 2 filter layers
                if ok: break
                bounced += 1                                                               # faulty item bounced back, resent clean
            if f and ok and attempt == 0: missed += 1
            if cls is None: passed_on += 1; continue                                       # not the class: passed on as apps
            decoded += 1                                                                   # 3 brain-delegated decode by priority (class id order = priority), 4 run, 5 round/return
        res[lane] = dict(units_per_instr=units / n, bounced=bounced, missed_faults=missed, passed_on=passed_on, decoded=decoded)
    # run step: every class executes through the handler (exceptions = failure)
    errs = 0
    for cls in classes:
        try:
            if cls in ("load", "store"):
                from swstack.memory import Memory; m = Memory; run_class("store", 1, b"\x07\x01", mem=m); assert run_class("load", 1, mem=m) == b"\x07\x01"
            elif cls == "wait": run_class("wait", [LY.WaitCmd(0.0, 1.0, 1) if False else None][:0] or [], 1)
            elif cls == "jump": run_class("jump", "lower")
            elif cls == "compare": assert run_class("compare", 1, 2) == "lower"
            else: run_class(cls, 3, 4)
        except Exception as e: errs += 1; res.setdefault("errs", []).append(f"{cls}:{type(e).__name__}")
    res["run_errors"] = errs; return res
# ---------------- C2: math unit logic (the rules), exact against Fractions
def c2(case, n):
    rng = random.Random(22); bad = 0; tot = 0; f32 = np.float32
    for _ in range(n):
        a = float(f32(rng.uniform(-1e6, 1e6))); b = float(f32(rng.choice([0.0, 1.0, rng.uniform(-1e3, 1e3)])))
        for op, fn, ref in (("add", RD.add_totaled, Fraction(a) + Fraction(b)), ("mul", RD.mul_totaled, Fraction(a) * Fraction(b))):
            t = fn(f32(a), f32(b)); tot += 1; bad += (t.exact != ref)
        d = RD.divide_totaled(f32(a), f32(b)); tot += 1
        if b == 0: bad += not isinstance(d, OV.NotANumber)
        elif hasattr(d, "exact") and b != 0: bad += (d.exact != Fraction(a) / Fraction(b)) if not isinstance(d, OV.NotANumber) else 0
        bits = rng.getrandbits(rng.choice([8, 33, 64, 200])); sl = rng.choice([16, 32, 64]); vr = OV.vendor_round_split(bits, sl); tot += 1; bad += (OV.vendor_rounded_rebuild(vr) != bits)
        plan, parts, fld = OV.split_lcd_bits(bits, sl); tot += 1; bad += (OV.rebuild_lcd_bits(plan, parts) != bits) if True else 0
        c = run_class("compare", a, b); tot += 1; bad += (c != ("lower" if a < b else "higher" if a > b else "equal"))
    return dict(checks=tot, failures=bad)
# ---------------- C3: registers sweep (the: slots grow to correct bit size, equal splits, next-slot padding, 5% spares; A: 1-3 width classes when best) vs fixed register file
VW = [8, 16, 24, 32, 48, 64, 96, 128, 256]; VWT = {"worst": [1, 2, 2, 4, 3, 5, 3, 3, 2], "middle": [3, 4, 3, 8, 3, 6, 2, 1, 1], "best": [5, 6, 3, 12, 2, 4, 1, 1, 0.3]}
WSET = {"worst": 48, "middle": 24, "best": 12}; AREA0 = 2048.0
def pgood(n, k, p):
    lp, lq = math.log(p), math.log(1 - p); return min(1.0, sum(math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * lp + (n - i) * lq) for i in range(k + 1)))
def reg_J(case, widths, n, spare):
    wts = np.array(VWT[case], float); wts /= wts.sum; cyc = 0.0; waste = 0.0
    for v, w_ in zip(VW, wts):
        fit = [s for s in widths if s >= v]
        if fit: s = min(fit); cyc += w_ * 1.0; waste += w_ * (s - v) / s
        else: s = max(widths); cyc += w_ * OV.split_lcd(v, s).parts
    spill = max(0, WSET[case] - n) / WSET[case]; cyc *= 1 + 9 * spill                    # an operand not in a slot comes from near memory (10x) (A)
    tot = int(math.ceil(n * (1 + spare))); y = pgood(tot, tot - n, CO.HOP_FAIL[case] if case in CO.HOP_FAIL else 0.01) if spare > 0 else (1 - CO.HOP_FAIL[case]) ** n
    area = tot * (sum(widths) / len(widths)) if False else tot * max(widths)
    return y / (cyc * (1 + area / AREA0))
def c3(case):
    import itertools
    best = {}
    cases = "worst" if case == "worst" else case
    gridA = [(ws, n, s) for k in (1, 2, 3) for ws in itertools.combinations(VW, k) for n in (4, 8, 12, 16, 24, 32, 48, 64) for s in (0.0, 0.025, 0.05, 0.075, 0.10)]
    gridB = [((w,), n, 0.0) for w in (32, 64) for n in (8, 16, 32)]
    a = max(gridA, key=lambda g: reg_J(case, *g)); b = max(gridB, key=lambda g: reg_J(case, *g)); the = ((32, 64, 128), 32, 0.05)
    return dict(A=dict(best=str(a), J=reg_J(case, *a)), B=dict(best=str(b), J=reg_J(case, *b)), his_default=dict(best=str, J=reg_J(case, *the)), grid=len(gridA))
# ---------------- C4: core-beat coverage by the link timing (latch + assigned delays + HoldGate) vs a global clock tree
def Q(x): return 0.5 * math.erfc(x / math.sqrt(2))
def word_loss(case, UI, lane):
    t = CO.TIMING[case]; dmax = 32 * UI; sig = math.sqrt(t["jit"] ** 2 + (t["eps"] * dmax + 1e-5 * t["dT"] * dmax) ** 2)
    win = (CO.LATCH_CLOCK_UI * UI / 2) if lane == "A" else (CO.SKEW_BUDGET_UI * UI)     # A latch window; B: the saved 0.349 UI skew budget without a latch
    p = 2 * Q(win / sig)
    return 1 - (1 - p) ** 32
def c4(case):
    r = {}
    for lane in "AB":
        ok = [UI for UI in (5, 8, 10, 12, 16, 20, 30, 50, 100, 200, 400) if word_loss(case, UI, lane) <= 1e-9]
        UI = min(ok) if ok else None; r[lane] = dict(min_UI_ps=UI, max_beat_GHz=(1000.0 / (UI * CO.LATCH_CLOCK_UI) if UI else None), loss_at_UI=(word_loss(case, UI, lane) if UI else None))
    # MC cross-check of the analytic loss against the real transmit_word at a stressed point
    UI = CO.TIMING[case]["UI"]; rng = random.Random(5); N = 4000; lost = sum(any(x is None for x in TM.transmit_word([1] * 32, case, rng, True, sigma_scale=3.0)) for _ in range(N)) / N
    t = CO.TIMING[case]; dmax = 32 * UI; sig = 3.0 * math.sqrt(t["jit"] ** 2 + (t["eps"] * dmax + 1e-5 * t["dT"] * dmax) ** 2); an = 1 - (1 - 2 * Q((CO.LATCH_CLOCK_UI * UI / 2) / sig)) ** 32
    r["mc_check"] = dict(mc=lost, analytic=an, ok=abs(lost - an) < max(0.02, 0.2 * an)); return r
def timers(case, n=3000):
    rng = random.Random(3); out = {}
    def mk(bias): return lambda info: (info["t"] * (1 + bias * rng.random), info["s"])
    for mode in ("main", "vote", "hybrid", "auto"):
        spread = {"worst": 0.6, "middle": 0.2, "best": 0.02}[case]
        D = TimerDecider([mk(0.0), mk(spread), mk(spread * 2)], mode=mode, tol=0.05, min_ttl=1, max_ttl=10 ** 5)
        for i in range(n): D.decide("shadow", {"t": 50 + i % 7, "s": rng.random * 2})
        out[mode] = dict(cost_per_decision=D.cost / n, outvote_rate=D.outvote_rate)
    return out
# ---------------- C5: near memory (the: most-used stay on the short side, timers send them back, unbounded) swept over room; B: LRU of the same room
def c5(case):
    n = CO.N_INSTR[case]; L = 40000; r = random.Random(9); w = [1.0 / (i + 1) ** 1.1 for i in range(n)]; ids = r.choices(range(n), weights=w, k=L); res = {}
    def sim(lane, cap, ttl):
        tab = {}; hits = 0; last = {}; cnt = {}
        for t, i in enumerate(ids):
            cnt[i] = cnt.get(i, 0) + 1
            if i in tab and (ttl is None or t - last[i] <= ttl): hits += 1; last[i] = t; continue
            if i in tab: del tab[i]
            if lane == "A":                                   # most used stay: admit if room, or replace the least-used resident when this one is used more
                if len(tab) < cap: tab[i] = 1; last[i] = t
                else:
                    v = min(tab, key=lambda k: cnt.get(k, 0)) if t % 16 == 0 or True else None
                    if cnt[i] > cnt[v]: del tab[v]; tab[i] = 1; last[i] = t
            else:
                if len(tab) >= cap: tab.pop(next(iter(tab)))
                tab.pop(i, None); tab[i] = 1
        return hits / L
    caps = (16, 64, 256, 1024); best = {}
    for lane in "AB":
        opts = [(c, tt) for c in caps for tt in ((None, 5000) if lane == "A" else (None,))]
        sc = []
        for c, tt in opts:
            h = sim(lane, c, tt) if not (lane == "B" and False) else 0; lat = h * 1.0 + (1 - h) * 4.0; sc.append((1 / (lat * (1 + c / 256.0)), c, tt, h))
        j, c, tt, h = max(sc, key=lambda x: x[0]); best[lane] = dict(room=c, timer=tt, hit=h, J=j)
    return best
# ---------------- C6: cores and size (Hill-Marty style, Pollack rule; the 6 sizes + adaptive 1/2/3 size classes vs one size)
def c6(case):
    f = {"worst": 0.10, "middle": 0.04, "best": 0.01}[case]; AREA = 256.0; PW = {"worst": 1.4, "middle": 1.0, "best": 0.8}[case]; PCAP = 300.0; sizes = (1, 2, 4, 8, 16, 32)
    def speed(mix):                                              # mix: list of (size, count)
        a = sum(s * c for s, c in mix); p = a * PW
        if a > AREA or p > PCAP or not mix: return 0.0
        par = sum(c * math.sqrt(s) for s, c in mix); sb = max(s for s, _ in mix); return 1.0 / (f / math.sqrt(sb) + (1 - f) / par)
    import itertools
    B = max(((s, c) for s in sizes for c in range(1, 257)), key=lambda x: speed([x])); bB = speed([B])
    A = (None, 0)
    for k in (1, 2, 3):
        for ss in itertools.combinations(sizes, k):
            for cs in itertools.product((0, 1, 2, 4, 8, 16, 32, 64, 128, 256), repeat=k):
                if sum(cs) == 0: continue
                mix = [(s, c) for s, c in zip(ss, cs) if c]; v = speed(mix)
                if v > A[1]: A = (mix, v)
    return dict(A=dict(best=str(A[0]), speedup=A[1]), B=dict(best=f"{B[1]} cores of size {B[0]}", speedup=bB))
if __name__ == "__main__":
    t0 = time.time
    for case in CASES:
        n = {"worst": 4000, "middle": 1500, "best": 600}[case]
        OUT[case] = dict(c1=c1(case, n), c2=c2(case, {"worst": 400, "middle": 200, "best": 100}[case]), c3=c3(case), c4=c4(case), timers=timers(case), c5=c5(case), c6=c6(case)); print(case, "done", round(time.time - t0, 1), flush=True)
    json.dump(OUT, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ck", "core_all.json"), "w"), indent=1, default=str)

#!/usr/bin/env python3
"""C6a (): 'Make by trying all possible combos' -> making-method combo race for the diamond replacement (cubic BAs thin film, the blends, the molecule designs).
Combos the+the and the+public in both lanes (A Syldrun, B GP BO) with worst/mid/best cases, two horizons (today / future), three score profiles. Exhaustive scan = truth.
PUBLIC steps are marked public. The ideas are from the words (quotes in the report). All numbers marked A are stand-in assumptions; PUB figures are from the cited public papers.
Everything is Syldrun-found and needs the pick/tweak for inventorship. Usage: python3 making_race.py [pass]"""
import sys, os, json, itertools, math, time
from multiprocessing import Pool
sys.path.insert(0, "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race-g1-2026-11-19")
from lane_util import lane_A, lane_B
CASES = ("worst", "mid", "best")
KCAP = 1300.0; KFLOOR = 400.0      # best measured BAs crystal, public (Science 2018); floor = copper (400): a 'diamond replacement' must at least beat copper
FILM = ["cubic BAs film (the word)", "BAs + AlN blend (the tested)", "BAs + Si3N4 blend (the tested)", "the organic-molecule film", "the non-organic-molecule film"]
BL = {"worst": [1, .85, .85, 0, 0], "mid": [1, .81, .79, 0, 0], "best": [1, .76, .76, 0, 0]}   # kappa vs plain BAs from the tests (3.4/3.8/3.9 and 3.4/3.7/3.9 over 4.0/4.7/5.1)
ROUTE = ["the fab-park layered build (no public growth step)", "seeded CVT crystal, slice/thin (public)", "MBE on SiC/sapphire (public)", "gas-source MBE on GaAs (public)", "MOCVD/CVD (public technique; no BAs film reported)", "sputter / PLD (public technique; BAs untested)", "van der Waals / remote epitaxy (public concept; predicted)", "flux growth (public technique; BAs untested)"]
PUBLIC = [False, True, True, True, True, True, True, True]
# per route, (worst, mid, best): kappa W/mK for plain BAs film, yield, cost index (MBE mid = 6), max area cm2, arsenic-safety index 1 best..5 worst, TRL today
R = {0: dict(k=(1, 10, 80), y=(.05, .3, .7), c=(6, 3, 1.5), a=(100, 1000, 5000), s=2.5, trl=0), 1: dict(k=(500, 1000, 1300), y=(.1, .3, .5), c=(40, 25, 15), a=(.02, .04, .08), s=3, trl=3),
     2: dict(k=(3, 20, 60), y=(.2, .5, .7), c=(10, 6, 4), a=(20, 45, 45), s=3, trl=3), 3: dict(k=(1, 5, 30), y=(.3, .6, .8), c=(8, 5, 3), a=(20, 45, 45), s=3, trl=3),
     4: dict(k=(0.5, 5, 200), y=(.05, .2, .5), c=(4, 2.5, 1.5), a=(180, 300, 700), s=4, trl=1), 5: dict(k=(0.5, 3, 40), y=(.1, .4, .7), c=(2, 1.2, .8), a=(300, 700, 700), s=2, trl=1),
     6: dict(k=(5, 100, 400), y=(.05, .3, .6), c=(12, 7, 4), a=(10, 45, 180), s=3, trl=1), 7: dict(k=(20, 200, 600), y=(.05, .2, .4), c=(30, 18, 10), a=(.05, .2, 1), s=3.5, trl=1)}
MOL = {3: dict(k=(.5, 5, 30), y=(.1, .3, .6), c=.5, s=1.5), 4: dict(k=(.5, 5, 30), y=(.1, .3, .6), c=.5, s=1.5)}                    # no data in the words: wide stand-ins (A)
OKROUTE = {0: {0, 1, 2, 3, 4}, 1: {0}, 2: {0, 1, 2}, 3: {0}, 4: {0, 1, 2, 3, 4}, 5: {0, 1, 2, 4}, 6: {0}, 7: {0}}                  # route -> film families it can make (index by route); molecule films only via the build, CVD, sputter
SUB = ["Si", "3C-SiC/Si", "sapphire", "GaAs(100)", "GaN", "diamond", "BAs seed crystal", "AlN (the material)"]
SK = [.7, 1.0, .9, .8, .9, 1.1, 1.2, .9]; SC = [1, 1.3, 1.1, 1.5, 2, 4, 6, 1.2]; SA = [1e9, 1e9, 1e9, 1e9, 1e9, 100, .1, 1e9]          # kappa mult, cost mult, area cap cm2 (A)
FIN = ["none", "bond / transfer (ALD Al2O3 + O2 plasma + 773 K anneal; public, Nature Electronics 2021)", "anneal 773 K in vacuum (public step)", "layered stack with AlN (the layering,  'as combos')", "thin spread + insulation ()"]
FK = [1, .9, 1.1, .9, 1.15]; FY = [1, .8, 1, 1.2, 1]; FC = [1, 1.5, 1.1, .9, .95]; FA = [1, 1, 1, 1.3, 1]; FS = [0, 0, 0, -.3, 0]
AS = ["vibration / frequency / sound ()", "magnets (the pos 2271, )", "forced gravity ()", "trap-bounce-store-release filters on the species flux ()", "prism / angles / volleys ()", "own energy source, heat reuse, solar / volcanic (the pos 2222, 1431)"]
EFF = [dict(k=1.02, y=1.10, c=1.03, a=1.0), dict(k=1.05, y=1.10, c=1.05, a=1.0), dict(k=1.03, y=1.05, c=1.15, a=1.0), dict(k=1.15, y=1.10, c=1.10, a=1.0, s=-.3), dict(k=1.05, y=1.05, c=1.20, a=1.0), dict(k=1.0, y=1.0, c=.90, a=1.0)]
FLUID = {1, 7}                                                                                   # routes where melt / vapour-transport convection exists (public analogy: magnetic Czochralski silicon)
def appl(r, i):                                                                                  # how much of assist i applies to route r (A)
    if i == 5: return 1.0
    if i in (3, 4): return 0.2 if r in FLUID else 1.0
    return 1.0 if r in FLUID else 0.2
PROFILES = {"quality-first": (1.0, .3, .2, .2), "balanced": (.6, .5, .5, .4), "scale-cost-first": (.3, .5, .9, .8)}; HORIZONS = ("today", "future")
def valid(p):
    f, r, s = p[0], p[1], p[2]
    if f not in OKROUTE[r]: return False
    if r in (1, 7) and s != 6: return False                                                      # CVT / flux grow on their own seeds
    if r == 3 and s != 3: return False                                                           # gas-source MBE shown on GaAs(100)
    if r == 0 and s in (3,): return False
    return True
RECIPES = [(f, r, s) for f in range(5) for r in range(8) for s in range(8) if valid((f, r, s))]   # coupled group: film family + growth route + substrate (only legal triples)
def expand(p): return RECIPES[p[0]] + tuple(p[1:])
SP = [("recipe", list(range(len(RECIPES)))), ("finish", list(range(5)))] + [("as%d" % i, [0, 1]) for i in range(6)]
NAMES = [n for n, _ in SP]
BASE = (RECIPES.index((0, 2, 1)), 0, 0, 0, 0, 0, 0, 0)                                                              # reference: plain BAs by public MBE on 3C-SiC/Si, nothing of the added
def attrs(p, case):
    f, r, s, fin = p[:4]; ai = [i for i in range(6) if p[4 + i]]; ci = CASES.index(case); d = R[r]
    if f >= 3: k = MOL[f]["k"][ci]; y = MOL[f]["y"][ci]; c = d["c"][ci] * MOL[f]["c"]; sf = MOL[f]["s"]
    else: k = d["k"][ci] * BL[case][f]; y = d["y"][ci] * (1.2 if f else 1); c = d["c"][ci] * (.85 if f else 1); sf = d["s"] - (.3 if f else 0)
    area = min(d["a"][ci], SA[s]) * (1 if f < 3 else 1)
    km = SK[s]; cm = SC[s]
    if fin == 1: km = .95; cm = SC[s] * .6
    k *= km * (FK[fin] if fin != 4 else 1.0); y *= FY[fin]; c *= cm * FC[fin]; area *= FA[fin]; sf += FS[fin]
    for i in ai:
        e = EFF[i]; a = appl(r, i); amp = {"worst": 0.0, "mid": 1.0, "best": 2.0}[case] * a
        k *= 1 + (e["k"] - 1) * amp; y *= 1 + (e["y"] - 1) * amp; c *= (1.1 if case == "worst" and i != 5 else 1) * (1 + (e["c"] - 1) * (1.0 if i != 5 else amp)); sf += e.get("s", 0) * min(amp, 1) * (1 if case != "worst" else 0)
    n = len(ai); y *= .97 ** n; c *= 1.05 ** n
    k = min(k, KCAP) * (FK[4] if fin == 4 else 1.0)                                                # material kappa cannot beat the best measured BAs crystal (PUB ~1300); thin-spread factor is a system effect
    return dict(k=k, y=min(y, .95), c=c, area=area, safety=sf, trl=d["trl"])
def feasible(p, hz):
    a = attrs(p, "mid")
    if a["safety"] >= 4: return False
    if hz == "today": return p[1] in (1, 2, 3) and p[0] == 0 and p[3] in (0, 1, 2, 4) and R[p[1]]["trl"] >= 3   # today = a route with demonstrated public BAs evidence + bolt-on equipment (the assists, public finishing steps); no blends / molecule films / the build / layering (future)
    return True
def J(p, case, prof, hz):
    p = expand(p)
    if not feasible(p, hz): return 0.0
    a = attrs(p, case); wq, wy, wc, ws = PROFILES[prof]
    q = max(a["k"], .01) / 1500.0; sc = math.log10(1 + a["area"]) / math.log10(1001); feas = .25 + .75 * min(1, a["trl"] / 6) if hz == "future" else 1.0
    fl = min(1.0, a["k"] / KFLOOR) ** 2
    return fl * (q ** wq) * (a["y"] ** wy) * ((a["c"] / 6.0) ** -wc) * (max(sc, 1e-3) ** ws) * ((6 - a["safety"]) / 5.0) * feas
def prov(p):
    the = p[0] in (1, 2, 4) or p[0] >= 3 or p[3] in (3, 4) or any(p[4 + i] for i in range(6)) or p[1] == 0 or p[2] == 7
    pub = R[p[1]] and PUBLIC[p[1]]
    if p[1] == 0 and (p[3] in (0, 3, 4)): return "the + the" if not (p[3] == 1 or p[3] == 2) else "the + public (finishing step public)"
    if not the: return "public only (reference)"
    return "the + public"
PAIRS = (("recipe", "finish"), ("finish", "as3"), ("as0", "as1"), ("as2", "as4"), ("recipe", "as3"))
def task(a):
    prof, hz, counts, starts = a; out = {}; startA = BASE
    for case in CASES:
        f = lambda p, c=case: J(p, c, prof, hz)
        # Lane A: Syldrun (coordinate descent, worst case first, warm start, learned starts)
        bA, jA, stA, gains, order = lane_A(SP, f, startA, PAIRS, counts)
        for s0 in starts:
            b2, j2, st2, g2, _ = lane_A(SP, f, tuple(s0), PAIRS, counts); stA += st2
            if j2 > jA * (1 + 1e-12): bA, jA = b2, j2
        bB = None; stB = 0
        for seed in (1, 2, 3):
            b, j, st = lane_B(SP, f, BASE, seed, 240); stB += st
            if bB is None or j > bB[1]: bB = (b, j)
        allj = sorted(((f(p), p) for p in itertools.product(*[v for _, v in SP])), key=lambda x: (-x[0], x[1]))
        top = [(j, list(p)) for j, p in allj[:40]]
        bestby = {}
        for j, p in allj:
            if j <= 0: break
            t = prov(expand(p))
            if t not in bestby: bestby[t] = (j, list(p))
        out[case] = dict(A=dict(best=list(bA), J=jA, steps=stA, order=order), B=dict(best=list(bB[0]), J=bB[1], steps=stB), truth=dict(J=allj[0][0], best=list(allj[0][1])), top=top, bestby=bestby, n=len(allj), base_J=f(BASE), gains=gains)
        startA = bA
    return (prof, hz), out
if __name__ == "__main__":
    t0 = time.time; ps = sys.argv[1] if len(sys.argv) > 1 else "1"; counts = {}; starts = []
    if ps == "2":
        P1 = json.load(open("making_p1.json"))["rows"]
        for k, o in P1.items:
            for c in CASES:
                for g, v in o[c]["gains"].items: counts[g] = counts.get(g, 0) + v
                starts.append(o[c]["A"]["best"])
        starts = [list(x) for x in sorted({tuple(x) for x in starts})]
    jobs = [(p, h, counts, starts) for p in PROFILES for h in HORIZONS]
    with Pool(6) as pl: res = pl.map(task, jobs)
    Rr = {"%s|%s" % k: o for k, o in res}; json.dump(dict(rows=Rr, wall=time.time - t0), open("making_p%s.json" % ps, "w"), default=str)
    for k, o in Rr.items:
        for c in CASES:
            r = o[c]; print(k, c, "A/truth %.4f B/truth %.4f" % (r["A"]["J"] / max(r["truth"]["J"], 1e-12), r["B"]["J"] / max(r["truth"]["J"], 1e-12)), "stepsA %d B %d" % (r["A"]["steps"], r["B"]["steps"]), r["n"])
    print("wall %.0fs" % (time.time - t0))

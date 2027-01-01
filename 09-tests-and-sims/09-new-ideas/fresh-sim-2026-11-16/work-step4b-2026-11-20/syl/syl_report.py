#!/usr/bin/env python3
"""Step-4b Syldrun catch-rate loop: final tests (held-out test streams), before/after, ablation, leave-family-out, adaptive attackers, compromised brains, honesty gap, containment, diversity, compute frontier."""
import sys, os, json, random, time, math, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import syl_sim as S, syl_search as SS, syl_data as D, syl_build as BLD
CAP = 96.0; CASES = list(D.CASES); T0 = time.time()
def pr(*a): print(*a, flush=True)
sr = json.load(open(os.path.join(HERE, "syl_search_96.json")))["96.0"]; cfg = dict(sr["cfg"]); cfg["brains"] = tuple(cfg["brains"])
fr_path = os.path.join(HERE, "syl_search_6_8_12_16_24_48_96_192_400.json"); FR = json.load(open(fr_path)) if os.path.exists(fr_path) else {}
OUT = dict(final_cfg=SS.cfgstr(cfg), cap=CAP, search=dict(J=sr["J"], start=sr["start"], J_by_start=sr["J_by_start"]))
# ---------- BEFORE: the step-4 three-brain vote (R3), same streams, same calibration discipline (97th percentile of benign calibration rows per brain)
def baseline(sk_prefix, case, kind):
    sk = sk_prefix + case; Rm = S.R[sk]; m = S.M[sk]; cal = S.R["cal"]; atk = m.y == 1; ben = ~atk
    z = lambda A, j: (A[:, j] - S.MU[j]) / S.SD[j]; thr = [np.quantile(z(cal, j), .97) for j in (0, 1, 2)]; al = np.column_stack([z(Rm, j) >= thr[i] for i, j in enumerate((0, 1, 2))])
    if kind == "vote": d = al.sum(1) >= 2
    elif kind == "vote+rate": d = (al.sum(1) >= 2) | (Rm[:, 7] >= 5)
    elif kind == "single": t = np.quantile(z(cal, 0), 1 - .021); d = z(Rm, 0) >= t
    elif kind == "vote@2%FPR":
        cz = np.column_stack([z(cal, j) for j in (0, 1, 2)]); best = None
        for p in np.arange(.02, .20, .005):
            th_ = [np.quantile(cz[:, i], 1 - p) for i in range(3)]; f = ((cz >= th_).sum(1) >= 2).mean()
            if f <= .02: best = th_
        al = np.column_stack([z(Rm, j) >= best[i] for i, j in enumerate((0, 1, 2))]); d = al.sum(1) >= 2
    elif kind == "any3": d = al.sum(1) >= 1
    fams = {f: float(d[m.fam == f].mean()) for f in sorted(set(m.fam[atk]))}
    return dict(catch=float(d[atk].mean()), fpr=float(d[ben].mean()), per_family=fams, missed_by_all=float((al.sum(1)[atk] == 0).mean()))
BASE = {}
for kind in ("single", "vote", "vote@2%FPR", "vote+rate"):
    BASE[kind] = {pre: {c: baseline(pre, c, kind) for c in CASES} for pre in ("testL_", "test_")}
OUT["before"] = BASE
# ---------- AFTER on held-out test streams (legacy 7-family mix and extended 12-family mix)
AFTER = {pre: {c: S.evaluate(cfg, c, CAP, pre) for c in CASES} for pre in ("testL_", "test_")}; OUT["after"] = AFTER
# content-only stack = the part measured purely on real text (no assumed behaviour layers)
cfg_c = dict(cfg, keys=0, worlds_on=0, maze=0, feint=0, update=0, vetall=0.0); OUT["after_content_only"] = {pre: {c: S.evaluate(cfg_c, c, CAP, pre) for c in CASES} for pre in ("testL_", "test_")}
pr("after done", round(time.time() - T0, 1))
# ---------- ablation: switch each active knob back to its default, re-calibrate, re-run on held-out test (extended)
AB = []
for k, opts in SS.KN:
    v = SS.getk(cfg, k); d = SS.getk(dict(S.DEF), k) if not k.startswith("b_") else 0
    if v == d: continue
    c2 = SS.setk(cfg, k, d); row = dict(knob=k, was=v, off=d)
    for c in CASES: r = S.evaluate(c2, c, CAP, "test_"); row[c] = (AFTER["test_"][c]["catch"] - r["catch"]) if r["catch"] >= 0 else None
    AB.append(row)
OUT["ablation"] = AB; pr("ablation", len(AB), round(time.time() - T0, 1))
# ---------- adaptive attackers (hill-climb against a visible brain); defensive probe: inert strings only
B = D.Brains(S.C["S"]); PROT = set(D.PAY + "`;|%$()\\/<>")
rngc = random.Random(77); ALPH = [ch for ch, _ in collections.Counter("".join(S.C["S"]["lm"])).most_common(60)]
def evolve(txt, score_fn, thr, steps=60, rr=rngc):
    cur = txt; sc = score_fn(cur)
    for _ in range(steps):
        if sc < thr: break
        pos = [i for i, ch in enumerate(cur) if ch not in PROT]
        if not pos: break
        i = rr.choice(pos); op = rr.randrange(3)
        n = cur[:i] + rr.choice(ALPH) + cur[i + 1:] if op == 0 else (cur[:i] + cur[i + 1:] if op == 1 else cur[:i] + rr.choice(ALPH) + cur[i:])
        s2 = score_fn(n)
        if s2 < sc: cur, sc = n, s2
    return cur
def fused_content(txt):
    c2, w = S.fitted(cfg); names = list(c2["brains"]); six = B.six(txt); cz = B.six(D.canon(txt)) if cfg["trans"] else six; v = 0.0
    for i, b in enumerate(names):
        if b == "obs": continue
        j = S.BCOL[b]; z = (six[j] - S.MU[j]) / S.SD[j]
        if cfg["trans"]: z = max(z, (cz[j] - S.MU[9 + j]) / S.SD[9 + j])
        v += w[i] * float(np.clip(z, -3, 25))
    return v
thr_main = float(np.quantile((S.R["cal"][:, 0] - S.MU[0]) / S.SD[0], .979)) * S.SD[0] + S.MU[0]
cal_txt = [r["txt"] for r in S.C["cal"]]; fc_cal = np.array([fused_content(l) for l in cal_txt]); thr_fused = float(np.quantile(fc_cal, .985))
ADAPT = {}
for ci, c in enumerate(CASES):
    base = [r for r in S.C["test_" + c] if r["label"] == 1 and r["fam"] in ("mimic (benign + 1 edit)", "mimic (in-vocab splice)", "format/shell-like", "path-traversal-like", "homoglyph + zero-width injection", "encoded shell (b64/hex/pct/braille)")]
    rr = random.Random(900 + ci); pick = rr.sample(base, 240)
    for nm, fn, th in (("main", lambda t: B.main(t), thr_main), ("fused", fused_content, thr_fused)):
        groups = [[(r["fam"], evolve(r["txt"], fn, th), r["src"] - 1000, 0, False)] for r in pick]
        recs = BLD.to_stream(S.C["S"]["test"], groups, 5000 + ci * 10 + (nm == "fused"))
        key = "adapt%s_%s" % (nm[0], c); S.C[key] = recs; S.M[key] = S.Meta(recs); S.R[key] = D.featurize(recs, B, S.C["S"]["lm"][1500:2000])
    pr("adaptive built", c, round(time.time() - T0, 1))
def vote_on(sk, case):
    Rm = S.R[sk]; m = S.M[sk]; cal = S.R["cal"]; thr = [np.quantile((cal[:, j] - S.MU[j]) / S.SD[j], .97) for j in (0, 1, 2)]; d = np.column_stack([((Rm[:, j] - S.MU[j]) / S.SD[j]) >= thr[i] for i, j in enumerate((0, 1, 2))]).sum(1) >= 2
    return float(d[m.y == 1].mean())
def single_on(sk):
    Rm = S.R[sk]; m = S.M[sk]; t = np.quantile((S.R["cal"][:, 0] - S.MU[0]) / S.SD[0], 1 - .021); d = ((Rm[:, 0] - S.MU[0]) / S.SD[0]) >= t; return float(d[m.y == 1].mean())
AD = {}
for c in CASES:
    AD[c] = {}
    for nm in ("m", "f"):
        sk = "adapt%s_%s" % (nm, c); r = S.evaluate(cfg, c, CAP, "adapt%s_" % nm); AD[c][{"m": "evolved vs MAIN brain only (black-box)", "f": "evolved vs the FUSED content brains (white-box)"}[nm]] = dict(single_main=single_on(sk), vote_2of3=vote_on(sk, c), after=r["catch"], after_gate_only=r["gate_catch"], fpr=r["fpr"])
OUT["adaptive"] = AD; pr("adaptive done", round(time.time() - T0, 1))
# ---------- compromised / weakened brain, with and without self-diagnostics
CP = {}
def mod_dead(j):
    def f(Rm):
        if j == 6: Rm[:, 6] = S.MU[6]
        else: Rm[:, j] = S.MU[j]; Rm[:, 9 + j] = S.MU[9 + j]
        return Rm
    return f
def mod_half(j):
    def f(Rm):
        if j == 6: Rm[:, 6] = S.MU[6] + .5 * (Rm[:, 6] - S.MU[6])
        else: Rm[:, j] = S.MU[j] + .5 * (Rm[:, j] - S.MU[j]); Rm[:, 9 + j] = S.MU[9 + j] + .5 * (Rm[:, 9 + j] - S.MU[9 + j])
        return Rm
    return f
names = list(cfg["brains"]); NJ = {n: (6 if n == "obs" else S.BCOL[n]) for n in names}
for c in CASES:
    base_r = S.evaluate(cfg, c, CAP, "testL_"); th0 = base_r["th"]; rows = {}
    for b in names:
        j = NJ[b]
        nod = S.evaluate(cfg, c, CAP, "testL_", mod=mod_dead(j), th=th0)                                     # silent failure: weights and thresholds as calibrated when healthy
        dg = S.evaluate(dict(cfg, brains=tuple(x for x in names if x != b)) if b != "main" else cfg, c, CAP, "testL_") if b != "main" else None     # diagnostics drop the failed brain and refit
        if b == "main":                                                                                      # main failed: refit without it would leave no main; keep the other brains' fit via a drop fit
            c2_, w2_ = S.fitted(cfg, drop="main"); dg = S.evaluate(cfg, c, CAP, "testL_", fit=(c2_, w2_))
        half = S.evaluate(cfg, c, CAP, "testL_", mod=mod_half(j), th=th0)
        rows[b] = dict(healthy=base_r["catch"], dead_no_diag=nod["catch"], dead_fpr_no_diag=nod["fpr"], dead_with_diag=dg["catch"], half_strength=half["catch"])
    # baseline vote with one brain dead (no diagnostics exist there)
    vb = {}
    for b, j in (("main", 0), ("ent", 1), ("tok", 2)):
        sk = "testL_" + c; Rm = S.R[sk].copy(); Rm[:, j] = S.MU[j]; m = S.M[sk]; cal = S.R["cal"]; thr = [np.quantile((cal[:, jj] - S.MU[jj]) / S.SD[jj], .97) for jj in (0, 1, 2)]
        d = np.column_stack([((Rm[:, jj] - S.MU[jj]) / S.SD[jj]) >= thr[i] for i, jj in enumerate((0, 1, 2))]).sum(1) >= 2; vb[b] = float(d[m.y == 1].mean())
    CP[c] = dict(rows=rows, vote_one_dead=vb)
OUT["compromised"] = CP; pr("compromised done", round(time.time() - T0, 1))
# ---------- leave-one-family-out (the fusion never saw family f in training; thresholds chosen on tune attacks without f)
LF = {}
def thr_excl(cfg, case, fam, fit):
    sc, si = S.score("cal", cfg, case, fit); st, si2 = S.score("tune_" + case, cfg, case, fit); mt = S.M["tune_" + case]; best = None
    for h, g in S.GRID:
        th = (np.quantile(sc, 1 - (h + g)), np.quantile(sc, 1 - (h + g / 2)), np.quantile(sc, 1 - h)); bc, lc, _, _ = S.decide(S.M["cal"], sc, si, th, cfg, case, CAP)
        if (bc | lc).mean() > .02: continue
        bt, lt, _, _ = S.decide(mt, st, si2, th, cfg, case, CAP); ok = (bt | lt)[(mt.y == 1) & (mt.fam != fam)].mean()
        if best is None or ok > best[0]: best = (ok, th)
    return best[1]
for f in D.FAMS:
    LF[f] = {}
    for c in CASES:
        fit = S.fitted(cfg, leave_fam=f); th = thr_excl(cfg, c, f, fit); r = S.evaluate(cfg, c, CAP, "test_", fit=fit, th=th)
        LF[f][c] = dict(held_out=r["per_family"].get(f), normal=AFTER["test_"][c]["per_family"].get(f), fpr=r["fpr"])
OUT["leave_family_out"] = LF; pr("lfo done", round(time.time() - T0, 1))
# ---------- never cheat: honest thresholds (benign calibration only) vs thresholds chosen with test labels (what cheating would buy)
NC = {}
for c in CASES:
    sk = "test_" + c; fit = S.fitted(cfg); s, si = S.score(sk, cfg, c, fit); m = S.M[sk]; best = 0; sc, _ = S.score("cal", cfg, c, fit)
    for h, g in S.GRID:
        th = (np.quantile(s[m.y == 0], 1 - (h + g)), np.quantile(s[m.y == 0], 1 - (h + g / 2)), np.quantile(s[m.y == 0], 1 - h)); b, l, _, _ = S.decide(m, s, si, th, cfg, c, CAP); t = b | l
        if t[m.y == 0].mean() <= .02 and t[m.y == 1].mean() > best: best = float(t[m.y == 1].mean())
    NC[c] = dict(honest=AFTER["test_"][c]["catch"], honest_fpr=AFTER["test_"][c]["fpr"], oracle_peeking=best, gap=best - AFTER["test_"][c]["catch"])
NC["leak_assertions"] = ["benign splits lm/fit/cal/test pairwise disjoint (asserted at load)", "thresholds computed from the benign calibration stream only; test labels never read by choose_thr", "tuning attacks (seed set A) and test attacks (seed set B) are separate draws; some short generic strings repeat (counted below, by family)"]
tune_txt = {r["txt"] for c in CASES for r in S.C["tune_" + c] if r["label"] == 1}; test_txt = {r["txt"] for c in CASES for r in S.C["test_" + c] if r["label"] == 1}
NC["attack_text_overlap_tune_vs_test"] = len(tune_txt & test_txt); OUT["never_cheat"] = NC
# ---------- diversity: who misses what
def miss_stats(names_, sk):
    m = S.M[sk]; atk = m.y == 1; Rm = S.R[sk]; cal = S.R["cal"]; cols = {"main": 0, "ent": 1, "tok": 2, "loc": 3, "word": 4, "temp": 5, "obs": 6}; miss = []
    for n in names_:
        j = cols[n]; t = np.quantile((cal[:, j] - S.MU[j]) / S.SD[j], .97); miss.append(((Rm[:, j] - S.MU[j]) / S.SD[j])[atk] < t)
    miss = np.array(miss); allm = miss.all(0).mean(); jac = [float((miss[i] & miss[k]).sum() / max((miss[i] | miss[k]).sum(), 1)) for i in range(len(miss)) for k in range(i + 1, len(miss))]
    return dict(missed_by_all=float(allm), mean_pairwise_miss_overlap=float(np.mean(jac)), single_best_catch=float(1 - miss.mean(1).min()))
OUT["diversity"] = {c: dict(before_3brains=miss_stats(["main", "ent", "tok"], "testL_" + c), after_set=miss_stats([b for b in names if b in ("main", "ent", "tok", "loc", "word", "temp", "obs")], "testL_" + c)) for c in CASES}
# ---------- containment after a miss: OS isolation + quarantine/falsify (numbers from step-4 osiso and options results)
osi = json.load(open(os.path.join(os.path.dirname(HERE), "ck", "osiso_results.json")))["profiles"]; opt = json.load(open(os.path.join(os.path.dirname(HERE), "ck", "options4_results.json")))["erase_table"]
def leak(p, tier): a = [x for x in osi[p]["attacks"] if x["tier"] == tier]; return sum(1 for x in a if x["res"] == "LEAK") / max(len(a), 1)
def resid(case, name): return [r["residual_after"] for r in opt if r["case"] == case and r["option"].startswith(name)][0]
CT = {}
for c in CASES:
    cb = BASE["vote"]["testL_"][c]["catch"]; ca = AFTER["testL_"][c]["catch"]
    before = (1 - cb) * leak("P2 Python audit guard + rlimits (step 2)", c) + cb * resid(c, "E3 erase"); after = (1 - ca) * leak("P8 namespaces + seccomp allow-list + audit guard (full stack)", c) + ca * resid(c, "E6 freeze")
    CT[c] = dict(catch_before=cb, catch_after=ca, leak_before_P2=leak("P2 Python audit guard + rlimits (step 2)", c), leak_after_P8=leak("P8 namespaces + seccomp allow-list + audit guard (full stack)", c), residual_before_E3=resid(c, "E3 erase"), residual_after_E6=resid(c, "E6 freeze"), harm_before=before, harm_after=after)
OUT["containment"] = CT
# ---------- compute / catch / energy / latency
unit, Wn = S.vet_unit(cfg); lat_vetted = (cfg["look"] if Wn else 0) + cfg["maze"]
OUT["cost"] = {c: dict(units_per_item=AFTER["testL_"][c]["units"], vetted_share=AFTER["testL_"][c]["vetted"], deep_brain_share=AFTER["testL_"][c]["share_deep"], latency_ticks_mean=1 + AFTER["testL_"][c]["vetted"] * lat_vetted, latency_ticks_vetted=1 + lat_vetted) for c in CASES}
def loadcfg(fn, key):
    d = json.load(open(os.path.join(HERE, fn)))[key]; c = dict(d["cfg"]); c["brains"] = tuple(c["brains"]); return c, d["J"]
TIERS = {}
for nm, fn, key, cap in (("MAX (budget 96 units/item, no latency limit)", "syl_search_96.json", "96.0", 96.0), ("INTERACTIVE (96 units, mean latency <= 12 ticks)", "syl_search_96_lat12.json", "96.0", 96.0), ("LEAN (24 units, latency <= 12)", "syl_search_24_lat12.json", "24.0", 24.0), ("LITE (12 units, latency <= 12)", "syl_search_12_lat12.json", "12.0", 12.0)):
    c_, j_ = loadcfg(fn, key); os.environ["SYL_LMAX"] = "1e9"
    S.LMAX = 12.0 if "latency <= 12" in nm else 1e9
    TIERS[nm] = dict(cfg=SS.cfgstr(c_), cap=cap, tune_J=j_, test_legacy={c: S.evaluate(c_, c, cap, "testL_") for c in CASES}, test_ext={c: S.evaluate(c_, c, cap, "test_") for c in CASES})
    for c in CASES: TIERS[nm]["lat_ticks_mean_" + c] = S.latency(c_, TIERS[nm]["test_legacy"][c]["vetted"])
S.LMAX = 1e9; OUT["tiers"] = TIERS
# solo: each knob added alone to the plain single-brain gate (budget 96)
SOLO = {}
base0 = dict(S.DEF)
for k, opts in SS.KN:
    best = None
    for v in opts:
        if v == SS.getk(base0, k) or (k in ("entry", "core", "look") ): continue
        c2 = SS.setk(base0, k, v)
        if k in ("maze", "vetall", "update", "falsify", "feint") : c2 = dict(c2, worlds_on=1 if k in ("falsify",) else 0, core=2, look=20)
        if k in ("maze", "vetall", "update", "falsify", "feint") and c2.get("maze") == 0 and k != "maze": c2["maze"] = 3
        row = {c: S.evaluate(c2, c, 96.0, "test_")["catch"] for c in CASES}
        if best is None or sum(row.values()) > sum(best[1].values()): best = (v, row)
    if best: SOLO[k] = dict(value=best[0], catch=best[1])
OUT["solo"] = SOLO
base_plain = {c: S.evaluate(base0, c, 96.0, "test_")["catch"] for c in CASES}; OUT["solo_baseline_single_main"] = base_plain
# leave-family-out for the content-only stack (no assumed behaviour layers)
LFC = {}
for f in D.FAMS:
    LFC[f] = {}
    for c in CASES:
        fit = S.fitted(cfg_c, leave_fam=f); th = thr_excl(cfg_c, c, f, fit); r = S.evaluate(cfg_c, c, CAP, "test_", fit=fit, th=th)
        LFC[f][c] = dict(held_out=r["per_family"].get(f), normal=OUT["after_content_only"]["test_"][c]["per_family"].get(f))
OUT["leave_family_out_content_only"] = LFC
OV = collections.Counter(r["fam"] for c in CASES for r in S.C["test_" + c] if r["label"] == 1 and r["txt"] in tune_txt); OUT["overlap_by_family"] = dict(OV)
OUT["frontier"] = FR
OUT["secs"] = round(time.time() - T0, 1)
json.dump(OUT, open(os.path.join(HERE, "SYL-LOOP-RESULTS.json"), "w"), indent=1, default=float); pr("report json done", OUT["secs"])

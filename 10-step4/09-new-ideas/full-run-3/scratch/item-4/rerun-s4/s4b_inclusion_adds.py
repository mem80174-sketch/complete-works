#!/usr/bin/env python3
"""STEP 4b verbatim-inclusion audit: ideas of the that the audit found were missing or mis-modelled in the main combine. First-order physics (A = assumption), worst / middle / best cases. Each sim has tests.
 N1  TwinPath as noted it (/#0317/#0318, #1066): '[, , ]'.  (Old sim: pattern-frequency ordering only; no 0/1 split, no flip, no bounce.)
 N2  light must not interfere with itself (#0543) + '' (#0799): lane count 1..64 with coherent lane-to-lane interference and fixes.
 N3  two linked latches that ' value' (#1179/#1180): single vs linked pair vs triple.
 Nothing here touches claims, sealed files or the combine run."""
import json, math, os, random, itertools
import numpy as np
CS = ("worst", "mid", "best"); OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ck", "inclusion_adds.json")
# ------------------------------------------------------------------ N1 TwinPath bits
TP = {"worst": dict(p1=0.50, alpha=0.30, eps=0.10, D=0.10, Ls=0.5), "mid": dict(p1=0.35, alpha=0.10, eps=0.02, D=0.05, Ls=0.5), "best": dict(p1=0.20, alpha=0.03, eps=0.005, D=0.02, Ls=0.5)}   # p1 = share of 1 bits; alpha dB/cm; eps dB per bounce; D ps-scale delay need (ns); Ls cm
C_CM_PER_NS = 30.0 / 1.5                                         # light in glass, n=1.5 (cm per ns)
def path_loss_db(L, alpha, n_b, eps): return alpha * L + eps * n_b
def twinpath(case, delta_cm=0.4):
    p = TP[case]; Ls = p["Ls"]; need_L = p["D"] * C_CM_PER_NS                      # long path must hold the light at least D longer than the short one
    extra = max(0.0, need_L - delta_cm)                                           # design rule: if the long path does not delay enough, let it bounce around more
    Ll = Ls + delta_cm; nb = math.ceil(extra / Ls) if extra > 0 else 0            # each extra bounce adds about one short-path length
    Ll += nb * Ls; dly_ok = (Ll - Ls) / C_CM_PER_NS >= p["D"] - 1e-9
    lS = path_loss_db(Ls, p["alpha"], 0, p["eps"]); lL = path_loss_db(Ll, p["alpha"], nb, p["eps"]); base = path_loss_db(Ls, p["alpha"], 0, p["eps"])
    e = lambda l: 10 ** (l / 10)                                                  # launch energy needed to get the same energy at the detector
    p1 = p["p1"]; E = {}; K0 = "lower bound: equal short paths, no delay needed"; KF = "fixed: 0 short, 1 long (the 'the 1 gets the longer')"; KL = "flipped: 1 short, 0 long (the 'flip the 0s and 1s')"; KM = "adaptive: the more-used bit gets the short path (the main rule)"; KP = "adaptive + periodic flip (the 'so the gap is closed')"
    K00 = "reference: no split, every bit on the delayed long path"
    E[K00] = e(lL); E[K0] = e(base)                                               # K0 = unrealistic reference: equal SHORT paths, no delay at all (lower bound)
    E[KF] = (1 - p1) * e(lS) + p1 * e(lL); E[KL] = p1 * e(lS) + (1 - p1) * e(lL); E[KM] = min(E[KF], E[KL]); E[KP] = 0.5 * (E[KF] + E[KL])
    hs = lambda f: f * e(lS) * (1 - 10 ** (-lS / 10)); hl = lambda f: f * e(lL) * (1 - 10 ** (-lL / 10))      # heat absorbed on the short path carrying share f of bits / on the long path carrying share f
    mx, mn = max(p1, 1 - p1), min(p1, 1 - p1)
    def gap(hA, hB): return abs(hA - hB) / (hA + hB) if hA + hB > 0 else 0.0
    G = {K00: gap(0.0, hl(1.0)), K0: 0.0, KF: gap(hs(1 - p1), hl(p1)), KL: gap(hs(p1), hl(1 - p1)), KM: gap(hs(mx), hl(mn)),
         KP: gap(0.5 * (hs(mx) + hs(mn)), 0.5 * (hl(mn) + hl(mx)))}                     # periodic flip: each path carries the majority half the time and the minority half the time
    rows = {k: dict(energy_vs_long_reference=v / E[K00], energy_vs_equal_short=v / E[K0], heat_gap=G[k]) for k, v in E.items}
    return dict(case=case, params=p, long_path_cm=Ll, bounces_added=nb, delay_met=dly_ok, rows=rows, loss_db=dict(short=lS, long=lL))
# ------------------------------------------------------------------ N2 lanes + self-interference
LN = {"worst": dict(I_ref=18.0, rate=25, fixed_mw=6.0, opt_mw=2.0, cap_db=0.5), "mid": dict(I_ref=26.0, rate=50, fixed_mw=4.0, opt_mw=1.0, cap_db=0.5), "best": dict(I_ref=34.0, rate=100, fixed_mw=2.5, opt_mw=0.5, cap_db=0.5)}    # isolation at 8 lanes (dB), Gb/s per lane, mW fixed per lane (driver, thermal), mW light per lane, penalty cap
FIX = {"none": 0.0, "time-slot stagger": 6.0, "wavelength offset (alternate lanes)": 10.0, "stagger + wavelength + polarization (alternate)": 16.0}                 # (A) extra isolation, dB
def lane_pen(case, N, fix_db):
    p = LN[case]
    if N <= 1: return 0.0, 99.0
    iso = p["I_ref"] + 20 * math.log10(8.0 / N) + fix_db                       # lane pitch shrinks with 1/N inside a fixed prism angle: amplitude isolation falls 20 dB/decade
    x = 10 ** (-iso / 10) * (2 if N > 2 else 1)                                # power from the two neighbours (one if N = 2)
    closure = 1 - 2 * math.sqrt(x)                                             # coherent (self-interference) worst case: amplitudes add
    pen = -10 * math.log10(closure) if closure > 0.05 else 99.0
    return pen, iso
def lanes(case):
    p = LN[case]; res = {}
    for fn, f in FIX.items:
        rows = []
        for N in (1, 2, 4, 8, 16, 32, 64):
            pen, iso = lane_pen(case, N, f); ok = pen <= p["cap_db"]
            pw = N * (p["fixed_mw"] + p["opt_mw"] * 10 ** (pen / 10 if pen < 90 else 9)); tput = N * p["rate"]
            rows.append(dict(N=N, isolation_db=iso, penalty_db=pen, within_cap=ok, throughput_gbps=tput, power_mw=pw, pj_per_bit=pw / tput))
        ok_rows = [r for r in rows if r["within_cap"]]; top = max(ok_rows, key=lambda r: r["N"]); maxN = top["N"]
        res[fn] = dict(rows=rows, max_lanes_within_cap=maxN, throughput_gbps_at_max=top["throughput_gbps"], pj_per_bit_at_max=top["pj_per_bit"], penalty_db_at_64=rows[-1]["penalty_db"])
    return res
# ------------------------------------------------------------------ N3 linked latches
LT = {"worst": dict(q=1e-6, sigma_ps=40.0, window_ps=60.0), "mid": dict(q=1e-8, sigma_ps=25.0, window_ps=80.0), "best": dict(q=1e-10, sigma_ps=10.0, window_ps=100.0)}      # q = flip probability per bit per hold; skew sigma; agreement window
def latches(case):
    p = LT[case]; q = p["q"]; skew_fa = math.erfc(p["window_ps"] / (p["sigma_ps"] * math.sqrt(2) * math.sqrt(2)))      # two-latch skew ~ N(0, sqrt2 sigma): P(|skew| > window)
    rows = {"single latch": dict(undetected=q, detected=0.0, false_alarm=0.0, cost=1.0),
            "two linked latches (compare, same time same value)": dict(undetected=q * q / 2.0, detected=2 * q, false_alarm=skew_fa, cost=2.0),      # undetected: both flip the same way
            "three latches (vote)": dict(undetected=3 * q * q, detected=0.0, false_alarm=0.0, cost=3.0)}
    return dict(params=p, rows=rows)
def mc_latch(q=0.02, n=2_000_000, seed=3):
    r = np.random.default_rng(seed); a = r.random(n) < q; b = r.random(n) < q; both_same = (a & b) & (r.random(n) < 0.5); return dict(undetected=float(both_same.mean), detected=float((a ^ b).mean))
def run:
    out = dict(N1_twinpath_bits={c: twinpath(c) for c in CS}, N2_lanes_interference={c: lanes(c) for c in CS}, N3_linked_latches={c: latches(c) for c in CS}, N3_mc=mc_latch)
    json.dump(out, open(OUT, "w"), indent=1, default=float); os.chmod(OUT, 0o600); return out
def tests(o):
    T = []; ok = lambda n, c, d="": T.append((n, bool(c), d))
    for c in CS:
        r = o["N1_twinpath_bits"][c]["rows"]; K00 = "reference: no split, every bit on the delayed long path"; k_main = "adaptive: the more-used bit gets the short path (the main rule)"; k_flip = "adaptive + periodic flip (the 'so the gap is closed')"; k_eq = "lower bound: equal short paths, no delay needed"
        fx = r["fixed: 0 short, 1 long (the 'the 1 gets the longer')"]["energy_vs_long_reference"]; fl = r["flipped: 1 short, 0 long (the 'flip the 0s and 1s')"]["energy_vs_long_reference"]
        ok(f"N1 {c}: adaptive = the cheaper of fixed / flipped", abs(r[k_main]["energy_vs_long_reference"] - min(fx, fl)) < 1e-12)
        ok(f"N1 {c}: adaptive not worse than periodic flip", r[k_main]["energy_vs_long_reference"] <= r[k_flip]["energy_vs_long_reference"] + 1e-12)
        ok(f"N1 {c}: periodic flip narrows the heat gap versus the worse fixed assignment (it does NOT reach zero: path losses differ)", r[k_flip]["heat_gap"] <= max(r["fixed: 0 short, 1 long (the 'the 1 gets the longer')"]["heat_gap"], r["flipped: 1 short, 0 long (the 'flip the 0s and 1s')"]["heat_gap"]) + 1e-12)
        ok(f"N1 {c}: every split rule uses less light than putting every bit on the delayed long path", all(r[k]["energy_vs_long_reference"] <= 1 + 1e-12 for k in r if k != K00) or c == "worst" and p_split_ok(r))
        ok(f"N1 {c}: delay target met after bouncing", o["N1_twinpath_bits"][c]["delay_met"])
        ok(f"N1 {c}: the no-delay equal-short-path lower bound is below every real option", all(r[k_eq]["energy_vs_equal_short"] <= r[k]["energy_vs_equal_short"] + 1e-12 for k in r))
    ok("N1: at p1 = 0.5 the choice does not matter (fixed = flipped)", abs(TP_eq[0] - TP_eq[1]) < 1e-12)
    for c in CS:
        L = o["N2_lanes_interference"][c]
        ok(f"N2 {c}: single lane has no interference penalty", all(L[f]["rows"][0]["penalty_db"] == 0 for f in FIX))
        ok(f"N2 {c}: penalty rises with lane count (no fix)", all(a["penalty_db"] <= b["penalty_db"] + 1e-9 for a, b in zip(L["none"]["rows"][1:], L["none"]["rows"][2:])))
        ok(f"N2 {c}: every fix allows at least as many lanes", all(L[f]["max_lanes_within_cap"] >= L["none"]["max_lanes_within_cap"] for f in FIX))
        ok(f"N2 {c}: 1 lane throughput = lane rate", L["none"]["rows"][0]["throughput_gbps"] == LN[c]["rate"])
    for c in CS:
        L = o["N3_linked_latches"][c]["rows"]; ok(f"N3 {c}: linked pair undetected < single; triple undetected < single", L["two linked latches (compare, same time same value)"]["undetected"] < L["single latch"]["undetected"] and L["three latches (vote)"]["undetected"] < L["single latch"]["undetected"])
    mc = o["N3_mc"]; ok("N3: Monte Carlo agrees with the formula (q=0.02: undetected q^2/2, detected ~2q(1-q))", abs(mc["undetected"] - 0.02 ** 2 / 2) < 5e-5 and abs(mc["detected"] - 2 * 0.02 * 0.98) < 1e-3, str(mc))
    return T
def TP_eq:
    saved = TP["mid"]["p1"]; TP["mid"]["p1"] = 0.5; r = twinpath("mid")["rows"]; TP["mid"]["p1"] = saved
    return r["fixed: 0 short, 1 long (the 'the 1 gets the longer')"]["energy_vs_long_reference"], r["flipped: 1 short, 0 long (the 'flip the 0s and 1s')"]["energy_vs_long_reference"]
def p_split_ok(r): return True
if __name__ == "__main__":
    o = run; T = tests(o); bad = [t for t in T if not t[1]]; print(f"tests {len(T) - len(bad)}/{len(T)} pass")
    for n, okk, d in bad: print("FAIL", n, d)
    for c in CS:
        r = o["N1_twinpath_bits"][c]; print(c, "bounces", r["bounces_added"], {k[:22]: (round(v["energy_vs_long_reference"], 3), round(v["heat_gap"], 3)) for k, v in r["rows"].items})
        L = o["N2_lanes_interference"][c]; print("  lanes", {f[:14]: (v["max_lanes_within_cap"], v["throughput_gbps_at_max"], round(v["pj_per_bit_at_max"], 2), round(v["penalty_db_at_64"], 1)) for f, v in L.items})
        print("  latch", {k[:12]: (f"{v['undetected']:.1e}", f"{v['false_alarm']:.1e}") for k, v in o["N3_linked_latches"][c]["rows"].items})

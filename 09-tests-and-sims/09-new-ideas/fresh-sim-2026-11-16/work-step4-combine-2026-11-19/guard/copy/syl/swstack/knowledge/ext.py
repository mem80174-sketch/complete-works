"""numerics, architecture, statistics, optimisation, security, licences, economics. Standard library only."""
import math, random, statistics as st
from . import data
# ---- numerics / floating point
EPS64 = 2.0 ** -52; EPS32 = 2.0 ** -23; MAX16 = 65504.0
def close(a, b, rel=1e-9, abs_=0.0): return abs(a - b) <= max(rel * max(abs(a), abs(b)), abs_)
def safe_sum(xs): return math.fsum(xs)
def rel_err(a, b): return abs(a - b) / max(abs(b), 1e-300)
def float_roundtrip_ok(x, bits=64): 
    import struct
    f = {64: "d", 32: "f", 16: "e"}[bits]
    try: return struct.unpack(f, struct.pack(f, x))[0]
    except OverflowError: return math.inf if x > 0 else -math.inf
def condition_number_flag(cond, bits=64): return cond * (EPS64 if bits == 64 else EPS32) > 1e-2   # lose >2 digits
# ---- architecture
def pcie_gb_s(gen, lanes=16):
    p = data("hardware")["pcie"][f"gen{gen}"]; return p["gb_s_per_lane"] * lanes
def ddr5_gb_s(rate, channels=1): return rate * 8 / 1000 * channels
def hbm_gb_s(gen, stacks=1): return data("hardware")["hbm"][gen]["gb_s_per_stack"] * stacks
def transfer_time_s(bytes_, gb_s): return bytes_ / (gb_s * 1e9)
def arithmetic_intensity(flops, bytes_): return flops / bytes_
# ---- statistics / uncertainty
T975 = {11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093, 25: 2.060, 40: 2.021, 50: 2.009, 75: 1.992, 100: 1.984, 1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 15: 2.131, 20: 2.086, 30: 2.042, 60: 2.000, 120: 1.980}
def t975(df):
    if df >= 120: return 1.959964 + (1.980 - 1.959964) * 120.0 / df
    ks = sorted(T975); lo = max(k for k in ks if k <= df); hi = min(k for k in ks if k >= df)
    if lo == hi: return T975[lo]
    return T975[lo] + (T975[hi] - T975[lo]) * (1 / lo - 1 / df) / (1 / lo - 1 / hi)    # interpolate in 1/df
def mean_ci(xs):
    n = len(xs); m = st.fmean(xs)
    if n < 2: return m, math.inf
    s = st.stdev(xs); return m, t975(n - 1) * s / math.sqrt(n)
def wilson(k, n, z=1.959964):
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); r = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)); return (c - r) / d, (c + r) / d
def rule_of_three(n): return 3.0 / n          # 95% upper bound on a rate after 0 events in n trials
def gum_propagate(partials, uncs): return math.sqrt(sum((p * u) ** 2 for p, u in zip(partials, uncs)))
def bootstrap_ci(xs, f=st.fmean, B=2000, seed=0):
    r = random.Random(seed); n = len(xs); vs = sorted(f([xs[r.randrange(n)] for _ in range(n)]) for _ in range(B)); return vs[int(.025 * B)], vs[int(.975 * B) - 1]
def worst_mid_best(xs): xs = sorted(xs); return xs[0], st.median(xs), xs[-1]
# ---- optimisation / search
PHI_INV = (math.sqrt(5) - 1) / 2
def golden_section(f, a, b, tol=1e-9, maxit=300):
    c = b - PHI_INV * (b - a); d = a + PHI_INV * (b - a); fc, fd = f(c), f(d); n = 0
    while abs(b - a) > tol and n < maxit:
        if fc < fd: b, d, fd = d, c, fc; c = b - PHI_INV * (b - a); fc = f(c)
        else: a, c, fc = c, d, fd; d = a + PHI_INV * (b - a); fd = f(d)
        n += 1
    return (a + b) / 2
def bisect_root(f, a, b, tol=1e-12, maxit=200):
    fa, fb = f(a), f(b)
    if fa * fb > 0: raise ValueError("no sign change")
    for _ in range(maxit):
        m = (a + b) / 2; fm = f(m)
        if fa * fm <= 0: b, fb = m, fm
        else: a, fa = m, fm
        if b - a < tol: break
    return (a + b) / 2
OPTIMIZERS = {  # when to use what (textbook rules; G1)
 "golden-section": "1-D unimodal, derivative-free, linear convergence, ratio 0.618 per step",
 "bisection": "1-D root with sign change, guaranteed, 1 bit per step", "newton": "smooth, good start, quadratic convergence, can diverge",
 "nelder-mead": "low-dim (<~10), noisy-free, derivative-free, can stall", "gradient-descent": "smooth high-dim, needs gradient, step-size sensitive",
 "coordinate-descent": "separable-ish discrete/knob spaces (Syldrun lane A style), deterministic", "random-search": "baseline; strong in high-dim with few important knobs",
 "simulated-annealing": "rugged discrete, needs schedule; seed for reproducibility", "genetic": "rugged, population; costly", "bayesian-opt": "expensive black-box <~20 dims",
 "successive-halving": "many cheap candidates + budget; early stop", "exhaustive": "tiny discrete spaces; exact"}
# ---- security knowledge (public taxonomies)
def tactic(tid): return data("security")["attack_tactics"][tid]
def technique_known(tid): return tid.split(".")[0] in data("security")["attack_techniques"]
def technique_name(tid): return data("security")["attack_techniques"][tid.split(".")[0]]
def cwe(i): return data("security")["cwe"][str(i).replace("CWE-", "")]["name"]
def capec(i): return data("security")["capec"][str(i).replace("CAPEC-", "")]["name"]
def owasp(i): return data("security")["owasp_top10_2021"][i]
def owasp_llm(i): return data("security")["owasp_llm_top10_2025"][i]
def revoked_replacement(tid): return data("security")["attack_revoked"].get(tid)
def validate_mapping(ids):
    """returns the ids that are NOT real current ATT&CK / CWE ids (catches typos and retired ids in test mappings)"""
    bad = []
    for i in ids:
        if i.startswith("T"): 
            if not technique_known(i) or i in data("security")["attack_revoked"]: bad.append(i)
        elif i.startswith("CWE-"):
            try: cwe(i)
            except KeyError: bad.append(i)
    return bad
# ---- licences
def licence_ok(spdx_id): 
    L = data("licenses")["licenses"]; return spdx_id in L and L[spdx_id]["permissive"] and not L[spdx_id]["deprecated"]
def compatible_with_permissive_pack(ids): return all(licence_ok(i) for i in ids)
# ---- economics / manufacturing basics
def wright_cost(c1, n, learning=0.85): return c1 * n ** math.log2(learning)
def poisson_yield(D0, A): return math.exp(-D0 * A)
def murphy_yield(D0, A): x = D0 * A; return ((1 - math.exp(-x)) / x) ** 2 if x > 0 else 1.0
def dies_per_wafer(d_mm, A_mm2): return math.pi * (d_mm / 2) ** 2 / A_mm2 - math.pi * d_mm / math.sqrt(2 * A_mm2)
def cost_per_good_die(wafer_cost, d_mm, A_mm2, D0_per_mm2): return wafer_cost / (dies_per_wafer(d_mm, A_mm2) * murphy_yield(D0_per_mm2, A_mm2))
def unit_cost(fixed, var, volume): return fixed / volume + var
def breakeven_volume(fixed, price, var): return fixed / (price - var)
def markup_to_margin(m): return m / (1 + m)

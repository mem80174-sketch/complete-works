"""Shared comparison helpers: exact equal-pump-power points for any cold plate model."""
import math
from coolant import FLUIDS, spreading_R, channel
from layered import layered

INP = {
 'job_W': 1000.0, 'footprint_m': 0.063, 'source_m': 0.063, 'base_t_m': 0.002, 'tim_m2KW': 5e-6,
 'loop_dp_Pa_at_1p5lpm': 10000.0, 'pump_eff': 0.30, 'KcKe': 1.0, 'electricity_usd_per_kWh': 0.08,
 'baseline_plate_usd': 300.0, 'copper_usd_per_kg': 10.0,
}
S = INP['footprint_m']; A = S*S
lpm = lambda x: x/60000.0
QREF = lpm(1.5)

def loop_dp(Q, f, ref=None):
    ref = INP['loop_dp_Pa_at_1p5lpm'] if ref is None else ref
    w = FLUIDS['PG25_35C']; x = Q/QREF
    return ref*(0.5*x*(f['mu']/w['mu']) + 0.5*x*x*(f['rho']/w['rho']))

def total_R(Rfl, kf=390.0, tim=None, src=None, base_t=None):
    tim = INP['tim_m2KW'] if tim is None else tim
    src = INP['source_m'] if src is None else src
    base_t = INP['base_t_m'] if base_t is None else base_t
    As = src*src
    a = math.sqrt(As/math.pi); b = math.sqrt(A/math.pi)
    Rs, _ = spreading_R(a, b, base_t, kf, 1/(Rfl*A))  # Lee's psi already includes the 1D base term
    return Rfl + tim/As + Rs

def syspt(f, r, Q, kf=390.0, extra_dp=0.0, loopref=None):
    dp = r['dp'] + extra_dp + loop_dp(Q, f, loopref)
    return dict(R=total_R(r['R_fluid'], kf), R_fluid=r['R_fluid'], dp_block=r['dp']+extra_dp, dp_total=dp,
                P_el=dp*Q/INP['pump_eff'], Q_lpm=Q*60000, Re=r['Re'])

def at_power(f, fn, P, kf=390.0, loopref=None, dpmax=60000.0, dpfn=None):
    """Flow at which this plate plus loop draws exactly P electric watts. fn(Q)->result dict; dpfn(Q)->block dp."""
    dpfn = dpfn or (lambda Q: fn(Q)['dp'])
    pw = lambda Q: (dpfn(Q)+loop_dp(Q, f, loopref))*Q/INP['pump_eff']
    lo, hi = lpm(0.01), lpm(20)
    for _ in range(40):
        Q = math.sqrt(lo*hi)
        if pw(Q) < P: lo = Q
        else: hi = Q
    Q = math.sqrt(lo*hi)
    r = fn(Q)
    if r['dp'] > dpmax: return None
    return syspt(f, r, Q, kf, loopref=loopref)

def best_at_power(f, maker, geos, P, **kw):
    best = None
    for geo in geos:
        dpfn = (lambda Q, geo=geo: maker.dp(geo, Q)) if hasattr(maker, 'dp') else None
        p = at_power(f, lambda Q, geo=geo: maker(geo, Q), P, dpfn=dpfn, **kw)
        if p and (best is None or p['R'] < best['R']):
            best = dict(p); best['geo'] = geo
    return best

class Plate:
    def __init__(self, fn, dp): self.fn, self.dp = fn, dp
    def __call__(self, geo, Q): return self.fn(geo, Q)

def single_dp(f, geo, Q, split=False, fmul=1.0, KcKe=1.0):
    g, t, H = geo; N = max(1, int(S/(g+t)))
    L = S/2 if split else S; Qs = Q/2 if split else Q
    return channel(f, g, H, L, Qs/(N*g*H), KcKe, 1.0, fmul)[1]

def single(f, split=False, kf=390.0, hmul=1.0, fmul=1.0, KcKe=1.0):
    return Plate(lambda geo, Q: layered(f, [(geo[0], geo[1], geo[2], 0.0)], S/2 if split else S, S, Q, kf=kf,
                                  n_par=2 if split else 1, KcKe=KcKe, hmul=hmul, fmul=fmul),
                 lambda geo, Q: single_dp(f, geo, Q, split, fmul, KcKe))

def rnd(p):
    if p is None: return None
    out = {}
    for k, v in p.items():
        if k == 'geo': out['geo_mm'] = [round(x*1e3, 3) if x < 0.5 else x for x in v]
        elif isinstance(v, float): out[k] = round(v, 6)
        else: out[k] = v
    return out

def breakeven(eval_fn, target, lo=0.5, hi=10.0, n=12):
    """Smallest multiplier at which eval_fn(m) <= target."""
    v = eval_fn(hi)
    if v is None or v > target: return None
    v0 = eval_fn(lo)
    if v0 is not None and v0 <= target: return lo
    for _ in range(n):
        m = math.sqrt(lo*hi); v = eval_fn(m)
        if v is not None and v <= target: hi = m
        else: lo = m
    return round(hi, 3)

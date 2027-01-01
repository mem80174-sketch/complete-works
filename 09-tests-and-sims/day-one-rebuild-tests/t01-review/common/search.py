"""Equal-freedom geometry search. Every design gets the same manufacturing envelope, layouts and search budget."""
import math, random, numpy as np
from plate import *

ENVELOPE = dict(min_feature=0.1*MM, max_aspect=60.0)
LAYOUTS = {'chip': (1, 2), 'tray': (1, 2, 4, 6), 'rack': (1, 2, 4, 8, 12), 'campus': (1, 2, 4, 8, 16, 24)}

def logu(r, a, b): return math.exp(r.uniform(math.log(a), math.log(b)))

def dims(kind, p):
    """(gap, thickness, height) used for the manufacturing check."""
    if kind in ('plain', 'wavy', 'offset_mb', 'offset_v'): return p['g'], p['t'], p['H']
    if kind == 'offset': t = 0.017*p['H']; return p['x']*p['H']-t, t, p['H']
    if kind == 'louver': return p['Fp']-p['t'], p['t'], p['H']
    if kind == 'pin':
        major = math.pi*p['D']/ellipse_perim_ratio(p.get('e', 1.0)); minor = p.get('e', 1.0)*major
        return p['ST']*p['D']-minor, minor, p['H']
    if kind == 'wavy_water': return 500e-6, 280e-6, 256.6e-6

def buildable(kind, p, Hmax, env=ENVELOPE):
    g, t, H = dims(kind, p)
    mf = env['min_feature']
    if g < env.get('min_gap', mf)-1e-12 or t < mf-1e-12 or H > Hmax+1e-12: return False
    if kind != 'pin' and H/t > env['max_aspect']+1e-9: return False
    if kind == 'pin' and (H/t > 30 or H < 2*p['D']): return False
    return True

def sample(kind, r, Hmax, env=ENVELOPE):
    mf = env['min_feature']
    Hmin = max(0.5*MM, Hmax/40)
    for _ in range(200):
        H = logu(r, Hmin, Hmax)
        if kind == 'plain':
            t = max(mf, H/env['max_aspect']); t = logu(r, t, max(t*1.01, min(H, t*6)))
            mg = env.get('min_gap', mf); g = logu(r, mg, max(mg*1.5, H))
            p = dict(g=g, t=t, H=H)
        elif kind == 'wavy':
            g = H*r.uniform(0.11, 0.28); t0 = max(mf, H/env['max_aspect']); t = logu(r, t0, t0*3)
            p = dict(g=g, t=t, H=H, gam=r.uniform(0.13, 0.27), zeta=r.uniform(0.13, 0.37))
        elif kind == 'wavy_water':
            p = dict(alpha=r.uniform(0.125, 0.25))
        elif kind == 'offset':
            lo = mf/0.017
            if lo > Hmax: return None
            H = logu(r, lo, Hmax)
            p = dict(H=H, x=logu(r, 0.166, 1.966), l=logu(r, 0.3, 18.75), tmin=mf)
        elif kind == 'offset_mb':
            g = H*r.uniform(0.134, 0.997); t = g*r.uniform(0.041, 0.121); l = t/r.uniform(0.012, 0.048)
            p = dict(g=g, t=t, H=H, l=l)
        elif kind == 'offset_v':
            H = logu(r, 0.2*MM, min(Hmax, 5*MM)); l = H/logu(r, 0.12, 1.0)
            p = dict(H=H, l=l, g=l*r.uniform(0.12, 0.48), t=l*r.uniform(0.01, 0.06))
        elif kind == 'louver':
            H = r.uniform(3.2*MM, min(20*MM, Hmax)) if Hmax > 3.2*MM else 3.2*MM
            Fp = logu(r, 0.51*MM, 5.08*MM); Lp = logu(r, 0.5*MM, 3*MM); t = r.uniform(max(mf, 0.0254*MM), 0.16*MM)
            p = dict(H=H, Fp=Fp, Lp=Lp, t=t, th=r.uniform(8.4, 35.9))
            if not (0.45 <= Fp/Lp <= 4.44 and 2.6 <= H/Lp <= 16 and 0.025 <= t/Lp <= 0.155): continue
        elif kind in ('pin', 'epin'):
            e = 1.0 if kind == 'pin' else r.uniform(0.25, 0.8)
            D = logu(r, max(mf*1.2, H/25), max(mf*1.3, H/2))
            ST = r.uniform(1.25, 3); SL = r.uniform(1.25, 3)
            p = dict(D=D, ST=ST, SL=SL, H=H, e=e)
            if buildable('pin', p, Hmax, env): return p
            continue
        if buildable(kind, p, Hmax, env): return p
    return None

def perturb(kind, p, r, Hmax, s=0.25, env=ENVELOPE):
    q = dict(p)
    for k, v in p.items():
        if k in ('tmin', 'inline') or (k == 'e' and v == 1.0): continue
        if r.random() < 0.6: q[k] = v*math.exp(r.gauss(0, s))
    if kind == 'wavy':
        q['gam'] = min(max(q['gam'], 0.13), 0.27); q['zeta'] = min(max(q['zeta'], 0.13), 0.37)
        q['g'] = min(max(q['g'], 0.11*q['H']), 0.28*q['H'])
    if kind == 'offset':
        q['x'] = min(max(q['x'], 0.166), 1.966); q['l'] = min(max(q['l'], 0.3), 18.75)
    if kind == 'offset_mb':
        q['g'] = min(max(q['g'], 0.134*q['H']), 0.997*q['H']); q['t'] = min(max(q['t'], 0.041*q['g']), 0.121*q['g'])
        q['l'] = min(max(q['l'], q['t']/0.048), q['t']/0.012)
    if kind == 'offset_v':
        q['l'] = min(max(q['l'], q['H']), q['H']/0.12); q['g'] = min(max(q['g'], 0.12*q['l']), 0.48*q['l']); q['t'] = min(max(q['t'], 0.01*q['l']), 0.06*q['l'])
    if kind == 'louver':
        q['th'] = min(max(q['th'], 8.4), 35.9); q['t'] = min(max(q['t'], env['min_feature']), 0.16*MM)
    if kind == 'pin':
        q['ST'] = min(max(q['ST'], 1.25), 3); q['SL'] = min(max(q['SL'], 1.25), 3)
        if p['e'] < 1: q['e'] = min(max(q['e'], 0.25), 0.8)
    if kind == 'wavy_water': q['alpha'] = min(max(q['alpha'], 0.125), 0.25)
    return q if buildable(kind, q, Hmax, env) else None

def evaluate(sc, f, des, P=None, **opt):
    try:
        r = at_power(sc, f, des, P, **opt)
    except (ValueError, ZeroDivisionError, OverflowError, np.linalg.LinAlgError):
        return None
    if r is None or not math.isfinite(r['R']) or r['R'] <= 0: return None
    return r

def search(sc, f, kind, layouts, n0=500, n1=500, seed=1, env=ENVELOPE, P=None, Hmax=None, accept=None, **opt):
    r = random.Random(seed); Hmax = Hmax or sc['Hmax']
    k = 'pin' if kind == 'epin' else kind
    best = None; tried = 0; valid = 0
    def test(p, n):
        nonlocal best, tried, valid
        des = dict(kind=k, p=p, n_par=n); tried += 1
        res = evaluate(sc, f, des, P, **opt)
        if res is None or (accept and not accept(res)): return
        valid += 1
        if best is None or res['R'] < best['R']: best = dict(res, des=des)
    for _ in range(n0):
        p = sample(kind, r, Hmax, env)
        if p is None: break
        test(p, r.choice(layouts))
    if best is None: return None
    for i in range(n1):
        s = 0.3 if i < n1/2 else 0.1
        p = perturb(k, best['des']['p'], r, Hmax, s, env)
        if p is None: continue
        n = best['des']['n_par'] if r.random() < 0.8 else r.choice(layouts)
        test(p, n)
    best['tried'] = tried; best['valid'] = valid
    return best

def refine(sc, f, des, mut, n=400, seed=2, P=None, accept=None, **opt):
    r = random.Random(seed)
    res = evaluate(sc, f, des, P, **opt)
    best = dict(res, des=des) if res and (not accept or accept(res)) else None
    cur = des
    for i in range(n):
        d = mut(cur, r, 0.3 if i < n/2 else 0.1)
        if d is None: continue
        res = evaluate(sc, f, d, P, **opt)
        if res is None or (accept and not accept(res)): continue
        if best is None or res['R'] < best['R']: best = dict(res, des=d); cur = d
    return best

def show(b):
    if b is None: return None
    def cv(o):
        if isinstance(o, dict): return {k: cv(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)): return [cv(v) for v in o]
        if isinstance(o, float): return float(f'{o:.5g}')
        return o
    return cv(b)

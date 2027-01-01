"""Cold-plate evaluation at equal electric pump power, with the same loop, headers and limits for every design."""
import math, numpy as np
from core import *

MM = 1e-3
LPM = 1/60000

# Job scales from the filing. Heat loads and loop sizes are assumptions, scaled with load.
SCALES = {
 'chip':   dict(L=0.063, W=0.063, heat=1000.0, base=0.002, P=2.0, qref=1.5*LPM, Hmax=0.010),
 'tray':   dict(L=0.235, W=0.190, heat=5000.0, base=0.003, P=10.0, qref=7.5*LPM, Hmax=0.025),
 'rack':   dict(L=0.450, W=0.450, heat=20000.0, base=0.004, P=40.0, qref=30*LPM, Hmax=0.050),
 'campus': dict(L=1.000, W=1.000, heat=80000.0, base=0.005, P=160.0, qref=120*LPM, Hmax=0.100),
}
INP = dict(tim=5e-6, loop_dp=10000.0, pump_eff=0.30, KcKe=1.0, dpmax=60000.0, kf=390.0,
           header_v=1.0, header_K=1.5, electricity=0.08, copper=10.0)

def loop_dp(sc, f, Q, ref=None):
    ref = INP['loop_dp'] if ref is None else ref
    w = FLUIDS['PG25_35C']; x = Q/sc['qref']
    return ref*(0.5*x*(f['mu']/w['mu']) + 0.5*x*x*(f['rho']/w['rho']))

def header_dp(sc, f, Q, n_par=1, hw=None, hd=None, fmul=1.0):
    """Inlet and outlet headers across the plate width. Default: sized for 1 m/s at the reference flow."""
    if hw is None:
        area = sc['qref']/n_par/INP['header_v']
        hw = hd = math.sqrt(area)
    u = Q/n_par/(hw*hd); Dh = 2*hw*hd/(hw+hd); Re = f['rho']*u*Dh/f['mu']
    fr = duct_friction(Re, rect(hw/hd)[0])*fmul
    q = 0.5*f['rho']*u*u
    # average flow in a header is about half the inlet flow; two headers
    return 2*(fr*(sc['W']/2)/Dh/3*q + INP['header_K']*q), Re, u

def manifold_dp(sc, f, Q, n_par):
    """Distribution loss of a manifolded plate with more than two parallel passes (assumption: one velocity head per doubling)."""
    if n_par <= 2: return 0.0
    u = INP['header_v']*Q/sc['qref']
    return math.log2(n_par/2)*0.5*f['rho']*u*u

SHAPED = {'hm': 1.0, 'fm': 1.0}
def make(kind, p, f, L, W, Q, kf=None, hm=1.0, fm=1.0, entry=True):
    if kind != 'plain': hm *= SHAPED['hm']; fm *= SHAPED['fm']
    kf = INP['kf'] if kf is None else kf
    if kind == 'plain': d = plain(f, p['g'], p['t'], p['H'], L, W, Q, kf, entry=entry)
    elif kind == 'wavy': d = wavy_shi(f, p['g'], p['t'], p['H'], L, W, Q, p['gam'], p['zeta'], kf)
    elif kind == 'wavy_water': d = wavy_tang(f, L, W, Q, p['alpha'], kf)
    elif kind == 'offset': d = offset_grespan(f, p['x'], p['l'], p['H'], L, W, Q, kf, p.get('tmin', 0))
    elif kind == 'offset_mb': d = offset_mb(f, p['g'], p['t'], p['H'], p['l'], L, W, Q, kf)
    elif kind == 'offset_v': d = offset_vang(f, p['g'], p['t'], p['H'], p['l'], L, W, Q, kf)
    elif kind == 'louver': d = louver_pj(f, p['Fp'], p['H'], p['t'], p['Lp'], p['th'], L, W, Q, kf)
    elif kind == 'pin': d = pins(f, p['D'], p['ST'], p['SL'], p['H'], L, W, Q, p.get('e', 1.0), kf, p.get('inline', False))
    else: raise ValueError(kind)
    d['h'] *= hm; d['dp'] *= fm
    d['kind'] = kind
    return d

def entry_exit(f, d):
    if d['kind'] == 'louver': return 0.0   # Park-Jacobi friction already includes entry and exit
    return INP['KcKe']*0.5*f['rho']*d['u']**2

def hydraulics(sc, f, des, Q, opt):
    """des = dict(kind, p, n_par, mode, zones, layers). Returns (dp_block, payload, valid)."""
    n = des.get('n_par', 1); L = sc['L']/n; W = sc['W']; Qs = Q/n
    kf = opt.get('kf', INP['kf']); hm = opt.get('hm', 1.0); fm = opt.get('fm', 1.0)
    mode = des.get('mode', 'single')
    if mode == 'single':
        d = make(des['kind'], des['p'], f, L, W, Qs, kf, hm, fm)
        dp = d['dp']+entry_exit(f, d); pay = (d, L); ok = d['valid']
    elif mode == 'series':
        zs = []; dp = 0.0; ok = True
        for i, (k, p, fr) in enumerate(des['zones']):
            d = make(k, p, f, L*fr, W, Qs, kf, hm, fm, entry=(i == 0)); zs.append((d, L*fr)); dp += d['dp']; ok &= d['valid']
            if i > 0: dp += 0.5*0.5*f['rho']*d['u']**2   # junction loss between zones
        dp += entry_exit(f, zs[0][0]); pay = (zs, L)
    elif mode == 'side':
        # two zones side by side sharing one pressure drop
        (k1, p1, w1), (k2, p2, w2) = des['zones']
        def both(s):
            a = make(k1, p1, f, L, W*w1, Qs*s, kf, hm, fm); b = make(k2, p2, f, L, W*w2, Qs*(1-s), kf, hm, fm)
            return a, b
        lo, hi = 0.01, 0.99
        for _ in range(22):
            s = 0.5*(lo+hi); a, b = both(s)
            if a['dp']+entry_exit(f, a) > b['dp']+entry_exit(f, b): hi = s
            else: lo = s
        s = 0.5*(lo+hi); a, b = both(s)
        dp = a['dp']+entry_exit(f, a); pay = ((a, s, w1), (b, 1-s, w2), L); ok = a['valid'] and b['valid']
    elif mode in ('parallel', 'counter'):
        lays = des['layers']; sep = des.get('sep', 0.5*MM)
        if mode == 'counter':
            ds = [make(k, p, f, L, W, Qs, kf, hm, fm) for k, p in lays]
            dp = sum(d['dp']+entry_exit(f, d) for d in ds) + (len(ds)-1)*0.75*f['rho']*max(d['u'] for d in ds)**2
            pay = ([(d, 1.0) for d in ds], L, sep)
        else:
            m = len(lays)
            if all(l == lays[0] for l in lays):
                d = make(*lays[0], f, L, W, Qs/m, kf, hm, fm); ds = [d]*m; sh = [1/m]*m
            else:
                lo, hi = 0.01, 0.99
                for _ in range(22):
                    s = 0.5*(lo+hi)
                    a = make(*lays[0], f, L, W, Qs*s, kf, hm, fm); b = make(*lays[1], f, L, W, Qs*(1-s), kf, hm, fm)
                    if a['dp']+entry_exit(f, a) > b['dp']+entry_exit(f, b): hi = s
                    else: lo = s
                s = 0.5*(lo+hi)
                ds = [make(*lays[0], f, L, W, Qs*s, kf, hm, fm), make(*lays[1], f, L, W, Qs*(1-s), kf, hm, fm)]; sh = [s, 1-s]
            dp = ds[0]['dp']+entry_exit(f, ds[0]); pay = (list(zip(ds, sh)), L, sep)
        ok = all(d['valid'] for d in ds)
    hdp, _, _ = header_dp(sc, f, Q, n, opt.get('hw'), opt.get('hd'), opt.get('hfm', 1.0))
    return dp + hdp + manifold_dp(sc, f, Q, n) + opt.get('extra_dp', 0.0), pay, ok

def thermal(sc, f, des, Q, pay, opt):
    n = des.get('n_par', 1); C = f['rho']*f['cp']*Q/n
    mode = des.get('mode', 'single'); kf = opt.get('kf', INP['kf'])
    if mode == 'single':
        d, L = pay; T, out = solve([(d, (0, 0), C)], L, mix=opt.get('mix', 0)); Re = d['Re']
    elif mode == 'series':
        zs, L = pay; T, out = solve_series([z[0] for z in zs], [z[1] for z in zs], C); Re = zs[-1][0]['Re']
    elif mode == 'side':
        (a, sa, wa), (b, sb, wb), L = pay
        Ta, oa = solve([(a, (0, 0), C*sa)], L, wa); Tb, ob = solve([(b, (0, 0), C*sb)], L, wb)
        T, out, Re = max(Ta, Tb), oa+ob, a['Re']
    else:
        ls, L, sep = pay
        lay = [(d, (kf*sc['W'], sep) if i < len(ls)-1 else (0, 0), C*s) for i, (d, s) in enumerate(ls)]
        T, out = solve(lay, L, counter=(mode == 'counter'), top_first=des.get('top_first', False)); Re = ls[0][0]['Re']
    return T/n, out, Re

def fixed_R(sc, opt):
    A = sc['L']*sc['W']
    return opt.get('tim', INP['tim'])/A + opt.get('base', sc['base'])/(opt.get('kf', INP['kf'])*A)

def at_power(sc, f, des, P=None, **opt):
    P = sc['P'] if P is None else P
    eff = opt.get('eff', INP['pump_eff']); ref = opt.get('loop')
    def pw(Q):
        dp, pay, ok = hydraulics(sc, f, des, Q, opt)
        return (dp+loop_dp(sc, f, Q, ref))*Q/eff, dp, pay, ok
    lo, hi = math.log(sc['qref']/200), math.log(sc['qref']*20)
    flo = math.log(pw(math.exp(lo))[0]/P); fhi = math.log(pw(math.exp(hi))[0]/P)
    if flo > 0 or fhi < 0: return None
    x = lo - flo*(hi-lo)/(fhi-flo)
    for _ in range(30):
        v = pw(math.exp(x)); fx = math.log(v[0]/P)
        if abs(fx) < 1e-5: break
        if fx < 0: lo, flo = x, fx
        else: hi, fhi = x, fx
        xn = lo - flo*(hi-lo)/(fhi-flo)
        x = xn if lo < xn < hi else 0.5*(lo+hi)
    Q = math.exp(x); _, dp, pay, ok = v
    if not ok and not opt.get('ignore_range'): return None
    if dp > opt.get('dpmax', INP['dpmax']): return None
    Rfl, out, Re = thermal(sc, f, des, Q, pay, opt)
    return dict(R=Rfl+fixed_R(sc, opt), Rfl=Rfl, dp=dp, Q=Q, Re=Re, bal=out)

def at_flow(sc, f, des, Q, **opt):
    dp, pay, ok = hydraulics(sc, f, des, Q, opt)
    Rfl, out, Re = thermal(sc, f, des, Q, pay, opt)
    tot = dp+loop_dp(sc, f, Q, opt.get('loop'))
    return dict(R=Rfl+fixed_R(sc, opt), Rfl=Rfl, dp=dp, Q=Q, Re=Re, bal=out, ok=ok, P=tot*Q/opt.get('eff', INP['pump_eff']))

def power_for_R(sc, f, des, Rtarget, **opt):
    """Electric pump power this design needs to reach Rtarget."""
    lo, hi = sc['P']/50, sc['P']/50
    while True:
        r = at_power(sc, f, des, hi, **opt)
        if r is not None and r['R'] <= Rtarget: break
        if hi > sc['P']*50: return None
        lo = hi; hi *= 1.5
    for _ in range(25):
        m = math.sqrt(lo*hi); r = at_power(sc, f, des, m, **opt)
        if r is not None and r['R'] <= Rtarget: hi = m
        else: lo = m
    return hi

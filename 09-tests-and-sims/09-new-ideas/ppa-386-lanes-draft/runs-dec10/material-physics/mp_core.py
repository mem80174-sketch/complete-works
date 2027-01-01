"""JX-PPA-040 (#386 lanes) material-physics six-tier run, Dec 10, 2026 (PT).
New model: makes the shaper-bar material matter in every tier through wear life, drag and drive energy, bending stiffness,
heat and thermal mismatch, mass, material cost, joining and supply. Reuses the original T2 performance function and part counts
(runs_dec10.py) unchanged. Does not import or modify any original file. Writes only inside runs-dec10/material-physics/.
Labels: PUBLIC = published figure with source; DERIVED = arithmetic on published figures; ASSUMED = not sourced (stated plainly).
Scores are ranking indexes, not dollars or days. Never put these numbers in claims."""
import json, math, copy
import numpy as np
from pathlib import Path
HERE = Path(__file__).resolve().parent
ORIG = HERE.parent / 'RUNS-DEC10-RESULTS.json'
LB = 0.45359237  # kg per lb (exact)
C3 = ('worst', 'mid', 'best')
TIERS = ['1 cheapest-best', '2 cheapest-fastest', '3 cheapest-fastest-best', '4 cheapest-best, US supply', '5 cheapest-fastest, US supply', '6 cheapest-fastest-best, US supply']

# ------------------------------------------------------------------ original model pieces (copied unchanged)
TAU = dict(worst=0.5, mid=0.2, best=0.05)
def comp(n, tau): return n*(1-math.exp(-(1.0/n)/tau)) if n > 0 else 0.0
def err(levels):
    xs = np.linspace(1, 3, 20001); L = np.array(levels)
    return float(np.abs(xs[:, None]-L[None, :]).min(axis=1).mean())
_ERR = {lv: err([1+2*i/(lv-1) for i in range(lv)]) for lv in (2, 4, 8, 16)}
def perf_orig(k, notch, sense, tau):
    lv = 2 if notch == 'fixed teeth' else int(notch.split()[1])
    save = 0.0 if sense == 'none' else 0.4
    return comp(2*k, tau)*(1-_ERR[lv]/2)/(1-save*0.5)
def counts_orig(k, notch, sense):
    made = k + (k if notch != 'fixed teeth' else 0)
    bought = 2 + (k if notch != 'fixed teeth' else 0) + (2*k if sense != 'none' else 0)
    return made, bought
NIR_SENSE = {'none': 0, 'Si photodiodes on tips': 50, 'LEDs on tips': 100}   # USGS MCS 2026, 2025e (as in the original run)

# ------------------------------------------------------------------ published material figures
MAT = {
 'CS': dict(name='carbon steel (AISI 1018 cold drawn)', rho=7870.0, E=200e9, k=51.9, alpha=11.5e-6, sigma=370e6, nir=13,
            wall_deg=23.0, wear_rel=160.0, price=36.35/(6.9*LB)),
 'SS': dict(name='stainless steel 304', rho=8000.0, E=193e9, k=16.2, alpha=17.3e-6, sigma=205e6, nir=79,
            wall_deg=20.5, wear_rel=360.0, price=83.27/(6.9*LB)),
 'AL': dict(name='aluminum 6061-T6', rho=2700.0, E=68.9e9, k=167.0, alpha=23.6e-6, sigma=276e6, nir=60,
            wall_deg=23.0, wear_rel=160.0*126/95, price=35.75/(2.36*LB)),
 'PE': dict(name='UHMW-PE', rho=930.0, E=0.600e9, k=0.409, alpha=198e-6, sigma=24.1e6, nir=0,
            wall_deg=26.5, wear_rel=100.0, price=358.41/((1.0*24*48*16.387064/1000.0)*0.930)),
}
PE_TMAX = 82.2            # C, long-term service, TIVAR 1000 sheet
PE_STRENGTH_RT, PE_STRENGTH_65 = 40.0, 2.76   # MPa tensile at room temp and at 65 C (TIVAR 1000 sheet)
PV_LIMIT = 0.105e6        # Pa m/s, TIVAR 1000 limiting PV with 4:1 safety factor
AL_UTS = {24.0: 310.0, 100.0: 290.0}   # MPa, MatWeb 6061-T6
G_SAND = 90*16.01846337*9.80665        # N/m3: 90 lb/ft3 (Engineering Toolbox, sand dry 80-100) -> kg/m3 -> N/m3
PHI = 30.0                # deg internal friction of dry sand (ASSUMED within the 30-35 deg repose used in the Dec 10 runs)
KS_PE = 10e-9/(130.0*(6000*math.pi*0.2286))   # m3/(N m): ~10 mm3 (read off Budinski chart) in G65 procedure A (ASSUMED procedure)
EPOXY_PER_ML = 42.09/50.0
BOLT_EACH = 8.77/100.0
ELEC = 0.0952            # $/kWh, EIA EPM Table 5.6.A, U.S. industrial, Sept 2026 (9.52 cents)

BASE = dict(
  L=0.30, clearance=0.02, defl_allow=0.5e-3, t_min=3e-3, SF=2.0, T_ref=20.0,
  eta=0.5, f_heat=0.01, wear_allow=1e-3, w_edge=0.010, bond_line=0.2e-3, U=20.0,
  bolt_min_face=10e-3, locked_min_face=2e-3, bonded_min_face=0.5e-3, edge_frac_D=0.5, zone_frac_C=0.5,
  T_rep_piece=2.0, T_rep_bar=8.0, ks_scale=1.0, extra_custom_w=1.0, wear_scale='redco', physics=True, price_scale=1.0, join_cost_on=True, wall_same=False,
)
CASES = {
 'worst': dict(tau=0.5,  wm=3, d=0.05, v=1.0, hours=6000.0, T_op=70.0),
 'mid':   dict(tau=0.2,  wm=2, d=0.03, v=0.5, hours=4000.0, T_op=50.0),
 'best':  dict(tau=0.05, wm=1, d=0.02, v=0.2, hours=2000.0, T_op=30.0),
}
def coulomb_kp(phi_deg, delta_deg):
    p, d = math.radians(phi_deg), math.radians(delta_deg)
    return math.cos(p)**2/(math.cos(d)*(1-math.sqrt(math.sin(p+d)*math.sin(p)/math.cos(d)))**2)
def wear_rel(m, P):
    r = MAT[m]['wear_rel']
    if P['wear_scale'] == 'tivar' and m != 'PE':   # TIVAR sheet: 1018 steel = 100, UHMW-PE = 10  -> carbon steel 1000 on the UHMW = 100 scale
        r = r*(1000.0/160.0)
    return r
def strength(m, T, P):
    s = MAT[m]['sigma']
    if m == 'PE':
        if T <= 23.0: f = 1.0
        elif T >= 65.0: f = PE_STRENGTH_65/PE_STRENGTH_RT
        else: f = 1.0 + (T-23.0)/(65.0-23.0)*(PE_STRENGTH_65/PE_STRENGTH_RT-1.0)
        return s*f/P['SF']
    if m == 'AL':
        T0, T1 = 24.0, 100.0
        f = 1.0 if T <= T0 else (AL_UTS[T1]/AL_UTS[T0]-1.0)*(T-T0)/(T1-T0)+1.0
        return s*f/P['SF']
    return s/P['SF']
def wall(m, P): return 23.0 if P['wall_same'] else MAT[m]['wall_deg']
def q_line(m, d, P): return 0.5*coulomb_kp(PHI, wall(m, P))*G_SAND*d*d       # N/m, Coulomb passive thrust per length
def p_mean(m, d, P): return 0.5*coulomb_kp(PHI, wall(m, P))*G_SAND*d          # Pa, mean pressure on immersed face

def beam(layers, q, L, b, dT):
    """layers: list of (mat, t) from the loaded front face to the rear. Bonded stack. Returns dict or None."""
    ys = []; y = 0.0
    for m, t in layers: ys.append(y+t/2); y += t
    EA = [MAT[m]['E']*b*t for m, t in layers]; NA = sum(e*yc for e, yc in zip(EA, ys))/sum(EA)
    EI = sum(MAT[m]['E']*b*(t**3/12+t*(yc-NA)**2) for (m, t), yc in zip(layers, ys))
    M = q*L*L/8.0; dl = 5*q*L**4/(384*EI)
    # thermal free strain (bonded multilayer): solve eps0, kappa
    A = np.zeros((2, 2)); B = np.zeros(2)
    for (m, t), yc in zip(layers, ys):
        E = MAT[m]['E']*b; a = MAT[m]['alpha']*dT
        A[0] += [E*t, E*t*yc]; A[1] += [E*t*yc, E*t*(yc**2+t**2/12)]
        B += [E*t*a, E*t*yc*a]
    e0, kap = np.linalg.solve(A, B)
    dth = abs(kap)*L*L/8.0
    out = []; y0 = 0.0
    for (m, t), yc in zip(layers, ys):
        s_b = M*MAT[m]['E']*max(abs(y0-NA), abs(y0+t-NA))/EI
        s_t = max(abs(MAT[m]['E']*(e0+kap*yy-MAT[m]['alpha']*dT)) for yy in (y0, y0+t))
        out.append((m, s_b+s_t)); y0 += t
    return dict(defl=dl+dth, d_load=dl, d_th=dth, stress=out, EI=EI)

def size_struct(layer_fn, q, L, b, T, dT, P, t_hi=0.15):
    """Walk the structural (core or body) thickness up in 0.5 mm steps from t_min until deflection and stress limits hold."""
    t = P['t_min']
    while t <= t_hi+1e-12:
        lay = layer_fn(t); r = beam(lay, q, L, b, dT)
        if r['defl'] <= P['defl_allow'] and all(s <= strength(m, T, P) for m, s in r['stress']): return t, r
        t += 0.5e-3
    return None, None

def stepped(ts, tu, qs, qu, L, b, fz, Es, Eu):
    N = 401; x = np.linspace(0, L, N); xs = L*(1-fz)
    q = np.where(x < xs, qs, qu)
    R1 = np.trapezoid(q*(L-x), x)/L
    cum = np.concatenate([[0], np.cumsum(0.5*(q[1:]+q[:-1])*np.diff(x))])
    # shear V = R1 - integral q; M = integral V
    V = R1-cum; M = np.concatenate([[0], np.cumsum(0.5*(V[1:]+V[:-1])*np.diff(x))])
    EI = np.where(x < xs, Es*b*ts**3/12, Eu*b*tu**3/12)
    kap = M/EI
    th = np.concatenate([[0], np.cumsum(0.5*(kap[1:]+kap[:-1])*np.diff(x))]); w = np.concatenate([[0], np.cumsum(0.5*(th[1:]+th[:-1])*np.diff(x))])
    w = w - w[-1]*x/L
    ms = M[x < xs].max(); mu = M[x >= xs].max()
    return float(np.abs(w).max()), float(ms), float(mu)

# ------------------------------------------------------------------ candidates
FACE_T = [0.5e-3, 1e-3, 2e-3, 3e-3, 5e-3, 8e-3, 10e-3, 12e-3, 15e-3, 20e-3, 25e-3]
EDGE_T = [1e-3, 2e-3, 3e-3, 5e-3, 8e-3, 10e-3]
JOINS = ('bolted', 'bonded', 'locked')
def candidates():
    c = [dict(id=m, kind='single', mat=m) for m in ('CS', 'SS', 'AL', 'PE')]
    for j in JOINS:
        for s in ((1, 2) if j == 'bonded' else (1,)):
            for tf in FACE_T:
                c.append(dict(id=f'MIX-A {j} {s}-sided face {tf*1000:g} mm', kind='A', join=j, sides=s, tf=tf))
    for j in JOINS:
        for te in EDGE_T:
            c.append(dict(id=f'MIX-B {j} steel edge {te*1000:g} mm', kind='B', join=j, te=te, frac=1.0))
            c.append(dict(id=f'MIX-D {j} steel teeth {te*1000:g} mm', kind='B', join=j, te=te, frac=BASE['edge_frac_D'], teeth=True))
    for j in JOINS: c.append(dict(id=f'MIX-C {j} steel smooth zone + UHMW-PE notched zone', kind='C', join=j))
    return c

def min_face(j, P): return {'bolted': P['bolt_min_face'], 'locked': P['locked_min_face'], 'bonded': P['bonded_min_face']}[j]

def join_cost_and_custom(j, n_pieces, bond_area, P):
    """returns (dollars per bar, extra custom parts per bar)."""
    if j == 'bolted': return (2*n_pieces*BOLT_EACH, 1)
    if j == 'bonded': return (bond_area*P['bond_line']*1e6*EPOXY_PER_ML, 1)
    return (0.0, 1)

def life(t_layer, r_layer, r_under, a):
    if t_layer >= a: return a/r_layer
    return t_layer/r_layer + (a-t_layer)/r_under

def bar_eval(cd, case, P):
    """Physical evaluation of one bar design in one case. Returns dict (feasible flag, per-bar figures)."""
    L, d, v, hrs, T = P['L'], case['d'], case['v'], case['hours'], case['T_op']
    b = d+P['clearance']; dT = T-P['T_ref']
    res = dict(id=cd['id'], feasible=True, why='', mass=0.0, mat_cost=0.0, join_cost=0.0, extra_custom=0, F=0.0, life_h=1e18, repl_cost=0.0,
               T_rep=P['T_rep_bar'], nir=set(), t_struct=None, defl=None, T_peak=T, parts={})
    if not P['physics']:
        res['nir'] = {MAT['CS']['nir']} if cd['kind'] == 'single' and cd['mat'] == 'CS' else {MAT[cd['mat']]['nir']} if cd['kind'] == 'single' else {13, 0}
        res['nir_pct'] = max(res['nir']); return res
    def wear_rate(m):   # m/h depth
        return KS_PE*P['ks_scale']*wear_rel(m, P)/100.0*p_mean(m, d, P)*v*3600.0
    def pv_ok(m): return m != 'PE' or p_mean(m, d, P)*v <= PV_LIMIT
    def heat_peak(kA, q_face, Lh=None):
        Lh = Lh or L
        return T + (P['f_heat']*q_face*v)*Lh*Lh/(8.0*kA)
    kind = cd['kind']
    if kind == 'single':
        m = cd['mat']; q = q_line(m, d, P)
        # temperature first with a trial bar, iterate on t
        t = P['t_min']; sized = None
        while t <= 0.15+1e-12:
            kA = MAT[m]['k']*b*t; Tp = heat_peak(kA, q)
            if m == 'PE' and Tp > PE_TMAX: t += 0.5e-3; continue
            r = beam([(m, t)], q, L, b, dT)
            if r['defl'] <= P['defl_allow'] and all(s <= strength(mm, Tp, P) for mm, s in r['stress']): sized = (t, r, Tp); break
            t += 0.5e-3
        if sized is None or not pv_ok(m): res['feasible'] = False; res['why'] = 'no thickness meets deflection, stress or temperature, or PV limit'; return res
        t, r, Tp = sized; vol = L*b*t; mass = vol*MAT[m]['rho']
        res.update(mass=mass, mat_cost=mass*MAT[m]['price']*P['price_scale'], F=q*L, t_struct=t, defl=r['defl'], T_peak=Tp, nir={MAT[m]['nir']},
                   life_h=P['wear_allow']/wear_rate(m), repl_cost=mass*MAT[m]['price']*P['price_scale'], T_rep=P['T_rep_bar'], parts={m: mass})
        res['repl_extra_made'] = 1
    elif kind == 'A':
        j, s, tf = cd['join'], cd['sides'], cd['tf']
        if tf < min_face(j, P)-1e-12: res['feasible'] = False; res['why'] = 'face thinner than joint minimum'; return res
        qf = q_line('PE', d, P); structural = (j == 'bonded')
        t = P['t_min']; sized = None
        while t <= 0.15+1e-12:
            lay = ([('PE', tf), ('CS', t)] + ([('PE', tf)] if s == 2 else [])) if structural else [('CS', t)]
            kA = MAT['CS']['k']*b*t + (MAT['PE']['k']*b*tf*s if structural else 0.0); Tp = heat_peak(kA, qf)
            r = beam(lay, qf, L, b, dT)
            ok_T = Tp <= PE_TMAX
            if ok_T and r['defl'] <= P['defl_allow'] and all(sg <= strength(mm, Tp, P) for mm, sg in r['stress']): sized = (t, r, Tp); break
            t += 0.5e-3
        if sized is None or not pv_ok('PE'): res['feasible'] = False; res['why'] = 'no core thickness meets deflection, stress or temperature, or PV limit'; return res
        t, r, Tp = sized
        m_core = L*b*t*MAT['CS']['rho']; m_face = L*b*tf*s*MAT['PE']['rho']
        c_core = m_core*MAT['CS']['price']*P['price_scale']; c_face = m_face*MAT['PE']['price']*P['price_scale']
        jc, jx = join_cost_and_custom(j, s, L*b*s, P)
        r_f, r_c = wear_rate('PE'), wear_rate('CS')
        lf = life(tf, r_f, r_c, P['wear_allow'])
        res.update(mass=m_core+m_face, mat_cost=c_core+c_face, join_cost=jc, extra_custom=1+jx, F=qf*L, t_struct=t, defl=r['defl'], T_peak=Tp,
                   nir={13, 0}, life_h=lf, parts={'CS': m_core, 'PE': m_face})
        if j == 'bonded': res.update(repl_cost=c_core+c_face+jc, T_rep=P['T_rep_bar'], repl_extra_made=2)
        else: res.update(repl_cost=c_face+jc, T_rep=P['T_rep_piece'], repl_extra_made=1)
    elif kind == 'B':      # UHMW-PE body and face, steel edge (B: full length, D: teeth on the notched half)
        j, te, fr = cd['join'], cd['te'], cd['frac']
        qf = q_line('PE', d, P); m = 'PE'
        t = P['t_min']; sized = None
        while t <= 0.15+1e-12:
            kA = MAT['PE']['k']*b*t; Tp = heat_peak(kA, qf)
            if Tp > PE_TMAX: t += 0.5e-3; continue
            r = beam([('PE', t)], qf, L, b, dT)
            if r['defl'] <= P['defl_allow'] and all(sg <= strength(mm, Tp, P) for mm, sg in r['stress']): sized = (t, r, Tp); break
            t += 0.5e-3
        if sized is None or not pv_ok('PE'): res['feasible'] = False; res['why'] = 'no body thickness meets deflection, stress or temperature, or PV limit'; return res
        t, r, Tp = sized
        m_body = L*b*t*MAT['PE']['rho']; m_edge = fr*L*P['w_edge']*te*MAT['CS']['rho']
        c_body = m_body*MAT['PE']['price']*P['price_scale']; c_edge = m_edge*MAT['CS']['price']*P['price_scale']
        jc, jx = join_cost_and_custom(j, 1, fr*L*P['w_edge'], P)
        r_pe, r_cs = wear_rate('PE'), wear_rate('CS')
        l_edge = life(te, r_cs, r_pe, P['wear_allow']); l_face = P['wear_allow']/r_pe
        res.update(mass=m_body+m_edge, mat_cost=c_body+c_edge, join_cost=jc, extra_custom=1+jx, F=qf*L, t_struct=t, defl=r['defl'], T_peak=Tp,
                   nir={13, 0}, life_h=min(l_edge, l_face), parts={'PE': m_body, 'CS': m_edge})
        if j == 'bonded': res.update(repl_cost=c_body+c_edge+jc, T_rep=P['T_rep_bar'], repl_extra_made=2)
        else: res.update(repl_cost=c_edge+jc, T_rep=P['T_rep_piece'], repl_extra_made=1)
    elif kind == 'C':
        j = cd['join']; fz = P['zone_frac_C']
        qs_, qu_ = q_line('CS', d, P), q_line('PE', d, P)
        best = None
        for ts in [3e-3, 4e-3, 5e-3, 6e-3, 8e-3, 10e-3, 12e-3, 15e-3, 20e-3]:
            for tu in [x*1e-3 for x in range(3, 101, 2)]:
                dm, ms, mu = stepped(ts, tu, qs_, qu_, L, b, fz, MAT['CS']['E'], MAT['PE']['E'])
                Tp = T + (P['f_heat']*qu_*v)*(fz*L)**2/(8.0*MAT['PE']['k']*b*tu)
                if Tp > PE_TMAX or dm > P['defl_allow']: continue
                ss = ms*(ts/2)/(b*ts**3/12); su = mu*(tu/2)/(b*tu**3/12)
                if ss > strength('CS', Tp, P) or su > strength('PE', Tp, P): continue
                cost = (1-fz)*L*b*ts*MAT['CS']['rho']*MAT['CS']['price']+fz*L*b*tu*MAT['PE']['rho']*MAT['PE']['price']
                if best is None or cost < best[0]: best = (cost, ts, tu, dm, Tp)
        if best is None or not pv_ok('PE'): res['feasible'] = False; res['why'] = 'no zone thicknesses meet deflection, stress or temperature, or PV limit'; return res
        cost, ts, tu, dm, Tp = best
        m_s = (1-fz)*L*b*ts*MAT['CS']['rho']; m_u = fz*L*b*tu*MAT['PE']['rho']
        jc, jx = join_cost_and_custom(j, 1, b*max(ts, tu), P)
        lf = min(P['wear_allow']/wear_rate('CS'), P['wear_allow']/wear_rate('PE'))
        res.update(mass=m_s+m_u, mat_cost=(m_s*MAT['CS']['price']+m_u*MAT['PE']['price'])*P['price_scale'], join_cost=jc, extra_custom=1+jx,
                   F=qs_*L*(1-fz)+qu_*L*fz, t_struct=(ts, tu), defl=dm, T_peak=Tp, nir={13, 0}, life_h=lf, parts={'CS': m_s, 'PE': m_u})
        res.update(repl_cost=m_s*MAT['CS']['price']+m_u*MAT['PE']['price']+jc if j == 'bonded' else (m_s*MAT['CS']['price'] if P['wear_allow']/wear_rate('CS') <= P['wear_allow']/wear_rate('PE') else m_u*MAT['PE']['price'])+jc,
                   T_rep=P['T_rep_bar'] if j == 'bonded' else P['T_rep_piece'], repl_extra_made=2 if j == 'bonded' else 1)
    res['nir_pct'] = max(res['nir']) if res['nir'] else 0
    return res

# ------------------------------------------------------------------ config scoring
CONFIGS = [(k, n, s) for k in (1, 2, 3, 4, 6, 8) for n in ('fixed teeth', 'pins 4', 'pins 8', 'pins 16') for s in ('none', 'Si photodiodes on tips', 'LEDs on tips')]
def score_config(bar, cfg, case_name, P):
    k, notch, sense = cfg; case = CASES[case_name]; wm = case['wm']
    if not bar['feasible']: return None
    made, bought = counts_orig(k, notch, sense)
    Pn = perf_orig(k, notch, sense, case['tau'])
    if P['physics']:
        n_rep_bar = case['hours']/bar['life_h']                       # replacements per bar per year
        events = k*n_rep_bar
        avail = max(0.0, 1.0-events*bar['T_rep']/case['hours'])
        pwr = k*bar['F']*case['v']/P['eta']                           # W electrical for the shaper drag
        energy = pwr/1000.0*case['hours']*ELEC
        repl = events*(bar['repl_cost']*P['price_scale'] + bar['repl_extra_made']*wm*P['U'])
        dollars = k*(bar['mat_cost']+(bar['join_cost'] if P['join_cost_on'] else 0.0))+energy+repl
        extra = k*bar['extra_custom']*P['extra_custom_w']
    else:
        avail, pwr, energy, dollars, extra, n_rep_bar, repl = 1.0, 0.0, 0.0, 0.0, 0, 0.0, 0.0
    cost = made*wm+bought + extra*wm + dollars/P['U']
    spd = made + extra
    nir = max([bar['nir_pct'], NIR_SENSE[sense]]); sc = 1+nir/100.0
    Pe = Pn*avail
    return dict(P=Pe, P_orig=Pn, avail=avail, cost=cost, custom=spd, nir=nir, sc=sc, dollars=dollars, energy=energy, repl=repl, repl_per_yr=k*n_rep_bar, power_W=pwr, mass=k*bar['mass'])
def tiers_of(sc_, base_P):
    P_, cost, spd, s = sc_['P'], sc_['cost'], sc_['custom'], sc_['sc']
    return {'1 cheapest-best': P_/cost, '2 cheapest-fastest': (1.0/(cost+spd) if P_ >= base_P else 0.0), '3 cheapest-fastest-best': P_/(cost*spd),
            '4 cheapest-best, US supply': P_/(cost*s), '5 cheapest-fastest, US supply': (1.0/((cost+spd)*s) if P_ >= base_P else 0.0), '6 cheapest-fastest-best, US supply': P_/(cost*spd*s)}

def run(P, cand_list=None, cfgs=CONFIGS, bars_cache=None):
    cand_list = cand_list or candidates(); out = {}
    for cn in C3:
        bars = bars_cache[cn] if (bars_cache and cn in bars_cache) else {cd['id']: bar_eval(cd, CASES[cn], P) for cd in cand_list}
        base_bar = bars['CS']; base_sc = score_config(base_bar, (1, 'fixed teeth', 'none'), cn, P); base_P = base_sc['P'] if base_sc else 0.0
        rows = []
        for cd in cand_list:
            bar = bars[cd['id']]
            for cfg in cfgs:
                s = score_config(bar, cfg, cn, P)
                if s is None: continue
                rows.append(dict(cand=cd['id'], kind=cd['kind'], cfg=cfg, s=s, t=tiers_of(s, base_P)))
        out[cn] = dict(bars=bars, rows=rows, base_P=base_P)
    return out

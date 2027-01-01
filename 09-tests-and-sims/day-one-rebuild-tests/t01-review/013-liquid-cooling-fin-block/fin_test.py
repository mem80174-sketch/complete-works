"""Corrected test of the liquid cooling fin block. Run: python3 fin_test.py"""
import json, math, os, sys, random, copy
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'common'))
from search import *

KINDS = ('plain', 'wavy', 'offset', 'offset_mb', 'offset_v', 'louver', 'pin', 'epin', 'wavy_water')
FL = ('water_35C', 'water_20C', 'PG25_35C', 'mineral_oil_40C', 'fluoro_dielectric_25C')
FILED_ENV = dict(min_feature=0.2*MM, max_aspect=60.0)
N0, N1 = 700, 700

def pct(a, b): return round(100*(a/b-1), 2)

def job_shape(args):
    s, fn, k = args
    b = search(SCALES[s], FLUIDS[fn], k, LAYOUTS[s], N0, N1, seed=11)
    return (s, fn, k), b

def mut_layers(Hmax, layouts, env=ENVELOPE):
    def m(d, r, s):
        d = copy.deepcopy(d)
        i = r.randrange(2); k, p = d['layers'][i]
        q = perturb(k, p, r, Hmax, s, env)
        if q is None: return None
        d['layers'][i] = (k, q)
        if r.random() < 0.15: d['sep'] = r.choice((0.2*MM, 0.3*MM, 0.5*MM)) if d['mode'] == 'counter' else r.choice((0.0, 0.2*MM, 0.3*MM, 0.5*MM))
        if r.random() < 0.1: d['n_par'] = r.choice(layouts)
        if d['mode'] == 'counter' and r.random() < 0.1: d['top_first'] = not d.get('top_first', False)
        tot = sum(dims(k, p)[2] for k, p in d['layers']) + d['sep']
        return d if tot <= Hmax else None
    return m

def job_double(args):
    s, fn, mode, k1, k2, start, n0 = args
    sc, f = SCALES[s], FLUIDS[fn]; r = random.Random(5)
    best = None
    def consider(d):
        nonlocal best
        if sum(dims(k, p)[2] for k, p in d['layers'])+d['sep'] > sc['Hmax']: return
        res = evaluate(sc, f, d)
        if res and (best is None or res['R'] < best['R']): best = dict(res, des=d)
    # structured start grid
    for a in (0.25, 0.4, 0.6, 0.8):
        for b in (0.5, 1.0, 1.5, 2.0):
            for c in (1.0, 1.5, 2.5):
                p1 = dict(start[0]); p2 = dict(start[1])
                p1['H'] *= a; p2['H'] *= b
                if 'g' in p2: p2['g'] *= c
                if 't' in p2: p2['t'] = max(p2['t'], p2['H']/60)
                if not (buildable(k1, p1, sc['Hmax']) and buildable(k2, p2, sc['Hmax'])): continue
                for sep in ((0.3*MM,) if mode == 'counter' else (0.0, 0.3*MM)):
                    for tf in ((False, True) if mode == 'counter' else (False,)):
                        consider(dict(mode=mode, layers=[(k1, p1), (k2, p2)], sep=sep, n_par=n0, top_first=tf))
    for i in range(200):
        lays = []
        for k, st in ((k1, start[0]), (k2, start[1])):
            p = dict(st); p['H'] = p['H']*r.uniform(0.2, 1.5)
            q = perturb(k, p, r, sc['Hmax'], 0.35)
            if q is None: break
            lays.append((k, q))
        if len(lays) < 2: continue
        sep = 0.3*MM if mode == 'counter' else r.choice((0.0, 0.3*MM))
        consider(dict(mode=mode, layers=lays, sep=sep, n_par=n0, top_first=(mode == 'counter' and r.random() < 0.5)))
    if best is None: return (s, fn, mode, k1, k2), None
    best = refine(sc, f, best['des'], mut_layers(sc['Hmax'], LAYOUTS[s]), n=600, seed=6)
    return (s, fn, mode, k1, k2), best

def same_height(k, p, H):
    q = dict(p); q['H'] = H
    if k == 'wavy': q['g'] = min(max(q['g'], 0.11*H), 0.28*H)
    if k == 'offset_mb':
        q['g'] = min(max(q['g'], 0.134*H), 0.997*H); q['t'] = min(max(q['t'], 0.041*q['g']), 0.121*q['g'])
        q['l'] = min(max(q['l'], q['t']/0.048), q['t']/0.012)
    if k == 'offset_v':
        q['l'] = min(max(q['l'], H), H/0.12); q['g'] = min(max(q['g'], 0.12*q['l']), 0.48*q['l']); q['t'] = min(max(q['t'], 0.01*q['l']), 0.06*q['l'])
    if k in ('plain', 'wavy'): q['t'] = max(q['t'], H/60)
    return q

def job_hybrid(args):
    s, fn, mode, K1, p1, K2, p2, n = args
    k1 = 'pin' if K1 == 'epin' else K1; k2 = 'pin' if K2 == 'epin' else K2
    sc, f = SCALES[s], FLUIDS[fn]
    best = None
    def ok(d):
        return all(buildable(k, p, sc['Hmax']) for k, p, _ in d['zones'])
    starts = []
    if mode == 'series':
        for H in sorted({p1['H'], p2['H'], math.sqrt(p1['H']*p2['H'])}):
            starts.append((same_height(k1, p1, H), same_height(k2, p2, H)))
    else: starts.append((p1, p2))
    for a, b in starts:
        for fr in (0.2, 0.35, 0.5, 0.65, 0.8):
            d = dict(mode=mode, zones=[(k1, a, fr), (k2, b, 1-fr)], n_par=n)
            if not ok(d): continue
            res = evaluate(sc, f, d)
            if res and (best is None or res['R'] < best['R']): best = dict(res, des=d)
    r = random.Random(3)
    for _ in range(120):
        a, b = r.choice(starts)
        q1 = perturb(k1, a, r, sc['Hmax'], 0.4); q2 = perturb(k2, b, r, sc['Hmax'], 0.4)
        if not (q1 and q2): continue
        if mode == 'series': q2 = same_height(k2, q2, q1['H'])
        fr = r.uniform(0.2, 0.8)
        d = dict(mode=mode, zones=[(k1, q1, fr), (k2, q2, 1-fr)], n_par=n)
        if not ok(d): continue
        res = evaluate(sc, f, d)
        if res and (best is None or res['R'] < best['R']): best = dict(res, des=d)
    if best is None: return (s, fn, mode, K1, K2), None
    def m(d, r, st):
        d = copy.deepcopy(d); i = r.randrange(2); k, p, fr = d['zones'][i]
        q = perturb(k, p, r, sc['Hmax'], st)
        if q is None: return None
        d['zones'][i] = (k, q, fr)
        if mode == 'series':
            ko, po, fo = d['zones'][1-i]; d['zones'][1-i] = (ko, same_height(ko, po, q['H']), fo)
        if r.random() < 0.3:
            f0 = min(max(d['zones'][0][2]+r.gauss(0, 0.1), 0.1), 0.9)
            d['zones'] = [(d['zones'][0][0], d['zones'][0][1], f0), (d['zones'][1][0], d['zones'][1][1], 1-f0)]
        return d if ok(d) else None
    return (s, fn, mode, K1, K2), refine(sc, f, best['des'], m, n=300, seed=8)

def job_misc(args):
    name, s, fn, k, kw = args
    kw = dict(kw); lay = kw.pop('layouts', LAYOUTS[s])
    return name, search(SCALES[s], FLUIDS[fn], k, lay, N0, N1, seed=21, **kw)

def breakeven_hm(sc, f, des, target, **opt):
    """Heat-transfer multiplier this design would need to reach target."""
    lo, hi = 0.3, 8.0
    r = evaluate(sc, f, des, hm=hi, **opt)
    if r is None or r['R'] > target: return None
    for _ in range(22):
        m = math.sqrt(lo*hi); r = evaluate(sc, f, des, hm=m, **opt)
        if r and r['R'] <= target: hi = m
        else: lo = m
    return round(hi, 3)

def manifold(f, Q, hw, hd, W, Rch, nch=40, tree=1):
    """U-type header network with regime-correct friction and momentum regain."""
    n = nch; seg = W/tree/n; Qt = Q/tree
    Dh = 2*hw*hd/(hw+hd); A = hw*hd; fre = rect(hw/hd)[0]
    def segdp(q):
        u = np.maximum(q, 1e-12)/A; Re = f['rho']*u*Dh/f['mu']
        fr = np.where(Re <= 2300, fre/Re, (0.79*np.log(np.maximum(Re, 2300))-1.64)**-2)
        return fr*seg/Dh*0.5*f['rho']*u**2
    q = np.full(n, Qt/n)
    for _ in range(300):
        qi = np.cumsum(q[::-1])[::-1]
        ui = qi/A
        # inlet header: friction loss plus pressure regain as flow slows; outlet header: friction plus acceleration loss
        pin = -np.cumsum(segdp(qi)) + 0.5*f['rho']*(ui[0]**2-ui**2)*0.8
        pout = np.cumsum(segdp(qi)) + 0.5*f['rho']*(ui[0]**2-ui**2)*1.0
        dpc = pin-pout
        P0 = (Qt*Rch-dpc.sum())/n
        q = 0.7*q+0.3*np.maximum((P0+dpc)/Rch, 0)
        q *= Qt/q.sum()
    qi = np.cumsum(q[::-1])[::-1]; u0 = Qt/A
    dp = 2*float(segdp(qi).sum())/2 + 2*0.5*f['rho']*u0**2
    if tree > 1: dp += 0.5*f['rho']*u0**2
    return dict(maldistribution_pct=round(100*float((q.max()-q.min())/q.mean()), 1), header_dp_Pa=round(dp), inlet_Re=round(f['rho']*u0*Dh/f['mu']), inlet_m_s=round(u0, 2))

def mass(sc, des):
    A = sc['L']*sc['W']
    parts = [(des['kind'], des['p'], 1.0)] if des.get('mode', 'single') == 'single' else \
            [(k, p, 1.0) for k, p in des['layers']] if 'layers' in des else list(des['zones'])
    v = A*sc['base'] + (A*des.get('sep', 0) if 'layers' in des else 0)
    for k, p, fr in parts:
        g, t, H = dims(k, p)
        solid = (math.pi/4/(p['ST']*p['SL'])) if k == 'pin' else t/(g+t)
        v += A*fr*H*solid
    return 8960*v

def main():
    OUT = {}
    pool = Pool(8)
    # 1. every fin shape, every scale, equal freedom
    jobs = [(s, fn, k) for s in SCALES for fn in FL for k in KINDS]
    res = dict(pool.map(job_shape, jobs))
    shapes = {}
    for s in SCALES:
        for fn in FL:
            base = res[(s, fn, 'plain')]
            row = {}
            for k in KINDS:
                b = res[(s, fn, k)]
                row[k] = 'no geometry inside the published range' if b is None else dict(show(b), vs_plain_pct=pct(b['R'], base['R']))
            shapes[f'{s}|{fn}'] = row
    OUT['shapes_equal_freedom'] = shapes

    # 2. as filed and manufacturing sensitivity on the chip
    misc = []
    for fn in ('water_35C', 'PG25_35C'):
        misc += [(f'filed_0.2mm_endtoend|{fn}', 'chip', fn, 'plain', dict(env=FILED_ENV, layouts=(1,))),
                 (f'0.2mm_split|{fn}', 'chip', fn, 'plain', dict(env=FILED_ENV)),
                 (f'0.05mm_state_of_art|{fn}', 'chip', fn, 'plain', dict(env=dict(min_feature=0.05*MM, max_aspect=60.0))),
                 (f'0.1mm_endtoend|{fn}', 'chip', fn, 'plain', dict(layouts=(1,))),
                 (f'louver_filed|{fn}', 'chip', fn, 'louver', dict(layouts=(1,)))]
        for mult in (0.25, 0.5, 2.0):
            for k in ('plain', 'pin', 'wavy'):
                misc.append((f'power_{mult}x|{fn}|{k}', 'chip', fn, k, dict(P=2.0*mult)))
        for lp in (2000.0, 30000.0):
            for k in ('plain', 'pin', 'wavy'):
                misc.append((f'loop_{int(lp)}|{fn}|{k}', 'chip', fn, k, dict(loop=lp)))
    for s in ('tray', 'rack', 'campus'):
        for fn in ('water_35C', 'mineral_oil_40C'):
            for k in ('plain', 'wavy', 'offset', 'pin', 'epin', 'louver'):
                misc.append((f'endtoend_only|{s}|{fn}|{k}', s, fn, k, dict(layouts=(1,))))
    for k in ('plain', 'wavy_water'):
        misc.append((f'water27|{k}', 'chip', 'water_27C', k, {}))
    for fn in ('diesel_ULSD_20C', 'HVO_40C', 'methanol_20C'):
        for s in ('chip', 'rack'):
            misc.append((f'fuel|{s}|{fn}', s, fn, 'plain', {}))
    M = dict(pool.map(job_misc, misc))
    OUT['as_filed_and_sensitivity'] = {k: show(v) for k, v in M.items()}

    # 3. double layer and hybrids
    dj = []
    for s in ('chip', 'rack'):
        for fn in ('water_35C', 'water_20C', 'PG25_35C'):
            pl = res[(s, fn, 'plain')]['des']['p']
            for mode in ('parallel', 'counter'):
                dj.append((s, fn, mode, 'plain', 'plain', (pl, pl), res[(s, fn, 'plain')]['des']['n_par']))
            for k in ('pin', 'offset_v', 'wavy'):
                b = res[(s, fn, k)]
                if b:
                    dj.append((s, fn, 'counter', k, 'plain', (b['des']['p'], pl), res[(s, fn, 'plain')]['des']['n_par']))
                    dj.append((s, fn, 'parallel', k, 'plain', (b['des']['p'], pl), res[(s, fn, 'plain')]['des']['n_par']))
    D = dict(pool.map(job_double, dj))
    OUT['double_layer'] = {'|'.join(k): (None if v is None else dict(show(v), vs_plain_pct=pct(v['R'], res[(k[0], k[1], 'plain')]['R']))) for k, v in D.items()}

    hj = []
    for s in ('chip', 'rack'):
        for fn in ('water_35C', 'water_20C', 'PG25_35C'):
            pl = res[(s, fn, 'plain')]['des']
            hj.append((s, fn, 'series', 'plain', pl['p'], 'plain', pl['p'], pl['n_par']))
            for k in ('wavy', 'offset', 'offset_v', 'louver', 'pin', 'epin', 'offset_mb'):
                b = res[(s, fn, k)]
                if not b: continue
                n = pl['n_par']
                hj.append((s, fn, 'series', 'plain', pl['p'], k, b['des']['p'], n))
                hj.append((s, fn, 'series', k, b['des']['p'], 'plain', pl['p'], n))
                hj.append((s, fn, 'side', 'plain', pl['p'], k, b['des']['p'], n))
    H = dict(pool.map(job_hybrid, hj))
    OUT['hybrids'] = {'|'.join(k): (None if v is None else dict(show(v), vs_plain_pct=pct(v['R'], res[(k[0], k[1], 'plain')]['R']))) for k, v in H.items()}
    pool.close()

    # 4. correlation uncertainty
    unc = {}
    for s in ('chip', 'rack'):
        for fn in ('water_35C', 'water_20C', 'PG25_35C', 'mineral_oil_40C'):
            base = res[(s, fn, 'plain')]['R']
            for k in KINDS[1:]:
                b = res[(s, fn, k)]
                if not b: continue
                sc, f = SCALES[s], FLUIDS[fn]
                lo = evaluate(sc, f, b['des'], hm=0.85, fm=1.2, ignore_range=True); hi = evaluate(sc, f, b['des'], hm=1.15, fm=0.8, ignore_range=True)
                unc[f'{s}|{fn}|{k}'] = dict(nominal_pct=pct(b['R'], base), pessimistic_pct=pct(lo['R'], base) if lo else None,
                    optimistic_pct=pct(hi['R'], base) if hi else None, h_multiplier_to_match_plain=breakeven_hm(sc, f, b['des'], base))
    OUT['correlation_uncertainty'] = unc
    # Grespan laminar coefficient reading sensitivity
    gs = {}
    for reading in ('l', 'x'):
        GRESPAN_LAM['k4'] = reading
        for s, fn in (('chip', 'water_35C'), ('rack', 'water_35C'), ('rack', 'mineral_oil_40C'), ('campus', 'mineral_oil_40C')):
            b = search(SCALES[s], FLUIDS[fn], 'offset', LAYOUTS[s], 500, 500, seed=11)
            gs[f'{reading}|{s}|{fn}'] = None if b is None else dict(R=b['R'], Re=b['Re'], vs_plain_pct=pct(b['R'], res[(s, fn, 'plain')]['R']))
    GRESPAN_LAM['k4'] = 'l'
    OUT['grespan_reading_sensitivity'] = gs
    # Vangeffelen: conductance already includes solid conduction; optimistic bound with no second fin penalty
    vb = {}
    for s in SCALES:
        b = res[(s, 'water_20C', 'offset_v')]
        if b:
            sc, f = SCALES[s], FLUIDS['water_20C']; n = b['des']['n_par']; L = sc['L']/n
            d = make('offset_v', b['des']['p'], f, L, sc['W'], b['Q']/n); d['kA'] *= 100
            T, _ = solve([(d, (0, 0), f['rho']*f['cp']*b['Q']/n)], L)
            vb[s] = dict(nominal_pct=pct(b['R'], res[(s, 'water_20C', 'plain')]['R']), no_fin_penalty_pct=pct(T/n+fixed_R(sc, {}), res[(s, 'water_20C', 'plain')]['R']))
    OUT['vangeffelen_bound'] = vb

    # 5. axial conduction check on counterflow
    ax = {}
    for fn in ('water_35C', 'PG25_35C'):
        b = D[('chip', fn, 'counter', 'plain', 'plain')]
        sc, f = SCALES['chip'], FLUIDS[fn]
        for nm, bb in (('counterflow', b), ('plain', res[('chip', fn, 'plain')])):
            des = bb['des']; n = des['n_par']; L = sc['L']/n; C = f['rho']*f['cp']*bb['Q']/n
            if nm == 'plain':
                lay = [(make('plain', des['p'], f, L, sc['W'], bb['Q']/n), (0, 0), C)]
            else:
                ds = [make(k, p, f, L, sc['W'], bb['Q']/n) for k, p in des['layers']]
                lay = [(ds[0], (390*sc['W'], des['sep']), C), (ds[1], (0, 0), C)]
            tf = des.get('top_first', False)
            a0 = solve_axial(lay, L, sc['W'], 1e-12, counter=nm != 'plain', top_first=tf)/n
            a1 = solve_axial(lay, L, sc['W'], sc['base'], counter=nm != 'plain', top_first=tf)/n
            ax[f'{fn}|{nm}'] = dict(Rfl_no_axial=a0, Rfl_with_axial=a1)
    OUT['axial_conduction_check'] = ax

    # 6. headers and manifolds
    sc, f = SCALES['chip'], FLUIDS['water_35C']
    b = res[('chip', 'water_35C', 'plain')]
    d = make('plain', b['des']['p'], f, sc['L']/2, sc['W'], b['Q']/2)
    Rch = d['dp']/(b['Q']/2/40)
    hd = {}
    for hw in (1.5, 2.1, 2.5, 3.0, 4.0, 5.0, 5.9, 8.0):
        hd[f'flat_{hw}mm_depth_{d["H"]*1e3:.1f}mm'] = manifold(f, b['Q']/2, hw*MM, d['H'], sc['W'], Rch)
        hd[f'flat_{hw}mm_depth_8mm'] = manifold(f, b['Q']/2, hw*MM, 8*MM, sc['W'], Rch)
    for tr in (2, 4):
        hd[f'tree_{tr}_branches_2.5mm'] = manifold(f, b['Q']/2, 2.5*MM, d['H'], sc['W'], Rch*tr, tree=tr)
    OUT['headers_chip_water'] = hd

    # 7. perforated wall
    pw = {}
    g, t, Hh = 0.3*MM, 0.2*MM, 4*MM
    for ql in (0.3, 0.5, 1.0):
        Q = ql*LPM; des = dict(kind='plain', p=dict(g=g, t=t, H=Hh), n_par=1)
        r0 = at_flow(sc, f, des, Q)
        N = int(sc['W']/(g+t)); pairs = N/2; phi = 0.2; hole = 0.2*MM
        v = Q/(pairs*sc['L']*Hh*phi)
        dph = 0.5*f['rho']*v**2/0.36 + 32*f['mu']*t*v/hole**2
        dd = plain(f, g, t, Hh, sc['L'], sc['W'], 2*Q)
        dpc = 2*dd['dp']/3
        dm = plain(f, g, t, Hh, sc['L'], sc['W'], Q)
        dm['kA'] *= (1-phi); dm['perim'] *= (1-phi)
        T, _ = solve([(dm, (0, 0), f['rho']*f['cp']*Q)], sc['L'])
        pw[f'{ql}lpm'] = dict(plain_R=r0['R'], plain_dp=r0['dp'], all_walls_perforated_R=T+fixed_R(sc, {}), all_walls_perforated_dp=dph+dpc+header_dp(sc, f, Q)[0])
    OUT['perforated_wall'] = pw

    # 8. pump tiers: best resistance available under each pump head
    tiers = {}
    for fn in ('water_35C', 'PG25_35C'):
        f = FLUIDS[fn]
        for head in (2000, 10000, 50000):
            row = {}
            for k in ('plain', 'pin', 'wavy', 'louver'):
                b = res[('chip', fn, k)]
                if not b: continue
                lo, hi = 1e-7, 1e-3
                for _ in range(40):
                    Q = math.sqrt(lo*hi)
                    if hydraulics(sc, f, b['des'], Q, {})[0] < head: lo = Q
                    else: hi = Q
                r = at_flow(sc, f, b['des'], lo)
                row[k] = dict(R=r['R'], Q_lpm=lo/LPM, P_el=r['P'], in_range=r['ok'])
            tiers[f'{fn}|{head}Pa'] = row
    OUT['pump_tiers_at_head'] = tiers

    # 9. pump-free
    f = FLUIDS['water_35C']; pf = {}
    r = random.Random(9)
    cands = [dict(kind='plain', p=sample('plain', r, 0.02), n_par=2) for _ in range(200)]
    for dz in (0.3, 1.0, 3.0):
        for share in (0.1, 1.0):
            best = None
            for des in cands:
                lo, hi = 1e-8, 1e-4
                for _ in range(30):
                    Q = math.sqrt(lo*hi); dT = 1000/(f['rho']*f['cp']*Q)
                    head = f['rho']*9.81*f['beta']*dT*dz
                    need = hydraulics(sc, f, des, Q, {})[0] + share*loop_dp(sc, f, Q)
                    if head > need: lo = Q
                    else: hi = Q
                rr = at_flow(sc, f, des, lo)
                if best is None or rr['R'] < best['R']: best = dict(R=rr['R'], Q_lpm=lo/LPM, loop_rise_K=1000/(f['rho']*f['cp']*lo), head_Pa=f['rho']*9.81*f['beta']*1000/(f['rho']*f['cp']*lo)*dz)
            pf[f'single_phase_dz{dz}m_loop{share}'] = best
    # two-phase: vapour-liquid density difference drives the same liquid flow through the block
    for dz in (0.1, 0.3, 1.0):
        head = 0.5*f['rho']*9.81*dz   # half the column assumed vapour-filled
        b = res[('chip', 'water_35C', 'plain')]
        lo, hi = 1e-8, 1e-3
        for _ in range(40):
            Q = math.sqrt(lo*hi)
            if hydraulics(sc, f, b['des'], Q, {})[0]+loop_dp(sc, f, Q) < head: lo = Q
            else: hi = Q
        rr = at_flow(sc, f, b['des'], lo)
        pf[f'two_phase_riser_dz{dz}m'] = dict(head_Pa=head, R_if_block_stays_single_phase=rr['R'], Q_lpm=lo/LPM)
    pf['pumped_2W_R'] = res[('chip', 'water_35C', 'plain')]['R']
    pf['heat_to_flow_efficiency_needed'] = 2.0*INP['pump_eff']/1000
    pf['carnot_60C_to_35C'] = 1-308.15/333.15
    OUT['pump_free'] = pf

    # 10. wrapped two-sided
    tw = {}
    for s in ('chip', 'rack'):
        sc_ = SCALES[s]; f = FLUIDS['water_35C']
        one = res[(s, 'water_35C', 'plain')]
        half = search(sc_, f, 'plain', LAYOUTS[s], 500, 500, seed=11, P=sc_['P']/2)
        tw[s] = dict(one_face=one['R'], heat_source_between_two_faces=half['R']/2)
    # filed encased form: fins on both faces, outer skin sheds to air
    A = 0.063**2
    for h_air in (5, 10, 50):
        tw[f'encased_outer_skin_to_air_h{h_air}_W_at_20K'] = 2*A*h_air*20
    OUT['two_sided'] = tw

    # 11. textures, chaos mixing, tall fins
    tx = {}
    for s in ('chip', 'rack'):
        sc_, f = SCALES[s], FLUIDS['water_35C']
        b = res[(s, 'water_35C', 'plain')]
        row = {}
        for hm, fm in ((1.1, 1.1), (1.2, 1.2), (1.5, 1.5), (1.2, 1.5), (1.5, 2.0), (2.0, 3.0), (1.2, 1.0), (1.5, 1.2)):
            e = search(sc_, f, 'plain', LAYOUTS[s], 400, 400, seed=11, hm=hm, fm=fm)
            row[f'reoptimized_h{hm}_f{fm}'] = pct(e['R'], b['R'])
        row['header_riblets_7pct'] = pct(evaluate(sc_, f, b['des'], hfm=0.93)['R'], b['R'])
        row['header_Re'] = header_dp(sc_, f, b['Q'], b['des']['n_par'])[1]
        for mx in (1, 2, 5):
            row[f'chaos_full_mixing_every_{mx}_slices_no_extra_loss'] = pct(evaluate(sc_, f, b['des'], mix=mx)['R'], b['R'])
            row[f'chaos_full_mixing_every_{mx}_slices_f1.5'] = pct(evaluate(sc_, f, b['des'], mix=mx, fm=1.5)['R'], b['R'])
        tx[s] = row
    OUT['textures_and_mixing_pct_vs_plain'] = tx
    tall = {}
    for s in ('rack', 'campus'):
        sc_, f = SCALES[s], FLUIDS['mineral_oil_40C']
        for Ht in (0.01, 0.03, 0.06, 0.1, 0.2, 0.3):
            best = None
            rr = random.Random(4)
            for _ in range(250):
                t = max(0.1*MM, Ht/60); t = logu(rr, t, t*4); g = logu(rr, 0.1*MM, 3*MM)
                des = dict(kind='plain', p=dict(g=g, t=t, H=Ht), n_par=rr.choice(LAYOUTS[s]))
                e = evaluate(sc_, f, des)
                if e and (best is None or e['R'] < best['R']): best = dict(e, des=des)
            e2 = evaluate(sc_, f, best['des'], mix=1)
            thin = None
            for _ in range(250):
                t = logu(rr, 0.2*MM, 2*MM); g = logu(rr, 0.1*MM, 3*MM)
                des = dict(kind='plain', p=dict(g=g, t=t, H=Ht), n_par=rr.choice(LAYOUTS[s]))
                e = evaluate(sc_, f, des)
                if e and (thin is None or e['R'] < thin['R']): thin = dict(e, des=des)
            pinb = None
            for _ in range(400):
                Dp = logu(rr, 0.3*MM, max(0.5*MM, min(Ht/2, 20*MM))); e_ = rr.choice((1.0, 0.3, 0.5, 0.7))
                des = dict(kind='pin', p=dict(D=Dp, ST=rr.uniform(1.25, 3), SL=rr.uniform(1.25, 3), H=Ht, e=e_), n_par=rr.choice(LAYOUTS[s]))
                e = evaluate(sc_, f, des)
                if e and (pinb is None or e['R'] < pinb['R']): pinb = dict(e, des=des)
            tall[f'{s}|oil|{int(Ht*1e3)}mm'] = dict(R=best['R'], R_if_fully_mixed=e2['R'], g_mm=best['des']['p']['g']*1e3, t_mm=best['des']['p']['t']*1e3,
                R_thin_fins_no_aspect_limit=thin['R'], R_best_pin=None if pinb is None else pinb['R'], pin=None if pinb is None else show(pinb['des']))
    OUT['tall_oil_fins'] = tall

    # 12. combined latest design
    comb = {}
    for s in ('chip', 'rack'):
        for fn in ('water_35C', 'water_20C', 'PG25_35C'):
            sc_, f = SCALES[s], FLUIDS[fn]
            base = res[(s, fn, 'plain')]
            pool_ = [(k, res[(s, fn, k)]) for k in KINDS if res[(s, fn, k)]]
            pool_ += [('|'.join(k[2:]), v) for k, v in D.items() if k[:2] == (s, fn) and v]
            pool_ += [('|'.join(k[2:]), v) for k, v in H.items() if k[:2] == (s, fn) and v]
            nm, b = min(pool_, key=lambda x: x[1]['R'])
            # system layer: riblets on turbulent headers, better pump, control margin removal
            hRe = header_dp(sc_, f, b['Q'], b['des']['n_par'])[1]
            hfm = 0.93 if hRe > 2300 else 1.0
            c1 = evaluate(sc_, f, b['des'], hfm=hfm)
            c2 = evaluate(sc_, f, b['des'], hfm=hfm, eff=0.40)
            b2 = evaluate(sc_, f, base['des'], eff=0.40)
            Pb = power_for_R(sc_, f, b['des'], base['R'], hfm=hfm)
            comb[f'{s}|{fn}'] = dict(chosen=nm, R=b['R'], baseline_R=base['R'], vs_plain_pct=pct(b['R'], base['R']),
                with_header_riblets_pct=pct(c1['R'], base['R']),
                with_40pct_pump_vs_30pct_baseline_pct=pct(c2['R'], base['R']) if c2 else 'outside correlation range',
                with_40pct_pump_both_sides_pct=pct(c2['R'], b2['R']) if c2 else 'outside correlation range',
                pump_W_to_match_baseline=Pb, baseline_pump_W=sc_['P'],
                copper_kg=mass(sc_, b['des']), baseline_copper_kg=mass(sc_, base['des']),
                design=show(b['des']))
    OUT['combined_latest'] = comb
    # robustness of the combined choice
    rob = {}
    ELLIPSE['mode'] = 'conservative'
    for s in ('chip', 'rack'):
        for fn in ('water_35C', 'PG25_35C'):
            e = search(SCALES[s], FLUIDS[fn], 'epin', LAYOUTS[s], 500, 500, seed=11)
            rob[f'conservative_elliptical|{s}|{fn}'] = pct(e['R'], res[(s, fn, 'plain')]['R'])
    ELLIPSE['mode'] = 'khan'
    for s in ('chip', 'rack'):
        for fn in ('water_35C', 'PG25_35C'):
            for k in ('plain', 'pin'):
                e = search(SCALES[s], FLUIDS[fn], k, LAYOUTS[s], N0, N1, seed=99)
                rob[f'second_seed|{s}|{fn}|{k}'] = pct(e['R'], res[(s, fn, k)]['R'])
    # coarser brazed-plate envelope for large plates: 0.5 mm minimum gap
    coarse = dict(min_feature=0.1*MM, min_gap=0.5*MM, max_aspect=60.0)
    for s in ('rack', 'campus'):
        for fn in ('water_35C', 'mineral_oil_40C'):
            b0 = search(SCALES[s], FLUIDS[fn], 'plain', LAYOUTS[s], 500, 500, seed=11, env=coarse)
            for k in ('wavy', 'offset', 'offset_mb', 'louver', 'pin', 'epin'):
                e = search(SCALES[s], FLUIDS[fn], k, LAYOUTS[s], 500, 500, seed=11, env=coarse)
                rob[f'coarse_0.5mm|{s}|{fn}|{k}'] = None if e is None else pct(e['R'], b0['R'])
            rob[f'coarse_0.5mm|{s}|{fn}|plain_R'] = b0['R']
    OUT['robustness'] = rob

    # 13. control and reuse on the combined chip design
    f = FLUIDS['water_35C']; b = res[('chip', 'water_35C', 'plain')]
    ctl = {}
    for margin in (0.05, 0.1, 0.2):
        # baseline holds a temperature margin: runs at R/(1+margin)
        Pm = power_for_R(sc, f, b['des'], b['R']/(1+margin))
        ctl[f'margin_{int(margin*100)}pct'] = dict(pump_W_with_margin=Pm, saving_pct=None if Pm is None else round(100*(1-2.0/Pm), 1))
    OUT['control_margin'] = ctl
    ru = {}
    for P in (0.1, 0.25, 0.5, 1.0, 2.0):
        e = evaluate(sc, f, b['des'], P)
        ru[f'{P}W'] = dict(outlet_C=35+1000/(f['rho']*f['cp']*e['Q']), chip_rise_K=1000*e['R'])
    OUT['reuse'] = ru
    # spreading from the exact area-average solution
    sp = {}
    A = sc['L']*sc['W']; bb = math.sqrt(A/math.pi)
    for src in (0.02, 0.03, 0.045):
        a = math.sqrt(src*src/math.pi)
        sp[f'{int(src*1e3)}mm'] = {f'k{k}': b['Rfl']+INP['tim']/src**2+spreading(a, bb, sc['base'], k, 1/(b['Rfl']*A)) for k in (390, 1000, 1500, 2000)}
    OUT['spreading_small_die'] = sp
    OUT['energy_cost_usd_per_W_year'] = 8.766*INP['electricity']
    json.dump(OUT, open(os.path.join(HERE, 'results.json'), 'w'), indent=1, default=float)
    json.dump(dict(scales=SCALES, inputs=INP, envelope=ENVELOPE, layouts=LAYOUTS, fluids=FLUIDS, search_budget=[N0, N1]), open(os.path.join(HERE, 'inputs.json'), 'w'), indent=1)
    print('done')

if __name__ == '__main__':
    main()

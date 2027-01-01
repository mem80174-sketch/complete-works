"""Corrected test of the self-refilling lanes. Run: python3 lanes_test.py"""
import json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'common'))
from search import *

OUT = {}
LI = dict(coolant='PG25_35C', peak_W=1000.0, rise_K=20.0,
          duty=[(0.2, 0.25), (0.4, 0.30), (0.6, 0.25), (0.8, 0.12), (1.0, 0.08)],
          actuator_W=0.05, clearance=0.02e-3)
sc = SCALES['chip']; F = FLUIDS['PG25_35C']

# ------------------------------------------------------------ coolant mode with a fixed channel count
# The moving wall changes the open height of each channel (a lid that moves down into the channels),
# or the gap between a fixed number of fins. Channel count stays fixed.
def lane(f, g, t, H, N, Q, clear=0.0, hm=1.0, fm=1.0):
    L = sc['L']/2; Qs = Q/2
    if clear > 0:
        # bypass through the seal clearance over the channel tops
        d0 = plain(f, g, t, H, L, sc['W'], Qs, N=N, hm=hm, fm=fm)
        rc = 12*f['mu']*L/(clear**3*sc['W'])
        rf = d0['dp']/Qs
        share = rc/(rc+rf)
    else: share = 1.0
    d = plain(f, g, t, H, L, sc['W'], Qs*share, N=N, hm=hm, fm=fm)
    T, _ = solve([(d, (0, 0), f['rho']*f['cp']*Qs*share)], L)
    dp = d['dp']+0.5*f['rho']*d['u']**2+header_dp(sc, f, Q, 2)[0]
    return T/2+fixed_R(sc, {}), dp

QS = np.geomspace(0.05*LPM, 8*LPM, 70)
def curve(fn, f=F, loop=None):
    out = []
    for Q in QS:
        R, dp = fn(Q)
        out.append((R, (dp+loop_dp(sc, f, Q, loop))*Q/INP['pump_eff']))
    return np.array(out)

def pfor(cv, Rn):
    R, P = cv[:, 0], cv[:, 1]
    i = np.argmax(R <= Rn)
    if R[i] > Rn: return None
    if i == 0: return P[0]
    w = (R[i-1]-Rn)/(R[i-1]-R[i]); return math.exp(math.log(P[i-1])+w*(math.log(P[i])-math.log(P[i-1])))

def duty(cvs, rise, peak=1000.0):
    tot = 0.0; picks = []
    for fr, sh in LI['duty']:
        c = [(pfor(cv, rise/(peak*fr)), k) for k, cv in enumerate(cvs)]
        c = [x for x in c if x[0] is not None]
        if not c: return None, None
        p, k = min(c); tot += sh*p; picks.append(k)
    return tot, picks

def r_at(cv, P):
    return float(np.interp(math.log(P), np.log(cv[:, 1]), cv[:, 0])) if cv[0, 1] <= P <= cv[-1, 1] else None

def coolant_case(f=F, rise=20.0, loop=None, peak=1000.0, mode='height'):
    """mode 'height': a moving lid changes channel height. mode 'gap': an insert changes the gap of a fixed set of channels."""
    best_fixed = None; best_sw = None; best_sw0 = None; store = []
    for t in (0.1e-3, 0.15e-3, 0.2e-3, 0.3e-3):
        if mode == 'height':
            for g in (0.1e-3, 0.125e-3, 0.15e-3, 0.2e-3, 0.25e-3, 0.3e-3, 0.4e-3):
                N = int(sc['W']/(g+t)); Hs = [h*MM for h in (0.5, 0.75, 1, 1.5, 2, 3, 4, 5, 6) if h*MM/t <= 60]
                states = [(g, h) for h in Hs]
                store.append((t, N, states))
        else:
            for H in (2e-3, 3e-3, 4e-3, 6e-3):
                if H/t > 60: continue
                for gmax in (0.2e-3, 0.3e-3, 0.4e-3, 0.6e-3):
                    N = int(sc['W']/(gmax+t))
                    states = [(gmax*x, H) for x in (0.33, 0.4, 0.5, 0.6, 0.7, 0.8, 1.0) if gmax*x >= 0.1e-3-1e-12]
                    store.append((t, N, states))
    curves = []
    for t, N, states in store:
        base = [curve(lambda Q, g=g, h=h: lane(f, g, t, h, N, Q), f, loop) for g, h in states]
        sw = [curve(lambda Q, g=g, h=h: lane(f, g, t, h, N, Q, LI['clearance']), f, loop) for g, h in states]
        curves.append((t, N, states, base, sw))
        for k, cv in enumerate(base):
            p, _ = duty([cv], rise, peak)
            if p is not None and (best_fixed is None or p < best_fixed[0]): best_fixed = (p, t, states[k])
        p, pk = duty(sw, rise, peak)
        if p is not None and (best_sw is None or p < best_sw[0]): best_sw = (p, t, [states[k] for k in pk])
        p, pk = duty(base, rise, peak)
        if p is not None and (best_sw0 is None or p < best_sw0[0]): best_sw0 = (p, t, [states[k] for k in pk])
    if best_fixed is None: return None
    fb = best_fixed[0]
    heat = {}
    for P in (0.5, 1.0, 2.0, 4.0):
        fx = min(r for _, _, _, b, _ in curves for r in (r_at(c, P) for c in b) if r)
        s_ = min(r for _, _, _, _, s in curves for r in (r_at(c, P) for c in s) if r)
        heat[f'{P}W'] = dict(fixed_optimised_for_this_power_W=rise/fx, switched_W=rise/s_)
    return dict(fixed_W=fb, fixed_geo_mm=[best_fixed[1]*1e3]+[x*1e3 for x in best_fixed[2]],
                switched_pump_only_W=best_sw[0], switched_with_actuator_W=best_sw[0]+LI['actuator_W'],
                switched_states_mm=[[round(x*1e3, 3) for x in s] for s in best_sw[2]],
                ideal_free_switching_W=best_sw0[0], ideal_saving_pct=100*(1-best_sw0[0]/fb),
                breakeven_actuator_W=fb-best_sw[0], heat_at_equal_power=heat)

cm = {}
cm['moving_lid_20K'] = coolant_case()
cm['moving_lid_15K'] = coolant_case(rise=15.0)
cm['moving_lid_20K_loop0.5kPa'] = coolant_case(loop=500.0)
cm['moving_lid_2kW_25K'] = coolant_case(rise=25.0, peak=2000.0)
cm['moving_lid_water_20K'] = coolant_case(f=FLUIDS['water_35C'])
cm['insert_gap_20K'] = coolant_case(mode='gap')
cm['insert_gap_20K_loop0.5kPa'] = coolant_case(mode='gap', loop=500.0)
OUT['coolant_fixed_channel_count'] = cm

# ------------------------------------------------------------ moving hot spot with fixed channel count
def halves(g1, g2, t, H, N, Q, hot, throttle=0.0, H1=None, H2=None):
    L = sc['L']/2; W2 = sc['W']/2; Qs = Q/2
    H1 = H1 or H; H2 = H2 or H
    def dpf(g, h, q): d = plain(F, g, t, h, L, W2, q, N=N); return d['dp']+0.5*F['rho']*d['u']**2
    lo, hi = 1e-4, 1-1e-4
    for _ in range(30):
        x = 0.5*(lo+hi)
        if dpf(g1, H1, Qs*x) < dpf(g2, H2, Qs*(1-x))*(1+throttle): lo = x
        else: hi = x
    Rs = []
    for g, h, xx, hs in ((g1, H1, x, hot), (g2, H2, 1-x, 1-hot)):
        d = plain(F, g, t, h, L, W2, Qs*xx, N=N)
        T, _ = solve([(d, (0, 0), F['rho']*F['cp']*Qs*xx)], L, hs)
        Rs.append(T/2+hs*2*fixed_R(sc, {}))
    dp = dpf(g1, H1, Qs*x)+header_dp(sc, F, Q, 2)[0]
    return max(Rs), (dp+loop_dp(sc, F, Q))*Q/INP['pump_eff']

def hs_power(*a, Rn=0.02, **kw):
    lo, hi = 0.05*LPM, 12*LPM
    if halves(*a, hi, **kw)[0] > Rn: return 1e9
    for _ in range(20):
        Q = math.sqrt(lo*hi)
        if halves(*a, Q, **kw)[0] > Rn: lo = Q
        else: hi = Q
    return halves(*a, hi, **kw)[1]

hs = {}
t, H = 0.15e-3, 3e-3
for hot in (0.8, 0.7, 0.6):
    gs = [0.1e-3, 0.125e-3, 0.15e-3, 0.2e-3, 0.25e-3, 0.3e-3, 0.4e-3]
    def Nof(g): return int(sc['W']/2/(g+t))
    fx = min((hs_power(g, g, t, H, Nof(g), hot=hot), g) for g in gs)
    vl = min((hs_power(g, g, t, H, Nof(g), hot=hot, throttle=th), g, th) for g in gs for th in (0.5, 1, 2, 4, 8, 16, 32))
    sw = (1e9,)
    for gm in (0.125e-3, 0.15e-3, 0.2e-3, 0.25e-3, 0.3e-3, 0.4e-3):
        N = Nof(gm); lv = [x for x in gs if x <= gm+1e-12]
        for a in lv:
            for b in lv:
                p = hs_power(a, b, t, H, N, hot=hot)
                if p < sw[0]: sw = (p, a, b, gm)
    hs[f'hot_{hot}'] = dict(fixed_W=fx[0], valve_W=vl[0], per_lane_W=sw[0], hot_gap_mm=sw[1]*1e3, cool_gap_mm=sw[2]*1e3, max_gap_mm=sw[3]*1e3,
                            vs_fixed_pct=100*(sw[0]/fx[0]-1), vs_valve_pct=100*(sw[0]/vl[0]-1))
OUT['moving_hot_spot_fixed_count'] = hs

# ------------------------------------------------------------ filed two-block shaper
def two_block(g, t, H, N, Q, hm=1.0, fm=1.0, ratio=1.5):
    L = sc['L']/2; Qs = Q/2
    a = plain(F, g*ratio, t, H, L/2, sc['W'], Qs, N=N)
    b = plain(F, g, t, H, L/2, sc['W'], Qs, N=N, hm=hm, fm=fm, entry=False)
    T, _ = solve_series([a, b], [L/2, L/2], F['rho']*F['cp']*Qs)
    dp = a['dp']+b['dp']+0.75*F['rho']*b['u']**2+header_dp(sc, F, Q, 2)[0]
    return T/2+fixed_R(sc, {}), dp

tb = {}
ref = None
for t_ in (0.1e-3, 0.15e-3, 0.2e-3):
    for H_ in (2e-3, 3e-3, 4e-3):
        for g_ in (0.1e-3, 0.125e-3, 0.15e-3, 0.2e-3, 0.25e-3, 0.3e-3, 0.4e-3):
            N_ = int(sc['W']/(g_+t_))
            p, _ = duty([curve(lambda Q: lane(F, g_, t_, H_, N_, Q))], 20.0)
            if p is not None and (ref is None or p < ref): ref = p
tb['fixed_reference_W'] = ref
for hm, fm in ((1.0, 1.0), (1.2, 1.2), (1.5, 1.5), (2.0, 2.0), (1.5, 1.2), (2.0, 3.0), (1.5, 1.0), (2.0, 1.0)):
    best = None
    for t_ in (0.1e-3, 0.15e-3, 0.2e-3):
        for H_ in (2e-3, 3e-3, 4e-3):
            for gm in (0.15e-3, 0.2e-3, 0.3e-3, 0.4e-3):
                N = int(sc['W']/(1.5*gm+t_))
                cvs = [curve(lambda Q, g=gm*x: two_block(g, t_, H_, N, Q, hm, fm)) for x in (0.5, 0.7, 1.0) if gm*x >= 0.1e-3-1e-12]
                p, _ = duty(cvs, 20.0)
                if p is not None and (best is None or p < best): best = p
    tb[f'notch_h{hm}_f{fm}_pump_only_W'] = best
OUT['filed_two_block'] = tb

# ------------------------------------------------------------ salt-liquid contactor (air drying)
AIR = FLUIDS['air_25C']; DV = 2.6e-5; SC_ = AIR['mu']/AIR['rho']/DV
CT = dict(width=0.5, stack=0.5, plate_t=0.002, fan_eff=0.5, duct_Pa_at_0p5=50.0, vmax=3.0, wet=0.8)

def contactor(g, L, Q, n, wet=None):
    """n parallel air channels of gap g. Returns effectiveness, pressure drop, velocity, Re."""
    wet = CT['wet'] if wet is None else wet
    u = Q/(n*g*CT['width']); Dh = 2*g; Re = AIR['rho']*u*Dh/AIR['mu']
    if Re <= 2300:
        Gz = Dh*Re*SC_/L
        Sh = 7.541+0.0668*Gz/(1+0.04*Gz**(2/3))
        dp = 12*AIR['mu']*L*u/g**2
    else:
        Sh = gnielinski(Re, SC_); dp = duct_friction(Re, 96)*L/Dh*0.5*AIR['rho']*u*u
    dp += 1.0*0.5*AIR['rho']*u*u
    km = Sh*DV/Dh
    NTU = km*2*wet*L/(u*g)
    return 1-math.exp(-NTU), dp, u, Re

val = {}
for g, L, u, w, ref_e, ref_dp in ((8e-3, 0.3, 3, 0.6, 0.168, 3.11), (5e-3, 0.5, 2, 0.8, 0.792, 8.86), (3e-3, 1.0, 1.5, 1.0, 0.9999, 36.9)):
    km = 7.541*DV/(2*g); e = 1-math.exp(-km*2*w*L/(u*g))
    val[f'{g*1e3:.0f}mm'] = dict(filed_formula_effectiveness=e, filed=ref_e, filed_formula_dp=12*AIR['mu']*L*u/g**2, filed_dp=ref_dp)
OUT['contactor_validation'] = val

def fan_W(Q, dp):
    duct = CT['duct_Pa_at_0p5']*(Q/0.5)**2
    return (dp+duct)*Q/CT['fan_eff']

def nfix(g): return max(1, int(CT['stack']/(g+CT['plate_t'])))

def fixed_point(g, L, Q, need):
    """Fixed contactor with a bypass damper: send the smallest share of air through the contactor that meets the need."""
    n = nfix(g)
    e1, dp1, u1, _ = contactor(g, L, Q, n)
    if e1 < need or u1 > CT['vmax']:
        return None
    lo, hi = 0.01, 1.0
    for _ in range(30):
        s = 0.5*(lo+hi)
        if s*contactor(g, L, Q*s, n)[0] >= need: hi = s
        else: lo = s
    e, dp, u, _ = contactor(g, L, Q*hi, n)
    return fan_W(Q, dp)

def switched_point(gs, L, Q, need, n):
    best = None
    for g in gs:
        e, dp, u, _ = contactor(g, L, Q, n)
        if e < need or u > CT['vmax']: continue
        lo, hi = 0.01, 1.0
        for _ in range(30):
            s = 0.5*(lo+hi)
            if s*contactor(g, L, Q*s, n)[0] >= need: hi = s
            else: lo = s
        p = fan_W(Q, contactor(g, L, Q*hi, n)[1])
        if best is None or p < best[0]: best = (p, g)
    return best

GAPS_C = [x*MM for x in (1.5, 2, 2.5, 3, 3.5, 4, 5, 6, 7, 8, 10, 12)]
LENS = (0.2, 0.3, 0.4, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0)
DUTIES = {
 'mixed_day': [(0.5, 0.8, 0.2), (0.5, 0.5, 0.3), (0.3, 0.7, 0.2), (0.3, 0.3, 0.3)],
 'humid_and_dry': [(0.5, 0.9, 0.25), (0.5, 0.2, 0.75)],
 'constant_air_varying_dryness': [(0.4, 0.9, 0.2), (0.4, 0.6, 0.4), (0.4, 0.3, 0.4)],
 'varying_air_constant_dryness': [(0.5, 0.7, 0.2), (0.3, 0.7, 0.4), (0.15, 0.7, 0.4)],
 'peak_drying_at_low_air': [(0.2, 0.95, 0.3), (0.5, 0.4, 0.7)],
 'peak_drying_at_high_air': [(0.5, 0.9, 0.3), (0.2, 0.4, 0.7)],
}

def contactor_case(duty_, duct=50.0, vmax=3.0, wet=0.8, lens=None):
    lens = lens or LENS
    CT.update(duct_Pa_at_0p5=duct, vmax=vmax, wet=wet)
    fx = None
    for g in GAPS_C:
        for L in lens:
            ps = [fixed_point(g, L, Q, e) for Q, e, _ in duty_]
            if any(p is None for p in ps): continue
            tot = sum(p*s for p, (_, _, s) in zip(ps, duty_))
            if fx is None or tot < fx[0]: fx = (tot, g, L)
    sw = None; sw2 = None
    for gm in GAPS_C:
        n = nfix(gm)
        lv = [g for g in GAPS_C if g <= gm]
        for L in lens:
            ps = [switched_point(lv, L, Q, e, n) for Q, e, _ in duty_]
            if any(p is None for p in ps): continue
            tot = sum(p[0]*s for p, (_, _, s) in zip(ps, duty_))
            if sw is None or tot < sw[0]: sw = (tot, gm, L, [p[1]*1e3 for p in ps])
            for gt in lv[:-1]:
                ps2 = [switched_point([gt, gm], L, Q, e, n) for Q, e, _ in duty_]
                if any(p is None for p in ps2): continue
                t2 = sum(p[0]*s for p, (_, _, s) in zip(ps2, duty_))
                if sw2 is None or t2 < sw2[0]: sw2 = (t2, gt, gm, L)
    # fixed contactor without bypass
    nb = None
    for g in GAPS_C:
        for L in lens:
            tot = 0
            for Q, e, s in duty_:
                ee, dp, u, _ = contactor(g, L, Q, nfix(g))
                if ee < e or u > vmax: tot = None; break
                tot += s*fan_W(Q, dp)
            if tot is not None and (nb is None or tot < nb): nb = tot
    if fx is None or sw is None: return None
    return dict(fixed_with_bypass_W=fx[0], fixed_gap_mm=fx[1]*1e3, fixed_L=fx[2], fixed_no_bypass_W=nb,
                comb_switched_W=sw[0], comb_max_gap_mm=sw[1]*1e3, comb_L=sw[2], comb_states_mm=sw[3],
                two_state_W=sw2[0], two_state_gaps_mm=[sw2[1]*1e3, sw2[2]*1e3],
                comb_vs_fixed_pct=100*(sw[0]/fx[0]-1), two_state_vs_fixed_pct=100*(sw2[0]/fx[0]-1),
                breakeven_actuator_W=fx[0]-sw[0])

cc = {k: contactor_case(v) for k, v in DUTIES.items()}
cc['mixed_day_no_duct'] = contactor_case(DUTIES['mixed_day'], duct=0.0)
cc['humid_and_dry_no_duct'] = contactor_case(DUTIES['humid_and_dry'], duct=0.0)
cc['mixed_day_vmax5'] = contactor_case(DUTIES['mixed_day'], vmax=5.0)
cc['mixed_day_wet0.6'] = contactor_case(DUTIES['mixed_day'], wet=0.6)
# reading where the stack height stays fixed and the number of channels changes with the gap
def contactor_count(duty_, lens=LENS):
    fx = contactor_case(duty_, lens=lens)
    if fx is None: return None
    best = None
    for L in lens:
        tot = 0.0; st = []
        for Q, e, s in duty_:
            c = [(fixed_point(g, L, Q, e), g) for g in GAPS_C]
            c = [x for x in c if x[0] is not None]
            if not c: tot = None; break
            p, g = min(c); tot += s*p; st.append(g*1e3)
        if tot is not None and (best is None or tot < best[0]): best = (tot, L, st)
    return dict(fixed_W=fx['fixed_with_bypass_W'], variable_count_W=best[0], L=best[1], states_mm=best[2], vs_fixed_pct=100*(best[0]/fx['fixed_with_bypass_W']-1))
for k in ('mixed_day', 'humid_and_dry', 'constant_air_varying_dryness', 'peak_drying_at_low_air', 'peak_drying_at_high_air'):
    cc[f'{k}_variable_channel_count'] = contactor_count(DUTIES[k])
    cc[f'{k}_up_to_1m'] = contactor_case(DUTIES[k], lens=LENS[:6])
    cc[f'{k}_up_to_1m_variable_channel_count'] = contactor_count(DUTIES[k], LENS[:6])
OUT['salt_liquid_contactor'] = cc
CT.update(duct_Pa_at_0p5=50.0, vmax=3.0, wet=0.8)

# job defined by moisture removed: airflow is free, and the contactor must remove a set amount
def removal_point(g, L, n, need):
    lo, hi = 1e-3, 5.0
    if contactor(g, L, hi, n)[0]*hi < need: return None
    for _ in range(35):
        Q = math.sqrt(lo*hi)
        if contactor(g, L, Q, n)[0]*Q < need: lo = Q
        else: hi = Q
    e, dp, u, _ = contactor(g, L, hi, n)
    return None if u > CT['vmax'] else fan_W(hi, dp)
rem = {}
for name, dd in (('removal_duty', [(0.3, 0.2), (0.2, 0.4), (0.1, 0.4)]), ('removal_wide_swing', [(0.3, 0.2), (0.05, 0.8)])):
    fx = None; sw = None; vc = None
    for L in LENS:
        for g in GAPS_C:
            ps = [removal_point(g, L, nfix(g), q) for q, _ in dd]
            if None in ps: continue
            t_ = sum(p*s for p, (_, s) in zip(ps, dd))
            if fx is None or t_ < fx: fx = t_
        for gm in GAPS_C:
            n = nfix(gm); t_ = 0
            for q, s in dd:
                c = [p for p in (removal_point(g, L, n, q) for g in GAPS_C if g <= gm) if p is not None]
                if not c: t_ = None; break
                t_ += s*min(c)
            if t_ is not None and (sw is None or t_ < sw): sw = t_
        t_ = 0
        for q, s in dd:
            c = [p for p in (removal_point(g, L, nfix(g), q) for g in GAPS_C) if p is not None]
            if not c: t_ = None; break
            t_ += s*min(c)
        if t_ is not None and (vc is None or t_ < vc): vc = t_
    rem[name] = dict(fixed_W=fx, switched_fixed_count_W=sw, switched_variable_count_W=vc)
OUT['salt_liquid_contactor_removal_job'] = rem

# share of wide and thin channels in parallel at one pressure drop
def mix_share(gt, gw, L, n, share_w, Q):
    nw = max(1, round(n*share_w)); nt = n-nw
    lo, hi = 1e-4, 1-1e-4
    for _ in range(30):
        x = 0.5*(lo+hi)
        if contactor(gw, L, Q*x, nw)[1] < contactor(gt, L, Q*(1-x), nt)[1]: lo = x
        else: hi = x
    ew, dp, _, _ = contactor(gw, L, Q*x, nw); et = contactor(gt, L, Q*(1-x), nt)[0]
    return x*ew+(1-x)*et, dp
OUT['contactor_mixed_share'] = {f'wide_share_{s}': dict(zip(('effectiveness', 'dp_Pa'), mix_share(3e-3, 6e-3, 0.5, 60, s, 0.3))) for s in (0.1, 0.25, 0.5, 0.75, 0.9)}

# ------------------------------------------------------------ material mode: powder bed re-texturing
mm = {}
# self-filling: a groove collects loose material from its sloped sides
for ang in (30, 35):
    for w, d in ((5e-3, 3e-3), (10e-3, 5e-3), (2e-3, 1e-3)):
        # volume per metre a groove can hold below the repose slope
        cap = w*d - min(d, w/2*math.tan(math.radians(ang)))*w/2
        mm[f'groove_capacity_cm3_per_m_w{w*1e3:.0f}_d{d*1e3:.0f}_repose{ang}'] = cap*1e6
# heat-spreading surface re-formed in a phase-change or powder layer: area gain from grooves
for pitch, depth in ((2e-3, 1e-3), (1e-3, 1e-3), (0.5e-3, 1e-3), (5e-3, 5e-3)):
    mm[f'surface_area_ratio_pitch{pitch*1e3}_depth{depth*1e3}'] = 1+2*depth/pitch
# rebuild rate with several shapers
for tau in (0.5, 0.2, 0.05):
    mm[f'rebuilds_per_turn_fill_time_{tau}'] = {str(k): k*(1-math.exp(-1/(k*tau))) for k in (1, 2, 4, 6, 8, 16)}
# shaper drive power for a rotating bed
for depth in (2e-3, 5e-3, 10e-3):
    Fd = 0.5*1600*9.81*depth**2*3.0*0.3
    mm[f'shaper_drive_W_depth{depth*1e3:.0f}mm_0.1mps'] = Fd*0.1
# comb pin matching error
mm['comb_mean_error_fraction_of_range'] = {str(k): 0.25/(k-1) for k in (2, 4, 8, 16)}
OUT['material_mode'] = mm

# ------------------------------------------------------------ path mode: conveyor and transport
pm = {}
# A conveyor of fixed total width W split into lanes. Items of width w need a lane at least w wide.
# Throughput = number of lanes * speed / item pitch. Wide lanes for large items, thin lanes for small items.
def conveyor(W, mix, switched):
    """mix: list of (item width, share of time)."""
    if not switched:
        wmax = max(w for w, _ in mix); n = int(W/wmax)
        return sum(s*n for _, s in mix)
    return sum(s*int(W/w) for w, s in mix)
for name, mix in (('two_sizes_2to1', [(0.1, 0.5), (0.2, 0.5)]), ('two_sizes_3to1', [(0.1, 0.5), (0.3, 0.5)]), ('three_sizes', [(0.1, 0.4), (0.15, 0.3), (0.25, 0.3)])):
    a = conveyor(1.0, mix, False); b = conveyor(1.0, mix, True)
    pm[f'conveyor_{name}'] = dict(fixed_lanes_avg=a, switched_lanes_avg=b, gain_pct=100*(b/a-1))
# surge capacity with a buffer: queueing. Arrivals burst above the thin capacity.
rng = np.random.default_rng(1)
def queue_sim(cap_thin, cap_wide, policy, steps=20000, burst=0.1):
    q = 0.0; wait = 0.0; wide_t = 0
    r = np.random.default_rng(2)
    for i in range(steps):
        arr = r.poisson(cap_thin*0.7 if r.random() > burst else cap_thin*2.5)
        q += arr
        if policy == 'thin': c = cap_thin
        elif policy == 'wide': c = cap_wide; wide_t += 1
        else:
            c = cap_wide if q > cap_thin*1.5 else cap_thin; wide_t += c == cap_wide
        q = max(0.0, q-c); wait += q
    return dict(mean_queue=wait/steps, share_time_wide=wide_t/steps)
pm['surge_queue'] = {p: queue_sim(10, 20, p) for p in ('thin', 'wide', 'switched')}
# charge or power path: conductor resistance per length scales inversely with width
pm['power_path'] = {f'width_ratio_{r}': dict(resistance_ratio_wide_over_thin=1/r, paths_per_width_thin_over_wide=r) for r in (2, 3)}
# optical lane
for w in (0.5e-3, 1e-3, 2e-3):
    th = math.radians(5); bounces = 0.1/(w/math.tan(th))
    pm[f'optical_lane_{w*1e3}mm'] = dict(bounces_per_0p1m=bounces, transmission_at_0p99_reflectance=0.99**bounces)
# wave cutoff
pm['acoustic_cutoff_Hz'] = {f'{w}mm': 343/(2*w*1e-3) for w in (10, 20, 30)}
pm['shear_thinning_flow_ratio'] = {f'n{n}_r{r}': r**(2+1/n) for n in (1.0, 0.5, 0.3) for r in (2, 3)}
OUT['path_mode'] = pm

# ------------------------------------------------------------ field-formed lanes in magnetic powder
ff = {}
# force on a magnetite grain relative to its weight: chi*B*dB/dx/(mu0*rho*g)
for B, grad in ((0.05, 1.0), (0.1, 5.0), (0.3, 10.0)):
    ff[f'magnetite_force_over_weight_B{B}_grad{grad}'] = 1.0*B*grad/(4e-7*math.pi*5200*9.81)
ff['quartz_BdB_needed_T2_per_m'] = 2650*9.81*4e-7*math.pi/1.4e-5
OUT['field_formed_powder'] = ff

# ------------------------------------------------------------ gel as a valve
gel = {}
def bq(h, G, mu, ty):
    phi = 2*ty/(G*h)
    return 0.0 if phi >= 1 else h**3*G/(12*mu)*(1-1.5*phi+0.5*phi**3)
for ty in (5, 20, 50):
    for r in (2, 3):
        h = 0.25e-3; G = 2*ty/h*0.99
        gel[f'yield{ty}_ratio{r}_wide_flow_ml_per_min_per_cm'] = bq(h*r, G, 0.02, ty)*0.01*6e7
OUT['gel_switch'] = gel

json.dump(dict(LI, contactor=CT, shared=INP), open(os.path.join(HERE, 'inputs.json'), 'w'), indent=1)
json.dump(OUT, open(os.path.join(HERE, 'results.json'), 'w'), indent=1, default=float)
print('done')

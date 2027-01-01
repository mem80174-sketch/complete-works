"""Self-refilling lanes: tests of each kept version.
Run: python3 -P test_lanes.py  (writes inputs.json and results.json beside this file)"""
import json, math, os, sys, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'common'))
from coolant import *
from layered import layered
from compare import *

F = FLUIDS['PG25_35C']
LI = dict(
  coolant='PG25_35C', peak_W=1000.0, max_rise_K=20.0,
  duty=[(0.2, 0.25), (0.4, 0.30), (0.6, 0.25), (0.8, 0.12), (1.0, 0.08)],
  gap_ratios=[1.25, 2.0, 3.0], seal_clearance_m=0.02e-3, actuator_W=0.05,
  min_flow_lpm=0.0, gel_yield_Pa=20.0, gel_plastic_visc=0.02, ferrofluid_visc_factor=3.0,
)
OUT = {}

# ---------- validation and sanity ----------
def slot_q(h, G, mu): return h**3*G/(12*mu)
def bingham_q(h, G, mu, ty):
    phi = 2*ty/(G*h)
    if phi >= 1: return 0.0
    return slot_q(h, G, mu)*(1-1.5*phi+0.5*phi**3)
val = {}
val['newtonian_ratio_2x'] = round(slot_q(2, 1, 1)/slot_q(1, 1, 1), 4)
# draft check: thin plug fraction 0.5, ratio 2
G = 4.0; ty = 1.0  # phi thin = 2*1/(4*1)=0.5
val['bingham_ratio_2x_phi0.5'] = round(bingham_q(2, G, 1, ty)/bingham_q(1, G, 1, ty), 2)
val['bingham_ratio_2x_phi0.9'] = round(bingham_q(2, 2/0.9, 1, 1)/bingham_q(1, 2/0.9, 1, 1), 1)
val['bingham_zero_yield_equals_newtonian'] = abs(bingham_q(1, 1, 1, 0)-slot_q(1, 1, 1)) < 1e-12
# channel() against parallel-plate limit
h_, dp_, Re_, Dh_ = channel(F, 0.1e-3, 0.1, 0.05, 0.01, KcKe=0.0)
val['channel_vs_parallel_plates_dp_ratio'] = round(dp_/(12*F['mu']*0.05*0.01/0.1e-3**2), 3)
OUT['validation'] = val

# ---------- coolant mode ----------
# A switched channel: the moving wall changes the channel gap g. Two physical readings:
#  (a) slot lanes: coolant flows in a flat gap between the heat-exchange body and the moving wall (the draft's parallel-plate reading)
#  (b) fin lanes: the moving insert changes the gap between fins (most favourable reading for the lanes)
def slot_plate(f, g, Q, clear=0.0, hmul=1.0, fmul=1.0, n=2):
    """Flat slot of gap g over the footprint, centre-fed split flow (n=2). Heated on one side."""
    L = S/n; Qs = Q/n; u = Qs/(g*S)
    Dh = 2*g; Re = f['rho']*u*Dh/f['mu']
    Gz = Dh*Re*Pr(f)/L
    Nu = 4.86 + 0.03*Gz/(1+0.016*Gz**(2/3))   # parallel plates, one side heated (Shah and London)
    h = hmul*Nu*f['k']/Dh
    dp = fmul*12*f['mu']*L*u/g**2 + 1.0*0.5*f['rho']*u*u
    mcp = f['rho']*f['cp']*Q
    return dict(R_fluid=1/mcp + 1/(h*A), dp=dp, Re=Re)

def fin_plate(f, g, t, H, Q, clear=0.0, hmul=1.0, fmul=1.0):
    L = S/2; N = max(1, int(S/(g+t)))
    if clear <= 0:
        return layered(f, [(g, t, H, 0.0)], L, S, Q, n_par=2, hmul=hmul, fmul=fmul)
    # seal clearance carries bypass flow at the same pressure drop
    Qs = Q/2
    def flows(dp):
        uf = dp*2*(2*g*H/(g+H))**2/(fmul*rect_fRe_Nu(g/H)[0]*f['mu']*L)
        uc = dp*clear**2/(12*f['mu']*L)
        return uf*N*g*H, uc*clear*S
    lo, hi = 1e-3, 1e7
    for _ in range(50):
        dp = math.sqrt(lo*hi); a, b = flows(dp)
        if a+b < Qs: lo = dp
        else: hi = dp
    a, b = flows(dp)
    r = layered(f, [(g, t, H, 0.0)], L, S, 2*a, n_par=2, hmul=hmul, fmul=fmul)
    r['bypass'] = b/(a+b); return r

QS = np.geomspace(lpm(0.05), lpm(6), 60)
def curve(fn, f=F, loopref=None):
    out = []
    for Q in QS:
        r = fn(Q); p = syspt(f, r, Q, loopref=loopref)
        out.append((p['R'], p['P_el'], Q, p['dp_block']))
    return np.array(out)

def power_for(cv, Rneed, qmin=0.0):
    """Least pump power on this curve that gives R <= Rneed."""
    R, P, Q = cv[:, 0], cv[:, 1], cv[:, 2]
    ok = np.where((R <= Rneed) & (Q >= qmin))[0]
    if len(ok) == 0: return None
    i = ok[0]
    if i == 0 or Q[i-1] < qmin: return P[i]
    w = (R[i-1]-Rneed)/(R[i-1]-R[i])
    return P[i-1] + w*(P[i]-P[i-1])

def duty_power(cvs, rise=None, duty=None, qmin=0.0, extra=0.0):
    rise = LI['max_rise_K'] if rise is None else rise
    duty = LI['duty'] if duty is None else duty
    tot = 0.0; picks = []
    for frac, share in duty:
        Rneed = rise/(LI['peak_W']*frac)
        c = [(power_for(cv, Rneed, qmin), k) for k, cv in enumerate(cvs)]
        c = [x for x in c if x[0] is not None]
        if not c: return None, None
        p, k = min(c); tot += share*p; picks.append(k)
    return tot+extra, picks

def heat_at_power(cv, P, rise=None):
    rise = LI['max_rise_K'] if rise is None else rise
    """Heat removable at a fixed pump power for the allowed rise."""
    i = np.searchsorted(cv[:, 1], P)
    if i <= 0 or i >= len(cv): return None
    w = (P-cv[i-1, 1])/(cv[i, 1]-cv[i-1, 1]); R = cv[i-1, 0]+w*(cv[i, 0]-cv[i-1, 0])
    return rise/R

GAPS = [0.05e-3, 0.075e-3, 0.1e-3, 0.125e-3, 0.15e-3, 0.2e-3, 0.25e-3, 0.3e-3, 0.4e-3, 0.5e-3, 0.6e-3, 0.8e-3, 1.0e-3, 1.2e-3, 1.5e-3]
FIN = (0.2e-3, 4e-3)
def run_coolant(kind, rise, loopref=None, qmin=0.0, clear=None, act=None, f=F):
    clear = LI['seal_clearance_m'] if clear is None else clear
    act = LI['actuator_W'] if act is None else act
    if kind == 'slot':
        base = {g: curve(lambda Q, g=g: slot_plate(f, g, Q), f, loopref) for g in GAPS}
        lane = base  # a slot's moving wall is the channel wall itself; no separate bypass
    else:
        t, H = FIN
        base = {g: curve(lambda Q, g=g: fin_plate(f, g, t, H, Q), f, loopref) for g in GAPS}
        lane = {g: curve(lambda Q, g=g: fin_plate(f, g, t, H, Q, clear), f, loopref) for g in GAPS}
    fixed = [(duty_power([cv], rise, qmin=qmin)[0], g) for g, cv in base.items()]
    fixed = [x for x in fixed if x[0] is not None]
    if not fixed: return None
    fb, fg = min(fixed)
    res = dict(fixed_best_W=round(fb, 4), fixed_gap_mm=fg*1e3)
    for ratio in LI['gap_ratios']:
        best = None
        for g in GAPS:
            gw = min(GAPS, key=lambda x: abs(x-g*ratio))
            if gw <= g or abs(gw/(g*ratio)-1) > 0.15: continue
            p, picks = duty_power([lane[g], lane[gw]], rise, qmin=qmin, extra=act)
            if p is not None and (best is None or p < best[0]): best = (p, g, gw, picks)
        if best:
            res[f'two_state_ratio_{ratio}'] = dict(W=round(best[0], 4), thin_mm=best[1]*1e3, wide_mm=best[2]*1e3,
                states=['wide' if k else 'thin' for k in best[3]], vs_fixed_pct=round(100*(best[0]/fb-1), 1))
    # comb pins: many levels (all gaps), the upper bound of any switched gap
    p, picks = duty_power([lane[g] for g in GAPS], rise, qmin=qmin, extra=act)
    res['comb_pins_all_levels'] = dict(W=round(p, 4), gaps_mm=[GAPS[k]*1e3 for k in picks], vs_fixed_pct=round(100*(p/fb-1), 1))
    p0, _ = duty_power([base[g] for g in GAPS], rise, qmin=qmin)
    res['ideal_free_switching_W'] = round(p0, 4)
    res['ideal_free_switching_vs_fixed_pct'] = round(100*(p0/fb-1), 1)
    pc, _ = duty_power([lane[g] for g in GAPS], rise, qmin=qmin)
    res['comb_pins_pump_only_W'] = round(pc, 5)
    res['breakeven_actuator_W'] = round(fb-pc, 5)
    # heat removed at equal pump power
    hh = {}
    for P in (0.25, 0.5, 1.0, 2.0, 4.0):
        hfix = heat_at_power(base[fg], P, rise)
        cand = [x for x in (heat_at_power(lane[g], P, rise) for g in GAPS) if x is not None]
        if hfix is None or not cand: continue
        hl = max(cand)
        hh[f'{P}W'] = dict(fixed_W_heat=round(hfix), switched_W_heat=round(hl))
    res['heat_removed_at_equal_pump_power'] = hh
    return res

cm = {}
for kind in ('slot', 'fin'):
    for rise in ((40.0, 60.0) if kind == 'slot' else (15.0, 20.0, 30.0)):
        cm[f'{kind}_rise{int(rise)}K'] = run_coolant(kind, rise)
cm['fin_rise20K_no_clearance_no_actuator'] = run_coolant('fin', 20.0, clear=0.0, act=0.0)
cm['fin_rise20K_loop3kPa'] = run_coolant('fin', 20.0, loopref=3000.0)
cm['fin_rise20K_min_flow_0.5lpm'] = run_coolant('fin', 20.0, qmin=lpm(0.5))
cm['fin_rise20K_water'] = run_coolant('fin', 20.0, f=FLUIDS['water_35C'])
cm['fin_rise20K_loop0.5kPa'] = run_coolant('fin', 20.0, loopref=500.0)
# heavier job: 2 kW peak
LI['peak_W'] = 2000.0
cm['fin_2kW_rise25K'] = run_coolant('fin', 25.0)
LI['peak_W'] = 1000.0
# strongest fixed baseline: optimise fin thickness and height too
bestf = None
for t in (0.1e-3, 0.15e-3, 0.2e-3):
    for H in (2e-3, 3e-3, 4e-3, 5e-3, 7e-3):
        for g in (0.1e-3, 0.15e-3, 0.2e-3, 0.25e-3, 0.3e-3):
            pw, _ = duty_power([curve(lambda Q, g=g, t=t, H=H: fin_plate(F, g, t, H, Q))], 20.0)
            if pw is not None and (bestf is None or pw < bestf[0]): bestf = (pw, g, t, H)
cm['fin_rise20K_fully_optimised_fixed'] = dict(W=round(bestf[0], 5), geo_mm=[round(x*1e3, 3) for x in bestf[1:]])
# same optimised fin thickness and height for the switched lanes
FIN = (bestf[2], bestf[3])
cm['fin_rise20K_at_optimised_fin'] = run_coolant('fin', 20.0)
FIN = (0.2e-3, 4e-3)
OUT['coolant_mode'] = cm

# Per-lane control over a moving hot spot: half the plate carries 80% of the heat.
# Fixed plate: one gap everywhere. Lanes: each half picks its own gap. Both halves share one pressure drop.
def halves(g1, g2, Q, split_heat=(0.8, 0.2), throttle=0.0, spread=0.0):
    """Two halves of one plate at a shared pressure drop. throttle: extra pressure loss of a valve on the cool half.
    spread: share of the hot half's excess heat that crosses through the base into the cool half."""
    t, H = FIN; W2 = S/2; L = S/2
    h1 = split_heat[0] - spread*(split_heat[0]-0.5); h2 = 1-h1
    def dpf(g, q): N = int(W2/(g+t)); return channel(F, g, H, L, q/(N*g*H))[1]
    lo, hi = 1e-4, 1-1e-4
    for _ in range(40):
        x = 0.5*(lo+hi)
        if dpf(g1, Q/2*x) < dpf(g2, Q/2*(1-x))*(1+throttle): lo = x
        else: hi = x
    out = []
    for g, xx, hs_ in ((g1, x, h1), (g2, 1-x, h2)):
        r = layered(F, [(g, t, H, 0.0)], L, W2, Q*xx, n_par=2)
        out.append(hs_*(r['R_fluid'] + INP['tim_m2KW']/(A/2) + INP['base_t_m']/(390*A/2)))
    dp = dpf(g1, Q/2*x)
    return max(out), (dp+loop_dp(Q, F))*Q/INP['pump_eff']
def hs_power(g1, g2, Rneed=0.02, **kw):
    lo, hi = lpm(0.05), lpm(10)
    if halves(g1, g2, hi, **kw)[0] > Rneed: return 1e9
    for _ in range(22):
        Q = math.sqrt(lo*hi)
        if halves(g1, g2, Q, **kw)[0] > Rneed: lo = Q
        else: hi = Q
    return halves(g1, g2, hi, **kw)[1]
hg = [0.075e-3, 0.1e-3, 0.125e-3, 0.15e-3, 0.2e-3, 0.25e-3, 0.3e-3, 0.4e-3]
hs = {}
for hot, spread in ((0.8, 0.0), (0.7, 0.0), (0.6, 0.0), (0.8, 0.3), (0.8, 0.6)):
    kw = dict(split_heat=(hot, 1-hot), spread=spread)
    fx = min((hs_power(g, g, **kw), g) for g in hg)
    sw = min((hs_power(a_, b_, **kw), a_, b_) for a_ in hg for b_ in hg)
    vl = min((hs_power(g, g, throttle=th, **kw), g, th) for g in hg for th in (0.5, 1, 2, 4, 8, 16))
    hs[f'hot_share_{hot}_spread_{spread}'] = dict(fixed_uniform_W=round(fx[0], 4), fixed_gap_mm=fx[1]*1e3,
        per_lane_W=round(sw[0], 4), hot_gap_mm=sw[1]*1e3, cool_gap_mm=sw[2]*1e3,
        fixed_plus_zone_valve_W=round(vl[0], 4), valve_gap_mm=vl[1]*1e3,
        per_lane_vs_uniform_pct=round(100*(sw[0]/fx[0]-1), 1), per_lane_vs_valve_pct=round(100*(sw[0]/vl[0]-1), 1))
OUT['moving_hot_spot'] = hs

# Valve-controlled bypass alternative: a fixed plate plus a bypass valve cannot beat the variable-speed pump
# for a single plate, because bypassing only adds flow that does no cooling. Recorded as a check.
OUT['valve_bypass_note'] = 'For one plate a bypass valve only adds flow that does no cooling, so the variable-speed pump is the stronger baseline.'

# ---------- filed two-block shaper ----------
# Upstream smooth wide zone and downstream notched thin zone in series, translated to widen or narrow.
def two_block(f, g, Q, hm, fm, clear):
    t, H = FIN; N = int(S/(g+t)); L = S/2
    u = Q/2/(N*g*H)
    h1, d1, Re, _ = channel(f, g*1.5, H, L/2, u/1.5, 0.5)
    h2, d2, _, _ = channel(f, g, H, L/2, u, 0.5, hm, fm)
    heff = 0.5*(h1*fin_eta(h1, 390, t, H) + h2*fin_eta(h2, 390, t, H))
    Ae = N*L*(g+2*H)*2; mcp = f['rho']*f['cp']*Q*(1 - min(0.5, clear/g*0.05))
    return dict(R_fluid=1/mcp + 1/(heff*Ae), dp=d1+d2, Re=Re)
def plain_series(f, g, Q):
    t, H = FIN; N = int(S/(g+t)); L = S/2; u = Q/2/(N*g*H)
    h, d, Re, _ = channel(f, g, H, L, u)
    Ae = N*L*(g+2*H)*2; mcp = f['rho']*f['cp']*Q
    return dict(R_fluid=1/mcp + 1/(h*fin_eta(h, 390, t, H)*Ae), dp=d, Re=Re)
tb = {}
fixed_s = min(x for x in (duty_power([curve(lambda Q, g=g: plain_series(F, g, Q))])[0] for g in GAPS) if x is not None)
tb['fixed_plain_same_model_W'] = round(fixed_s, 4)
def tb_power(hm, fm):
    cvs = [curve(lambda Q, g=g: two_block(F, g, Q, hm, fm, LI['seal_clearance_m'])) for g in GAPS]
    best = None
    for i, g in enumerate(GAPS):
        j = min(range(len(GAPS)), key=lambda k: abs(GAPS[k]-2*g))
        if j == i: continue
        p, _ = duty_power([cvs[i], cvs[j]], extra=LI['actuator_W'])
        if p is not None and (best is None or p < best): best = p
    return best
for hm, fm in ((1.0, 1.0), (1.5, 1.5), (2.0, 2.0), (2.0, 3.0)):
    p = tb_power(hm, fm); tb[f'notch_h{hm}_f{fm}_W'] = None if p is None else round(p, 4)
def tb_power0(hm, fm):
    v = tb_power(hm, fm); return None if v is None else v-LI['actuator_W']
tb['notch_h1.0_f1.0_pump_only_W'] = round(tb_power0(1.0, 1.0), 5)
for fm in (1.0, 1.5, 2.0):
    tb[f'breakeven_notch_h_multiplier_no_actuator_f{fm}'] = breakeven(lambda m, fm=fm: tb_power0(m, fm), fixed_s, lo=0.8, hi=8, n=9)
for fm in (1.0, 1.5, 2.0):
    tb[f'breakeven_notch_h_multiplier_f{fm}'] = breakeven(lambda m, fm=fm: tb_power(m, fm), fixed_s, lo=0.8, hi=8, n=9)
OUT['filed_two_block'] = tb

# ---------- gel lanes ----------
gel = {}
ty = LI['gel_yield_Pa']; mu_g = LI['gel_plastic_visc']
def gel_dp(h, q_per_w, L, mu, ty):
    lo, hi = 2*ty/h*1.0000001, 1e9
    for _ in range(100):
        G = math.sqrt(lo*hi)
        if bingham_q(h, G, mu, ty) < q_per_w: lo = G
        else: hi = G
    return G*L
rows = {}
for ty_ in (0.0, 5.0, 20.0, 50.0):
    for mu_ in (F['mu'], 0.005, 0.02):
        q = lpm(1.0)/2/S
        dpg = gel_dp(0.5e-3, q, S/2, mu_, ty_) if ty_ > 0 else 12*mu_*q*S/2/0.5e-3**3
        rows[f'yield{ty_}Pa_visc{mu_*1e3:.2f}mPas'] = round(dpg)
gel['slot_dp_Pa_0.5mm_1lpm'] = rows
gel['water_glycol_same_slot_dp_Pa'] = rows[f'yield0.0Pa_visc{F["mu"]*1e3:.2f}mPas']
# thermal: gel with water-like k and cp but higher viscosity
gf = dict(F, mu=mu_g)
g1 = best_at_power(gf, single(gf, True), [(g, 0.2e-3, H) for g in (0.2e-3, 0.3e-3, 0.5e-3, 0.8e-3) for H in (3e-3, 5e-3, 8e-3)], 2.0)
g0 = best_at_power(F, single(F, True), [(g, 0.2e-3, H) for g in (0.2e-3, 0.3e-3, 0.5e-3, 0.8e-3) for H in (3e-3, 5e-3, 8e-3)], 2.0)
gel['R_at_2W_gel_viscosity_only'] = round(g1['R'], 5); gel['R_at_2W_PG25'] = round(g0['R'], 5)
# stop/flow switching window: thin lane stops while wide lane flows
gel['switching_window'] = {f'ratio_{r}': dict(thin_stop_below_gradient_Pa_per_m=round(2*ty/0.25e-3), wide_stop_below_gradient_Pa_per_m=round(2*ty/(0.25e-3*r))) for r in (1.25, 2.0, 3.0)}
OUT['gel_lanes'] = gel

# ---------- field-formed lanes ----------
ff = {}
# magnetic pressure needed to hold a lane wall against coolant pressure
for B in (0.1, 0.3, 0.5, 1.0):
    ff[f'max_magnetic_pressure_Pa_at_{B}T'] = round(B**2/(2*4e-7*math.pi))
# ferrofluid normal-field pressure: mu0*M*H, M about 30 kA/m for a typical ferrofluid
ff['ferrofluid_pressure_Pa_M30kA_B0.3T'] = round(30e3*0.3)
ff['electrostatic_pressure_Pa_1MV_per_m_eps80'] = round(0.5*80*8.854e-12*1e6**2)
fe = dict(F, mu=F['mu']*LI['ferrofluid_visc_factor'], k=F['k']*1.1)
f1 = best_at_power(fe, single(fe, True), [(g, 0.2e-3, H) for g in (0.2e-3, 0.3e-3, 0.5e-3) for H in (3e-3, 5e-3, 8e-3)], 2.0)
ff['R_at_2W_ferrofluid'] = round(f1['R'], 5); ff['R_at_2W_PG25'] = round(g0['R'], 5)
OUT['field_formed'] = ff

# ---------- material mode refill ----------
mm = {}
# granular refill: time for grains to fall into a groove of depth d, and flow through a gap (Beverloo)
for d in (1e-3, 5e-3, 20e-3):
    mm[f'free_fall_time_ms_depth_{int(d*1e3)}mm'] = round(1000*math.sqrt(2*d/9.81), 1)
# Beverloo discharge through an opening of width w for grains of size s
def beverloo(w, s, L=0.1, rho=1600):
    return 0.58*rho*math.sqrt(9.81)*L*max(w-1.4*s, 0)**1.5
mm['refill_kg_per_s_per_0.1m'] = {f'w{w}mm_grain{s}mm': round(beverloo(w/1e3, s/1e3), 4) for w, s in ((2, 0.5), (5, 0.5), (10, 0.5), (1, 0.5), (5, 1.0))}
# shaping drag: force to push a shaper through a granular bed
for depth in (2e-3, 5e-3, 10e-3):
    Fdrag = 0.5*1600*9.81*depth**2*3.0*0.3  # passive earth pressure over 0.3 m width, Kp about 3
    mm[f'shaping_force_N_depth_{int(depth*1e3)}mm_0.3m_wide'] = round(Fdrag, 3)
OUT['material_mode'] = mm

# ---------- path mode ----------
pm = {}
# optical lane: bounce spacing w/tan(theta); loss per unit length scales as 1/w
pm['optical_bounce_spacing_ratio_wide_over_thin_2x'] = 2.0
pm['optical_wall_loss_ratio_thin_over_wide_2x'] = 2.0
# data lanes: a switched link vs dynamic link width (PCIe dynamic link width is public)
pm['data_lane_note'] = 'Dynamic link width and rate scaling (for example PCIe) already switch data capacity electrically with no moving part.'
OUT['path_mode'] = pm

# ---------- multi-lane flow network (riblets, ram, tree) ----------
nw = {}
D_ = 0.2; v = 2.0; mu = 1e-3; rho = 1000
Re = rho*v*D_/mu; fd = 0.316/Re**0.25 if Re < 1e5 else 0.0032+0.221/Re**0.237
ut = v*math.sqrt(fd/8)
nw['pipe_0.2m_2ms'] = dict(Re=round(Re), riblet_spacing_um_at_splus15=round(15*mu/rho/ut*1e6, 1))
for vv in (0.5, 1.0, 2.0, 3.0):
    Re = rho*vv*D_/mu; fd = 0.316/Re**0.25 if Re < 1e5 else 0.0032+0.221/Re**0.237
    nw[f'spacing_um_at_{vv}ms'] = round(15*mu/rho/(vv*math.sqrt(fd/8))*1e6, 1)
# ram: delivered flow = efficiency * drive flow * fall/lift
nw['ram_L_per_day'] = {f'drive{q}Lps_fall{h}m_lift{H}m': round(0.6*q*h/H*86400) for q, h, H in ((1, 2, 10), (5, 3, 15), (10, 5, 20))}
OUT['flow_network'] = nw

# ---------- cost ----------
OUT['energy_value'] = dict(usd_per_W_year=round(8.766*INP['electricity_usd_per_kWh'], 3))
json.dump(dict(LI, shared=INP), open(os.path.join(HERE, 'inputs.json'), 'w'), indent=1)
json.dump(OUT, open(os.path.join(HERE, 'results.json'), 'w'), indent=1)
print('done')

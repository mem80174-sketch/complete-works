"""Liquid cooling fin block, part 1: the filed single-shape block against skived copper cold plates.
Run: python3 -P fin_part1.py   (writes inputs.json and results_part1.json beside this file)"""
import json, math, os, sys, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'common'))
from coolant import *
from layered import layered
from compare import *

def plate_fin_block(f, g, t, H, L, W, Q, kf=390.0, KcKe=1.0, n_par=1, hmul=1.0, fmul=1.0, **kw):
    r = layered(f, [(g, t, H, 0.0)], L, W, Q, kf=kf, n_par=n_par, KcKe=KcKe, hmul=hmul, fmul=fmul)
    r['N'] = int(W/(g+t)); return r

HALL = (1.5e-3, 2e-3, 3e-3, 4e-3, 5e-3, 7e-3, 10e-3, 15e-3, 25e-3, 40e-3, 60e-3, 100e-3)
def grid(gmin=0.2e-3, gmax=1.5e-3, Hcap=None, tmin=None):
    """Skived 0.05-0.1 mm fins 3-7 mm tall (Ebullient Insights, 'The skinny on skived cold plates');
    mainstream skived 0.2-0.6 mm fins up to about 25 mm (MES Inc. comparison table)."""
    tmin = gmin if tmin is None else tmin
    gs = [g for g in (0.05e-3, 0.075e-3, 0.1e-3, 0.125e-3, 0.15e-3, 0.2e-3, 0.25e-3, 0.3e-3, 0.4e-3, 0.5e-3, 0.7e-3, 1.0e-3, 1.5e-3) if gmin-1e-9 <= g <= gmax+1e-9]
    ts = [t for t in (0.05e-3, 0.075e-3, 0.1e-3, 0.15e-3, 0.2e-3, 0.3e-3, 0.4e-3, 0.6e-3) if t >= tmin-1e-9]
    return [(g, t, H) for g, t in itertools.product(gs, ts) for H in HALL if H <= Hcap(g, t)+1e-9]
def cap_market(g, t): return 7e-3 if min(g, t) < 0.2e-3 else 25e-3
def cap_filed(g, t): return 100e-3

OUT = {}
PG = FLUIDS['PG25_35C']; WA = FLUIDS['water_35C']; DI = FLUIDS['fluoro_dielectric_25C']
GB = grid(0.05e-3, Hcap=cap_market)
GM = grid(0.2e-3, Hcap=cap_market)
GF = grid(0.2e-3, Hcap=cap_filed)
CASES = {
 'baseline_PG25_skived_to_0.05mm_split': (PG, GB, True),
 'baseline_PG25_0.2mm_split': (PG, GM, True),
 'filed_PG25_0.2mm_endtoend': (PG, GF, False),
 'filed_PG25_0.2mm_with_split': (PG, GF, True),
 'baseline_water_skived_to_0.05mm_split': (WA, GB, True),
 'baseline_water_0.2mm_split': (WA, GM, True),
 'filed_water_0.2mm_endtoend': (WA, GF, False),
 'filed_water_0.2mm_with_split': (WA, GF, True),
}
sec = {}; RAW = {}
for P in (0.5, 1.0, 2.0, 4.0):
    sec[f'R_at_{P}W'] = {}
    for n, (f, geo, sp) in CASES.items():
        b = best_at_power(f, single(f, sp), geo, P); RAW[(P, n)] = b
        sec[f'R_at_{P}W'][n] = rnd(b)

def best_at_Q(f, geo, split, Q=QREF, dpmax=30000, **kw):
    best = None; mk = single(f, split, **kw)
    for g in geo:
        if mk.dp(g, Q) > dpmax: continue
        p = syspt(f, mk(g, Q), Q); p['geo'] = g
        if best is None or p['R'] < best['R']: best = p
    return best
sec['at_1.5lpm_block_dp_le_30kPa'] = {n: rnd(best_at_Q(*a)) for n, a in CASES.items()}

# sensitivity to the assumed loop loss, entry loss and TIM
sens = {}
for lr in (3000.0, 10000.0, 30000.0):
    a = best_at_power(WA, single(WA, True), GB, 2.0, loopref=lr); b = best_at_power(WA, single(WA, True), GF, 2.0, loopref=lr)
    c = best_at_power(WA, single(WA, False), GF, 2.0, loopref=lr)
    sens[f'loop_{int(lr)}Pa'] = dict(baseline=round(a['R'], 5), filed_split=round(b['R'], 5), filed_endtoend=round(c['R'], 5))
for kk in (0.5, 2.0):
    a = best_at_power(WA, single(WA, True, KcKe=kk), GB, 2.0); b = best_at_power(WA, single(WA, True, KcKe=kk), GF, 2.0)
    sens[f'KcKe_{kk}'] = dict(baseline=round(a['R'], 5), filed_split=round(b['R'], 5))
for tim in (2e-6, 10e-6):
    a = RAW[(2.0, 'baseline_water_skived_to_0.05mm_split')]; b = RAW[(2.0, 'filed_water_0.2mm_with_split')]
    sens[f'TIM_{tim*1e6:.0f}mm2KW'] = dict(baseline=round(total_R(a['R_fluid'], tim=tim), 5), filed_split=round(total_R(b['R_fluid'], tim=tim), 5))
sec['sensitivity_water_2W'] = sens

# Break-even heat transfer multiplier for shaped fins (louvered, wavy, hybrid, dimples, grooves, rifling, chaos layers).
# No published correlation is valid for these tall thin liquid fins, so the needed gain is computed.
GFs = [g for g in GF if g[2] <= 15e-3 and g[0] <= 0.7e-3]
def be(f, geo, split, target, fmul, P=2.0):
    return breakeven(lambda m: best_at_power(f, single(f, split, hmul=m, fmul=fmul), geo, P)['R'], target, n=10)
bes = {}
for fmul in (1.0, 1.25, 1.5, 2.0, 3.0):
    bes[f'water_endtoend_vs_0.05mm_split_fmul{fmul}'] = be(WA, GFs, False, RAW[(2.0, 'baseline_water_skived_to_0.05mm_split')]['R'], fmul)
    bes[f'water_split_vs_0.05mm_split_fmul{fmul}'] = be(WA, GFs, True, RAW[(2.0, 'baseline_water_skived_to_0.05mm_split')]['R'], fmul)
    bes[f'water_endtoend_vs_0.2mm_split_fmul{fmul}'] = be(WA, GFs, False, RAW[(2.0, 'baseline_water_0.2mm_split')]['R'], fmul)
    bes[f'PG25_endtoend_vs_0.05mm_split_fmul{fmul}'] = be(PG, GFs, False, RAW[(2.0, 'baseline_PG25_skived_to_0.05mm_split')]['R'], fmul)
    bes[f'PG25_split_vs_0.05mm_split_fmul{fmul}'] = be(PG, GFs, True, RAW[(2.0, 'baseline_PG25_skived_to_0.05mm_split')]['R'], fmul)
sec['breakeven_heat_transfer_multiplier_at_2W'] = bes
dref = best_at_power(DI, single(DI, True), GB, 2.0)
sec['dielectric'] = dict(baseline=rnd(dref), filed_endtoend=rnd(best_at_power(DI, single(DI, False), GF, 2.0)),
    breakeven_hmul_endtoend={f'fmul{fm}': be(DI, GFs, False, dref['R'], fm) for fm in (1.0, 1.5, 2.0)})

# offset strip inside the Manglik-Bergles validity window
def offset(f, g, t, H, l, L, W, Q):
    N = int(W/(g+t)); u = Q/(N*g*H)
    Dh = 4*g*H*l/(2*(g*l+H*l+t*H)+t*g); Re = f['rho']*u*Dh/f['mu']
    a, d, gm = g/H, t/l, t/g
    if not (120 <= Re <= 1e4 and 0.134 <= a <= 0.997 and 0.012 <= d <= 0.048 and 0.041 <= gm <= 0.121): return None
    j = 0.6522*Re**-0.5403*a**-0.1541*d**0.1499*gm**-0.0678*(1+5.269e-5*Re**1.340*a**0.504*d**0.456*gm**-1.055)**0.1
    ff = 9.6243*Re**-0.7422*a**-0.1856*d**0.3053*gm**-0.2659*(1+7.669e-8*Re**4.429*a**0.920*d**3.767*gm**0.236)**0.1
    h = j*f['rho']*u*f['cp']/Pr(f)**(2/3); dp = 4*ff*L/Dh*0.5*f['rho']*u*u + 0.5*f['rho']*u*u
    eta = fin_eta(h, 390.0, t, H); Ae = N*L*(g+2*H*eta); mcp = f['rho']*f['cp']*Q
    return dict(R_fluid=1/mcp+1/(h*Ae), dp=dp, Re=Re)
off = []
for g, t, H, l in itertools.product((2e-3, 2.5e-3, 3e-3, 4e-3), (0.2e-3, 0.3e-3), (3e-3, 5e-3, 7e-3, 10e-3), (5e-3, 8e-3, 12e-3)):
    for x in (0.5, 0.8, 1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 3.0):
        Q = lpm(x); r = offset(WA, g, t, H, l, S, S, Q)
        if r:
            p = syspt(WA, r, Q); p['geo'] = (g, t, H, l); off.append(p)
c2 = [p for p in off if p['P_el'] <= 2.0]
sec['offset_strip_in_valid_range_water_at_2W'] = rnd(min(c2, key=lambda p: p['R'])) if c2 else None
sec['offset_strip_valid_points'] = len(off)

tiers = {}
for name, head in (('C', 2000), ('M', 10000), ('P', 50000)):
    tiers[name] = rnd(best_at_Q(WA, GF, False, dpmax=head))
sec['pump_tiers_water_1.5lpm'] = tiers
sec['aluminium_filed_water_split_at_2W'] = rnd(best_at_power(WA, single(WA, True, kf=200.0), GF, 2.0, kf=200.0))
OUT['v1_filed_single_shape'] = sec
g2 = GF
# ---------- headers ----------
def header(f, Q, hw, hh, nch=40, Rch=None, tree=1):
    """1D manifold network: inlet header feeding nch parallel channels into an outlet header (U arrangement).
    Solves channel flows. Rch: laminar channel resistance Pa per m3/s per channel."""
    import numpy as np
    n = nch; seg = S/tree/n
    Dh = 2*hw*hh/(hw+hh); fre, _, _ = rect_fRe_Nu(hw/hh)
    Rh = fre*f['mu']*seg/(2*Dh**2*hw*hh)
    q = np.full(n, Q/tree/n)
    for _ in range(200):
        qi = np.cumsum(q[::-1])[::-1]
        # U arrangement: inlet and outlet on the same side
        pi = -np.cumsum(Rh*qi); po = np.cumsum(Rh*qi)
        dpc = pi - po
        # solve linear system: q_i*Rch = P0 + dpc_i, sum q = Q
        P0 = (Q/tree*Rch - dpc.sum())/n
        qn = (P0 + dpc)/Rch
        q = 0.5*q + 0.5*qn
    qi = np.cumsum(q[::-1])[::-1]
    v0 = Q/tree/(hw*hh)
    dp_h = 2*float((Rh*qi).sum())/2 + 2*0.5*f['rho']*v0**2  # mean friction along both headers plus inlet and outlet dynamic losses
    return dict(maldistribution=float((q.max()-q.min())/q.mean()), dp_header=float(dp_h + (0.5*f['rho']*(Q/(hw*hh))**2 if tree > 1 else 0)))
ref = best_at_Q(WA, g2, False)
rr = plate_fin_block(WA, *ref['geo'], S, S, QREF)
Rch = rr['dp']/(QREF/40)
hd = {}
for hw in (1.5, 2.1, 2.5, 3.0, 4.0, 5.0, 5.9, 8.0, 12.0):
    hd[f'flat_{hw}mm'] = {k: round(v, 4) for k, v in header(WA, QREF, hw/1e3, ref['geo'][2], Rch=Rch).items()}
for tr in (2, 4, 8):
    hd[f'tree_{tr}_branches_2.5mm'] = {k: round(v, 4) for k, v in header(WA, QREF, 2.5e-3, ref['geo'][2], Rch=Rch*tr, tree=tr).items()}
for hw in (2.1, 3.0, 5.9):
    hd[f'flat_{hw}mm_depth_8mm'] = {k: round(v, 4) for k, v in header(WA, QREF, hw/1e3, 8e-3, Rch=Rch).items()}
OUT['headers'] = dict(block_dp_Pa=round(rr['dp']), header_depth_mm=ref['geo'][2]*1e3, cases=hd)

# ---------- perforated wall option ----------
# One perforated wall among N fins. Model as a cross-flow leak between two neighbouring channels.
def perf_wall(f, g, t, H, Q, hole=0.2e-3, open_frac=0.3):
    r0 = plate_fin_block(f, g, t, H, S, S, Q)
    N = r0['N']
    # supply-return arrangement across the one wall: flow through holes of that single wall
    Aw = S*H*open_frac
    # if the whole block flow were routed through one wall
    v_all = Q/Aw
    dp_all = 0.5*f['rho']*v_all**2/0.6**2 + 32*f['mu']*t*v_all/hole**2
    # if only that wall's share (one channel's flow) crosses
    v1 = Q/N/Aw
    dp1 = 0.5*f['rho']*v1**2/0.6**2 + 32*f['mu']*t*v1/hole**2
    return dict(N_fins=N, plain_block_dp_Pa=round(r0['dp'], 1), dp_if_all_flow_crosses_one_wall_Pa=round(dp_all, 1),
                dp_if_one_channel_share_crosses_Pa=round(dp1, 3), share_of_area_affected=round(1/N, 4))
OUT['perforated_wall'] = perf_wall(WA, 0.3e-3, 0.2e-3, 4e-3, lpm(0.5))
# all walls perforated (the earlier model reading, not the filed wording)
def all_perf(f, g, t, H, Q, hole=0.2e-3, phi=0.2):
    N = int(S/(g+t)); pairs = N/2
    Aw = pairs*S*H*phi; v = Q/Aw
    dp_h = 0.5*f['rho']*v**2/0.36 + 32*f['mu']*t*v/hole**2
    # channel loss with linear flow decay: 1/3 of full-flow channel loss, supply plus return
    u = Q/(pairs*g*H); h, dpc, Re, Dh = channel(f, g, H, S, u)
    dp = dp_h + 2*dpc/3
    mcp = f['rho']*f['cp']*Q
    h2 = channel(f, g, H, S, u/2)[0]
    eta = fin_eta(h2, 390.0, t*(1-phi), H)
    Ae = N*S*(g + 2*H*eta*(1-phi))
    return dict(R_fluid=1/mcp+1/(h2*Ae), dp=dp, Re=Re)
ap = all_perf(WA, 0.3e-3, 0.2e-3, 4e-3, lpm(0.5)); pp = plate_fin_block(WA, 0.3e-3, 0.2e-3, 4e-3, S, S, lpm(0.5))
OUT['perforated_wall']['all_walls_perforated_reading'] = dict(R_fluid=round(ap['R_fluid'], 5), dp=round(ap['dp'], 1), plain_R_fluid=round(pp['R_fluid'], 5), plain_dp=round(pp['dp'], 1))


json.dump(INP, open(os.path.join(HERE, 'inputs.json'), 'w'), indent=1)
json.dump(OUT, open(os.path.join(HERE, 'results_part1.json'), 'w'), indent=1)
print('done')

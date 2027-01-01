#  /  pump-replace / pump-free scan for PN-3 liquid fin block.
# Model-only. Pump classes C/M/P = 2/10/50 kPa are ASSUMED (same as //).
# Fully pump-free = zero external pump power (), kept as its own mode.
# optional ideas are numbered CHOICES only; never reworded as the.
from __future__ import annotations
import math, json, os, csv, time, hashlib, sys
from collections import defaultdict

LIB = '/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'
RUN = '/workspace/legal/09-new-ideas/run-pump-scan-'
T3369 = '/workspace/legal/09-new-ideas/run-fin-hybrids-'
if LIB not in sys.path:
    sys.path.insert(0, LIB)
import simlib as SL

import importlib.util
_spec = importlib.util.spec_from_file_location('sims_', os.path.join(T3369, 'step4/sims_.py'))
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)
# Do not call M.install_fluids: it mutates shared SL._LIQ73 with fuels and breaks older water/oil/dielectric sims. This scan uses only the original three fluids.

W = SL.W
G = 9.81
DT = 20.0
L_DEF = 0.10
TIERS = (('C', 2e3), ('M', 1e4), ('P', 5e4))
HGT = (0.06, 0.10, 0.15, 0.30)
LOOP_H = (0.06, 0.10, 0.15, 0.30, 1.0, 3.0, 10.0)  # external loop heights are modes
MAT = 'Al'
ETA_PUMP = dict(worst=0.25, mid=0.40, best=0.55)  # ASSUMED motor+pump efficiency
# Two-phase effectiveness and resistance (ASSUMED, not bench-tested)
ETA_TP = dict(worst=0.30, mid=0.70, best=0.95)   # void / fill effectiveness
K_TP = dict(worst=3.0, mid=1.8, best=1.2)        # two-phase loop resistance vs single-phase
X_EXIT = dict(worst=0.05, mid=0.20, best=0.40)   # exit quality
# Buoyancy uses loop dT vs wall dT (ASSUMED)
DT_LOOP = dict(worst=10.0, mid=20.0, best=30.0)
# Heat-driven share of pump work from waste heat, as a fraction of q (ASSUMED, below Carnot ~0.064 at 20 K)
ETA_HEAT = dict(worst=0.005, mid=0.015, best=0.040)
# EHD / EOF delivered head and volume-flux caps (ASSUMED, literature-inspired)
# EHD uses electricity: it can replace a mechanical pump but is NOT zero-power.
EHD_DP = {
    'water': dict(worst=200, mid=1000, best=4000),
    'dielectric (fluorinated class)': dict(worst=500, mid=3000, best=10000),
    'oil (mineral-oil class)': dict(worst=200, mid=1500, best=5000),
}
# max volume flux m3/s per m2 footprint the EHD/EOF device can deliver (ASSUMED)
EHD_V = {
    'water': dict(worst=1e-4, mid=5e-4, best=2e-3),
    'dielectric (fluorinated class)': dict(worst=5e-4, mid=3e-3, best=1.5e-2),
    'oil (mineral-oil class)': dict(worst=1e-4, mid=8e-4, best=4e-3),
}
# Capillary pore radius and contact angle (ASSUMED)
R_PORE = dict(worst=1.00e-4, mid=3.0e-5, best=8.0e-6)  # m
THETA = dict(worst=40.0, mid=15.0, best=0.0)  # deg
WICK_FRAC = dict(worst=0.02, mid=0.08, best=0.20)  # A_wick / A_foot
# CHF caps for two-phase (ASSUMED)
CHF = {
    'water': dict(worst=5e5, mid=1.5e6, best=3.0e6),
    'dielectric (fluorinated class)': dict(worst=8e4, mid=2.0e5, best=4.0e5),
    'oil (mineral-oil class)': dict(worst=0.0, mid=0.0, best=0.0),  # not a practical 20 K two-phase fluid
}
HFG = {
    'water': dict(worst=2.10e6, mid=2.26e6, best=2.40e6),
    'dielectric (fluorinated class)': dict(worst=8.0e4, mid=1.10e5, best=1.30e5),
    'oil (mineral-oil class)': dict(worst=0.0, mid=0.0, best=0.0),
}
# Surface tension (water sourced typical 25 C; oil and dielectric ASSUMED)
SIGMA = {
    'water': (0.072, 'typical water ~25 C, public tables'),
    'dielectric (fluorinated class)': (0.015, 'ASSUMED fluorinated-fluid class order'),
    'oil (mineral-oil class)': (0.030, 'ASSUMED mineral-oil class order'),
}
# Vapor density for two-phase head (water at 1 atm ~0.6; dielectric ASSUMED; oil N/A)
RHO_V = {
    'water': 0.6,
    'dielectric (fluorinated class)': 10.0,  # ASSUMED denser vapor
    'oil (mineral-oil class)': 0.0,
}

PLAIN = M.PLAIN
LOUV = M.LOUV
OFFS = M.OFFS
PIN = 'pin elliptical'
WATER = 'water'
OIL = 'oil (mineral-oil class)'
DIEL = 'dielectric (fluorinated class)'
FLUIDS = (WATER, OIL, DIEL)

# ---- geometry helpers (reuse ) ----
def _series_louv_off(fl, dP, H, t, s, L=L_DEF):
    return M.q_series([(LOUV,), (OFFS,)], fl, dP, H, t, s, MAT, DT, L)

def _double_open(fl, dP, H, t, s, L=L_DEF):
    s2 = min(7e-4, s * 1.5) if s * 1.5 >= 2e-4 else 3e-4
    # water/diel: offset-strip over plain; oil: same (plates). Pins handled separately.
    return M.q_double(OFFS, PLAIN, fl, dP, H, t, s, t, s2, MAT, DT, L, sep=False, twosided=False)

def _pin(fl, dP, H, t, s, L=L_DEF):
    return M.q_single(PIN, fl, dP, H, t, s, MAT, DT, L)

def best_block(kind, fl, dP, H, L=L_DEF):
    """kind: 'hybrid' series louvered-offset, 'double' open different-pitch, 'pins' elliptical."""
    if dP <= 0:
        return dict(q=0.0, pump=0.0, dP=0.0, mass=0.0, U=0.0, t=2e-4, s=2e-4, kind=kind)
    if kind == 'hybrid':
        fn = lambda t, s: _series_louv_off(fl, dP, H, t, s, L)
        geoms = M._geom_plate
    elif kind == 'double':
        fn = lambda t, s: _double_open(fl, dP, H, t, s, L)
        geoms = M._geom_plate
    elif kind == 'pins':
        fn = lambda t, s: _pin(fl, dP, H, t, s, L)
        geoms = M._geom_shape(PIN)
    else:
        raise ValueError(kind)
    b = M.best_of(fn, geoms)
    if not b:
        return dict(q=0.0, pump=0.0, dP=dP, mass=0.0, U=0.0, t=None, s=None, kind=kind)
    q, pump, dPu, mass, U = b[0], b[1], b[2], b[3], b[4]
    t, s = b[-2], b[-1]
    return dict(q=float(q), pump=float(pump), dP=float(dPu), mass=float(mass), U=float(U),
                t=float(t), s=float(s), kind=kind)

def preferred_kinds(fl):
    # : would have the new double layer. Water is best; oil when it makes sense (tall).
    # Keep hybrid, double, and pins as modes. Headline pick: water double + hybrid; oil pins + double.
    return ('hybrid', 'double', 'pins')

def vol_flux(block, H, L=L_DEF):
    """m3/s per m2 footprint from pump = U*opn*(H/L)*dP => V = pump/dP if dP>0, else 0."""
    if block['dP'] > 0 and block['pump'] > 0:
        return block['pump'] / block['dP']
    return 0.0

# ---- heads ----
def props(fl):
    return SL._LIQ73[fl]

def dP_sp_thermosiphon(fl, H_loop, level='mid'):
    """Single-phase closed-loop thermosiphon head. Physics: rho*g*H*beta*dT_loop. dT_loop ASSUMED by level."""
    f = props(fl)
    dT = DT_LOOP[level]
    return f['rho'] * G * H_loop * f['beta'] * dT

def dP_tp_thermosiphon(fl, H_loop, level='mid'):
    """Two-phase / steam-riser style head. ASSUMED eta * (rho_l-rho_v)*g*H. Oil returns 0 (not practical at 20 K)."""
    if CHF[fl][level] <= 0 and fl == OIL:
        return 0.0
    f = props(fl)
    eta = ETA_TP[level]
    rv = RHO_V[fl]
    return max(0.0, eta * (f['rho'] - rv) * G * H_loop)

def dP_capillary(fl, level='mid'):
    sig, _src = SIGMA[fl]
    r = R_PORE[level]
    th = math.radians(THETA[level])
    return 2.0 * sig * math.cos(th) / r

def dP_open_gravity(fl, H_tank):
    """Open elevated reservoir hydrostatic head. NOT a closed-loop driving head (cancels in a closed loop)."""
    return props(fl)['rho'] * G * H_tank

def q_at_head(kind, fl, dP, H, L=L_DEF):
    return best_block(kind, fl, max(0.0, dP), H, L)

def q_tp_estimate(kind, fl, H, H_loop, level='mid', L=L_DEF):
    """ASSUMED two-phase heat: mass flow from single-phase model at dP_tp/K_tp, times (cp*dT + x*h_fg), cap at CHF.
    Oil: returns 0. This is NOT the  single-phase model; flagged ASSUMED throughout.
    Also returns the sensible-only q at the two-phase head (lower reference).
    """
    if fl == OIL or HFG[fl][level] <= 0:
        return dict(q_tp=0.0, q_sensible=0.0, dP=0.0, m=0.0, limited_by='not-practical-two-phase',
                    assumed=True)
    dP = dP_tp_thermosiphon(fl, H_loop, level)
    dP_eff = dP / K_TP[level]
    blk = q_at_head(kind, fl, dP_eff, H, L)
    V = vol_flux(blk, H, L)  # m3/s/m2 at the reduced dP
    f = props(fl)
    m = f['rho'] * V
    hfg = HFG[fl][level]
    x = X_EXIT[level]
    q_lat = m * (f['cp'] * DT + x * hfg)
    chf = CHF[fl][level]
    limited = 'quality-and-flow'
    q = q_lat
    if q > chf:
        q = chf
        limited = 'CHF-cap'
    # also run sensible at full two-phase head (no K_tp) as a lower reference
    blk_s = q_at_head(kind, fl, dP, H, L)
    return dict(q_tp=float(q), q_sensible=float(blk_s['q']), dP=float(dP), dP_eff=float(dP_eff),
                m=float(m), U=float(blk['U']), limited_by=limited, assumed=True,
                block=blk, block_sens=blk_s)

def q_capillary_twophase(kind, fl, H, L=L_DEF, level='mid'):
    """ASSUMED heat-pipe / LHP capillary limit plus a Darcy single-phase wick flow (tiny)."""
    f = props(fl)
    dP = dP_capillary(fl, level)
    r = R_PORE[level]
    Kperm = (r * r) / 150.0  # packed-sphere order, ASSUMED
    Afrac = WICK_FRAC[level]
    mu = f['rho'] * f['nu']
    L_eff = 0.5 * L + 0.5 * H  # ASSUMED
    # single-phase Darcy volume flux through wick cross-section, spread over footprint
    # U_wick * A_wick / A_foot = (K/mu)*(dP/L_eff)*Afrac
    V_sp = (Kperm / max(mu, 1e-12)) * (dP / max(L_eff, 1e-6)) * Afrac
    q_sp = f['rho'] * f['cp'] * V_sp * DT
    hfg = HFG[fl][level]
    if hfg <= 0:
        q_tp = 0.0
        limited = 'no-latent-oil'
    else:
        q_tp = (f['rho'] * hfg * Kperm * Afrac / (mu * max(L_eff, 1e-6))) * dP
        if q_tp > CHF[fl][level]:
            q_tp = CHF[fl][level]
            limited = 'CHF-cap'
        else:
            limited = 'capillary-limit'
    # Also: what the fin block would do if this dP were a free liquid head (often optimistic for a wick)
    blk = q_at_head(kind, fl, dP, H, L)
    return dict(q_tp=float(q_tp), q_darcy_sp=float(q_sp), q_if_free_head=float(blk['q']),
                dP=float(dP), V_sp=float(V_sp), limited_by=limited, assumed=True, block=blk)

def q_ehd(kind, fl, H, L=L_DEF, level='mid'):
    """EHD/EOF assist or mechanical-pump replacement. Uses electricity. ASSUMED PQ cap."""
    dP = EHD_DP[fl][level]
    Vcap = EHD_V[fl][level]
    blk = q_at_head(kind, fl, dP, H, L)
    V = vol_flux(blk, H, L)
    f = props(fl)
    if V > Vcap and V > 0:
        # scale: cannot deliver the model's volume at that dP. Reduce U and re-evaluate approximately
        # by lowering dP until V ~= Vcap, using a proportional estimate, then cap q by capacity.
        scale = Vcap / V
        # conservative: q cannot exceed capacity at Vcap, and convective q scales roughly with a weak power of U.
        q_cap = f['rho'] * f['cp'] * Vcap * DT
        # Use min of capacity and q * scale**(2/3) (ASSUMED convective scaling between laminar and capacity)
        q = min(q_cap, blk['q'] * (scale ** (2.0 / 3.0)))
        limited = 'EHD-volume-cap'
        Vuse = Vcap
        pump_hyd = Vcap * dP  # if it actually reached dP; may overstate
    else:
        q = blk['q']
        limited = 'EHD-head'
        Vuse = V
        pump_hyd = blk['pump']
    # EHD electrical power ASSUMED: hydraulic / eta_ehd, eta_ehd worse than a pump
    eta_ehd = { 'worst': 0.05, 'mid': 0.15, 'best': 0.30 }[level]  # ASSUMED
    P_elec = pump_hyd / eta_ehd if eta_ehd > 0 else float('inf')
    return dict(q=float(q), dP=float(dP), V=float(Vuse), P_elec=float(P_elec),
                pump_hyd=float(pump_hyd), limited_by=limited, assumed=True, block=blk,
                mechanical_pump=False, zero_pump_power=False)

def electric_pump_power(pump_hyd, level='mid'):
    return pump_hyd / ETA_PUMP[level] if ETA_PUMP[level] > 0 else float('inf')

# ---- main sweep ----
def _cache_key(**k):
    return tuple(sorted(k.items))

_BLK_CACHE = {}

def block_cached(kind, fl, dP, H, L=L_DEF):
    key = (kind, fl, round(dP, 6), H, L)
    if key not in _BLK_CACHE:
        _BLK_CACHE[key] = q_at_head(kind, fl, dP, H, L)
    return _BLK_CACHE[key]

def run_scan:
    t0 = time.time
    rows = []
    levels = ('worst', 'mid', 'best')

    def add(row):
        rows.append(row)

    for fl in FLUIDS:
        for H in HGT:
            for kind in preferred_kinds(fl):
                # ===== Pumped baselines (one row per tier; mid eta for headline power) =====
                for tier, dP in TIERS:
                    blk = block_cached(kind, fl, dP, H)
                    for lv in levels:
                        Pe = electric_pump_power(blk['pump'], lv)
                        add(dict(
                            mode='pumped-electric', family='pumped', zero_pump_power=False,
                            fluid=fl, H_mm=int(H*1000), loop_m=H, kind=kind, tier=tier,
                            level=lv, dP_Pa=dP, q_W_m2=blk['q'], pump_hyd_W_m2=blk['pump'],
                            P_elec_W_m2=Pe, COP= (blk['q']/Pe if Pe > 0 else float('inf')),
                            U=blk['U'], t=blk['t'], s=blk['s'],
                            assumed='pump class and eta_pump ASSUMED',
                            note='baseline mechanical/electric pump',
                        ))

                # ===== FULLY PUMP-FREE modes (P_elec = 0),  =====
                # 1. Single-phase thermosiphon at fin height only (block-scale loop)
                for lv in levels:
                    dP = dP_sp_thermosiphon(fl, H, lv)
                    blk = block_cached(kind, fl, dP, H)
                    add(dict(
                        mode='pumpfree-sp-thermosiphon-block-height', family='pumpfree',
                        zero_pump_power=True, fluid=fl, H_mm=int(H*1000), loop_m=H, kind=kind,
                        tier='PF', level=lv, dP_Pa=dP, q_W_m2=blk['q'], pump_hyd_W_m2=0.0,
                        P_elec_W_m2=0.0, COP=float('inf') if blk['q']>0 else 0.0,
                        U=blk['U'], t=blk['t'], s=blk['s'],
                        assumed='dT_loop worst/mid/best 10/20/30 K ASSUMED; beta from _LIQ73',
                        note='closed single-phase loop; head is only density difference, not rho g H',
                    ))

                # 2. Single-phase thermosiphon with external loop heights
                for Hloop in (1.0, 3.0, 10.0):
                    for lv in levels:
                        dP = dP_sp_thermosiphon(fl, Hloop, lv)
                        blk = block_cached(kind, fl, dP, H)
                        add(dict(
                            mode='pumpfree-sp-thermosiphon-loop-%.0fm' % Hloop, family='pumpfree',
                            zero_pump_power=True, fluid=fl, H_mm=int(H*1000), loop_m=Hloop, kind=kind,
                            tier='PF', level=lv, dP_Pa=dP, q_W_m2=blk['q'], pump_hyd_W_m2=0.0,
                            P_elec_W_m2=0.0, COP=float('inf') if blk['q']>0 else 0.0,
                            U=blk['U'], t=blk['t'], s=blk['s'],
                            assumed='external loop height is a selectable mode, not the fin height; dT_loop ASSUMED',
                            note='still single-phase; tall loop required for even C-class head',
                        ))

                # 3. Two-phase thermosiphon / steam-riser (P43 applied as a mode). Pump-free.
                for Hloop in (H, 1.0, 3.0, 10.0):
                    tag = 'block-height' if abs(Hloop-H)<1e-12 else 'loop-%.0fm' % Hloop
                    for lv in levels:
                        r = q_tp_estimate(kind, fl, H, Hloop, lv)
                        add(dict(
                            mode='pumpfree-tp-thermosiphon-%s' % tag, family='pumpfree',
                            zero_pump_power=True, fluid=fl, H_mm=int(H*1000), loop_m=Hloop, kind=kind,
                            tier='PF', level=lv, dP_Pa=r['dP'], q_W_m2=r['q_tp'],
                            q_sensible_W_m2=r['q_sensible'], pump_hyd_W_m2=0.0,
                            P_elec_W_m2=0.0, COP=float('inf') if r['q_tp']>0 else 0.0,
                            U=r.get('U', 0.0), t=None, s=None,
                            assumed='eta, K_tp, exit quality, CHF, h_fg ASSUMED; not the single-phase fin model; oil not practical',
                            note='two-phase architecture (needs condenser, orientation, boiling design). limited_by=' + r['limited_by'],
                            limited_by=r['limited_by'],
                        ))

                # 4. Capillary / wick, pump-free (single-phase Darcy + two-phase capillary limit)
                for lv in levels:
                    r = q_capillary_twophase(kind, fl, H, L_DEF, lv)
                    add(dict(
                        mode='pumpfree-capillary-twophase', family='pumpfree',
                        zero_pump_power=True, fluid=fl, H_mm=int(H*1000), loop_m=H, kind=kind,
                        tier='PF', level=lv, dP_Pa=r['dP'], q_W_m2=r['q_tp'],
                        q_darcy_sp_W_m2=r['q_darcy_sp'], q_if_free_head=r['q_if_free_head'],
                        pump_hyd_W_m2=0.0, P_elec_W_m2=0.0,
                        COP=float('inf') if r['q_tp']>0 else 0.0,
                        U=0.0, t=None, s=None,
                        assumed='pore r, theta, wick fraction, K=r^2/150, L_eff ASSUMED; heat-pipe/LHP architecture, not the same single-phase block',
                        note='Darcy single-phase q is tiny; useful heat is two-phase capillary limit. limited_by=' + r['limited_by'],
                        limited_by=r['limited_by'],
                    ))

                # 5. Combined passive two-phase (gravity + capillary), LHP/CPL style, pump-free
                for Hloop in (H, 1.0, 3.0):
                    tag = 'block-height' if abs(Hloop-H)<1e-12 else 'loop-%.0fm' % Hloop
                    for lv in levels:
                        dPg = dP_tp_thermosiphon(fl, Hloop, lv)
                        cap = q_capillary_twophase(kind, fl, H, L_DEF, lv)
                        # ASSUMED: heads can assist (LHP with gravity assist). Not blindly summed into the fin model.
                        # Heat: max of (tp thermosiphon estimate, capillary limit), plus a modest gravity-assist uplift on capillary when dPg>0.
                        r = q_tp_estimate(kind, fl, H, Hloop, lv)
                        uplift = 1.0 + 0.15 * (1.0 if dPg > 0 else 0.0)  # ASSUMED 15% gravity assist on mid architecture
                        if lv == 'worst':
                            uplift = 1.0 + 0.05 * (1.0 if dPg > 0 else 0.0)
                        elif lv == 'best':
                            uplift = 1.0 + 0.30 * (1.0 if dPg > 0 else 0.0)
                        q = max(r['q_tp'], cap['q_tp']) * (uplift if (r['q_tp'] or cap['q_tp']) else 1.0)
                        if fl != OIL and CHF[fl][lv] > 0:
                            q = min(q, CHF[fl][lv] * 1.05)  # slight CHF room ASSUMED when both mechanisms exist
                        add(dict(
                            mode='pumpfree-combined-tp-capillary-%s' % tag, family='pumpfree',
                            zero_pump_power=True, fluid=fl, H_mm=int(H*1000), loop_m=Hloop, kind=kind,
                            tier='PF', level=lv, dP_Pa=dPg + cap['dP'], q_W_m2=float(q),
                            pump_hyd_W_m2=0.0, P_elec_W_m2=0.0,
                            COP=float('inf') if q>0 else 0.0,
                            U=0.0, t=None, s=None,
                            assumed='gravity-assist uplift 5/15/30% ASSUMED; LHP/CPL-style architecture',
                            note='combined passive; not a drop-in of the pumped single-phase block',
                        ))

                # 6. Open gravity tank (once-through) — pump-free until the tank is empty; not a closed cooler
                for Htank in (1.0, 3.0, 10.0):
                    for lv in levels:
                        # level unused physically (hydrostatics); keep for mode completeness
                        dP = dP_open_gravity(fl, Htank)
                        blk = block_cached(kind, fl, dP, H)
                        add(dict(
                            mode='pumpfree-open-tank-%.0fm' % Htank, family='pumpfree-open',
                            zero_pump_power=True, fluid=fl, H_mm=int(H*1000), loop_m=Htank, kind=kind,
                            tier='PF', level=lv, dP_Pa=dP, q_W_m2=blk['q'], pump_hyd_W_m2=0.0,
                            P_elec_W_m2=0.0, COP=float('inf') if blk['q']>0 else 0.0,
                            U=blk['U'], t=blk['t'], s=blk['s'],
                            assumed='open once-through or free-surface reservoir; closed-loop hydrostatic cancels; refill not modeled',
                            note='can look strong on head (rho g H) but is not a closed circulating cooler',
                        ))

                # ===== PUMP-ASSIST / replace-mechanical-pump (not zero power) =====
                # 7. Thermosiphon assist: pump only supplies leftover head
                for tier, dPneed in TIERS:
                    for lv in levels:
                        dPpass = dP_sp_thermosiphon(fl, H, lv)
                        dPpump = max(0.0, dPneed - dPpass)
                        blk = block_cached(kind, fl, dPneed, H)  # same q as full pumped if leftover + passive = budget
                        # Honest: in a closed loop the pump sees the friction dP; buoyancy reduces the pump's required head by dPpass.
                        hyd = blk['pump'] * (dPpump / dPneed) if dPneed else blk['pump']
                        Pe = electric_pump_power(hyd, lv)
                        add(dict(
                            mode='assist-sp-thermosiphon-block-height', family='assist',
                            zero_pump_power=(dPpump <= 1e-9),
                            fluid=fl, H_mm=int(H*1000), loop_m=H, kind=kind, tier=tier,
                            level=lv, dP_Pa=dPneed, dP_passive=dPpass, dP_pump=dPpump,
                            q_W_m2=blk['q'], pump_hyd_W_m2=hyd, P_elec_W_m2=Pe,
                            COP=(blk['q']/Pe if Pe>0 else (float('inf') if blk['q']>0 else 0.0)),
                            U=blk['U'], t=blk['t'], s=blk['s'],
                            assumed='passive head subtracts from pump budget; eta_pump ASSUMED',
                            note='does not raise q; it only cuts pump power (block-height head is small)',
                        ))
                for Hloop in (1.0, 3.0, 10.0):
                    for tier, dPneed in TIERS:
                        for lv in levels:
                            dPpass = dP_sp_thermosiphon(fl, Hloop, lv)
                            dPpump = max(0.0, dPneed - dPpass)
                            blk = block_cached(kind, fl, dPneed, H)
                            hyd = blk['pump'] * (dPpump / dPneed) if dPneed else blk['pump']
                            Pe = electric_pump_power(hyd, lv)
                            add(dict(
                                mode='assist-sp-thermosiphon-loop-%.0fm' % Hloop, family='assist',
                                zero_pump_power=(dPpump <= 1e-9),
                                fluid=fl, H_mm=int(H*1000), loop_m=Hloop, kind=kind, tier=tier,
                                level=lv, dP_Pa=dPneed, dP_passive=dPpass, dP_pump=dPpump,
                                q_W_m2=blk['q'], pump_hyd_W_m2=hyd, P_elec_W_m2=Pe,
                                COP=(blk['q']/Pe if Pe>0 else (float('inf') if blk['q']>0 else 0.0)),
                                U=blk['U'], t=blk['t'], s=blk['s'],
                                assumed='external loop height mode; eta_pump ASSUMED',
                                note='cuts pump power; fully replaces only if passive head >= tier budget',
                            ))

                # 8. Two-phase assist (if two-phase head exceeds tier, pump can be off)
                for Hloop in (H, 1.0, 3.0, 10.0):
                    tag = 'block-height' if abs(Hloop-H)<1e-12 else 'loop-%.0fm' % Hloop
                    for tier, dPneed in TIERS:
                        for lv in levels:
                            r = q_tp_estimate(kind, fl, H, Hloop, lv)
                            dPpass = r['dP']
                            dPpump = max(0.0, dPneed - dPpass)
                            # q: if pump still on, can run the single-phase pumped q OR the two-phase estimate, keep both via q_W_m2 = pumped q when pump on; when pump off use q_tp
                            if dPpump <= 1e-9:
                                q = r['q_tp']
                                hyd = 0.0
                                Pe = 0.0
                                z = True
                                note = 'two-phase head covers this tier; pump can be off (architecture change). q is ASSUMED two-phase estimate'
                            else:
                                blk = block_cached(kind, fl, dPneed, H)
                                q = blk['q']
                                hyd = blk['pump'] * (dPpump / dPneed)
                                Pe = electric_pump_power(hyd, lv)
                                z = False
                                note = 'two-phase head assists a still-needed pump; q is the pumped single-phase value'
                            add(dict(
                                mode='assist-tp-thermosiphon-%s' % tag, family='assist',
                                zero_pump_power=z, fluid=fl, H_mm=int(H*1000), loop_m=Hloop,
                                kind=kind, tier=tier, level=lv, dP_Pa=dPneed, dP_passive=dPpass,
                                dP_pump=dPpump, q_W_m2=q, pump_hyd_W_m2=hyd, P_elec_W_m2=Pe,
                                COP=(q/Pe if Pe>0 else (float('inf') if q>0 else 0.0)),
                                U=0.0, t=None, s=None,
                                assumed='same two-phase ASSUMED factors as pump-free tp mode',
                                note=note,
                            ))

                # 9. EHD / EOF (the ion/polarization, optional-modeled). Electric, no mechanical pump.
                for lv in levels:
                    r = q_ehd(kind, fl, H, L_DEF, lv)
                    add(dict(
                        mode='replace-mech-EHD-EOF', family='replace-mech',
                        zero_pump_power=False, fluid=fl, H_mm=int(H*1000), loop_m=H, kind=kind,
                        tier='EHD', level=lv, dP_Pa=r['dP'], q_W_m2=r['q'],
                        pump_hyd_W_m2=r['pump_hyd'], P_elec_W_m2=r['P_elec'],
                        COP=(r['q']/r['P_elec'] if r['P_elec']>0 else 0.0),
                        U=0.0, t=None, s=None,
                        assumed='EHD head, volume cap, and eta_ehd ASSUMED; water EOF poorly suited vs dielectric EHD',
                        note='replaces a mechanical pump but is not zero pump power. limited_by=' + r['limited_by'],
                        limited_by=r['limited_by'],
                    ))

                # 10. Heat + regular power pump (the #27). May fully cover hyd work in the model if eta_heat*q >= hyd.
                for tier, dPneed in TIERS:
                    blk = block_cached(kind, fl, dPneed, H)
                    for lv in levels:
                        W_heat = ETA_HEAT[lv] * blk['q']
                        hyd = blk['pump']
                        if W_heat >= hyd:
                            hyd_e = 0.0
                            z = True
                            note = 'model: waste-heat share covers hydraulic work at this ASSUMED eta_heat; compactness of a 20 K heat engine is untested and likely poor'
                        else:
                            hyd_e = hyd - W_heat
                            z = False
                            note = 'heat share cuts electric pump power; does not raise q'
                        Pe = electric_pump_power(hyd_e, lv) if hyd_e > 0 else 0.0
                        add(dict(
                            mode='assist-heat-plus-power-pump', family='assist',
                            zero_pump_power=z, fluid=fl, H_mm=int(H*1000), loop_m=H, kind=kind,
                            tier=tier, level=lv, dP_Pa=dPneed, q_W_m2=blk['q'],
                            pump_hyd_W_m2=hyd_e, P_elec_W_m2=Pe, W_heat_W_m2=W_heat,
                            COP=(blk['q']/Pe if Pe>0 else (float('inf') if blk['q']>0 else 0.0)),
                            U=blk['U'], t=blk['t'], s=blk['s'],
                            assumed='eta_heat 0.5/1.5/4.0% of q ASSUMED (Carnot ~6.4% at 20 K is an upper bound, not achieved)',
                            note=note,
                        ))

    elapsed = time.time - t0
    path = os.path.join(RUN, 'PUMP-SCAN-.csv')
    if rows:
        keys = []
        for r in rows:
            for k in r:
                if k not in keys:
                    keys.append(k)
        with open(path, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=keys, extrasaction='ignore')
            w.writeheader
            for r in rows:
                out = {}
                for k, v in r.items:
                    if isinstance(v, float):
                        if math.isinf(v):
                            out[k] = 'inf'
                        else:
                            out[k] = v
                    else:
                        out[k] = v
                w.writerow(out)
        os.chmod(path, 0o600)
    meta = dict(n_rows=len(rows), elapsed_s=round(elapsed, 2), path=path,
                cache_blocks=len(_BLK_CACHE),
                assumed=['pump classes C/M/P', 'eta_pump', 'dT_loop', 'two-phase eta/K/x/CHF/h_fg',
                         'EHD PQ and eta', 'capillary pore/wick', 'eta_heat', 'gravity-assist uplift'])
    with open(os.path.join(RUN, 'scratch/scan-meta-.json'), 'w') as f:
        json.dump(meta, f, indent=2)
    os.chmod(os.path.join(RUN, 'scratch/scan-meta-.json'), 0o600)
    return rows, meta

# ---- registered sims (worst/mid/best) ----
_ROWS = None
def _rows:
    global _ROWS
    p = os.path.join(RUN, 'PUMP-SCAN-.csv')
    if _ROWS is None:
        if not os.path.isfile(p):
            run_scan
        with open(p) as f:
            _ROWS = list(csv.DictReader(f))
    return _ROWS

def _f(x):
    if x in ('inf', 'Inf', 'INF'):
        return float('inf')
    return float(x)

def _sel(mode=None, family=None, fluid=None, H_mm=None, kind=None, tier=None, level=None, loop_m=None, zpp=None):
    out = []
    for r in _rows:
        if mode is not None and r['mode'] != mode: continue
        if family is not None and r['family'] != family: continue
        if fluid is not None and r['fluid'] != fluid: continue
        if H_mm is not None and int(float(r['H_mm'])) != int(H_mm): continue
        if kind is not None and r['kind'] != kind: continue
        if tier is not None and r['tier'] != tier: continue
        if level is not None and r['level'] != level: continue
        if loop_m is not None and abs(float(r['loop_m']) - loop_m) > 1e-9: continue
        if zpp is not None and (r['zero_pump_power'] in ('True','true','1') if isinstance(r['zero_pump_power'], str) else r['zero_pump_power']) != zpp: continue
        out.append(r)
    return out

def _zpp(r):
    v = r.get('zero_pump_power')
    if isinstance(v, str):
        return v in ('True', 'true', '1')
    return bool(v)

def headline_kind(fl):
    return 'double'  # : "I'd have my new double layer"

def pump_power_needed_t3375u:
    """Hydraulic and electric pump power for hybrid + double-layer (and pins) at C/M/P, water and oil, heights 60-300 mm.
    worst/mid/best = mid-level electric power (W/m2) for water double-layer at H=100 mm, L=0.1 m, tiers C / M / P."""
    tab = {}
    for fl in (WATER, OIL, DIEL):
        tab[fl] = {}
        for kind in ('hybrid', 'double', 'pins'):
            tab[fl][kind] = {}
            for H in (60, 100, 150, 300):
                tab[fl][kind][H] = {}
                for tier in ('C', 'M', 'P'):
                    rows = _sel(mode='pumped-electric', fluid=fl, kind=kind, H_mm=H, tier=tier, level='mid')
                    if not rows:
                        continue
                    r = rows[0]
                    tab[fl][kind][H][tier] = dict(q=_f(r['q_W_m2']), hyd=_f(r['pump_hyd_W_m2']),
                                                 Pe=_f(r['P_elec_W_m2']), dP=_f(r['dP_Pa']))
    def ev(tier):
        return tab[WATER]['double'][100][tier]['Pe']
    return {**W(ev('C'), ev('M'), ev('P'),
                'electric pump W/m2, water double-layer, Al, H 100 mm, L 0.1 m, mid eta_pump, tiers C / M / P',
                'Pumped baseline (model, ASSUMED pumps and eta_pump). Full table in .table.',
                'eta_pump mid 0.40 ASSUMED; pump classes ASSUMED'),
            'table': tab}

def pumpfree_block_height_t3375u:
    """Fully pump-free single-phase thermosiphon using only the fin height as the loop height.
    worst/mid/best = q_pf / q_pumped_M for water double-layer H=100 mm at worst/mid/best dT_loop."""
    ratios = []
    detail = {}
    for lv in ('worst', 'mid', 'best'):
        pf = _sel(mode='pumpfree-sp-thermosiphon-block-height', fluid=WATER, kind='double', H_mm=100, level=lv)
        pm = _sel(mode='pumped-electric', fluid=WATER, kind='double', H_mm=100, tier='M', level='mid')
        qpf = _f(pf[0]['q_W_m2']) if pf else 0.0
        qpm = _f(pm[0]['q_W_m2']) if pm else 1.0
        ratios.append(qpf / qpm if qpm else 0.0)
        detail[lv] = dict(q_pf=qpf, q_M=qpm, dP_Pa=_f(pf[0]['dP_Pa']) if pf else 0.0, ratio=ratios[-1])
    return {**W(ratios[0], ratios[1], ratios[2],
                'q pump-free single-phase (block-height loop) / q pumped mid, water double-layer H 100 mm',
                'Block-height single-phase thermosiphon head is only a few to tens of Pa vs 10 kPa mid pump. Ratio is far below 1. Cannot replace the pump for this block.',
                'dT_loop 10/20/30 K ASSUMED; beta from _LIQ73'),
            'detail': detail}

def pumpfree_tp_can_replace_t3375u:
    """Does two-phase thermosiphon (P43 applied as a mode) fully replace the pump at each height/fluid/tier?
    worst/mid/best = count of (fluid, H, kind=double, loop, level=mid) cases where q_pf_tp >= 90% of pumped C, / of pumped M, / of pumped P.
    Also returns a per-cell verdict table.
    """
    verdicts = []
    beats = dict(C=0, M=0, P=0)
    n = 0
    for fl in (WATER, OIL, DIEL):
        for H in (60, 100, 150, 300):
            for Hloop, tag in ((H, 'block-height'), (1.0, 'loop-1m'), (3.0, 'loop-3m'), (10.0, 'loop-10m')):
                mode = 'pumpfree-tp-thermosiphon-%s' % tag
                for lv in ('worst', 'mid', 'best'):
                    pf = _sel(mode=mode, fluid=fl, kind='double', H_mm=H, level=lv, loop_m=Hloop)
                    if not pf:
                        continue
                    q = _f(pf[0]['q_W_m2'])
                    rec = dict(fluid=fl, H_mm=H, loop_m=Hloop, level=lv, q_tp=q, dP=_f(pf[0]['dP_Pa']),
                               limited_by=pf[0].get('limited_by',''))
                    for tier in ('C', 'M', 'P'):
                        pm = _sel(mode='pumped-electric', fluid=fl, kind='double', H_mm=H, tier=tier, level='mid')
                        qp = _f(pm[0]['q_W_m2']) if pm else 0.0
                        rec['q_%s' % tier] = qp
                        rec['ratio_%s' % tier] = (q / qp) if qp else 0.0
                        rec['replaces_%s' % tier] = rec['ratio_%s' % tier] >= 0.90
                    if lv == 'mid':
                        n += 1
                        for tier in ('C', 'M', 'P'):
                            if rec['replaces_%s' % tier]:
                                beats[tier] += 1
                    verdicts.append(rec)
    return {**W(beats['C'], beats['M'], beats['P'],
                'mid-level double-layer cases (fluid x height x loop) where pump-free two-phase q is at least 90% of pumped C / M / P',
                'A 90% bar is an ASSUMED “can replace” test, not a bench result. Oil two-phase is not practical at 20 K and scores 0. Architecture is a two-phase loop, not the same single-phase pumped block.',
                'two-phase factors and CHF ASSUMED'),
            'n_mid_cases': n, 'beats': beats, 'verdicts': verdicts[:80], 'n_verdicts': len(verdicts)}

def pumpfree_best_vs_pumped_t3375u:
    """Best fully pump-free q (zero electrical pump power; excludes open-tank) vs pumped mid, water and oil, double-layer, each height.
    worst/mid/best = (best PF q / q_M) at H 100 mm water mid, / oil mid, / water best-level.
    """
    out = {}
    for fl in (WATER, OIL, DIEL):
        out[fl] = {}
        for H in (60, 100, 150, 300):
            out[fl][H] = {}
            qM = _f(_sel(mode='pumped-electric', fluid=fl, kind='double', H_mm=H, tier='M', level='mid')[0]['q_W_m2'])
            qC = _f(_sel(mode='pumped-electric', fluid=fl, kind='double', H_mm=H, tier='C', level='mid')[0]['q_W_m2'])
            qP = _f(_sel(mode='pumped-electric', fluid=fl, kind='double', H_mm=H, tier='P', level='mid')[0]['q_W_m2'])
            for lv in ('worst', 'mid', 'best'):
                cands = []
                for r in _rows:
                    if r['fluid'] != fl or r['kind'] != 'double' or int(float(r['H_mm'])) != H: continue
                    if r['level'] != lv: continue
                    if not _zpp(r): continue
                    if r['family'] == 'pumpfree-open': continue  # exclude once-through tank from “best closed pump-free”
                    if r['family'] not in ('pumpfree',): continue
                    cands.append(r)
                if not cands:
                    continue
                best = max(cands, key=lambda r: _f(r['q_W_m2']))
                out[fl][H][lv] = dict(q=_f(best['q_W_m2']), mode=best['mode'], loop_m=_f(best['loop_m']),
                                      dP=_f(best['dP_Pa']), qC=qC, qM=qM, qP=qP,
                                      ratio_C=_f(best['q_W_m2'])/qC if qC else 0,
                                      ratio_M=_f(best['q_W_m2'])/qM if qM else 0,
                                      ratio_P=_f(best['q_W_m2'])/qP if qP else 0)
    wmid = out[WATER][100]['mid']['ratio_M']
    omid = out[OIL][100]['mid']['ratio_M']
    wbest = out[WATER][100]['best']['ratio_M']
    return {**W(omid, wmid, wbest,
                'best closed pump-free q / pumped mid, double-layer H 100 mm: oil mid / water mid / water best-level',
                'Best closed pump-free modes are two-phase or combined capillary+gravity, not single-phase at block height. Ratios and winning modes in .table.',
                'two-phase and capillary ASSUMED'),
            'table': out}

def ehd_vs_pumped_t3375u:
    """EHD/EOF mechanical-pump replacement (still uses electricity).
    worst/mid/best = q_EHD / q_M at mid level, double-layer H 100 mm, for oil / dielectric / water."""
    rel = {}
    for fl in (OIL, DIEL, WATER):
        e = _sel(mode='replace-mech-EHD-EOF', fluid=fl, kind='double', H_mm=100, level='mid')
        p = _sel(mode='pumped-electric', fluid=fl, kind='double', H_mm=100, tier='M', level='mid')
        rel[fl] = dict(q_ehd=_f(e[0]['q_W_m2']) if e else 0, q_M=_f(p[0]['q_W_m2']) if p else 0,
                       P_elec=_f(e[0]['P_elec_W_m2']) if e else 0, dP=_f(e[0]['dP_Pa']) if e else 0,
                       ratio=(_f(e[0]['q_W_m2'])/_f(p[0]['q_W_m2'])) if (e and p and _f(p[0]['q_W_m2'])) else 0)
    vals = [rel[OIL]['ratio'], rel[DIEL]['ratio'], rel[WATER]['ratio']]
    return {**W(vals[0], vals[1], vals[2],
                'EHD mid q / pumped mid q, double-layer H 100 mm: oil / dielectric / water',
                'EHD/EOF is modeled from the ion/polarization words as an optional design choice (CHOICE). It uses electricity so it is not zero pump power. Volume caps are ASSUMED.',
                'EHD PQ and eta ASSUMED'),
            'table': rel}

def heat_driven_pump_t3375u:
    """The #27 heat-plus-regular-power pump: can the ASSUMED heat share cover hydraulic work (electric pump off)?
    worst/mid/best = number of (fluid, H, kind=double, tier, level) cells where zero_pump_power is true at worst / mid / best eta_heat."""
    counts = {lv: 0 for lv in ('worst', 'mid', 'best')}
    n = {lv: 0 for lv in ('worst', 'mid', 'best')}
    samples = []
    for r in _sel(mode='assist-heat-plus-power-pump', kind='double'):
        lv = r['level']
        n[lv] += 1
        if _zpp(r):
            counts[lv] += 1
            if r['fluid'] in (WATER, OIL) and int(float(r['H_mm'])) == 100 and r['tier'] in ('C','M','P') and lv == 'mid':
                samples.append(dict(fluid=r['fluid'], tier=r['tier'], q=_f(r['q_W_m2']),
                                    Pe=_f(r['P_elec_W_m2']), W_heat=_f(r.get('W_heat_W_m2') or 0),
                                    zpp=_zpp(r)))
    return {**W(counts['worst'], counts['mid'], counts['best'],
                'double-layer cells where ASSUMED heat share covers hydraulic work (worst / mid / best eta_heat)',
                'Covering hydraulic work in the energy balance is not the same as having a compact 20 K heat engine. Carnot at 20 K is ~6.4%; eta_heat is ASSUMED below that. Compactness untested.',
                'eta_heat 0.5/1.5/4.0% ASSUMED'),
            'n': n, 'counts': counts, 'samples': samples}

def assist_power_cut_t3375u:
    """Single-phase thermosiphon assist: fraction of electric power remaining vs unassisted, mid, water double H 100, loop 10 m, tier M.
    worst/mid/best = remaining electric fraction at loop 0.1 m (block) / 3 m / 10 m, mid dT_loop, water double H 100, tier M."""
    base = _sel(mode='pumped-electric', fluid=WATER, kind='double', H_mm=100, tier='M', level='mid')[0]
    Pe0 = _f(base['P_elec_W_m2'])
    fr = {}
    for mode, key in (('assist-sp-thermosiphon-block-height', 'block'),
                      ('assist-sp-thermosiphon-loop-3m', '3m'),
                      ('assist-sp-thermosiphon-loop-10m', '10m')):
        r = _sel(mode=mode, fluid=WATER, kind='double', H_mm=100, tier='M', level='mid')[0]
        fr[key] = dict(Pe=_f(r['P_elec_W_m2']), frac=_f(r['P_elec_W_m2'])/Pe0 if Pe0 else 1, dP_passive=_f(r.get('dP_passive') or 0))
    return {**W(fr['block']['frac'], fr['3m']['frac'], fr['10m']['frac'],
                'remaining electric pump power / unassisted, water double H 100 mid tier M: block-height / 3 m loop / 10 m loop',
                'Assist cuts power; it does not raise q. Block-height head is almost nothing vs 10 kPa. A 10 m single-phase loop still may not cover mid or P.',
                'dT_loop mid 20 K; eta_pump mid ASSUMED'),
            'table': fr, 'Pe0': Pe0}

def sealed_choices_t3375u:
    C = [
        ('SC--1', 'optional design choice: treat a two-phase thermosiphon / steam-riser loop (the P43 applied as a mode, plus the filed PPA-17 claim 136 liquid thermosiphon) as the lead pump-free architecture for PN-3, and bench-test it against the pumped double-layer block. Not the until picked. Counsel must judge overlap with filed PPA-17 claim 136.'),
        ('SC--2', 'optional design choice: treat a capillary / loop-heat-pipe / combined gravity+capillary loop as a second pump-free mode and bench the ASSUMED capillary-limit and CHF numbers. Not the until picked.'),
        ('SC--3', 'optional design choice: keep a mechanical or heat-plus-power pump (the #27) as the default for mid/P single-phase water, and use passive heads only as assist. Not the until picked.'),
        ('SC--4', 'optional design choice: dielectric EHD as a no-moving-parts pump replacement (still uses electricity; assistant model of the ion/polarization words). Bench the ASSUMED PQ curve. Not the until picked. Water EHD/EOF stays a weaker mode.'),
        ('SC--5', 'optional design choice: do not use open elevated tanks or fuel-as-coolant as a pump-free story for this block; keep them named as modes only. Not the until picked.'),
    ]
    return {**W(len(C), len(C), len(C), 'new optional design choices',
                '%d sealed choices' % len(C), 'list'), 'choices': C}

def adopt_everywhere_t3375u:
    Mp = {
        'HPUMPNEED': 'pump_power_needed_',
        'HPUMPFREEBLK': 'pumpfree_block_height_',
        'HPUMPFREETP': 'pumpfree_tp_can_replace_',
        'HPUMPFREEBEST': 'pumpfree_best_vs_pumped_',
        'HEHD': 'ehd_vs_pumped_',
        'HHEATPUMP27': 'heat_driven_pump_',
        'HASSISTCUT': 'assist_power_cut_',
    }
    return {**W(len(Mp), len(Mp), len(Mp), 'keys mapped to sims', '%d keys mapped' % len(Mp), 'registry map'), 'map': Mp}

if __name__ == '__main__':
    rows, meta = run_scan
    print('rows', meta['n_rows'], 'elapsed', meta['elapsed_s'], 'cache', meta['cache_blocks'])

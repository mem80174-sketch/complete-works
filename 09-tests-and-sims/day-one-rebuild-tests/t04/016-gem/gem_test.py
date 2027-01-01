"""GEM (gel energy matter) whole-system tests, t04. Run from tests/t04: python3 016-gem/gem_test.py"""
import json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'common'))
from gelcell import cell, keff_from

IN = json.load(open(os.path.join(HERE, 'inputs.json')))
OUT = {}

# ---------------- validation ----------------
val = {}
H = 0.010
for kg in (0.2, 0.6, 2.0):
    r = cell(0.02, 0, H, kg, 1500, 5)
    val[f'bare_gel_k{kg}_ratio_to_closed_form'] = r['Tmax']/(1.0*(H/2)**2/(2*kg))
r = cell(0.00002, 0.017e-3, H, 0.6, 1500, 5)
val['dense_sheets_keff'] = keff_from(r, H); val['dense_sheets_parallel_rule'] = 0.85*1500 + 0.15*0.6
r1 = cell(0.0012, 0.017e-3, H, 0.6, 1500, 5, nx=30, ny=40); r2 = cell(0.0012, 0.017e-3, H, 0.6, 1500, 5, nx=120, ny=160)
val['grid_convergence_ratio_30x40_to_120x160'] = r1['Tmax']/r2['Tmax']
val['energy_balance_min'] = min(cell(p, t, H, 0.6, 1500, 5)['balance'] for p, t in ((0.02, 1e-3), (0.0012, 17e-6), (0.0005, 10e-6)))
val['energy_balance_max'] = max(cell(p, t, H, 0.6, 1500, 5)['balance'] for p, t in ((0.02, 1e-3), (0.0012, 17e-6), (0.0005, 10e-6)))
OUT['validation'] = val

# ---------------- thermal: layer resistance from module plane to coolant ----------------
# Reference job: the staged design's 10 mm core layer cooled on both faces (staged G14), same coolant layers on every side.
# Resistance R [m2K/W] = Tmax rise / heat flux leaving the cooled faces, per unit footprint.
def layer_R(p, ts, kg, kpar, kperp, H=0.010, sides=2, phi=0.0, kmod=None):
    r = cell(p, ts, H, kg, kpar, kperp, sides=sides, phi=phi, kmod=kmod)
    L = H/2 if sides == 2 else H
    flux = 1.0*(1 - r['graphite_share'])*L
    return r['Tmax']/flux, r['graphite_share']

def baseline_R(t_tim, k_tim, t_spr=0.0, k_spr=400.0, spread=1.0):
    # chips on a board or spreader, gap pad or TIM to the cold plate; spreading factor >=1 accounts for heat leaving a small die
    return spread*(t_tim/k_tim + t_spr/k_spr)

PGS = {10e-6: 1950, 17e-6: 1850, 25e-6: 1600, 40e-6: 1350, 50e-6: 1300, 70e-6: 1000, 100e-6: 700, 1e-3: 700}  # Panasonic PGS datasheet; 1 mm taken as 700 (conservative)
KPERP = 5.0

therm = {}
# baseline: TIM 50 to 100 um at 6 W/mK (silicone gap pad class), spreading 1 to 3
base = {}
for t in (50e-6, 100e-6, 200e-6):
    for s in (1.0, 2.0, 3.0):
        base[f'TIM{int(t*1e6)}um_spread{s:g}'] = baseline_R(t, 6.0, spread=s)
# baseline given the same freedom to add graphite: a PGS spreader under the board changes little when the board already sits on the cold plate;
# stacked baseline boards each get their own cold plate, so per-board resistance stays the TIM value.
therm['baseline_R_m2K_W'] = base
base_best = min(base.values); base_typ = base['TIM100um_spread2']

for kg in (0.2, 0.6, 1.2, 2.0):
    therm[f'filed_host_no_sheets_gel_k{kg}'] = {f'H{int(h*1e3)}mm': layer_R(0.02, 0, kg, 1500, KPERP, H=h)[0] for h in (0.002, 0.005, 0.010, 0.020)}

# graphite versions: sweep spacing and sheet thickness, both for the filed coarse example and for the closer spacing
def sweep(kg, H=0.010, sides=2, phi=0.0):
    rows = []
    for ts, kp in PGS.items:
        for p in np.geomspace(max(ts*1.5, 0.05e-3), 20e-3, 40):
            R, sh = layer_R(p, ts, kg, kp, KPERP, H=H, sides=sides, phi=phi, kmod=20.0 if phi else None)
            rows.append(dict(ts=ts, p=float(p), R=R, share=sh))
    return rows

for kg in (0.2, 0.6, 1.2):
    rows = sweep(kg)
    filed = [x for x in rows if x['ts'] == 1e-3 and abs(x['p'] - 0.02) < 1e-9]
    filedR = layer_R(0.020, 1e-3, kg, 700, KPERP)[0]
    best = min(rows, key=lambda x: x['R'])
    lim = {}
    for smax in (0.05, 0.10, 0.20):
        lim[f'share_le_{int(smax*100)}pct'] = min([x for x in rows if x['share'] <= smax], key=lambda x: x['R'])
    # modules must fit between sheets: gap p - ts at least the module size
    fit = {}
    for dm in (0.2e-3, 1.0e-3, 2.0e-3):
        fit[f'gap_ge_{dm*1e3:g}mm_module'] = min([x for x in rows if x['p'] - x['ts'] >= dm], key=lambda x: x['R'])
    best5 = lim['share_le_5pct']
    # staged optimum spacing about 1.24 mm, 17 um, normal case
    staged = layer_R(0.0012415, 17e-6, kg, 1850, KPERP)
    therm[f'graphite_gel_k{kg}'] = dict(filed_coarse_20mm_1mm_R=filedR, staged_spacing_R=staged[0], staged_share=staged[1],
        unconstrained_best_equal_freedom=best, share_limits=lim, module_fit=fit,
        fit_1mm_R_over_baseline_typical=fit['gap_ge_1mm_module']['R']/base_typ, fit_1mm_R_over_baseline_best=fit['gap_ge_1mm_module']['R']/base_best)
    # curve of R vs spacing for 10 um sheets
    therm[f'graphite_gel_k{kg}']['curve_10um'] = [dict(p_mm=x['p']*1e3, R=x['R'], share=x['share']) for x in rows if x['ts'] == 10e-6][::4]

# thickness sweep for the best close-spaced sheets: where does a gel body cooled only at its outer faces stay competitive
th = {}
for H in (0.002, 0.005, 0.010, 0.020, 0.050):
    rows = sweep(0.6, H=H)
    b = min([x for x in rows if x['p'] - x['ts'] >= 1.0e-3], key=lambda x: x['R'])
    th[f'H{int(H*1e3)}mm'] = dict(best_R=b['R'], p_mm=b['p']*1e3, ts_um=b['ts']*1e6, share=b['share'], over_baseline_typical=b['R']/base_typ)
therm['thickness_sweep_gel_k0.6'] = th
# one-sided cooling (container on one cold plate)
rows = sweep(0.6, H=0.010, sides=1)
b = min([x for x in rows if x['p'] - x['ts'] >= 1.0e-3], key=lambda x: x['R'])
therm['one_sided_cooling_H10mm_gel_k0.6'] = dict(best_R=b['R'], p_mm=b['p']*1e3, ts_um=b['ts']*1e6, bare_R=layer_R(0.02, 0, 0.6, 1500, 5, sides=1)[0])

# break-even gel conductivity without sheets (bare gel), and with sheets the gel k needed is read from sweeps
be = {}
for h in (0.002, 0.005, 0.010):
    L = h/2
    be[f'bare_gel_both_faces_H{int(h*1e3)}mm_k_needed_to_match_typical_baseline'] = L/(2*base_typ)
    be[f'bare_gel_both_faces_H{int(h*1e3)}mm_k_needed_to_match_best_baseline'] = L/(2*base_best)
therm['break_even'] = be
OUT['thermal'] = therm

# ---------------- power delivery: compute per wall watt ----------------
pw = {}
conv = IN['light_chain']['converter_eff']
eta_emit = IN['light_chain']['emitter_eff']
tr = {c: math.exp(-IN['light_chain']['attenuation_per_m'][c]*0.150) for c in ('worst','normal','best')}
for case in ('worst', 'normal', 'best'):
    eta = eta_emit[case]*tr[case]*conv
    pw[f'light_powered_{case}_chain_efficiency'] = eta
# prism edge optics shorten the path in the medium: staged G26 path 20 mm instead of 150 mm
att = IN['light_chain']['attenuation_per_m']['normal']
pw['prism_edge_path_gain_normal'] = math.exp(-att*0.020)/math.exp(-att*0.150)
eta_best_pub = 0.7536*math.exp(-att*0.020)*conv
pw['light_powered_best_published_laser_with_prism_path'] = eta_best_pub
pw['wired_delivery_efficiency'] = IN['wired_delivery_eff']['value']
# heat: every watt not delivered to modules is heat inside the unit, plus module power itself becomes heat
for case in ('worst', 'normal', 'best'):
    eta = pw[f'light_powered_{case}_chain_efficiency']
    pw[f'heat_per_compute_watt_light_{case}'] = 1/eta
pw['heat_per_compute_watt_wired'] = 1/IN['wired_delivery_eff']['value']
OUT['power_delivery'] = pw

# compute per wall watt at a fixed temperature limit: allowed module heat / (heat per compute watt) ... both limited by the same coolant
cpw = {}
dT_allow = 60.0  # junction limit 85 C over 25 C coolant
for name, R, eta in (
    ('baseline_potted_board', base_typ, IN['wired_delivery_eff']['value']),
    ('filed_host_wired_gel_k1.2_H10', therm['filed_host_no_sheets_gel_k1.2']['H10mm'], IN['wired_delivery_eff']['value']),
    ('filed_host_light_gel_k1.2_H10', therm['filed_host_no_sheets_gel_k1.2']['H10mm'], pw['light_powered_normal_chain_efficiency']),
    ('dec14_closer_graphite_wired', therm['graphite_gel_k0.6']['module_fit']['gap_ge_1mm_module']['R'], IN['wired_delivery_eff']['value']),
    ('dec14_closer_graphite_light', therm['graphite_gel_k0.6']['module_fit']['gap_ge_1mm_module']['R'], pw['light_powered_normal_chain_efficiency']),
    ('dec14_closer_graphite_light_best_published', therm['graphite_gel_k0.6']['module_fit']['gap_ge_1mm_module']['R'], eta_best_pub),
):
    q_allow = dT_allow/R  # W/m2 of footprint removed at the limit (module heat)
    cpw[name] = dict(R=R, module_heat_W_per_cm2_at_limit=q_allow/1e4, compute_W_per_cm2=q_allow/1e4,
                     wall_W_per_cm2=(q_allow/1e4)/eta, compute_per_wall_watt=eta)
OUT['compute_per_wall_watt'] = cpw

# ---------------- hardening and softening ----------------
# transient 1D conduction: time for the centre of a body to cross a trigger temperature, walls held at T_wall
def trigger_time(thick, alpha, T0, Twall, Ttrig, n=80):
    L = thick/2; dy = L/n; y = (np.arange(n)+0.5)*dy
    T = np.full(n, T0); t = 0.0
    dt = 0.2*dy*dy/alpha
    while True:
        Tn = T.copy
        for i in range(n):
            left = T[i-1] if i > 0 else T[i]  # symmetry at centre i=0
            if i < n-1: right = T[i+1]
            else: right = Twall + (Twall - T[i])  # wall midway between last cell and boundary
            Tn[i] = T[i] + alpha*dt/dy**2*(left - 2*T[i] + right)
        T = Tn; t += dt
        if (Twall > T0 and T[0] >= Ttrig) or (Twall < T0 and T[0] <= Ttrig): return t
        if t > 1e7: return float('inf')
a_gel = IN['gel_diffusivity']['value']
hard = {}
# check against Fourier: slab, centre reaches 90 percent of step at Fo ~ 0.38 (both faces)
tt = trigger_time(0.010, a_gel, 0.0, 1.0, 0.9)
hard['validation_Fo_at_90pct_centre'] = a_gel*tt/(0.005**2)
hard['validation_Fo_reference'] = 1.031  # analytic Fourier series, slab, centre at 90 percent of the step
for th_ in (0.002, 0.005, 0.010, 0.020):
    hard[f'agar_heat_release_centre_to_90C_{int(th_*1e3)}mm_s'] = trigger_time(th_, a_gel, 47.8, 110.0, 90.0)
    hard[f'poloxamer_warm_set_20_to_28C_wall48_{int(th_*1e3)}mm_s'] = trigger_time(th_, a_gel, 20.0, 48.0, 27.0)
hard['silicone_room_cure_h'] = [0.5, 4.0]
hard['published_high_entropy_gel_recovery_s'] = 28
hard['published_stiffness_switch_thermal_gels'] = [760, 1800]
OUT['hardening'] = hard

# ---------------- gel power body ----------------
pb = {}
cell_whkg = IN['lfp_cell_Wh_kg']['value']; pack_ratio = IN['pack_cell_mass_share']['value']
pb['baseline_lfp_pack_Wh_kg'] = cell_whkg*pack_ratio
for fc in (0.5, 0.7, 0.8):
    for fb in (0.5, 0.8, 1.0):
        pb[f'cell_mass_share{fc}_battery_share{fb}_Wh_kg'] = cell_whkg*fc*fb + IN['supercap_Wh_kg']['value']*fc*(1-fb)
# break-even: gel must itself store energy so the body matches the pack
for fc in (0.5, 0.7):
    need = (pb['baseline_lfp_pack_Wh_kg'] - cell_whkg*fc)/(1-fc)
    pb[f'break_even_gel_Wh_kg_cell_share{fc}'] = need
OUT['power_body'] = pb

# ---------------- GEM silicon hybrid (gel based) ----------------
hy = {}
# substrate under a thinned die: heat leaves through the substrate to a spreader, or sideways through the die to the gel around it
k_si = 148.0
hy['baseline_bulk_silicon_substrate_k'] = k_si
for kg in (0.2, 0.6, 2.0):
    hy[f'gel_substrate_resistance_ratio_vs_silicon_k{kg}'] = k_si/kg
# silicon particles in gel: Maxwell upper estimate
def maxwell(km, kp, phi): return km*(2*km + kp + 2*phi*(kp-km))/(2*km + kp - phi*(kp-km))
for phi in (0.3, 0.5, 0.64):
    hy[f'silicon_particle_gel_phi{phi}_k_gel0.6'] = maxwell(0.6, k_si, phi)
hy['break_even_hybrid_k_to_match_silicon'] = k_si
hy['break_even_hybrid_k_to_match_polyimide_flex_substrate'] = 0.46
# bending: 25 um silicon island, surface strain = (t/2)/R
for R in (6.2e-3, 8.1e-3, 20e-3):
    hy[f'strain_25um_Si_at_R{R*1e3:g}mm_pct'] = 12.5e-6/R*100
# stiffness switch: soft state modulus sets bend force; hard state sets vibration lock. Published SMP 12 MPa to 2.4 GPa (filed table), ratio 200
hy['published_smp_switch_ratio'] = 2400/12
OUT['silicon_hybrid'] = hy


# ---------------- shock: module on a gel layer vs on a stiff potting or board mount ----------------
# half-sine base shock, peak a0, duration tp. Single degree of freedom, damping ratio zeta.
def shock_peak(fn, zeta, a0, tp, dt=None):
    wn = 2*math.pi*fn
    dt = dt or min(tp/400, 1/(fn*400))
    x = v = 0.0; t = 0.0; peak = 0.0
    T_end = tp + 6/fn
    while t < T_end:
        ab = a0*math.sin(math.pi*t/tp) if t < tp else 0.0
        def acc(x, v, t):
            ab = a0*math.sin(math.pi*t/tp) if t < tp else 0.0
            return -2*zeta*wn*v - wn*wn*x - ab
        # RK4 on relative displacement
        k1x, k1v = v, acc(x, v, t)
        k2x, k2v = v+dt/2*k1v, acc(x+dt/2*k1x, v+dt/2*k1v, t+dt/2)
        k3x, k3v = v+dt/2*k2v, acc(x+dt/2*k2x, v+dt/2*k2v, t+dt/2)
        k4x, k4v = v+dt*k3v, acc(x+dt*k3x, v+dt*k3v, t+dt)
        x += dt/6*(k1x+2*k2x+2*k3x+k4x); v += dt/6*(k1v+2*k2v+2*k3v+k4v); t += dt
        peak = max(peak, abs(wn*wn*x + 2*zeta*wn*v))
    return peak/a0
sh = {}
sh['validation_rigid_mount_fn_over_fp_100'] = shock_peak(100/0.001, 0.05, 1.0, 0.001)
for tp in (0.0005, 0.001, 0.005):
    for fn, lab in ((20000, 'stiff_potted_or_board_20kHz'), (2000, 'firm_gel_2kHz'), (500, 'soft_gel_500Hz'), (150, 'very_soft_gel_150Hz')):
        for z in (0.05, 0.2):
            sh[f'tp{tp*1e3:g}ms_{lab}_zeta{z}'] = shock_peak(fn, z, 1.0, tp)
sh['note'] = 'Mount natural frequency depends on gel modulus and layer thickness, which are unmeasured for the gel. Frequency ratio fn*tp below about 0.25 isolates.'
OUT['shock'] = sh

json.dump(OUT, open(os.path.join(HERE, 'results.json'), 'w'), indent=1)
print(json.dumps({k: OUT[k] for k in ('validation', 'power_delivery', 'compute_per_wall_watt', 'hardening', 'power_body', 'silicon_hybrid', 'shock')}, indent=1))
t = OUT['thermal']
print(json.dumps({k: v for k, v in t.items}, indent=1)[:9000])

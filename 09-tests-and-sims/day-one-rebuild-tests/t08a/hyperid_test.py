"""HyperID tests, t08a: gel computing (the HyperID all-in-one) and HyperID standalone,
with GEM and three-tier interconnect combinations. Run from tests/t08a: python3 hyperid_test.py"""
import json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'common'))
from gelcell import cell
IN = json.load(open(os.path.join(HERE, 'inputs.json')))
OUT = {}
Q = IN['design_load_W']['value']
A_SLAB = IN['display_slab_area_m2']['value']; A_CORE = IN['console_core_area_m2']['value']
H = IN['layer_thickness_m']['value']
R_CP = IN['cold_plate_R_m2K_W']['value']
T_IN = IN['coolant_inlet_C']['value']; T_LIM = IN['junction_limit_C']['value']
LOADS = {'display_slab_1550_W_m2': A_SLAB, 'console_core_73492_W_m2': A_CORE}

# ---------------- validation of the conduction cell ----------------
val = {}
for kg in (0.2, 0.6, 2.0):
    r = cell(0.02, 0, H, kg, 1500, 5)
    val[f'bare_k{kg}_ratio_to_closed_form'] = r['Tmax']/(1.0*(H/2)**2/(2*kg))
val['energy_balance'] = [cell(p, t, H, 0.6, 1850, 5)['balance'] for p, t in ((0.02, 0), (0.0012415, 17e-6))]
OUT['validation'] = val

def R_layer(p, ts, kg, kpar=1850, kperp=5.0, Hh=H, phi=0.0, kmod=None):
    """resistance from hottest plane to cooled faces, m2K/W of footprint, both faces cooled"""
    r = cell(p, ts, Hh, kg, kpar, kperp, phi=phi, kmod=kmod)
    flux = 1.0*(1 - r['graphite_share'])*(Hh/2)
    return r['Tmax']/flux, r['graphite_share']

# ---------------- 1. power delivery ----------------
lc = IN['light_chain']; wc = IN['wired_chain']
pw = {}
cases = ('worst', 'normal', 'best')
for i, c in enumerate(cases):
    common = lc['ACDC'][i]*lc['driver'][i]
    for path, L in (('path20mm', 0.020), ('path150mm', 0.150)):
        eta = common*lc['emitter'][i]*lc['wall'][i]*math.exp(-lc['attenuation_per_m'][i]*L)*lc['capture'][i]*lc['pv'][i]*lc['module_converter'][i]
        pw[f'light_{c}_{path}_efficiency'] = eta
        pw[f'light_{c}_{path}_module_W_at_{Q:.0f}W'] = eta*Q
    # wired: share by wire (ACDC, cable, module converter), rest by light
    s = wc['wired_share'][i]
    wired = lc['ACDC'][i]*wc['cable'][i]*lc['module_converter'][i]
    light = pw[f'light_{c}_path20mm_efficiency']
    pw[f'wired_fix_{c}_share{s}_efficiency'] = s*wired + (1-s)*light
    pw[f'wired_fix_{c}_share{s}_module_W'] = (s*wired + (1-s)*light)*Q
    pw[f'wired_full_{c}_efficiency'] = wired
    pw[f'wired_full_{c}_module_W'] = wired*Q
    base = lc['ACDC'][i]*0.95*0.95  # board: ACDC, bus converter, point-of-load regulator (assumed 0.95 each)
    pw[f'baseline_board_{c}_efficiency'] = base
    pw[f'baseline_board_{c}_module_W'] = base*Q
OUT['power_delivery'] = pw

# ---------------- 2. heat at the design loads ----------------
def module_rise(R_int, area, heat_W, h_extra=0.0):
    return heat_W/area*(R_int + R_CP) + h_extra

therm = {}
media = {
  'gel_k0.2_no_channels': R_layer(0.02, 0, 0.2)[0],
  'gel_k0.6_no_channels': R_layer(0.02, 0, 0.6)[0],
  'gel_k2.0_no_channels': R_layer(0.02, 0, 2.0)[0],
  'gel_k0.6_filed_coarse_graphite_1mm_at_20mm': R_layer(0.020, 1e-3, 0.6, 700)[0],
  'GEM_closer_graphite_staged_17um_1.24mm_gel0.6': R_layer(0.0012415, 17e-6, 0.6)[0],
  'GEM_closer_graphite_best_fit_1mm_modules_100um_1.12mm': R_layer(0.00112, 100e-6, 0.6, 700)[0],
  'GEM_closer_graphite_best_fit_0.2mm_modules_50um_0.27mm': R_layer(0.00027, 50e-6, 0.6, 1300)[0],
  'baseline_board_TIM100um_6WmK': 100e-6/6.0,
}
# crystal units inside gel: dispersed bodies of conductivity about silicon 148; loading 0.30 filed
for phi in (0.01, 0.30):
    therm_key = f'gel_k0.6_with_crystal_units_loading{phi}'
    media[therm_key] = R_layer(0.02, 0, 0.6, phi=phi, kmod=148.0)[0]
    media[therm_key+'_GEM_graphite'] = R_layer(0.0012415, 17e-6, 0.6, phi=phi, kmod=148.0)[0]
# mixed HyperID plain modules (silicon chiplets, k 148) and crystal units: both silicon class, so same conduction as above
for lname, area in LOADS.items():
    rows = {}
    for mname, R in media.items():
        row = {'R_m2K_W': R}
        for pname, eta in (('light_normal', pw['light_normal_path20mm_efficiency']),
                           ('wired_fix_normal', pw['wired_fix_normal_share0.8_efficiency']),
                           ('wired_full_normal', pw['wired_full_normal_efficiency']),
                           ('baseline_board', pw['baseline_board_normal_efficiency'])):
            if mname.startswith('baseline') and pname != 'baseline_board':
                continue
            if (not mname.startswith('baseline')) and pname == 'baseline_board':
                continue
            heat = Q  # every wall watt ends as heat inside the unit (module heat plus conversion losses)
            dT = module_rise(R, area, heat)
            # capacity: module power the unit can take before the hottest module plane hits the limit
            cap_heat = (T_LIM - T_IN)/(R + R_CP)*area
            row[pname] = {'heat_W': heat, 'rise_K': dT, 'hottest_C': T_IN + dT,
                          'max_wall_W_before_limit': cap_heat, 'max_module_W_before_limit': cap_heat*eta,
                          'module_W_at_design_load': eta*Q}
        rows[mname] = row
    therm[lname] = rows
# cold plate sensitivity on the slab
sens = {}
for rcp in IN['cold_plate_R_m2K_W']['range']:
    sens[f'cold_plate_{rcp}'] = {m: Q/A_SLAB*(R + rcp) for m, R in media.items()}
therm['slab_rise_K_cold_plate_sensitivity'] = sens
OUT['heat'] = therm

# ---------------- 3. circulation and vortex flow ----------------
# Circulated liquid or gas carries heat out of the layer to an external cooler.
# Slot flow along the layer length L, gap H. Laminar fully developed slot: Nu = 7.54 (both walls heated), f*Re = 96.
# Module-to-fluid film for suspended modules: Ranz-Marshall Nu = 2 + 0.6 Re_d^0.5 Pr^(1/3).
fl = IN['fluids']
def circ(fname, area, d_mod, u, heat=Q, Hh=H, pump_eff=0.3):
    f = fl[fname]; L = math.sqrt(area); W = area/L
    Dh = 2*Hh
    Re = f['rho']*u*Dh/f['mu']; Pr = f['mu']*f['cp']/f['k']
    Nu = 7.54 if Re < 2300 else 0.023*Re**0.8*Pr**0.4
    h_wall = Nu*f['k']/Dh
    Re_d = f['rho']*u*d_mod/f['mu']
    h_mod = (2 + 0.6*math.sqrt(Re_d)*Pr**(1/3))*f['k']/d_mod
    # module surface per footprint: modules of volume share 0.3 in layer H
    a_mod = 0.3*Hh*6/d_mod
    R_film = 1/(h_mod*a_mod)
    R_wall = 1/h_wall
    mdot = f['rho']*u*Hh*W
    dT_fluid = heat/(mdot*f['cp'])
    fD = 96/Re if Re < 2300 else 0.316*Re**-0.25
    dp = fD*(L/Dh)*0.5*f['rho']*u*u
    Ppump = dp*mdot/f['rho']/pump_eff
    # the stream leaves the layer and gives its heat to the external cooler; the cooled faces of the layer are not the path
    rise = heat/area*R_film + dT_fluid  # modules near the outlet see the full fluid rise
    return dict(Re=Re, h_wall=h_wall, h_mod=h_mod, R_film=R_film, R_wall=R_wall, flow_L_min=mdot/f['rho']*6e4,
                fluid_rise_K=dT_fluid, dp_Pa=dp, pump_W=Ppump, module_rise_K=rise)

flow = {}
for lname, area in LOADS.items():
    for fname in ('water_gel', 'fluorocarbon_FC72', 'dielectric_oil', 'air'):
        for d_mod in (2e-4, 1e-3):
            # fair choice: lowest speed that holds the module rise at or under 10 K; if none, the speed with the lowest rise
            best = None; low = None
            for u in np.geomspace(1e-4, 5.0, 120):
                c = circ(fname, area, d_mod, float(u))
                if low is None or c['module_rise_K'] < low[2]['module_rise_K']:
                    low = (0, float(u), c)
                if best is None and c['module_rise_K'] <= 10.0:
                    best = (0, float(u), c)
            if best is None: best = low
            c = best[2]
            # laminar validity: slot Nu 7.54 only for Re<2300; flag
            flow[f'{lname}|{fname}|mod{d_mod*1e3:g}mm'] = dict(u_m_s=best[1], laminar_slot=c['Re'] < 2300, **c)
# passive natural convection (lava-lamp style) in a liquid layer: check Rayleigh number
g = 9.81
nat = {}
for fname, beta in (('water_gel', 2.1e-4), ('fluorocarbon_FC72', 1.6e-3), ('dielectric_oil', 7e-4)):
    f = fl[fname]
    for lname, area in LOADS.items():
        dT = 10.0
        Ra = g*beta*dT*H**3/(f['mu']/f['rho'] * f['k']/(f['rho']*f['cp']))
        nat[f'{fname}|{lname}'] = dict(Ra_at_10K=Ra, convection_starts=Ra > 1708)
flow['natural_convection_check'] = nat

# vortex / spin sorting: laminar Couette between counter-rotating cylinders, torque T = 4 pi mu L r1^2 r2^2 w /(r2^2-r1^2)
vor = {}
for fname in ('water_gel', 'fluorocarbon_FC72', 'dielectric_oil'):
    f = fl[fname]
    for r2 in (0.05, 0.15):
        r1 = r2 - 0.005; Lc = 2*r2
        for rpm in (60, 300, 1000):
            w = rpm*2*math.pi/60
            dd = 0.005
            w = 0.5*w  # counter-rotating pair: each wall turns at half the relative speed
            Tq = 4*math.pi*f['mu']*Lc*r1**2*r2**2*(2*w)/(r2**2 - r1**2)  # relative speed of counter rotation
            Re_d = (2*w)*r1*dd*f['rho']/f['mu']
            Ta = Re_d*math.sqrt(dd/r1)
            P_lam = Tq*2*w
            # turbulent Taylor-Couette torque: G = 0.5*Ta^1.5 (order-of-magnitude fit to published torque scalings, valid Ta >~ 400)
            nu = f['mu']/f['rho']
            G = 0.5*Ta**1.5
            Tturb = G*f['rho']*nu**2*Lc
            P_turb = Tturb*2*w
            P = P_lam  # laminar Couette formula; turbulent flow raises torque, so this is a lower bound
            # published torque scaling for turbulent Taylor-Couette is steeper than laminar; keep the larger of the two as a bound check
            P_upper = max(P_lam, P_turb)
            vor[f'{fname}|r{r2}|{rpm}rpm'] = dict(spin_power_W=P, laminar_formula_W=P_lam, turbulent_formula_W=P_turb, Taylor=Ta, laminar=Ta < 41.3)
flow['vortex_spin'] = vor
# spin sorting time, filed: 15.2 s for 200 um module across half radius at 300 rpm, r 0.15
OUT['flow'] = flow

# ---------------- 4. links between modules: three-tier interconnect inside the medium ----------------
lk = IN['links']
links = {}
for d_mod, phi in ((2e-4, 0.3), (1e-3, 0.3), (3e-3, 0.3)):
    pitch = d_mod*(0.64/phi)**(1/3)
    links[f'neighbour_pitch_mod{d_mod*1e3:g}mm_share{phi}'] = pitch
def e_copper(Lmm): return lk['copper_fJ_per_mm']*Lmm
def e_opt(Lmm, overhead): return overhead  # short hops: conversion overhead dominates
hop = {}
for dist_mm in (0.3, 1.5, 4.5, 10, 50, 150):
    hop[f'{dist_mm}mm'] = dict(copper_fJ=e_copper(dist_mm), short_reach_PHY_fJ=lk['short_reach_PHY_fJ'],
        optics_CPO_fJ=lk['CPO_pJ']*1000, optics_assumed_overhead_fJ=lk['optical_overhead_assumed_fJ'], wireless_fJ=lk['wireless_pJ']*1000)
links['hop_energy_fJ'] = hop
# optical path through the medium: attenuation and scattering by suspended modules.
# geometric scattering by opaque modules: extinction ~ 1.5*phi/d (projected area per volume, Qext 2)
scat = {}
for d_mod in (2e-4, 1e-3, 3e-3):
    for phi in (0.05, 0.3):
        mu_ext = 1.5*phi/d_mod
        scat[f'mod{d_mod*1e3:g}mm_share{phi}'] = dict(extinction_per_m=mu_ext, transmission_20mm=math.exp(-mu_ext*0.02), mean_free_path_mm=1000/mu_ext)
links['module_scattering'] = scat
OUT['links'] = links

# ---------------- 5. diode-made media ----------------
# D1 polymer diode network: transit-limited switching f = mu V / L^2 (filed), mu 0.01 to 10 cm2/Vs, L 1 to 10 um
dio = {}
for mu in (0.01, 1.0, 10.0):
    for Lum in (1, 3, 10):
        f = mu*1e-4*1.0/(Lum*1e-6)**2
        dio[f'D1_mu{mu}_L{Lum}um_Hz'] = f
# density: junctions per area if each junction occupies L^2 to (3L)^2
for Lum in (1, 10):
    dio[f'D1_junctions_per_cm2_L{Lum}um_pitch_L'] = 1e-4/(Lum*1e-6)**2
# silicon reference: a modern logic die has order 1e8 transistors per mm2 = 1e10 per cm2, GHz clocks (public order of magnitude)
dio['silicon_transistors_per_cm2_order'] = 1e10
# D2 micro-diode fluid: contact resistance penalty filed; alignment field
dio['D2_alignment_field_kV_m'] = {'1um': 27.2, '2.5um': 6.88, '5um': 2.43}
# D3 cryogenic: cooling cost. Carnot from 4.2 K to 300 K = 70.4 W/W; real 4 K cryocoolers about 1 percent of Carnot or less
carnot = 300/4.2 - 1
dio['D3_carnot_W_per_W_at_4K'] = carnot
for frac in (0.003, 0.01, 0.03):
    dio[f'D3_wall_W_per_W_removed_at_{frac}_of_carnot'] = carnot/frac
OUT['diode_media'] = dio

# ---------------- 6. GEM silicon hybrid carrying HyperID modules ----------------
hyb = {}
for kh in (0.2, 0.6, 2.0, 3.7):
    for t in (25e-6, 100e-6, 500e-6):
        R = t/kh
        hyb[f'hybrid_k{kh}_t{int(t*1e6)}um'] = dict(R_m2K_W=R, slab_rise_K=Q/A_SLAB*R, core_rise_K=Q/A_CORE*R)
hyb['break_even_k_to_match_silicon_148'] = 148.0
hyb['break_even_k_to_match_polyimide_0.46'] = 0.46
OUT['gem_silicon_hybrid'] = hyb

# ---------------- 7. standalone vessel: radio readout loss ----------------
# dielectric heating P = w eps0 eps'' E^2 ; loss tangent
eps0 = 8.854e-12
rf = {}
for fname, epsr, tand in (('fluorocarbon_FC72', 1.75, 3e-4), ('dielectric_oil', 2.2, 1e-3), ('water_gel', 78.0, 0.134)):
    for f in (2.45e9, 5.82e6):
        for E in (1e3, 1e4):
            P = 2*math.pi*f*eps0*epsr*tand*E*E
            rf[f'{fname}|{f:.3g}Hz|E{E:g}'] = dict(P_W_per_m3=P, P_W_in_1_litre=P/1000)
OUT['radio_readout'] = rf

json.dump(OUT, open(os.path.join(HERE, 'results.json'), 'w'), indent=1)
print('done')

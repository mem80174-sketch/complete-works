#!/usr/bin/env python3
# Dec 11, 2026 physics check for packet JX-PPA-048 additions. Every output is labelled.
import json, math
out = {}
g = 9.80665            # standard gravity, PUBLISHED (exact by definition)
rho_si = 2329.0        # silicon density kg/m3 at 25 C, PUBLISHED (used as module density proxy, ASSUMED)
rho_gel = 1000.0       # water-class hydrogel, ASSUMED
kB = 1.380649e-23      # PUBLISHED exact
T = 298.15
# ---- 1. carrier mass vs heavy-gel baseline
def cfrac(phi, rho_c, rho_m=rho_si):
    mc = (1-phi)*rho_c; mm = phi*rho_m
    return mc/(mc+mm)
rows = []
for phi in (0.30, 0.64):   # 0.64 = random close packing share, PUBLISHED about; 0.30 ASSUMED
    base = cfrac(phi, rho_gel)
    r = {'phi': phi, 'baseline_carrier_mass_fraction': round(base,6)}
    for k in (10, 20, 50):
        r['carrier_fraction_at_%dx_lighter'%k] = round(cfrac(phi, rho_gel/k),6)
        r['carrier_mass_per_module_mass_reduction_%dx'%k] = round(((1-phi)*rho_gel/(phi*rho_si)) / ((1-phi)*rho_gel/k/(phi*rho_si)),6)
    # density reduction needed to hit 15% and 5%
    for target in (0.15, 0.05):
        # f = a/(a+b) => a = f b/(1-f); rho_c = a/(1-phi)
        b = phi*rho_si; a = target*b/(1-target); rc = a/(1-phi)
        r['carrier_density_for_%d_percent'%round(target*100)] = round(rc,4)
        r['density_reduction_factor_for_%d_percent'%round(target*100)] = round(rho_gel/rc,4)
    rows.append(r)
out['carrier_mass'] = rows
# thin conformal skin: shell of thickness t around a module of radius R
skin = []
for R_um in (100.0, 500.0):
    for t_um in (2.0, 5.0, 10.0):
        vol_ratio = (1+t_um/R_um)**3 - 1
        f = vol_ratio*rho_gel/(vol_ratio*rho_gel + rho_si)
        base64 = cfrac(0.64, rho_gel)
        skin.append({'R_um':R_um,'t_um':t_um,'skin_volume_per_module_volume':round(vol_ratio,6),'carrier_mass_fraction':round(f,6),
                     'vs_phi_0.64_heavy_gel_baseline_x_lower': round(base64/f,4)})
out['thin_skin'] = skin
# ---- 2. hold stress needed (relation of spec 6.13): tau >= 0.0953333 R drho g   [(2/3)(0.143)]
hold = []
for R_um in (100.0, 500.0):
    R = R_um*1e-6
    for name, rc in (('heavy gel 1000',1000.0),('10x lighter 100',100.0),('50x lighter 20',20.0)):
        d = rho_si - rc
        hold.append({'R_um':R_um,'carrier':name,'delta_rho':d,'tau_min_Pa': round((2/3)*0.143*R*d*g,6)})
out['hold_stress'] = hold
# ---- 3. heat: adiabatic rise rate at 1 kW per litre (spec 6.2, ASSUMED 0.01 W x 100000)
P = 1.0e6   # W/m3
cv = {'heavy hydrogel (1000 kg/m3, 4181.3 J/kgK water-class)': 1000.0*4181.3,
      'foam-gel 100 kg/m3 (ASSUMED 1500 J/kgK)': 100.0*1500.0,
      'aerogel-web 20 kg/m3 (ASSUMED 1000 J/kgK)': 20.0*1000.0}
heat = {}
for k,v in cv.items():
    heat[k] = {'rho_c_J_per_m3K': round(v,1), 'rise_rate_K_per_s': round(P/v,6), 'seconds_for_10K': round(10*v/P,6)}
out['heat_soak_1kW_per_L'] = heat
# coolant needed is set by the heat load, not the carrier: 1 kW, 10 K, water-class coolant
out['coolant_L_per_min_per_kW_10K'] = round(1000.0/(4181.3*10.0*0.997)*60.0,6)  # 997 kg/m3 -> L/min
# heat reuse: Carnot upper bound for work from 60 C coolant to 20 C ambient (DERIVED limit, not a plan)
out['carnot_limit_60C_to_20C'] = round(1-293.15/333.15,6)
# ---- 4. diode-media bounds
# (b) organic diode gel: transit-limited f = mu V / L^2
org = []
for mu_cm in (0.01, 0.1, 1.0, 10.0):
    for L_um in (1.0, 3.0, 10.0):
        mu = mu_cm*1e-4; L = L_um*1e-6; V = 1.0
        org.append({'mu_cm2_per_Vs':mu_cm,'L_um':L_um,'V':V,'f_transit_Hz': mu*V/L**2})
out['organic_transit'] = org
# (c) micro-diode slurry: RC cutoff, GaAs-class junction
eps0 = 8.8541878128e-12; epsr = 12.9   # GaAs relative permittivity, PUBLISHED about
slurry = []
for d_um in (2.0, 5.0, 10.0):
    for W_um in (0.2, 0.5):
        A = math.pi*(d_um*1e-6/2)**2
        Cj = epsr*eps0*A/(W_um*1e-6)
        for Rs in (10.0, 100.0, 1.0e3):
            slurry.append({'d_um':d_um,'W_um':W_um,'Cj_F':Cj,'Rs_ohm':Rs,'fc_Hz':1/(2*math.pi*Rs*Cj)})
out['slurry_rc'] = slurry
# contact resistance between loose particles: RC with added Rc
contact = []
d=5e-6; W=0.5e-6; Cj = epsr*eps0*math.pi*(d/2)**2/W
for Rc in (10.0, 1e3, 1e5, 1e6):
    contact.append({'Rc_ohm':Rc,'Cj_F':Cj,'fc_Hz':1/(2*math.pi*(100.0+Rc)*Cj)})
out['contact_limited'] = contact
# alignment: induced-dipole energy U = 2 pi eps_m eps0 a^3 K E^2 ; field for U = 10 kT
align = []
for a_um in (1.0, 2.5, 5.0):
    a = a_um*1e-6; eps_m = 2.0; K = 0.5
    E = math.sqrt(10*kB*T/(2*math.pi*eps_m*eps0*a**3*K))
    align.append({'a_um':a_um,'eps_m':eps_m,'K':K,'E_V_per_m':E,'E_V_per_um':E*1e-6})
out['alignment_field_for_10kT'] = align
# (d) superconducting array
two_e_over_h = 483597.8484   # GHz per volt, 2e/h (CODATA 2018, exact from SI constants) => 483.5978484 GHz/mV
jj = []
for icrn_mV in (0.1, 0.2, 0.5, 1.0):
    jj.append({'IcRn_mV':icrn_mV,'f_c_GHz': two_e_over_h*icrn_mV*1e-3})
out['superconducting_characteristic'] = jj
Phi0 = 2.067833848e-15
out['Phi0_Wb'] = Phi0
out['flux_quantum_energy_J_at_Ic_100uA'] = Phi0*100e-6
out['helium_bp_K'] = 4.222
# ---- 5. golden-ratio timing vs rational ratios: near-coincidences of two pulse trains over N periods
phi_g = (1+5**0.5)/2
def near(ratio, N=100000, eps=0.01):
    # pulse k of train A at time k; train B period = ratio; phase of A relative to B period
    cnt = 0; mind = 1.0
    for k in range(1, N+1):
        x = (k/ratio) % 1.0
        d = min(x, 1-x)
        if d < eps: cnt += 1
        if d < mind: mind = d
    return cnt, mind
gold = []
for name, r in (('golden 1.6180339887', phi_g), ('rational 3/2', 1.5), ('rational 2', 2.0), ('rational 8/5', 1.6), ('rational 1.618 (rounded)', 1.618), ('sqrt2 1.41421356', 2**0.5)):
    c, m = near(r)
    gold.append({'ratio':name,'near_coincidences_of_100000':c,'expected_if_uniform':2000,'min_phase_gap':m, 'N_times_min_gap': 100000*m})
out['golden_timing'] = gold
# first N = 1..N points: min gap bound for golden rotation (Hurwitz); N*min_gap -> 1/sqrt(5)=0.4472136 at best-approximable limit (DERIVED from Hurwitz 1891 PUBLISHED)
out['hurwitz_constant'] = 1/5**0.5
# reference-branch tap: power fraction eps removed from main channel
tap = []
for e in (0.001, 0.01, 0.05):
    tap.append({'tap_fraction':e,'main_insertion_loss_dB': 10*math.log10(1-e), 'reference_level_dB': 10*math.log10(e)})
out['tap'] = tap
# delay split: long/short branch, delay = dL / v ; light in glass n=1.468 ASSUMED, 10 cm vs 16.18 cm
for_n = 1.468; c0 = 299792458.0
dL = 0.1618033988749895-0.1
out['split_delay_ns_for_10cm_vs_golden_16.18cm_glass_n1.468'] = dL*for_n/c0*1e9
json.dump(out, open('/workspace/legal/09-new-ideas/packet-B2-hyperid-gel-medium/src/PHYSICS-CHECK-DEC11.json','w'), indent=1)
print(json.dumps(out, indent=1)[:9000])

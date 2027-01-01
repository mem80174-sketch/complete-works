#!/usr/bin/env python3
"""All-in-one pressure-contained fluid/gel vortex with radio-wave drive/readout: physics feasibility and hard limits.
Public physics only. Nothing built or measured. No claims. Tags: [PUBLISHED] [MODELED] [DERIVED] [ASSUMED]."""
import math, json, cmath
c=299792458.0; eps0=8.8541878128e-12; mu0=4e-7*math.pi; kB=1.380649e-23; h=6.62607015e-34
R={}
# ---------- fluids [PUBLISHED values noted in the report; ASSUMED where marked]
fluids = {
 "water 20C":            dict(rho=998.2, nu=1.0034e-6, cp=4182.0, k=0.598, eps_s=80.1, tau=9.36e-12, eps_inf=5.5, sigma=5.5e-6),   # [PUBLISHED] Kaatze Debye (water)
 "tap water":            dict(rho=998.2, nu=1.0034e-6, cp=4182.0, k=0.598, eps_s=80.1, tau=9.36e-12, eps_inf=5.5, sigma=0.05),    # sigma [ASSUMED]
 "seawater 35 psu":      dict(rho=1025.0, nu=1.05e-6, cp=3990.0, k=0.6, eps_s=74.0, tau=9.4e-12, eps_inf=5.5, sigma=4.0),         # [ASSUMED] eps_s, sigma 4 S/m [PUBLISHED approx]
 "FC-72 (3M)":           dict(rho=1680.0, nu=0.38e-6, cp=1100.0, k=0.057, eps_s=1.75, tau=0.0, eps_inf=1.75, sigma=0.0, tand=3e-4), # eps 1.75 and tand <0.0003 at 1 kHz [PUBLISHED, 3M]; rho,nu,cp,k [ASSUMED typical]
 "mineral/silicone oil 10 cSt": dict(rho=930.0, nu=10e-6, cp=1500.0, k=0.15, eps_s=2.7, tau=0.0, eps_inf=2.7, sigma=0.0, tand=1e-3), # [ASSUMED typical]
 "water-based gel (hydrogel-like)": dict(rho=1000.0, nu=1.0e-6, cp=4000.0, k=0.6, eps_s=78.0, tau=9.4e-12, eps_inf=5.5, sigma=0.05), # [ASSUMED] ionic content
}
def eps_c(fl, f):
    w=2*math.pi*f
    if fl["tau"]>0:
        e = fl["eps_inf"] + (fl["eps_s"]-fl["eps_inf"])/(1+1j*w*fl["tau"])
        e = e - 1j*fl["sigma"]/(eps0*w)
    else:
        e = fl["eps_s"]*(1 - 1j*fl["tand"]) - 1j*fl["sigma"]/(eps0*w)
    return e
def penetration(fl,f):
    w=2*math.pi*f
    e=eps_c(fl,f)
    k=w/c*cmath.sqrt(e)
    alpha=abs(k.imag)      # field attenuation 1/m
    return {"eps_real":e.real,"eps_imag":-e.imag,"tan_delta":-e.imag/e.real,"field_skin_depth_m":1/alpha if alpha>0 else float('inf'),
            "power_depth_m":1/(2*alpha) if alpha>0 else float('inf'),"wavelength_in_medium_m":2*math.pi/abs(k.real)}
freqs=[1e6,1e7,1e8,433e6,915e6,2.45e9,1e10,2.4e10,1e11]
rf={}
for n,fl in fluids.items():
    rf[n]={("%g"%f):penetration(fl,f) for f in freqs}
R["rf_penetration"]=rf
# dielectric heating at given RMS field E: P = w eps0 eps'' E^2 ; dT/dt = P/(rho cp)
heat={}
for n,fl in fluids.items():
    heat[n]={}
    for f in (1e8,2.45e9,1e10):
        e=eps_c(fl,f); w=2*math.pi*f
        for E in (1e3,1e4,1e5):
            P=w*eps0*(-e.imag)*E*E
            heat[n][("%g_Hz_E%g"%(f,E))]={"P_W_m3":P,"dT_dt_K_s":P/(fl["rho"]*fl["cp"])}
R["dielectric_heating"]=heat
# conductive-fluid induction skin depth: seawater and a liquid metal (Galinstan sigma 3.46e6 S/m [PUBLISHED approx])
cond={}
for n,s in (("seawater",4.0),("Galinstan",3.46e6),("mercury",1.04e6)):
    cond[n]={("%g"%f):math.sqrt(2/(2*math.pi*f*mu0*s)) for f in (1e3,1e4,1e5,1e6,1e7)}
R["induction_skin_depth_m"]=cond
# ---------- Taylor-Couette and vortex timing
tc={}
d_gap=0.005; R1=0.045; R2=R1+d_gap
for n,fl in fluids.items():
    nu=fl["nu"]
    # narrow-gap Ta = Omega^2 R1 d^3 / nu^2 ; critical 1708 [PUBLISHED]
    Om_c=math.sqrt(1708*nu**2/(R1*d_gap**3))
    Re_c=Om_c*R1*d_gap/nu
    # viscous decay of a column of radius Rc: tau = Rc^2/(j01^2 nu), j01=2.4048
    decay={("Rc=%g"%Rc):Rc*Rc/(2.4048**2*nu) for Rc in (0.01,0.05,0.15)}
    # spin-up/spin-down time (Greenspan) T = H/sqrt(nu Omega), H=0.30 m
    spin={("Omega=%g"%Om):0.30/math.sqrt(nu*Om) for Om in (1.0,10.0,100.0)}
    tc[n]={"Omega_crit_rad_s":Om_c,"rpm_crit":Om_c*60/(2*math.pi),"Re_crit_at_gap":Re_c,"viscous_decay_s":decay,"spinup_s":spin}
R["taylor_couette_gap5mm_R45mm"]=tc
# Taylor number of wider rotation (turbulence limit): Re for turbulent Couette ~ 1e4 ; flow power dissipation
# Bingham/yield-stress gel: yield stress Pa vs viscous stress at the gap wall; vortex cannot form if tau_y > rho*nu*Omega*R1/d
ys={}
for tau_y in (0.143,1.0,10.0,100.0):    # Pa; 0.143 Pa is the Beris-type value used in the packet [PUBLISHED, abstract only]
    row={}
    for Om in (1.0,10.0,100.0):
        tau_w = 998.2*1.0034e-6*Om*R1/d_gap      # wall shear stress ~ mu * Omega R1 / d
        row[("Omega=%g"%Om)]={"wall_shear_Pa":tau_w,"Oldroyd_number_tau_y_over_tau_w":tau_y/tau_w,"flows":tau_w>tau_y}
    ys[("tau_y=%g Pa"%tau_y)]=row
R["yield_stress_gel_vortex"]=ys
# ---------- superfluid He-4 (public numbers)
hbar=h/(2*math.pi); m4=6.6464731e-27
kappa=h/m4
R["superfluid_he4"]={"lambda_point_K":2.1768,"kappa_m2_s":kappa,"vortex_core_a0_m":1.0e-10,
  "swirl_speed_at_r_1um_m_s":kappa/(2*math.pi*1e-6),"swirl_speed_at_r_100um_m_s":kappa/(2*math.pi*1e-4),
  "note":"quantized vortex line; needs T below lambda point and cryostat; RF dielectric loss in He-II is negligible but any absorbed power boils off helium (latent ~20.9 J/g [ASSUMED approx])"}
# ---------- pressure container
pc={}
for p in (1e6,1e7,1e8):  # Pa
    for sig,name in ((355e6/1.5,"S355 /1.5"),(552e6/1.5,"HY-80 /1.5")):
        Rin=0.15; t=p*Rin/sig   # thin-wall cylinder hoop stress [DERIVED]
        # water compression: bulk modulus 2.2 GPa [PUBLISHED approx]
        pc[("p=%gMPa %s"%(p/1e6,name))]={"t_mm_R150mm":t*1e3,"water_vol_change_pct":100*p/2.2e9,"stored_energy_kJ_per_L":p*1e-3*0.5*p/2.2e9*1e0/1e3}
R["pressure_container"]=pc
# ---------- information / switching limits vs solid state
lim={}
lim["landauer_J_per_bit_300K"]=kB*300*math.log(2)
# Shannon capacity of one RF readout channel
for B,snr_db in ((1e6,30),(1e8,30),(1e9,30),(1e9,10)):
    lim[("shannon_B%g_SNR%gdB_bps"%(B,snr_db))]=B*math.log2(1+10**(snr_db/10))
# HBM3E per stack bandwidth [PUBLISHED SK hynix 9.2 Gbps x 1024 pins]
hbm_bps=9.2e9*1024
lim["HBM3E_stack_bps"]=hbm_bps; lim["HBM3E_stack_TBps"]=hbm_bps/8/1e12
lim["RF_channels_of_1GHz_30dB_needed_to_match_one_HBM3E_stack"]=hbm_bps/(1e9*math.log2(1+1000))
# speed of sound limit: 1 mm path, c_s=1480 m/s water
lim["acoustic_crossing_1mm_s"]=1e-3/1480.0
lim["acoustic_crossing_1mm_max_rate_Hz"]=1480.0/1e-3
lim["bubble_logic_published_switch_Hz"]=803.0     # [PUBLISHED, microfluidic bubble logic ~1.2 ms]
lim["pneumatic_microfluidic_ring_osc_Hz"]=22.1    # [PUBLISHED]
lim["ratio_HBM3E_bps_to_bubble_logic_Hz"]=hbm_bps/803.0
lim["thermal_diffusion_time_across_1mm_water_s"]=(1e-3)**2/1.43e-7
# RF wavelength in water at 2.45 GHz and independent modes in 0.15 m radius x 0.3 m cylinder
lam_w=penetration(fluids["water 20C"],2.45e9)["wavelength_in_medium_m"]; dpw=penetration(fluids["water 20C"],2.45e9)["power_depth_m"]
V=math.pi*0.15**2*0.30
lim["lambda_in_water_2.45GHz_m"]=lam_w
lim["power_depth_water_2.45GHz_m"]=dpw
lim["half_wave_cubes_in_container"]=V/(lam_w/2)**3
# only the shell within ~2 power depths of the wall is reachable by a wall-mounted RF antenna
shell=math.pi*(0.15**2-(0.15-2*dpw)**2)*0.30 if 2*dpw<0.15 else V
lim["share_of_volume_within_2_power_depths_of_wall_2.45GHz"]=shell/V
for f in (1e7,1e8,2.45e9):
    d=penetration(fluids["FC-72 (3M)"],f)["power_depth_m"]
    lim[("FC72_power_depth_%g_Hz_m"%f)]=d
R["limits"]=lim
# DNA storage density published, as the fluid-borne information density example [PUBLISHED 215 PB/g, Erlich & Zielinski 2017]
R["dna_density_bits_per_g"]=215e15*8
# heat: fluid computing power density limit via cooling: water convective, 1 kW/L needs 1.4349 L/min per L (from packet) -> recompute
for dT in (10.0,30.0):
    R[("coolant_flow_L_min_per_kW_dT%g"%dT)]=1e3/(998.2*4182*dT)*1e3*60
json.dump(R,open("/workspace/legal/09-new-ideas/GAP-SIMS-AND-BENCHMARKS-DEC11/results/hyperid_results.json","w"),indent=1,default=str)
print("done")

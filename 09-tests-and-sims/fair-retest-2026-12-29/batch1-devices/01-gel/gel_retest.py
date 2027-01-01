import json, math, subprocess, os, re
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R={}
def spice(name, net):
    open(name+'.cir','w').write(net)
    o=subprocess.run(['ngspice','-b',name+'.cir'],capture_output=True,text=True)
    open(name+'.log','w').write(o.stdout+o.stderr)
    return o.stdout

# ---------- validation: diode
Is=1e-14; kT=1.380649e-23*300.15/1.602176634e-19
o=spice('val_diode',f"""diode
I1 0 a DC 1m
D1 a 0 dm
.model dm D(IS={Is} N=1)
.control
op
print v(a)
.endc
.end
""")
v=float(re.search(r'v\(a\) = ([-0-9.e+]+)',o).group(1))
va=kT*math.log(1e-3/Is+1)
R['validation_diode']=dict(spice_V=v,analytic_V=va,rel_err=(v-va)/va)

# ---------- D1 diode-resistor cascade
# Each stage: input -> diode -> node, pulldown resistor to ground.
net="cascade\nVin n0 0 DC 5\n"
for i in range(1,5):
    net+=f"D{i} n{i-1} n{i} dm\nR{i} n{i} 0 10k\n"
net+=f".model dm D(IS={Is} N=1)\n.control\nop\nprint v(n1) v(n2) v(n3) v(n4)\n.endc\n.end\n"
o=spice('d1_cascade',net)
casc=[float(re.search(rf'v\(n{i}\) = ([-0-9.e+]+)',o).group(1)) for i in range(1,5)]
R['d1_cascade_5V']=casc

# organic transit
def ft(mu,L,V): return mu*1e-4*V/(L*1e-6)**2
val_lo=ft(0.62,1.2,40); val_hi=ft(1.0,1.2,40)
R['validation_transit']=dict(model_Hz=[val_lo,val_hi],measured_Hz=160e6,ratio=[val_lo/160e6,val_hi/160e6])
# Use the measured/model ratio as a calibration only as a reported sensitivity, not a gain.
cases={}
for mu in (0.01,0.1,1,10):
  for L in (1,3,10):
    f=ft(mu,L,1.0); cases[f'mu{mu}_L{L}_1V']=dict(device_Hz=f,clock20_Hz=f/20)
for mu,L in ((1,0.75),(2,1.5),(10,0.25),(10,1)):
    f=ft(mu,L,1.0); cases[f'upgrade_mu{mu}_L{L}_1V']=dict(device_Hz=f,clock20_Hz=f/20)
R['d1_cases']=cases
R['d1_baselines']=dict(organic_stage_delay_s=79e-9, organic_clock20_Hz=1/(20*79e-9), cmos_Hz=4e9, flexrv_Hz=60e3)
# break-even mobility to reach 4 GHz clock with 20 stages at 1 V
R['d1_breakeven_mu_for_4GHz']={str(L):4e9*20*(L*1e-6)**2/1.0*1e4 for L in (0.25,1,3)}
R['d1_breakeven_mu_for_organic_clock20']={str(L):(1/(20*79e-9))*20*(L*1e-6)**2*1e4 for L in (1,3)}

# ---------- D2
eps=12.9*8.8541878128e-12
def cj(d,W): return eps*math.pi*(d*1e-6/2)**2/(W*1e-6)
C=cj(5,0.5)
o=spice('val_rc',f"""rc
V1 in 0 DC 0 AC 1
R1 in out 100
C1 out 0 {C}
.control
ac dec 200 1e9 1e13
meas ac fc when vdb(out)=-3.0103
.endc
.end
""")
fc=float(re.search(r'fc\s*=\s*([-0-9.e+]+)',o).group(1))
fa=1/(2*math.pi*100*C)
R['validation_rc']=dict(spice_Hz=fc,analytic_Hz=fa,rel_err=(fc-fa)/fa)
A_cm2=math.pi*(2.5e-4)**2
d2={}
for target in (100e9,2e12):
    Rtot=1/(2*math.pi*target*C)
    d2[f'{target/1e9:.0f}GHz']=dict(total_R_ohm=Rtot, per_contact_ohm_if_diode_free=Rtot/2, rho_c_ohm_cm2_full_face=Rtot/2*A_cm2)
R['d2_breakeven']=d2
R['d2_with_published_contacts']={}
for rho in (1e-7,1e-6,1e-5,1e-4):
  for frac in (1.0,0.1,0.01):
    Rc=rho/(A_cm2*frac)
    R['d2_with_published_contacts'][f'rho{rho}_area{frac}']=dict(Rc_each=Rc,fc_Hz=1/(2*math.pi*2*Rc*C))
# chain of N particles in series: each adds 2Rc and C
# Simulate a ladder: series contacts with shunt junction capacitance
chain={}
for N in (1,4,16):
  for rho in (1e-6,1e-4):
    Rc=rho/A_cm2
    net="chain\nV1 n0 0 DC 0 AC 1\n"
    for i in range(1,N+1):
        net+=f"R{i} n{i-1} n{i} {2*Rc}\nC{i} n{i} 0 {C}\n"
    net+=f".control\nac dec 100 1e7 1e14\nmeas ac fc when vdb(n{N})=-3.0103\n.endc\n.end\n"
    o=spice(f'd2_chain_{N}_{rho}',net)
    chain[f'N{N}_rho{rho}']=float(re.search(r'fc\s*=\s*([-0-9.e+]+)',o).group(1))
R['d2_chain_Hz']=chain

# ---------- D3
Phi0=2.067833848e-15
R['validation_carnot']=dict(carnot_W_per_W=(300-4.2)/4.2, pulse_tube_fraction_of_carnot=((300-4.2)/4.2)/1902)
R['validation_flux']=dict(E_J=Phi0*100e-6, expected=2.06783e-19)
gpu_int8=700/1979e12*1.09
gpu_fp32=700/67e12*1.09
R['d3_gpu']=dict(int8_J_per_op=gpu_int8, fp32_J_per_op=gpu_fp32)
d3={}
# Demonstrated 8-bit SFQ CPU
for w in (250,325,450,1902):
    wall=11.2e-3*(1+w)
    d3[f'demo_8bit_cpu_{w}']=dict(wall_W=wall, J_per_clock=wall/57.2e9, J_per_clock_over_gpu_int8=(wall/57.2e9)/gpu_int8)
# RQL design projection at 1000 W/W, rescale
for name,tops in (('RQL_fp32_1TFLOPS_per_W',1e12),('RQL_int32_1TOPS_per_W',1e12),('RQL_int32_24TOPS_per_W',24e12)):
    cold=1/tops/1000
    for w in (325,1902):
        d3[f'{name}_{w}']=dict(wall_J_per_op=cold*(1+w))
# break-even cold energy
R['d3_breakeven_cold_J']={str(w):dict(int8=gpu_int8/(1+w),fp32=gpu_fp32/(1+w)) for w in (325,1902)}
R['d3']=d3
# bit energy table from review: values in units of Ic*Phi0 with Ic 150 uA (table says mA, likely uA; report both)
R['d3_bit_energy_if_150uA']={k:v*150e-6*Phi0 for k,v in dict(RSFQ=19,ERSFQ=0.8,RQL=0.33).items()}
R['d3_freq']=dict(char_GHz={str(m):483.5978*m for m in (1.0,2.6,3.8)}, demo_cpu_GHz=57.2, demo_over_770=57.2/770)

# ---------- Hyperid
base=1/0.905
best=1/(0.76*0.689)
R['hy_power']=dict(baseline_wall_per_W=base, best_light_wall_per_W=best, ratio=best/base,
  light_efficiency=0.76*0.689, needed_efficiency_within_10pct=0.905/1.1)
# heat inside container: photovoltaic loss plus compute
R['hy_heat_in_container_per_W_compute']=1/0.689
R['hy_link']=dict(ucie_pJ=0.25, optical_pJ=3.07, ratio=3.07/0.25, tx_only_pJ=0.78)
# shadowing
sh={}
for d_um in (50,200,1000):
  r=d_um/2*1e-6
  for phi in (0.001,0.01,0.05,0.3,0.64):
    mfp=4*r/(3*phi)
    sh[f'd{d_um}_phi{phi}']=dict(mean_free_path_m=mfp, frac_at_0p15m=math.exp(-0.15/mfp))
# spec example 100000 per litre
for d_um in (200,1000):
    r=d_um/2*1e-6; n=1e5/1e-3
    phi=n*4/3*math.pi*r**3
    mfp=1/(n*math.pi*r*r)
    sh[f'spec_1e5_per_L_d{d_um}']=dict(phi=phi,mean_free_path_m=mfp,frac_at_0p15m=math.exp(-0.15/mfp))
R['hy_shadow']=sh
# validation stokes
r=100e-6; v=2/9*r*r*800*9.80665/0.01
R['validation_stokes']=dict(m_per_s=v, spec_value=1.744e-3, rel_err=(v-1.744e-3)/1.744e-3)
# thermal: coolant flow
R['hy_coolant_L_per_min_per_kW_compute']= (1/0.689)*1000/(4186*10)*60
R['base_coolant_L_per_min_per_kW_compute']=1000/(4186*10)*60
json.dump(R,open('results.json','w'),indent=1)
print(json.dumps(R,indent=1))

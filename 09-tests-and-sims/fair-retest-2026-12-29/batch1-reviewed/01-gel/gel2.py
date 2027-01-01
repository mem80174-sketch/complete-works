import numpy as np, json, math, os, subprocess, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R={}
def spice(name,net):
    open(name+'.cir','w').write(net)
    return subprocess.run(['ngspice','-b',name+'.cir'],capture_output=True,text=True).stdout
# D1: organic transistor inverter cascade granted to the design, and tunnel diode logic
# DTL: diode AND followed by a transistor inverter restores level
net="""dtl
Vdd vdd 0 5
Vin in 0 0
R1 vdd a 10k
D1 a in dm
R2 a b 5k
Q1 out b 0 qm
R3 vdd out 10k
.model dm D(IS=1e-14 N=1)
.model qm NPN(BF=100)
.control
dc Vin 0 5 5
print v(out)
.endc
.end
"""
o=spice('d1_dtl',net)
R['d1_dtl_out']=[float(x) for x in re.findall(r'^\d+\s+[-0-9.e+]+\s+([-0-9.e+]+)',o,re.M)]
# D1 clock vs flexible baselines
ft=lambda mu,L,V=1.0: mu*1e-4*V/(L*1e-6)**2
org=1/(20*79e-9)
R['d1']={}
for mu,L in ((0.01,3),(0.1,3),(1,3),(1,0.75),(10,1),(10,0.25)):
    c=ft(mu,L)/20
    R['d1'][f'mu{mu}_L{L}']=dict(clock=c,vs_flexrv=c/60e3,vs_organic_record=c/org,calibrated_vs_organic_record=c/14/org)
R['d1_breakeven_mu_organic_record']={str(L):org*20*(L*1e-6)**2*1e4 for L in (0.75,1,3)}
R['d1_breakeven_mu_organic_record_calibrated']={str(L):14*org*20*(L*1e-6)**2*1e4 for L in (0.75,1,3)}
# D2 series chain
eps=12.9*8.8541878128e-12; C=eps*math.pi*(2.5e-6)**2/0.5e-6; A=math.pi*2.5e-4**2
d2={}
for rho in (1e-7,1e-6,1e-5,1e-4,1e-3):
  for frac in (1,0.1,0.01,0.001):
    Rc=rho/(A*frac)
    d2[f'{rho}_{frac}']=1/(2*math.pi*2*Rc*C)
R['d2_fc']=d2
# D3
R['d3_note']='Superconducting diode effect is a nonreciprocal supercurrent; no published logic family uses it. Energy bounds from the first pass stand.'
# Hyperid sorting
def v_sed(r,drho,g,mu=0.01): return 2/9*r*r*drho*g/mu
w=300*2*math.pi/60; g=w*w*0.15
R['hy_g']=g/9.80665
sort={}
for d in (50,200,1000):
    r=d/2*1e-6
    for dd in (10,50,100,300):
        dv=v_sed(r,dd,g)
        # time to separate two classes by 1 cm
        sort[f'd{d}um_dd{dd}']=0.01/dv
R['hy_separation_1cm_s']=sort
# size spread ruins density sorting: velocity ~ r^2 drho
R['hy_size_spread_equivalent_density']={str(s):(1+s)**2-1 for s in (0.02,0.05,0.1)}
# power: central source halves depth
for d_um in (200,500,1000):
    r=d_um/2*1e-6; n=1e8; mfp=1/(n*math.pi*r*r)
    R[f'hy_light_both_walls_7.5cm_{d_um}']=math.exp(-0.075/mfp)
# low power module
R['hy_max_module_W_at_21Wcm2']={str(d):21*math.pi*(d/2*1e-4)**2*0.689 for d in (50,200,1000)}
json.dump(R,open('results.json','w'),indent=1); print(json.dumps(R,indent=1))

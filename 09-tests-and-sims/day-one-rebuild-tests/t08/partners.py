import json, math, itertools
import numpy as np
import core
from core import *
from console_model import *
V=json.load(open(HERE+'/raw/versions.json')); FL=json.load(open(HERE+'/raw/float.json'))
b=V['optimized']['flagship_hp']; P=b['W']; fw=b['fanW']
kw=dict(gap=b['gap'],t=b['t'],heatpipe=True)
O={}
def save(): json.dump(O,open(HERE+'/raw/partners.json','w'),indent=1)

# 013 liquid cooling fin block: cold plate plus radiator in the same chassis
def liquid(pump=3.0, Rplate=0.03):
    # radiator replaces fin ring; cold plate lowers die-to-coolant resistance
    rad=Sink(240,120,27,gap=1.2,t=0.2,heatpipe=True)
    i,e=layout('G'); r=Net(i,e,rad).at_noise(30)
    cap=capacity(rad,r['Q'],Rdie=Rplate+0.01)[0]
    return dict(W=cap-pump,pump=pump,mass_kg=rad.mass()+0.6)
O['013']={str(rp):liquid(Rplate=rp) for rp in (0.02,0.03,0.05)}
O['013']['air']=P
# 010 super cable: one jacket, fewer stages
O['010']={str(v):system(P,fw,vrm=v)['gpu']['W'] for v in (0.90,0.92,0.94)}
O['010']['controller_mini']=dict(note='controller draws about 0.5 W; halving a 0.1 ohm path saves', W=0.5*(0.5/3.7)**2*0.1)
# 011 014 015 016 017 from checked HyperID results, applied to the console core
chk={'baseline_2p5D':(3.79,11.3),'crystal':(3.90,10.5),'hyperid_wired':(3.75,13.9),'hyperid_optical':(3.17,13.9),
     'hyperid_80pct':(1.75,13.9),'hyperid_light':(0.62,11.6),'mixed':(3.84,29.2)}
T={}
for k,(tpw,rise) in chk.items():
    Rd=0.06+(rise-11.3)/424
    cap=run('G',Rdie=Rd,**kw)['W']
    T[k]=dict(cap_W=cap,rel_compute=cap*tpw/(P*3.79))
T['gem_close_graphite']=dict(cap_W=run('G',Rdie=0.06+(4.72-4.63)/424,**kw)['W'])
T['gem_close_graphite']['rel_compute']=T['gem_close_graphite']['cap_W']*3.75/(P*3.79)
T['hyperid_vessel_vortex']=dict(cap_W=run('G',Rdie=0.06+(24-11.3)/424,**kw)['W'])
T['hyperid_vessel_vortex']['rel_compute']=T['hyperid_vessel_vortex']['cap_W']*3.75/(P*3.79)
T['cim_chip_6x_on_ai_share']={str(s):1/((1-s)+s/6) for s in (0.05,0.1,0.2)}
O['top_tier_compute']=T
# 008 own GPU and HBM: break-even efficiency for 60 fps RT on a 5080-class budget
g5080=min(360,(P-fw)*0.9-101)
O['008']={'needed_gain_for_60fps_RT_on_5080':60/42.1,'memory_share_needed_if_2x_mem':(1-42.1/60)/0.5,
          'amdahl':{f'{s}_{x}':42.1/((1-s)+s/x) for s in (0.3,0.5,0.7) for x in (1.2,1.5,2.0)}}
# 047 048 runtime
O['047']={str(x):42.1*x for x in (1.0,1.05,1.1,1.2)}
# 001 HoldGate on memory link
memW=960e9*8*3e-12  # RTX 5080 960 GB/s at about 3 pJ/bit
O['001']={str(c):dict(saved_W=memW*(1-c)*0.5) for c in (0.2,0.5,0.8)}
O['001']['mem_link_W']=memW
# 018 LightGate on display stray light
O['018']={str(r):dict(W=30*0.3*r) for r in (0.1,0.3,0.5)}
# 024 four-mode: shared memory pool for tandem
O['024']={str(bw):dict(GB_s=bw/8) for bw in (63,128,512)}
# 025 potting
O['025']={str(t):dict(dT=t*1e-6/0.5*1e4, cap_W=run('G',Rdie=0.06+t*1e-6/0.5*1e4/P,**kw)['W']) for t in (15,50,100)}
# 043 golden ratio fan spacing: beat frequencies
def beats(sp):
    sp=np.array(sp); d=np.abs(sp[:,None]-sp[None,:])[np.triu_indices(len(sp),1)]
    return float(d.min())
phi=(1+5**0.5)/2
O['043']={'equal':beats([1500]*6),'golden':beats([1500*(1+0.05*((i*phi)%1)) for i in range(6)]),
          'even_spread':beats(np.linspace(1500,1575,6)),'fibonacci':beats([1500+5*x for x in (1,2,3,5,8,13)])}
# 084 noise reshaping: Helmholtz resonators tuned to blade pass
def helm(V,a,l): return 343/(2*math.pi)*math.sqrt(a/(V*(l+0.85*math.sqrt(a/math.pi)*2)))
O['084']={'blade_pass_Hz':7*1500/60,'resonator_Hz':helm(2e-4,2e-4,0.01),
          'volume_L_for_175Hz':2e-4/((2*math.pi*175/343)**2*(0.01+1.7*math.sqrt(2e-4/math.pi)))*1000}
# 095 wall textures: riblets reduce skin friction up to 8%
sk=ring(**kw); Q=b['CFM']/CFM
O['095']={'fin_dp':sk.dp(Q),'Re':sk.h(Q)[1],'riblet_note':'riblets act in turbulent flow; fin channels are laminar'}
# dimples: enhancement with friction cost at equal fan
def textured(eh,ef):
    s2=ring(**kw); h0=s2.h; d0=s2.dp
    s2.h=lambda q:(h0(q)[0]*eh,)+h0(q)[1:]; s2.dp=lambda q:d0(q)*ef
    i,e=layout('G'); r=Net(i,e,s2).at_noise(30); return capacity(s2,r['Q'])[0]
O['095']['textured']={f'{a}_{c}':textured(a,c) for a,c in ((1,1),(1.1,1.2),(1.2,1.5),(1.3,2.0))}
O['020']={f'{a}_{c}':textured(a,c) for a,c in ((1.27,1.27),(1.27,2.0))}
# 006 / 046 control layer: predictive fan control on a varying game load
rng=np.random.default_rng(3)
t=np.arange(0,600,0.5); load=300+150*(np.sin(t/40)>0.3)+40*rng.standard_normal(len(t)).cumsum()*0.02
load=np.clip(load,150,650)
def ctrl(look=0,tau=10.0,C=800.0,off=0.0):
    Tj=60; en=0; peak=0; nz=[]
    for i,l in enumerate(load):
        ahead=load[i:i+int(look/0.5)+1].mean() if look else l
        target=0.3+0.7*min(1,max(0,(Tj-55-off)/25 + ((ahead-l)/400 if look else 0)))
        s=target if i==0 else s+(target-s)*0.5/tau
        R=0.06+0.04/s
        Tj+= (l-(Tj-25)/R)*0.5/C
        en+=8*s**3*0.5; peak=max(peak,Tj); nz.append(50*math.log10(s))
    return dict(fan_J=en,peak_C=peak,mean_rel_dB=float(np.mean(nz)))
def matched(look,tau,pk=75.0):
    o=bisect(lambda o:pk-ctrl(look,tau,off=o)['peak_C'],-30,30,18); return ctrl(look,tau,off=o)
O['006']={'reactive_slow':matched(0,20),'reactive_fast':matched(0,2),'predictive':matched(10,2)}
save()
# reuse
for Th in (40,60,80):
    carnot=1-298/(Th+273); O.setdefault('LEVER-REUSE',{})[str(Th)]=dict(carnot_W=P*carnot,teg_W=P*carnot*0.12)
# 111 / 116 / 126 power for off-grid or handheld
O['111']=dict(handheld_2h_kg=30*2/200, console_10min_kg=P/6/150, cap_softland_g=50/5*1)
O['116']=dict(al_s_handheld_kg=60/150, li_ion_kg=60/220, breakeven_Wh_kg=220)
O['126']=dict(fuel_cell_console_kg=P/25, fuel_kg_per_h=P/0.5/5500, battery_kg_per_h=P/200)
# 104 ground engine
O['104']=dict(generator_fuel_L_h=P/0.25/9000, heat_W=P/0.25-P)
O['102']=dict(dual_feed='independent second feed: console keeps running on one inlet; loss halves', loss_W=V['power']['dual_inlet'])
O['103']=dict(shaft_channel_W_per_K=0.001*4180*0.5, note='regenerative coolant channels: 1 g/s water warmed 0.5 of the way')
# 112 interlock
O['112']={str(r):dict(dT=r*1e-6*P/0.0058) for r in (10,50,200)}
# 023 BA seed
O['023']={str(x):run('G',Rdie=0.06-x,**kw)['W'] for x in (0.002,0.005,0.01)}
# 040 display: two-sided and shared cooling
O['040']=dict(two_faces_gbps=2*3840*2160*120*30/1e9, two_games_fps=V['graphics']['flagship_hp']['gpu']['raster']/2,
              shared_cooling_gpu_W=system(P,fw,extra_inside=40)['gpu']['W'], separate_gpu_W=system(P,fw)['gpu']['W'])
# 128 holo
O['128']=dict(voxels_1mm_30cm=(300**3), bits_per_s=300**3*24*60)
# 026 AI vision change detection for streaming to companion
O['026']={str(c):3840*2160*60*24*c/1e9 for c in (0.1,0.3,1.0)}
# 100 HelioMesh relay role
O['100']=dict(rectenna_m2_for_console=P/230)
# 088 gyro
O['088']=dict(gyro_momentum=0.1*0.05**2*2*math.pi*100/2, torque_to_hold_screen=FL['accessories']['flip_screen']['torque_Nm'])
# 099 gravity movers: ballast to rebalance accessories
O['099']=dict(ballast_kg_at_0p1m=FL['accessories']['flip_screen']['torque_Nm']/(9.81*0.1))
# 042 levitation core
O['042']=FL['fluid']
# materials
skin=V['shells']['diamond_flagship']['skin']
mats={'PC_ABS':(1200,0.2,2.3),'aluminum':(2700,200,69),'slag_basalt_ceramic':(2800,20,100),'SiC_mesh':(3000,100,200),'LaCe_ceramic':(3500,25,250)}
O['122']={k:dict(kg=skin*0.002*r,k=kk,E=E,stiff_per_kg=E/r) for k,(r,kk,E) in mats.items()}
# equal stiffness thickness
O['122_equal_stiffness']={k:skin*(0.002*(2.3/E)**(1/3))*r for k,(r,kk,E) in mats.items()}
# 123 sandwich
O['123']=dict(sandwich_kg_m2=2*0.0005*2800+0.004*100, solid_kg_m2=0.002*2800)
# 034 interconnect
O['034']={str(mm):dict(cu_pJ=0.25+0.053*mm,opt_pJ=6.25) for mm in (50,100,150)}
# 049 security
O['049']=dict(fps_cost=V['graphics']['flagship_hp']['gpu']['raster']*0.025)
# 012 memory stick
O['012']=dict(extra_stick_gpu_W=system(P,fw,extra_inside=8)['gpu']['W'])
# 021 split cells on console heat
O['021']=dict(W=P*0.015)
save()
print(json.dumps({k:v for k,v in O.items() if k!='042'})[:7000])

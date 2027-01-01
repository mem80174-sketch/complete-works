import json, math
src=open('/workspace/legal/fair-retest-2026-12-29/batch2-reviewed/tests/05_tunnel.py').read().split('print(json.dumps')[0]
ns={}; exec(src,ns); b=ns['o']
o={}
sp=ns['steel_price']
Lf,Li,Lb=7800,14600,16000
cf,ci,cb=277000,277000,146000
o['delft_B']=dict(floating=Lf*cf/1e9,immersed=Li*ci/1e9,bored=Lb*cb/1e9)
o['fehmarn_usd_m']=8.1e9/18000
o['rogfast_NOK_m']=22e9/26700
# mobility hardware per metre
extra_mat=b['steel_side_usd_m_heavy2.0']-b['concrete_side_usd_m']
o['extra_material_usd_m']=extra_mat
# fabrication multiplier on steel material: scenario 1 to 2
thr_usd_kw=876600/1600*1.1
# transit and station keeping
Do=2*ns['Ro']; L=100
rho=1025
def axial(v): return 0.5*rho*v*v*math.pi*(Do/2)**2*0.8*v/0.5
def lateral(v): return 0.5*rho*v*v*Do*L*1.0*v/0.5
o['transit_MW_1ms']=axial(1)/1e6
o['station_MW_1ms']=lateral(1)/1e6
o['station_MW_0.3ms']=lateral(0.3)/1e6
thr_kw=4*500
o['thrusters_usd_m']=thr_kw*thr_usd_kw/L
# docking bays: two shore bays 150 m x 20 m x 30 m excavated
bay=150*20*30*1.308*35
o['two_bays_M']=2*bay/1e6
# tethers at 1 per 50 m, 300 m long, synthetic rope
o['tether_usd_m_low_high']=[300*x*1.27/50 for x in (800,3000)]
cases={}
for lab,fab,mob in (('low',1.0,0.5),('mid',1.5,1.0),('high',2.0,2.0)):
    add=extra_mat*fab+o['thrusters_usd_m']*mob
    tot=(Lf*(cf+add)+2*bay)/1e9
    cases[lab]=dict(add_usd_m=round(add),total_B=round(tot,3),vs_bored_pct=round(100*(tot/o['delft_B']['bored']-1),1),vs_immersed_pct=round(100*(tot/o['delft_B']['immersed']-1),1),vs_fixed_floating_pct=round(100*(tot/o['delft_B']['floating']-1),1))
o['crossing']=cases
# depth sensitivity: generic crossing where bored and immersed lengths grow with depth
# approach grade 5% bored, 4% immersed
gen={}
for H in (50,100,200,300,500):
    W=3000
    lf=W+2*50/0.05
    lb=W+2*(H+50)/0.05
    li=W+2*H/0.04
    mine=lf*(cf+cases['mid']['add_usd_m'])+2*bay
    gen[H]=dict(mine_B=round(mine/1e9,2),bored_B=round(lb*cb/1e9,2),immersed_B=round(li*ci/1e9,2))
o['generic_3km_crossing']=gen
# breakeven depth vs bored
for H in range(0,1000,5):
    W=3000; lf=W+2000; lb=W+2*(H+50)/0.05
    if lf*(cf+cases['mid']['add_usd_m'])+2*bay < 0.9*lb*cb:
        o['depth_where_10pct_cheaper_than_bored_m']=H; break
# reuse: moving to a second site. Assume 70-90% of the tube value is reusable and new bays and tethers are needed.
for r in (0.5,0.7,0.9):
    first=cases['mid']['total_B']
    second=first*(1-r)+2*bay/1e9+Lf*o['tether_usd_m_low_high'][0]/1e9
    o[f'reuse_{r}']=dict(second_site_B=round(second,2),avg_per_site_2_B=round((first+second)/2,2),vs_bored_pct=round(100*((first+second)/2/o['delft_B']['bored']-1),1),vs_fixed_floating_pct=round(100*((first+second)/2/o['delft_B']['floating']-1),1))
# move energy for 78 sections over 20 km
n=Lf/L
o['sections']=n
o['move_20km_MWh']=n*axial(1)/1e6*(20000/3600)
o['move_20km_h']=20000/3600
# wave attenuation
for T in (8,12,16):
    lam=9.81*T*T/(2*math.pi)
    o[f'wave_pressure_left_at_30m_T{T}']=math.exp(-2*math.pi*30/lam)
    o[f'wave_pressure_left_at_50m_T{T}']=math.exp(-2*math.pi*50/lam)
# joints
o['joints']=n+1
# capacity
o['two_lane_veh_per_h']=2*1500
# flight portable
o['airlift_limit_t']=77.5
print(json.dumps(o,indent=1,default=float))

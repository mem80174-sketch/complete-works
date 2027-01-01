import json, math
src=open('/workspace/legal/fair-retest-2026-12-29/batch2-other/tests/06b_cargo_hull.py').read().split('o={}')[0]
ns={}; exec(src,ns)
H=ns['holtrop']; KT=ns['KT']; rho=ns['rho']; nu=ns['nu']; g=ns['g']
o={}
v=H(205,32,10,37500,0.98,0.75,25*KT,S=7381.45,c2=0.7595,c5=0.9592,Cstern=10)
o['validation_Rw_err_pct']=100*(v['Rw']/557110-1)
L,B,T,D,Cb=400,48,17.5,26,0.78
env=Cb*L*B*D
teu_v=6.06*2.44*2.59
o['envelope_m3']=env; o['claimed_teu_volume_m3']=16000*teu_v
o['absolute_max_teu_if_whole_hull_were_containers']=env/teu_v
# packing inside 6 m radius pods
def in_circle(r):
    best=0
    for off in range(0,26):
        n=0
        z=-r+off*0.1
        while z+2.59<=r:
            zz=max(abs(z),abs(z+2.59))
            if zz<r:
                w=2*math.sqrt(r*r-zz*zz)
                n+=int(w//2.5)
            z+=2.65
        best=max(best,n)
    return best
o['teu_per_bay_6m_pod']=in_circle(6)
# pods across 48 m beam and 26 m depth: 3 across x 2 high of 12 m, or 4 across of 11 m
usable=L*0.70
bays=int(usable//6.4)
o['pod_layout_teu']=6*in_circle(6)*bays
# rectangular holds inside the hull (pressure-equalized cargo)
rows=int((B-4)//2.5); tiers=int((D-4)//2.65)
o['rect_hold_teu']=int(rows*tiers*bays*0.85)
o['rect_rows_tiers_bays']=[rows,tiers,bays]
# pressure pod wall with buckling
E=205e9; fy=550e6
def pod(r,depth):
    p=2*rho*g*depth; Lf=1.0
    t=0.005
    def wt(t): return 2.42*E*(t/(2*r))**2.5/((1-0.09)**0.75*(Lf/(2*r)-0.45*(t/(2*r))**0.5))
    while wt(t)<p or p*r/t>fy: t+=0.0002
    m=2*math.pi*r*t*7850*1.35
    return t*1000,m/1000
for d in (40,100,226):
    t,m=pod(6,d)
    o[f'pod_{d}m']=dict(wall_mm=round(t,1),t_per_m=round(m,1),six_pods_t=round(6*m*usable))
# equal-size surface ship capacity: scale ULCV and Neo-Panamax by L*B*T
neo=(370.33,51.25,15.24,14000); ulcv=(399.9,61.3,16.4,24346); pana=(294,32.31,12.04,5000)
k1=neo[3]/(neo[0]*neo[1]*neo[2]); k2=ulcv[3]/(ulcv[0]*ulcv[1]*ulcv[2])
o['equal_surface_teu_by_draft_volume']=[round(k1*L*B*T),round(k2*L*B*T)]
o['equal_surface_teu_by_deck_area']=[round(neo[3]/(neo[0]*neo[1])*L*B),round(ulcv[3]/(ulcv[0]*ulcv[1])*L*B)]
eq=sum(o['equal_surface_teu_by_deck_area'])/2
o['equal_surface_teu']=eq
# weight check
disp=268000
for name,pen in (('wetlock',0.24),('dry',0.48)):
    ls=54000*(1+pen)
    o[f'{name}_lightship_t']=ls
    o[f'{name}_deadweight_t']=disp-ls
o['dry_pods_226m_share_of_lightship']=o['pod_226m']['six_pods_t']/54000
V=20*KT
def surf(L,B,T,Cb,V=V):
    return H(L,B,T,Cb*L*B*T,0.98,0.80,V)
def added(L,B,Hs):
    # KCS 18 and 24 kn interpolated at 20 kn
    tab={1.5:(53,62),2.5:(147,171),3.5:(236,265),4.5:(389,438)}
    a,b=tab[Hs]; r=(a+(b-a)*(20-18)/6)*1000
    return r*(B**2/L)/(32.2**2/230)
air=60000*6.5/3600/1.2
mast_w=math.sqrt(4*air/25/math.pi)*1.5
o['engine_air_m3s']=air; o['mast_width_m']=mast_w
def sub(depth_top,rib=True,Hs=0):
    S=39220
    Cf=0.075/(math.log10(V*L/nu)-2)**2
    q=0.5*rho*V*V
    R=q*S*(Cf*(0.94 if rib else 1)*1.14+0.0004)
    # snorkel mast sized for engine air: 6.5 kg air per kWh, 25 m/s duct speed, faired strut Cd 0.1
    if depth_top>0:
        R+=q*mast_w*depth_top*0.10
    if Hs:
        lam=g*12**2/(2*math.pi)
        R+=added(L,B,Hs)*math.exp(-4*math.pi*depth_top/lam)
    return R
h4=surf(L,B,T,Cb)
o['class4_surface_kN']=h4['Rt']/1e3
o['class4_sub_kN_no_mast']=sub(0)/1e3
o['class4_sub_kN_100m_mast']=sub(100)/1e3
o['class4_sub_kN_200m_mast']=sub(200)/1e3
ships={'Panamax 5000':(pana,0.65),'Neo-Panamax 14000':(neo,0.65),'ULCV 24346':(ulcv,0.65)}
base={}
for n,((l,b,t,c),cb) in ships.items():
    h=surf(l,b,t,cb)
    base[n]=dict(teu=c,calm=h['Rt'],rough={hs:h['Rt']+added(l,b,hs) for hs in (2.5,4.5)})
base['Equal-size surface with air lubrication']=dict(teu=eq,calm=h4['Rt']*0.965,rough={hs:h4['Rt']*0.965+added(L,B,hs) for hs in (2.5,4.5)})
o['baselines']={n:dict(teu=round(d['teu']),calm_kN=round(d['calm']/1e3),N_per_teu=round(d['calm']/d['teu']),added_4p5_pct=round(100*(d['rough'][4.5]/d['calm']-1),1)) for n,d in base.items()}
modes={'surface':(h4['Rt']-0.06*h4['Rf'], lambda hs:h4['Rt']-0.06*h4['Rf']+added(L,B,hs)),
 'sub100':(sub(100),lambda hs:sub(100,Hs=hs)),
 'sub200':(sub(200),lambda hs:sub(200,Hs=hs)),
 'sub_air_independent':(sub(0),lambda hs:sub(0)+added(L,B,hs)*math.exp(-4*math.pi*200/(g*144/(2*math.pi))))}
res={}
for capn,cap in (('pods',o['pod_layout_teu']),('rect',o['rect_hold_teu']),('claimed',16000)):
    for mn,(calm,rf) in modes.items():
        for n,d in base.items():
            r={}
            for lab,mine,theirs in (('calm',calm,d['calm']),('Hs2.5',rf(2.5),d['rough'][2.5]),('Hs4.5',rf(4.5),d['rough'][4.5])):
                r[lab]=round(100*((mine/cap)/(theirs/d['teu'])-1),1)
            res[f'{capn}|{mn}|{n}']=r
o['fuel_per_teu_mile_change_pct']=res
# range on same fuel: inverse of total resistance
o['range_change_pct_same_fuel']={mn:{n:round(100*(d['calm']/calm-1),1) for n,d in base.items()} for mn,(calm,rf) in modes.items()}
# power and fuel
def mw(R): return R*V/0.7/1e6
o['power_MW']={mn:round(mw(c),1) for mn,(c,_) in modes.items()}
o['fuel_t_day']={mn:round(mw(c)*0.17*24,1) for mn,(c,_) in modes.items()}
# battery if no snorkel for 1 day
o['battery_t_per_day_200Whkg']=mw(sub(0))*24/0.2
# loss
rate=1478/280e6
o['loss_per_million_teu']=rate*1e6
o['containers_saved_per_year_10_trips']=rate*o['rect_hold_teu']*10
# offshore transfer: extra handling. Assume one extra lift per box.
o['extra_lifts_per_voyage']=o['rect_hold_teu']
# breakeven capacity for sub100 to match equal-size in rough
d=base['Equal-size surface with air lubrication']
o['teu_needed_to_match_equal_size_Hs4.5']=sub(100,Hs=4.5)/(d['rough'][4.5]/d['teu'])
o['teu_needed_to_match_equal_size_calm']=sub(100)/(d['calm']/d['teu'])
o['generous_teu_80pct_length']=int(int((B-2)//2.5)*int((D-2)//2.65)*int(L*0.8//6.4)*0.9)
# storm-shelter duty: dive only in the roughest 10% of the voyage
d=base['Equal-size surface with air lubrication']
mix_m=0.9*modes['surface'][0]+0.1*sub(40,Hs=4.5)
mix_b=0.9*d['calm']+0.1*d['rough'][4.5]
o['storm_dive_10pct_total_drag_change_pct']=100*(mix_m/mix_b-1)
o['sub40_vs_equal_Hs4.5_total_pct']=100*(sub(40,Hs=4.5)/d['rough'][4.5]-1)
o['sub_no_mast_vs_equal_Hs4.5_total_pct']=100*(sub(0)/d['rough'][4.5]-1)
o['generous_sub_no_mast_vs_equal_Hs4.5_pct']=100*((sub(0)/o['generous_teu_80pct_length'])/(d['rough'][4.5]/d['teu'])-1)
o['generous_sub_no_mast_vs_neo_Hs4.5_pct']=100*((sub(0)/o['generous_teu_80pct_length'])/(base['Neo-Panamax 14000']['rough'][4.5]/14000)-1)
o['generous_sub_no_mast_vs_ulcv_Hs4.5_pct']=100*((sub(0)/o['generous_teu_80pct_length'])/(base['ULCV 24346']['rough'][4.5]/24346)-1)
# bulk cargo niche: per tonne of cargo
o['bulk_capacity_t_at_0.8tm3']=min(env*0.6*0.8,o['wetlock_deadweight_t']*0.9)
o['surface_cargo_t_12t_per_teu']=eq*12
print(json.dumps(o,indent=1,default=float))

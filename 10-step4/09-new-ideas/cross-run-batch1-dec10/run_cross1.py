
import math, json
out={}
# 1 lock isotropy (MODELED: each rib set resists only the motion component perpendicular to it, equal stiffness per set)
iso={}
for k in [1,2,3,4]:
    phis=[i*math.pi/k for i in range(k)]
    vals=[sum(abs(math.sin(math.radians(t/100.0)-p)) for p in phis) for t in range(0,18000)]
    iso[k]=dict(min=min(vals),max=max(vals),mean=sum(vals)/len(vals),min_over_max=(min(vals)/max(vals)) if max(vals) else 0,min_per_set=min(vals)/k)
out['lock_isotropy']=iso
# six tiers for the lock choice
mats={'carbon steel':0.13,'aluminum':0.60,'titanium':1.00,'UHMW-PE':0.0}
duty={'worst':3,'mid':2,'best':1}
cfg=[(k,m) for k in [1,2,3,4] for m in mats]
def scores(k,m,w):
    perf=iso[k]['min']; made=k; bought=1; cost=made*w+bought; speed=made; sf=1+mats[m]
    t=[perf/cost, 1/(cost*speed), perf/(cost*speed)]
    return perf,t+[x/sf for x in t]
tiers={}
pmax=max(iso[k]['min'] for k in iso)
grades={'Commercial':0.0,'Military':0.5,'Private':0.9}
for dn,w in duty.items():
    for g,floor in grades.items():
        for ti in range(6):
            best=None
            for k,m in cfg:
                perf,s=scores(k,m,w)
                if perf < floor*pmax or perf==0: continue
                if best is None or s[ti]>best[0]+1e-15: best=(s[ti],k,m)
            tiers[f'{dn}|{g}|T{ti+1}']=dict(score=best[0],sets=best[1],material=best[2])
out['lock_tiers']=tiers
# 2 fast store sizing (PN-9C claim 21 + 383 claims 1,2,4)
fs=[]
for r in [2,5,10,100]:
    for t in [1,10,60]:
        E_J=(r-1)*1000.0*t/0.75
        Wh=E_J/3600.0
        fs.append(dict(r=r,pulse_s=t,energy_Wh=Wh,mass_kg=[Wh/x for x in (2.7778,6.25,9.7222)]))
out['fast_store']=fs
out['ratio_threshold']={c:c*1.0 for c in (1,2,4)}
# 3 channel switching (386 + 383/384)
ch=[]
for r in [1.25,2,3,4,5]:
    ch.append(dict(gap_ratio=r,flow_ratio=r**3,h_ratio_wide_over_thin=1/r,area_per_volume_thin_over_wide=r))
out['channels']=ch
# 4 water recovery (384 numbers, 40 kW host)
w=[14.506,26.4665,35.9032]
out['water']=dict(kg_per_h=w,kg_per_day=[x*24 for x in w],kg_per_h_per_kW=[x/40 for x in w])
# 5 exact cell-wall geometry (check of 382/384 rounded figures)
P_tri=3*math.sqrt(4/math.sqrt(3)); P_sq=4.0; P_hex=6*math.sqrt(2/(3*math.sqrt(3)))
out['walls']=dict(tri_over_sq_pct=(P_tri/P_sq-1)*100,hex_under_sq_pct=(1-P_hex/P_sq)*100,hex_fill=math.pi/(2*math.sqrt(3)),sq_fill=math.pi/4,ratio_pct=(math.pi/(2*math.sqrt(3))/(math.pi/4)-1)*100)
json.dump(out,open('results.json','w'),indent=1)
print(json.dumps(out['lock_isotropy'],indent=0))
for k,v in tiers.items():
    if k.startswith('mid'): print(k,v)
diff=[k for k in tiers if not k.startswith('mid') and (tiers[k]['sets'],tiers[k]['material'])!=(tiers['mid|'+k.split('|',1)[1]]['sets'],tiers['mid|'+k.split('|',1)[1]]['material'])]
print('differs from mid:',[(k,tiers[k]) for k in diff])
for f in fs: print(f)
print(out['water']); print(out['walls'])

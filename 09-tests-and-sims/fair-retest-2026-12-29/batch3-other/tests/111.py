import json, math
o={}
# 1 kWh average load 1 kW
Eb=110; Pb=2600; Ec=6; Pc=5900
wins=0; tot=0; res=[]
for r in (2,3,5,10,20,50,100):
  for tp in (0.1,1,10,60,600):
    P=1000*r
    mb=max(1000/Eb,P/Pb)
    # hybrid
    mc=max((P-1000)*tp/3600/(Ec*0.75),(P-1000)/Pc)
    mh=max(1000/Eb,1000/Pb)+mc*1.2
    tot+=1; wins+= mh<0.9*mb
    res.append((r,tp,round(mh/mb,2)))
o['cases']=tot; o['hybrid_10pct_lighter']=wins
o['ratios']=res
# energy-dense cell 250 Wh/kg 500 W/kg
w2=0
for r in (2,3,5,10,20,50,100):
  for tp in (0.1,1,10,60,600):
    P=1000*r; mb=max(1000/250,P/500); mc=max((P-1000)*tp/3600/(Ec*0.75),(P-1000)/Pc)
    w2+= (1000/250+mc*1.2)<0.9*mb
o['hybrid_lighter_vs_energy_cell']=w2
o['heat_share_battery_at_30pct_current']=0.3**2
print(json.dumps(o,default=float))

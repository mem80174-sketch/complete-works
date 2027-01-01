import json, math
o={}
g=9.81
h=20; a=1.9; u=a*math.sqrt(g/h)
o['flow_ms']=u
# pile belt drag: n piles per m2, diameter d
def belt(L,d,s,Cd=1.0,frac=0.8):
    n=1/s**2
    k=0.5*Cd*d*n*frac
    # amplitude decay for drag-dominated long wave
    return 1/(1+k*L*u/math.sqrt(g*h))
for L in (200,500,2000):
    o[f'amp_left_belt{L}']=round(belt(L,10,30),3)
    piles=L*1000/900
    vol=piles*math.pi*25*h*0.8
    o[f'belt{L}_cost_M_per_km']=[round(vol*25/1e6),round(vol*100/1e6)]
o['wall_20m_M_per_km']=[37,146]
o['tsunami_MWh_per_km']=0.9e9*1000*0.15/3.6e9
o['mutriku_cf']=246/(0.259*8760)
o['wave_GWh_km_at_mutriku_cf']=15*1000*0.3*o['mutriku_cf']*8760/1e6
o['wave_revenue_M_km']=o['wave_GWh_km_at_mutriku_cf']*86.2/1000
o['counterwave_GW_per_km']=0.249
print(json.dumps(o,default=float))

import json, math
o={}
for r in (0.05,0.1,0.2):
    o[f'tri_over_hex_{r}']=(r/3)/(1.5*r**3)
    o[f'tri_over_solid_per_mass_{r}']=1/3
def iso(n):
    ph=[k*math.pi/n for k in range(n)]
    v=[sum(abs(math.sin(i*math.pi/720-p)) for p in ph) for i in range(720)]
    return min(v)/max(v)
o['isotropy']={n:round(iso(n),3) for n in (1,2,3,4)}
# tab bending vs adhesive bond
o['tab_N_per_m']=20833
o['epoxy_bond_N_per_m_10mm']=15e6*0.01
# furnace-grown FeNi width
R=8.314
def x(rate):
    s=0
    for i in range(2500):
        T=450+i*0.1+273.15; s+=5e-5*math.exp(-284000/(R*T))*0.1
    return math.sqrt(s/rate)
o['furnace_um_1Cmin']=x(1/60)*1e6
o['meteorite_mm']=x(100/(1e6*3.156e7))*1e3
print(json.dumps(o,default=float))

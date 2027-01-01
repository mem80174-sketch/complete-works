import json, math
o={}
LHV=42.8 # MJ/kg diesel LHV
def mass(h,eff,kwkg): return (1/eff)*h*3.6/LHV*1.1 + 1/kwkg
for kw in (0.05,0.1,0.2):
    be=next((h for h in range(1,2000) if mass(h,0.62,kw)<mass(h,0.40,0.5)),None)
    print(kw,'kW/kg SOFC beats diesel after hours',be)
for h in (4,24,100):
    print(h,'h diesel',round(mass(h,0.40,0.5),1),'SOFC 0.1',round(mass(h,0.62,0.1),1),'battery 0.25 kWh/kg',round(h/0.25,1))
print('fuel saving',round(1-0.40/0.62,3),'waste heat ratio',round((1/0.62-1)/(1/0.40-1),2))
print(json.dumps(o,default=float))

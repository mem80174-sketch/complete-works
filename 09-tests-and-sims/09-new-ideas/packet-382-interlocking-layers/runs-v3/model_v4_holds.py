
import math, json
Rg=8.314462618
def D(D0,Q,TC): return D0*math.exp(-Q/(Rg*(TC+273.15)))
out=[]
for T in [450,500,600,700]:
    for h in [1,100,1000]:
        t=h*3600.0; x=math.sqrt(D(5e-5,284000,T)*t)
        out.append(dict(T_C=T,hold_h=h,D_m2_s=D(5e-5,284000,T),x_nm=x*1e9))
for o in out: print(o)
json.dump(out,open('model_v4_holds.json','w'),indent=1)

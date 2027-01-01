from seed_model import solve
import math
for nr,nz in [(200,1.5),(400,3),(800,6)]:
    for Rt in [0.06,0.12]:
        r=solve([(Rt,400,400)],Rt,0.002,10.0,nr=nr,nz_per_mm=nz)
        print(nr,nz,Rt,round((r['T_hot_mean']-300)/10,4), round((r['T_peak']-300)/10,4))
print('analytic avg',8/(3*math.pi**2)/(400*0.002), 'peak', 1/(math.pi*400*0.002))

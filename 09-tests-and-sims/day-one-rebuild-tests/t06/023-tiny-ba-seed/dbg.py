from seed_model import solve
import math
a=math.sqrt(1e-4/math.pi)
for L in [[(3e-3,400,60),(50e-6,20,20),(1e-3,400,400)],[(50e-6,20,20),(1e-3,400,400)],[(3e-3,400,60)]]:
    r=solve(L,0.03,a,100,T_ref=300,nr=600,nz_per_mm=10)
    print(L, (r['T_peak']-300)/100, r['Q_bottom'])
print('expect sink', 1/(20000*math.pi*0.03**2))

from seed_model import solve
import math, numpy as np
a=math.sqrt(1e-4/math.pi)
L=[(3e-3,1e-6,60),(50e-6,20,20),(1e-3,400,400)]
r=solve(L,0.03,a,100,T_ref=300,nr=600,nz_per_mm=10)
T=r['T']; z=r['z']
print('z', z[:3], z[-3:])
for j in range(T.shape[0]):
    if j<3 or j>T.shape[0]-4 or abs(z[j]-0.003)<2e-4:
        print(j, round(z[j]*1e3,3), round(T[j].max()-300,2), round(T[j].min()-300,2))
print((r['T_peak']-300)/100)

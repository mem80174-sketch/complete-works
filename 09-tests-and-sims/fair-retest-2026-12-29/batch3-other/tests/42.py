import json, math
o={}
import math
eps=8.854e-12
for E in (3e6,10e6,30e6): print(E/1e6,'MV/m stress Pa',round(0.5*eps*E*E))
# fluid spring: bulk modulus K over gap d, area A
K=2.2e9; d=0.01; A=0.1; m=1e6*A/9.81
k=K*A/d; print('mass kg',round(m),'resonance Hz',round(math.sqrt(k/m)/2/math.pi))
# air spring
ka=1.4*1.1e6*A/0.1; print('air spring Hz',round(math.sqrt(ka/m)/2/math.pi,1))
# acoustic impedance mismatch steel-water
Zs=7850*5900; Zw=1000*1480
print('water-steel transmission',round(4*Zs*Zw/(Zs+Zw)**2,3))
print(json.dumps(o,default=float))

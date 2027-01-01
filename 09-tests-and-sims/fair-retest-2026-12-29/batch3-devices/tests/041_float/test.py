import math
mu0=4e-7*math.pi
def k_est(r,d): return 1/(1+2**(2/3)*(d/r)**2)**1.5
for d in (15,25,35):
  k=k_est(75,d); Q=150
  x=k*k*Q*Q; eta=x/(1+math.sqrt(1+x))**2
  print(d,'mm k',round(k,3),'coil eff',round(eta,3),'with 90% electronics',round(eta*0.9,3),'loss at 250W',round(250/(eta*0.9)-250,1))
# Halbach field decay
lam=0.2
for d in (0.015,0.025,0.035):
  B=0.45*math.exp(-2*math.pi*d/lam)
  print(d,'B',round(B,3),'pressure-area force N',round(B*B/(2*mu0)*0.036,1))
# magnet mass: assume 10 mm thick NdFeB
print('magnet mass kg at 10mm',0.036*0.01*7500)
for m in (2.5,6): print('free fall m/s at 35mm',math.sqrt(2*9.81*0.035))

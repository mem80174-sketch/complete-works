from model import *
# uniform distributed load fed from one end approaches I^2 R / 3
P=132e3; I_=P/50; R=2*CU*2/1400e-6
v=bus(P,[(0,1)],n=2000)
chk=dict(bus_ratio=v/(I_**2*R/3))
assert abs(chk['bus_ratio']-1)<0.01
chk['carnot']=1-293.15/328.15
chk['pipe_Re_laminar']=pipe(1e-6,0.01,1)[0]
assert teg(328,293,1)<chk['carnot']
save('validation',chk)

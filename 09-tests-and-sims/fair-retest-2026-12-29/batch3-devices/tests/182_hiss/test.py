import numpy as np, math
kB=1.380649e-23
R=6.0; T=295
S=4*kB*T*R
print(f"Johnson noise of {R} ohm: {math.sqrt(S)*1e9:.2f} nV/rtHz")
# Cancellation: two independent thermal sources add in power
rng=np.random.default_rng(0)
a=rng.normal(size=200000); b=rng.normal(size=200000)
print("independent sources subtracted: variance", round(np.var(a-b),3), "vs each 1")
print("same source inverted and added: variance", np.var(a+(-a)))
# Sensitivity vs time
B=1e3; r=8
for t in (1,100,1e4):
    print(f"{t:.0f} s: cross-correlation relative error {(1+r)/math.sqrt(B*t):.4f}")
# Higher resistance sensor
for R2 in (6,100,1000):
    s=4*kB*T*R2; amp=(0.9e-9)**2
    print(f"R={R2}: amplifier/signal power {amp/s:.2f}, error in 100 s {(1+amp/s)/math.sqrt(B*100):.4f}")

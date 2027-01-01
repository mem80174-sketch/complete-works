import numpy as np, math
def share(angle, layers=10, N=600, pitch=30, open_share=0.5):
    s=pitch*math.sqrt(open_share)
    yy,xx=np.mgrid[0:N,0:N].astype(float); xx-=N/2; yy-=N/2
    m=np.ones((N,N),bool); out=[]
    for k in range(layers):
        t=math.radians(angle*k); u=math.cos(t)*xx+math.sin(t)*yy; v=-math.sin(t)*xx+math.cos(t)*yy
        m&=((u%pitch)<s)&((v%pitch)<s); out.append(m.mean())
    return out
for a in (1.1,5,15):
    o=share(a); print(f"twist {a} deg per layer: open share after 2,5,10 layers {o[1]:.3f} {o[4]:.4f} {o[9]:.5f}")
print("A single sieve keeps its own open share (0.5 here) whatever the hole size.")
# Elastic energy stored by squeezing or stretching: 0.5*stress*strain / density
for name,E,eps,rho in (("rubber",5e6,3,1000),("steel",200e9,0.002,7800),("carbon nanotube",1e12,0.05,1300)):
    print(f"{name} elastic storage {0.5*E*eps*eps/rho/1e6:.3f} MJ/kg")
print("Gasoline about 44 MJ/kg; lithium-ion about 1 MJ/kg")

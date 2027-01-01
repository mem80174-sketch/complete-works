import math
# Coating thermal penalty at rocket throat heat flux 100 MW/m2 and cold plate 1 MW/m2
for name,k in (("alumina",30),("AlN",170),("diamond-like",5)):
    for t in (1e-6,10e-6):
        for q in (1e6,1e8):
            print(f"{name} {t*1e6:.0f} um at {q/1e6:.0f} MW/m2 adds {q*t/k:.1f} K")
# Burst vs continuous at equal mass using the blowing relation f=B/(exp(B)-1)
f=lambda B: B/math.expm1(B)
for B in (0.3,1,3):
    for d in (0.25,0.5):
        avg=d*f(B/d)+(1-d)*1.0
        print(f"mean blowing {B}, duty {d}: average heat flux {avg:.3f} vs continuous {f(B):.3f}")
# Hot-spot only: if only fraction h of area is overheated, targeting saves mass
for h in (0.05,0.1,0.25):
    print(f"hot spots {h:.0%} of area: targeted delivery uses {h:.0%} of the mass of full-area delivery at the same local rate")
# Heat sink per kg
for n,H in (("water",4.0e6),("CO2 gas",0.6e6),("ablator",1.5e7)):
    print(n, f"needs {0.8e6*0.5/H:.3f} kg/m2/s to absorb half of 0.8 MW/m2")

import math
for r in (3,10,100): print('cascade stages 10mm to 10nm at',r,math.ceil(math.log(1e6)/math.log(r)))
kT=1.38e-23*300
for E in (1e6,1e7,1e8): print('polar alignment U/kT',E,round(6.2e-30*E/kT,4))
print('ALD 100nm hours at 3s/cycle',round(1000*3/3600,2))
print('hold field V/m for 1ng 1fC',round(1e-12*9.81/1e-15))
for s in (2,5,10): print('biaxial stretch',s,'thickness share',1/s**2)

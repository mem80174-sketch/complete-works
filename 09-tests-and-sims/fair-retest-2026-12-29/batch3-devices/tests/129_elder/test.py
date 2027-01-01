import math
m,h=70,0.9
E=m*9.81*h
print('fall energy J',E,'time s',math.sqrt(2*h/9.81))
for d in (0.02,0.05,0.1): print('stopping distance',d,'mean force kN',round(E/d/1000,1))
# knee torque to hold body weight quasi-statically with lever 0.15 m
for lev in (0.1,0.15,0.2): print('lever',lev,'torque per knee Nm',round(m*9.81*lev/2))
print('timing margin ms',round(math.sqrt(2*h/9.81)*1000-20-80))

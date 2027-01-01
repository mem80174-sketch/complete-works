import json, math
o={}
day=100000
for n,l in (('star',0.0008),('moon',0.075)):
    print(n,'day/night',f'{day/l:.0e}','approx W/m2',f'{l/100:.1e}')
print('10 cm2 cell at moon, 20%',f'{0.075/100*1e-3*0.2:.1e} W')
print(json.dumps(o,default=float))

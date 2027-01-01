import math
def osf(Re,a=0.2,d=0.02,g=0.05):
  j=0.6522*Re**-0.5403*a**-0.1541*d**0.1499*g**-0.0678*(1+5.269e-5*Re**1.340*a**0.504*d**0.456*g**-1.055)**0.1
  f=9.6243*Re**-0.7422*a**-0.1856*d**0.3053*g**-0.2659*(1+7.669e-8*Re**4.429*a**0.920*d**3.767*g**0.236)**0.1
  return j,f
Pr=7.0
for Re in (300,1000,2000):
  j,f=osf(Re)
  Nu_o=j*Re*Pr**(1/3)
  # straight duct laminar
  Nu_s=4.36; f_s=16/Re
  # equal pumping power: f Re^3 constant. Lower Re for offset strip.
  target=f_s*Re**3
  lo,hi=10.0,Re
  for _ in range(80):
    m=(lo+hi)/2
    if osf(m)[1]*m**3>target: hi=m
    else: lo=m
  Nu_eq=osf(m)[0]*m*Pr**(1/3)
  print(Re,'offset strip at equal pump power vs straight',round(Nu_eq/Nu_s,2),'Re',round(m))
print('alternating-turn field must exceed the offset-strip result by 10 percent; no geometry-specific correlation is filed')

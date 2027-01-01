import math
# dielectric slab reflection at normal incidence
for eps in (4,6,10):
  g=(math.sqrt(eps)-1)/(math.sqrt(eps)+1)
  print('permittivity',eps,'reflected power fraction',round(g*g,3))
f=1e9; sd=1/math.sqrt(math.pi*f*4e-7*math.pi*5.8e7)
print('copper skin depth at 1 GHz um',sd*1e6,'absorption dB in 0.1 mm',8.686*1e-4/sd)

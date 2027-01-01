import json, math
o={}
# NHNM at 1 s period
db=-116.85+32.51*math.log10(1.0)
psd=10**(db/10)
a_rms=math.sqrt(psd*1.0)
o['nhnm_rms_accel_1Hz']=a_rms
# upper bound harvested power for proof mass m and stroke z: P ~ m*a*z*w
for m in (0.1,1,10):
    o[f'harvest_W_nhnm_{m}kg']=m*a_rms*0.01*2*math.pi*1
# scale published harvester by a^2
for a in (a_rms,1e-3,1e-2,0.1):
    o[f'scaled_harvester_W_a{a:.0e}']=3.24e-3*(a/(0.4*9.81))**2*2.36
o['sensor_W']=0.29
o['battery_kg_per_yr_250Whkg']=0.29*8760/250
o['solar_W_needed']=0.29/0.15
o['loc_scatter_16_vs_4']=0.5
o['duty_cycle_possible_at_0.1ms2']=o['scaled_harvester_W_a1e-01']/0.29
print(json.dumps(o,default=float))

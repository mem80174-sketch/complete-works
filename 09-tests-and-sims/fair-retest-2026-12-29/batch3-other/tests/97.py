import json, math
o={}
# cool a 100 km x 100 km patch, 50 m mixed layer, by 1 K
A=1e10; z=50
Q=A*z*1025*4000
o['heat_J']=Q
# cold water 10 K cooler
Vc=Q/(1025*4000*10)
o['cold_water_km3']=Vc/1e9
# wave pump 1 m3/s for 2 days
for q in (0.1,1,5):
    o[f'buoys_q{q}']=Vc/(q*2*86400)
# pump power for density head
dh=(1027-1023)/1025*200
o['density_head_m']=dh
o['pump_kW_1m3s']=1025*9.81*dh/0.5/1000
o['buoy_wave_kW_10m']=0.49*4*8*10*0.2
o['cost_B_at_100k_each']=o['buoys_q1']*1e5/1e9
o['storm_W']=6e14
o['turbine_array_GW']=300
print(json.dumps(o,default=float))

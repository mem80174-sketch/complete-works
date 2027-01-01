import json, math
o={}
o['riblet_saving_pct']=100*(1-26386.2/28433.4)
o['public_riblet_pct']=6
# riblet spacing check for 0.2 m water pipe
for v in (1,2,3):
    Re=v*0.2/1e-6; f=0.316/Re**0.25; ut=v*math.sqrt(f/8)
    o[f'spacing_um_v{v}']=15e-6/ut*1e6
# dimples: heat transfer gain with friction penalty
o['dimple_score']=1.7
# isolation: transmissibility
def Tr(r,z): return math.sqrt((1+(2*z*r)**2)/((1-r*r)**2+(2*z*r)**2))
# -73.7 dB at 1 Hz implies natural frequency
fn=1/math.sqrt(10**(73.7/20))
o['fn_needed_Hz']=fn
o['static_deflection_m']=9.81/(2*math.pi*fn)**2
o['isolation_dB_1Hz_fn0.5']=20*math.log10(Tr(2,0.1))
o['isolation_dB_10Hz_fn0.5']=20*math.log10(Tr(20,0.1))
o['skyhook_peak_reduction_pct']=100*(1-1.05/4.34)
o['harvest_W_5mm_50Hz_100kg']=0.5*100*(2*math.pi*50*0.005)**2*0.01
print(json.dumps(o,default=float))

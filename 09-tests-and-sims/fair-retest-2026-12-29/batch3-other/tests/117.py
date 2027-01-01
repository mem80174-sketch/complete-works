import json, math
o={}
T=2300; sf=2; pb=250e6; tau=120e6
# standard spline bearing: T = 0.75*n*h*L*(d/2)*p
def spline(T):
    d=0.01
    while 0.75*30*0.0025*0.035*(d/2)*pb < sf*T: d+=0.0005
    return d*1000
o['spline_bearing_mm']=spline(T)
o['shaft_shear_mm']=(16*sf*T/(math.pi*tau))**(1/3)*1000
# hex: torque capacity limited by bearing on flats; use same lever
def hexd(T):
    af=0.01
    while 0.82*6*(0.577*af*0.45)*0.035*(0.35*af)*pb < sf*T: af+=0.0005
    return af*1000
o['hex_bearing_mm']=hexd(T)
o['filed_spline_mm']=193.3
# unsprung vs conventional EV
o['unsprung_saving_vs_hub_motor_kg']=113
o['unsprung_saving_vs_inboard_EV_kg']=0
# planetary at wheel adds mass
o['wheel_end_planetary_kg']=4*8
# tire rolling resistance
o['range_gain_pct_10pct_crr']=0.1*49/171*100
# braking recapture
o['regen_share']=0.59
o['teg_share']=1.46/121.5
o['swap_time_centerlock_s']=5
print(json.dumps(o,default=float))

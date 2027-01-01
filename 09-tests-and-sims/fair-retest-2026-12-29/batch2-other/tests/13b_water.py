
import json, math
o={}
F2K=lambda f:(f-32)*5/9+273.15
def cop(tc,kw): return tc*0.29307/kw
# Trane 12.5 gpm, load 50F -> LWT ~41.5F. Evaporator 5K below LWT, condenser 8K above source EWT
def carnot(src,lwt):
    Te=lwt-5; Tc=src+8
    return Te/(Tc-Te)
c50=cop(55.7,2.29); c90=cop(48.0,3.97); c70=cop(52.2,3.05)
lwt=F2K(41.5)
frac=(c50/carnot(F2K(50),lwt)+c90/carnot(F2K(90),lwt))/2
pred=frac*carnot(F2K(70),lwt)
o['validation_70F']=[pred,c70,100*(pred/c70-1)]
base=cop(50.5,3.49)*0.4+cop(48.0,3.97)*0.6
o['baseline_cop']=base
ice=frac*carnot(26.7+273.15,-5.56+273.15)
o['ice_making_cop']=ice
unit=c50
rej=1+1/unit
e=1/unit+rej/ice
o['cascade_kWh_per_kWh']=e
o['baseline_kWh_per_kWh']=1/base
o['cascade_vs_baseline_pct']=100*(e*base-1)
o['direct_melt_kWh_per_kWh']=1/ice
o['direct_melt_vs_baseline_pct']=100*(base/ice-1)
# storage
for fr in (0,0.14):
    o[f'kWh_per_m3_fiber_{fr}']=917*(1-fr)*334/3600
o['hours_10kW_1m3_14pct']=o['kWh_per_m3_fiber_0.14']/10
# passive wall: 3 m, 5 cm gap, 10 K
H=3; g=0.05; dT=10; rho=1.2; nu=1.5e-5
dp=rho*9.81*H*dT/293
Dh=2*g
def fr_(v):
    Re=v*Dh/nu
    f=96/Re if Re<2300 else 0.316/Re**0.25
    return (f*H/Dh+1.5)*0.5*rho*v*v
lo,hi=1e-4,5
for _ in range(80):
    m=(lo+hi)/2
    if fr_(m)<dp: lo=m
    else: hi=m
v=lo
o['wall_velocity_m_s']=v
o['wall_W_per_m_if_full_10K']=rho*1005*g*v*dT
# heat transfer limited: Nu=7.54 laminar parallel plates
Nu=7.54; h=Nu*0.026/Dh
UA=2*h*H
mdot=rho*1005*g*v
eff=1-math.exp(-UA/mdot)
o['wall_heat_transfer_effectiveness']=eff
o['wall_W_per_m_limited']=mdot*dT*eff
o['flood_L_s_for_3kW_at_5K']=3000/(4186*5)
o['hydro_W_5Ls_2m']=1000*9.81*0.005*2*0.4
print(json.dumps(o,indent=1))

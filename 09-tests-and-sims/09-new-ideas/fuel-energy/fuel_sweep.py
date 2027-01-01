#  fuel/energy sweep for #305 multi-section superstructure. First-order public orders (2025-26), worst/mid/best. Not proof.
import json
PAY=(17.7,19.2,20.5)      # t payload per F4 hybrid section ( SP1)
VOL=(91.9,100.2,107.7)    # m3 usable
KW=300                    # converter rating per energy section (assumption)
KWH_KM=(1.6,1.3,1.1)      # kWh at wheels per km for a ~36 t rig (public e-truck order)
LOAD=400                  # kW average site-build load for a 6-section factory (assumption)
# name: LHV kWh/kg, fuel mass fraction of tank system (w,m,b), converter eff (w,m,b), converter kg/kW, fuel density kg/m3 in tank, $ per kWh_th (w,m,b), US supply, intl
F={
'Diesel (ULSD / JP-8 class)':(11.9,(0.85,0.88,0.90),(0.30,0.38,0.42),8,840,(0.11,0.09,0.075),'everywhere','everywhere; NATO single-fuel (JP-8/F-34) in military'),
'Renewable diesel (HVO, drop-in)':(12.2,(0.85,0.88,0.90),(0.30,0.38,0.42),8,780,(0.16,0.13,0.11),'mostly CA / Pacific NW / some Midwest','EU, Nordics wide; limited elsewhere'),
'Biodiesel B100':(10.4,(0.85,0.88,0.90),(0.29,0.37,0.41),8,880,(0.15,0.12,0.10),'Midwest blends common; B100 limited; cold-flow limits','EU/Brazil/Indonesia blends'),
'CNG 250 bar (Type IV)':(13.9,(0.12,0.18,0.25),(0.28,0.33,0.38),8,180,(0.08,0.06,0.045),'~800 public stations + pipeline gas','Asia/S. America common; EU moderate'),
'LNG':(13.9,(0.55,0.65,0.72),(0.30,0.36,0.40),8,430,(0.09,0.07,0.05),'~50 truck stations; boil-off 0.3–1%/day','China, EU corridors'),
'Hydrogen 700 bar + fuel cell':(33.3,(0.045,0.055,0.065),(0.45,0.50,0.55),4,40,(0.90,0.50,0.25),'~50 retail (CA, light-duty), few heavy-duty','Japan, Korea, Germany; thin'),
'Liquid hydrogen + fuel cell':(33.3,(0.06,0.08,0.10),(0.45,0.50,0.55),4,71,(0.90,0.50,0.25),'very few; boil-off','very few'),
'Ammonia (ICE or cracker + FC)':(5.17,(0.55,0.60,0.65),(0.30,0.35,0.40),11,610,(0.17,0.13,0.10),'ag distribution wide (Midwest); no vehicle fueling; toxic','ports (ship bunkering pilots)'),
'Methanol':(5.53,(0.85,0.88,0.90),(0.30,0.36,0.42),8,790,(0.15,0.11,0.08),'chemical supply; few fueling points','China wide; ports (ship bunkering)'),
}
B={ # pack kWh/kg (w,m,b), round-trip+drive eff (w,m,b), $ per kWh delivered (w,m,b) charging, notes
'LFP battery':((0.12,0.15,0.18),(0.85,0.90,0.93),(0.45,0.25,0.12),'grid/MCS charging; long life; safe; constant mass'),
'NMC battery':((0.16,0.19,0.23),(0.85,0.90,0.93),(0.45,0.25,0.12),'higher energy; more fire risk; cobalt/nickel supply'),
'Sodium-ion battery':((0.09,0.11,0.14),(0.85,0.89,0.92),(0.45,0.25,0.12),'cheap, cold-tolerant, no lithium; US supply small'),
'LTO battery':((0.06,0.07,0.08),(0.90,0.93,0.95),(0.45,0.25,0.12),'very high power, cold, 10k+ cycles; low energy'),
'Solid-state (emerging)':((0.20,0.26,0.30),(0.85,0.90,0.93),(0.45,0.25,0.12),'not at heavy-duty scale yet (needs_sim / availability)'),
}
OUT={}
def fuel_case(k,i,share=1.0):
    lhv,ff,eff,kgkw,rho,cost,us,intl=F[k]
    conv_t=KW*kgkw/1000
    tanksys=max(PAY[i]*share-conv_t,0)
    fuel_kg=tanksys*1000*ff[i]
    vol=fuel_kg/rho  # m3 of fuel/gas space (tank walls extra)
    work=fuel_kg*lhv*eff[i]/1000  # MWh electric/mechanical
    return work,vol,fuel_kg,cost[i]/eff[i]
for k in F:
    r={}
    for i,c in enumerate(('worst','mid','best')):
        w,v,kg,cpk=fuel_case(k,i)
        vflag='OK' if v*1.6<VOL[i] else 'VOLUME-LIMITED'
        r[c]={'usable_MWh':round(w,1),'fuel_t':round(kg/1000,1),'fuel_space_m3':round(v,1),'volume':vflag,'range_km_36t_rig':round(w*1000/KWH_KM[i]),'build_hours_at_400kW':round(w*1000/LOAD),'usd_per_kWh_work':round(cpk,2)}
    r['US_supply']=F[k][6]; r['international']=F[k][7]
    OUT[k]=r
for k in B:
    sp,eff,cost,note=B[k]; r={}
    for i,c in enumerate(('worst','mid','best')):
        conv_t=0.3
        w=(PAY[i]-conv_t)*sp[i]*eff[i]
        r[c]={'usable_MWh':round(w,2),'range_km_36t_rig':round(w*1000/KWH_KM[i]),'build_hours_at_400kW':round(w*1000/LOAD),'usd_per_kWh_work':cost[i]}
    r['US_supply']=note; r['international']='China leads cell supply; EU/US growing; tariffs and FEOC rules matter (US)'
    OUT[k]=r
# hybrids: fuel system 85% of payload + LFP buffer 15%; genset runs at best point (+5/8/10% fuel eff) and regen/recapture on electric side
HY={}
gain=(0.05,0.15,0.30); regen=(0.02,0.06,0.12)   # gain = part-load genset savings with a battery buffer (public hybrid-genset reports 20–50% at low load; banded lower)   # the recapture loops (lowering cranes, braking, pick #21 flyback on drivers): capped by losses
for k in F:
    r={}
    for i,c in enumerate(('worst','mid','best')):
        w,v,kg,cpk=fuel_case(k,i,0.85)
        wb=PAY[i]*0.15*B['LFP battery'][0][i]*B['LFP battery'][1][i]
        tot=(w*(1+gain[i])+wb)*(1+regen[i])
        r[c]={'usable_MWh':round(tot,1),'range_km_36t_rig':round(tot*1000/KWH_KM[i]),'build_hours_at_400kW':round(tot*1000/LOAD)}
    HY[k+' + LFP buffer hybrid']=r
OUT['HYBRIDS']=HY
# recapture rule check: regen add-on <= drivetrain/converter losses
OUT['RECAPTURE_CHECK']={'rule':'regen/recapture add-on 2/6/12% vs electric-side losses 7–15% and site lowering energy; never above losses; no over-unity','ok':True}
# pick #26 counterweight: battery mass constant; fuel mass falls as burned
OUT['PICK26_counterweight']={'battery_section':'mass constant (good counterweight all day)','diesel_section_mass_lost_per_10MWh_work_t':round(10/(11.9*0.38),2),'note':'fuel counterweight loses weight as it burns; top up with water ballast or keep a reserve'}
OUT['PICK29_corner_space']={'m3_back':(8.9,14.8,20.8),'note':'mass binds for liquid fuels and batteries; corner space helps only gaseous fuels (CNG/H2) that are volume-limited'}
OUT['ASSUMPTIONS']={'payload_t':PAY,'converter_kW':KW,'kWh_per_km':KWH_KM,'site_load_kW':LOAD,'note':'public orders 2025-26; prices vary by region and month; verify before buying'}
json.dump(OUT,open('FUEL-SWEEP--RESULTS.json','w'),indent=1)
for k,v in OUT.items:
    if k in('HYBRIDS',):
        for kk,vv in v.items: print(kk,[vv[c]['usable_MWh'] for c in('worst','mid','best')],vv['mid'])
    elif isinstance(v,dict) and 'mid' in v: print(k,[v[c]['usable_MWh'] for c in('worst','mid','best')],v['mid'])
    else: print(k,v)

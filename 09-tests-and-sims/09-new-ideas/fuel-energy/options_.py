#  buyer-options menu + best combos with picks #30-#32. First-order public orders; worst/mid/best.
import json,math
O=json.load(open('FUEL-SWEEP--RESULTS.json'))
LOAD=400; DAY=LOAD*24/1000  # MWh/day site need at 400 kW average = 9.6
C=('worst','mid','best')
R={}
# --- solar on sections: roof 2.59 x 16.15 m = 41.8 m2; fold-outs give 1x/2x/3x roof
roof=2.59*16.15; area=(roof*1,roof*2,roof*3); eff=(0.19,0.21,0.23); psh=(3.0,4.5,6.0); sys=(0.78,0.83,0.87)
R['Solar fold-out panels, one section']={c:{'m2':round(area[i]),'kWh_day':round(area[i]*eff[i]*psh[i]*sys[i]),'build_h_day_at_400kW':round(area[i]*eff[i]*psh[i]*sys[i]/LOAD,2),'usd_kWh':(0.20,0.10,0.06)[i]} for i,c in enumerate(C)}
R['Solar fold-out, 6 sections']={c:{'m2':6*v['m2'],'kWh_day':6*v['kWh_day'],'share_of_9.6_MWh_day_%':round(100*6*v['kWh_day']/(DAY*1000),1)} for c,v in R['Solar fold-out panels, one section'].items()}
# --- site array carried in: 0.5 / 1 / 2 MWp; ~5.5-6 m2 per kWp ground; ~1 section per ~0.35 MWp (panels ~25 kg/400 W + racking)
mwp=(0.5,1.0,2.0)
R['Solar site array (carried in)']={c:{'MWp':mwp[i],'m2':round(mwp[i]*1000*(6.0,5.7,5.5)[i]),'MWh_day':round(mwp[i]*psh[i]*sys[i],1),'build_h_day_at_400kW':round(mwp[i]*psh[i]*sys[i]*1000/LOAD,1),'sections_to_carry':math.ceil(mwp[i]/0.35),'usd_kWh':(0.15,0.08,0.05)[i]} for i,c in enumerate(C)}
# --- roofed ring solar (pick #27 + sealed #33): 678 m2 roof for 6 sections
R['Solar on the roofed hex ring (6 sections, ~678 m2) — sealed #33']={c:{'m2':678,'kWh_day':round(678*eff[i]*psh[i]*sys[i]*(0.7,0.85,0.95)[i])} for i,c in enumerate(C)}
# --- small wind: 10 kW trailer turbines, 4/6/10 units, CF 0.10/0.20/0.30
n=(4,6,10); cf=(0.10,0.20,0.30)
R['Small wind (10 kW trailer turbines)']={c:{'units':n[i],'MWh_day':round(n[i]*10*cf[i]*24/1000,2),'build_h_day_at_400kW':round(n[i]*10*cf[i]*24/LOAD,1),'usd_kWh':(0.35,0.20,0.12)[i]} for i,c in enumerate(C)}
# --- grid / shore: 100 kW / 500 kW / 1.5 MW connection or MCS
kw=(100,500,1500)
R['Grid / shore / MCS charging']={c:{'kW':kw[i],'MWh_day':round(min(kw[i],LOAD*2)*24/1000,1),'build_h_day_at_400kW':round(min(kw[i]/LOAD,1)*24,1),'usd_kWh':(0.30,0.18,0.10)[i]} for i,c in enumerate(C)}
# --- swap-out sections (pick #31): 1 swap per day per truck; LFP or diesel section
R['Swap-out energy sections (#31)']={c:{'LFP_MWh_per_swap':O['LFP battery'][c]['usable_MWh'],'diesel_MWh_per_swap':O['Diesel (ULSD / JP-8 class)'][c]['usable_MWh'],'LFP_swaps_per_day_for_400kW':round(DAY/O['LFP battery'][c]['usable_MWh'],1)} for c in C}
# --- fuels, batteries, hybrids from 
for k in ['Diesel (ULSD / JP-8 class)','Renewable diesel (HVO, drop-in)','LNG','Methanol','Hydrogen 700 bar + fuel cell','Ammonia (ICE or cracker + FC)','LFP battery','NMC battery','Sodium-ion battery','LTO battery','Solid-state (emerging)']:
    R[k]={c:{'usable_MWh':O[k][c]['usable_MWh'],'build_h_at_400kW':O[k][c]['build_hours_at_400kW'],'usd_kWh_work':O[k][c]['usd_per_kWh_work']} for c in C}
for k,v in O['HYBRIDS'].items():
    if k.startswith(('Diesel','Renewable','LNG','Methanol')): R[k]={c:{'usable_MWh':v[c]['usable_MWh'],'build_h_at_400kW':v[c]['build_hours_at_400kW']} for c in C}
# --- pick #32 waste heat from a diesel section: fuel heat x (1-eff) x recoverable 0.3/0.5/0.6
fuelMWh={c:O['Diesel (ULSD / JP-8 class)'][c]['fuel_t']*11.9 for c in C}
effd=dict(zip(C,(0.30,0.38,0.42)))
R['Genset waste heat to site heat (#32), diesel section']={c:{'useful_heat_MWh_th':round(fuelMWh[c]*(1-effd[c])*(0.3,0.5,0.6)[i])} for i,c in enumerate(C)}
# --- pick #30 battery counterweight: LFP section mass constant ~17-20 t; also stores daytime solar for night
R['Battery counterweight section (#30)']={c:{'mass_t_constant':(17.7,19.2,20.5)[i],'night_hours_at_400kW_from_its_store':round(O['LFP battery'][c]['usable_MWh']*1000/LOAD,1)} for i,c in enumerate(C)}
# --- best combos per tier: fuel saved per day vs 9.6 MWh/day all-diesel
def combo(solar_kwh_day,grid_mwh_day=0,wind=0):
    ren=min(solar_kwh_day/1000+grid_mwh_day+wind,DAY); return round(ren,1),round(100*ren/DAY)
sa=R['Solar site array (carried in)']; sf=R['Solar fold-out, 6 sections']; wd=R['Small wind (10 kW trailer turbines)']
COMBO={}
for i,c in enumerate(C):
    COMBO[c]={
 'Commercial A (sunny site): 1 MWp site array + fold-outs + LFP counterweight (#30) + HVO/diesel hybrid + swap (#31) + heat (#32)':combo(sf[c]['kWh_day']+R['Solar site array (carried in)']['mid']['MWh_day']*1000*(psh[i]/4.5)),
 'Commercial B (grid site): 500 kW grid + LFP counterweight + diesel/HVO hybrid backup':combo(0,R['Grid / shore / MCS charging']['mid']['MWh_day']),
 'Military: JP-8 multi-fuel hybrid + LFP/LTO counterweight + fold-outs (silent watch) + swap convoys + heat for shelters':combo(sf[c]['kWh_day']),
 'Private: fold-outs + 0.5 MWp array + LFP/Na-ion counterweight + small wind + small HVO extender':combo(sf[c]['kWh_day']+R['Solar site array (carried in)']['worst']['MWh_day']*1000*(psh[i]/3.0),0,wd[c]['MWh_day']),
}
R['BEST_COMBOS_pre_ (old grading, kept for record)']=COMBO
# ---  regrade: C < M < P (C least, M middle, P best), listed C, M, P; P at any scale
def arr(mwp,i): return mwp*psh[i]*sys[i]*1000
ring=R['Solar on the roofed hex ring (6 sections, ~678 m2) — sealed #33']
G=R['Grid / shore / MCS charging']
CO2={}
for i,c in enumerate(C):
    CO2[c]={
 'C sunny site: fold-outs + 0.5 MWp array + LFP counterweight (#30) + diesel/HVO hybrid':combo(sf[c]['kWh_day']+arr(0.5,i)),
 'C grid site: 100 kW grid + fold-outs + LFP counterweight + diesel/HVO hybrid':combo(sf[c]['kWh_day'],G['worst']['MWh_day']),
 'M sunny site: fold-outs + 1 MWp array + roofed ring (#33) + LFP/LTO counterweight + JP-8 multi-fuel hybrid + swap (#31) + heat (#32)':combo(sf[c]['kWh_day']+arr(1.0,i)+ring[c]['kWh_day']),
 'M grid site: 500 kW grid + fold-outs + LFP/LTO counterweight + JP-8 hybrid backup':combo(sf[c]['kWh_day'],G['mid']['MWh_day']),
 'P sunny site: fold-outs + 2 MWp array + roofed ring (#33) + small wind + LFP/Na-ion counterweight + HVO hybrid + swap (#31) + heat (#32)':combo(sf[c]['kWh_day']+arr(2.0,i)+ring[c]['kWh_day'],0,wd[c]['MWh_day']),
 'P grid site: 1.5 MW grid/MCS + fold-outs + roofed ring + LFP/Na-ion counterweight + HVO hybrid backup':combo(sf[c]['kWh_day']+ring[c]['kWh_day'],G['best']['MWh_day']),
}
R['BEST_COMBOS (renewable/grid MWh per day covered of 9.6, %)']=CO2
for c in C:
    v=list(CO2[c].values()); assert v[0][1]<=v[2][1]<=v[4][1] and v[1][1]<=v[3][1]<=v[5][1], (c,v)
json.dump(R,open('OPTIONS--RESULTS.json','w'),indent=1)
for k,v in R.items(): print(k,'->',v.get('mid',v))

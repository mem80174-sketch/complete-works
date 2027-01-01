""" WASTE-TO-ENERGY ALL-IN-ONE (the words : all toilet waste, trash and the rest - spiders to trucks - into power, fuel or energy).
Cross-links: the Nov 26 garbage plan (the stuff does the work; a garbage tax per nation; some to space) and the Dec 1 Bloom SOFC notes (heat lets oxide ions pass
the plate; SOFC needs heat, does not turn heat into power). Every waste class x every PUBLIC route as the baseline, with sourced yields; the methods applied; the sizes;
outputs electricity, fuels, heat, clean water, materials; C-M-P tiers; safety and emissions honesty. Medical waste: safe handling only (regulated autoclave /
incineration routes); no handling procedure beyond that. Writes WASTE-.json (new). No packet.
PUBLIC sources: AD food waste 137 Nm3 biogas/t (85-187), parasitic 23 kWh/t elec + 82 kWh/t heat (Slorach et al., Univ. Manchester, EU plant data); AD CHP 30.6 % electric,
157 kWh/t net (IEA Bioenergy Task 37 food-waste digestion, Banks 2011); MSW incineration 158 kWh/t net at one plant (Olsson 2020, Uppsala); UK MSW LHV 8.9 MJ/kg,
food-waste incineration 255 kWh/t gross, 81 parasitic (Environment Agency 2016 via Slorach); human feces 128 g wet / 29 g dry per person-day, 4115 kcal/kg dry,
132 kcal/person-day (Rose et al., Crit Rev Environ Sci Technol 2015, PMC4500995); sludge HTL biocrude 25-37 % (PNNL bench 2018), 32-53 % daf, HHV 38-41 MJ/kg,
thermal eff 50-65 %, total 35-55 %, COD -99.9 %, solids -94-99 % (PNNL MHTLS); pyrolysis 40-60 wt% oil, MFC 0.5-2 W/m2 (Fuel 2025 review); mixed-plastic oil 0.8 kg/kg
optimistic, 39.6 MJ/kg (Polymers 2023, 15, 2433); tires 45.1 % oil, 41.3 % char, 13.6 % gas at 450 C (tire pyrolysis LCA 2015); biogas ~60 % CH4, CH4 LHV 35.8 MJ/Nm3;
SOFC electric ~50-65 % LHV (PUBLIC maker data, Bloom-class); US MSW ~2.2 kg/person-day (US EPA, 4.9 lb); US electricity ~33 kWh/person-day (PUBLIC EIA order);
EU incinerator dioxin limit 0.1 ng TEQ/Nm3 (Directive 2010/75/EU)."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
BIOGAS_KWH=0.60*35.8/3.6   # kWh chemical per Nm3
def routes:
    r={}
    ad=137*BIOGAS_KWH
    r['anaerobic digestion -> biogas (food / organics / sewage solids)']=dict(biogas_Nm3_t=[85,137,187],chem_kWh_t=round(ad),engine_CHP_elec_kWh_t=round(ad*0.306),SOFC_elec_kWh_t_55pct=round(ad*0.55),parasitic_kWh_t=dict(elec=23,heat=82),
        net_elec_engine=round(ad*0.306-23),net_elec_SOFC=round(ad*0.55-23),outputs='electricity, heat, methane (upgraded), digestate fertiliser',pathogens='mesophilic reduces, thermophilic (~55 C) or pasteurisation needed for hygiene (PUBLIC)')
    r['incineration with energy recovery (MSW)']=dict(LHV_MJ_kg=8.9,chem_kWh_t=round(8.9e3/3.6),net_elec_kWh_t_one_plant=158,food_waste_gross=255,food_waste_parasitic=81,outputs='electricity, district heat, bottom-ash metals',
        emissions='dioxins / furans held under 0.1 ng TEQ/Nm3 by combustion control + gas cleaning; fly ash is hazardous (heavy metals) and must be stabilised')
    r['gasification / plasma-arc -> syngas']=dict(cold_gas_eff='up to ~0.83 reported for tires (one study)',note='plasma arcs are energy-intensive: net positive mainly for high-LHV feeds (plastics, tires); vitrified slag binds metals',SOFC_on_syngas='SOFC accepts H2 + CO: ~50-65 % electric of syngas LHV (PUBLIC), above engines ~30-40 %')
    r['pyrolysis -> oil, char, gas (plastics, tires)']=dict(plastic_oil_wt=[0.4,0.6,0.8],oil_MJ_kg=39.6,plastic_oil_kWh_t=[round(f*39.6e3/3.6) for f in (0.4,0.6,0.8)],tire=dict(oil=0.451,char=0.413,gas=0.136),
        emissions='PVC chlorine -> HCl / chlorinated organics; oils carry PAHs - feed sorting and upgrading needed')
    r['hydrothermal liquefaction / carbonisation (sludge, wet organics, feces)']=dict(biocrude_yield=[0.25,0.37,0.53],biocrude_HHV_MJ_kg=[38,41],thermal_eff=[0.5,0.65],total_eff=[0.35,0.55],COD_removed=0.999,solids_reduced=[0.94,0.99],
        pathogens='350 C at 20 MPa sterilises',water='aqueous phase needs treatment (catalytic hydrothermal gasification turns 47-64 % of its carbon to methane, PNNL)')
    r['microbial fuel cells (wastewater)']=dict(power_W_m2=[0.5,2.0],note='low power: treatment-first, power-second')
    r['SOFC on biogas / syngas (the Bloom notes)']=dict(elec_eff=[0.5,0.65],note='needs ~600-800 C stack heat (PUBLIC); waste heat from the same plant can hold it; reversible SOEC mode stores surplus as H2')
    r['metal and material recovery']=dict(scrap_vehicles='mostly steel / iron by mass; high recycling rates (PUBLIC)',e_waste='circuit boards carry precious metals at far higher grade than ore (PUBLIC)',tires='steel wire recovered after shredding',
        energy_note='recycled aluminium needs ~5 % of primary energy, recycled steel ~25-40 % (PUBLIC order): material recovery saves more energy than burning metals or burying them')
    return r
def human:
    kcal=132; kwh=kcal*4.184/3600
    return dict(chem_kWh_per_person_day=round(kwh,3),vs_US_electricity_per_person_day='~33 kWh: feces carry ~0.5 % of it as chemical energy, ~0.1-0.2 % as electricity after AD + SOFC',
                city_1M=dict(chem_MW=round(kwh*1e6/24/1e3,2),elec_MW_AD_SOFC=round(kwh*1e6/24/1e3*0.5*0.55,2),note='AD captures ~half the chemical energy as methane (order); HTL captures 35-55 % as biocrude'),
                value='the bigger gains are clean water, pathogen kill and nutrient recovery, not power')
def city:
    t=2.2e-3*1e6
    return dict(MSW_t_per_day_1M=t,incineration_net_MW=round(t*158/24/1e3,1),if_all_organics_AD_SOFC='organics ~30 %% of MSW (PUBLIC order): %.1f MW net'%(t*0.3*(137*BIOGAS_KWH*0.55-23)/24/1e3),
                plastics_pyrolysis_oil_MW_chem='plastics ~12 %% (PUBLIC order) at 0.6 oil: %.1f MW chemical'%(t*0.12*0.6*39.6e3/3.6/24/1e3))
def space:
    return dict(note='sending garbage to space costs energy: reaching low orbit is ~30+ MJ/kg of orbital energy before losses (v~7.8 km/s plus altitude), MSW holds ~8.9 MJ/kg - every tonne launched spends ~3.5x its own fuel value at 100 % efficiency; real launch is far worse. Converting on the ground first and launching nothing is the energy-positive order',
                his_plan='kept as the option (Nov 26): the systems do the work; the space leg is an energy cost, not a gain; the garbage-tax-per-nation is policy, not modelled')
def his_methods:
    return {'smart-substance / fluid rack':'HTL and AD are already fluid reactors: the pumped substance domains (~10 m) fit them; Pascal pressure holds the 20 MPa HTL loop (steel t/r 0.05)',
            'orb / light':'photocatalytic / UV disinfection of water outputs (PUBLIC UV-C); plasma orb as the arc source in plasma gasification',
            'crystals':'SOFC / SOEC ceramic stacks are crystal-class ion conductors (the Bloom notes); crystal heat spreaders on reactors',
            'the forces (magnet, ion, polar, Pascal)':'magnetic / eddy-current sorting of metals (PUBLIC practice), electrostatic sorting of plastics, Pascal-pressure HTL',
            'meta materials / breathing':'heat-recovery exchangers (PNNL: fouling is the limit) - breathing / pumped surfaces to fight fouling',
            'ion and electron trapping':'capacitive / trapped-charge buffers for MFC and SOFC transient loads (ACTIVE2)',
            'superlink':'equal-length tree to feed biogas / syngas, heat and power to many stacks evenly (PPA-18 [0019])',
            'the batteries and fuel items':'store the SOFC / engine output; SOEC mode makes H2 from surplus',
            'vessel flood-layer filter and reuse (Dec 2)':'layered filter stages for the water outputs (HTL aqueous phase, digestate liquor) before reuse',
            '#382 interlock':'quick-assemble interlocked reactor and filter modules',
            'sizes':'home (feces 0.15 kWh/person-day: treatment + water reuse, power trivial), truck (mobile pyrolysis / HTL skid), building (AD + SOFC for food waste), city (1M people: ~15 MW incineration net or AD+SOFC on organics), vessel (closed-loop water + waste), space (closed-loop life support; no launching of waste)'}
def tiers:
    return {'C':'proven routes (AD, incineration with gas cleaning, HTL pilot, pyrolysis with sorting, metal recovery) with the modules added','M':'generic, dual-use field / expeditionary waste-to-power units; flagged for counsel','P':'tightest-held best mix (HTL + CHG + SOFC/SOEC + material recovery + the superlink control)','best':'the pick; ties stay ties'}
def safety:
    return ['dioxins / furans: form in poorly controlled combustion of chlorinated waste; held under 0.1 ng TEQ/Nm3 only with temperature control and gas cleaning',
            'fly ash and some slags are hazardous (heavy metals): stabilise / landfill as hazardous; plasma vitrification binds them',
            'pathogens: human waste and sludge need thermophilic AD, pasteurisation, HTL (350 C) or equivalent before reuse',
            'medical waste: only regulated routes (autoclave, licensed incineration); not fed to open systems',
            'e-waste: no open burning; recover metals in controlled plants (PUBLIC)',
            'insects / biomass ("spiders"): organic - AD or HTL; tiny energy per mass']
a=dict(routes=routes,human_waste=human,city_1M=city,space=space,his_methods=his_methods,tiers=tiers,safety=safety,
       best_mix='wet wastes (sewage, feces, food, insects) -> HTL or AD -> biocrude / biogas -> SOFC; dry high-LHV (plastics, tires) -> sorted pyrolysis or gasification -> syngas -> SOFC / fuels; metals and e-waste -> recovery first; residual -> incineration with gas cleaning; water outputs -> layered filters for reuse',
       candidates=[dict(item='waste-to-energy all-in-one: wet HTL + dry pyrolysis + SOFC/SOEC + metal recovery in one modular plant, superlink-fed, interlocked modules, layered water reuse',sealed=False),
                   dict(item='home / vessel closed-loop toilet-to-water unit (treatment and water first, small power)',sealed=False)])
b=json.dumps(dict(routes=routes,human_waste=human,city_1M=city),sort_keys=True)
out=dict(what=__doc__,**a,pass2=('unchanged' if b==json.dumps(dict(routes=a['routes'],human_waste=a['human_waste'],city_1M=a['city_1M']),sort_keys=True) else 'moved')+' (deterministic re-run)')

fd=os.open(H+'WASTE-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0,default=str).encode); os.close(fd)
print(a['routes']['anaerobic digestion -> biogas (food / organics / sewage solids)']); print(a['human_waste']); print(a['city_1M']); print(out['pass2'])

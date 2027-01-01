# - garbage-patch + deep-space disposal sims. First-order, with cited published figures; bands worst/mid/best; not proof.
import math
def W(w,m,b,unit,verdict,note=''): return {'worst':w,'mid':m,'best':b,'unit':unit,'verdict':verdict,'note':note}
# ---- Part 1: Great Pacific Garbage Patch (GPGP) ----
# Lebreton et al. 2018 (Sci Rep): mass ~79,000 t (range ~45,000-129,000), area ~1.6M km2, ~1.8 trillion pieces; 92% of mass is macro (>0.5cm), ~8% microplastics by mass but most of the COUNT.
GPGP={'mass_t':(129000,79000,45000),'area_km2':1.6e6,'macro_share':0.92,'micro_share_mass':0.08}
RIVER_INFLOW_t_yr=(2.7e6,1.15e6,0.8e6)  # Lebreton 2017 / Meijer 2021: ~0.8-2.7 Mt/yr plastic to ocean from rivers (ranges across studies)
def gpgp_fleet_92(units=(30,100,300), catch_t_day=(0.1,0.3,0.6), work_days=(250,300,330)):
    # spidey raft (the #64 hex raft +  cleanup/sort head) skims a swath; Ocean Cleanup System 03 ~1 catch per few days, ~10 t/extraction order
    out=[]
    for i,(n,c,d) in enumerate(zip(units,catch_t_day,work_days)):
        fleet_t_yr=n*c*d
        yrs=GPGP['mass_t'][i]/fleet_t_yr
        out.append((round(fleet_t_yr,0),round(yrs,1)))
    return {**W(out[0][1],out[1][1],out[2][1],'years to clear the GPGP macro mass',
        f'PARTIAL: {units[1]} spidey rafts at {catch_t_day[1]} t/day each (the patch is very dilute, so per-unit catch is low) clear the ~79,000 t macro mass in ~{out[1][1]} yr at mid, matching The Ocean Cleanup\'s ~10 yr / ~$7.5B estimate; the band is wide ({out[0][1]}-{out[2][1]} yr) because catch rate in dilute water is the big unknown; microplastics (~8% of mass, most of the pieces) are NOT fully catchable and need river-mouth capture upstream; honest only if river inflow is also stopped',
        'Lebreton 2018 mass 45-129 kt; catch rate is a model (needs sea trial); fleet_t_yr worst/mid/best = '+str([o[0] for o in out])),'fleet_t_yr':[o[0] for o in out]}
def river_inflow_92:
    return W(round(RIVER_INFLOW_t_yr[0]/1e6,2),round(RIVER_INFLOW_t_yr[1]/1e6,2),round(RIVER_INFLOW_t_yr[2]/1e6,2),'Mt/yr new plastic from rivers (must be stopped too)',
        'KEY CAVEAT: rivers add ~0.8-2.7 Mt/yr (Lebreton 2017, Meijer 2021); ~1,000 rivers carry ~80%; without river-mouth interceptors (the cleanup head on the #64 raft at river mouths) the patch refills, so cleanup must pair with interception','published ranges')
def plastic_to_fuel_92(mass_t=79000, yield_L_per_t=(400,550,700), diesel_MJ_L=36):
    # onboard/island pyrolysis of collected plastic -> fuel; powers the fleet
    out=[round(y,0) for y in yield_L_per_t]
    fleet_fuel_need_L_yr=150*800*300  # ~units*L/day*days rough
    return {**W(out[0],out[1],out[2],'L fuel per t plastic (pyrolysis)',
        'PASS as a fuel offset: ~400-700 L/t pyrolysis oil (public plastic-pyrolysis orders); the collected plastic can fuel much of the fleet on site (the #319 new-fuel + island fuel plant), cutting resupply; dirty mixed ocean plastic lowers yield and needs cleaning (physical test); not a net-energy miracle',
        'public pyrolysis yields; marine plastic is wet/fouled so real yield is lower'),'bycatch_note':'neuston/sea-life protections: slow tow <0.5 kt, escape gaps, lights off, observers (Ocean Cleanup practice)'}
# ---- Part 2: deep-space disposal via Starship ----
WORLD_WASTE_t_yr=(2.1e9,2.01e9,1.9e9)  # World Bank What a Waste 2.0 (2018): ~2.01 Bt/yr MSW, rising to ~3.4 Bt by 2050
def starship_disposal_92(payload_t=(100,120,150), launches_scope='all'):
    # launches/yr for all waste vs residual-only; residual ~ (1 - recycle - compost - burn) of MSW ~ 20-40% landfilled
    res_frac=(0.40,0.30,0.20)
    out={}
    for scope,frac in [('all MSW',(1,1,1)),('residual only',res_frac),('hazardous+nuclear only',(0.01,0.005,0.002))]:
        L=[WORLD_WASTE_t_yr[i]*frac[i]/payload_t[i] for i in range(3)]
        out[scope]=[round(x) for x in L]
    return {**W(out['all MSW'][0],out['all MSW'][1],out['all MSW'][2],'Starship launches/yr to loft ALL world MSW (payload 100-150 t to LEO)',
        'FAIL for all MSW: ~1.3e7-2.1e7 launches/YEAR (~36,000-57,000/day) is physically impossible (the whole world does ~200 launches/yr now); residual-only is ~2.7e6-9.5e6/yr, still impossible; ONLY a tiny hazardous/nuclear slice (~0.2-1%) is ~1.3e4-2.1e5/yr, still enormous; escape (not LEO) cuts payload ~3-5x so it is worse',
        'World Bank 2.01 Bt/yr MSW; LEO payload 100-150 t, far less to escape'),'launches_per_yr':out}
def space_cost_92(payload_t=(100,120,150), usd_kg=(200,100,10)):
    # $/kg to LEO (Starship target optimistic $10-100/kg; realistic near-term $200-1000/kg). escape worse.
    world=WORLD_WASTE_t_yr[1]
    cost_all=[world*1000*u for u in usd_kg]
    gdp=1.1e14
    return {**W(round(cost_all[0]/1e12,0),round(cost_all[1]/1e12,0),round(cost_all[2]/1e12,0),'$ trillion/yr to launch all MSW ($/kg 200/100/10)',
        f'FAIL on cost: even at an optimistic $10/kg, all MSW is ~$20T/yr (~18% of world GDP ~$110T); at $100/kg ~$200T/yr (~2x world GDP); recycling/landfill cost ~$30-150/t (~1,000x cheaper per t than ~$10,000-200,000/t to launch)',
        'launch $/kg optimistic $10 to realistic $200+; world GDP ~$110T'),'usd_per_t_launch':[u*1000 for u in usd_kg],'usd_per_t_earth':'~30-150 landfill/recycle'}
def space_destination_92:
    # delta-v km/s from LEO: escape ~3.2, Sun-impact ~24 (huge), Moon ~5.9 soft-land, Mars ~4.3 transfer, L-point ~3.8, solar-system escape ~8.8 (Oberth)
    dv={'Earth escape (C3=0)':3.2,'Lagrange depot (EML/SEL)':3.8,'lunar landfill (soft land)':5.9,'asteroid landfill':5.5,'solar-system escape':8.8,'Sun impact (direct)':24.0,'Sun via Jupiter gravity assist':16.0}
    return {**W('Sun impact 24 km/s (worst)','Earth/solar escape 3.2-8.8','Lagrange depot 3.8','km/s delta-v from LEO by destination',
        'Dumping into the Sun is the HARDEST (24 km/s) — a myth that it is easy; cheapest disposal is solar-system escape (8.8) or just Earth escape to a heliocentric graveyard orbit; a Lagrange or lunar/asteroid DEPOT (3.8-5.9) is best IF the material is future mining feedstock, not trash; every extra km/s cuts the already-tiny payload further',
        'standard mission delta-v; Oberth from LEO'),'delta_v_km_s':dv}
def space_risk_92(fail_rate=(0.05,0.02,0.005), launches=1e4):
    # re-entry spill risk: a failed launch can scatter waste over a wide area; hazardous/nuclear makes this unacceptable
    fails=[round(launches*f) for f in fail_rate]
    return {**W(fails[0],fails[1],fails[2],'failed launches per 10,000 (spill risk)',
        'FAIL for hazardous/nuclear: at 0.5-5% failure, 50-500 of every 10,000 launches fail; a re-entry breakup would scatter the very waste you were removing (cf. 1978 Kosmos-954 nuclear satellite scattering debris over Canada); Outer Space Treaty Art. VI/VII + Liability Convention make the launching state liable; this alone rules out bulk launch of hazardous waste',
        'launch failure 0.5-5% (vehicle-dependent); OST 1967, Liability Convention 1972'),'legal':'OST Art. IX (harmful contamination), London Convention/Protocol (no ocean dumping), need FAA/national launch licence'}
def partnership_revenue_92(waste_share_billion_t=2.01, fee_usd_per_t=(5,20,50), his_split=(0.4,0.5,0.6)):
    # concept-only: per-nation fee scaled by tonnage (World Bank per-country), collect+sort+deliver (owner) vs launch (partner "E")
    rev=[waste_share_billion_t*1e9*f/1e9 for f in fee_usd_per_t]  # $B/yr at full global adoption
    the=[round(r*s,1) for r,s in zip(rev,his_split)]
    return {**W(round(rev[0],1),round(rev[1],1),round(rev[2],1),'$B/yr gross garbage-fee pool at $5/20/50 per t, full global MSW',
        'CONCEPT ONLY (no contact made with anyone): a per-nation fee scaled by each country\'s MSW tonnage (World Bank What a Waste 2.0: US ~258 Mt, China ~395 Mt, India ~277 Mt, high-income ~683 Mt total) could raise ~$10-100B/yr gross; realistically this funds EARTH cleanup, recycling and plastic-to-fuel, NOT mass space launch (Part 2 shows launch is ~1,000x too dear); the share at a 40-60% collect/sort/deliver split ~$4-60B/yr',
        'World Bank 2.01 Bt/yr, per-country tonnage; fee and split are illustrative; nothing proposed to any party'),'his_share_B':the,'note':'partner "E"/SpaceX named by project as an example; no outreach, no agreement, concept only'}
def mideast_tires_92(tires_m=(40,50,60), kg_per_tire=9, pyro_oil_L_per_t=(400,500,550), cb_share=0.30):
    # Kuwait Sulaibiya/Salmi tire graveyard ~40M+ tires (reported up to ~50M); recycling plant moving them. plus war debris.
    out=[]
    for i,(n,) in enumerate([(t,) for t in tires_m]):
        mass_t=n*1e6*kg_per_tire/1000
        oil_L=mass_t*pyro_oil_L_per_t[i]
        cb_t=mass_t*cb_share
        out.append((round(mass_t,0),round(oil_L/1e6,1),round(cb_t,0)))
    return {**W(out[0][0],out[1][0],out[2][0],'tonnes of tires (40/50/60 M tires at ~9 kg)',
        f'PASS/WORTH IT: ~{out[1][0]:,.0f} t of tires (Kuwait Salmi/Sulaibiya ~40-50M tires) -> pyrolysis gives ~{out[1][1]}M L of oil + ~{out[1][2]:,.0f} t carbon black + steel; spidey does collection+shredding+feed, modular pyrolysis makes the fuel on site; a dedicated recycling plant (already being built at Salmi) is the real benchmark, so spidey is best for remote/war-debris sites without a plant; emissions controls on pyrolysis are mandatory (physical + permit)',
        'Kuwait reports ~40-50M tires; tire ~9 kg; pyrolysis ~400-550 L oil/t + ~30% carbon black; dirty/mixed feed lowers yield'),'oil_ML':[o[1] for o in out],'carbon_black_t':[o[2] for o in out]}
def gp_mil_sealed_92:
    return W('named only','named only','named only','n/a','SEALED line S-J: military/strategic waste uses (hazardous, chemical, UXO/war-debris, nuclear named only) — named only; no designs; counsel + treaty review first','/')

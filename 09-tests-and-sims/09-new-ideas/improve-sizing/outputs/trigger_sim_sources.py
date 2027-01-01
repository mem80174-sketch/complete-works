
# ===== LIB-adaptive_skin_74
def adaptive_skin_74(L_bg=(10000,3000,300), panel_nits=(1500,3000,5000), eff_lm_W=(20,40,80), latency_ms=(50,20,5), ang_rate_dps=(30,10,2), cone_deg=(10,30,60)):
    match=[min(p/b,1.0) for p,b in zip(panel_nits,L_bg)]
    pw=[math.pi*min(p,b)/e for p,b,e in zip(panel_nits,L_bg,eff_lm_W)]
    err=[l/1000*a for l,a in zip(latency_ms,ang_rate_dps)]
    sky=[(1-math.cos(math.radians(c/2)))/2 for c in cone_deg]
    return {**W(round(match[0],2),round(match[1],2),round(match[2],2),'brightness match to background (1 = matches)',
        'PARTIAL: camera+display skins match only for limited viewer angles and dim/indoor/overcast scenes; bright daylight sky (5-10k nits) beats outdoor panels; prior art heavy',
        f'power to emit at match {[round(x) for x in pw]} W/m2; latency image error {[round(x,3) for x in err]} deg; share of all viewing directions served per single-view panel {[round(x,4) for x in sky]} (light-field/multi-view needed for more)'),
        'power_W_m2':[round(x) for x in pw],'latency_err_deg':[round(x,3) for x in err],'view_share':[round(x,4) for x in sky]}

# ===== LIB-bore_dissipation
def bore_dissipation(h=20.0, a=(7.5,1.9,0.75)):
    out=[]
    for ai in a:
        h1=h; h2=h+2*ai  # reflected bore at the wall about doubles the step
        cb=math.sqrt(g*h2*(h1+h2)/(2*h1)); q=h1*cb
        Pd=RHO_W*g*q*(h2-h1)**3/(4*h1*h2); Fin=0.5*RHO_W*g*ai*ai*math.sqrt(g*h)
        out.append(min(Pd/Fin,1.0))
    return W(round(out[0],3),round(out[1],3),round(out[2],4),'share of incident flux lost in the bore / spray at the wall','PARTIAL: only big waves lose a real share; spray does not "stop" a wave','classical bore dissipation; CFD/flume needed for the true split')

# ===== LIB-carrier_311
def carrier_311(mode='before'):
    """ giant spider carrier: payload, range, fuel per option; spiders carried by size."""
    sizes={'mini 0.05 t':0.05,'small/rescue 2 t':2.0,'medium section 28 t':28.0}
    out={}
    for o in CARRIER_OPTS:
        out[o]=[_carrier(o,i,mode) for i in range(3)]
        for r in out[o]:
            if 'payload_t' in r: r['spiders_carried']={k:int(r['payload_t']//m) for k,m in sizes.items}
    mr=out[CARRIER_OPTS[0]]; cb=out[CARRIER_OPTS[3]]
    return {**W(mr[0]['payload_t'],mr[1]['payload_t'],cb[2]['payload_t'],'t payload (multirotor worst / multirotor mid / rotor+jet combo best) - mode '+mode,
        f"PARTIAL PASS: honest VTOL heavy-lift ceiling is a few tens of tonnes per rotor (Mi-26 ~20 t; Mi-12 record ~44 t); a 4-rotor straddle carrier lifts ~{mr[1]['payload_t']} t mid (~{mr[1]['spiders_carried']['small/rescue 2 t']} small rescue spiders or {mr[1]['spiders_carried']['medium section 28 t']} medium sections) ~{mr[1]['range_km']} km at ~{mr[1]['fuel_t_h']} t/h. Lift jets hover ~10x thirstier than rotors (minutes only) - useful only as a short hover boost. Airships carry more and farther but slowly and not in strong wind; ground-effect and water modes carry the most but only over water. Beamed power is far too small for lift. At site it lands and works as a straddle carrier (travel-lift class, 100s of t on the ground)",
        'momentum-theory hover power (FM 0.75), turboshaft SFC ~0.3 kg/kWh, empty fraction ~0.47-0.52; airship 1.02 kg/m3 He lift'),'by_option':out}

# ===== LIB-diode_line
def diode_line(Vf=(0.7,0.3,0.1), V=(1.0,1.0,1.0)):
    l=[round(v_/vv*100,1) for v_,vv in zip(Vf,V)]
    return W(l[0],l[1],l[2],'% of a 1 V signal lost per diode','PARTIAL: diode lining is good as ESD/back-flow guard, costly in the main path','Si / Schottky / ideal-diode')

# ===== LIB-efuel_his_plant_341
def efuel_his_plant_341(eff=(0.38,0.45,0.52), power=(0.05,0.03,0.02), capex_L=(1.2,0.9,0.6), co2_kg_L=2.7,
                        dac=(1000,500,250), biogenic=(80,50,30), print_cut=(0.06,0.09,0.12), fossil_L=(0.65,0.75,0.85)):
    """e-diesel $/L. PUBLIC route (DAC CO2) vs the combo: biogenic CO2 from the garbage-loop digesters () + spider-printed plant (#305/#301, pick #174) + island/site solar plant (#79 pick) + Syldrun flex. Fossil diesel pre-tax wholesale ~$0.65-0.85/L."""
    kwhL=[9.97/e for e in eff]
    pub=[k*p+c+co2_kg_L*d/1000 for k,p,c,d in zip(kwhL,power,capex_L,dac)]
    fx=flex_electrolysis_341; flex=(fx['worst'],fx['mid'],fx['best'])
    the=[k*p*(1-f)+c*(1-pc)+co2_kg_L*b/1000 for k,p,c,b,pc,f in zip(kwhL,power,capex_L,biogenic,print_cut,flex)]
    ratio=[h/f for h,f in zip(the,(fossil_L[0],fossil_L[1],fossil_L[2]))]
    return {**W(_r(the[0]),_r(the[1]),_r(the[2]),'$ per litre e-diesel, the combo (biogenic CO2 + spider-built plant + Syldrun flex)',
        'PARTIAL: the combo cuts e-diesel from ~$%.2f/L (public DAC route, mid) to ~$%.2f/L mid, but that is still ~%.1fx fossil diesel (~$0.75/L pre-tax). Worth it for long range / aviation / islands where batteries do not fit, not as a general gasoline replacement.'%(pub[1],the[1],ratio[1]),
        'Biggest single lever is the CO2 source (DAC ~$250-1000/t vs biogenic ~$30-80/t). Spider printing only cuts building/civil capex (~6-12%); electrolyzers/reactors are bought. Syldrun flex cut uses flex_electrolysis_341.'),
        'public_DAC_route_usd_L_wmb':[_r(x) for x in pub],'his_vs_fossil_ratio_wmb':[_r(x) for x in ratio],'kWh_e_per_L_wmb':[_r(x,1) for x in kwhL]}

# ===== LIB-electric_range_74
def electric_range_74(LD=(12,15,18), frac=(0.30,0.35,0.40)):
    # Breguet-type first order, energy carriers from  fuel_sweep (pack kWh/kg, tank mass fractions, converter eff)
    car={'Li-ion NMC pack':[(0.16,0.85),(0.19,0.88),(0.23,0.90)],'Solid-state (emerging)':[(0.20,0.85),(0.26,0.88),(0.30,0.90)],
         'H2 700 bar + fuel cell':[(33.3*0.045,0.45*0.9),(33.3*0.055,0.50*0.9),(33.3*0.065,0.55*0.9)],
         'Kerosene/diesel (burns, flame)':[(11.9*0.85,0.28),(11.9*0.88,0.33),(11.9*0.90,0.38)],'HVO (drop-in, burns)':[(12.2*0.85,0.28),(12.2*0.88,0.33),(12.2*0.90,0.38)]}
    R={}
    for k,v in car.items:
        rr=[]
        for i,(e,eta) in enumerate(v):
            if 'burns' in k: rr.append(e*3.6e6*eta*LD[i]/g*math.log(1/(1-frac[i]*0.6))/1000)
            else: rr.append(e*3.6e6*eta*LD[i]*frac[i]/g/1000)
        R[k]=[round(x) for x in rr]
    b=R['Li-ion NMC pack']
    return {**W(b[0],b[1],b[2],'km range, light electric aircraft (battery 30-40% of mass)',
        'PARTIAL: flameless battery planes ~180-550 km (first order, before reserves) vs ~2,500-7,400 km first order burning fuel (~14x less at mid); H2 fuel cell ~800-2,800 km sits between; drones/short hops/trainers PASS, long range FAILS on battery',
        'energy densities from  fuel study; H2 tank fraction 4.5-6.5%; fuel fraction 0.6x of the battery share used for burners; needs_sim for real airframes'),'range_km':R}

# ===== LIB-fiber_floor
def fiber_floor:
    return W(0.2,0.14,0.08,'dB/km (standard / ultra-low-loss / hollow-core record class)','PARTIAL: glass is near its Rayleigh floor; new-fiber gains are in hollow-core, not in shapes inside the glass','public records')

# ===== LIB-gpgp_fleet_92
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

# ===== LIB-hm_store_per_sat_301
def hm_store_per_sat_301(batt_kg=(1000,1000,1000), Wh_kg=(120,180,250), area_m2=(100,100,100), r_AU=(1.0,0.7,0.5), pv_eff=(0.25,0.30,0.32), rt_eff=(0.85,0.90,0.95)):
    """The '': battery fill time per sat, and what storage costs in mass for city-scale energy."""
    out=[]
    for i in range(3):
        E=batt_kg[i]*Wh_kg[i]/1000; P=S0_HM/r_AU[i]**2*area_m2[i]*pv_eff[i]/1000; t=E/P
        out.append({'store_kWh':round(E),'collect_kW':round(P,1),'fill_h':round(t,2),'burst_kW_if_emptied_in_10min':round(E*6*rt_eff[i]),'round_trip_eff':rt_eff[i]})
    t_city=1e9/Wh_kg[1]/1000  # tonnes of battery per GWh at mid
    return {**W(out[0]['fill_h'],out[1]['fill_h'],out[2]['fill_h'],'hours to fill a 1 t battery on a 100 m2 collector',
        'PARTIAL: store-then-send works as a BUFFER (fill in ~1-4 h, then burst ~6x the collect power), but storage never adds energy: average delivered <= collected x round-trip x link. Holding a city-hour in space is heavy: 1 GWh = ~%d t of batteries at %d Wh/kg. Best use: minutes-scale buffer for hand-offs, pointing gaps and eclipse fill; continuous pass-through beats fill-then-dump for bulk power'%(round(t_city),Wh_kg[1]),
        'space Li-ion pack 120-250 Wh/kg; PV 25-32%; flux 1361/r^2 W/m2'),'per_sat':out,'t_battery_per_GWh_mid':round(t_city)}

# ===== LIB-imp_array_efuel_309
def imp_array_efuel_309(surplus=(0.03,0.08,0.15), kWh_per_L=(22,19,16), us_diesel_GL=226):
    """Drag arrays (#320/#86/#103) surplus -> #79 e-fuel plant -> #319 SOFC/turbine hybrid fuel; plus PICK131 desal flex."""
    tw=(1288,2577,3866); sur=[tw[i]*surplus[i] for i in range(3)]
    gl=[round(sur[i]*1e9/kWh_per_L[i]/1e9,1) for i in range(3)]; share=[round(100*x/us_diesel_GL,1) for x in gl]
    desal_share=[round(100*13.0/s,1) for s in sur]
    return {**W(gl[0],gl[1],gl[2],'GL/yr e-diesel from surplus array power',
        f"PARTIAL: surplus {['%d'%x for x in sur]} TWh/yr -> {gl} GL/yr e-diesel = {share}% of US diesel use; water v2.1 desal flex (13 TWh) absorbs only {desal_share}% of the surplus, so e-fuel is the bigger sink. Cost ~$0.7-2.0/L (power $0.01-0.05/kWh x 16-22 kWh/L + plant) vs ~$0.9/L wholesale diesel: competitive only at best",
        'PtL diesel 45-62% el->fuel; US distillate ~226 GL/yr (EIA order)'),'surplus_TWh':[round(x) for x in sur]}

# ===== LIB-latch_pulse_tower_
def latch_pulse_tower_t3247u(change=(0.5,0.2,0.05), t_on_ns=1.0, bit_ns=0.1, burst_bits=(1,16,64)):
    """Form (c) pulse/gate laser coordinated with the top storage latch in the optical tower (IDEA-PRISM-OPTICAL-STACK; INV010).
    Laser fires only when the held value changes. Turn-on 1 ns at full power (Ge laser, Demir/EcoLaser, Northwestern 2014); 10 Gb/s slot 0.1 ns ASSUMED.
    Laser energy vs always-on = change x (1 + t_on/(burst x bit)); bursts group held changes (the storage latch makes grouping possible)."""
    rows=[]
    for c in change:
        r={'change':c}
        for b in burst_bits: r['burst%d'%b]=round(100*(1-c*(1+t_on_ns/(b*bit_ns))),1)
        rows.append(r)
    best=[max(v for k,v in r.items if k.startswith('burst')) for r in rows]
    return {**W(best[0],best[1],best[2],'% laser energy saved vs always-on (best burst size)',
            'Unbatched single-change firing LOSES at 10 Gb/s unless change < ~9 %% (turn-on dominates); with the storage latch holding values for bursts of 64 the saving is %s %%. Keep always-on as a mode for busy lanes.'%best,'turn-on public; rates ASSUMED'),'rows':rows}

# ===== LIB-magnetic_90
def magnetic_90(B_earth=5e-5, sigma_air=1e-14, sigma_sea=5.0, vol=math.pi*(300e3)**2*15e3, v=70.0, dpdr=9000/5e4):
    Eearth=B_earth**2/(2*MU0)*vol
    f=lambda B,s: s*v*B*B
    fa={B:f(B,sigma_air) for B in (B_earth,1.0,10.0)}
    mhd=sigma_sea*1.0*(5.0**2)
    return {**W(float('%.2g'%(fa[B_earth]/dpdr)),float('%.2g'%(fa[1.0]/dpdr)),float('%.2g'%(fa[10.0]/dpdr)),'magnetic force on storm air / pressure-gradient force (Earth field / 1 T / 10 T)',
        'FAIL on the storm: neutral air barely conducts (~1e-14 S/m), so even a 10 T field pushes it with ~4e-10 of the pressure-gradient force (Earth field ~1e-20); Earth\'s whole field in the storm volume stores only ~%.0e J (vs 6e14 J every second); magnetic energy is not a storm input. Where magnets DO work: seawater conducts (5 S/m) -> MHD pumps (#23 MHD, Yamato-1 class, ~1-15%% efficient) as a no-moving-part upwelling pump on the pile belt (physical test; likely below wave pumps); SMES (#25) and timed magnets (#244/#245) as gate/array energy stores'%Eearth,
        'force density sigma v B^2; pressure gradient ~9,000 Pa over 50 km'),'earth_field_energy_in_storm_J':float('%.2g'%Eearth),'mhd_seawater_N_m3_at_5T_1ms':mhd,'air_force_N_m3':{str(k):float('%.2g'%x) for k,x in fa.items}}

# ===== LIB-nems_switch
def nems_switch: return W('1 us','100 ns','10 ns','switch time (MEMS/NEMS relay) vs CMOS ~10 ps','PARTIAL: zero leakage when off, but 1,000-100,000x slower; use for power gating, not logic','#226')

# ===== LIB-noil_powertrain_compare_344
def noil_powertrain_compare_344(t=NOOIL_344):
    """ HNOOILPT1: the no-oil options vs diesel/jet: energy per kg and per litre (usable at shaft), life, and power per cubic / square inch of the converter.
    'Power per square inch' given two ways: W per cubic inch of motor/engine/stack (all) and W per square inch of cell area (fuel cells only)."""
    d=t['diesel engine (fossil, baseline)']['e']; rows={}
    for k,v in t.items:
        rows[k]={'usable_kWh_per_kg_wmb':v['e'],'x_of_diesel_per_kg_wmb':[_r(a/b,3) for a,b in zip(v['e'],d)],'usable_kWh_per_L_wmb':v['vol'],
                 'W_per_in3_converter_wmb':v['p_in3'],'W_per_in2_cell_area_wmb':v['p_in2'],'life':v['life']}
    na=rows['sodium-ion pack + electric motor (PICK186)']['x_of_diesel_per_kg_wmb']
    return {**W(na[0],na[1],na[2],'sodium-ion usable energy per kg as a share of diesel (usable at shaft)',
        'MIXED: (1) POWER: electric motors give ~3-10x more power per cubic inch than a diesel engine (~15-50 vs ~3-8 W/in3), so the electric drives are as strong or stronger and have instant torque; turbines are still the densest (~80-250 W/in3). (2) RANGE per fill: batteries hold ~1/30-1/40 of diesel per kg (sodium-ion ~0.12 vs ~4.3 usable kWh/kg); Li-S ~1/12. (3) E-FUEL from the plant is a drop-in: same range and power as diesel/jet in the same engine, zero oil; in the SOFC-GT it goes ~1.6x further per kg but the stack is bulky (~2-7 W/in3, ~2-6.5 W per in2 of cell). (4) LIFE: motors 20k-50k h and sodium-ion 3k-10k cycles outlast diesel engines (10k-30k h) and turbines (3k-6k h) between overhauls. Iron-air is stationary only.',
        'all values PUBLIC approximate ranges (EIA/DOE fuel LHVs; maker and review figures for Na-ion, Li-S, Fe-air, LOHC, hydrides, Al-air, SOFC); 1 kW/L = 16.4 W/in3; 1 W/cm2 = 6.45 W/in2'),'rows':rows}

# ===== LIB-obstacle_78
def obstacle_78:
    rows={'wheels (r 0.5 m)':((0.25,0.35,0.5),(0.3,0.5,0.7)),'track pods (K3)':((0.5,0.7,0.9),(1.5,2.0,2.5)),
          'fold-out legs walking (#305 + pick #11)':((1.0,1.5,2.0),(1.5,2.5,3.5)),'two joined sections bridging (#148/#305, counterweight pick #12/#26)':((1.0,1.5,2.0),(4.0,6.0,8.0)),
          'trunk/snake arm clears debris (pick #13)':((0,0,0),(0,0,0))}
    out={k:{'step_m':s,'gap_m':gp} for k,(s,gp) in rows.items}
    return {**W(1.0,1.5,2.0,'m step height with legs (wheels 0.25-0.5 m, tracks 0.5-0.9 m)','PASS: legs beat wheels for steps; joined sections bridge 4-8 m gaps first order (structure needs_sim/physical test)','public walking-excavator / tracked-vehicle orders'),'by_mode':out}

# ===== LIB-optical_store_density
def optical_store_density(lam_nm=(1550,850,405),layers=(1,10,100)):
    d=[l_*1.0/((lm*1e-3)**2) for lm,l_ in zip(lam_nm,layers)]
    return W(round(d[0],2),round(d[1],1),round(d[2]),'bits per um^2 footprint (1 bit per lambda^2 per layer)','FAIL vs DRAM (~500 bits/um^2) unless ~100 layers at short wavelength; needs_sim for volumetric','#126')

# ===== LIB-overhead_marks
def overhead_marks(mark_bits=(64,16,4), payload_bits=512):
    o=[round(m/(m+payload_bits)*100,2) for m in mark_bits]
    return W(o[0],o[1],o[2],'% of link spent on capsule marks/dots/fade layers','PASS mid/best (<3%); worst 11% unless marks ride once per packet','framing overhead')

# ===== LIB-prism_route_74
def prism_route_74(surfaces=(12,8,4), r_uncoated=0.04, r_coated=(0.01,0.005,0.002), mirrors=(4,4,2), Rm=(0.90,0.95,0.98)):
    Tu=[(1-r_uncoated)**s*(rm**m) for s,m,rm in zip(surfaces,mirrors,Rm)]
    Tc=[(1-rc)**s*(rm**m) for s,rc,m,rm in zip(surfaces,r_coated,mirrors,Rm)]
    return W(round(Tc[0],3),round(Tc[1],3),round(Tc[2],3),'light passed around the blind spot (coated prisms/lenses + mirrors)',
        'PARTIAL: prism/periscope routing (the #7/#81/#82/#97 coatings) passes 60-95% of light but only over a narrow paraxial field (public ray-optics cloak order: a few degrees); PASS for A-pillar / blind-spot / wildlife-blind views',
        f'uncoated {[round(x,3) for x in Tu]}; the per-surface coatings (#81) are the lever')

# ===== LIB-rise_vs_warning
def rise_vs_warning(rise_min=(30,10,5), decide_min=(5,2,0.5), trials=20000, seed=5):
    rnd=np.random.default_rng(seed); out=[]
    near=rnd.lognormal(math.log(20),0.5,trials)   # near-field arrival minutes (Tohoku-class 15-40)
    for r,d in zip(rise_min,decide_min): out.append(round(float((near>=r+d).mean),3))
    far=1.0
    return W(out[0],out[1],out[2],'share of NEAR-field tsunamis where the barrier is up in time (far-field: 1.0, hours of warning)',
             'FAIL worst (MOSE-class 30 min rise misses most near-field waves); PASS best with fast buoyant/air flaps (~5 min) and automatic rise on a verified warning','rise is reversible -> automatic, not ask-first; decide time = detection + verify')

# ===== LIB-space_retrieve_
def space_retrieve_t3127u(unit_dry_kg=(50,50,50), prop_frac=(0.3,0.4,0.5), isp_s=(300,1500,3000), dv_match=(1000,300,50), dv_return=(250,150,100), max_units=20):
    """Capture-and-bring-back by the space creature units (gecko+tardigrade hold/endure hybrid, octopus-arm grab, ant-style swarm lock-up).
    Unit matches the object's orbit (dv_match: worst = different plane/crossing, best = co-orbital), grabs it non-explosively,
    then tows target+unit down for controlled reentry or to a depot (dv_return). Units needed = smallest swarm whose propellant covers it."""
    res={}
    for obj,m in SHIELD_OBJECTS.items:
        row=[]
        for c in range(3):
            dry=unit_dry_kg[c]; wet=dry/(1-prop_frac[c]); prop=wet-dry; ve=isp_s[c]*_G0
            need=None
            for n in range(1,max_units+1):
                m0=n*wet+m
                # leg 1: each unit reaches the object alone; leg 2: swarm tows target
                p1=n*wet*(1-math.exp(-dv_match[c]/ve))
                m1=m0-p1
                p2=m1*(1-math.exp(-dv_return[c]/ve))
                if p1+p2<=n*prop: need=n; break
            row.append(need)
        res[obj]=row
    ok=[sum(1 for v in res.values if v[c] is not None) for c in range(3)]
    return {**W(ok[0],ok[1],ok[2],'of %d object classes retrievable by <= %d units'%(len(SHIELD_OBJECTS),max_units),
        'MIXED (honest): retrieval works for small/medium objects when co-orbital or near it; at worst (plane change ~1 km/s, chemical Isp) only light debris is retrievable. Objects on crossing paths at km/s closing speed with short warning CANNOT be caught and brought back: then reroute or shutdown instead. Units needed per class (worst/mid/best): %s'%res,
        'Tsiolkovsky; 50 kg dry units, prop fraction and Isp assumed; docking/grab success not modeled'),'units_needed':res}

# ===== LIB-space_watering_92
def space_watering_92(region_need_km3_yr=(1.0,0.5,0.1), payload_t=(100,120,150), usd_kg=(200,100,10)):
    # Compare: (A) lift water from Earth to LEO then drop; (B) lunar/asteroid ice delivered down; (C) desalination on Earth.
    # 1 km3 water = 1e9 t. LEO ~33 MJ/kg ideal (9.3 kWh/kg); real launch far more. Desal ~3-4 kWh/m3 = 3-4 kWh/t.
    need_t=[k*1e9 for k in region_need_km3_yr]
    launches=[need_t[i]/payload_t[i] for i in range(3)]
    e_leo_kWh_t=9300.0  # ideal orbital energy; real ~5-10x
    desal_kWh_t=3.5
    cost_launch=[need_t[i]*1000*usd_kg[i] for i in range(3)]
    return {**W(round(launches[0]),round(launches[1]),round(launches[2]),'Starship launches/yr to water the region from Earth-lifted water',
        'FAIL by a wide margin: even a small 0.1 km3/yr need = 1e8 t = ~6.7e5-1e6 launches/yr; lifting water to space costs ~9,300 kWh/t IDEAL (orbital energy) vs ~3.5 kWh/t to DESALINATE on Earth (~2,600x less) — moving water up to drop it down is the most wasteful option physically; a drought region needs ~0.1-1+ km3/yr (1e8-1e9 t), which no launch system approaches',
        'water 1 km3 = 1e9 t; LEO ideal 9.3 kWh/kg; desal 3-4 kWh/m3; drought irrigation ~0.1-1+ km3/yr'),
        'need_t':need_t,'launches_per_yr':[round(x) for x in launches],'leo_vs_desal_energy_ratio':round(e_leo_kWh_t/desal_kWh_t),
        'lunar_ice_note':'lunar/asteroid ice delivered DOWN: delta-v to land mass on Earth from the Moon is ~crazy per tonne and re-entry would boil/scatter it; only makes sense to use ice IN space, not to rain it on Earth',
        'atmospheric_note':'the hurricane sensing + moisture work (row #320, sensing net) can TARGET and time rain/cloud-seeding where moisture already exists — far cheaper than importing water; cloud seeding adds ~0-15% locally where clouds exist (contested, physical test)',
        'verdict_best':'Earth desalination + solar e-fuel (the #79 island plant) + targeted atmospheric/irrigation is ~1,000-2,600x better than any space-water scheme; space-to-ground watering is NOT worth it'}

# ===== LIB-spin_ring_78
def spin_ring_78(rpm=(4,3,2), g_frac=(0.38,0.38,1.0)):
    out=[]
    for n,gf in zip(rpm,g_frac):
        w=n*2*math.pi/60; R=gf*g/(w*w); out.append((round(R,1),round(R*1.0,1),round(13.4,1)))
    R=[round(gf*g/((n*2*math.pi/60)**2),1) for n,gf in zip(rpm,g_frac)]
    return {**W(R[0],R[1],R[2],'m ring radius for spin gravity (0.38 g at 4/3 rpm; 1 g at 2 rpm)',
        'PARTIAL: Mars-g hex ring of 6 modules ~21-39 m radius is buildable from modules; 1 g needs ~224 m (FAIL near term); a hex ring floor sits 13.4% lower at mid-side (gravity varies ~13% along each straight module)',
        'g = w^2 R; hexagon apothem = 0.866 R'),'hex_side_gravity_drop_pct':13.4}

# ===== LIB-transparent_airframe_74
def transparent_airframe_74:
    al=MATS_74['Al 7075-T6']; base_s=al[0]/al[2]; base_p=al[2]/al[1]**(1/3)
    tab={}
    for k,(s,E,r,K,T,n) in MATS_74.items:
        tab[k]={'spec_strength_vs_Al':round((s/r)/base_s,2),'plate_mass_vs_Al(stiffness)':round((r/E**(1/3))/base_p,2),'K_IC':K,'transmit':T,'note':n}
    clear=[k for k,v in tab.items if v['transmit']>0]
    best_plate=min(clear,key=lambda k:tab[k]['plate_mass_vs_Al(stiffness)'])
    mass=sorted(tab[k]['plate_mass_vs_Al(stiffness)'] for k in clear)
    return {**W(mass[-1],tab['Polycarbonate']['plate_mass_vs_Al(stiffness)'],mass[0],'stiffness-matched panel mass vs aluminium (clear materials: heaviest / polycarbonate / lightest)',
        'PARTIAL: see-through PANELS, canopies, floors and small drones PASS; a whole see-through primary airframe FAILS today: clear monolithic materials have ~0.03-0.12x Al toughness (K_IC); the clear glass-fibre composite reaches ~1.0x Al specific strength but ~0.6x toughness, ~75% light and haze; CFRP is still lighter (0.56x)',
        'plate index rho/E^(1/3); lightest stiff clear plate = '+best_plate+'; toughness K_IC sets damage tolerance; certification (bird strike, fatigue, UV) needs_sim/test'),'table':tab}

# ===== LIB-two_store_pack_341
def two_store_pack_341(day_h=12, lull_h=72, lulls_per_yr=(6,4,2), crf=0.102, heat_capture=(0.0,0.2,0.4), heat_value=(0.07,0.09,0.11)):
    """the-combo-on-PUBLIC: Na-ion (daily) + iron-air (multi-day) routed by Syldrun (HSYLCTL1) with the heat store (#8) / recapture (#106, #119).
    Compared with (a) LFP sized for everything and (b) LFP + diesel genset for the lulls. $/kW-year of firm power."""
    s=storage_compare_341['by_store']
    res={}
    for i,tag in enumerate(('worst','mid','best')):
        lfp=s['LFP_daily']['capex_usd_kWh_wmb'][i]; na=s['NaIon_daily']['capex_usd_kWh_wmb'][i]; fe=s['IronAir_multiday']['capex_usd_kWh_wmb'][i]
        a=(day_h+lull_h)*lfp*crf
        dies_work=oil_baseline_341['mid' if i==1 else ('worst' if i==2 else 'best')]
        b=day_h*lfp*crf+600*crf+lulls_per_yr[i]*lull_h*dies_work
        rte=(0.33,0.38,0.45)[i]; heat_credit=lulls_per_yr[i]*lull_h*(1/rte-1)*heat_capture[i]*heat_value[i]/0.85
        c=day_h*na*crf+lull_h*fe*crf-heat_credit
        res[tag]={'a_LFP_only':_r(a,0),'b_LFP_plus_diesel':_r(b,0),'c_two_store_his':_r(c,0),'c_over_b':_r(c/b),'heat_credit_usd':_r(heat_credit,1),'oil_used_b_kWh_work':lulls_per_yr[i]*lull_h}
    return {**W(res['worst']['c_over_b'],res['mid']['c_over_b'],res['best']['c_over_b'],'two-store cost / (LFP + diesel backup) cost, per kW-year of firm power',
        'PARTIAL PASS: the two-store pack is ~4x cheaper than LFP-only for 3-day firming and uses zero oil, but it still costs somewhat more than keeping a diesel genset for rare lulls (mid ~1.2x). The heat credit from routing iron-air losses into the heat store is real but small (low-grade heat; physical test needed).',
        'Na-ion+iron-air pairing is PUBLIC (vendors pitch it). the share: Syldrun routing per hour, the stores/cross-feed (#26/#86) and heat-store recapture (#8/#106/#119). Over-unity forbidden: heat credit <= actual loss heat.'),'by_case':res}

# ===== LIB-wide_core_bw
def wide_core_bw: return W('step-index MM ~20 MHz km','graded MM ~500-4,700 MHz km','single-mode >100 GHz km','bandwidth-distance','PARTIAL: a wider core takes in more but carries less bandwidth-distance','#200')

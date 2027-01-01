
# ---------------- -: replace oil on two tracks with plentiful domestic inputs ----------------
# Track A = fuel + storage/batteries; Track B = making things (plastics, chemicals, asphalt, lubricants) without oil.
# All baselines are PUBLIC (EIA MER 2025/2026, EPA 2018 MSW, WoodMac Nov 2026, Form Energy, DOE). First-order only; no over-unity.
# worst/mid/best are always from the REPLACEMENT's point of view unless a sim says otherwise.
US_PROD_SUPPLIED_MBD=20.736      # EIA MER 2025, petroleum products supplied
US_BBL_YR=US_PROD_SUPPLIED_MBD*1e6*365
US_PET_EJ=35.9*1.055             # 35.9 quad petroleum 2025 -> EJ
CRUDE_NET_IMPORT_MBD=2.207; NET_EXPORT_ALL_MBD=2.848; CANADA_NET_IMPORT_MBD=3.613
KWH_PER_BBL=5.8e6*2.931e-4       # ~1,700 kWh thermal per barrel of crude
DIESEL_KWH_GAL=37.65             # LHV
def _r(x,n=3): return round(float(x),n)

def oil_baseline_341(crude=(55,70,90), diesel_gal=(3.2,3.7,4.5), genset_eff=(0.40,0.38,0.35)):
    """PUBLIC bar any replacement must beat. Order here: cheap oil (hardest bar) / mid / expensive oil."""
    th=[c/KWH_PER_BBL for c in crude]
    work=[d/(DIESEL_KWH_GAL*e) for d,e in zip(diesel_gal,genset_eff)]
    dep={'products_supplied_Mbd':US_PROD_SUPPLIED_MBD,'crude_net_import_Mbd':CRUDE_NET_IMPORT_MBD,
         'crude_net_import_share':_r(CRUDE_NET_IMPORT_MBD/US_PROD_SUPPLIED_MBD),'all_petroleum_net_EXPORT_Mbd':NET_EXPORT_ALL_MBD,
         'canada_net_import_Mbd':CANADA_NET_IMPORT_MBD}
    return {**W(_r(work[0]),_r(work[1]),_r(work[2]),'$ per kWh of useful work from a diesel genset (fuel only); order = cheap / mid / expensive oil',
        'BASELINE (PUBLIC). The US is a net exporter of petroleum overall (2.85 Mb/d, 2025) but still a net crude importer (~2.2 Mb/d, ~11% of use, mostly Canada), and oil is priced on a world market, so price shocks hit anyway. Battery dependence is a different problem: lithium and graphite refining are mostly overseas.',
        'EIA MER/PSM 2025; crude $/kWh thermal '+str([_r(x,4) for x in th])), 'thermal_usd_per_kWh_wmb':[_r(x,4) for x in th],'dependence':dep}

def storage_compare_341(price_charge=(0.05,0.03,0.02)):
    """PUBLIC storage baselines: $/kWh delivered (capex over life + charging energy / round-trip)."""
    T={'LFP_daily':dict(capex=(260,200,150),life=(4000,6000,8000),rte=(0.85,0.88,0.90),domestic='low (lithium + graphite refining mostly overseas)'),
       'NaIon_daily':dict(capex=(300,229,153),life=(3000,5000,8000),rte=(0.85,0.88,0.90),domestic='high (soda ash: US is the largest producer; iron/manganese; hard carbon; aluminium foil)'),
       'IronAir_multiday':dict(capex=(40,25,20),life=(400,800,1200),rte=(0.33,0.38,0.45),domestic='high (iron, water, air; US factory in West Virginia)')}
    out={}
    for k,v in T.items:
        out[k]={'usd_per_kWh_delivered_wmb':[_r(c/l+p/r) for c,l,r,p in zip(v['capex'],v['life'],v['rte'],price_charge)],'capex_usd_kWh_wmb':v['capex'],'domestic_inputs':v['domestic']}
    na=out['NaIon_daily']['usd_per_kWh_delivered_wmb']
    return {**W(na[0],na[1],na[2],'$ per kWh delivered, sodium-ion daily cycling',
        'PASS (PUBLIC): sodium-ion and iron-air both run on plentiful domestic inputs. Sodium-ion is NOT cheaper than LFP up front today (WoodMac Nov 2026: ~$229 vs ~$200/kWh system; China tender ~$153 vs ~$79) but is quoted ~21% lower 20-year cost of ownership and works better in the cold. Iron-air is ~$20-25/kWh capacity but only ~33-45% round trip, so it is for multi-day backup, not daily.',
        'All three beat diesel-genset fuel alone (~$0.26/kWh work mid) per kWh delivered once charged from cheap solar/wind.'),'by_store':out}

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

def flex_electrolysis_341(capex_kw=(2000,1200,700), kwh_kg=(52,50,48), curve=((0.015,0.10),(0.005,0.09),(0.003,0.07))):
    """the-combo-on-PUBLIC: Syldrun (HSYLCTL1) picks the cost-optimal run fraction for an electrolyzer on a solar-heavy grid.
    Marginal price of the x-th cheapest hour m(x)=a+b*x^2; average price at run fraction CF = a + b*CF^2/3. Utilization only; no invented capacity."""
    out=[]
    for cap,k,(a,b) in zip(capex_kw,kwh_kg,curve):
        def lcoh(cf): return cap*0.13/(8760*cf)*k + (a+b*cf*cf/3)*k
        grid=[x/100 for x in range(10,100)]
        best=min(grid,key=lcoh); out.append((lcoh(0.95),lcoh(best),best))
    gain=[(n-o)/n for n,o,_ in out]
    return {**W(_r(gain[0]),_r(gain[1]),_r(gain[2]),'share cut in hydrogen cost vs running flat-out (CF 0.95)',
        'PASS (small-to-moderate): choosing the run fraction cuts H2 cost a few % when electrolyzers are expensive and up to ~15-25% when they are cheap. Flexible electrolysis is PUBLIC practice; the share is the Syldrun routing tied to the stores and plants.',
        'H2 $/kg flat vs optimal and best CF: '+str([(_r(n,2),_r(o,2),c) for n,o,c in out])),'h2_usd_kg_flat_opt_cf':[(_r(n,2),_r(o,2),c) for n,o,c in out]}

def garbage_feedstock_ceiling_341(plastic_mt=32.4, capture=(0.10,0.30,0.60), oil_yield=(0.45,0.60,0.75), resin_yield=(0.55,0.70,0.80),
                                  resin_demand_mt=50.0, extra_biomass_mt=(300,500,700), btl_eff=(0.35,0.42,0.50)):
    """Domestic plentiful-feedstock ceilings (PUBLIC numbers): US MSW plastics (EPA 2018, 32.4 Mt metric; OECD counts ~73 Mt) and extra crop/forest residues (DOE Billion-Ton order).
    Compares burning plastic as fuel vs keeping it as plastic."""
    fuel_bbl=[plastic_mt*c*y*7.33e6 for c,y in zip(capture,oil_yield)]
    fuel_share=[b/US_BBL_YR for b in fuel_bbl]
    resin=[plastic_mt*c*y for c,y in zip(capture,resin_yield)]
    resin_share=[r/resin_demand_mt for r in resin]
    gj_fuel=[y*42 for y in oil_yield]; gj_resin=[y*(78-5) for y in resin_yield]
    bio=[m*18*e/1000 for m,e in zip(extra_biomass_mt,btl_eff)]
    bio_share=[x/US_PET_EJ for x in bio]
    return {**W(_r(resin_share[0]),_r(resin_share[1]),_r(resin_share[2]),'share of US plastic resin demand met by captured garbage plastic kept AS plastic',
        'KEY FINDING: garbage plastic burned as fuel replaces only ~0.1-1.4% of US oil use, but kept as plastic it can meet ~4-31% of resin demand and saves ~2x more oil-equivalent per tonne. Fuel only for the unsortable residue. Crop/forest RESIDUES (not food crops, the biodiesel trap) could replace ~5-17% of petroleum energy as fuel.',
        'oil-eq GJ saved per tonne collected: as fuel '+str([_r(x,1) for x in gj_fuel])+' vs as plastic '+str([_r(x,1) for x in gj_resin])),
        'plastic_to_fuel_share_of_US_oil_wmb':[_r(x,4) for x in fuel_share],'resin_Mt_wmb':[_r(x,1) for x in resin],'residue_biofuel_share_of_US_petroleum_energy_wmb':[_r(x,3) for x in bio_share]}

def spider_garbage_loop_341(handle_h_per_t=(1.0,0.5,0.25), op_usd_h=(120,70,40), dedicated_usd_t=(100,150,200),
                            sortable=(0.45,0.55,0.65), uplift_usd_t=(150,350,550), spare_h=(400,800,1400), t_per_h=(0.5,1.5,3.0)):
    """the (): '.'
    Spiders already moving for other jobs pick up, sort at pickup and deliver waste on backhaul/idle time. Marginal cost vs a dedicated collection route."""
    marg=[h*o for h,o in zip(handle_h_per_t,op_usd_h)]
    val=[s*u for s,u in zip(sortable,uplift_usd_t)]
    net_spider=[v-m for v,m in zip(val,marg)]; net_dedicated=[v-d for v,d in zip(val,dedicated_usd_t)]
    mt_per_1000=[1000*s*t/1e6 for s,t in zip(spare_h,t_per_h)]
    return {**W(_r(net_spider[0],0),_r(net_spider[1],0),_r(net_spider[2],0),'net $ per tonne of mixed plastic waste (sorted value minus marginal spider handling)',
        'PASS at mid/best, FAIL at worst: because the spiders are already moving, the extra cost is handling time only (~$10-120/t) instead of a dedicated route (~$100-200/t). Sorting at pickup turns near-worthless mixed waste into sellable streams, so the loop pays for itself at mid. Worst case (slow handling, high op cost) loses money like a normal route.',
        'Per 1,000-spider fleet using spare hours: '+str([_r(x,2) for x in mt_per_1000])+' Mt/yr (needs field test). Dedicated-route net for comparison: '+str([_r(x,0) for x in net_dedicated])),
        'marginal_usd_t_wmb':[_r(x,0) for x in marg],'Mt_per_yr_per_1000_spiders_wmb':[_r(x,2) for x in mt_per_1000]}

def spider_onsite_process_341(pellet_usd_kg=(0.70,0.90,1.10), virgin_usd_kg=(1.10,1.20,1.30), mech_kwh_kg=(1.0,0.7,0.5), power=(0.10,0.06,0.03),
                               pyro_mj_kg=(1.4,1.2,1.0), lowgrade_share=(0.10,0.20,0.30), hot_share=(0.30,0.50,0.70), loose_kg_m3=(60,45,30), pellet_kg_m3=(500,550,600)):
    """the ( on-site processing) + the waste-heat loop (#106/#119) + carrier #324 + spider-print feedstock (#305).
    Mobile wash-shred-pellet section and small pyrolysis section ride on spider sections; output pellets feed spider printers."""
    margin=[p-k*pw for p,k,pw in zip(pellet_usd_kg,mech_kwh_kg,power)]
    vs_virgin=[p/v for p,v in zip(pellet_usd_kg,virgin_usd_kg)]
    heat_low=[q*s for q,s in zip(pyro_mj_kg,lowgrade_share)]; heat_hot=[q*s for q,s in zip(pyro_mj_kg,hot_share)]
    dens=[p/l for p,l in zip(pellet_kg_m3,loose_kg_m3)]
    return {**W(_r(dens[0],1),_r(dens[1],1),_r(dens[2],1),'x fewer carrier/truck volume-trips after on-site pelletizing (loose plastic -> pellets)',
        'PASS: processing on site shrinks loose plastic ~%.0f-%.0fx by volume,'%(dens[0],dens[2])+' so the carrier (#324) and spiders move pellets, not air. Pellets sell at ~60-85% of virgin resin. The waste heat covers only drying/preheat (~10-30% of pyrolysis heat) from low-grade (<150 C) sources; hot exhaust (e.g. an SOFC section) can cover ~30-70% where present. Physical test needed.',
        'pellet margin after power $/kg '+str([_r(x,2) for x in margin])+'; pyrolysis heat from the loop MJ/kg low-grade '+str([_r(x,2) for x in heat_low])+' / hot '+str([_r(x,2) for x in heat_hot])),
        'pellet_over_virgin_wmb':[_r(x,2) for x in vs_virgin]}

def co2_to_olefins_341(h2_usd_kg=(6.0,4.0,2.5), dac=(1000,500,250), biogenic=(80,50,30), meoh_capex_t=(150,120,90), mto_t=(250,200,150),
                       meoh_per_olefin=(2.9,2.8,2.7), fossil_meoh=(450,400,350), baseline_olefin=(0.60,0.70,0.80)):
    """Plastics from CO2 + H2 (e-methanol -> methanol-to-olefins), PUBLIC chemistry. the combo = biogenic CO2 from the garbage-loop digesters + the solar/site plant + Syldrun flex + spider-printed plant shell.
    Baseline olefin from US shale-gas ethane ~$0.6-0.8/kg."""
    def meoh(h,co2,cap): return 0.19*h*1000+1.375*co2+cap
    e_dac=[meoh(h,d,c) for h,d,c in zip(h2_usd_kg,dac,meoh_capex_t)]
    e_bio=[meoh(h,b,c) for h,b,c in zip(h2_usd_kg,biogenic,meoh_capex_t)]
    ol=lambda m,r,t:(m*r+t)/1000
    o_dac=[ol(m,r,t) for m,r,t in zip(e_dac,meoh_per_olefin,mto_t)]; o_bio=[ol(m,r,t) for m,r,t in zip(e_bio,meoh_per_olefin,mto_t)]
    ratio=[o/b for o,b in zip(o_bio,(baseline_olefin[0],baseline_olefin[1],baseline_olefin[2]))]
    bottle=[(o-b)*0.025 for o,b in zip(o_bio,baseline_olefin)]
    return {**W(_r(o_bio[0],2),_r(o_bio[1],2),_r(o_bio[2],2),'$ per kg olefin (plastic building block), the combo with biogenic CO2',
        'PARTIAL: plastic made from CO2 + green hydrogen costs ~%.1fx oil/gas-based olefin at mid even with the cheap biogenic CO2 (DAC route ~%.1fx). Hydrogen price is the main lever. For a 25 g bottle the extra cost is ~$%.2f, so it suits durable/high-value goods first.'%(ratio[1],o_dac[1]/baseline_olefin[1],bottle[1]),
        'US plastic feedstock is mostly domestic shale-gas ethane already, so this track is about long-run carbon and price stability more than imports.'),
        'olefin_DAC_route_usd_kg_wmb':[_r(x,2) for x in o_dac],'eMeOH_usd_t_biogenic_wmb':[_r(x,0) for x in e_bio],'ratio_vs_baseline_wmb':[_r(x,2) for x in ratio]}

def garbage_biogas_co2_341(food_mt=57, yard_mt=32, ch4_m3_t=((70,35),(100,50),(130,65)), capture=(0.3,0.5,0.7), ng_ej=35.0):
    """the garbage loop delivers food/yard waste to digesters (PUBLIC anaerobic digestion). Outputs methane AND concentrated biogenic CO2 for the e-methanol route."""
    out=[]
    for (f,y),c in zip(ch4_m3_t,capture):
        m3=(food_mt*f+yard_mt*y)*1e6*c; ej=m3*36e6/1e18; co2_mt=m3*1.3/1e9
        meoh=co2_mt/1.375; olef=meoh/2.8
        out.append((ej,co2_mt,olef))
    return {**W(_r(out[0][1],2),_r(out[1][1],2),_r(out[2][1],2),'Mt per year biogenic CO2 delivered by the garbage loop from US food+yard waste',
        'PASS as a CO2 source, small as an energy source: methane from all US food/yard waste is under 1%% of US natural gas use, but the by-product CO2 (~%.0f-%.0f Mt/yr) is concentrated and cheap, enough for roughly %.1f-%.1f Mt/yr of plastic building blocks via e-methanol.'%(out[0][1],out[2][1],out[0][2],out[2][2]),
        'methane EJ '+str([_r(o[0],3) for o in out])+' vs US gas ~'+str(ng_ej)+' EJ; olefin Mt '+str([_r(o[2],2) for o in out])+'. US ethanol plants (~45 Mt/yr biogenic CO2, PUBLIC) are a larger source.'),'olefin_Mt_wmb':[_r(o[2],2) for o in out]}

def asphalt_lube_alts_341(binder_mt=21.7, displaced=(0.15,0.30,0.45), lube_displaced=(0.20,0.40,0.60), lube_share_nonfuel=0.06):
    """Asphalt (0.9 quad, 13% of US non-combustion fossil use) and lubricants: PUBLIC RAP, lignin/bio-binders, re-refined used oil.
    the: spider in-place road recycling (#305 family/road-builders) and spider used-oil collection on backhaul ( loop)."""
    bbl=[binder_mt*d*1e6/0.16 for d in displaced]
    share_nonfuel=[0.13*d+lube_share_nonfuel*l for d,l in zip(displaced,lube_displaced)]
    return {**W(_r(share_nonfuel[0]),_r(share_nonfuel[1]),_r(share_nonfuel[2]),'share of US non-fuel fossil use displaced (asphalt + lubricants)',
        'PASS (modest): more recycled asphalt + lignin/bio binder laid by spiders, and used oil collected on backhaul for re-refining, displace ~3-9% of non-fuel fossil use. Methods are PUBLIC; the share is the spider in-place recycling and backhaul collection.',
        'virgin binder saved Mbbl/yr '+str([_r(x/1e6,1) for x in bbl])+'. Asphalt is already the most-recycled US material; gains are in binder share, not tonnage.')}

def al_scrap_fuel_vs_metal_341(al_mt=3.5, metal_usd_kg=(1.5,2.0,2.5), fuel_kwh_kg=8.6, heat_usd_kwh=(0.04,0.09,0.11), recycle_saves_kwh_kg=(40,45,50)):
    """The #77/#78 aluminium-water / Al-air fuel vs keeping garbage aluminium as metal (EPA 2018 ~3.9 Mst Al in MSW)."""
    fuel_val=[fuel_kwh_kg*h for h in heat_usd_kwh]
    ratio=[m/f for m,f in zip(metal_usd_kg,fuel_val)]
    return {**W(_r(ratio[0],1),_r(ratio[1],1),_r(ratio[2],1),'x more value keeping scrap aluminium as metal than burning it as fuel',
        'FAIL as general fuel: scrap aluminium is worth ~%.1f-%.1fx more as metal,'%(min(ratio),max(ratio))+' and recycling it saves ~40-50 kWh/kg vs new aluminium. Keep the Al-water/Al-air packs (#77/#78) for rafts, islands and off-spec scrap only.',
        'fuel value $/kg '+str([_r(x,2) for x in fuel_val]))}

def print_material_sub_341(bc_share=0.16, plastics_mt=50.0, sub=(0.2,0.4,0.6), recycled_content=(0.1,0.3,0.5)):
    """the spider-print factories (#305/#301, picks #170-#177) printing in geopolymer/concrete/steel/earth and garbage-loop pellets instead of virgin plastic parts."""
    virgin_cut=[s+(1-s)*r for s,r in zip(sub,recycled_content)]
    natl_if_all=[bc_share*v for v in virgin_cut]
    return {**W(_r(virgin_cut[0]),_r(virgin_cut[1]),_r(virgin_cut[2]),'share of virgin plastic avoided in the printed builds',
        'PASS in the builds (~28-80% less virgin plastic), but nationally it only matters with wide adoption: building/construction is ~16% of US plastic use, so the national ceiling is ~4-13%.',
        'national ceiling if all construction did this '+str([_r(x,3) for x in natl_if_all]))}

def ice_cold_store_341(cool_kwh_t=(60,45,30), cop_night_gain=(0.05,0.12,0.20), price_peak=(0.15,0.20,0.30), price_cheap=(0.06,0.04,0.02), condense_gain=(0.0,0.02,0.05)):
    """The ice / cold-core pieces (#2 Pykrete-X, #7 cold stage, #34 freezer tech) used in the processing sections: ice made on cheap/surplus hours
    cools pyrolysis condensers and section electronics. Ice (0 C) is too warm for cryogenic tyre grinding (needs ~-80 C) -> not used there."""
    save=[k*((pp/(1+0.0))-(pc/(1+g))) for k,g,pp,pc in zip(cool_kwh_t,cop_night_gain,price_peak,price_cheap)]
    return {**W(_r(save[0],1),_r(save[1],1),_r(save[2],1),'$ saved per tonne processed by making the cooling as ice on cheap hours (vs peak-hour chilling)',
        'PASS (small): an ice store shifts processing-section cooling to cheap/surplus hours and saves a few $/t; a colder condenser may also keep a little more light oil (assumed 0-5%%, physical test needed). FAIL for cryogenic tyre grinding: ice is far too warm.',
        'Ice storage for cooling is PUBLIC (HVAC practice); the share is the Pykrete/cold-core build and Syldrun timing. Condenser yield gain '+str(list(condense_gain))+' is an assumption flagged for test, not a result.')}

def oil_replace_mil_sealed_341:
    return {**W('named only','named only','named only','n/a','SEALED S-O (names only): military/energetic aspects of oil replacement and the  gunpowder question. No designs, no recipes.','-')}

def oil_replace_tracks_341:
    """Headline: best combos per track in C, M, P (C least, P best). Mid numbers come from the sims above; P items without a sim stay needs_sim (no invented numbers)."""
    sp=spider_garbage_loop_341; gf=garbage_feedstock_ceiling_341; ef=efuel_his_plant_341; ts=two_store_pack_341; co=co2_to_olefins_341; al=asphalt_lube_alts_341; fx=flex_electrolysis_341
    A={'C':'Na-ion daily + iron-air multi-day site pack (PUBLIC stores, the routing) + residue/garbage biofuels for what must burn; garbage plastic kept as plastic',
       'M':'C + Syldrun flex electrolysis + spider-printed island/site e-fuel plant using biogenic CO2 from the garbage loop + waste-heat recapture into the heat store',
       'P':'M + HelioMesh/space solar supply (counsel-gated; needs_sim, no number) + full stores/cross-feed; Sun ring far future only (no number)'}
    B={'C':'spider garbage loop: collect + sort at pickup + deliver on backhaul to existing recyclers; RAP/bio-binder roads; used-oil to re-refiners',
       'M':'C + on-site wash-shred-pellet and small pyrolysis sections (carrier #324), pellets feed spider printers; digester CO2 captured',
       'P':'M + e-methanol-to-olefins hub fed by garbage-loop CO2 and the solar plant, spider-printed; landfill-mining sections (permits)'}
    mids={'two_store_vs_LFP_plus_diesel_mid':ts['mid'],'efuel_his_usd_L_mid':ef['mid'],'efuel_vs_fossil_mid':ef['his_vs_fossil_ratio_wmb'][1],
          'flex_h2_cut_mid':fx['mid'],'garbage_loop_net_usd_t_mid':sp['mid'],'resin_share_mid':gf['mid'],'plastic_as_fuel_share_mid':gf['plastic_to_fuel_share_of_US_oil_wmb'][1],
          'residue_fuel_share_mid':gf['residue_biofuel_share_of_US_petroleum_energy_wmb'][1],'olefin_his_usd_kg_mid':co['mid'],'asphalt_lube_nonfuel_share_mid':al['mid']}
    return {**W('see by_tier','see by_tier','see by_tier','mixed','SUMMARY: oil can be pushed out of most uses with plentiful domestic inputs, but at mid the replacements cost about 1-3x oil except storage-for-power and recycled plastic, which are near parity or better. The strongest own piece is the spider garbage loop.','-'),
            'track_A_fuel_storage':A,'track_B_making_things':B,'mid_numbers':mids}

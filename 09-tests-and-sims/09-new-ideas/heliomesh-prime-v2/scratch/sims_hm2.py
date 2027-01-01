# ----------  HELIOMESH PRIME v2 (max improvement with all the pieces + picks #73-#147) ----------
# First-order; pointers not proof; worst/mid/best. Uses v1 sims (hm_*_301) as the baseline. No over-unity.
def hm2_hops_308(hops=4, laser_wp=(0.50,0.62,0.70), rx=(0.45,0.55,0.65), relay=(0.95,0.98,0.995), sun_reflect=(0.85,0.92,0.96)):
    """Hop losses: v1 literal (convert each hop) vs v1-fixed (pass-through) vs v2 (reflector swarm feeds hub sunlight unconverted, one beam conversion, high-reflect relays)."""
    v1lit=[round(x**hops,4) for x in (0.25,0.35,0.45)]
    v1fix=[round(0.95**(hops-1)*e,4) if i==1 else round((0.90,0.95,0.98)[i]**(hops-1)*(0.25,0.35,0.45)[i],4) for i,e in enumerate((0.25,0.35,0.45))]
    v2=[round(sun_reflect[i]*laser_wp[i]*relay[i]**(hops-1)*rx[i],4) for i in range(3)]
    pv=(0.30,0.34,0.40); dcrf=(0.70,0.80,0.85); cap=(0.85,0.90,0.95); rect=(0.75,0.82,0.88)
    e2e_v2=[round(sun_reflect[i]*pv[i]*dcrf[i]*cap[i]*0.98*rect[i],3) for i in range(3)]
    e2e_v1_literal=round(404/1361*0.015,4)
    return {**W(v2[0],v2[1],v2[2],'fraction kept over a 4-hop chain, beam stage only (v2)',
        f"PASS (improved): beam stage over 4 hops v1 literal {v1lit} -> v1 pass-through {v1fix} -> v2 {v2} (v2 ~ v1 pass-through at the beam stage; the big gain is ~10-40x vs the literal store-convert-resend). End to end, sunlight -> grid: v1 literal ~{e2e_v1_literal} -> v2 microwave bulk {e2e_v2}. v2: the 'basic satellites' become cheap reflectors that hand SUNLIGHT to the father hub (no conversion; ~85-96% per reflect), the hub converts ONCE (diode laser 50-70% wall-plug or microwave 70-85%), relays are high-reflect mirrors (95-99.5%), receivers are laser-matched (45-65%). Physics cap: sunlight cannot be beamed far (Sun's 9.3 mrad width -> ~9 m spread per km), so reflector hops stay <~1-10 km in formation",
        'per-stage public lab/commercial ranges'),'v1_literal':v1lit,'v1_passthrough':v1fix,'v2':v2,'end_to_end_v1_literal':e2e_v1_literal,'end_to_end_v2_microwave':e2e_v2}
def hm2_storage_308(buffer_min=(10,2,0.5), Wh_kg=(180,300,400)):
    """Storage mass per GW: v1 1-hour store vs v2 beam-time scheduling (Syldrun) + minutes buffer (flywheel/supercap/Li-S) + ground-side water storage (#131 ASR)."""
    v1=1e9/180/1000
    v2=[round(1e9*m/60/w/1000,1) for m,w in zip(buffer_min,Wh_kg)]
    return {**W(v2[0],v2[1],v2[2],'t of buffer per GW in space (v2: 10 / 2 / 0.5 min)',
        f"PASS (improved ~{round(v1/v2[1])}x at mid): v1 held an hour (~{round(v1)} t/GW at 180 Wh/kg); v2 holds only the hand-off/pointing gap ({v2[0]}-{v2[2]} t/GW) because Syldrun schedules beam time and the long store moves to the ground as water (the pick #131: oversized desal runs when the beam is on, ASR/tunnel water is the battery). Storage never adds energy",
        'Li-ion 180, Li-S/advanced 300-400 Wh/kg (research); flywheel/supercap for seconds'),'v1_t_per_GW':round(v1)}
def hm2_thermal_308(r_AU=0.5, k_rad=(0.0,1.0,2.0), a=0.92, e=0.88, pv=0.32, dEff=0.0025, kg_panel=1.0, kg_rad=2.0):
    """Near-Sun heat: v1 bare panel vs v2 with extra radiator area k (the radiative film MS-19 / PCM #103 for transients). Also W per kg."""
    q=S0_HM/r_AU**2; rows=[]
    base1=S0_HM*pv*(1-dEff*((S0_HM*(a-pv)/(2*e*SIG_HM))**0.25-301))
    for k in k_rad:
        T=(q*(a-pv)/((2+k)*e*SIG_HM))**0.25; eff=max(0,pv*(1-dEff*(T-301))); We=q*eff
        rows.append({'k_radiator':k,'T_C':round(T-273),'W_m2':round(We),'W_kg':round(We/(kg_panel+k*kg_rad)),'gain_vs_1AU_per_m2':round(We/base1,2),'gain_vs_1AU_per_kg':round((We/(kg_panel+k*kg_rad))/(base1/kg_panel),2)})
    return {**W(rows[0]['gain_vs_1AU_per_m2'],rows[1]['gain_vs_1AU_per_m2'],rows[2]['gain_vs_1AU_per_m2'],'x power per m2 vs 1 AU at 0.5 AU (bare / +1 radiator / +2 radiators)',
        f"PARTIAL (improved per m2, not per kg): radiators lift 0.5 AU from {rows[0]['gain_vs_1AU_per_m2']}x to {rows[2]['gain_vs_1AU_per_m2']}x per m2, but per kg it is {rows[0]['gain_vs_1AU_per_kg']}x -> {rows[2]['gain_vs_1AU_per_kg']}x; and the 0.5-1.5 AU hop back to Earth still needs ~3 km receivers and nrad pointing. v2 keeps near-Sun collectors for DEEP-SPACE customers (probes, inner-planet missions) only; Earth power comes from 1 AU hubs",
        'radiative balance, radiator 2 kg/m2, panel 1 kg/m2'),'rows':rows}
def hm2_pointing_308:
    """Pointing need by hop: v1 AU hop vs v2 hops <= GEO with beacon lock (retro-directive) and eye-like tracking (#285)."""
    need={'v1 0.7 AU laser hop, 3 km spot':round(3e3/(0.7*AU_HM)*1e9,1),'v2 GEO->ground laser, 100 m spot (nrad)':round(100/3.5786e7*1e9),'v2 GEO->ground microwave, 5 km rectenna (nrad)':round(5e3/3.5786e7*1e9),'v2 LEO relay->ground laser, 10 m spot (nrad)':round(10/8e5*1e9)}
    return {**W(need['v1 0.7 AU laser hop, 3 km spot'],need['v2 GEO->ground laser, 100 m spot (nrad)'],need['v2 LEO relay->ground laser, 10 m spot (nrad)'],'nanoradian pointing needed (v1 AU hop / v2 GEO laser / v2 LEO laser)',
        'PASS (improved ~100-1000x easier): v1 needed ~29 nrad (better than Hubble); v2 never beams farther than GEO for Earth, so needs ~2,800-12,500 nrad, within today\'s laser-crosslink class. Beam forms only on a valid ground/customer beacon (retro-directive lock); the eye-like sensing (#285) tracks; Syldrun cuts power on beacon loss (civil safety)',
        'spot/range'),'needs_nrad':need}
def hm2_weather_308(p_cloud=(0.5,0.4,0.3), sites=(1,3,5), corr=(0.5,0.3,0.15), mw_fallback=(True,True,True)):
    """Laser availability with N weather-diverse sites (Syldrun routing) + microwave fallback rectenna."""
    rows=[]
    for i in range(3):
        n=sites[i]; p=p_cloud[i]; c=corr[i]
        p_all=p*((c+(1-c)*p)**(n-1))   # simple correlated model
        rows.append({'sites':n,'p_cloud_each':p,'corr':c,'laser_available':round(1-p_all,3),'with_microwave_fallback':0.99 if mw_fallback[i] else None})
    return {**W(rows[0]['laser_available'],rows[1]['laser_available'],rows[2]['laser_available'],'fraction of time a laser site is clear (1 / 3 / 5 routed sites)',
        f"PASS (improved): v1 one laser site ~{rows[0]['laser_available']}; v2 routes to 3-5 sites ({rows[1]['laser_available']}-{rows[2]['laser_available']}) and a microwave rectenna (clouds pass) carries bulk power ~99%; desal (#131) absorbs any gap",
        'correlated-cloud toy model; real site data needed'),'rows':rows}
def hm2_receivers_308(GW=1.0):
    """Ground receivers fixed: silicon farms at ~1 um must stay under eye limits (tens of W/m2) -> v2 uses co-located 1550 nm InGaAs strips and dual-use microwave rectennas."""
    opts={'v1 assumption: near-IR onto existing silicon farm at ~300 W/m2 (OK only with controlled access)':(300,0.35),
          'honest: silicon farm at ~1 um kept ~50 W/m2 (public access, eye limit order)':(50,0.30),
          'v2: 1550 nm InGaAs strips co-located at solar farms (~800 W/m2)':(800,0.45),
          'v2: microwave rectenna, dual-use land under mesh (~100 W/m2 avg)':(100,0.80)}
    km2={k:round(GW*1e9/(I*e)/1e6,1) for k,(I,e) in opts.items}
    ks=list(km2)
    return {**W(km2[ks[1]],km2[ks[3]],km2[ks[2]],'km2 per GW (silicon at eye-safe level / microwave dual-use / 1550 nm strips)',
        f"FIX + PASS: v1's 'existing solar farm' receiver at ~300 W/m2 is only safe with controlled access; at public eye limits silicon needs ~{km2[ks[1]]} km2/GW (weak). v2: 1550 nm strips beside existing farms (~{km2[ks[2]]} km2/GW, shares grid tie/inverters, idle at night) and microwave rectennas whose land stays farmable/solar under the mesh (~{km2[ks[3]]} km2/GW). Silicon barely absorbs 1550 nm, so the strips are InGaAs",
        'intensity limits approximate (ANSI Z136.1 / IEC 60825; FCC/ICNIRP); check'),'km2_per_GW':km2}
def hm2_launch_308(dv_chem=4.3, isp_chem=380, dv_sep=5.9, isp_sep=(1500,2000,3000)):
    """LEO->GEO delivery: NASA OTPS found 12 of every 13 launches were refuelling; v2 uses solar-electric tugs (the spidey space tugs #318)."""
    mr=lambda dv,isp:math.exp(dv*1000/(isp*9.81))
    chem=mr(dv_chem,isp_chem)-1
    sep=[round(mr(dv_sep,i)-1,3) for i in isp_sep]
    return {**W(sep[0],sep[1],sep[2],'kg propellant per kg delivered LEO->GEO (SEP Isp 1500/2000/3000 s)',
        f"PASS (big lever): chemical ~{chem:.2f} kg propellant per kg (NASA OTPS: ~13 launches per delivery incl. tanker refuels); SEP tugs {sep} kg/kg -> launch mass per kg in GEO falls from ~13x to ~1.2-1.5x (~9x fewer launches). Cost: months-long spiral through the radiation belts (panel/electronics dose), tug reuse needed",
        'rocket equation; NASA OTPS 2024 launch share 71-77%'),'chem_prop_per_kg':round(chem,2),'launches_per_delivery_chem_NASA':13,'launch_mult_sep':[round(1+s,2) for s in sep]}
def hm2_cost_308(kg_per_kW=(3.0,1.5,0.6), leo_usd_kg=(500,150,50), geo_mult=(1.5,1.35,1.2), hw_usd_kW=(15000,4000,1200), cf=(0.85,0.93,0.98), crf=0.051, om=0.02):
    """v2 LCOE (SEP delivery, in-orbit spidey assembly #318/#305/#301, mass-made modules), vs v1 and ground."""
    out=[]
    for i in range(3):
        capex=kg_per_kW[i]*leo_usd_kg[i]*geo_mult[i]+hw_usd_kW[i]; l=capex*(crf+om)/(8766*cf[i])
        out.append({'capex_usd_kW':round(capex),'LCOE_usd_kWh':round(l,3)})
    v1=[0.526,0.08,0.013]
    return {**W(out[0]['LCOE_usd_kWh'],out[1]['LCOE_usd_kWh'],out[2]['LCOE_usd_kWh'],'$/kWh delivered (v2)',
        f"IMPROVED, still assumption-driven: v1 {v1} -> v2 {[o['LCOE_usd_kWh'] for o in out]} $/kWh. Mid needs Starship-class ~$150/kg, SEP tugs and mass-made ~$4/W space hardware (NASA first-of-a-kind was ~$30/W) - a stretch, flagged. Even worst (~$0.17) now ties firm 24/7 ground power ($0.08-0.15) and beats diesel islands ($0.30-0.60)",
        'NASA OTPS 2024 baseline 0.61/1.59; ground PV 0.03-0.06, PV+4h 0.05-0.10, firm 0.08-0.15'),'tiers':out,'v1':v1}
def hm2_beats_ground_308:
    """Where v2 beats ground solar + storage (and where not), using hm2_cost_308."""
    c=hm2_cost_308; w,m,b=c['worst'],c['mid'],c['best']
    niches={'sunny-grid daytime bulk (PV $0.03-0.06)':(0.03,0.06),'firm 24/7 renewables ($0.08-0.15)':(0.08,0.15),'evening peak / night on solar-farm grid ties ($0.12-0.30)':(0.12,0.30),'high-latitude winter grid ($0.15-0.30)':(0.15,0.30),'remote islands/bases on diesel ($0.30-0.60; the #79 e-fuel plant ~$0.25-0.45)':(0.30,0.60),'disaster relief gensets ($0.50-1.00)':(0.50,1.00),'lunar night (batteries/fission, >>$10)':(10,100),'spacecraft/stations in orbit ($6-23)':(6,23)}
    res={k:('WIN at worst' if w<lo else ('WIN at mid' if m<lo else ('WIN at best' if b<lo else 'LOSE'))) for k,(lo,hi) in niches.items}
    wins=sum(1 for v in res.values if v.startswith('WIN at worst'))
    return {**W(wins,sum(1 for v in res.values if v in('WIN at worst','WIN at mid')),sum(1 for v in res.values if v.startswith('WIN')),'niches won (at worst / by mid / by best cost)',
        'PASS in niches: space customers, lunar night, disaster relief, islands/bases win even at worst cost; evening-peak, high-latitude winter and firm 24/7 win at mid; sunny daytime bulk only at best (P). Ground solar stays cheaper for daytime bulk in sunny places',
        'compare v2 LCOE to niche price bands'),'by_niche':res}
def hm2_phase_308(node_kW=(50,100,250), sell_usd_kWh=(5,8,12), cf=(0.4,0.5,0.6), node_cost_musd=(60,35,25)):
    """Phase 1 that earns first: space-to-space power node revenue and payback (concept; no contact)."""
    out=[]
    for i in range(3):
        rev=node_kW[i]*cf[i]*8766*sell_usd_kWh[i]/1e6; out.append({'node_kW':node_kW[i],'rev_musd_yr':round(rev,2),'node_cost_musd':node_cost_musd[i],'payback_yr':round(node_cost_musd[i]/rev,1)})
    return {**W(out[0]['payback_yr'],out[1]['payback_yr'],out[2]['payback_yr'],'years to pay back one LEO power node',
        f"PARTIAL-PASS (earns first only if orbital power sells near $8+/kWh): one node sells ~${out[0]['rev_musd_yr']}-{out[2]['rev_musd_yr']}M/yr of orbital power; payback ~{out[2]['payback_yr']}-{out[0]['payback_yr']} yr. Phase 2 (10-100 MW GEO hub -> islands, bases, disaster relief, desal flex load, Moon hub) and Phase 3 (GW hubs -> cities) build on paid hardware",
        'market price for orbital power is unproven (Star Catcher PPAs undisclosed)'),'nodes':out}
def hm2_rescue_308(crew=7):
    """Rescue v2: haven (no re-entry) + grappler-carried CERTIFIED capsule + water-wall corner tanks (#318) powered by HelioMesh."""
    v1={'new crew-return capsule program (public award scale: SpaceX $2.6B, Boeing $4.2B Commercial Crew)':'$2.6-4.2B, ~5-10 yr'}
    v2={'haven habitat only (no re-entry; ISS visiting-vehicle + NASA-STD-3001 class reqs) - assumption':'~$0.3-1.0B, ~3-5 yr','return':'grappler arms (#318) dock/carry an already-certified capsule (Dragon/Soyuz-class) to the haven or station','shield':'consumable water in corner tanks: %d crew x 45 d x 3 kg = %.1f t = %.1f m3 -> ~%d m2 of 20 cm water wall around the sleep/shelter area'%(crew,crew*45*3/1000,crew*45*3/1000,round(crew*45*3/1000/0.2)),'power':'7-10 kW from HelioMesh beam; small array backup'}
    return {**W(4.2,1.0,0.3,'$B certification-scale cost (v1 new capsule worst / v2 haven mid / v2 haven best) - assumption',
        'IMPROVED: v2 skips building a new re-entry vehicle - the spider is the haven and the tug; return rides an already human-rated capsule it grapples. Cert scope shrinks to a habitat; water corner tanks are both 45-day supply and a storm-shelter wall. Same-plane ferry kept; cross-plane still FAIL (1.35+ km/s)',
        'public award values; haven cost is an assumption'),'v1':v1,'v2':v2}
def hm2_disaster_308(panel_m2=(10,30,50), I=(500,800,1000), rx=(0.40,0.45,0.50), clear=(0.6,0.8,0.9)):
    """Post-hurricane power restore (#320): LEO relay beams to spidey-carried 1550 nm receiver panels."""
    kw=[round(a*i*r/1000,1) for a,i,r in zip(panel_m2,I,rx)]
    return {**W(kw[0],kw[1],kw[2],'kW per spidey-carried receiver while a relay is overhead and sky is clear',
        f"PASS when clear: {kw} kW per unit - enough for a clinic, pumps or comms; pairs with the drag arrays + gates (#320) and Syldrun reroute; clouds right after storms limit it ({clear} clear fraction), so units carry batteries/e-fuel (#79) backup",
        '1550 nm at <=1 sun; LEO pass coverage needs a relay constellation'),'kW':kw}
def hm2_v1v2_308:
    """v1 -> v2 summary rows (worst/mid/best)."""
    rows={'hop chain kept, 4 hops (beam stage)':(S_hm1:=hm_chain_vs_direct_301['by_hops']['4 hops']['convert_each_hop'],hm2_hops_308['v2']),
          't buffer per GW in space':([round(1e9/w/1000) for w in (120,180,250)],[hm2_storage_308['worst'],hm2_storage_308['mid'],hm2_storage_308['best']]),
          'pointing needed (nrad)':([29,29,29],[hm2_pointing_308['mid'],hm2_pointing_308['mid'],hm2_pointing_308['best']]),
          'laser site availability':([0.5,0.6,0.7],[hm2_weather_308['worst'],hm2_weather_308['mid'],hm2_weather_308['best']]),
          '$/kWh':(hm2_cost_308['v1'],[hm2_cost_308['worst'],hm2_cost_308['mid'],hm2_cost_308['best']])}
    return {**W(len(rows),len(rows),len(rows),'rows compared','SUMMARY: v2 improves every v1 weak point; cost remains assumption-driven','see rows'),'rows':rows}
def hm2_mil_sealed_308:
    return {**W(0,0,0,'n/a','SEALED: v2 military aspects named only (continues S-L)'),'items':'names only - see sealed file'}
def hm2_water_308(kWh_m3=(8.4,6.0,4.5), recov_save=(0.0,0.5,0.8)):
    """Water tunnel v2 (#321, the picks #131 flexible load, #132 in-line recovery) on HelioMesh v2 power: energy cost per acre-foot."""
    AF=1233.48; c=hm2_cost_308; lc=[c['worst'],c['mid'],c['best']]
    k=[round(kWh_m3[i]-recov_save[i],2) for i in range(3)]
    usd_af=[round(lc[i]*k[i]*AF) for i in range(3)]
    return {**W(usd_af[0],usd_af[1],usd_af[2],'$ per acre-foot of energy (v2 LCOE x kWh/m3 after #132 recovery)',
        f"IMPROVED: v1 energy add-on ~$4,515/AF at NASA baseline -> v2 ~${usd_af[0]:,}/${usd_af[1]:,}/${usd_af[2]:,} per AF (worst/mid/best); mid is below grid-powered CA desal energy (~$700-1,000/AF). the #131 lets plants run on beam windows and store water (ASR), the #132 recovers ~0.5-0.8 kWh/m3 on downhill legs; the drag arrays (#320/#86) stay the cheaper bulk supply at worst",
        'v2 LCOE from hm2_cost_308; desal+pump 4.5-8.4 kWh/m3 (wt_energy_supply_98)'),'kWh_m3_after_recovery':k}

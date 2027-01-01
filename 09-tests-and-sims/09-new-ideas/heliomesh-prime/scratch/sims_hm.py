# ----------  HELIOMESH PRIME (the space solar relay chain) + / station power + rescue spiders ----------
# First-order physics; pointers, not proof. Worst / mid / best = C-ish / M / P assumptions. No over-unity.
S0_HM=1361.0; SIG_HM=5.670e-8; AU_HM=1.496e11
def _goubau_301(Dt,Dr,lam,L):
    At=math.pi*Dt**2/4; Ar=math.pi*Dr**2/4; tau=math.sqrt(At*Ar)/(lam*L); return tau,1-math.exp(-tau**2)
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
def hm_sun_proximity_301(r_AU=(1.0,0.7,0.5,0.3,0.1), a=0.92, e=0.85, pv_eff=0.30, dEff_per_K=0.0025, T_ref=301, T_max_C=200):
    """Inverse-square gain near the Sun vs thermal limits (flat two-sided panel, PV pulls out electricity)."""
    rows=[]
    for r in r_AU:
        q=S0_HM/r**2; T=(q*(a-pv_eff)/(2*e*SIG_HM))**0.25; eff=max(0.0,pv_eff*(1-dEff_per_K*(T-T_ref)))
        rows.append({'r_AU':r,'flux_W_m2':round(q),'gain_x':round(1/r**2,1),'panel_T_C':round(T-273),'pv_eff_hot':round(eff,3),'W_e_per_m2':round(q*eff) if T-273<=T_max_C else 0,'over_T_limit':T-273>T_max_C})
    best=max(rows,key=lambda x:x['W_e_per_m2'])
    return {**W(rows[0]['W_e_per_m2'],rows[2]['W_e_per_m2'],best['W_e_per_m2'],'W electric per m2 of panel (1 AU / 0.5 AU / best allowed)',
        'PARTIAL: closer is brighter (11x at 0.3 AU) but panels heat up and lose efficiency; a plain panel peaks around ~%.1f AU at ~%d W/m2 (vs ~%d at 1 AU), so the real gain is ~%.1fx, not 11x, unless tilted/cooled (Parker-probe style) at the cost of mass; and getting to 0.3-0.5 AU costs ~5-9 km/s extra or Venus flybys'%(best['r_AU'],best['W_e_per_m2'],rows[0]['W_e_per_m2'],best['W_e_per_m2']/rows[0]['W_e_per_m2']),
        'flat plate radiative balance, a=0.92 e=0.85 two sides, -0.25%/K; cell limit ~200 C'),'by_distance':rows}
HM_LINKS={'microwave 5.8 GHz':0.0517,'laser 1064 nm':1.064e-6,'laser 1550 nm (eye-safer)':1.55e-6}
HM_DIST={'LEO relay -> ground (800 km)':8e5,'GEO -> ground (35,786 km)':3.5786e7,'Moon orbit -> Earth (384,000 km)':3.844e8,'Sun-Earth L1 -> Earth (1.5M km)':1.5e9,'0.5 AU relay -> Earth (~0.5-1.5 AU, use 0.7 AU)':0.7*AU_HM}
def hm_beam_spread_301(Dt=(10,100,1000), Dr_ground_km=(10,3,1)):
    """Diffraction: receiver size needed for >=90% capture (Goubau tau>=1.52) and capture at fixed apertures."""
    tab={}
    for ln,lam in HM_LINKS.items:
        for dn,L in HM_DIST.items:
            need=[round(1.52*lam*L*4/(math.pi*d)/1000,5) for d in Dt]  # Dr km for tau=1.52 (sqrt(AtAr)=pi DtDr/4)
            tab[ln+' | '+dn]={'Dr_km_needed_for_90pct_by_Dt_m':dict(zip(['%d m'%d for d in Dt],need))}
    gm=tab['microwave 5.8 GHz | GEO -> ground (35,786 km)']['Dr_km_needed_for_90pct_by_Dt_m']['1000 m']
    far=tab['microwave 5.8 GHz | 0.5 AU relay -> Earth (~0.5-1.5 AU, use 0.7 AU)']['Dr_km_needed_for_90pct_by_Dt_m']['1000 m']
    lf=tab['laser 1550 nm (eye-safer) | 0.5 AU relay -> Earth (~0.5-1.5 AU, use 0.7 AU)']['Dr_km_needed_for_90pct_by_Dt_m']['100 m']
    ll=tab['laser 1550 nm (eye-safer) | LEO relay -> ground (800 km)']['Dr_km_needed_for_90pct_by_Dt_m']['10 m']
    return {**W(far,gm,ll,'km receiver for 90% capture (microwave from 0.7 AU w/1 km dish / microwave GEO w/1 km / 1550 nm LEO w/10 m)',
        'KEY PHYSICS: microwaves cannot cross AU distances (a 1 km transmitter needs a ~%d km receiver from 0.7 AU) - FAIL for near-Sun-to-Earth microwave; lasers can (100 m optic -> ~%.1f km receiver) but need ~10-30 nanoradian pointing and clear skies; the SHORT last hop is where the chain wins: from an 800 km relay a 10 m 1550 nm optic lands 90%% in a diffraction spot of ~%.2f m (in practice turbulence and pointing jitter set ~1-10 m), vs km-scale rectennas from GEO (microwave GEO with 1 km array -> ~%.1f km)'%(far,lf,ll*1000,gm),
        'Goubau/diffraction tau=sqrt(AtAr)/(lambda L); eta=1-exp(-tau^2)'),'table':tab}
def hm_chain_vs_direct_301(hops=(1,2,4,8), elec_hop=(0.25,0.35,0.45), mirror_hop=(0.90,0.95,0.98)):
    """Chain hops vs direct: converting to electricity each hop compounds loss; passive optical relays do not convert."""
    res={}
    for n in hops: res['%d hops'%n]={'convert_each_hop':[round(x**n,4) for x in elec_hop],'passive_mirror_relay_then_1_conversion':[round(m**(n-1)*e,4) for m,e in zip(mirror_hop,elec_hop)]}
    return {**W(res['4 hops']['convert_each_hop'][0],res['4 hops']['convert_each_hop'][1],res['4 hops']['passive_mirror_relay_then_1_conversion'][2],'end-to-end fraction over 4 hops (worst convert / mid convert / best passive relay)',
        f"FAIL as literally described for many hops (store -> convert -> resend each hop): only {100*res['4 hops']['convert_each_hop'][0]:.1f}-{100*res['4 hops']['convert_each_hop'][2]:.1f}% survives 4 hops (each hop = DC->beam ~50-70% x receive ~45-65%). PASS with change: relays pass the beam on optically (steering mirrors / phase-conjugate relays, ~90-98% per hop) and convert ONCE at the end; then 4 hops keep ~{round(100*mirror_hop[0]**3)}-{round(100*mirror_hop[2]**3)}% of the single-hop value; storage stays only at the source and the final hub",
        'per-hop: laser wall-plug 40-60%, PV on laser line 50-65%; microwave DC-RF 70-85%, rectenna 80-85% (both before diffraction)'),'by_hops':res}
def hm_rectenna_safety_301(P_GW=(2.0,1.0,1.0)):
    """Ground intensity limits and the land each beam type needs per GW."""
    lim={'microwave SPS-style (center 230 W/m2, edge <10 W/m2 public)':(100,0.80),'laser 1064 nm (eye MPE ~50 W/m2 long exposure)':(50,0.50),'laser 1550 nm eye-safer band (MPE ~1000 W/m2 long exposure, ~1 sun)':(800,0.45),'near-IR wide beam onto existing solar farm (Overview-style, < ~1 sun)':(300,0.35)}
    land={k:round(P_GW[1]*1e9/(I*e)/1e6,2) for k,(I,e) in lim.items}
    return {**W(land['laser 1064 nm (eye MPE ~50 W/m2 long exposure)'],land['microwave SPS-style (center 230 W/m2, edge <10 W/m2 public)'],land['laser 1550 nm eye-safer band (MPE ~1000 W/m2 long exposure, ~1 sun)'],'km2 of receiver per GW delivered',
        'PASS with limits: kept at or below public/eye limits, 1 GW needs ~%.1f km2 (1550 nm at ~1 sun) to ~%.0f km2 (1064 nm); microwave rectennas ~%.0f km2 but pass clouds; lasers need clear sky -> several weather-diverse sites routed by Syldrun; aircraft/bird keep-out and auto-shutoff on beam loss are required; microwave 2-20 GHz spectrum is NOT allocated for power beaming today (ITU/FCC)'%(land['laser 1550 nm eye-safer band (MPE ~1000 W/m2 long exposure, ~1 sun)'],land['laser 1064 nm (eye MPE ~50 W/m2 long exposure)'],land['microwave SPS-style (center 230 W/m2, edge <10 W/m2 public)']),
        'limits approximate: ANSI Z136.1 / IEC 60825 MPE, FCC/ICNIRP RF exposure; check with counsel/engineer'),'km2_per_GW':land,'limits_used':lim}
def hm_cost_per_kWh_301(kg_per_kW=(6.0,3.0,1.0), launch_usd_kg=(1500,300,30), hw_usd_kW=(30000,8000,1500), cf=(0.60,0.90,0.99), crf=0.051, om=0.02):
    """LCOE of beamed power (GEO/near-Earth chain), vs ground solar+storage and NASA OTPS 2024."""
    out=[]
    for i in range(3):
        capex=kg_per_kW[i]*launch_usd_kg[i]+hw_usd_kW[i]; l=capex*(crf+om)/(8766*cf[i])
        out.append({'capex_usd_per_kW':round(capex),'LCOE_usd_kWh':round(l,3)})
    ref={'NASA OTPS 2024 RD1 heliostat swarm (baseline)':0.61,'NASA OTPS 2024 RD2 planar array (baseline)':1.59,'NASA OTPS optimistic combined':'0.03-0.08','utility PV (US)':'0.03-0.06','PV + 4 h battery':'0.05-0.10','firm 24/7 renewables (overbuild+storage)':'0.08-0.15'}
    return {**W(out[0]['LCOE_usd_kWh'],out[1]['LCOE_usd_kWh'],out[2]['LCOE_usd_kWh'],'$/kWh delivered (30 yr, 3%, +2%/yr O&M)',
        'FAIL vs ground today, PASS only at P-tier assumptions (mid already assumes far cheaper launch and hardware than today): worst ~$%.2f, mid ~$%.2f, best ~$%.3f per kWh vs ground solar+storage ~$0.05-0.15; matches NASA OTPS (0.61/1.59 baseline; 0.03-0.08 optimistic). Launch $/kg and kg/kW decide it; near-Sun collectors add delta-v mass and the AU-scale laser hop, so for Earth they rank BELOW GEO/near-Earth collectors'%(out[0]['LCOE_usd_kWh'],out[1]['LCOE_usd_kWh'],out[2]['LCOE_usd_kWh']),
        'RD1: 5.9 Mkg / 2 GW = 2.95 kg/kW delivered; RD1 $276B'),'tiers':out,'reference_usd_kWh':ref}
def hm_desal_city_301(sat_GW=(1.0,2.0,2.0)):
    """Power the water-tunnel desal plants (#321) and cities: how many 1-2 GW HelioMesh hubs."""
    AF=1233.48; maf=(6.0,3.0,1.25); kwh=(4.5,6.0,8.4)  # same pairing as wt_energy_supply_98
    need=[round(m*1e6*AF*k/1e9/8.766,2) for m,k in zip(maf,kwh)]   # avg GW
    city={'1M people (US avg ~1.4 kW/person)':1.4,'Los Angeles city (~3.8M)':5.3,'Phoenix metro (~5M)':7.0}
    cost={'water add-on $/AF at OTPS baseline $0.61/kWh, 6 kWh/m3':round(0.61*6*AF),'at optimistic $0.05/kWh':round(0.05*6*AF),'today desal all-in $/AF (CA)':'~2,000-3,500'}
    return {**W(round(need[0]/sat_GW[0],1),round(need[1]/sat_GW[1],1),round(need[2]/sat_GW[2],1),'1-2 GW hubs needed for desal+pumping (6 / 3 / 1.25 MAF/yr)',
        'PASS on size, FAIL on price until P-tier: 1.25 MAF needs ~%.1f GW average (~1 hub), 6 MAF ~%.1f GW; at NASA-baseline prices the energy alone adds ~$%d/AF (more than all of today\'s desal), at optimistic prices ~$%d/AF. Desal is a GOOD flexible load for beamed power (the pick #131 applied: oversize plants and ramp with beam availability, ASR/tunnel water as the battery)'%(need[2],need[0],cost['water add-on $/AF at OTPS baseline $0.61/kWh, 6 kWh/m3'],cost['at optimistic $0.05/kWh']),
        'energy 4.5-8.4 kWh/m3 desal+inland pumping (ref-item-28 wt_energy_supply_98 range)'),'avg_GW_need':need,'cities_avg_GW':city,'cost':cost}
def hm_station_power_301(range_km=(100,20,2), Dt_m=(0.3,0.5,1.0), Dr_m=(10,20,35), lam=1.064e-6, rx_eff=(0.20,0.35,0.55), P_beam_kW=(10,30,100)):
    """: beam power to stations/spacecraft (ISS, commercial stations, others) - capture, delivered kW, eclipse fill, value."""
    out=[]
    for i in range(3):
        tau,eta=_goubau_301(Dt_m[i],Dr_m[i],lam,range_km[i]*1e3)
        out.append({'range_km':range_km[i],'tau':round(tau,1),'capture':round(eta,3),'beam_kW':P_beam_kW[i],'rx_eff':rx_eff[i],'delivered_kW':round(P_beam_kW[i]*eta*rx_eff[i],1)})  # rx: std multi-junction on one line / tuned multi-band / laser-matched panel
    iss={'ISS array output (approx, with iROSA)':'~215 kW peak; ~35 of 92 min per orbit in eclipse','eclipse fill at 30 kW beam (delivered ~)':'cuts battery cycling, adds ~10-15% orbit energy','note':'ISS retirement ~2030 planned; aging leaks (Zvezda PrK) are a pressure problem, not power - power helps only partly'}
    val={'on-orbit power value $/kWh (new sat capex $500-2000/W over 10 yr)':(round(500/(10*8.766),1),round(1000/(10*8.766),1),round(2000/(10*8.766),1)),'ground grid $/kWh':0.1}
    return {**W(out[0]['delivered_kW'],out[1]['delivered_kW'],out[2]['delivered_kW'],'kW delivered to the station bus',
        'PASS (best first market): short space-to-space hops capture ~all the beam with small optics, and on-orbit power is worth ~$6-23/kWh vs ~$0.1 on the ground, so selling power to spacecraft pays long before cities. Limits: standard multi-junction panels convert one laser line poorly (current-matched junctions) -> use a tuned multi-band beam (as Star Catcher does) or a small laser-matched receiver panel; no power-beaming interface standard exists yet (propose one); docking via IDSS. Elon/Starmind sats in dawn-dusk SSO already see near-constant sun, so the pitch there is smaller panels, not night power. Concept only, no contact',
        'Goubau capture; receiver 20% (std panel, one laser line) / 35% (tuned multi-band) / 55% (laser-matched cells)'),'cases':out,'iss_note':iss,'value':val}
def hm_rescue_modes_301(crew=(7,4,3)):
    """/ rescue spiders: (A) crew-return, (B) safe-haven until an Earth rescue launch, (C) ferry to another station/safe craft (rescue only)."""
    v=7.66; mu=3.986e14; Re=6.371e6
    def nodal(h_km,i_deg):
        a=Re+h_km*1e3; n=math.sqrt(mu/a**3); return -1.5*n*1.08263e-3*(Re/a)**2*math.cos(math.radians(i_deg))*86400*180/math.pi
    iss=nodal(420,51.6); tg=nodal(390,41.5)
    plane=lambda di:round(2*v*math.sin(math.radians(di)/2),2)
    A={'mass_t_per_seat (Soyuz ~2.4, Crew Dragon ~3.1)':(3.5,3.0,2.4),'deorbit_dv_m_s':(150,120,100),'life_support_h':(24,12,6),'needs':'heat shield, parachutes/landing, human-rating (NASA CCP/FAA) - the hardest mode to certify'}
    days=(90,45,21); kgpd=(5.0,3.0,1.8); hc=7  # haven sized for a full ISS crew
    B={'wait_days_for_rescue_launch (Soyuz MS-23 replacement took ~2 months in 2023)':days,'crew':hc,'consumables_t':[round(hc*d*k/1000,2) for d,k in zip(days,kgpd)],'power_kW (life support ~1-1.5 kW/person + comms)':[round(hc*x,1) for x in (1.5,1.2,1.0)],'habitat_t':(25,15,10),'heliomesh':'beamed power lets the haven carry small arrays/batteries; batteries alone for 45 days at ~5 kW = ~5.4 MWh (~27 t) -> needs its own arrays or the beam'}
    C={'coplanar_station_phasing_dv_m_s (same plane, 400->450 km)':28,'phasing_days':(3,2,1),'plane_change_dv_km_s ISS(51.6)->41.5 deg (nodes aligned)':plane(10.1),'nodal_drift_deg_day ISS / 41.5-deg station':(round(iss,2),round(tg,2)),'wait_for_node_alignment_days_max':round(360/abs(iss-tg)),'worst_plane_change_dv_km_s (30 deg)':plane(30)}
    return {**W(3.5,3.0,2.4,'t per seat for a return-capable spider (worst/mid/best)',
        'MIXED: (A) crew-return = PASS technically but it becomes a capsule (~2.4-3.5 t/seat, heat shield, human-rating) - same job Soyuz/Dragon lifeboats do now; (B) safe-haven = PASS and the most novel fit for the spiders: a pre-docked haven module holds %d crew %d-%d days with ~%.2f-%.2f t consumables (open loop 5 kg/person/day to recycled 1.8) + ~10-25 t habitat, powered by HelioMesh; (C) ferry to another station = PASS only for stations in the SAME orbital plane (~30 m/s phasing, 1-3 days); a different-inclination station (e.g. 51.6 -> 41.5 deg) needs ~%.2f km/s even when nodes line up, which happens only every ~%d days - FAIL for small craft. Rescue-only use, any operator, concept only'%(hc,days[2],days[0],B['consumables_t'][2],B['consumables_t'][0],C['plane_change_dv_km_s ISS(51.6)->41.5 deg (nodes aligned)'],C['wait_for_node_alignment_days_max']),
        'v=7.66 km/s; dv=2v sin(di/2); J2 nodal regression'),'A_crew_return':A,'B_safe_haven':B,'C_ferry_to_station':C}
def hm_father_hubs_301:
    """The ''."""
    hubs={'Earth hub (GEO / high orbit)':{'role':'collects relay beams, beams down to ground sites + LEO relays','eclipse':'GEO ~<=72 min/day near equinox','verdict':'PASS (best Earth anchor)'},
          'Moon hub (lunar orbit, e.g. NRHO / frozen orbit)':{'role':'powers lunar surface through the 14-day night (~354 h dark); polar sites see partial light','verdict':'PASS - strong niche: lunar night power is a real unsolved need; short hops (~1,000-70,000 km) to the surface'},
          'Mars hub (areostationary)':{'role':'dust-storm and night power for surface bases','verdict':'PARTIAL (future, flux 43% of Earth)'},
          'Near-Sun collectors (0.3-0.7 AU)':{'role':'feed the chain','verdict':'PARTIAL: ~1.5-2x real panel gain after heat, AU-scale laser hop, high delta-v - P-tier/later'}}
    return {**W(1,2,3,'father hubs rated PASS/PARTIAL (count of PASS: worst/mid/best)','PASS for Earth + Moon hubs; Mars later; near-Sun collectors are the weakest link of the chain for Earth power','first-order'),'hubs':hubs}
def hm_vs_compute_301:
    """Differentiator vs E's compute-in-space (SpaceX/xAI Starmind) - concept note, no contact."""
    return {**W(0,1,1,'differentiator present (0/1)','DIFFERENT USE: Starmind uses sunlight ON the same satellite for AI compute and sends DATA down by laser; HelioMesh Prime sends POWER across a store-and-relay chain to other users (cities, desal, stations, Moon). Compatible, not competing; the chain could later sell power to compute sats (smaller panels) - concept only, no contact','SpaceX Starmind page / FCC Nov 25 2026 order (public)'),
        'starmind_public':'AI1: up to 250 kW peak/175 kW avg compute, SSO, laser data to Starlink; FCC authorized up to 1M sats Nov 25 2026'}
def hm_mil_sealed_301:
    return {**W(0,0,0,'n/a','SEALED: weaponizable beam aspects named only in the sealed line; no design, no numbers'),'items':'names only - see sealed file'}

def hm_architectures_301:
    """Whole-chain W delivered per m2 of collector: GEO direct microwave vs GEO+LEO laser last hop vs near-Sun passive chain vs literal store-convert-each-hop."""
    A=1361*0.30*0.80*0.90*0.98*0.85
    B=1361*0.30*0.50*0.90*0.95*0.80*0.50
    C=1096*0.50*0.88*0.95**3*0.80*0.50
    D=404*hm_chain_vs_direct_301['by_hops']['4 hops']['convert_each_hop'][1]
    rows={'A GEO collector, microwave direct to rectenna (NASA RD2-like)':round(A),'B GEO collector -> LEO relay -> 1550 nm to many small sites (the fast-Starlink last hop)':round(B),'C near-Sun collectors -> passive optical relays -> Earth hub -> ground (P-tier Prime)':round(C),'D literal: store, convert and resend at every one of 4 hops':round(D)}
    return {**W(round(D),round(B),round(A),'W delivered to the grid per m2 of collector (literal chain / laser LEO last hop / GEO microwave)',
        'RANK: GEO microwave delivers most per m2 (~%d W/m2) but needs ~km rectennas and unallocated spectrum; near-Sun passive chain ~%d W/m2 (heat-derated gain mostly eaten by the long laser hop and clear-sky need) plus high delta-v; LEO laser last hop ~%d W/m2 but lands on small sites/existing solar farms anywhere; literal store-convert-every-hop ~%d W/m2 (FAIL). Best HelioMesh Prime build = Earth/Moon father hubs + passive relays + short last hop; near-Sun links are P-tier/later'%(A,C,B,D),
        'chain products of hm_* stage efficiencies; clear-sky 0.80 for lasers'),'by_architecture':rows}

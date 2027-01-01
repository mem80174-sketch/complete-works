import json,itertools,numpy as np
from physics import *
CASES=['worst','mid','best']
R={}
# Scenario: deep amplitude a0 and period T. 'worst' = hardest for the device (big a0, long T).
SC={'worst':dict(a0=2.0,T=3600),'mid':dict(a0=0.5,T=1200),'best':dict(a0=0.2,T=600)}
H={'deep':4000,'shelf':200,'nearshore':20}
NW=3  # significant waves per event
# S1 basics
s1={}
for cs,p in SC.items():
    d={}
    for z,h in H.items():
        a=green(p['a0'],4000,h); P=flux(p['a0'],4000)  # flux conserved under Green's law
        d[z]=dict(h=h,c_ms=round(c(h),1),wavelength_km=round(lam(h,p['T'])/1e3,1),amp_m=round(a,2),u_ms=round(uamp(a,h),3),flux_kW_per_m=round(P/1e3,1),
                  event_energy_GJ_per_m=round(P*NW*p['T']/1e9,3),a_over_h=round(a/h,3))
    d['event_energy_1000km_J']='%.2e'%(flux(p['a0'],4000)*NW*p['T']*1e6)
    s1[cs]=d
R['S1_basics']=s1
# S2 reflection by structures (transfer matrix)
s2={}
for cs,p in SC.items():
    T=p['T']; d={}
    d['natural_shelf_step_4000_to_200_R']=round(lamb_step(4000,200),3)
    d['natural_step_200_to_20_R']=round(lamb_step(200,20),3)
    for z,h in (('shelf',200),('nearshore',20)):
        for frac in (0.5,0.7,0.9):
            for B in (50,200,1000,5000):
                Rr,Ta,TE,D=tm([(h,0,0),(h*(1-frac),0,B),(h,0,0)],T)
                d[f'{z}_block_d/h{frac}_B{B}m']=dict(R=round(Rr,3),energy_through=round(TE,3))
    # surface-piercing wall: R=1; overtopping check at 20 m
    a=green(p['a0'],4000,20); d['nearshore_wall']=dict(R=1.0,standing_crest_m=round(2*a,2),freeboard_needed_m=round(2*a*1.3,1),note='linear; a/h large in worst -> nonlinear bore, needs_sim')
    # Bragg: N bars, spacing lam/2, bar height 0.5h, width spacing/2, nearshore
    lm=lam(20,T); sp=lm/2
    for N in (4,8,10):
        reg=[(20,0,0)]
        for i in range(N): reg+= [(10,0,sp/2),(20,0,sp/2)]
        reg[-1]=(20,0,0)
        Rr,Ta,TE,D=tm(reg,T)
        d[f'bragg_N{N}']=dict(R=round(Rr,3),energy_through=round(TE,3),array_length_km=round(N*sp/1e3,1),
                              bar_volume_Mm3_per_km_coast=round(N*10*(sp/2)*1000/1e6,1))
    s2[cs]=d
R['S2_reflection']=s2
# S3 tsunami energy capture economics, per km of barrier at nearshore
CAP={'worst':0.05,'mid':0.15,'best':0.30}; PRICE={'worst':60,'mid':100,'best':180}; PTOCOST={'worst':3e6,'mid':1.5e6,'best':0.8e6}
RET={'worst':500,'mid':200,'best':50}
s3={}
for cs in CASES:
    p=SC[cs]; P=flux(p['a0'],4000); a=green(p['a0'],4000,20)
    peakP=P*2*1000  # peak ~2x mean, per km
    E=P*NW*p['T']*1000*CAP[cs]; val=E/3.6e9*PRICE[cs]
    s3[cs]=dict(incident_mean_MW_per_km=round(P*1e3/1e6,1),PTO_rating_needed_MW_per_km=round(peakP*CAP[cs]/1e6,1),
        captured_MWh_per_event_per_km=round(E/3.6e9,1),value_usd_per_event_per_km=round(val),
        PTO_capex_usd_per_km=round(peakP*CAP[cs]/1e6*PTOCOST[cs]),return_period_yr=RET[cs],
        value_per_year_usd_per_km=round(val/RET[cs],2),
        note='captured energy comes out of the dissipated share D; it cannot also be reflected (R^2+T_E+D=1)')
R['S3_tsunami_harvest']=s3
# S4 daily wave energy (dual use), per km
RES={'worst':8,'mid':15,'best':30}; CWR={'worst':0.15,'mid':0.30,'best':0.45}; ETA={'worst':0.6,'mid':0.7,'best':0.8}; AV={'worst':0.8,'mid':0.9,'best':0.95}
CF={'worst':0.15,'mid':0.25,'best':0.35}; CPMW={'worst':8e6,'mid':5e6,'best':3e6}; OM={'worst':0.05,'mid':0.04,'best':0.03}
s4={}
for cs in CASES:
    avgMW=RES[cs]*CWR[cs]*ETA[cs]*AV[cs]   # kW/m == MW/km
    gwh=avgMW*8760/1e3; rated=avgMW/CF[cs]; capex=rated*CPMW[cs]; om=capex*OM[cs]; rev=gwh*1e3*PRICE[cs]
    net=rev-om
    s4[cs]=dict(resource_kW_per_m=RES[cs],avg_MW_per_km=round(avgMW,2),GWh_per_yr_per_km=round(gwh,1),rated_MW_per_km=round(rated,1),
        wec_capex_usd_per_km=round(capex),revenue_usd_per_yr=round(rev),om_usd_per_yr=round(om),net_usd_per_yr=round(net),
        simple_payback_yr=(round(capex/net,1) if net>0 else 'never'),homes_powered_per_km=round(gwh*1e6/10500))
R['S4_daily_wave']=s4
# S5 survivability of an emergent caisson wall at 20 m
s5={}
for cs in CASES:
    a=green(SC[cs]['a0'],4000,20); h=20; f=h+2*a
    F=0.5*rho*g*(f**2-h**2)          # net hydrostatic-like push per m, quasi-static long wave
    mu=0.6; W_needed=F/mu/g/1000      # tonnes per m (submerged weight) to resist sliding
    s5[cs]=dict(net_force_MN_per_m=round(F/1e6,2),submerged_weight_needed_t_per_m=round(W_needed),
       kamaishi_ref_t_per_m=round(36000/30),scour='needs_sim (Kamaishi failed by overflow + mound scour)')
R['S5_survivability']=s5
# S6 cost per km by depth (rubble/caisson blended volume), Kamaishi calibration
UC={'worst':100,'mid':50,'best':25}
s6={}
for cs in CASES:
    d={}
    for h in (10,20,40,63,200):
        Hh=h+8; area=Hh*(10+1.5*Hh); d[f'depth_{h}m']=dict(Mm3_per_km=round(area*1000/1e6,2),usd_M_per_km=round(area*1000*UC[cs]/1e6))
    s6[cs]=d
s6['kamaishi_actual']='about $1.6B for ~2 km at 63 m (NYT 2011) -> ~$800M/km; rebuild ~$650-850M'
R['S6_cost']=s6
# S7 magnetic / MHD push ( knob) per km coast, nearshore belt
s7={}
for cs in CASES:
    p=SC[cs]; a=green(p['a0'],4000,20); W=5000; h=20; V=W*h*1000
    dp=rho*g*2*a; fneed=dp/W
    d={}
    for B in (0.1,1,10):
        J=fneed/B; loss=J*J/sig_sea*V; I=J*W*1000; cl2=I/(2*96485)*0.0709
        d[f'B{B}T']=dict(current_density_A_m2=round(J,2),joule_loss_GW_per_km=round(loss/1e9,2),total_current_MA_per_km=round(I/1e6,1),
             chlorine_kg_s_per_km=round(cl2,1),magnet_stored_energy_J='%.1e'%(B*B/(2*mu0)*V),x_ITER_magnet_energy=round(B*B/(2*mu0)*V/4.1e10))
    d['tsunami_power_GW_per_km']=round(flux(p['a0'],4000)*1000/1e9,3)
    d['passive_harvest_MHD_W_m3_at_1T']=round(sig_sea*uamp(a,h)**2*0.25,2)
    s7[cs]=d
R['S7_MHD_magnetic']=s7
# S8 ionizing / bond breaking / reverse polarity ( knobs), per m crest nearshore
s8={}
for cs in CASES:
    p=SC[cs]; a=green(p['a0'],4000,20); lm=lam(20,p['T']); m=rho*a*lm/np.pi   # crest water mass per m
    Ets=flux(p['a0'],4000)*NW*p['T']
    def r(x): return '%.1e'%x
    s8[cs]=dict(crest_mass_kg_per_m=r(m),tsunami_event_energy_J_per_m=r(Ets),
        boil_Hbonds_J=r(m*2.26e6),x_tsunami_boil=r(m*2.26e6/Ets),
        electrolysis_J=r(m*15.9e6),x_tsunami_electrolysis=r(m*15.9e6/Ets),
        ionize_1pct_J=r(0.01*m/0.018*6.022e23*12.6*1.602e-19),x_tsunami_ionize_1pct=r(0.01*m/0.018*6.022e23*12.6*1.602e-19/Ets),
        diamagnetic_B_needed_T_to_hold_head=round(np.sqrt(rho*g*2*a/(9.05e-6/(2*mu0))),0),
        electric_field_note='seawater conducts (5 S/m): a field drives current/electrolysis, not repulsion; 1 V/m -> 5 W/m3 heat, no net push without B (that is MHD, S7)')
R['S8_ionize_bonds_polarity']=s8
# S9 active anti-phase 'reverse' wave, per km
s9={}
for cs in CASES:
    p=SC[cs]; P=flux(p['a0'],4000)
    s9[cs]=dict(power_needed_GW_per_km=round(P*1000/1e9,3),energy_needed_GWh_per_km=round(P*1000*NW*p['T']/3.6e12,2),
       note='must equal the incoming wave power with exact timing over a 10-50 km wavelength; net energy cost, not a source')
R['S9_active_antiphase']=s9
# S10 pillar arrays (): rows x columns, heights, shapes at 20 m (and 10 m)
SH={'round':1.0,'hex':1.2,'square':2.0,'flat_plate':2.0}
best=None; rows=[]
for cs in CASES:
    p=SC[cs]
    for hdep in (10,20):
        a=green(p['a0'],4000,hdep); U=uamp(a,hdep)
        for shape,Cd in SH.items():
            for D in (5,10,20):
                for sr in (1.5,2,3):
                    s=sr*D
                    for hpf in (0.5,0.8,1.0):
                        for W in (500,2000,5000):
                            r_=pillar_r(Cd,D,s,hpf,U)
                            Rr,Ta,TE,Dd=tm([(hdep,0,0),(hdep,r_,W),(hdep,0,0)],p['T'])
                            n=int(1000/s)*max(1,int(W/s)); vol=n*np.pi*D*D/4*(hpf*hdep+10)
                            cost=vol*400  # $/m3 reinforced concrete in place (marine), estimate
                            rows.append(dict(case=cs,depth=hdep,shape=shape,D=D,s=round(s,1),height_frac=hpf,belt_m=W,pillars_per_km=n,
                                R=round(Rr,3),energy_through=round(TE,3),dissipated=round(Dd,3),amp_behind=round(Ta,3),cost_usd_M_per_km=round(cost/1e6)))
R['S10_pillar_rows']={}
for cs in CASES:
    sub=[x for x in rows if x['case']==cs]
    cheap=[x for x in sub if x['amp_behind']<=0.7]
    pick=min(cheap,key=lambda x:x['cost_usd_M_per_km']) if cheap else min(sub,key=lambda x:x['amp_behind'])
    R['S10_pillar_rows'][cs]=dict(n_configs=len(sub),best_amp_cut=min(sub,key=lambda x:x['amp_behind']),cheapest_30pct_cut=pick,
        shape_effect={sh:round(min(x['amp_behind'] for x in sub if x['shape']==sh),3) for sh in SH})
json.dump(rows,open('S10_all_pillar_configs.json','w'))
# S11 links: cable vs wave relay ()
s11={}
for cs,f in (('worst',1e6),('mid',1e5),('best',1e3)):
    delta=1/np.sqrt(np.pi*f*mu0*sig_sea)
    s11[cs]=dict(rf_freq_Hz=f,skin_depth_m=round(delta,3),rf_loss_dB_per_km=round(8.686*1000/delta),
        acoustic_power_note='low loss at 1 kHz but transducer+spreading ~ 10-40% end-to-end, limited by cavitation ~1 W/cm2: data yes, bulk power needs_sim',
        air_microwave_eff=[0.35,0.5,0.6][CASES.index(cs)],laser_eff=[0.15,0.25,0.35][CASES.index(cs)],
        cable_33kV_cost_usd_M_per_km=[1.5,1.0,0.6][CASES.index(cs)],cable_loss_pct_per_10km=[3,1.5,0.8][CASES.index(cs)])
R['S11_links']=s11
# S12 dispersing: steer sideways (lens), up (jet/spray), spread ('thinning/stretching')
s12={}
for cs in CASES:
    p=SC[cs]; a=green(p['a0'],4000,20); u=uamp(a,20); lm=lam(20,p['T'])
    lensD=lm; vol=np.pi*(lensD/2)**2*10*0.5
    s12[cs]=dict(jet_height_from_flow_m=round(u*u/(2*g),2),runup_at_wall_m=round(2*a,2),
        lift_whole_crest_10m_J_per_m='%.1e'%(rho*a*lm/np.pi*g*10),
        lens_diameter_km=round(lensD/1e3,1),lens_mound_volume_Mm3=round(vol/1e6),lens_cost_usd_B=round(vol*40/1e9,1),
        spread_amp_factor_2x=round(1/np.sqrt(2),3),spread_amp_factor_4x=0.5,
        note='steering moves energy to other coasts (Kamaishi side effect); up = spray/breaking, water falls back, only turbulence loss is real: share needs_sim (CFD)')
R['S12_dispersion']=s12
# S13 placement score
s13={'deep_4000m':dict(protect='none (structure would need 4 km height; floating bodies feel u~0.01-0.05 m/s)',harvest='none',survive='easy',verdict='NO'),
     'shelf_200m':dict(protect='only by mega-ridge; nature already reflects R~0.63 amplitude at a sharp shelf break',cost='~$0.9-3.5B per km (S6)',verdict='NO'),
     'mid_shelf_40m':dict(protect='possible submerged wide block, modest',cost='$0.1-0.4B/km',verdict='MAYBE for time-buying'),
     'bay_mouth_15_63m':dict(protect='proven (Kamaishi 13.7->8.0 m, +6-8 min)',cost='$0.06-0.8B/km',verdict='BEST'),
     'nearshore_5_20m_pillar_belt':dict(protect='friction belt cuts amplitude (S10) and storm waves; permeable for water/sea life',verdict='BEST second line'),
     'arrival_time_note':'near-field 10-30 min warning; far-field 4-15 h; inflatables need hours -> far-field only'}
R['S13_placement']=s13

# S2b Bragg spacing sweep (resonance shifts on bars) and submerged reef cost
for cs,p in SC.items():
    T=p['T']; lm=lam(20,T); out={}
    for N in (4,8,10):
        bestR=(0,None)
        for f in np.linspace(0.4,1.3,91):
            sp=f*lm/2; reg=[(20,0,0)]
            for i in range(N): reg+=[(10,0,sp/2),(20,0,sp/2)]
            reg[-1]=(20,0,0); Rr=tm(reg,T)[0]
            if Rr>bestR[0]: bestR=(Rr,sp)
        out[f'N{N}']=dict(R_max=round(bestR[0],3),energy_reflected=round(bestR[0]**2,3),spacing_km=round(bestR[1]/1e3,2),array_length_km=round(N*bestR[1]/1e3,1),volume_Mm3_per_km=round(N*10*bestR[1]/2*1000/1e6))
    R['S2_reflection'][cs]['bragg_tuned']=out
    R['S2_reflection'][cs]['reef_0.9h_1km_cost_usd_B_per_km']=round(18*1000*1000*UC[cs]/1e9,2)
# S10b fixed-geometry shape and depth comparison (D=10 m, s=30 m, height 0.8h, belt 2 km)
for cs in CASES:
    p=SC[cs]; d={}
    for hdep in (10,20):
        a=green(p['a0'],4000,hdep); U=uamp(a,hdep)
        for shape,Cd in SH.items():
            Rr,Ta,TE,Dd=tm([(hdep,0,0),(hdep,pillar_r(Cd,10,30,0.8,U),2000),(hdep,0,0)],p['T'])
            d[f'{hdep}m_{shape}']=dict(R=round(Rr,3),through=round(TE,3),dissipated=round(Dd,3),amp_behind=round(Ta,3))
        d[f'{hdep}m_linear_valid']=bool(a/hdep<0.3)
    R['S10_pillar_rows'][cs]['fixed_geometry_D10_s30_h0.8_belt2km']=d

json.dump(R,open('SIMS--RESULTS.json','w'),indent=1)
print(json.dumps({k:R[k] for k in ['S3_tsunami_harvest','S4_daily_wave','S5_survivability','S7_MHD_magnetic','S8_ionize_bonds_polarity','S9_active_antiphase','S11_links','S12_dispersion']},indent=0)[:9000])

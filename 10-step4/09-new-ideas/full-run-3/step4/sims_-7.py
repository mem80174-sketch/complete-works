"""- VEHICLE REQUIREMENTS for the ENGINE on the FRAME (shape only; no product named). Replaces the  shell-only mass ratio as the vehicle result
( stays recorded, marked superseded: shell-only dry mass is NOT the vehicle).
the (/): the FRAME and the ENGINES (ENGINE = whole unit, bell included). Everything else is PUBLIC filler, labeled PUBLIC, not the:
propellant class + LOX + O/F, payload reference, mission delta-v target, avionics / plumbing / TPS / legs.
The engine thrust, mass, Isp and internals are NOT in the words or filed text, so they are NOT invented here. Instead this model derives what the
engine would HAVE to meet on the frame (requirements), per case:
  ve_required_min = dv / ln(m0 / (m_frame + m_payload))   (absolute floor: engines + other filler weigh 0; real engines need more)
  (: NO budget at a PUBLIC propellant-class exhaust velocity is computed: that would use a public ve as if it were the engine's Isp.)
  liftoff thrust needed: > m0 g (T/W = 1 physics threshold), per engine for the 12 holes (one type, one size).
Closure itself stays needs_sim until the engine mass and Isp exist. E_out <= E_in. Nothing locked; every case kept."""
import math, statistics as st, json, hashlib
import sims_t4128u as S, sims_t4152u as S2
W=S.W; r4=S.r4; G0=S.G0; INCH=S.INCH
PAYLOAD_PUBLIC={'payload 0 t (frame + the engines only)':0.0,'payload 100 t (PUBLIC reference, low end of the public 100-150 t class)':1.0e5,'payload 150 t (PUBLIC reference, high end)':1.5e5}
DV_PUBLIC={'LEO 9.3 km/s incl. losses (PUBLIC, low)':9300.0,'LEO 9.7 km/s incl. losses (PUBLIC, high)':9700.0}
CF='/workspace/legal/09-new-ideas/full-run-/CASES--VEHICLE-REQUIREMENTS.json'
def vehicle_requirements_t4159u:
    F,un=S2._fuels; out={}; vreq=[]; total=0; thr=[]
    Hs=sorted(S.HISH.items,key=lambda x:x[1])
    for bk in S.BASES:
        w=S._grid(S.BASES[bk]); ob={}
        for hk,H in Hs:
            for vk,vw in S._variants(w,H,True).items:
                stp=S._steps(vw,max(S.HISH.values)); rows={}
                for n_in in stp:
                    t=n_in*INCH; Vo,Vi,Sa,Rr,Rm=S._wall_geo(vw,H,t)
                    for mk,(sig,E,rho_w) in S.WALL_MATS.items:
                        mf=(Vo-Vi)*rho_w
                        for fk,fv in F.items:
                            (of0,of1),(ve0,ve1),_=S2.CLASSES[fv['class']]; of=(of0+of1)/2
                            mp=S2._bulk(fv['fuel_density_kg_m3 (derived from the #319 table)'],of)*Vi
                            for pk,mpl in PAYLOAD_PUBLIC.items:
                                m0=mf+mp+mpl
                                sw=m0*G0/(2*math.pi*Rr*t); stands=(S.KNOCKDOWN*0.605*E*1e9*t/Rr>=sw) and t<=Rr/10
                                if not stands: continue
                                for dk,dv in DV_PUBLIC.items:
                                    vr=dv/math.log(m0/(mf+mpl))
                                    total+=1; vreq.append(vr); thr.append(m0*G0/12/1e6)
                                    rows.setdefault('%d in'%n_in,{}).setdefault(mk.split(' (')[0],{})['%s | %s | %s'%(fk.split(' \u2014')[0],pk.split(' (')[0],dk.split(' incl')[0])]=[
                                        round(vr/1e3,3),round(vr/G0),round(m0*G0/1e6,1),round(m0*G0/12/1e6,2)]
                ob['%s | %s'%(hk,vk.split(' (')[0])]=rows
        out[bk]=ob
    blob=json.dumps({'columns':['ve_required_min_km_s','Isp_required_min_s (= ve/g0)','liftoff_thrust_needed_MN (T/W=1)','per_engine_12_holes_MN'],'cases':out},separators=(',',':')).encode
    open(CF,'wb').write(blob)
    vreq.sort; thr.sort
    return W(round(vreq[0]/1e3,3),round(st.median(vreq)/1e3,3),round(vreq[-1]/1e3,3),'minimum exhaust velocity the ENGINE must reach on the frame, km/s (derived requirement; engines + other filler at 0 kg = absolute floor)',
      'REQUIREMENTS, not the engine specs (the thrust / mass / Isp are not in the words: needs_sim, not invented). Over %d standing cases (the outlines x 120-128 m x the diameters x the walls x the fuels with PUBLIC LOX/O-F x PUBLIC payload 0/100/150 t x PUBLIC LEO 9.3/9.7 km/s): '
      'the engine must reach at least %.2f / %.2f / %.2f km/s exhaust velocity (min / median / max; Isp %.0f / %.0f / %.0f s) even before its own mass; '
      'These are REQUIREMENTS on the frame, not the engine and not the vehicle; no PUBLIC propellant-class exhaust velocity is used as the engine Isp. Liftoff thrust needed per engine IF the 12 holes each carry one engine (T/W = 1 threshold; 6 large / 2 mid / 6 small layout also kept, not split here): %.1f to %.0f MN, median %.1f. Closure stays needs_sim until the engine mass and Isp exist. %s'%(
        total,vreq[0]/1e3,st.median(vreq)/1e3,vreq[-1]/1e3,vreq[0]/G0,st.median(vreq)/G0,vreq[-1]/G0,thr[0],thr[-1],st.median(thr),S2.SCOPE_T4149U),
      better='lower',derived=True,no_overunity=True,engine_word=S2.ENGINE_WORD,
      cases={'every_case_kept_in':CF,'sha256':hashlib.sha256(blob).hexdigest,'standing_cases':total},
      needs_sim_his_engine=['engine mass','engine thrust','engine Isp / exhaust velocity','engine internals'],
      public_filler=list(PAYLOAD_PUBLIC)+list(DV_PUBLIC)+['propellant class, LOX, O/F (PUBLIC)','avionics / plumbing / TPS / legs: inside the engine+filler budget (PUBLIC, for buyers to fit)'])
MODELS={'needs_vehicle_requirements_':vehicle_requirements_t4159u}
if __name__=='__main__':
    import time; t0=time.time; v=vehicle_requirements_t4159u; print(v['worst'],v['mid'],v['best'],round(time.time-t0,1),'s'); print(v['verdict'])
    json.dump({'when':time.strftime('%Y-%m-%d %H:%M %Z'),'results':{'needs_vehicle_requirements_':v}},open('/workspace/legal/09-new-ideas/full-run-/RESULTS--VEHICLE-ISOLATED.json','w'),indent=1)

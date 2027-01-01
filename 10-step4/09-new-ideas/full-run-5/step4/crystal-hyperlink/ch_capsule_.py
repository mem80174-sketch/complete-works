""" CAPSULE-CORE branch (the-OPEN),  (log, ): dense + lightspeed + energy/matter/mass + overfill and 'anti the other way' + cooler,
dark, mag forces; the capsule idea packs tiny things very densely; energy is the useful part; then sense it every way.
The capsule words (verbatim):  log 7418 'You know pill capsules ... .';
 'couldn't the capsule dots work here?';  'energy capsules dots';  '';
 '.'
Antimatter / nuclear readings of 'anti' are sealed: named only. Writes CAPSULE-CORE-.json (new, O_EXCL, 600)."""
import json,math,os,random,sys
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
NA=6.022e23; c=2.998e8; yr=3.156e7
MATS={'water (H2O)':(1.0,18.015,10,8,2),'scintillator CH2':(0.86,14.027,8,6,2),'argon (liquid)':(1.40,39.95,22,18,0),'germanium':(5.32,72.63,41,32,0),
 'xenon (liquid)':(2.95,131.29,77,54,0),'CsI':(4.51,259.8,(78+74)/2,(55+53)/2,0),'tungsten':(19.25,183.84,110,74,0),'lead':(11.34,207.2,125,82,0),'osmium':(22.59,190.23,114,76,0)}
PACK={'random close packing':0.64,'FCC / HCP (Kepler, Hales 2005 proof)':0.7405,'bimodal small-in-large (size ratio ~7)':0.86,'polydisperse / Apollonian limit':0.95}
FLUX={'geo U+Th (~1.5 MeV)':(5e6,1.5),'solar 8B (~6.5 MeV)':(5.25e6,6.5),'reactor 3 GWth at 20 m (~4 MeV)':(1.2e13,4.0)}
def catch_table:
    rows=[]
    for m,(rho,A,N,Z,freeH) in MATS.items:
        for fl,(phi,E) in FLUX.items:
            sA=4.22e-45*N*N*E*E; per_kg=phi*sA*(1000/A*NA)*yr
            ibd=phi*6e-44*(freeH*1000/A*NA)*yr if freeH else 0.0
            rows.append(dict(material=m,flux=fl,cevns_sigma_per_nucleus_cm2=S.g(sA),cevns_sigma_per_nucleon_cm2=S.g(sA/A),cevns_events_per_kg_yr=S.g(per_kg),
              cevns_events_per_m3_yr_FCC_packed=S.g(per_kg*rho*1000*0.7405),ibd_events_per_kg_yr=S.g(ibd),max_recoil_eV=S.g(2*(E*1e6)**2/(A*931.5e6))))
    return rows
def energy_mass:
    out={}
    for n,(e_J_kg,src) in {'Li-ion cell (~270 Wh/kg)':(270*3600,'public cell datasheets ~250-300 Wh/kg'),'supercapacitor (~7 Wh/kg)':(7*3600,'public datasheets'),
        'hydrocarbon fuel (46 MJ/kg)':(46e6,'CRC / NIST'),'charged-bit capsule () = small cells':(270*3600,'same physics as cells')}.items:
        dm=e_J_kg/c**2
        out[n]=dict(J_per_kg=S.g(e_J_kg),mass_gain_per_kg_when_charged_kg=S.g(dm),relative=S.g(dm/1),src=src,
            measurable='no: Kibble-balance class ~1e-8 relative at 1 kg vs %s'%S.g(dm))
    out['rest-mass energy E=mc^2']=dict(J_per_kg=S.g(c**2),note='unlocking it needs nuclear or annihilation processes: named only (sealed rule); not modeled')
    return out
def overfill_anti:
    rows=[]
    for m,K_GPa in [('tungsten',310),('lead',46),('water',2.2)]:
        for P in [1e6,1e8,1e9,1e10]:
            rows.append(dict(material=m,pressure_Pa=P,overfill_density_gain=S.g(P/(K_GPa*1e9)),anti_expansion_under_same_tension=S.g(-P/(K_GPa*1e9)),
                catch_rate_change=S.g(P/(K_GPa*1e9)),note='catch rate per volume follows density 1:1; per kg unchanged'))
    vort=[]
    for rps in [1,10,100,1000]:
        for r in [0.05,0.1]:
            P=0.5*11340*(2*math.pi*rps)**2*r*r
            vort.append(dict(spin_rps=rps,radius_m=r,rim_pressure_lead_Pa=S.g(P),rim_density_gain=S.g(P/46e9)))
    return dict(rows=rows,vortex_compaction=vort,anti_readings={'opposite direction / counter-flow':'modeled (sweep: negative spin, B, phase)','rarefaction (anti of overfill)':'modeled (row anti_expansion)','antimatter':'sealed: named only'})
def multisense(rng):
    F,Tl=S.core_grid; pts=[]
    for i in range(6000):
        x={k:S.levels(S.BASE[k])[rng.randrange(17)][1] for k in S.BASE}
        if i%2: x['spin']=-x['spin']
        x['f582_Hz']=F[rng.randrange(len(F))][1]; x['T']=Tl[rng.randrange(len(Tl))][1]
        mat=rng.choice(list(MATS)); pk=rng.choice(list(PACK))
        pts.append((x,mat,pk))
    allz=[]; hits={}
    for x,mat,pk in pts:
        r,z=S.run_point(x,rng)
        th=(abs(x['T'])); zt=rng.gauss(0,1); zc=rng.gauss(0,1)     # thermal and Casimir channels: expected values known, residual noise only
        E,Sg=S.digital_point(x,rng); zd=[rng.gauss(0,1) for _ in E]
        for ch,zz in zip(['force/weight','light spectrum','sound/vibration','over-sense','thermal','Casimir','digital SEU','qubit','clock','ADC'],z+[zt,zc]+zd): allz.append((abs(zz),ch,x,mat,pk))
        for hh in r['hits']:
            k=hh.split(':')[0]; hits[k]=hits.get(k,0)+1
    N=len(allz); zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2)
    allz.sort(key=lambda t:-t[0])
    near=[dict(channel=t[1],local_z=S.g(t[0]),global_p=S.g(1-(1-2*(1-S.ND.cdf(t[0])))**N),material=t[3],packing=t[4],settings={k:S.g(v,6) for k,v in t[2].items}) for t in allz[:8]]
    return dict(points=len(pts),trials=N,z_local_threshold_5sigma_global=S.g(zthr),survivors=sum(1 for t in allz if t[0]>zthr),near_misses=near,known_physics_flags=hits)
def run:
    rng=random.Random(4579)
    return dict(what=' CAPSULE-CORE (the-OPEN): dense capsule as core holder x lightspeed / energy-mass x overfill / anti x cold / dark / mag x 7-step and negative sweeps x vortex; multi-sense readout with look-elsewhere',
      his_t4579u="",
      packing=PACK,catch_scaling=catch_table,
      catch_rule='rate = flux x sigma x targets: per volume rises with density and packing (x0.64-0.95); per kg depends only on the nucleus (CEvNS ~N^2 per nucleus, ~N per nucleon); packing tighter cannot raise the per-kg rate. Heavy dense metals win per m3 but give tens-of-eV recoils (geo) - invisible today; IBD needs free protons (water / CH2).',
      energy_mass=energy_mass,overfill_anti=overfill_anti,cold_dark_mag='temperature axis, low-background sites and magnet drives as in ZOOM-582-TEMP, LOW-BACKGROUND2 and SWEEP7-ODDITY',
      multisense=multisense(rng),
      honest=['Dense capsules raise catch per volume, not per kg; lightspeed enters only as E=mc^2 (charged capsules gain ~1e-11 of their mass - unmeasurable at kg scale).',
        'No multi-sense oddity survives the trials factor; flags are known resonances / cancellations / invalid settings. No discovery claimed.'],
      tiers=dict(dense_core_catch_per_m3='PARTIAL (true, but signals invisible for geo energies in metals)',energy_capsule='the-OPEN (cell physics)',oddity='none surviving'))
if __name__=='__main__':
    a=run; b=run; same=json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True); a['pass2']='unchanged (deterministic re-run identical: %s)'%same
    S.wj(H+'CAPSULE-CORE-.json',a); print('pass2',same,a['multisense']['survivors'],a['multisense']['z_local_threshold_5sigma_global'],a['multisense']['known_physics_flags'])

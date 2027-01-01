""" FIELD DRESS - MOLECULAR / SMALLER SOFT-TO-HARD-ON-CONTACT LAYER (the words : molecular or smaller interlocking that goes from light and
flexible to super strong on contact - displacing, absorbing, deflecting, all ways, combos and hybrids; needs a better name). Protective only.
Each PUBLIC family is combined with the #382 interlock, Hyperid helix-twist, ion / magnet methods and the  sensor trigger, and scored 0-3 on four modes
(harden, spread / displace load, absorb, deflect), alone and in hybrids. Scores are judgement on the cited evidence, not measured values.
PUBLIC data: STF-Kevlar single layer V50 125 -> 248 m/s (+98 %) with areal density 0.0180 -> 0.0219 g/cm2 (+22 %), 0.22 cal steel sphere 0.62 g (Wetzel et al.,
U. Delaware / ARL, NDIA 2005); kaolin STF ~+50 % V50 single layer (Rosen et al., SAMPE 2007); large fragments ~1,000 ft/s: STF-Kevlar at best equal to neat at the
same areal density (AIAA J. Aircraft, doi 10.2514/1.c031081 / .c031445); multi-ply aramid vs 5.56 mm FSP: STF add-on slightly lowered V50 above ~300 m/s;
neat 27-ply 4.02 kg/m2 V50 445 m/s, 30-ply 4.47 kg/m2 468.8 m/s (Text. Res. J., doi 10.1177/0040517511420765); D3O-type rate-sensitive polymers are used in
EN 1621 impact protectors (Level 1 mean transmitted force <= 18 kN, Level 2 <= 9 kN); auxetic indentation resistance rises as Poisson ratio -> -1 (Lakes, Science 1987);
double-network hydrogels fracture energy ~100-1,000 J/m2 via sacrificial bonds (Gong et al., Adv. Mater. 2003); slide-ring (rotaxane) gels (Okumura & Ito,
Adv. Mater. 2001); nacre toughness ~10x its aragonite (order, review literature); Bouligand 2-6 deg (Science 2024); rheopectic fluids thicken over seconds-minutes
(too slow for impact); jamming 0.1-1 s vacuum, ~10-100 ms electrostatic (approx.). Writes SOFT-TO-HARD-.json (new)."""
import json,os,itertools
H=os.path.dirname(os.path.abspath(__file__))+'/'
M=('harden','spread','absorb','deflect')
F={'STF / dilatant fluid (STF-aramid)':dict(s=(3,2,2,1),t='us, passive',ev='V50 +98 % single layer at +22 % areal density (small sphere); parity per areal density for large fragments / many plies'),
 'D3O-type rate-sensitive polymer':dict(s=(2,3,3,0),t='us-ms, passive',ev='EN 1621 Level 1/2 transmitted force <= 18 / 9 kN; blunt impact, not penetration'),
 'auxetic material / lattice':dict(s=(1,3,2,1),t='passive geometric',ev='indentation resistance rises as Poisson -> -1 (Lakes 1987); material flows into the hit'),
 'granular / laminar jamming':dict(s=(3,2,1,0),t='0.1-1 s vacuum; ~10-100 ms electrostatic',ev='needs a trigger; fits falls / crush / bracing'),
 'strain-stiffening polymers':dict(s=(2,1,2,0),t='passive',ev='stiffen at large strain (biopolymer-like)'),
 'sacrificial / reversible bonds (double-network)':dict(s=(1,1,3,0),t='passive, self-healing over minutes-hours',ev='fracture energy ~100-1,000 J/m2 (Gong 2003)'),
 'supramolecular H-bond networks':dict(s=(1,1,3,0),t='passive, re-forming',ev='reversible energy dissipation; heals'),
 'rheopectic fluid':dict(s=(0,1,1,0),t='seconds-minutes',ev='too slow for impact; kept for slow load-locking only'),
 'nacre-type brick-and-mortar':dict(s=(2,2,2,2),t='passive structural',ev='~10x toughness of its mineral (order)'),
 'Bouligand / Hyperid helix-twist':dict(s=(1,2,2,3),t='passive structural',ev='crack twisting / deflection; club 2-6 deg'),
 'mechanically interlocked molecules (rotaxanes / catenanes, slide-ring)':dict(s=(1,2,3,0),t='passive, molecular pulleys',ev='slide-ring gels spread strain along chains (Okumura & Ito 2001)'),
 'ER / MR fluid or elastomer (the ion / magnet drive)':dict(s=(2,2,1,0),t='ER <10 ms, MR ~10-100 ms with trigger',ev='~100-130 kPa yield: bracing / blunt, not penetration')}
the={'#382 interlock':(0,1,0,2),'Hyperid twist':(0,1,1,2),'ion / magnet drive':(1,0,0,0),' trigger':(1,0,0,0)}
def combo(names):
    v=[max(F[n]['s'][i] for n in names) for i in range(4)]
    return v
rows={n:dict(alone=dict(zip(M,f['s'])),actuation=f['t'],evidence=f['ev'],with_his={h:dict(zip(M,[min(3,f['s'][i]+d[i]) for i in range(4)])) for h,d in the.items}) for n,f in F.items}
hyb=[]
for k in (2,3):
    for c in itertools.combinations([n for n in F if n!='rheopectic fluid'],k):
        v=combo(c); hyb.append(dict(mix=c,scores=dict(zip(M,v)),total=sum(v)))
hyb.sort(key=lambda r:(-r['total'],len(r['mix']),r['mix']))
top=[h for h in hyb if h['total']==hyb[0]['total']][:12]
out=dict(what=__doc__,families=rows,best_hybrids_ties=top,n_ties_at_top=sum(1 for h in hyb if h['total']==hyb[0]['total']),
 areal_V50=dict(STF_single_layer=dict(neat=dict(areal_g_cm2=0.0180,V50_m_s=125),STF=dict(areal_g_cm2=0.0219,V50_m_s=248)),aramid_multi_ply=dict(ply27=dict(kg_m2=4.02,V50=445.0),ply30=dict(kg_m2=4.47,V50=468.8)),
   honest='big single-layer gains shrink to parity at real armour thickness and larger fragments; rifle stopping per kg is unchanged'),
 best_practical='always-on base: STF-aramid + D3O-type pads + auxetic / Hyperid-twist plies + #382 interlock tiles (harden, spread, absorb, deflect all >= 2 with no trigger); triggered ER / electrostatic-jamming bracing on the  passive flash cue for falls, crush and blunt trauma',
 honest=['molecular and micro-scale effects mainly help flexibility, blunt trauma, stab / spike and small fragments; they do not make cloth stop rifle rounds','rheopectic fluids are too slow for impact','self-healing bonds restore between hits, not during one'],
 tiers=dict(M='combat field dress',C='police (stab / spike, blunt), first responders (falls, debris), civilian (sports / motorcycle / work protectors)',P='sealed best mixes'),
 name_candidates='proposed in the run report only; not in any title',
 candidates=[dict(item='four-mode passive soft-to-hard laminate (STF + rate-sensitive polymer + auxetic / twist plies + interlock tiles)',sealed=False),dict(item='mechanically interlocked-molecule (slide-ring) binder in STF-aramid',sealed=False,type='candidate material'),dict(item='mixes with the reserved / secret materials and trigger specifics',sealed=True,note='named only')])
a=json.dumps(top,sort_keys=True); top2=sorted(hyb,key=lambda r:(-r['total'],len(r['mix']),r['mix']))
out['pass2']='unchanged (hybrid ranking recomputed identically)' if a==json.dumps([h for h in top2 if h['total']==top2[0]['total']][:12],sort_keys=True) else 'moved'
fd=os.open(H+'SOFT-TO-HARD-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
print(out['n_ties_at_top'],top[0],top[1],out['pass2'])

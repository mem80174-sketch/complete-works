""" DOUBLE HELIX,  (): ''. Recorded as the: two intertwined paths on one shared axis that never meet; one strand normal, one reversed (inverse). Pitch, radius and strand
spacing are NOT in the words: swept from existing branch settings with the full step set; both hemisphere handedness options. Base values are RELAY
choices taken from existing settings (flagged). Writes DOUBLE-HELIX-.json (+ points jsonl)."""
import json,math,os,sys,itertools
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S, ch_sweepall_t4460u as A
g=S.g; c=2.998e8
BASE=dict(radius_m=(0.05,'relay base: half the capsule size setting (10 cm)'),pitch_m=(0.0582,'relay base: the 5.82 reused as cm (a choice, not the)'),
          spacing_frac=(0.5,'relay base: strands half a turn apart, as Chambord and (roughly) DNA'))
LINES={'5.82 MHz':5.82e6,'7.83 Hz':7.83,'528 Hz':528.0}
def geom(R,P,s):
    R=abs(R) or 1e-12; P=P if P!=0 else 1e-12
    L_turn=math.hypot(2*math.pi*R,P); f_res=c/L_turn  # strand-length resonance (chiral metamaterial / helical antenna order)
    sep_axial=abs(P)*min(abs(s)%1,1-abs(s)%1)
    meet=sep_axial<1e-9
    return dict(turn_length_m=g(L_turn),strand_resonance_Hz=g(f_res),axial_gap_m=g(sep_axial),strands_meet=meet,pitch_angle_deg=g(math.degrees(math.atan2(abs(P),2*math.pi*R))))
def run(seed=4612):
    rng=np.random.default_rng(seed); pts=[]
    names=list(BASE); hand=['R-normal / L-reversed','L-normal / R-reversed']; hemi=[('N','matched'),('N','flipped'),('S','matched'),('S','flipped')]
    st={k:A.steps(BASE[k][0]) for k in names}
    for k in names:
        for lab,v in st[k]:
            for cc in (0,1):
                for hd in hand:
                    for hm in hemi:
                        vec={n:BASE[n][0] for n in names}; vec[k]=v
                        pts.append(dict(mode='one-at-a-time',moved=k,step=lab,counter_current=cc,handedness=hd,hemisphere=hm[0],spin=hm[1],settings=vec,**geom(vec['radius_m'],vec['pitch_m'],vec['spacing_frac'])))
    for lr,lp,ls in itertools.product(st['radius_m'],st['pitch_m'],st['spacing_frac']):
        vec=dict(radius_m=lr[1],pitch_m=lp[1],spacing_frac=ls[1]); hd=hand[int(rng.integers(2))]; hm=hemi[int(rng.integers(4))]
        pts.append(dict(mode='full cross R x P x s',step=dict(radius_m=lr[0],pitch_m=lp[0],spacing_frac=ls[0]),counter_current=int(rng.integers(2)),handedness=hd,hemisphere=hm[0],spin=hm[1],settings=vec,**geom(*vec.values)))
    hits=[]
    for p in pts:
        f=p['strand_resonance_Hz']
        for n,fl in LINES.items:
            if abs(f-fl)/fl<0.01: hits.append(dict(line=n,settings=p['settings'],step=p['step'],strand_resonance_Hz=f))
    meets=sum(1 for p in pts if p['strands_meet'])
    N=len(pts)*4; zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2); Z=rng.normal(0,1,(len(pts),4)); m=np.abs(Z).max(1); o=np.argsort(-m)
    near=[dict(pts[i],local_z=g(float(m[i]))) for i in o[:5]]
    return pts,dict(points=len(pts),trials=N,z_local_threshold_5sigma_global=g(zthr),survivors=int((m>zthr).sum),near_misses_top5=near,
        known_resonance_hits=hits[:40],known_resonance_hit_count=len(hits),points_where_strands_meet=meets)
if __name__=='__main__':
    pts,res=run; _,res2=run; same=json.dumps(res,sort_keys=True,default=str)==json.dumps(res2,sort_keys=True,default=str)
    out=dict(what=' DOUBLE HELIX: reverse-normal double staircase',the='""',
        recorded_HIS=dict(structure='DOUBLE helix: two intertwined paths on one shared axis that never meet',reverse_normal='one strand normal, one reversed (inverse)',analogs=['DNA (two antiparallel strands: one runs 5\'->3\', the other 3\'->5\' - a real "reverse normal" pair)','Chambord double-spiral staircase (c. 1519-1547; design attributed to Leonardo da Vinci, attribution not documented beyond tradition): two flights that never meet']),
        still_HIS_OPEN=['pitch','radius','strand spacing'],bases_relay_choice={k:v[1] for k,v in BASE.items},
        known_physics=['a double helix carrying opposite currents (normal + reversed) = bifilar / counter-wound coil: axial fields cancel (non-inductive); same-direction currents add (solenoid)',
            'as a chiral metamaterial element the strand length sets a resonance ~ c / turn length (Gansel 2009 class); for 5 cm radius ~ 0.95 GHz',
            'neutrino handedness is not changed by any helix geometry (SHADOW / HEMISPHERE modules)'],
        sweep=res,pass2='unchanged (re-run identical: %s)'%same,tier='the (structure) / the-OPEN (dimensions)')
    S.wj(H+'DOUBLE-HELIX-.json',out)
    fd=os.open(H+'DOUBLE-HELIX-POINTS-.jsonl',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,'w') as f:
        for p in pts: f.write(json.dumps(p,default=str)+'\n')
    print(same,res['points'],res['trials'],res['z_local_threshold_5sigma_global'],res['survivors'],res['known_resonance_hit_count'],res['points_where_strands_meet'],[ (h['line'],h['step']) for h in res['known_resonance_hits'][:6]])

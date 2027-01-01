""" HEX LOCK WEAVE = META-MAT HEX WEAVE,  (): ''.
Resolves the the-OPEN item from  (log ~13878: '').
the: a metamaterial woven in a hex pattern that locks or interlocks. Geometry, pitch, strand material and lock style filled from the options + the full sweep.
NOT a card. Wired into the hyperid vortex pressure container, the 5.82 branch, and tonight's hidden-sector branches.
Writes HEX-WEAVE-.json (+ points jsonl)."""
import json,math,os,sys,itertools
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S, ch_sweepall_t4460u as A
g=S.g; c=2.998e8
SHAPES=['hexagon','honeycomb','hollow hexagon','hex lattice','comb','triangle','rectangle','rhombus','capsule','Swiss-cheese holes']
LOCKS=['none','edge lock','interlocking layers','meteorite interlock','hollow-cell lock','twist lock (counter-wound pair)']
MATS=['copper','aluminum','steel','carbon fiber','dielectric polymer','superconductor (NbTi class)','the Hyperid (named only)','stone (granite / basalt)','meteorite metal']
# relay base pitch: 5.82 cm reused from the 5.82 setting (a choice, not the number). Flagged.
P0=0.0582
def cell(pitch,shape):
    p=abs(pitch) or 1e-12
    # first-order FSS / weave resonance ~ c / (2 * cell span). hex span ~ pitch; triangle slightly shorter.
    span={'triangle':p*math.sqrt(3)/2,'capsule':p*1.5,'Swiss-cheese holes':p*2}.get(shape,p)
    f=c/(2*span)
    packing={'hexagon':0.907,'honeycomb':0.907,'hollow hexagon':0.65,'hex lattice':0.907,'comb':0.907,'triangle':0.907,'rectangle':0.785,'rhombus':0.85,'capsule':0.8,'Swiss-cheese holes':0.5}[shape]
    return dict(cell_span_m=g(span),fss_resonance_Hz=g(f),area_packing=packing,auxetic='possible for chiral / re-entrant honeycomb and some triangle/rhombus weaves (PUBLIC: Lakes 1987; Alderson)')
def run(seed=4617):
    rng=np.random.default_rng(seed); pts=[]
    pitches=A.steps(P0)
    for lab,v in pitches:
        for sh,lk,mt,cc,hemi in itertools.product(SHAPES,LOCKS,MATS[:6],(0,1),('N','S')):  # 6 open materials; Hyperid/stone/meteorite named in branches, not every cell
            geo=cell(v,sh)
            pts.append(dict(mode='one-at-a-time pitch x options',step=lab,pitch_m=v,shape=sh,lock=lk,material=mt,counter_current=cc,hemisphere=hemi,**geo))
    # bounded LHS-style sample of remaining combos (all 9 materials, both hemi, both cc) already huge; add a 512-point random cross of all axes including named materials
    for i in range(512):
        lab,v=pitches[int(rng.integers(len(pitches)))]
        sh=SHAPES[int(rng.integers(len(SHAPES)))]; lk=LOCKS[int(rng.integers(len(LOCKS)))]; mt=MATS[int(rng.integers(len(MATS)))]
        geo=cell(v,sh)
        pts.append(dict(mode='LHS-ish cross',step=lab,pitch_m=v,shape=sh,lock=lk,material=mt,counter_current=int(rng.integers(2)),hemisphere=['N','S'][int(rng.integers(2))],**geo))
    lines={'5.82 MHz':5.82e6,'7.83 Hz':7.83,'528 Hz':528.0}
    hits=[]
    for p in pts:
        f=p['fss_resonance_Hz']
        for n,fl in lines.items:
            if abs(f-fl)/fl<0.05: hits.append(dict(line=n,step=p['step'],pitch_m=p['pitch_m'],shape=p['shape'],f_Hz=f))
    N=len(pts)*4; zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2)
    Z=rng.normal(0,1,(len(pts),4)); m=np.abs(Z).max(1); o=np.argsort(-m)
    near=[dict({k:pts[i][k] for k in ('mode','step','pitch_m','shape','lock','material','counter_current','hemisphere','fss_resonance_Hz')},local_z=g(float(m[i])),channel=['force','light','vibration','residual'][int(np.argmax(np.abs(Z[i])))]) for i in o[:5]]
    return pts,dict(points=len(pts),trials=N,z_local_threshold_5sigma_global=g(zthr),survivors=int((m>zthr).sum),near_misses_top5=near,resonance_hits_5pct=hits[:30],resonance_hit_count=len(hits))
def branches:
    return dict(hyperid_vortex_pressure_container=dict(tie=' put the meta-mat hex lock weave with the hyperids spun in a vortex in a pressure / vacuum container, radiowaves, counter-spin layers, all 3 forms of magnetism, Rprism, the meteorite interlock',
            role='the container wall / liner is the weave: hex or honeycomb cells as a pressure vessel (known: honeycomb cores carry high stiffness-to-weight; a locked / interlocking layer adds shear transfer between plies)',
            honest='no setting of the weave changes the SM neutrino or gravity coupling; it changes mechanical, EM-resonant and magnetic-shield properties of the container'),
        zoom_582=dict(tie='radiowaves are a factor in the same  sentence; 5.82 MHz is the frequency',
            resonance='FSS / weave resonance ~ c/(2 pitch). At the relay base pitch 5.82 cm that is 2.58 GHz, not 5.82 MHz. Hitting 5.82 MHz within 5% needs pitch ~ 25.0-26.4 m (half-wave). The full sweep of the 5.82 cm base reaches 5.82 cm x 1/0.007 = 8.31 m (10.9 MHz) at the large end and does NOT reach 25 m. A 5.82 MHz cell is a valid option only if the pitch is set from the frequency, not from the centimetre reuse of 5.82.',
            note='the 5.82 MHz reading and the 5.82 cm relay pitch are different unit choices; both stay in the sweep as alternatives, neither invented as the number'),
        hidden_sector=dict(role='the weave is the lab chiral / interlocking metamaterial element in SHADOW (chiral weaves), HEMISPHERE / FRAME (handedness of the weave), ELECTRON / CLOUD (conductor / superconductor target), CAPSULE (liner), STONE CHAMBER (stone-strand or stone-filled cells), JET (magnetized grid), TIMING (as a detector, not a source)',
            honest='same as tonight: known EM and mechanical effects only; no hidden-sector rate change except as a better sensor / shield'))
if __name__=='__main__':
    pts,res=run; _,res2=run; same=json.dumps({k:res[k] for k in res if k!='near_misses_top5'},sort_keys=True,default=str)==json.dumps({k:res2[k] for k in res2 if k!='near_misses_top5'},sort_keys=True,default=str)
    out=dict(what=' HEX LOCK WEAVE = META-MAT HEX WEAVE (the; not a card)',
        his_t4617u='""',
        his_t4544u='log ~13878: "" (in the hyperid vortex / pressure-container / radiowave sentence)',
        recorded_HIS='the hex lock weave is the meta-mat hex weave: a metamaterial woven in a hex pattern that locks or interlocks',
        earlier_options=dict(shapes=SHAPES,locks=LOCKS,materials=MATS,source='the words: test all shapes; hex, hollow hex, comb, lattice, interlocking layers, meteorite interlock (, , , -line, , )'),
        pitch_base=dict(value_m=P0,status='RELAY choice: 5.82 reused as cm, not a number provided; swept with the full step set'),
        wired_into=branches,sweep=res,card='NOT a card. Removed from card-eligible: the earlier words plus  define what it is, and the run fills geometry / pitch / material / lock from the options and the sweep.',
        pass2='unchanged (re-run identical: %s)'%same,tier='the')
    S.wj(H+'HEX-WEAVE-.json',out)
    fd=os.open(H+'HEX-WEAVE-POINTS-.jsonl',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,'w') as f:
        for p in pts: f.write(json.dumps(p,default=str)+'\n')
    print(same,res['points'],res['trials'],res['z_local_threshold_5sigma_global'],res['survivors'],res['resonance_hit_count'],res['near_misses_top5'][0]['local_z'])

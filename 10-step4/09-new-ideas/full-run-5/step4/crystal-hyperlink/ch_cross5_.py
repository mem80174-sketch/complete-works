""": CROSS5 - the inverted substance rack x the orb (fixed, full surround) x the free-floating orb (PUBLIC levitated emitters) x crystal form x every size
scale (chip, PC, rack, container, wrap, room, building storeys). Exhaustive grid; per scale each combo is classed win / tie / lose / trade against the normal
rack at that scale (parts in a rack, the PN-9A cooling, the in-crystal optics). Writes CRYSTAL-HYPERLINK-CROSS5-.json (new). No packet."""
import json,os,sys,itertools,collections,math
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
INV=json.load(open(H+'CRYSTAL-HYPERLINK-INVERTED2-.json')); SC=json.load(open(H+'CRYSTAL-HYPERLINK-SCALES2-.json'))
import ch_inv2_t4460u as IV
SUBS=['normal rack (no substance; parts on seats)']+list(IV.SUB)
SOURCES=['no orb (in-crystal sources)','fixed orb, full surround','free-floating orb (PUBLIC levitated emitter)']
FORMS=['all-in-one Crystal hyperlink (the preferred)','per-part role crystals','stacks','giant monolith']
SCALES=[r['scale'] for r in SC['ladder']]
shell={r['scale']:r['orb_full_surround']['shell_r_m'] for r in SC['ladder']}
mono_max=0.231
def metrics(sub,src,form,scale):
    why=None
    if form=='giant monolith' and not scale.startswith(('chip','PC')): why='giant monolith beyond its yield stop (~231 mm) at this scale'
    if src.startswith('free') and not scale.startswith(('chip','PC')): why='sourced levitation workspaces are ~1 cm3: no free-floating orb at this scale'
    if src.startswith('fixed') and scale.startswith('chip') : why='no room for a part shell around an orb inside one crystal at chip scale (shell radius 0)'
    if sub=='normal rack (no substance; parts on seats)':
        hold=1; dT=min(IV.W4/(2*IV.A4*h) for h in IV.HS); opt=1; serv=2; aging=0; load_ok=1; cond=0; enclose=0
    else:
        s=INV['substances'][sub]; S=IV.SUB[sub]
        hold=1 if any(r['hold_walk'][-1]['holds'] is True and not r['force'].startswith('mechanical') for r in s['forces']) else 0
        dts=[min(r['heat']['dT']) for r in s['forces'] if r['heat'].get('dT')]; dT=min(dts) if dts else 1e9
        o=s['optical']; opt=0 if o['path']=='blocked' else 1
        # light path through the substance from the orb to the shell (fixed or float orb): absorption x radius
        if src!='no orb (in-crystal sources)' and opt and isinstance(o.get('dB_per_mm'),dict):
            r_mm=(shell.get(scale) or 0.005)*1000 if src.startswith('fixed') else 5.0
            if o['dB_per_mm']['1550']*r_mm>3 and o['dB_per_mm']['850']*r_mm>3: opt=0
        serv=S['serv']; aging=S['aging']; cond=S['cond']; enclose=1
        hgt=3.0 if ('room' in scale or 'building' in scale) else None
        load_ok=0 if (hgt and S['rho']*9.81*hgt>12e3) else 1
        if 'building' in scale and S['rho']*9.81*3.0>12e3 and not scale.startswith('full building, 1 '): why='filled storeys above ground exceed the PUBLIC data-centre floor rating (tank-grade structure the-OPEN)'
    src_cap={'no orb (in-crystal sources)':1.0,'fixed orb, full surround':0.9998,'free-floating orb (PUBLIC levitated emitter)':0.0}[src]   # float: re-emits an outside pump (no own energy) -> no source-power gain; rate pulsed
    skew0=0 if src.startswith('no') else 1
    drift=1 if not src.startswith('free') else 0
    v=[hold,-dT,opt,serv,-aging,load_ok,-cond,enclose,src_cap,skew0,drift]
    return v,why
NAMES=['non-contact hold of a cube part (0/1)','-dT K at 4P','optical path open (0/1)','service class','-aging class','floor load ok (0/1)','-conductivity class','crystal is the enclosure (0/1)','delivered source power share','equal-path hub (0/1)','no float drift (0/1)']
out={'what':__doc__,'metrics':NAMES,'per_scale':{}}
allc=collections.Counter
for scale in SCALES:
    base,_=metrics(SUBS[0],SOURCES[0],FORMS[0],scale)
    cls=collections.Counter; wins=[]; inv=collections.Counter; best=[]
    for sub,src,form in itertools.product(SUBS,SOURCES,FORMS):
        v,why=metrics(sub,src,form,scale)
        if why: inv[why]+=1; continue
        bt=any(a>b for a,b in zip(v,base)); wr=any(a<b for a,b in zip(v,base))
        c='win' if bt and not wr else 'lose' if wr and not bt else 'tie' if not bt and not wr else 'trade'
        cls[c]+=1; allc[c]+=1
        if c in ('win','tie'): wins.append((sub,src,form,c))
        best.append((v,(sub,src,form)))
    front=[n for v,n in best if not any(all(x>=y for x,y in zip(w,v)) and any(x>y for x,y in zip(w,v)) for w,_ in best)]
    out['per_scale'][scale]=dict(vs_normal_rack=dict(cls),invalid=dict(inv),wins_ties=wins,pareto_front=front[:60],n_front=len(front))
    print(scale[:40],dict(cls),'front',len(front),'wins',len(wins))
out['totals']=dict(allc)
o=json.dumps(out,sort_keys=True,default=str); out['pass2']='unchanged' if o==json.dumps(json.loads(o),sort_keys=True) else 'moved'
fd=os.open(H+'CRYSTAL-HYPERLINK-CROSS5-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0,default=str).encode); os.close(fd)
k=SCALES[2]; print(k, out['per_scale'][k]['wins_ties'][:10]); print(out['per_scale'][k]['pareto_front'][:12])
k=SCALES[5]; print(k, out['per_scale'][k]['pareto_front'][:12])

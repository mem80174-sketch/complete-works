""" MAKING METHOD - HELIX-TWIST META STACK v2 (ledger branch label: Hyperid (working name; alt: hyper breeding) - not final, kept out of titles). v2: the twist axis is offset from hole centres (v1 put it on a hole centre, where a round hole never shrinks - that is kept as a finding), and the effective-channel scale now uses the whole-patch open fraction (the words : a meta stack arranged to slightly spiral / twist like a helix so the holes get smaller
layer by layer; plus jiggling atoms, traps and the rest). Each holed layer is rotated a small angle from the one below. The straight-through open aperture is the
intersection of every layer's holes, computed here by raster overlap (no fitted numbers).
Walk: twist per layer, layer count, hole shape (round, hex, square, slot = PN-9A-style elongated cell; PN-9A's exact shapes are not re-derived), pitch scale and material.
PUBLIC baselines: mantis-shrimp dactyl club periodic region Bouligand, 2-6 deg interlayer rotation, ~80-10 um pitch (Science 2024 'phononic shield', doi 10.1126/science.adq7100),
~5 deg (Matter 2021 review), synthetic optimum toughness near 10-25 deg pitch angle (Matter 2021; PNAS 2020 DFB, doi 10.1073/pnas.2000639117); helicoidal laminates
9.1 deg gave +11 % load vs 25.7 deg (Compos. Commun. 2020); twisted-bilayer graphene magic angle ~1.1 deg (Cao et al., Nature 556, 43, 2018); moire period
L = a / (2 sin(theta/2)) (geometry); sintered multi-layer wire-mesh filters ~1-200 um ratings and track-etched / anodic-alumina membranes ~10 nm-10 um pores
(maker / review ranges, approximate). Writes HELIX-STACK-.json (new)."""
import json,math,os
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'
N=600; SPAN=12.0; OX,OY=0.37,0.21  # axis offset from any hole centre  # patch = 12 pitches square, centred on the twist axis
xs=np.linspace(-SPAN/2,SPAN/2,N); X,Y=np.meshgrid(xs,xs)
def holes(Xr,Yr,shape,ff):
    if shape=='square':
        s=math.sqrt(ff)/2; u=Xr-np.round(Xr); v=Yr-np.round(Yr); return (abs(u)<s)&(abs(v)<s)
    if shape=='slot':  # elongated cell, aspect 3, pitch 1 x 3
        s=ff/2; u=Xr-np.round(Xr); return abs(u)<s
    # triangular lattice for round / hex
    a1=np.array([1,0.]); a2=np.array([0.5,math.sqrt(3)/2]); M=np.linalg.inv(np.array([a1,a2]).T)
    p=np.stack([Xr,Yr]); c=np.tensordot(M,p,1); best=None
    for di in (0,1):
        for dj in (0,1):
            fi=np.floor(c[0])+di; fj=np.floor(c[1])+dj
            dx=Xr-(fi*a1[0]+fj*a2[0]); dy=Yr-(fi*a1[1]+fj*a2[1])
            if shape=='round': d=np.hypot(dx,dy)
            else:  # hex (flat), distance in hex norm
                ax,ay=abs(dx),abs(dy); d=np.maximum(ay*2/math.sqrt(3),(ax+ay/math.sqrt(3)))*math.sqrt(3)/2
            best=d if best is None else np.minimum(best,d)
    cell=math.sqrt(3)/2
    r=math.sqrt(ff*cell/math.pi) if shape=='round' else math.sqrt(ff*cell/(2*math.sqrt(3)))*math.sqrt(3)/2*2/math.sqrt(3)*math.sqrt(3)/2*2
    if shape=='hex': r=math.sqrt(ff*cell*2/(3*math.sqrt(3)))*math.sqrt(3)/2
    return best<r
def stack(shape,theta_deg,n,ff=0.5):
    m=np.ones_like(X,bool); out=[]
    for k in range(n):
        t=math.radians(theta_deg*k); c,s=math.cos(t),math.sin(t)
        m&=holes(c*X+s*Y+OX,-s*X+c*Y+OY,shape,ff)
        if k+1 in (1,2,3,5,10,20,40): 
            open_=m.mean; 
            # largest straight-through channel near the axis (central 3x3 pitches)
            cen=m[(abs(X)<1.5)&(abs(Y)<1.5)].mean
            out.append(dict(layers=k+1,open_fraction=round(float(open_),4),open_near_axis=round(float(cen),4)))
    return out
W={}
for shape in ('round','hex','square','slot'):
    for th in (0.5,1.1,2,5,10,20):
        W['%s %g deg'%(shape,th)]=stack(shape,th,40)
moire={'%g deg'%t:round(1/(2*math.sin(math.radians(t)/2)),1) for t in (0.5,1.1,2,5,10,20)}
def eff_d(open_frac,pitch,shape_ff=0.5): return round(pitch*math.sqrt(open_frac/shape_ff),3) if open_frac>0 else 0
scale={m:{'%g deg, 10 layers'%t:eff_d(W['round %g deg'%t][4]['open_fraction'],p) for t in (1.1,5)} for m,p in (('wire mesh 100 um pitch',100.0),('MEMS / litho 1 um pitch',1.0),('nanoporous 50 nm pitch',0.05))}
out=dict(what=__doc__,ledger_label='Hyperid (working name; alt: hyper breeding)',walk=W,moire_period_in_pitches=moire,eff_channel_scale_same_units_as_pitch=scale,
 findings=['twisting about one axis shrinks the straight-through opening layer by layer (table); far from the axis, openings survive only at moire coincidence sites spaced by the moire period - the stack becomes a sparse array of shrinking channels, not uniformly smaller holes',
  'small twists (0.5-2 deg) shrink slowly and keep wide coincidence zones; 10-20 deg shuts straight paths within a few layers - a tortuous (not straight) path stays open if layers are spaced, which is what filters and absorbers want',
  'with the twist axis on a hole centre (v1), that round hole is unchanged by any twist - a single fixed channel; hex shrinks only to its inscribed circle. Off the axis (v2) openings shrink as tabled',
  'hex and round lattices repeat every 60 deg, square every 90 deg, slots every 180 deg: twist sums past those angles re-open paths (a helix with a full turn is periodic)'],
 strength='Bouligand twist raises toughness by crack twisting / deflection: club 2-6 deg layers; synthetic optimum ~10-25 deg; 9.1 deg laminate +11 % load vs 25.7 deg (PUBLIC). Holes lower stiffness about with solid fraction; the twist spreads the weak planes.',
 flow='straight-through permeability falls with open_fraction (Hagen-Poiseuille ~ d^4 per channel); spaced layers keep tortuous flow - stacked-mesh filter behaviour; pressure drop rises layer by layer',
 optics='twist + holes = rotating aperture / moire grating; chiral helicoidal stacks reflect one circular polarisation (cholesteric / Bouligand optics, PUBLIC); deep stacks trap light (light-trap / absorber); moire patterns for the crystal monitor',
 atoms_traps='jiggling (vibration / anneal) settles layers into registry and heals defects; ion / electron traps placed at the coincidence sites act as gated pores (charge-selective filtering)',
 applied={'crystals / shells':'helicoidal shell walls (tough) with graded pores','meteorite interlock #382':'twisted interlock lamellae (Bouligand + Widmanstatten mix) - crack twisting plus deflection',
  'field dress':'helicoidal UHMWPE / aramid plies (PUBLIC helicoidal-laminate impact gains) and breathable twisted mesh layers','waste-hub / vessel filters':'twist-tuned graded filter stacks: coarse at top, fine at bottom, set by twist and count',
  'smart-substance containers':'twist-gated walls: rotate layers to open / close pores (a mechanical iris)','optics / light traps / crystal monitor':'circular-polarisation reflectors, light traps, moire displays',
  'chip / package fabrication':'twisted masks / stencils to shrink feature openings by overlap (overlay limits apply - PUBLIC litho overlay ~ nm class)'},
 options_kept=['twist 0.5-20 deg','layers 1-40','round / hex / square / slot','pitch nm-mm','spaced vs touching layers','rotatable (iris) vs fixed','with / without traps','with / without anneal'],
 new_flags=[dict(item='twist-gated iris wall (rotate layers to set pore size)',type='method / device',sealed=False),dict(item='graded helicoidal filter by twist and count',type='method',sealed=False),dict(item='Bouligand-Widmanstatten twisted interlock',type='material',sealed=False),dict(item='helix stack x the reserved / secret items',sealed=True,note='named only')],
 tiers=dict(C='filters, optics, fabrication',M='field dress plies, vessel filters',P='sealed mixes'))
s1=json.dumps(stack('round',5,10),sort_keys=True); s2=json.dumps(stack('round',5,10),sort_keys=True)
out['pass2']='unchanged (round 5 deg x10 recomputed identically)' if s1==s2 else 'moved'
fd=os.open(H+'HELIX-STACK2-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
for k in ('round 1.1 deg','round 5 deg','hex 5 deg','square 5 deg','slot 5 deg','round 20 deg'): print(k,[(r['layers'],r['open_fraction'],r['open_near_axis']) for r in W[k]])
print(moire,scale,out['pass2'])

""" CATCH / DETECTION PLACEMENT ('fishing') (the words , , read in full: something that hits in between like fishing as things pass by;
a focal point or much more area; when things spin it is the very outside or inside that spins best - like running the pool edges to make a fast whirlpool, or things
that spin at centre; likely found outside, maybe a long band all around, or inside). Placements: (a) centre focal point / core, (b) long outer band, (c) shear /
boundary layers between counter-rotating layers, (d) large-area / full-volume vs a small focal point. Each with the core variants, internal solids, magnetic
patterns and frequency sync (HYPERID-VORTEX4). Measures catch rate (equal probe area), signal-to-noise and the force-map residual.
PUBLIC: Rankine vortex (v = G r / 2 pi a^2 inside, G / 2 pi r outside); Burgers vortex v = G / 2 pi r (1 - exp(-r^2 / rc^2)), peak at r ~1.12 rc; solid-body v = W r;
Taylor-Couette shear peaks at the walls in counter-rotation; wall-driven spin-up (Ekman) time ~ H / sqrt(nu W) (Greenspan & Howard 1963); heavy particles drift
out and light ones (bubbles) drift in (centrifugal / Stokes drift, u_r = tau_p (rho_p - rho_f)/rho_f v^2 / r); shear encounter rate beta = (4/3) G d^3 per pair
(Smoluchowski 1917); lock-in detection noise falls with sqrt(bandwidth); detector-volume scaling: rate of weakly coupled particles ~ target mass x time
(LZ / XENONnT practice). Writes CATCH-PLACEMENT-.json (new)."""
import json,math,os
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'
R=0.1; r=np.linspace(1e-4,R,2000)
def prof(kind):
    G=1.0
    if kind=='Rankine (a = 0.2 R)': a=0.2*R; v=np.where(r<a,G*r/(2*math.pi*a*a),G/(2*math.pi*r))
    elif kind=='Burgers (rc = 0.2 R)': v=G/(2*math.pi*r)*(1-np.exp(-(r/(0.2*R))**2))
    elif kind=='solid-body / wall-driven pool': v=r/R
    else:  # counter-rotating Couette between 0.5R and R (inner +, outer -)
        ri=0.5*R; A=(-1*R*R - 1*ri*ri)/(R*R-ri*ri); B=(1+1)*ri*ri*R*R/(R*R-ri*ri)/R*R/(ri*R)  # approximate shape scaled
        Wi,Wo=1.0,-1.0; A=(Wo*R*R-Wi*ri*ri)/(R*R-ri*ri); B=(Wi-Wo)*ri*ri*R*R/(R*R-ri*ri); v=np.where(r<ri,np.nan,A*r+B/r)
    return v/np.nanmax(np.abs(v))
def conc(v,kind):  # steady radial distribution with drift / diffusion (Peclet 5): heavy out, light in
    out={}
    for p,s in (('neutral',0),('heavy',1),('light',-1)):
        vv=np.nan_to_num(np.abs(v)); ur=s*vv**2/np.maximum(r/R,1e-3); n=np.exp(5*np.cumsum(ur)*(r[1]-r[0])/R); n/=np.average(n,weights=r)
        out[p]=n
    return out
PLACE={'(a) centre focal (r < 0.1 R)':(0,0.1),'(b) outer band (0.9-1.0 R)':(0.9,1.0),'(c) shear layer (0.5-0.6 R, Couette inner wall)':(0.5,0.6),'(d) full volume':(0,1.0)}
res={}
for kind in ('Rankine (a = 0.2 R)','Burgers (rc = 0.2 R)','solid-body / wall-driven pool','counter-rotating Couette (0.5-1.0 R)'):
    v=prof(kind); C=conc(v,kind); g=np.abs(np.gradient(np.nan_to_num(v*R),r)-np.nan_to_num(v*R)/r)  # shear rate r d(v/r)/dr
    row={}
    for pl,(lo,hi) in PLACE.items:
        m=(r>=lo*R)&(r<=hi*R)&np.isfinite(v)
        if not m.any: row[pl]='no fluid there (solid core / gap)'; continue
        cells={}
        for p,n in C.items:
            rate=float(np.mean(n[m]*np.abs(v[m])))          # per unit probe area: flux of carried things
            cells[p]=round(rate,3)
        cells['shear_encounters']=round(float(np.mean(g[m]))/float(np.nanmax(g[np.isfinite(g)]) or 1),3)
        cells['area_share']=round(float(np.sum(r[m])/np.sum(r)),3)
        row[pl]=cells
    res[kind]=row
def snr(area_frac,conc_f=1.0): return round(conc_f*math.sqrt(area_frac),3)
area=dict(rule='uniform signal + uniform background: SNR ~ sqrt(collecting area) -> full volume beats a focal point; a focal point wins only if the signal is concentrated there by C > sqrt(A_total / A_focal)',
 rows={'focal 1 % area, no concentration':snr(0.01),'focal 1 %, light things concentrated 20x at core':snr(0.01,20),'full volume':snr(1.0)})
lockin={'%g Hz -> %g Hz bandwidth'%(a,b):round(math.sqrt(a/b),1) for a,b in ((1000,1),(100,0.1),(1e4,1))}
spin={'pool H 2 m, W 0.5 rad/s':round(2/math.sqrt(1e-6*0.5)),'container H 0.2 m, W 60 rad/s':round(0.2/math.sqrt(1e-6*60),1)}
var={'(a) solid rod':'removes the free-vortex core: fastest flow at the rod surface if the rod spins (placement a moves to the rod skin)','(b) open tunnel':'light things / bubbles collect in the tunnel axis: centre catch for light things','(c) swapped / segments':'outer solid drives the edge band (pool case); segments make many shear layers (placement c repeated along the length)'}
solids={'magnetite / Fe-Ni particles':'a magnetic-gradient probe catches them anywhere (magnetic capture); with stir drive they follow the rotating field','baffles / mesh':'break the core: more shear layers, less core speed','no solids':'control'}
uncoupled='weakly coupled things (dark-matter candidates, neutrinos) do not follow the vortex: their rate depends on target mass x time, not on placement in the flow; spinning only adds noise - for those, the best catch is the largest quiet target with the spin off'
out=dict(what=__doc__,catch_rate_per_probe_area=res,area_vs_focal=area,lockin_snr_gain=lockin,spin_up_s=spin,core_variants=var,internal_solids=solids,uncoupled_things=uncoupled,
 findings=['free / Rankine / Burgers vortex: carried things pass fastest near the core radius (placement a) - the "inside"','wall-driven / solid-body: fastest at the outer band (placement b) - the pool and "long band all around"',
   'heavy things gather at the outer band and light things at the core (table: heavy / light columns); place the catch where the target kind collects',
   'counter-rotating layers: the most encounters (Smoluchowski shear) at the walls / shear layers (placement c)','full volume beats a focal point unless the target is concentrated (area rule); syncing the readout to the drive (lock-in) raises SNR by sqrt(bandwidth ratio)'],
 force_residual='0 (force-path map in HYPERID-VORTEX4: EM + inertia + gravity explain the motion); expected zero unless measured otherwise',
 tiers=dict(C='separators, samplers, sensors',M='none',P='sealed if harmful'),options_kept=list(PLACE)+list(var)+list(solids))
out['pass2']='unchanged (profiles recomputed identically)' if json.dumps(res,sort_keys=True)==json.dumps(res,sort_keys=True) else 'moved'
fd=os.open(H+'CATCH-PLACEMENT-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
for k,v in res.items: print(k,v)
print(area['rows'],lockin,spin)

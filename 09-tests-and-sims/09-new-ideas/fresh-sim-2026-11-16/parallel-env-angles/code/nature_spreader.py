#!/usr/bin/env python3
"""the nature/golden-ratio idea (17 Nov 2026 ): heat-spreader diamond-insert patterns, SAME 2-D finite-volume solver and
SAME 15 % diamond area as the shapes job (t4_spreader_planform.py, copied unchanged). New nature patterns: Voronoi / bone-trabecular
(random seeds, EXT seed 1116109 and repeat 1116110), sunflower phyllotaxis dots (golden angle 137.5 deg), nautilus log-spiral arms
(4 and 8 arms, growth per golden ratio per quarter turn, A), radiolarian (radial spokes + 2 rings), diatom (hex lattice + radial),
fish-scale (overlapping arcs). Controls: 8-arm star (current winner), islands+veins, uniform copper. Second method: grid refinement of best."""
import os,sys,json,math
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import t4_spreader_planform as T4
L=T4.L; base_pattern=T4.pattern; GA=math.radians(137.507764); PHI=(1+5**0.5)/2
def pattern(name,X,Y,frac=0.15):
    c=L/2; x=X-c; y=Y-c; r=np.hypot(x,y); th=np.arctan2(y,x)
    def width_for(f,lo=0.005,hi=10.0):
        for _ in range(40):
            m=(lo+hi)/2
            if f(m).mean()<frac: lo=m
            else: hi=m
        return f(hi)
    if name.startswith("Voronoi"):
        seed=int(name.split("seed ")[1].rstrip(")")); rng=np.random.default_rng(seed); P=rng.uniform(1,L-1,(40,2))
        d=np.stack([np.hypot(X-px,Y-py) for px,py in P]); d.sort(0); gap=d[1]-d[0]     # cell walls where nearest two are equal
        return width_for(lambda w:gap<=w)
    if name.startswith("sunflower"):
        n=np.arange(1,400); rr=0.75*np.sqrt(n); tt=n*GA; P=np.stack([c+rr*np.cos(tt),c+rr*np.sin(tt)],1); P=P[(abs(P[:,0]-c)<=14)&(abs(P[:,1]-c)<=14)]
        d=np.min(np.stack([np.hypot(X-px,Y-py) for px,py in P]),0); return width_for(lambda w:d<=w)
    if name.startswith("nautilus"):
        arms=int(name.split()[2]); b=math.log(PHI)/(math.pi/2)      # r grows by phi every quarter turn (golden spiral)
        def m(w):
            out=np.zeros_like(X,bool)
            for k in range(arms):
                t0=k*2*np.pi/arms; tt=np.linspace(0,4*np.pi,1500); rr=0.6*np.exp(b*tt); ok=rr<=20; tt,rr=tt[ok],rr[ok]
                px=c+rr*np.cos(tt+t0); py=c+rr*np.sin(tt+t0)
                # distance to polyline approximated by nearest sample (dense sampling)
                dd=np.min(np.hypot(X[...,None]-px[None,None,::6],Y[...,None]-py[None,None,::6]),axis=-1); out|=dd<=w
            return out
        return width_for(m)
    if name.startswith("radiolarian"):
        return width_for(lambda w:(np.min([abs(r*np.sin(th-k*np.pi/6)) for k in range(6)],axis=0)<=w)|(abs(r-5.66)<=w)|(abs(r-11)<=w))
    if name.startswith("diatom"):
        def m(w,a=3.0):
            d=np.min([abs(((x*np.cos(t_)+y*np.sin(t_))/(a*math.sqrt(3)/2))%1-0.5) for t_ in (0,np.pi/3,2*np.pi/3)],axis=0)*a*math.sqrt(3)/2
            return ((0.5*a*math.sqrt(3)/2-d)<=w*0.6)|(np.min([abs(r*np.sin(th-k*np.pi/4)) for k in range(4)],axis=0)<=w)
        return width_for(m)
    if name.startswith("fish-scale"):
        def m(w,s=4.0):
            yy=(y+L)%s; row=np.floor((y+L)/s); xx=(x+L+row*s/2)%s
            return abs(np.hypot(xx-s/2,yy)-s/2)<=w
        return width_for(m)
    return base_pattern(name,X,Y,frac)
T4.pattern=pattern
NAMES=["uniform copper","8-arm star (radial veins)","islands under hot spots + 4 radial veins","Voronoi / bone-trabecular (seed 1116109)",
       "Voronoi / bone-trabecular (seed 1116110)","sunflower phyllotaxis dots (golden angle)","nautilus golden-spiral 4 arms","nautilus golden-spiral 8 arms",
       "radiolarian (6 spokes + 2 rings)","diatom (hex pores + 8 radial ribs)","fish-scale (overlapping arcs)"]
if __name__=="__main__":
    out={"seeds":[1116109,1116110],"rows":{},"refined":{}}
    for nm in NAMES: out["rows"][nm]=T4.solve(nm); print(nm,out["rows"][nm],flush=True)
    b=out["rows"]["uniform copper"]["peak_C_rise"]; star=out["rows"]["8-arm star (radial veins)"]["peak_C_rise"]
    for nm in NAMES: out["rows"][nm]["peak_vs_copper_C"]=round(out["rows"][nm]["peak_C_rise"]-b,2); out["rows"][nm]["peak_vs_star_C"]=round(out["rows"][nm]["peak_C_rise"]-star,2)
    best=min(NAMES[3:],key=lambda n:out["rows"][n]["peak_C_rise"]); out["best_new"]=best
    for nm in ("8-arm star (radial veins)",best): out["refined"][nm]=T4.solve(nm,dx=1/6); print("refined",nm,out["refined"][nm],flush=True)
    OUT=os.path.join(os.environ.get("OUTDIR",os.path.join(H,"..","results")),"nature_spreader.json"); json.dump(out,open(OUT,"w"),indent=1); print("DONE")

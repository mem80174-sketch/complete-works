#!/usr/bin/env python3
"""SECOND METHOD for GPU/CPU hot-spot layout (main job P5 used a 3-D FV of a 12 mm cell). Here: the 2-D spreader model of t4
(30 x 30 mm Cu, 20 x 20 mm die, cold plate 20 mm2K/W), four 1 mm2 hot spots at 3 W/mm2, same total watts, different layouts.
Deterministic. Writes ../results/t4b_hotspots.json"""
import os,json,math,numpy as np
import t4_spreader_planform as S
LAY={"clustered 2x2 block (1 mm apart)":[(-.5,-.5),(.5,-.5),(-.5,.5),(.5,.5)],"line, 2.5 mm apart":[(-3.75,0),(-1.25,0),(1.25,0),(3.75,0)],
     "square spread, 8 mm":[(-4,-4),(4,-4),(-4,4),(4,4)],"square spread, 5 mm":[(-2.5,-2.5),(2.5,-2.5),(-2.5,2.5),(2.5,2.5)],
     "triangle + centre (hex-type), 8 mm":[(0,0),(0,4.6),(-4,-2.3),(4,-2.3)],"triangle, no centre, + 1 far (hex lattice), 8 mm":[(-4,-2.3),(4,-2.3),(0,4.6),(0,-9.0)],
     "near die edges (spread wide, 16 mm)":[(-8,-8),(8,-8),(-8,8),(8,8)]}
out={}
for nm,pts in LAY.items():
    def qmap(n,dx,pts=pts):
        X,Y=np.meshgrid((np.arange(n)+.5)*dx,(np.arange(n)+.5)*dx); q=np.zeros((n,n)); c=S.L/2; q[(abs(X-c)<=10)&(abs(Y-c)<=10)]=1.0
        for px,py in pts: q[(abs(X-c-px)<=0.5)&(abs(Y-c-py)<=0.5)]=3.0
        return q,X,Y
    S.qmap=qmap; out[nm]=S.solve("uniform copper")["peak_C_rise"]; print(nm,out[nm],flush=True)
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","results","t4b_hotspots.json"),"w"),indent=1)

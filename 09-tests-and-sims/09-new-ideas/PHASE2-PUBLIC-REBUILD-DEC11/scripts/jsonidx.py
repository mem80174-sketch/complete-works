
import json, os, sys
B="/workspace/legal/09-new-ideas/"
SRC={
 "W3":"063-WAVE3-NEW-MATERIALS-DEC11/results/sim_063_new_materials.json",
 "CL":"PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json",
 "VX":"VORTEX-AND-FLUIDIC-LIFT-DEC11/results/sim_vortex_fluidic.json",
 "DD":"063-DIODES-DIAMOND-CONES-HEAT-REUSE-DEC11/results/sim_063_diodes_diamond_heat.json",
 "AS":"ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json",
 "HA":"HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_A_hotspot.json",
 "HB":"HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_B_well.json",
 "HC":"HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_C_dimples.json",
 "HD":"HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_D_fluid.json",
 "The owner":"HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_E_ballast.json",
 "SD":"STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json",
 "CG":"064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json",
}
def flat(o,p=""):
    if isinstance(o,dict):
        for k,v in o.items(): yield from flat(v,p+"/"+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from flat(v,p+"/"+str(i))
    elif isinstance(o,bool): return
    elif isinstance(o,(int,float)): yield (p,o)
    elif isinstance(o,str):
        try: yield (p,float(o))
        except: pass
IDX={}
for k,f in SRC.items():
    d=json.load(open(B+f)); m={}
    for p,v in flat(d):
        for s in {format(v,'.6g'),repr(v),str(v),repr(float(v))}:
            m.setdefault(s,p)
    IDX[k]=m
def find(key,s):
    m=IDX[key]
    if s in m: return m[s]
    return None
def findany(s):
    return [(k,IDX[k][s]) for k in IDX if s in IDX[k]]

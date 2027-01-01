# Claim 17 coupled model. ASSUMED: the structure-scale lamella flanks and grooves are planar weak
# paths, so a crack or slip that reaches the joint tends to run ALONG a lamella set direction.
# Compare plate sets matched vs offset relative to the lamella sets, for cracks running along a lamella.
import math, json
def ang(a,b):
    d=abs(a-b)%180.0; return min(d,180.0-d)
def cross(phi,sets): return sum(abs(math.sin(math.radians(phi-a))) for a in sets)
def lengthen(phi,sets,cap):
    d=min(ang(phi,a) for a in sets)
    return 1.0/math.cos(math.radians(d)) if d<=cap else 1.0
res={}
for nl,lsets in [(3,[0,60,120]),(4,[0,45,90,135])]:
    period=180.0/nl
    rows=[]
    for k in range(0,13):
        delta=period*k/12
        psets=[a+delta for a in lsets]
        # crack along lamella direction (take lamella 0; all lamella directions equivalent by symmetry)
        cr=cross(0.0,psets)
        l30=lengthen(0.0,psets,30.0); l45=lengthen(0.0,psets,45.0)
        # worst case over lamella directions
        rows.append(dict(offset=round(delta,4), crossings_along_lamella=round(cr,6), lengthen_cap30=round(l30,6), lengthen_cap45=round(l45,6), product_cap30=round(cr*l30,6)))
    res[f'{nl}_sets']=rows
    print('==',nl,'sets; crack running along a lamella')
    for r in rows: print(r)
# also: crack perpendicular to a lamella (crossing the joint)
for nl,lsets in [(3,[0,60,120])]:
    period=60.0; rows=[]
    for k in range(0,13):
        delta=period*k/12; psets=[a+delta for a in lsets]
        cr=cross(90.0,psets); rows.append((round(delta,4),round(cr,6)))
    print('== crack perpendicular to lamella set, 3 sets (offset, crossings)',rows)
json.dump(res,open('sim_claim17_coupled_results.json','w'),indent=1)

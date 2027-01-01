# Claim 17 test-direction model, #382 v3. Analytic, no FE. Nothing built or measured.
# Model A (crack-path crossing count): a straight planar crack of unit length in a section
#   crosses plates of set k in proportion to |sin(phi - alpha_k)| / s_k, phi = crack direction,
#   alpha_k = plate-set line angle (ASSUMED unit spacing s_k = 1).
# Model B (path lengthening along plate boundaries): a crack deflects to follow the plate set
#   closest in angle; added path length factor = 1/cos(delta), delta = angle to nearest plate set
#   (ASSUMED: crack follows a boundary only within 30 degrees; beyond that it goes straight).
# Structure-scale lamella sets (v1 model, 6.2): sliding resistance = sum_k |sin(phi - beta_k)|.
import math, json
N = 18000  # directions, 0.01 degree steps
def dirs(): return [180.0*i/N for i in range(N)]
def ang(a,b):
    d = abs(a-b) % 180.0
    return min(d, 180.0-d)
def crossings(phi, sets): return sum(abs(math.sin(math.radians(phi-a))) for a in sets)
def lengthen(phi, sets, cap=30.0):
    d = min(ang(phi,a) for a in sets)
    return 1.0/math.cos(math.radians(d)) if d <= cap else 1.0
def stats(vals): return dict(min=min(vals), mean=sum(vals)/len(vals), max=max(vals))
out = {}
for nl, npl, lsets in [(3,3,[0,60,120]), (4,4,[0,45,90,135])]:
    period = 180.0/nl
    rows = []
    for k in range(0, int(period*2)+1):
        delta = period*k/ (period*2)  # 0 .. period
        psets = [a+delta for a in lsets]
        cr = [crossings(p, psets) for p in dirs()]
        ln = [lengthen(p, psets) for p in dirs()]
        sl = [crossings(p, lsets) for p in dirs()]
        # alignment of plate-crossing minima with lamella sliding minima
        rows.append(dict(offset_deg=round(delta,4), crossing=stats(cr), lengthen_mean=sum(ln)/len(ln), lengthen_min=min(ln)))
    out[f'{nl}_sets'] = rows
# combined crack resistance proxy: crossings x lengthening, over offset, 3 and 4 sets
for nl, lsets in [(3,[0,60,120]), (4,[0,45,90,135])]:
    period = 180.0/nl
    res=[]
    for k in range(0, 13):
        delta = period*k/12
        psets=[a+delta for a in lsets]
        prod=[crossings(p,psets)*lengthen(p,psets) for p in dirs()]
        res.append((round(delta,4), round(min(prod),6), round(sum(prod)/len(prod),6)))
    out[f'{nl}_sets_combined'] = res
# 4 plate sets vs 3 lamella sets (mismatched counts) and rotated 3 vs 3
json.dump(out, open('sim_claim17_results.json','w'), indent=1)
for key in ['3_sets','4_sets']:
    print('==',key)
    for r in out[key]:
        c=r['crossing']; print(f"offset {r['offset_deg']:7.4f}  crossings min/mean/max {c['min']:.6f} {c['mean']:.6f} {c['max']:.6f}  lengthen mean {r['lengthen_mean']:.6f} min {r['lengthen_min']:.6f}")
for key in ['3_sets_combined','4_sets_combined']:
    print('==',key,'(offset, min, mean of crossings x lengthening)')
    for x in out[key]: print(x)
# sanity: sliding model of 6.2 reproduced
for n,ls in [(3,[0,60,120]),(4,[0,45,90,135]),(2,[0,90])]:
    v=[crossings(p,ls) for p in dirs()]
    print('sliding',n,'worst/best',round(min(v)/max(v),4))

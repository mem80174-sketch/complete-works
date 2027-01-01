#!/usr/bin/env python3
# #384 add-on run: lowest regeneration temperature by salt and climate (DERIVED from Greenspan 1977 and NIST water saturation pressure)
import json, os
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/data/'
L = open(D+'nist-water-sat.txt').read().splitlines(); hdr = L[0].split('\t'); ip = hdr.index('Pressure (kPa)')
ps = {float(l.split('\t')[0]): float(l.split('\t')[ip]) for l in L[1:]}
def psat(T):
    ks = sorted(ps)
    if T <= ks[0]: return ps[ks[0]]
    for a,b in zip(ks, ks[1:]):
        if a <= T <= b: return ps[a] + (T-a)/(b-a)*(ps[b]-ps[a])
GS = {'lithium bromide': {25:6.37,30:6.16,40:5.80,50:5.53,60:5.33,70:5.23,80:5.20},
      'lithium chloride': {25:11.30,30:11.28,40:11.21,50:11.10,60:10.95,70:10.75,80:10.51},
      'magnesium chloride': {25:32.78,30:32.44,40:31.60,50:30.54,60:29.26,70:27.77,80:26.05}}
def rh(s, T):
    t = GS[s]; ks = sorted(t)
    for a,b in zip(ks, ks[1:]):
        if a <= T <= b: return t[a] + (T-a)/(b-a)*(t[b]-t[a])
    return t[ks[-1]] if T > ks[-1] else t[ks[0]]
out = {}
for s in GS:
    for Ta, RHa in [(25,50),(30,50),(35,40),(40,30),(30,80)]:
        pa = RHa/100*psat(Ta); T = 25.0
        while T <= 90 and rh(s,T)/100*psat(T) <= pa: T += 0.05
        out[f'{s} | ambient {Ta} C {RHa} %'] = round(T,2) if T <= 90 else '>90'
json.dump(out, open(H+'/RUNS-384-REGEN.json','w'), indent=1)
for k,v in out.items(): print(k, v)

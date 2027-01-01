#!/usr/bin/env python3
import json, math
o = json.load(open('g32_results.json'))
rb = json.load(open('/workspace/rev6-prov/staged_gem/res_boost.json'))
CN=['worst','normal','best']
IOSH=dict(worst=0.10, normal=0.15, best=0.25)
B={}
for s in rb['stack']:
    st=s['steps']
    B[(s['case'],s['variant'])]=dict(budget=s['budget'], crystal=s['crystal_budget'], chain0=st[0]['chain'], chain_b4=(st[-2]['chain'] if s['variant']=='light' else 1.0))
def saving(Ew,Ep): return 1.0-Ew/Ep
def gain(f,s):
    x=1.0-f*s
    return 1.0/x if x>0 else float('inf')
# primary published mapping (case-matched by technology generation / conservatism)
M = {
 'worst':  dict(pin=('TSV 3D link, 65 nm table, 0.125 pJ/b', 0.125), light=('complete VCSEL link 40-56 Gb/s, ~4.5 pJ/b', 4.5), radio=('260 GHz CMOS transceiver, 58.65 pJ/b', 58.65)),
 'normal': dict(pin=('UCIe-AP 3 nm, 0.29 pJ/b', 0.29), light=('photonic interface, 65 nm table, 0.43 pJ/b', 0.43), radio=('60 GHz OOK transceiver 65 nm, 2.65 pJ/b', 2.65)),
 'best':   dict(pin=('serial chip-to-chip I/O, 65 nm table, 5.0 pJ/b', 5.0), light=('photonic interface, 65 nm table, 0.43 pJ/b', 0.43), radio=('60 GHz OOK transceiver 45 nm, 0.59 pJ/b', 0.59)),
}
# like-for-like modern mapping: pin UCIe-AP 0.29 in every case; wave link as primary
out={'map':{}}
for c in CN:
    m=M[c]
    out['map'][c]=dict(pin=m['pin'], light=m['light'], radio=m['radio'], s_light=saving(m['light'][1], m['pin'][1]), s_radio=saving(m['radio'][1], m['pin'][1]))
def res(g):
    r={}
    for c in CN:
        bl=B[(c,'light')]; cryst=bl['crystal']
        L0=bl['budget']*bl['chain0']; LB4=bl['budget']*bl['chain_b4']
        r[c]=dict(gain=g[c], light_wave_W=L0*g[c], light_ratio_crystal=L0*g[c]/cryst,
                  boosted_nowave_W=LB4, boosted_wave_W=LB4*g[c], boosted_ratio_crystal=LB4*g[c]/cryst,
                  boosted_ratio_crystal_same_wavelink=LB4/cryst,
                  ratio_boosted_to_nowave_boosted=(LB4*g[c])/LB4)
    return r
gL={c: gain(IOSH[c], out['map'][c]['s_light']) for c in CN}
gR={c: gain(IOSH[c], out['map'][c]['s_radio']) for c in CN}
# like-for-like: pin 0.29 all cases
sLl={c: saving(M[c]['light'][1], 0.29) for c in CN}
sRl={c: saving(M[c]['radio'][1], 0.29) for c in CN}
gLl={c: gain(IOSH[c], sLl[c]) for c in CN}
gRl={c: gain(IOSH[c], sRl[c]) for c in CN}
out.update(gL=gL,gR=gR,sLl=sLl,sRl=sRl,gLl=gLl,gRl=gRl,resL=res(gL),resR=res(gR),resLl=res(gLl),resRl=res(gRl))
# favourable published light link: VCSEL device only 56 fJ/b (no driver, no receiver) against UCIe-AP, as an upper bound
sV={c: saving(0.056, 0.29) for c in CN}
out['vcsel_dev']=dict(s=sV, g={c: gain(IOSH[c], sV[c]) for c in CN}, res=res({c: gain(IOSH[c], sV[c]) for c in CN}))
# break-even: saving >= 0 i.e. E_wave <= E_pin. Required E_wave for the OLD saving at each case:
IOSV=dict(worst=0.10, normal=0.30, best=0.50)
out['ewave_for_old_saving']={c: {pn: Ep*(1-IOSV[c]) for pn,Ep in (('UCIe-AP 0.29',0.29),('TSV 0.125',0.125),('serial 5.0',5.0))} for c in CN}
# I/O share sensitivity: gain as function of f for primary light saving
sens={}
for c in CN:
    s=out['map'][c]['s_light']
    sens[c]={str(f): gain(f,s) for f in (0.05,0.10,0.15,0.25,0.50,1.0)}
out['sens_light']=sens
# link distance bounds: optical power share lost to gel absorption at distance d (0.019 dB/cm), and blocking at optical limit
json.dump(out, open('g32_results2.json','w'), indent=1)
print(json.dumps({k: out[k] for k in ['map','gL','gR','sLl','sRl','gLl','gRl','ewave_for_old_saving','sens_light']}, indent=1))
print(json.dumps(out['vcsel_dev'], indent=1))
for k in ['resL','resR','resLl','resRl']:
    print('##',k); print(json.dumps(out[k],indent=1))

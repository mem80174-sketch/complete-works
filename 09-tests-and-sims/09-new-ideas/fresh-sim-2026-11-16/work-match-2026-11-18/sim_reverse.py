# -*- coding: utf-8 -*-
"""Forward versus reverse carriers for keying the translator lookup (the 12:20 to 12:28 PM words). Worst / middle / best. All (A) unless from the saved model.
Forward = ONE symbol out of N (one colour, one flash slot, one echo bin, one tone). Reverse = broadband / steady / wide input SPLIT into N channels, and the PATTERN of lit channels is the key (multi-hot).
1s and 0s: forward = b-bit word, reverse = inverted word (light for 0)."""
import json, numpy as np
from math import erfc, sqrt, log2, log10, ceil, floor
def Q(x): return 0.5*erfc(x/sqrt(2))
NEED=[300,2000,20000]
LINK=8.54   # the saved link loss
F={ # per family and case: Nsym (resolvable symbols, forward), margin_single_dB (one symbol, no split), s = position error / spacing, loss per extra symbol dB, split penalty applies to reverse, latency model
 "colour/frequency (the optical chip)":dict(
   Nsym={"worst":16,"mid":95,"best":698}, margin1={"worst":-5.54,"mid":1.46,"best":8.46}, s={"worst":1/12,"mid":1/12,"best":1/12}, thru={"worst":0.05,"mid":0.02,"best":0.005}, split=True, lat_ns={"worst":20.0,"mid":2.0,"best":0.2}),
 "sound/vibration (resonator bank, not in the chip)":dict(
   Nsym={"worst":8,"mid":32,"best":128}, margin1={"worst":3.0,"mid":10.0,"best":20.0}, s={"worst":0.15,"mid":0.08,"best":0.04}, thru={"worst":0.0,"mid":0.0,"best":0.0}, split=True, lat_ns={"worst":100e3,"mid":10e3,"best":1e3}),
 "flashes (pulse slots in time)":dict(
   Nsym={"worst":16,"mid":64,"best":256}, margin1={"worst":-1.54,"mid":4.46,"best":10.46}, s={"worst":0.2,"mid":0.16,"best":0.1}, thru={"worst":0.0,"mid":0.0,"best":0.0}, split=False, slot_ps={"worst":100.0,"mid":50.0,"best":20.0}),
 "bounce / echo bins (radar, sonar style)":dict(
   Nsym={"worst":4,"mid":8,"best":16}, margin1={"worst":-1.54,"mid":4.46,"best":10.46}, s={"worst":0.2,"mid":0.16,"best":0.1}, thru={"worst":0.5,"mid":0.2,"best":0.05}, split=True, slot_ps={"worst":100.0,"mid":50.0,"best":20.0}),
}
def p_sym(margin,s,extra_noise_a=0.0):
    Qn=7.0*10**(margin/20); Qe=1/(1/Qn+2*extra_noise_a); ber=Q(Qe)
    drift=erfc((1/2)/(sqrt(2)*s))
    return min(1.0,2*ber+drift)
out={}
for fam,f in F.items:
    out[fam]={}
    for case in ("worst","mid","best"):
        N=f["Nsym"][case]; m1=f["margin1"][case]; s=f["s"][case]; th=f["thru"][case]
        # forward: one symbol out of N; farthest symbol carries N*thru extra loss
        mf=m1-th*N; pf=p_sym(mf,s)
        if fam.startswith('colour'):
            _m=json.load(open('sim_match.json'))['cases'][case]; pf=_m['rows'][str(N)]['lookup_err']; mf=_m['rows'][str(N)]['margin_dB']
        cap_f=N
        # reverse: need n = ceil(log2(need)) channels (capped by N); every lit channel gets 1/n of the power if the input is split
        rows={}
        for need in NEED:
            n=min(N,ceil(log2(need))); cap_r=2**n if n<=N else None
            pen=10*log10(n) if f["split"] else 0.0
            mr=m1-th*n-pen; pr=p_sym(mr,s)
            err_r=1-(1-pr)**n
            err_r_boost=1-(1-p_sym(m1-th*n,s))**n      # with the launch power raised by the split penalty
            rows[str(need)]=dict(channels_used=n,keys_available=2**n if n<=N else 2**N,covers=bool(2**N>=need),margin_dB=round(mr,2),penalty_dB=round(pen,2),key_err_reverse=err_r,key_err_reverse_with_boost=err_r_boost,
                                  forward_covers=bool(cap_f>=need),forward_err=pf)
        lat=None
        if "lat_ns" in f: lat=f["lat_ns"][case]
        else: lat=N*f["slot_ps"][case]/1000.0
        out[fam][case]=dict(N=N,margin_forward_dB=round(mf,2),forward_err=pf,forward_keys=cap_f,reverse=rows,latency_ns=lat)
# 1s and 0s: forward word vs inverted word
M1={"worst":-1.54,"mid":4.46,"best":10.46}; RATE={"worst":25.0,"mid":50.0,"best":100.0}
out["1s and 0s (digital word)"]={}
for case in ("worst","mid","best"):
    rows={}
    for need in NEED:
        b=ceil(log2(need)); ber=Q(7.0*10**(M1[case]/20)); err=1-(1-ber)**b
        rows[str(need)]=dict(bits=b,keys=2**b,err_forward=err,err_reverse_inverted=err,latency_ns=b/RATE[case])
    p1={"worst":0.2,"mid":0.5,"best":0.5}[case]
    out["1s and 0s (digital word)"][case]=dict(rows=rows,lit_share_forward=p1,lit_share_reverse=1-p1,energy_ratio_reverse_over_forward=(1-p1)/p1)
json.dump(out,open('sim_reverse.json','w'),indent=1)
for fam in out:
    if fam.startswith("1s"):
        for c in ("worst","mid","best"): print(fam,c,{k:(v['bits'],'%.1e'%v['err_forward'],'%.2fns'%v['latency_ns']) for k,v in out[fam][c]['rows'].items},'energy ratio',out[fam][c]['energy_ratio_reverse_over_forward'])
        continue
    for c in ("worst","mid","best"):
        o=out[fam][c]; print(fam[:28],c,'N',o['N'],'fwd margin',o['margin_forward_dB'],'fwd err %.1e'%o['forward_err'],'lat %.3g ns'%o['latency_ns'])
        for need,r in o['reverse'].items: print('    need',need,'n',r['channels_used'],'covers',r['covers'],'fwdcovers',r['forward_covers'],'pen',r['penalty_dB'],'margin',r['margin_dB'],'rev err %.1e boost %.1e'%(r['key_err_reverse'],r['key_err_reverse_with_boost']))

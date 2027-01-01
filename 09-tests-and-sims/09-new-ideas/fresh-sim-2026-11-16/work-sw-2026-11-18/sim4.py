# -*- coding: utf-8 -*-
"""Sim 4: overhead of the 12:12 PM flow: CUDA and pure in parallel, encrypted shielding, shuffle/swap, decoy (feigned) steps, decrypt what is needed then run. All parameters (A).
total_time = T0*(1 + shadow + decoy + shuffle) + decrypt_once + decrypt_evictions*T0 + key_latency"""
import json
P={"worst":dict(shadow=1.00,decoy=0.50,shuffle=0.10,ws_MB=200.0,dec_GBs=0.2,evict_per_s=0.02,key_s=0.350),
   "mid":dict(shadow=0.25,decoy=0.15,shuffle=0.03,ws_MB=20.0,dec_GBs=2.0,evict_per_s=0.002,key_s=0.080),
   "best":dict(shadow=0.05,decoy=0.03,shuffle=0.01,ws_MB=2.0,dec_GBs=20.0,evict_per_s=0.0002,key_s=0.015)}
out={}
for case,p in P.items:
    out[case]={}
    for name,T0 in (("1 s",1.0),("1 min",60.0),("1 h",3600.0)):
        dec_once=p["ws_MB"]/1000/p["dec_GBs"]
        evict=p["evict_per_s"]*T0*dec_once            # re-decrypt of evicted blocks, as seconds
        full=T0*(p["shadow"]+p["decoy"]+p["shuffle"])+dec_once+evict+p["key_s"]
        noshadow=T0*(p["decoy"]+p["shuffle"])+dec_once+evict+p["key_s"]
        out[case][name]=dict(overhead_pct_full=round(100*full/T0,2),overhead_pct_no_parallel_run=round(100*noshadow/T0,2),
                              decrypt_once_s=round(dec_once,4),key_s=p["key_s"])
    out[case]["params"]=p
json.dump(out,open('sim4.json','w'),indent=1)
for c in out: print(c,{k:(v['overhead_pct_full'],v['overhead_pct_no_parallel_run']) for k,v in out[c].items if k!='params'})

#!/usr/bin/env python3
"""Second method for the vented enclosure (no time dynamics): split the dynamic-sim cooling saving into
(a) the guard effect: same flow pattern, smaller guard (faster actuator lets the loop run closer to the limit), and
(b) the zoning effect: flow sent by need instead of to the neediest branch. Compare (a)+(b) with the dynamic sim."""
import json,numpy as np,vent_sim as V
D=json.load(open("../results/vent_sim.json"))["results"]; out={}
for key,v in D.items():
    s,w=key.split("|"); sd=V.SYS[s]; act=V.trace(sd,V.WORK[w],np.random.default_rng(V.A["seed"])); p=V.A["idle"]+(1-V.A["idle"])*act
    cur=v["rows"][1]; pk=[r for r in v["rows"] if r["label"]=="vents: package"][0]
    def pump(guard,valved):
        nd=V.need_flow(p[:,::10].reshape(-1),guard,V.A["split"]).reshape(p.shape[0],-1)
        F=np.array([V.allocate(nd[:,k],sd,valved) for k in range(nd.shape[1])])
        return float(np.mean(F.mean(1)*F.max(1)**2))*(1+V.A["valve_dp"]*len(valved))
    b=pump(cur["guard_K"],()); ga=pump(pk["guard_K"],()); gz=pump(pk["guard_K"],("package",))
    sh=sd["share"]*100
    out[key]=dict(static_current=round(sh,3),guard_only=round(sh*ga/b,3),guard_plus_zoning=round(sh*gz/b,3),dynamic_sim_package_vents=pk["cooling_pct_IT"])
    print(key,out[key])
json.dump(out,open("../results/vent_check2.json","w"),indent=1)

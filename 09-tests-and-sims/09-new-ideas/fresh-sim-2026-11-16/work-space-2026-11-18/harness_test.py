import sys, json, time
from pathlib import Path
H = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16")
sys.argv=[sys.argv[0]]
import importlib.util
spec = importlib.util.spec_from_file_location("a13", H/"sims/a13_gen1_levers_run_2026_11_17.py"); a13 = importlib.util.module_from_spec(spec)
t=time.time(); spec.loader.exec_module(a13); print("load",time.time()-t)
Gmod=a13.Gmod; WORK=a13.WORK
Gmod["load_work"](WORK); Gw,_,W=Gmod["WORKS"][WORK]; g=Gw["g"]
cells=Gmod["load_cells"](WORK,"base_cells")
print(list(cells)[:3], WORK)
key="Gen-2|Best|T4 Hyperscale"; c=cells[key]
kn={k:v for k,v in c["v6_knobs"].items() if k not in("endpoint_pitch_um","io_area_frac")}
K,f,gW0,cap0=Gw["run"]("Gen-2","Best","T4 Hyperscale",kn); K=dict(K)
print(sorted(K.keys()))
v=c["v6"]["P"]; print(v)
g["GPU"]["Gen-2"]=c["gpu_W"]; g["GPU_FLUX"]["Gen-2"]=c["gpu_W"]/1600
g["_C"].clear(); a13.set_seed(g,3203)
t=time.time(); x=g["ev"]("P",v["bits"],"Gen-2",K,stacks=4); print(time.time()-t, {k:x[k] for k in list(x)[:30]})

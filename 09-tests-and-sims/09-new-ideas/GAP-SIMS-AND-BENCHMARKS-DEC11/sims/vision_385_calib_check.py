#!/usr/bin/env python3
"""Calibration check for vision_385_sim.py: realized false-alarm rate of the Gaussian-extrapolated thresholds (ref_frames=1)."""
import numpy as np, json, math
from scipy import stats
rng=np.random.default_rng(3850)
H,W,CH=90,160,3; sd=2.0*math.sqrt(2.0); ty,tx,th_,tw_=6,10,15,16
def stat():
    d=rng.normal(0,sd,(H,W,CH)).astype(np.float32); a=np.abs(d); g=a.mean(); gr=a.mean(axis=2)
    t=gr.reshape(ty,th_,tx,tw_).mean(axis=(1,3)).max(); return g,t
fit=np.array([stat() for _ in range(6000)]); thr={}
T=ty*tx; n=th_*tw_*CH
for pfa in (1e-2,1e-3):
    p=1-(1-pfa)**(1.0/T)
    thr[pfa]=[fit[:,0].mean()+stats.norm.isf(pfa)*fit[:,0].std(), sd*math.sqrt(2/math.pi)+stats.norm.isf(p)*sd*math.sqrt(1-2/math.pi)/math.sqrt(n)]
big=np.array([stat() for _ in range(40000)])
out={}
for pfa in (1e-2,1e-3):
    out[str(pfa)]={"L1_global_realized_pfa":float((big[:,0]>thr[pfa][0]).mean()),"tile_max_realized_pfa":float((big[:,1]>thr[pfa][1]).mean())}
out["note"]="tile_max threshold uses the exact per-tile Gaussian with a family-wise correction over 60 tiles; realized rates above are the check (an earlier draft that fit a Gaussian to the max statistic gave realized Pfa 0.023075 and 0.006175 at nominal 0.01 and 0.001, and was replaced)."
json.dump(out,open("/workspace/legal/09-new-ideas/GAP-SIMS-AND-BENCHMARKS-DEC11/results/vision_385_calibration_check.json","w"),indent=1)
print(out)

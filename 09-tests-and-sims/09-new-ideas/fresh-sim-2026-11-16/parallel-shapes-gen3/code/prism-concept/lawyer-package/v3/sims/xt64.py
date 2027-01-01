#!/usr/bin/env python3
"""64-colour crosstalk check. wdm_penalty() copied verbatim in logic from verification/simulate.py (incoherent WDM crosstalk + filter
capture penalty, centre channel). New here: NRZ baud 18/25 GBd, tx band-limit 0.75 x baud, comb-locked grid (+-5 GHz) vs independent lasers (+-50 GHz)."""
import numpy as np, json, os
rng=np.random.default_rng(20261116)
def wdm_penalty(N, spacing_GHz, baud=106.25, bw_frac=0.6, shape="gauss", laser_off=50.0, dT=20.0, trials=400, tracked=True, tx_bw=50.0):
    f=np.arange(-8000,8000,1.0); Htx=lambda x: np.exp(-np.log(2)*(x/tx_bw)**2); psd=lambda x: np.sinc(x/baud)**2*Htx(x)
    W=bw_frac*spacing_GHz
    H=(lambda x: np.exp(-np.log(2)*(2*x/W)**2)) if shape=="gauss" else (lambda x: 1/(1+(2*x/W)**2))
    tot=psd(f).sum(); pens=[]; k=np.arange(N)-N//2
    for _ in range(trials):
        off=rng.uniform(-laser_off,laser_off,N)
        fc=off[N//2]+rng.normal(0,5.0) if tracked else 2.8*rng.uniform(-dT/2,dT/2)
        sig=(psd(f-off[N//2])*H(f-fc)).sum()
        xt=sum((psd(f-(kk*spacing_GHz+off[i]))*H(f-fc)).sum() for i,kk in enumerate(k) if kk!=0)
        X=xt/sig; cap=sig/tot; pen=99.0 if 3*X>=1 else -10*np.log10(1-3*X); pens.append(min(99.0,pen-10*np.log10(cap)))
    p=np.array(pens); return dict(median=round(float(np.median(p)),2),p95=round(float(np.percentile(p,95)),2),frac_closed=round(float(np.mean(p>=99)),3))
R={"repro 32λ@200GHz 106 GBd (sim_results: 0.80 / 2.58)":wdm_penalty(32,200,trials=200)}
for sp in (100,75,50):
    for baud in (18,25):
        for lo,lab in ((50,"independent lasers ±50 GHz"),(5,"comb-locked ±5 GHz")):
            for shape in ("gauss","ring"):
                R[f"64λ@{sp}GHz {baud} GBd NRZ, {lab}, {'AWG/flat-top' if shape=='gauss' else '1st-order ring'}"]=wdm_penalty(64,sp,baud=baud,tx_bw=0.75*baud,laser_off=lo,shape=shape,trials=200)
R["64λ@100GHz 25 GBd comb-locked AWG, UNLOCKED filter (20 K drift)"]=wdm_penalty(64,100,baud=25,tx_bw=18.75,laser_off=5,tracked=False,trials=200)
json.dump(R,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"xt64_results.json"),"w"),indent=1)
for k,v in R.items(): print(k,v)

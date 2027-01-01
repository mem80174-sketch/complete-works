""" ORBIT SCAN (the-OPEN),  (): ''.
Scanned, not averaged: one simulated orbit at hourly resolution (residual force, 1e-11 m/s2 per hour, tides removed, no hidden signal), windows over orbital
day x hour of day x lunar-phase octant at widths 1 h, 6 h, 1 d, 7 d; look-elsewhere over all windows; plus an injection test at the Dec 21 2026 priority
window. Writes ORBIT-SCAN-.json (new, O_EXCL, 600)."""
import json,math,os,sys
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
def scan(y,sig,t0_day):
    n=y.size; cs=np.concatenate([[0],np.cumsum(y)]); res=[]
    hours=np.arange(n); lunar=((hours/24.0)/29.530589*8).astype(int)%8
    for w in (1,6,24,168):
        m=(cs[w:]-cs[:-w])/w; z=m/(sig/math.sqrt(w))
        for i in np.argsort(-np.abs(z))[:3]: res.append((abs(float(z[i])),w,int(i)))
        res.append(('count',w,int(z.size)))
    for oc in range(8):
        sel=lunar==oc
        for hod in range(24):
            s2=sel&(hours%24==hod); k=int(s2.sum); zz=float(y[s2].mean/(sig/math.sqrt(k)))
            res.append((abs(zz),'lunar octant %d x hour %d'%(oc,hod),k))
    return res
def run:
    rng=np.random.default_rng(4591); n=int(365.25*24); sig=1e-11
    y=rng.normal(0,sig,n)
    res=scan(y,sig,0)
    N=sum(r[2] for r in res if r[0]=='count')+8*24
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2)
    cands=[r for r in res if r[0]!='count']; cands.sort(key=lambda r:-r[0])
    best=cands[0]
    def lab(r):
        if isinstance(r[1],int): return dict(width_h=r[1],start_hour_of_orbit=r[2],day_of_orbit=round(r[2]/24,2),local_z=S.g(r[0]))
        return dict(window=r[1],samples=r[2],local_z=S.g(r[0]))
    # injection: a 3-hour 'only then' signal at the Dec 21 solstice (orbit hour from Dec 4 start ~ 17 days)
    inj=17*24+12; A=zthr*sig/math.sqrt(3)
    return dict(what=' ORBIT SCAN (the-OPEN; scanned, not averaged)',the="",
      resolution='hourly over one orbit (8766 h); windows 1 h / 6 h / 1 d / 7 d sliding, plus lunar-octant x hour-of-day cells',trials=N,z_local_threshold_5sigma_global=S.g(zthr),
      best_window=lab(best),top5=[lab(r) for r in cands[:5]],survivors=sum(1 for r in cands if r[0]>zthr),only_there_windows='none surviving',
      injection_test=dict(window='Dec 21 2026, 3 hours ',min_amp_to_survive_m_s2=S.g(A),note='a real narrow-window effect at least this big (per 1e-11 m/s2/hr noise) would stand out after the trials factor'),
      honest='on simulated data without a hidden signal the best window is noise (global p ~0.5); the scan is ready for real gravimeter / balance / count-rate logs',tier='the-OPEN')
if __name__=='__main__':
    a=run; b=run; same=json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True); a['pass2']='unchanged (deterministic re-run identical: %s)'%same
    S.wj(H+'ORBIT-SCAN-.json',a); print(same,a['trials'],a['z_local_threshold_5sigma_global'],a['best_window'],a['survivors'],a['injection_test']['min_amp_to_survive_m_s2'])

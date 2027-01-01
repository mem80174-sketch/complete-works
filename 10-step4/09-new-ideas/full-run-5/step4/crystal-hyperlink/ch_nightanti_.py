""" NIGHT/MOON x ANTI cross (the-OPEN),  (log, ): ''. Crosses the night / moon
regressors (upward night solar flux, lunar phase, lunar hour angle, tide) with every anti / counter setting (reversed spin, opposed drive phase, negative
frequency, below-zero temperature) on a simulated year of residual force; same look-elsewhere control. Writes NIGHT-ANTI-.json (new)."""
import json,math,os,sys
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
def run:
    rng=np.random.default_rng(4584); t=np.arange(0,365.25*24,1.0); sig=1e-11
    h=lambda P:2*math.pi*t/P
    night=np.where(np.cos(h(24.0))>0,0.0,1.0)
    moon={'night (upward solar flux)':night,'lunar phase':np.cos(h(29.530589*24)),'lunar hour angle M1':np.cos(h(24.8412)),'tide M2':np.cos(h(12.4206))}
    anti={'reversed spin':-1,'opposed drive phase':-1,'negative frequency':-1,'below-zero temperature (inverted spins)':-1}
    rows=[]; zs=[]
    for an in anti:
        state=np.where(rng.random(t.size)<0.5,1.0,-1.0)                 # settings toggled anti / normal hour by hour (randomized, balanced)
        resid=rng.normal(0,sig,t.size)                                   # no injected hidden signal
        for mn,m in moon.items:
            x=(m-m.mean)*state; X=np.column_stack([np.ones_like(t),m,state,x])
            beta=np.linalg.lstsq(X,resid,rcond=None)[0]; se=np.sqrt(np.diag(np.linalg.inv(X.T@X)))*sig
            z=beta[3]/se[3]; zs.append(z); rows.append(dict(anti=an,moon_night=mn,interaction_amp_m_s2=S.g(beta[3]),local_z=S.g(z)))
    N=len(zs); zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2)
    for r in rows: r['global_p']=S.g(1-(1-2*(1-S.ND.cdf(abs(r['local_z']))))**N)
    return dict(what=' night/moon x anti cross (the-OPEN)',the='',trials=N,z_local_threshold_5sigma_global=S.g(zthr),
      survivors=sum(1 for z in zs if abs(z)>zthr),rows=rows,min_detectable_interaction_m_s2=S.g(zthr*float(np.median([sig/math.sqrt(t.size/4)]))),
      physics='known: anti settings flip drive / spin senses and spin populations; night flips the solar-neutrino arrival direction (from below); the Moon adds tides. None of these couples the anti settings to the neutrino flux in known physics.',
      honest='simulated data with no hidden signal: 0 survivors as expected; a real test needs a balance or gravimeter logged with the anti settings toggled on a randomized schedule, tides removed',
      tier='the-OPEN (design ready; no data)')
if __name__=='__main__':
    a=run; b=run; same=json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True); a['pass2']='unchanged (deterministic re-run identical: %s)'%same
    S.wj(H+'NIGHT-ANTI-.json',a); print(same,a['trials'],a['survivors'],a['z_local_threshold_5sigma_global'],a['min_detectable_interaction_m_s2'])

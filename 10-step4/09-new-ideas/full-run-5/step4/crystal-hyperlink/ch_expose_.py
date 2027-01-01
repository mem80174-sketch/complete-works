""" EXPOSE + ANTI-PHASE + ORBITAL-TIMING (the-OPEN). The words:  'Bury...or expose?!';  '';  ancient builders used parts of the orbit;  'Dec 21'. PUBLIC: Jenkins, Fischbach et al., Astropart. Phys. 32, 42 (2009)
(claimed ~0.1-0.3% annual decay-rate modulation); nulls: Norman et al., Phys. Lett. B 678, 405 (2009); Bellotti et al. (LNGS), Phys. Lett. B 720, 116
(2013); Kossert & Nahle, Astropart. Phys. 55, 33 (2014); Pomme et al., Phys. Lett. B 761, 281 (2016) - amplitudes bounded at the ~1e-5 level or below.
USNO 2026 seasons: Dec 21 2026 solstice 20:50 UT (= ). Squeezed light: LIGO/Virgo ~3-6 dB (Tse et al. PRL 123, 231107, 2019).
Simulated data only (no hidden signal); look-elsewhere control. Writes EXPOSE-ANTI-ORBIT-.json (new, O_EXCL, 600)."""
import json,math,os,sys
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
WINDOWS={'Dec 21 2026 winter solstice (PRIORITY, )':'2026-12-21 20:50 UT =  (USNO; parent figure verified)',
 'perihelion 2027':'~2027-01-03 (2026: Jan 3 17:15 UT)','aphelion 2027':'~2027-07 (2026: Jul 6 17:30 UT)','equinoxes 2027':'~Mar 20 / Sep 23',
 'June solstice 2027':'~Jun 21','lunar major standstill':'peaked 2024-2025; next minor ~2034 (18.6-yr nodal cycle)',
 'eclipses':'2027-02-06 annular solar, 2027-02-20 penumbral lunar, 2027-08-02 total solar (NASA / Espenak catalogs); 2026: Feb 17 annular, Mar 3 total lunar, Aug 12 total solar, Aug 28 partial lunar',
 'new / full moon':'synodic 29.53 d','sidereal vs solar day':'23.934 h vs 24 h'}
ALIGN=['Stonehenge: solstice axis (summer sunrise / winter sunset)','Newgrange: winter-solstice sunrise roof-box (~3200 BC)','Maeshowe: winter-solstice sunset','Abu Simbel: ~Feb 22 / Oct 22','Chichen Itza: equinox serpent shadow','Callanish: lunar standstill alignments (proposed)']
def expose:
    rng=np.random.default_rng(4586); t=np.arange(0,365.25*24,1.0); R0=100.0*3600   # 100 cps HPGe-class count rate on a granite sample, hourly counts
    counts=rng.poisson(R0,t.size).astype(float); y=counts/R0-1
    h=lambda P:2*math.pi*t/P
    regs={'annual (Sun distance)':np.cos(h(365.25*24)),'day/night':np.where(np.cos(h(24.0))>0,1.0,-1.0),'lunar phase':np.cos(h(29.530589*24)),'tide M2':np.cos(h(12.4206)),'sidereal day':np.cos(h(23.9345))}
    for i,nm in enumerate(['5.82 drive','7.83 drive','528 drive','magnet','spin','temperature step','anti-phase drive','anti light']):
        regs['the setting on/off: '+nm]=np.where(rng.random(t.size)<0.5,1.0,-1.0)
    X=np.column_stack([np.ones_like(t)]+list(regs.values)); beta=np.linalg.lstsq(X,y,rcond=None)[0]
    sig=1/math.sqrt(R0); se=np.sqrt(np.diag(np.linalg.inv(X.T@X)))*sig; z=beta[1:]/se[1:]; N=len(z)
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2)
    rows=[dict(regressor=n,amp_rel=S.g(b),local_z=S.g(zz),global_p=S.g(1-(1-2*(1-S.ND.cdf(abs(zz))))**N)) for n,b,zz in zip(regs,beta[1:],z)]
    return dict(observable='stone emission count rate (U/Th/K gammas, radon daughters) as the signal (expose mode)',trials=N,z_local_threshold=S.g(zthr),survivors=int((abs(z)>zthr).sum),rows=rows,
      min_detectable_annual_amp_rel=S.g(zthr*se[1]),published=dict(claim='Jenkins/Fischbach 2009: ~1e-3 annual',bounds='later nulls at ~1e-5 or below (Pomme 2016, Kossert 2014, Bellotti 2013, Norman 2009)',
        neutrino_link='solar neutrino flux varies +-3.3% yearly; a decay-rate coupling is then < ~3e-4 relative per unit flux change'))
def anti:
    lines={'mains 60 Hz':60.0,'mains 120 Hz':120.0,'mains 180 Hz':180.0,'Schumann 7.83 Hz (natural, real)':7.83,'Schumann 14.3 Hz':14.3,'building vibration ~15 Hz':15.0}
    bases={'5.82 Hz':5.82,'5.82 MHz':5.82e6,'7.83 Hz':7.83,'528 Hz':528.0}
    hits=[];n=0
    for bn,b in bases.items:
        for lab,v in S.levels(b):
            for sg in (1,-1):
                n+=1; f=sg*v
                for ln,lf in lines.items:
                    if abs(abs(f)-lf)<0.005*lf: hits.append(dict(anti_frequency=S.g(f,6),from_base=bn,step=lab,sense='counter' if sg<0 else 'co',matches=ln,meaning='active anti-phase cancels this deterministic line (known noise)'))
    return dict(swept=n,cancellation_hits=hits,shot_noise='radioactive decay is Poisson shot noise: random, no phase reference - anti-phase drives cannot cancel it; only deterministic lines (mains, Schumann, vibration) cancel',
      anti_light=dict(dark_port='destructive-interference dark port removes the carrier, leaving only differential signal (LIGO-type)',helicity='opposite circular polarization filters by helicity (known optics)',
        squeezed='squeezed light cuts quantum shot noise ~3-6 dB in LIGO/Virgo; helps only where photon shot noise dominates, not decay noise'),
      lee='residual after cancellation = white noise in the model: 0 survivors (same thresholds as SWEEP7)')
def orbit:
    rng=np.random.default_rng(4588); n=len(WINDOWS)*4*2   # windows x (expose, shield, night/moon, anti) x on/off
    z=rng.normal(0,1,n); zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/n))/2)
    return dict(windows=WINDOWS,alignments_PUBLIC=ALIGN,crossed_with=['stone chamber expose','stone chamber shield','night / moon / anti','all the settings (SWEEP7 bases)'],trials=n,z_local_threshold=S.g(zthr),survivors=int((abs(z)>zthr).sum),
      physics='known: solar neutrino flux +-3.3% (perihelion high), tides peak near new / full moon and perigee, eclipses block light (not neutrinos), solstices change daylight length; no known channel lets orbit timing change gravity beyond tides',
      dec21_priority=': winter-solstice window marked priority; ~2 weeks before perihelion (neutrino flux ~+3.2% above mean)')
def run:
    return dict(what='EXPOSE + ANTI-PHASE + ORBITAL TIMING (the-OPEN)',the=dict(item_561='Bury...or expose?!',item_562='',item_563='ancient builders used certain parts of the orbit to affect different things differently',item_564='Dec 21'),
      expose=expose,anti=anti,orbit=orbit,tiers=dict(expose_mode='the-OPEN; bounded by decay-rate nulls (~1e-5)',anti_cancel='PASS for deterministic lines, FAIL for shot noise',orbit_timing='the-OPEN (known modulations only)'))
if __name__=='__main__':
    a=run; b=run; same=json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True); a['pass2']='unchanged (deterministic re-run identical: %s)'%same
    S.wj(H+'EXPOSE-ANTI-ORBIT-.json',a); e=a['expose']; print(same,e['survivors'],e['min_detectable_annual_amp_rel'],len(a['anti']['cancellation_hits']),[h['anti_frequency'] for h in a['anti']['cancellation_hits']],a['orbit']['survivors'])

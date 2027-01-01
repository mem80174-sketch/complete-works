""" NIGHT / MOON channel (the-OPEN),  (log, ): sun, neutrinos, gravity, nighttime, maybe moonlight as an anti-daylight, tied to the
hidden. PUBLIC: Super-K day/night asymmetry A_DN = (-3.3 +- 1.0 +- 0.5)% for 8B nu-e scattering (PRL 112, 091805, 2014) - flavour regeneration, total flux
unchanged; lunar tidal acceleration 2GMr/d^3; full-moon illuminance ~0.1-0.3 lux vs sunlight ~1e5 lux; superconducting gravimeters ~1e-11 m/s2 after tide
removal (GGP / IGETS). Residual-force correlation search with look-elsewhere control on a simulated year (no real data). Writes NIGHT-MOON-.json."""
import json,math,os,sys,random
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
G=6.674e-11; Mm=7.342e22; Ms=1.989e30; dm=3.844e8; ds=1.496e11; Re=6.371e6
def magnitudes:
    tm=2*G*Mm*Re/dm**3; ts=2*G*Ms*Re/ds**3
    moon_irr=1361*0.25/1.2e5
    return dict(lunar_tidal_accel_m_s2=S.g(tm),solar_tidal_accel_m_s2=S.g(ts),solid_earth_tide_m='~0.3-0.4 m peak vertical (public geodesy)',ocean_loading='cm-level vertical, larger near coasts',
      moonlight_irradiance_full_W_m2=S.g(moon_irr),moonlight_pressure_Pa=S.g(moon_irr/2.998e8),moonlight_vs_sunlight=S.g(0.25/1.2e5),
      night_solar_neutrinos=dict(total_flux_change_through_earth='~1e-11 (optical depth)',flavour_day_night_A_DN='-3.3% (8B nu-e ES, Super-K 2014): more nu-e at night by regeneration; neutral-current total unchanged',
        force_effect='the push direction flips (from below at night); size unchanged to ~1e-11'),
      moon_on_neutrinos='Moon shadow of solar neutrinos only during eclipses, ~5e-12 attenuation; moon emits no relevant neutrinos')
def search:
    rng=np.random.default_rng(4582)
    t=np.arange(0,365.25*24,1.0)               # hours, one year
    sig=1e-11
    def h(P,ph=0): return 2*math.pi*t/P+ph
    tide=1.1e-6*np.cos(h(12.4206))+0.51e-6*np.cos(h(12.0))+0.5e-6*np.cos(h(25.819))+0.35e-6*np.cos(h(23.934))
    resid=rng.normal(0,sig,t.size)               # residual after the standard tide model is removed (known physics); no injected signal
    regs={'solar day (S1, 24 h)':24.0,'day/night (sun up vs down)':None,'lunar day (M1, 24.84 h)':24.8412,'lunar semidiurnal (M2, 12.42 h)':12.4206,'lunar phase (synodic 29.53 d)':29.530589*24,'annual 1/r^2 (365.25 d)':365.25*24,'tide-shape template':'tide'}
    cols=[];names=[]
    for n,P in regs.items:
        if P is None: x=np.where(np.cos(h(24.0))>0,1.0,-1.0); cols.append(x); names.append(n)
        elif P=='tide': cols.append(tide/np.std(tide)); names.append(n)
        else: cols+= [np.cos(h(P)),np.sin(h(P))]; names+= [n+' cos',n+' sin']
    X=np.column_stack([np.ones_like(t)]+cols)
    beta,res,rk,sv=np.linalg.lstsq(X,resid,rcond=None)
    cov=np.linalg.inv(X.T@X)*sig**2; se=np.sqrt(np.diag(cov))
    z=beta[1:]/se[1:]; N=len(z)
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2)
    rows=[dict(regressor=n,amp_m_s2=S.g(b),local_z=S.g(zz),global_p=S.g(1-(1-2*(1-S.ND.cdf(abs(zz))))**N),solar_only=('solar' in n or 'day/night' in n or 'annual' in n)) for n,b,zz in zip(names,beta[1:],z)]
    # injection test: smallest lunar-day amplitude that survives 5 sigma global
    amin=zthr*float(np.median(se[1:]))
    return dict(samples=int(t.size),noise_m_s2_per_hour=sig,trials=N,z_local_threshold_5sigma_global=S.g(zthr),rows=rows,survivors=int((np.abs(z)>zthr).sum),
      min_detectable_amp_m_s2=S.g(amin),solar_vs_lunar='solar-only regressors (S1, day/night, annual) kept separate from lunar ones (M1, M2, phase, tide)')
def run:
    return dict(what=' NIGHT / MOON channel (the-OPEN)',the='',
      magnitudes=magnitudes,correlation_search=search,
      honest=['Moonlight is reflected sunlight, ~2e-6 of daylight; its pressure ~1e-11 Pa.','Night neutrinos come up through Earth with the same total flux; only their flavour mix shifts ~3% (measured).',
        'Lunar tides (~1e-6 m/s2) are real and large; any residual-force test must subtract them first. On a simulated year with no hidden signal, nothing survives; a real lunar-locked residual would need ~%s m/s2 to survive 5 sigma global with a 1e-11 m/s2 gravimeter.'],
      tiers=dict(moonlight_force='FAIL (tiny)',night_neutrino_flux_change='FAIL (total), PASS (flavour -3% known)',tide='known physics',hidden_lunar_residual='the-OPEN (testable with gravimeter data)'))
if __name__=='__main__':
    a=run; b=run; same=json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True)
    a['honest'][2]=a['honest'][2]%a['correlation_search']['min_detectable_amp_m_s2']; a['pass2']='unchanged (deterministic re-run identical: %s)'%same
    S.wj(H+'NIGHT-MOON-.json',a); cs=a['correlation_search']; print(same,cs['survivors'],cs['z_local_threshold_5sigma_global'],cs['min_detectable_amp_m_s2'],a['magnitudes']['lunar_tidal_accel_m_s2'],a['magnitudes']['moonlight_pressure_Pa'])

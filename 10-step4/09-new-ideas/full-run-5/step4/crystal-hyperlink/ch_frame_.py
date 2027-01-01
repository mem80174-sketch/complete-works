""" HANDEDNESS FRAME (the-OPEN),  (): '' - Coriolis as the
analog of a hidden pathway that sets handedness. Modelled as a background frame vector coupling to spin: H = -b . sigma (SME-type). Two cases: frame tied to
Earth's spin axis (sign ~ sin lat, no sidereal term) and frame fixed in space (sidereal modulation). PUBLIC bounds. Writes FRAME-.json."""
import json,math,os,sys
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
g=S.g; Om=7.292e-5; hbar_eVs=6.582e-16
def scale:
    rot=hbar_eVs*Om
    return dict(earth_rotation_spin_energy_eV=g(rot),note='a spin in a rotating frame sees an energy shift hbar*Omega (the spin-rotation / "gyroscopic" term): 4.8e-20 eV; comagnetometers measure Earth rotation through it (e.g. Venema et al. PRL 1992; Gemmel et al. 2010)',
        bounds_PUBLIC=[dict(test='Eot-Wash spin-polarized torsion pendulum (Heckel et al. PRD 78 (2008) 092006)',particle='electron',limit='|b_perp| < ~1e-22 eV (sidereal), |b_z| ~ 1e-21 eV'),
            dict(test='K-3He comagnetometer (Brown et al. PRL 105 (2010) 151604)',particle='neutron',limit='|b_perp| < ~4e-24 eV'),
            dict(test='3He-129Xe comagnetometer (Allmendinger et al. PRL 112 (2014) 110801)',particle='neutron',limit='|b_perp| < ~8e-25 eV'),
            dict(test='SME data tables (Kostelecky & Russell, Rev. Mod. Phys. 83 (2011) 11; annual updates)',particle='all',limit='CPT-odd spin couplings tested to 1e-22..1e-27 eV depending on particle')],
        reading='a hidden handedness frame coupling to spin must be below ~1e-24 eV for neutrons: <~2e-5 of the Earth-rotation spin term')
def cases:
    lats=[('Super-K',36.4),('Gran Sasso',42.4),('SNO',46.5),('equator',0.0),('SUPL',-37.1),('IceCube',-89.99)]
    earth=[dict(site=n,lat=l,vertical_projection=round(math.sin(math.radians(l)),3),sign='+' if l>0.5 else ('0' if abs(l)<0.5 else '-')) for n,l in lats]
    return dict(earth_axis_frame=dict(like='Coriolis exactly: coupling ~ b (z_axis . vertical) = b sin(lat): flips sign N/S, zero at equator, steady over a day (no sidereal term)',rows=earth,
                    test='compare matched vs flipped spin at N and S sites; a real frame term flips with hemisphere; the known Earth-rotation term (4.8e-20 eV) does exactly this and must be subtracted'),
                space_fixed_frame=dict(like='frame fixed to the galaxy / CMB / the "pathway" direction: horizontal components rotate once per SIDEREAL day (23 h 56 m 4 s), not solar day',
                    test='fit sidereal vs solar 24 h harmonics; the sidereal/solar split separates a space-fixed frame from day/night (thermal, human) effects; over a year the two phase-slip by 24 h'))
def search:
    rng=np.random.default_rng(4607); hrs=np.arange(0,365.25*24,0.5); sid=2*math.pi*hrs/23.9345; sol=2*math.pi*hrs/24.0
    sig=1e-23; y=rng.normal(0,sig,hrs.size)    # eV per half-hour point, comagnetometer class; no hidden frame
    X=np.column_stack([np.ones_like(hrs),np.cos(sid),np.sin(sid),np.cos(2*sid),np.sin(2*sid),np.cos(sol),np.sin(sol)])
    b,*_=np.linalg.lstsq(X,y,rcond=None); res=y-X@b; s2=res.var*np.linalg.inv(X.T@X).diagonal
    z=np.abs(b/np.sqrt(s2))[1:]; N=6*2*3   # 6 harmonics x 2 hemispheres x 3 spin species
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2)
    amp_min=zthr*sig*math.sqrt(2/hrs.size)
    return dict(points=int(hrs.size),trials=N,z_local_threshold_5sigma_global=g(zthr),max_local_z=g(float(z.max)),survivors=int((z>zthr).sum),
        min_sidereal_amp_eV=g(amp_min),note='simulated one year at 1e-23 eV per half-hour point (no hidden frame); sidereal, 2x sidereal and solar terms fitted; hemisphere sign flip compared N vs S')
if __name__=='__main__':
    def build: return dict(what=' HANDEDNESS FRAME (the-OPEN)',the='""',scale_and_bounds=scale,frame_cases=cases,sidereal_search=search,
        tie='hidden pathway (PATHWAY / MIST / REJECTION) given a direction = an SME-like background vector; twisted helix inverse (SHADOW) sets which hand it favours; hemisphere module gives the N/S sign',
        verdict='the analogy is physically exact in form (rotation -> spin energy hbar*Omega, sign ~ sin lat). A hidden frame of this type is bounded at <~1e-24 eV for neutrons, <~1e-22 eV for electrons; 0 survivors on simulated data; real comagnetometer logs at N and S sites are the test.',tier='the-OPEN')
    a=build; b=build; a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True))
    S.wj(H+'FRAME-.json',a); s=a['sidereal_search']; print(a['pass2'],a['scale_and_bounds']['earth_rotation_spin_energy_eV'],s['trials'],s['z_local_threshold_5sigma_global'],s['max_local_z'],s['survivors'],s['min_sidereal_amp_eV'])

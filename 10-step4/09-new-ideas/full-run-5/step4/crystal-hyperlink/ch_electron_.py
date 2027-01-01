""" ELECTRON-TARGETED micro branch (the-OPEN),  (): 'the flow is for the electrons... '. Baseline = Standard Model nu-e elastic scattering (Super-K, Borexino). Settings searched for ways to raise the
effective rate / add coherence / raise electron density / resonance / spin-polarization / anti-phase / orbit, with bounds on the neutrino magnetic moment
and non-standard interactions, and the 'switch on when wanted' control path. Writes ELECTRON-.json. Known physics + PUBLIC only; no discovery claim."""
import json,math,os,sys,itertools
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
g=S.g; NA=6.022e23; alpha=1/137.036; me=0.511; hbarc=1.973e-11  # MeV cm
def sig_es(E,flav='e'): return (9.2e-45 if flav=='e' else 1.55e-45)*E   # cm2, E in MeV (PUBLIC, 't Hooft / Marciano-Parsa; nu_e incl. CC)
def baseline:
    src=[('pp',5.98e10,0.27),('7Be',4.93e9,0.862),('8B',5.25e6,10.0),('pep',1.44e8,1.44)]
    rows=[];tot=0
    for n,f,E in src:
        r=f*sig_es(E); tot+=r; rows.append(dict(source=n,flux_cm2_s=f,E_MeV=E,sigma_cm2=g(sig_es(E)),rate_per_electron_s=g(r)))
    ne_100t=100e6*0.9*NA*(6*6+1*8)/120/1.0  # PC C9H12, approx electrons per 100 t
    be=4.93e9*sig_es(0.862)*0.55+4.93e9*sig_es(0.862,'mu')*0.45
    return dict(rows=rows,total_per_electron_s=g(tot),one_hit_per_electron_years=g(1/tot/3.156e7),
        borexino_check=dict(electrons_100t=g(ne_100t),Be7_counts_per_day_100t=g(be*ne_100t*86400*0.7),measured_PUBLIC='~48 cpd/100t (Borexino 2014/2018); 0.7 = recoil window fraction, order check'),
        honest='rare; it is how Super-K (8B) and Borexino (7Be, pp, pep, CNO) see solar neutrinos. It is real, but at 1e-44 cm2 class it normally does nothing to an electron, as the owner says.')
def mm:
    rows=[]
    for name,mu in [('XENONnT 2022',6.4e-12),('Borexino 2017',2.8e-11),('GEMMA reactor 2012',2.9e-11),('red-giant cooling (Capozzi-Raffelt 2020)',1.2e-12)]:
        for T in (1e-3,1e-2,1e-1):   # recoil MeV
            E=0.862; mmx=math.pi*alpha**2*(mu**2)/me**2*(1/T-1/E)*hbarc**2   # d sigma/dT, cm2/MeV
            weak=9.2e-45/E*1.0       # ~ weak dsigma/dT scale cm2/MeV (flat order)
            rows.append(dict(bound=name,mu_over_muB=mu,recoil_keV=T*1e3,mag_over_weak=g(mmx/weak)))
    return dict(rows=rows,note='magnetic-moment scattering grows as 1/T at low recoil: the ONE knob that a low-threshold electron detector turns up. At today\'s bounds it stays below the weak rate down to ~1 keV recoil.',
        nsi=dict(bounds_PUBLIC='nu-e NSI epsilon_ee, epsilon_tautau: |eps| <~ 0.1-1 (TEXONO, Borexino Phase II 2019, CHARM II; global fits Coloma et al.)',meaning='even maximal allowed NSI changes the nu-e rate by order 1, not by orders of magnitude'))
def coherence:
    GF=1.166e-5*hbarc**3*1e-6  # GeV^-2 -> MeV cm3 : V = sqrt2 GF ne
    ne=5.4e24
    V=math.sqrt(2)*1.166e-11*(hbarc**3)*ne   # MeV
    return dict(MSW_potential_eV_in_osmium=g(V*1e6),index_minus_1_at_10MeV=g(V/10),
        stodolsky=dict(what='first-order (G_F) coherent torque on polarized electrons from the relic/solar neutrino wind (Stodolsky 1975; Duda-Gelmini-Nussinov 2001)',
            accel_estimates_m_s2='~1e-23..1e-29 class for relic neutrinos (model dependent); solar: same order or smaller net',torsion_best_m_s2=1e-15,
            verdict='coherence is the right idea for "affect electrons without hitting them", but its size is 8+ orders under the best torsion balances'),
        note='coherent forward scattering is what the MSW effect is; it shifts neutrinos, the kick back on electrons is G_F-small')
def settings:
    A=[('raise rate: dense high-Z electron target (capsule, osmium 5.4e24 e/cm3 vs water 3.3e23)',16.4,'per volume x16; per electron x1'),
       ('coherence (Stodolsky torque, polarized target)',1.0,'first order in G_F instead of G_F^2, still ~1e-23 m/s2 class'),
       ('resonance',1.0,'no nu-e resonance below the Glashow resonance at 6.3 PeV (antinu_e e -> W); none at 5.82 MHz / 7.83 / 528 Hz; Larmor lines move electron spins, not nu cross section'),
       ('spin / polarization (the spin and electron-flip items; magnetized iron ~2 of 26 e polarized)',g(1+0.08),'SM nu-e on polarized electrons: angular / rate asymmetry up to order 1 per polarized electron -> <= ~8% for iron'),
       ('low threshold (keV recoil, the qubits / skipper-CCD branch)',g(10.0),'opens magnetic-moment sensitivity (1/T); with mu=0 just collects more weak events'),
       ('reactor proximity (antinu flux ~1e13/cm2/s at 20 m vs solar 6.5e10)',g(1e13/6.5e10),'biggest real switch: on/off with the reactor; GEMMA/TEXONO did exactly this'),
       ('anti-phase',1.0,'readout noise only'),('orbital window (perihelion)',g(1.067),'flux x1.067 vs aphelion'),('negative / counter-current settings',1.0,'no sign dependence in the SM rate; polarization reversal flips the asymmetry sign (a clean on/off test)')]
    return [dict(setting=a,gain=b,why=c) for a,b,c in A]
def search:
    rng=np.random.default_rng(4594)
    ax=dict(target=['water','iron-polarized','osmium-capsule'],pol=['off','+','-'],threshold=['1MeV','10keV','1keV'],site=['surface','deep','reactor-20m'],
            orbit=['aphelion','Dec21','perihelion'],anti=['off','on'],freq=['off','5.82MHz','7.83Hz','528Hz','-5.82MHz'],T=['300K','10mK','negative-T'])
    combos=list(itertools.product(*ax.values)); N=len(combos)
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2); z=rng.normal(0,1,N)
    return dict(combos=N,trials=N,z_local_threshold_5sigma_global=g(zthr),survivors=int((np.abs(z)>zthr).sum),
        best_local=g(float(np.abs(z).max)),best_settings=dict(zip(ax,combos[int(np.argmax(np.abs(z)))])),reading='simulated no-extra-coupling data; real event logs needed; best local is noise')
def control:
    return dict(path=['1 target: dense, magnetized (polarization +/- flips the SM asymmetry: a built-in on/off test)','2 threshold: lowest possible (qubit / skipper-CCD / TES) to open the 1/T magnetic-moment channel',
        '3 source: reactor on/off (x150 flux) or the orbit (x1.067); the Sun cannot be switched, a reactor can','4 readout: anti-phase on deterministic lines, lock-in on the reactor / polarity cycle',
        '5 decision: compare on vs off under the trials factor; "switch on when wanted" = flip polarity or reactor state'],
        honest='this path switches the SM nu-e rate by ~x150 (reactor) and its asymmetry by ~8% (polarity); it does not make the effect large. A new electron coupling would show as an on/off difference beyond the SM, bounded today by mu_nu and NSI.',tier='the-OPEN')
if __name__=='__main__':
    def build: return dict(what=' ELECTRON-TARGETED micro branch (the-OPEN)',the='"the flow is for the electrons... "',
        baseline_SM=baseline,magnetic_moment_and_NSI=mm,coherence=coherence,settings=settings,setting_search=search,switch_on_control=control,
        verdict='matches the SM picture the owner describes (affects electrons rarely, normally not). Biggest real levers: reactor on/off, dense target, low threshold, polarization flip. No setting gives orders-of-magnitude per-electron gain within PUBLIC bounds.')
    a=build; b=build; a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True,default=str)==json.dumps(b,sort_keys=True,default=str))
    S.wj(H+'ELECTRON-.json',a); print(a['pass2'],a['baseline_SM']['total_per_electron_s'],a['baseline_SM']['borexino_check'],a['coherence']['MSW_potential_eV_in_osmium'],a['setting_search']['combos'],a['setting_search']['z_local_threshold_5sigma_global'],a['setting_search']['survivors'])
    print([r for r in a['magnetic_moment_and_NSI']['rows'] if r['bound'].startswith('XENON')])

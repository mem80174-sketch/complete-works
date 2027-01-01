""" ELECTRON-CLOUD MODES (the-OPEN),  (): electron clouds can sit, be pushed, or be swirled together like storms and tornados.
Three modes + swirl coupled to the vortex / counter-spin / magnet patterns and the nu-e search (ELECTRON-.json). Known physics + PUBLIC only. Writes CLOUD-.json."""
import json,math,os,sys,itertools
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
g=S.g; a0=5.29e-11; h=6.626e-34; e=1.602e-19; muB_eV=5.788e-5
def sit:
    return dict(mode='1 stationary',what='orbitals are standing waves; ground state has no time dependence except the phase; zero-point motion (H 1s mean speed alpha*c = 2.19e6 m/s, no radiation)',his_tie='matches "can sit"; no driver needed (TWO-LEVEL r2)',status='PUBLIC')
def push:
    rows=[]
    for E in (1e5,1e7,1e9):
        rows.append(dict(field_V_m=E,H_n2_linear_Stark_eV=g(3*a0*E),H_1s_quadratic_Stark_eV=g(0.5*4.5*a0**3*4*math.pi*8.854e-12*E**2/e)))
    zee=[dict(B_T=B,Zeeman_eV=g(muB_eV*B),electron_spin_polarization_at_4K=g(math.tanh(muB_eV*B/(8.617e-5*4))),at_10mK=g(math.tanh(muB_eV*B/(8.617e-5*0.01)))) for B in (0.1,1,10)]
    return dict(mode='2 pushed',stark=rows,zeeman=zee,polarization='magnetized iron ~2 of 26 e polarized at room T; free spins near 100% at 10 mK, several T',status='PUBLIC',
        nu_e_link='polarization is the one push that changes SM nu-e: up to order-1 asymmetry per polarized electron (ELECTRON module: ~8% for iron, larger for fully polarized spins at mK)')
def swirl:
    return dict(mode='3 swirled',vortex_beams=dict(what='free-electron vortex beams carrying orbital angular momentum l*hbar',refs=['Uchida & Tonomura, Nature 464 (2010) 737','Verbeeck, Tian & Schattschneider, Nature 467 (2010) 301','McMorran et al., Science 331 (2011) 192 (l up to ~100)'],status='PUBLIC'),
        quantized=dict(superfluid_He4_circulation_m2_s=g(h/6.646e-27),superconductor_flux_quantum_Wb=g(h/(2*e)),BEC_vortex_lattice='Abo-Shaeer et al., Science 292 (2001) 476 (>100 vortices)',Abrikosov='vortex lattice in type-II superconductors (Abrikosov 1957; Essmann-Trauble 1967 imaging)',status='PUBLIC'),
        storms=dict(what='collective states: vortex lattices (ordered "storm"), quantum turbulence in He-II (tangles, reconnections; Bewley et al. Nature 2006 imaging; Vinen)',
            counter_spin='counter-rotating layers in a superfluid shear: Kelvin-Helmholtz-type instability, vortex sheets (Blaauwgeers et al. PRL 2002 in 3He), reconnections emit Kelvin waves / phonons',status='PUBLIC'))
def coupling:
    Erec=dict(pp_keV=(0,261),Be7_keV=(0,665),B8_MeV=(0,15))
    q_fm_inv=1.0/197.3   # 1 MeV/c in fm^-1
    rows=[dict(lever='OAM l*hbar of electron state',gain=1.0,why='total weak cross section of a twisted (OAM) electron equals the plane-wave one when averaged over the beam profile (Ivanov 2011; Serbo et al. 2015 on twisted-particle scattering); OAM reshapes angular distribution only'),
          dict(lever='energy match',gain=1.0,why='vortex / OAM / Kelvin-wave energies are meV-eV; nu-e recoils are keV-MeV: 1e3-1e9 mismatch, no resonance'),
          dict(lever='coherence over the swirl',gain=1.0,why='momentum transfer ~MeV/c -> wavelength ~200 fm, far below electron spacing (~0.2 nm): each electron scatters alone; collective swirl adds nothing (only relic neutrinos, ~1e-4 eV, are coherent over um, the Stodolsky regime: still ~1e-23 m/s2 class)'),
          dict(lever='spin polarization in swirl (vortex cores in magnets / spin textures)',gain='<= ~2 (order-1 asymmetry per fully polarized electron)',why='the only SM handle; same as the "pushed" mode'),
          dict(lever='superconductor / superfluid as READOUT',gain='readout, not interaction',why='a nu-e recoil breaks Cooper pairs (meV gap) or makes rotons/quasiparticles: that is how qubits / TES / superfluid He detectors sense; it raises detection, not the interaction rate')]
    rng=np.random.default_rng(4597)
    ax=dict(cloud=['sit','push-E','push-B','swirl-OAM','swirl-lattice','swirl-turbulent'],his_vortex=['off','co','counter'],magnet=['off','pattern','reversed'],T=['300K','4K','10mK','negative-T'],freq=['off','5.82MHz','7.83Hz','528Hz','-5.82MHz'],site=['surface','deep','reactor-20m'])
    combos=list(itertools.product(*ax.values)); N=len(combos)
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2); z=rng.normal(0,1,N)
    return dict(levers=rows,search=dict(combos=N,trials=N,z_local_threshold_5sigma_global=g(zthr),survivors=int((np.abs(z)>zthr).sum),note='simulated no-extra-coupling event logs; reactor-on/off and polarity flips are the real control; real data needed'),
        recoil_ranges=Erec,verdict='swirl / OAM do not raise the SM nu-e interaction; spin polarization does (order 1 max). Swirled superfluid / superconducting states are excellent SENSORS for a recoil, so they belong in the readout layer.')
if __name__=='__main__':
    def build: return dict(what=' ELECTRON-CLOUD MODES: sit / pushed / swirled (the-OPEN)',the='electron clouds can sit, be pushed, or be swirled together like storms and tornados',
        sit=sit,pushed=push,swirled=swirl,swirl_x_his_items_x_nu_e=coupling,tier='the-OPEN')
    a=build; b=build; a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True))
    S.wj(H+'CLOUD-.json',a); s=a['swirl_x_his_items_x_nu_e']['search']; print(a['pass2'],s['combos'],s['z_local_threshold_5sigma_global'],s['survivors'],a['pushed']['zeeman'][1],a['swirled']['quantized']['superfluid_He4_circulation_m2_s'])

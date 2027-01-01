""" ACCRETION -> CONDENSE -> JET branch (the-OPEN),  (). PUBLIC physics + lab references only. The plasma/ion items are SEALED
(named only, log  lane): the open file names them and gives no build detail; the pairing pointer goes to sealed--fin11/. Writes JET-.json."""
import json,math,os,sys,itertools
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
g=S.g; c=2.998e8; G=6.674e-11; Msun=1.989e30
def physics:
    M=6.5e9*Msun; rg=G*M/c**2
    eff=dict(fusion_H_to_He=0.007,accretion_Schwarzschild=0.057,accretion_max_Kerr=0.42,BZ_jet_max_over_accretion='>1 in MAD state (Tchekhovskoy et al. 2011: ~140%)')
    # BZ: P ~ (kappa/4pi c) Phi^2 Omega_H^2 (Gaussian) -> order for M87 from public: ~1e43-1e44 erg/s
    return dict(accretion='gas spirals in through a disk; MRI turbulence carries angular momentum out; up to 6-42% of rest mass radiated (vs 0.7% for fusion)',efficiency=eff,
        blandford_znajek='Blandford & Znajek 1977: magnetic field threading a spinning hole extracts the hole\'s ROTATIONAL energy into a Poynting-flux jet; P ~ (kappa/4 pi c) Phi_B^2 Omega_H^2',
        M87=dict(mass_Msun=6.5e9,r_g_m=g(rg),jet_power_erg_s='~1e43-1e44 (EHT 2019/2021; public)',status='PUBLIC'),
        condense_note='"condense" maps to the disk compressing and heating gas, and to field-line pile-up (magnetically arrested disk); the hole does not store light to re-emit it: jets draw on spin + disk, light that crosses the horizon stays in',
        gravity_note='the conversion does not add gravity: energy leaving in the jet LOWERS the hole\'s mass (spin-down); gravity is set by total mass-energy. Matter falling in raises it.',status='PUBLIC')
def icecube:
    return [dict(source='TXS 0506+056 blazar',year=2017,what='IC-170922A (~290 TeV) during a gamma-ray flare; 3.0 sigma coincidence; 2014-15 archival neutrino excess 3.5 sigma',ref='IceCube et al., Science 361 (2018) eaat1378 and 147',status='PUBLIC'),
            dict(source='NGC 1068 Seyfert galaxy',year=2022,what='79 events excess at 4.2 sigma, TeV neutrinos with little GeV-TeV gamma: neutrinos from a gamma-opaque core near the hole (corona), not the jet',ref='IceCube, Science 378 (2022) 538',status='PUBLIC'),
            dict(reading='black-hole engines DO make neutrinos (hadronic pp / p-gamma, pion decay): real tie between the "super beams" and the neutrino branches. They are ordinary neutrinos, not hidden matter.')]
def lab:
    refs=[('Caltech (Bellan) spheromak / MHD jets','plasma jets launched by twisted magnetic fields; kink and collimation like astrophysical jets','Hsu & Bellan 2003; Bellan 2018'),
          ('MAGPIE (Imperial College) radial wire-array jets','Z-pinch-driven, magnetically collimated jets, ~100-200 km/s; scaled to young-star jets','Lebedev et al. 2005; Suzuki-Vidal'),
          ('Laser-driven jets with external B (LULI / Omega)','~20 T field collimates an expanding plasma into a jet','Albertazzi et al., Science 346 (2014) 325'),
          ('Princeton MRI experiment','magnetorotational instability seen in a rotating liquid-metal flow (the accretion-disk turbulence engine)','Wang et al., PRL 129 (2022) 115001'),
          ('Rotational superradiance in a water vortex','energy extraction from a spinning flow by waves (the analog of BH spin extraction)','Torres et al., Nature Physics 13 (2017) 833'),
          ('Analog horizons','water-wave and BEC horizons reproduce wave kinematics only, not gravity','Weinfurtner 2011; Steinhauer 2016/2019')]
    build=dict(his_parts_open=['vortex (spinning flow = disk)','counter-spin layers (shear = MRI drive)','magnetic patterns (threading field = BZ field)','dense capsule (central mass stand-in, no gravity effect at lab scale)'],
        his_parts_sealed='the plasma/ion items: SEALED, named only; pairing pointer in sealed--fin11/JET-SEALED-POINTER-.json',
        analog='spinning conducting fluid or plasma + threading field + shear layers = MRI + rotational superradiance + magnetically collimated outflow; the dense capsule sits at the axis as the stand-in "hole"')
    ends=[dict(output='particles',expect='ions/electrons along the axis at km/s; no neutrinos (needs ~GeV-PeV protons); radiation-safety class depends on the sealed plasma parameters'),
          dict(output='field',expect='twisted axial field, kink at the q~1 limit (Kruskal-Shafranov): measurable by B-dot probes'),
          dict(output='light',expect='line emission + bremsstrahlung from the plasma; in a fluid analog, none'),
          dict(output='force',expect='thrust = mdot * v (rocket law); the capsule at the axis feels only the reaction and its own weight; gravity of the capsule unchanged (lab mass ~kg gives 1e-10 m/s2 at 1 m whether or not the jet runs)')]
    return dict(references_PUBLIC=[dict(lab=a,shows=b,ref=c) for a,b,c in refs],build=build,jet_end_outputs=ends)
def hidden:
    return dict(status='OPEN QUESTION (the "makes hidden stuff")',bounds=[
        'neutrino output of TXS / NGC 1068 is fit by hadronic models; no extra component required (IceCube 2018/2022)',
        'axion-like particles from jets/AGN: searched via gamma-ray spectral irregularities (Fermi-LAT NGC 1275 2016; H.E.S.S. PKS 2155-304 2013): g_agamma < ~5e-12 GeV^-1 in 0.5-5 neV',
        'dark photons / light hidden particles: stellar cooling and SN1987A bound couplings well below what would add measurable mass',
        'Penrose/BZ energy balance closes on EHT + jet-power data at the order level; no missing-energy channel seen'],
        lab_test='at the jet end: compare force, light, field and particle counts on vs off with the trials factor; a hidden channel would show as missing energy in the power balance (input electrical = heat + light + kinetic + field)')
def balance:
    rng=np.random.default_rng(4596); ax=dict(spin=['co','counter'],field=['off','weak','strong','reversed'],capsule=['none','dense'],shear=['off','on'],freq=['off','5.82MHz','7.83Hz','528Hz'],T=['300K','77K'])
    combos=list(itertools.product(*ax.values)); N=len(combos)*4
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2); z=rng.normal(0,1,N)
    return dict(combos=len(combos),channels=4,trials=N,z_local_threshold_5sigma_global=g(zthr),survivors=int((np.abs(z)>zthr).sum),
        missing_energy_floor='calorimetric balance at ~1e-3 of input power is routine; a hidden channel below that is unseen',note='simulated on/off data with no hidden channel; real runs needed')
if __name__=='__main__':
    def build: return dict(what=' ACCRETION -> CONDENSE -> JET branch (the-OPEN)',the='black holes pull in energy and light, condense it, release it through "super beams"; helps gravity and makes the hidden stuff',
        physics=physics,icecube=icecube,lab_analog=lab,hidden=hidden,jet_end_search=balance,tier='the-OPEN',
        verdict='real: accretion is the most efficient known engine (to 42%), BZ jets tap spin, BH cores make high-energy neutrinos (NGC 1068). Not supported: that jets add gravity (they remove mass-energy) or make hidden matter (bounded, open). Lab analogs reproduce the flow/field physics, not the gravity.')
    a=build; b=build; a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True))
    S.wj(H+'JET-.json',a)
    sd='/workspace/legal/09-new-ideas/full-run-/sealed--fin11/'
    S.wj(sd+'JET-SEALED-POINTER-.json',dict(what='SEALED pointer for  jet lab analog',pairs='the plasma/ion items ( lane; named only) x vortex / counter-spin / magnetic patterns / dense capsule',
        note='no parameters written; fusion / plasma-propulsion detail stays sealed + lawyer flag; open file JET-.json carries none'))
    j=a['jet_end_search']; print(a['pass2'],j['trials'],j['z_local_threshold_5sigma_global'],j['survivors'])

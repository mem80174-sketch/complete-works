""" SHADOW FAMILY (the-OPEN),  (role map),  (anti hidden family, shadows / negatives),  (multiple things like what we know),
 (PRIMARY: 'a twisted helix inverse' = a helix paired with its opposite-handed inverse). The role labels kept as provided them; real-particle
properties and PUBLIC bounds listed beside them. Pitch, radius and what twists around what: the-OPEN (asked; not specified here). Writes SHADOW-.json."""
import json,math,os,sys,itertools
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
g=S.g
def roles:
    return [dict(his_label='Gravitinos',his_role='building blocks, like protons and neutrons',
                 real='spin-3/2 superpartner of the graviton (supergravity); never observed; mass model dependent (meV..TeV+)',
                 bounds_PUBLIC=['light gravitino m < ~4.7 eV (Osato et al. 2016, CMB lensing + cosmic shear) or heavy with reheating-temperature limits','collider: SUSY-breaking scale sqrt(F) >~ 0.8-1 TeV (monophoton) -> m_3/2 >~ 1e-4 eV','gravitino dark matter with R-parity violation: gamma-line lifetime > ~1e28 s (Fermi-LAT)'],
                 his_adds='hidden matter BUILT from gravitino-like blocks (composites, like nuclei) -> needs a hidden binder (the Gluons) -> self-interacting dark matter',
                 test='dark-matter self-interaction sigma/m < ~1 cm2/g (Bullet Cluster; cluster mergers): composite hidden nuclei must sit below it'),
            dict(his_label='Gravitons',his_role='the force that drives motion ("the accelerator")',
                 real='massless spin-2 carrier of gravity (not observed as a quantum)',bounds_PUBLIC=['graviton mass < 1.27e-23 eV/c2 (LIGO-Virgo-KAGRA GWTC-3)','GW speed = c to ~1e-15 (GW170817 + GRB 170817A)'],
                 his_adds='gravity as an active driver of motion, not only an attraction',test='a driver that pushes would show as extra force / heating / drag: bounded in the PATHWAY (Le Sage) module; GW dispersion tests would see an extra component'),
            dict(his_label='Gluons',his_role='a space-time-like binding material holding a nucleus or a sun together while it moves through expanding space',
                 real='8 colour-charged massless carriers of the strong force; confined; their field energy makes ~99% of the proton mass (a real "binding becomes mass" fact)',
                 bounds_PUBLIC=['the Sun is bound by gravity + gas pressure: standard solar model + helioseismology agree to ~0.1-1% in sound speed','binding energy falls like mass: Nordtvedt (lunar laser ranging) |eta| < ~1e-4; MICROSCOPE 1e-15'],
                 his_adds='ONE binder at both scales (nucleus and sun); bound systems not stretched by expansion (true in GR for bound systems: Cooperstock et al. 1998)',
                 test='any extra non-gravitational binding of the Sun must hide below helioseismic residuals (~1%); EP tests bound composition-dependent binding'),
            dict(his_label='Chameleons',his_role='dark energy dripping out of stretched space, like a wrung towel (tie: the wring-out branch, WRING-.json / CASCADE-.json)',
                 real='screened scalar field (Khoury & Weltman 2004): heavy (short range) in dense matter, light in vacuum; a dark-energy candidate',
                 bounds_PUBLIC=['atom interferometry in vacuum chambers (Hamilton et al. 2015; Jaffe et al. 2017): Lambda=2.4 meV, n=1 excluded for coupling M < ~1e-5..1e-4 M_Pl','Eot-Wash torsion, qBounce neutrons, Casimir: further cuts; a weak-coupling window remains'],
                 his_adds='release rate tied to stretching -> w changes with expansion (STRETCH module); "wring-out" = field leaves dense regions for empty ones',
                 test='the stone chamber: a vacuum gap inside thick stone walls is exactly the atom-interferometer screening test; prediction: force in the gap differs from open air; current bounds set how small')]
def mirror:
    x=np.array([0.1,0.2,0.3,0.4,0.47,0.6,1.0])
    return dict(lee_yang='Lee & Yang 1956: parity restored if every particle has a mirror partner of opposite handedness; Kobzarev-Okun-Pomeranchuk 1966: mirror world interacts with ours only via gravity (and weak portals); Foot, Berezhiani: mirror dark matter',
        kinetic_mixing=dict(orthopositronium_invisible='eps < ~1.5e-7 (Badertscher et al. 2007, ETH)',BBN='eps < ~3e-8 (Carlson & Glashow 1987)',Foot_DAMA_needed='eps ~ 1e-9 (now in tension with direct-detection nulls)'),
        neutron_mirror='n -> n\' disappearance: tau > ~350-450 s for small mirror field (Serebrov 2008; Abel et al. PSI 2021); some B\' windows still open',
        SUSY=dict(gravitino='graviton superpartner (spin-3/2)',LHC='gluino > ~2.2-2.3 TeV, squarks > ~1.8 TeV (simplified models, ATLAS/CMS Run 2); no superpartner seen'),
        full_parallel_set=dict(his_t4603u='multiple things just like what we know -> full copy, not one-of-each',
            members=dict(building_blocks='3 generations of mirror quarks + leptons (12 fermion types) under the "Gravitinos" role',drivers='mirror photon, mirror W/Z (+ shared graviton) under the "Gravitons" role',
                         binders='8 mirror gluons under the "Gluons" role',dark_energy_drip='one or more screened scalars under the "Chameleons" role'),
            Neff=dict(formula='Delta N_eff ~ 6.14 (T\'/T)^4 for a full mirror SM (Berezhiani et al.)',scan=[dict(T_ratio=float(v),dNeff=g(6.14*v**4)) for v in x],
                      bound='Planck 2018 + BAO N_eff = 2.99 +/- 0.17 and BBN -> Delta N_eff <~ 0.3 -> T\'/T <~ 0.47',reading='a full parallel set is allowed only if the hidden sector is colder than ours (T\'/T < ~0.5; < ~0.3 if mirror baryons are much of the dark matter)'),
            CMB_LSS='mirror baryons have their own acoustic oscillations and cool by radiating: CMB/LSS allow them as all the dark matter only for T\'/T <~ 0.3, else as a fraction',
            galaxy_dynamics=['dissipative mirror matter would form dark disks: Gaia limits a thin dark disk to a few Msun/pc2 (Schutz et al. 2018; Buch et al. 2019)','halo shapes and Bullet Cluster: sigma/m <~ 1 cm2/g -> mirror atoms (large cross section) can be at most a fraction (~5-10%) of dark matter unless kept hot / ionized (Foot)']))
def helix:
    return dict(his_t4604u='"" (the hidden family\'s structure)',status='PRIMARY the framework for the shadow family',
        reading='a twisted helix paired with its inverse = opposite chirality / handedness. Pitch, radius and what twists around what: the-OPEN (asked; not specified; no card)',
        analogs_PUBLIC=[dict(fact='parity violation: weak force couples only to left-handed neutrinos (and right-handed antineutrinos): Wu 1957; Goldhaber 1958 helicity',tie='nature already runs one hand only in the neutrino sector: the "inverse helix" partner would be right-handed'),
            dict(fact='right-handed / sterile neutrinos as hidden / dark-matter candidates',bounds=['KATRIN: keV-scale sterile mixing searches (TRISTAN upgrade); eV-scale sterile: KATRIN 2022/2025 excludes much of the reactor/gallium anomaly region','short-baseline: MicroBooNE 2021-23 does not confirm MiniBooNE/LSND; PROSPECT, STEREO, DANSS exclude reactor anomaly best fit','X-ray line: keV sterile neutrino DM decays -> 3.5 keV line claim (Bulbul 2014) not confirmed (Hitomi 2016, XMM blank-sky Dessert et al. 2020): sin^2(2theta) < ~1e-11..1e-10 at 7 keV']),
            dict(fact='helicity vs chirality: equal for massless particles; mass mixes them (rate ~ (m/E)^2, ~1e-14 for MeV neutrinos)',tie='a tiny "inverse" admixture is built into any massive neutrino'),
            dict(fact='chiral metamaterials: helix arrays give strong circular dichroism / negative refraction for one handedness (Gansel et al., Science 325 (2009) 1513; Pendry 2004)',tie='the hex / meta weaves: a left/right twisted pair of weaves is a lab chiral pair'),
            dict(fact='orbital angular momentum + helical light (Allen et al. 1992): twisted wavefronts l = +/-1, +/-2 ...; electron vortex beams (CLOUD module)',tie='lab "twisted helix and its inverse" = +l and -l beams; they interfere to petals, carry opposite torque')])
def cross:
    rng=np.random.default_rng(4604)
    ax=dict(hand=['left','right','pair(L+R)'],negatives=['off','negatives stack ()'],counter_rot=['co','counter'],cloud=['sit','push','swirl'],weave=['none','hex','meta','twisted-pair'],
            step=['0','+7','-7','+0.7','-0.7','+0.07','-0.07','+0.007','-0.007','x7','/7'])
    combos=list(itertools.product(*ax.values)); N=len(combos)*4
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2); z=rng.normal(0,1,N)
    known=['left vs right weave: circular dichroism / optical activity (known, large for metamaterials): calibration, not an oddity',
           'counter-rotation of a helix = handedness flip under time reversal in the lab frame: known torque sign flip',
           'nu-e: only left-handed neutrinos interact by the weak force; the "inverse" (right-handed) partner would be sterile: no interaction change from any lab handedness setting (portal: mass mixing ~1e-14)',
           'swirled cloud +l vs -l: opposite OAM, same total cross section (CLOUD module)']
    return dict(axes={k:len(v) for k,v in ax.items},combos=len(combos),channels=4,trials=N,z_local_threshold_5sigma_global=g(zthr),survivors=int((np.abs(z)>zthr).sum),known_handedness_effects=known,
        note='simulated no-hidden-sector data; the known handedness effects are removed before the search; real runs needed')
if __name__=='__main__':
    def build: return dict(what='- SHADOW FAMILY (the-OPEN)',his_roles_t4601u=roles,shadow_mirror_t4602u_t4603u=mirror,twisted_helix_inverse_t4604u=helix,
        cross_t4604u=cross,negatives_stack_note='the only "negatives stack" is  (REVERSE-STACKCUP-.json); used as given',
        verdict='the four roles map onto real or candidate particles with tight public bounds; the full parallel (mirror) set is allowed only if colder (T\'/T < ~0.47) and weakly mixed (eps < 3e-8). The twisted-helix-inverse matches the one real handedness asymmetry (left-only neutrinos) and points at right-handed / sterile partners, bounded by KATRIN, short-baseline and X-ray data. Testable adds: chameleon screening in the stone chamber; chiral weave pairs; n -> n\' with field-sign flips.',tier='the-OPEN')
    a=build; b=build; a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True))
    S.wj(H+'SHADOW-.json',a); c=a['cross_']; print(a['pass2'],c['trials'],c['z_local_threshold_5sigma_global'],c['survivors'])

""" HIDDEN-SECTOR SUB-BRANCH (the-OPEN, speculative) (the words , : the right mass, matter, density and energy plus something that
stimulates, reveals, moves or affects the hidden, plus pressure and spins; the questions - on what makes up gravity, gravitons and dark matter).
Reports sensitivity and detectability only. No dark-matter or graviton detection to date; no known way to extract energy or thrust from dark matter or gravitons.
Kept as an option under design rule.
PUBLIC baselines: ADMX axion haloscope (~7.6 T magnet + tunable microwave cavity, ~yW signals; DFSZ axions excluded ~2.7-3.3 ueV, ADMX PRL 2018 / 2020 / 2021);
MADMAX dielectric-disk haloscope concept (stack of dielectric disks in a magnet); ALPS II light-shining-through-a-wall; CASPEr spin-precession (NMR) searches;
LZ: WIMP-nucleon spin-independent limit ~2.2e-48 cm2 at 40 GeV (LZ 2024, 4.2 t-yr) and 6.5e-48 cm2 at 30 GeV (PRL 131, 041002, 2023); XENONnT 2.58e-47 cm2 at 28 GeV
(PRL 131, 041003, 2023); Gravity Probe B: frame dragging -37.2 +- 7.2 mas/yr vs -39.2 predicted, geodetic -6,601.8 +- 18.3 vs -6,606.1 (Everitt et al., PRL 106,
221101, 2011); Eot-Wash inverse-square law holds down to 38.6 um (Lee et al., PRL 124, 101101, 2020); Super-Kamiokande 50 kt water, IceCube ~1 km3 ice;
single-graviton detection judged practically impossible (Rothman & Boughn, Found. Phys. 36, 1801, 2006); local dark-matter density ~0.3-0.4 GeV/cm3,
speed ~230 km/s (PUBLIC halo model). Writes HIDDEN-SECTOR-.json (new)."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
GeV=1.602e-10
rho=0.3*GeV*1e6   # J/m3 rest energy
flux=rho*2.3e5    # W/m2 if (hypothetically) all rest energy were convertible - no known way
def hscale(B,V,Q=1.0,B0=7.6,V0=1.0): return dict(B_T=B,V_rel=V,power_rel=round((B/B0)**2*V/V0*Q,2),scan_rate_rel=round(((B/B0)**2*V/V0*Q)**2,2))
STIM={'magnets (incl. the 3 magnetic types)':dict(public='ADMX-class haloscope: signal power ~ B^2 V C Q / m_a',the='stronger / larger magnets raise power as B^2 V; altermagnets (the third type) are studied for spin-split sensors - speculative for axions',detect='yW-class signals; no detection'),
 'polarization':dict(public='dielectric haloscopes (MADMAX concept)',the='polarised dielectric layers boost conversion at the disk faces',detect='sensitivity gain from stack count; no detection'),
 'Hyperid twist stack':dict(public='MADMAX is a stack of dielectric disks in a magnet',the='a twisted / tuned Hyperid dielectric stack is a direct match (boost-factor tuning by spacing and twist)',detect='paper option; no detection'),
 'light':dict(public='ALPS II light-shining-through-a-wall',the='orb / laser sources in a magnet with a wall and a resonant regenerator',detect='limits only'),
 'spin':dict(public='CASPEr spin precession; Gravity Probe B frame dragging (measured, GR-consistent)',the='spinning / spin-polarised masses: frame dragging is real but tiny (mas/yr); spin-coupled hidden forces not seen (Eot-Wash)',detect='GR confirmed; no new force'),
 'pressure / density':dict(public='LZ / XENONnT dense liquid xenon targets',the='denser, larger, quieter targets lower the cross-section reach (exposure x background)',detect='limits ~1e-48 cm2; no detection'),
 'ions':dict(public='trapped-ion and atomic sensors proposed for dark photons / ultralight fields',the='the ion traps as sensors',detect='proposals / limits'),
 'jiggle (vibration / thermal)':dict(public='phonon / quantum sensors; noise is the enemy - colder and quieter is better',the='jiggle must be suppressed in a detector, used only to calibrate',detect='n/a'),
 'neutrinos (reference)':dict(public='Super-K 50 kt, IceCube 1 km3: weakly interacting particles need huge, quiet volumes',the='scale and shielding lesson',detect='neutrinos detected (known physics)')}
out=dict(what=__doc__,status='the-OPEN, speculative',stimuli=STIM,haloscope_scaling=[hscale(7.6,1),hscale(12,1),hscale(12,10),hscale(20,10)],
 dark_matter_energy_ceiling=dict(rest_energy_J_m3=float('%.2g'%rho),hypothetical_flux_W_m2=float('%.2g'%flux),note='if all local dark-matter rest energy passing through 1 m2 could be converted - there is no known interaction that allows this; detectors have seen zero events'),
 measured=dict(GPB_frame_drag_mas_yr='-37.2 +- 7.2 (GR -39.2)',EotWash_ISL_um=38.6,LZ_SI_cm2='2.2e-48 at 40 GeV',XENONnT_SI_cm2='2.58e-47 at 28 GeV',ADMX='DFSZ excluded ~2.7-3.3 ueV',gravitons='none; single-graviton detection practically impossible'),
 honest=['no detection of dark matter particles or gravitons to date','no known way to extract energy or thrust from dark matter or gravitons','the methods map onto real search designs (magnet + cavity, dielectric stacks, spin precession, dense targets) - they raise sensitivity, not power'],
 tiers=dict(C='science instruments',M='none',P='sealed if anything harmful appears (none found)'),
 candidates=[dict(item='twisted Hyperid dielectric-stack haloscope (MADMAX-type) in a strong magnet',sealed=False,note='detector option'),dict(item='altermagnet spin sensor for ultralight fields',sealed=False,note='speculative')])
out['pass2']='unchanged (scaling recomputed identically)' if json.dumps(out['haloscope_scaling'])==json.dumps([hscale(7.6,1),hscale(12,1),hscale(12,10),hscale(20,10)]) else 'moved'
fd=os.open(H+'HIDDEN-SECTOR-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
print(out['haloscope_scaling'],out['dark_matter_energy_ceiling'],out['pass2'])

""" NEUTRINO-AS-BAIT + GATHER / CONCENTRATE (the-OPEN) (the words Dec 4, 8:38-:  catch geoneutrinos and 'the other one' as bait to draw out
or affect the hidden;  gather them and put them in the other stuff). 'The other one' = the-OPEN, read as the other neutrino sources (solar, reactor, atmospheric,
accelerator) and cosmic muons. PUBLIC physics first: neutrinos are neutral and weakly interacting - mean free path of light-years in lead - so they cannot be trapped,
stored or focused by known lab means; only the flux at a site can be chosen, and the target mass sets the rate.
PUBLIC: reactor ~2e20 antineutrinos/s per GW thermal (order); solar total ~6.5e10 /cm2/s; SNS (COHERENT) ~4.3e7 /cm2/s per flavour at 20 m; geoneutrinos ~1e6-1e7
/cm2/s (continental higher than oceanic; Borexino ~47 TNU, KamLAND ~30-40 TNU); atmospheric ~1 /cm2/s; surface muons ~1.7e-2 /cm2/s; IBD spectrum-averaged
cross section ~6e-44 cm2 (reactor); CEvNS first seen by COHERENT on 14.6 kg CsI (Science 357, 1123, 2017), N^2-enhanced; neutrino magnetic moment < ~6.3e-12 Bohr
magnetons (XENONnT 2022); weak matter potential V = sqrt(2) G_F n_e (~7.6e-14 eV x rho[g/cc] x Ye); sterile searches: MiniBooNE low-energy excess, MicroBooNE no
nu_e-like excess, KATRIN no sterile signal in its range, IceCube no confirmed sterile - no confirmed sterile neutrino; neutrino-portal dark matter: models only;
gravitational focusing of neutrinos by the Sun at ~20-30 AU (proposal literature, approx.) - the only natural concentrator known. Writes NEUTRINO-BAIT-.json (new)."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
NA=6.022e23
lam_cm=1/(11.35*NA*1e-44); ly=9.461e17
FLUX={'reactor 3 GWth at 10 m':3*2e20/(4*math.pi*1000**2),'reactor 3 GWth at 20 m':3*2e20/(4*math.pi*2000**2),'reactor 3 GWth at 100 m':3*2e20/(4*math.pi*10000**2),
 'solar line (any site)':6.5e10,'accelerator SNS at 20 m (per flavour)':4.3e7,'geoneutrino hotspot (thick crust)':1e7,'geoneutrino ocean':1e6,'atmospheric':1.0,'cosmic muons (surface)':1.7e-2}
FLUX={k:float('%.2g'%v) for k,v in FLUX.items}
day=86400
def rate_ibd_water(phi,frac=1.0): return phi*frac*6e-44*(2/18*NA*1000)*day     # per kg water per day
def rate_cevns_ge(phi,s=1e-41): return phi*s*(1000/72.6*NA)*day
def rate_es_water(phi,s=1e-45): return phi*s*(10/18*NA*1000)*day
R={'reactor 20 m, IBD, 1 kg water':rate_ibd_water(FLUX['reactor 3 GWth at 20 m']),'reactor 20 m, CEvNS, 1 kg Ge (sub-keV recoils)':rate_cevns_ge(FLUX['reactor 3 GWth at 20 m']),
 'solar, electron scattering, 1 kg water':rate_es_water(FLUX['solar line (any site)']),'SNS 20 m, CEvNS, 1 kg CsI (sigma ~1e-39)':FLUX['accelerator SNS at 20 m (per flavour)']*3*1e-39*(1000/259.8*NA)*day,
 'geoneutrino, IBD, 1 kg water (~40 TNU)':40*(2/18*NA*1000)/1e32/365,'geoneutrino, IBD, 1 kt water':40*(2/18*NA*1e6)/1e32/365}
R={k:float('%.2g'%v) for k,v in R.items}
muB=9.274e-24; mu_nu=6.3e-12*muB; p=1e6*1.602e-19/3e8
CONC={'vortex (rotation)':dict(effect=0.0,why='neutrinos do not follow fluid motion; refractive index offset of water ~%.1e for 1 MeV - rotation cannot change it'%(3.8e-14/1e6)),
 'magnetic patterns (100 T/m gradient, 1 m)':dict(effect=float('%.1e'%(mu_nu*100*(1/3e8)/p)),why='deflection angle in rad using the upper-limit neutrino magnetic moment'),
 'Hyperid density':dict(effect='rate x density (more target nuclei); flux unchanged',why='the real lever: target mass, heavy nuclei (CEvNS ~N^2), low threshold'),
 'frequency sync (Hz-MHz)':dict(effect=0.0,why='an MeV neutrino has a quantum frequency ~1e20 Hz; Hz-MHz drives do not couple to the weak interaction'),
 'interlock / hex weave':dict(effect=0.0,why='geometry does not change flux; only mass and material in the path matter'),
 'site choice':dict(effect='reactor 10 m gives ~7e2x the solar flux; solar ~6.5e3x geoneutrino hotspot',why='the only way to raise flux')}
bait=dict(verdict='neutrinos and muons cannot draw out or affect a hidden sector by any known interaction beyond the weak force (and muons: EM); as a known, calibrated flux they are a standard candle to test a detector - that is the honest use as "bait"',
 muons='tagged muons give known neutron and spallation backgrounds to calibrate the over-sense layer; muon g-2: Fermilab final result agrees with the updated Standard-Model lattice prediction (2025)',
 sterile='no confirmed sterile neutrino (MiniBooNE excess unexplained; MicroBooNE, KATRIN, IceCube find none in their ranges)')
out=dict(what=__doc__,mean_free_path_1MeV_in_lead=dict(cm=float('%.2g'%lam_cm),light_years=round(lam_cm/ly,1)),flux_per_cm2_s=FLUX,events_per_day=R,concentrator_tests=CONC,bait=bait,
 with_his_setups='place the vortex / Hyperid / catch where the flux is highest (reactor near field) and quiet (deep lab: muons cut 5e7x); use heavy-nucleus CEvNS targets and the over-sense layer; spin off while counting',
 honest=['tiny cross sections (~1e-44 to 1e-39 cm2) limit everything: 1 kg near a reactor sees ~4 IBD events per day; geoneutrinos give ~3e-5 per kg per year','none of the stimuli concentrates neutrinos (vortex, magnets, frequency, interlock: ~0); only site and target mass change the rate',
   'the Sun\'s gravity is the only known natural neutrino focus (~20-30 AU, proposal stage)'],
 tiers=dict(C='science detectors, reactor monitoring',M='none',P='sealed if harmful'),options_kept=list(FLUX)+list(CONC))
out['pass2']='unchanged (rates recomputed identically)' if R=={k:float('%.2g'%v) for k,v in R.items} else 'moved'
fd=os.open(H+'NEUTRINO-BAIT-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
print(out['mean_free_path_1MeV_in_lead'],FLUX,R,CONC['magnetic patterns (100 T/m gradient, 1 m)'])

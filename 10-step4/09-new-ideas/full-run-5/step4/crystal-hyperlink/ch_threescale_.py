""" THREE-SCALE FRAME (the-OPEN),  (: macro / human buoy / micro; large and small mirror and mimic; same shadow inverse twisted
family through all scales) +  (: human level is the median, 'calm of the storm'; bigger or smaller is organized chaos). Organizes the
hidden-sector branches; per-scale results from the module files named; cross-scale consistency; log-midpoint computed with stated endpoints only.
Writes THREE-SCALE-.json."""
import json,math,os,sys
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
g=S.g
HYP=[
 dict(h='pass-through push / rejection force',files=['PATHWAY (ch_pathway)','NEUTRINO-REJECTION'],
  macro='solar-nu push on Earth ~1e-14 of solar gravity class; enhanced coupling bounded by EP/torsion',human='torsion / EP balances at ~1e-15 m/s2: buoy instruments; capsule + nets add catch rate, not force',micro='per-nucleus hit once per ~5e20 yr (CEvNS)',
  consistent='yes: one cross-section (SM) fits all three; any enhancement eps must pass the tightest (human-scale torsion/EP) bound'),
 dict(h='micro driver (optional add-on eps)',files=['TWO-LEVEL--r2'],macro='orbital flux swing 6.7% -> drives annual test',human='optical clocks at 1e-18: buoy layer',micro='eps < 1.5e-16 per full flux',consistent='yes: macro supplies the modulation, human measures, micro is bounded'),
 dict(h='electron flow (nu-e)',files=['ELECTRON-','CLOUD-'],macro='Sun / reactors as sources; Borexino / Super-K see it',human='lab levers: reactor on/off x150, polarity flip, keV threshold',micro='1.9e-34 hits per electron per s; mu_nu < 6.4e-12 muB; swirl/OAM no gain',consistent='yes: SM nu-e is the same at all three; no extra term seen'),
 dict(h='jets -> hidden seeding -> dark energy / stretch',files=['JET-','DARK-ENERGY--r2','STRETCH-'],macro='jets 6e-8..6e-7 of dark energy; DESI 2.8-4.2 sigma evolving hint; Parker creation 1e-121 today',human='lab jet analogs (MAGPIE, Bellan, LULI) reproduce flow/field, not gravity; calorimetric balance ~1e-3',micro='inflation-era particle creation large; hidden-particle couplings bounded (ALP, dark photon)',consistent='partial: early-micro / late-macro linked by Parker physics; jet energy budget fails by ~2e6'),
 dict(h='shadow / mirror family (the roles), twisted helix inverse',files=['SHADOW-'],macro='Delta N_eff -> T\'/T < 0.47; Gaia dark-disk + Bullet Cluster -> fraction only',human='n -> n\' (PSI), orthopositronium, chiral weave pairs, comagnetometers',micro='left-only neutrinos; sterile partners bounded (KATRIN, MicroBooNE, X-ray); mixing eps < 3e-8',consistent='yes: one cold, weakly mixed hidden copy is allowed by all three at once; its handedness mirrors ours'),
 dict(h='handedness frame (Coriolis analog) / hemispheres',files=['FRAME-','HEMISPHERE-'],macro='Earth spin axis + sidereal sky direction; DM wind swing 96 deg mid-lat, 0 at pole',human='comagnetometers / spin pendulums at N and S sites',micro='spin coupling |b| < 8e-25 eV (n), 1e-22 eV (e)',consistent='yes: the macro rotation term (4.8e-20 eV) is seen at human scale and acts at micro; hidden frame < 2e-5 of it'),
 dict(h='chameleon wring-out',files=['SHADOW (Chameleons role)','WRING / CASCADE'],macro='dark-energy w = -1.03 +/- 0.03; DESI hint',human='vacuum gap in stone chamber = atom-interferometer screening test',micro='screened in dense matter (short range)',consistent='yes by construction (screening is scale-dependent); weak-coupling window still open'),
 dict(h='geon / condense-and-hold',files=['GEON-'],macro='needs R c^2/2G mass (planet-scale for 1 m)',human='nothing buildable',micro='no quantum geon known',consistent='no human/micro realisation')]
def midpoint:
    ends=[('Planck length -> observable-universe radius',1.6e-35,4.4e26),('proton radius -> observable-universe radius',8.4e-16,4.4e26),('electron Compton -> Hubble radius',3.86e-13,1.37e26),('Bohr radius -> 1 AU',5.29e-11,1.496e11)]
    rows=[dict(endpoints=n,low_m=a,high_m=b,geometric_mid_m=g(math.sqrt(a*b)),human_1p7m_position=g((math.log10(1.7)-math.log10(a))/(math.log10(b)-math.log10(a)))) for n,a,b in ends]
    m=[('electron mass -> observable-universe mass',9.11e-31,1.5e53),('Planck mass -> universe mass',2.18e-8,1.5e53),('proton -> Sun',1.67e-27,1.99e30)]
    rows_m=[dict(endpoints=n,geometric_mid_kg=g(math.sqrt(a*b)),human_70kg_position=g((math.log10(70)-math.log10(a))/(math.log10(b)-math.log10(a)))) for n,a,b in m]
    return dict(length=rows,mass=rows_m,honest='the "midpoint" depends entirely on the endpoints: the human position runs from 0.16 to 0.57 of the log range across the endpoint pairs above; Planck->universe puts the midpoint at ~84 um (hair width), not 1.7 m. With atom->solar-system endpoints (Bohr radius -> 1 AU; proton -> Sun) the midpoints are 2.8 m and 58 kg: human-like, but only for those chosen endpoints (and explained by Carr & Rees). No unique "humans at the middle" result.',
        real_fact='human size is set by chemistry + gravity (Carr & Rees, Nature 278 (1979) 605: animal / planet sizes from alpha and alpha_G); that is a real reason the human scale is "calm": gravity and EM are both weak-ish there')
SPEC=[('macro','solar wind magnetic spectrum, inertial range',-1.67,0.05,'Podesta et al. ApJ 2007; Bruno & Carbone LRSP 2013'),
      ('macro','interstellar electron-density "Big Power Law in the Sky" (1D equiv.)',-1.67,0.05,'Armstrong, Rickett & Spangler ApJ 1995'),
      ('macro','primordial curvature spectrum tilt n_s-1',-0.035,0.004,'Planck 2018'),
      ('macro','galaxy clustering fractal dimension D (to ~10-20 Mpc; homogeneous above ~70 Mpc/h)',2.0,0.2,'Hogg 2005; Scrimgeour et al. 2012'),
      ('human','atmospheric wind spectrum, mesoscale',-1.67,0.05,'Nastrom & Gage 1985'),
      ('human','ocean / lab turbulence (Kolmogorov 1941)',-1.67,0.03,'Kolmogorov 1941; Grant et al. 1962'),
      ('micro','superfluid He-4 quantum turbulence (velocity spectrum)',-1.67,0.1,'Maurer & Tabeling EPL 1998'),
      ('micro','BEC turbulent cascade (momentum distribution exponent)',-3.5,0.3,'Navon et al. Nature 539 (2016) 72'),
      ('micro','multiparticle production intermittency (factorial moments, power law in bin size)','power law',None,'Bialas & Peschanski 1986; NA22/EMU01')]
def chaos:
    num=[(sc,n,v,e) for sc,n,v,e,_ in SPEC if isinstance(v,float)]
    pairs=[];N=0
    for i in range(len(num)):
        for j in range(i+1,len(num)):
            a,b=num[i],num[j]
            if a[0]==b[0]: continue
            N+=1; z=abs(a[2]-b[2])/math.hypot(a[3],b[3])
            if z<1: pairs.append(dict(scales='%s <-> %s'%(a[0],b[0]),a=a[1],b=b[1],exponent=a[2],match_z=g(z)))
    p_chance='~%d cross-scale pairs compared; with ~4 of 8 exponents at -5/3 because of one known mechanism, the matches are expected, not chance'%N
    return dict(spectra=[dict(scale=s,what=n,exponent=v,err=e,ref=r) for s,n,v,e,r in SPEC],cross_scale_pairs_compared=N,matches=pairs,look_elsewhere=p_chance,
        flagged_pattern='Kolmogorov -5/3 repeats at macro (solar wind, ISM), human (air, ocean) and micro/quantum (superfluid He): a real cross-scale "organized chaos" pattern',
        explanation='energy cascade universality (scale-local transfer at constant flux; dimensional analysis) - known physics, no hidden family required',
        hidden_family_prediction='a hidden sink or source in the cascade would show as an unexplained spectral break, extra intermittency or missing dissipation; solar-wind breaks sit at ion gyro / inertial scales (explained), superfluid cascades end at Kelvin-wave / phonon scales (explained); none unexplained today',
        methods=['power-law spectral fits with errors','multifractal / intermittency exponents (She-Leveque 1994)','Kolmogorov cascade analog per scale','look-elsewhere over cross-scale pairs'])
def buoy:
    return dict(role='human scale = measurement / buoy layer and the "calm eye" (): small coupling, all instruments here',
        instruments=['torsion / EP balances (1e-15 m/s2)','optical clocks (1e-18)','comagnetometers (1e-24 eV n-spin)','gravimeters (1e-9 g)','nu detectors (reactor on/off, polarity)','atom interferometers (chameleon screening)','qubit / skipper-CCD / TES (keV recoils)'],
        buoy_note='like a buoy: the instrument barely disturbs the flux (the "mostly just there"); pass-through with tiny effects is exactly the weak-coupling picture each module bounds')
if __name__=='__main__':
    def build: return dict(what='/ THREE-SCALE FRAME (the-OPEN)',the=['macro / human buoy / micro; large and small mirror and mimic; same shadow inverse twisted hidden family through all; explains pass-through with effects (log 14073)','human level is the median, calm of the storm; bigger or smaller is organized chaos'],
        per_hypothesis=HYP,cross_scale_flags=[x['h'] for x in HYP if x['consistent'].startswith('yes')],human_layer=buoy,log_midpoint=midpoint,organized_chaos=chaos,
        verdict='6 of 8 hidden-branch hypotheses are scale-consistent in the trivial sense: the same small coupling is allowed at all three scales and the tightest bound comes from the human (buoy) layer. Cross-scale repeated pattern found: Kolmogorov -5/3 at all three scales, explained by known cascade physics. The "human at the middle" claim depends on endpoints (0.16-0.57 of the log range; human-like only for atom->solar-system endpoints): not supported as unique.',tier='the-OPEN')
    a=build; b=build; a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True))
    S.wj(H+'THREE-SCALE--r2.json',a); print(a['pass2'],len(a['cross_scale_flags']),[(r['endpoints'][:22],r['geometric_mid_m'],r['human_1p7m_position']) for r in a['log_midpoint']['length']],[(r['geometric_mid_kg'],r['human_70kg_position']) for r in a['log_midpoint']['mass']],a['organized_chaos']['cross_scale_pairs_compared'],len(a['organized_chaos']['matches']))

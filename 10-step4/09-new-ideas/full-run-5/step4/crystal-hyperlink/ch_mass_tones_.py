""" MASS-TONES (the, ). Precise PUBLIC atomic masses from AME2020 (cited).
Molecular/crystal frequencies only where a published constant is used; open compositions are walked, not carded.
Mass ratios (unit-free) vs 3/7/9 and signed remainders; isotope frequency scale 1/sqrt(mu) when a parent frequency is known.
Writes MASS-TONES-.json (new, mode 600)."""
import json,math,os,sys,re
from fractions import Fraction
from collections import defaultdict
H=os.path.dirname(os.path.abspath(__file__))+'/'
sys.path.insert(0,H)
import ch_sweep7_t4460u as S
g=S.g
AME=H+'public-sources/mass_1.mas20.txt'
CITE=dict(ame='W.J. Huang, M. Wang, F.G. Kondev, G. Audi and S. Naimi, Chin. Phys. C 45, 030002 (2021); M. Wang, W.J. Huang, F.G. Kondev, G. Audi and S. Naimi, Chin. Phys. C 45, 030003 (2021), doi:10.1088/1674-1137/abddaf. Official AMDC file mass_1.mas20 (unrounded), downloaded this turn from https://nds.iaea.org/amdc/ame2020/mass_1.mas20.txt. Cite the papers, not only the file (AMDC instruction).',
          nist='NIST Atomic Weights and Isotopic Compositions (Coursey et al., version 4.1, physics.nist.gov/Comp) still uses AME2012 masses. This catalog uses AME2020, not the older NIST Comp masses.',
          ciaaw='Standard atomic weights and representative isotopic compositions: CIAAW (ciaaw.org). Principal-isotope tags below follow the usual most-abundant terrestrial isotope; they are a catalog convenience, not a new measurement.')

def parse_ame(path):
    rec=[]; nfail=0
    head=True
    with open(path,encoding='utf-8',errors='ignore') as f:
        for l in f:
            if 'ATOMIC MASS' in l and 'N-Z' in l:
                head=False; continue
            if head: continue
            s=l.rstrip('\n')
            if len(s)<30: continue
            m=re.search(r'(-?\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+([A-Z][a-z]?|n)\b', s)
            t=re.search(r'(\d+)\s+(\d+)(?:\.(\d+)|#)\s+([\d.]+|#)\s*$', s)
            if not (m and t):
                nfail+=1; continue
            Z,A,el=int(m.group(3)),int(m.group(4)),m.group(5)
            Aint=int(t.group(1)); frac=t.group(2); dec=t.group(3); unc=t.group(4)
            estimated=(dec is None) or unc=='#'
            if estimated:
                u=Aint+int(frac)*1e-6; uncv=None
            else:
                u=Aint+float(frac+'.'+(dec or '0'))*1e-6
                uncv=float(unc)
            rec.append(dict(Z=Z,A=A,el=el,u=u,estimated=estimated,unc_micro_u=uncv,
                            u_exact=None if estimated else str(Fraction.from_float(u).limit_denominator(10**12))))
    return rec,nfail

# most-abundant terrestrial isotope A (standard textbook / CIAAW-class principal A). Used only as a tag.
PRINCIPAL={1:1,2:4,3:7,4:9,5:11,6:12,7:14,8:16,9:19,10:20,11:23,12:24,13:27,14:28,15:31,16:32,17:35,18:40,19:39,20:40,
           22:48,24:52,26:56,28:58,29:63,32:74,36:84,47:107,50:120,54:132,82:208}

FAM=[]
_seen=set
import itertools
for p,q in list(itertools.product((1,3,7,9),(1,3,7,9)))+list(itertools.product(range(1,10),repeat=2)):
    if p==q: continue
    g0=math.gcd(p,q); pq=(p//g0,q//g0)
    if pq in _seen: continue
    _seen.add(pq); FAM.append((pq[0],pq[1],'%d:%d'%pq))

def nearest_ratio(r: Fraction):
    best=None
    for p,q,lab in FAM:
        t=Fraction(p,q); err=r-t; rel=abs(err)/t if t!=0 else abs(err)
        rec=(rel,abs(err),err,lab)
        if best is None or rec[0]<best[0] or (rec[0]==best[0] and rec[1]<best[1]):
            best=rec
    return best  # rel, abserr, err, lab

def build:
    rec,nfail=parse_ame(AME)
    byZ=defaultdict(list)
    for r in rec: byZ[r['Z']].append(r)
    for Z in byZ: byZ[Z].sort(key=lambda r:r['A'])
    # principal masses
    principals=[]
    for Z,A in PRINCIPAL.items:
        hits=[r for r in byZ.get(Z,[]) if r['A']==A and not r['estimated']]
        if hits: principals.append(hits[0])
    # exact mass ratios among principals (unit-free)
    lands=[]; n_tests=0; n_hit=0
    them=Fraction(0)
    for i,a in enumerate(principals):
        for b in principals[i+1:]:
            hi,lo=(a,b) if a['u']>=b['u'] else (b,a)
            # use Fraction from the decimal at AME stated precision (micro-u)
            ra=Fraction(int(round(hi['u']*1e12)),10**12)
            rb=Fraction(int(round(lo['u']*1e12)),10**12)
            ratio=ra/rb
            rel,aerr,err,lab=nearest_ratio(ratio)
            n_tests+=1
            them += err
            hit=float(rel)<=0.005
            if hit: n_hit+=1
            if hit or float(rel)<0.002:
                lands.append(dict(a='%s-%d'%(hi['el'],hi['A']),b='%s-%d'%(lo['el'],lo['A']),
                                  ratio=str(ratio),nearest=lab,remainder=str(err),rel_err=g(float(rel),4),
                                  within_0p5pct=hit))
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/max(n_tests,1)))/2)
    # materials in the run (open compositions walked, not carded)
    mats=[
        dict(name='silicon crystal faces (crystal-hyperlink Fresnel Si)',composition='Si',open=False,principal='Si-28'),
        dict(name='water / lightly gelled water (the gel walk)',composition='H2O',open=False,principal=['H-1','O-16']),
        dict(name='scintillator CH2 (capsule catch)',composition='CH2',open=False,principal=['C-12','H-1']),
        dict(name='argon (liquid, capsule)',composition='Ar',open=False,principal='Ar-40'),
        dict(name='germanium (capsule)',composition='Ge',open=False,principal='Ge-74'),
        dict(name='xenon (liquid, capsule)',composition='Xe',open=False,principal='Xe-132'),
        dict(name='copper (hex-weave option)',composition='Cu',open=False,principal='Cu-63'),
        dict(name='aluminum (hex-weave option)',composition='Al',open=False,principal='Al-27'),
        dict(name='limestone / oolite (stone)',composition='CaCO3 end-member walk',open=True,principal=['Ca-40','C-12','O-16'],note='limestone is a rock; CaCO3 is a PUBLIC end-member walk, not a carded formula'),
        dict(name='granite / basalt / marble (stone)',composition='SiO2 / silicate end-member walk',open=True,principal=['Si-28','O-16'],note='rocks are mixed; walked as silica/silicate end-members, not carded'),
        dict(name='meteorite iron Fe-Ni (stone, the interlock)',composition='Fe, Ni end-members',open=True,principal=['Fe-56','Ni-58'],note='Fe-Ni ratio not fixed in the words; walked, not carded'),
        dict(name='oil (the-named gel family)',composition='open',open=True,principal=None,note='composition is open: run-walk item, not a card'),
        dict(name='silicone gel (the-named silicone)',composition='open (PDMS not assumed from the words)',open=True,principal=None,note='composition is open: run-walk item, not a card'),
        dict(name='steel / carbon fiber / Hyperid',composition='open',open=True,principal=None,note='run-walk, not a card; Hyperid named only'),
    ]
    # isotope frequency scale: nu ~ 1/sqrt(mu). Report mass-only scale factors (no invented omega_e).
    iso=[]
    pairs=[((1,1),(1,2),'H/D'),((6,12),(6,13),'12C/13C'),((8,16),(8,18),'16O/18O'),((14,28),(14,29),'28Si/29Si'),((14,28),(14,30),'28Si/30Si'),((29,63),(29,65),'63Cu/65Cu')]
    def get(Z,A):
        for r in rec:
            if r['Z']==Z and r['A']==A and not r['estimated']: return r
    for (Z1,A1),(Z2,A2),lab in pairs:
        a,b=get(*((Z1,A1))),get(*((Z2,A2)))
        if not (a and b): continue
        # like-for-like monatomic phonon scale sqrt(m1/m2); diatomic HX reduced-mass needs a partner — reported separately
        r=a['u']/b['u']
        scale=math.sqrt(r)  # nu_light/nu_heavy for the same k
        fr=Fraction(scale).limit_denominator(1_000_000)
        rel,ae,err,nl=nearest_ratio(fr)
        iso.append(dict(pair=lab,mass_ratio=g(r,8),freq_scale_sqrt_m=g(scale,6),nearest=nl,rel_err=g(float(rel),4),
                        remainder=str(err),within_0p5pct=bool(float(rel)<=0.005),
                        note='frequency ratio under a common force constant / phonon spring: nu ∝ 1/sqrt(m). No vibrational Hertz is invented where a published ω or Debye temperature was not opened this turn.'))
    n_iso_tests=len(iso); n_iso_hit=sum(1 for x in iso if x['within_0p5pct'])
    n_tests_all=n_tests+n_iso_tests
    zthr2=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/max(n_tests_all,1)))/2)
    honest=('Mass ratios are dimensionless and survive a change of units; that is the honest content of “precise weights might help compose the song.” Digit sums of 7.83 or 1420 do not. '
            'Landings of mass ratios or of sqrt(m) isotope scales on 3/7/9 after a coarse search are arithmetic and must be judged with the trials factor. They are not a detection of a universal melody. '
            'Vibrational and Debye frequencies in hertz are omitted wherever a published force constant, ω_e, or θ_D was not opened and verified this turn (run-walk, not invented, not a card). '
            'Open material compositions (oil, silicone gel, steel, Hyperid, mixed stones) are walked as end-members only.')
    return dict(what=' MASS-TONES: precise atomic masses and unit-free mass ratios',
        his_t4650u='"."',
        sources=CITE,
        ame_file='step4/crystal-hyperlink-/public-sources/mass_1.mas20.txt',
        n_nuclides_parsed=len(rec),n_parse_fail=nfail,
        n_elements=len(byZ),n_experimental=sum(1 for r in rec if not r['estimated']),
        n_estimated=sum(1 for r in rec if r['estimated']),
        check={'1H_u':get(1,1)['u'] if get(1,1) else None,'12C_u':get(6,12)['u'] if get(6,12) else None,'16O_u':get(8,16)['u'] if get(8,16) else None,'28Si_u':get(14,28)['u'] if get(14,28) else None},
        principal_isotopes_tagged=len(principals),
        mass_ratio_tests=n_tests,mass_ratio_hits_0p5=n_hit,
        mass_ratio_them_totaled_signed=str(them),
        sample_tight_or_hit_ratios=sorted(lands,key=lambda x:x['rel_err'])[:12],
        isotope_frequency_scales=iso,isotope_scale_hits_0p5=n_iso_hit,
        materials_in_the_run=mats,
        vibrational_Hz='not filled without a verified published ω or force constant this turn (run-walk)',
        Debye_Hz='not filled without a verified published θ_D this turn (run-walk)',
        trials=n_tests_all,z_local_threshold_5sigma_global=g(zthr2),
        survivors='not a residual search: these are arithmetic landings of mass ratios and sqrt-mass scales. Expected chance hits on a coarse integer grid are not a detection.',
        unit_invariance='Atomic mass ratios (and sqrt-mass frequency scales at fixed k) are unit-free. Digit sums are not. The 7+8+3=18 and 1+4+2+0=7 stay the observations of decimal digits, not mass-tone physics.',
        honest=honest,tier='the')

if __name__=='__main__':
    a=build; b=build
    a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True,default=str)==json.dumps(b,sort_keys=True,default=str))
    S.wj(H+'MASS-TONES-.json',a)
    print(a['pass2'], 'nuclides',a['n_nuclides_parsed'],'fail',a['n_parse_fail'],'Z',a['n_elements'])
    print('check',a['check'],'ratio tests',a['mass_ratio_tests'],'hits',a['mass_ratio_hits_0p5'],'them',a['mass_ratio_them_totaled_signed'][:80])
    print('iso',a['isotope_frequency_scales'])
    print('sample',a['sample_tight_or_hit_ratios'][:5])

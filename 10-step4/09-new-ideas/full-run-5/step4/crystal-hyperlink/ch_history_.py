""" HISTORY-INPUTS branch (the-OPEN),  (log, ): old constructions, sun use, levitation stories, the Florida man with a black box
(= Coral Castle, Edward Leedskalnin, 1923-1951). Idea sources only, not evidence. Sources: Wikipedia 'Coral Castle' (NRHP 84000840; 1,100 short tons of
oolite; average 15 short tons, largest 30 short tons; 9-short-ton gate on a truck bearing; polar telescope, sundial); Orval Irwin, 'Mr. Can't Is Dead' (methods);
Skeptoid #149 (Dunning 2009); Radford, Skeptical Inquirer 2006; Leedskalnin pamphlets 'A Book in Every Home' (1936), 'Magnetic Current' (1945) - primary
text not read this pass; configurations below are as described in public secondary sources. Writes HISTORY-INPUTS-.json (new, O_EXCL, 600)."""
import json,math,os,sys
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
import ch_reject_t4460u as RJ
g0=9.81; MU0=4e-7*math.pi; ST=907.185
def blocks:
    rows=[]
    eps_cap=3e13
    a_sm=RJ.accel('Ti')*0.6+RJ.accel('Be')*0.4         # CaCO3-like light-nucleus mix (Ca/O/C), order of magnitude
    for name,tons in [('average stone',15),('9-ton gate',9),('largest stone',30)]:
        m=tons*ST; W=m*g0
        F_sm=a_sm*m; F_cap=F_sm*eps_cap
        BgradB=MU0*2700*g0/1.3e-5                          # T^2/m to levitate limestone diamagnetically (chi ~ -1.3e-5, rho 2700)
        rows.append(dict(item=name,mass_kg=S.g(m),weight_N=S.g(W),neutrino_push_SM_N=S.g(F_sm),neutrino_push_at_bound_eps_N=S.g(F_cap),fraction_of_weight_at_bound=S.g(F_cap/W),
            diamagnetic_levitation_needs_BgradB_T2_per_m=S.g(BgradB),note='needs ~20 T-class fields with steep gradients through the whole block; the largest lab magnets (45 T) have ~3-5 cm bores',
            chain_hoist_60to1_pull_N=S.g(W/60/0.7),tripod_and_hoist='documented: telephone-pole tripods, chain hoists / block and tackle, wedges, levers; truck bearing under the gate (Irwin; 1986 repair)'))
    return rows
def leedskalnin:
    return dict(source_status='described in public secondary sources; primary pamphlets not read this pass',
      configs=[dict(config='U-shaped soft-iron core with a coil on a car battery, keeper bar ("perpetual motion holder")',known_physics='closed magnetic circuit keeps remanent flux after power off; holding force ~B_r^2 A/(2 mu0): 0.5 T on 4 cm2 -> ~40 N',test='holding force vs time after switch-off; with and without the settings',neutrino_branch='no change: neutrinos do not couple to magnetization (mu_nu < 6.4e-12 muB)'),
        dict(config='"individual north and south pole magnets" circulating (the magnetic-current model)',known_physics='not supported: magnetic monopoles unseen (MoEDAL, IceCube bounds); magnetism = electron spin and orbital currents',test='monopole search with a SQUID loop (Cabrera 1982 class)',neutrino_branch='none'),
        dict(config='bar magnet + compass / iron filings demos',known_physics='standard dipole fields',test='field maps (magnetometer)',neutrino_branch='none'),
        dict(config='polar telescope aimed at Polaris; sundial',known_physics='celestial alignment: latitude 25.5 N sets the polar axis tilt; sun time',test='alignment survey',neutrino_branch='solar neutrinos pass through Earth: the stone sees the same flux day and night (total-flux change ~1e-11; flavour day/night asymmetry ~-3% for 8B, Super-K PRL 112, 091805, 2014, does not change total flux)')])
def ancient:
    return [dict(site='Newgrange (~3200 BC)',alignment='winter-solstice sunrise roof-box'),dict(site='Stonehenge',alignment='solstice axis'),
      dict(site='Great Pyramid of Giza',alignment='cardinal directions within a few arcminutes'),dict(site='Abu Simbel',alignment='sun into the sanctuary ~Feb 22 / Oct 22'),
      dict(site='Chichen Itza (El Castillo)',alignment='equinox light-and-shadow serpent'),
      dict(note='alignments track sunlight (calendars, ritual); neutrino flux does not care about alignment or shade - it passes through the Earth')]
def run:
    return dict(what=' HISTORY-INPUTS (the-OPEN; idea sources only, not evidence)',
      the=".",
      coral_castle=dict(facts='Coral Castle (Rock Gate), Edward Leedskalnin (1887-1951); built ~1923-1951 at Florida City, moved ~10 miles to Homestead over ~3 years from 1936; ~1,100 short tons oolite; not built in one night; worked mostly at night alone; said the owner understood "the laws of weight and leverage"',
        sources=['Wikipedia: Coral Castle','Orval Irwin, Mr. Can\'t Is Dead','Skeptoid #149 (2009)','Radford, Skeptical Inquirer / Live Science 2006','J. Martin, Coral Castle Construction (2012)']),
      blocks=blocks,leedskalnin_configs=leedskalnin,ancient_solar=ancient,
      honest=['A 30-ton block weighs ~2.7e5 N; the Standard Model neutrino push on it is ~1e-24 N, and even at the largest coupling not yet excluded (eps ~3e13) it is ~1e-15 of its weight.',
        'Diamagnetic levitation of limestone needs ~2.6e3 T^2/m through the whole block - far beyond any magnet, let alone a car battery.',
        'Documented methods (tripods, chain hoists, levers, wedges, a truck bearing) are enough: a 60:1 hoist lifts 30 tons with ~6 kN of pull.',
        'No historical alignment links to neutrinos; the sun alignments are light-based.'],
      tiers=dict(levitation_by_neutrinos='FAIL',levitation_by_magnets_at_coral_castle='FAIL',documented_methods='PASS (explains the work)',his_idea_source='the-OPEN'))
if __name__=='__main__':
    a=run; b=run; same=json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True); a['pass2']='unchanged (deterministic re-run identical: %s)'%same
    S.wj(H+'HISTORY-INPUTS-.json',a); print(same,a['blocks'][2])

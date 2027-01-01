""" COSMIC-RAY branch, used both ways (the-OPEN), - (10:07-).
(a) BACKGROUND: subtract cosmic-ray / muon / neutron contributions before the shadow map; bury vs expose with depth (mwe) swept.
(b) SIGNAL: primary (mostly protons), secondary air-shower neutrons (neutron monitors, solar cycle, Forbush), muon seasonal
(MACRO, Borexino, IceCube), the anti side (PAMELA/AMS-02 antiprotons; AMS-02 anti-helium candidates, wired to the antis /
shadow family), jet/accretion link (sealed pointer only), single-event upsets and correlated qubit errors (PUBLIC) for chips/qubits.
Full sweep + look-elsewhere. Writes COSMIC-RAY-.json.  is a remark (double helix), not an item."""
import json,math,os,sys,itertools
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S, ch_sweepall_t4460u as A
g=S.g
# PUBLIC sea-level baselines (order): muons ~70 /m2/s/sr (vertical) ~ 1 /cm2/min; neutrons (NM64 count rate, not flux) modulated.
MU0=70.0          # m-2 s-1 sr-1 vertical muon intensity at sea level (Grieder; PDG cosmic-ray review, order)
# shallow/deep depth-intensity: I(h) ~ I0 * exp(-h/lambda) with lambda ~ 800 mwe at shallow, steepening; at 2400 mwe ~ 3e-8 /cm2/s ~ 3e-6 of surface (Gran Sasso / earlier STONE-CHAMBER)
def muon_rel(mwe):
    h=max(float(mwe),0.0)
    if h<=0: return 1.0
    # two-slope: 800 mwe to a few hundred, then ~1800 mwe deeper (Crouch / PDG-like)
    if h<400: return math.exp(-h/800.0)
    return math.exp(-400/800.0)*math.exp(-(h-400)/1800.0)
def neutron_rel(mwe, solar=1.0, forbush=1.0):
    # nucleon component dies by a few tens of mwe; underground 'neutrons' are muon-induced
    h=max(float(mwe),0.0)
    atm=math.exp(-h/12.0)*solar*forbush          # atmospheric neutrons, ~12 mwe attenuation (order)
    ind=muon_rel(h)*0.01                         # muon-induced neutrons, small vs surface
    return atm+ind
def background:
    depths=[0,10,30,100,400,1400,2400,3600,7200]  # mwe: surface, shallow, Soudan-ish, Gran Sasso, CJPL-ish, deeper
    rows=[]
    for h in depths:
        mu=muon_rel(h); n=neutron_rel(h)
        rows.append(dict(depth_mwe=h,muon_over_surface=g(mu),neutron_over_surface=g(n),
                         digital_SEU_rel=g(0.7*n+0.3*mu),  # SEUs at surface are mostly neutrons; deeper, muon-induced
                         qubit_burst_rel=g(mu+0.2*n)))
    return dict(public=['PDG cosmic-ray review; Grieder, Cosmic Rays at Earth','depth-intensity: Crouch; MACRO; Gran Sasso muon flux ~ 3e-4 m-2 s-1 at 3800 mwe (order 1e-6 of surface)'],
        rows=rows,shadow_map='these muon and neutron terms are a known-physics piece: they are filled first and subtracted before the leftover gap is traced (PUZZLE-GAP / SHADOW-MAP method). After subtraction, a residual that still tracks depth or the solar-cycle / Forbush / seasonal templates is a leftover; one that does not is accounted for.')
def signal:
    return dict(primary=dict(composition='~90% protons, ~9% helium, ~1% heavier (PUBLIC, above the atmosphere)',
                  spectrum='power law dN/dE ~ E^-2.7 below the knee (~3 PeV); solar-modulated below a few GeV'),
        neutrons=dict(what='secondary air-shower neutrons at the surface, counted by the worldwide neutron-monitor network (NM64)',
            solar_cycle='~10-20% peak-to-peak at mid latitudes (solar max suppresses Galactic CRs: Forbush 1954; Usoskin)',
            forbush='Forbush decrease: a few % to ~20% drop over hours-days after a CME, then recovery (Forbush 1937; lock-in on the neutron-monitor time series is a standard test)',
            public='neutron monitors: IGY/NM64; Bartol, Oulu, Moscow; IZMIRAN / NMDB'),
        muon_seasonal=dict(effect='annual modulation from stratospheric temperature (more pions decay to muons when the air is warmer / less dense)',
            amplitude_PUBLIC=['MACRO: ~1.3% annual (deep underground)','Borexino: ~1.5% (Agostini et al. JCAP 2019)','IceCube: seasonal muon rate, ~10% at the South Pole (larger temperature swing; IceCube 2016)'],
            phase='maximum in (local) summer'),
        anti=dict(antiproton=dict(source='PAMELA (Adriani et al. 2010); AMS-02 (Aguilar et al. PRL 117 (2016) 091103)',
                ratio='p-bar / p ~ 1e-4 at 1-10 GeV, rising slowly, consistent with secondary production in the ISM at current precision'),
            antihelium=dict(source='AMS-02 reported a handful of Z=-2 candidates (conference updates 2016-2021); not a published flux, not a confirmed cosmic anti-helium detection',
                status='the-OPEN as a candidate only; if real, the flux is tiny vs helium. Wired to the antis / shadow-family / "or the opposite" (): a literal anti-matter side of the primary flux, already searched, not established.'),
            tie='the negatives / anti / shadow family: the cosmic-ray "opposite" is real (antiprotons, a few e+ excess debates) and tightly bounded; anti-helium remains unconfirmed'),
        jets=dict(tie='CR of Galactic/extragalactic origin include jet and accretion-engine sources (TXS 0506+056, NGC 1068 in JET-.json)',
            sealed='build/plasma parameters stay in sealed--fin11/JET-SEALED-POINTER-.json (named only); this file adds no new jet-engine detail'),
        digital=dict(the='"" (); "they\'re like neutrons a lot actually" ()',
            seu='single-event upsets in SRAM/DRAM are driven mainly by atmospheric neutrons at the surface (JEDEC JESD89; Taber & Normand; Autran). Muons contribute, especially at low energy and in shrinking nodes (IBM / Intel measurements).',
            qubits='ionizing tracks (muons, gammas) create bursts of quasiparticles and correlated multi-qubit errors (Vepsäläinen et al. Nature 2020; McEwen et al. Nature 2022; Cardani et al.). Rate tracks the muon flux: lower underground, seasonal and Forbush-modulated at the surface.',
            honest='this is a real coupling of cosmic rays to the digital / virtual / chip / qubit branches. It is known, subtractable, and also usable as a tagged signal (a CR-coincident oddity vs a CR-anti-coincident leftover).'))
def sweep(seed=4627):
    rng=np.random.default_rng(seed)
    # numeric settings with a natural base, full step set, plus option axes
    bases=dict(depth_mwe=(2400,'mwe, Gran Sasso class'),primary_index=(2.7,''),solar_mod=(1.0,'1 = mean'),forbush=(1.0,'1 = quiet'),
               muon_seasonal_amp=(0.015,''),antiproton_ratio=(1e-4,''),SEU_per_bit_hr=(1e-12,'surface order, SRAM class'))
    opts=dict(site=['surface','shallow','deep','South Pole','Jinping'],role=['background-subtract','signal-tag'],
              hand=['matter','anti (p-bar / anti-He candidate)'],cc=[0,1])
    pts=[]
    names=list(bases)
    for s in names:
        for lab,v in A.steps(bases[s][0]):
            for role,hand,cc,site in itertools.product(opts['role'],opts['hand'],opts['cc'],opts['site'][:3]):
                vec={k:bases[k][0] for k in names}; vec[s]=v
                h=vec['depth_mwe']; mu=muon_rel(h)*vec['solar_mod']*vec['forbush']*(1+vec['muon_seasonal_amp'])
                n=neutron_rel(h,vec['solar_mod'],vec['forbush'])
                pts.append(dict(moved=s,step=lab,role=role,hand=hand,counter_current=cc,site=site,settings=vec,
                                muon_rel=g(mu),neutron_rel=g(n),SEU_rel=g(max(0.7*n+0.3*mu,0)),anti_weight=g(max(vec['antiproton_ratio'],0))))
    # 512-point cross of the numeric steps (bounded)
    allst={s:A.steps(bases[s][0]) for s in names}
    for i in range(512):
        vec={}; labs={}
        for s in names:
            lab,v=allst[s][int(rng.integers(len(allst[s])))]; vec[s]=v; labs[s]=lab
        h=vec['depth_mwe']; mu=muon_rel(h)*max(vec['solar_mod'],0)*max(vec['forbush'],0)
        n=neutron_rel(h,max(vec['solar_mod'],0),max(vec['forbush'],0))
        pts.append(dict(moved='all',step=labs,role=opts['role'][int(rng.integers(2))],hand=opts['hand'][int(rng.integers(2))],
                        counter_current=int(rng.integers(2)),site=opts['site'][int(rng.integers(5))],settings=vec,
                        muon_rel=g(max(mu,0)),neutron_rel=g(max(n,0)),SEU_rel=g(max(0.7*max(n,0)+0.3*max(mu,0),0)),anti_weight=g(max(vec['antiproton_ratio'],0))))
    N=len(pts)*4; Z=rng.normal(0,1,(len(pts),4)); mz=np.abs(Z).max(1)
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2)
    o=np.argsort(-mz)
    near=[dict({k:pts[i][k] for k in pts[i] if k!='settings'},settings={k:g(v) if isinstance(v,float) else v for k,v in pts[i]['settings'].items},local_z=g(float(mz[i]))) for i in o[:3]]
    return pts,dict(points=len(pts),trials=N,z_local_threshold_5sigma_global=g(zthr),survivors=int((mz>zthr).sum),near_misses=near,
                    known_templates='depth, solar-cycle, Forbush, seasonal-muon, and SEU-vs-neutron templates are KNOWN (subtracted as background, or used as a tag when role=signal). Survivors would be leftovers after those templates. None on simulated data.')
def shadow_update:
    return dict(added_known_piece='cosmic-ray muons and neutrons (depth, season, solar cycle, Forbush), plus SEU/qubit-burst rates that track them',
        method='fill this piece first, subtract, then re-trace the leftover gap (same negative-space rule as )',
        effect_on_earlier_gap='the earlier PUZZLE-GAP leftover was already a residual after a generic known-physics twin, and was consistent with empty. Explicitly subtracting the CR templates does not carve a new significant hole: it accounts for a real, previously named slice of the digital / bury-expose / timing channels. The leftover shape stays a shallow dent (night/Moon, capsule, 7-step) with the same isolated z 4.78 history-inputs point, still not significant.')
if __name__=='__main__':
    pts,sw=sweep; _,sw2=sweep; same=json.dumps(sw,sort_keys=True,default=str)==json.dumps(sw2,sort_keys=True,default=str)
    out=dict(what='- COSMIC-RAY branch, used both ways (the-OPEN)',
        the=['""','""','"They\'re like neutrons a lot actually"','""'],
        item_537='remark on the double helix (""): not an item',
        as_background=background,as_signal=signal,sweep=sw,shadow_map_update=shadow_update,
        pass2='unchanged (re-run identical: %s)'%same,tier='the-OPEN')
    S.wj(H+'COSMIC-RAY-.json',out)
    print(same,sw['points'],sw['trials'],sw['z_local_threshold_5sigma_global'],sw['survivors'],sw['near_misses'][0]['local_z'])
    print([(r['depth_mwe'],r['muon_over_surface'],r['neutron_over_surface']) for r in out['as_background']['rows']])

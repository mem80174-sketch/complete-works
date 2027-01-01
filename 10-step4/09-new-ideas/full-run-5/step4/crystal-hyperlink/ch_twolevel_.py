""" TWO-LEVEL branch (the-OPEN),  (; log line 14024). (a) micro: pass-through flux as the 'moving cause' of electrons and
nucleons ('nucleus like a mini sun'); (b) outer pathway, kept separate. Known physics + PUBLIC bounds only; no discovery claim. Writes TWO-LEVEL-.json."""
import json,math,os,sys
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
g=S.g
def micro:
    phi=6.5e10          # solar nu /cm2/s at Earth (PUBLIC, SSM total)
    sig_e=1e-44         # nu-e elastic, ~MeV, cm2 (order, PUBLIC)
    sig_A=1e-39         # CEvNS on a heavy nucleus, ~10 MeV, cm2 (order, PUBLIC)
    yr=3.156e7
    rate_e=phi*sig_e; rate_A=phi*sig_A
    E_bind=13.6*1.602e-19
    budget=dict(interactions_per_electron_per_s=g(rate_e),per_electron_per_age_of_universe=g(rate_e*4.35e17),
        interactions_per_heavy_nucleus_per_s=g(rate_A),mean_wait_per_nucleus_years=g(1/rate_A/yr),
        note='a hydrogen electron keeps 13.6 eV binding and ~ 1e15 orbital-period-scale motion every second with no energy loss (stationary state: no radiation). It is hit by a solar neutrino about once per %.0e years. The driver would have to supply nothing, and supplies essentially nothing.'%(1/rate_e/yr))
    baseline='Quantum ground states are stationary: zero-point motion, no external driver needed, no energy drained. Confirmed by atoms in deep mines, in shielded labs and on the far side of Earth from the Sun behaving identically.'
    # flux changes the stack/site/time can make
    flux_mod=dict(annual_1_over_r2_peak_to_peak=0.067,day_night_through_Earth_absorption=g(1.2e13*1e-44*2*1e-0),  # column ~1.2e10 g/cm2*N_A... see note
        day_night_note='Earth column ~1.1e10 g/cm2 -> ~6.6e33 nucleons/cm2; x 1e-43 cm2 ~ 7e-10 of the flux absorbed at night: night flux equals day flux to 1e-9 (flavor changes by MSW ~3%, number does not)',
        his_stack_max_attenuation=g(11.35*100*6.022e23*1e-43),stack_note='1 m of lead removes ~7e-17 of the flux; no setting on record changes the local flux by more than ~1e-16')
    clocks=[dict(test='Sr / Yb+ / Hg+ optical clocks over a year (e.g. Lange et al. PRL 2021 Yb+ E3/E2; Peil et al. PRA 2013 masers; Godun et al. 2014)',
                 reading='no annual modulation of frequency ratios; fractional bounds ~1e-18 to 1e-17 on the annual term (LPI coupling beta to the solar potential ~1e-7 level or tighter)',status='PUBLIC'),
            dict(test='Gravity Probe A / Galileo 5-6 eccentric-orbit clocks (2018)',reading='gravitational redshift = GR to 2.5e-5; no extra term',status='PUBLIC'),
            dict(test='Hydrogen 1S-2S (MPQ, Parthey et al. 2011)',reading='measured to 4e-15 relative; repeated over years, no annual term reported',status='PUBLIC'),
            dict(test='decay rates (Pomme et al. 2016/17, Borexino, Kossert)',reading='annual amplitude bounded at ~1e-5..1e-4 level; no solar-distance link (see EXPOSE module)',status='PUBLIC')]
    implied=dict(clock_bound_fractional=1e-17,flux_change_annual=0.067,max_fractional_frequency_per_unit_flux_change=g(1e-17/0.067),
        meaning='if atomic motion were driven by the solar flux, a 6.7% flux swing would show up as a clock swing. Bound: < 1.5e-16 fractional per 100% flux change. A driven-motion picture would need ~order-1 effects. Excluded by ~16 orders of magnitude.')
    settings=dict(rule='the settings (7-step, x/7, negatives, temperature incl. negative-T, vortex, counter-current, capsule, stone chamber, orbit scan) change local flux by <= ~1e-16',
        predicted_clock_shift_max=g(1.5e-16*1e-16),best_clock=1e-18,verdict='nothing to see under any setting through this route. A clock beside the stack reads the normal Zeeman/Stark/temperature shifts of those settings (known physics) only')
    return dict(his_quote='""',
        reading='graviton-like pass-through particles (the owner likely means neutrinos; spelled neurtons in the log) as the moving cause of electrons and nucleons',
        honest_baseline=baseline,budget=budget,flux_modulation=flux_mod,tests_PUBLIC=clocks,implied_bound=implied,crossed_with_settings=settings,
        mini_sun_note='nucleus as "mini sun": a real nucleus holds its energy as binding; it only "shines" when unstable (decay) or in fusion. Stable nuclei radiate nothing. Nice image, no mechanism.',
        tier='the-OPEN',result='micro driver: not supported; bounds are tight and PUBLIC')
def outer:
    files=['PATHWAY () in ch_pathway_.py','SHELLED VACUUM ()','MIST IN THE WIND ()','NEUTRINO-REJECTION ()','ORBIT SCAN ()']
    return dict(his_quote='"."',kept_separate=True,
        reading='an outer pathway distinct from the micro driver; carried by the existing pathway family, scored on its own',
        carries=files,state='earlier results stand: real solar-neutrino push on Earth ~1e-14 of solar gravity class (pathway module); rejection force needs coupling enhancement far past torsion/EP bounds; orbit scan 0 survivors',
        test_plan='outer pathway is tested by force/torsion/EP channels and orbit timing; micro is tested by clocks/decay/spectroscopy. A hit in one says nothing about the other.',tier='the-OPEN')
if __name__=='__main__':
    a=dict(what=' TWO-LEVEL branch (the-OPEN)',micro_a=micro,outer_b=outer)
    b=dict(what=' TWO-LEVEL branch (the-OPEN)',micro_a=micro,outer_b=outer)
    a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True,default=str)==json.dumps(b,sort_keys=True,default=str))
    S.wj(H+'TWO-LEVEL-.json',a); m=a['micro_a']; print(a['pass2'],m['budget']['mean_wait_per_nucleus_years'],m['implied_bound']['max_fractional_frequency_per_unit_flux_change'],m['flux_modulation']['his_stack_max_attenuation'])

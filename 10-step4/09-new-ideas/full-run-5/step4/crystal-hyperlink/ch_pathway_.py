""" PATHWAY / SHELLED-VACUUM / MIST-IN-WIND / REVERSE STACKING-CUP / NEUTRINO NET (all the-OPEN), plus sourced fixes (task 4e/4f).
The words (log 13910-13926):  fishnet with the meta stacking twist, catch geos and toss them in;  'Net for neutrins';  pathway / pass-thru
propels;  shelled vacuum;  mist in the wind;  reverse stacking cup to negatives, ghostly pass-thru so little forces do a lot.
The stacking cup (verbatim,  log 7662): '.' (filed row #258 HSTACKCUP1; nested polar car cup stacking
 log 9265). PUBLIC values cited per block. Writes new JSON files only (O_EXCL, mode 600). No packet."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
NA=6.022e23; c=2.998e8; G=6.674e-11; MeV=1.602e-13; eV=1.602e-19; hbar=1.0546e-34
def w(name,obj):
    fd=os.open(H+name,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,'w') as f: json.dump(obj,f,indent=1)
def g(x,n=3): return float('%.*g'%(n,x))
def cevns(N,E_MeV): return 4.22e-45*N*N*E_MeV**2      # cm2, Drukier-Stodolsky 1984 / Freedman 1974 approx, coherent regime
PB=dict(N=126,A=207.2,rho=11340.)
nuc_per_kg_pb=1000/PB['A']*NA
SRC=dict(  # PUBLIC fluxes, cm-2 s-1, mean E MeV
 solar_pp=(5.98e10,0.27,'BS05/SSM, Bahcall; Borexino Nature 512, 383 (2014)'),
 solar_8B=(5.25e6,6.5,'SNO PRC 88, 025501 (2013)'),
 geo_UTh=(5e6,1.5,'Fiorentini et al. Phys Rep 453, 117 (2007); approx'),
 geo_K40=(2e7,0.7,'Sramek et al. EPSL 361, 356 (2013); approx'),
 reactor_3GW_20m=(1.2e13,4.0,'~2e20 /s/GWth (Vogel & Engel 1989), 1/r^2'))
# ---------------- NEUTRINO NET ( / ) ----------------
def neutrino_net:
    yr=3.156e7
    ppkg_ch2=2*1000/14.027*NA                         # free protons per kg CH2 scintillator
    tnu=lambda T,p: T*p/1e32                          # 1 TNU = 1 event / 1e32 free protons / yr
    rows=[]
    for name,(phi,E,src) in SRC.items:
        s=cevns(PB['N'],E); r=phi*s*nuc_per_kg_pb*yr
        Tmax_eV=2*(E*1e6)**2/(PB['A']*931.5e6)
        rows.append(dict(source=name,flux_cm2_s=phi,mean_E_MeV=E,src=src,cevns_sigma_cm2_per_Pb=g(s),
             events_per_kg_yr_Pb=g(r),events_per_m3_yr_Pb=g(r*PB['rho']),max_recoil_eV_Pb=g(Tmax_eV),
             detectable_today='no (recoil below ~20-50 eV thresholds of the best cryogenic detectors)' if Tmax_eV<30 else 'only with sub-100 eV cryogenic thresholds'))
    ibd=dict(note='IBD needs free protons; lead / tungsten / twisted metal stacks have none, so IBD rate in them ~0 (threshold 1.8 MeV, bound protons)',
        geo_TNU_Borexino=47.0, src='Borexino PRD 101, 012009 (2020): 47.0 +8.4/-7.7 TNU; KamLAND ~30-40 TNU',
        events_per_kg_yr_CH2=g(tnu(40,ppkg_ch2)),events_per_t_yr_CH2=g(tnu(40,ppkg_ch2)*1e3),events_per_kt_yr_CH2=g(tnu(40,ppkg_ch2)*1e6),
        per_m3_yr_CH2=g(tnu(40,ppkg_ch2)*860))
    lam_pb_ly=1/(nuc_per_kg_pb/1000*11.34*cevns(126,1.5))/9.461e17
    return dict(what=' fishnet /  net for neutrinos (the-OPEN)',
      honest=['Neutrinos pass through atoms (nuclei and electrons), not through holes: a net mesh or twist does not matter; only the number of target particles in the path matters.',
        'A caught neutrino is consumed: charged-current turns it into an electron / positron (or muon); neutral-current scatters it on and it leaves at ~c. Nothing is held.',
        'So captured neutrinos cannot be stored or tossed back in. What CAN be fed into the setup is the measured data (event time, energy, direction) - a reading of the idea, not the words.',
        'The helix / meta twist does not change weak cross sections (neutrino wavelength ~1e-13 m at MeV; coherence only within one nucleus). Twist gain = 0 (FAIL).',
        'A dense high-N stack (lead, tungsten) raises the CEvNS rate per volume (N^2), but geo-neutrino recoils in lead are tens of eV or less - invisible today (PARTIAL).'],
      mean_free_path_Pb_geo_ly=g(lam_pb_ly),cevns_rows=rows,ibd_geo=ibd,
      fix_4e='NEUTRINO-BAIT row "geoneutrino, IBD, 1 kt water" = 7.3e-5/day was per 1 TONNE (6.7e28 protons). Correct: 1 t ~7.3e-5/day (~0.027/yr); 1 kt ~0.073/day (~27/yr) for water at 40 TNU; CH2 scintillator ~%s/kt/yr.'%g(tnu(40,ppkg_ch2)*1e6),
      tiers=dict(net_catches_more_by_twist='FAIL',dense_net_rate_per_m3='PARTIAL',store_and_reinject='FAIL (physics: consumed)',data_as_bait='the-OPEN reading'),
      sources=['Drukier & Stodolsky PRD 30, 2295 (1984)','COHERENT Science 357, 1123 (2017)','Borexino PRD 101, 012009 (2020)','Vogel & Beacom PRD 60, 053003 (1999) IBD'])
# ---------------- PATHWAY / LE SAGE () ----------------
def lesage:
    R_E=6.371e6; rho_E=5514.; v_orb=2.98e4
    k_sat=1/(rho_E*R_E)          # m2/kg: above this, mass is not additive (saturation)
    out=[]
    for lab,k in [('saturation bound (Earth column = 1)',k_sat),('0.1 x saturation',0.1*k_sat),('0.01 x saturation',0.01*k_sat)]:
        u=4*math.pi*G/k**2                       # J/m3 isotropic energy density needed (I/c = G/k^2 per sr)
        heat=4*math.pi*c*G/k                     # W/kg absorbed if fully absorbing
        a_drag=(4/3)*k*u*v_orb/c                 # m/s2, Poynting-Robertson-type drag
        out.append(dict(case=lab,kappa_m2_per_kg=g(k),energy_density_needed_J_m3=g(u),heating_W_per_kg=g(heat),
            earth_heating_W=g(heat*5.97e24),vs_solar_luminosity=g(heat*5.97e24/3.828e26),drag_m_s2=g(a_drag),orbit_efold_days=g(v_orb/a_drag/86400)))
    nu=[]
    for name,(phi,E,src) in SRC.items:
        k=cevns(126,E)*1e-4*nuc_per_kg_pb            # m2/kg lead
        P=phi*1e4*E*MeV/c                            # Pa, momentum flux (directional)
        F1=P*k                                       # N per kg (upper bound, full transfer)
        nu.append(dict(source=name,kappa_Pb_m2_per_kg=g(k),momentum_flux_Pa=g(P),force_on_1kg_Pb_N=g(F1),vs_weight_1kg=g(F1/9.81),
            flux_needed_for_gravity_Pa=g(4*math.pi*G/k**2),shortfall_x=g(4*math.pi*G/k**2/P)))
    solar_E_flux=0.023*1361.                         # W/m2, ~2.3% of solar luminosity in neutrinos (pp-chain average)
    tau_earth=1e-44*1.65e24*1.27e9                   # nu-e scattering through Earth diameter, order
    F_earth=tau_earth*solar_E_flux*math.pi*R_E**2/c
    return dict(what=' PATHWAY / pass-through propulsion vs PUBLIC Le Sage push-gravity (the-OPEN)',
      the='',
      critiques=dict(heating='Maxwell 1875 (Encyc. Brit. "Atom"), Poincare 1908 (Science and Method): absorbed flux would heat bodies to incandescence',
        drag='Feynman, The Character of Physical Law (1965) ch.1: a moving body meets more particles in front -> orbital drag',
        aberration='Laplace (Mecanique Celeste): finite carrier speed tilts the force; bound > 7e6 c',
        elastic_fill_in='Maxwell: if re-emitted / elastic, the shadow is refilled -> no net pull',
        summary_src='Le Sage theory of gravitation (Wikipedia summary; Edwards ed., Pushing Gravity, Apeiron 2002)'),
      lesage_required=out,neutrino_actual=nu,
      solar_nu_force_on_earth_N=g(F_earth),solar_gravity_on_earth_N=3.54e22,ratio=g(F_earth/3.54e22),
      pathway_verdict=['Pure pass-through (no exchange) carries no momentum to matter: force 0 by momentum conservation.',
        'Any pull needs the neutrino to give up momentum somewhere = absorption or scattering, which brings back the Le Sage heat / drag budgets.',
        'A pathway that redirects momentum into a hidden reservoir avoids HEAT only if the energy also leaves in a hidden channel; drag and aberration remain (they are kinematic).',
        'Real neutrino fluxes are 1e30-1e40 too weak in momentum to matter for gravity (table).'],
      signature_in_his_setups='none measurable: force on 1 kg lead from solar 8B ~1e-27 N vs torsion-balance floor ~1e-15 N (Eot-Wash order); over-sense residuals would show only drive pickup',
      tiers=dict(pathway_propulsion='FAIL vs gravity size; the-OPEN as idea',avoids_lesage='PARTIAL (heat only, not drag)'))
# ---------------- SHELLED VACUUM () ----------------
def shelled:
    k=1/(5514*6.371e6); u=4*math.pi*G/k**2; v=2.98e4
    rows=[]
    for f_abs in [0,0.01,0.1,0.5,1.0]:
        for f_redir in [0,0.5,1.0]:
            if f_abs+f_redir>1: continue
            pull=f_abs                                   # only absorbed (degraded) momentum leaves a shadow; elastic redirect refills it (Kirchhoff / Maxwell)
            heat=f_abs*4*math.pi*c*G/k                   # W/kg into matter unless re-emitted in a hidden channel
            drag=(4/3)*k*u*v/c*(f_abs+f_redir)           # Compton-type drag exists for elastic redirect too
            rows.append(dict(f_absorb=f_abs,f_redirect=f_redir,f_lossless=g(1-f_abs-f_redir),net_pull_vs_G=g(pull),heating_W_per_kg=g(heat),drag_m_s2=g(drag),
                momentum_balance='in = absorbed + redirected + passed (exact)',energy_balance='absorbed energy -> heat or hidden re-emission; redirect deposits ~p^2/2M ~0'))
    return dict(what=' shelled vacuum channels (the-OPEN)',the="",
      channels={'(a) lossless shell':'no exchange -> no shadow -> no pull, no heat, no drag',
        '(b) absorbing / re-radiating shell':'shadow -> pull; heat = absorbed power unless re-radiated in a hidden channel; isotropic re-radiation in the same carrier refills the shadow (Maxwell)',
        '(c) momentum-redirecting shell':'elastic: ~0 heat, but refills the shadow (no pull) and still gives Doppler / Compton drag'},
      table=rows,tradeoff='confirmed: net pull needs absorption or shadowing; that brings heat (or a hidden energy sink) and drag; no absorption -> no shadow -> no pull',
      tiers=dict(lossless='FAIL (no pull)',absorbing='FAIL (heat/drag at Le Sage size)',redirecting='FAIL (no pull, drag remains)',hidden_sink='the-OPEN (drag still remains)'))
# ---------------- MIST IN THE WIND () ----------------
def mist:
    kpb=lambda s: s*1e-4*nuc_per_kg_pb
    rho_dm=0.3*1e9*eV/1e-6/c**2; w=2.32e5; dw=1.5e4
    s_dm=2.2e-48*207.2**2*(33.1/0.917)**2          # LZ 2024 (arXiv:2410.17036) 40 GeV SI limit scaled to Pb, coherent A^2 mu^2
    meds={'CMB photons (dipole 369.82 km/s, Planck 2018 I)':dict(u=4.17e-14,w=3.6982e5,kappa=None,note='photons couple strongly; radiation drag on ordinary bodies is real but tiny'),
      'relic neutrinos CnuB (n=336/cm3, T=1.95 K)':dict(u=0.178*eV*1e6,w=3.7e5,kappa=kpb(cevns(126,5.3e-10)),note='sigma ~1e-60 cm2 coherent per nucleus; massive states are slow today'),
      'dark matter halo wind (0.3 GeV/cm3, 232 km/s; DAMA / COSINE-100 annual modulation)':dict(u=rho_dm*w*w,w=w,kappa=kpb(s_dm),note='COSINE-100 (Nature 564, 83, 2018; PRL 2021) and ANAIS-112 do not confirm DAMA'),
      'solar 8B neutrinos (directional stream)':dict(u=5.25e6*1e4*6.5*MeV/c,w=c,kappa=kpb(cevns(126,6.5)),note='stream, not mist')}
    rows={}
    for n,m in meds.items:
        if m['kappa'] is None: rows[n]=dict(note=m['note']); continue
        F=m['u']*m['kappa']*(4/3 if m['w']<c else 1)*min(1,m['w']/c if m['w']<c else 1)
        rows[n]=dict(pressure_like_Pa=g(m['u']),kappa_Pb_m2_per_kg=g(m['kappa']),mean_force_per_kg_N=g(F),gust_rms_per_kg_N=g(F*dw/w),note=m['note'])
    return dict(what=' mist in the wind (the-OPEN)',the="",
      model='isotropic background + drift w + fluctuating part (gusts / swirls); classic Le Sage already assumes an isotropic flux',
      media=rows,findings=['A wind pushes every body the same per kappa: a uniform push, not an attraction between bodies; composition-dependent kappa would show as an equivalence-principle signal (Eot-Wash eta < ~1e-13; MICROSCOPE 2022 eta < ~1e-15) - not seen.',
        'Gusts give force noise with zero mean.','With shells: absorbing shells add a direction-dependent shadow -> preferred-frame effects, bounded by pulsar alpha2 < ~1.6e-9 (Shao & Wex 2013).',
        'Aberration: drift sets a preferred direction; Earth orbit would feel an annual torque - not seen.'],
      tiers=dict(mist_vs_stream='the-OPEN; does not remove heat / drag',measurable='FAIL at known couplings'))
# ---------------- REVERSE STACKING CUP () ----------------
def stackcup:
    cases=[]
    M=1.0; J0=1e-6       # 1 kg matter per layer, 1 micro-N.s impulse into the medium (a 'little force': 1 uN for 1 s)
    for r in [0.5,0.1]:
        for tau0 in [1e-11,1e-3,0.1]:             # layer-0 coupling (fraction of carried momentum handed to matter): neutrino-like, weak, strong
            J=J0; layers=[]; tot=0
            for k in range(8):
                tau=1-math.exp(-tau0*r**k)         # density thins by r per layer -> optical depth thins too
                d=J*tau; tot+=d
                layers.append(dict(layer=k,density_rel=g(r**k),momentum_in=g(J),delivered=g(d),amplification_layer=g(tau),
                    energy_delivered_J=g(d*d/(2*M)),energy_carried_massless_J=g(J*c)))
                J-=d
            cases.append(dict(thinning_r=r,coupling_layer0=tau0,layers=layers,overall_momentum_amplification=g(tot/J0),escaped=g(J/J0),
                conservation_check=abs(tot+J-J0)<1e-18,energy_ratio_delivered_over_input=g((tot**2/(2*M))/(J0*c))))
    m_medium=1e-30
    return dict(what=' REVERSE STACKING-CUP (the-OPEN)',his_t4560u="",
      his_stacking_cup_verbatim=dict(t2427u_log7662=".",
        t3121u_log9265=".",
        t3562u_log10394="",
        filed_row='#258 HSTACKCUP1 (stacked-cup packing of path carriers)'),
      negatives_stack='The only "negatives stack" in the log is  above (: "Remember my negatives stack mention"). No other definition exists in the words (rg: negative near stack / stacking / meta: 2 hits, both these).',
      model='nested layers, mist density thins by r per layer toward ~0 (reverse of a dense packed stack); no high-pressure requirement',
      little_forces=dict(accel_m_s2_of_1e30_inverse_kg_medium_by_1uN=g(1e-6/m_medium),true_part='a tiny force does give a near-massless medium a huge acceleration / speed (the claim holds for the medium)',
        limit='momentum handed back to matter is <= the impulse put in (amplification <= 1 overall), times the coupling; energy handed to heavy matter ~p^2/2M is tiny'),
      cases=cases,
      negative_refs_PUBLIC=dict(casimir=dict(src='Casimir 1948; Lamoreaux PRL 78, 5 (1997)',pressure_1um_Pa=g(-math.pi**2*hbar*c/(240*1e-24)),energy_density_1um_J_m3=g(-math.pi**2*hbar*c/(720*1e-24))),
        scharnhorst=dict(src='Scharnhorst, Phys Lett B 236, 354 (1990)',dc_over_c_1um='~1e-36 (unmeasurable)'),
        dark_energy=dict(src='Planck 2018 VI: w = -1.03 +/- 0.03; DESI DR2 (2025) hints of evolving w',pressure_Pa=g(-0.685*8.5e-27*c**2),note='negative pressure ~ -5e-10 Pa, uniform; cannot be layered in a lab')),
      tiers=dict(little_force_moves_medium='PASS (kinematics)',little_force_moves_matter_a_lot='FAIL (conservation: <=1x momentum)',no_high_pressure_needed='PASS (true, but gives no gain)'))
# ---------------- SOURCED FIXES (task 4e / 4f) ----------------
def fixes:
    lb=0.4536
    mh=lambda h: 67.97e-6*math.exp(-h/0.285)+2.071e-6*math.exp(-h/0.698)
    return dict(what='sourced replacements for earlier estimates (new file; earlier files untouched)',
      e_neutrino_row='geoneutrino IBD "1 kt water" 7.3e-5/day was per 1 t; 1 kt = 0.073/day (~27/yr) (NEUTRINO-NET)',
      plates_10x12=dict(UHMWPE_RF1=dict(kg=g(3.5*lb),src='Scythe Armament 10x12 PE Level III/RF1 (3.5 lb)'),Hesco_3810_PE_ceramic=dict(kg=1.8,src='Hesco 3810 datasheet via retailer (3.9 lb / 1.8 kg)'),
        alumina_RF3=dict(kg=g(6.25*lb),src='Scythe Armament 10x12 alumina Level IV/RF3 (6.25 lb)'),AR500_steel=dict(kg=g(8.4*lb),kg_spall_coated=g(9.25*lb),src='Scythe Armament 10x12 AR500 Level III (8.4 / 9.25 lb)'),
        soft_panel_HG2='~0.5 kg stays an estimate (no source found this pass)',old_values='RF1 ~1.3, RF3 ~2.8, steel ~3.6 kg (estimates) -> RF1 1.59, RF3 2.83, steel 3.81-4.20 kg'),
      muon_flux=dict(CJPL_I=dict(cm2_s=3.53e-10,src='Guo et al., Chin Phys C 45, 025001 (2021)'),CJPL_II=dict(cm2_s=3.03e-10,src='Zhang et al., Astropart Phys 2025 (arXiv:2511.11050)'),
        SNOLAB=dict(cm2_s=3.31e-10,src='SNO, PRD 80, 012001 (2009)'),LNGS=dict(cm2_s=3.41e-8,src='Borexino JCAP 2012'),
        deep_mine_4km=dict(cm2_s=g(mh(4.0*2.8)),src='Mei & Hime PRD 73, 053004 (2006) depth-intensity fit at 11.2 km.w.e., flat overburden',old='1e-7 /m2/s (=1e-11 /cm2/s) estimate was ~%dx too high'%round(1e-11/mh(11.2)))),
      rock_T=dict(Mponeng='~60-66 C virgin rock (public mine data; approx)',Jinping='NOT SOURCED: no published rock temperature found (CJPL, Jinping II tunnel papers checked); 81 C from the gradient formula stays flagged as an estimate; karst water inflow likely cools it'))
def run:
    return dict(net=neutrino_net,lesage=lesage,shelled=shelled,mist=mist,cup=stackcup,fixes=fixes)
if __name__=='__main__':
    a=run; b=run; same=json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True)
    names=dict(net='NEUTRINO-NET-.json',lesage='PATHWAY-LESAGE-.json',shelled='SHELLED-VACUUM-.json',mist='MIST-WIND-.json',cup='REVERSE-STACKCUP-.json',fixes='SOURCED-FIXES-.json')
    for k,n in names.items:
        o=a[k]; o['pass2']='unchanged (deterministic re-run identical: %s)'%same; w(n,o)
    print('written',list(names.values),'pass2 same',same)

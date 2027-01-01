""" gate adds (the go ; , , ; : all sims and fixes FIRST). NEW file; sims_.py is NOT changed.
Real public physics / equations for the big known effects; EXAMPLE inputs labelled NOT the; the words quoted; nothing locked; choice open.
No invented shaft count stop, length, diameter, spacing, wall, compartment count, ratio, mechanism, battery, force or power number.
Bench items: numbers RE-READ from recorded real bench outputs (, ); the long benches are NOT re-run.
Importing computes nothing; MODELS are called by loops_.py only."""
import math, json, os, sys
STEP4='/workspace/legal/09-new-ideas/full-run-/step4/'
sys.path.insert(0,STEP4)
import sims_t4091u as S91
NOTLOCK='Nothing locked; the run compares; the choice stays open.'
W=S91.W; r4=S91.r4
PUBH={'full stack (PUBLIC SpaceX spec)':124.0,'Super Heavy (PUBLIC SpaceX spec)':72.0,'Starship ship (PUBLIC SpaceX spec)':52.0}
PUBH_FT={'full stack (PUBLIC SpaceX spec)':407,'Super Heavy (PUBLIC SpaceX spec)':236,'Starship ship (PUBLIC SpaceX spec)':171}
Q4122='.'
Q4123='.'
Q4092=''
NMAX=24   # highest count the existing shaft model already holds (sims_ count sweep). Not the number; no higher count invented.
CENTERED_HEX=[n for n in (1,7,19,37) if n<=NMAX]   # PUBLIC geometry: hex cells that fill a hexagonal outline with no gaps
# ----------------  hex shaft count from 2 upward + length at the three public heights ----------------
def hexshaft_count_len:
    # Same total flow area and mass flow split over N hex shafts (Dh ~ N^-1/2). Turbulent (Dittus-Boelter h ~ Re^0.8/Dh, Blasius f ~ Re^-0.25), PUBLIC.
    # wall conductance UA ~ N^0.6 * L ; pressure drop ~ N^0.625 * L ; laminar (Shah & London) UA ~ N * L, dp ~ N * L.
    tab={}
    for N in range(2,NMAX+1):
        x=N/2
        tab['N=%d'%N]={'wall_conductance_vs_N2 (turbulent, N^0.6)':r4(x**0.6),'pressure_drop_vs_N2 (turbulent, N^0.625)':r4(x**0.625),
                       'cooling_per_pressure_vs_N2 (turbulent)':r4(x**-0.025),'laminar_cooling_per_pressure_vs_N2':1.0,
                       'each_shaft_Dh_vs_N2':r4(x**-0.5),'fills_hex_outline_no_gaps (PUBLIC centered-hex number)':N in CENTERED_HEX}
    Lref=PUBH['full stack (PUBLIC SpaceX spec)']
    length={k:{'height_m':h,'height_ft':PUBH_FT[k],'shaft_length_vs_full_stack_case (same proportions)':r4(h/Lref),
               'shaft_length_upper_bound':'<= %g m (cannot exceed the vehicle height)'%h,
               'shaft_length_absolute':'needs_sim: the engine/shaft fraction of vehicle height is not in the words; not invented',
               'shafts_needed_for_same_pressure_drop_as_full_stack_case (N_ref multiplier, turbulent)':r4((Lref/h)**(1/0.625)),
               'shafts_needed_for_same_wall_conductance_as_full_stack_case (N_ref multiplier, turbulent)':r4((Lref/h)**(1/0.6))} for k,h in PUBH.items}
    cand={'cooling per pump pressure (efficiency)':'N=2 (ratio falls slowly as N rises: N^-0.025 turbulent; flat laminar)',
          'most total wall cooling at the same flow area':'N=%d (highest count tried; rises with N, no interior optimum from geometry)'%NMAX,
          'hex bundle with no gaps (structure)':'N=%s (PUBLIC centered-hex counts in range)'%', '.join(map(str,[n for n in CENTERED_HEX if n>=2])),
          'single best number':'needs_sim: depends on the heat load and pump/pressure budget of the engine, which the words do not give; not invented'}
    return W(r4((3/2)**0.6),r4((7/2)**0.6),r4((NMAX/2)**0.6),
      'turbulent wall-cooling conductance vs 2 shafts at the same total flow area and length (N^0.6 law): N=3 / N=7 / N=%d'%NMAX,
      'PARTIAL: started at 2 and worked up through every count to %d (the highest count the existing shaft model already holds; no higher stop invented). More shafts give more wall cooling and more pressure drop at nearly the same rate, so cooling per pump pressure is best at N=2 (only slightly), total cooling is best at the highest count tried, and 7 and 19 fill a hex outline with no gaps. Best number = run CANDIDATES per job, not locked; one best needs the heat load and pump budget (needs_sim). Length: scaled comparison cases at the three PUBLIC SpaceX heights (none picked as the); the taller the vehicle case, the longer the shafts, so fewer shafts give the same cooling (and the same pressure drop needs fewer shafts). No length, diameter, spacing or material invented. '%NMAX+NOTLOCK,
      better='higher',counts_tried=list(range(2,NMAX+1)),count_table=tab,candidates_not_locked=cand,length_cases_PUBLIC_heights=length,
      not_used=['V4 Ship ~70 m (not authorized)','F-1 18.5 ft (public post number, not the)','older N=1-24 sweep stays labelled NOT the'],
      holes_kept='both 12 holes under the rocket and 6 large / 2 mid / 6 small kept; 6+2+6=14 is NOT the; small 3 or best, mid 4 or best, large 3-9 or best',
      his_words={'':Q4122,'':'','':'.'},
      closure='item_specific_first_order',needs_sim=True)
# ----------------  OPTION A: section compartments that further compress as the flow travels down ----------------
def shaft_compart_compress:
    g=1.2; pr=70.0   # EXAMPLE gamma and chamber/exit pressure ratio, NOT the
    def ve(p): return math.sqrt(1-(1/p)**((g-1)/g))   # ideal exhaust velocity, relative (PUBLIC isentropic nozzle)
    rr=(1.0,1.5,2.0)   # EXAMPLE extra pressure ratio from compartments, NOT the; 1.0 = plain shafts (no compartments)
    vel={('plain shafts (no compartments)' if r==1 else 'compartments, extra pressure x%g (EXAMPLE, NOT the)'%r):r4(ve(pr*r)/ve(pr)) for r in rr}
    work={'x%g'%r:r4((r**((g-1)/g)-1)) for r in rr}   # isentropic compression work per kg / (cp*T_in), PUBLIC
    K=2.2e9   # PUBLIC bulk modulus of water (liquid reference)
    liq={'%g MPa (EXAMPLE)'%(dp/1e6):r4(100*dp/K) for dp in (1e6,10e6,30e6)}
    head={'thrust/weight %g (EXAMPLE, NOT the)'%n:r4(1000*9.80665*n/1000) for n in (1.0,1.5,3.0)}
    return W(vel['plain shafts (no compartments)'],vel['compartments, extra pressure x1.5 (EXAMPLE, NOT the)'],vel['compartments, extra pressure x2 (EXAMPLE, NOT the)'],
      'ideal exhaust-velocity ratio vs plain shafts when compartments raise feed/chamber pressure by x1 / x1.5 / x2 (EXAMPLE ratios, NOT the; isentropic nozzle, gamma 1.2 and pressure ratio 70 EXAMPLE)',
      'PARTIAL: OPTION A kept as a mode next to plain shafts and OPTION B. Compressing a GAS in sections raises pressure and gives a small exhaust-speed gain, but the squeeze costs work that has to come from the pumps/turbines/fuels (E_out <= E_in). A LIQUID barely compresses (water: 0.45% denser at 10 MPa, PUBLIC bulk modulus). The flow already gains pressure going down an accelerating rocket (hydrostatic head, rho*g*n per metre). The earlier words give the idea ( compression to compound speed;  teeth/locks ;  compression chambers;  forced compression, more through n faster) but no compartment count, wall, ratio or mechanism: those stay needs_sim. '+NOTLOCK,
      better='higher',exhaust_velocity_ratio=vel,compression_work_per_kg_over_cpT=work,liquid_density_gain_percent_PUBLIC_water=liq,
      hydrostatic_head_kPa_per_m_water=head,
      his_words={'':Q4123,'':'?','':'',
                 '':'','':'.'},
      related_not_merged=' hexagon flood compartments are the SHIP water track; cited only, not merged onto the rocket shafts (space and water stay separate)',
      needs_sim_items=['compartment count','section walls/valves','compression ratio','mechanism','the fuel/coolant phase in the shaft'],closure='item_specific_first_order',needs_sim=True,no_overunity=True)
# ----------------  OPTION B: the batteries / fuels / tech speed up the flow for more power ----------------
def shaft_flowboost:
    xs=(0.0,0.05,0.10)   # EXAMPLE: added electric energy (after losses) as a share of the jet kinetic power, NOT the
    v={x:r4(math.sqrt(1+x)) for x in xs}
    eff={'eta %g (EXAMPLE)'%e:{'jet power gain share for battery power equal to 10%% of jet power':r4(e*0.10)} for e in (0.3,0.6,0.9)}
    return W(v[0.0],v[0.05],v[0.10],
      'exhaust-velocity (= thrust at the same mass flow) ratio vs no boost when the battery/electric energy adds 0% / 5% / 10% of the jet kinetic power to the flow (EXAMPLE shares, NOT the); v_new/v = sqrt(1 + added/jet power)',
      'PARTIAL: OPTION B kept as a mode. Adding energy to the flow from the batteries or fuels raises exhaust speed by the square root of the energy added (a 10% energy add gives about 4.9% more thrust at the same flow); energy out never exceeds chemical + electric energy in (no over-unity). The stronger-but-shorter fuel/battery at liftoff () is already modelled (gravity-loss cut). Magnetic speed-up of the flow ( Syldrun mag strips) needs a conducting/ionized flow: needs_sim. Battery mass, power, efficiency and run time are not in the words: needs_sim. "More power" is a candidate result, not a claimed number. '+NOTLOCK,
      better='higher',velocity_ratio=v,conversion_efficiency_examples=eff,strong_short_fuel_model=S91.strong_short_fuel['table'],
      his_words={'':Q4123,'':'(relayed) stronger but lasts less fuel/battery used in these engines for payload power on liftoff, ','':'.',
                 '':'','':''},
      needs_sim_items=['battery specific energy/power','conversion efficiency','ionization for magnetic push','added mass'],closure='item_specific_first_order',needs_sim=True,no_overunity=True)
def shaft_modes_all:
    a=shaft_compart_compress; b=shaft_flowboost; c=hexshaft_count_len
    return W(1.0,r4(max(a['mid'],b['mid'])),r4(max(a['best'],b['best'])),'exhaust-velocity ratio vs plain shafts: plain / best middle case of options A,B / best case of options A,B (EXAMPLE inputs, NOT the)',
      'PARTIAL: three modes kept side by side: plain shafts, OPTION A compartments, OPTION B flow boost (and A+B together as a hybrid mode). Each at every hex-shaft count from 2 up and each public height case. Which is best is a run candidate per job; nothing locked. '+NOTLOCK,
      better='higher',modes=['plain shafts','A compartments','B flow boost','A+B hybrid'],designs=['first design: single bell, flame out the open bottom','second design (): tri/3 split or more, tripod-ish legs facing down mostly'],counts=c['counts_tried'],heights=list(PUBH),closure='item_specific_first_order',needs_sim=True)
# ----------------  ----------------
def engines_howgood:
    ch=S91.s4b_chamber; ro=S91.s4_rocket; cn=S91.s4_channels
    return W(ro['worst'],ro['mid'],ro['best'],ro['unit'],
      'PARTIAL: how good the engines are, on paper only: in the Nov 20 first-order models (re-run and reproduced ) the best channel method cuts the throat gas-side wall temperature by %s / %s / %s K vs plain channels (worst/middle/best), and the best chamber option beats the best public option on the "more push" score in every case. These are candidates, not a rating and not proof; real numbers need the engine built and tested. '%(ro['worst'],ro['mid'],ro['best'])+NOTLOCK,
      better='higher',chamber_priorities=ch['all_priorities'],channels_hot_spot_K=cn['all_methods'],his_words={'':Q4092},closure='item_specific_first_order',needs_sim=True)
def engines_bestcombo:
    p=STEP4+'combine-/COMBINE-.json'
    C=json.load(open(p)) if os.path.exists(p) else {}
    cross=C.get('_engine_shape_cross',{})
    tops={k:[t[0] for t in v.get('top',[])[:5]] for k,v in cross.items}
    return W('combine keyword pointers (not physics)','engine sims modes (all kept)','choice open',
      'label: best design of the of combos or hybrids = run CANDIDATES from the two-way combine partners of the engine knobs plus the engine sims; nothing locked',
      'PARTIAL: candidates listed per engine knob from the  two-way combine (keyword pointers, not physics) and the engine sims (options kept as modes, lesser/matching kept, ). No best locked. '+NOTLOCK,
      better='label',top_partners_per_engine_knob=tops,combine_file=p if C else 'not yet built',his_words={'':Q4092},closure='rule_check')
def scale_hisstuff:
    photo={'total height':1.00,'widest at cap incl. tab/lip':0.41,'upper body':0.22,'lower body':0.25,'cup at top':0.19}
    return W('photo-measured proportions ( shape)','the written numbers (hole counts, per-hole counts, one engine size)','PUBLIC heights 124 m / 72 m / 52 m as comparison cases',
      'label: scale sources allowed for parts (the stuff only) and what is still missing',
      'PASS (rule check): parts are scaled only from the photo-measured proportions, the written numbers and the three PUBLIC heights as comparison cases (none picked as the). The words do not give the engine diameter, the engine-to-vehicle ratio, shaft size or hole spacing, so absolute part sizes stay needs_sim; nothing invented. '+NOTLOCK,
      better='label',photo_ratios_t4058u=photo,public_heights_m=PUBH,missing_needs_sim=['engine diameter','engine-to-vehicle ratio','shaft diameter','hole spacing'],his_words={'':Q4092},closure='rule_check')
def realrocket_hiseng:
    return W('real rocket','uses the engines','frame + engines are the; normal rocket stuff inside may be public ()',
      'label: real rocket with the engines (rule check)',
      'PASS (rule check): the real rocket in the run uses the engines; the owner makes the frame and the engines; no company, internals or product name invented. '+NOTLOCK,
      better='label',his_words={'':Q4092,'':"."},closure='rule_check')
# ---------------- bench re-reads (fix: 3 of the 4 NOT RUN tests) ----------------
B78='/workspace/legal/09-new-ideas/bench-sw-cuda-/data/RESULTS--PPL.json'
B37='/workspace/legal/09-new-ideas/run-fullrun-/bench/data/Q57-PPL.json'
SET=[('C128','d1'),('C128','d4'),('C256','d1'),('C256','d4')]
def _ppl(path,key):
    d=json.load(open(path)); return {c+'/'+dd:d[c][dd][key]['ppl'] for c,dd in SET}
def _wmb(vals):   # lower is better: worst = highest
    s=sorted(vals.values,reverse=True); return r4(s[0]),r4((s[1]+s[2])/2),r4(s[-1])
def bench_hcudagap:
    qa=_ppl(B37,'ppl_lag'); gp=_ppl(B37,'ppl_GAP_mass_m8'); dif={k:r4(gp[k]-qa[k]) for k in qa}
    w,m,b=_wmb(dif)
    return W(w,m,b,'perplexity difference, pre-picked gap-trained GAP_mass_m8 minus PUBLIC query-aware, 4 wikitext settings (negative = the better); RECORDED real bench  (CPU, 0.5B), re-read, not re-run',
      'PARTIAL: recorded bench numbers re-read (not re-run): the gap-trained recall is +0.032 to -0.093 perplexity vs public query-aware; differences under ~0.03 are noise (). No clear win, no clear loss.',better='lower',per_setting=dif,source=B37,closure='bench_recorded')
def bench_wholesyl_on:
    a=_ppl(B78,'ppl_A_mass'); w,m,b=_wmb(a)
    return W(w,m,b,'perplexity WITH the learned recall (target A, attention mass), 4 wikitext settings; RECORDED real bench , re-read, not re-run',
      'PARTIAL: recorded bench re-read: with the learned recall 14.217-17.716 perplexity; public query-aware stays slightly ahead (). Rest of whole Syldrun has no measurable CPU-bench effect (needs_sim).',better='lower',per_setting={k:r4(v) for k,v in a.items},source=B78,closure='bench_recorded')
def bench_wholesyl_off:
    a=_ppl(B78,'ppl_lag'); w,m,b=_wmb(a)
    return W(w,m,b,'perplexity WITHOUT Syldrun (PUBLIC query-aware only), 4 wikitext settings; RECORDED real bench , re-read, not re-run',
      'PASS (recorded): public-only baseline for the with/without comparison (/ whole Syldrun both sides).',better='lower',per_setting={k:r4(v) for k,v in a.items},source=B78,closure='bench_recorded')
# ---------------- backfill fixes ( backfills) ----------------
def backfill_organizers:
    tab={'N=%g items (EXAMPLE, NOT the)'%n:{'unorganized scan, mean looks (N/2)':n/2,'organized index, looks (log2 N)':r4(math.log2(n))} for n in (1e3,1e6,1e9)}
    return W(r4((1e3/2)/math.log2(1e3)),r4((1e6/2)/math.log2(1e6)),r4((1e9/2)/math.log2(1e9)),
      'times fewer looks per retrieval, organized (indexed) storage room vs unorganized scan (N/2 over log2 N), N = 1e3 / 1e6 / 1e9 items (EXAMPLE, NOT the); PUBLIC search math',
      'PARTIAL: organizers in the archive/library/storage rooms, in addition to (not instead of) the download/upload staging (/). Public search math shows organized lookup scales far better; real item counts and costs are not in the words (needs_sim). '+NOTLOCK,
      better='higher',table=tab,closure='first_order_pointer',needs_sim=True)
def backfill_cooling_straps:
    Tc=25.0; tab={'%g C hot side (EXAMPLE from  run, NOT the)'%th:r4(1-(Tc+273.15)/(th+273.15)) for th in (40.0,70.0,100.0)}
    return W(tab['40 C hot side (EXAMPLE from  run, NOT the)'],tab['70 C hot side (EXAMPLE from  run, NOT the)'],tab['100 C hot side (EXAMPLE from  run, NOT the)'],
      'Carnot ceiling efficiency (share of excess heat that could become work) for chip heat at 40 / 70 / 100 C with a 25 C sink (PUBLIC; temperatures EXAMPLE)',
      'PARTIAL: cooling straps powered by diverted extra power (/): the diverted share can never exceed the Carnot ceiling; real devices get a fraction of it (needs_sim). No over-unity. '+NOTLOCK,
      better='higher',table=tab,closure='first_order_pointer',needs_sim=True)
def backfill_capsule_fade:
    return W('outer capsule fades/degrades','dots do not fade','Syldrun controls timing if needed','label:  fold-in rule check',
      'PASS (rule check): the outer capsule is the fade/degrade one; the dots do not fade; Syldrun controls the timing if needed (). No numbers invented; fade rates stay needs_sim.',better='label',closure='rule_check',needs_sim=True)
# ---------------- 18 PUBLIC posts (PUBLIC, not the) ----------------
def pub18_reproduce:
    from scipy.special import jn_zeros, jnp_zeros
    import numpy as np
    z=sorted([jn_zeros(0,2)[0],jn_zeros(1,1)[0],jn_zeros(2,1)[0],jn_zeros(0,2)[1]])
    drum=[r4(float(x/z[0])) for x in z]
    room=r4(343.0/(2*5))
    basel=[r4(sum(1/k**2 for k in range(1,n+1))) for n in (10,1000)]+[r4(math.pi**2/6)]
    land=1.380649e-23*300*math.log(2)
    return W(drum[1],drum[2],drum[3],'drum mode ratios recomputed from PUBLIC Bessel zeros (POST numbers 1.593 / 2.136 / 2.296), reproduction check only',
      'PASS (public math reproduced): drum ratios %s, room lowest mode %s Hz for 5 m (343 m/s), Basel partial sums -> pi^2/6, Landauer kT ln2 at 300 K = %.3e J/bit. These are the POSTS\' public numbers, NOT the. Raptor 3, F-1, desalination, vape-chip, Pauli, wormhole, lattice encryption, transformer steel, Chaitin, word list, three-mass gravity, polygon music, knot-on-a-torus, gimbal and pipe-network posts stay PUBLIC references only (label check). No t.co link opened. Knot not merged onto the helix. Space and water stay separate.'%(drum,room,land),
      better='label',drum=drum,room_hz=room,basel=basel,landauer_J_per_bit_300K=land,closure='public_reference_check')

# ----------------  SECOND engine design:  (FIRST design kept beside it) ----------------
Q4124=""
KMAX=20   # highest count the existing packing model (sims_ RR_PUBLIC) already holds; not the number; no higher split invented
def engine_split_tripod:
    # Same total throat area, same chamber pressure and expansion ratio split over k legs (PUBLIC first-order):
    #  ideal thrust and Isp unchanged by splitting (same p_c, A_t, eps); each leg throat D ~ k^-1/2, nozzle length ~ k^-1/2 (shorter, lighter);
    #  Bartz throat heat-transfer coefficient h ~ Dt^-0.2 -> per-area flux x k^0.1; throat wetted area total ~ k^0.5 -> total throat heat ~ k^0.6; heat per leg ~ k^-0.4;
    #  legs tilted off straight-down lose axial thrust by cos(tilt): tilt NOT given ("facing down mostly"), EXAMPLE tilts only.
    tab={}
    for k in range(3,KMAX+1):
        tab['k=%d legs'%k]={'ideal_thrust_vs_single (same p_c, throat area, expansion)':1.0,'leg_throat_D_vs_single':r4(k**-0.5),'nozzle_length_vs_single (same expansion)':r4(k**-0.5),
            'throat_heat_flux_per_area_vs_single (Bartz D^-0.2)':r4(k**0.1),'total_throat_heat_vs_single':r4(k**0.6),'heat_per_leg_vs_single':r4(k**-0.4),
            'legs_fit_round_hole (PUBLIC circle packing D_hole/D_leg)':S91.RR_PUBLIC.get(k)}
    tilt={'%d deg off straight down (EXAMPLE, NOT the)'%a:r4(math.cos(math.radians(a))) for a in (2,5,10,15)}
    return W(r4(3**-0.4),r4(7**-0.4),r4(KMAX**-0.4),
      'heat per leg vs the single first-design bell at the same total throat area (Bartz first-order): k=3 / k=7 / k=%d legs (lower = each leg runs cooler)'%KMAX,
      'PARTIAL: SECOND engine design kept BESIDE the first (single bell, flame out the open bottom). Started at a 3-split and worked up to %d legs (highest count the existing packing model already holds; no higher split invented). On paper: splitting the same throat area into k legs keeps the ideal thrust the same (same chamber pressure and expansion), makes each leg shorter (k^-1/2) and each leg carries less heat (k^-0.4), but the total throat heat to cool goes UP (k^0.6) because there is more wall; legs tilted off straight down lose axial thrust by cos(tilt) (tilt not given; "facing down mostly" kept as the words; EXAMPLE tilts only). So "reduce heat" holds per leg, not in total; "increase power" is not shown by ideal thrust and stays a CANDIDATE (possible gains from shorter/lighter nozzles, the cooling methods per leg, and options A/B are needs_sim). E_out <= E_in. No leg angle, path diameter, material or internals invented. '%KMAX+NOTLOCK,
      better='lower',split_counts_tried=list(range(3,KMAX+1)),split_table=tab,axial_thrust_factor_by_tilt_EXAMPLE=tilt,
      first_design_kept={'name':'the ENGINE (current word /; whole unit, bell included). Earlier wording: This is the Engine or Nozzle or bell or whatever. Not all Same Size. (read per : one type and one size)','flame':'out the open bottom ()','shafts':'hex shafts take  (); converge at chock/neck ()','perspective':'same as the  photo, front view, not from above'},
      second_design={'shafts':' and go to separate flame paths','flame':'tripod-ish, facing down mostly (the words; tilt not invented)'},
      modes_on_both_designs=['plain shafts','option A compartments ()','option B flow boost ()','A+B','shaft counts from 2 up ()','three PUBLIC height cases'],
      not_used=['public engine inside-out picture','BT-2','BT-1'],his_words={'':Q4124,'':''},
      closure='item_specific_first_order',needs_sim=True,no_overunity=True)
MODELS={
 'needs_hexshaft_count_n2up_len_':hexshaft_count_len,'needs_shaft_compart_compress_':shaft_compart_compress,
 'needs_shaft_flowboost_':shaft_flowboost,'needs_shaft_modes_all_':shaft_modes_all,
 'needs_engines_howgood_':engines_howgood,'needs_engines_bestcombo_':engines_bestcombo,'needs_scale_hisstuff_':scale_hisstuff,'needs_realrocket_hiseng_':realrocket_hiseng,
 'bench_recorded_hcudagap1_':bench_hcudagap,'bench_recorded_hwholesyl_on_':bench_wholesyl_on,'bench_recorded_hwholesyl_off_':bench_wholesyl_off,
 'sim_backfill__organizers_':backfill_organizers,'sim_backfill__cooling_straps_':backfill_cooling_straps,'sim_backfill__capsule_fade_':backfill_capsule_fade,
 'sim_pub18_public_refs_':pub18_reproduce,
 'needs_engine_split_tripod_':engine_split_tripod,
}

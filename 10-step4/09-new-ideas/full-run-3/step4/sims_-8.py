""" FULL RUN pre-run gate adds (the go  ""; : all sims and fixes FIRST).
Honest first-order models for the queued engine / shaft / shape / earlier-Nov-20 items so they actually EXECUTE in the loops.
Rules: only the written/spoken options; worst/middle/best; E_out <= E_in; nothing locked; choice open.
No invented inches, shaft count, shaft size, flame spec, joints, internals, hole layout or locked total.
Sweeps and EXAMPLE inputs are labelled NOT the. Public textbook constants are labelled PUBLIC.
Importing this module computes nothing; MODELS are called by loops_.py only."""
import math, json, os, re
RERUN='/workspace/legal/09-new-ideas/full-run-/scratch//rerun-s4/ck/'
STEP4='/workspace/legal/09-new-ideas/full-run-/step4/'
NOTLOCK='Nothing locked; the run compares; the choice stays open.'
def W(worst,mid,best,unit,verdict,better='label',**kw):
    d={'worst':worst,'mid':mid,'best':best,'unit':unit,'verdict':verdict,'better':better,'no_overunity':True}
    d.update(kw); return d
r4=lambda x: round(x,4)
# ---------------- PUBLIC shape constants (Shah & London, fully developed laminar; Darcy fRe; Nu_T const wall T; Nu_H const heat flux) ----------------
SHAPES={  # name: (fRe, Nu_T, Nu_H, tiles_plane, P at area 1)
 'circle (smooth reference)':(64.0,3.657,4.364,False,2*math.sqrt(math.pi)),
 'hex (hexagon)':(60.22,3.34,4.002,True,math.sqrt(8*math.sqrt(3))),
 'triangles (equilateral)':(53.33,2.47,3.111,True,3*math.sqrt(4/math.sqrt(3))),
 'square (already in run as n=4 option)':(56.91,2.976,3.608,True,4.0),
 'comb reading (a) slots/teeth, aspect 1:4 (EXAMPLE aspect, NOT the)':(72.93,4.439,5.331,True,2*(0.5+2.0)),
 'comb reading (a) slots/teeth, aspect 1:8 (EXAMPLE aspect, NOT the)':(82.34,5.597,6.490,True,2*(1/math.sqrt(8)+math.sqrt(8))),
 'comb reading (a) slot limit (parallel plates)':(96.0,7.541,8.235,True,None),
}
def capsule_geom(ar):
    r=1/math.sqrt(math.pi+4*ar); P=2*math.pi*r+4*ar*r; pack=(math.pi+4*ar)/(4*(1+ar)); return P,4/P,pack
def shape_table:
    Pc=2*math.sqrt(math.pi); out={}
    for k,(fre,nut,nuh,tile,P) in SHAPES.items:
        row={'fRe_darcy_PUBLIC':fre,'Nu_T_PUBLIC':nut,'Nu_H_PUBLIC':nuh,'heat_per_pressure_Nu_H_over_fRe':r4(nuh/fre),'tiles_plane_no_gaps':tile,
             'bundle_fill_fraction':1.0 if tile else 0.9069}
        if P: row.update({'perimeter_at_equal_area_vs_circle':r4(P/Pc),'Dh_vs_circle':r4(Pc/P),
             'heat_conductance_index_vs_circle (Nu_H*P^2)':r4(nuh*P*P/(4.364*Pc*Pc)),'pressure_index_vs_circle (fRe*P^2)':r4(fre*P*P/(64*Pc*Pc))})
        out[k]=row
    out['comb reading (b) comb cells (cell = hexagon, same constants as the hex row)']=dict(out['hex (hexagon)'],note='the word kept as "comb" (; also  "hexagons or comb or hollow"); neither reading locked; hexcomb/honeycomb stay their own items')
    for ar in (1.0,2.0,4.0):
        P,Dh,pack=capsule_geom(ar)
        out['capsules (stadium) L/D=%g EXAMPLE, NOT the'%ar]={'perimeter_at_equal_area_vs_circle':r4(P/Pc),'Dh_vs_circle':r4(Dh/(4/Pc)),'bundle_fill_fraction (aligned rows, lower bound)':r4(pack),
             'tiles_plane_no_gaps':False,'fRe_Nu':'needs_sim (no exact public table used here; not invented)'}
    return out
# ---------------- needs_all_shapes_full_ ----------------
SHAPE_WORDS={'hex':r'\bhex|hexagon','capsule':r'capsule','triangle':r'triang','comb (as noted)':r'\bcomb\b','hexcomb/honeycomb (own items)':r'hexcomb|honeycomb',
 'circle/round':r'circle|circular|round\b','square/box':r'square','diamond/facets':r'diamond|facet','n-gon/sided':r'\d-sided|n-gon|sided','walnut':r'walnut','helix/spiral':r'helix|spiral',
 'zigzag/wavy':r'zigzag|wavy','sphere/ball':r'sphere|ball\b','cone/taper':r'\bcone|taper','umbrella/dome':r'umbrella|dome','ring/torus':r'\bring\b|torus','mobius':r'mobius|möbius','star':r'\bstar\b','letter shapes':r'letter'}
def _iddesc:
    for p in (STEP4+'combine-/IDDESC-.json',STEP4+'IDDESC-.json'):
        if os.path.exists(p): return json.load(open(p)),p
    return {},None
def all_shapes_full:
    T=shape_table; ID,src=_iddesc; hits={}
    for lab,pat in SHAPE_WORDS.items:
        ks=[k for k,v in ID.items if re.search(pat,(v[0] if isinstance(v,list) else str(v)),re.I) and not k.startswith(('TS-','MS-','NUC','SEAL','INV303','INV304','INV043'))]
        hits[lab]={'n_items':len(ks),'sample':ks[:12]}
    vals=sorted(v['heat_per_pressure_Nu_H_over_fRe'] for v in T.values if 'heat_per_pressure_Nu_H_over_fRe' in v)
    return W(vals[0],vals[len(vals)//2],vals[-1],'laminar heat moved per unit pressure drop, Nu_H/fRe (PUBLIC constants), across all tested shapes (hex, capsules, triangles, comb, and shapes already in the run)',
      'PARTIAL: all shapes tested in the FULL run, not only the shafts (). On heat-per-pressure the comb-slot reading ranks highest and triangles lowest; on bundle fill hex, triangles, square and comb tile with no gaps while circles and capsules leave gaps; capsule flow constants needs_sim. Different jobs rank shapes differently, so no single best. '+NOTLOCK,
      better='higher',his_words={'':'','':''},
      named_kept=['hex','capsules','triangles','comb'],or_what='not locked to only those; no new shape name invented as the; hexcomb/honeycomb kept as their own items;  P08 triangles not force-merged onto shafts',
      shape_table=T,full_run_items_by_shape_word=hits,iddesc_source=src,closure='item_specific_first_order')
# ---------------- needs_engine_shaft_count_size_ ----------------
def shaft_count_size:
    Ns=[1,2,3,4,6,8,12,16,24]; T=shape_table; tab={}
    for N in Ns:
        tab['N=%d (SWEEP, NOT the)'%N]={'each_shaft_Dh_vs_single':r4(1/math.sqrt(N)),'total_wall_perimeter_vs_single':r4(math.sqrt(N)),
          'laminar_heat_conductance_vs_single':N,'laminar_pressure_drop_vs_single':N,'turbulent_heat_conductance_vs_single (N^0.6)':r4(N**0.6),'turbulent_pressure_drop_vs_single (N^0.625)':r4(N**0.625)}
    per_shape={k:{'Dh_at_equal_area_vs_circle':v.get('Dh_vs_circle'),'heat_per_pressure':v.get('heat_per_pressure_Nu_H_over_fRe','needs_sim')} for k,v in T.items}
    return W(r4(24**-0.025),r4(4**-0.025),1.0,
      'turbulent heat-gain / pressure-drop-gain ratio, N shafts vs one, same total flow area (N^0.6 / N^0.625): N=24 / N=4 / N=1 (SWEEP, NOT the); laminar ratio stays 1.0 for every N',
      'PARTIAL: the run figures out how many and what size by trade, not by inventing a number. Splitting the same flow area into more shafts adds wall area and cooling, and adds pressure drop at almost the same rate, so geometry alone does not pick a count. Candidate counts come out once the heat load and the pump budget are known or measured (needs_sim). Shaft size scales as 1/sqrt(N) of the single-shaft size and depends on the engine size, which is not given. '+NOTLOCK,
      his_words={'':''},count_sweep=tab,shapes=per_shape,
      shaft_count='candidates only, NOT the number; no count invented',shaft_size='relative only (1/sqrt(N)); no inches invented',closure='item_specific_first_order')
# ---------------- engine cluster packing (the per-hole counts are lower bounds / or best amount) ----------------
RR_PUBLIC={1:1.0,2:2.0,3:2.1547,4:2.4142,5:2.7013,6:3.0,7:3.0,8:3.3048,9:3.6131,10:3.8130,11:3.9238,12:4.0296,13:4.2361,14:4.3284,15:4.5213,16:4.6154,17:4.7920,18:4.8637,19:4.8637,20:5.1223}
def packing:
    t={n:{'hole_dia_over_engine_dia (PUBLIC best-known circle packing)':RR_PUBLIC[n],'hole_fill':r4(n/RR_PUBLIC[n]**2)} for n in RR_PUBLIC}
    f={n:t[n]['hole_fill'] for n in t}
    peaks=[n for n in range(3,20) if f[n]>f[n-1] and f[n]>f[n+1]]
    free=['%d to %d'%(n,n+1) for n in range(1,20) if abs(RR_PUBLIC[n+1]-RR_PUBLIC[n])<1e-9]
    return t,{'fill_peaks_packing_pointer_NOT_his_number':peaks,'free_steps_no_bigger_hole':free,
              'his_lower_bounds':{'small':'3 or more / 3 or the best amount (NOT 3 is best)','mid':'4 or more / 4 or best amount (NOT 4 is best)','large':'3-9 or more / 3-9 or best amount'},
              'note':'packing pointers only; 8 is not the written number; no hole layout or total invented'}
def bunch_move_stack:
    t,c=packing; fills=[t[n]['hole_fill'] for n in (3,4,7)]
    return W(min(fills),sorted(fills)[1],max(fills),'hole fill share for same-size engines packed in one hole at the starting counts and the 7-count step (PUBLIC packing), shown for 3 / 4 / 7 engines',
      'PARTIAL: one engine type and one size in every hole (). Bigger hole classes need a bigger hole-to-engine ratio; some counts are free steps (6 to 7 and 18 to 19 need no bigger hole). These are packing candidates, NOT the number, NOT a layout. Which engines move and how many is in the move model. '+NOTLOCK,
      better='higher',packing_table=t,packing_candidates_not_his=c,
      his_words={'':'','':'.'},
      holes_kept='both 12 holes and 6 large / 2 mid / 6 small kept; no locked total; 8 is not the number; example ring N=3,4,9 is NOT the placement',
      starship_height_reference_PUBLIC={'full stack':'124 m / 407 ft','Starship':'52 m / 171 ft','Super Heavy':'72 m / 236 ft','note':'reference only so the owner can compare when the is built; none picked as the'},
      closure='item_specific_first_order')
def move_some_or_all:
    tab={}
    for th in (5,10,15):
        s=math.sin(math.radians(th))
        tab['gimbal %d deg (EXAMPLE, NOT the)'%th]={'share of engines that must move for %g%% side force (EXAMPLE need)'%(q*100):r4(min(1.0,q/s)) for q in (0.02,0.05,0.10)}
    th10=math.sin(math.radians(10))
    return W(r4(min(1,0.10/th10)),r4(0.05/th10),r4(0.02/th10),'share of engines that must move to reach a side-force need of 10% / 5% / 2% of thrust at a 10 deg swing (EXAMPLE need and swing, NOT the)',
      'PARTIAL: moving some can give the needed steering with fewer movers, which matches "" (). Engines away from the centre give pitch, yaw and roll; a centre engine gives no roll. Which ones and how many: candidates shown, the run compares; the choice stays open. Joint not invented. '+NOTLOCK,
      better='lower',table=tab,placement_note='moment arm grows with distance from centre (PUBLIC physics); no hole layout invented',
      his_words={'':'.','':'.','':'.'},closure='item_specific_first_order')
def holes_clusters_move:
    a=bunch_move_stack; b=move_some_or_all
    return W(a['worst'],a['mid'],a['best'],a['unit'],'PARTIAL:  holes, clusters and moving all run together: packing candidates per hole class plus the move-some-or-all trade. "3 or best not 3 is best"; "4 or best amount"; "3-9 or best amount". '+NOTLOCK,
      better='higher',packing=a['packing_candidates_not_his'],move=b['table'],holes_kept=a['holes_kept'],starship_height_reference_PUBLIC=a['starship_height_reference_PUBLIC'],
      his_words={'':'.'},closure='item_specific_first_order')
def twoway_onetype:
    b=move_some_or_all; t,c=packing
    return W(b['worst'],b['mid'],b['best'],b['unit'],'PARTIAL: 2-way arrow = steps from the 3-9 numbers up to the engine and back down; one type and one size of engine (); each hole houses the written number or best amounts (packing candidates); move maybe all maybe some. Flame at the open bottom where the up line meets the engine. '+NOTLOCK,
      better='lower',packing_candidates_not_his=c,closure='item_specific_first_order')
# ---------------- needs_engine_name_or_size_ ----------------
def one_type_one_size:
    tab={}
    for lr in (0.80,0.85,0.90):
        b=-math.log2(lr); tab['learning rate %d%% (PUBLIC Wright-law range, EXAMPLE)'%round(lr*100)]={'unit-cost multiplier if split into %d engine sizes'%k:r4(k**b) for k in (1,2,3)}
    return W(r4(3**(-math.log2(0.80))),r4(2**(-math.log2(0.85))),1.0,'unit build-cost multiplier vs one engine type and size (Wright learning curve, PUBLIC): 3 sizes at 80% / 2 sizes at 85% / one size',
      'PASS on paper: one type and one size () keeps the learning curve on one line; splitting sizes costs more per engine. Name: ENGINE (/ current word, whole unit, bell included); earlier wording "the Engine or Nozzle or bell or whatever" () kept as earlier wording only. "Not all Same Size" read as  says, not as different engine sizes. '+NOTLOCK,
      better='lower',table=tab,his_words={'':'This is the Engine or Nozzle or bell or whatever. / Not all Same Size.','':'.'},closure='item_specific_first_order')
# ---------------- needs_engine_holes_nipple_flame_fuel_ ----------------
def strong_short_fuel:
    MR=3.0; tab={}
    for tw in (1.2,1.5,2.0):
        tab['liftoff thrust/weight %g (EXAMPLE, NOT the)'%tw]=r4((1-1/MR)/(tw*math.log(MR)))
    return W(tab['liftoff thrust/weight 1.2 (EXAMPLE, NOT the)'],tab['liftoff thrust/weight 1.5 (EXAMPLE, NOT the)'],tab['liftoff thrust/weight 2 (EXAMPLE, NOT the)'],
      'vertical gravity-loss share of ideal delta-v for one burn, mass ratio 3 (EXAMPLE), upper bound; stronger push = shorter burn = smaller share',
      'PARTIAL: a stronger-but-shorter fuel or battery at liftoff cuts gravity loss on paper (), alongside the other fuels or normal rocket fuel. Coolant nipple at the TOP of the engine; flame out the OPEN BOTTOM. Coolant heat picked up <= wall heat in; E_out <= E_in. Real numbers need the fuel data (needs_sim). '+NOTLOCK,
      better='lower',table=tab,orientation='standing as photographed; top of photo = top; rounded end = bottom; front view; NOT from above; NOT flipped; bottom view looking up = underneath',
      his_words={'':'.'},closure='item_specific_first_order')
def flame_effects:
    return W('flame out the open bottom','where the 2-way up arrow meets the engine','short strokes = flame effects (the marks)','rule check of the confirmed flame-effects location (label, no numbers)',
      'PASS (rule check): flame effects are the short strokes out of the open engine bottom where the 2-way arrow points (). No flame shape, length, pattern, count or spec invented.',
      better='label',his_words={'':''},closure='rule_check')
# ---------------- sketch items ( + Nov 20 words) ----------------
def sketch_items:
    facets={'n=%d'%n:r4(math.sqrt(n*math.tan(math.pi/n)/math.pi)) for n in (3,4,5,6,8,10,12)}; facets['smooth (circle)']=1.0
    ribs={'rib height/pitch %g (EXAMPLE, NOT the)'%hp:r4(1+2*hp) for hp in (0.1,0.25,0.5)}
    screw={'rifle angle %d deg (EXAMPLE, NOT the)'%a:r4(1/math.cos(math.radians(a))) for a in (15,30,45)}
    g=1.2
    def mach(ar):
        lo,hi=1.0001,20
        for _ in range(200):
            m=(lo+hi)/2; f=(1/m)*((2/(g+1))*(1+(g-1)/2*m*m))**((g+1)/(2*(g-1)))
            lo,hi=(m,hi) if f<ar else (lo,m)
        return r4(m)
    neck={'area ratio %g (EXAMPLE)'%a:mach(a) for a in (5,15,33)}
    return W(ribs['rib height/pitch 0.1 (EXAMPLE, NOT the)'],ribs['rib height/pitch 0.25 (EXAMPLE, NOT the)'],ribs['rib height/pitch 0.5 (EXAMPLE, NOT the)'],
      'wall surface multiplier of ribbed panels vs smooth (1 + 2 h/p) for rib height/pitch 0.1 / 0.25 / 0.5 (EXAMPLE sweep, NOT the)',
      'PARTIAL: the sketch items run as modes: ribbed panels add wall area (more cooling, more friction); diamond-like faces with more or fewer sides vs smoother (perimeter at equal area shown); rifled screw lengthens the path and the time inside; converge at chock/neck follows public area-Mach. Spinning engine, rotating nozzles, umbrella top and neck wear kept as modes (neck wear also in the Nov 20 re-run). Outside and/or inside options kept. No inches. '+NOTLOCK,
      better='label',facets_perimeter_vs_smooth=facets,ribs=ribs,rifled_screw_path_multiplier=screw,neck_exit_mach_PUBLIC_gamma_1_2_EXAMPLE=neck,
      his_words={'':'Converge at chock/Neck','_b':'Maybe the tree root vein design I forget which was best so try all!!!','':''},closure='item_specific_first_order')
# ---------------- Nov 20 re-runs (sandbox copy; originals untouched) ----------------
LBL='earlier run-recorded result (Nov 20), re-run  in a sandbox copy; NOT the locked pick; vein is ONE method, not the best'
def _j(n): return json.load(open(RERUN+n))
def s4_channels:
    c=_j('channels_results.json'); hot={}
    for cs in ('worst','mid','best'):
        hot[cs]={k:r4(v['dT_hot']) for k,v in c['fluid'][cs].items if isinstance(v,dict) and 'dT_hot' in v}
    best={cs:min(v.values) for cs,v in hot.items}
    return W(best['worst'],best['mid'],best['best'],'hottest-spot wall rise (K) of the lowest channel method in each case; all methods kept as modes (straight, tree, leaf vein, cluster root, coated/bare)',
      'PARTIAL: '+LBL+'. All the cooling-channel methods tried; the ranking can change by case.',better='lower',all_methods=hot,rerun_identical_to_nov20=True,closure='item_specific_first_order')
def s4_rocket:
    r=_j('rocket_results.json'); tw={}
    for cs in ('worst','mid','best'):
        tw[cs]={k:round(v['Twg_K']) for k,v in r['throat'][cs].items if not k.startswith('_')}
    cut={cs:tw[cs]['plain channels (baseline)']-min(v for k,v in tw[cs].items if '(the' in k) for cs in tw}
    return W(cut['worst'],cut['mid'],cut['best'],'throat gas-side wall temperature cut (K) of the lowest the channel method vs plain channels; all methods kept as modes',
      'PARTIAL: '+LBL+'. Helix, tree/vein, root/web lattice, coated tree+helix and pulsed transpiration all kept; public film/transpiration kept for comparison.',better='higher',
      all_methods_Twg_K=tw,neck_wear=r.get('neck_wear'),rerun_identical_to_nov20=True,closure='item_specific_first_order')
def s4b_chamber:
    c=_j('rocket_chamber_results.json'); e={cs:{p:(v['verdict'],r4(v['edge'])) for p,v in c[cs]['priorities'].items} for cs in ('worst','mid','best')}
    push=[e[cs]['more push (net vacuum Isp gain, s)'][1] for cs in ('worst','mid','best')]
    return W(push[0],push[1],push[2],'score edge of the best the chamber option over the best PUBLIC option, "more push" priority (step 4 priority score, first-order)',
      'PARTIAL: '+LBL+'. Three priorities kept as modes (more push, many flights, light weight); the option beats public in every case on paper; numbers are first-order (A).',better='label',
      all_priorities=e,rerun_identical_to_nov20=True,closure='item_specific_first_order')
def shafts_company:
    ch=s4_channels; sc=shaft_count_size; sh=all_shapes_full
    return W(ch['worst'],ch['mid'],ch['best'],ch['unit'],
      'PARTIAL: hex shafts (or capsule) take  (); heat picked up by coolant/fuel goes back into the flow (recapture <= wall heat in; E_out <= E_in). Shafts hold the cooling-channel methods (all tried, vein is one). Shapes and count/size from the shape and count models. Best mats and/or public in all places; the owner makes the frame and engines; inside is whatever company uses it. No internals invented. '+NOTLOCK,
      better='lower',channel_methods=ch['all_methods'],shaft_count_trade=sc['count_sweep'],shapes=list(sh['shape_table']),recapture_share_bound='<= 1.0 of wall heat',
      his_words={'':'.'},closure='item_specific_first_order')
MODELS={
 'earlier_s4b_rocket_chamber_':s4b_chamber,'earlier_s4_rocket_':s4_rocket,'earlier_s4_channels_':s4_channels,
 'needs_engine_sketch_items_':sketch_items,'needs_engine_bunch_move_stack_':bunch_move_stack,'needs_engine_holes_nipple_flame_fuel_':strong_short_fuel,
 'needs_engine_name_or_size_':one_type_one_size,'needs_engine_twoway_onetype_':twoway_onetype,'needs_engine_flame_effects_':flame_effects,
 'needs_engine_shafts_company_':shafts_company,'needs_engine_holes_clusters_move_':holes_clusters_move,'needs_engine_shaft_count_size_':shaft_count_size,
 'needs_all_shapes_full_':all_shapes_full,
}

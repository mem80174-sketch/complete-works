"""-: NEW file (nothing existing is changed). Dedicated sims for the outside/inside shape work + Part-1 fuel/battery derived inputs.
the drawings in -> enlarged to the three public comparison heights named -> first-order public geometry/physics out.
  the sources:  sketch "outside and, or, inside options" (three small top drawings, rocket-engine-/sketch-.jpg, crop crops-/three-small.png);
                photo "" (shape-photo-.jpg; shape only, product NOT named);
               - front view as photographed, NOT from above, NOT flipped;  "."
               /: use the made things + public physics + size references so the sims work out how tall/large/capacity; ask only where those cannot answer.
  Public comparison heights (the instruction, none picked as the): full stack 124 m / 407 ft, Starship 52 m / 171 ft, Super Heavy 72 m / 236 ft.
RULES: every number is DERIVED on paper (the drawing ratios x public height x public physics), labelled so, never written as if written it. Not locked. No best chosen.
  models: the drawings show NO wall thickness, so thin/bulge run on the OUTLINE; inside = same outline as a cavity (upper bound, kept recorded). : the wall range "" -> wall sweep models below (CFRP = the filed PPA-3 claim 7; Al 7075-T6 public reference).
 Variation parameters (thin x0.8/x0.6, bulge x1.2/x1.4, waist +-25%, feature moved down/up, facet side counts) are a SWEEP GRID, NOT the numbers; the original and every variation are kept.
 E_out <= E_in everywhere (no over-unity). Importing computes nothing; MODELS are called only by a loops file or by an isolated run."""
import math, json, re, os
STEP4='/workspace/legal/09-new-ideas/full-run-/step4/'
NOTLOCK='Nothing locked; no best chosen; the separate physics rankings are the real ones; the run compares; the choice stays open.'
def W(worst,mid,best,unit,verdict,better='label',**kw):
    d={'worst':worst,'mid':mid,'best':best,'unit':unit,'verdict':verdict,'better':better,'no_overunity':True}; d.update(kw); return d
r4=lambda x: round(x,4)
PUBH={'full stack (PUBLIC, the comparison height, not the design)':124.0,'Super Heavy (PUBLIC, the comparison height, not the design)':72.0,'Starship ship (PUBLIC, the comparison height, not the design)':52.0}
PUBH_FT={'full stack (PUBLIC, the comparison height, not the design)':407,'Super Heavy (PUBLIC, the comparison height, not the design)':236,'Starship ship (PUBLIC, the comparison height, not the design)':171}
PUB_BODY_D=9.0   # PUBLIC reference only (Starship body diameter, public fact); not the, not a design input
HIS_WORDS={
 '_sketch':'outside and, or, inside options',
 '_photo':'',
 '':'.',
 '':".",
 '':"."}
# ---------------- the drawings as measured profiles: (t = y/H from top, w = full width / H) ----------------
def _norm_stations(st,y0,y1):
    H=float(y1-y0); return [((y-y0)/H, 2.0*h/H) for y,h in st]
#  PHOTO (shape-photo-.jpg, viewed at 768x1024, standing as photographed, front view; half-widths read from the photo, cap by colour mask; side tab/clip omitted = not round). +-5 px of 694 px height.
PHOTO_ST=[(118,48),(125,70),(140,90),(160,100),(180,105),(200,109),(220,112),(240,119),(268,121),(270,98),(300,98),(440,100),(465,100),(470,105),(690,105),(700,90),(740,80),(780,68),(800,55),(806,35),(812,0)]
PHOTO=_norm_stations(PHOTO_ST,118,812)
#  SKETCH, three small top drawings (crops-/three-small.png). d1 ribbed idea, d3 smoother third: per-row widths of the traced outline (every 2nd row). d2 panels/diamond: hand stations read from the outline.
D1_RAW=[2,28,40,43,47,49,47,40,42,42,37,44,53,47,46,60,66,75,84,85,85,86,85,83,83,86,91,92,94,95,95,95,96,98,98,100,99,98,99,99,99,99,100,101,102,102,102,102,102,102,102,101,101,100,99,99,99,101,101,101,102,102,103,102,101,101,99,96,97,102,104,103,105,106,106,106,104,104,102,99,95,94,95,97,99,101,104,106,107,108,108,107,106,104,100,95,94,96,101,105,108,109,110,108,106,104,100,96,94,92,96,100,101,103,103,103,101,99,96,93,93,94,93,92,88,86,78,72,66,59,33]
D3_RAW=[9,23,36,55,69,77,82,88,93,97,104,111,116,119,122,125,128,132,135,138,141,143,144,147,148,150,150,149,148,147,144,142,138,132,125,120,117,114,112,110,108,107,104,101,97,86,84,84,85,85,85,87,88,88,87,88,87,89,88,87,88,88,88,88,90,89,89,90,90,91,92,91,92,92,92,92,92,92,92,92,93,94,95,94,94,93,93,93,93,92,92,90,90,90,90,90,88,88,88,87,86,86,86,87,85,85,84,85,86,85,85,85,86,86,86,85,85,82,73,65,54,49,43,40,36,30]
D1=[(i/(len(D1_RAW)-1), w/262.0) for i,w in enumerate(D1_RAW)]
D3=[(i/(len(D3_RAW)-1), w/251.0) for i,w in enumerate(D3_RAW)]
D2_ST=[(12,0),(35,34),(60,72),(85,104),(110,125),(150,135),(190,126),(230,98),(265,72),(295,66),(300,0)]   # crop px rows (apex at 12, foot at 300); widths = right edge minus left edge
D2=[((y-12)/288.0, w/288.0) for y,w in D2_ST]
BASES={'photo shape ( photo; front view as photographed)':PHOTO,
       'sketch 1 ribbed idea ( sketch, top-left)':D1,
       'sketch 2 panels / angles like a diamond ( sketch, top-middle)':D2,
       'sketch 3 smoother ( sketch, top-right; slanted stem straightened, row widths kept)':D3}
PHOTO_KEY='photo shape ( photo; front view as photographed)'
SKETCH_KEYS=[k for k in BASES if k!=PHOTO_KEY]
def _interp(pr,t):
    if t<=pr[0][0]: return pr[0][1]
    for (t0,w0),(t1,w1) in zip(pr,pr[1:]):
        if t<=t1: return w0 if t1==t0 else w0+(w1-w0)*(t-t0)/(t1-t0)
    return pr[-1][1]
NGRID=2001
def _grid(pr,warp=1.0,scale=1.0,waist=0.0):
    out=[]
    for i in range(NGRID):
        t=i/(NGRID-1); w=_interp(pr,t**warp)*scale*(1.0+waist*math.sin(math.pi*t)); out.append(max(w,0.0))
    return out
VARIATIONS=[  # name, kwargs: SWEEP GRID, NOT the NUMBERS
 ('original (the drawing, unchanged)',dict),
 ('thinned x0.8 (radial, sweep grid)',dict(scale=0.8)),('thinned x0.6 (radial, sweep grid)',dict(scale=0.6)),
 ('bulged x1.2 (radial, sweep grid)',dict(scale=1.2)),('bulged x1.4 (radial, sweep grid)',dict(scale=1.4)),
 ('waist bulge +25% (sweep grid)',dict(waist=0.25)),('waist pinch -25% (sweep grid)',dict(waist=-0.25)),
 ('features moved down the length (t^1.25 warp, sweep grid)',dict(warp=1.25)),('features moved up the length (t^0.8 warp, sweep grid)',dict(warp=0.8)),
]
def geometry(w):
    """w = full width/H on t grid. Revolve about the vertical axis. Returns dimensionless V/H^3, S/H^2 (closed: lateral + end discs), frontal A/H^2, centroid t, Dmax/H, interior area ratio."""
    n=len(w); dt=1.0/(n-1); r=[x/2 for x in w]
    V=0.0; Sl=0.0; A=0.0; mt=0.0
    for i in range(n-1):
        r0,r1=r[i],r[i+1]; rm=(r0+r1)/2
        V+=math.pi*dt*(r0*r0+r0*r1+r1*r1)/3
        Sl+=math.pi*(r0+r1)*math.sqrt(dt*dt+(r1-r0)**2)
        A+=(w[i]+w[i+1])/2*dt
        mt+=math.pi*rm*rm*((i+0.5)*dt)*dt
    S=Sl+math.pi*r[0]**2+math.pi*r[-1]**2
    lo,hi=int(0.08*(n-1)),int(0.92*(n-1)); sec=[x*x for x in r[lo:hi+1]]
    ar=max(sec)/min(sec) if min(sec)>1e-12 else None
    return {'V':V,'S':S,'A':A,'tc':(mt/V if V>0 else None),'D':max(w),'Q':36*math.pi*V*V/S**3,'area_ratio':ar}
def mach_from_area(ar,g=1.2):
    """PUBLIC isentropic supersonic root of A/A* (gamma 1.2 = public typical hot-gas value, NOT the)."""
    if not ar or ar<=1.0000001: return 1.0
    f=lambda M:(1/M)*((2/(g+1))*(1+(g-1)/2*M*M))**((g+1)/(2*(g-1)))
    lo,hi=1.0,40.0
    for _ in range(80):
        mid=(lo+hi)/2
        if f(mid)<ar: lo=mid
        else: hi=mid
    return (lo+hi)/2
def facet_k(n): return math.sqrt(n*math.tan(math.pi/n)/math.pi)   # PUBLIC: regular n-gon perimeter vs circle at equal area
def table_for(key,facets=False):
    pr=BASES[key]; rows={}
    g0=geometry(_grid(pr))
    variants=list(VARIATIONS)
    for name,kw in variants:
        g=geometry(_grid(pr,**kw)); row={'dimensionless':{'V_over_H3':r4(g['V']),'S_over_H2':r4(g['S']),'frontal_A_over_H2':r4(g['A']),'Dmax_over_H':r4(g['D']),
           'slenderness_H_over_Dmax':r4(1/g['D']),'isoperimetric_Q (1 = sphere)':r4(g['Q']),'volume_centroid_from_top_t':r4(g['tc']),
           'capacity_per_wall_area_V_over_S_over_H':r4(g['V']/g['S']),'wall_area_per_capacity_S_over_V_times_H':r4(g['S']/g['V']),
           'interior_area_ratio_max_over_min_(ends 8% excluded)':(r4(g['area_ratio']) if g['area_ratio'] else None),
           'if_narrowest_interior_section_were_a_throat_PUBLIC_isentropic_exit_Mach_gamma1.2':r4(mach_from_area(g['area_ratio']))},
           'vs_original':{'required_wall_thickness_x (same pressure+material, hoop ~ D)':r4(g['D']/g0['D']),'shell_mass_index_x (wall area x required thickness)':r4(g['S']*g['D']/(g0['S']*g0['D']))}}
        row['at_public_heights']={}
        for hk,H in PUBH.items:
            row['at_public_heights'][hk]={'height_m':H,'height_ft':PUBH_FT[hk],'max_diameter_m (derived)':round(g['D']*H,2),'outer_volume_m3 / inside capacity upper bound m3 (derived)':round(g['V']*H**3,1),
              'wall_area_m2 (derived)':round(g['S']*H*H,1),'frontal_area_m2 (derived)':round(g['A']*H*H,1),'inside_capacity_as_water_tonnes (derived, 100% fill, wall not subtracted)':round(g['V']*H**3,1),
              'implied_diameter_vs_PUBLIC_9m_body (reference only)':round(g['D']*H/PUB_BODY_D,2)}
        rows[name]=row; rows[name]['_raw']=g
    if facets:   # the words on the sketch: "angles like diamond but more of less sides/faces"
        rows['_facets']={}
        for n in (3,4,5,6,8,9):
            k=facet_k(n); rows['_facets']['%d-sided cross-section (equal area, sweep of the "more or less sides/faces")'%n]={'wall_area_x_vs_round':r4(k),'volume_x_vs_round':1.0,'isoperimetric_Q_x_vs_round':r4(1/k**3)}
    return rows
def _strip(rows):
    out={}
    for k,v in rows.items:
        out[k]={a:b for a,b in v.items if a!='_raw'} if isinstance(v,dict) and '_raw' in v else v
    return out
def _wmb(rows,fn):
    vals=sorted(fn(v['_raw']) for k,v in rows.items if isinstance(v,dict) and '_raw' in v); return vals[0],vals[len(vals)//2],vals[-1]
INTEG_NOTE=('Method: the drawing outline (measured ratios) -> revolved about the vertical axis (front view as photographed, not flipped, not from above) -> enlarged to each of the three public comparison heights '
 '-> volume, wall area, frontal area, capacity, wall-thickness-needed and shell-mass index by public geometry/pressure-vessel scaling. INSIDE use = same outline as a cavity (upper bound; the drawing shows no wall thickness, none invented). '
 'Round sections are assumed for the revolve (the photo object is round; the sketch drawings are side views). Not locked; no best chosen.')
USES={'as_frame':': could be the frames (outer shell / vehicle form): capacity, wall area to build, frontal area, implied diameter at each public height, required wall thickness x and shell-mass index vs the original',
      'as_engine':': one or more may work for the engine design: scale-free numbers for the inside as a flow passage / chamber (interior area ratio, PUBLIC isentropic Mach if the narrowest section were the throat, wall area per capacity = cooling area available per volume). the engine sketch (single bell, flame out the open bottom, hex shafts converging at the choke/neck, second tripod-split design) is NOT replaced; absolute engine size vs vehicle is not given -> needs_sim for absolute engine size',
      'both_kept':'not locked as only the frame or only the engine; every shape and every variation kept; lesser and matching versions kept'}
HIS_OTHER_ITEMS=['HENG-SHAFTS-COOLANT-FUEL1 (hex shafts: coolant and fuel down to the neck)','HENG-HEXSHAFT-N2UP-T4122U1','HENG-SHAFT-COMPART-T4123U1','HENG-SHAFT-FLOWBOOST-T4123U1','HENG-SPLIT-TRIPOD-T4124U1 (second engine design)','HENG-FUEL-STRONGSHORT1 ()','#319 new fuel / best fuel-power combos ()','#269 batteries','#340 denser batteries / fuel cells / fuel energy ()','#366 short-range engines/batteries 1200 / 1260 km ()','#383 battery+capacitor hybrid store ()','#26 heat/power cross-feed loop','HENG-HOLE-CONTAINS-ENGINES1 (holes, /)']
def _rank(cases):
    """cases: {name: (raw_geometry, vs_original_dict)}. Per-metric ON-PAPER orderings (all kept, NOT an overall rank, nothing locked; the separate physics rankings are the real ones)."""
    M={'isoperimetric_Q (higher = more capacity per wall area; frame/tank use)':(lambda g,v:g['Q'],True),
       'wall_area_per_capacity S/V x H (higher = more wall/cooling area per volume; engine/cooling use)':(lambda g,v:g['S']/g['V'],True),
       'shell_mass_index vs original (lower = lighter shell at same pressure)':(lambda g,v:v['shell_mass_index_x (wall area x required thickness)'],False),
       'interior_area_ratio max/min (higher = more convergence if used as a passage; ends 8% excluded but a tapering closed foot inflates it - read with care)':(lambda g,v:g['area_ratio'] or 0.0,True)}
    out={}
    for m,(fn,hi) in M.items:
        L=sorted(((fn(g,v),n) for n,(g,v) in cases.items),reverse=hi)
        out[m]=[(n,r4(x)) for x,n in L]
    return out
# ---------------- sim 1: photo shape ----------------
def inout_photo_t4128u:
    rows=table_for(PHOTO_KEY); lo,mid,hi=_wmb(rows,lambda g:g['Q'])
    org=rows['original (the drawing, unchanged)']['_raw']
    return W(r4(lo),r4(mid),r4(hi),'isoperimetric quotient Q = 36 pi V^2 / S^3 (dimensionless, 1 = sphere; higher = more capacity per wall area) of  photo shape outline across the original + 8 thin/bulge/move variations, worst / middle / best (ON PAPER, derived from photo ratios, not locked; the same Q at all three public heights)',
      'PARTIAL:  photo shape, standing front view as photographed, tried BOTH as outside (frame form) AND as inside (cavity) and enlarged to the three public comparison heights. Original: V=%.4f H^3, wall area %.4f H^2, widest section %.3f H, Q=%.3f. '%(org['V'],org['S'],org['D'],org['Q'])+
      'Thinning (x0.8, x0.6) shrinks capacity ~D^2 and wall area ~D while Q falls; bulging (x1.2, x1.4) raises capacity faster than wall area (Q up) but needs wall thickness ~ D (same pressure) so shell-mass index rises; moving the features down/up shifts the volume centroid. Thickness/material/performance NOT in the drawing: not invented. '+NOTLOCK,
      better='higher',his_words={'_photo':HIS_WORDS['_photo'],'':HIS_WORDS['']},method=INTEG_NOTE,uses=USES,
      photo_stations_px_768x1024={'stations (y_px, half_width_px)':PHOTO_ST,'note':'re-measured  from the photo file; the older  trace (sim_photo_shape_in_out_: V/H^3 0.05845) does NOT overlay this photo (off-centre, bottom clear cup missing) and is kept recorded, not overwritten; this one supersedes it as the photo-matched outline'},
      table=_strip(rows),rankings_on_paper_not_locked=_rank({n:(v['_raw'],v['vs_original']) for n,v in rows.items if isinstance(v,dict) and '_raw' in v}),his_other_items_that_plug_in=HIS_OTHER_ITEMS,closure='item_specific_first_order',needs_sim=True,
      still_needs_sim=['absolute engine size vs vehicle (not given; searched  sketch+photo, -, , : only "same sized bells", counts, and public heights)','wall thickness / material (drawing shows none; no filed text gives one for this shape)'])
# ---------------- sim 2: three sketch drawings ----------------
def inout_sketch3_t4128u:
    allr={}; Qs=[]; CASES={}
    for k in SKETCH_KEYS:
        rows=table_for(k,facets=(k.startswith('sketch 2'))); allr[k]=_strip(rows)
        for nn,vv in rows.items:
            if isinstance(vv,dict) and '_raw' in vv: CASES[k.split(' (')[0]+' | '+nn]=(vv['_raw'],vv['vs_original'])
        Qs+= [v['_raw']['Q'] for kk,v in rows.items if isinstance(v,dict) and '_raw' in v]
    Qs.sort
    o={k:geometry(_grid(BASES[k])) for k in SKETCH_KEYS}
    return W(r4(Qs[0]),r4(Qs[len(Qs)//2]),r4(Qs[-1]),'isoperimetric quotient Q (dimensionless, 1 = sphere) of the three  sketch outside/inside drawings across original + 8 variations each (27 cases), worst / middle / best (ON PAPER, derived from sketch ratios, not locked)',
      'PARTIAL:  sketch "outside and, or, inside options" (three small top drawings: ribbed idea / panels, angles like a diamond but more or less sides/faces, smoother third) each run as outside AND inside, enlarged to the three public heights, with thin / bulge / move variations. '
      'Originals (V/H^3, S/H^2, widest/H, Q): ribbed %.4f, %.4f, %.3f, %.3f; diamond/panels %.4f, %.4f, %.3f, %.3f; smoother %.4f, %.4f, %.3f, %.3f. '%tuple(x for k in SKETCH_KEYS for x in (o[k]['V'],o[k]['S'],o[k]['D'],o[k]['Q']))+
      'Ribs add wall area on the ribbed outline (cooling area, more friction); more/fewer sides on the diamond drawing are swept at equal area (3..9 sides: wall area x%.3f..%.3f vs round). Sketch proportions are a hand drawing (+- a few %%); wall thickness not drawn. '%(facet_k(9),facet_k(3))+NOTLOCK,
      better='higher',his_words={'_sketch':HIS_WORDS['_sketch'],'':HIS_WORDS['']},method=INTEG_NOTE,uses=USES,
      sketch_sources={'image':'09-new-ideas/rocket-engine-/sketch-.jpg','crop':'09-new-ideas/rocket-engine-/crops-/three-small.png','d1/d3':'per-row widths of the traced outline','d2':D2_ST,'note':'sketch 3 stem is drawn slanted; row widths kept (straightened), a small overstatement of stem width'},
      table=allr,rankings_on_paper_not_locked=_rank(CASES),his_other_items_that_plug_in=HIS_OTHER_ITEMS,closure='item_specific_first_order',needs_sim=True,
      still_needs_sim=['which one(s) work for the engine: needs the engine size vs vehicle (not given) - kept as options','wall thickness / material (not drawn, not filed)'])
# ---------------- Part 1 table reader: the #319 candidate table (new-fuel-) ----------------
T2985='/workspace/legal/09-new-ideas/new-fuel-/RESULTS-.md'
def _fuel_rows:
    rows={}
    if not os.path.exists(T2985): return rows
    for l in open(T2985,encoding='utf-8',errors='replace'):
        if not re.match(r'^\| \d+ \|',l): continue
        c=[x.strip for x in l.strip.strip('|').split('|')]
        if len(c)<8: continue
        m=re.match(r'([\d.]+) / ([\d.]+)',c[2]); wk=re.match(r'([\d.]+)/([\d.]+)/([\d.]+)',c[3]); wl=re.search(r'/ ([\d.]+)×',c[4]) if len(c)>4 else None
        if m and wk: rows[c[1]]={'MJ_per_kg':float(m.group(1)),'MJ_per_L':float(m.group(2)),'work_MJ_per_kg_worst_mid_best':[float(wk.group(i)) for i in (1,2,3)],'work_vs_diesel_L_mid':(float(wl.group(1)) if wl else None)}
    return rows
PICK=['Diesel (baseline)','Dense e-cycloalkane','Liquid H2 + PEM','LFP battery pack','NMC battery pack','Solid-state Li-metal pack','Li-S pack','Li-air pack']
def _pick(rows):
    out={}
    for p in PICK:
        for k,v in rows.items:
            if k.startswith(p): out[k]=v; break
    return out
# ---------------- sim 3: frame vs engine x the fuels/batteries (capacity-type geometry) ----------------
def inout_frame_engine_capacity_t4128u:
    fr=_pick(_fuel_rows)
    g=geometry(_grid(BASES[PHOTO_KEY])); H=PUBH['Starship ship (PUBLIC, the comparison height, not the design)']
    Vm3=g['V']*H**3; tab={}
    for hk,Hh in PUBH.items:
        V=g['V']*Hh**3; tab[hk]={'inside_capacity_m3 (derived, photo outline as cavity, wall not subtracted)':round(V,1),
           'stored energy upper bound, 100% fill, TJ (derived = capacity x the #319 candidate MJ/L)':{k:round(V*1000*v['MJ_per_L']/1e6,2) for k,v in fr.items}}
    e=sorted(round(Vm3*1000*v['MJ_per_L']/1e6,2) for v in fr.values)
    if not e: return W(None,None,None,'needs_sim','needs_sim: the #319 candidate table (new-fuel-/RESULTS-.md) not readable here',better='higher',needs_sim=True)
    return W(e[0],e[len(e)//2],e[-1],'stored-energy upper bound in TJ if the  PHOTO outline were a tank at the Starship comparison height (52 m) filled 100% with each of the #319 fuel/battery candidates by volume (candidates from the new-fuel run ; derived, wall not subtracted; ON PAPER, not locked): worst (a battery pack) / middle / best (densest by litre)',
      'PARTIAL: ties the outside/inside shape to the fuels/batteries: capacity (m3 at 124 / 72 / 52 m, derived) x MJ/L of the #319 candidates (diesel baseline, dense e-cycloalkane, liquid H2, LFP, NMC, solid-state Li-metal, Li-S, Li-air; energy-per-litre numbers come from  sim table, themselves public-chemistry values, not the words). E_out <= E_in: work out = stored x converter efficiency < stored. Liquid H2 stores far less energy per litre than diesel-class fuel; batteries far less than fuels per litre. Frame-vs-engine use not locked. '+NOTLOCK,
      better='higher',table=tab,source_table=T2985,candidates_used=list(fr),uses=USES,closure='item_specific_first_order',needs_sim=True,
      still_needs_sim=['which fuel/battery is the "stronger but lasts less" () is NOT named; not invented; every candidate kept'])
# ---------------- sim 4 (Part 1): derived flow-boost input from the battery candidates + public physics ----------------
def fuelbatt_derived_flowboost_t4128u:
    rows=_fuel_rows; bat={k:v for k,v in rows.items if 'battery' in k.lower or 'pack' in k.lower}
    if not bat: return W(None,None,None,'needs_sim','needs_sim: the #319 battery rows not readable',better='higher',needs_sim=True)
    VE={'3.0 km/s (PUBLIC typical low chemical rocket)':3000.0,'3.5 km/s (PUBLIC typical mid)':3500.0,'3.7 km/s (PUBLIC typical high)':3700.0}
    FB=(0.05,0.10,0.25,1.00)
    tab={}
    for k,v in bat.items:
        Ew=v['work_MJ_per_kg_worst_mid_best'][1]*1e6   # J per kg of battery system, mid, already x converter efficiency ( table); electrical->jet efficiency NOT assumed (upper bound = 1)
        tab[k]={'battery work MJ/kg mid (the #319 candidate table)':v['work_MJ_per_kg_worst_mid_best'][1],
          'max share of jet kinetic energy added, battery mass = f x propellant mass (upper bound, electric->jet efficiency 1)':{
              'f=%g'%f:{ve:r4(f*Ew/(0.5*vv*vv)) for ve,vv in VE.items} for f in FB},
          'min battery kg per kg propellant to add 10% of jet energy (upper-bound efficiency 1)':{ve:r4(0.1*0.5*vv*vv/Ew) for ve,vv in VE.items}}
    mid=VE['3.5 km/s (PUBLIC typical mid)']
    shares=sorted(0.10*v['work_MJ_per_kg_worst_mid_best'][1]*1e6/(0.5*mid*mid) for v in bat.values)
    return W(r4(shares[0]),r4(shares[len(shares)//2]),r4(shares[-1]),'max share of the jet kinetic energy a battery adds when the battery mass is 10% of the propellant mass (v_e 3.5 km/s PUBLIC typical; electric-to-jet efficiency taken as 1 = upper bound): worst (lowest-energy battery) / middle / best (highest-energy battery) across the #319 battery candidates (DERIVED, ON PAPER)',
      'PARTIAL: DERIVED working input for the shaft flow-boost sim (option B, ) from the battery candidates swept for the #269/#340/#319 items (public chemistries; no battery energy/power number of the exists in the words or filed text, searched) + public physics: a battery pack adds energy per kg of battery equal to its work MJ/kg; adding 5%% or 10%% of the jet power for the whole burn needs battery mass of order 0.24 to 1.46 x the propellant mass at those candidate battery energies (v_e 3.0-3.7 km/s PUBLIC typical), so 5%%/10%% are NOT free: the added share is limited by battery mass (about %.1f%% to %.1f%% for 10%% battery mass). The recorded EXAMPLE 0/5/10%% shares in the sent  results are kept as recorded (not replaced); this DERIVED table is the method for the next run. The stronger-but-lasts-less item is not named: not invented; every battery kept. Power (kW/kg) and burn time of the batteries are not in the words or the  table -> needs_sim for the time dimension. E_out <= E_in. '%(100*shares[0],100*shares[-1])+NOTLOCK,
      better='higher',table=tab,v_e_PUBLIC=VE,his_range_note='#366  the words: "" (the uncertain recollection);  model hybrid craft 1,197 km mid, 1,306 km with Li-S buffer (recorded in new-fuel-, not the words)',closure='item_specific_first_order',needs_sim=True,
      still_needs_sim=['battery power density (kW/kg) and burn time: not in the words, not in  table (searched)','electric-to-jet conversion efficiency: not the; upper bound 1 used'])
MODELS={
 'needs_inout_photo_shape_frame_engine_':inout_photo_t4128u,
 'needs_inout_sketch_three_frame_engine_':inout_sketch3_t4128u,
 'needs_inout_frame_engine_capacity_fuels_':inout_frame_engine_capacity_t4128u,
 'needs_fuelbatt_derived_flowboost_input_':fuelbatt_derived_flowboost_t4128u,
}
# ----------------  WALL THICKNESS SWEEP (the range: ".") ----------------
Q4139='.'
INCH=0.0254; G0=9.80665
# Materials ALREADY in the run (STEP4-SIM-LIBRARY simlib.py MATS_74, public handbook orders): (design strength MPa, E GPa, rho kg/m3)
WALL_MATS={'CFRP quasi-iso (the: filed PPA-3 claim 7 "the superstructure is carbon-fibre composite"; property values PUBLIC handbook)':(600.0,70.0,1550.0),
           'Al 7075-T6 (PUBLIC reference option already in the run, NOT the)':(503.0,71.7,2810.0)}
KNOCKDOWN=0.3          # PUBLIC lower-bound knockdown for thin-cylinder axial buckling (NASA SP-8007 style); not the
CONTENT_RHO=1000.0     # water-equivalent contents density (neutral PUBLIC reference; not a fuel choice)
FLY_FRAC=0.10          # PUBLIC practice: rocket stage structure is roughly <= 10% of loaded mass; used ONLY to mark the flying-vehicle cap
def _wall_geo(w,H,t):
    """outer profile (full width/H on t-grid) at height H (m); wall t (m) offset inward; ends closed by t. Returns m^3, m^2, m."""
    n=len(w); dt=H/(n-1); Vo=0.0; Vi=0.0; S=0.0
    for i in range(n-1):
        r0,r1=w[i]*H/2,w[i+1]*H/2; y=(i+0.5)*dt
        Vo+=math.pi*dt*(r0*r0+r0*r1+r1*r1)/3
        S+=math.pi*(r0+r1)*math.sqrt(dt*dt+(r1-r0)**2)
        if t<=y<=H-t:
            a,b=max(r0-t,0.0),max(r1-t,0.0); Vi+=math.pi*dt*(a*a+a*b+b*b)/3
    S+=math.pi*(w[0]*H/2)**2+math.pi*(w[-1]*H/2)**2
    Rref=math.sqrt(Vo/(math.pi*H)); Rmax=max(w)*H/2
    return Vo,Vi,S,Rref,Rmax
def _min_standing(w,H,mat):
    """DERIVED: thinnest wall (m) whose PUBLIC knocked-down axial buckling stress >= the standing full weight stress (water-equivalent contents)."""
    sig,E,rho=mat; lo,hi=1e-4,_wall_geo(w,H,0.0)[3]/10
    for _ in range(50):
        t=(lo+hi)/2; Vo,Vi,S,Rr,Rm=_wall_geo(w,H,t); sw=((Vo-Vi)*rho+CONTENT_RHO*Vi)*G0/(2*math.pi*Rr*t); sc=KNOCKDOWN*0.605*E*1e9*t/Rr
        if sc>=sw: hi=t
        else: lo=t
    return hi
def _caps(w,H,mat):
    Vo,_,S,Rref,Rmax=_wall_geo(w,H,0.0); sig,E,rho=mat
    thin=Rref/10.0   # PUBLIC thin-shell validity limit t <= R/10 (beyond it the wall is a thick solid, not a shell)
    lo,hi=0.0,thin    # flying-vehicle cap: shell mass / (shell + contents) = 10% (public practice), bisection
    for _ in range(60):
        m=(lo+hi)/2; Vo2,Vi2,_,_,_=_wall_geo(w,H,m); ms=(Vo2-Vi2)*rho; f=ms/(ms+CONTENT_RHO*Vi2) if (ms+CONTENT_RHO*Vi2)>0 else 1
        if f<FLY_FRAC: lo=m
        else: hi=m
    return thin,lo
# -: the height options (the words: "" / "" / "Based on that height").
# 179 m is NOT the public Starship height (public spec page: full stack 124 m / 407 ft; ship 52 m / 171 ft; Super Heavy 72 m / 236 ft), so no 179 m public case is made.
# "the same" is kept split three ways as the public ship / booster / full stack (= the PUBH cases). None picked, none locked.
# The REST is proportionate from the outline ratios at each height (the width, waist, features) ; - then gave the max-diameter options incl. exact 9; the PUBLIC Starship 9 m stays comparison only, the outline is NOT replaced as the diameter.
Q4140=['','','Based on that height']
HISH_T4140U_RECORDED={'earlier option 180 m ()':180.0,'earlier option 178 m ()':178.0,'earlier option 176 m ()':176.0}  # RECORDED, not the current sizing set (replaced by )
Q4143='.'
#  REPLACES 176/178/180 as the sizing set: 124, 121, 127 and one metre up or down from each -> 120..128 m. All kept, none locked.
HISH={'option %d m ()'%h:float(h) for h in (128,127,126,125,124,123,122,121,120)}
HISH_FT={k:round(v/0.3048) for k,v in HISH.items}
SAME_AS_PUBLIC_T4140U_RECORDED={'"the same" = public ship 52 m':'Starship ship (PUBLIC, the comparison height, not the design)','"the same" = public booster 72 m':'Super Heavy (PUBLIC, the comparison height, not the design)','"the same" = public full stack 124 m':'full stack (PUBLIC, the comparison height, not the design)'}
ALLH=dict(HISH); ALLH.update(PUBH); ALLH_FT=dict(HISH_FT); ALLH_FT.update(PUBH_FT)
LARGE_KEYS=['option 128 m ()','full stack (PUBLIC, the comparison height, not the design)']
def outside_dims(w,H):
    Vo,_,S,Rref,Rmax=_wall_geo(w,H,0.0)
    return {'height_m':H,'max_diameter_m (the outline at this height and diameter option, derived)':round(2*Rmax,2),'mean_section_diameter_m (derived)':round(2*Rref,2),
            'outer_volume_m3 (= zero-wall upper bound, derived)':round(Vo,1),'outer_surface_m2 (derived)':round(S,1),'height_to_max_diameter':r4(H/(2*Rmax))}
Q4144=''
#  +  +  "This is the diameter": the MAX-DIAMETER options in metres 6, 7, 8, 9, 10, 11, 12, 15, 18, 21 (exact 9 kept, none locked).
# Plus the diameter from the outline ratio at each height (kept, not deleted). Public Starship 9 m stays comparison only; the shape stays the.
HISW=[6.0,7.0,8.0,9.0,10.0,11.0,12.0,15.0,18.0,21.0]
def _variants(w,H,his_height):
    v={'proportional diameter (the outline ratio at this height, derived %.1f m)'%(max(w)*H):list(w)}
    if his_height:
        for W_ in HISW:
            f=W_/(max(w)*H); v['the diameter %g m (//)'%W_]=[x*f for x in w]   # same outline, radially scaled to that max width
    return v
def _rows(w,H,steps):
    rows={}
    for n_in in steps:
        t=n_in*INCH; Vo,Vi,S,Rref,Rmax=_wall_geo(w,H,t); row={'wall_in':n_in,'wall_m':round(t,4),
           'inside_capacity_m3 (wall subtracted, derived)':round(Vi,1),'inside_capacity_share_of_outer':r4(Vi/Vo) if Vo else None,'wall_volume_m3':round(Vo-Vi,1),
           'thin_shell_valid (t <= R/10, PUBLIC rule)':t<=Rref/10.0,'materials':{}}
        for mk,(sig,E,rho) in WALL_MATS.items:
            ms=(Vo-Vi)*rho; mc=CONTENT_RHO*Vi
            sig_w=(ms+mc)*G0/(2*math.pi*Rref*t)/1e6
            sig_cr=KNOCKDOWN*0.605*E*1e3*t/Rref
            row['materials'][mk]={'shell_mass_t (derived)':round(ms/1000,1),'structure_share_of_loaded_mass':r4(ms/(ms+mc)) if (ms+mc) else None,
               'within_flying_10pct_practice':(ms/(ms+mc))<=FLY_FRAC if (ms+mc) else False,
               'hoop_pressure_capacity_bar_at_design_strength_widest_section (p = sigma t / R, no safety factor)':round(sig*1e6*t/Rmax/1e5,2),
               'buckling_margin_standing_full (sigma_cr/sigma_weight; >1 = holds on paper)':r4(sig_cr/sig_w) if sig_w>0 else None}
        rows['%d in'%n_in]=row
    return rows
def _steps(w,H):
    caps={mk:_caps(w,H,mv) for mk,mv in WALL_MATS.items}
    top=max(1,int(max(c[0] for c in caps.values)/INCH))
    base=[1,2,3,4,6,8,12,16,24,32,48,64,96,128,192]
    return sorted(set([n for n in base if n<=top]+[top]+[int(c[1]/INCH) for c in caps.values if 1<=int(c[1]/INCH)<=top]))
def wall_sweep(key):
    w=_grid(BASES[key]); out={}
    Hl=max(ALLH[k] for k in LARGE_KEYS)   # LARGE = the 128 m option (124 m public caps reported too)
    # steps per diameter variant, derived at the LARGE size, then used at every height for that variant
    stepsV={vk:_steps(vw,Hl) for vk,vw in _variants(w,Hl,True).items}
    pk=[k for k in stepsV if k.startswith('proportional')][0]
    for hk,H in ALLH.items:
        the=hk in HISH; hv={}
        for vk,vw in _variants(w,H,the).items:
            vkey=vk if not vk.startswith('proportional') else 'proportional diameter (the outline ratio)'
            st=stepsV[pk] if vk.startswith('proportional') else stepsV[vk]
            caps={mk:_caps(vw,H,mv) for mk,mv in WALL_MATS.items}
            hv[vkey]={'outside_proportionate (the ratios, derived)':outside_dims(vw,H),'steps_in':st,
               'caps_derived':{mk:{'thin_shell_limit_in (R/10, PUBLIC rule)':round(c[0]/INCH,1),'flying_vehicle_cap_in (structure 10% of loaded mass, PUBLIC practice; derived)':round(c[1]/INCH,1),'min_wall_standing_full_in (buckling margin = 1, water-equivalent full, derived)':round(_min_standing(vw,H,WALL_MATS[mk])/INCH,1)} for mk,c in caps.items},
               'steps':_rows(vw,H,st)}
        out[hk]={'height_m':H,'height_ft':ALLH_FT[hk],'kind':('the height option (the words )' if the else 'PUBLIC comparison only (not the); proportional diameter only'),'diameters':hv}
    return out,stepsV
UPPER_RULE=('Upper end (DERIVED, not the written number): "highest logical for the large size" = the PUBLIC thin-shell limit t <= R/10 at the LARGE case (the 128 m option; the 124 m public full stack is reported too), R = mean section radius of the outline at that size and that diameter option; beyond it the wall stops being a shell. '
 'Lower DERIVED markers also reported: the flying-vehicle cap (structure = 10% of loaded mass, PUBLIC practice) and the MIN standing wall (PUBLIC knocked-down buckling vs standing full weight, water-equivalent contents). '
 'Steps: 1 in (the start), then 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64 ... plus each derived flying cap and the upper end itself, per diameter option; every step kept; none locked.')
def _summ(key):
    out,stepsV=wall_sweep(key); L=out['option 128 m ()']['diameters']; cf=[x for x in WALL_MATS if x.startswith('CFRP')][0]
    sh=[]; info={}
    for vk,v in L.items:
        sh+=[r['inside_capacity_share_of_outer'] for r in v['steps'].values]
        c=v['caps_derived'][cf]; info[vk.split(' (')[0]]=(v['steps_in'][-1],c['flying_vehicle_cap_in (structure 10% of loaded mass, PUBLIC practice; derived)'],c['min_wall_standing_full_in (buckling margin = 1, water-equivalent full, derived)'])
    sh.sort; return out,stepsV,sh,info
HW={'':Q4139,'-':Q4140,'':Q4143,'':Q4144,'_reading_confirmed':'6, 7, 8, 9, 10, 11, 12, 15, 18, 21 m (the thumbs-up on the reading)','':'This is the diameter','':'','earlier_heights_recorded_not_sized':HISH_T4140U_RECORDED}
SCOPE=('the wall range () on the outline, outside AND inside, frame AND possible engine, at the 120..128 m (; earlier 176/178/180 m kept recorded, not sized) x the max-diameter options 6/7/8/9/10/11/12/15/18/21 m (// "This is the diameter"; exact 9 kept) AND the proportional diameter from the outline ratio (kept recorded); public 124 / 72 / 52 m (proportional diameter only) and the public 9 m stay comparison only; the shape stays the (a smaller diameter is the same outline radially scaled to that max diameter, not a new invention). '
 'CFRP = the filed PPA-3 claim 7; Al 7075-T6 = PUBLIC reference, not the. ')
def wall_photo_t4139u:
    out,stepsV,sh,info=_summ(PHOTO_KEY)
    return W(sh[0],sh[len(sh)//2],sh[-1],'inside capacity left after subtracting the wall, share of outer volume, the photo outline at the 128 m option, all diameter options x all wall steps (DERIVED on paper; worst = thickest wall on the smallest diameter)',
      'PARTIAL: '+SCOPE+'At 128 m, CFRP (upper end in, flying cap in, min standing in): '+'; '.join('%s %s'%(k,v) for k,v in info.items)+'. '+UPPER_RULE+' '+NOTLOCK,
      better='higher',his_words=dict(HW,t4058u_photo=HIS_WORDS['_photo'],item_121=HIS_WORDS['']),steps_in=stepsV,upper_rule=UPPER_RULE,table=out,
      zero_thickness_upper_bound_kept='outer_volume_m3 in each diameter entry, and needs_inout_photo_shape_frame_engine_',uses=USES,closure='item_specific_first_order',needs_sim=True)
def wall_sketch3_t4139u:
    allo={}; shs=[]; info={}
    for k in SKETCH_KEYS:
        out,stepsV,sh,inf=_summ(k); allo[k]={'steps_in':stepsV,'table':out}; shs+=sh
        info[k.split(' (')[0]]={a:b for a,b in inf.items if a.startswith('proportional') or a in ('the diameter 9 m',)}
    shs.sort
    return W(shs[0],shs[len(shs)//2],shs[-1],'inside capacity left after subtracting the wall, share of outer volume, the three sketch drawings at the 128 m option, all diameter options x all wall steps (DERIVED on paper)',
      'PARTIAL: '+SCOPE+'At 128 m, CFRP (upper end in, flying cap in, min standing in), proportional and 9 m shown, all diameters in the table: '+json.dumps(info)+'. '+UPPER_RULE+' '+NOTLOCK,
      better='higher',his_words=dict(HW,t4058u_sketch=HIS_WORDS['_sketch'],item_121=HIS_WORDS['']),upper_rule=UPPER_RULE,table=allo,uses=USES,closure='item_specific_first_order',needs_sim=True)
MODELS.update({'needs_inout_wall_sweep_photo_':wall_photo_t4139u,'needs_inout_wall_sweep_sketch3_':wall_sketch3_t4139u})

if __name__=='__main__':
    for k,f in MODELS.items:
        v=f; print(k,'|',v.get('worst'),'|',v.get('mid'),'|',v.get('best'),'|',str(v.get('unit'))[:90])

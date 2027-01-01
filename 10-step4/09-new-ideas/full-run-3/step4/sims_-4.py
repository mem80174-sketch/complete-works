""" REAL-PHYSICS replacements for the EXAMPLE inputs flagged after the  run (shape only; no product named).
the word for the whole unit (bell included) is ENGINE ( ""; ).
 "nozzle clusters" = the ENGINE clusters (12 holes AND 6 large / 2 mid / 6 small both kept; one type, one size per ).
 scope: the owner patents the FRAME and the ENGINE clusters (and the same for the ships); anything else = PUBLIC filler, labeled public, for buyers to fit.
Every number here is DERIVED (the outline x the heights 120..128 m x the diameters 6..21 m x the 1-inch-up wall sweep x the #319 fuel table)
or PUBLIC (labeled). No T/W, flow-boost share, load or size is picked. E_out <= E_in everywhere. Nothing locked; every case kept."""
import math, statistics as st
import sims_t4128u as S
W=S.W; r4=S.r4; G0=S.G0; INCH=S.INCH
ENGINE_WORD='ENGINE (whole unit, bell included; /). Earlier wording "This is the Engine or Nozzle or bell or whatever." () kept as earlier wording only, not as name options.'
SCOPE_T4149U='the (patent scope, ): FRAME + ENGINE clusters (and the same for the ships). PUBLIC filler (labeled, not the): oxidizer choice, O/F ratio, tank internals, avionics, payload, mission target; buyers fit these. The engine (thrust, mass, Isp / exhaust velocity, internals) is the and stays needs_sim, never a public stand-in.'
LOX=1141.0   # PUBLIC liquid-oxygen density kg/m3
# PUBLIC bipropellant classes the #319 fuels map onto (O/F mass ratio range, exhaust velocity range km/s, sea level to vacuum); PUBLIC handbook orders, not the
CLASSES={'kerosene-class + LOX (PUBLIC class)':((2.3,2.7),(2.9,3.5),('diesel','kerosene','cycloalkane','hvo')),
         'methane-class + LOX (PUBLIC class)':((3.3,3.8),(3.1,3.7),('methane','lng')),
         'hydrogen + LOX (PUBLIC class)':((5.0,6.0),(4.2,4.5),('h2',))}
def _fuels:
    out={}; un=[]
    for k,v in S._fuel_rows.items:
        if 'battery' in k.lower or 'pack' in k.lower: continue
        rho=1000.0*v['MJ_per_L']/v['MJ_per_kg']   # DERIVED density from the #319 table (MJ/L / MJ/kg)
        cl=[c for c,(of,ve,kw) in CLASSES.items if any(x in k.lower for x in kw)]
        if cl: out[k]={'fuel_density_kg_m3 (derived from the #319 table)':round(rho,1),'class':cl[0]}
        else: un.append(k)
    return out,un
def _bulk(rho_f,of): return (1+of)/(1/rho_f+of/LOX)
def liftoff_massratio_derived_t4152u:
    """REPLACES the EXAMPLE T/W 1.2/1.5/2 and mass ratio 3 (sims_ gravity-loss sim; old result kept recorded).
    Mass ratio MR = (shell + full propellant) / shell from the outline, the heights/diameters, the wall steps; propellant bulk density from the fuel density (the #319 table) + PUBLIC LOX and O/F.
    Dry mass = shell only (no engines, payload, internals) -> MR and dv are UPPER bounds (labeled). Gravity loss: share = (1 - 1/MR) / ((T/W) ln MR) for constant thrust;
    T/W is NOT picked: reported is the hover-limit bound (T/W -> 1) and the liftoff thrust needed for T/W = 1 (physics threshold), per engine for the 12 holes."""
    F,un=_fuels; out={}; mrs=[]; per_engine=[]
    for bk in S.BASES:
        w=S._grid(S.BASES[bk]); ob={}
        for hk,H in S.HISH.items:
            for vk,vw in S._variants(w,H,True).items:
                stp=S._steps(vw,max(S.HISH.values)); rows={}
                for n_in in stp:
                    t=n_in*INCH; Vo,Vi,Sa,Rr,Rm=S._wall_geo(vw,H,t)
                    for mk,(sig,E,rho_w) in S.WALL_MATS.items:
                        ms=(Vo-Vi)*rho_w
                        for fk,fv in F.items:
                            (of0,of1),(ve0,ve1),_=CLASSES[fv['class']]
                            for of in (of0,of1):
                                rb=_bulk(fv['fuel_density_kg_m3 (derived from the #319 table)'],of); mp=rb*Vi; m0=ms+mp
                                sw=m0*G0/(2*math.pi*Rr*t); sc=S.KNOCKDOWN*0.605*E*1e9*t/Rr
                                MR=m0/ms if ms>0 else None
                                ok=(sc>=sw) and t<=Rr/10
                                if MR and ok: mrs.append(MR); per_engine.append(m0*G0/12/1e6)
                                rows.setdefault('%d in'%n_in,{}).setdefault(mk.split(' (')[0],{})['%s | O/F %.1f'%(fk.split(' \u2014')[0],of)]={
                                  'bulk_propellant_kg_m3 (derived)':round(rb,1),'mass_ratio_upper (derived)':r4(MR),
                                  'ideal_dv_upper_km_s (ve PUBLIC range)':[round(ve0*math.log(MR),2),round(ve1*math.log(MR),2)] if MR else None,
                                  'gravity_loss_share_hover_bound (T/W->1, derived)':r4((1-1/MR)/math.log(MR)) if MR and MR>1 else None,
                                  'liftoff_thrust_for_TW_1_MN (derived)':round(m0*G0/1e6,1),'per_engine_12_holes_MN (derived; one type one size)':round(m0*G0/12/1e6,2),
                                  'stands_full_and_thin_shell (buckling margin>=1 with this propellant, derived)':ok}
                ob['%s | %s'%(hk,vk.split(' (')[0])]=rows
        out[bk]=ob
    mrs.sort; pe=sorted(per_engine)
    import json as _j, hashlib as _h, os as _o
    CF='/workspace/legal/09-new-ideas/full-run-/CASES--LIFTOFF-MASSRATIO.json'
    blob=_j.dumps(out,separators=(',',':')).encode; open(CF,'wb').write(blob)
    out={'every_case_kept_in':CF,'sha256':_h.sha256(blob).hexdigest,'case_count_standing':len(mrs),
         'by_outline_height_diameter (min/max MR over standing walls, fuels, O/F; derived)':{bk:{hd:[r4(min(x)),r4(max(x))] if (x:=[f['mass_ratio_upper (derived)'] for st_ in rows.values for m_ in st_.values for f in m_.values if f['stands_full_and_thin_shell (buckling margin>=1 with this propellant, derived)']]) else None for hd,rows in ob_.items} for bk,ob_ in out.items}}
    return W(r4(mrs[0]),r4(st.median(mrs)),r4(mrs[-1]),'shell-only mass ratio upper bound (derived) over every standing case: the outlines x 120..128 m x the diameters x wall steps x the fuels (PUBLIC LOX, O/F)',
      'SUPERSEDED  (shell-only dry mass is NOT the vehicle; kept recorded; vehicle result = needs_vehicle_requirements_). DERIVED (replaces the EXAMPLE T/W 1.2/1.5/2 and MR 3, which stay recorded): shell-only mass ratio upper bound %.1f / %.1f / %.1f (min / median / max over %d standing cases); liftoff thrust per engine for T/W = 1 with the 12 holes %.0f to %.0f MN (median %.0f). '
      'Gravity loss is the formula share = (1-1/MR)/((T/W) ln MR); no T/W picked; hover-limit bound reported per case. Dry mass = shell only, so engines, payload and internals lower these (upper bounds). '
      'Fuels with no PUBLIC rocket-propellant class in the run stay needs_sim (kept): %s. %s'%(mrs[0],st.median(mrs),mrs[-1],len(mrs),pe[0],pe[-1],st.median(pe),'; '.join(un) or 'none',SCOPE_T4149U),
      better='higher',cases=out,unmapped_fuels_needs_sim=un,engine_word=ENGINE_WORD,scope=SCOPE_T4149U,
      formula='MR=(m_shell+rho_bulk*V_inside)/m_shell; rho_bulk=(1+OF)/(1/rho_fuel+OF/rho_LOX); dv=ve ln MR; gravity share=(1-1/MR)/((T/W) ln MR)',no_overunity=True,derived=True)
def shaft_flowboost_derived_t4152u:
    """REPLACES the EXAMPLE flow-boost shares 0/5/10% (sims_ shaft sim; old kept recorded). Battery energy added to the jet, upper bound (electric->jet efficiency 1):
    share = f * w_batt / (0.5 ve^2), f = battery mass / propellant mass; exhaust velocity ratio = sqrt(1+share). Reported as a SLOPE per 0.1 of f (no f picked) for every battery in the #319 table."""
    tab={}; sl=[]
    for k,v in S._fuel_rows.items:
        if not ('battery' in k.lower or 'pack' in k.lower): continue
        wb=v['work_MJ_per_kg_worst_mid_best'][1]*1e6; tab[k]={}
        for ve in (2.9e3,3.5e3,4.5e3):
            s=0.1*wb/(0.5*ve*ve); sl.append(s); tab[k]['ve %.1f km/s (PUBLIC)'%(ve/1e3)]={'jet_energy_share_per_0.1_f (derived upper bound)':r4(s),'exhaust_velocity_ratio_per_0.1_f':r4(math.sqrt(1+s))}
    sl.sort
    return W(r4(sl[0]),r4(st.median(sl)),r4(sl[-1]),'added jet-energy share per 0.1 battery-to-propellant mass (derived upper bound, efficiency 1)',
      'DERIVED (replaces EXAMPLE 0/5/10%%, kept recorded): every 10%% of propellant mass carried as battery adds at most %.2f%% to %.2f%% of jet energy (velocity +%.2f%% to +%.2f%%) across the #319 batteries and PUBLIC ve 2.9-4.5 km/s. Real losses (motor, pump) only lower it. E_out <= E_in.'%(100*sl[0],100*sl[-1],100*(math.sqrt(1+sl[0])-1),100*(math.sqrt(1+sl[-1])-1)),
      better='higher',table=tab,no_overunity=True,derived=True,engine_word=ENGINE_WORD)
def inv021_shell_buckling_t4152u:
    """INV021 egg / shell / golden-ratio shapes: real first-order load model (replaces the generic load/stress kernel with assumed loads for this item; old FAIL kept recorded).
    Classical elastic buckling under uniform external pressure, SAME material and SAME wall, so E and load cancel in the ratio (no load invented):
    sphere p = 2E/sqrt(3(1-nu^2)) (t/R)^2 ; long cylinder p = E/(4(1-nu^2)) (t/R)^3 ; golden-ratio egg approximated as a prolate spheroid a/b = 1.618 using the local larger radius a^2/b at the equator (first-order rule).
    Equal-volume comparison; t = the wall steps; R from the diameters. PUBLIC nu = 0.3; PUBLIC knockdowns differ by shape (kept as a note)."""
    nu=0.3; phi=(1+5**0.5)/2; tab={}; rs=[]
    for D in S.HISW:
        R=D/2
        for n_in in (1,2,4,8,16):
            t=n_in*INCH
            ps=2/math.sqrt(3*(1-nu*nu))*(t/R)**2; pc=1/(4*(1-nu*nu))*(t/R)**3
            b=R/phi**(1/3); a=phi*b; Re=math.sqrt((a*a/b)*b)   # equal volume to sphere R
            pe=2/math.sqrt(3*(1-nu*nu))*(t/Re)**2
            tab['D %g m | wall %d in'%(D,n_in)]={'sphere_over_long_cylinder':round(ps/pc,1),'golden_egg_over_long_cylinder':round(pe/pc,1),'golden_egg_over_sphere':r4(pe/ps)}
            rs.append(ps/pc)
    rs.sort
    return W(round(rs[0],1),round(st.median(rs),1),round(rs[-1],1),'buckling-pressure ratio sphere / long cylinder, same material and wall (derived, classical elastic)',
      'PASS on paper (first-order, real formula): a closed sphere/egg shell carries far more external pressure than a long cylinder of the same wall (%.0fx to %.0fx over the diameters 6-21 m and 1-16 in walls); the golden-ratio egg (a/b 1.618) sits at about %.2f of the sphere. PUBLIC knockdowns (spheres often 0.2-0.3, cylinders higher) narrow the gap; not the numbers. No load invented: the ratio is load-free.'%(rs[0],rs[-1],tab['D 9 m | wall 1 in']['golden_egg_over_sphere']),
      better='higher',table=tab,derived=True,no_overunity=True)
def inv037_scale_selfweight_t4152u:
    """INV037 / row #37 scale every invention down to components and up to full equipment: real square-cube load law (replaces the generic kernel for this item; old FAIL kept recorded).
    Self-weight stress of a column of fixed proportions sigma = rho g H (load-free: only height and PUBLIC material density). Margin = PUBLIC design strength / sigma."""
    tab={}; m=[]
    for mk,(sig,E,rho) in S.WALL_MATS.items:
        for H in [0.128,1.28,12.8]+sorted(S.HISH.values):
            s=rho*G0*H/1e6; tab['%s | H %g m'%(mk.split(' (')[0],H)]={'self_weight_stress_MPa (derived)':round(s,4),'margin_strength_over_selfweight':round(sig/s,1)}
            if H>=120: m.append(sig/s)
    m.sort
    return W(round(m[0],1),round(st.median(m),1),round(m[-1],1),'strength / self-weight stress at the 120-128 m (derived, solid column of fixed proportions)',
      'PASS on paper: self-weight stress grows linearly with size (square-cube law): at 1/1000 scale it is 1000x smaller; at the 120-128 m the solid-column margin is still %.0f-%.0fx for the PUBLIC materials in the run. Thin walls with contents are carried by the wall sweep () and the mass-ratio sim. No load invented.'%(m[0],m[-1]),
      better='higher',table=tab,derived=True,no_overunity=True)
def hdf1_grating_t4152u:
    """HDF1 the diffraction / grating concepts (CD/DVD-style structured surfaces): the load/stress kernel did not apply; real model = grating equation d sin(theta) = m lambda.
    Pitches = PUBLIC CD 1.6 um and DVD 0.74 um (the words name CD/DVD-style); visible 450/550/650 nm PUBLIC."""
    tab={}; disp=[]
    for nm,d in (('CD-style 1.6 um (PUBLIC)',1.6e-6),('DVD-style 0.74 um (PUBLIC)',0.74e-6)):
        for lam in (450e-9,550e-9,650e-9):
            row={}
            for mo in (1,2,3):
                x=mo*lam/d; row['order %d deg'%mo]=round(math.degrees(math.asin(x)),2) if x<1 else 'evanescent (no propagating order)'
            tab['%s | %d nm'%(nm,lam*1e9)]=row
        th1=math.asin(450e-9/d); th2=math.asin(650e-9/d); disp.append(math.degrees(th2-th1))
    disp.sort
    return W(round(disp[0],2),round(st.median(disp),2),round(disp[-1],2),'first-order angular spread 450-650 nm, degrees (derived, grating equation)',
      'PASS on paper: CD/DVD-style pitches split visible light by %.1f to %.1f degrees in first order (finer pitch = wider spread, fewer orders). Real model replaces the misapplied load/stress kernel for this item; the old FAIL stays recorded. Efficiency per order needs the groove profile (needs_sim, not invented).'%(disp[0],disp[-1]),
      better='higher',table=tab,derived=True,no_overunity=True)
MODELS={'needs_liftoff_massratio_derived_':liftoff_massratio_derived_t4152u,'needs_shaft_flowboost_derived_':shaft_flowboost_derived_t4152u,
        'needs_inv021_shell_buckling_':inv021_shell_buckling_t4152u,'needs_inv037_scale_selfweight_':inv037_scale_selfweight_t4152u,'needs_hdf1_grating_':hdf1_grating_t4152u}
if __name__=='__main__':
    import json,time
    R={}
    for k,f in MODELS.items:
        t0=time.time; v=f; R[k]=v; print(k,'|',v['worst'],v['mid'],v['best'],'|',round(time.time-t0,1),'s\n  ',v['verdict'][:600])
    json.dump({'when':time.strftime('%Y-%m-%d %H:%M %Z'),'results':R},open('/workspace/legal/09-new-ideas/full-run-/RESULTS--REALPHYS-ISOLATED.json','w'),indent=1,default=str)

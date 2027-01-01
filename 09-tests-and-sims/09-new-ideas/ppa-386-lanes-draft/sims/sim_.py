""" first-order tests for #386 items (i)-(m) and (a)-(m) across media. ASSUMED inputs are labelled. No measured data. needs_sim where data is missing."""
import math,json
R={}
def comp_cross(n,tau): return n*(1-math.exp(-(1.0/n)/tau)) if n>0 else 0.0
TAUS=(('worst',0.5),('mid',0.2),('best',0.05))   # ASSUMED fill time constant / turn
# (i) half-length arms: bed disc, radius 1. rate(r) = number of arms with length >= r (arm length = fraction of radius). Area-weighted mean completed rebuilds/turn.
def area_stats(arms,tau):
    # arms: list of lengths (fraction of radius). integrate over r in (0,1], area weight 2r dr
    N=2000; tot=0; cov=0
    for i in range(N):
        r=(i+0.5)/N; w=2*r/N; n=sum(1 for L in arms if L>=r)
        tot+=w*comp_cross(n,tau) if n else 0; cov+= w if n else 0
    return round(tot,3),round(cov,3)
cfgs={'full plus (4 full arms, 2 bars)':[1,1,1,1],'plus with 4 half arms (L=0.5)':[.5]*4,'2 full + 2 half arms (mixed)':[1,1,.5,.5],'4 full + 2 half (mixed)':[1,1,1,1,.5,.5],'single bar (2 full arms)':[1,1]}
i={}
for nm,tau in TAUS:
    i[nm]={'tau_over_T(ASSUMED)':tau,**{k:dict(zip(('area_mean_completed_rebuilds_per_turn','area_fraction_reached'),area_stats(v,tau))) | {'total_arm_length':sum(v)} for k,v in cfgs.items()}}
R['i_half_arms']=i
# (j) jointed segment: cross-track span = L*sin(theta) (theta = angle of the segment to the travel direction); contact length along travel = L*cos(theta)
j={f'theta={t}':{'cross_track_span_ratio':round(math.sin(math.radians(t)),3),'along_travel_ratio':round(math.cos(math.radians(t)),3)} for t in (15,30,45,60,90)}
j['note']='geometry only: folding a segment from 90 to 30 degrees narrows its span to 0.5 of full while one fixed bar length is kept; joint wear and load needs_sim'
R['j_jointed_segments']=j
# (k) tilt sweep beta from bed surface (blade rake). granular: drag factor tan(beta+phi)/tan(phi); liquid: normal-impact ~ sin^2(beta); light: incidence changes bounce angle
k={'granular_drag_factor_vs_phi(ASSUMED 20/30/40 deg)':{}}
for nm,phi in (('worst',40),('mid',30),('best',20)):
    k['granular_drag_factor_vs_phi(ASSUMED 20/30/40 deg)'][nm]={f'beta={b}':round(math.tan(math.radians(min(b+phi,89)))/math.tan(math.radians(phi)),2) for b in (0,15,30,45,60)}
k['liquid_gas_relative_normal_force_sin2']={f'beta={b}':round(math.sin(math.radians(b))**2,3) for b in (15,30,45,60,90)}
k['light_bounce_spacing_w_over_tan(theta+beta)_theta=5deg_relative']={f'beta={b}':round(math.tan(math.radians(5))/math.tan(math.radians(5+b)),3) for b in (0,2,5,10)}
k['note']='sweep of tilts is a design parameter, the best tilt per medium is for the run; gels and superfluids needs_sim'
R['k_tilt_sweep']=k
# (l) staggering: two bars (4 crossings/turn). offset delta between the bars as a fraction of a half-turn. completed = sum(1-exp(-gap/tau)) over crossings
def stag(delta,tau):
    cr=sorted({0.0,0.5,(delta*0.5)%1.0,(0.5+delta*0.5)%1.0}); 
    # coincident crossings merge
    pts=[]
    for c in [0.0,0.5,delta*0.5,0.5+delta*0.5]:
        c=round(c%1,6)
        if c not in pts: pts.append(c)
    pts.sort(); gaps=[(pts[(m+1)%len(pts)]-pts[m])%1.0 or 1.0 for m in range(len(pts))]
    return round(sum(1-math.exp(-g/tau) for g in gaps),3),len(pts)
l={}
for nm,tau in TAUS:
    l[nm]={'tau_over_T(ASSUMED)':tau,**{f'offset={d}':dict(zip(('completed_rebuilds_per_turn','distinct_crossing_times'),stag(d,tau))) for d in (0,0.2,0.5,1.0)}}
l['note']='offset 0 = two bars coincide (same as one bar, double drag at one instant); offset 0.5 (=90 deg, the plus) is evenly staggered; offset 1.0 is the same as 0; peak simultaneous load is 1 shaper instead of 2 when staggered'
R['l_staggering']=l
# (m) prism per-use choice. demand ratio r = needed peak / heat limit. normal: 1 pass; reverse: split n-way and recombine, 2 passes.
m={}
for nm,loss in (('worst',0.10),('mid',0.05),('best',0.02)):
    row={'loss_per_pass(ASSUMED)':loss}
    for r in (0.5,1.5,4.0):
        n=4
        normal=(1-loss)*(1.0 if r<=1 else 1.0/r)      # derated to stay under heat limit
        rev=(1-loss)**2*(1.0 if r/n<=1 else n/r)
        row[f'demand_over_limit={r}']={'normal_delivered':round(normal,3),'reverse_n4_delivered':round(rev,3),'better':'normal' if normal>=rev else 'reverse'}
    row['needs_full_combined_intensity_at_one_point']='normal (reverse splits it)'
    m[nm]=row
R['m_prism_best_per_use']=m
# media matrix: public-physics first-order numbers per medium class
M={}
ratio=lambda n_,gr: round(gr**(2+1/n_),1)
M['liquid_coolant_Newtonian']={'wide_vs_thin_flow_ratio_at_same_pressure_gap_ratio_1.25/2/3':[ratio(1,1.25),ratio(1,2),ratio(1,3)],'source':'public laminar slot flow, Q~h^3'}
M['gel_paste_shear_thinning_power_law']={'n=0.5 flow_ratio_gap_1.25/2/3':[ratio(.5,1.25),ratio(.5,2),ratio(.5,3)],'n=0.8':[ratio(.8,1.25),ratio(.8,2),ratio(.8,3)],'source':'public power-law slot flow, Q~h^(2+1/n); index n ASSUMED'}
M['gas_air']={'wide_vs_thin_flow_ratio':'same cube law if continuum and incompressible; slip and compressibility at small gaps: needs_sim'}
M['superfluid_supersolid_supergas']='needs_sim (flow not set by ordinary viscosity)'
M['plasma_ion_wind']='needs_sim (field and charge dependent)'
M['powder_granular_solid_incl_shell_ceramic_metal']={'sandpile_fill_per_cell_deep_groove_vs_flat':'1.69-1.86 (1-D toppling model, public repose 30-35 deg, dry fine granular only); other powders: repose and cohesion data missing, needs_sim'}
M['magnetic_or_charged_media']={'needed_BdBdz_T2_per_m':{'plain_neutral_grain':2042,'iron_bearing_powder':0.032},'electrostatic_force_over_weight_upper_bound_E=0.3/1/3_MV_per_m':[1.8,20.4,183.7]}
M['light_laser_prism_colours']={'bounce_transmission_L=1cm_theta=5deg_w=100um_R=0.95/0.98/0.995':{'thin':[0.64,0.84,0.96],'wide_2x':[0.80,0.92,0.98]},'note':'smooth or set lanes only'}
cut=lambda c,w: round(c/(2*w)/1e3,2)
M['waves_sound_radio_pressure']={'lane_cutoff_frequency_c/(2w)':{'sound_in_air_c=343_w=1cm_kHz':cut(343,0.01),'sound_in_air_w=3cm_kHz':cut(343,0.03),'radio_c=3e8_w=1cm_GHz':round(3e8/(2*0.01)/1e9,1),'radio_w=3cm_GHz':round(3e8/(2*0.03)/1e9,1)},'source':'public rectangular duct / waveguide cutoff; width switch moves the cutoff'}
M['set_solid_lanes_ceramic_mat']='shaper acts at manufacture (material mode: set after shaping) - fits; in-service reshaping not applicable unless the solid is a phase-change or softened material (needs_sim)'
R['media_first_order']=M
# applicability matrix (a)-(m) x media: Y fits, P partial, N no, S needs_sim
items=['a more shapers','b zoned','c adj. pins','d no-moving-part fields','e diodes','f all-light bounces','g prisms around','h/m prism per use','i half arms','j jointed segments','k tilts','l staggering']
media=['liquid','gas','gel','super-states','plasma','powder/granular','magnetic/charged','light','waves','set solid']
mat={
 'liquid':     'Y Y Y P(needs conductive/magnetic liquid) Y N(lanes not light) N Y Y Y Y Y'.split(),
 'gas':        'Y Y P(needs_sim pins in a gas stream) P(ion wind) Y N N Y Y Y Y Y'.split(),
 'gel':        'Y Y Y P Y N N Y Y Y Y Y'.split(),
 'super-states':'S S S S S N N S S S S S'.split(),
 'plasma':     'S S N Y(field is native) S N N S S N S S'.split(),
 'powder/granular':'Y Y Y Y(if responsive) Y N N Y Y Y Y Y'.split(),
 'magnetic/charged':'Y Y Y Y Y N N Y Y Y Y Y'.split(),
 'light':      'Y Y P(mirrors/guides set) N(no field force) Y Y Y Y Y Y Y Y'.split(),
 'waves':      'Y Y P P Y P(guide width = cutoff) Y Y Y Y Y Y'.split(),
 'set solid':  'Y Y Y N P N N Y Y Y Y Y'.split(),
}
R['applicability(Y fits,P partial,N no,S needs_sim)']={'items':items,'media':media,'matrix':mat}
json.dump(R,open('SIM-RESULTS-.json','w'),indent=1,ensure_ascii=False)
print(json.dumps({k:R[k] for k in ('i_half_arms','l_staggering','m_prism_best_per_use')},indent=0)[:3500]); print(json.dumps(M['gel_paste_shear_thinning_power_law']),json.dumps(M['waves_sound_radio_pressure']),json.dumps(R['j_jointed_segments']['theta=30']))

#  planform of arms/segments: straight, zigzag, wavy, curved. Geometry only.
P={}
# arc length ratio of a sine wave of amplitude a and wavelength lam over its straight length (numeric)
def arc(a_over_lam):
    N=4000; s=0.0; prev=(0,0)
    for i in range(1,N+1):
        x=i/N; y=a_over_lam*math.sin(2*math.pi*x)
        s+=math.hypot(x-prev[0],y-prev[1]); prev=(x,y)
    return round(s,3)
P['wavy_arm_length_ratio_a_over_lambda=0.05/0.1/0.25']=[arc(.05),arc(.1),arc(.25)]
P['zigzag_arm_length_ratio_(45deg_legs)']=round(1/math.cos(math.radians(45)),3)
# crossing-time spread across radius for a curved (lagging) arm: lag angle/360 of a turn between hub end and tip
P['curved_arm_crossing_time_spread_turns_for_lag_30/90/180deg']=[round(l/360,3) for l in (30,90,180)]
P['straight_radial_arm']='all radii cross at the same instant (peak simultaneous contact = full arm length)'
P['note']='A curved, wavy or zigzag arm spreads the instants at which different radii are shaped, lowering the peak simultaneous load and shifting the timing between radii; the number of crossings per turn is unchanged to first order, so mean rebuilds per turn do not change. Longer arms add drag and wear. Effect on each medium: needs_sim.'
R['planform_']=P
json.dump(R,open('SIM-RESULTS-.json','w'),indent=1,ensure_ascii=False)
print(P)

#  dimples and diodes along the shaper line
import math, json
# reuse R if present
try:
    R
except NameError:
    R=json.load(open('SIM-RESULTS-.json'))
D={}
# light: isotropic stray fraction into a dimple acceptance cone (half-angle alpha)
D['light_stray_fraction_into_cone']={f'alpha={a}deg':round((1-math.cos(math.radians(a)))/2,3) for a in (15,30,45,60)}
# packing fraction ASSUMED 0.3/0.5/0.7 times the cone fraction (dimples don't cover the whole line)
D['light_line_capture_times_packing(ASSUMED)']={}
for name,p in (('worst',0.3),('mid',0.5),('best',0.7)):
    D['light_line_capture_times_packing(ASSUMED)'][name]={f'alpha={a}':round(p*(1-math.cos(math.radians(a)))/2,3) for a in (30,45,60)}
# heat: hemispherical dimples, area ratio = 1+p
D['heat_area_ratio_hemisphere_dimples']={f'packing={p}':round(1+p,2) for p in (0.2,0.5,0.9)}
D['heat_note']='area rises; real heat-transfer gain is less than the area ratio (fin efficiency). needs_sim'
# diodes along a line vs two tip diodes: N equally spaced catchers, uniform waste along L, no shadowing
D['diode_catch_vs_two_tips_no_shadow']={f'N={n}':round(n/2,2) for n in (2,4,8,16)}
D['diode_note']='upper bound; shadowing, acceptance overlap and absorption length: needs_sim'
# acoustic/RF: dimple size a vs wavelength; Rayleigh scatter ~ (a/lambda)^4 when a<<lambda
D['wave_scatter']={'a_over_lambda=0.05/0.1/0.25/1.0':[round((a)**4,5) if a<0.5 else 'comparable, needs_sim' for a in (0.05,0.1,0.25,1.0)],'note':'small dimples do almost nothing to long-wave sound or RF; size must be set to the band. needs_sim per band'}
# drag penalty in a liquid: skin + form, first-order extra area * packing
D['liquid_extra_wetted_area_ratio']={f'packing={p}':round(1+p,2) for p in (0.2,0.5,0.9)}
D['liquid_powder_note']='extra area raises drag; dimples may clog in a powder or paste. May be worse in those media; keep as a mode. needs_sim'
R['dimples_diodes_']=D
json.dump(R,open('SIM-RESULTS-.json','w'),indent=1,ensure_ascii=False)
print(json.dumps(D,indent=0)[:2500])

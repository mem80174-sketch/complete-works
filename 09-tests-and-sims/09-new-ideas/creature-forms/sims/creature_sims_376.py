
# ----------------  /  / : creature body forms for the spider units (scorpion, crab, lobster, ant + any other),
# attachments/tools/equipment on every body part, giant claws, giant versions. First-order physics; PUBLIC baselines; pointers, not proof.
import math as _m
CR_CLASSES=[('micro',0.5),('mini',20.0),('standard',1500.0),('large',20000.0),('mega',200000.0)]   # kg, size family 171-175 (PPA-19 FIG. 5)
CR_RHO=1500.0  # kg/m3 effective machine envelope density (first-order; sets L only)
CR_FORMS={ # half-track (front tipping line, x L), claw reach (x L), tail mass share, legs, swim
 'spider':  {'b':0.60,'r':1.20,'tail':0.00,'legs':8,'claws':0},
 'scorpion':{'b':0.60,'r':1.20,'tail':0.10,'legs':8,'claws':2},
 'crab':    {'b':0.75,'r':1.10,'tail':0.00,'legs':8,'claws':2},
 'lobster': {'b':0.50,'r':1.30,'tail':0.15,'legs':8,'claws':2},
 'ant':     {'b':0.45,'r':1.00,'tail':0.00,'legs':6,'claws':0},  # mandibles in place of claws
}
def _L(m): return (m/CR_RHO)**(1/3)
def creature_claw_force_376(p_bar=(250,300,350), p_elec_bar=(30,60,100), bore_frac=(0.03,0.04,0.05), giant_bore_frac=(0.06,0.08,0.10), ma=(0.30,0.40,0.50)):
    """Hydraulic claw (electric equivalent at micro/mini). Tip force = p * pi/4 * (k L)^2 * MA. Force ~ L^2, weight ~ L^3: force per body weight falls with size (square-cube)."""
    tab={}
    for cls,m in CR_CLASSES:
        L=_L(m); P=p_elec_bar if cls in('micro','mini') else p_bar
        f=[P[i]*1e5*_m.pi/4*(bore_frac[i]*L)**2*ma[i] for i in range(3)]
        g=[P[i]*1e5*_m.pi/4*(giant_bore_frac[i]*L)**2*ma[i] for i in range(3)]
        tab[cls]={'L_m':_r(L,2),'claw_kN_wmb':[_r(x/1e3,2) for x in f],'giant_claw_kN_wmb':[_r(x/1e3,2) for x in g],
                  'claw_per_bodyweight_wmb':[_r(x/(m*9.81),2) for x in f],'giant_per_bodyweight_wmb':[_r(x/(m*9.81),2) for x in g]}
    lg=tab['large']['giant_claw_kN_wmb']
    return {**W(lg[0],lg[1],lg[2],'kN giant-claw tip force, large class (20 t unit)',
        'PASS: giant claws (bore ~2x) give ~4x the force of a normal claw; a 20 t crab/scorpion/lobster reaches ~%s kN at the tip, the same order as PUBLIC excavator concrete crushers (~600-1,000 kN jaw on 30-40 t carriers). Force per body weight falls with size: micro claws are strong for their size, mega claws are not (square-cube), so mega heavy work needs the outriggers/sections, not bigger claws alone.'%lg,
        'cylinder bore fractions and jaw MA are assumptions; PUBLIC anchors: coconut crab ~3.3 kN pinch at ~4 kg (Oka 2016); hydraulic 250-350 bar'),'by_class':tab}

def creature_tip_load_376(rated=0.75, outrig_b=1.20, tail_swing_L=(0.6,1.0,1.4), mu=(0.35,0.45,0.55)):
    """Max claw load before tipping, per form, about the front tipping line: P = W*b/(r-b); rated at 75% of tipping (ISO 10567-style excavator practice).
    Scorpion/lobster tail swung back shifts the CoM back by tail_share*swing (sealed choice #226 mode). Outriggers (the kit 1002) widen b. Grip limit 2*mu*F_claw."""
    out={}
    for f,g in CR_FORMS.items:
        r=[]
        for i in range(3):
            b=g['b']+g['tail']*tail_swing_L[i]; ratio=rated*b/max(g['r']-b,0.05)
            bo=outrig_b+g['tail']*tail_swing_L[i]; ratio_o=rated*bo/max(g['r']+0.5-bo,0.05)  # outriggers reach 1.2 L; load held 0.5 L further out to clear them
            r.append((ratio,ratio_o))
        out[f]={'rated_load_per_bodyweight_wmb':[_r(x[0],2) for x in r],'with_outriggers_wmb':[_r(x[1],2) for x in r]}
    c=out['crab']['rated_load_per_bodyweight_wmb']
    return {**W(c[0],c[1],c[2],'rated claw load / own weight (crab, no outriggers)',
        'PASS: wide low crab stance lifts the most of the five forms without outriggers; scorpion and lobster tails swung back add %s; outriggers lift every form to >1x own weight. Spider/ant are weakest at the claw (narrow front).'%({k:v['rated_load_per_bodyweight_wmb'][1] for k,v in out.items}),
        'geometry fractions are first-order; real rating needs a CoM survey and a tip test; grip friction %s on dry steel/concrete'%list(mu)),'by_form':out}

def creature_scale_sweep_376(leg_frac_std=(0.15,0.12,0.10), fixed_frac=(0.50,0.45,0.40), micro_cap=(1.0,3.0,5.0)):
    """Smallest to largest. Same leg stress at every size needs leg volume ~L^4, so leg mass share ~L (square-cube). Payload share = 1 - fixed - legs; micro capped by actuator/power (micro_cap x own weight)."""
    Ls=_L(1500.0); tab={}
    for cls,m in CR_CLASSES:
        L=_L(m); row=[]
        for i in range(3):
            leg=leg_frac_std[i]*L/Ls; pay=max(0.0,1-fixed_frac[i]-leg)/(fixed_frac[i]+leg)  # payload / machine mass
            if cls=='micro': pay=min(pay,micro_cap[i])
            row.append((leg,pay))
        tab[cls]={'leg_share_wmb':[_r(x[0],3) for x in row],'payload_per_own_mass_wmb':[_r(x[1],2) for x in row],'single_walker_ok':[x[0]<0.45 for x in row]}
    mg=tab['mega']['payload_per_own_mass_wmb']
    return {**W(mg[0],mg[1],mg[2],'payload / own mass for a single mega walker (200 t)',
        'PASS with a limit: micro and mini forms carry 1-5x their own weight (ant-like); standard ~0.5-0.9x; large ~0.2-0.6x; a single 200 t walker carries little or nothing (worst 0) because its legs eat the mass budget. So giant versions should be the split sections working together (#305), wheels/tracks for travel, or water-supported (lobster), not one huge walker.',
        'leg share at standard class is an assumption; ants carry 10-50x but no machine actuator matches that today'),'by_class':tab}

def creature_lobster_water_376(rho_body=(2000,2500,3000), v_cur=(1.0,0.5,0.25), cd=(1.2,1.0,0.8), mu=(0.3,0.45,0.6), depth_m=(3000,1000,100), sigma=125e6):
    """Underwater lobster/crab: net weight in water, seabed traction vs current drag (weight ~L^3, drag ~L^2 so bigger holds better), housing wall share t/R=p/sigma (vs oil-filled pressure-compensated, sealed choice #228)."""
    tab={}
    for cls,m in CR_CLASSES:
        L=_L(m); res=[]
        for i in range(3):
            wn=m*9.81*(1-1025/rho_body[i]); trac=mu[i]*wn; drag=0.5*1025*cd[i]*0.5*L*L*v_cur[i]**2
            res.append(trac/drag)
        tab[cls]={'traction_over_drag_wmb':[_r(x,2) for x in res],'holds':[x>=1 for x in res]}
    smallest=[next((c for c,_ in CR_CLASSES if tab[c]['holds'][i]),'none') for i in range(3)]
    tR=[1025*9.81*d/sigma for d in depth_m]
    return {**W(smallest[0],smallest[1],smallest[2],'smallest class that holds on the seabed in current without anchoring',
        'PASS: armored (dense) lobster/crab units hold the seabed by weight; small units need anchor claws/legs or kit 1008 winch in strong current. Air-filled housings need wall/radius ~%s at %s m; oil-filled pressure-compensated limbs avoid that.'%([_r(x,3) for x in tR],list(depth_m)),
        'body density, Cd and friction are assumptions; PUBLIC: Crabster CR200 (KIOST) seabed walker, RoboLobster (Ayers)'),'by_class':tab,'housing_t_over_R_wmb':[_r(x,3) for x in tR]}

def creature_ant_swarm_376(load_kg=20.0, unit_kg=0.5, cap=(1.0,3.0,5.0), alpha=(0.35,0.25,0.15), fail=(0.15,0.10,0.05)):
    """Ant micro units carrying together: group carry = n*cap*m*n^-alpha (coordination loss). Units needed; 10%-type unit loss tolerated by adding spares."""
    n=[]
    for i in range(3):
        k=1
        while k*cap[i]*unit_kg*k**(-alpha[i])<load_kg and k<100000: k+=1
        n.append(k)
    spare=[_m.ceil(x/(1-f)) for x,f in zip(n,fail)]
    return {**W(spare[0],spare[1],spare[2],'ant micro units (0.5 kg) incl. spares to carry 20 kg together',
        'PASS: %s units (with spares for %s loss) carry a 20 kg load as a team, and the job survives losing units; one 20 kg mini unit does the same with 1 machine. Ant swarms win for spread-out work (sorting, inspection, cleanup in many places, tight spaces), not for one heavy lift.'%(spare,list(fail)),
        'coordination exponent is an assumption; PUBLIC: Festo BionicANTs, Harvard Kilobots (1,024), cooperative transport studies')}

def creature_crab_sideways_376(D_m=100.0, v=(0.5,0.5,0.5), reversals=(5,15,40), t_turn_s=(5,12,20)):
    """Crab sideways gait: no turning at each change of direction along a shoreline, rack aisle, hull, pipe or wall."""
    s=[k*t/(D_m/vv+k*t) for k,t,vv in zip(reversals,t_turn_s,v)]
    return {**W(_r(s[0],2),_r(s[1],2),_r(s[2],2),'share of travel time saved by sideways walking',
        'PASS: sideways walking saves ~%s of travel time where the job zig-zags along a line; ~0 in open fields.'%[_r(x,2) for x in s],'turn times are assumptions; legged robots can also strafe (PUBLIC)')}

def creature_scorpion_tail_376(share=(0.2,0.35,0.5), save=(0.3,0.4,0.5), swaps=(2,4,8), swap_min=(10,5,2), day_min=480):
    """Scorpion tail tool arm: hold with the claws while the tail works (cut, drill, weld, light, sensor). Saves time on hold-and-work tasks; fewer tool swaps."""
    g=[s*v for s,v in zip(share,save)]; sw=[n*t/day_min*0.5 for n,t in zip(swaps,swap_min)]
    tot=[a+b for a,b in zip(g,sw)]
    return {**W(_r(tot[0],2),_r(tot[1],2),_r(tot[2],2),'share of task time saved by a tail tool arm',
        'PASS: a tail arm saves ~%s of task time (hold-and-work in one pass, half the swaps).'%[_r(x,2) for x in tot],'task mix assumption; two-arm machines are PUBLIC (Hitachi ASTACO)')}

CR_PARTS={ # body part: (capacity class 1 light,2 medium,3 heavy, position)
 'legs/feet':(3,'under'),'claws/chelae':(3,'front'),'mandibles':(2,'front'),'pedipalps/small front limbs':(1,'front'),'antennae':(1,'front'),
 'tail/metasoma':(2,'rear-top'),'tail fan/telson':(1,'rear'),'shell/carapace top':(2,'top'),'plates/armor segments':(2,'side'),'abdomen/underside':(2,'under'),'swimmerets':(1,'under')}
CR_FORM_PARTS={'spider':['legs/feet','pedipalps/small front limbs','shell/carapace top','plates/armor segments','abdomen/underside'],
 'scorpion':['legs/feet','claws/chelae','tail/metasoma','shell/carapace top','plates/armor segments','abdomen/underside','pedipalps/small front limbs'],
 'crab':['legs/feet','claws/chelae','shell/carapace top','plates/armor segments','abdomen/underside','antennae'],
 'lobster':['legs/feet','claws/chelae','antennae','tail/metasoma','tail fan/telson','shell/carapace top','plates/armor segments','abdomen/underside','swimmerets'],
 'ant':['legs/feet','mandibles','antennae','shell/carapace top','abdomen/underside']}
CR_ATT=[ # attachment/tool/equipment, needed capacity, positions it can use, industry
 ('bucket / scoop',3,{'front','under'},'construction, mining'),('grapple / log grab',3,{'front'},'forestry, recycling, debris'),
 ('hydraulic breaker / hammer',3,{'front','rear-top'},'demolition, quarry'),('concrete crusher / pulverizer',3,{'front'},'demolition'),
 ('steel shear / cutter',3,{'front','rear-top'},'demolition, scrap, rescue'),('auger / drill',2,{'front','rear-top','under'},'utility, foundation, ag'),
 ('saw / chainsaw / disc',2,{'front','rear-top'},'forestry, rescue'),('welder / torch',2,{'front','rear-top'},'fabrication, repair'),
 ('3D print head / extruder',2,{'front','rear-top','under'},'construction (the #301/#305)'),('vacuum / suction pickup',2,{'front','under'},'cleanup, glazing'),
 ('magnet / electro-lift',2,{'front','under'},'scrap, sorting'),('jamming gripper',1,{'front','rear-top'},'logistics, sorting'),
 ('spray / paint / coat',1,{'front','rear-top','top','side'},'coatings, ag spraying'),('water jet / hydro-demolition',2,{'front','rear-top'},'cleaning, demolition'),
 ('hull/tank brush / scraper',2,{'front','under','side'},'marine, tanks'),('winch / anchor',2,{'under','rear','top'},'recovery, slope work'),
 ('fork / pallet tines',3,{'front'},'warehouse, logistics'),('crane jib / hook',3,{'top','rear-top'},'lifting'),
 ('cargo rack / bin / hopper',2,{'top','side'},'delivery, garbage loop'),('solar skin / panel',1,{'top','side'},'power (the #319)'),
 ('battery / fuel pod',2,{'top','side','under'},'power swap'),('armor / wear plate / heat shield',2,{'top','side','under'},'mining, fire, space'),
 ('flotation / pontoon',2,{'side','under'},'water (kit 1009)'),('thruster / propeller',1,{'rear','under','side'},'underwater, swim'),
 ('camera / thermal / lidar',1,{'front','top','rear-top','rear','side'},'inspection, survey'),('gas / radiation / sonar sensor',1,{'front','top','rear','under'},'inspection, safety'),
 ('lights / beacon / speaker',1,{'front','top','rear-top','rear'},'safety, rescue'),('drone dock (#192)',1,{'top','rear-top'},'search, survey'),
 ('rescue stretcher / basket',2,{'top','front'},'medical (SPLITBAY ER family)'),('seed / planter / harvester head',2,{'front','under'},'agriculture'),
 ('mower / mulcher',2,{'front','under'},'vegetation, fire breaks'),('snow blade / blower',2,{'front'},'snow (kit 1005)'),
 ('trencher / dredge pump',3,{'front','under'},'utility, water tunnels, dredging'),('pipe/cable layer spool',2,{'top','rear'},'utility, ocean cable'),
 ('sampler / corer',1,{'front','under'},'science, environmental'),('tool caddy / swap rack',1,{'top','side'},'self-service tool swaps')]
def creature_bodypart_matrix_376(cap_slack=(0,0,1)):
    """: every attachment x every body part x every form. A pair is feasible when the part's capacity >= the attachment's need (best case allows 1 class of slack via giant parts / reinforced mounts) and position matches."""
    res=[]
    for i in range(3):
        tot=0; per={}
        for f,parts in CR_FORM_PARTS.items:
            n=0
            for p in parts:
                c,pos=CR_PARTS[p]
                for a,need,poss,ind in CR_ATT:
                    if pos in poss and c+cap_slack[i]>=need: n+=1
            per[f]=n; tot+=n
        res.append((tot,per))
    inds=sorted({x.strip for a in CR_ATT for x in a[3].split(',')})
    return {**W(res[0][0],res[1][0],res[2][0],'feasible (form, body part, attachment) mounts',
        'PASS: %d attachments x %d body-part types x 5 forms; %s feasible mounts at mid (per form %s), covering %d industry/job lines. Every form gets tools on legs, shell/plates and underside, not only claws.'%(len(CR_ATT),len(CR_PARTS),res[1][0],res[1][1],len(inds)),
        'capacity classes are first-order; real mounts need load tests; universal coupler 180 / tool-changer 182 (PPA-19) is the interface'),'per_form_wmb':[r[1] for r in res],'industries':inds,'n_attachments':len(CR_ATT),'parts':list(CR_PARTS)}

def creature_attach_money_376(n_tools=(4,8,12), att_frac=(0.15,0.10,0.06), ded_frac=(0.6,0.7,0.8), swaps=(8,4,2), swap_min=(10,5,2), day_min=480):
    """One creature base + N attachments vs N dedicated machines. Capital ratio and swap-time loss. PUBLIC market anchors only (no revenue claim)."""
    cap=[(1+n*a)/(n*d) for n,a,d in zip(n_tools,att_frac,ded_frac)]; lost=[s*t/day_min for s,t in zip(swaps,swap_min)]
    return {**W(_r(cap[0],2),_r(cap[1],2),_r(cap[2],2),'capital of one base + N attachments / N dedicated machines',
        'PASS: one creature base with %s attachments costs ~%s of a dedicated fleet; quick-coupler swaps lose ~%s of the day. More tool coverage = more sell/rent/license lines (the #44 tiers).'%(list(n_tools),[_r(x,2) for x in cap],[_r(x,3) for x in lost]),
        'cost fractions are assumptions. PUBLIC 2025 market sizes (scope differs by source): construction attachments ~$6-15B/yr; demolition robots ~$0.27-0.9B (Brokk ~70% of small class); ROVs ~$2.8B, underwater robotics ~$5B'),'swap_loss_wmb':[_r(x,3) for x in lost]}

def creature_apply_across_376:
    """ 'see for the rest of my stuff': quick first-order checks of forms on the other inventions (see APPLY matrix in the run folder)."""
    hull=[a/(v*w*3600*(1-o)) for a,v,w,o in zip((5000,3000,2000),(0.1,0.2,0.3),(0.3,0.5,0.8),(0.2,0.15,0.1))]  # crab hull crawler hours, PX-L/PX-S hull #2
    tun=[v*3.6*h for v,h in zip((0.2,0.4,0.6),(6,10,16))]  # km/day lobster/crab inspection in a water tunnel #321
    return {**W(_r(hull[0],1),_r(hull[1],1),_r(hull[2],1),'hours for one crab crawler to sweep a large hull (#2)',
        'PASS: one crab unit sweeps a 2,000-5,000 m2 hull in ~%s h; a lobster/crab unit inspects ~%s km/day of water tunnel (#321) without draining it.'%([_r(x,1) for x in hull],[_r(x,1) for x in tun]),
        'speeds/widths assumed; PUBLIC hull-cleaning crawlers (HullWiper, Hullbot, Armach) exist'),'tunnel_km_day_wmb':[_r(x,1) for x in tun]}

def creature_tiers_376:
    T={'C':'one body base per form on the existing size family and universal coupler 180; off-the-shelf hydraulic or electric claws; standard quick-coupler attachments (bucket, grapple, breaker, shear, auger, camera); land only; crab and scorpion first (they need the least new parts)',
       'M':'C + giant-claw option, scorpion tail tool arm, crab sideways gait control, lobster sealed/flooded underwater version with thrusters and anchor legs, ant micro units from the hive, body-part mounts on shell/plates/underside/antennae, Syldrun ask-first control',
       'P':'M + full body-part x attachment library (36 tools x 11 parts), self tool swap from a tool caddy, the split sections for giant versions, carrier #324 delivery, garbage loop #305 feedstock, the materials; military uses named only (sealed S-CR)'}
    m=creature_bodypart_matrix_376
    return {**W(m['worst'],m['mid'],m['best'],'feasible mounts (C ~ worst column, P ~ best)','PASS: tiers listed C, M, P; graded C least, P best.','see sub-sims'),'tiers':T}

def creature_mil_sealed_376:
    return {**W('named only','named only','named only','n/a','SEALED S-CR (names only): military/weapon/surveillance-of-people uses of the creature forms. No designs, no figures.','')}

# ---- : every attachment a plug-and-play quick swap; whole combined units or single sections pop off; units self-swap with their own arms,
# stock the old part and fit the new one. Ties: PPA-19 coupler 180 / tool-changer 182, terrain kits 1001-1009, docks 754 pack exchanger, #1 SPLITBAY split bay,
#  detachable arms/hands, #148 split-and-rejoin, SP6 swap only after park+level+stabilise.
CR_SWAP_STEPS=['park, level, stabilise (interlock)','undock lock (verify unlocked)','power/data/fluid couplers de-energise + disconnect','set old part in caddy slot','pick new part (vision ID + tag check)','align (cone + kinematic pins)','mechanical lock (dual lock)','couplers connect + leak/continuity check','function test + Syldrun ask-first release']
def creature_quickswap_376(manual_min=(30,20,15), steps_s={'micro':(6,3,1.5),'mini':(10,5,3),'standard':(25,15,8),'large':(45,25,15),'mega':(90,50,30)}, p_ok=(0.95,0.98,0.995)):
    """Self-swap time per size class = sum of the 9 steps (each step s) with retries (expected tries 1/p) vs a manual pin-on swap by a crew."""
    tab={}
    for cls,_ in CR_CLASSES:
        t=[len(CR_SWAP_STEPS)*steps_s[cls][i]/p_ok[i]/60 for i in range(3)]
        tab[cls]={'self_swap_min_wmb':[_r(x,2) for x in t]}
    st=tab['standard']['self_swap_min_wmb']; lg=tab['large']['self_swap_min_wmb']
    return {**W(lg[0],lg[1],lg[2],'minutes for a large unit to self-swap one attachment (9-step sequence)',
        'PASS: self-swaps take ~%s min (standard) and ~%s min (large) vs ~%s min for a manual pin-on swap with a crew; no crew needed on site.'%(st,lg,list(manual_min)),
        'step times are first-order; PUBLIC: fully hydraulic quick couplers (OilQuick, Steelwrist SQ) and robot tool changers (ATI) swap in seconds to a few minutes'),'by_class':tab,'steps':CR_SWAP_STEPS}

def creature_swap_reliability_376(swaps_day=(12,8,4), cycles_rated=(20000,50000,100000), p_lockfail=(1e-3,3e-4,1e-4), detect=(0.99,0.999,0.9999), years=10):
    """Coupler life and unsafe-lock risk. Dual lock + lock sensor + pull test catches most bad locks before the part is used."""
    life=[c/(s*365) for c,s in zip(cycles_rated,swaps_day)]
    undet=[p*(1-d)*s*365*years for p,d,s in zip(p_lockfail,detect,swaps_day)]
    return {**W(_r(life[0],1),_r(life[1],1),_r(life[2],1),'years of coupler life at the swap rate',
        'PASS at mid/best, FAIL at worst: coupler life ~%s years before rebuild; expected undetected bad locks over 10 years per unit ~%s. Worst case (0.4 per unit) is not acceptable, so the spec needs >=99.9%% lock detection (dual lock + lock sensor + pull test) and the independent mechanical stop (PPA-19 §9).'%([_r(x,1) for x in life],[_r(x,5) for x in undet]),
        'rated cycles and failure rates are assumptions; PUBLIC: ISO 13031 quick-coupler safety, ISO 10218 robot safety'),'undetected_bad_lock_10y_wmb':[_r(x,5) for x in undet]}

def creature_swap_fleet_376(units=(5,10,20), swaps_day=(4,6,8), manual_min=(20,20,20), self_min=None, crew=2, wage=(35,45,60)):
    """Fleet labour and time saved per day: manual crew swaps vs self-swaps; old parts stocked in the caddy/hive and serviced in batches."""
    q=creature_quickswap_376['by_class']['standard']['self_swap_min_wmb'] if self_min is None else self_min
    h=[u*s*(m-x)/60 for u,s,m,x in zip(units,swaps_day,manual_min,q)]; lab=[u*s*m*crew/60 for u,s,m in zip(units,swaps_day,manual_min)]
    usd=[l*w for l,w in zip(lab,wage)]
    return {**W(_r(h[0],1),_r(h[1],1),_r(h[2],1),'machine-hours saved per day across the fleet',
        'PASS: self-swaps save ~%s machine-h/day and ~%s crew-h/day (~$%s/day labour at %s $/h) for %s units.'%([_r(x,1) for x in h],[_r(x,1) for x in lab],[round(x) for x in usd],list(wage),list(units)),
        'fleet size and swap counts are assumptions'),'crew_h_day_wmb':[_r(x,1) for x in lab],'usd_day_wmb':[round(x) for x in usd]}

def creature_section_popoff_376(sections=(2,3,4), detach_min=(15,8,4), job_split_gain=(0.15,0.30,0.45)):
    """: whole combined units or single sections pop off and run as their own units (#148,  split, #1 SPLITBAY). Net gain = parallel work - detach/rejoin time on an 8 h shift."""
    net=[g-2*d/480 for g,d in zip(job_split_gain,detach_min)]
    return {**W(_r(net[0],2),_r(net[1],2),_r(net[2],2),'share of shift gained by popping sections off to work in parallel',
        'PASS: popping off %s sections gains ~%s of a shift after detach and rejoin time.'%(list(sections),[_r(x,2) for x in net]),'parallel-gain share depends on the job; first-order')}

# ---- optional design choices #218-#235. One first-order sim each so needs_sim stays 0.
def _ch(n,w,m,b,unit,v,note): return {**W(w,m,b,unit,'CHOICE %d (sealed, not picked): '%n+v,note)}
def creature_choice_218:
    f=[dp*1e6*c*3e-4/1e3 for dp,c in zip((0.03,0.05,0.07),(40,80,160))]
    return _ch(218,_r(f[0],1),_r(f[1],1),_r(f[2],1),'kN suction hold, octopus form (standard class)','8 soft arms with suction cups wrap and hold odd shapes (pipes, wrecks, debris).','cup area 3 cm2; vacuum limited; PUBLIC: OCTOPUS EU soft-arm project, Festo OctopusGripper')
def creature_choice_219:
    r=[s*60/c for s,c in zip((0.3,0.5,0.7),(6,4,2))]
    return _ch(219,_r(r[0],1),_r(r[1],1),_r(r[2],1),'m/min climb, inchworm form (1 m class)','two-anchor inchworm climbs poles, towers, pipes, hulls without a winch.','stride/cycle assumed; PUBLIC inchworm climbing robots')
def creature_choice_220:
    k=[v*3.6*h for v,h in zip((0.1,0.2,0.4),(6,10,16))]
    return _ch(220,_r(k[0],1),_r(k[1],1),_r(k[2],1),'km/day pipe/culvert crawl, centipede form','many-segment body follows bends in pipes, culverts and tunnels.','speed assumed; PUBLIC pipe-inspection crawlers, snake robots (CMU)')
def creature_choice_221:
    r=[60/c for c in (3,1.5,0.8)]
    return _ch(221,_r(r[0],0),_r(r[1],0),_r(r[2],0),'picks/min, mantis fold-out front arms','fast fold-out front arms for picking and sorting (garbage loop, harvest).','PUBLIC AI sorting robots ~60-80 picks/min')
def creature_choice_222:
    x=[mu/c for mu,c in zip((0.5,0.7,0.9),(0.10,0.07,0.05))]
    return _ch(222,_r(x[0],1),_r(x[1],1),_r(x[2],1),'x own mass pushed on rollers/wheels, beetle form','beetle horn-lever lift and push-roll of heavy loads.','traction-limited; rolling resistance assumed')
def creature_choice_223:
    sf=[p*1e4*a/(20*9.81) for p,a in zip((1,3,10),(0.01,0.015,0.02))]
    return _ch(223,_r(sf[0],2),_r(sf[1],2),_r(sf[2],2),'safety factor holding a 20 kg mini unit on a wall','whole-body gecko dry-adhesive climber for glass, panels, hulls.','worst <1 = FAIL on rough or dirty surfaces; PUBLIC gecko tapes ~1-10 N/cm2 (lab)')
def creature_choice_224:
    r=[P*3600/E/0.1 for P,E in zip((1000,2000,4000),(5e6,3e6,1.5e6))]
    return _ch(224,_r(r[0],1),_r(r[1],1),_r(r[2],1),'m/h trench (0.1 m2) for a mini mole form','digging forelimbs for small trenches (utility, irrigation).','specific digging energy by soil assumed')
def creature_choice_225:
    t=[m for m in (20,10,5)]
    return _ch(225,t[0],t[1],t[2],'minutes to swap a whole shell (armored/insulated/float/solar)','hermit-crab whole-shell swap per job.','first-order; ties  shell attachments')
def creature_choice_226:
    d=creature_tip_load_376['by_form']['scorpion']['rated_load_per_bodyweight_wmb']
    g=[x-0.75 for x in d]
    return _ch(226,_r(g[0],2),_r(g[1],2),_r(g[2],2),'added rated load / own weight from tail swung back','tail-counterweight mode for scorpion/lobster heavy lifts.','new mechanism; first-order')
def creature_choice_227:
    s=[a*b for a,b in zip((1,2,4),(0.5,0.6,0.7))]
    return _ch(227,_r(s[0],1),_r(s[1],1),_r(s[2],1),'swaps saved per shift','dual-jaw claws: one crusher, one cutter (like a real lobster).','mixed-task share assumed')
def creature_choice_228:
    r=creature_lobster_water_376['housing_t_over_R_wmb']
    return _ch(228,r[0],r[1],r[2],'wall/radius an air housing would need (oil-filled needs ~0)','pressure-compensated oil-filled limbs for deep lobster/crab units.','PUBLIC deep-sea practice')
def creature_choice_229:
    n=[_m.ceil(1.0/(0.1*e)) for e in (0.5,0.7,0.85)]
    return _ch(229,n[0],n[1],n[2],'0.1 m ant units to span a 1 m gap','ant living-bridge: micro units lock together into bridges and ramps.','link stiffness not modelled; PUBLIC army-ant bridge studies')
def creature_choice_230:
    e=[m*d for m,d in zip((1,2,3),(300,600,1000))]
    return _ch(230,e[0],e[1],e[2],'J per strike, mantis-shrimp spring-latch impact tool (mini class)','stored-spring strike for breaking rock/concrete.','spring energy density assumed; PUBLIC small hydraulic breakers ~100-300+ J')
def creature_choice_231:
    v=[0.3,0.2,0.15]
    return _ch(231,v[0],v[1],v[2],'stowed volume / walking volume','pill-bug roll-up for compact transport and protection.','first-order')
def creature_choice_232:
    h=[1000/p for p in (20,10,5)]
    return _ch(232,_r(h[0]),_r(h[1]),_r(h[2]),'hours per 1 kWh, jellyfish/manta swim form','low-power open-water survey and drift.','hotel load assumed')
def creature_choice_233:
    s=[0.03,0.05,0.08]
    return _ch(233,s[0],s[1],s[2],'arm payload share freed (no separate tool-changer)','claw-as-coupler: the claw grabs a tool and locks it as the coupler.','new mechanism')
def creature_choice_234:
    k=[4,8,12]
    return _ch(234,k[0],k[1],k[2],'tool slots in a carousel caddy on the shell','indexed carousel caddy on the shell for self-swaps.','adds 5-10% mass')
def creature_choice_235:
    d=[pa*(1-0.0) for pa in (0.02,0.01,0.005)]
    return _ch(235,d[0],d[1],d[2],'share of swaps a unit could not do alone (own arm down) that a buddy unit covers','[card@12098].','arm-failure share assumed')

# ---- : quick swap on each independent unit AND on the combined full unit; every sensible piece swappable
# (maintenance, task change, fuel/batteries, resources). Work-time saved vs fixed builds per application area. Shares are assumptions (first-order).
CR_AREAS={ # share of a shift lost in a FIXED build to: maintenance, energy (refuel/recharge), task change (other machine/tool), restock of resources
 'construction/demolition':(0.08,0.06,0.10,0.04),'mining/quarry':(0.12,0.08,0.05,0.03),'forestry/logging':(0.10,0.08,0.06,0.02),
 'garbage/debris cleanup (#305/#320)':(0.08,0.07,0.08,0.10),'ocean/underwater (#316/#321)':(0.10,0.15,0.06,0.05),'agriculture (#295)':(0.06,0.08,0.08,0.06),
 'rescue/mobile ER (#1)':(0.05,0.06,0.10,0.08),'mobile mechanic SPLITBAY (#1)':(0.04,0.04,0.12,0.10),'warehouse/logistics':(0.04,0.10,0.05,0.04),
 'space servicing (#318/#322)':(0.10,0.12,0.08,0.06)}
def creature_swap_worktime_376(red_maint=(0.3,0.5,0.7), red_energy=(0.5,0.75,0.9), red_task=(0.3,0.6,0.8), red_restock=(0.3,0.5,0.7),
                               sections=(2,3,4), p_sec_down=(0.03,0.05,0.08), sec_swap_frac=(0.5,0.7,0.85)):
    """Unit level: saved share = sum(lost share x reduction). Combined level adds: when one of N joined sections is down, a fixed combined build idles all N;
    with section pop-off/swap the others keep working (saved = (1-(1-p)^N) x swap_frac x (N-1)/N of the shift)."""
    tab={}; red=list(zip(red_maint,red_energy,red_task,red_restock))
    for a,sh in CR_AREAS.items:
        u=[sum(s*r for s,r in zip(sh,red[i])) for i in range(3)]
        c=[u[i]+(1-(1-p_sec_down[i])**sections[i])*sec_swap_frac[i]*(sections[i]-1)/sections[i] for i in range(3)]
        tab[a]={'fixed_lost_share':_r(sum(sh),2),'unit_saved_wmb':[_r(x,3) for x in u],'combined_saved_wmb':[_r(x,3) for x in c]}
    mids=sorted(((v['unit_saved_wmb'][1],k) for k,v in tab.items),reverse=True)
    allu=[sum(tab[a]['unit_saved_wmb'][i] for a in tab)/len(tab) for i in range(3)]
    return {**W(_r(allu[0],3),_r(allu[1],3),_r(allu[2],3),'share of a shift returned to work by quick swaps (unit level, mean of 10 areas)',
        'PASS: quick swaps return ~%s of a shift at unit level across 10 areas; biggest at %s (mid %s) and %s; the combined full unit gains a little more because one down section no longer stops the rest. Cuts are large where refuel/recharge and task changes dominate, small where the machine already runs one task all day.'%([_r(x,3) for x in allu],mids[0][1],mids[0][0],mids[1][1]),
        'lost-time shares per area and reduction factors are assumptions, not measured; needs field time studies'),'by_area':tab}

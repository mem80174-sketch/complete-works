
# ---------------- Gap-2 cleanup (): sims for PICK196-PICK200 (the picks, //)
# and open sealed choices CHOICE201-203, 205-209 (Project-tooling's SPLITBAY replies,  share) and CHOICE215-217 (Project-tooling's hunger/debt/presets, //).
# First-order, PUBLIC baselines; pointers, not proof. Choices stay NOT the until picked.
def splitbay_body_196(closed_in=102, deployed_in=224, legal_in=102, steps_min=((3,4,5,3,2,3),(2,3,3,2,1,2),(1,2,2,1,1,1))):
    """#196 rev.2 split body: closed width vs the 102 in federal width limit; deploy sequence en route -> pad -> level -> open -> board -> lift (SPLITBAY record)."""
    t=[sum(s) for s in steps_min]
    return {**W(t[0],t[1],t[2],'minutes from arrival to vehicle lifted (pad, level, open, board, lift)',
        'PASS: closed body %s in is within the %s in width limit; deploys to ~%s in on site; arrival-to-lift ~%s min.'%(closed_in,legal_in,deployed_in,t),
        'step times assumed; 45 ft length needs a state length check (see CHOICE203)'),'width_ok':closed_in<=legal_in}
def splitbay_interlock_196(channels=11, p_fault=(1e-3,3e-4,1e-4), coverage=(0.95,0.99,0.999), demands_yr=(2000,1000,500)):
    """#196 build order: each interlock channel 42-52 separately routed with its own input and a fault-injection test. Residual undetected faults per year."""
    r=[channels*p*(1-c)*d for p,c,d in zip(p_fault,coverage,demands_yr)]
    return {**W(_r(r[0],4),_r(r[1],5),_r(r[2],6),'expected undetected interlock faults per year per body',
        'PASS at mid/best, FAIL at worst: separately routed channels with per-channel fault injection leave ~%s undetected faults/yr; the worst case (>1/yr) needs >=99%% test coverage.'%[_r(x,5) for x in r],'fault rates assumed; real value from FMEA')}
def campus_commission_197(joints=(2000,1000,500), p_leak=(0.01,0.005,0.002), test_catch=(0.9,0.97,0.99)):
    """#197 fill, pressure-test and flush loop 60 BEFORE racks are energised: leaks reaching live racks with vs without the test."""
    no=[j*p for j,p in zip(joints,p_leak)]; yes=[n*(1-c) for n,c in zip(no,test_catch)]
    return {**W(_r(yes[0],2),_r(yes[1],2),_r(yes[2],3),'expected leaks reaching energised racks (with pre-test)',
        'PASS: pressure test first cuts leaks at live racks from ~%s to ~%s.'%([_r(x,1) for x in no],[_r(x,2) for x in yes]),'joint counts and leak rates assumed')}
def orbital_integrate_198(block_t=(200,100,50), launch_t=(20,50,100), p_dock=(0.99,0.995,0.999), p_qd=(0.995,0.998,0.9995), qd_per_seg=4):
    """#198 launch-sized segments docked on orbit: launches needed and chance every dock and loop quick-disconnect succeeds first time."""
    import math
    n=[math.ceil(b/l) for b,l in zip(block_t,launch_t)]; ok=[pd**(k-1)*pq**(qd_per_seg*(k-1)) for k,pd,pq in zip(n,p_dock,p_qd)]
    return {**W(_r(ok[0],3),_r(ok[1],3),_r(ok[2],4),'chance all docks + loop quick-disconnects succeed first time',
        'PASS with retries: %s launches; first-time success ~%s; failed docks/QDs are retried, not lost.'%(n,[_r(x,3) for x in ok]),'block mass and launch capacity are placeholders (Starship-class at best)'),'launches_wmb':n}
def cmp_labels_199:
    """#199 C/M/P labels for filed embodiments of rows #1-#5: checks the order rule (listed C, M, P; graded C least, P best) on a feature-count proxy."""
    L={'#1 PPA-1':{'C':['towed or service body'],'M':['combination body','care bay'],'P':['combination body','care bay','split body (the #196)']},
       '#2/#3 PPA-2/3':{'C':['Embodiment A domestic set'],'M':['Embodiment B allied set','hardening'],'P':['Embodiment C all-voids fill','hardening','fill']},
       '#3 PPA-4':{'C':['W1-Base'],'M':['W1-Base','N+1'],'P':['W1-Base','N+1','export control']},
       '#4 PPA-5':{'C':['R1 radiators'],'M':['R2 hot loop','radiators'],'P':['R3 pumped panels','return packs','radiators']}}
    ok=[all(len(v['C'])<=len(v['M'])<=len(v['P']) for v in L.values)]*3
    n=sum(1 for v in L.values if len(v['C'])<len(v['M'])<len(v['P']))
    return {**W(n,n,n,'rows where C < M < P strictly (feature proxy)','PASS: labels keep the order (listed C, M, P; graded C least, P best) on all %d labelled rows.'%len(L),'proxy only; civilian level; sealed lines unchanged'),'order_ok':ok[0]}
def split_open_options_200:
    """#200 options A-E (all kept, chosen per build): access coverage of vehicle zones (sides, top, underside) vs open/close time and weather exposure."""
    O={'A all':(1.00,12,1.0),'B sides+top':(0.80,9,0.8),'C sides+bottom':(0.85,9,0.6),'D partial per job':(0.70,5,0.4),'E middle split only':(0.55,4,0.3)}
    cov=[O[k][0] for k in O]; best=max(O,key=lambda k:O[k][0]/O[k][1])
    return {**W(min(cov),_r(sum(cov)/len(cov),2),max(cov),'share of vehicle access zones reachable',
        'PASS: A gives full access (slowest, most exposed); D partial-per-job opens in ~5 min with ~0.7 access; best access per minute: %s. Keeping all options lets each build pick.'%best,'zone shares and times assumed'),'options':O}
def lift_options_201(caps_t=(4.0,5.0,6.0), fleet=((1.5,0.55),(2.5,0.30),(3.5,0.10),(4.5,0.05))):
    """CHOICE201 (Project-tooling, not the): A scissor lift / B the hydraulic ramp / C both. Share of US light-vehicle fleet a lift rating covers (mass mix assumed)."""
    cov=[round(sum(s for m,s in fleet if m<=c),2) for c in caps_t]
    return {**W(cov[0],cov[1],cov[2],'share of vehicle mix within the lift rating','CHOICE 201 (sealed, not picked): a 4-6 t lift covers ~%s of the mix; heavy EV trucks (~4-4.5 t, e.g. Hummer EV ~4.1 t) need the top rating.'%cov,'fleet mass mix assumed')}
def split_drive_202(stroke_m=1.38, v_mps=(0.05,0.10,0.15), closed_in=102):
    """CHOICE202 (Project-tooling): hydraulic cylinders + linear [card@12157]. Deployed width and stroke time."""
    w_in=closed_in+2*stroke_m/0.0254; t=[stroke_m/v for v in v_mps]
    return {**W(_r(t[0],0),_r(t[1],0),_r(t[2],0),'seconds to split open','CHOICE 202 (sealed, not picked): deployed width ~%s in (filed PPA-1 says ~224 in, so 1.38 m is a little short); stroke ~%s s.'%(round(w_in),[round(x) for x in t]),'cylinder speed assumed')}
def closed_box_203(L_ft=45, W_in=102, H_ft=11.5, ca_single_ft=40, bus_ft=45, h_lim_ft=13.5):
    """CHOICE203 (Project-tooling): 45 ft x 102 in x 11 ft 6 in. Checks vs PUBLIC limits."""
    return {**W('needs permit','bus-class exemption?','OK if bus-class','legal status of a 45 ft single body',
        'CHOICE 203 (sealed, not picked; FLAG): width %s in OK (102 in limit); height %s ft OK (13.5-14 ft); length %s ft exceeds the CA %s ft single-vehicle limit unless a %s ft bus-type allowance or a permit applies — FLAG for counsel.'%(W_in,H_ft,L_ft,ca_single_ft,bus_ft),'CA CVC 35400; filed PPA-1 already says ~45 ft'),'length_flag':L_ft>ca_single_ft}
def strut_retract_205(body_t=(30,25,20), outrig=(4,4,6), wheels=6):
    """CHOICE205 (Project-tooling): outriggers hold the body while each strut retracts up into the frame. Load per outrigger pad vs per wheel."""
    pad=[b/o for b,o in zip(body_t,outrig)]; wh=[b/wheels for b in body_t]
    return {**W(_r(pad[0],1),_r(pad[1],1),_r(pad[2],1),'t per outrigger pad while struts retract','CHOICE 205 (sealed, not picked): ~%s t per pad (vs ~%s t per wheel); needs pads sized for soft ground (kit 1002 style).'%([_r(x,1) for x in pad],[_r(x,1) for x in wh]),'body mass assumed; filed PPA-1 already has stabilisers 44')}
def robot_dock_206(batt_kWh=2.3, kW=(1,3,7), work_h=(4,6,8), draw_kW=(0.5,0.4,0.3)):
    """CHOICE206 (Project-tooling): humanoid robots charge in side docks. Charge time vs work time (PUBLIC ~2.3 kWh humanoid pack)."""
    ch=[batt_kWh/k for k in kW]; run=[batt_kWh/d for d in draw_kW]
    return {**W(_r(ch[0],1),_r(ch[1],1),_r(ch[2],2),'hours to recharge a humanoid','CHOICE 206 (sealed, not picked): recharge ~%s h for ~%s h of work per charge; a swap pack would cut this (ties  quick swaps).'%([_r(x,1) for x in ch],[_r(x,1) for x in run]),'pack size from public humanoid specs; draw assumed')}
def stock_list_207(tires=(8,12,16), oil_l=(100,200,300), calls=((0.4,0.3,0.3),)*3):
    """CHOICE207 (Project-tooling): tire stack, oil drums, gas cans, DC charge cabinet, compressor, extinguisher, fluids. Calls served before restock (tire calls use 1-2 tires, oil 5 l)."""
    mix=[0.4,0.3,0.3]  # tire, oil, charge/other
    n=[min(t/(mix[0]*1.5), o/(mix[1]*5.0)) for t,o in zip(tires,oil_l)]
    return {**W(_r(n[0],0),_r(n[1],0),_r(n[2],0),'service calls before restock (tire-limited)','CHOICE 207 (sealed, not picked): ~%s calls before restock; tires run out first.'%[round(x) for x in n],'call mix assumed')}
def power_nose_208(batt_kWh=(100,200,300), lifts=(20,15,10), lift_kWh=0.5, comp_kWh=(10,8,6), charge_out_kWh=(150,100,60)):
    """CHOICE208 (Project-tooling): seatless power nose with inverter stack, battery slice, electric hydraulic unit. Day energy budget vs slice."""
    d=[l*lift_kWh+c+o for l,c,o in zip(lifts,comp_kWh,charge_out_kWh)]; m=[b/x for b,x in zip(batt_kWh,d)]
    return {**W(_r(m[0],2),_r(m[1],2),_r(m[2],2),'battery slice / day demand','CHOICE 208 (sealed, not picked): day demand ~%s kWh; slice covers %s of a day (worst <1 = FAIL without the traction pack or a top-up).'%([round(x) for x in d],[_r(x,2) for x in m]),'demand assumed')}
def open_pattern_209(steps_s=((60,60,45,45,60),(40,40,30,30,40),(25,25,20,20,25))):
    """CHOICE209 (Project-tooling): sides slide out, nose forward, tail splits, floor leaves with shells, roof opens overhead. Sequence time (serial)."""
    t=[sum(s)/60 for s in steps_s]
    return {**W(_r(t[0],1),_r(t[1],1),_r(t[2],1),'minutes for the full opening pattern','CHOICE 209 (sealed, not picked): ~%s min serial; overlapping moves would cut it.'%[_r(x,1) for x in t],'step times assumed')}
def hunger_steps_215(grain_Mt=(10,50,100), loss_now=(0.10,0.14,0.18), loss_cut=(0.3,0.5,0.7), kg_person_yr=180):
    """CHOICE215 (Project-tooling's hunger model): e.g. dry grain storage + grain as grain. People fed per year by cutting post-harvest loss (PUBLIC FAO ~13-14% loss)."""
    p=[g*1e9*l*c/kg_person_yr/1e6 for g,l,c in zip(grain_Mt,loss_now,loss_cut)]
    return {**W(_r(p[0],1),_r(p[1],1),_r(p[2],1),'million people fed per year from saved grain','CHOICE 215 (sealed, not picked): cutting post-harvest loss saves grain for ~%s million people/yr in these supply sizes.'%[_r(x,1) for x in p],'loss shares PUBLIC (FAO); distribution, money and conflict limits not modelled')}
def debt_path_216(d0=1.0, r=(0.045,0.035,0.03), g=(0.035,0.04,0.045), pb_now=-0.03, fix=(0.01,0.025,0.04), yrs=10):
    """CHOICE216 (Project-tooling's six-station debt compact): debt/GDP after 10 yr, d' = d(1+r)/(1+g) - primary balance. PUBLIC US ~100% debt/GDP start."""
    out=[]
    for i in range(3):
        d=d0
        for _ in range(yrs): d=d*(1+r[i])/(1+g[i])-(pb_now+fix[i])
        out.append(d)
    return {**W(_r(out[0],2),_r(out[1],2),_r(out[2],2),'debt / GDP after 10 years','CHOICE 216 (sealed, not picked; FAIL at worst, flat at mid, falls at best): with a %s-of-GDP primary fix the ratio goes to ~%s (from 1.00); only the best case falls.'%(list(fix),[_r(x,2) for x in out]),'first-order; not a policy forecast; r and g assumed')}
def job_presets_217(calls_day=(4,6,8), bins=(20,30,40), per_call=(3,2.5,2)):
    """CHOICE217 (Project-tooling): SPLITBAY job presets (brakes, tires, 12 V, coolant, bushings) with bin counts and restock. Days between restocks."""
    d=[b/(c*p) for b,c,p in zip(bins,calls_day,per_call)]
    return {**W(_r(d[0],1),_r(d[1],1),_r(d[2],1),'days between restocks','CHOICE 217 (sealed, not picked): presets with %s bins last ~%s days at %s calls/day.'%(list(bins),[_r(x,1) for x in d],list(calls_day)),'bin and call counts assumed; quick-swap bins per /')}

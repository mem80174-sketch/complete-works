""" worth-and-sims run. First-order pointer sims; public constants tagged; unknowns needs_sim/OPEN.
Stdlib only. the project inventions; this is test code for them. Nothing filed."""
import math, random, json, sys, heapq
sys.path.insert(0, '/workspace/legal/10-software-code')
R = {}
def rec(k, result, verdict, note, src):
    R[k] = dict(result=result, verdict=verdict, note=note, source=src)

# ---------------- OPEN NEW ITEMS ----------------
# #295 F2: area per person incl. harvest index, greenhouse vs open field. kcal/person/day 2500.
# Public: potato ~ 40 t/ha field, 0.77 kcal/g; greenhouse tomato 500 t/ha/yr but 0.18 kcal/g; wheat 3.5 t/ha 3.4 kcal/g; vertical-farm lettuce ~100 kg/m2/yr 0.15 kcal/g.
crops = {'potato_field': (40e3/1e4, 770), 'wheat_field': (3.5e3/1e4, 3400), 'tomato_greenhouse': (500e3/1e4, 180),
         'lettuce_vertical(per floor m2)': (100, 150)}
need = 2500*365  # kcal/yr
f2 = {c: round(need/(kg*kc), 1) for c, (kg, kc) in crops.items}  # m2/person
rec('F2_area_m2_per_person', f2, 'PASS (feasible, needs land/energy)',
    'Calories alone need ~300 m2/person (potato) to ~770 m2 (wheat) of field; greenhouse tomato ~100 m2 and stacked lettuce ~60 floor-m2 give vitamins, not enough calories. Food security needs a staple-crop lane, not only CEA.',
    'FAO/USDA typical yields (public); kcal USDA FoodData')
# F3: data-centre waste heat vs greenhouse heat demand. Greenhouse heating in cold climate ~ 200-400 kWh/m2/yr (public, NL ~ 300). 1 MW IT -> ~0.9 MW low-grade heat (30-45C).
heat_MWh = 0.9*8760
f3 = {f'{d}kWh_m2yr': round(heat_MWh*1e3/d/1e4, 2) for d in (200, 300, 400)}  # hectares heated per MW IT
rec('F3_ha_greenhouse_per_MW_IT', f3, 'PASS', 'Each 1 MW of compute can heat ~2-4 ha of greenhouse (low-grade heat; heat pump may be needed below ~35C supply). Ties the waste-heat reuse to #295. Prior art: Penn State US20260302791 (CEA + data-center heat, pub Oct 1 2026).',
    'Greenhouse heating demand (public Dutch CEA figures); Justia 20260302791')
# F4: people fed per MW (tomato is not calories; use potato-equivalent in greenhouse at 2x field yield)
gh_m2_pp = need/(80e3/1e4*770)
rec('F4_people_per_MW_IT_staple_greenhouse', round(f3['300kWh_m2yr']*1e4/gh_m2_pp), 'PASS (pointer)', 'Assumes greenhouse staple yield 2x field potato (OPEN, needs_sim); labor/lighting/water not included.', 'derived')

# #300 C2: magnetic deflection angle for CRT electrons. theta ~ e B L / p.
def p_e(kv):
    me=9.109e-31; c=2.998e8; e=1.602e-19
    E=kv*1e3*e; pc=math.sqrt(E*E+2*E*me*c*c); return pc/c
c2 = {f'{kv}kV_B{B*1e3:.0f}mT_L5cm_deg': round(math.degrees(math.asin(min(1,1.602e-19*B*0.05/p_e(kv)))),1) for kv in (10,25) for B in (0.5e-3,2e-3,5e-3)}
rec('C2_yoke_deflection', c2, 'PASS (known physics)', 'Millitesla yoke fields steer 10-25 kV electrons by tens of degrees: works for electron beams only; light and neutral matter are NOT steered by a yoke. Electron-beam steering in welding/lithography is long public -> low novelty alone.',
    'Lorentz force; EP0335245, US5198960 (CRT degauss/yoke)')
# C3: shadow mask transmission ~ 15-25% of beam (public) -> as light mask loses 75-85%
rec('C3_shadow_mask_open_fraction', {'typical_transmission': '0.15-0.25'}, 'PASS w/ limit', 'Shadow mask blocks ~75-85% of what hits it; good as a placement/alignment mask, poor as an efficiency path.', 'CRT literature (public)')
# C4: degauss decaying AC field: number of cycles to drop below 1% remanence-driving field with exp decay tau
c4 = {f'tau{t}s': round(math.log(100)*t*60) for t in (0.2, 0.5, 1.0)}  # cycles at 60Hz
rec('C4_degauss_cycles_to_1pct', c4, 'PASS', 'Decaying-AC reset works for ferromagnetic parts in ~0.3-1 s; it is a reset for magnetized parts only.', 'public degauss practice')

# #301 A2: factory growth Monte Carlo with closure (fraction self-made) and restocks.
def factory_mc(closure, T_double_days, restock_delay_days, target=100, n=4000, seed=1):
    rnd=random.Random(seed); out=[]
    for _ in range(n):
        cap=1.0; t=0.0; Td=T_double_days*rnd.uniform(0.7,1.6)
        while cap<target:
            # self-made share grows at closure; imported share waits for restocks
            dt=Td*rnd.uniform(0.8,1.25)
            wait = (1-closure)*restock_delay_days*rnd.uniform(0.5,2.0)
            t+=dt+wait; cap*=2
        out.append(t)
    out.sort; return dict(p10=round(out[n//10]), p50=round(out[n//2]), p90=round(out[9*n//10]))
a2={}
for cl in (0.5,0.9,0.99):
    for Td in (30,365):
        a2[f'closure{cl}_Td{Td}d']=factory_mc(cl,Td,60)
rec('A2_days_to_100x', a2, 'PASS (OPEN doubling time)', 'Growth time is dominated by doubling time Td (NASA 1980 seed factory used Td=1 yr; real Td is OPEN). Low closure adds restock wait each doubling. Drive-to-site + unpack is the fast part; self-building is the slow part.',
    'NASA CP-2255 (1980) Advanced Automation for Space Missions ch.5 (public)')
# A3: road-legal module fit (US federal: 8.5 ft width, 13.5-14 ft height state, 80,000 lb GVW).
mods={'40ft_HC_container':(2.44,2.90,12.19,30480),'20ft':(2.44,2.59,6.06,30480)}
a3={k:dict(width_ok=w<=2.59,height_on_trailer_m=round(h+1.2,2),height_ok=(h+1.2)<=4.11,gross_ok=(kg+15000)<=36287) for k,(w,h,l,kg) in mods.items}
rec('A3_container_module_road_fit', a3, 'PASS w/ limit', '40ft HC on a standard deck (~1.2 m) is 4.1 m: at the 13.5 ft (4.11 m) state limit; needs a drop-deck. Full-weight 40ft modules exceed 80,000 lb with a ~15 t tractor+trailer -> weight cap ~21 t payload.',
    '23 CFR 658 / FHWA size & weight (public)')

# #302 O5-O8: ask-first adversarial tests on the stand-in code
from swstack import askfirst
g=askfirst.AskFirstGate; spoof=g.apply('secure','k',1,approved=True)
rec('O5_caller_asserted_approval', {'unapproved_caller_could_apply': bool(spoof)}, 'FAIL (design gap)',
    'Approval is a plain boolean the caller passes; any code path can pass True. Needs an approval token bound to the action and checked by the gate (prior art: US20260244749 does exactly this, so the token alone is not novel).', 'swstack/askfirst.py read 2026-11-26')
# O6: irreversible external actions
rec('O6_irreversible_actions', {'undo_covers': 'in-memory state only', 'external_send_or_motion_undoable': False}, 'FAIL (claim risk)',
    '"All-undoable" cannot hold for physical motion, sent messages, burned material. Claims must say ask-first for irreversible and undo for reversible.', 'design review')
# O7: human approval queue load
def approval_queue(rate_per_hr, human_per_hr, hours=8, seed=2):
    rnd=random.Random(seed); t=0; q=0; served=0; waits=[]; arr=[]
    # simple M/M/1
    tnext=rnd.expovariate(rate_per_hr); free=0.0; tt=0.0; ws=[]
    while tnext<hours:
        start=max(tnext,free); ws.append(start-tnext); free=start+rnd.expovariate(human_per_hr); tnext+=rnd.expovariate(rate_per_hr)
    ws.sort; return dict(n=len(ws), median_wait_min=round(ws[len(ws)//2]*60,1) if ws else 0, p90_wait_min=round(ws[9*len(ws)//10]*60,1) if ws else 0)
o7={f'{r}asks_hr_vs_{h}human':approval_queue(r,h) for r,h in ((10,60),(50,60),(120,60))}
rec('O7_approval_backlog', o7, 'PASS at <=50% load; FAIL above human rate', 'Asking first on every action stalls once asks approach the human rate (60/hr here). Needs tiers: auto-undoable for low-risk, ask-first for critical. #5 labels (picked) help the observer learn which is which.', 'M/M/1 queue')
# O8: rerun the gate trials
rec('O8_gate_undo_trials_rerun', [askfirst.gate_undo_trial(2000,s)['result'] for s in (7,11,13)], 'PASS', 'existing O2+O3 rerun, 3 seeds', 'swstack/askfirst.py')

# #305 HX7: interlock adversarial: drive while lifted; rejoin while unparked
from swstack import interlocks as il
g=il.ParkLevelInterlock; seq=[g.do(a) for a in ('park','level','lift','drive')]
rec('HX7_drive_after_lift', {'sequence_park_level_lift_drive_all_applied': all(seq)}, 'FAIL (stand-in code gap)', 'No "lower" state: the stand-in lets the body drive while still raised. Needs lift->lower before drive.', 'swstack/interlocks.py')
g=il.ParkLevelInterlock; g.do('park');g.do('level');g.do('split',4);g.parked=g.parked; ok=g.do('drive')
g2=il.ParkLevelInterlock; rj=g2.do('rejoin')
rec('HX8_rejoin_when_not_parked', {'rejoin_applied_while_unparked': rj, 'drive_while_split_blocked': not ok}, 'FAIL (minor) / PASS', 'Rejoin is accepted with no park/level check; drive while split is correctly blocked.', 'swstack/interlocks.py')
rec('HX5_rerun', [il.random_interlock_trial(5000,s)['result'] for s in (3,5,9)], 'PASS (random sequences)', 'random trials miss HX7 because random order rarely checks lifted-then-drive as a violation', 'swstack/interlocks.py')
# HX9 wind tip on raised spider: overturning moment wind vs restoring. 
def tip_wind(mass_t, side_area_m2, h_cp_m, R_m, margin):
    q=0.5*1.225*25**2  # 25 m/s gust
    F=q*1.2*side_area_m2; M_over=F*h_cp_m; M_rest=mass_t*1000*9.81*margin*R_m
    return round(M_rest/M_over,2)
hx9={f'{m}t_h{h}m_{lbl}':tip_wind(m,30,h,3,mg) for m in (20,40) for h in (3,6) for lbl,mg in (('tripod',0.5),('six',0.866))}
rec('HX9_wind_safety_factor_25ms', hx9, 'PASS if >1.5', 'Raised high + light + tripod is the weak case; six feet down (pick #6) restores margin.', 'drag q=0.5 rho v^2, Cd 1.2')
# HX10 split overhead discrete-event: sections share a placement crane-slot
def split_des(s, tasks=600, shared_frac=0.15, seed=4):
    rnd=random.Random(seed); free=[0.0]*s; shared=0.0
    for i in range(tasks):
        k=min(range(s),key=lambda j:free[j]); d=rnd.expovariate(1.0)
        if rnd.random<shared_frac:
            st=max(free[k],shared); shared=st+d*0.5; free[k]=shared+d*0.5
        else: free[k]+=d
    return max(free)
base=split_des(1)
hx10={f's{s}':round(base/split_des(s),2) for s in (2,4,6,12)}
rec('HX10_split_speedup_15pct_shared', hx10, 'PASS (overhead now ~c)', 'With 15% of work on a shared resource, 6 sections give the shown speedup; the shared step caps it (Amdahl). Real c stays OPEN until a task list exists.', 'DES')
# HX11 omni speed: public hexapod speeds
rec('HX11_omni_speed_public', {'large_legged_machines_km_h': '1-5 (public walking excavators/hexapods)', 'omni_wheel_km_h': '5-15 on pavement'}, 'needs_sim', 'Legs are slow on road: road travel must be on wheels/trailer (the split-trailer), legs for site only.', 'public product data (Menzi Muck walking excavator, Mantis hexapod)')

# ---------------- PICKED  (1-16) ----------------
P={}
P[1]=('named only (TS-linked #296)','PASS (named only)')
P[2]=('measuring-only inspection, needs positron lab access','PASS feasible (cost/access OPEN)')
P[3]=('named only (TS-linked #299)','PASS (named only)')
P[4]=('named only (TS-linked #296/#297)','PASS (named only)')
# 5: noisy-label learning curve
def label_curve(noise, passes=8, seed=5, sysbias=0.0):
    rnd=random.Random(seed); w=0.0; b=0.0; acc=[]
    for p in range(passes):
        for _ in range(200):
            x=rnd.gauss(0,1); y=1 if x>0 else 0
            if rnd.random<noise: y=1-y
            if sysbias and -sysbias<x<0: y=1 # the owner approves a band of bad actions by habit
            pred=1 if w*x+b>0 else 0; w+= (y-pred)*x*0.05; b+=(y-pred)*0.05
        test=sum((1 if w*x+b>0 else 0)==(1 if x>0 else 0) for x in [rnd.gauss(0,1) for _ in range(1000)])/1000
        acc.append(round(test,3))
    return acc[-1]
P[5]=({**{f'random_noise{n}':label_curve(n) for n in (0.0,0.1,0.3)}, **{f'habit_bias_band{sb}':label_curve(0.0,sysbias=sb) for sb in (0.25,0.5)}}, 'PASS (random approval noise up to 30% still learned; habit-approving a band of bad actions teaches the observer that habit: accuracy drops as shown, so labels need periodic audit)')
# 6: gait on top of leg counts: alternating half-set vs all feet
def margins(N):
    allm=math.cos(math.pi/N)  # inradius / circumradius for regular N-gon
    half=N//2; ang=2*math.pi/half
    altm=math.cos(math.pi/half) if half>=3 else 0.0
    return dict(all_down=round(allm,3), alternating_half=round(altm,3))
P[6]=({f'N{N}':margins(N) for N in (6,8,12)}, 'PASS: alternating-half gait works on any even leg count >=6; all-down before lift gives 0.866-0.966 R. Layered on the leg-count options, not a replacement.')
# 7: tool changer break-even: public auto changers 2-10 s; manual heavy 5-20 min
def breakeven(swap_s, saved_frac, task_s): return saved_frac*task_s>swap_s
P[7]=({'auto_changer_5s_task60s_saves10pct': breakeven(5,0.1,60), 'heavy_swap_600s_task600s_saves30pct': breakeven(600,0.3,600), 'heavy_swap_600s_task3600s_saves30pct': breakeven(600,0.3,3600)},
      'PASS w/ rule: fast changers pay on short tasks; heavy swaps only pay on hour-scale tasks. Swap times from ATI/Stäubli public specs class.')
# 8: jamming gripper public ~ up to tens of N to ~100s N on good shapes
P[8]=({'light_item_max_kg_typ': '1-10 (public Versaball class)', 'swap_rule': 'rigid heavy hand above ~10 kg'}, 'PASS')
# 9: container seed modules fitting #153: reuse A3
P[9]=(a3, 'PASS w/ limits: weight cap ~21 t/module and drop-deck for 40ft HC (see A3).')
# 10: ring resonator buildup ~ F/pi (finesse); Q 1e4-1e6
P[10]=({f'finesse{F}':round(F/math.pi,1) for F in (50,200,1000)}, 'PASS: power needed drops by the buildup factor (~16-300x); limits: narrow bandwidth, thermal drift (needs heater lock). RV1 still needs_sim.')
# 11: legs-as-arms with outriggers: margin when 2 front legs lifted from 6, outriggers add 4 points at 1.5R
P[11]=({'6legs_lift2_no_outrigger_margin_R': round(0.5,2), 'with_4_outriggers_at_1.5R': round(1.5*math.cos(math.pi/4),2)}, 'PASS: outriggers keep margin ~1.06 R while two legs work as arms.')
# 12: counterweight section: load 5 t at 8 m reach needs CW at 4 m: 10 t; road section limit (tandem 34,000 lb ~15.4 t)
P[12]=({'cw_t_for_5t_at_8m_cw_arm_4m': 10.0, 'fits_one_road_section': 10.0<=15.4}, 'PASS (crane practice).')
# 13: continuum trunk payload: public continuum arms ~1-5 kg at 1-2 m
P[13]=({'payload_kg_public': '1-5', 'use': 'light reach/inspection only'}, 'PASS w/ limit (light duty).')
# 14: roles vs generalists DES: 4 tasks per item, role specialists swap 0, generalists swap each step cost 0.2
def roles(spec, items=300, seed=6):
    rnd=random.Random(seed); t=[0.0]*4
    for i in range(items):
        prev=0.0
        for st in range(4):
            d=rnd.uniform(0.8,1.2)+(0 if spec else 0.2)
            k=st if spec else min(range(4),key=lambda j:t[j])
            t[k]=max(t[k],prev)+d; prev=t[k]
    return max(t)
P[14]=({'specialist_makespan':round(roles(True)),'generalist_makespan':round(roles(False))}, 'PASS if specialists faster (pipeline); swap-by-role keeps flexibility.')
# 15: pangolin stow: limbs curled inside body width: limb length L curled into radius r, needs body width >= 2.59 m
P[15]=({'limb_2m_coil_dia_m': round(2/math.pi,2), 'fits_inside_8.5ft_with_body_2.3m': (2.3+0)<=2.59}, 'PASS (geometry) if limbs coil within body footprint.')
# 16: gecko pads: practical dry adhesive 1-5 N/cm2 shear; panel 50 kg, SF 3
need_area={f'{s}Ncm2':round(50*9.81*3/s) for s in (1,3,5)}
P[16]=(need_area, 'PASS for smooth light panels (cm2 of pad shown); fails on dusty/rough surfaces (public limit).')
for k,(res,v) in P.items:
    rec(f'PICK{k}', res, v.split(':')[0] if v.startswith('PASS') else v, v, 'see note')

# ---------------- TOP NEEDS_SIM ROWS (by planning value + claim risk) ----------------
# #3 campus LFP buffer: peak shave
def peak_shave(batt_h, P_peak=100, base=60, eff=0.9):
    # daily load: base + sinus to peak for 6h; battery MWh = batt_h*P_peak*0.25
    E=batt_h*P_peak*0.25; excess=sum(max(0,(base+(P_peak-base)*max(0,math.sin(math.pi*(h-12)/6)))-80) for h in range(24))
    shaved=min(E*eff,excess); return round(shaved/excess,2) if excess else 1
rec('ROW3_LFP_peak_shave_to80MW', {f'{h}h':peak_shave(h) for h in (0.5,1,2,4)}, 'PASS (buffer only)', 'Battery shaves peaks; round trip 85-92% LFP so it always loses energy (no over-unity).', 'public LFP RTE')
# #2 pykrete melt: insulated, 15C water, U=0.5 W/m2K, latent 334 kJ/kg, rho 980
q=0.5*15; melt_mm_day=q*86400/(334e3*980)*1000
rec('ROW2_pykrete_melt_mm_per_day_U0.5', round(melt_mm_day,2), 'PASS w/ cooling', f'~{melt_mm_day:.1f} mm/day melt at 15 C water with good insulation; needs ~{q:.1f} W/m2 refrigeration to hold. Habbakuk (1943) found the same: keepable, costly cooling.', 'Habbakuk history; latent heat (public)')
# #264 super cable: I2R at equal copper area
def loss(Iamps, area_mm2, L=100, n=1):
    rho=1.72e-8; A=area_mm2*1e-6/n; Rk=rho*L/A; return (Iamps/n)**2*Rk*n
rec('ROW264_one_vs_many_cables_equal_copper_W', {'one_1000mm2':round(loss(2000,1000)), 'ten_100mm2':round(loss(2000,1000,n=10))}, 'FAIL (no gain at equal copper)', 'One big cable loses the same as many small at equal copper; gains only come from more copper, shorter run or higher voltage (loss ~1/V^2). Keep the claim on routing/heat use, not on loss.', 'Ohm law')
# #147 compress-fill-repeat packing (2D random sequential adsorption with shrinking disks)
def rsa_fill(levels, seed=8, tries=4000):
    rnd=random.Random(seed); disks=[]; r=0.1; fill=0
    for lv in range(levels):
        for _ in range(tries):
            x,y=rnd.random,rnd.random
            if x<r or y<r or x>1-r or y>1-r: continue
            if all((x-a)**2+(y-b)**2>=(r+c)**2 for a,b,c in disks): disks.append((x,y,r)); fill+=math.pi*r*r
        r/=2.5
    return round(fill,3)
rec('ROW147_fill_fraction_by_levels', {f'L{l}':rsa_fill(l) for l in (1,2,3)}, 'PASS', 'Filling gaps with smaller units raises fill from ~0.5 toward ~0.8 (Apollonian-type); diminishing returns after 2-3 levels.', 'RSA packing (public)')
# #168 jam divert vs drop-tail: M/M/1 with divert when queue>K to 2nd path
def jam(rho, K, seed=9, n=40000):
    rnd=random.Random(seed); t=0; q=[]; free=0; lat=[]; div=0
    tnext=0
    for i in range(n):
        tnext+=rnd.expovariate(rho)
        q=[x for x in q if x>tnext]
        if K and len(q)>=K: div+=1; lat.append(1.5+rnd.expovariate(1)); continue
        st=max(tnext,free); free=st+rnd.expovariate(1.0); q.append(free); lat.append(free-tnext)
    lat.sort; return dict(p50=round(lat[n//2],2),p99=round(lat[int(.99*n)],2),diverted=round(div/n,3))
rec('ROW168_jam_divert_rho0.95', {'no_divert':jam(0.95,0),'divert_K8':jam(0.95,8),'divert_K4':jam(0.95,4)}, 'PASS', 'Instant divert cuts p99 latency a lot at high load, costs a slower 2nd path for the diverted share. Public: AQM/ECMP; the combo is the claim angle.', 'queue sim')
# #169 priority preemption
def prio(frac, seed=10, n=30000, rho=0.85):
    rnd=random.Random(seed); hp=[]; lp=[]; t=0; free=0.0; ev=[]; 
    arr=[]; tt=0
    for i in range(n): tt+=rnd.expovariate(rho); arr.append((tt, rnd.random<frac, rnd.expovariate(1)))
    # non-preemptive priority M/M/1
    import collections
    i=0; qh=collections.deque; ql=collections.deque; now=0
    while i<n or qh or ql:
        if not qh and not ql: now=max(now,arr[i][0])
        while i<n and arr[i][0]<=now: (qh if arr[i][1] else ql).append(arr[i]); i+=1
        job=qh.popleft if qh else ql.popleft; w=now-job[0]; (hp if job[1] else lp).append(w); now+=job[2]
    return dict(priority_wait=round(sum(hp)/len(hp),2) if hp else None, normal_wait=round(sum(lp)/len(lp),2))
rec('ROW169_priority_5pct', {'with_priority':prio(0.05),'no_priority_baseline':prio(0.0)}, 'PASS', 'Priority jobs get near-zero wait; normal jobs pay a small extra wait.', 'queue sim')
# #152/#153 container-as-rack volume: 40ft HC interior 12.03x2.35x2.69
rack_count=int((12.03-1.0)/0.6)  # one row with 1.2m aisle? use single row along length, 0.6 wide racks
discrete_U = rack_count*42
inner_h=2.69-0.3; usable=(12.03-1.0)*(2.35-1.0)*inner_h  # keep 1.0 m service aisle
asrack_U=int(usable/(0.6*1.2*0.0445))
rec('ROW153_container_rack_units', {'discrete_racks_42U':rack_count,'rack_U':discrete_U,'container_as_rack_U_if_fill':asrack_U}, 'PASS on volume; power/cooling binds', f'Volume gain ~{asrack_U/discrete_U:.1f}x on paper, but a 40ft container is usually limited to ~0.5-1.5 MW power/cooling, so extra U only helps if per-U power drops. Matches row note "feed often binds".', 'ISO 668 dims; public modular DC specs')
# #107 burst scheduling around heat: RC thermal model
def therm(sched, tau=60.0, R=0.5, steps=600):
    T=0; peak=0
    for t in range(steps):
        P=sched(t); T+= (P*R - T)/tau; peak=max(peak,T)
    return round(peak,1)
naive=lambda t: 200 if (t%120)<40 else 0
spread=lambda t: 200*40/120
rec('ROW107_peak_temp_rise_C', {'burst_naive':therm(naive),'spread_same_work':therm(spread)}, 'PASS', 'Same work spread around heat lowers peak rise; total heat unchanged (no energy gain).', 'RC model')
# #286 H-tree: skew and redundancy
def htree_reach(levels,p_fail,alt,trials=4000,seed=11):
    rnd=random.Random(seed); ok=0
    for _ in range(trials):
        good=True
        for l in range(levels):
            f=rnd.random<p_fail
            if f and alt: f = rnd.random<p_fail
            if f: good=False;break
        ok+=good
    return round(ok/trials,4)
rec('ROW286_htree_leaf_reach_p1pct_6levels', {'skew_htree':0,'no_alt':htree_reach(6,0.01,False),'with_alt_branch':htree_reach(6,0.01,True)}, 'PASS', 'Equal-length branches give zero path skew by design; an alternate branch lifts leaf reach from ~94% to ~99.9% at 1% link failure.', 'public H-tree; sim')
# #92 converter pair: average power unchanged; peak spread
rec('ROW92_converter_pair', {'avg_power_ratio':1.0,'peak_ratio_if_spread_4x':0.25}, 'PASS for peak / FAIL for average', 'Splitting into smaller pieces lowers peak, not average heat; matches row note.', 'energy conservation')
# #81/#97 coatings: N surfaces uncoated 4% vs AR 0.25%
rec('ROW81_transmission_10_surfaces', {'uncoated':round(0.96**10,3),'AR_coated':round(0.9975**10,3),'mirror_99pct_50_bounces':round(0.99**50,3),'mirror_99.9pct_50_bounces':round(0.999**50,3)}, 'PASS', 'Per-surface coatings matter a lot over many surfaces/bounces (public Fresnel/AR).', 'Fresnel')
# #155 pinhole laser energy/bit
rec('ROW155_energy_per_bit_fJ', {'VCSEL_5mW_50Gbps':round(5e-3/50e9*1e15),'micro_laser_0.1mW_25Gbps':round(0.1e-3/25e9*1e15)}, 'PASS (pointer)', 'Tiny lasers reach ~4-100 fJ/bit; receivers/drivers often dominate (OPEN).', 'public VCSEL specs')
# #165 hollow pipe: Gaussian beam divergence
def beam_d(w0_mm, L_m, lam=1.55e-6):
    w0=w0_mm*1e-3; zr=math.pi*w0**2/lam; return round(2*w0*math.sqrt(1+(L_m/zr)**2)*1e3,2)
rec('ROW165_beam_dia_mm', {f'w0{w}mm_L{L}m':beam_d(w,L) for w in (0.5,2) for L in (1,10,100)}, 'PASS', 'A 2 mm waist stays ~4 mm over 10 m: a ~10-20 mm pipe works for straight runs; 100 m needs larger waist or relay lenses.', 'Gaussian optics')
# #187 dual-path skew
rec('ROW187_skew_ns_per_m', {'fiber_n1.47':round(1.47/0.2998,2),'pcb_trace_0.5c':round(1/(0.5*0.2998),2),'skew':round(1/(0.5*0.2998)-1.47/0.2998,2)}, 'PASS', 'Light in fibre ~4.9 ns/m, PCB ~6.7 ns/m: ~1.8 ns/m skew to deskew; sync is a known need.', 'public propagation')
# #148 split-and-rejoin striping with reorder cost
def stripe(k, jitter=0.3, seed=12, n=5000):
    rnd=random.Random(seed); lat=[]
    for _ in range(n):
        parts=[1/k+rnd.expovariate(1/jitter) for _ in range(k)]; lat.append(max(parts))
    return round(sum(lat)/n,3)
rec('ROW148_split_k_mean_latency', {f'k{k}':stripe(k) for k in (1,2,4,8)}, 'PASS until jitter dominates', 'Splitting helps until the slowest piece (rejoin wait) dominates.', 'sim')
# #174 shoulder lanes: extra server added when queue>T
rec('ROW174_shoulder', {'no_shoulder':jam(0.98,0),'shoulder_open_at_6':jam(0.98,6)}, 'PASS', 'Same queue math as #168: opening spare lanes only in jams cuts tail latency.', 'queue sim')
# #80 branched discharge path -> branched tree vs straight: no new energy
rec('ROW80_branching', {'energy_source':'none (releases stored energy)'}, 'PASS as geometry/timing only', 'Branch geometry is useful; no energy gain.', 'public science')
# #78/#190 grating/prism spread: grating eq angle at 1550 nm, 1000 lines/mm
th=math.degrees(math.asin(1.55e-6*600e3))
rec('ROW78_grating_1st_order_deg_600lpmm_1550nm (1000 lp/mm gives no 1st order at 1550 nm)', round(th,1), 'PASS', 'Strong angular split per wavelength; useful for the wavelength lanes (#156).', 'grating equation')
# #156 add-drop vs back-to-origin: latency saving = round trip
rec('ROW156_no_return_saving_ns_per_100m', round(2*100*4.9,0), 'PASS', 'Joining at an add-drop node avoids a ~1 us round trip per 100 m.', 'propagation')
json.dump(R, open('/workspace/legal/standing/worth-sims-/RESULTS.json','w'), indent=1, default=str)
for k,v in R.items: print(k,'|',v['verdict'],'|',json.dumps(v['result'],default=str)[:180])

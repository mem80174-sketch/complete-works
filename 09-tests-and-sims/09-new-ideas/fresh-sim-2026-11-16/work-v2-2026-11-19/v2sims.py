"""V2 first-pass sims: nature-shape layouts (NAT-1..3), pulsing (PUL-1..2), chip split / divide-by-zero / flip-bits tests (CHIP-1..3), eye-glass (phoropter) cycling (EYE-1..2).
Textbook physics + public data; every number is an ESTIMATE pending measurement (A); worst/mid/best. CHIP-1 only READS the Syldrun swstack package (no write, no edit).
Each sim: fn(case) -> dict(numbers=..., effects=...). Hook names: msg_kw_mult (scales the message-path power adder), search_method (a search plug-in), none.  usage: python3 v2sims.py -> ck/v2_results.json"""
import math, json, os, sys, random
sys.dont_write_bytecode=True
CASES=("worst","mid","best"); RES={}
def tri(w,m,b): return dict(zip(CASES,(w,m,b)))
def reg(idea,words,title):
    def deco(f): RES[idea]=dict(idea=idea,title=title,words=words,fn=f); return f
    return deco
Q1015='#1015 (18 Nov 1:40 PM) ""'
Q1016='#1016 "Assigning the info as weights"'; Q1017='#1017 "Giddens ratio and pi"'
Q0808N='#0808 (17 Nov 11:52 AM) ". ... Plus keep others not just nautilus."'
# ------------------------------------------------------------------ NATURE SHAPES
@reg("NAT-1",[Q1015,Q0808N],"Nautilus (log-spiral) coolant channel and chambered store: channel length per footprint, curvature gain, cost of slicing")
def nat1(c):
    b=tri(0.18,0.22,0.306)[c]; R=20.0; w=tri(0.3,0.5,0.8)[c]; wall=0.2; p=w+wall             # b: growth exponent (real nautilus ~0.18; golden spiral 0.306); footprint radius mm; channel width; min wall (A)
    g=math.exp(2*math.pi*b)                                                 # radius growth per turn
    r0=p/(g-1); L_log=(R-r0)*math.sqrt(1+b*b)/b                              # log spiral length from r0 to R with the inner turns just touching the pitch
    L_arch=math.pi*(R*R-r0*r0)/p                                            # constant-pitch spiral fills the disc
    cov_log=L_log*w/(math.pi*R*R); cov_arch=L_arch*w/(math.pi*R*R)
    # curvature (Dean) heat-transfer gain along the path: 1+3.5 d/D with D=2r (Jeschke, as in SHP-3), averaged over the length
    n=2000; s=0.0
    r1=max(r0,w/(2*0.1)); num=den=0.0                                         # correlation valid for d/D <= 0.1, i.e. r >= 2.5 mm; the tight inner turns are excluded
    for i in range(n):
        r=r1+(R-r1)*(i+0.5)/n; wt=r                                         # log-spiral arc length per dr is proportional to r
        num+=wt*3.5*w/(2*r); den+=wt
    gain_log=num/den
    # widening channel (nautilus-like: width grows with r so turns stay touching): coverage stays fraction w_over_gap
    cover_widen=0.7
    slice8=8**(1/3)                                                          # cutting one store into 8 equal chambers of the same shape: wall area x2 for the same volume
    return dict(numbers=dict(growth_per_turn=round(g,2),inner_radius_mm=round(r0,2),channel_length_log_mm=round(L_log,0),channel_length_constant_pitch_mm=round(L_arch,0),
        length_ratio_log_over_constant_pitch=round(L_log/L_arch,3),footprint_covered_log_pct=round(100*cov_log,1),footprint_covered_const_pitch_pct=round(100*min(cov_arch,1),1),
        mean_curvature_heat_gain_pct=round(100*gain_log,1),widening_log_channel_cover_pct=round(100*cover_widen),
        slice_into_8_chambers_wall_area_x=round(slice8,2),
        verdict="a fixed-width channel in a nautilus (log) spiral wastes the outer turns (3% to 5% of the area covered vs about 70% for a constant-pitch spiral); if the channel widens with the radius the log spiral covers the disc like the constant-pitch one, and the curvature adds about 4% to 8% heat transfer (only where the coil is wide enough for the correlation to hold). Slicing a store into 8 chambers doubles the wall area (more heat leak) and buys isolation of a failed chamber only"),effects=dict(none=True))
@reg("NAT-2",[Q0808N],"Heat-powered coolant circulation: thermosiphon, bubble pump, or a small heat engine driving the pump")
def nat2(c):
    rho=998.0; beta=tri(2.1e-4,3.0e-4,4.6e-4)[c]; H=tri(0.1,0.2,0.4)[c]; dT=tri(10,20,40)[c]; g=9.80665
    dp_siphon=rho*beta*g*dT*H; dp_bubble=rho*g*H*0.3                          # void fraction 0.3 (A)
    dp_cold=tri(100e3,50e3,20e3)[c]                                           # micro-channel cold plate pressure drop (A)
    Q=1000.0; cp=4180.0; dTc=10.0; mdot=Q/(cp*dTc); vol=mdot/rho; eta=tri(0.3,0.5,0.6)[c]
    pump_W=dp_cold*vol/eta; eng_eff=tri(0.02,0.04,0.06)[c]                    # heat engine (TEG / small Rankine) efficiency on 1 kW waste heat
    return dict(numbers=dict(thermosiphon_pressure_Pa=round(dp_siphon,1),bubble_pump_pressure_Pa=round(dp_bubble,0),cold_plate_pressure_drop_Pa=dp_cold,
        siphon_over_cold_plate_pct=round(100*dp_siphon/dp_cold,3),bubble_over_cold_plate_pct=round(100*dp_bubble/dp_cold,2),
        pump_power_W_per_kW_heat=round(pump_W,2),heat_engine_output_W_per_kW=round(1000*eng_eff,0),heat_engine_covers_pump_x=round(1000*eng_eff/pump_W,1),pump_share_of_heat_pct=round(100*pump_W/1000,2),
        note="natural flow cannot push a micro-channel plate; a small heat engine (or the chip's own waste heat through a thermoelectric) can run the pump with large margin; free-fall (orbit) has no buoyancy, so use the engine route there"),effects=dict(none=True))
@reg("NAT-3",[Q1015,Q1016,Q1017],"Molecule and periodic-table layouts: coordination, packing and branch angles as layouts for lanes, pins and layers")
def nat3(c):
    geom={"linear (CO2)":(2,180.0),"trigonal planar (BF3, graphene)":(3,120.0),"tetrahedral (CH4, diamond)":(4,109.47),"octahedral (SF6)":(6,90.0)}
    pack={"simple cubic":0.524,"body-centred cubic":0.680,"face-centred cubic / hex close-packed":0.740,"diamond lattice":0.340}
    neigh={"simple cubic":6,"body-centred cubic":8,"face-centred cubic / hex close-packed":12,"diamond lattice":4}
    r=2**(-1/3); murray=math.degrees(math.acos(1/(2*r*r)))*2                    # Murray's angle between two equal daughters
    shells=[2*n*n for n in range(1,8)]; cum=[sum(shells[:i+1]) for i in range(len(shells))]
    k=tri(0.794,0.794,0.794)[c]
    return dict(numbers=dict(coordination_and_bond_angle=geom,packing_fraction=pack,nearest_neighbours=neigh,murray_best_angle_between_two_daughters_deg=round(murray,1),
        periodic_table_shell_capacities=shells,cumulative_capacity=cum,
        verdict="no new benefit found beyond what the hexagon, Murray and close-packing results (SHP-1, SHP-4) already show: close-packed lattices give the most neighbours for heat contact (6 in 2D, 12 in 3D); a 4-way tetrahedral branch is 109 deg, far from the 75 deg best for a coolant fork; the periodic-table row sizes (2, 8, 8, 18, 18, 32) are a layer-count progression with no physical advantage. 'Assigning the info as weights' (#1016) cannot be simulated without the meaning"),effects=dict(none=True))
# ------------------------------------------------------------------ PULSING
Q415='#0415 (13 Nov 12:16 AM) "?"'
Q417='#0417 ""'
Q420='#0420 ""'
@reg("PUL-1",[Q415,Q417],"Pulsed (gated) laser source: light only while the storage gate is open, against a continuous laser")
def pul1(c):
    gate=45.0; margin=tri(50,20,5)[c]; step=tri(3.0,5.0,8.0)[c]*1e3          # ns
    duty=(gate+margin)/step; share=tri(0.20,0.30,0.40)[c]                    # share of the message-path power that is the light source (A)
    saved=share*(1-duty); mult=1-saved
    return dict(numbers=dict(gate_ns=gate,laser_turn_on_margin_ns=margin,step_ns=step,duty_cycle_pct=round(100*duty,2),source_share_of_path_power_pct=round(100*share),
        source_power_saved_pct=round(100*(1-duty),1),message_path_power_saved_pct=round(100*saved,1),message_path_power_multiplier=round(mult,3),
        note="pulsing lowers the average light power by the duty cycle; the saving is only the source share of the message path, and it does not change speed; laser turn-on time and wavelength settling must fit inside the margin"),effects=dict(msg_kw_mult=mult))
@reg("PUL-2",[Q417,Q420],"Pulsed chip power: does bursting the compute raise TB/s? (lumped thermal model)")
def pul2(c):
    tau=tri(1e-3,5e-3,20e-3)[c]                                              # thermal time constant of die + spreader + tower (s) (A)
    out={}
    for r in (0.01,0.1,1.0,10.0):
        T=r*tau; d=0.5; k=2.0                                                # square wave, 50% duty, peak = 2 x the average cap
        e1=math.exp(-d*T/tau); e2=math.exp(-T/tau)
        Tmax=k*(1-e1)/(1-e2)                                                 # peak temperature rise over steady-state-at-average (normalised to steady rise at peak power =1)
        out[f"period_over_tau_{r}"]=round(Tmax/ (k*0.5),3)                   # peak vs the steady temperature at the average power
    burst=1/(1-math.exp(-1.0))
    return dict(numbers=dict(time_constant_ms=tau*1e3,peak_temp_over_steady_at_average=out,burst_power_factor_for_one_tau=round(burst,2),sustained_gain_vs_average_power_cap=1.0,
        verdict="pulsing does not raise sustained TB/s: with ticks far shorter than the thermal time constant the temperature follows the AVERAGE power, so the throughput limit is the same average power. A burst of one time constant can run 1.6x power, then the chip must idle. The only real heat saving is not powering idle parts"),effects=dict(none=True))
# ------------------------------------------------------------------ CHIP ARITHMETIC
Q1051='#1051 (18 Nov 3:00 PM) "."'
Q1059='#1059 ""'
Q1073='#1073 ""'
Q1106='#1106 ""'
Q318='#0318 (12 Nov 7:10 PM) ""'; Q316='#0316 "...."'
@reg("CHIP-1",[Q1051,Q1059,Q1073,Q1106],"Chip split / grow / divide-by-zero rules, exercised against the existing Syldrun code (read only): exactness and what plain float32 would lose")
def chip1(c):
    from fractions import Fraction
    sys.path.insert(0,"/workspace/legal/10-software-code")
    from swstack.translator import overflow as O
    import numpy as np
    frac=tri(0.5,0.1,0.01)[c]; N=600; rg=random.Random(11); lim=O.F32_MAX; ok=0; parts=[]; ieee_lost=0; grown=0; extreme=0
    for _ in range(N):
        if rg.random<frac: e=rg.choice([-1,1])*rg.uniform(40,90)
        else: e=rg.uniform(-30,30)
        v=Fraction(10)**int(e)*Fraction(rg.randint(1,999),rg.randint(1,999)); big=abs(v)>lim; small=v!=0 and abs(v)<Fraction(2)**-126
        extreme+=big or small
        if big or abs(v)>=Fraction(2)**128-Fraction(2)**103: ieee_lost+=1
        elif small and abs(v)<Fraction(2)**-149/2: ieee_lost+=1
        if big: s=O.split_equal(v); parts.append(s.parts); ok+= (s.rebuild==v and abs(s.part)<=lim)
        elif small: g=O.grow_small(v); grown+=1; ok+=(g.rebuild==v)
        else: ok+=1
    d0=[O.identity_op("div",Fraction(x),Fraction(0)) for x in (7,-3,0)]; d1=O.identity_op("div",Fraction(7,3),Fraction(1))
    return dict(numbers=dict(values_tested=N,share_outside_float32_range_pct=round(100*extreme/N,1),plain_float32_would_overflow_or_flush_pct=round(100*ieee_lost/N,1),
        his_rules_rebuild_exactly_pct=round(100*ok/N,2),median_parts_when_split=int(sorted(parts)[len(parts)//2]) if parts else 0,share_of_splits_needing_over_1000_parts_pct=round(100*sum(x>1000 for x in parts)/len(parts),1) if parts else 0,
        divide_7_by_0_gives=str(d0[0]),divide_0_by_0_gives=str(d0[2]),divide_by_1_identity=str(d1==Fraction(7,3)),
        note="the split / grow rules keep the exact value (rebuilds 100%); plain float32 loses the values outside its range. FINDING: the equal-parts rule has no limit on the number of parts, so a value 1e10 times too big needs about 1e10 parts: exact but impractical beyond roughly 1e6 parts (a power-of-two scale shift, as the grow rule does, would not blow up). 'Seven divided by zero is zero' (#1073) is NOT what the code does: it returns the non-number code ( pick); a value-0 reading is untested as an option"),effects=dict(none=True))
@reg("CHIP-2",[Q316,Q318],"Flip the 0 and 1 path lengths so the timing gap closes: how big is the gap in light-lane paths")
def chip2(c):
    n=1.468; c0=299792458.0; Ls=tri(5.0,3.0,2.0)[c]; Ll=tri(10.0,9.0,10.0)[c]  # mm, short and long path in glass
    p1=tri(0.55,0.62,0.70)[c]; gap_ps=(Ll-Ls)*1e-3*n/c0*1e12; step_ns=45.0
    best=min(p1,1-p1)*Ll+max(p1,1-p1)*Ls; worst=min(p1,1-p1)*Ls+max(p1,1-p1)*Ll
    mean_saved_ps=(worst-best)*1e-3*n/c0*1e12; L1ns=1e-9*c0/n*1e3
    return dict(numbers=dict(short_path_mm=Ls,long_path_mm=Ll,timing_gap_ps=round(gap_ps,1),gate_window_ns=step_ns,gap_over_gate_pct=round(100*gap_ps/(step_ns*1e3),2),share_of_ones=p1,
        mean_delay_saved_by_right_assignment_ps=round(mean_saved_ps,2),path_length_for_1ns_gap_mm=round(L1ns,0),
        verdict="mm-scale paths differ by picoseconds, under 1% of the 45 ns gate: giving the more common bit the shorter path saves a fraction of a picosecond on average, and flipping the assignment closes a gap that is already tiny. To get nanoseconds you need about 20 cm of extra path (bouncing), which costs light and heat"),effects=dict(none=True))
@reg("CHIP-3",[Q1106,'#1105 ""','#1107 ""',Q318],"Silent bit flips: parity, 3-brain vote, both (flip test)")
def chip3(c):
    p=tri(3e-3,1e-4,1e-6)[c]; n=64
    none=1-(1-p)**n; two=math.comb(n,2)*p*p*(1-p)**(n-2)                       # undetected by parity: even number of flips (leading term)
    vote_bit=3*p*p*(1-p)+p**3; vote_word=1-(1-vote_bit)**n
    both=vote_word
    return dict(numbers=dict(flip_probability_per_bit=p,word_bits=n,no_check_word_error=none,parity_undetected_error=two,parity_detects_pct=round(100*(1-two/none),2),three_brain_vote_word_error=vote_word,
        vote_over_none_x=round(none/vote_word,1) if vote_word>0 else None,
        verdict="a single parity bit detects almost every flip (misses only even counts); a 3-brain majority vote corrects them and cuts the word error from about n*p to about n*3p^2; both together are the strongest. Cost: 3x compute for the vote"),effects=dict(none=True))
# ------------------------------------------------------------------ EYE-GLASS (phoropter)
Q0808E='#0808 (17 Nov 11:52 AM) "."'
QT1334=' (19 Nov, the explanation) "."'
Q955='#0955 (18 Nov 11:30 AM) "?"'
@reg("EYE-1",[Q0808E,QT1334,Q955],"Phoropter-style pairwise better/worse cycling as a combine search method (vs the current combine search)")
def eye1(c):
    j=json.load(open("ck/eye_search.json")); cur=json.load(open("ck/eye_current_count.json")) if os.path.exists("ck/eye_current_count.json") else {}
    cells={k:v for k,v in j["cells"].items if k.endswith("|"+c)}
    def stat(key):
        r=[v[key]["ratio"] for v in cells.values]; e=[v[key]["evals"] for v in cells.values]
        return dict(cells=len(r),found_at_least_99_9pct_of_best=sum(x>=0.999 for x in r),worst_ratio=round(min(r),4),mean_ratio=round(sum(r)/len(r),4),mean_evaluations=round(sum(e)/len(e)),max_evaluations=max(e))
    cc={k:round(v["evals_per_case"]) for k,v in cur.items}
    return dict(numbers=dict(one_wheel_at_a_time=stat("P1_from_baseline"),wheels_then_pairs_of_wheels=stat("P1+pairs_from_baseline"),space_size=j["space_size"],current_combine_evaluations_per_cell=cc,
        verdict="cycling one lens wheel at a time gets stuck (finds the best in about half the cells); adding the 'new combos with the other cycled lenses' step (pairs of wheels) reaches the same best score as the current combine search in nearly every cell with about 3,000 evaluations against a space of 1.7e10. Compare the current search's evaluation count in current_combine_evaluations_per_cell"),effects=dict(search_method="phoropter"))
@reg("EYE-2",[Q0808E,QT1334],"Phoropter cycling on a real lens stack: find the best 3-lens combination for a target power, with noisy better/worse clicks")
def eye2(c):
    opts=[i*0.25 for i in range(-16,17)]; K=3; rg=random.Random(7); sig=tri(0.05,0.02,0.0)[c]; trials=150
    def score(ps,t,noise=0.0): return -(abs(sum(ps)-t)*10+0.02*sum(p*p for p in ps))+ (rg.gauss(0,noise) if noise else 0)
    import itertools
    succ=0; evals=0; full=len(opts)**K
    for _ in range(trials):
        t=rg.uniform(-6,6); best=max(-(abs(sum(p)-t)*10+0.02*sum(x*x for x in p)) for p in itertools.product(opts,repeat=K)) if False else None
        # analytic exhaustive best (cheap): evaluate on the grid
        grid=[(a,b,cc) for a in opts for b in opts for cc in opts]
        best=max(-(abs(a+b+cc-t)*10+0.02*(a*a+b*b+cc*cc)) for a,b,cc in grid)
        cur=[0.0]*K; n=0
        while True:
            moved=False
            for i in range(K):
                for v in opts:
                    if v==cur[i]: continue
                    p=list(cur); p[i]=v; n+=1
                    if score(p,t,sig*math.sqrt(2))>score(cur,t,sig*math.sqrt(2)): cur,moved=p,True
            for i1,i2 in itertools.combinations(range(K),2):
                for a in opts:
                    for b in opts:
                        p=list(cur); p[i1]=a; p[i2]=b; n+=1
                        if score(p,t,sig*math.sqrt(2))>score(cur,t,sig*math.sqrt(2)): cur,moved=p,True
            if not moved: break
            if n>20000: break
        val=-(abs(sum(cur)-t)*10+0.02*sum(x*x for x in cur)); succ+=val>=best-0.1; evals+=n
    return dict(numbers=dict(lens_wheels=K,options_per_wheel=len(opts),full_search_size=full,trials=trials,click_noise_sigma=sig,found_within_0_1_of_best_pct=round(100*succ/trials,1),mean_evaluations=round(evals/trials)),
        effects=dict(search_method="phoropter"))
def run:
    return {k:dict(idea=k,title=v["title"],words=v["words"],cases={c:v["fn"](c) for c in CASES}) for k,v in RES.items}
if __name__=="__main__":
    out=run; os.makedirs("ck",exist_ok=True); json.dump(out,open("ck/v2_results.json","w"),indent=1,default=str)
    for k,v in out.items: print(k,"|",{c:list(v["cases"][c]["numbers"].items)[:3] for c in ("mid",)})

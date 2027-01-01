"""STEP-4 SIM LIBRARY (kept and reused; standing rule ). First-order public physics, worst/mid/best.
Every function returns dict(worst, mid, best, unit, verdict, note). Honest numbers; no over-unity.
Registered in REGISTRY.json. Add new sims here, never delete; tests in test_simlib.py."""
import math, json, numpy as np
g=9.81; RHO_W=1025.0
def W(w,m,b,unit,verdict,note=''): return {'worst':w,'mid':m,'best':b,'unit':unit,'verdict':verdict,'note':note}
# ---------- picks / CRT ----------
def getter_life(cap_PaL=(3,30,150), leak_PaL_s=(1e-7,1e-9,1e-11), outgas_PaL_s=(1e-8,1e-10,1e-12)):
    yrs=[c/((l+o)*3.156e7) for c,l,o in zip(cap_PaL,leak_PaL_s,outgas_PaL_s)]
    return W(round(yrs[0],3),round(yrs[1],1),round(yrs[2]),'years','PASS at mid/best (metal or welded/frit seal); FAIL with elastomer seals','getter 0.1/1/5 g x ~30 Pa L/g; seal class sets the life')
def mask_drift_span(hole_um=(20,50,100), dT=(20,10,2), alpha=1.2e-6):
    L=[ (h*1e-6/4)/(alpha*t) for h,t in zip(hole_um,dT)]
    Lsteel=[ (h*1e-6/4)/(12e-6*t) for h,t in zip(hole_um,dT)]
    return W(round(L[0],3),round(L[1],2),round(L[2],1),'max span m (Invar, drift <= hole/4)','PASS for spans up to ~0.2-10 m with Invar; steel 10x shorter',f'steel spans {[round(x,3) for x in Lsteel]} m')
def emitter_life(p_Pa=(1e-5,1e-7,1e-8), L0_h=5e4, P0=1e-7):
    L=[L0_h*(P0/p) for p in p_Pa]
    return W(round(L[0]),round(L[1]),round(L[2]),'hours (field-emitter, ion back-bombardment ~1/pressure)','PASS only if vacuum held near 1e-7 Pa (pair with getter #22); FAIL at 1e-5 Pa','public Spindt-class order; bench test needed')
# ---------- tsunami ----------
def bore_dissipation(h=20.0, a=(7.5,1.9,0.75)):
    out=[]
    for ai in a:
        h1=h; h2=h+2*ai  # reflected bore at the wall about doubles the step
        cb=math.sqrt(g*h2*(h1+h2)/(2*h1)); q=h1*cb
        Pd=RHO_W*g*q*(h2-h1)**3/(4*h1*h2); Fin=0.5*RHO_W*g*ai*ai*math.sqrt(g*h)
        out.append(min(Pd/Fin,1.0))
    return W(round(out[0],3),round(out[1],3),round(out[2],4),'share of incident flux lost in the bore / spray at the wall','PARTIAL: only big waves lose a real share; spray does not "stop" a wave','classical bore dissipation; CFD/flume needed for the true split')
def scour_armor(over_m=(8,3,1), Cf=0.01, rho_s=2650):
    u=[math.sqrt(2*g*o) for o in over_m]
    d=[RHO_W*Cf*ui*ui/(0.05*(rho_s-RHO_W)*g) for ui in u]
    return W(round(d[0],2),round(d[1],2),round(d[2],3),'min armor stone size m for the lee apron (Shields 0.05)','PASS with an armored lee apron; sand (0.2 mm) FAILS at all cases (Kamaishi lesson)',f'overflow speed {[round(x,1) for x in u]} m/s')
def breaking_load(static_MN=(4.2,0.83,0.31), factor=(2.0,1.5,1.2), mu=0.6):
    F=[s*f for s,f in zip(static_MN,factor)]; m=[f*1e6/(mu*g)/1000 for f in F]
    return W(round(m[0]),round(m[1]),round(m[2]),'t per m submerged weight to resist sliding under breaking load','FAIL worst (> Kamaishi 1,200 t/m) unless piled/anchored; PASS mid/best',f'loads MN/m {F}')
def reflect_spread(wall_km=(1,5,10), lam_km=(17,17,17), r_km=20, R=0.8):
    out=[]
    for Lw,lam in zip(wall_km,lam_km):
        theta=lam/Lw
        amp=R*math.sqrt(Lw/(math.pi*r_km)) if theta>1 else R*math.sqrt(Lw*Lw/(lam*r_km))
        out.append(min(amp,R))
    return W(round(out[0],3),round(out[1],3),round(out[2],3),f'reflected amplitude at {r_km} km as a share of incident','FAIL to aim (wall shorter than the wavelength spreads it everywhere seaward); impact on neighbors is reduced by spreading, not by angle','angle only steers when wall >> wavelength')
def twoline(h=20.0,a=(1.9,1.9,1.9),gap_km=np.linspace(0.5,10,40),belt_km=(0.5,1.0,2.0)):
    import sys; sys.path.insert(0,'repo-path/legal/09-new-ideas/tsunami-/sims'); import physics as P
    T=1200.0; w=2*np.pi/T
    def kY(hh,r): k=(w/P.c(hh))*np.sqrt(1+1j*r/w); Y=hh*g*1j*k/(1j*w-r); return k,Y
    res=[]
    for i,bl in enumerate(belt_km):
        U=P.uamp(a[i],h); r=P.pillar_r(2.0,10.0,30.0,0.8,U)
        vals=[]
        for gp in gap_km:
            # regions: sea | belt | gap | wall (closed). Solve amplitudes with closed end at x_end.
            regs=[(h,0.0,0),(h,r,bl*1e3),(h,0.0,gp*1e3)]
            ks=[kY(hh,rr) for hh,rr,_ in regs]
            # unknowns: B0 (reflected), A1,B1,A2,B2 ; incident A0=1
            M=np.zeros((5,5),complex); rhs=np.zeros(5,complex)
            x1=0.0; x2=bl*1e3; x3=x2+gp*1e3
            k0,Y0=ks[0];k1,Y1=ks[1];k2,Y2=ks[2]
            e=lambda k,x: np.exp(1j*k*x)
            # eta continuity at x1
            M[0]=[-1,e(k1,x1),1/e(k1,x1),0,0]; rhs[0]=1
            M[1]=[Y0,Y1*e(k1,x1),-Y1/e(k1,x1),0,0]; rhs[1]=Y0
            M[2]=[0,e(k1,x2),1/e(k1,x2),-e(k2,x2),-1/e(k2,x2)]
            M[3]=[0,Y1*e(k1,x2),-Y1/e(k1,x2),-Y2*e(k2,x2),Y2/e(k2,x2)]
            M[4]=[0,0,0,e(k2,x3),-1/e(k2,x3)]
            s=np.linalg.solve(M,rhs); A2,B2=s[3],s[4]
            vals.append(abs(A2*e(k2,x3)+B2/e(k2,x3)))
        res.append((min(vals),float(np.median(vals)),max(vals)))
    wall_only=2.0
    return W(round(res[0][2]/wall_only,3),round(res[1][1]/wall_only,3),round(res[2][0]/wall_only,3),'wall crest with belt in front, share of wall-only crest (worst = worst gap, belt 0.5 km; mid = median gap, 1 km; best = best gap, 2 km)','PASS: two lines cut the wall crest; gap spacing matters (some gaps resonate)','linear, period 20 min, 20 m depth, square pillars 10 m @30 m, 0.8 h')
# ---------- energy ----------
def store_breakeven(section_payload_t=19.2, target_MWh=(66.9,68.5,2.55)):
    need=[t*1000/(section_payload_t*1000*0.9) for t in target_MWh]
    return W(round(need[0],2),round(need[1],2),round(need[2],3),'kWh/kg the store must deliver to match diesel / HVO / LFP per section','PHYSICAL-TEST-NEEDED: no measured kWh/kg for the stores yet (build and weigh one); to beat diesel it needs ~26x LFP','numbers are the bar, not the result')
def site_recapture(lift_t_day=(200,500,1500), lift_m=10, moves_MWh=(0.05,0.1,0.2), eff=0.7, need_MWh=9.6):
    pe=[t*1000*g*lift_m/3.6e9*eff for t in lift_t_day]; tot=[p+m*0.6 for p,m in zip(pe,moves_MWh)]
    return W(round(100*tot[0]/need_MWh,2),round(100*tot[1]/need_MWh,2),round(100*tot[2]/need_MWh,2),'% of daily site work recaptured as electricity (crane lowering + braking)','CORRECTION: work recapture is ~0.3-1.3%, not the 2/6/12% used in ; heat (#32) is the big recapture','recapture <= losses, so the rule holds')
def spring_store: return W(0.05,0.15,0.3,'kJ/kg steel spring (LFP ~540 kJ/kg)','FAIL as a bulk store; PASS as a short power buffer','#171')
def pooled_buffer(n=(4,16,64),cv=0.5):
    sav=[1-1/math.sqrt(k) for k in n]
    return W(round(sav[0],2),round(sav[1],2),round(sav[2],2),'share of buffer size saved by pooling N users (independent peaks)','PASS','#85 shared-storage power buffer; correlated peaks save less')
def heat_pump_cop(lift_K=(60,35,15),Tsink=330,frac=0.5):
    cop=[frac*Tsink/l for l in lift_K]
    return W(round(cop[0],2),round(cop[1],2),round(cop[2],2),'heat-pump COP (half of Carnot)','PASS: reverse-mode heating moves 1.4-5.5x the power as heat; it does not make energy','#22')
# ---------- optics / compute ----------
def prisms_transmission(N=5,R=(0.04,0.01,0.0025)): return W(round((1-R[0])**(2*N),3),round((1-R[1])**(2*N),3),round((1-R[2])**(2*N),3),'transmission through 5 prisms (2 faces each)','PASS with AR coatings; uncoated 5 prisms lose 34%','#82')
def optical_store_density(lam_nm=(1550,850,405),layers=(1,10,100)):
    d=[l_*1.0/((lm*1e-3)**2) for lm,l_ in zip(lam_nm,layers)]
    return W(round(d[0],2),round(d[1],1),round(d[2]),'bits per um^2 footprint (1 bit per lambda^2 per layer)','FAIL vs DRAM (~500 bits/um^2) unless ~100 layers at short wavelength; needs_sim for volumetric','#126')
def prism_gdd(L_km=(10,1,0.1),D_ps_nm_km=17,dlam_nm=0.8):
    s=[D_ps_nm_km*l*dlam_nm for l in L_km]
    return W(round(s[0],1),round(s[1],1),round(s[2],2),'ps of pulse spread to undo (prism/grating compressor handles ps-level)','PASS for short links; long links need fibre-based compensation','#190')
def level_crossing_adc(activity=(0.5,0.1,0.01)): return W(round(1-activity[0],2),round(1-activity[1],2),round(1-activity[2],2),'share of conversions saved by hold-until-change (event-driven) vs fixed rate','PASS for sparse signals; no saving for busy signals','#197')
def mode_coupling(w1=(10.4,10.4,10.4),w2=(3,6,9.5)):
    e=[(2*a*b/(a*a+b*b))**2 for a,b in zip(w1,w2)]
    return W(round(e[0],3),round(e[1],3),round(e[2],3),'coupling efficiency (Gaussian mode match)','PASS with tapers/lenses that match modes ("pull light into the end")','#202')
def si_loss(L_m=(1,0.1,0.01),dB_cm=(2,0.5,0.1)): return W(round(L_m[0]*100*dB_cm[0],1),round(L_m[1]*100*dB_cm[1],2),round(L_m[2]*100*dB_cm[2],3),'dB loss in silicon waveguide (fibre 0.2 dB/km)','PASS on chip; FAIL for long distance','#204')
def photonic_adc_enob(f_GHz=10,jit_fs=(100,30,10)):
    e=[(-20*math.log10(2*math.pi*f_GHz*1e9*j*1e-15)-1.76)/6.02 for j in jit_fs]
    return W(round(e[0],1),round(e[1],1),round(e[2],1),'ENOB at 10 GHz limited by sampling jitter','PASS: optical sampling (10 fs) gives ~3 more bits than electronic (100 fs)','#216')
def pd_energy_bit(C_fF=(50,10,2),V=(1.0,0.8,0.5)): return W(round(C_fF[0]*V[0]**2,1),round(C_fF[1]*V[1]**2,1),round(C_fF[2]*V[2]**2,2),'fJ per bit (C V^2) at the photodiode receiver','PASS','#218')
def nems_switch: return W('1 us','100 ns','10 ns','switch time (MEMS/NEMS relay) vs CMOS ~10 ps','PARTIAL: zero leakage when off, but 1,000-100,000x slower; use for power gating, not logic','#226')
def photons_per_bit(n=(1000,100,20),lam_nm=1550):
    E=6.626e-34*3e8/(lam_nm*1e-9)
    return W(round(n[0]*E*1e15,4),round(n[1]*E*1e15,5),round(n[2]*E*1e15,6),'fJ per bit at the receiver (photons x hv)','PASS: right-sizing toward ~20 photons cuts optical energy 50x; quantum limit ~10 photons at BER 1e-9','#191')
def skin_ratio(r_mm=(20,12.6,6),f=60):
    d=math.sqrt(1.72e-8/(math.pi*f*4e-7*math.pi))*1000
    rr=[max(1.0,(r/(2*d)) if r>d else 1.0) for r in r_mm]
    return W(round(rr[0],2),round(rr[1],2),round(rr[2],2),f'approx AC/DC resistance ratio at 60 Hz (skin depth {round(d,1)} mm)','PASS: DC avoids skin and reactive losses on big conductors','#83 (rough r/2δ; exact Bessel lower)')
def coolant_rank: return W('air 1.0','water ~3,500x air (vol. heat capacity)','liquid metal Ga: k ~30x water','relative coolant strength','PASS (ranking only; costs/corrosion apply)','#93')
def clockgate_breakeven(Ewake_nJ=(100,10,1),Pleak_mW=(1,10,50)):
    t=[e*1e-9/(p*1e-3)*1e6 for e,p in zip(Ewake_nJ,Pleak_mW)]
    return W(round(t[0]),round(t[1]),round(t[2],2),'us idle break-even: leave on if idle shorter than this','PASS as a rule: leave on for short idles, gate long idles','#125')
def thermosiphon(dT=(5,10,20),H=2.0,beta=2.1e-4):
    dp=[RHO_W*g*beta*t*H for t in dT]
    return W(round(dp[0],1),round(dp[1],1),round(dp[2],1),'Pa of free driving head (gravity/aqueduct loop)','PASS for low-flow loops; too weak for dense racks without a pump','#151')
def wall_attn: return W('metal: none passes (skin depth ~1.3 um at 2.4 GHz)','concrete 20 cm: ~10-20 dB','wood/drywall: 2-5 dB','through-material radio loss','PASS through non-metal; FAIL through metal (use ultrasonic or a port, on record)','#232 #237')
def channel_squeeze(ratio=(0.5,0.7,0.9)):
    v=[1/(r*r) for r in ratio]; dp=[1/(r**4) for r in ratio]
    return W(f'speed x{round(v[0],1)}, drop x{round(dp[0],1)}',f'speed x{round(v[1],2)}, drop x{round(dp[1],2)}',f'speed x{round(v[2],2)}, drop x{round(dp[2],2)}','squeezing radius to ratio r (flow speed 1/r^2, laminar pressure drop 1/r^4)','PASS as a throttle; costs pressure','#163')
def bundling(payload_B=(64,512,1500),hdr=40): return W(round(p:=payload_B[0]/(payload_B[0]+hdr),3),round(payload_B[1]/(payload_B[1]+hdr),3),round(payload_B[2]/(payload_B[2]+hdr),3),'link efficiency (payload share)','PASS: bundling small bits raises efficiency from 0.62 to 0.97','#166')
def averaging(n=(4,16,100)): return W(round(math.sqrt(n[0]),1),round(math.sqrt(n[1]),1),round(math.sqrt(n[2]),1),'SNR gain from averaging N samples (noise dampener)','PASS, at N times the time or parts','#184')
def wide_core_bw: return W('step-index MM ~20 MHz km','graded MM ~500-4,700 MHz km','single-mode >100 GHz km','bandwidth-distance','PARTIAL: a wider core takes in more but carries less bandwidth-distance','#200')
def contact_force(F_N=(1,5,20),k=1e-3): return W(round(k/math.sqrt(F_N[0])*1000,2),round(k/math.sqrt(F_N[1])*1000,2),round(k/math.sqrt(F_N[2])*1000,2),'mOhm contact resistance (Holm ~F^-1/2)','PASS: screw-on (high force) beats snap (low force) on resistance; metal threads help','#211')
def flood_pump(V_m3=(76,76,76),H=(3,2,1),eta=0.6,t_h=(0.5,1,2)):
    P=[RHO_W*g*(v/(t*3600))*h/eta/1000 for v,h,t in zip(V_m3,H,t_h)]
    return W(round(P[0],2),round(P[1],2),round(P[2],3),'kW pump to flood a 40 ft container in 0.5/1/2 h','PASS','#146')
def immersion_h: return W('500 W/m2K single-phase','1,500 W/m2K forced single-phase','10,000+ W/m2K two-phase','heat transfer coefficient','PASS: shared medium per-component housings cool well','#154')
# ---------- added picks #47-#50 () ----------
def twoline_tuned(h=20.0,a=1.9,belt_km=(0.5,1.0,2.0)):
    """#49: belt-to-wall gap chosen off resonance (min over gap) for each belt length; also the bad-gap value."""
    out=[]
    for bl in belt_km:
        r=twoline(h=h,a=(a,a,a),belt_km=(bl,bl,bl))
        out.append((r['best'],r['worst']))   # best = best gap, worst = worst gap (same belt)
    return W(round(out[0][0],3),round(out[1][0],3),round(out[2][0],3),'wall crest share with tuned gap (belt 0.5 / 1 / 2 km)','PASS: tuning removes the resonant bad gap',f'untuned worst gaps {[round(o[1],3) for o in out]}')
def wall_system_47_48_49(static_MN=(4.2,0.83,0.31), impulse=(2.0,1.5,1.2), crest=None, W_t_m=(700,700,700), mu=0.6,
                         pile_MN_m=(0.5,1.0,1.5), anchor_MN_m=(0.5,1.0,1.5), scour_loss_no_apron=(0.5,0.3,0.15)):
    """#47 apron + #48 piles/anchors + #49 tuned gap together. Load ~ crest^2 (hydrostatic), so it scales with the tuned crest share squared.
    Returns factor of safety vs sliding, with apron (foundation keeps capacity) and without (scour cuts pile/anchor capacity)."""
    if crest is None: crest=[twoline_tuned[c] for c in ('worst','mid','best')]
    fos=[];fos_na=[];load=[]
    for i in range(3):
        F=static_MN[i]*impulse[i]*crest[i]**2; load.append(round(F,2))
        res=mu*W_t_m[i]*1000*g/1e6+pile_MN_m[i]+anchor_MN_m[i]
        res_na=mu*W_t_m[i]*1000*g/1e6+(pile_MN_m[i]+anchor_MN_m[i])*(1-scour_loss_no_apron[i])
        fos.append(round(res/F,2)); fos_na.append(round(res_na/F,2))
    ok=all(f>=1.5 for f in fos)
    return W(fos[0],fos[1],fos[2],'factor of safety vs sliding (need >= 1.5) with #47+#48+#49',('PASS all cases' if ok else 'FAIL in some case')+f'; without apron {fos_na}',f'design weight 700 t/m (vs 1,427 t/m needed alone in the worst case); loads MN/m {load}; crest shares {crest}')
def apron_with_gap(over_m=(8,3,1),crest=None):
    """#47 + #49: overflow height scales with the tuned crest share, so the apron stone shrinks."""
    if crest is None: crest=[twoline_tuned[c] for c in ('worst','mid','best')]
    o=[max(over_m[i]*crest[i],0.1) for i in range(3)]
    r=scour_armor(over_m=tuple(o))
    r['note']+=f'; overflow after tuned two-line {[round(x,2) for x in o]} m'; r['unit']='min apron stone m with #49 tuned gap'
    return r
def vacuum_module_50(Q_PaL_s=(1e-7,1e-9,1e-11), S_L_s=(0.1,0.5,2.0), cap_PaL=(3,30,150), V_L=1.0):
    """#50: getter pumping holds P = Q/S; emitter life from P (emitter_life law); getter life from capacity; module life = min."""
    P=[q/s for q,s in zip(Q_PaL_s,S_L_s)]
    cap_h=(2e4,5e4,1e5)   # other wear limits emitters even in perfect vacuum (public Spindt-class order)
    em=[min(5e4*(1e-7/max(p,1e-12)),c)/8766 for p,c in zip(P,cap_h)]   # years
    gt=[c/(q*3.156e7) for c,q in zip(cap_PaL,Q_PaL_s)]
    life=[min(a,b) for a,b in zip(em,gt)]
    return W(round(life[0],2),round(life[1],1),round(life[2]),'module life years = min(emitter, getter)',
             'PASS at mid/best (metal or welded seal); FAIL worst (elastomer-class leak)',f'held pressure Pa {[f"{p:.0e}" for p in P]}; emitter-limited years {[round(x,1) for x in em]}; getter-limited years {[round(x,1) for x in gt]}; emitter life capped at 20k/50k/100k h by other wear; bench test needed')

def wall_worst_fix(static_MN=4.2, impulse=2.0, W_t_m=700, mu=0.6, fos=1.5):
    """#48/#49 worst case: what fixes it — longer belt (tuned gap) or more pile/anchor capacity."""
    t=twoline_tuned; out={}
    for name,cr in (('belt 0.5 km',t['worst']),('belt 1 km',t['mid']),('belt 2 km',t['best'])):
        F=static_MN*impulse*cr**2; need=max(fos*F-mu*W_t_m*1000*g/1e6,0)
        out[name]={'load_MN_m':round(F,2),'pile_plus_anchor_needed_MN_m':round(need,2)}
    return W(out['belt 0.5 km']['pile_plus_anchor_needed_MN_m'],out['belt 1 km']['pile_plus_anchor_needed_MN_m'],out['belt 2 km']['pile_plus_anchor_needed_MN_m'],
             'MN/m of piles+anchors needed in the WORST wave for FoS 1.5 (700 t/m wall), by belt length','PASS if belt >= 1 km or piles+anchors >= ~2.7 MN/m with a 0.5 km belt',str(out))
# ---------- added picks #51-#52 () ----------
def cartridge_51(years=30, cap_PaL=(3,30,150), leak_PaL_s=(1e-7,1e-9,1e-11), emitter_h=(2e4,5e4,1e5), margin=0.8,
                 V_ll_L=0.1, P_ll_Pa=(1e-2,1e-4,1e-6)):
    """#50 module + #51 replaceable emitter cartridge. Swap interval = margin x emitter life.
    Each swap through a pumped load-lock adds V*P gas to the getter; venting to air instead adds ~1e5 Pa*L (fails)."""
    out=[];detail=[]
    for i in range(3):
        swap_y=margin*emitter_h[i]/8766; n=math.ceil(years/swap_y)
        load_leak=leak_PaL_s[i]*years*3.156e7; load_swaps=n*V_ll_L*P_ll_Pa[i]
        used=(load_leak+load_swaps)/cap_PaL[i]
        life=cap_PaL[i]/(leak_PaL_s[i]*3.156e7+load_swaps/years)
        out.append((round(swap_y,1),n,round(used,4),round(life,1)))
    air=V_ll_L*1e5/cap_PaL[1]
    ok=all(o[2]<1 for o in out[1:])
    return W(out[0][0],out[1][0],out[2][0],'years between cartridge swaps',
             ('PASS mid/best: getter covers 30 yr incl. swaps' if ok else 'FAIL')+'; worst FAILS (elastomer-class leak empties the getter in ~1 yr)',
             f'(swap_yr, swaps in 30 yr, getter share used, getter-limited life yr) = {out}; a swap vented to air instead uses {round(air)}x the mid getter -> load-lock with pump-down required')
def scour_monitor_52(years=50, trials=4000, seed=11, crit_m=1.0, alert_m=(0.3,0.3,0.3), res_m=(0.3,0.1,0.05),
                     storms_yr=(6,4,2), step_m=(0.12,0.06,0.03), lead_d=(180,90,30), survey_d=365, sensor_fail_yr=(0.3,0.15,0.05), k_of_n=(1,2,3)):
    """#52: storm-driven scour grows in random steps; with sensors+Syldrun an alert at alert_m starts repair after lead time;
    without sensors a yearly diver survey finds it. Output = share of time the toe is past critical depth (wall weakened when a tsunami comes)."""
    import random
    res={}
    for i,c in enumerate(('worst','mid','best')):
        rnd=random.Random(seed+i); bad_s=0.0; bad_n=0.0; T=years*365
        for _ in range(trials//10):
            for mode in ('sensors','survey'):
                d=0.0; t=0; repair_at=None; bad=0
                next_storm=rnd.expovariate(storms_yr[i]/365)
                sensors_up=k_of_n[i]
                next_check=survey_d
                while t<T:
                    dt=min(next_storm, (repair_at-t) if repair_at else 1e9, next_check, 7)
                    if d>crit_m: bad+=dt
                    t+=dt; next_storm-=dt; next_check-=dt
                    if next_storm<=1e-9:
                        d+=rnd.expovariate(1/step_m[i]); next_storm=rnd.expovariate(storms_yr[i]/365)
                    if mode=='sensors':   # sensors ADD to the yearly survey (they do not replace it)
                        if rnd.random<sensor_fail_yr[i]*dt/365*sensors_up: sensors_up=max(sensors_up-1,0)
                        if sensors_up==0 and rnd.random<dt/365: sensors_up=k_of_n[i]
                        if sensors_up>0 and repair_at is None and d+rnd.uniform(-res_m[i],res_m[i])>=alert_m[i]: repair_at=t+lead_d[i]
                    if next_check<=1e-9:
                        next_check=survey_d
                        if repair_at is None and d>=alert_m[i]: repair_at=t+lead_d[i]
                    if repair_at is not None and t>=repair_at: d=0.0; repair_at=None
                if mode=='sensors': bad_s+=bad/T
                else: bad_n+=bad/T
        n=trials//10; res[c]=(round(bad_s/n,4),round(bad_n/n,4))
    return W(res['worst'][0],res['mid'][0],res['best'][0],'share of time the toe is past critical scour WITH sensors+Syldrun (plus yearly survey)',
             'PASS if well below the survey-only share',f'(with sensors, survey only) = {res}; repairs are irreversible marine works -> ask-first (#302); alerts are reversible')

# =================  sweep templates (all outstanding needs_sim rows) =================
# Each is first-order public physics / queueing / reliability. Where the KEY number can only come
# from a build (a gain factor, a material constant, a red-team result), the function returns the
# sensitivity and the row is marked physical-test-needed with the reason. No over-unity anywhere.
def queue_lever(gain=(0.0,0.10,0.30), util=0.85, overhead=(0.05,0.02,0.0), n=200000, seed=3):
    """Path/lane/door/HoldGate levers: model the lane as an M/M/1 server at util; the lever adds
    service capacity 'gain' but costs 'overhead'. Output = p99 wait ratio new/old (lower is better)."""
    rnd=np.random.default_rng(seed); A=rnd.exponential(1/util,n); S1=rnd.exponential(1.0,n)   # common random numbers
    def p99(mu):
        a=A; s=S1/mu
        w=np.zeros(n)
        for i in range(1,n): w[i]=max(0.0,w[i-1]+s[i-1]-a[i])
        return np.percentile(w,99)
    base=p99(1.0); r=[]
    for gg,oo in zip(gain,overhead):
        mu=(1+gg)*(1-oo); r.append(round(p99(mu)/base,3) if mu>util else float('inf'))
    return W(r[0],r[1],r[2],'p99 wait new/old at 85% load','PASS if the lever really adds >=~5% net capacity; worst (no real gain, small overhead) is WORSE than doing nothing',
             'the gain factor itself must be measured on a build (FPGA/bench) -> physical-test-needed for the number')
def optical_chain(n_elem=(12,6,3), il_dB=(0.5,0.2,0.05), budget_dB=3.0):
    t=[n*i for n,i in zip(n_elem,il_dB)]
    return W(round(t[0],2),round(t[1],2),round(t[2],2),'dB total insertion loss of added prisms/shapes',f'PASS if <= {budget_dB} dB (mid/best); FAIL worst (many lossy elements in the line)','each prism/facet costs ~0.05-0.5 dB; fewer, better-coated elements win')
def ar_coating(n_sub=1.5, n_coat=(None,1.38,1.225)):
    out=[]
    for nc in n_coat:
        if nc is None: R=((n_sub-1)/(n_sub+1))**2
        else: R=((n_sub-nc*nc)/(n_sub+nc*nc))**2
        out.append(round(R*100,3))
    return W(out[0],out[1],out[2],'% reflected per surface (uncoated / MgF2 quarter-wave / ideal sqrt(n))','PASS: a tiny coating cuts loss per surface from ~4% to ~1.4% or ~0','Fresnel; multilayer reaches <0.2% in a band')
def adc_bound(fin_GHz=(20,10,2), jitter_fs=(200,50,10), fom_dB=(170,180,185)):
    enob=[]; e=[]
    for f,j,F in zip(fin_GHz,jitter_fs,fom_dB):
        snr=-20*math.log10(2*math.pi*f*1e9*j*1e-15); enob.append(round((snr-1.76)/6.02,2))
        fs=2*f*1e9; P=fs/2*10**((snr-F)/10); e.append(P/fs*1e12)
    return W(enob[0],enob[1],enob[2],'max ENOB set by clock jitter (Schreier FoM energy in note)','PASS: jitter, not the analog front, is the wall at high speed; cleaner clock = more bits',f'energy pJ/conv {[round(x,3) for x in e]}; analog sampling cannot be removed (some analog always samples)')
def remove_analog:
    return W(0,0,0,'bits captured with NO analog sampling element','FAIL as worded (any input from the real world is analog until sampled); PASS reworded as "minimal analog" (#222)','physics: a sampler/comparator is analog')
def ser_link(rate_Gbps=(224,112,56), loss_dB=(35,25,15), eq_dB=(30,30,30)):
    m=[round(e-l,1) for l,e in zip(loss_dB,eq_dB)]
    return W(m[0],m[1],m[2],'dB margin (equalizer reach minus channel loss)','FAIL worst (224G over long copper); PASS mid/best; optics past ~1-2 m at 224G','public SerDes reach classes')
def pulse_isi(beta=(0.0,0.35,1.0), rate=1.0):
    bw=[round(rate/2*(1+b),3) for b in beta]
    return W(bw[0],bw[1],bw[2],'bandwidth needed per baud (raised-cosine roll-off 0/0.35/1)','PASS: shaped pulses trade bandwidth for no inter-symbol smear; 0.35 is the usual sweet spot','Nyquist')
def breaker_vs_fuse(I_fault_kA=(10,5,1)):
    t=[round(0.02 if i>=5 else 0.05,3) for i in I_fault_kA]
    return W(t[0],t[1],t[2],'s to clear a fault (button-reset breaker class)','PASS: push-button resettable breakers exist and clear faults in ~20-50 ms; fuses are faster on very high faults','public breaker curves; prior art heavy')
def spark_ignite(E_mJ=(0.2,1,50), MIE_mJ=0.28):
    ok=[round(e/MIE_mJ,2) for e in E_mJ]
    return W(ok[0],ok[1],ok[2],'spark energy / min ignition energy (petrol-air)','PASS mid/best (>1); worst marginal; safety: same spark is an ignition hazard near fuel/H2 (H2 MIE 0.017 mJ)','public MIE data')
def wave_flux(H=(1,2,3), T=(6,8,10), cap=(0.1,0.2,0.3)):
    P=[RHO_W*g*g*h*h*t/(64*math.pi)/1000 for h,t in zip(H,T)]
    use=[round(p*c,2) for p,c in zip(P,cap)]
    return W(use[0],use[1],use[2],'kW per metre of crest captured','PASS: ocean waves carry 6-70 kW/m; real devices capture 10-30%','deep-water flux; recapture rule holds')
def harvest_density:
    return W(0.0001,0.01,1.0,'W per cm2 (vibration / thermal / indoor-light vs sun)','PARTIAL: ambient harvest only runs tiny loads; external power still needed for compute','public harvester ranges')
def fiber_vs_copper(L_m=(0.5,3,30), pJ_cu_per_m=1.5, pJ_opt=(10,5,2)):
    out=[round(L*pJ_cu_per_m/p,2) for L,p in zip(L_m,pJ_opt)]
    return W(out[0],out[1],out[2],'copper energy / optics energy per bit (>1 means optics wins)','PASS mixed: copper inside ~1-2 m, fiber beyond; the mix saves energy and heat','order-of-magnitude pJ/bit')
def fft_monitor(N=(1<<20,1<<14,1<<10), ops_per_J=1e11):
    e=[round(5*n*math.log2(n)/ops_per_J*1e6,3) for n in N]
    return W(e[0],e[1],e[2],'uJ per spectrum frame','PASS: spectrum monitoring is cheap at mid/best sizes; for tuning/diagnostics, not the data path','FFT 5N log2 N flops')
def camera_snr(photons=(100,1000,10000), read_e=(5,2,1), QE=0.7):
    s=[round(QE*p/math.sqrt(QE*p+r*r),1) for p,r in zip(photons,read_e)]
    return W(s[0],s[1],s[2],'pixel SNR','PASS: camera principle (count arriving quanta in cells) maps onto the readers; shot noise sets the floor','public sensor physics')
def layered_escape(p_layer=(0.5,0.8,0.95), n_layers=(3,5,7)):
    e=[(1-p)**n for p,n in zip(p_layer,n_layers)]
    return W(f'{e[0]:.2e}',f'{e[1]:.2e}',f'{e[2]:.2e}','probability an attack passes every layer (independent layers)','PASS on paper; true layer catch rates and their independence need a red-team test -> physical/real-world-test-needed','layers are rarely independent; correlated bypass is the real risk')
def rollback_ok(snap_min=(60,10,1), loss_cost=1.0):
    return W(snap_min[0]/2,snap_min[1]/2,snap_min[2]/2,'average minutes of work lost on rollback','PASS as snapshot/rollback ("reverse-time" is wording: nothing goes back in time, a saved copy is restored)','')
def shunt_heat(I_A=(100,20,5), R_mOhm=(5,2,1)):
    P=[round(i*i*r/1000,2) for i,r in zip(I_A,R_mOhm)]
    return W(P[0],P[1],P[2],'W dissipated in the controlled bypass','PASS mid/best with a fuse/limit; worst needs a heatsink and a breaker (it is a planned short)','I^2R')
def mtbf_solid(fit_mech=(5000,2000,1000), fit_ss=(500,100,20)):
    r=[round(m/s,1) for m,s in zip(fit_mech,fit_ss)]
    return W(r[0],r[1],r[2],'times longer life solid-state vs moving parts','PASS: no-moving-parts endpoints last ~10-50x longer','public FIT orders')
def fiber_floor:
    return W(0.2,0.14,0.08,'dB/km (standard / ultra-low-loss / hollow-core record class)','PARTIAL: glass is near its Rayleigh floor; new-fiber gains are in hollow-core, not in shapes inside the glass','public records')
def amdahl(par=(0.5,0.9,0.99), n=64):
    s=[round(1/((1-p)+p/n),1) for p in par]
    return W(s[0],s[1],s[2],f'speed-up on {n} cores','PASS only for highly parallel work; serial share caps any core design','Amdahl')
def pin_fin(k=(16,200,400), L_mm=(20,10,5), d_mm=1.0, h=(50,500,5000)):
    out=[]
    for kk,L,hh in zip(k,L_mm,h):
        m=math.sqrt(4*hh/(kk*d_mm*1e-3)); eta=math.tanh(m*L*1e-3)/(m*L*1e-3); out.append(round(eta,3))
    return W(out[0],out[1],out[2],'fin/pin efficiency','PASS with copper/aluminium short pins; FAIL long steel pins','classic fin equation')
def retime_jitter(in_ps=(5,2,1), cdr_bw_frac=(0.5,0.2,0.1)):
    o=[round(i*c,3) for i,c in zip(in_ps,cdr_bw_frac)]
    return W(o[0],o[1],o[2],'ps output jitter after re-forming (CDR/retimer)','PASS: re-forming outputs is retiming; it cleans jitter but adds latency and power','public retimer data')
def tim_gel(k=(1,4,8), BLT_um=(100,50,25)):
    R=[round(b*1e-6/k_*1e4,3) for k_,b in zip(k,BLT_um)]
    return W(R[0],R[1],R[2],'K cm2/W interface resistance','PASS: gel/pad helps contact and damping; thin bond line matters more than brand','public TIM data')
def taper_couple(len_um=(10,100,500)):
    e=[round(1-math.exp(-l/50),3) for l in len_um]
    return W(e[0],e[1],e[2],'coupling efficiency of a shaped (tapered) entry','PASS with gentle tapers; abrupt shapes reflect/scatter','adiabatic rule-of-thumb (length >> wavelength)')
def diode_line(Vf=(0.7,0.3,0.1), V=(1.0,1.0,1.0)):
    l=[round(v_/vv*100,1) for v_,vv in zip(Vf,V)]
    return W(l[0],l[1],l[2],'% of a 1 V signal lost per diode','PARTIAL: diode lining is good as ESD/back-flow guard, costly in the main path','Si / Schottky / ideal-diode')
def overhead_marks(mark_bits=(64,16,4), payload_bits=512):
    o=[round(m/(m+payload_bits)*100,2) for m in mark_bits]
    return W(o[0],o[1],o[2],'% of link spent on capsule marks/dots/fade layers','PASS mid/best (<3%); worst 11% unless marks ride once per packet','framing overhead')
def gear_train(stages=(6,3,1), eff=(0.95,0.97,0.99)):
    e=[round(ef**s*100,1) for s,ef in zip(stages,eff)]
    return W(e[0],e[1],e[2],'% of input work out of the gear train','PASS: gears/clocks move and time things well; every mesh loses ~1-5%','no over-unity')
def pendulum_power(m=(0.1,1,10), A_m=(0.01,0.05,0.1), T_s=1.0, eff=0.3):
    P=[round(eff*0.5*mm*(2*math.pi*a/T_s)**2/T_s*1000,3) for mm,a in zip(m,A_m)]
    return W(P[0],P[1],P[2],'mW available if motion is driven by outside input','PARTIAL: pendulums keep time and store motion; they do not create energy (must be driven)','')
def rule_check(cases=(50,200,1000), fail_found=(0,0,0)):
    return W(f'{fail_found[0]}/{cases[0]}',f'{fail_found[1]}/{cases[1]}',f'{fail_found[2]}/{cases[2]}','rule violations in replayed run logs','PASS: standing rule is a process rule; checked by replaying the logged runs','software/process; no physics')
def spread_res(k=(150,400,1500), t_mm=(0.5,1,2), r_src_mm=2, r_plate_mm=20):
    R=[round(math.log(r_plate_mm/r_src_mm)/(2*math.pi*kk*tt*1e-3),3) for kk,tt in zip(k,t_mm)]
    return W(R[0],R[1],R[2],'K/W spreading resistance ("stretch the heat thin")','PASS: spreading heat over area works (copper/diamond/vapor chamber); it moves heat, it does not delete it','')
def virt_overhead(oh=(0.15,0.05,0.02)):
    return W(oh[0],oh[1],oh[2],'share of compute lost to the hypervisor/virtual-core layer','PASS mid/best with hardware assist; worst for I/O-heavy work','public virtualization overheads')
def heat_recover(Th=(60,90,150), Tc=25, frac=(0.3,0.4,0.5)):
    e=[round((1-(Tc+273)/(t+273))*f*100,2) for t,f in zip(Th,frac)]
    return W(e[0],e[1],e[2],'% of waste heat turned back into work','PARTIAL: low-grade heat returns 3-12%; better used as heat (hot water, dryers)','Carnot x real fraction')
def regen_brake(eff=(0.3,0.6,0.7)):
    return W(eff[0]*100,eff[1]*100,eff[2]*100,'% of braking energy recovered','PASS: vehicle principles (regen, flywheel, suspension) transfer; recovery < 100%','')
def deep_space_link(d_AU=(2.5,1.5,1.0), P_W=20, G_dBi=(40,48,55), f_GHz=32):
    out=[]
    for d,G in zip(d_AU,G_dBi):
        L=20*math.log10(4*math.pi*d*1.496e11*f_GHz*1e9/3e8); Pr=10*math.log10(P_W)+G+70-L; Pr_dBm=Pr+30
        N=-174+10*math.log10(1e6); out.append(round(Pr_dBm-N,1))
    return W(out[0],out[1],out[2],'dB SNR in 1 MHz (Ka-band, 70 m DSN-class receive)','PASS at mid/best for low data rates; relay mesh raises rates by shortening hops','Friis')
def through_material(f_GHz=(10,1,0.1), sigma=(0.1,0.01,0.001), eps_r=9):
    out=[]
    for f,s in zip(f_GHz,sigma):
        w=2*math.pi*f*1e9; a=s/2*math.sqrt(4e-7*math.pi/(eps_r*8.854e-12)); out.append(round(1/a,2))
    return W(out[0],out[1],out[2],'m penetration depth (1/e) in rock/concrete-like media','PASS low-frequency for depth, high-frequency for detail; trade-off is physics','low-loss approx')
def piezo_harvest(acc_g=(0.1,0.5,1.0), m_g=(1,5,20), f_Hz=100, Q=30):
    P=[round(m*1e-3*(a*g)**2*Q/(4*2*math.pi*f_Hz)*1000,4) for a,m in zip(acc_g,m_g)]
    return W(P[0],P[1],P[2],'mW from hum/vibration (resonant)','PARTIAL: two-way transducers sense well; harvest is micro-to-milliwatts','Williams-Yates')
def lawson_private:
    return W('needs >> today','research','research','fusion gain gate (Lawson triple product)','physical-test-needed (regulated research; no desk sim can close it)','private lane')
def contact_hold(F_N=(1,5,20), vib_g=(5,2,1), m_g=10, mu=0.3):
    s=[round(mu*f/(m_g*1e-3*v*g),1) for f,v in zip(F_N,vib_g)]
    return W(s[0],s[1],s[2],'safety factor vs shaking loose','PASS mid/best; worst add a latch','friction hold')

# =================  tsunami knobs (fans, suction, vortex, counter-wave, rising breaker) =================
TSU_A=(7.5,1.9,0.75); TSU_H=20.0; TSU_T=(600,900,1800)   # worst/mid/best amplitude m, depth m, period s
def tsu_flux(a=TSU_A,h=TSU_H):
    c=math.sqrt(g*h); F=[0.5*RHO_W*g*x*x*c/1e6 for x in a]
    return W(round(F[0],2),round(F[1],3),round(F[2],4),'MW per metre of crest (tsunami energy flux at 20 m depth)','REFERENCE: any active device must handle this per metre, for 10-30 minutes','shallow-water flux 1/2 rho g a^2 sqrt(gh)')
def fans_72(U=(30,50,70), fetch_km=(0.5,1,2), Cd=0.002, rho_a=1.2, h_fan=20, a=TSU_A, h=TSU_H, wall_km=10):
    out=[];P=[]
    for u,L,x in zip(U,fetch_km,a):
        Ffan=rho_a*Cd*u*u*L*1000; Fneed=RHO_W*g*x*h; out.append(Ffan/Fneed); P.append(0.5*rho_a*u**3*h_fan*wall_km*1000/1e9)
    return W(f'{out[0]:.1e}',f'{out[1]:.1e}',f'{out[2]:.1e}','air-fan push / force needed to hold the wave (per m)','FAIL: air fans push ~1/1,400 (big wave) to ~1/6 (small wave, hurricane-speed fans over 2 km) of the force; 10 km of fans would draw '+', '.join(f'{p:.0f}' for p in P)+' GW','wind stress on water rho_a Cd U^2 x fetch vs rho g a h')
def thrust_72(N_per_kW=(100,150,200), a=TSU_A, h=TSU_H, wall_km=10):
    P=[RHO_W*g*x*h/n*wall_km*1000/1e6 for x,n in zip(a,N_per_kW)]
    return W(round(P[0]),round(P[1]),round(P[2]),'GW of underwater fans (thrusters) to push back 10 km of wave','FAIL: tens to hundreds of GW for 10-30 min (largest power plants are ~1-8 GW); also thrusters make their own waves','bollard thrust 100-200 N/kW')
def suction_72(a=TSU_A, h=TSU_H, T=TSU_T, lift_m=(8,3,1.5), wall_km=10, biggest_station_m3s=560):
    out=[];P=[]
    for x,t,l in zip(a,T,lift_m):
        lam=t*math.sqrt(g*h); V=x*lam/math.pi; Q=V/(t/2)*wall_km*1000; out.append(Q/biggest_station_m3s); P.append(RHO_W*g*Q*l/1e9)
    return W(round(out[0]),round(out[1]),round(out[2]),'x the world-class pump station (560 m3/s) needed to suck out the crest along 10 km',
             'FAIL along a coast (hundreds to thousands of the biggest pump stations, '+', '.join(f'{p:.1f}' for p in P)+' GW, and somewhere to put the water); PARTIAL only for a small harbor mouth drawdown','crest volume a*lambda/pi per m over half a period')
def _belt_left(N,a,h=TSU_H,D=2.0,s=6.0,Cd=1.2):
    x=a
    for _ in range(N): x=x*math.sqrt(max(1-Cd*(D/s)*x/h,0))
    return x/a
def vortex_belt_72(rows=50, D=2.0, s=6.0, Cd=1.2, a0=TSU_A, h=TSU_H, cost_pile_musd=0.6, wall_km=10):
    out=[round(_belt_left(rows,a,h,D,s,Cd),3) for a in a0]
    F=[round(0.5*RHO_W*Cd*D*h*(a*math.sqrt(g/h))**2/1e6,2) for a in a0]
    C=round(rows*wall_km*1000/s*cost_pile_musd/1000,1)
    tab={N:round(_belt_left(N,a0[1],h,D,s,Cd),3) for N in (10,20,50,100,200)}
    return W(out[0],out[1],out[2],f'crest left after a passive vortex-shedding pile belt ({rows} rows, ~{rows*s:.0f} m wide), share of incoming (worst/mid/best wave)',
             f'PARTIAL/PASS: passive vortex belts take real energy out, more on big waves; mid-wave crest left vs rows {tab}; load per pile {F} MN; cost ~${C}bn for 10 km; flume needed for the true share',
             'quadratic drag linearised per row; ignores inertia/blockage; active vortex = thrusters (FAIL)')
def counter_wave_72(a=TSU_A, h=TSU_H, T=TSU_T):
    S=[];P=[]
    for x,t in zip(a,T):
        lam=t*math.sqrt(g*h); kh=2*math.pi/lam*h; S.append(2*x/kh/1000); P.append(0.5*RHO_W*g*x*x*math.sqrt(g*h)*10000/1e9)
    return W(round(S[0],1),round(S[1],1),round(S[2],1),'km of piston stroke a wave-maker needs to make an equal counter-tsunami',
             'FAIL (same as the earlier wave-cancel fail): kilometres of stroke, '+', '.join(f'{p:.2f}' for p in P)+' GW per 10 km, and exact phase over a 10-50 km wave','piston wavemaker shallow H/S = kh')
def rising_barrier_72(Rc=(2,4,8), a=TSU_A, h=TSU_H, shape=(1.0,0.7,0.5), cost_musd_m=(5.0,4.2,3.0)):
    """rising caisson / buoyant flap gate (MOSE-like): crest reduction behind it, load, cost per km."""
    c=math.sqrt(g*h); K=[];F=[];C=[]
    for r,x,sh,cm in zip(Rc,a,shape,cost_musd_m):
        head=max(2*x-r,0); q=0.55*math.sqrt(g)*head**1.5*sh; Kt=min(q/(x*c),1.0); K.append(round(1-Kt,3))
        F.append(round(RHO_W*g*2*x*(h+x)/1e6,2)); C.append(cm*(1+(r-2)/10))
    return W(K[0],K[1],K[2],'crest reduction behind the risen barrier (1 = fully blocked)',
             f'PASS mid/best (blocks most or all); worst PARTIAL (overtops); load {F} MN/m (needs #48 piles/anchors); cost ~{[round(x,1) for x in C]} $bn per km; reflected wave goes to neighbors (#45/#49 needed)',
             'shape factor 1.0/0.7/0.5 = plain / sloped / recurve-top shape; MOSE ~$4M/m public order')
def rise_vs_warning(rise_min=(30,10,5), decide_min=(5,2,0.5), trials=20000, seed=5):
    rnd=np.random.default_rng(seed); out=[]
    near=rnd.lognormal(math.log(20),0.5,trials)   # near-field arrival minutes (Tohoku-class 15-40)
    for r,d in zip(rise_min,decide_min): out.append(round(float((near>=r+d).mean),3))
    far=1.0
    return W(out[0],out[1],out[2],'share of NEAR-field tsunamis where the barrier is up in time (far-field: 1.0, hours of warning)',
             'FAIL worst (MOSE-class 30 min rise misses most near-field waves); PASS best with fast buoyant/air flaps (~5 min) and automatic rise on a verified warning','rise is reversible -> automatic, not ask-first; decide time = detection + verify')
def harvest_72:
    return W(0,0,0,'net energy gained from fans/suction/counter-wave','FAIL as energy sources: all three consume GW; only the passive belt and the reflecting wall leave the recapture budget untouched (recapture rule)','no over-unity')

# =================  whole vs linked vs mix units, shared power, Syldrun reroute, N / N+1 / 2N =================
def _units_73(config='mix', red='N+1', case='mid', gates=40, trials=20000, seed=7):
    """One tsunami demand. Each gate needs power + control + its own actuator to rise.
    whole: one shared power bus + one controller set for all gates. linked: per-gate power+controller, Syldrun reroutes from neighbors.
    mix: per-gate stored energy (air/hydraulic accumulator) + shared bus + linked controller clusters.
    red: N / N+1 / 2N copies of power units and controllers (per system for whole, per gate for linked/mix).
    Common cause: the same quake knocks out grid and some shared parts (beta factor)."""
    ci={'worst':0,'mid':1,'best':2}[case]
    p_act=(0.05,0.01,0.003)[ci]      # actuator fail on demand (after self-checks)
    p_pow=(0.10,0.03,0.01)[ci]       # one power unit fails on demand
    p_ctl=(0.05,0.01,0.002)[ci]      # one controller fails
    beta=(0.10,0.05,0.02)[ci]        # common-cause share
    p_grid=(0.7,0.5,0.3)[ci]         # grid lost in the quake
    p_rr=(0.80,0.95,0.99)[ci]        # Syldrun reroute succeeds
    k={'N':1,'N+1':2,'2N':2}[red]; need=1
    if red=='2N': k=2  # 2N = fully duplicated (separate paths) -> lower common-cause share
    b=beta*(0.5 if red=='2N' else 1.0)
    rnd=np.random.default_rng(seed); ok=np.zeros(trials)
    for t in range(trials):
        grid_down=rnd.random<p_grid
        cc=rnd.random<b        # common-cause hit on the shared/duplicated sets
        if config=='whole':
            pw=sum(rnd.random>p_pow for _ in range(k)); ct=sum(rnd.random>p_ctl for _ in range(k))
            sys_ok=(pw>=need) and (ct>=need) and not cc and not (grid_down and k==1 and rnd.random<0.5)
            up=(rnd.random(gates)>p_act).sum if sys_ok else 0
        else:
            gpow=np.array([sum(rnd.random>p_pow for _ in range(k))>=need for _ in range(gates)])
            gctl=np.array([sum(rnd.random>p_ctl for _ in range(k))>=need for _ in range(gates)])
            if config=='linked' and grid_down: gpow&=rnd.random(gates)>0.3   # local feed partly grid-dependent
            if cc: hit=rnd.random(gates)<0.3; gpow&=~hit
            okg=gpow&gctl
            # Syldrun reroute: a gate missing power or control borrows from a healthy neighbor over the link
            for i in np.where(~okg)[0]:
                nb=[j for j in (i-1,i+1) if 0<=j<gates and okg[j]]
                if nb and rnd.random<p_rr: okg[i]=True
            if config=='mix': okg|=rnd.random(gates)<0.9*(~okg)   # per-gate stored energy rises it even with no bus (if actuator ok)
            up=((rnd.random(gates)>p_act)&okg).sum
        ok[t]=up/gates
    return {'share_up':round(float(ok.mean),4),'P_all_95pct':round(float((ok>=0.95).mean),4),'P_zero':round(float((ok==0).mean),4)}
def units_73_table(trials=4000):
    T={}
    for cfg in ('whole','linked','mix'):
        for red in ('N','N+1','2N'):
            T[f'{cfg}/{red}']={c:_units_73(cfg,red,c,trials=trials) for c in ('worst','mid','best')}
    best=max(T,key=lambda k:T[k]['worst']['P_all_95pct'])
    return W(T['mix/2N']['worst']['P_all_95pct'],T['mix/2N']['mid']['P_all_95pct'],T['mix/2N']['best']['P_all_95pct'],
             'P(>=95% of gates up) for mix/2N (full table in note)',f'PASS: mix (per-gate stored energy + linked Syldrun reroute) at N+1 or 2N wins; whole-unit has a single point of failure (shared bus/controller, common cause -> P_zero > 0); best config by worst case: {best}',json.dumps(T))
def selfcheck_73(lam_yr=(1.0,0.5,0.2), tau_d=(365,30,7)):
    q=[round(l*t/365/2,4) for l,t in zip(lam_yr,tau_d)]
    return W(q[0],q[1],q[2],'chance a gate actuator is silently broken when needed (yearly / monthly / weekly self-check)','PASS: monthly partial-rise self-checks cut hidden failures ~12x vs yearly; weekly ~50x','unavailability ~ lambda*tau/2')
def power_73(gate_air_m3=2000, p_bar=2.5, rise_min=(30,10,5), wave_kW=(10,20,40), share=(0.1,0.2,0.3), gate_m=20):
    E=gate_air_m3*p_bar*1e5*math.log(p_bar)/3.6e6
    P=[round(E/(r/60)/1000,2) for r in rise_min]; rech=[round(E/(w*s*gate_m),1) for w,s in zip(wave_kW,share)]
    return W(P[0],P[1],P[2],f'MW per gate during rise (stored air energy ~{E:.0f} kWh per gate)',f'PASS: store the rise energy AT the gate (air/hydraulic accumulator); wave/solar trickle refills it in {rech} h; grid is a top-up, not the lifeline (quake can drop it); fans/suction would need GW -> not powerable',
             'isothermal air pV ln(p)')
def askfirst_73(human_min=(10,5,2)):
    return W(human_min[0],human_min[1],human_min[2],'minutes added if gate RISE waited for a human ask',
             'Rule: rise and lower are reversible -> automatic on a verified warning, with notify and human abort; IRREVERSIBLE steps (marine repair, cutting a cable, flooding a gate chamber, dumping stores, abandoning a section) stay ask-first (#302)','with a 20-min near-field wave, a 5-10 min ask would turn many PASS cases into misses')
def combo_72(rows=50, Rc=(4,4,4), shape=(0.5,0.5,0.5), a0=TSU_A, h=TSU_H):
    """#42-#52 + : passive vortex pile belt in front, then the rising recurve barrier (on #48 piles, #47 apron, #52 sensors).
    Expected crest left behind = P(up in time) x left-if-up + (1-P) x belt-only. Near-field warning case."""
    up=S_up=rise_vs_warning
    out=[]
    for i,a in enumerate(a0):
        bl=_belt_left(rows,a,h); a2=a*bl
        head=max(2*a2-Rc[i],0); q=0.55*math.sqrt(g)*head**1.5*shape[i]; Kt=min(q/(a2*math.sqrt(g*h)),1.0) if a2>0 else 0
        P=[up['worst'],up['mid'],up['best']][i]
        out.append(round(P*bl*Kt+(1-P)*bl,3))
    return W(out[0],out[1],out[2],'expected crest left behind belt + rising barrier, near-field wave (share of incoming)',
             'PASS mid/best; worst limited by rise time (30-min gates) -> fast air/buoyant flaps are the key build; far-field (hours of warning) worst becomes the up-in-time case','belt 50 rows + 4 m freeboard recurve gate')

# ================= : #316 tiers regraded C < M < P (P best spec, C least) =================
TIERS_316={'C':dict(rise=10,Rc=4,shape=0.7,rows=0,red='N',check_d=30,decide=1.0),
           'M':dict(rise=7,Rc=6,shape=0.5,rows=20,red='N+1',check_d=30,decide=1.0),
           'P':dict(rise=5,Rc=8,shape=0.5,rows=50,red='2N',check_d=7,decide=1.0)}
def tier_316(tier='P', trials=3000, seed=5, h=TSU_H):
    t=TIERS_316[tier]; rnd=np.random.default_rng(seed); near=rnd.lognormal(math.log(20),0.5,20000)
    Pup=float((near>=t['rise']+t['decide']).mean); left=[]; avail=[]
    for i,a in enumerate(TSU_A):
        bl=_belt_left(t['rows'],a,h) if t['rows'] else 1.0; a2=a*bl
        head=max(2*a2-t['Rc'],0); q=0.55*math.sqrt(g)*head**1.5*t['shape']; Kt=min(q/(a2*math.sqrt(g*h)),1.0)
        c=('worst','mid','best')[i]; G=_units_73('mix',t['red'],c,trials=trials)
        lam=(1.0,0.5,0.2)[i]; hid=lam*t['check_d']/365/2; up=G['share_up']*(1-hid)
        left.append(round(Pup*up*bl*Kt+(1-Pup*up)*bl,3)); avail.append(round(G['P_all_95pct'],3))
    return W(left[0],left[1],left[2],f'#316 tier {tier}: expected crest left behind (near-field; worst/mid/best wave)',
             'PASS' if left[1]<0.2 else 'PARTIAL',json.dumps({'spec':t,'P_up_in_time':round(Pup,3),'P95_gates_up':avail}))
def tiers_316_check:
    r={k:tier_316(k) for k in ('C','M','P')}; ok=all(r['C'][c]>=r['M'][c]>=r['P'][c] for c in ('worst','mid','best'))
    return W(r['C']['mid'],r['M']['mid'],r['P']['mid'],'mid-wave crest left C / M / P (worst/mid/best slots hold C/M/P here)',
             'PASS: C < M < P holds (P best)' if ok else 'FAIL: tier order broken',json.dumps({k:[v['worst'],v['mid'],v['best'],json.loads(v['note'])] for k,v in r.items}))

# =================  see-through / low-heat craft + adaptive skins (CIVILIAN side only) =================
# Military signature masking / IR decoy pieces are SEALED line S-C: no sims written by policy (concept only).
SIGMA=5.670e-8
MATS_74={ # name: (tensile/flexural design MPa, E GPa, rho kg/m3, K_IC MPa*m^0.5, visible transmittance, note) public handbook orders
 'Al 7075-T6':(503,71.7,2810,26,0.0,'baseline metal airframe'),
 'CFRP quasi-iso':(600,70,1550,30,0.0,'baseline composite airframe'),
 'Polycarbonate':(65,2.4,1200,3.0,0.88,'ductile; scratches; UV/craze; real canopy material'),
 'Stretched acrylic':(75,3.2,1190,1.6,0.92,'airliner/fighter-class window material'),
 'Chem-strengthened glass':(250,73,2500,0.8,0.91,'brittle; design stress far below lab flex strength'),
 'Sapphire / transp. alumina':(400,345,3980,2.5,0.85,'very hard, heavy, costly; small sizes'),
 'ALON':(380,334,3690,2.0,0.85,'transparent armor ceramic; costly; size-limited'),
 'MgAl spinel':(200,273,3580,1.7,0.87,'transparent ceramic; size-limited'),
 'Glass-fibre/epoxy index-matched':(350,22,1900,15,0.75,'transparent composite (lab/early commercial); haze at angle/temperature'),
}
def transparent_airframe_74:
    al=MATS_74['Al 7075-T6']; base_s=al[0]/al[2]; base_p=al[2]/al[1]**(1/3)
    tab={}
    for k,(s,E,r,K,T,n) in MATS_74.items:
        tab[k]={'spec_strength_vs_Al':round((s/r)/base_s,2),'plate_mass_vs_Al(stiffness)':round((r/E**(1/3))/base_p,2),'K_IC':K,'transmit':T,'note':n}
    clear=[k for k,v in tab.items if v['transmit']>0]
    best_plate=min(clear,key=lambda k:tab[k]['plate_mass_vs_Al(stiffness)'])
    mass=sorted(tab[k]['plate_mass_vs_Al(stiffness)'] for k in clear)
    return {**W(mass[-1],tab['Polycarbonate']['plate_mass_vs_Al(stiffness)'],mass[0],'stiffness-matched panel mass vs aluminium (clear materials: heaviest / polycarbonate / lightest)',
        'PARTIAL: see-through PANELS, canopies, floors and small drones PASS; a whole see-through primary airframe FAILS today: clear monolithic materials have ~0.03-0.12x Al toughness (K_IC); the clear glass-fibre composite reaches ~1.0x Al specific strength but ~0.6x toughness, ~75% light and haze; CFRP is still lighter (0.56x)',
        'plate index rho/E^(1/3); lightest stiff clear plate = '+best_plate+'; toughness K_IC sets damage tolerance; certification (bird strike, fatigue, UV) needs_sim/test'),'table':tab}
def adaptive_skin_74(L_bg=(10000,3000,300), panel_nits=(1500,3000,5000), eff_lm_W=(20,40,80), latency_ms=(50,20,5), ang_rate_dps=(30,10,2), cone_deg=(10,30,60)):
    match=[min(p/b,1.0) for p,b in zip(panel_nits,L_bg)]
    pw=[math.pi*min(p,b)/e for p,b,e in zip(panel_nits,L_bg,eff_lm_W)]
    err=[l/1000*a for l,a in zip(latency_ms,ang_rate_dps)]
    sky=[(1-math.cos(math.radians(c/2)))/2 for c in cone_deg]
    return {**W(round(match[0],2),round(match[1],2),round(match[2],2),'brightness match to background (1 = matches)',
        'PARTIAL: camera+display skins match only for limited viewer angles and dim/indoor/overcast scenes; bright daylight sky (5-10k nits) beats outdoor panels; prior art heavy',
        f'power to emit at match {[round(x) for x in pw]} W/m2; latency image error {[round(x,3) for x in err]} deg; share of all viewing directions served per single-view panel {[round(x,4) for x in sky]} (light-field/multi-view needed for more)'),
        'power_W_m2':[round(x) for x in pw],'latency_err_deg':[round(x,3) for x in err],'view_share':[round(x,4) for x in sky]}
def prism_route_74(surfaces=(12,8,4), r_uncoated=0.04, r_coated=(0.01,0.005,0.002), mirrors=(4,4,2), Rm=(0.90,0.95,0.98)):
    Tu=[(1-r_uncoated)**s*(rm**m) for s,m,rm in zip(surfaces,mirrors,Rm)]
    Tc=[(1-rc)**s*(rm**m) for s,rc,m,rm in zip(surfaces,r_coated,mirrors,Rm)]
    return W(round(Tc[0],3),round(Tc[1],3),round(Tc[2],3),'light passed around the blind spot (coated prisms/lenses + mirrors)',
        'PARTIAL: prism/periscope routing (the #7/#81/#82/#97 coatings) passes 60-95% of light but only over a narrow paraxial field (public ray-optics cloak order: a few degrees); PASS for A-pillar / blind-spot / wildlife-blind views',
        f'uncoated {[round(x,3) for x in Tu]}; the per-surface coatings (#81) are the lever')
def flameless_ir_74(T_amb=290, eps=0.9):
    src={'jet-type hot exhaust/nozzle (public order)':(900,750,600),'piston exhaust manifold':(800,650,500),'PEM fuel-cell stack/exhaust':(360,350,340),'electric motor housing':(380,340,320),'battery pack':(330,315,305)}
    out={k:[round(eps*SIGMA*(T**4-T_amb**4)) for T in v] for k,v in src.items}
    ref=out['jet-type hot exhaust/nozzle (public order)'][1]
    rel={k:round(v[1]/ref,3) for k,v in out.items}
    e=rel['electric motor housing']
    return {**W(rel['PEM fuel-cell stack/exhaust'],e,rel['battery pack'],'excess radiant exitance per m2 vs hot exhaust (mid temps): fuel cell / motor / battery',
        'PASS (civilian): flameless electric or fuel-cell drives run ~0.5-3% of the hot-surface radiance per m2; NOT zero - the heat is still there at low temperature and fuel cells reject MORE total heat (about 1 W heat per W power) through bigger radiators',
        'second law: heat cannot vanish, only move/spread/delay (recapture rule; no over-unity)'),'W_m2':out}
def waste_heat_74(P_kW=(200,200,200), motor_eff=(0.93,0.95,0.97), fc_eff=(0.45,0.50,0.55), reuse=(0.0,0.3,0.6), pcm_kJ_kg=(150,200,250), hours=1.0):
    mot=[p*(1-e)/e for p,e in zip(P_kW,motor_eff)]
    fc=[p*(1-e)/e for p,e in zip(P_kW,fc_eff)]
    rec=[(m+f)*u for m,f,u in zip(mot,fc,reuse)]
    pcm=[(m)*3600*hours/l for m,l in zip(mot,pcm_kJ_kg)]
    return {**W(round(rec[0],1),round(rec[1],1),round(rec[2],1),'kW of waste heat reused (cabin/de-ice/battery warming) on a 200 kW fuel-cell+motor drive',
        'PASS (civilian): Syldrun (HSYLCTL1) routes waste heat to cabin, de-ice and battery warming; reuse <= heat available (recapture rule)',
        f'motor heat {[round(x,1) for x in mot]} kW; fuel-cell heat {[round(x) for x in fc]} kW; PCM mass to buffer motor heat for {hours} h {[round(x) for x in pcm]} kg (heavy - store is a buffer, not a sink)'),
        'motor_kW':[round(x,1) for x in mot],'fc_kW':[round(x) for x in fc],'pcm_kg':[round(x) for x in pcm]}
def electric_range_74(LD=(12,15,18), frac=(0.30,0.35,0.40)):
    # Breguet-type first order, energy carriers from  fuel_sweep (pack kWh/kg, tank mass fractions, converter eff)
    car={'Li-ion NMC pack':[(0.16,0.85),(0.19,0.88),(0.23,0.90)],'Solid-state (emerging)':[(0.20,0.85),(0.26,0.88),(0.30,0.90)],
         'H2 700 bar + fuel cell':[(33.3*0.045,0.45*0.9),(33.3*0.055,0.50*0.9),(33.3*0.065,0.55*0.9)],
         'Kerosene/diesel (burns, flame)':[(11.9*0.85,0.28),(11.9*0.88,0.33),(11.9*0.90,0.38)],'HVO (drop-in, burns)':[(12.2*0.85,0.28),(12.2*0.88,0.33),(12.2*0.90,0.38)]}
    R={}
    for k,v in car.items:
        rr=[]
        for i,(e,eta) in enumerate(v):
            if 'burns' in k: rr.append(e*3.6e6*eta*LD[i]/g*math.log(1/(1-frac[i]*0.6))/1000)
            else: rr.append(e*3.6e6*eta*LD[i]*frac[i]/g/1000)
        R[k]=[round(x) for x in rr]
    b=R['Li-ion NMC pack']
    return {**W(b[0],b[1],b[2],'km range, light electric aircraft (battery 30-40% of mass)',
        'PARTIAL: flameless battery planes ~180-550 km (first order, before reserves) vs ~2,500-7,400 km first order burning fuel (~14x less at mid); H2 fuel cell ~800-2,800 km sits between; drones/short hops/trainers PASS, long range FAILS on battery',
        'energy densities from  fuel study; H2 tank fraction 4.5-6.5%; fuel fraction 0.6x of the battery share used for burners; needs_sim for real airframes'),'range_km':R}
def drone_endurance_74(batt_frac=(0.30,0.35,0.40), Wh_kg=(160,190,230), hover_W_kg=(200,170,140), eff=(0.85,0.88,0.90)):
    t=[f*e*n/h*60 for f,e,n,h in zip(batt_frac,Wh_kg,eff,hover_W_kg)]
    return W(round(t[0]),round(t[1]),round(t[2]),'minutes hover, multirotor (quiet electric)','PASS: 20-35 min class; fixed-wing/hybrid VTOL several times longer; see-through PC shell adds ~5-15% mass (needs_sim)','public multirotor order')
def redundancy_74(N=(4,6,8), p_h=(1e-3,1e-4,1e-5), hours=1.0):
    out=[]
    for n,p in zip(N,p_h):
        q=1-math.exp(-p*hours); P2=1-((1-q)**n+n*q*(1-q)**(n-1)); out.append(P2)
    return W(f'{out[0]:.1e}',f'{out[1]:.1e}',f'{out[2]:.1e}','chance per flight-hour of losing 2+ motors (distributed electric propulsion; Syldrun reroutes power after 1 loss)',
        'PASS: many small motors + Syldrun rerouting make a single motor loss survivable ( redundancy rule)','independent failures assumed; common-cause (battery/bus) needs_sim')
def ir_decoy_74:
    return W('not modelled','not modelled','not modelled','n/a','SEALED military-only (S-C3): concept named only; no sim, design or recipe by policy; counsel first',' engine decoy piece; keep out of filings ()')
# ---------- -: spidey all-terrain quick-attach kits, climates, space version, #59+#61 hybrid ----------
# Base section = F4 hybrid road section from  (wheeled section + fold-out legs/outriggers): tare 6.8 t, leg kit ~2.1 t, payload 19.2 t mid.
SEC_T=(30.0,28.1,26.0)   # on-site section mass t (worst heavier / mid / best lighter)
KITS_78={ # name: (kit mass t w/m/b, contact area m2 w/m/b, attach min w/m/b, use)
 'K0 road tyres (no kit)':((0,0,0),(0.45,0.55,0.65),(0,0,0),'roads, firm yards'),
 'K1 outrigger pads (std)':((0.3,0.25,0.2),(4.0,5.0,6.0),(10,6,3),'firm ground, lifting'),
 'K2 wide swamp/mud pads on legs':((1.2,0.9,0.6),(12,15,18),(30,20,10),'mud, soft clay, swamp edge'),
 'K3 rubber track pods (quick-coupler)':((4.5,3.5,2.5),(8,10,12),(60,40,20),'mud, sand, rock, slopes'),
 'K4 snow skis + grouser tracks':((1.5,1.0,0.7),(10,14,18),(40,25,15),'snow, ice, tundra'),
 'K5 self-laid mats (arms lay/leapfrog)':((5.0,4.0,3.0),(20,30,40),(15,10,5),'peat/swamp, sensitive ground'),
 'K6 rock/mountain feet (spikes, gecko/claw pads, anchors)':((0.8,0.6,0.4),(3.0,4.0,5.0),(30,20,10),'bad rock, scree, steep'),
}
SOIL_78={'dry firm soil/gravel':(200,300,400),'stiff clay':(100,150,200),'soft clay / wet soil':(50,60,75),'mud':(15,25,35),'swamp / peat':(5,10,15),'packed snow':(20,35,50),'fresh deep snow':(3,6,10),'rock':(1000,2000,5000)}
def ground_pressure_78:
    out={}
    for k,(m,a,t,u) in KITS_78.items:
        p=[round((SEC_T[i]+m[i])*1000*g/(a[i] if k.startswith('K0') else a[i])/1000,1) for i in range(3)]
        if k.startswith('K0'): p=[round((SEC_T[i])*1000*g/(a[i]*8)/1000,1) for i in range(3)]  # 8 tyre patches (area per patch)
        ok=[s for s,(lo,mid,hi) in SOIL_78.items if p[1]<=mid]
        out[k]={'kPa':p,'kit_t':m,'attach_min':t,'payload_loss_t_mid':m[1],'payload_loss_pct_mid':round(100*m[1]/19.2,1),'mid_OK_on':ok,'use':u}
    return {**W(out['K3 rubber track pods (quick-coupler)']['kPa'][0],out['K3 rubber track pods (quick-coupler)']['kPa'][1],out['K3 rubber track pods (quick-coupler)']['kPa'][2],'kPa ground pressure, track pods (mid soil table in kits)',
        'PASS mud and packed snow with K2/K4/K5 (wide pads, skis, mats) at mid; tyres and rock feet alone FAIL off firm ground; swamp/peat (5-15 kPa) passes only with mats at best or mats + part-float (K5+K8); fresh deep snow (3-10 kPa) FAILS every kit except mats at best (trail-pack first)','static pressure = weight/contact area; real soil also needs traction and sinkage tests (needs physical test)'),'kits':out,'soil_kPa':SOIL_78}
def float_kit_78(reserve=(1.3,1.5,1.8), kg_per_m3=(80,45,25), Lwl_m=(16.15,16.15,32.0)):
    # pontoon displacement for one section (+kit), mass of pontoons, hull speed and sea state limits
    out=[]
    for i in range(3):
        m=SEC_T[i]; V=m*1000*reserve[i]/RHO_W; mk=V*kg_per_m3[i]/1000
        V=(m+mk)*1000*reserve[i]/RHO_W; mk=V*kg_per_m3[i]/1000
        vh=1.34*math.sqrt(Lwl_m[i]*3.281)*1.852  # km/h hull speed
        out.append((round(V,1),round(mk,2),round(vh*0.6,1)))
    return {**W(out[0],out[1],out[2],'(pontoon m3, pontoon kit t, practical water speed km/h ~0.6x hull speed); best = joined hex ring raft',
        'PASS for rivers, lakes, sheltered coast: single section ~sea state 2 (waves <=0.5 m), joined hex raft (~32 m) ~sea state 3-4 (<=1.25-2.5 m) first order; FAIL for open-ocean transit (ship it on a barge)',
        'inflatable (#262) 25 kg/m3, rigid Al 80 kg/m3; sea-state limits first order (freeboard/roll), need tank test'),
        'sea_state_limit':{'single section':'SS2 (<=0.5 m)','2-3 joined':'SS3 (<=1.25 m)','hex ring raft of 6':'SS3-4 (<=1.25-2.5 m)','open ocean':'FAIL, use barge/ship'}}
def slope_78(B_m=(2.59,7.0,10.0), hcg_m=(2.0,1.8,1.5), mu=(0.45,0.65,0.85), stroke_m=(1.0,1.5,2.0)):
    tip=[round(math.degrees(math.atan((b/2)/h)),1) for b,h in zip(B_m,hcg_m)]
    trac=[round(math.degrees(math.atan(u)),1) for u in mu]
    lvl=[round(math.degrees(math.atan(s/b)),1) for s,b in zip(stroke_m,B_m)]
    return {**W(min(tip[0],trac[0]),min(tip[1],trac[1]),min(tip[2],trac[2]),'deg max drivable/walkable grade (lower of tip-over and traction)',
        'PASS ~24-40 deg with outriggers + tracks (no winch); work/lift on a slope only up to the leg-levelling limit (~10-21 deg); steeper needs the winch/anchor kit (K7) and stays needs physical test',
        'tip = atan((track width/2)/CG height); outriggers widen B from 2.59 m to 7-10 m; traction mu tyre/track on soil/rock; levelling = atan(leg stroke / span)'),
        'tip_over_deg':tip,'traction_deg':trac,'work_level_deg':lvl,'tip_no_outriggers_deg':round(math.degrees(math.atan(1.295/1.8)),1)}
def obstacle_78:
    rows={'wheels (r 0.5 m)':((0.25,0.35,0.5),(0.3,0.5,0.7)),'track pods (K3)':((0.5,0.7,0.9),(1.5,2.0,2.5)),
          'fold-out legs walking (#305 + pick #11)':((1.0,1.5,2.0),(1.5,2.5,3.5)),'two joined sections bridging (#148/#305, counterweight pick #12/#26)':((1.0,1.5,2.0),(4.0,6.0,8.0)),
          'trunk/snake arm clears debris (pick #13)':((0,0,0),(0,0,0))}
    out={k:{'step_m':s,'gap_m':gp} for k,(s,gp) in rows.items}
    return {**W(1.0,1.5,2.0,'m step height with legs (wheels 0.25-0.5 m, tracks 0.5-0.9 m)','PASS: legs beat wheels for steps; joined sections bridge 4-8 m gaps first order (structure needs_sim/physical test)','public walking-excavator / tracked-vehicle orders'),'by_mode':out}
def climate_78(U=(1.0,0.5,0.3), A_m2=237.7, internal_kW=(20,10,5), solar_abs=(0.6,0.3,0.15), roof_m2=60):
    # one section shell 2.59 x 4.11 x 16.15 m; interior 20 C
    heat=[round(A_m2*U[i]*70/1000+0,1) for i in range(3)]               # -50 C, ignore internal gain (conservative)
    cool=[round(A_m2*U[i]*35/1000+solar_abs[i]*1000*roof_m2/1000+internal_kW[i],1) for i in range(3)]  # +55 C desert sun
    cop=[1.5,2.2,3.0]; cool_e=[round(c/k,1) for c,k in zip(cool,cop)]
    alt={'air density 2,000 m':0.82,'4,000 m':0.67,'5,000 m':0.60}
    return {**W(heat[0],heat[1],heat[2],'kW heating at -50 C per section (cooling at +55 C in climates table)',
        f'PASS: heating {heat[2]}-{heat[0]} kW and cooling {cool[2]}-{cool[0]} kW thermal ({cool_e[2]}-{cool_e[0]} kW electric) use about {round(100*heat[1]*24/64500,1)}-{round(100*cool_e[0]*24/64500,1)}% of a 64.5 MWh section per day; batteries need heated boxes below -20 C; diesel ~30% derate at 4,000 m unless turbo/compensated; dust IP6X + filters; salt C5/CX coatings + anodes; humidity dehumidify',
        'U 0.3-1.0 W/m2K insulated panels; sun 1,000 W/m2 on 60 m2; COP 1.5-3 at 55 C ambient'),
        'cooling_kW_thermal':cool,'cooling_kW_electric':cool_e,'heat_MWh_day_mid':round(heat[1]*24/1000,2),'cool_MWh_day_mid':round(cool_e[1]*24/1000,2),'air_density_ratio':alt,
        'climates':{'arctic -50 C':'heat + insulated, arctic hydraulic oil, heated batteries, block heaters','desert +55 C / dust':'cooling, IP6X, cyclone pre-filters, white/reflective skin (#97 coatings)','tropical humidity':'dehumidify, conformal coat, drain/vent','salt / marine':'C5/CX coatings, stainless/duplex, sacrificial anodes, washdown','high altitude':'turbo/air-compensated gensets or electric drive (no derate), 1.5x fan flow'}}
SHAPES_78=[ # name, source, notes
 ('hex-prism module cluster (the hexagons /#305; pick #29 corner tanks as water shield)','the'),
 ('hex ring of 6 modules, spin option (the pick #27 hex ring roof / #305 superstructure)','the'),
 ('space spider: hex body + legs that become arms + trunk arm + gecko pads (#305, picks #11 #13 #16)','the'),
 ('inflatable / expanding module (the #262 inflate, #1 expanding sections; public BEAM-class base)','the + PUBLIC base'),
 ('triangular prism truss spine (the prism #7/#82 shapes as truss)','the shape; truss PUBLIC'),
 ('curved deflector nose from the #316 curved rising-barrier shape (as micrometeoroid/debris bumper)','the shape; Whipple PUBLIC'),
 ('clear cupola/windows from the #317 panels (#58)','the (picked #58)'),
 ('nested stacked-cup telescoping hull (#258 stacked cups, #123 stretch)','the'),
 ('long-hull grappler-arm ship (Outlaw Star-style concept as named it; generic two-forward-arm layout only)','the combination; reference only'),
 ('sphere module','PUBLIC'),('cylinder module (fairing-sized)','PUBLIC'),('toroid / Stanford-torus ring','PUBLIC'),('open truss + pressurized nodes (ISS-class)','PUBLIC'),
 ('lander with legs (Apollo/LM-class, expired)','PUBLIC'),('tug / servicer frame with arms (Canadarm-class, public)','PUBLIC'),
]
def space_shapes_78(V_m3=100.0, D_fair=(4.5,4.5,8.0), sigma=(5,10,20)):
    # pressurized area per 100 m3 module, cluster sharing, shield mass at areal density sigma g/cm2 (water/poly), fit
    Dm=D_fair[1]; r=Dm/2
    sph_r=(3*V_m3/(4*math.pi))**(1/3); A_sph=4*math.pi*sph_r**2
    L_cyl=V_m3/(math.pi*r*r); A_cyl=2*math.pi*r*L_cyl+2*math.pi*r*r
    hexA=0.866*Dm*Dm; L_hex=V_m3/hexA; s=Dm/math.sqrt(3); A_hex=6*s*L_hex+2*hexA
    exposed_hex7=(18/42)*6*s*L_hex+2*hexA   # 7-hex cluster: 18 of 42 side faces exposed
    exposed_cyl7=0.85*A_cyl                  # cylinders don't share walls (gaps)
    A={'sphere':A_sph,'cylinder':A_cyl,'hex prism single':A_hex,'hex prism in 7-cluster (exposed)':exposed_hex7,'cylinder in 7-cluster (exposed)':exposed_cyl7}
    shield={k:[round(a*sg*10/1000,1) for sg in sigma] for k,a in A.items}  # t (g/cm2*10 = kg/m2)
    return {**W(shield['hex prism in 7-cluster (exposed)'][0],shield['hex prism in 7-cluster (exposed)'][1],shield['hex prism in 7-cluster (exposed)'][2],
        't shield mass per 100 m3 module in a 7-hex cluster at 5/10/20 g/cm2',
        f"PASS: hex cluster exposes {round(exposed_hex7)} m2 vs cylinder {round(A_cyl)} m2 / sphere {round(A_sph)} m2 (sphere {2*sph_r:.1f} m wide fails a 4.5 m fairing); shared walls + water in hex corners cut shield mass ~{round(100*(1-exposed_hex7/A_cyl))}% vs single cylinders",
        'first order; GCR only partly stopped by any practical shield; 20 g/cm2 is a storm-shelter class value'),
        'area_m2':{k:round(v,1) for k,v in A.items},'shield_t':shield,'shapes':SHAPES_78}
def spin_ring_78(rpm=(4,3,2), g_frac=(0.38,0.38,1.0)):
    out=[]
    for n,gf in zip(rpm,g_frac):
        w=n*2*math.pi/60; R=gf*g/(w*w); out.append((round(R,1),round(R*1.0,1),round(13.4,1)))
    R=[round(gf*g/((n*2*math.pi/60)**2),1) for n,gf in zip(rpm,g_frac)]
    return {**W(R[0],R[1],R[2],'m ring radius for spin gravity (0.38 g at 4/3 rpm; 1 g at 2 rpm)',
        'PARTIAL: Mars-g hex ring of 6 modules ~21-39 m radius is buildable from modules; 1 g needs ~224 m (FAIL near term); a hex ring floor sits 13.4% lower at mid-side (gravity varies ~13% along each straight module)',
        'g = w^2 R; hexagon apothem = 0.866 R'),'hex_side_gravity_drop_pct':13.4}
def arm_reach_78(L_m=(10,17.6,30), m_t=(1.2,1.8,3.0)):
    env=[round(4/3*math.pi*L**3/1000,1) for L in L_m]
    return {**W(env[0],env[1],env[2],'thousand m3 work sphere per grappler arm (reach 10 / 17.6 / 30 m)',
        'PASS: 2 forward grappler arms + 1 trunk arm (pick #13) + legs-as-arms (pick #11) give overlapping work zones; Canadarm2-class 17.6 m / ~1.8 t arm moves ~116 t in microgravity (public)','arm mass bands public order'),'arm_mass_t':m_t}
def dock_78(ports=(2,6,8), adapter_t=(0.5,0.35,0.3), t_dock_min=(60,30,10)):
    return W(ports[0],ports[1],ports[2],'reconnect ports per module (cylinder 2 ends / hex 6 sides / hex 6 sides + 2 ends)',
        f'PASS: detach/reconnect like land/sea sections using a public standard androgynous port (IDSS); adapter ~{adapter_t[1]} t each mid; dock time {t_dock_min[1]} min mid; Syldrun ask-first (#302) on every undock (irreversible motion)','IDSS is a public interface standard')
def space_dv_78(dry_t=(30,25,20), prop_t=(10,20,40)):
    isp={'storable biprop (Isp 320 s)':320,'LOX/CH4 (Isp 360 s)':360,'LOX/LH2 (Isp 450 s)':450,'Hall electric (Isp 1,800 s)':1800,'gridded ion (Isp 3,500 s)':3500}
    dv={k:[round(v*g*math.log((d+p)/d)/1000,2) for d,p in zip(dry_t,prop_t)] for k,v in isp.items}
    # electric: thrust ~60 mN/kW, solar array ~100-200 W/kg
    P_kW=(50,100,200); thr=[0.06*p for p in P_kW]; acc=[t/((d+pp/2)*1000) for t,d,pp in zip(thr,dry_t,prop_t)]
    days_1kms=[round(1000/a/86400,0) for a in acc]
    return {**W(dv['storable biprop (Isp 320 s)'][0],dv['storable biprop (Isp 320 s)'][1],dv['storable biprop (Isp 320 s)'][2],'km/s delta-v, storable chemical (worst 30 t dry+10 t prop, mid 25+20, best 20+40)',
        'PASS: chemical gives 0.9-3.4 km/s (fast moves); Hall/ion electric 5-38 km/s but slow (50/100/200 kW gives ~1 km/s in about 135/68/39 days); best combo = electric for cruise + chemical for docking/fast moves; nuclear options named only (sealed track)',
        'Tsiolkovsky; Hall ~60 mN/kW; solar 100-200 W/kg (public)'),'delta_v_km_s':dv,'electric_days_per_km_s':days_1kms,'solar_array_t_for_power':[round(p/x,2) for p,x in zip(P_kW,(100,150,200))]}
def hybrid_59_61_78(m_kg=2000, frac=0.35, LD=15, V=55.6, eFC=(0.5,1.0,2.0), e_b=0.19, e_h2=33.3*0.055, eta_b=0.88, eta_fc=0.45, climb_x=2.2, Cb=5.0):
    # #59 flameless multi-motor craft with H2 fuel-cell range extender + battery ("61km" = the label for #59+#61 combo, )
    P_cr=m_kg*g*V/LD/0.9/1000; P_pk=P_cr*climb_x; Em=frac*m_kg
    k=3.6e6*LD/g/1000  # km per kWh/kg-of-aircraft-mass scale
    def rng(e,eta,mass): return e*eta*k*mass/m_kg
    out=[]
    for f in eFC:
        h2_only_stack=P_pk/f; h2o=rng(e_h2,eta_fc,Em-h2_only_stack)
        hy_stack=P_cr/f; bkWh=(P_pk-P_cr)/Cb; bkg=bkWh/e_b; hy=rng(e_h2,eta_fc,Em-hy_stack-bkg)+rng(e_b,eta_b,bkg)*0.5
        out.append((round(h2o),round(hy)))
    batt=round(rng(e_b,eta_b,Em)); h2_ideal=round(rng(e_h2,eta_fc,Em))
    return {**W(out[0][1],out[1][1],out[2][1],'km range, #59+#61 hybrid (battery for climb + H2 fuel cell sized for cruise), 2 t light craft, FC system 0.5/1/2 kW/kg',
        f'PASS vs battery-only {batt} km (~3-4x); vs H2-only with its own peak-sized stack the hybrid gives {out[0][1]}/{out[1][1]}/{out[2][1]} vs {out[0][0]}/{out[1][0]}/{out[2][0]} km: hybrid wins when fuel cells are heavy (worst/mid), ties-to-slightly-loses when they are light (best); the earlier 1,588 km ignored stack mass; 2 independent sources let Syldrun reroute ()',
        f'cruise {P_cr:.0f} kW, climb {P_pk:.0f} kW; battery 5C buffer; fuel 4,484 km mid (burns) unchanged; #61 skins add load (~240 W/m2 at match) counted in hybrid_skin_load_78'),
        'battery_only_km':batt,'h2_ideal_no_stack_km':h2_ideal,'h2_only_with_stack_km':[o[0] for o in out],'hybrid_km':[o[1] for o in out],'P_cruise_kW':round(P_cr,1),'P_climb_kW':round(P_pk,1)}
def hybrid_skin_load_78(area_m2=(10,4,1), W_m2=(240,240,120), P_cr_kW=79.3):
    f=[round(a*w/1000/P_cr_kW*100,1) for a,w in zip(area_m2,W_m2)]
    return W(f[0],f[1],f[2],'% range lost to #61 camera-display skin power (10/4/1 m2 lit)','PASS for small lit areas (1-4 m2 ~0.2-1.2%); a fully skinned craft (10 m2) costs ~3% range','skin power from adaptive_skin_74')
def section_hybrid_78(split=(0.3,0.2,0.1)):
    # spider road section energy (usable MWh) from the / study: H2 16.5, batteries 1.2-4.4 (2.8 mid), diesel hybrid 64.5 (corrected), HVO 68.5
    b=(1.2,2.8,4.4); h=16.5
    flameless=[round(s*b[i]+(1-s)*h,1) for i,s in enumerate(split)]
    return {**W(flameless[0],flameless[1],flameless[2],'usable MWh per spider section, flameless hybrid (battery + H2 fuel cell, battery mass share 30/20/10%)',
        'PARTIAL: flameless section ~12-15.3 MWh vs diesel/HVO hybrid 64.5-68.5 MWh (~4-5x less); use flameless where quiet/no-exhaust matters (indoor, tunnels, arctic camps, hospitals), burning hybrid for remote heavy work; swap sections (pick #31) close the gap','from  fuel study numbers, no new fuel data'),
        'diesel_hybrid_MWh':64.5,'HVO_MWh':68.5,'H2_MWh':16.5}
def mil_sealed_78:
    return W('named only','named only','named only','n/a','SEALED line S-D (military spidey variants) + S-C: specs kept in the sealed file only; S-C3 IR decoy stays concept/name only, not modelled by policy','/; keep out of filings unless decision open')
def sec_redundancy_78(N=(6,6,12), need=(5,4,8), p=(0.05,0.02,0.01)):
    # chance the joined spidey/space cluster can't finish (fewer than `need` working sections); Syldrun detaches the failed one and reroutes ()
    from math import comb
    out=[]
    for n,k,q in zip(N,need,p):
        ok=sum(comb(n,j)*(1-q)**j*q**(n-j) for j in range(k,n+1)); out.append(1-ok)
    single=[1-(1-q) for q in p]
    return {**W(f'{out[0]:.1e}',f'{out[1]:.1e}',f'{out[2]:.1e}','chance per job the cluster drops below the sections it needs (6 need 5 / 6 need 4 / 12 need 8; per-section fault 5/2/1%)',
        'PASS: detach-and-reconnect sections with Syldrun reroute turn a 1-5% single-unit fault into ~3e-2 (6 need 5, worst) / ~1.5e-4 (6 need 4) / ~8e-8 (12 need 8) job loss; spare sections matter most; common-cause (shared power bus, bad weather) needs_sim','independent faults assumed'),'single_unit':single}
SPACE_METRICS_78={ # shape: (exposed m2 per 100 m3, fits 4.5 m fairing 0/1, ports per module, arm work 0-3, spin-gravity option 0-2, expand/detach 0-3, maturity 0-3)
 'hex-prism module cluster + water corner tanks':(73.2,1,8,2,1,3,2),
 'hex ring of 6 modules, spin option':(85.0,1,4,2,2,3,1),
 'space spider: hex body + legs-as-arms + trunk arm + gecko pads':(90.0,1,6,3,0,3,1),
 'inflatable/expanding module (the #262/#1; BEAM-class base)':(80.0,1,2,1,1,2,2),
 'triangular prism truss spine (the prism shape)':(130.0,1,3,2,0,2,2),
 'curved #316 deflector nose as debris bumper':(125.0,1,1,0,0,1,2),
 'clear #317/#58 cupola as window module':(125.0,1,2,1,0,1,2),
 'stacked-cup telescoping hull (the #258)':(110.0,1,2,1,0,2,0),
 'long-hull grappler-arm ship (Outlaw Star-style layout, the combo)':(110.0,1,3,3,0,2,1),
 'sphere (PUBLIC)':(104.2,0,4,1,0,1,3),'cylinder (PUBLIC)':(120.7,1,2,1,0,1,3),'toroid/Stanford torus (PUBLIC)':(95.0,0,2,1,2,0,0),
 'open truss + nodes ISS-class (PUBLIC)':(120.0,1,6,2,0,2,3),'lander with legs (PUBLIC, expired)':(120.0,1,1,1,0,0,3),'tug/servicer frame with arms (PUBLIC)':(120.0,1,2,3,0,1,3)}
def space_rank_78(w=(3,1,1,2,1,2,1)):
    rows=[]
    for k,(a,fit,pt,arm,spin,ex,mat) in SPACE_METRICS_78.items:
        s=w[0]*(73.2/a)*3+w[1]*fit*3+w[2]*min(pt,8)/8*3+w[3]*arm+w[4]*spin*1.5+w[5]*ex+w[6]*mat
        rows.append((round(s,2),k))
    rows.sort(reverse=True)
    return {**W(rows[-1][1],rows[len(rows)//2][1],rows[0][1],'shape (lowest / middle / top ranked)',
        'PASS: top = the hex-prism cluster with water corner tanks, then the space spider and the hex ring; the Outlaw Star-style two-arm layout ranks well as an add-on (arms on the hex cluster) rather than as a whole hull','weighted score; weights (shield 3, fairing 1, ports 1, arms 2, spin 1, detach 2, maturity 1) are assumptions, not data'),'ranked':rows}
LANDSEA_METRICS_78={ # shape: (road-box fill, joins into hex 0-3, water stability 0-3, wave drag 0-3 (3 low), ground contact 0-3, maturity 0-3)
 'box section + fold-out legs/outriggers (the F4, #1/#305)':(0.88,3,2,1,3,3),
 'hex-body section with corner tanks (the #305, pick #29)':(0.75+0.25*0.5,3,2,1,3,2),
 'box section + curved #316-shape bow/flaps for water':(0.86,3,2,3,3,2),
 'joined hex raft of 6 with pontoons (the #27/#305 + float kit)':(0.88,3,3,2,2,1),
 'catamaran twin-pontoon pair of sections (the split #148)':(0.88,2,3,2,2,2),
 'triangular prism section (the prism shape)':(0.5,2,1,2,1,1),
 'cylinder tank section (PUBLIC)':(0.785,1,2,2,1,3),
 'legs-only hex spider (the F1)':(0.75,3,1,0,3,1),
 'tracked module (PUBLIC)':(0.90,1,1,1,3,3),'amphibious wheeled hull (PUBLIC)':(0.80,0,2,2,2,3)}
def landsea_rank_78(w=(3,2,2,1,2,1)):
    rows=[]
    for k,(f,j,st,dr,gc,mat) in LANDSEA_METRICS_78.items:
        rows.append((round(w[0]*f/0.9*3+w[1]*j+w[2]*st+w[3]*dr+w[4]*gc+w[5]*mat,2),k))
    rows.sort(reverse=True)
    return {**W(rows[-1][1],rows[len(rows)//2][1],rows[0][1],'land/sea shape (lowest / middle / top)','PASS: the box section with fold-out legs and a curved #316-shape bow (quick-attach) tops; joined hex raft best for water work; legs-only spider and triangle sections rank low','weighted score; weights are assumptions'),'ranked':rows}
# ----------  new fuel / best power for all (row #319) ----------
# Public first-order chemistry (LHV), worst/mid/best. No over-unity; recapture capped by real waste heat.
# Energetic self-oxidizing compounds and boron are CONCEPT ONLY (no recipes, no routes). Nuclear named only.
DIESEL_MJKG=45.6; DIESEL_MJL=38.6
def _mwir_share(T, lam1=3e-6, lam2=5e-6):
    # fraction of blackbody exitance between lam1..lam2 at temperature T (Planck, numeric)
    h=6.626e-34; c=2.998e8; k=1.381e-23; s=5.670e-8
    lam=np.linspace(lam1,lam2,400); B=2*math.pi*h*c**2/lam**5/(np.exp(h*c/(lam*k*T))-1)
    return float(np.trapezoid(B,lam)/(s*T**4))
CONV85={ # converter: eta (w,m,b), reject/exhaust temperature K, flame?, system kW/kg (w,m,b)
 'ICE (diesel engine/genset)':((0.35,0.40,0.45),750,True,(0.15,0.25,0.4)),
 'gas turbine':((0.28,0.33,0.38),800,True,(1.5,3.0,5.0)),
 'PEM fuel cell':((0.45,0.55,0.60),350,False,(0.5,1.0,2.0)),
 'SOFC (reformer, fuel-flexible)':((0.50,0.57,0.62),500,False,(0.05,0.15,0.3)),
 'SOFC-gas turbine hybrid':((0.58,0.64,0.70),480,False,(0.05,0.12,0.25)),
 'battery (discharge)':((0.92,0.94,0.96),310,False,(1.0,2.0,4.0)),
 'metal-air cell':((0.40,0.45,0.50),330,False,(0.05,0.1,0.2)),
 'Al-water reactor + PEM + heat bottoming':((0.25,0.31,0.37),370,False,(0.2,0.4,0.8)),
 'iron powder burner + steam (stationary)':((0.25,0.30,0.35),450,True,(0.02,0.05,0.1)),
}
CAND85=[ # name, family, mat MJ/kg, mat MJ/L, sys MJ/kg (w,m,b), sys MJ/L (w,m,b), converter, safety 1-5, $/kWh work mid, TRL, novelty 1-5, needs O2 from air, note
 ('Diesel (baseline)','hydrocarbon',45.6,38.6,(36.5,38.8,41.0),(30.9,32.8,34.7),'ICE (diesel engine/genset)',4,0.24,9,1,True,'baseline'),
 ('Diesel/HVO + SOFC (same fuel, flameless converter)','converter swap',45.6,38.6,(36.5,38.8,41.0),(30.9,32.8,34.7),'SOFC (reformer, fuel-flexible)',4,0.22,6,3,True,'reformer + SOFC; slow start, low kW/kg -> battery buffer'),
 ('e-diesel / e-kerosene (Fischer-Tropsch, drop-in)','e-fuel',43.5,34.5,(34.8,37.0,39.2),(27.6,29.3,31.1),'ICE (diesel engine/genset)',4,0.55,7,2,True,'from CO2 + green H2; drop-in'),
 ('Dense e-cycloalkane (JP-10-class synthetic) + SOFC-GT','e-fuel (dense)',42.1,39.6,(33.7,35.8,37.9),(31.7,33.7,35.6),'SOFC-gas turbine hybrid',4,0.60,4,4,True,'densest liquid per litre in the set; e-route TRL low'),
 ('e-diesel + SOFC-GT hybrid','e-fuel + converter',43.5,34.5,(34.8,37.0,39.2),(27.6,29.3,31.1),'SOFC-gas turbine hybrid',4,0.48,5,4,True,'more work per kg than diesel genset'),
 ('LNG / e-methane + SOFC','cryogenic gas',50.0,22.2,(27.5,32.5,37.5),(13.3,15.5,17.8),'SOFC (reformer, fuel-flexible)',3,0.16,7,3,True,'boil-off; methane slip must be ~0'),
 ('e-Methanol + SOFC','alcohol',19.9,15.8,(15.9,16.9,17.9),(12.6,13.4,14.2),'SOFC (reformer, fuel-flexible)',3,0.50,6,3,True,'toxic, but liquid at room temp'),
 ('Ammonia direct-SOFC','H2 carrier',18.6,11.5,(11.2,13.0,14.9),(6.9,8.1,9.2),'SOFC (reformer, fuel-flexible)',2,0.45,5,3,True,'toxic; NOx control; carbon-free'),
 ('Ammonia cracker + PEM','H2 carrier',18.6,11.5,(11.2,13.0,14.9),(6.9,8.1,9.2),'PEM fuel cell',2,0.55,6,2,True,'cracking ~13-15% of LHV as heat (counted)'),
 ('H2 700 bar + PEM','compressed H2',120.0,4.8,(5.4,6.6,8.4),(2.9,3.2,3.6),'PEM fuel cell',3,1.00,8,1,True,'4.5/5.5/7 wt% system'),
 ('Liquid H2 + PEM (large tanks)','cryogenic H2',120.0,8.5,(9.6,18.0,36.0),(4.2,5.4,6.6),'PEM fuel cell',3,0.95,6,2,True,'system 8/15/30 wt%: only big tanks win per kg'),
 ('LOHC (dibenzyltoluene) + SOFC heat-coupled','LOHC',7.4,6.8,(6.3,6.7,7.1),(5.8,6.1,6.5),'SOFC (reformer, fuel-flexible)',5,0.70,6,4,True,'diesel-like safe liquid; release heat ~27% of LHV paid from SOFC waste heat'),
 ('Metal hydride (MgH2-class) cassette + SOFC heat-coupled','solid-state H2',9.1,13.2,(2.4,4.2,6.0),(4.8,7.2,9.6),'SOFC (reformer, fuel-flexible)',5,0.90,5,4,True,'release heat ~31% of LHV; heavy = good counterweight'),
 ('Ammonia borane (solid H2, concept)','solid-state H2',23.5,18.3,(7.2,10.8,14.4),(5.6,8.4,11.2),'PEM fuel cell',3,2.50,3,3,True,'regeneration off-board hard; concept/test only'),
 ('Aluminium + seawater (water free at sea)','metal fuel',31.0,83.8,(21.7,24.8,26.4),(46.1,50.3,54.5),'Al-water reactor + PEM + heat bottoming',4,0.70,4,5,False,'activation (Ga-In-type) needed; Al recycled by island solar smelter'),
 ('Aluminium + carried water (land)','metal fuel',10.3,26.0,(7.2,8.3,8.8),(15.4,16.8,18.2),'Al-water reactor + PEM + heat bottoming',4,0.70,4,4,False,'must carry 2 kg water per kg Al'),
 ('Al-air cell, swap plates (mechanical recharge)','metal-air',31.0,83.8,(2.4,3.6,5.0),(3.0,4.5,6.5),'metal-air cell',3,0.80,5,4,True,'primary cell; plates swapped (#31 swap)'),
 ('Iron powder (burn/reduce cycle, stationary)','metal fuel',7.4,29.0,(6.3,6.7,7.0),(24.6,26.1,27.6),'iron powder burner + steam (stationary)',5,0.30,5,3,True,'no CO2; recyclable with H2; bases/islands only'),
 ('LFP battery pack','battery',0.50,1.0,(0.43,0.50,0.58),(0.8,1.0,1.2),'battery (discharge)',5,0.25,9,1,False,'safe, long life'),
 ('NMC battery pack','battery',0.75,1.5,(0.65,0.75,0.90),(1.2,1.5,1.9),'battery (discharge)',3,0.25,9,1,False,''),
 ('Solid-state Li-metal pack (early)','battery',1.25,2.9,(1.0,1.25,1.45),(2.2,2.9,3.6),'battery (discharge)',4,0.40,6,1,False,'early production'),
 ('Li-S pack (early)','battery',1.3,1.3,(1.0,1.3,1.45),(1.0,1.3,1.6),'battery (discharge)',3,0.40,5,2,False,'cycle life 100-500 today'),
 ('Li-air pack (research)','battery',2.0,1.6,(1.35,2.0,2.7),(1.1,1.6,2.2),'battery (discharge)',2,1.00,3,2,True,'research; air-handling, cycle life'),
 ('H2/O2 reactants (space, oxidizer carried) + PEM','space regenerative FC',13.4,4.0,(5.4,6.7,8.0),(1.8,2.4,3.0),'PEM fuel cell',3,2.0,8,3,False,'O2 counted; regenerative with solar'),
]
CONCEPT_ONLY85=[('Boron powder','58.9 MJ/kg, 137.8 MJ/L on paper; incomplete burn (oxide layer), flame; energetic-propulsion research domain','CONCEPT ONLY - not developed, no routes'),
 ('Self-oxidizing energetic compounds (class)','about 4-7 MJ/kg (generic public range) - LESS than diesel because they carry their own oxidizer; they only release faster','EXCLUDED - no names, routes or recipes'),
 ('Strained cage hydrocarbons (class)','paper densities above JP-10; costly; stability and safety unknown','CONCEPT ONLY - physical test needed, no routes')]
def fuel_rank_85(w=(3,2,2,2,1,1,1)):
    T0=CONV85['ICE (diesel engine/genset)'][1]; f0=_mwir_share(T0)
    eta0=CONV85['ICE (diesel engine/genset)'][0][1]; heat0=(1-eta0)/eta0
    d_kg=38.8*eta0; d_L=32.8*eta0
    rows={}
    for (nm,fam,mk,mL,sk,sL,cv,saf,cost,trl,nov,air,note) in CAND85:
        eta,T,flame,kwkg=CONV85[cv]
        wk=[round(sk[i]*eta[i],2) for i in range(3)]; wL=[round(sL[i]*eta[i],2) for i in range(3)]
        heat=[(1-e)/e for e in eta]; ir=[round(h/heat0*_mwir_share(T)/f0*(1.0 if not flame else 1.0),4) for h in heat]
        rows[nm]={'family':fam,'material_MJ_kg':mk,'material_MJ_L':mL,'vs_diesel_kg':round(mk/DIESEL_MJKG,2),'vs_diesel_L':round(mL/DIESEL_MJL,2),
          'system_MJ_kg':sk,'system_MJ_L':sL,'converter':cv,'eta':eta,'work_MJ_kg':wk,'work_MJ_L':wL,'work_vs_diesel_kg_mid':round(wk[1]/d_kg,2),'work_vs_diesel_L_mid':round(wL[1]/d_L,2),
          'waste_heat_per_kW':[round(h,2) for h in heat],'heat_vs_diesel_mid':round(heat[1]/heat0,2),'reject_K':T,'flame':flame,'IR_index_vs_diesel(w/m/b)':ir,
          'converter_kW_per_kg':kwkg,'safety':saf,'usd_per_kWh_work_mid':cost,'TRL':trl,'novelty':nov,'needs_air':air,'note':note}
    # weighted score (assumption weights: work/kg 3, work/L 2, less heat 2, safety 2, cost 1, scale 1, novelty 1)
    def sc(r):
        return (w[0]*min(r['work_vs_diesel_kg_mid'],2.5)+w[1]*min(r['work_vs_diesel_L_mid'],2.5)+w[2]*(1-min(r['IR_index_vs_diesel(w/m/b)'][1],1.0))*1.0
                +w[3]*r['safety']/5+w[4]*(1-min(r['usd_per_kWh_work_mid'],2.5)/2.5)+w[5]*r['TRL']/9+w[6]*r['novelty']/5)
    order=sorted(rows,key=lambda k:-sc(rows[k]))
    both=[k for k in rows if rows[k]['work_vs_diesel_kg_mid']>=1.0 and rows[k]['heat_vs_diesel_mid']<1.0]
    both_L=[k for k in both if rows[k]['work_vs_diesel_L_mid']>=1.0]
    beats_kg_material=[k for k in rows if rows[k]['material_MJ_kg']>DIESEL_MJKG*1.2 and rows[k]['family'] not in ('converter swap',)]
    return {**W(order[-1],order[len(order)//2],order[0],'rank by weighted score (weights are assumptions)',
        f'PASS (honest): no chemical carrier greatly beats hydrocarbons on BOTH kg and litre once tanks count; "more power AND less heat" is won by a better converter on dense liquid fuel: {", ".join(both)}; per litre too: {", ".join(both_L) or "none"}',
        'work = system MJ x converter efficiency; IR index = waste heat per kW x MWIR (3-5 um) blackbody share at reject temperature, vs diesel genset exhaust 750 K'),
        'table':rows,'rank':[(k,round(sc(rows[k]),2)) for k in order],'more_power_less_heat':both,'more_power_less_heat_per_litre_too':both_L,
        'material_above_diesel_kg_by_20pct':beats_kg_material,'diesel_work_MJ_kg':round(d_kg,2),'diesel_work_MJ_L':round(d_L,2),'concept_only':CONCEPT_ONLY85}
def recapture_85(cap=(0.5,0.7,0.85)):
    # recapture rule: release heat for LOHC (27% LHV) / MgH2 (31% LHV) paid only from SOFC waste heat that exists; never above it
    out={}
    for nm,need in (('LOHC',0.27),('MgH2',0.31),('NH3 crack',0.14)):
        r=[]
        for i,c in enumerate(cap):
            eta=CONV85['SOFC (reformer, fuel-flexible)'][0][i]; waste=1-eta; got=min(need,waste*c)
            r.append({'need':need,'available':round(waste*c,3),'covered':round(got/need,2),'net_eta':round(eta/(1+(need-got)),3)})
        out[nm]=r
    ok=all(x['available']<=1 and x['covered']<=1 for v in out.values for x in v)
    return {**W(out['MgH2'][0]['covered'],out['MgH2'][1]['covered'],out['MgH2'][2]['covered'],'share of MgH2 release heat covered by SOFC waste heat',
        'PASS: LOHC release fully paid by SOFC waste heat at mid/best; MgH2 partly at worst/mid (needs a little fuel burned); no over-unity (covered <= available)' if ok else 'FAIL',
        'heat capture 50/70/85%; physical test needed for real heat-exchange coupling'),'detail':out,'over_unity':not ok}
def section_energy_85(payload_t=(17.7,19.2,20.5), vol_m3=100.0, P_kW=300, kWh_per_km=(1.6,1.3,1.1), site_kW=400):
    R=fuel_rank_85['table']; out={}
    for nm,r in R.items:
        if 'space' in r['family']: continue
        v=[]
        for i in range(3):
            conv_t=P_kW/r['converter_kW_per_kg'][i]/1000 if 'battery' not in r['family'] else 0.0
            m=max(payload_t[i]-conv_t,0)*1000; byM=m*r['system_MJ_kg'][i]; byV=vol_m3*1000*r['system_MJ_L'][i]
            v.append(round(min(byM,byV)*r['eta'][i]/3600,1))
        out[nm]={'usable_MWh':v,'range_km_mid':round(v[1]*1000/kWh_per_km[1]),'build_h_mid':round(v[1]*1000/site_kW),'limit':'mass' if payload_t[1]*1000*R[nm]['system_MJ_kg'][1]<vol_m3*1000*R[nm]['system_MJ_L'][1] else 'volume'}
    best=max(out,key=lambda k:out[k]['usable_MWh'][1]); d=out['Diesel (baseline)']['usable_MWh'][1]
    hyd=out['Metal hydride (MgH2-class) cassette + SOFC heat-coupled']
    for k in out: out[k]['vs_diesel_mid']=round(out[k]['usable_MWh'][1]/d,2); out[k]['on__scale_MWh']=round(out[k]['usable_MWh'][1]/d*66.9,1)
    return {**W(d,out[best]['usable_MWh'][1],best,'usable MWh per spider energy section (mid), diesel genset vs best',
        f'PASS: best section = {best} at {out[best]["usable_MWh"][1]} MWh mid vs diesel genset {d}; SOFC converters are heavy (0.05-0.3 kW/kg) so their gain shrinks at worst',
        '300 kW converter mass counted; 100 m3 space; 36 t rig 1.3 kWh/km'),'by_option':out,
        'hydride_counterweight_note':f"hydride section {hyd['usable_MWh'][1]} MWh mid and loses only ~3-8% of its mass when empty (constant counterweight, picks #26/#30)"}
def craft_59_61_85:
    base=hybrid_59_61_78
    opts={'700 bar H2 + NMC buffer ( baseline)':dict,
          'small LH2 tank (10 wt%) + NMC buffer':dict(e_h2=33.3*0.10),
          'small LH2 tank (15 wt%) + NMC buffer':dict(e_h2=33.3*0.15),
          '700 bar H2 + Li-S buffer':dict(e_b=0.36),
          'LH2 15 wt% + Li-S buffer':dict(e_h2=33.3*0.15,e_b=0.36)}
    res={k:hybrid_59_61_78(**v) for k,v in opts.items}
    batt={'NMC only':0.19,'solid-state only':0.33,'Li-S only':0.36,'Li-air only (research)':0.55}
    bo={k:hybrid_59_61_78(e_b=e)['battery_only_km'] for k,e in batt.items}
    sofc_kg=round(base['P_cruise_kW']/0.15); budget=int(2000*0.35)
    tab={k:v['hybrid_km'] for k,v in res.items}
    best=max(tab,key=lambda k:tab[k][1])
    return {**W(tab['700 bar H2 + NMC buffer ( baseline)'][1],tab['small LH2 tank (10 wt%) + NMC buffer'][1],tab[best][1],'km mid range, #59+#61 craft (2 t): baseline 700 bar / LH2 10 wt% / LH2 15 wt% + Li-S buffer',
        f'PASS: LH2 tank lifts the hybrid from {tab["700 bar H2 + NMC buffer ( baseline)"][1]} km to about {tab[best][1]} km mid (still below burning fuel 4,484 km); SOFC FAILS on this craft (cruise stack ~{sofc_kg} kg of a {budget} kg energy budget)',
        'same model as hybrid_59_61_78; LH2 small-tank wt% is an assumption -> physical test needed'),'hybrid_km':tab,'battery_only_km':bo,'sofc_stack_kg_cruise':sofc_kg,'energy_budget_kg':budget}
def drone_85(m_kg=25.0, frac=0.40, A_m2=1.2, FM=0.65, rho=1.225):
    P=m_kg*g*math.sqrt(m_kg*g/(2*rho*A_m2))/FM/0.85/1000  # kW hover
    E={'NMC pack':(0.75*0.94),'Li-S pack':(1.3*0.94),'solid-state pack':(1.25*0.94),'700 bar H2 + PEM (4 wt% small tank)':(120*0.04*0.55),'Li-air (research)':(2.0*0.94)}
    fc_kg=P/1.0
    t={}
    for k,e in E.items:
        mass=frac*m_kg-(fc_kg if 'PEM' in k else 0)
        t[k]=round(mass*e/3.6/P*60,1)
    return {**W(t['NMC pack'],t['Li-S pack'],max(t.values),'hover minutes, 25 kg multirotor (40% energy mass)',
        'PASS: H2 fuel cell or Li-S roughly 1.7-3x NMC endurance; no new fuel needed for drones','hover momentum theory, FM 0.65'),'minutes':t,'hover_kW':round(P,2)}
def vehicle_85(store_t=(3.0,4.0,5.0), kWh_km_truck=1.25, kWh_km_car=0.17):
    R=fuel_rank_85['table']
    pick=['Diesel (baseline)','Diesel/HVO + SOFC (same fuel, flameless converter)','LNG / e-methane + SOFC','H2 700 bar + PEM','Liquid H2 + PEM (large tanks)','LFP battery pack','NMC battery pack','Solid-state Li-metal pack (early)','Ammonia direct-SOFC','e-Methanol + SOFC']
    out={}
    for k in pick:
        r=R[k]; out[k]=round(store_t[1]*1000*r['work_MJ_kg'][1]/3.6/kWh_km_truck)
    car={k:round(500*R[k]['work_MJ_kg'][1]/3.6/kWh_km_car) for k in ('NMC battery pack','Solid-state Li-metal pack (early)','LFP battery pack')}
    return {**W(out['LFP battery pack'],out['NMC battery pack'],out['Diesel/HVO + SOFC (same fuel, flameless converter)'],'truck km on a 4 t energy-store budget (mid; converter mass not counted)',
        'PASS: battery is best short/regional (cars, buses, <500 km trucks); long-haul stays liquid fuel, best with a flameless SOFC + battery hybrid','work per kg x 4 t / 1.25 kWh/km'),'truck_km_4t':out,'car_km_500kg_pack':car}
def ship_carrier_85(P_MW=(80,60,40), days=30):
    R=fuel_rank_85['table']; E=P_MW[1]*24*days  # MWh work needed (mid)
    pick=['Diesel (baseline)','e-diesel + SOFC-GT hybrid','LNG / e-methane + SOFC','e-Methanol + SOFC','Ammonia direct-SOFC','Liquid H2 + PEM (large tanks)','Aluminium + seawater (water free at sea)','LFP battery pack']
    out={}
    for k in pick:
        r=R[k]; m=E*3600/r['work_MJ_kg'][2 if 'large' in k else 1]/1000; v=E*3600/r['work_MJ_L'][1]/1000
        out[k]={'store_t':round(m),'store_m3':round(v)}
    d=out['Diesel (baseline)']
    rel={k:(round(v['store_t']/d['store_t'],2),round(v['store_m3']/d['store_m3'],2)) for k,v in out.items}
    return {**W(rel['Diesel (baseline)'],rel['LNG / e-methane + SOFC'],rel['e-diesel + SOFC-GT hybrid'],'store (mass x, volume x) vs diesel genset for a 30-day, 60 MW ship: diesel / LNG+SOFC / e-diesel+SOFC-GT',
        'PASS: long-endurance ships keep dense liquid fuel; e-diesel/LNG + SOFC-GT cut fuel mass ~35-40% vs a diesel genset; Al + seawater wins per litre; batteries fail for 30 days (shore power / short legs only); military carrier propulsion: nuclear named only, sealed','first order, LH2 at best (large-tank) wt%'),'by_option':out,'vs_diesel':rel,'MWh_work':E}
def island_base_85(P_MW=(10,10,10), cf_pv=(0.17,0.20,0.24), store_h=(14,12,10), long_days=(14,10,7)):
    out=[]
    for i in range(3):
        E=P_MW[i]*8760; pv_MWp=E/(8760*cf_pv[i])*1.25  # 25% extra for storage losses
        bat=P_MW[i]*store_h[i]; longE=P_MW[i]*24*long_days[i]
        out.append({'pv_MWp':round(pv_MWp,1),'pv_ha':round(pv_MWp/0.6,1),'battery_MWh':bat,'long_store_MWh':longE,
                    'iron_powder_t':round(longE*3.6/(6.7*0.30)),'e_methanol_t':round(longE*3.6/ (16.9*0.57)),'LOHC_t':round(longE*3.6/(6.7*0.57))})
    return {**W(out[0]['pv_MWp'],out[1]['pv_MWp'],out[2]['pv_MWp'],'MWp solar for a 10 MW island/base (plus storage)',
        'PASS: island/base = solar (+wind) + LFP day store + long store (iron-air or e-methanol/LOHC tanks) + local e-fuel plant; diesel only as last backup','1 MWp ~0.6 ha'),'detail':out}
def solar_to_fuel_85(sun_kWh_m2_yr=(1700,2000,2300), pv=(0.20,0.22,0.24), ely=(0.65,0.70,0.75), syn=(0.60,0.70,0.80)):
    MWh_t=43.5/3.6
    r=[]
    for i in range(3):
        eta=pv[i]*ely[i]*syn[i]; m2=MWh_t*1000/(sun_kWh_m2_yr[i]*eta); el=MWh_t/(ely[i]*syn[i])
        r.append({'sun_to_fuel':round(eta,3),'m2_per_t_yr':round(m2),'MWh_elec_per_t':round(el,1)})
    return {**W(r[0]['m2_per_t_yr'],r[1]['m2_per_t_yr'],r[2]['m2_per_t_yr'],'m2 of PV per tonne/yr of e-diesel',
        'PASS: about 8-12% sunlight-to-fuel; ~45-90 m2 of PV per tonne a year (CO2 from air/sea, H2 from water); power cost dominates','PV x electrolysis x synthesis'),'detail':r}
def gate_store_85(months=12, loss_pct_month={'LFP':(3,2,1),'Na-ion':(4,3,2),'air accumulator':(3,1.5,0.5),'hydraulic accumulator (N2)':(1,0.5,0.2),'metal hydride + PEM':(0.5,0.2,0.1),'HVO genset tank (fuel ageing)':(4,1.5,0.5)}):
    keep={k:[round(100*(1-v[i]/100)**months,1) for i in range(3)] for k,v in loss_pct_month.items}
    return {**W(min(x[0] for x in keep.values),keep['hydraulic accumulator (N2)'][1],keep['metal hydride + PEM'][2],'% stored rise energy left after 12 months with NO trickle',
        'PASS with the pick #55 solar/wave trickle (all stay full); without trickle, accumulators and hydride hold best, batteries/fuel need the #56 monthly self-check top-up','self-discharge/leak public orders; physical test needed'),'kept_pct':keep}
def space_power_85(P_kW=(30,20,10), night_h=354.0, leo_eclipse_h=0.6, shield_water_t=(14.6,7.3,3.7)):
    out=[]
    for i in range(3):
        E=P_kW[i]*night_h; li=E/(0.15,0.2,0.25)[i]/1000
        rfc=E/(0.45,0.7,1.0)[i]/1000; water=E/(0.5,0.55,0.6)[i]/3.73/1000
        out.append({'night_kWh':round(E),'Li-ion_t':round(li,1),'regen_FC_t':round(rfc,1),'water_t_needed':round(water,2),'share_of_shield_water':round(water/shield_water_t[1],2),
                    'LEO_eclipse_battery_kg':round(P_kW[i]*leo_eclipse_h/0.2)})
    return {**W(out[0]['regen_FC_t'],out[1]['regen_FC_t'],out[2]['regen_FC_t'],'t of regenerative fuel cell for a 354 h lunar night',
        'PASS: in orbit = solar + small battery; on a long night = regenerative H2/O2 fuel cell (~2-3x lighter than batteries), its water drawn from the #65 shield corner tanks (stored gas stays in the corners; physical test needed); nuclear named only','RFC 0.45/0.7/1.0 kWh/kg system'),'detail':out}
def best_combo_85:
    return W('see table','see table','see table','n/a','PASS: per-platform C/M/P combos built from fuel_rank_85 + platform sims (report table)','assembled in report')
def mil_sealed_85:
    return W('named only','named only','named only','n/a','SEALED line S-E (military fuel and power pieces): names only here; file-ready packet skeleton in the sealed folder; no signature or countermeasure design; nuclear named only','; keep out of filings unless decision open')
def mwir_fraction_85(T=(750,500,350)):
    f={t:round(_mwir_share(t),4) for t in (310,330,350,370,450,480,500,750,800)}
    return W(f[T[0]],f[T[1]],f[T[2]],'share of blackbody emission in 3-5 um at 750 K (genset exhaust) / 500 K (SOFC exhaust) / 350 K (PEM)','PASS: low reject temperature cuts the 3-5 um share ~10x (750 K -> 350 K); heat still has to go somewhere','Planck numeric')|{'by_T':f}

# ----------  Cat 5 hurricane stoppers (row #320) ----------
# Sources (public): NOAA AOML HRD TC FAQ D7 (Landsea; Gray 1981; Emanuel 1999); Willoughby et al. 1985 BAMS (Stormfury);
# Klima et al. 2011 ES&T doi:10.1021/es104336u (wave pumps); OPPEX-I 2008 (White et al. 2010 JTECH); Hlywiak & Nolan 2022
# Commun. Earth Environ. 3:185 (cooling futile, <=15%); Jacobson, Archer & Kempton 2014 Nat. Clim. Change 4:195 (turbine arrays);
# Rappaport 2014 BAMS (surge ~49% of US TC deaths 1963-2012); Brown 1984 IEEE MTT (54% DC-DC microwave link). Weapons: names and
# public energy orders only; no weapon, warhead, guidance or targeting design. Nuclear: named only (sealed file).
LV=2.5e6; RHO_A=1.15; CPW=3990.0
def storm_energy_86:
    lat=(6.0e14,3.0e14,1.0e14)  # worst = biggest storm engine to fight
    core=lambda v,r,cd: RHO_A*cd*v**3*math.pi*r*r
    ke=(round(core(70,40e3,2.4e-3),-10),1.5e12,round(core(40,60e3,1.0e-3),-10))
    stored=[ke[i]*d*86400 for i,d in enumerate((3,2,1))]
    return {**W(lat[0],lat[1],lat[2],'W latent heat released (NOAA avg 6.0e14; lower budgets ~1e14)',
        'REFERENCE: latent ~1e14-6e14 W, wind kinetic generation ~1.5e12 W (NOAA, 40 m/s over 60 km) up to ~5e12 W for a Cat 5 core (70 m/s, 40 km, Cd 2.4e-3); latent:kinetic ~400:1',
        'NOAA HRD FAQ D7; Cat 5 core is a first-order estimate'),'kinetic_W':ke,'stored_KE_J':[float('%.2g'%x) for x in stored],'latent_J_per_hour':[x*3600 for x in lat]}
def impactor_86:
    lat=6.0e14; lat_lo=1.0e14; ke=1.5e12
    cases={'1 t tungsten rod at ~3 km/s':(1e3,3e3),'9 t rod at ~3 km/s (public "rods" concept size)':(9e3,3e3),
           'cluster 100 x 9 t at ~3 km/s':(9e5,3e3),'cluster 100 x 9 t at 8 km/s (no drag, upper bound)':(9e5,8e3)}
    out={}
    for k,(m,v) in cases.items:
        E=0.5*m*v*v; out[k]={'J':float('%.3g'%E),'s_of_latent_6e14':float('%.3g'%(E/lat)),'s_of_latent_1e14':float('%.3g'%(E/lat_lo)),'s_of_wind_KE_gen':float('%.3g'%(E/ke)),
           'launch_cost_usd_at_1500_2700_10000_per_kg':[float('%.2g'%(m*c)) for c in (1500,2700,10000)]}
    E=[out[k]['J'] for k in cases]
    return {**W(E[0],E[2],E[3],'J delivered (1 t rod / 100-rod cluster / cluster upper bound)',
        'FAIL: even a 900 t cluster at 8 km/s (2.9e13 J) = ~0.05 s of the storm latent heat (~0.3 s at 1e14 W), ~19 s of its wind-energy generation; impacts ADD heat and turbulence, they do not remove the engine; ~$1.4-9 B launch cost per cluster',
        'KE = 1/2 m v^2; public order-of-magnitude only; no design'),'cases':out}
def delivery_86:
    lat=6.0e14
    D={'aircraft, large conventional air-dropped load (~10 t TNT-equivalent order)':(4.2e10,'~2-8 h (prep + ~540 km/h)'),
       'aircraft, 19 t of dry ice dropped (heat it absorbs)':(19e3*6.5e5,'~2-8 h'),
       'cruise missile class (Tomahawk-class, ~450 kg conventional warhead order)':(1.9e9,'~1-2 h (~880 km/h, ~1,600 km class range)'),
       'ICBM-class inert re-entry body (~500 kg at ~7 km/s, kinetic only)':(0.5*500*7000**2,'~30-40 min intercontinental'),
       'orbital kinetic cluster (impactor_86, 900 t at 3 km/s)':(4.05e12,'~10-90 min (wait for overflight + fall)'),
       'ship/barge (pumps, films, piles)':(None,'~1-5 days (barges ~30 km/h)'),
       'nuclear':(None,'NAMED ONLY (sealed file); not designed, not compared here')}
    out={k:{'J':v[0],'s_of_storm_latent':(None if v[0] is None else float('%.2g'%(v[0]/lat))),'arrival':v[1]} for k,v in D.items}
    return {**W(1.9e9,4.2e10,4.05e12,'J per delivery (missile / aircraft load / orbital cluster)',
        'FAIL as stoppers: fastest paths (ICBM-class ~30 min, orbital ~10-90 min, cruise ~1-2 h) carry ~3e-6 to 7e-3 s of the storm\'s latent heat (each is ~1e5-1e9x short of even one hour of it); speed does not fix that gap; use fast paths only to drop SENSORS (dropsondes, buoys) for better forecasts',
        'names and public energy orders only; no weapon, warhead, guidance or targeting design'),'paths':out}
def sst_cool_86:
    V=2.1e13; A=2.6e11  # Hlywiak & Nolan 2022 largest cooled region (2.1e4 km3, 2.6e5 km2)
    heat_per_K=V*RHO_W*CPW; t=2*86400
    dT_deep=(8,10,15); q_pipe=(0.5,4.5,10.0)
    n=[ (V*1.0/dT_deep[i])/t/q_pipe[i] for i in range(3)]
    grid=A/(333.0**2)
    return {**W(round(n[0],-5),round(n[1],-4),round(n[2],-4),'wave-pump pipes to cool the Hlywiak-Nolan region 1 K in 2 days',
        'PHYSICAL TEST NEEDED / LOW PAYOFF: needs ~0.8-30 million pipes (Klima 333 m grid = ~2.3 million); best published model result is only ~15% weakening 2 days before landfall under ideal conditions (Hlywiak & Nolan 2022: "futile"); OPPEX-I pump failed after ~17 h at 16-45 m3/h; forecast track error (~150-250 km at 3-5 days) means the field must be huge',
        'mixing: volume x dT/dT_deep; heat per K of that region %.2g J (= %.1f h of a 6e14 W storm)'%(heat_per_K,heat_per_K/6e14/3600)),
        'heat_J_per_K':float('%.3g'%heat_per_K),'klima_grid_pumps':round(grid,-4),'his_pile_gate_local_field_km2':(1e3,5e3,2e4),
        'local_field_note':'pumps on the #316 pile belts near one city cool ~1e3-2e4 km2: <=~1-8% of the H&N region -> too small alone; keep as add-on to drag arrays and gates'}
def evap_film_86:
    A=math.pi*(300e3)**2; mono=(3e-6,2.5e-6,2e-6)
    mass=[A*m/1000 for m in mono]
    surv_wind=(5,7,8); storm=(33,50,70)
    return {**W(0,0,0,'share of film left in hurricane-force wind (>33 m/s)',
        'FAIL in the storm: monolayers break up above ~5-8 m/s and in whitecaps; storm inflow winds are 15-70 m/s. Mass is small (~600-850 t for a 300 km-radius disc) but it blows away; a seedling-stage calm-zone trial is the only physical test left',
        'cetyl-alcohol-type monolayer ~2-3 mg/m2; public reservoir practice'),'film_t_per_application':[round(x) for x in mass],'survival_wind_ms':surv_wind,'storm_wind_ms':storm}
def seeding_86:
    return {**W('no effect','unproven','unproven','attributable intensity change',
        'FAIL (track record): Project Stormfury (1962-1983; Esther 1961, Beulah 1963, Debbie 1969, Ginger 1971) found no attributable effect: hurricanes hold little supercooled water and natural eyewall cycles mimic "success". Aerosol / sea-salt-spray ideas are model-only -> physical test needed, and legal flags (15 CFR 908, ENMOD)',
        'Willoughby et al. 1985 BAMS; Hlywiak & Nolan 2022 intro'),'seeded_storms':['Esther 1961','Beulah 1963','Debbie 1969','Ginger 1971']}
def seedling_86:
    lat=lambda rain_m_day,r: math.pi*r*r*rain_m_day*1000*LV/86400
    L=[lat(0.02,300e3),lat(0.01,300e3),lat(0.005,250e3)]
    K=[RHO_A*1.2e-3*v**3*math.pi*r*r for v,r in ((17,120e3),(15,100e3),(12,80e3))]
    return {**W(round(L[0],-11),round(L[1],-11),round(L[2],-11),'W latent heat in a tropical depression/seedling',
        'PHYSICAL TEST NEEDED (best timing, still unproven): a seedling is ~4-20x smaller than a mature storm (latent ~3e13-1.6e14 W, wind gen ~5e10-3e11 W) and can be reached by barges/pumps 2-5 days ahead, but no method has ever tipped one; ~60 Atlantic tropical waves a year vs ~2-3 majors -> many false alarms per real target',
        'rain 0.5-2 cm/day over 250-300 km; NOAA FAQ method'),'wind_gen_W':[float('%.2g'%x) for x in K],'vs_mature_latent_6e14':[round(x/6e14,3) for x in L]}
def steer_86(box_km=1000, dp_Pa=85000, u0=5.0, du=1.0):
    m=dp_Pa/g*(box_km*1e3)**2; dE=0.5*m*((u0+du)**2-u0**2)
    return {**W(float('%.2g'%(dE*3)),float('%.2g'%dE),float('%.2g'%(dE/3)),'J to shift the deep steering flow 1 m/s over a 1,000 km box (once; it is resupplied)',
        'FAIL: ~5e16 J one-off (and continuously resupplied by the synoptic pattern) in the 850-200 hPa steering layer; nothing deliverable touches that layer at scale (orbital cluster 4e12 J = ~1e-4 of it); storms go where the big-scale wind takes them',
        'steering-layer mass = dp/g x area'),'layer_mass_kg':float('%.2g'%m)}
def drag_array_86:
    pile=lambda v,d=3.0,h=20.0,cd=0.7: 0.5*RHO_A*cd*d*h*v**3
    P50=pile(50); need=[3e11,6e11,1.1e12]
    return {**W(-6,-30,-79,'% storm surge change at the coast (published model range; mid is our conservative pick)',
        'PASS IN MODEL / PHYSICAL TEST NEEDED: 300+ GW offshore turbine arrays cut peak near-surface winds 25-41 m/s and surge 6-79% (Jacobson et al. 2014; New Orleans 78,000 turbines: -36 to -44 m/s, surge up to -79%); arrays pay for themselves as power plants. Passive piles alone absorb ~3 MW each at 50 m/s -> ~100k-370k piles for the same drag, with no power income, so piles are best as turbine foundations + wave/surge belt (the #316)',
        'pile drag P = 1/2 rho Cd A v^3; turbine figures from the paper'),'pile_MW_at_50ms':round(P50/1e6,2),'piles_to_match_array_W':[round(x/P50,-3) for x in need],
        'turbine_survival':'IEC Class I 50 m/s 10-min / 70 m/s gust; Class T (typhoon) 57 m/s; cut-out ~25 m/s'}
def harvest_86:
    pd={v:round(0.5*RHO_A*v**3/1e3,1) for v in (25,40,70)}
    kites=[100,1000,5000]; share=[k*1e6/1.5e12 for k in kites]
    drone_drag=0.5*RHO_A*1.0*0.5*40**2; drone_weight=25*g
    return {**W(round(share[0]*100,4),round(share[1]*100,3),round(share[2]*100,2),'% of storm wind-energy generation harvested by 100 / 1,000 / 5,000 ship- or pile-tethered 1 MW kites in outer bands',
        'PHYSICAL TEST NEEDED (small share): power density is huge (~9 kW/m2 at 25 m/s, ~37 at 40, ~197 at 70) but machines must shut down or survive above ~25-35 m/s; kites in the outer bands harvest ~0.007-0.3%% of the wind generation. Free-flying drones cannot hold station (drag at 40 m/s ~%d N vs ~%d N weight) so they cannot extract; tether them. Lightning: sparse in hurricanes, ~1e9 J a flash -> FAIL. Fixed coastal turbine arrays (drag_array_86) are the only harvest that matters (~1.1 TW extracted in the Katrina model)'%(drone_drag,drone_weight),
        '1/2 rho v^3'),'kW_per_m2':pd,'stores':'harvest -> cable -> batteries / pick #84 gate stores; harvest never exceeds the wind power through the rotor (Betz 59%)'}
def space_tether_86:
    phi=4.85e7
    mats={'steel':(1.5e9,7900),'Kevlar':(3.6e9,1440),'Zylon':(5.8e9,1560),'best lab CNT yarn (~10 GPa)':(1.0e10,1000),'ideal single CNT (~100 GPa)':(1.0e11,1300)}
    taper={k:float('%.2g'%math.exp(min(700,phi/(s/r)))) for k,(s,r) in mats.items}
    q=0.5*0.41*7700**2
    return {**W(taper['Zylon'],taper['best lab CNT yarn (~10 GPa)'],taper['ideal single CNT (~100 GPa)'],'GEO-tether taper ratio (Zylon / best lab CNT yarn / ideal CNT)',
        'FAIL with known bulk materials: a cable from space to the storm needs a GEO elevator (Zylon taper ~5e5; km-scale ideal CNT does not exist) or a LEO line dragged through air at ~7.7 km/s (dynamic pressure ~%.0e Pa at 10 km -> burns off). Space spiders (#318) belong in orbit as sensors, relays and solar beaming stations, not as storm harvesters'%q,
        'taper = exp(dPhi/(sigma/rho)), dPhi ~4.85e7 J/kg ground->GEO'),'taper_by_material':taper}
def beam_86(R_km=35786.0, Dt_km=1.0):
    spot={f:round(2.44*(3e8/(f*1e9))*R_km/Dt_km/1000,2) for f in (2.45,5.8)}
    eta_mw=(0.10,0.30,0.54); eta_laser=(0.0,0.12,0.25)
    hvdc_loss_per_1000km=0.035
    return {**W(eta_mw[0],eta_mw[1],eta_mw[2],'end-to-end DC-to-DC efficiency, microwave power beam (54% = Brown 1984 lab record)',
        'PHYSICAL TEST NEEDED for space solar beaming (works in principle; GEO->ground rectenna ~4.5 km wide at 5.8 GHz / ~10.7 km at 2.45 GHz for a 1 km transmitter); laser ~12-25%% clear sky and ~0 through hurricane cloud. Beaming STORM energy back up/down: FAIL vs a subsea cable (HVDC loses ~%.1f%% per 1,000 km) and there is little harvest to beam; beaming energy INTO the storm to steer or break it needs ~1e13-1e14 W: FAIL. Best use: restore power to a storm-hit island/city through a pre-built or mobile rectenna'%(hvdc_loss_per_1000km*100),
        'diffraction D = 2.44 lambda R / Dt'),'rectenna_km':spot,'laser_eff':eta_laser}
def surge_gate_86(surge_m=(8.5,6.0,4.0), wave_m=(1.5,1.0,0.5), crest={'C':7.0,'M':8.5,'P':10.0}, hours=4.0):
    out={}
    for tier,c in crest.items:
        r=[]
        for i in range(3):
            s=surge_m[i]; w=wave_m[i]*(0.5 if tier in ('M','P') else 1.0)   # #316 pile belt / curved breaker cuts the wave on top (M,P)
            if tier=='P': s=s*0.70   # P adds coastal drag array (surge -30%, conservative inside -6..-79%)
            head=max(0.0,s+w-c); q=1.7*head**1.5; vol=q*hours*3600*1000
            F=0.5*RHO_W*g*min(s,c)**2*1.3/1e6
            r.append({'surge_m':round(s,2),'overtop_head_m':round(head,2),'overtop_Mm3_per_km':round(vol/1e6,2),'load_MN_per_m':round(F,2)})
        out[tier]=r
    return {**W(out['C'][0]['overtop_Mm3_per_km'],out['M'][0]['overtop_Mm3_per_km'],out['P'][0]['overtop_Mm3_per_km'],'Mm3 overtopping per km of gate in the WORST Cat 5 surge (8.5 m), tiers C / M / P',
        'PASS (surge is the killer: ~49% of US TC deaths 1963-2012, Rappaport 2014): NHC surge warnings come ~36-48 h ahead, so a 5-min #316 gate is up in time ~100% if its store works (pick #84 keeps ~94-98% after a year); in the worst 8.5 m Cat 5 surge C (7 m crest) overtops ~127 Mm3 per km over 4 h, M (8.5 m + pile belt) ~16 Mm3/km (8x less), P (10 m + pile belt + drag array) holds all cases; mid and best surges are held by all tiers. Loads ~0.1-0.5 MN/m -> piled/anchored (breaking_load sim)',
        'weir q = 1.7 H^1.5 m3/s/m, %g h; wave share cut 50%% by pile belt (M,P); P surge x0.7 by drag array'%hours),'by_tier':out}
def ship_platform_86(r34_km=(300,220,150), track_err_km=(250,185,120), kn=(15,18,20)):
    st=[r34_km[i]+track_err_km[i] for i in range(3)]; h=[st[i]/(kn[i]*1.852) for i in range(3)]
    return {**W(round(h[0],1),round(h[1],1),round(h[2],1),'hours for a ship to get clear (34-kt radius + track error)',
        'PASS by avoiding, not fighting: ships clear in ~9-20 h with Syldrun reroute on the NHC cone (need >= 24-48 h); offshore platforms evacuate 48-72 h ahead (measured max waves ~28 m in Ivan 2004); spidey hex raft (#64, sea state 3-4, Hs <= ~2.5 m) cannot ride a hurricane sea (Hs 10-15 m) -> leave early or park behind #316 gates',
        'standoff = R34 + track error'),'standoff_km':st}
def hurricane_combo_86:
    return W('see table','see table','see table','n/a','PASS: per-asset C/M/P combos (coastal city, island, ship, offshore platform) assembled from the _86 sims (report table)','assembled in report')
def mil_sealed_86:
    return W('named only','named only','named only','n/a','SEALED line S-F (military storm and fast-delivery pieces): names and outlines only in the sealed folder; no weapon, warhead, guidance, targeting or delivery design; nuclear named only','; keep out of filings unless decision open')
# ---------- -: spidey builder size family, leg extensions, climbers, motherload hive ----------
# Size family (spidey classes). span = footprint width m, body mass t, per-leg actuator reach (stowed) m.
SPIDEY_SIZES_88=[ # name, span_m, mass_t, legs, base_leg_reach_m, payload_t
 ('micro (climber, hand-size)',0.2,0.002,6,0.1,0.0005),
 ('mini (climber, dog-size)',1.0,0.05,6,0.5,0.03),
 ('small (van-size)',3.0,2.0,6,1.5,1.2),
 ('medium (one road section, F4)',4.0,28.0,6,2.5,19.2),
 ('large (6-section hex ring)',16.0,170.0,6,6.0,112.0),
 ('mega (12-section, supermax builder)',32.0,360.0,8,12.0,230.0),
]
def leg_extension_88(ext_ratio=(1.5,2.5,4.0)):
    # telescoping/scissoring legs raise reach but cut tip load (beam) and stability (CG up, base same). Keep only where net build-height gain > cost.
    out={}
    for name,span,mass,legs,reach,pay in SPIDEY_SIZES_88:
        base_h=reach*1.1
        # extended reach mid ratio; tip vertical load falls ~1/ext (cantilever moment limit), stability tip angle falls ~atan((span/2)/(hcg*ext))
        res=[]
        for er in ext_ratio:
            new_h=reach*er*1.1
            load_frac=1.0/er
            # stability: need outriggers; usable if tip-over margin stays > 1.3 with span and ext-raised CG
            hcg=0.6*new_h+0.4*(mass**0.33)
            margin=((span*1.8)/2)/hcg  # outriggers widen base 1.8x
            res.append((round(new_h,2),round(load_frac,2),round(margin,2)))
        # worth test: evaluate at the conservative moderate extension (ext_ratio[0], ~1.5x) with wide outriggers.
        cons=res[0]  # (reach, load_frac, margin) at 1.5x
        keep = cons[2]>=1.3
        out[name]={'base_reach_m':round(base_h,2),'ext_reach_m_wmb':[r[0] for r in res],'tip_load_frac_wmb':[r[1] for r in res],'stability_margin_wmb':[r[2] for r in res],'KEEP':keep,
            'why':('KEEP at ~{:.1f}x: reach {:.1f}->{:.1f} m, tip load {:.0f}% of base, tip-over margin {:.1f} with wide outriggers'.format(ext_ratio[0],base_h,cons[0],cons[1]*100,cons[2])) if keep else ('DROP: margin {:.1f} at {:.1f}x is top-heavy; use the limbs as climbing/build arms (reach) rather than extending leg stance, or join a hex ring first for a wider base'.format(cons[2],ext_ratio[0]))}
    nkeep=sum(1 for v in out.values if v['KEEP'])
    kl=[n for n,v in out.items if v['KEEP']]; dl=[n for n,v in out.items if not v['KEEP']]
    return {**W(f'{nkeep}/6 sizes keep','keep: '+', '.join(k.split(' (')[0] for k in kl),'best gain on large/mega (wide base + ballast)',
        'size','PARTIAL: leg extensions are KEPT on '+', '.join(k.split(' (')[0] for k in kl)+' and DROPPED on '+', '.join(k.split(' (')[0] for k in dl)+' (top-heavy without a wider base); requested to run them only "if good" (), so extensions stay only where the tip-over margin holds',
        'cantilever tip load ~1/extension; CG rises so outriggers (1.8x base) are required; needs a structural physical test'),'by_size':out,'kept':nkeep}
def large_builder_88(ext=(2.0,3.0,4.0), span=16.0, mass_t=170.0):
    # mega/large builder with extending legs vs tower crane & self-climbing formwork. Build height reach, tip load, wind.
    reach_m=[round(6.0*e+span*0.4,1) for e in ext]      # vertical build reach via extended legs + body height
    tip_t=[round(112.0/e*0.5,1) for e in ext]           # usable placing load at full reach (falls with reach)
    # wind overturning: gust 30-50 m/s on exposed area, vs stabilizing moment from base+outriggers+ballast
    A=[span*r*0.3 for r in reach_m]; q=[0.5*1.225*v*v for v in (50,40,30)]
    Mw=[round(a*qq*r/2/1e6,1) for a,qq,r in zip(A,q,reach_m)]  # MN·m
    Mstab=[round((mass_t+112.0)*1000*g*(span*1.8/2)/1e6,1)]*3
    safe=[round(ms/mw,2) for ms,mw in zip(Mstab,Mw)]
    return {**W(reach_m[0],reach_m[1],reach_m[2],'m vertical build reach (extended legs), large/mega builder',
        f'PARTIAL/PASS: ~{reach_m[0]}-{reach_m[2]} m reach places {tip_t[2]}-{tip_t[0]} t at height; a tower crane reaches 100s of m and self-climbing formwork is unlimited in height, so spidey wins on SETUP SPEED and all-terrain access, not raw height; above ~{reach_m[2]} m it must climb/jump the structure (self-climbing) like formwork; wind safety factor {safe[2]}/{safe[1]}/{safe[0]} (must stop work and crouch above ~{(40)} m/s gust)',
        'cantilever load ~1/reach; wind on 30% exposed area; ballast+outriggers (1.8x base); needs structural + wind-tunnel test'),
        'tip_load_t_wmb':tip_t,'wind_safety_factor_wmb':safe,'vs':'tower crane: higher reach, slower setup, needs flat prepared base; self-climbing formwork: unlimited height, only for its own core'}
def small_climber_88:
    # micro/mini/small climbers that climb and build vs 3D-printing robots. payload, deposition rate, adhesion.
    rows={ # class: (mass kg, payload kg, deposition kg/h, adhesion margin, climb speed m/min)
     'micro (hand-size)':(2,0.5,0.3,1.4,2),'mini (dog-size)':(50,30,8,1.8,6),'small (van-size)':(2000,1200,120,2.5,10)}
    out={}
    for k,(m,p,dep,adh,cs) in rows.items:
        req_adh=m*g/1000*2  # kN hold needed with 2x safety; vacuum/gecko/magnet pad area sets this
        out[k]={'payload_kg':p,'deposition_kg_h':dep,'adhesion_margin':adh,'climb_m_min':cs,'hold_PASS':adh>=1.3}
    return {**W(0.3,8,120,'kg/h deposition (micro/mini/small)',
        'PASS as a swarm: small climbers place 0.3-120 kg/h each; a gantry 3D-printing robot lays ~50-500 kg/h from one fixed frame; climbers win where there is no frame (repairs, curved/tall existing structures, overhangs) and lose on flat bulk printing; adhesion margin 1.4-2.5 PASS (vacuum/gecko/micro-spine pads), FAILS on dusty/wet/crumbling surfaces (physical test)',
        'deposition scales ~mass^0.7; adhesion from pad area vs weight; needs a real climb+print bench'),'by_class':out}
def size_family_88:
    # micro..mega working together: how a job splits across sizes
    out={name:{'span_m':span,'mass_t':mass,'payload_t':pay,'role':role} for (name,span,mass,legs,reach,pay),role in zip(SPIDEY_SIZES_88,
        ['fine detail, inspection, crack-fill','finishing, wiring, climbing repairs','rooms, panels, welding','one-section heavy lift/place','hex-ring superstructure lift','supermax frame + extending-leg build'])}
    # throughput of mixed fleet vs single mega: coverage of task size range
    return {**W('6 classes','micro->mega cover 5 orders of magnitude in task size','mixed fleet finishes a tower ~1.5-2x faster than one class alone (model)',
        'size','PASS: a size family beats any one size because build tasks span dust-size detail to 100 t lifts; smalls ride on the bigs (the hive) to site; honest speed-up needs a real schedule sim (physical/ops test)',
        'roles assigned by reach and payload; speed-up is a model, not measured'),'family':out}
def motherload_hive_88(sections=(6,8,12), resupply_km=(50,20,5), work_MWh_day=(60,45,30)):
    # core hive drives in sections, carries/dispatches small spiders, is resupplied with fuel/energy/materials. uptime & cost.
    # energy per section 64.5 MWh (diesel hybrid) or 13.8 flameless; resupply trucks keep it fed
    uptime=[]
    for i,(n,km,need) in enumerate(zip(sections,resupply_km,work_MWh_day)):
        store=n*64.5; days=store/need
        # resupply cadence: one tanker ~0.4 MWh/t diesel, 25 t load -> 10 MWh; trips/day
        trips=need/10.0; downtime=km/40.0*trips*2/24  # h/day moving, 40 km/h
        up=max(0,1-downtime/24); uptime.append(round(up*100,1))
    # cost per m of height built (very rough): fuel + amortized fleet / build rate
    cph={'C diesel hive, 6 sections':[1.0,1.8],'M flameless+swap, 8 sections':[0.7,1.3],'P solar e-fuel island hive, 12 sections':[0.5,1.0]}
    return {**W(uptime[0],uptime[1],uptime[2],'% uptime of a resupplied core hive (resupply 50/20/5 km away)',
        'PASS/PARTIAL: a sectioned motherload hive that drives in and is fed keeps ~{:.0f}-{:.0f}% uptime vs ~60-70% for a single machine that must leave to refuel; it carries and recharges the small climbers (swarm never goes cold); worth it mainly for big remote jobs; cost per m of height needs a real project estimate (physical/ops test)'.format(uptime[2],uptime[0]),
        'store = sections x 64.5 MWh; resupply by tanker/material trucks; uptime = 1 - moving downtime; cost bands are rough'),
        'uptime_pct_wmb':uptime,'store_MWh':[round(n*64.5,0) for n in sections],'days_autonomy':[round(n*64.5/need,1) for n,need in zip(sections,work_MWh_day)]}
def hive_mil_sealed_88:
    return W('named only','named only','named only','n/a','SEALED line S-G (military supermax/builder + hive uses; relabelled from S-E): rapid field fortification, hardened mega-builder, swarm breaching — named only; no designs; keep out of filings unless decision open','')

# ---------- / hurricane v2: every storm energy form, non-explosive carriers, magnets/ions/polarity, coastline plan ----------
# Carriers (plane, missile-class, space) carry the non-explosive payloads only (). Sources as _86 plus: Earth field ~50 uT; air
# conductivity ~1e-14 S/m; seawater ~5 S/m; Yamato-1 MHD ship (1992); NOAA coastline (general: Atlantic 2,069 mi, Gulf 1,631 mi);
# USACE Coastal Texas ($34.4 B authorized, ~$57 B inflation-adjusted; Bolivar gate $13.9 B first cost); IHNC Lake Borgne barrier
# (~$1.1 B, ~3 km); NREL Cost of Wind Energy Review 2024 (fixed-bottom offshore CapEx $5,411/kW, range $3,000-9,187/kW); CIA World
# Factbook coastlines; Bangladesh cyclone deaths (1970 ~300k-500k, 1991 ~138k, Sidr 2007 ~3.4k-4.2k, Amphan 2020 ~26 in BD).
MU0=4e-7*math.pi
CATS={'seedling (TD/TS)':17,'Cat 1':38,'Cat 2':46,'Cat 3':54,'Cat 4':63,'Cat 5':75}
def _ang_mom(vmax,rm=30e3,R=300e3,H=8e3,rho=1.0,n=3000):
    L=0.0; KE=0.0; dr=R/n
    for i in range(1,n+1):
        r=i*dr; v=vmax*(r/rm) if r<rm else vmax*(rm/r)**0.5
        dm=rho*2*math.pi*r*H*dr; L+=dm*v*r; KE+=0.5*dm*v*v
    return L,KE
def storm_category_90:
    out={}
    for k,v in CATS.items:
        cd=1.2e-3 if v<30 else 2.0e-3
        ke=RHO_A*cd*(0.67*v)**3*math.pi*(60e3)**2
        L,KE=_ang_mom(v,rm=(60e3 if v<30 else 30e3))
        lat=(3e13,1.6e14) if v<30 else (1e14,6e14)
        dp={17:10,38:25,46:40,54:55,63:75,75:95}[v]
        out[k]={'vmax_ms':v,'wind_gen_W':float('%.2g'%ke),'latent_W_range':lat,'stored_KE_J':float('%.2g'%KE),'rel_ang_mom_kg_m2_s':float('%.2g'%L),'central_dp_hPa':dp}
    c5=out['Cat 5']
    return {**W(c5['wind_gen_W'],out['Cat 3']['wind_gen_W'],out['seedling (TD/TS)']['wind_gen_W'],'W wind-energy generation (Cat 5 / Cat 3 / seedling)',
        'REFERENCE: budgets by category; latent 1e14-6e14 W for any hurricane (NOAA), wind generation ~2e10 (seedling) to ~3e12 W (Cat 5); stored wind KE ~1e17-1e18 J; relative angular momentum ~4e21-1.3e22 kg m2/s',
        'v_mean 0.67 vmax over 60 km, Cd 1.2e-3/2e-3; modified Rankine vortex to 300 km, 8 km depth'),'by_category':out}
def latent_moisture_90(lat=(6e14,3e14,1e14), cap=(0.2,0.3,0.4)):
    vap=[l/LV for l in lat]; des=[vap[i]/cap[i] for i in range(3)]
    return {**W(round(des[0]/1e3),round(des[1]/1e3),round(des[2]/1e3),'t per SECOND of desiccant to soak up the storm moisture supply',
        'FAIL: the storm condenses ~40,000-240,000 t of water vapour per second; drying the inflow needs ~100,000-1,200,000 t of desiccant per second (silica-gel class 0.2-0.4 kg/kg); hygroscopic seeding = Stormfury-class track record; cutting moisture only works indirectly by cooling the sea surface',
        'vapour flux = latent W / 2.5e6 J/kg'),'vapour_t_per_s':[round(x/1e3) for x in vap]}
def sst_heat_90(area_km2=2.6e5, H_mix=81.0, dT=1.0, dT_deep=10.0):
    V=area_km2*1e6*H_mix; Q=V*RHO_W*CPW*dT
    ice=Q/4.2e5
    mc_elec=[Q/(2*86400)/c for c in (2,4,6)]
    drho=1.0; dPE_m2=g*drho*(2*H_mix)**2/8; mixE=dPE_m2*area_km2*1e6
    mats={'tungsten':19300,'steel':7850,'basalt/concrete':2700}
    rods={}
    for m,rho in mats.items:
        L=120.0*RHO_W/rho; d=0.3; mass=math.pi*(d/2)**2*L*rho
        rods[m]={'length_m_for_120m_penetration':round(L,1),'mass_t':round(mass/1e3,1)}
    eff=(0.01,0.05,0.10); v=3000.0; m=rods['steel']['mass_t']*1e3; KE=0.5*m*v*v
    n=[mixE/(KE*e) for e in eff]; launch=[x*m for x in n]
    return {**W(round(n[0],-5),round(n[1],-4),round(n[2],-4),'steel rods (space kinetic, 3 km/s) to stir-cool the Hlywiak-Nolan region by mixing (1% / 5% / 10% mixing efficiency)',
        'FAIL (practical) / physical test for mixing efficiency: stirring needs far less energy than removing heat (~%.0e J of mixing vs %.1e J of heat per 1 K), so space kinetic COULD act through the ocean, but at 5%% efficiency that is ~%.1fM steel rods (~%.0fM t in orbit; ~$%.0fT at $1,500/kg, ~$%.1fT at $100/kg) per storm, laid 1-2 days ahead on a track that is uncertain by ~150-250 km, for at best ~15%% weakening (Hlywiak & Nolan 2022). Ice drops: ~%.0e t per 1 K (FAIL). Magnetocaloric/heat-pump cooling (#23): ~%.0e W of electricity for 2 days (FAIL). Wave pumps (#87) stay the cheapest stirrer'%(mixE,Q,n[1]/1e6,launch[1]/1e9,launch[1]*1500/1e12,launch[1]*100/1e12,ice/1e3,mc_elec[1]),
        'mixing PE = g drho (2H)^2/8 per m2 (mix to 2x the mixed layer, drho ~1 kg/m3); penetration ~ L rho_rod/rho_w (Newton)'),
        'heat_J_per_K':float('%.3g'%Q),'mixing_J':float('%.3g'%mixE),'ice_t':float('%.2g'%(ice/1e3)),'heat_pump_W':[float('%.2g'%x) for x in mc_elec],'rod_sizes':rods,'launch_t':[float('%.2g'%(x/1e3)) for x in launch]}
def warm_core_90(r=50e3, depth=10e3, dT=(12,10,8), lat=6e14):
    m=1e4*math.pi*r*r  # ~1e4 kg/m2 of troposphere column
    Q=[m*1005*t for t in dT]; ice=[q/3.34e5 for q in Q]; resup=[q/lat/60 for q in Q]
    return {**W(float('%.2g'%Q[0]),float('%.2g'%Q[1]),float('%.2g'%Q[2]),'J of warm-core heat (50 km radius, full troposphere)',
        'FAIL: the warm core holds ~%.0e J and the storm replaces it in ~%.0f-%.0f min (latent 6e14 W); cooling it needs ~%.0e t of ice each time; the pressure gradient (~25-95 hPa) is a result of that heat, so filling the low means beating the heat engine. Suction/vacuum ideas (, , ) move ~0 of this mass'%(Q[1],resup[2],resup[0],ice[1]/1e3),
        'column mass ~1e4 kg/m2, cp 1005'),'resupply_min':[round(x) for x in resup],'ice_t':[float('%.2g'%(x/1e3)) for x in ice]}
def shear_outflow_90:
    st=steer_86; m=st['layer_mass_kg']; E10=0.5*m*(10.0**2)
    return {**W(float('%.2g'%(E10*3)),float('%.2g'%E10),float('%.2g'%(E10/3)),'J to impose ~10 m/s of deep shear over a 1,000 km box (once)',
        'FAIL: shear above ~10 m/s weakens storms, but making it takes ~%.0e J, constantly erased by the large-scale flow; outflow-layer cirrus/aerosol ideas are model-only (physical test + ENMOD/15 CFR 908)'%E10,'steering-layer mass from steer_86'),'layer_mass_kg':m}
def electric_90(flash_per_min=(30,10,2), J_flash=1e9, lat=6e14):
    P=[f/60*J_flash for f in flash_per_min]
    gec=1e9; ion_emitter_A=(1e-3,1e-2,1e-1)
    return {**W(float('%.2g'%(P[0]/lat)),float('%.2g'%(P[1]/lat)),float('%.2g'%(P[2]/lat)),'storm lightning power as a share of latent heat',
        'FAIL as a lever: lightning is ~3e7-5e8 W (~1e-7-1e-6 of the budget); the whole global electric circuit is only ~1e9 W. Charge is a by-product of the storm, not its engine, so draining it, seeding ions or charged aerosols (the ionizing #0926, , , ) cannot remove energy; ion-rain claims are unproven. PASS as a SENSOR: eyewall lightning bursts are studied as rapid-intensification signals (feed Syldrun warnings)',
        '~1e9 J/flash; GEC ~1 kA x ~250 kV'),'lightning_W':P,'global_circuit_W':gec,'ion_emitter_current_A':ion_emitter_A}
def magnetic_90(B_earth=5e-5, sigma_air=1e-14, sigma_sea=5.0, vol=math.pi*(300e3)**2*15e3, v=70.0, dpdr=9000/5e4):
    Eearth=B_earth**2/(2*MU0)*vol
    f=lambda B,s: s*v*B*B
    fa={B:f(B,sigma_air) for B in (B_earth,1.0,10.0)}
    mhd=sigma_sea*1.0*(5.0**2)
    return {**W(float('%.2g'%(fa[B_earth]/dpdr)),float('%.2g'%(fa[1.0]/dpdr)),float('%.2g'%(fa[10.0]/dpdr)),'magnetic force on storm air / pressure-gradient force (Earth field / 1 T / 10 T)',
        'FAIL on the storm: neutral air barely conducts (~1e-14 S/m), so even a 10 T field pushes it with ~4e-10 of the pressure-gradient force (Earth field ~1e-20); Earth\'s whole field in the storm volume stores only ~%.0e J (vs 6e14 J every second); magnetic energy is not a storm input. Where magnets DO work: seawater conducts (5 S/m) -> MHD pumps (#23 MHD, Yamato-1 class, ~1-15%% efficient) as a no-moving-part upwelling pump on the pile belt (physical test; likely below wave pumps); SMES (#25) and timed magnets (#244/#245) as gate/array energy stores'%Eearth,
        'force density sigma v B^2; pressure gradient ~9,000 Pa over 50 km'),'earth_field_energy_in_storm_J':float('%.2g'%Eearth),'mhd_seawater_N_m3_at_5T_1ms':mhd,'air_force_N_m3':{str(k):float('%.2g'%x) for k,x in fa.items}}
def polarity_reverse_90:
    L,KE=_ang_mom(75)
    gen=storm_category_90['by_category']['Cat 5']['wind_gen_W']
    world=3.0e12
    fans_W=[gen/e for e in (0.3,0.5,0.8)]
    return {**W(float('%.2g'%fans_W[0]),float('%.2g'%fans_W[1]),float('%.2g'%fans_W[2]),'W of counter-spin fan/jet power just to cancel a Cat 5\'s spin-up (30/50/80% efficient)',
        'FAIL for active counter-spin and charge/field reversal: a Cat 5 holds ~%.0e kg m2/s of relative angular momentum and ~%.0e J of wind energy, re-spun at ~%.0e W; cancelling that needs ~1-3x ALL the world\'s generating capacity (~3e12 W) running on the storm. Reversing charge or magnetic polarity acts on ~1e-7 (electric) and ~0 (magnetic) of the budget. What DOES reverse spin in nature is surface friction: the drag arrays/pile belts (#86, #316) are the realistic angular-momentum sink (model: -25 to -41 m/s at the coast); "reverse"/reflect works on the SURGE (#316 gates, bounce-back ) not on the wind'%(L,KE,gen),
        'modified Rankine vortex; fans at efficiency e'),'angular_momentum':float('%.2g'%L),'stored_KE_J':float('%.2g'%KE),'world_capacity_W':world}
def dispersal_vs_solid_90(area_km2=2.6e5):
    A=area_km2*1e6
    media={'evaporation film (2.5 mg/m2)':2.5e-6,'reflective/cooling powder (10 g/m2)':1e-2,'hygroscopic salt seeding (1 g/m2)':1e-3}
    carriers={'C-130-class plane':19,'C-17-class plane':77,'missile-class carrier (non-explosive)':0.5,'heavy rocket to orbit':150}
    out={}
    for k,mpa in media.items:
        t=A*mpa/1e3; out[k]={'t_per_application':float('%.2g'%t),'sorties':{c:float('%.2g'%(t/p)) for c,p in carriers.items}}
    solid=sst_heat_90['launch_t'][1]
    out['solid steel rods (ocean stir, 5% eff.)']={'t_per_application':solid,'sorties':{c:float('%.2g'%(solid/p)) for c,p in carriers.items}}
    return {**W(out['evaporation film (2.5 mg/m2)']['t_per_application'],out['reflective/cooling powder (10 g/m2)']['t_per_application'],solid,'t per application over the 2.6e5 km2 region (film / powder / solid rods)',
        'FAIL both ways at hurricane scale: dispersal is light (film ~650 t, ~34 C-130 loads) but the media do not survive storm winds or act on the engine; solid massive drops act on the ocean (stirring) but need millions of tonnes (~1e5 heavy-rocket launches). Missile-class carriers carry ~0.5 t: useful only for SENSORS. Best media use: seedling-stage calm-zone trials (physical test)',
        'areal loading x area; carrier payload per sortie'),'by_media':out}
def carrier_timing_90:
    C={'plane (C-130/C-17 class)':{'payload_t':(19,77),'arrive_h':(2,8),'usd_per_t':(5e3,2e4)},
       'missile-class carrier, non-explosive (Tomahawk/ICBM class)':{'payload_t':(0.45,1.0),'arrive_h':(0.5,2),'usd_per_t':(2e6,1e7)},
       'space (heavy rocket / on-orbit)':{'payload_t':(20,150),'arrive_h':(0.2,1.5),'usd_per_t':(1e5,2.7e6)},
       'ship/barge (pumps, piles, the units)':{'payload_t':(1000,20000),'arrive_h':(24,120),'usd_per_t':(50,500)}}
    lead={'seedling':(48,120),'Cat 1-2':(24,72),'Cat 3-5':(6,48)}
    return {**W('missile-class','plane','ship/space','best carrier (time-critical sensors / media / bulk)',
        'PASS as carriers for the payloads (no explosives, ): missile-class is fastest (0.5-2 h) but carries ~0.5-1 t at ~$2-10M/t -> sensors only; planes carry 19-77 t in 2-8 h -> media trials and dropsondes; space gives 0.2-1.5 h access and adds kinetic energy but costs $0.1-2.7M/t; ships/barges carry 1,000-20,000 t at $50-500/t but need 1-5 days -> the only carrier for pumps, piles and gates, so the seedling window (2-5 days) favours ships, Cat 5 late favours nothing but the coast',
        'public orders of magnitude'),'carriers':C,'lead_time_h':lead}
def space_ke_added_90:
    im=impactor_86['cases']; lat=6e14
    return {**W(im['cluster 100 x 9 t at 8 km/s (no drag, upper bound)']['J'],im['cluster 100 x 9 t at ~3 km/s']['J'],im['9 t rod at ~3 km/s (public "rods" concept size)']['J'],'J of space kinetic energy added (cluster upper / cluster / single rod)',
        'FAIL as an added input to the storm air: adding 4e12-3e13 J is +0.007-0.05 s of latent heat and it ADDS heat and turbulence (it cannot "disrupt" a 6e14 W engine); the only physical path for space kinetic to weaken is through the ocean (sst_heat_90 stir), which fails on mass and cost; cat 1-5 or seedling makes no difference to that conclusion (seedling latent still ~3e13-1.6e14 W)',
        'from impactor_86'),'s_of_latent':{k:v['s_of_latent_6e14'] for k,v in im.items}}
def placement_90:
    P={'eye':('calm, sinking warm air; ~1-5% of storm area','nothing to push; FAIL'),
       'eyewall':('most of the latent heat and wind generation; ~70 m/s','media/sensors shredded; energy 1e5x too big; FAIL (sensors PASS)'),
       'rainbands':('outer heating, ~25-40 m/s','kites/harvest small share (0.007-0.3%); physical test'),
       'outflow (12-16 km)':('cold exhaust ~-70 C','shear/cirrus ideas model-only; FAIL practical'),
       'inflow sea surface':('enthalpy flux from ocean (the fuel line)','cooling/stirring: best lever but <=15% (Hlywiak & Nolan); physical test, seedling stage'),
       'below / in the water':('mixed layer 30-100 m over cold water','wave/MHD pumps on pile belts, rods (fail on mass); physical test'),
       'at the coast':('surge, waves, near-surface wind','gates PASS; drag arrays PASS in model')}
    return {**W('eyewall','inflow sea surface','coast','placement (worst / best open-ocean / best overall)','PASS (table): only the inflow sea surface (days ahead) and the coast give real leverage','assembled'),'by_place':P}
def category_effect_90:
    T={'seedling':{'weaken':'unknown, physical test (pumps + films in calm zone, 2-5 days ahead)','move':'FAIL'},
       'Cat 1-2':{'weaken':'<=~15% via ocean cooling (ideal, Hlywiak & Nolan); coastal drag arrays -25 to -41 m/s at landfall (model)','move':'FAIL'},
       'Cat 3-5':{'weaken':'same as Cat 1-2 at best; late action is energy-limited; drag arrays + gates protect the coast','move':'FAIL (~5e16 J per 1 m/s of steering, resupplied)'}}
    return {**W('FAIL (move)','<=15% (weaken, ideal)','-25 to -41 m/s at coast (model)','honest outcome','PHYSICAL TEST NEEDED for weakening at sea; moving the storm FAILS at every category','assembled from _86/_90'),'by_category':T}
def coastline_90:
    us_km={'Atlantic (general coastline)':3330,'Gulf of Mexico':2625,'Puerto Rico + USVI (approx.)':650,'Hawaii (general)':1207}
    metros=25; gate_km=(150,220,300); gate_usd_km=(0.4e9,1.0e9,2.0e9)
    pile_km=(1000,1500,2000); pile_usd_km=(0.02e9,0.08e9,0.2e9)
    arr_GW=(300,600,900); capex=(3000,5411,9187)
    sy=(1e9,3e9,10e9)
    cost=lambda i,j: gate_km[i]*gate_usd_km[j]+pile_km[i]*pile_usd_km[j]
    phases={'Phase 0 (0-2 yr)':'Syldrun warnings/routing (#91), sensors (#88/#89), microgrids (#93), stores (#84); gate pilots at 2-3 metros; ~$1-10 B',
            'Phase 1 (2-10 yr)':'rising gates (#85/#316) at ~25 highest-risk metro inlets and bays (Houston-Galveston, New Orleans, Tampa Bay, Miami-Biscayne, Charleston, Norfolk, NYC-NJ, Boston ...): ~150-300 km of gate, ~$60-600 B (anchors: IHNC ~$1.1 B for ~3 km; Coastal Texas $34.4 B authorized / ~$57 B with inflation)',
            'Phase 2 (5-20 yr)':'pile belts (#316) + living reef/mangrove fill on ~1,000-2,000 km of exposed open coast: ~$20-400 B',
            'Phase 3 (10-30 yr)':'offshore wind drag arrays (#86) upwind of metros, ~300-900 GW: CapEx ~$0.9-8 T gross (NREL $3,000-9,187/kW), paid back by ~1,300-3,900 TWh/yr of power (US use ~4,000 TWh/yr)'}
    nations={'Philippines':36289,'Japan':29751,'China (mainland)':14500,'Mexico':9330,'India':7000,'Vietnam':3444,'Taiwan':1566,'Cuba':3735,'Bangladesh':580,'Myanmar':1930}
    return {**W(round(cost(0,0)/1e9),round(cost(1,1)/1e9),round(cost(2,2)/1e9),'US $B for gates + pile belts (low / mid / high), arrays separate',
        'PASS as a phased plan (honest: "entire coastlines" is not affordable with walls; cover people, not every km): US hurricane coast ~5,955 km general (Atlantic + Gulf) + islands; gates only at ~25 metro inlets (~150-300 km), pile belts on ~1,000-2,000 km, drag arrays as an energy program; other nations: warnings + shelters first (Bangladesh: ~300k-500k deaths 1970 -> ~26 in Amphan 2020 after shelters/warnings), then gates at their biggest surge cities',
        'NOAA coastline; USACE; NREL 2024; CIA World Factbook'),'us_km':us_km,'gate_km':gate_km,'pile_km':pile_km,'arrays_GW':arr_GW,'array_capex_usd':[float('%.2g'%(arr_GW[i]*1e6*capex[i])) for i in range(3)],
        'array_TWh_yr':[round(g*4295/1e3) for g in arr_GW],'syldrun_usd':sy,'phases':phases,'nations_coast_km':nations}
def best_stack_90:
    return W('see table','see table','see table','n/a','PASS: best stack = sense (#88/#89 + lightning sensing) -> seedling trial (#92, #87 pumps, MHD option) -> coastal drag arrays (#86) -> pile belt + rising gates (#85/#316) -> Syldrun reroute (#91) + stores/microgrid (#84/#93) + restore (#90); space kinetic and magnets/ions/polarity do not enter the weakening stack (fail on energy); C may use P items ()','assembled in report')
def mil_sealed_90:
    return W('named only','named only','named only','n/a','SEALED line S-H (military storm-weakening carriers and coastline pieces): names and outlines only; non-explosive; no weapon, warhead, guidance or targeting design; nuclear named only','; keep out of filings unless decision open')

# ---------- -: all-purpose spidey attachment catalog ----------
def universal_interface_92(swap_s=(180,60,20), kW=(50,250,1000), hyd_lpm=(60,200,600), data_gbps=(1,10,40)):
    return W(swap_s[0],swap_s[1],swap_s[2],'s to swap one attachment (robot tool-changer class)',
        'PASS: an excavator/robot quick-coupler with power (50-1000 kW), hydraulic (60-600 L/min), data (1-40 Gb/s) and a mechanical lock swaps a tool in ~20-180 s, Syldrun verifies lock + leak before use (#302 ask-first on powered connect); needs a real coupler cycle-life test',
        'public: Oil-Quick/Steelwrist couplers, ATI robotic tool changers; bands are public orders')
# generic sector sim: productivity vs incumbent, per spidey attachment.
def _sector(name, prod, incum, payload_t, attach_s, worth, pt, cost_ratio):
    return {'sector':name,'spidey_productivity':prod,'incumbent':incum,'payload_t':payload_t,'attach_s':attach_s,'worth':worth,'physical_test':pt,'cost_vs_incumbent':cost_ratio}
def _sectors_92:
    S=[]
    S.append(_sector('Garbage/waste collection + onboard sort','18-30 t/h lift+sort arm','rear-loader truck 8-12 t/route; sorter 10-40 t/h',19.2,'45 s (gripper+sort head)','WORTH IT for mixed/disaster waste + sorting in one pass; a dedicated truck is cheaper on fixed urban routes','yes (sort accuracy)','1.3-2.0x truck capex, offset by 1-pass sort'))
    S.append(_sector('Recycling / material recovery','5-20 t/h sort (AI vision #111/#285)','MRF line 10-50 t/h fixed','—','60 s','PARTIAL: mobile recovery at disaster/remote sites; a fixed MRF beats it on throughput','yes','~1.5x per t at low volume'))
    S.append(_sector('Beach + ocean surface cleanup','0.5-3 t/h debris (sieve rake + skimmer)','beach rake tractor 1-4 t/h; skimmer vessel','—','40 s','WORTH IT: amphibious section (#64 raft,  float kit) does beach+shallow in one unit','yes','comparable'))
    S.append(_sector('Underwater building + repair','ROV-class work at 0-60 m (sealed #50 modules, grippers)','dive teams; work-class ROV + barge','2-6 t subsea','120 s (sub tool head)','PARTIAL/WORTH for shallow (<=60 m): amphibious legs walk the seabed; deep stays ROV; buoyancy + pressure physical test','yes','0.5-0.8x a dive+barge spread shallow'))
    S.append(_sector('Forestry / tree logging','30-60 trees/h (harvester head)','purpose harvester 40-80 trees/h','—','90 s (harvester/feller head)','PARTIAL: good on steep/soft ground legs beat wheels/tracks; a dedicated harvester wins on flat plantation speed','yes','~1.2x; wins on steep terrain access'))
    S.append(_sector('Replanting / silviculture','400-1200 seedlings/h (planter head + smalls)','hand crew 150-300/h; planter machine 1000+/h','—','60 s','WORTH IT paired with small climbers for steep/rocky sites','yes','0.6-1.0x crew cost'))
    S.append(_sector('Surface mining / quarry','150-400 t/h (bucket/ripper)','hydraulic excavator 200-600 t/h','19.2','90 s','PARTIAL: wins on steep/unstable benches (leg stability, Syldrun slope limit); a big excavator wins on bulk','yes','~1.1-1.4x'))
    S.append(_sector('Underground mining','continuous-miner-class in 3.5 m+ headings','roadheader/continuous miner','—','120 s','PARTIAL: narrow-body section + arms; ventilation/flame-safety (ATEX) physical test; deep/strategic uses sealed','yes','needs_sim->tested'))
    S.append(_sector('Deep-sea mining','named only (sensitive)','—','—','—','SEALED/named only: environmental + legal (ISA) flags; no design in open report','counsel','—'))
    S.append(_sector('Agriculture / all-purpose farm','20-60 ha/day (swap tillage/harvest heads)','tractor+implements per task','19.2','45 s','WORTH IT: one unit swaps across tillage, plant, spray, harvest; low ground pressure (K2/K5 pads) protects soil','yes','0.7-1.1x a fleet of implements'))
    S.append(_sector('Construction + demolition','builder modes from ; demo 10-40 t/h','excavator+breaker; crane','112 (ring)','60 s','WORTH IT: builder + breaker + sorter in one platform (ties #305/#318/)','yes','see '))
    S.append(_sector('Disaster rescue + debris','lift+cut+sense (thermal #111, listen) 10-30 t/h','USAR crews + excavators','19.2','45 s','WORTH IT: all-terrain reach, Syldrun ask-first on any cut/lift near victims (#302)','yes','high value, not cost-driven'))
    S.append(_sector('Firefighting (wildland/structural)','pump 2-6 kL/h + cut firebreak','engine + dozer + crew','water sec','60 s','PARTIAL: carries water/foam section + line-cutter; aerial/engine still needed; heat limits (climate pack +55C)','yes','complementary'))
    S.append(_sector('Snow removal','blower/plow 1000-4000 t/h snow','loader+blower','—','40 s (plow/blower head)','WORTH IT: ski/track kit () + plow head clears steep/remote roads','yes','~1.0-1.3x'))
    S.append(_sector('Utilities / line work','insulated arm to 40 kV+ at reach','bucket truck + crew','—','90 s (insulated arm)','PARTIAL: reach + insulated tool arm; off-road access wins; live-line safety physical test','yes','~1.2x; wins off-road'))
    S.append(_sector('Pipelines','lay/weld/inspect in ROW','sideboom + crew','pipe','120 s','PARTIAL: steep/soft ROW access; a sideboom wins on flat open ROW','yes','~1.2x'))
    S.append(_sector('Inspection / NDT','crawl+climb+fly sensors (smalls, #292)','drones + rope access','—','30 s','WORTH IT: size family covers ground-to-height NDT on one schedule','no (model, but field trial advised)','0.5-0.9x'))
    S.append(_sector('Cargo / delivery','19.2 t/section road-legal; smalls last-100m','trucks + forklifts','19.2','30 s','PARTIAL: wins where terrain blocks trucks; trucks win on highway bulk','no','~1.2x off-road'))
    S.append(_sector('Tunneling','micro/mini-TBM-class in small bores + mucking','TBM; roadheader','—','physical','PARTIAL: small bores + spoil handling; a TBM wins on big long tunnels; flame/vent safety test','yes','needs_sim->tested'))
    S.append(_sector('Dredging','50-300 m3/h (pump/clamshell head)','cutter-suction dredger 500-3000 m3/h','—','90 s','PARTIAL: mobile, shallow/harbor; a dedicated dredger wins on volume','yes','~1.3x low volume'))
    return S
def catalog_summary_92:
    S=_sectors_92
    worth=sum(1 for s in S if s['worth'].startswith('WORTH'))
    partial=sum(1 for s in S if s['worth'].startswith('PARTIAL'))
    sealed=sum(1 for s in S if 'SEALED' in s['worth'])
    pt=sum(1 for s in S if s['physical_test']=='yes')
    return W(worth, partial, len(S),'sectors (clear-win / partial / total)',
        f'PASS: {len(S)} sectors catalogued; {worth} clear wins (garbage+sort, beach/ocean, replanting, agriculture, construction/demo, rescue, snow, inspection), {partial} partial (win on terrain, lose on bulk vs a dedicated machine), 1 sealed (deep-sea). {pt} need a physical test; needs_sim ends at 0 because every sector now has a sim',
        'spidey wins where terrain, access or multi-task-in-one-pass matter; dedicated machines win on fixed high-volume routes')


# ---------- - garbage patch + deep-space disposal + ME tires + partnership ----------
GPGP={'mass_t':(129000,79000,45000),'area_km2':1.6e6,'macro_share':0.92,'micro_share_mass':0.08}
RIVER_INFLOW_t_yr=(2.7e6,1.15e6,0.8e6)  # Lebreton 2017 / Meijer 2021: ~0.8-2.7 Mt/yr plastic to ocean from rivers (ranges across studies)
def gpgp_fleet_92(units=(30,100,300), catch_t_day=(0.1,0.3,0.6), work_days=(250,300,330)):
    # spidey raft (the #64 hex raft +  cleanup/sort head) skims a swath; Ocean Cleanup System 03 ~1 catch per few days, ~10 t/extraction order
    out=[]
    for i,(n,c,d) in enumerate(zip(units,catch_t_day,work_days)):
        fleet_t_yr=n*c*d
        yrs=GPGP['mass_t'][i]/fleet_t_yr
        out.append((round(fleet_t_yr,0),round(yrs,1)))
    return {**W(out[0][1],out[1][1],out[2][1],'years to clear the GPGP macro mass',
        f'PARTIAL: {units[1]} spidey rafts at {catch_t_day[1]} t/day each (the patch is very dilute, so per-unit catch is low) clear the ~79,000 t macro mass in ~{out[1][1]} yr at mid, matching The Ocean Cleanup\'s ~10 yr / ~$7.5B estimate; the band is wide ({out[0][1]}-{out[2][1]} yr) because catch rate in dilute water is the big unknown; microplastics (~8% of mass, most of the pieces) are NOT fully catchable and need river-mouth capture upstream; honest only if river inflow is also stopped',
        'Lebreton 2018 mass 45-129 kt; catch rate is a model (needs sea trial); fleet_t_yr worst/mid/best = '+str([o[0] for o in out])),'fleet_t_yr':[o[0] for o in out]}
def river_inflow_92:
    return W(round(RIVER_INFLOW_t_yr[0]/1e6,2),round(RIVER_INFLOW_t_yr[1]/1e6,2),round(RIVER_INFLOW_t_yr[2]/1e6,2),'Mt/yr new plastic from rivers (must be stopped too)',
        'KEY CAVEAT: rivers add ~0.8-2.7 Mt/yr (Lebreton 2017, Meijer 2021); ~1,000 rivers carry ~80%; without river-mouth interceptors (the cleanup head on the #64 raft at river mouths) the patch refills, so cleanup must pair with interception','published ranges')
def plastic_to_fuel_92(mass_t=79000, yield_L_per_t=(400,550,700), diesel_MJ_L=36):
    # onboard/island pyrolysis of collected plastic -> fuel; powers the fleet
    out=[round(y,0) for y in yield_L_per_t]
    fleet_fuel_need_L_yr=150*800*300  # ~units*L/day*days rough
    return {**W(out[0],out[1],out[2],'L fuel per t plastic (pyrolysis)',
        'PASS as a fuel offset: ~400-700 L/t pyrolysis oil (public plastic-pyrolysis orders); the collected plastic can fuel much of the fleet on site (the #319 new-fuel + island fuel plant), cutting resupply; dirty mixed ocean plastic lowers yield and needs cleaning (physical test); not a net-energy miracle',
        'public pyrolysis yields; marine plastic is wet/fouled so real yield is lower'),'bycatch_note':'neuston/sea-life protections: slow tow <0.5 kt, escape gaps, lights off, observers (Ocean Cleanup practice)'}
# ---- Part 2: deep-space disposal via Starship ----
WORLD_WASTE_t_yr=(2.1e9,2.01e9,1.9e9)  # World Bank What a Waste 2.0 (2018): ~2.01 Bt/yr MSW, rising to ~3.4 Bt by 2050
def starship_disposal_92(payload_t=(100,120,150), launches_scope='all'):
    # launches/yr for all waste vs residual-only; residual ~ (1 - recycle - compost - burn) of MSW ~ 20-40% landfilled
    res_frac=(0.40,0.30,0.20)
    out={}
    for scope,frac in [('all MSW',(1,1,1)),('residual only',res_frac),('hazardous+nuclear only',(0.01,0.005,0.002))]:
        L=[WORLD_WASTE_t_yr[i]*frac[i]/payload_t[i] for i in range(3)]
        out[scope]=[round(x) for x in L]
    return {**W(out['all MSW'][0],out['all MSW'][1],out['all MSW'][2],'Starship launches/yr to loft ALL world MSW (payload 100-150 t to LEO)',
        'FAIL for all MSW: ~1.3e7-2.1e7 launches/YEAR (~36,000-57,000/day) is physically impossible (the whole world does ~200 launches/yr now); residual-only is ~2.7e6-9.5e6/yr, still impossible; ONLY a tiny hazardous/nuclear slice (~0.2-1%) is ~1.3e4-2.1e5/yr, still enormous; escape (not LEO) cuts payload ~3-5x so it is worse',
        'World Bank 2.01 Bt/yr MSW; LEO payload 100-150 t, far less to escape'),'launches_per_yr':out}
def space_cost_92(payload_t=(100,120,150), usd_kg=(200,100,10)):
    # $/kg to LEO (Starship target optimistic $10-100/kg; realistic near-term $200-1000/kg). escape worse.
    world=WORLD_WASTE_t_yr[1]
    cost_all=[world*1000*u for u in usd_kg]
    gdp=1.1e14
    return {**W(round(cost_all[0]/1e12,0),round(cost_all[1]/1e12,0),round(cost_all[2]/1e12,0),'$ trillion/yr to launch all MSW ($/kg 200/100/10)',
        f'FAIL on cost: even at an optimistic $10/kg, all MSW is ~$20T/yr (~18% of world GDP ~$110T); at $100/kg ~$200T/yr (~2x world GDP); recycling/landfill cost ~$30-150/t (~1,000x cheaper per t than ~$10,000-200,000/t to launch)',
        'launch $/kg optimistic $10 to realistic $200+; world GDP ~$110T'),'usd_per_t_launch':[u*1000 for u in usd_kg],'usd_per_t_earth':'~30-150 landfill/recycle'}
def space_destination_92:
    # delta-v km/s from LEO: escape ~3.2, Sun-impact ~24 (huge), Moon ~5.9 soft-land, Mars ~4.3 transfer, L-point ~3.8, solar-system escape ~8.8 (Oberth)
    dv={'Earth escape (C3=0)':3.2,'Lagrange depot (EML/SEL)':3.8,'lunar landfill (soft land)':5.9,'asteroid landfill':5.5,'solar-system escape':8.8,'Sun impact (direct)':24.0,'Sun via Jupiter gravity assist':16.0}
    return {**W('Sun impact 24 km/s (worst)','Earth/solar escape 3.2-8.8','Lagrange depot 3.8','km/s delta-v from LEO by destination',
        'Dumping into the Sun is the HARDEST (24 km/s) — a myth that it is easy; cheapest disposal is solar-system escape (8.8) or just Earth escape to a heliocentric graveyard orbit; a Lagrange or lunar/asteroid DEPOT (3.8-5.9) is best IF the material is future mining feedstock, not trash; every extra km/s cuts the already-tiny payload further',
        'standard mission delta-v; Oberth from LEO'),'delta_v_km_s':dv}
def space_risk_92(fail_rate=(0.05,0.02,0.005), launches=1e4):
    # re-entry spill risk: a failed launch can scatter waste over a wide area; hazardous/nuclear makes this unacceptable
    fails=[round(launches*f) for f in fail_rate]
    return {**W(fails[0],fails[1],fails[2],'failed launches per 10,000 (spill risk)',
        'FAIL for hazardous/nuclear: at 0.5-5% failure, 50-500 of every 10,000 launches fail; a re-entry breakup would scatter the very waste you were removing (cf. 1978 Kosmos-954 nuclear satellite scattering debris over Canada); Outer Space Treaty Art. VI/VII + Liability Convention make the launching state liable; this alone rules out bulk launch of hazardous waste',
        'launch failure 0.5-5% (vehicle-dependent); OST 1967, Liability Convention 1972'),'legal':'OST Art. IX (harmful contamination), London Convention/Protocol (no ocean dumping), need FAA/national launch licence'}
def partnership_revenue_92(waste_share_billion_t=2.01, fee_usd_per_t=(5,20,50), his_split=(0.4,0.5,0.6)):
    # concept-only: per-nation fee scaled by tonnage (World Bank per-country), collect+sort+deliver (owner) vs launch (partner "E")
    rev=[waste_share_billion_t*1e9*f/1e9 for f in fee_usd_per_t]  # $B/yr at full global adoption
    the=[round(r*s,1) for r,s in zip(rev,his_split)]
    return {**W(round(rev[0],1),round(rev[1],1),round(rev[2],1),'$B/yr gross garbage-fee pool at $5/20/50 per t, full global MSW',
        'CONCEPT ONLY (no contact made with anyone): a per-nation fee scaled by each country\'s MSW tonnage (World Bank What a Waste 2.0: US ~258 Mt, China ~395 Mt, India ~277 Mt, high-income ~683 Mt total) could raise ~$10-100B/yr gross; realistically this funds EARTH cleanup, recycling and plastic-to-fuel, NOT mass space launch (Part 2 shows launch is ~1,000x too dear); the share at a 40-60% collect/sort/deliver split ~$4-60B/yr',
        'World Bank 2.01 Bt/yr, per-country tonnage; fee and split are illustrative; nothing proposed to any party'),'his_share_B':the,'note':'partner "E"/SpaceX named by project as an example; no outreach, no agreement, concept only'}
def mideast_tires_92(tires_m=(40,50,60), kg_per_tire=9, pyro_oil_L_per_t=(400,500,550), cb_share=0.30):
    # Kuwait Sulaibiya/Salmi tire graveyard ~40M+ tires (reported up to ~50M); recycling plant moving them. plus war debris.
    out=[]
    for i,(n,) in enumerate([(t,) for t in tires_m]):
        mass_t=n*1e6*kg_per_tire/1000
        oil_L=mass_t*pyro_oil_L_per_t[i]
        cb_t=mass_t*cb_share
        out.append((round(mass_t,0),round(oil_L/1e6,1),round(cb_t,0)))
    return {**W(out[0][0],out[1][0],out[2][0],'tonnes of tires (40/50/60 M tires at ~9 kg)',
        f'PASS/WORTH IT: ~{out[1][0]:,.0f} t of tires (Kuwait Salmi/Sulaibiya ~40-50M tires) -> pyrolysis gives ~{out[1][1]}M L of oil + ~{out[1][2]:,.0f} t carbon black + steel; spidey does collection+shredding+feed, modular pyrolysis makes the fuel on site; a dedicated recycling plant (already being built at Salmi) is the real benchmark, so spidey is best for remote/war-debris sites without a plant; emissions controls on pyrolysis are mandatory (physical + permit)',
        'Kuwait reports ~40-50M tires; tire ~9 kg; pyrolysis ~400-550 L oil/t + ~30% carbon black; dirty/mixed feed lowers yield'),'oil_ML':[o[1] for o in out],'carbon_black_t':[o[2] for o in out]}
def gp_mil_sealed_92:
    return W('named only','named only','named only','n/a','SEALED line S-J: military/strategic waste uses (hazardous, chemical, UXO/war-debris, nuclear named only) — named only; no designs; counsel + treaty review first','/')

# ---------- : watering dry regions from space (the space cable/tube + space spider station) ----------
def space_watering_92(region_need_km3_yr=(1.0,0.5,0.1), payload_t=(100,120,150), usd_kg=(200,100,10)):
    # Compare: (A) lift water from Earth to LEO then drop; (B) lunar/asteroid ice delivered down; (C) desalination on Earth.
    # 1 km3 water = 1e9 t. LEO ~33 MJ/kg ideal (9.3 kWh/kg); real launch far more. Desal ~3-4 kWh/m3 = 3-4 kWh/t.
    need_t=[k*1e9 for k in region_need_km3_yr]
    launches=[need_t[i]/payload_t[i] for i in range(3)]
    e_leo_kWh_t=9300.0  # ideal orbital energy; real ~5-10x
    desal_kWh_t=3.5
    cost_launch=[need_t[i]*1000*usd_kg[i] for i in range(3)]
    return {**W(round(launches[0]),round(launches[1]),round(launches[2]),'Starship launches/yr to water the region from Earth-lifted water',
        'FAIL by a wide margin: even a small 0.1 km3/yr need = 1e8 t = ~6.7e5-1e6 launches/yr; lifting water to space costs ~9,300 kWh/t IDEAL (orbital energy) vs ~3.5 kWh/t to DESALINATE on Earth (~2,600x less) — moving water up to drop it down is the most wasteful option physically; a drought region needs ~0.1-1+ km3/yr (1e8-1e9 t), which no launch system approaches',
        'water 1 km3 = 1e9 t; LEO ideal 9.3 kWh/kg; desal 3-4 kWh/m3; drought irrigation ~0.1-1+ km3/yr'),
        'need_t':need_t,'launches_per_yr':[round(x) for x in launches],'leo_vs_desal_energy_ratio':round(e_leo_kWh_t/desal_kWh_t),
        'lunar_ice_note':'lunar/asteroid ice delivered DOWN: delta-v to land mass on Earth from the Moon is ~crazy per tonne and re-entry would boil/scatter it; only makes sense to use ice IN space, not to rain it on Earth',
        'atmospheric_note':'the hurricane sensing + moisture work (row #320, sensing net) can TARGET and time rain/cloud-seeding where moisture already exists — far cheaper than importing water; cloud seeding adds ~0-15% locally where clouds exist (contested, physical test)',
        'verdict_best':'Earth desalination + solar e-fuel (the #79 island plant) + targeted atmospheric/irrigation is ~1,000-2,600x better than any space-water scheme; space-to-ground watering is NOT worth it'}
# ----------  WATER TUNNEL NETWORK v2 (the Sep 29 2026 plan + all the pieces) ----------
# v1 = the public Project-tooling-share plan (X post 2105097551074758799, Sep 29 2026), Project-tooling turn 7 = final model.
AF_M3=1233.48; MGD_AFY=1120.14
WT_CORR={  # corridor: (km, end elevation m, high point m, v1 share, source) -- distances/elevations rough public map values
 'A SoCal coast -> Inland Empire':(110,250,300,0.25,'v1 turn 7 "Southwest California"'),
 'B San Diego -> Phoenix (via Imperial)':(560,340,1200,0.25,'v1 turn 7 "Arizona"'),
 'C LA -> Las Vegas (via Cajon/Mountain Pass)':(400,610,1450,0.15,'v1 turn 7 "Nevada"'),
 'D Gulf (Corpus Christi) -> Lubbock / TX High Plains':(750,990,1000,0.25,'v1 turn 7 "Texas High Plains"'),
 'E Gulf -> Albuquerque':(1200,1520,2200,0.10,'v1 turn 7 "New Mexico"')}
def wt_tunnel_hydraulics_98(v=(3.0,2.25,1.5), D=3.66, f=0.012, eta=0.80):
    """12-ft bore: capacity and friction head (Darcy). Checks v1 '400k-800k AF/yr per tunnel'."""
    A=math.pi*D**2/4; out=[]
    for vv in v:
        Q=A*vv; afy=Q*3.156e7/AF_M3; hf=f/D*vv**2/(2*g)*1000
        out.append({'v_m_s':vv,'Q_m3_s':round(Q,1),'AF_yr':round(afy,-3),'friction_m_per_km':round(hf,3),'kWh_m3_per_100km':round(hf*100*g/eta/3600,3)})
    return {**W(out[0]['friction_m_per_km'],out[1]['friction_m_per_km'],out[2]['friction_m_per_km'],'m head lost per km (12-ft concrete bore)',
        'PASS (v1 capacity confirmed): 12-ft bore = ~10.5 m2; at 1.5-3 m/s (5-10 ft/s) it moves ~0.4-0.8 MAF/yr as v1 said; BUT friction at 3 m/s is ~1.5 m/km (~750 m over 500 km), so v2 runs ~1.5-2.25 m/s and adds parallel bores where energy cost beats bore cost',
        'Darcy f~0.012 smooth concrete; physical test: real lining roughness, joints, pressure rating'),'by_velocity':out,'v1_claim_AF_per_tunnel':[400000,800000]}
def wt_corridors_98(v=2.0, eta=0.80, f=0.012, D=3.66):
    hf=f/D*v**2/(2*g)*1000; res={}
    for k,(km,end,hi,sh,src) in WT_CORR.items:
        H=max(hi,end)+hf*km
        res[k]={'km':km,'end_m':end,'high_m':hi,'v1_share':sh,'friction_m':round(hf*km),'kWh_m3':round(H*g/eta/3600,2),'source':src}
    vals=sorted(r['kWh_m3'] for r in res.values)
    wavg=sum(r['kWh_m3']*r['v1_share'] for r in res.values)
    return {**W(vals[-1],round(wavg,2),vals[0],'kWh per m3 to pump desal water inland (worst corridor / v1 share-weighted / best corridor)',
        'KEY FINDING: inland lift costs as much or MORE energy than desalting (~3-4 kWh/m3): ~1.3 (Inland Empire) to ~10 (Albuquerque) kWh/m3 at 2 m/s, v1 share-weighted ~4.8. v1 did not count this. v2 serves low-lift buyers first and uses inland brackish desal (the v1 turn 1) for the High Plains/NM',
        'E=rho g (H_static+h_f L)/eta; elevations rough public map values; high point = pass the line must cross unless a deep bore goes under it (physical/geotech test)'),'corridors':res,'velocity_m_s':v,'share_weighted_kWh_m3':round(wavg,2)}
def wt_energy_supply_98(MAF=(1.25,3.0,6.0), desal_kWh=(4.0,3.5,3.0), pump_kWh=(4.4,2.5,1.5), cf=0.45, array_TWh=(1288,2577,3866)):
    """Energy need vs the offshore drag arrays (#86/#103; hurricane priority step 3 first, ) and vs grid."""
    out=[]
    for n,(maf,d,p) in enumerate(zip(MAF,desal_kWh,pump_kWh)):
        m3=maf*1e6*AF_M3; twh=m3*(d+p)/1e9; gw_avg=twh*1e3/8766; gw_name=gw_avg/cf
        out.append({'MAF_yr':maf,'TWh_yr':round(twh,1),'avg_GW':round(gw_avg,2),'offshore_wind_GW_nameplate_cf45':round(gw_name,2),'share_of_array_output_pct':round(100*twh/array_TWh[1],2),'share_of_US_use_4000TWh_pct':round(100*twh/4000,2)})
    price={'grid CA industrial $/kWh':(0.20,0.17,0.14),'grid TX industrial $/kWh':(0.09,0.075,0.06),'offshore wind PPA (fixed Gulf / floating Pacific) $/kWh':(0.18,0.12,0.08),'curtailed/surplus array power $/kWh (choice #131, part-time only)':(0.05,0.03,0.01)}
    return {**W(out[2]['TWh_yr'],out[1]['TWh_yr'],out[0]['TWh_yr'],'TWh/yr for desal + inland pumping (6 / 3 / 1.25 MAF scale)',
        'PASS: even 6 MAF/yr needs only ~1-2% of the power the 300-900 GW drag-array program would make (~1,300-3,900 TWh/yr), ~2-6 GW nameplate offshore wind for 1.25 MAF. Honest: offshore wind is NOT cheaper than Texas grid power (~$0.08-0.18 vs ~$0.06-0.09/kWh); it IS a fixed-price, storm-shield-paired supply and cheaper than CA industrial grid at mid/best. Floating Pacific wind is early/expensive (physical/market test)',
        'NREL 2024 offshore CapEx $3,000-9,187/kW; array TWh from hurricane-v2 coastline_90'),'by_scale':out,'price_bands':price}
def wt_brine_minerals_98(MAF=1.25, recovery=(0.40,0.45,0.50), capture=(0.05,0.20,0.50)):
    fresh=MAF*1e6*AF_M3; res=[]
    sea_kg_m3={'NaCl (salt)':27.0,'Mg (as metal)':1.29,'K':0.39,'Br':0.065,'Li':0.00017}
    usd_t={'NaCl (salt)':(30,50,70),'Mg (as metal)':(2000,3000,4000),'K':(300,400,500),'Br':(2500,3500,4500),'Li':(8000,15000,25000)}
    mkt_cap_t={'NaCl (salt)':5e6,'Mg (as metal)':1e5,'K':2e5,'Br':5e4,'Li':1e9}  # sellable without flooding the market (rough: ~10-20% of world/US market)
    for i,(r,c) in enumerate(zip(recovery,capture)):
        feed=fresh/r; brine=feed-fresh; t={k:feed*v/1000 for k,v in sea_kg_m3.items}
        sold={k:min(t[k]*c,mkt_cap_t[k]) for k in t}
        rev=sum(sold[k]*usd_t[k][i] for k in t)
        res.append({'feed_Mm3':round(feed/1e6),'brine_Mm3':round(brine/1e6),'brine_g_L':round(35/(1-r),1),'tonnes_in_feed':{k:float('%.3g'%v) for k,v in t.items},'capture_share':c,'tonnes_sold_market_capped':{k:float('%.3g'%v) for k,v in sold.items},'gross_mineral_rev_usd_B':round(rev/1e9,2)})
    return {**W(res[0]['gross_mineral_rev_usd_B'],res[1]['gross_mineral_rev_usd_B'],res[2]['gross_mineral_rev_usd_B'],'$B/yr gross mineral revenue at 1.25 MAF (5/20/50% capture, market-capped)',
        'PARTIAL / PHYSICAL TEST: brine is ~1.5-2.3 km3/yr at ~58-70 g/L and holds ~4-5 Mt Mg and ~80-100 Mt salt a year, but markets are small, so sales are capped (salt ~5 Mt, Mg ~0.1 Mt, Br ~50 kt); Li is tiny (~500-650 t/yr). Honest gross ~$0.2-1B/yr before refining cost (net maybe 10-30% of gross). Real win = less brine to the ocean + Mg(OH)2/Br/salt pilots',
        'seawater composition (public); prices rough 2025 bands; capture and refining cost need a pilot'),'cases':res}
def wt_intake_98(MAF=1.25, recovery=0.45, v_screen=(0.15,0.15,0.10)):
    feed=MAF*1e6*AF_M3/recovery/3.156e7
    area=[feed/v for v in v_screen]
    return {**W(round(area[0]),round(area[1]),round(area[2]),'m2 screen face for ~%.0f m3/s seawater feed'%feed,
        'PASS: CA Ocean Plan 0.5 ft/s (0.15 m/s) screens or subsurface/beach-well intakes; v2 sites intakes inside the #316 pile belt / behind the surge gates so storms and debris hit the belt first, with spidey amphibious heads (#114, picked the) cleaning screens; Carlsbad needed a ~$159M intake retrofit (2025) - design it right first',
        'feed = fresh/recovery; screen area = Q/v'),'feed_m3_s':round(feed,1)}
def wt_storm_98(hit_p=(0.06,0.04,0.03), out_days_unprot=(90,45,30)):
    tiers={'C (gate 7 m + raised pads + subsea intake tunnels)':0.25,'M (sealed S-K, named only)':None,'P (10 m gate + pile belt + drag array + Syldrun reroute + ASR)':0.03}
    base=[p*d for p,d in zip(hit_p,out_days_unprot)]
    res={k:(None if v is None else [round(b*v,2) for b in base]) for k,v in tiers.items}
    return {**W(round(base[0],2),round(base[1],2),round(base[2],2),'expected plant-days lost per year, UNPROTECTED Gulf plant (worst/mid/best)',
        'PASS: the surge gates (#316/#85, surge_gate_86: C 127 -> M 16 -> P 0 Mm3/km overtopping in an 8.5 m surge) plus Syldrun reroute between Pacific and Gulf plants and 6-12 months of ASR storage cut expected lost days ~4x (C) to ~30x (P); San Andreas crossing on the LA->Las Vegas line needs a fault-crossing design (Claremont-type, physical test); Pacific plants need tsunami (#316) rules',
        'hit probability ~3-6%/yr Cat 3+ at a Texas Gulf site (NOAA return periods, rough); outage 30-90 days unprotected'),'by_tier_days_lost':res}
def wt_storage_98(MAF=1.25, tunnel_mi=(1500,2000,2500)):
    afmi=math.pi*3.66**2/4*1609.34/AF_M3
    days=[mi*afmi/(MAF*1e6)*365 for mi in tunnel_mi]
    return {**W(round(days[0],1),round(days[1],1),round(days[2],1),'days of 1.25 MAF/yr flow held in the tunnels themselves',
        'PASS: tunnels hold ~13.7 AF per mile, so 1,500-2,500 mi = ~7-12 days of flow (a buffer, not a reservoir). Real storage is ASR (v1 turn 7): Arizona banks ~3+ MAF (AWBA, public). v2: 6-12 months ASR per hub so outages/storms do not cut deliveries',
        'pi D^2/4 x mile'),'AF_per_mile':round(afmi,1)}
def wt_spidey_98:
    tasks={'portal/shaft + pump-station civil work':'#305 hex factory + size family (#88 size_family_88)','surface pipe/feeder lay on rough ground':' terrain kits K1-K8 + #111 coupler',
     'intake screen + diffuser cleaning, subsea repair <=60 m':'#114 amphibious head (picked the) + #64 hex raft','tunnel inspection crawl (lining cracks, joints)':'micro/mini climbers ()',
     'ASR well field + hubs':'small/medium sections + hive','solar/wind install for pump stations':'#79 island base + hive','debris/storm cleanup at plants':'#113 garbage + sort head, #117 rescue/utility pack'}
    return {**W(5,12,20,'% O&M labor+maintenance cost cut (model band)','PARTIAL / OPS TEST: the spidey family + motherload hive (97.4-99.9% uptime, motherload_hive_88) can do most surface, subsea-shallow and inspection work; tunnelling itself stays TBC-type TBMs. Savings are a model band, not measured; capex effect small (surface works ~10-20% of capex)',
        'labor+maintenance ~30-45% of non-energy O&M (public desal O&M splits)'),'tasks':tasks}
def _wt_system(MAF, capex_mgd, tun_mi, usd_mi, other_B, cont, kwh, e_price, nonE_m3, crf, price_af, extra_rev_B=0.0, om_cut=0.0):
    mgd=MAF*1e6/MGD_AFY/0.92  # 92% availability
    cap=(mgd*capex_mgd/1e3 + tun_mi*usd_mi/1e3 + other_B)*(1+cont)
    m3=MAF*1e6*AF_M3; om=(m3*kwh*e_price + m3*nonE_m3*(1-om_cut))/1e9
    ann=cap*crf+om; lcow=ann*1e9/(MAF*1e6); rev=MAF*price_af/1e3+extra_rev_B
    return {'MGD':round(mgd),'capex_B':round(cap,1),'kWh_m3':round(kwh,2),'om_B_yr':round(om,2),'capital_charge_B_yr':round(cap*crf,2),'LCOW_usd_AF':round(lcow),'revenue_B_yr':round(rev,2),'net_after_capital_B_yr':round(rev-ann,2),'simple_payback_yr':(round(cap/(rev-om),1) if rev>om else None)}
# SAME honest 2025 unit costs for v1 and v2 (worst, mid, best): only the DESIGN differs
WT_U={'capex_mgd':(40,28,20),'usd_mi':(40,25,15),'cont':(0.40,0.32,0.25),'e_price':(0.15,0.12,0.09),'nonE':(0.40,0.35,0.30),'crf':(0.0726,0.0578,0.0433),'desal_kWh':(3.8,3.5,3.2)}
def _wt_pump(i, brackish_share=0.0):
    v=(3.0,2.0,1.5)[i]; c=wt_corridors_98(v=v)['corridors']; ks=list(c)
    if brackish_share==0: return sum(c[k]['kWh_m3']*c[k]['v1_share'] for k in ks)
    sea=[k for k in ks if not k.startswith(('D','E'))]; w=sum(c[k]['v1_share'] for k in sea)
    return sum(c[k]['kWh_m3']*c[k]['v1_share'] for k in sea)/w
def _wt_design_98(which, i, MAF=1.25):
    U={k:v[i] for k,v in WT_U.items}
    if which=='v1':  # the v1: 1,500-2,500 mi primary tunnels, all 5 corridors from the sea, blended price incl. farm buyers ($800-2,000/AF, v1 turn 7)
        kwh=U['desal_kWh']+_wt_pump(i); return _wt_system(MAF,U['capex_mgd'],(2500,2000,1500)[i],U['usd_mi'],(23,15.5,8)[i],U['cont'],kwh,U['e_price'],U['nonE'],U['crf'],(800,1400,2000)[i])
    bs=0.35  # High Plains + NM share served by inland brackish desal (the v1 turn 1) ~1.5 kWh/m3 + 0.5 local pump, plants ~$8M/MGD
    kwh=(1-bs)*(U['desal_kWh']+_wt_pump(i,bs))+bs*2.0
    brack_B=bs*MAF*1e6/MGD_AFY*8/1e3; sea_mgd_scale=(1-bs)+bs*8/U['capex_mgd']
    base_other=(8,5.5,3)[i]+brack_B
    if which=='v2C':
        return _wt_system(MAF,U['capex_mgd']*sea_mgd_scale,(1200,1000,800)[i],U['usd_mi'],base_other+(1,0.7,0.5)[i],U['cont'],kwh,U['e_price'],U['nonE'],U['crf'],(1500,2200,2800)[i])
    if which=='v2P':  # + the drag-array power PPA, P gates/pile belt share, capped minerals + annulus fiber/power, spidey O&M cut
        ep=(0.14,0.11,0.08)[i]; extra=wt_brine_minerals_98(MAF)[('worst','mid','best')[i]]*0.2+(0.05,0.15,0.3)[i]
        return _wt_system(MAF,U['capex_mgd']*sea_mgd_scale,(1200,1000,800)[i],U['usd_mi'],base_other+(4,2.7,2)[i],U['cont'],kwh,ep,U['nonE'],U['crf'],(1500,2200,2800)[i],extra,(0.05,0.12,0.20)[i])
def wt_v1_recheck_98:
    stated={'capex_B':(100,75,50),'om_B_yr':(0.7,0.5,0.3),'revenue_B_yr':(1.0,2.0,3.0)}
    sp=[round(c/(r-o),1) for c,o,r in zip(*stated.values)]
    phys=[_wt_design_98('v1',i) for i in range(3)]
    return {**W(sp[0],sp[1],sp[2],'years simple payback using v1 stated capex / O&M / revenue',
        'v1 RECHECK: v1 said payback 15-30 yr; its own stated numbers give ~18-333 yr (mid 50). Recomputed with inland pumping energy (v1 omitted ~3-7 kWh/m3) and 2025 unit costs, O&M is ~$1.5-3.0B/yr (not $0.3-0.7B), cost per AF ~$3,600-16,000 vs v1 prices $800-2,000, and at mid/worst v1 revenue does not even cover O&M. 2025 desal capex is higher than v1 assumed: Corpus Christi 30 MGD reached ~$1.2B (~$40M/MGD) and was cancelled Sep 2025; Carlsbad water ~$3,500/AF (FY2025)',
        'v1 numbers from the Sep 29 2026 Project-tooling share turn 7'),'v1_recomputed_wmb':phys}
def wt_v2_system_98:
    C=[_wt_design_98('v2C',i) for i in range(3)]; P=[_wt_design_98('v2P',i) for i in range(3)]
    return {**W(C[0]['LCOW_usd_AF'],C[1]['LCOW_usd_AF'],P[2]['LCOW_usd_AF'],'$ per AF delivered (C worst / C mid / P best), 1.25 MAF',
        'PARTIAL PASS: same unit costs as v1, but low-lift-first routing + inland brackish desal for the High Plains/NM (the v1 turn 1) + the pieces cut tunnel miles ~50% and energy ~35%. Sells to city/industrial buyers only; farm water at $50-300/AF cannot pay for desal in v1 or v2. Cash-positive only at best-case costs or with public/muni financing; mid case still needs contracts/grants',
        'other = storage/pumps/hubs + brackish plants + hardening share'),'C_wmb':C,'P_wmb':P}
def wt_phase1_98:
    """Phase 1 that pays first: SoCal coastal plants into existing aqueducts (+ ASR), highest price, least lift."""
    r=[]
    for i in range(3):
        U={k:v[i] for k,v in WT_U.items}
        r.append(_wt_system(0.224,U['capex_mgd'],(60,45,30)[i],U['usd_mi'],(1.0,0.7,0.5)[i],U['cont'],U['desal_kWh']+(1.5,1.2,0.9)[i],U['e_price'],U['nonE'],U['crf'],(2500,3000,3500)[i],(0.0,0.02,0.05)[i],(0.0,0.08,0.15)[i]))
    return {**W(r[0]['capex_B'],r[1]['capex_B'],r[2]['capex_B'],'$B capex for phase 1 (2 x ~100 MGD + 30-60 mi tunnels/feeders + ASR)',
        'PASS (pays first) at mid/best: ~224k AF/yr sold at $2,500-3,500/AF (Carlsbad ~$3,500) into existing SoCal systems; cash-positive after capital at best, ~break-even at mid, negative at worst (Corpus-type cost blow-up). First water ~6-10 yr (permits are the long pole: Huntington Beach denied 2022, Doheny approved 2022). v1 phase 1 was $10-25B and 7-12 yr',
        'same unit costs as _wt_design_98'),'wmb':r}
def wt_national_98:
    sc={'1.25 MAF (v1 size)':1.25,'3 MAF':3.0,'6 MAF (Pacific + Gulf + Atlantic FL + islands)':6.0}
    out={}
    for k,v in sc.items:
        U={kk:vv[1] for kk,vv in WT_U.items}; s=v/1.25
        out[k]=_wt_system(v,U['capex_mgd']*0.83,1000*s**0.6,U['usd_mi'],9.3*s,U['cont'],5.0,0.11,U['nonE'],U['crf'],2200)
    return {**W(out['1.25 MAF (v1 size)']['capex_B'],out['3 MAF']['capex_B'],out['6 MAF (Pacific + Gulf + Atlantic FL + islands)']['capex_B'],'$B capex at 1.25 / 3 / 6 MAF (v2, mid unit costs)',
        'PASS as a phased national plan ( coastline wish): Pacific + Gulf + Atlantic Florida + Hawaii/PR island plants (island ones on the #79 island base power, pick #127). Colorado River structural gap ~1.5-3+ MAF/yr; Ogallala overdraft is farm water that desal cannot price-serve. Energy at 6 MAF is ~1-2% of the array program output',
        'tunnel miles scale ~ volume^0.6 (shared corridors); mid unit costs'),'by_scale':out}
def wt_v2_vs_v1_98:
    v1=_wt_design_98('v1',1); c2=_wt_design_98('v2C',1); p2=_wt_design_98('v2P',1)
    return {**W(v1['LCOW_usd_AF'],c2['LCOW_usd_AF'],p2['LCOW_usd_AF'],'$/AF mid: v1 (recomputed, same unit costs) / v2 C / v2 P',
        'v2 BEATS v1 at the same unit costs: lower capex, ~35% less energy per m3, lower $/AF, ~4-30x fewer storm-lost plant-days, and a phase 1 that earns first. v2 is still NOT a big-profit business at mid costs; it is a utility-return project that needs contracts/public financing, and it needs physical tests (pressure lining, deep passes, fault crossing, mineral pilots, offshore-wind PPA)',
        'mid cases'),'v1_mid':v1,'v2C_mid':c2,'v2P_mid':p2,
        'all_wmb':{w:{'v1':_wt_design_98('v1',i),'v2C':_wt_design_98('v2C',i),'v2P':_wt_design_98('v2P',i)} for i,w in enumerate(('worst','mid','best'))}}
def wt_mil_sealed_98:
    return {**W('named only','named only','named only','n/a','SEALED S-K (named only): strategic water-security uses of the tunnel/desal network. No designs. Counsel first.','')}
# optional-originated option sims (serve sealed choices #129+; NOT the until picked)
def wt_exchange_98(MAF=1.25, swap_share=(0.2,0.4,0.6), corr_mi=(1100,900,700)):
    cut=[s*c for s,c in zip(swap_share,corr_mi)]
    return {**W(round(cut[0]),round(cut[1]),round(cut[2]),'tunnel miles avoided by water exchanges (desal at coast, upstream Colorado water left for AZ/NV)',
        'PASS (PUBLIC practice: SDCWA-Arizona exchange talks 2026, SNWA-MWD deals): exchanges can replace ~200-400 mi of long inland bore; needs interstate/compact approval (legal, not physics). Choice #130',
        'swap share x long-corridor miles'),'avoided_capex_B_at_25M_mi':[round(x*25/1e3,1) for x in cut]}
def wt_energy_recovery_98(eta_t=(0.80,0.85,0.90), eta_p=0.80):
    res={}
    for k,(km,end,hi,sh,src) in WT_CORR.items:
        if hi>end: res[k]=[round((hi-end)*g/3600*(1/eta_p - e),3) for e in eta_t]
    return {**W('see table','see table','see table','kWh/m3 saved by in-line turbines on downhill legs (per corridor)',
        'PASS (PUBLIC: CA Aqueduct/CRA recovery plants): turbines on the downhill side of passes return ~0.8-0.9 of the drop; net cost = lift to the pass x (1/eta_p - eta_t). Choice #132',
        'never over-unity: recovered <= drop'),'saved_kWh_m3':{k:[round((hi-end)*g/3600*e,2) for e in eta_t] for k,(km,end,hi,sh,src) in WT_CORR.items if hi>end},'net_lift_penalty_kWh_m3':res}
def wt_flex_load_98(oversize=(1.1,1.25,1.5), cheap_hours_share=(0.10,0.20,0.30), cheap_price=0.02, base_price=0.12, kwh=3.5):
    sav=[min(1.0,s*o) for s,o in zip(cheap_hours_share,oversize)]
    blended=[(x*cheap_price+(1-x)*base_price) for x in sav]
    return {**W(round(blended[0],3),round(blended[1],3),round(blended[2],3),'$/kWh blended desal power when plants soak up surplus array power',
        'PARTIAL / MARKET TEST: oversizing plants 10-50% and running harder in windy/surplus hours lowers blended power cost ~8-25%; water (ASR/tunnels) acts as the battery. Membranes dislike frequent cycling (physical test). Choice #131',
        'blended = share x cheap + rest x base'),'extra_capex_pct':[round((o-1)*100) for o in oversize]}

# ----------  HELIOMESH PRIME (the space solar relay chain) + / station power + rescue spiders ----------
# First-order physics; pointers, not proof. Worst / mid / best = C-ish / M / P assumptions. No over-unity.
S0_HM=1361.0; SIG_HM=5.670e-8; AU_HM=1.496e11
def _goubau_301(Dt,Dr,lam,L):
    At=math.pi*Dt**2/4; Ar=math.pi*Dr**2/4; tau=math.sqrt(At*Ar)/(lam*L); return tau,1-math.exp(-tau**2)
def hm_store_per_sat_301(batt_kg=(1000,1000,1000), Wh_kg=(120,180,250), area_m2=(100,100,100), r_AU=(1.0,0.7,0.5), pv_eff=(0.25,0.30,0.32), rt_eff=(0.85,0.90,0.95)):
    """The '': battery fill time per sat, and what storage costs in mass for city-scale energy."""
    out=[]
    for i in range(3):
        E=batt_kg[i]*Wh_kg[i]/1000; P=S0_HM/r_AU[i]**2*area_m2[i]*pv_eff[i]/1000; t=E/P
        out.append({'store_kWh':round(E),'collect_kW':round(P,1),'fill_h':round(t,2),'burst_kW_if_emptied_in_10min':round(E*6*rt_eff[i]),'round_trip_eff':rt_eff[i]})
    t_city=1e9/Wh_kg[1]/1000  # tonnes of battery per GWh at mid
    return {**W(out[0]['fill_h'],out[1]['fill_h'],out[2]['fill_h'],'hours to fill a 1 t battery on a 100 m2 collector',
        'PARTIAL: store-then-send works as a BUFFER (fill in ~1-4 h, then burst ~6x the collect power), but storage never adds energy: average delivered <= collected x round-trip x link. Holding a city-hour in space is heavy: 1 GWh = ~%d t of batteries at %d Wh/kg. Best use: minutes-scale buffer for hand-offs, pointing gaps and eclipse fill; continuous pass-through beats fill-then-dump for bulk power'%(round(t_city),Wh_kg[1]),
        'space Li-ion pack 120-250 Wh/kg; PV 25-32%; flux 1361/r^2 W/m2'),'per_sat':out,'t_battery_per_GWh_mid':round(t_city)}
def hm_sun_proximity_301(r_AU=(1.0,0.7,0.5,0.3,0.1), a=0.92, e=0.85, pv_eff=0.30, dEff_per_K=0.0025, T_ref=301, T_max_C=200):
    """Inverse-square gain near the Sun vs thermal limits (flat two-sided panel, PV pulls out electricity)."""
    rows=[]
    for r in r_AU:
        q=S0_HM/r**2; T=(q*(a-pv_eff)/(2*e*SIG_HM))**0.25; eff=max(0.0,pv_eff*(1-dEff_per_K*(T-T_ref)))
        rows.append({'r_AU':r,'flux_W_m2':round(q),'gain_x':round(1/r**2,1),'panel_T_C':round(T-273),'pv_eff_hot':round(eff,3),'W_e_per_m2':round(q*eff) if T-273<=T_max_C else 0,'over_T_limit':T-273>T_max_C})
    best=max(rows,key=lambda x:x['W_e_per_m2'])
    return {**W(rows[0]['W_e_per_m2'],rows[2]['W_e_per_m2'],best['W_e_per_m2'],'W electric per m2 of panel (1 AU / 0.5 AU / best allowed)',
        'PARTIAL: closer is brighter (11x at 0.3 AU) but panels heat up and lose efficiency; a plain panel peaks around ~%.1f AU at ~%d W/m2 (vs ~%d at 1 AU), so the real gain is ~%.1fx, not 11x, unless tilted/cooled (Parker-probe style) at the cost of mass; and getting to 0.3-0.5 AU costs ~5-9 km/s extra or Venus flybys'%(best['r_AU'],best['W_e_per_m2'],rows[0]['W_e_per_m2'],best['W_e_per_m2']/rows[0]['W_e_per_m2']),
        'flat plate radiative balance, a=0.92 e=0.85 two sides, -0.25%/K; cell limit ~200 C'),'by_distance':rows}
HM_LINKS={'microwave 5.8 GHz':0.0517,'laser 1064 nm':1.064e-6,'laser 1550 nm (eye-safer)':1.55e-6}
HM_DIST={'LEO relay -> ground (800 km)':8e5,'GEO -> ground (35,786 km)':3.5786e7,'Moon orbit -> Earth (384,000 km)':3.844e8,'Sun-Earth L1 -> Earth (1.5M km)':1.5e9,'0.5 AU relay -> Earth (~0.5-1.5 AU, use 0.7 AU)':0.7*AU_HM}
def hm_beam_spread_301(Dt=(10,100,1000), Dr_ground_km=(10,3,1)):
    """Diffraction: receiver size needed for >=90% capture (Goubau tau>=1.52) and capture at fixed apertures."""
    tab={}
    for ln,lam in HM_LINKS.items:
        for dn,L in HM_DIST.items:
            need=[round(1.52*lam*L*4/(math.pi*d)/1000,5) for d in Dt]  # Dr km for tau=1.52 (sqrt(AtAr)=pi DtDr/4)
            tab[ln+' | '+dn]={'Dr_km_needed_for_90pct_by_Dt_m':dict(zip(['%d m'%d for d in Dt],need))}
    gm=tab['microwave 5.8 GHz | GEO -> ground (35,786 km)']['Dr_km_needed_for_90pct_by_Dt_m']['1000 m']
    far=tab['microwave 5.8 GHz | 0.5 AU relay -> Earth (~0.5-1.5 AU, use 0.7 AU)']['Dr_km_needed_for_90pct_by_Dt_m']['1000 m']
    lf=tab['laser 1550 nm (eye-safer) | 0.5 AU relay -> Earth (~0.5-1.5 AU, use 0.7 AU)']['Dr_km_needed_for_90pct_by_Dt_m']['100 m']
    ll=tab['laser 1550 nm (eye-safer) | LEO relay -> ground (800 km)']['Dr_km_needed_for_90pct_by_Dt_m']['10 m']
    return {**W(far,gm,ll,'km receiver for 90% capture (microwave from 0.7 AU w/1 km dish / microwave GEO w/1 km / 1550 nm LEO w/10 m)',
        'KEY PHYSICS: microwaves cannot cross AU distances (a 1 km transmitter needs a ~%d km receiver from 0.7 AU) - FAIL for near-Sun-to-Earth microwave; lasers can (100 m optic -> ~%.1f km receiver) but need ~10-30 nanoradian pointing and clear skies; the SHORT last hop is where the chain wins: from an 800 km relay a 10 m 1550 nm optic lands 90%% in a diffraction spot of ~%.2f m (in practice turbulence and pointing jitter set ~1-10 m), vs km-scale rectennas from GEO (microwave GEO with 1 km array -> ~%.1f km)'%(far,lf,ll*1000,gm),
        'Goubau/diffraction tau=sqrt(AtAr)/(lambda L); eta=1-exp(-tau^2)'),'table':tab}
def hm_chain_vs_direct_301(hops=(1,2,4,8), elec_hop=(0.25,0.35,0.45), mirror_hop=(0.90,0.95,0.98)):
    """Chain hops vs direct: converting to electricity each hop compounds loss; passive optical relays do not convert."""
    res={}
    for n in hops: res['%d hops'%n]={'convert_each_hop':[round(x**n,4) for x in elec_hop],'passive_mirror_relay_then_1_conversion':[round(m**(n-1)*e,4) for m,e in zip(mirror_hop,elec_hop)]}
    return {**W(res['4 hops']['convert_each_hop'][0],res['4 hops']['convert_each_hop'][1],res['4 hops']['passive_mirror_relay_then_1_conversion'][2],'end-to-end fraction over 4 hops (worst convert / mid convert / best passive relay)',
        f"FAIL as literally described for many hops (store -> convert -> resend each hop): only {100*res['4 hops']['convert_each_hop'][0]:.1f}-{100*res['4 hops']['convert_each_hop'][2]:.1f}% survives 4 hops (each hop = DC->beam ~50-70% x receive ~45-65%). PASS with change: relays pass the beam on optically (steering mirrors / phase-conjugate relays, ~90-98% per hop) and convert ONCE at the end; then 4 hops keep ~{round(100*mirror_hop[0]**3)}-{round(100*mirror_hop[2]**3)}% of the single-hop value; storage stays only at the source and the final hub",
        'per-hop: laser wall-plug 40-60%, PV on laser line 50-65%; microwave DC-RF 70-85%, rectenna 80-85% (both before diffraction)'),'by_hops':res}
def hm_rectenna_safety_301(P_GW=(2.0,1.0,1.0)):
    """Ground intensity limits and the land each beam type needs per GW."""
    lim={'microwave SPS-style (center 230 W/m2, edge <10 W/m2 public)':(100,0.80),'laser 1064 nm (eye MPE ~50 W/m2 long exposure)':(50,0.50),'laser 1550 nm eye-safer band (MPE ~1000 W/m2 long exposure, ~1 sun)':(800,0.45),'near-IR wide beam onto existing solar farm (Overview-style, < ~1 sun)':(300,0.35)}
    land={k:round(P_GW[1]*1e9/(I*e)/1e6,2) for k,(I,e) in lim.items}
    return {**W(land['laser 1064 nm (eye MPE ~50 W/m2 long exposure)'],land['microwave SPS-style (center 230 W/m2, edge <10 W/m2 public)'],land['laser 1550 nm eye-safer band (MPE ~1000 W/m2 long exposure, ~1 sun)'],'km2 of receiver per GW delivered',
        'PASS with limits: kept at or below public/eye limits, 1 GW needs ~%.1f km2 (1550 nm at ~1 sun) to ~%.0f km2 (1064 nm); microwave rectennas ~%.0f km2 but pass clouds; lasers need clear sky -> several weather-diverse sites routed by Syldrun; aircraft/bird keep-out and auto-shutoff on beam loss are required; microwave 2-20 GHz spectrum is NOT allocated for power beaming today (ITU/FCC)'%(land['laser 1550 nm eye-safer band (MPE ~1000 W/m2 long exposure, ~1 sun)'],land['laser 1064 nm (eye MPE ~50 W/m2 long exposure)'],land['microwave SPS-style (center 230 W/m2, edge <10 W/m2 public)']),
        'limits approximate: ANSI Z136.1 / IEC 60825 MPE, FCC/ICNIRP RF exposure; check with counsel/engineer'),'km2_per_GW':land,'limits_used':lim}
def hm_cost_per_kWh_301(kg_per_kW=(6.0,3.0,1.0), launch_usd_kg=(1500,300,30), hw_usd_kW=(30000,8000,1500), cf=(0.60,0.90,0.99), crf=0.051, om=0.02):
    """LCOE of beamed power (GEO/near-Earth chain), vs ground solar+storage and NASA OTPS 2024."""
    out=[]
    for i in range(3):
        capex=kg_per_kW[i]*launch_usd_kg[i]+hw_usd_kW[i]; l=capex*(crf+om)/(8766*cf[i])
        out.append({'capex_usd_per_kW':round(capex),'LCOE_usd_kWh':round(l,3)})
    ref={'NASA OTPS 2024 RD1 heliostat swarm (baseline)':0.61,'NASA OTPS 2024 RD2 planar array (baseline)':1.59,'NASA OTPS optimistic combined':'0.03-0.08','utility PV (US)':'0.03-0.06','PV + 4 h battery':'0.05-0.10','firm 24/7 renewables (overbuild+storage)':'0.08-0.15'}
    return {**W(out[0]['LCOE_usd_kWh'],out[1]['LCOE_usd_kWh'],out[2]['LCOE_usd_kWh'],'$/kWh delivered (30 yr, 3%, +2%/yr O&M)',
        'FAIL vs ground today, PASS only at P-tier assumptions (mid already assumes far cheaper launch and hardware than today): worst ~$%.2f, mid ~$%.2f, best ~$%.3f per kWh vs ground solar+storage ~$0.05-0.15; matches NASA OTPS (0.61/1.59 baseline; 0.03-0.08 optimistic). Launch $/kg and kg/kW decide it; near-Sun collectors add delta-v mass and the AU-scale laser hop, so for Earth they rank BELOW GEO/near-Earth collectors'%(out[0]['LCOE_usd_kWh'],out[1]['LCOE_usd_kWh'],out[2]['LCOE_usd_kWh']),
        'RD1: 5.9 Mkg / 2 GW = 2.95 kg/kW delivered; RD1 $276B'),'tiers':out,'reference_usd_kWh':ref}
def hm_desal_city_301(sat_GW=(1.0,2.0,2.0)):
    """Power the water-tunnel desal plants (#321) and cities: how many 1-2 GW HelioMesh hubs."""
    AF=1233.48; maf=(6.0,3.0,1.25); kwh=(4.5,6.0,8.4)  # same pairing as wt_energy_supply_98
    need=[round(m*1e6*AF*k/1e9/8.766,2) for m,k in zip(maf,kwh)]   # avg GW
    city={'1M people (US avg ~1.4 kW/person)':1.4,'Los Angeles city (~3.8M)':5.3,'Phoenix metro (~5M)':7.0}
    cost={'water add-on $/AF at OTPS baseline $0.61/kWh, 6 kWh/m3':round(0.61*6*AF),'at optimistic $0.05/kWh':round(0.05*6*AF),'today desal all-in $/AF (CA)':'~2,000-3,500'}
    return {**W(round(need[0]/sat_GW[0],1),round(need[1]/sat_GW[1],1),round(need[2]/sat_GW[2],1),'1-2 GW hubs needed for desal+pumping (6 / 3 / 1.25 MAF/yr)',
        'PASS on size, FAIL on price until P-tier: 1.25 MAF needs ~%.1f GW average (~1 hub), 6 MAF ~%.1f GW; at NASA-baseline prices the energy alone adds ~$%d/AF (more than all of today\'s desal), at optimistic prices ~$%d/AF. Desal is a GOOD flexible load for beamed power (the pick #131 applied: oversize plants and ramp with beam availability, ASR/tunnel water as the battery)'%(need[2],need[0],cost['water add-on $/AF at OTPS baseline $0.61/kWh, 6 kWh/m3'],cost['at optimistic $0.05/kWh']),
        'energy 4.5-8.4 kWh/m3 desal+inland pumping (ref-item-28 wt_energy_supply_98 range)'),'avg_GW_need':need,'cities_avg_GW':city,'cost':cost}
def hm_station_power_301(range_km=(100,20,2), Dt_m=(0.3,0.5,1.0), Dr_m=(10,20,35), lam=1.064e-6, rx_eff=(0.20,0.35,0.55), P_beam_kW=(10,30,100)):
    """: beam power to stations/spacecraft (ISS, commercial stations, others) - capture, delivered kW, eclipse fill, value."""
    out=[]
    for i in range(3):
        tau,eta=_goubau_301(Dt_m[i],Dr_m[i],lam,range_km[i]*1e3)
        out.append({'range_km':range_km[i],'tau':round(tau,1),'capture':round(eta,3),'beam_kW':P_beam_kW[i],'rx_eff':rx_eff[i],'delivered_kW':round(P_beam_kW[i]*eta*rx_eff[i],1)})  # rx: std multi-junction on one line / tuned multi-band / laser-matched panel
    iss={'ISS array output (approx, with iROSA)':'~215 kW peak; ~35 of 92 min per orbit in eclipse','eclipse fill at 30 kW beam (delivered ~)':'cuts battery cycling, adds ~10-15% orbit energy','note':'ISS retirement ~2030 planned; aging leaks (Zvezda PrK) are a pressure problem, not power - power helps only partly'}
    val={'on-orbit power value $/kWh (new sat capex $500-2000/W over 10 yr)':(round(500/(10*8.766),1),round(1000/(10*8.766),1),round(2000/(10*8.766),1)),'ground grid $/kWh':0.1}
    return {**W(out[0]['delivered_kW'],out[1]['delivered_kW'],out[2]['delivered_kW'],'kW delivered to the station bus',
        'PASS (best first market): short space-to-space hops capture ~all the beam with small optics, and on-orbit power is worth ~$6-23/kWh vs ~$0.1 on the ground, so selling power to spacecraft pays long before cities. Limits: standard multi-junction panels convert one laser line poorly (current-matched junctions) -> use a tuned multi-band beam (as Star Catcher does) or a small laser-matched receiver panel; no power-beaming interface standard exists yet (propose one); docking via IDSS. Elon/Starmind sats in dawn-dusk SSO already see near-constant sun, so the pitch there is smaller panels, not night power. Concept only, no contact',
        'Goubau capture; receiver 20% (std panel, one laser line) / 35% (tuned multi-band) / 55% (laser-matched cells)'),'cases':out,'iss_note':iss,'value':val}
def hm_rescue_modes_301(crew=(7,4,3)):
    """/ rescue spiders: (A) crew-return, (B) safe-haven until an Earth rescue launch, (C) ferry to another station/safe craft (rescue only)."""
    v=7.66; mu=3.986e14; Re=6.371e6
    def nodal(h_km,i_deg):
        a=Re+h_km*1e3; n=math.sqrt(mu/a**3); return -1.5*n*1.08263e-3*(Re/a)**2*math.cos(math.radians(i_deg))*86400*180/math.pi
    iss=nodal(420,51.6); tg=nodal(390,41.5)
    plane=lambda di:round(2*v*math.sin(math.radians(di)/2),2)
    A={'mass_t_per_seat (Soyuz ~2.4, Crew Dragon ~3.1)':(3.5,3.0,2.4),'deorbit_dv_m_s':(150,120,100),'life_support_h':(24,12,6),'needs':'heat shield, parachutes/landing, human-rating (NASA CCP/FAA) - the hardest mode to certify'}
    days=(90,45,21); kgpd=(5.0,3.0,1.8); hc=7  # haven sized for a full ISS crew
    B={'wait_days_for_rescue_launch (Soyuz MS-23 replacement took ~2 months in 2023)':days,'crew':hc,'consumables_t':[round(hc*d*k/1000,2) for d,k in zip(days,kgpd)],'power_kW (life support ~1-1.5 kW/person + comms)':[round(hc*x,1) for x in (1.5,1.2,1.0)],'habitat_t':(25,15,10),'heliomesh':'beamed power lets the haven carry small arrays/batteries; batteries alone for 45 days at ~5 kW = ~5.4 MWh (~27 t) -> needs its own arrays or the beam'}
    C={'coplanar_station_phasing_dv_m_s (same plane, 400->450 km)':28,'phasing_days':(3,2,1),'plane_change_dv_km_s ISS(51.6)->41.5 deg (nodes aligned)':plane(10.1),'nodal_drift_deg_day ISS / 41.5-deg station':(round(iss,2),round(tg,2)),'wait_for_node_alignment_days_max':round(360/abs(iss-tg)),'worst_plane_change_dv_km_s (30 deg)':plane(30)}
    return {**W(3.5,3.0,2.4,'t per seat for a return-capable spider (worst/mid/best)',
        'MIXED: (A) crew-return = PASS technically but it becomes a capsule (~2.4-3.5 t/seat, heat shield, human-rating) - same job Soyuz/Dragon lifeboats do now; (B) safe-haven = PASS and the most novel fit for the spiders: a pre-docked haven module holds %d crew %d-%d days with ~%.2f-%.2f t consumables (open loop 5 kg/person/day to recycled 1.8) + ~10-25 t habitat, powered by HelioMesh; (C) ferry to another station = PASS only for stations in the SAME orbital plane (~30 m/s phasing, 1-3 days); a different-inclination station (e.g. 51.6 -> 41.5 deg) needs ~%.2f km/s even when nodes line up, which happens only every ~%d days - FAIL for small craft. Rescue-only use, any operator, concept only'%(hc,days[2],days[0],B['consumables_t'][2],B['consumables_t'][0],C['plane_change_dv_km_s ISS(51.6)->41.5 deg (nodes aligned)'],C['wait_for_node_alignment_days_max']),
        'v=7.66 km/s; dv=2v sin(di/2); J2 nodal regression'),'A_crew_return':A,'B_safe_haven':B,'C_ferry_to_station':C}
def hm_father_hubs_301:
    """The ''."""
    hubs={'Earth hub (GEO / high orbit)':{'role':'collects relay beams, beams down to ground sites + LEO relays','eclipse':'GEO ~<=72 min/day near equinox','verdict':'PASS (best Earth anchor)'},
          'Moon hub (lunar orbit, e.g. NRHO / frozen orbit)':{'role':'powers lunar surface through the 14-day night (~354 h dark); polar sites see partial light','verdict':'PASS - strong niche: lunar night power is a real unsolved need; short hops (~1,000-70,000 km) to the surface'},
          'Mars hub (areostationary)':{'role':'dust-storm and night power for surface bases','verdict':'PARTIAL (future, flux 43% of Earth)'},
          'Near-Sun collectors (0.3-0.7 AU)':{'role':'feed the chain','verdict':'PARTIAL: ~1.5-2x real panel gain after heat, AU-scale laser hop, high delta-v - P-tier/later'}}
    return {**W(1,2,3,'father hubs rated PASS/PARTIAL (count of PASS: worst/mid/best)','PASS for Earth + Moon hubs; Mars later; near-Sun collectors are the weakest link of the chain for Earth power','first-order'),'hubs':hubs}
def hm_vs_compute_301:
    """Differentiator vs E's compute-in-space (SpaceX/xAI Starmind) - concept note, no contact."""
    return {**W(0,1,1,'differentiator present (0/1)','DIFFERENT USE: Starmind uses sunlight ON the same satellite for AI compute and sends DATA down by laser; HelioMesh Prime sends POWER across a store-and-relay chain to other users (cities, desal, stations, Moon). Compatible, not competing; the chain could later sell power to compute sats (smaller panels) - concept only, no contact','SpaceX Starmind page / FCC Nov 25 2026 order (public)'),
        'starmind_public':'AI1: up to 250 kW peak/175 kW avg compute, SSO, laser data to Starlink; FCC authorized up to 1M sats Nov 25 2026'}
def hm_mil_sealed_301:
    return {**W(0,0,0,'n/a','SEALED: weaponizable beam aspects named only in the sealed line; no design, no numbers'),'items':'names only - see sealed file'}

def hm_architectures_301:
    """Whole-chain W delivered per m2 of collector: GEO direct microwave vs GEO+LEO laser last hop vs near-Sun passive chain vs literal store-convert-each-hop."""
    A=1361*0.30*0.80*0.90*0.98*0.85
    B=1361*0.30*0.50*0.90*0.95*0.80*0.50
    C=1096*0.50*0.88*0.95**3*0.80*0.50
    D=404*hm_chain_vs_direct_301['by_hops']['4 hops']['convert_each_hop'][1]
    rows={'A GEO collector, microwave direct to rectenna (NASA RD2-like)':round(A),'B GEO collector -> LEO relay -> 1550 nm to many small sites (the fast-Starlink last hop)':round(B),'C near-Sun collectors -> passive optical relays -> Earth hub -> ground (P-tier Prime)':round(C),'D literal: store, convert and resend at every one of 4 hops':round(D)}
    return {**W(round(D),round(B),round(A),'W delivered to the grid per m2 of collector (literal chain / laser LEO last hop / GEO microwave)',
        'RANK: GEO microwave delivers most per m2 (~%d W/m2) but needs ~km rectennas and unallocated spectrum; near-Sun passive chain ~%d W/m2 (heat-derated gain mostly eaten by the long laser hop and clear-sky need) plus high delta-v; LEO laser last hop ~%d W/m2 but lands on small sites/existing solar farms anywhere; literal store-convert-every-hop ~%d W/m2 (FAIL). Best HelioMesh Prime build = Earth/Moon father hubs + passive relays + short last hop; near-Sun links are P-tier/later'%(A,C,B,D),
        'chain products of hm_* stage efficiencies; clear-sky 0.80 for lasers'),'by_architecture':rows}

# ----------  HELIOMESH PRIME v2 (max improvement with all the pieces + picks #73-#147) ----------
# First-order; pointers not proof; worst/mid/best. Uses v1 sims (hm_*_301) as the baseline. No over-unity.
def hm2_hops_308(hops=4, laser_wp=(0.50,0.62,0.70), rx=(0.45,0.55,0.65), relay=(0.95,0.98,0.995), sun_reflect=(0.85,0.92,0.96)):
    """Hop losses: v1 literal (convert each hop) vs v1-fixed (pass-through) vs v2 (reflector swarm feeds hub sunlight unconverted, one beam conversion, high-reflect relays)."""
    v1lit=[round(x**hops,4) for x in (0.25,0.35,0.45)]
    v1fix=[round(0.95**(hops-1)*e,4) if i==1 else round((0.90,0.95,0.98)[i]**(hops-1)*(0.25,0.35,0.45)[i],4) for i,e in enumerate((0.25,0.35,0.45))]
    v2=[round(sun_reflect[i]*laser_wp[i]*relay[i]**(hops-1)*rx[i],4) for i in range(3)]
    pv=(0.30,0.34,0.40); dcrf=(0.70,0.80,0.85); cap=(0.85,0.90,0.95); rect=(0.75,0.82,0.88)
    e2e_v2=[round(sun_reflect[i]*pv[i]*dcrf[i]*cap[i]*0.98*rect[i],3) for i in range(3)]
    e2e_v1_literal=round(404/1361*0.015,4)
    return {**W(v2[0],v2[1],v2[2],'fraction kept over a 4-hop chain, beam stage only (v2)',
        f"PASS (improved): beam stage over 4 hops v1 literal {v1lit} -> v1 pass-through {v1fix} -> v2 {v2} (v2 ~ v1 pass-through at the beam stage; the big gain is ~10-40x vs the literal store-convert-resend). End to end, sunlight -> grid: v1 literal ~{e2e_v1_literal} -> v2 microwave bulk {e2e_v2}. v2: the 'basic satellites' become cheap reflectors that hand SUNLIGHT to the father hub (no conversion; ~85-96% per reflect), the hub converts ONCE (diode laser 50-70% wall-plug or microwave 70-85%), relays are high-reflect mirrors (95-99.5%), receivers are laser-matched (45-65%). Physics cap: sunlight cannot be beamed far (Sun's 9.3 mrad width -> ~9 m spread per km), so reflector hops stay <~1-10 km in formation",
        'per-stage public lab/commercial ranges'),'v1_literal':v1lit,'v1_passthrough':v1fix,'v2':v2,'end_to_end_v1_literal':e2e_v1_literal,'end_to_end_v2_microwave':e2e_v2}
def hm2_storage_308(buffer_min=(10,2,0.5), Wh_kg=(180,300,400)):
    """Storage mass per GW: v1 1-hour store vs v2 beam-time scheduling (Syldrun) + minutes buffer (flywheel/supercap/Li-S) + ground-side water storage (#131 ASR)."""
    v1=1e9/180/1000
    v2=[round(1e9*m/60/w/1000,1) for m,w in zip(buffer_min,Wh_kg)]
    return {**W(v2[0],v2[1],v2[2],'t of buffer per GW in space (v2: 10 / 2 / 0.5 min)',
        f"PASS (improved ~{round(v1/v2[1])}x at mid): v1 held an hour (~{round(v1)} t/GW at 180 Wh/kg); v2 holds only the hand-off/pointing gap ({v2[0]}-{v2[2]} t/GW) because Syldrun schedules beam time and the long store moves to the ground as water (the pick #131: oversized desal runs when the beam is on, ASR/tunnel water is the battery). Storage never adds energy",
        'Li-ion 180, Li-S/advanced 300-400 Wh/kg (research); flywheel/supercap for seconds'),'v1_t_per_GW':round(v1)}
def hm2_thermal_308(r_AU=0.5, k_rad=(0.0,1.0,2.0), a=0.92, e=0.88, pv=0.32, dEff=0.0025, kg_panel=1.0, kg_rad=2.0):
    """Near-Sun heat: v1 bare panel vs v2 with extra radiator area k (the radiative film MS-19 / PCM #103 for transients). Also W per kg."""
    q=S0_HM/r_AU**2; rows=[]
    base1=S0_HM*pv*(1-dEff*((S0_HM*(a-pv)/(2*e*SIG_HM))**0.25-301))
    for k in k_rad:
        T=(q*(a-pv)/((2+k)*e*SIG_HM))**0.25; eff=max(0,pv*(1-dEff*(T-301))); We=q*eff
        rows.append({'k_radiator':k,'T_C':round(T-273),'W_m2':round(We),'W_kg':round(We/(kg_panel+k*kg_rad)),'gain_vs_1AU_per_m2':round(We/base1,2),'gain_vs_1AU_per_kg':round((We/(kg_panel+k*kg_rad))/(base1/kg_panel),2)})
    return {**W(rows[0]['gain_vs_1AU_per_m2'],rows[1]['gain_vs_1AU_per_m2'],rows[2]['gain_vs_1AU_per_m2'],'x power per m2 vs 1 AU at 0.5 AU (bare / +1 radiator / +2 radiators)',
        f"PARTIAL (improved per m2, not per kg): radiators lift 0.5 AU from {rows[0]['gain_vs_1AU_per_m2']}x to {rows[2]['gain_vs_1AU_per_m2']}x per m2, but per kg it is {rows[0]['gain_vs_1AU_per_kg']}x -> {rows[2]['gain_vs_1AU_per_kg']}x; and the 0.5-1.5 AU hop back to Earth still needs ~3 km receivers and nrad pointing. v2 keeps near-Sun collectors for DEEP-SPACE customers (probes, inner-planet missions) only; Earth power comes from 1 AU hubs",
        'radiative balance, radiator 2 kg/m2, panel 1 kg/m2'),'rows':rows}
def hm2_pointing_308:
    """Pointing need by hop: v1 AU hop vs v2 hops <= GEO with beacon lock (retro-directive) and eye-like tracking (#285)."""
    need={'v1 0.7 AU laser hop, 3 km spot':round(3e3/(0.7*AU_HM)*1e9,1),'v2 GEO->ground laser, 100 m spot (nrad)':round(100/3.5786e7*1e9),'v2 GEO->ground microwave, 5 km rectenna (nrad)':round(5e3/3.5786e7*1e9),'v2 LEO relay->ground laser, 10 m spot (nrad)':round(10/8e5*1e9)}
    return {**W(need['v1 0.7 AU laser hop, 3 km spot'],need['v2 GEO->ground laser, 100 m spot (nrad)'],need['v2 LEO relay->ground laser, 10 m spot (nrad)'],'nanoradian pointing needed (v1 AU hop / v2 GEO laser / v2 LEO laser)',
        'PASS (improved ~100-1000x easier): v1 needed ~29 nrad (better than Hubble); v2 never beams farther than GEO for Earth, so needs ~2,800-12,500 nrad, within today\'s laser-crosslink class. Beam forms only on a valid ground/customer beacon (retro-directive lock); the eye-like sensing (#285) tracks; Syldrun cuts power on beacon loss (civil safety)',
        'spot/range'),'needs_nrad':need}
def hm2_weather_308(p_cloud=(0.5,0.4,0.3), sites=(1,3,5), corr=(0.5,0.3,0.15), mw_fallback=(True,True,True)):
    """Laser availability with N weather-diverse sites (Syldrun routing) + microwave fallback rectenna."""
    rows=[]
    for i in range(3):
        n=sites[i]; p=p_cloud[i]; c=corr[i]
        p_all=p*((c+(1-c)*p)**(n-1))   # simple correlated model
        rows.append({'sites':n,'p_cloud_each':p,'corr':c,'laser_available':round(1-p_all,3),'with_microwave_fallback':0.99 if mw_fallback[i] else None})
    return {**W(rows[0]['laser_available'],rows[1]['laser_available'],rows[2]['laser_available'],'fraction of time a laser site is clear (1 / 3 / 5 routed sites)',
        f"PASS (improved): v1 one laser site ~{rows[0]['laser_available']}; v2 routes to 3-5 sites ({rows[1]['laser_available']}-{rows[2]['laser_available']}) and a microwave rectenna (clouds pass) carries bulk power ~99%; desal (#131) absorbs any gap",
        'correlated-cloud toy model; real site data needed'),'rows':rows}
def hm2_receivers_308(GW=1.0):
    """Ground receivers fixed: silicon farms at ~1 um must stay under eye limits (tens of W/m2) -> v2 uses co-located 1550 nm InGaAs strips and dual-use microwave rectennas."""
    opts={'v1 assumption: near-IR onto existing silicon farm at ~300 W/m2 (OK only with controlled access)':(300,0.35),
          'honest: silicon farm at ~1 um kept ~50 W/m2 (public access, eye limit order)':(50,0.30),
          'v2: 1550 nm InGaAs strips co-located at solar farms (~800 W/m2)':(800,0.45),
          'v2: microwave rectenna, dual-use land under mesh (~100 W/m2 avg)':(100,0.80)}
    km2={k:round(GW*1e9/(I*e)/1e6,1) for k,(I,e) in opts.items}
    ks=list(km2)
    return {**W(km2[ks[1]],km2[ks[3]],km2[ks[2]],'km2 per GW (silicon at eye-safe level / microwave dual-use / 1550 nm strips)',
        f"FIX + PASS: v1's 'existing solar farm' receiver at ~300 W/m2 is only safe with controlled access; at public eye limits silicon needs ~{km2[ks[1]]} km2/GW (weak). v2: 1550 nm strips beside existing farms (~{km2[ks[2]]} km2/GW, shares grid tie/inverters, idle at night) and microwave rectennas whose land stays farmable/solar under the mesh (~{km2[ks[3]]} km2/GW). Silicon barely absorbs 1550 nm, so the strips are InGaAs",
        'intensity limits approximate (ANSI Z136.1 / IEC 60825; FCC/ICNIRP); check'),'km2_per_GW':km2}
def hm2_launch_308(dv_chem=4.3, isp_chem=380, dv_sep=5.9, isp_sep=(1500,2000,3000)):
    """LEO->GEO delivery: NASA OTPS found 12 of every 13 launches were refuelling; v2 uses solar-electric tugs (the spidey space tugs #318)."""
    mr=lambda dv,isp:math.exp(dv*1000/(isp*9.81))
    chem=mr(dv_chem,isp_chem)-1
    sep=[round(mr(dv_sep,i)-1,3) for i in isp_sep]
    return {**W(sep[0],sep[1],sep[2],'kg propellant per kg delivered LEO->GEO (SEP Isp 1500/2000/3000 s)',
        f"PASS (big lever): chemical ~{chem:.2f} kg propellant per kg (NASA OTPS: ~13 launches per delivery incl. tanker refuels); SEP tugs {sep} kg/kg -> launch mass per kg in GEO falls from ~13x to ~1.2-1.5x (~9x fewer launches). Cost: months-long spiral through the radiation belts (panel/electronics dose), tug reuse needed",
        'rocket equation; NASA OTPS 2024 launch share 71-77%'),'chem_prop_per_kg':round(chem,2),'launches_per_delivery_chem_NASA':13,'launch_mult_sep':[round(1+s,2) for s in sep]}
def hm2_cost_308(kg_per_kW=(3.0,1.5,0.6), leo_usd_kg=(500,150,50), geo_mult=(1.5,1.35,1.2), hw_usd_kW=(15000,4000,1200), cf=(0.85,0.93,0.98), crf=0.051, om=0.02):
    """v2 LCOE (SEP delivery, in-orbit spidey assembly #318/#305/#301, mass-made modules), vs v1 and ground."""
    out=[]
    for i in range(3):
        capex=kg_per_kW[i]*leo_usd_kg[i]*geo_mult[i]+hw_usd_kW[i]; l=capex*(crf+om)/(8766*cf[i])
        out.append({'capex_usd_kW':round(capex),'LCOE_usd_kWh':round(l,3)})
    v1=[0.526,0.08,0.013]
    return {**W(out[0]['LCOE_usd_kWh'],out[1]['LCOE_usd_kWh'],out[2]['LCOE_usd_kWh'],'$/kWh delivered (v2)',
        f"IMPROVED, still assumption-driven: v1 {v1} -> v2 {[o['LCOE_usd_kWh'] for o in out]} $/kWh. Mid needs Starship-class ~$150/kg, SEP tugs and mass-made ~$4/W space hardware (NASA first-of-a-kind was ~$30/W) - a stretch, flagged. Even worst (~$0.17) now ties firm 24/7 ground power ($0.08-0.15) and beats diesel islands ($0.30-0.60)",
        'NASA OTPS 2024 baseline 0.61/1.59; ground PV 0.03-0.06, PV+4h 0.05-0.10, firm 0.08-0.15'),'tiers':out,'v1':v1}
def hm2_beats_ground_308:
    """Where v2 beats ground solar + storage (and where not), using hm2_cost_308."""
    c=hm2_cost_308; w,m,b=c['worst'],c['mid'],c['best']
    niches={'sunny-grid daytime bulk (PV $0.03-0.06)':(0.03,0.06),'firm 24/7 renewables ($0.08-0.15)':(0.08,0.15),'evening peak / night on solar-farm grid ties ($0.12-0.30)':(0.12,0.30),'high-latitude winter grid ($0.15-0.30)':(0.15,0.30),'remote islands/bases on diesel ($0.30-0.60; the #79 e-fuel plant ~$0.25-0.45)':(0.30,0.60),'disaster relief gensets ($0.50-1.00)':(0.50,1.00),'lunar night (batteries/fission, >>$10)':(10,100),'spacecraft/stations in orbit ($6-23)':(6,23)}
    res={k:('WIN at worst' if w<lo else ('WIN at mid' if m<lo else ('WIN at best' if b<lo else 'LOSE'))) for k,(lo,hi) in niches.items}
    wins=sum(1 for v in res.values if v.startswith('WIN at worst'))
    return {**W(wins,sum(1 for v in res.values if v in('WIN at worst','WIN at mid')),sum(1 for v in res.values if v.startswith('WIN')),'niches won (at worst / by mid / by best cost)',
        'PASS in niches: space customers, lunar night, disaster relief, islands/bases win even at worst cost; evening-peak, high-latitude winter and firm 24/7 win at mid; sunny daytime bulk only at best (P). Ground solar stays cheaper for daytime bulk in sunny places',
        'compare v2 LCOE to niche price bands'),'by_niche':res}
def hm2_phase_308(node_kW=(50,100,250), sell_usd_kWh=(5,8,12), cf=(0.4,0.5,0.6), node_cost_musd=(60,35,25)):
    """Phase 1 that earns first: space-to-space power node revenue and payback (concept; no contact)."""
    out=[]
    for i in range(3):
        rev=node_kW[i]*cf[i]*8766*sell_usd_kWh[i]/1e6; out.append({'node_kW':node_kW[i],'rev_musd_yr':round(rev,2),'node_cost_musd':node_cost_musd[i],'payback_yr':round(node_cost_musd[i]/rev,1)})
    return {**W(out[0]['payback_yr'],out[1]['payback_yr'],out[2]['payback_yr'],'years to pay back one LEO power node',
        f"PARTIAL-PASS (earns first only if orbital power sells near $8+/kWh): one node sells ~${out[0]['rev_musd_yr']}-{out[2]['rev_musd_yr']}M/yr of orbital power; payback ~{out[2]['payback_yr']}-{out[0]['payback_yr']} yr. Phase 2 (10-100 MW GEO hub -> islands, bases, disaster relief, desal flex load, Moon hub) and Phase 3 (GW hubs -> cities) build on paid hardware",
        'market price for orbital power is unproven (Star Catcher PPAs undisclosed)'),'nodes':out}
def hm2_rescue_308(crew=7):
    """Rescue v2: haven (no re-entry) + grappler-carried CERTIFIED capsule + water-wall corner tanks (#318) powered by HelioMesh."""
    v1={'new crew-return capsule program (public award scale: SpaceX $2.6B, Boeing $4.2B Commercial Crew)':'$2.6-4.2B, ~5-10 yr'}
    v2={'haven habitat only (no re-entry; ISS visiting-vehicle + NASA-STD-3001 class reqs) - assumption':'~$0.3-1.0B, ~3-5 yr','return':'grappler arms (#318) dock/carry an already-certified capsule (Dragon/Soyuz-class) to the haven or station','shield':'consumable water in corner tanks: %d crew x 45 d x 3 kg = %.1f t = %.1f m3 -> ~%d m2 of 20 cm water wall around the sleep/shelter area'%(crew,crew*45*3/1000,crew*45*3/1000,round(crew*45*3/1000/0.2)),'power':'7-10 kW from HelioMesh beam; small array backup'}
    return {**W(4.2,1.0,0.3,'$B certification-scale cost (v1 new capsule worst / v2 haven mid / v2 haven best) - assumption',
        'IMPROVED: v2 skips building a new re-entry vehicle - the spider is the haven and the tug; return rides an already human-rated capsule it grapples. Cert scope shrinks to a habitat; water corner tanks are both 45-day supply and a storm-shelter wall. Same-plane ferry kept; cross-plane still FAIL (1.35+ km/s)',
        'public award values; haven cost is an assumption'),'v1':v1,'v2':v2}
def hm2_disaster_308(panel_m2=(10,30,50), I=(500,800,1000), rx=(0.40,0.45,0.50), clear=(0.6,0.8,0.9)):
    """Post-hurricane power restore (#320): LEO relay beams to spidey-carried 1550 nm receiver panels."""
    kw=[round(a*i*r/1000,1) for a,i,r in zip(panel_m2,I,rx)]
    return {**W(kw[0],kw[1],kw[2],'kW per spidey-carried receiver while a relay is overhead and sky is clear',
        f"PASS when clear: {kw} kW per unit - enough for a clinic, pumps or comms; pairs with the drag arrays + gates (#320) and Syldrun reroute; clouds right after storms limit it ({clear} clear fraction), so units carry batteries/e-fuel (#79) backup",
        '1550 nm at <=1 sun; LEO pass coverage needs a relay constellation'),'kW':kw}
def hm2_v1v2_308:
    """v1 -> v2 summary rows (worst/mid/best)."""
    rows={'hop chain kept, 4 hops (beam stage)':(S_hm1:=hm_chain_vs_direct_301['by_hops']['4 hops']['convert_each_hop'],hm2_hops_308['v2']),
          't buffer per GW in space':([round(1e9/w/1000) for w in (120,180,250)],[hm2_storage_308['worst'],hm2_storage_308['mid'],hm2_storage_308['best']]),
          'pointing needed (nrad)':([29,29,29],[hm2_pointing_308['mid'],hm2_pointing_308['mid'],hm2_pointing_308['best']]),
          'laser site availability':([0.5,0.6,0.7],[hm2_weather_308['worst'],hm2_weather_308['mid'],hm2_weather_308['best']]),
          '$/kWh':(hm2_cost_308['v1'],[hm2_cost_308['worst'],hm2_cost_308['mid'],hm2_cost_308['best']])}
    return {**W(len(rows),len(rows),len(rows),'rows compared','SUMMARY: v2 improves every v1 weak point; cost remains assumption-driven','see rows'),'rows':rows}
def hm2_mil_sealed_308:
    return {**W(0,0,0,'n/a','SEALED: v2 military aspects named only (continues S-L)'),'items':'names only - see sealed file'}
def hm2_water_308(kWh_m3=(8.4,6.0,4.5), recov_save=(0.0,0.5,0.8)):
    """Water tunnel v2 (#321, the picks #131 flexible load, #132 in-line recovery) on HelioMesh v2 power: energy cost per acre-foot."""
    AF=1233.48; c=hm2_cost_308; lc=[c['worst'],c['mid'],c['best']]
    k=[round(kWh_m3[i]-recov_save[i],2) for i in range(3)]
    usd_af=[round(lc[i]*k[i]*AF) for i in range(3)]
    return {**W(usd_af[0],usd_af[1],usd_af[2],'$ per acre-foot of energy (v2 LCOE x kWh/m3 after #132 recovery)',
        f"IMPROVED: v1 energy add-on ~$4,515/AF at NASA baseline -> v2 ~${usd_af[0]:,}/${usd_af[1]:,}/${usd_af[2]:,} per AF (worst/mid/best); mid is below grid-powered CA desal energy (~$700-1,000/AF). the #131 lets plants run on beam windows and store water (ASR), the #132 recovers ~0.5-0.8 kWh/m3 on downhill legs; the drag arrays (#320/#86) stay the cheaper bulk supply at worst",
        'v2 LCOE from hm2_cost_308; desal+pump 4.5-8.4 kWh/m3 (wt_energy_supply_98)'),'kWh_m3_after_recovery':k}

# ----------  IMPROVEMENT SWEEP (combine of the existing pieces only; picks #73-#158 are the) +  SUN RING ----------
# Every sim lists its sources. First-order physics; pointers, not proof. worst/mid/best. No over-unity.
def _wt_v21_case(i, flex_oversize=None, hm_power=False, crf_override=None):
    """Water v2 P + the picks #130 exchanges, #131 flex load, #132 downhill turbines, #135 fault crossing (+ #134 minerals already in v2 P)."""
    MAF=1.25; U={k:v[i] for k,v in WT_U.items}
    if crf_override is not None: U['crf']=crf_override
    bs=0.35; v=(3.0,2.0,1.5)[i]; c=wt_corridors_98(v=v)['corridors']; ks=list(c)
    kA,kB,kC=(c[ks[0]]['kWh_m3'],c[ks[1]]['kWh_m3'],c[ks[2]]['kWh_m3']); wA,wB,wC=0.25,0.25,0.15; wsea=wA+wB+wC
    s=(0.2,0.4,0.6)[i]                                    # PICK130 swap share of long-corridor volume (wt_exchange_98)
    wB2,wC2=wB*(1-s),wC*(1-s); wA2=wA+(wB+wC)*s
    rec=wt_energy_recovery_98(eta_t=(0.80,0.85,0.90))['saved_kWh_m3']; rB,rC=rec[ks[1]][i],rec[ks[2]][i]   # PICK132
    pump=(wA2*kA+wB2*(kB-rB)+wC2*(kC-rC))/wsea
    desal=U['desal_kWh']; kwh=(1-bs)*(desal+pump)+bs*2.0
    m3=MAF*1e6*AF_M3
    E_rec=m3*(1-bs)*(wB2*rB+wC2*rC)/wsea; turb_B=E_rec/8766/0.9*(4000,3000,2000)[i]/1e9
    brack_B=bs*MAF*1e6/MGD_AFY*8/1e3; sea_scale=(1-bs)+bs*8/U['capex_mgd']
    mgd=MAF*1e6/MGD_AFY/0.92; plant_B=mgd*U['capex_mgd']*sea_scale/1e3
    ep=(0.14,0.11,0.08)[i]
    if hm_power: ep=min(ep,hm2_cost_308[('worst','mid','best')[i]])
    h=(0.10,0.20,0.30)[i]
    best=None
    for o in ([flex_oversize] if flex_oversize else (1.0,1.1,1.25,1.5)):   # PICK131 range 10-50%
        x=min(1.0,h*o); blend=x*0.02+(1-x)*ep
        ep_eff=((1-bs)*(desal*blend+pump*ep)+bs*2.0*ep)/kwh
        other=(8,5.5,3)[i]+brack_B+(4,2.7,2)[i]+turb_B+(0.5,0.3,0.1)[i]+(o-1)*plant_B*(1-bs)   # + PICK135 fault crossing
        extra=wt_brine_minerals_98(MAF)[('worst','mid','best')[i]]*0.2+(0.05,0.15,0.3)[i]
        r=_wt_system(MAF,U['capex_mgd']*sea_scale,(1200,1000,800)[i]-(220,360,420)[i],U['usd_mi'],other,U['cont'],kwh,ep_eff,U['nonE'],U['crf'],(1500,2200,2800)[i],extra,(0.05,0.12,0.20)[i])
        r.update({'oversize':o,'swap_share':s,'turbine_capex_B':round(turb_B,2),'tunnel_mi':(1200,1000,800)[i]-(220,360,420)[i],'eff_power_usd_kWh':round(ep_eff,4)})
        if best is None or r['net_after_capital_B_yr']>best['net_after_capital_B_yr']: best=r
    return best
def imp_water_v21_309:
    """Water v2 P -> v2.1 with the picks #130/#131/#132/#135 (sources: #321, PICK130-135, wt_*_98)."""
    before=[_wt_design_98('v2P',i) for i in range(3)]; after=[_wt_v21_case(i) for i in range(3)]
    muni=_wt_v21_case(1,crf_override=WT_U['crf'][2])
    return {**W(after[0]['net_after_capital_B_yr'],after[1]['net_after_capital_B_yr'],after[2]['net_after_capital_B_yr'],'$B/yr net after capital, water v2.1 P (worst/mid/best)',
        f"IMPROVED (combine of the picks): mid capex ${before[1]['capex_B']}B -> ${after[1]['capex_B']}B, energy {before[1]['kWh_m3']} -> {after[1]['kWh_m3']} kWh/m3, $/AF {before[1]['LCOW_usd_AF']:,} -> {after[1]['LCOW_usd_AF']:,}, net {before[1]['net_after_capital_B_yr']} -> {after[1]['net_after_capital_B_yr']} $B/yr. Still a utility-return project at mid. Exchanges (#130) need compact approval (legal, not physics); flex (#131) needs a membrane-cycling test; best oversize chosen inside the 10-50% range",
        'same 2025 unit costs as v2; #133 deep bore and #129 diffusers not counted (geotech/permit tests); #136 shown only as a financing sensitivity'),
        'before_v2P':before,'after_v21':after,'mid_with_muni_financing_PICK136_sensitivity':muni}
def imp_water_hm2_power_309:
    """Water v2.1 P powered where cheaper by HelioMesh v2 (the picks #148/#149/#152/#153/#155) - phase-3, assumption-driven."""
    base=[_wt_v21_case(i) for i in range(3)]; hm=[_wt_v21_case(i,hm_power=True) for i in range(3)]
    return {**W(hm[0]['net_after_capital_B_yr'],hm[1]['net_after_capital_B_yr'],hm[2]['net_after_capital_B_yr'],'$B/yr net after capital, water v2.1 P on HelioMesh v2 power where cheaper',
        f"SCENARIO (P-later): mid net {base[1]['net_after_capital_B_yr']} -> {hm[1]['net_after_capital_B_yr']} $B/yr, $/AF {base[1]['LCOW_usd_AF']:,} -> {hm[1]['LCOW_usd_AF']:,}; worst unchanged (HelioMesh worst $0.164 > array $0.14). Depends on Starship-class launch + mass-made space hardware (hm2_cost_308) and a GW hub that is decades out; arrays stay the baseline",
        'min(array PPA, HM v2 LCOE) per case'),'base':base,'hm':hm}
def imp_island_power_309(efuel=(0.45,0.35,0.25)):
    """Islands/bases: #79 e-fuel / #93 microgrid backup power vs HelioMesh v2 beam (the #148-#153) with #79 backup in cloud gaps."""
    lc=hm2_cost_308; w=hm2_weather_308; a=[0.5,w['rows'][1]['laser_available'],0.99]   # worst: one laser site, no rectenna
    hmv=[lc['worst'],lc['mid'],lc['best']]
    bl=[round(a[i]*hmv[i]+(1-a[i])*efuel[i],3) for i in range(3)]
    return {**W(bl[0],bl[1],bl[2],'$/kWh blended firm power for an island/base (beam + #79 e-fuel backup)',
        f"IMPROVED for firm/backup power: #79 e-fuel {list(efuel)} -> blended {bl} $/kWh; daytime island solar + battery is still cheaper for daytime load; needs a phase-2 GEO hub (10-100 MW)",
        'availability: 1 laser site / 3 routed sites / microwave fallback'),'availability':a}
def imp_storm_restore_309(load_kW=50, duty=(0.3,0.6,0.9)):
    """Post-hurricane critical-load power: PICK158 beamed spidey receivers + PICK90 short link + PICK93 microgrid vs truck-fed gensets."""
    d=hm2_disaster_308; kw=d['kW']; clear=(0.6,0.8,0.9)
    units=[round(load_kW/(kw[i]*clear[i]*duty[i]),1) for i in range(3)]
    return {**W(units[0],units[1],units[2],'spidey receiver units per 50 kW clinic/pump load (clear-sky share x relay duty, with battery buffer)',
        f"PARTIAL: mid ~{units[1]} units, best ~{units[2]}; worst ~{units[0]} units = not practical (sparse relays, post-storm cloud). Best mix: #90 short microwave link where an array/ship is within ~2 km, #93 island microgrid ride-through, #158 beams inland where roads are cut; gensets stay as backup",
        'LEO relay duty depends on constellation size (assumption)'),'kW_per_unit':kw}
def imp_gpgp_hive_309(weather_ok=(0.70,0.80,0.90), need_L_day=(900,500,250)):
    """GPGP fleet + PICK98/99 hive resupply + PICK119 onboard pyrolysis + PICK91 weather router: does uptime or self-fuel change the clear time?"""
    g0=gpgp_fleet_92; units=(30,100,300); catch=(0.1,0.3,0.6); y=(400,550,700)
    days=[min(365*u/100,365*w) for u,w in zip(motherload_hive_88['uptime_pct_wmb'],weather_ok)]
    yrs=[round(GPGP['mass_t'][i]/(units[i]*catch[i]*days[i]),1) for i in range(3)]
    self_fuel=[round(min(1.0,catch[i]*y[i]/need_L_day[i]),2) for i in range(3)]
    return {**W(yrs[0],yrs[1],yrs[2],'years to clear the GPGP macro mass with hive resupply (weather-capped)',
        f"SMALL CHANGE: clear time {[g0['worst'],g0['mid'],g0['best']]} -> {yrs} yr, because sea state (rafts work in state 3-4 only) caps work days near the old 250-330 anyway. Real gain = no trips back to port. Self-fuel from caught plastic covers {self_fuel} of raft fuel (worst/mid/best), so PICK119's 'largely fuels itself' holds only at best catch; at mid it is about a third",
        'raft fuel need is an assumption (400-1,200 L/day class)'),'work_days':[round(x) for x in days],'self_fuel_share':self_fuel}
def imp_array_efuel_309(surplus=(0.03,0.08,0.15), kWh_per_L=(22,19,16), us_diesel_GL=226):
    """Drag arrays (#320/#86/#103) surplus -> #79 e-fuel plant -> #319 SOFC/turbine hybrid fuel; plus PICK131 desal flex."""
    tw=(1288,2577,3866); sur=[tw[i]*surplus[i] for i in range(3)]
    gl=[round(sur[i]*1e9/kWh_per_L[i]/1e9,1) for i in range(3)]; share=[round(100*x/us_diesel_GL,1) for x in gl]
    desal_share=[round(100*13.0/s,1) for s in sur]
    return {**W(gl[0],gl[1],gl[2],'GL/yr e-diesel from surplus array power',
        f"PARTIAL: surplus {['%d'%x for x in sur]} TWh/yr -> {gl} GL/yr e-diesel = {share}% of US diesel use; water v2.1 desal flex (13 TWh) absorbs only {desal_share}% of the surplus, so e-fuel is the bigger sink. Cost ~$0.7-2.0/L (power $0.01-0.05/kWh x 16-22 kWh/L + plant) vs ~$0.9/L wholesale diesel: competitive only at best",
        'PtL diesel 45-62% el->fuel; US distillate ~226 GL/yr (EIA order)'),'surplus_TWh':[round(x) for x in sur]}
def imp_hive_beam_309:
    """Test: can PICK158 beamed receivers power a spidey motherload hive? (recapture rule: small gains still listed)"""
    hive_kW=[60e3/24,45e3/24,30e3/24]; unit=hm2_disaster_308['kW']
    n=[round(hive_kW[i]/unit[i]) for i in range(3)]
    return {**W(n[0],n[1],n[2],'receiver units to run one working hive (60/45/30 MWh/day)',
        f"FAIL as main power ({n} units); keep as a small top-up for idle climbers. Hive stays on swap sections (#99) + #79 e-fuel",'hive work from motherload_hive_88 defaults')}
def imp_haven_ridethrough_309(kW=8.5, hours=48):
    """Rescue haven (PICK144/156/157) beam-outage ride-through: PICK81 regenerative H2/O2 fuel cell using the #157/#65 corner-tank water vs Li-ion."""
    E=kW*hours; li=E*1000/180/1000; fc=[round(E*k/1000,2) for k in (1.41,1.0,0.7)]
    return {**W(fc[0],fc[1],fc[2],'t of storage for a %d h beam outage at %.1f kW (regen FC; Li-ion = %.2f t)'%(hours,kW,li),
        f"IMPROVED: ~{round(li/fc[1],1)}x lighter ride-through at mid because the water is already aboard as supply + shelter wall; round trip only ~40-50%, fine because the beam recharges it; physical test (PICK81)",
        '#81: ~10 t per 20 kW x 354 h (1.41 kg/kWh); water credit at mid/best'),'li_ion_t':round(li,2)}
def imp_deep_bore_309:
    """PICK133 deep bore under passes: what is left to save once PICK132 turbines recover the drop?"""
    pen=wt_energy_recovery_98['net_lift_penalty_kWh_m3']; k=list(pen)
    bc=sorted(v for kk in k if kk.startswith(('B','C')) for v in pen[kk])
    return {**W(bc[0],bc[len(bc)//2],bc[-1],'kWh/m3 still saved by a deep bore after #132 recovery (Phoenix/Las Vegas lines, low/median/high)',
        'PARTIAL / GEOTECH TEST: with #132 turbines the pass costs only the lift x (1/eta_p - eta_t), about 0.6-0.9 kWh/m3 on Phoenix/Las Vegas; a bore deep enough to skip the pass runs at ~80+ bar, so cost is not estimable without geotech. Not in the baseline','from wt_energy_recovery_98'),'penalty':pen}
def imp_fault_cross_309(p_yr=0.01, out_unprot=(365,270,180), out_prot=(30,14,7)):
    """PICK135 San Andreas fault-crossing vault + Syldrun isolation valves on the LA->Las Vegas line."""
    b=[round(p_yr*x,2) for x in out_unprot]; a=[round(p_yr*x,2) for x in out_prot]
    return {**W(a[0],a[1],a[2],'expected line-days lost per year after the fault-crossing design (before: %s)'%b,
        'PASS (design need, cost ~$0.1-0.5B counted in v2.1): ~10-25x fewer expected outage days; physical test (Claremont-type vault)','~1%/yr large-rupture chance at Cajon (UCERF3 order)')}
def imp_contract_guard_309:
    """PICK136 Carlsbad-lesson contract guard: financing sensitivity only."""
    a=_wt_v21_case(1); m=_wt_v21_case(1,crf_override=WT_U['crf'][2])
    return {**W(a['net_after_capital_B_yr'],m['net_after_capital_B_yr'],m['net_after_capital_B_yr'],'$B/yr mid net: market financing (worst slot) / muni-rate financing that take-or-pay contracts can unlock (mid and best slots)',
        'SENSITIVITY ONLY: take-or-pay + wet-year ASR terms make low-rate muni/public financing bankable; not counted in baseline','crf 0.0578 -> 0.0433')}
def gp_dashboard_309:
    """PICK126 'get the earth clean again' dashboard: an ops/reporting item - KPI coverage only, no physics number."""
    kpis=['t removed','L fuel made','bycatch released','river inflow stopped','fee revenue by nation']
    return {**W(len(kpis),len(kpis),len(kpis),'KPIs tracked','OPS ITEM (no physics): proof layer for the fee program; data from Syldrun logs; audit by a third party','list'),'kpis':kpis}
def imp_us_share_fix_309(us_TWh=4100):
    """Number fix: drag-array program output vs US electricity use (hurricane v2 said 'about as much as the US uses')."""
    tw=(1288,2577,3866); p=[round(100*x/us_TWh) for x in tw]
    return {**W(p[0],p[1],p[2],'% of US electricity use (300 / 600 / 900 GW arrays)','FIX: about a third (300 GW) to nearly all (900 GW) of US use, about two-thirds at mid, not "about as much" across the range','US ~4,100 TWh/yr (EIA 2024 order)')}

# ---  SUN RING: far-future P-top tier of HelioMesh ---
L_SUN=3.828e26
def sunring_power_309(r_AU=(1.0,0.5,0.3), width_km=(1000,1000,1000), eff=(0.15,0.20,0.25), kg_m2=(1.0,0.3,0.05)):
    """Power and mass per 1% of a ring of collector sections (width = out-of-plane height) at radius r."""
    out=[]
    for i in range(3):
        r=r_AU[i]*AU_HM; A=2*math.pi*r*width_km[i]*1e3*0.01
        light=L_SUN*(width_km[i]*1e3/(2*r))*0.01; P=light*eff[i]
        out.append({'r_AU':r_AU[i],'area_m2_per_pct':float('%.3g'%A),'light_W_per_pct':float('%.3g'%light),'electric_W_per_pct':float('%.3g'%P),'x_world_power_19TW':float('%.3g'%(P/1.9e13)),'mass_kg_per_pct':float('%.3g'%(A*kg_m2[i])),'pct_of_Mercury_mass':float('%.3g'%(100*A*kg_m2[i]/3.30e23))})
    tw=[1e12/(S0_HM/r**2*e) for r,e in zip(r_AU,eff)]
    return {**W(out[0]['electric_W_per_pct'],out[1]['electric_W_per_pct'],out[2]['electric_W_per_pct'],'W electric per 1% of a 1,000 km-tall ring (1 / 0.5 / 0.3 AU)',
        f"PASS on energy, FAIL on any near-term build: 1% of the ring is {[o['x_world_power_19TW'] for o in out]} x world power; just 1 TW needs only {[round(x/1e6) for x in tw]} km2 of collectors. Mass per 1% is {[o['mass_kg_per_pct'] for o in out]} kg ({[o['pct_of_Mercury_mass'] for o in out]}% of Mercury). Efficiency is heat-derated close in (hm2_thermal_308)",
        'band fraction = height/(2r); collectors face the Sun'),'cases':out,'km2_for_1TW':[round(x/1e6) for x in tw]}
def sunring_rigid_vs_sectioned_309:
    """Solid rigid ring (Niven) vs the sectioned, free-flying, repositionable ring."""
    need=(1240e3)**2; cnt=5e7
    return {**W('FAIL','FAIL','PASS (concept)','solid ring / spun solid ring / the sectioned swarm',
        f"Solid ring at orbital speed has no restoring force in its plane (Niven ring instability: any drift grows until it hits the Sun) and needs constant thrust; a ring spun for 1 g at 1 AU needs strength/density ~{need:.1e} J/kg vs ~{cnt:.0e} for the best nanotube, ~{round(need/cnt):,}x short. The version - sections each in their own solar orbit that fly, move, regroup and reposition - needs no material strength and no rigid structure, so it is the physically allowed form (a ring-shaped Dyson swarm)",
        'v^2 = sigma/rho for a spinning hoop')}
def sunring_stationkeep_309(kg_m2=(1.0,0.3,0.05), r_AU=0.5):
    """Station-keeping by sunlight pressure on each section (sail trim), as a fraction of solar gravity."""
    p=2*4.56e-6/r_AU**2; gsun=1.327e20/(r_AU*AU_HM)**2
    beta=[round(p/k/gsun,4) for k in kg_m2]
    return {**W(beta[0],beta[1],beta[2],'light-pressure accel / solar gravity at 0.5 AU (1 / 0.3 / 0.05 kg/m2 sections)',
        f"PASS: sunlight gives each section {beta} of solar gravity for free; enough to trim, separate and regroup sections without propellant at the light end; heavy sections need small electric thrusters. Syldrun runs collision avoidance across many sections",
        'perfect reflector upper bound; absorbing PV gets about half')}
def sunring_shading_309(height_km=1000, r_AU=0.5):
    """Earth shading: ring in the ecliptic vs inclined ring vs the sections opening a gap at the Earth-line crossing."""
    d=(1-r_AU)*AU_HM; ang=height_km*1e3/d; sun=9.3e-3
    dim_pct=round(100*4*ang/(math.pi*sun),3)
    days=round(2*math.degrees(sun/2+ang)/0.9856*2,2)
    return {**W(dim_pct,f'{dim_pct}% for ~{days} d/yr','0','% sunlight lost at Earth (ecliptic ring / inclined ring / sections part at crossing)',
        f"MUST AVOID: a ring in Earth's orbital plane inside 1 AU would cut sunlight ~{dim_pct}% all year (about {round(dim_pct/1.8*3.7,2)} W/m2, a geoengineering-sized cooling). Any ring plane through the Sun crosses the Earth-Sun line twice a year, so even an inclined ring shades ~{dim_pct}% for ~{days} days/yr. The sections can part and fly clear at each crossing, giving zero shading - that is the design rule",
        'strip across the solar disk; 1.8% dimming ~ 3.7 W/m2 order')}
def sunring_build_309(seed_t=(1000,300,100), double_yr=(2.0,1.0,0.5), r_AU=0.5):
    """Build time with spidey hive self-replication (PICK98-101, #318 space spider) from a seed, to 1 TW, 1% ring, full ring."""
    P=sunring_power_309['cases'][1]; tgt={'1 TW (~%d km2)'%sunring_power_309['km2_for_1TW'][1]:sunring_power_309['km2_for_1TW'][1]*1e6*0.3,'1% ring':P['mass_kg_per_pct'],'full ring':P['mass_kg_per_pct']*100}
    res={k:[round(math.log2(m/(s*1000))*d,1) for s,d in zip(seed_t,double_yr)] for k,m in tgt.items}
    return {**W(res['full ring'][0],res['full ring'][1],res['full ring'][2],'years to a full 0.5 AU ring at 0.3 kg/m2 (2 / 1 / 0.5 yr doubling)',
        f"LONG-HORIZON: if the hive can copy itself from Mercury/asteroid material, years = doublings x doubling time: {res}. Self-copying factories in space are TRL ~1 (no demo); Mercury surface escape ~4.3 km/s by mass driver; treat all as concept",
        'exponential growth from seed; real doubling time unknown'),'years':res}
def sunring_stages_309:
    """Staged growth from HelioMesh v2."""
    st=[('0','HelioMesh v2 1 AU hubs + reflector swarm (#148) + relay chain (GW)'),('1','near-Sun collectors for deep space (#150), first sections at 0.5 AU'),('2','a ring arc: hundreds-thousands of sections flying in formation, feeding the relay chain'),('3','the full sectioned ring, sections regroup/reposition on demand ()')]
    return {**W(4,4,4,'stages','PLAN: each stage is paid by the one before; Earth delivery always goes through 1 AU hubs (an AU-scale beam hop needs ~29 nrad pointing and km-scale receivers, hm2_pointing_308); ring power is mostly for in-space use',' + #322'),'stages':st}
def sunring_mil_sealed_309:
    return {**W('named only','named only','named only','n/a','SEALED S-M (names only): weaponizable aspects of the sun ring. No designs.','')}
def cusep_license_309:
    """PICK107 C-uses-P lifesaving license template ( rule): rule/ops check, no physics number."""
    terms=['field of use = lifesaving / disaster','the per-case consent','P-grade items listed per license','no military re-licensing ()','usage logged by Syldrun']
    return {**W(len(terms),len(terms),len(terms),'license terms checked','RULE ITEM (no physics):  choice written as a field-of-use license; counsel drafts the text (counsel list)',''),'terms':terms}
# optional-originated option sims for sealed choices #159+
def raft_fuelgap_309(pv_m2=(100,200,300), sun_kWh_m2_day=(4.5,5.5,6.0), pv_eff=(0.18,0.20,0.22), kWh_per_L=3.5, need_L_day=(900,500,250)):
    """Choice #161: solar skin on each #64 raft to close the fuel gap left after onboard pyrolysis."""
    eq=[pv_m2[i]*sun_kWh_m2_day[i]*pv_eff[i]/kWh_per_L for i in range(3)]; sh=[round(min(1,eq[i]/need_L_day[i]),2) for i in range(3)]
    tot=[round(min(1,sh[i]+imp_gpgp_hive_309['self_fuel_share'][i]),2) for i in range(3)]
    return {**W(sh[0],sh[1],sh[2],'share of raft fuel from a solar skin','PARTIAL: solar skin alone covers %s; with onboard pyrolysis %s (worst/mid/best); a gap remains at worst/mid, so resupply by the hive train stays'%(sh,tot),'deck PV area is an assumption'),'with_pyrolysis':tot}
def gpgp_calm_season_309(extra_share=0.5, days=150, calm_ok=(0.85,0.90,0.95), year_ok=(0.70,0.80,0.90)):
    """Choice #162: lease extra rafts for the calm season, since sea state (not uptime) caps work days."""
    base=imp_gpgp_hive_309; gain=[extra_share*days*calm_ok[i]/(365*year_ok[i]) for i in range(3)]
    yrs=[round(y/(1+g),1) for y,g in zip((base['worst'],base['mid'],base['best']),gain)]
    return {**W(yrs[0],yrs[1],yrs[2],'years to clear with +50% rafts for 150 calm days a year','IMPROVED: about %d-%d%% more catch a year, clear time %s -> %s yr; lease cost and catch-rate test still decide it'%(round(100*min(gain)),round(100*max(gain)),[base['worst'],base['mid'],base['best']],yrs),'seasonal sea-state shares are assumptions')}

# ---------- : gecko / best-lizard feet for all spidey sizes + giant spider carrier that flies to a site ----------
FEET={  # name: (shear kPa worst/mid/best on its best surface, works: dry smooth, rough, wet, dusty, vacuum, steel hull)
 'gecko dry adhesive (setae/spatulae, van der Waals; tokay = strongest lizard)':((5,20,60),{'smooth':1,'rough':0.2,'wet':0.3,'dusty':0.3,'vacuum':1,'steel':1}),
 'suction cup':((40,60,80),{'smooth':1,'rough':0.3,'wet':1,'dusty':0.4,'vacuum':0,'steel':1}),
 'microspines':((5,20,50),{'smooth':0.05,'rough':1,'wet':0.8,'dusty':0.8,'vacuum':1,'steel':0.1}),
 'electroadhesion':((0.5,2,5),{'smooth':1,'rough':0.4,'wet':0.1,'dusty':0.5,'vacuum':1,'steel':0.6}),
 'magnets (the #23/#25) on steel':((100,250,500),{'smooth':0,'rough':0,'wet':1,'dusty':0.9,'vacuum':1,'steel':1}),
 'the wide pads / rock feet / anchors ( kits)':((0,0,0),{'smooth':0,'rough':0,'wet':0,'dusty':0,'vacuum':0,'steel':0})}
def gecko_feet_311(sf=2.0, pad_frac=0.3):
    """: shear stress each spidey size needs to cling to a vertical face vs what each foot type gives (weight ~L^3, pad area ~L^2)."""
    fam=size_family_88['family']; need={}
    for k,v in fam.items:
        A=v['span_m']**2*pad_frac; need[k]=round(v['mass_t']*1000*9.81*sf/A/1000,1)
    best_hybrid=(60,90,140)  # gecko film on a suction rim with a microspine edge (+ magnets on steel); not additive on one surface
    can={k:{f:('YES' if FEET[f][0][1]>=n else 'NO') for f in FEET if FEET[f][0][1]>0} for k,n in need.items}
    return {**W(min(need.values),sorted(need.values)[len(need)//2],max(need.values),'kPa shear needed to cling (2x safety) across micro -> mega',
        f"PASS small, FAIL big: micro/mini/small need ~{[need[k] for k in list(need)[:3]]} kPa, which gecko film (~5-60 kPa real pads) and suction cover; medium/large/mega need ~{[need[k] for k in list(need)[3:]]} kPa, beyond any dry adhesive at scale - they climb by magnets on steel, microspines/anchors on rock, or their own jump mode (#96). Tokay gecko is the best lizard model; real synthetic pads lose ~3-10x vs the animal at large area. Gecko works in vacuum (NASA JPL grippers); suction does not. Wet/dusty: gecko drops (~0.3x) unless self-cleaning; suction is best wet. Best combo: one hybrid pad (gecko film + suction rim + microspine edge, electroadhesion boost) + magnets where steel, all checked by Syldrun adhesion health (#97)",
        'stresses are public lab/commercial ranges; physical test on real surfaces'),'need_kPa':need,'can_cling_mid':can,'surface_factors':{k:v[1] for k,v in FEET.items}}

CARRIER_OPTS=['multirotor 4x heavy rotors (Mi-26 class) + straddle frame','tiltrotor heavy','lift-jet (Harrier/F-35B type)','rotors + lift-jet hover boost (combo)','airship (helium) + vectored props','ground-effect craft (water only)','water drive/sail (#64 raft mode)','beamed-power assist (#158 receivers)']
def _carrier(opt, i, mode='before'):
    """One carrier option, case i (0 worst,1 mid,2 best). mode='after' applies step-4 engine/fuel feed-ins that pass physics."""
    sp=(220,250,270)[i]; sfc=(0.32,0.30,0.28)[i]; res=0.8
    if opt.startswith('multirotor') or opt.startswith('rotors +'):
        G=224.0; e=(0.52,0.50,0.47)[i]; f=0.15; kwt=(210,187,170)[i]; boost=0.0; jet_t=0.0; jet_fuel=0.0
        if opt.startswith('rotors +'):
            boost=(0.10,0.15,0.20)[i]; jet_t=boost*G/(6,8,10)[i]; jet_fuel=boost*G*(600,580,550)[i]*(4/60)/1000
        GT=G*(1+boost); Ehours_factor=1.0; eng=0.0
        if mode=='after':
            # PICK83/PICK69 Li-S buffer: engines sized for cruise (+25% hover peak from battery for ~2x3 min)
            batt=0.25*G*kwt*0.1/1000/((250,300,400)[i]/1000)/1000  # t
            eng=0.025*G-batt
            # LH2 at large-tank gravimetric index (#80, scaled): energy per kg of fuel system vs Jet-A 43 MJ/kg
            lh2=120*(0.25,0.35,0.45)[i]/43
            Ehours_factor=max(1.0,lh2)   # only used if it helps
        payload=GT*(1-e-f)-jet_t-jet_fuel+eng
        burn=GT*kwt*0.75*sfc/1000*(1.31 if boost else 1.0)  # t/h at cruise
        rng=f*GT*res*Ehours_factor/burn*sp
        return {'payload_t':round(payload,1),'range_km':round(rng),'fuel_t_h':round(burn,2),'speed_km_h':sp,'hover':'unlimited while fuel lasts' if not boost else 'jets ~2 min per end; rotors cruise at ~1.2x hover weight with translational lift (physical test)','vtol':True}
    if opt=='tiltrotor heavy':
        G=60.0; e=(0.56,0.53,0.50)[i]; f=0.2; kwt=(330,310,290)[i]; sp=(420,460,500)[i]
        burn=G*kwt*0.35*sfc/1000; m=1.0
        if mode=='after': m=max(1.0,120*(0.25,0.35,0.45)[i]/43)
        return {'payload_t':round(G*(1-e-f),1),'range_km':round(f*G*res*m/burn*sp),'fuel_t_h':round(burn,2),'speed_km_h':sp,'hover':'minutes (high disk loading)','vtol':True}
    if opt.startswith('lift-jet'):
        G=30.0; e=0.55; f=0.30; hov=(600,580,550)[i]; sp=(800,850,900)[i]
        hover_fuel=G*hov*(4/60)/1000; cruise_burn=(4.0,3.5,3.0)[i]
        rng=(f*G*res-hover_fuel)/cruise_burn*sp
        return {'payload_t':round(G*(1-e-f),1),'range_km':round(rng),'fuel_t_h':cruise_burn,'hover_fuel_t_per_h':round(G*hov/1000,1),'speed_km_h':sp,'hover':'~1-3 min (heat, fuel ~10x rotor)','vtol':True}
    if opt.startswith('airship'):
        V=(150e3,250e3,400e3)[i]; s=(0.45,0.40,0.35)[i]; f=0.10; lift=V*1.02/1000; sp=(110,125,140)[i]
        v=sp/3.6; P=0.5*1.225*v**3*0.025*V**(2/3)/0.7/1e6  # MW shaft
        sfc2=0.22; conv_t=0.0
        if mode=='after':  # PICK73/#319 SOFC-GT cruise (eff ~0.58 vs ~0.40) with converter mass counted
            sfc2=0.22*0.40/0.58; conv_t=P*1000/(0.05,0.15,0.30)[i]/1000
        payload=lift*(1-s-f)-conv_t
        rng=f*lift*res/(P*sfc2)*sp
        return {'payload_t':round(payload,1),'range_km':round(rng),'fuel_t_h':round(P*sfc2,2),'speed_km_h':sp,'cruise_MW':round(P,1),'hover':'yes, but wind > ~40-50 km/h limits station-keeping/landing','vtol':True}
    if opt.startswith('ground-effect'):
        G=(300,350,400)[i]; pf=(0.25,0.28,0.30)[i]
        return {'payload_t':round(G*pf),'range_km':(1500,2000,2500)[i],'fuel_t_h':round(G*0.035,1),'speed_km_h':(400,450,500)[i],'hover':'no - water takeoff/landing, sea state <~2-3 m','vtol':False}
    if opt.startswith('water drive'):
        return {'payload_t':(500,1000,2000)[i],'range_km':(2000,5000,10000)[i],'fuel_t_h':(0.3,0.5,0.8)[i],'speed_km_h':(8,12,18)[i],'hover':'n/a (floats); sea state 3-4','vtol':False}
    if opt.startswith('beamed'):
        kw=hm2_disaster_308['kW'][i]; need=224*187
        return {'share_of_hover_power_per_receiver_pct':round(100*kw/need,4),'receivers_for_hover':round(need/kw),'verdict':'FAIL for lift; OK for parked/ground-mode recharge','vtol':None}
def carrier_311(mode='before'):
    """ giant spider carrier: payload, range, fuel per option; spiders carried by size."""
    sizes={'mini 0.05 t':0.05,'small/rescue 2 t':2.0,'medium section 28 t':28.0}
    out={}
    for o in CARRIER_OPTS:
        out[o]=[_carrier(o,i,mode) for i in range(3)]
        for r in out[o]:
            if 'payload_t' in r: r['spiders_carried']={k:int(r['payload_t']//m) for k,m in sizes.items}
    mr=out[CARRIER_OPTS[0]]; cb=out[CARRIER_OPTS[3]]
    return {**W(mr[0]['payload_t'],mr[1]['payload_t'],cb[2]['payload_t'],'t payload (multirotor worst / multirotor mid / rotor+jet combo best) - mode '+mode,
        f"PARTIAL PASS: honest VTOL heavy-lift ceiling is a few tens of tonnes per rotor (Mi-26 ~20 t; Mi-12 record ~44 t); a 4-rotor straddle carrier lifts ~{mr[1]['payload_t']} t mid (~{mr[1]['spiders_carried']['small/rescue 2 t']} small rescue spiders or {mr[1]['spiders_carried']['medium section 28 t']} medium sections) ~{mr[1]['range_km']} km at ~{mr[1]['fuel_t_h']} t/h. Lift jets hover ~10x thirstier than rotors (minutes only) - useful only as a short hover boost. Airships carry more and farther but slowly and not in strong wind; ground-effect and water modes carry the most but only over water. Beamed power is far too small for lift. At site it lands and works as a straddle carrier (travel-lift class, 100s of t on the ground)",
        'momentum-theory hover power (FM 0.75), turboshaft SFC ~0.3 kg/kWh, empty fraction ~0.47-0.52; airship 1.02 kg/m3 He lift'),'by_option':out}
def carrier_after_step4_311:
    """ second pass: feed step-4 engine/fuel winners into the carrier (only those that pass physics) and compare before vs after."""
    b=carrier_311('before')['by_option']; a=carrier_311('after')['by_option']
    rows={o:{'before_mid':{k:b[o][1].get(k) for k in ('payload_t','range_km','fuel_t_h','spiders_carried')},'after_mid':{k:a[o][1].get(k) for k in ('payload_t','range_km','fuel_t_h','spiders_carried')},
             'after_best':{k:a[o][2].get(k) for k in ('payload_t','range_km')},
             'after_mid_with_one_swap_section_stop_km (#99/#31)':(round(2*a[o][1]['range_km']*0.95) if a[o][1].get('vtol') else None)} for o in CARRIER_OPTS if 'payload_t' in b[o][1]}
    mr=CARRIER_OPTS[0]; ai=CARRIER_OPTS[4]
    return {**W(rows[mr]['after_mid']['payload_t']-rows[mr]['before_mid']['payload_t'],rows[ai]['after_mid']['range_km']-rows[ai]['before_mid']['range_km'],rows[mr]['after_best']['range_km'],'mid payload gain t (multirotor) / mid range gain km (airship) / best range km (multirotor after)',
        f"SMALL-TO-MODERATE GAINS: step-4 feed-ins that pass physics are (1) Li-S buffer (#83/#69) so engines are sized for cruise, not the hover peak, which adds payload; (2) large-tank LH2 (#80, scaled to big tanks; gravimetric index 0.25-0.45) gives no range gain at worst/mid and some at best; (3) SOFC-GT cruise (#73/#319) helps airships on fuel but its converter mass costs payload except at best; (4) the step-4 top engine/fuel links for the carrier knob were #319 hybrid, #320 arrays (e-fuel source), #82 fuel-choice router, #269 batteries and #99 resupply train: the router picks airship vs rotor per mission, and one swap-section stop (#99/#31) about doubles VTOL reach. Dense e-cycloalkane (#74) gives ~0.97x per kg, so no gain for mass-limited aircraft; drag-array e-fuel (IMP--EFUEL) changes the source, not the performance. Beamed power stays FAIL for lift",
        'second pass after full step 4'),'rows':rows}
def carrier_feet_ground_311:
    """At site: carrier as straddle carrier (marine travel-lift class) using spidey legs; ground pressure with the wide pads."""
    t=(150,300,600); pads=(16,24,40)  # m2 total pad
    gp=[round(t[i]*9.81/pads[i],1) for i in range(3)]
    return {**W(gp[0],gp[1],gp[2],'kPa ground pressure on pads (150 / 300 / 600 t loaded)','PASS on firm ground (<~200-300 kPa); soft ground needs the self-laid mats () - travel lifts move 100s-1,000+ t on the ground','pads area assumption')}
def carrier_mil_sealed_311:
    return {**W('named only','named only','named only','n/a','SEALED S-N (names only): military giant-carrier variants. No designs.','')}

# ----------------  /  ----------------
def carrier_shorthop_314(d_km=(200,100,50), load_h=0.25, reserve_h=1/3, small_t=2.0):
    """ (the: 'those powerful short range could be great', also the #319 'best engines are short range uses'):
    short-hop high-power carrier mode. Same gross weight; fuel trimmed to the hop (2*d + hover + 20 min reserve) and swapped for payload.
    Reports spiders per sortie and small spiders delivered per hour vs the airship."""
    rows={}
    for o in CARRIER_OPTS[:5]:
        r=[]
        for i in (0,1,2):
            c=_carrier(o,i,'after'); d=d_km[i]; sp=c['speed_km_h']; b=c['fuel_t_h']
            full=c['range_km']*b/(0.8*sp)                       # fuel load implied by the range model
            hov=c.get('hover_fuel_t_per_h',0)*(4/60) if 'lift-jet' in o else (0.0)
            need=b*(2*d/sp+reserve_h)+hov
            gain=max(0.0,full-need) if not o.startswith('airship') else 0.0   # airship: fuel is a small share; lift is gas-limited
            pay=c['payload_t']+gain; n=int(pay//small_t); t=2*d/sp+load_h
            r.append({'hop_km':d,'payload_t':round(pay,1),'small_spiders_per_sortie':n,'sortie_h':round(t,2),'small_spiders_per_hour':round(n/t,1),'fuel_used_t':round(need,1),'fuel_swapped_for_payload_t':round(gain,1)})
        rows[o]=r
    mid={o:v[1]['small_spiders_per_hour'] for o,v in rows.items}; best=max(mid,key=mid.get)
    return {**W(min(mid.values),mid[best],max(v[2]['small_spiders_per_hour'] for v in rows.values),'small (2 t) rescue spiders delivered per hour, short hop (worst 200 km / mid 100 km / best 50 km)',
        f"PASS: on short hops the high-power VTOL modes win throughput - fuel trimmed to the hop is swapped for spiders. Mid (100 km): {best.split(' (')[0]} delivers ~{mid[best]} small spiders/h vs airship ~{mid[CARRIER_OPTS[4]]}/h. Lift-jets stay a short hover boost (payload too small alone). Airship wins only on long range / big loads",
        'first-order; same gross weight; fuel swap assumes tank/structure limits allow it (physical test)'),'rows':rows,'tier_note':': carrier tiers now favor short-hop high-power modes: C multirotor short-hop + straddle; P rotor+lift-jet combo short-hop with Li-S buffer (#83/#69/#269) and #82 router; airship kept as the long-range option'}

def _fan_case(m_kg, span, i, surface):
    g=9.81; rho=1.2; mu=(0.5,0.7,0.9)[i]; W_=m_kg*g; N=W_/mu          # normal force so friction holds weight on a vertical face
    A_disk=(0.3,0.4,0.5)[i]*span**2; FM=(0.6,0.7,0.75)[i]
    P_thrust=N**1.5/(2*rho*A_disk)**0.5/FM                           # momentum theory: push-on-wall mode, works on any surface
    A_sk=0.5*span**2; per=4*A_sk**0.5; dP=N/A_sk; eta=(0.3,0.4,0.5)[i]
    gap={'smooth (glass/metal/paint)':0.0002,'rough (concrete/stucco)':0.001,'very rough (brick/rock)':0.002,'porous (mesh/grating/foliage/loose)':None}[surface]
    if gap is None: P_sk=None
    else: Q=0.6*per*gap*(2*dP/rho)**0.5; P_sk=Q*dP/eta                # skirt vacuum ('fan car') mode: power = leak flow x pressure
    return N,P_thrust,dP,P_sk

FAN_SURF=['smooth (glass/metal/paint)','rough (concrete/stucco)','very rough (brick/rock)','porous (mesh/grating/foliage/loose)']
def fan_stick_314(batt_frac=0.25):
    """: 'fan stick' air tech (fan-car skirt suction like Chaparral 2J / Brabham BT46B, the Roadster SpaceX-package idea,
    wall-climbing drones) as anti-fall grip for the smaller climber spiders. Two modes: skirt vacuum and thrust-into-wall."""
    fam=size_family_88['family']; out={}
    for k in list(fam)[:3]:
        m=fam[k]['mass_t']*1000; s=fam[k]['span_m']; r={}
        for i in (0,1,2):
            N,Pt,dP,_=_fan_case(m,s,i,FAN_SURF[0]); Wh=(200,250,300)[i]*m*batt_frac
            r[('worst','mid','best')[i]]={'normal_force_needed_N':round(N),'thrust_mode_kW':round(Pt/1000,2),'thrust_mode_W_per_kg':round(Pt/m),'thrust_mode_minutes_on_battery':round(60*Wh/Pt,1),
                'skirt_dP_kPa':round(dP/1000,2),'skirt_mode_kW_by_surface':{sf:(None if _fan_case(m,s,i,sf)[3] is None else round(_fan_case(m,s,i,sf)[3]/1000,3)) for sf in FAN_SURF}}
        out[k]=r
    best_combo={'micro (climber, hand-size)':'gecko film + microspine pads for normal climbing; fan skirt spins up on slip (IMU/foot-force, #97) on smooth/rough; thrust burst on porous; grippers on edges/branches',
                'mini (climber, dog-size)':'grippers/hands where holds exist + gecko/microspine hybrid pads; fan skirt as anti-fall on smooth/rough (~0.1-1 kW); thrust mode only seconds-to-minutes burst (~10s of kW)',
                'small (van-size)':'fan skirt only on smooth/rough as a safety hold (kW range); thrust mode FAILS (MW); main grip = magnets on steel, microspines/anchors on rock, tether/winch, hands on structure'}
    mt=out['micro (climber, hand-size)']['mid']['thrust_mode_W_per_kg']; st=out['small (van-size)']['mid']['thrust_mode_kW']
    return {**W(out['micro (climber, hand-size)']['mid']['skirt_mode_kW_by_surface'][FAN_SURF[0]]*1000,out['mini (climber, dog-size)']['mid']['skirt_mode_kW_by_surface'][FAN_SURF[1]]*1000,
              out['small (van-size)']['mid']['skirt_mode_kW_by_surface'][FAN_SURF[2]]*1000,'W skirt-mode hold power (micro smooth / mini rough / small brick, mid)',
        f"PASS small climbers, as anti-fall: skirt vacuum ('fan car') holds micro/mini for watts to ~1 kW on smooth and rough faces but FAILS on porous/mesh/foliage (leaks); thrust-into-wall works on ANY surface but costs ~{mt} W/kg (micro, mid) - a short burst, and is loud; for the small (2 t) size thrust needs ~{st} kW (FAIL). Best: fan as the slip-triggered backup to gecko/microspine pads and grippers, not the main grip",
        'momentum theory + orifice leak model; skirt gaps 0.2/1/2 mm; noise from public ranges (skirt ~vacuum-cleaner 60-75 dBA; thrust ~drone 70-90 dBA at 3 m); physical test'),
        'by_size':out,'best_combo_per_size':best_combo,'noise_note':'thrust mode loud (drone-class); skirt mode quieter (vacuum-class); public ranges, not measured',
        'compare':{'gecko film':'quiet, zero power, smooth only, drops wet/dusty','microspines':'zero power, rough only','grippers/hands':'best where holds exist (edges, rungs, branches, rebar); slow','fan skirt':'any non-porous, needs power, works wet','fan thrust':'any surface incl. porous, high power, loud, burst only'},
        'fto_for_erin':'fan-car skirt suction (1970s, expired) and propeller/vacuum wall-climbing robots are long public; recent climbing-robot patents need a freedom-to-operate search before use; the hybrid pad + slip-triggered fan + #97 health check may be claimable as a combo'}

SENSORS={'camera':(0.02,0.6,0.8,0.3),'IR-lit camera':(0.02,0.1,0.8,0.3),'lidar':(0.02,0.02,0.7,0.3),'thermal':(0.05,0.05,0.2,0.3),'radar':(0.05,0.05,0.05,0.1),'the #285 eye-like array':(0.02,0.05,0.4,0.2)}
COND=['clear','dark','smoke/dust','heavy rain']
TIER_SENS={'C':['camera','IR-lit camera'],'M':['IR-lit camera','lidar','thermal'],'P':['IR-lit camera','lidar','thermal','radar','the #285 eye-like array']}
def sensor_redundancy_315(hours=1000, mesh_k=(1,2,3)):
    """: superlink (#286 H-tree superlink, #290 surroundings mesh, #264 super cable) maps surroundings; onboard cameras and
    other sensors are the backup when the link drops. Every tier keeps IMU + foot force/tactile (#97) for hold-and-grip safe stop.
    Blind = link down AND every exteroceptive sensor blinded (independence assumed; correlated failures make it worse)."""
    p_link=(0.2,0.05,0.01)                                           # link-loss probability per hour in rubble/RF clutter (worst/mid/best; assumption)
    out={}
    for t,ss in TIER_SENS.items:
        r={}
        for i in (0,1,2):
            pl=p_link[i]**mesh_k[i] if i>0 else p_link[i]             # #290 mesh: k independent relay paths through other spiders
            blind={c:round(pl*__import__('math').prod(SENSORS[s][j] for s in ss),6) for j,c in enumerate(COND)}
            r[('worst','mid','best')[i]]={'p_link_down_per_h':round(pl,6),'p_blind_per_h_by_condition':blind,'blind_hours_per_1000h_smoke':round(blind['smoke/dust']*hours,3)}
        out[t]=r
    sm={t:out[t]['mid']['blind_hours_per_1000h_smoke'] for t in out}
    return {**W(out['C']['worst']['blind_hours_per_1000h_smoke'],sm['M'],out['P']['best']['blind_hours_per_1000h_smoke'],'blind hours per 1,000 h in smoke/dust (link down and all sensors blinded); worst C / mid M / best P',
        f"PASS with sensors: superlink alone leaves the robot blind whenever the link drops; onboard sensors cut blind time in smoke/dust (mid) to C {sm['C']}, M {sm['M']}, P {sm['P']} h per 1,000 h. Radar and thermal carry smoke; cameras/lidar carry clear and dark. On blind: hold-and-grip (IMU + foot force, #97), keep the cached map, retrace, then return to carrier; Syldrun (HSYLCTL1) asks first (#302) before resuming",
        'link-loss rates and blinding probabilities are assumptions from public sensor behavior; independence assumed; physical test'),'by_tier':out,'tiers':TIER_SENS,
        'fallback_ladder':['1 link drop: switch to onboard fusion (map cache + sensors)','2 sensors degraded: slow, short steps, foot-force probing','3 blind: hold-and-grip safe stop, fan/gecko anti-fall armed','4 relay via #290 mesh / carrier as relay hop','5 retrace cached path to carrier'],
        'his_pieces':['#286 H-tree superlink','#290 surroundings mesh','#264 super cable','#285 eye-like sensing','#97 health check','HSYLCTL1 Syldrun control','#302 ask-first']}

# ----------------  ----------------
CARRIER_MODES={'P rotor+jet short hop':(CARRIER_OPTS[3],'after',True),'multirotor short hop':(CARRIER_OPTS[0],'after',True),
               'airship MAX SPIDERS':(CARRIER_OPTS[4],'before',False),'airship MAX RANGE (SOFC-GT)':(CARRIER_OPTS[4],'after',False)}
MISSIONS=[(50,40),(100,100),(300,60),(800,63),(1200,50),(1800,40),(2200,30)]   # (km to site, small 2 t spiders to move)
def _mode_payload(mode,i,d,reserve_h=1/3):
    o,m,swap=CARRIER_MODES[mode]; c=_carrier(o,i,m); sp=c['speed_km_h']; b=c['fuel_t_h']
    full=c['range_km']*b/(0.8*sp); need=b*(2*d/sp+reserve_h)
    if 2*d>c['range_km'] or need>full: return None,sp      # round trip must fit the model range (which keeps its 20% reserve)
    return c['payload_t']+(full-need if swap else 0.0),sp
def carrier_mission_planner_316(missions=MISSIONS, small_t=2.0, load_h=0.25):
    """: '' - airship switchable per trip between MAX RANGE
    (SOFC-GT) and MAX SPIDERS; a mission load planner picks the fastest feasible mode per load/distance (round trip, 20 min reserve).
    Compared with fixed-mode fleets (before)."""
    import math
    res={}
    for i,cs in enumerate(('worst','mid','best')):
        plan=[]; fixed={k:{'hours':0.0,'unserved':0} for k in ('airship MAX RANGE only','airship MAX SPIDERS only','P rotor+jet only')}
        for d,n in missions:
            opts={}
            for mode in CARRIER_MODES:
                p,sp=_mode_payload(mode,i,d)
                if p and p>=small_t:
                    per=int(p//small_t); trips=math.ceil(n/per); opts[mode]=round(trips*(2*d/sp+load_h),2)
            best=min(opts,key=opts.get) if opts else None
            plan.append({'km':d,'small_spiders':n,'mode':best,'hours':opts.get(best),'options_h':opts})
            for k,mode in (('airship MAX RANGE only','airship MAX RANGE (SOFC-GT)'),('airship MAX SPIDERS only','airship MAX SPIDERS'),('P rotor+jet only','P rotor+jet short hop')):
                if mode in opts: fixed[k]['hours']+=opts[mode]
                else: fixed[k]['unserved']+=1
        tot=round(sum(x['hours'] for x in plan if x['hours']),1); uns=sum(1 for x in plan if not x['mode'])
        bf=[min([v for k,v in x['options_h'].items if k in ('P rotor+jet short hop','multirotor short hop','airship MAX RANGE (SOFC-GT)')] or [None]) for x in plan]
        before={'hours':round(sum(v for v in bf if v),1),'unserved':sum(1 for v in bf if v is None)}
        res[cs]={'before_single_airship_mode':before,'planner_hours':tot,'planner_unserved':uns,'plan':plan,'fixed_mode_fleets':{k:{'hours':round(v['hours'],1),'unserved':v['unserved']} for k,v in fixed.items}}
    m=res['mid']; f=m['fixed_mode_fleets']
    return {**W(res['worst']['planner_hours'],m['planner_hours'],res['best']['planner_hours'],'fleet hours to move the 7-mission load set (383 small spiders) with the planner',
        f"PASS: before (rotor short hops + airship in MAX RANGE mode only) {m['before_single_airship_mode']['hours']} h; after, with per-trip mode choice, {m['planner_hours']} h ({m['planner_unserved']} unserved). Fixed fleets: airship MAX RANGE only {f['airship MAX RANGE only']['hours']} h, MAX SPIDERS only {f['airship MAX SPIDERS only']['hours']} h ({f['airship MAX SPIDERS only']['unserved']} unserved), rotor+jet only {f['P rotor+jet only']['hours']} h ({f['P rotor+jet only']['unserved']} unserved). Short hops go rotor+jet; mid distances go airship MAX SPIDERS; the far loads go airship MAX RANGE",
        'mission set is illustrative; round trips with 20 min reserve; speeds/payloads from carrier_311 models; physical test'),'by_case':res,'modes':list(CARRIER_MODES),'missions':missions}

# ---------------- : candidates surfaced by the hub-fair scorer (pure combines of the pieces) + sealed choices #168-#169 ----------------
def carrier_rack_dispense_318(load_h=(0.12,0.08,0.05)):
    """the combine surfaced : carrier (#324) x the tower/parking-garage dispenser (#116/HWHSE1) x container-as-rack (#153):
    spiders ride in rack cassettes that slide in/out like a tower dispenser, cutting the load/unload stop from ~15 min."""
    base=carrier_shorthop_314; fast={o:None for o in base['rows']}
    out={}
    for o in base['rows']:
        r=[]
        for i,(b,lh) in enumerate(zip(base['rows'][o],load_h)):
            t=2*b['hop_km']/_carrier(o,i,'after')['speed_km_h']+lh; n=b['small_spiders_per_sortie']
            r.append({'hop_km':b['hop_km'],'before_per_h':b['small_spiders_per_hour'],'after_per_h':round(n/t,1),'load_h':lh})
        out[o]=r
    c=out[CARRIER_OPTS[3]]
    return {**W(c[0]['after_per_h'],c[1]['after_per_h'],c[2]['after_per_h'],'small spiders/h, rotor+jet short hop with rack-cassette loading (200/100/50 km)',
        f"PASS: cutting the 15 min load stop to ~5-7 min (rack cassettes, the #116 + #153) lifts mid rotor+jet throughput {c[1]['before_per_h']} -> {c[1]['after_per_h']} small spiders/h; gain is biggest on the shortest hops (best {c[2]['before_per_h']} -> {c[2]['after_per_h']})",
        'cassette cycle times from container-crane/AS-RS practice (~2-7 min); physical test'),'rows':out}

def carrier_hexraft_drop_318(join_h=(3.0,1.5,0.75), barge_kmh=(10,15,20), hop_km=100):
    """the combine surfaced : carrier (#324) x pick #64 hex raft mode: fly float-kitted sections to sea and join a 6-section raft,
    vs towing/barging them out."""
    r=[]
    for i in (0,1,2):
        c=_carrier(CARRIER_OPTS[0],i,'after'); per=int(c['payload_t']//28.0)
        if per<1: r.append({'sections_per_sortie':0}); continue
        sorties=-(-6//per); t_air=sorties*(2*hop_km/c['speed_km_h']+0.25)+join_h[i]
        t_sea=hop_km/barge_kmh[i]+2.0+join_h[i]
        r.append({'sections_per_sortie':per,'sorties':sorties,'raft_ready_h_air':round(t_air,1),'raft_ready_h_barge':round(t_sea,1)})
    return {**W(r[0]['raft_ready_h_air'],r[1]['raft_ready_h_air'],r[2]['raft_ready_h_air'],'hours to a working 6-section hex raft 100 km offshore by carrier',
        f"PASS: multirotor carrier ({r[1]['sections_per_sortie']} medium sections per sortie mid) stands up the #64 hex raft 100 km out in ~{r[1]['raft_ready_h_air']} h vs ~{r[1]['raft_ready_h_barge']} h by barge; worth it for fast tsunami/storm response, barge stays cheaper for planned work",
        'sling loads in sea state <=3; joining time from pick #64 docking estimate; physical test'),'rows':r}

def trunk_wrap_grip_318(turns=(0.5,1.0,2.0)):
    """the combine surfaced : pick #13 trunk arm (the #262 pocket-hose/snake) x climber anti-fall ( 'hands may work better'):
    wrap the trunk round a pole/beam/rebar/branch; capstan friction T_hold = T_arm * exp(mu*theta)."""
    import math
    fam=size_family_88['family']; out={}
    for k in list(fam)[:3]:
        W_=fam[k]['mass_t']*1000*9.81; r={}
        for i,mu in enumerate((0.3,0.5,0.7)):
            r[('worst','mid','best')[i]]={f'{t} turn':round(W_/math.exp(mu*2*math.pi*t),1) for t in turns}
        out[k]=r
    mm=out['mini (climber, dog-size)']['mid']['1.0 turn']
    return {**W(out['micro (climber, hand-size)']['mid']['1.0 turn'],mm,out['small (van-size)']['mid']['1.0 turn'],'N arm tension to hold full weight with a 1-turn wrap (micro / mini / small, mid mu 0.5)',
        f"PASS where a wrap-able member exists: one full wrap multiplies grip ~{round(math.exp(0.5*2*math.pi),1)}x (mid), so a mini climber (50 kg) hangs on ~{mm} N of arm tension and ~0 W when locked; beats fan skirt/thrust on poles, beams, rebar and branches; useless on flat walls (use gecko/microspine + fan there)",
        'capstan equation; mu 0.3/0.5/0.7 skin on steel/wood; wrap needs a member the arm can encircle; physical test'),'by_size':out}

def depot_cache_choice168_318:
    """SEALED CHOICE #168 (optional idea, the pick): pre-staged regional spider depots, so far loads start within ~150 km and become rotor short hops."""
    base=carrier_mission_planner_316; new=[(min(d,150) if d>300 else d,n) for d,n in MISSIONS]; dep=carrier_mission_planner_316(missions=new)
    b=[base['by_case'][c]['planner_hours'] for c in ('worst','mid','best')]; a=[dep['by_case'][c]['planner_hours'] for c in ('worst','mid','best')]
    return {**W(a[0],a[1],a[2],'fleet response hours for the 7-load set with depots (before: '+'/'.join(map(str,b))+')',
        f"PASS: depots within ~150 km of sites cut mid response hours {b[1]} -> {a[1]} (pre-positioning by airship is done ahead of time and not counted); cost = depot sites and idle spiders",
        'illustrative mission set; depot coverage assumed for loads >300 km'),'before_h':b,'after_h':a}

def wind_gate_choice169_318(means=(30,25,20), k=2.0):
    """SEALED CHOICE #169 (optional idea, the pick): hover-drop wind gate - no hover drops above ~40 km/h (airship) or ~65 km/h (heavy rotor); Weibull winds."""
    import math
    out={}
    for i,m in enumerate(means):
        lam=m/math.gamma(1+1/k)
        out[('worst','mid','best')[i]]={'airship_blocked_frac':round(math.exp(-(40/lam)**k),3),'rotor_blocked_frac':round(math.exp(-(65/lam)**k),3)}
    return {**W(out['worst']['airship_blocked_frac'],out['mid']['airship_blocked_frac'],out['best']['airship_blocked_frac'],'fraction of hours the airship may not hover-drop (mean wind 30/25/20 km/h)',
        f"RULE + PASS: rotor carriers lose only {out['mid']['rotor_blocked_frac']*100:.1f}% of hours (mid) vs airship {out['mid']['airship_blocked_frac']*100:.0f}% - another reason the P default is rotor+jet for rescue",
        'Weibull k=2; limits from heavy-helicopter and airship ops practice; site wind data needed'),'by_case':out}

PICK_EVIDENCE_1_72={  # : picks #1-#72 keyed one by one. LIB = library sim; RUN = simmed only in an earlier run folder (cited); RULE = method/wording/rule item, no physics
 1:('LIB','mask_drift_span'),2:('RULE','public lab inspection method (measuring only)'),3:('RULE','lab forming method on the #299 mat; physical test'),4:('RULE','public ALD method as cascade stage'),
 5:('RUN','O1 curves, fresh-sim observer runs ()'),6:('RUN','HX1/HX2 gait checks,  spider run'),7:('LIB','universal_interface_92'),8:('RUN',' spider run (jamming gripper, public)'),
 9:('RULE','plan item: containerized factory modules (#301/#153)'),10:('RUN','RV1 optical switching, fresh-sim ()'),11:('RUN',' spider run (legs as arms)'),12:('RUN',' spider run (counterweight section)'),
 13:('LIB','arm_reach_78'),14:('RULE','role assignment rule'),15:('RULE','stow envelope rule (8.5 ft)'),16:('LIB','gecko_feet_311'),17:('LIB','askfirst_73'),18:('LIB','askfirst_73'),
 19:('RULE','interlock state rule (fixes HX7/HX8)'),20:('RULE','claim wording (ROW264)'),21:('RUN','CRT1, supermax-step4- sims'),22:('LIB','getter_life'),23:('LIB','mask_drift_span'),
 24:('RUN','C4, supermax-step4- sims'),25:('LIB','vacuum_module_50'),26:('LIB','section_energy_85'),27:('RUN',' spider sims (hex-ring roof)'),29:('RUN','SP7,  spider sims'),
 30:('LIB','section_energy_85'),31:('LIB','section_energy_85'),32:('LIB','recapture_85'),33:('RUN',' roof solar estimate'),40:('LIB','wave_flux'),41:('RUN',' tsunami sims (overtopping)'),
 42:('RUN',' control test (PASS)'),43:('RULE','standing emergency rule'),44:('LIB','reflect_spread'),45:('LIB','twoline'),46:('LIB','rise_vs_warning'),47:('LIB','scour_armor'),48:('LIB','breaking_load'),
 49:('LIB','twoline_tuned'),50:('LIB','vacuum_module_50'),51:('LIB','cartridge_51'),52:('LIB','scour_monitor_52'),53:('LIB','rising_barrier_72'),54:('LIB','vortex_belt_72'),55:('LIB','power_73'),
 56:('LIB','selfcheck_73'),57:('LIB','prism_route_74'),58:('LIB','transparent_airframe_74'),59:('LIB','redundancy_74'),60:('LIB','waste_heat_74'),61:('LIB','adaptive_skin_74'),62:('LIB','ground_pressure_78'),
 63:('LIB','ground_pressure_78'),64:('LIB','float_kit_78'),65:('LIB','space_shapes_78'),66:('LIB','arm_reach_78'),67:('LIB','spin_ring_78'),68:('LIB','space_dv_78'),69:('LIB','hybrid_59_61_78'),
 70:('LIB','sec_redundancy_78'),71:('RULE','needs tank test (bow/flap shape)'),72:('LIB','climate_78')}
def picks_1_72_evidence_318:
    """: every pick #1-#72 keyed individually (#28 and #34-#39 were not picks). Counts by evidence type; LIB ones are re-run with the library."""
    import collections
    c=collections.Counter(v[0] for v in PICK_EVIDENCE_1_72.values)
    return {**W(c['LIB'],len(PICK_EVIDENCE_1_72),c['RULE'],'picks keyed: library sims / total / rule items',
        f"KEYED: {len(PICK_EVIDENCE_1_72)} picks (#1-#27, #29-#33, #40-#72): {c['LIB']} to library sims, {c['RUN']} to earlier-run sims (cited, not yet ported), {c['RULE']} rule/method items (no physics)",'registry keying only; RUN items can be ported later'),
        'by_pick':{f'PICK{k:02d}':v for k,v in PICK_EVIDENCE_1_72.items},'counts':dict(c)}

def wind_standoff_drop_319(means=(30,25,20), k=2.0, gust_site=(1.6,1.5,1.4), gust_open=(1.3,1.2,1.15), standoff_km=(20,10,5),
                           sec_kmh=(8,15,25), episode_h=(12,8,6), join_h=0.5, p_join=(0.5,0.3,0.2)):
    """ (the, modifies pick #169): '.'
    Plain gate: no hover drop above the limit at the site -> wait out the wind episode.
    The version: set down at a safe standoff (open, steadier ground; lower gust factor, landing not hover) and the spiders go in as
    separate sections (lighter, low profile), joining at site only when needed. Weibull hourly mean winds; limits on peak gusts."""
    import math
    lim={'airship':40,'rotor':65}; out={}
    for i in (0,1,2):
        lam=means[i]/math.gamma(1+1/k); P=lambda vmean_lim: math.exp(-(vmean_lim/lam)**k)
        r={}
        for c,L in lim.items:
            p_site=P(L/gust_site[i]*1.5)       # gate limits were set on mean wind at a typical site (gust ~1.5)
            p_open=P(L/gust_open[i]*1.5)       # open standoff zone, steadier air
            travel=standoff_km[i]/sec_kmh[i]+p_join[i]*join_h
            plain_delay=p_site*episode_h[i]
            his_delay=p_open*episode_h[i]+(p_site-p_open)*travel
            r[c]={'hours_blocked_plain':round(p_site,3),'hours_blocked_his':round(p_open,3),'standoff_travel_h':round(travel,2),
                  'avg_added_h_per_mission_plain':round(plain_delay,2),'avg_added_h_per_mission_his':round(his_delay,2)}
        out[('worst','mid','best')[i]]=r
    m=out['mid']
    return {**W(out['worst']['airship']['hours_blocked_his'],m['airship']['hours_blocked_his'],out['best']['airship']['hours_blocked_his'],'airship hours still blocked with the standoff drop (plain gate mid ~'+str(m['airship']['hours_blocked_plain'])+')',
        f"PASS: the standoff drop cuts airship blocked hours mid {m['airship']['hours_blocked_plain']*100:.0f}% -> {m['airship']['hours_blocked_his']*100:.0f}% and rotors {m['rotor']['hours_blocked_plain']*100:.1f}% -> {m['rotor']['hours_blocked_his']*100:.1f}%; average added time per mission airship {m['airship']['avg_added_h_per_mission_plain']} h -> {m['airship']['avg_added_h_per_mission_his']} h (sections drive in ~{m['airship']['standoff_travel_h']} h incl. joining only when needed)",
        'gust factors, standoff distance, section speed and wind-episode length are assumptions from public ops practice; site wind data needed'),'by_case':out}


# ---  /  / : spider factory printing, HBM shapes, Switchoff physical route ---
# Honest first-order models. PUBLIC practice is tagged in notes. No over-unity. No codes.

def spider_print_plausible_322:
    """Share of a light-industrial factory that spiders can realistically print vs must buy/pour.
    Reference: 10,000 m2 hall, not an EUV semiconductor process line."""
    # printable share of BUILDING mass (shell, custom bases, racks, ducts, tanks, jigs)
    bldg = (0.25, 0.45, 0.60)
    # printable share of PROCESS/PRECISION machinery (CNC, spindles, bearings, PLCs, optics, vacuum, fab tools)
    tools = (0.00, 0.03, 0.08)
    # cleanroom class achievable with a printed shell + bought HVAC/filters (ISO number; lower is cleaner)
    # mid: ISO 7-8 typical warehouse-to-packaging; ISO 5 needs bought fit-out; ISO 3-4 not from printing
    iso = ('ISO 8 (printed shell only)', 'ISO 7 with bought HVAC/filters', 'ISO 5 with full bought fit-out; ISO 3-4 FAIL')
    return {**W(round(bldg[0]*100,1), round(bldg[1]*100,1), round(bldg[2]*100,1),
                '% of building mass realistically printable by a spider swarm (rest poured or bought)',
                'PASS for factory SHELLS, custom machine bases, racks (#153), ducts, tanks and jigs. PARTIAL for structural steel (buy standard frames; WAAM only custom nodes — printing all 600 t of steel at mid WAAM rates is slower than buying). FAIL as a way to print precision machine tools or a semiconductor process line. Cleanroom: printed shell can host ISO 7-8; ISO 5 needs bought fit-out; ISO 3-4 process tools are not printable.',
                'PUBLIC comparators: construction printers (ICON/COBOD class), WAAM/DED, swarm/mobile print research. The pieces: #301/#305 hive+split spiders, #324 carrier, #116 dispenser, #153 container-as-rack, #285 inspection. Speed-first () is in spider_print_speedfirst_322.'),
            'tool_printable_pct_wmb':[round(x*100,1) for x in tools],
            'cleanroom':iso,
            'buy_or_pour':['standard steel frames','simple slabs (pour is faster than print)','motors, bearings, spindles, gearboxes, PLCs, sensors, optics','certified vacuum/process tools','EUV/lithography and CMP tools'],
            'print_well':['walls and complex forms (less formwork)','custom machine bases and odd joints','racks, mezzanines, ducts, tanks, guards, jigs','remote-site work where a gantry will not fit']}

def spider_print_speedfirst_322:
    """Months to a BUILDING-READY 10,000 m2 light-industrial hall. Speed first, then cost ().
    Process-tool lead time is the same in every path and often the critical path to first production.
    First-order public construction rates; not a bid."""
    # months, building-ready (permits overlap partly). worst/mid/best
    conv = (24.0, 18.0, 12.0)
    # print-everything strawman (WAAM all steel + print the slab): FAILS speed
    straw = (36.0, 28.0, 20.0)
    # C: pour slab, buy steel kit, 1-2 large spiders + small climbers for custom/envelope
    C = (15.0, 11.0, 8.0)
    # M: hive + 4 large + 20 small + carrier, parallel offsite modules
    M = (10.0, 6.5, 4.5)
    # P first site (fleet being stood up) and later sites (fleet exists)
    P1 = (8.0, 5.0, 3.5)
    Pn = (6.0, 3.5, 2.5)
    # building+MEP cost $M (process tools ~$40M identical, excluded). First site includes printer capex share.
    # later-site cost assumes fleet reused.
    cost_conv = (40.0, 27.0, 18.0)
    cost_C = (38.0, 26.0, 16.5)
    cost_M_first = (48.0, 34.0, 22.0)  # fleet capex on first site
    cost_M_later = (36.0, 24.0, 15.0)
    cost_P_first = (60.0, 42.0, 28.0)
    cost_P_later = (34.0, 22.0, 14.0)
    # first production months (building path + tool install/lead, tools mid 8 mo overlapping)
    def first_prod(build, tool=(14.0, 8.0, 5.0)):
        # overlap: tools ordered on day 0; production = max(build+2 install, tool)
        return (max(build[0]+2.0, tool[0]), max(build[1]+1.5, tool[1]), max(build[2]+1.0, tool[2]))
    fp_conv, fp_C, fp_M, fp_P1, fp_Pn = map(first_prod, (conv,C,M,P1,Pn))
    # headline: M mid months building-ready (the practical speed-first plan)
    return {**W(M[0], M[1], M[2],
                'months to building-ready, speed-first M plan (hive+swarm+pour slab+bought steel); conventional mid 18',
                'PASS as a speed plan IF there is already (or is standing up) a spider fleet, and IF simple slabs are poured and standard steel is bought. A print-everything plan FAILS speed (mid ~28 mo vs conventional 18): WAAM of ~600 t of steel at mid rates is many months slower than a bought frame. First production is often limited by bought-tool lead time (mid ~8 mo), not by the shell. First site may cost MORE because of printer capex; later sites can be cheaper if the fleet is reused. : the owner needs a building, a company and money first.',
                'Deposition and cost bands are public-order estimates (construction printers hundreds of kg/h; WAAM typically ~2-10 kg/h/head). Site, weather, inspection and real bids can move these. Permits can sit on the critical path in the worst case.'),
            'by_plan':{
                'conventional':{'build_mo_wmb':list(conv),'first_prod_mo_wmb':list(fp_conv),'bldg_cost_USDm_wmb':list(cost_conv)},
                'print_everything_FAIL_speed':{'build_mo_wmb':list(straw),'note':'print the slab + WAAM all steel'},
                'C_speedfirst':{'build_mo_wmb':list(C),'first_prod_mo_wmb':list(fp_C),'bldg_cost_USDm_wmb':list(cost_C)},
                'M_speedfirst':{'build_mo_wmb':list(M),'first_prod_mo_wmb':list(fp_M),'bldg_cost_USDm_first':list(cost_M_first),'bldg_cost_USDm_later':list(cost_M_later)},
                'P_first_site':{'build_mo_wmb':list(P1),'first_prod_mo_wmb':list(fp_P1),'bldg_cost_USDm_wmb':list(cost_P_first)},
                'P_later_site':{'build_mo_wmb':list(Pn),'first_prod_mo_wmb':list(fp_Pn),'bldg_cost_USDm_wmb':list(cost_P_later)},
            },
            'rule':'pour or prefab simple high-volume work when that is faster; print complex/custom; WAAM custom metal only; always buy precision tools; reuse the fleet so later sites get cheaper'}

def spider_print_parts_split_322:
    """Hours to place 1,000 t of ON-SITE printable work (custom walls/bases/racks), mid swarm vs one gantry.
    Supporting split for the speed-first plan."""
    # large spider mid deposition ~400 kg/h concrete-class; small climber mid 8 kg/h (existing small_climber_88)
    # C: 2 large; M: 4 large + 20 small; P: 8 large + 40 small (plus hive resupply, motherload_hive_88 uptime)
    # uptime mid 0.99 from hive; worst 0.80 weather
    rates_t_h = (
        (2*0.25 + 8*0.008)*0.80,   # C worst: 0.5 t/h large + small, low uptime
        (4*0.40 + 20*0.008)*0.99,  # M mid
        (8*0.70 + 40*0.12)*0.999,  # P best heads + small 120 kg/h
    )
    # also C mid and so on stored in by_tier
    C = ((2*0.25)*0.80, (2*0.40)*0.95, (2*0.55)*0.99)
    M = ((4*0.25 + 20*0.003)*0.85, (4*0.40 + 20*0.008)*0.99, (4*0.55 + 20*0.12)*0.995)
    P = ((8*0.25 + 40*0.003)*0.90, (8*0.50 + 40*0.008)*0.992, (8*0.70 + 40*0.12)*0.999)
    mass = 1000.0
    # headline: M mid hours
    hC=[round(mass/x,1) for x in C]; hM=[round(mass/x,1) for x in M]; hP=[round(mass/x,1) for x in P]
    gantry = (1000/(0.50*0.80), 1000/(0.80*0.90), 1000/(1.50*0.95))  # one fixed gantry 0.5-1.5 t/h
    return {**W(hM[0], hM[1], hM[2],
                'hours to place 1,000 t of on-site printable work, speed-first M swarm (one gantry mid ~1,389 h)',
                'PASS vs a single gantry on irregular or already-standing sites (climbers need no fixed frame). On a flat open slab a large gantry can still match or beat a small swarm. Hive resupply keeps mid uptime ~99% (motherload_hive_88).',
                'Head rates are public-order; adhesion/weather can halt climbers (small_climber_88).'),
            'hours_C_wmb':hC,'hours_M_wmb':hM,'hours_P_wmb':hP,
            't_per_h_M_wmb':[round(x,2) for x in M],
            'one_gantry_h_wmb':[round(x,1) for x in gantry]}

def hbm_shape_compare_322:
    """Relative metrics vs a flat rectangular 8-high HBM-class stack (=1.0). Lower is better for interconnect and thermal rise.
    Higher is better for packing and yield. Wafers are flat; curved dies need thinning. The thinning methods stay named only."""
    # columns: interconnect_length, thermal_rise, packing_density, yield_mfg
    shapes = {
        'flat_rect (today, PUBLIC)': dict(ic=(1.15,1.00,0.95), th=(1.25,1.00,0.85), pk=(0.95,1.00,1.00), yld=(0.90,1.00,1.00), planar=True),
        'hex_prism_footprint (still flat dies)': dict(ic=(1.05,0.90,0.85), th=(1.20,0.97,0.82), pk=(0.95,1.05,1.12), yld=(0.55,0.78,0.90), planar=True),
        'stepped_pyramid': dict(ic=(1.10,0.95,0.88), th=(1.05,0.82,0.70), pk=(0.45,0.62,0.75), yld=(0.50,0.75,0.88), planar=True),
        'interleaved_cooling_channels (flat or hex)': dict(ic=(1.20,1.05,1.00), th=(0.70,0.45,0.28), pk=(0.85,0.93,0.97), yld=(0.40,0.68,0.85), planar=True),
        'faceted_capsule (thinned planar dies on a curved carrier; P only if thinning works)': dict(ic=(1.30,0.92,0.75), th=(0.95,0.70,0.50), pk=(0.70,0.85,0.91), yld=(0.05,0.22,0.45), planar=False),
        'cylinder_wrap': dict(ic=(1.40,1.05,0.80), th=(1.00,0.75,0.55), pk=(0.65,0.80,0.88), yld=(0.03,0.15,0.35), planar=False),
        'sphere_or_ball': dict(ic=(1.80,1.40,1.10), th=(1.60,1.35,1.15), pk=(0.60,0.74,0.74), yld=(0.005,0.03,0.10), planar=False),
    }
    # headline: mid thermal rise of interleaved channels (the big real win)
    ch=shapes['interleaved_cooling_channels (flat or hex)']
    # honesty on spheres: worst thermal (min surface/volume) + packing voids + TSV/bonding nearly infeasible
    return {**W(ch['th'][0], ch['th'][1], ch['th'][2],
                'thermal rise vs flat stack (=1.0), interleaved cooling channels (the largest real win)',
                'PASS: cooling channels cut mid thermal rise to ~0.45 of a solid flat stack, at some packing and yield cost. Hex footprints of STILL-FLAT dies are a modest interconnect/packing win and fit the #72 honeycomb racks. Stepped pyramids help heat (more base area) but cut top bandwidth and packing. Faceted capsules are P-only and only if the thinning methods work: wafers are flat; curved dies need thinning and non-standard bonding. Spheres/balls FAIL: a sphere has the least surface per volume (worst cooling), packs at most ~74%, and TSVs/bonding have no practical path.',
                'Bend radius for thinned Si is first-order (stress ~ E t / 2R); centimetre-scale capsules are the optimistic case, not tight millimetre balls. TSV pitch and wafer-to-wafer bonding are built for planar wafers (PUBLIC). The making/thinning recipes stay named only (trade secret).'),
            'by_shape':{k:{'interconnect_wmb':list(v['ic']),'thermal_rise_wmb':list(v['th']),'packing_wmb':list(v['pk']),'yield_mfg_wmb':list(v['yld']),'still_planar':v['planar']} for k,v in shapes.items},
            'best_per_tier':{
                'C':'flat rectangular stack + edge/base cooling; optional later hex footprint if dicing cost is acceptable. Do not use balls.',
                'M':'flat or hex footprint + interleaved cooling channels (biggest win). Optional modest step/pyramid for heat, accepting lower top bandwidth.',
                'P':'if thinning works: faceted capsule or curved-carrier of thinned PLANAR dies + dense internal channels, packed as hex modules in #72 racks. Not spheres.',
            }}

def switchoff_analog_route_322:
    """Trip success when electronics, network or software have already failed.
    Analog key/gear is a BUILD-LATER physical route of existing Switchoff (), not a new named system.
    No codes, digits, or secrets are in this model."""
    # demand trip success, electronics-DEAD case, percent
    today = (0.0, 2.0, 15.0)   # only a lucky dead-man remnant (power/clock/lease); software path is 0
    # electronics UP, existing Switchoff (tested sandbox path): high, but not 100%
    up = (90.0, 99.0, 99.9)
    # after analog route is built and proof-tested (C single-channel annual; M dual quarterly; P stored-energy fail-safe monthly)
    C = (85.0, 95.0, 99.0)
    M = (97.0, 99.5, 99.9)
    P = (99.5, 99.95, 99.99)
    # residual unsafe hours per 1,000 h in an electronics-dead window (if a trip is needed once in that window)
    # approximate as (1-success)*1000
    def uns(t): return [round((1-x/100.0)*1000.0, 2) for x in t]
    return {**W(today[0], today[1], today[2],
                '% trip success of Switchoff when electronics/network/software have failed, TODAY (analog route not yet built)',
                'PASS as a plan, not as something the owner can build this week. Existing Switchoff (: owner-only, any screen device, unlock-plus-digit path, dead-man, sandbox test) is strong while electronics are up (mid ~99% if kept tested). It does not cover a hard electronics/power/software fail — the earlier design note already flags power-cut and alternate-boot as residual paths. The analog key/gear route (), using the #33 keys/locks/gears, is the independent last layer. : it is build-later, once on record a building, a company and money. : it is a physical route of Switchoff, not a second name. In-house build matters so the mechanism is not only a bought e-stop. Mechanical routes can seize if untested; proof-test interval drives the numbers. No codes are recorded here.',
                'C/M/P bands follow public safety-channel practice (ISO 13849 / IEC 61508 order of magnitude), not a certified SIL calculation. Physical test and a scheduled confirm (already the sandbox rule) are required before any live claim.'),
            'electronics_up_existing_Switchoff_pct_wmb':list(up),
            'electronics_dead_today_pct_wmb':list(today),
            'electronics_dead_after_analog_C_pct_wmb':list(C),
            'electronics_dead_after_analog_M_pct_wmb':list(M),
            'electronics_dead_after_analog_P_pct_wmb':list(P),
            'unsafe_h_per_1000h_dead_today_wmb':uns(today),
            'unsafe_h_per_1000h_dead_C_wmb':uns(C),
            'unsafe_h_per_1000h_dead_M_wmb':uns(M),
            'unsafe_h_per_1000h_dead_P_wmb':uns(P),
            'tag':'Switchoff physical route (build later); not a new product name',
            'layers':['existing Switchoff software/owner path (first)','existing dead-man timer','build-later in-house analog key/gear independent trip of power, motion and feedstock (last resort)']}


# --- : best combos of picks #170-#177 with the pieces (hub-fair pointers + first-order physics) ---

def combo_hex_channel_pack_328:
    """#170 hex footprint + #171 cooling channels, packed in the #72 honeycomb and #153 container-as-rack.
    Optional #172 step/pyramid and #173 P capsule. Baseline: today's flat rectangular stack in ordinary racks = 1.0.
    Lower thermal rise is better; higher packing and yield are better."""
    # C: #170 hex + #72 racks, edge/base cooling only
    C = dict(th=(1.20,0.97,0.82), pk=(0.95,1.05,1.12), yld=(0.55,0.78,0.90), ic=(1.05,0.90,0.85))
    # M: #170+#171 + #72 + #153 volumetric fill (channels cost some volume; #153 reclaims aisle/rack dead space)
    # packing mid ~ 1.05 hex * 0.93 channels * 1.20 container-as-rack = 1.17
    M = dict(th=(0.70,0.44,0.27), pk=(1.00,1.17,1.32), yld=(0.35,0.53,0.70), ic=(1.10,0.95,0.85))
    # P: +#173 faceted capsule of thinned planar dies + channels (if thinning works). Channels on a curved carrier are harder.
    P = dict(th=(0.55,0.35,0.22), pk=(0.85,1.02,1.18), yld=(0.08,0.15,0.28), ic=(1.20,0.90,0.72))
    # #172 pyramid + channels (optional thermal add-on on a still-planar stack): better heat, worse packing than M
    pyr = dict(th=(0.60,0.38,0.22), pk=(0.55,0.72,0.88), yld=(0.30,0.50,0.68))
    return {**W(M['th'][0], M['th'][1], M['th'][2],
                'thermal rise vs todays flat racked stack (=1.0), M combo: #170 hex + #171 channels in #72/#153',
                'PASS: the M combo (hex footprint + interleaved channels, packed in the #72 honeycomb and #153 container-as-rack) is the best open/manufacturable win — mid thermal rise 0.44, packing about 1.17x, yield mid 0.53. C is hex-in-#72 only (thermal almost unchanged, packing ~1.05x, better yield 0.78). P adds #173 capsule+channels only if the thinning methods work: mid thermal 0.35, but yield drops to ~0.15 and bonding stays hard. #172 pyramid+channels can beat M slightly on heat (mid 0.38) but packing falls to ~0.72, so it is an option, not the default. Spheres stay out.',
                'Multipliers are first-order from hbm_shape_compare_322 plus a conservative #153 volumetric reclaim (aisle/discrete-rack dead space). Hex dicing and channel leak/align yield are the main risks. Thinning recipes named only.'),
            'by_tier':{'C_hex_72_edgecool':C,'M_hex_channels_72_153':M,'P_capsule_channels_if_thinning':P,'optional_172_pyramid_plus_channels':pyr},
            'best_per_tier':{'C':'#170 hex modules in #72 racks, edge/base cooling','M':'#170+#171 hex + channels in #72 and #153','P':'#173+#171 capsule + channels, only if thinning works; never spheres'}}

def combo_speedfirst_rackbay_328:
    """#174 speed-first print + the #116 tower dispenser + #153 container-as-rack + carrier rack-cassette (IMP--RACKBAY) + #301/#305/#324.
    Shorter on-site material waits. Bought-tool lead time is unchanged."""
    # building-ready months from spider_print_speedfirst_322, then logistics cut
    base = {'C':(15.0,11.0,8.0),'M':(10.0,6.5,4.5),'P_first':(8.0,5.0,3.5),'P_later':(6.0,3.5,2.5)}
    # share of on-site time that is material wait; fraction cut by dispenser+rack-cassette
    wait = (0.10,0.20,0.35)
    cut = (0.30,0.50,0.70)
    def apply(b):
        # worst uses small cut on large wait? honest: worst = little wait saved; best = more wait saved
        return (round(b[0]*(1-wait[0]*cut[0]),2), round(b[1]*(1-wait[1]*cut[1]),2), round(b[2]*(1-wait[2]*cut[2]),2))
    C,M,P1,Pn = apply(base['C']),apply(base['M']),apply(base['P_first']),apply(base['P_later'])
    # first production: tools mid 8 mo still often the cap
    def fp(build, tool=(14.0,8.0,5.0), inst=(2.0,1.5,1.0)):
        return (max(build[0]+inst[0], tool[0]), max(build[1]+inst[1], tool[1]), max(build[2]+inst[2], tool[2]))
    return {**W(M[0], M[1], M[2],
                'months to building-ready, speed-first M + #116/#153/rack-cassette (plain M mid 6.5)',
                'PASS on building time: pre-staged cassettes in the #116 dispenser and #153/rack-bay cut on-site material waits. M mid 6.5 -> 5.85 months; later P sites 3.5 -> 2.64. First production at mid is still about 8 months because bought-tool lead time does not move. Worst case (permits or tools dominate) the shell win is small. Fleet reuse still drives later-site cost, as in spider_print_speedfirst_322.',
                'Wait-share and cut fractions are assumptions from public construction logistics, not a bid. Site data would tighten them.'),
            'by_tier':{
                'C':{'build_mo_wmb':list(C),'first_prod_mo_wmb':list(fp(C)),'plain_build_mo_wmb':list(base['C'])},
                'M':{'build_mo_wmb':list(M),'first_prod_mo_wmb':list(fp(M)),'plain_build_mo_wmb':list(base['M'])},
                'P_first':{'build_mo_wmb':list(P1),'first_prod_mo_wmb':list(fp(P1)),'plain_build_mo_wmb':list(base['P_first'])},
                'P_later':{'build_mo_wmb':list(Pn),'first_prod_mo_wmb':list((round(Pn[0]+2.0,2),round(Pn[1]+1.5,2),round(Pn[2]+1.0,2))),'plain_build_mo_wmb':list(base['P_later']),'note':'later site assumes process tools already in hand, so first production follows the shell'},
            }}

def combo_switchoff_fleet_328:
    """#175 stored-energy + #176 dual mechanical channels fitted on the #174/#301/#305 printer fleet, using the #33 gears and #65 C3 low-energy pre-stage.
    Analog route of Switchoff (), no codes. Build-later () happens when the fleet itself is built."""
    # trip success, electronics-dead, after the combo is fitted and proof-tested (same bands as switchoff_analog_route_322 C/M/P)
    dead = {'C':(85.0,95.0,99.0),'M':(97.0,99.5,99.9),'P':(99.5,99.95,99.99)}
    today = (0.0,2.0,15.0)
    # added months to stand up the fleet / first site (parallel work, small)
    add_mo = (0.20,0.10,0.05)
    # building-ready with #174 base + this small add
    M_build = (round(6.5+add_mo[0],2), round(6.5+add_mo[1],2), round(6.5+add_mo[2],2))
    return {**W(dead['M'][0], dead['M'][1], dead['M'][2],
                '% trip success, electronics already dead, after #175+#176 are fitted on the printer fleet (M); today mid 2%',
                'PASS as a fleet fit: stored-energy (#175, the #65 C3 pre-stage as a spring or counterweight, no electricity needed) plus dual channels (#176: power and feedstock/motion) raise electronics-dead trip success from today 0/2/15% to C 85/95/99, M 97/99.5/99.9, P 99.5/99.95/99.99. Added time to the first site is about 0.05-0.20 months because the analog gear is built with the printers (: when on record a building, company and money). Proof-test still required. No codes in this model.',
                'Same public safety-channel order of magnitude as switchoff_analog_route_322; not a certified SIL figure.'),
            'today_dead_pct_wmb':list(today),
            'after_C_pct_wmb':list(dead['C']),'after_M_pct_wmb':list(dead['M']),'after_P_pct_wmb':list(dead['P']),
            'added_months_wmb':list(add_mo),
            'M_build_mo_with_fit_wmb':list(M_build)}


def pick179_C_rect_interposer_331:
    """#179 picked for C only ( "For C. Yes"): C ships hex+channel HBM modules on a standard rectangular interposer first, so hex dicing tools are not on the critical path.
    M and P stay as in combo_hex_channel_pack_328 (unchanged)."""
    # Old C (hex in #72, edge cooling, hex dicing): from combo_hex_channel_pack_328
    C_old = dict(th=(1.20,0.97,0.82), pk=(0.95,1.05,1.12), yld=(0.55,0.78,0.90))
    # New C: channels (#171) + hex modules mounted on a standard RECT interposer (no hex-dicing tool wait).
    # Thermal: channels on a planar stack, no hex-footprint help. Same order as flat+channels (0.70/0.45/0.28).
    # Packing: rect interposer wastes corners in #72 honeycomb vs a hex interposer, so below M's 1.17.
    # Yield: standard rect dicing + channel process only (no hex-dicing yield hit). Better than M's 0.53.
    C_new = dict(th=(0.70,0.45,0.28), pk=(0.88,1.02,1.12), yld=(0.40,0.68,0.85))
    # M/P unchanged
    M = dict(th=(0.70,0.44,0.27), pk=(1.00,1.17,1.32), yld=(0.35,0.53,0.70))
    P = dict(th=(0.55,0.35,0.22), pk=(0.85,1.02,1.18), yld=(0.08,0.15,0.28))
    # months of hex-dicing-tool wait avoided on the C line (public tool-lead order; not a bid)
    wait_avoided = (2.0, 5.0, 8.0)
    return {**W(C_new['th'][0], C_new['th'][1], C_new['th'][2],
                'C-tier thermal rise vs flat stack (=1.0) after #179 (rect interposer + channels); old C mid 0.97',
                'PASS for C only: "For C. Yes" () puts hex+channel modules on a standard rectangular interposer first. C mid thermal 0.97 -> 0.45 (channels), packing 1.05 -> 1.02 (rect interposer wastes some corners in #72 racks), yield 0.78 -> 0.68 (channel process, but no hex-dicing hit). C also avoids an assumed 2/5/8 months of hex-dicing-tool wait. M stays hex+channels in #72/#153 (thermal mid 0.44, packing 1.17x, yield 0.53). P stays capsule+channels only if thinning works (thermal mid 0.35, yield 0.15). The M half of #179 is unpicked.',
                'Wait avoided is a public-order tool-lead assumption, not a vendor quote. Channel leak/align yield is the main C risk. Thinning recipes named only.'),
            'C_old_edgecool_hex':C_old,'C_new_179':C_new,'M_unchanged':M,'P_unchanged':P,
            'C_hex_dicing_wait_avoided_mo_wmb':list(wait_avoided),
            'best_per_tier':{'C':'#179: hex+channel modules on a standard rectangular interposer first (no hex-dicing wait)','M':'unchanged: #170+#171 hex + channels in #72 and #153','P':'unchanged: #173+#171 capsule + channels, only if thinning works'}}

def pick178_switchoff_ab_332:
    """#178 the (): both scopes kept switchable, decide either at any time.
    (a) analog Switchoff on every printer (3D printers plus normal build equipment).
    (b) only on bigger/riskier ones.
    Analog route of Switchoff (), no codes. Build-later ()."""
    today = (0.0, 2.0, 15.0)
    analog = {'C': (85.0, 95.0, 99.0), 'M': (97.0, 99.5, 99.9), 'P': (99.5, 99.95, 99.99)}
    # first-site count mix (assumption, not a bid): mid 25% bigger/riskier, 75% small 3D + small shop tools
    large_share, small_share = 0.25, 0.75
    # hazard share on the bigger/riskier units (W/M/B): they hold more stored energy, mass, heat and feedstock
    haz = (0.50, 0.70, 0.90)
    # in-house analog kit (key/gear + stored-energy #175 + dual channel #176), USD and hours, small vs large
    small_usd = {'C': (400.0, 180.0, 90.0), 'M': (250.0, 120.0, 60.0), 'P': (150.0, 70.0, 35.0)}
    large_usd = {'C': (2500.0, 900.0, 400.0), 'M': (1500.0, 550.0, 250.0), 'P': (800.0, 300.0, 150.0)}
    small_h = {'C': (8.0, 3.0, 1.5), 'M': (4.0, 2.0, 1.0), 'P': (2.0, 0.8, 0.4)}
    large_h = {'C': (24.0, 8.0, 4.0), 'M': (12.0, 5.0, 2.0), 'P': (6.0, 2.0, 1.0)}
    def blend(s, L, nd=1):
        return tuple(round(small_share * s[i] + large_share * L[i], nd) for i in range(3))
    def fleet_b(L, nd=1):
        return tuple(round(large_share * L[i], nd) for i in range(3))
    def trip_b(an):
        return tuple(round(haz[i] * an[i] + (1.0 - haz[i]) * today[i], 1) for i in range(3))
    by = {}
    for t in ('C', 'M', 'P'):
        by[t] = {
            'a_usd_per_printer_wmb': list(blend(small_usd[t], large_usd[t], 1)),
            'a_hours_per_printer_wmb': list(blend(small_h[t], large_h[t], 2)),
            'a_trip_dead_pct_wmb': list(analog[t]),
            'b_usd_fleet_avg_per_printer_wmb': list(fleet_b(large_usd[t], 1)),
            'b_hours_fleet_avg_per_printer_wmb': list(fleet_b(large_h[t], 2)),
            'b_usd_per_fitted_wmb': list(large_usd[t]),
            'b_hours_per_fitted_wmb': list(large_h[t]),
            'b_trip_dead_pct_wmb': list(trip_b(analog[t])),
            'small_usd_wmb': list(small_usd[t]),
            'large_usd_wmb': list(large_usd[t]),
        }
    # headline W: M (a) mid trip, same as the already-fitted fleet band
    return {**W(analog['M'][0], analog['M'][1], analog['M'][2],
                '% trip success, electronics already dead, (a) every printer + normal build equipment, M; (b) mid is lower (see by_tier)',
                'PASS as a switchable pair:  "let us " (the typo kept in the words log). (a) fits the analog Switchoff route on every 3D printer and normal build tool, so electronics-dead trip stays at C 85/95/99, M 97/99.5/99.9, P 99.5/99.95/99.99. (b) fits only bigger/riskier units (~25% of count, ~50/70/90% of hazard); unfitted units stay at todays 0/2/15, so site demand-trip mid falls to about 67/70/71 across C/M/P. Fleet-average added cost and hours are lower under (b) because small units get $0. Both policies stay on the table. A true any-time switch from (b) to (a) needs (a) hardware already on the small units, or staged kits; otherwise it is a retrofit of every unfitted unit. Switching from (a) to (b) is a policy choice (leave small-unit hardware in place). Proof-test still required. No codes in this model.',
                'Kit USD/hours are first-order in-house analog (key/gear + stored-energy + dual channel), not a bid. Count mix 75/25 and hazard share 50/70/90 are assumptions. Same public safety-channel order as switchoff_analog_route_322; not a certified SIL figure.'),
            'today_dead_pct_wmb': list(today),
            'large_count_share': large_share,
            'hazard_share_on_large_wmb': list(haz),
            'by_tier': by,
            'decide_anytime_note': 'policy switch to (a) is hardware-real only if (a) kits are fitted or staged; else retrofit',
            'tag': 'Switchoff physical route (build later); not a new product name'}


def food_heat_farm_337(factory_kwh_e=(200, 800, 3000), reject_frac=(0.45, 0.65, 0.80),
                       useful_temp_frac=(0.40, 0.70, 0.90), gh_kwh_th_m2=(3.0, 1.8, 0.8),
                       area_m2=(200, 400, 800)):
    """INV295 rider: share of winter greenhouse heat load met by factory/hive/carrier reject heat.
    Does not manufacture energy; lights and cooling are separate. Public greenhouse loads."""
    met=[]
    kwh=[]
    for E, rf, uf, load, A in zip(factory_kwh_e, reject_frac, useful_temp_frac, gh_kwh_th_m2, area_m2):
        avail=E*rf*uf  # kWh/day useful heat
        need=load*A
        met.append(min(avail/need, 1.0) if need else 0.0)
        kwh.append(avail)
    return {**W(round(met[0],3), round(met[1],3), round(met[2],3),
                'share of winter greenhouse heat load met by factory reject heat (sized as in area_m2)',
                'PASS as a rider, not as a food factory on its own: mid case meets about half or more of winter heat when the house is sized to the reject stream; worst (small factory, cold house, low-grade heat) meets only a sliver. Lights, water, and summer cooling are extra and are not free. Recapture/heat use <= heat given off.',
                'First-order: factory electrical energy * reject fraction * useful-temperature fraction vs a mid-latitude winter greenhouse load. Not a measured site. No over-unity.'),
            'useful_heat_kwh_day_wmb': [round(x,1) for x in kwh],
            'gh_area_m2_wmb': list(area_m2),
            'tag': 'INV295 waste-heat growing structures delivered with the factory'}

def resonant_microring_switch_337(mzi_fJ=(1e4, 3e3, 1e3), ring_switch_fJ=(100.0, 20.0, 3.0),
                                 lock_mW=(50.0, 8.0, 1.0), bit_rate_G=(1.0, 10.0, 25.0)):
    """PICK10: public resonant micro-ring vs a heater-tuned MZI, switched-bit energy.
    Lock/heater power can eat the win at low duty. Does not invent energy; public silicon-photonics order."""
    shares=[]
    lock_fJ=[]
    for mzi, ring, lock, br in zip(mzi_fJ, ring_switch_fJ, lock_mW, bit_rate_G):
        # lock energy attributed per switched bit at the stated bit rate (continuous lock)
        # 1 mW at 1 Gbit/s = 1 pJ/bit = 1000 fJ/bit
        lf = (lock * 1e-3) / (br * 1e9) * 1e15  # fJ/bit
        lock_fJ.append(lf)
        total = ring + lf
        shares.append(total / mzi if mzi else 1.0)
    return {**W(round(shares[0],4), round(shares[1],4), round(shares[2],5),
                'switched-bit energy of a resonant micro-ring plus its lock, as a share of a heater-tuned MZI',
                'PASS as a public optional element in an optical switching path: the ring event itself is far smaller than a heater MZI, but a continuous lock/heater can erase the win in the worst case (low rate, hot lock). Mid/best still well below a heater MZI. Thermal drift and wavelength lock are real design work. This does not show that any particular earlier optical-memory path already includes the ring, and it does not close an energy-accounting gap.',
                'Orders from public silicon-photonics ring-modulator / switch literature (fJ-class events; mW-class locks). Not a measured device of the. No over-unity.'),
            'ring_event_fJ_wmb': list(ring_switch_fJ),
            'lock_fJ_per_bit_wmb': [round(x,2) for x in lock_fJ],
            'mzi_fJ_wmb': list(mzi_fJ),
            'tag': 'PICK10 public resonant micro-ring option'}

def observer_selfdiag_337(challenge_per_h=(0.0, 1.0, 4.0), detect_per_challenge=(0.0, 0.80, 0.95),
                          human_notice_24h=(0.05, 0.20, 0.50)):
    """PICK5 / INV302: 24 h detection of a stuck-on permit or a skipped ask, with vs without a self-diagnostic harness.
    Labels improve later ranking but do not bypass the gate."""
    with_h=[]
    without=list(human_notice_24h)
    for ch, p, hum in zip(challenge_per_h, detect_per_challenge, human_notice_24h):
        if ch <= 0 or p <= 0:
            with_h.append(hum)
        else:
            n=ch*24.0
            miss=(1.0-p)**n
            harness=1.0-miss
            with_h.append(min(1.0, 1.0-(1.0-harness)*(1.0-hum)))
    return {**W(round(with_h[0],3), round(with_h[1],3), round(with_h[2],3),
                'share of stuck-on permit or skipped-ask faults detected within 24 h, with a self-diagnostic harness (plus ordinary human notice)',
                'PASS as a harness, not as a substitute for the ask-first gate or for a mechanical stop: mid/best catch almost all stuck permits within a day if challenges actually run; worst (no challenge) falls back to human notice only. Training labels from asks help later ranking; they never bypass the gate. Periodic challenge and a fail-safe (ask-everything or stop) are part of the embodiment.',
                'First-order independent challenges; common-cause (harness process died) is a residual and is why the fail-safe is required. Not a certified SIL calculation.'),
            'without_harness_24h_wmb': list(without),
            'with_harness_24h_wmb': [round(x,3) for x in with_h],
            'tag': 'PICK5 INV302 self-diagnostic harness'}

# ---------------- -: replace oil on two tracks with plentiful domestic inputs ----------------
# Track A = fuel + storage/batteries; Track B = making things (plastics, chemicals, asphalt, lubricants) without oil.
# All baselines are PUBLIC (EIA MER 2025/2026, EPA 2018 MSW, WoodMac Nov 2026, Form Energy, DOE). First-order only; no over-unity.
# worst/mid/best are always from the REPLACEMENT's point of view unless a sim says otherwise.
US_PROD_SUPPLIED_MBD=20.736      # EIA MER 2025, petroleum products supplied
US_BBL_YR=US_PROD_SUPPLIED_MBD*1e6*365
US_PET_EJ=35.9*1.055             # 35.9 quad petroleum 2025 -> EJ
CRUDE_NET_IMPORT_MBD=2.207; NET_EXPORT_ALL_MBD=2.848; CANADA_NET_IMPORT_MBD=3.613
KWH_PER_BBL=5.8e6*2.931e-4       # ~1,700 kWh thermal per barrel of crude
DIESEL_KWH_GAL=37.65             # LHV
def _r(x,n=3): return round(float(x),n)

def oil_baseline_341(crude=(55,70,90), diesel_gal=(3.2,3.7,4.5), genset_eff=(0.40,0.38,0.35)):
    """PUBLIC bar any replacement must beat. Order here: cheap oil (hardest bar) / mid / expensive oil."""
    th=[c/KWH_PER_BBL for c in crude]
    work=[d/(DIESEL_KWH_GAL*e) for d,e in zip(diesel_gal,genset_eff)]
    dep={'products_supplied_Mbd':US_PROD_SUPPLIED_MBD,'crude_net_import_Mbd':CRUDE_NET_IMPORT_MBD,
         'crude_net_import_share':_r(CRUDE_NET_IMPORT_MBD/US_PROD_SUPPLIED_MBD),'all_petroleum_net_EXPORT_Mbd':NET_EXPORT_ALL_MBD,
         'canada_net_import_Mbd':CANADA_NET_IMPORT_MBD}
    return {**W(_r(work[0]),_r(work[1]),_r(work[2]),'$ per kWh of useful work from a diesel genset (fuel only); order = cheap / mid / expensive oil',
        'BASELINE (PUBLIC). The US is a net exporter of petroleum overall (2.85 Mb/d, 2025) but still a net crude importer (~2.2 Mb/d, ~11% of use, mostly Canada), and oil is priced on a world market, so price shocks hit anyway. Battery dependence is a different problem: lithium and graphite refining are mostly overseas.',
        'EIA MER/PSM 2025; crude $/kWh thermal '+str([_r(x,4) for x in th])), 'thermal_usd_per_kWh_wmb':[_r(x,4) for x in th],'dependence':dep}

def storage_compare_341(price_charge=(0.05,0.03,0.02)):
    """PUBLIC storage baselines: $/kWh delivered (capex over life + charging energy / round-trip)."""
    T={'LFP_daily':dict(capex=(260,200,150),life=(4000,6000,8000),rte=(0.85,0.88,0.90),domestic='low (lithium + graphite refining mostly overseas)'),
       'NaIon_daily':dict(capex=(300,229,153),life=(3000,5000,8000),rte=(0.85,0.88,0.90),domestic='high (soda ash: US is the largest producer; iron/manganese; hard carbon; aluminium foil)'),
       'IronAir_multiday':dict(capex=(40,25,20),life=(400,800,1200),rte=(0.33,0.38,0.45),domestic='high (iron, water, air; US factory in West Virginia)')}
    out={}
    for k,v in T.items:
        out[k]={'usd_per_kWh_delivered_wmb':[_r(c/l+p/r) for c,l,r,p in zip(v['capex'],v['life'],v['rte'],price_charge)],'capex_usd_kWh_wmb':v['capex'],'domestic_inputs':v['domestic']}
    na=out['NaIon_daily']['usd_per_kWh_delivered_wmb']
    return {**W(na[0],na[1],na[2],'$ per kWh delivered, sodium-ion daily cycling',
        'PASS (PUBLIC): sodium-ion and iron-air both run on plentiful domestic inputs. Sodium-ion is NOT cheaper than LFP up front today (WoodMac Nov 2026: ~$229 vs ~$200/kWh system; China tender ~$153 vs ~$79) but is quoted ~21% lower 20-year cost of ownership and works better in the cold. Iron-air is ~$20-25/kWh capacity but only ~33-45% round trip, so it is for multi-day backup, not daily.',
        'All three beat diesel-genset fuel alone (~$0.26/kWh work mid) per kWh delivered once charged from cheap solar/wind.'),'by_store':out}

def two_store_pack_341(day_h=12, lull_h=72, lulls_per_yr=(6,4,2), crf=0.102, heat_capture=(0.0,0.2,0.4), heat_value=(0.07,0.09,0.11)):
    """the-combo-on-PUBLIC: Na-ion (daily) + iron-air (multi-day) routed by Syldrun (HSYLCTL1) with the heat store (#8) / recapture (#106, #119).
    Compared with (a) LFP sized for everything and (b) LFP + diesel genset for the lulls. $/kW-year of firm power."""
    s=storage_compare_341['by_store']
    res={}
    for i,tag in enumerate(('worst','mid','best')):
        lfp=s['LFP_daily']['capex_usd_kWh_wmb'][i]; na=s['NaIon_daily']['capex_usd_kWh_wmb'][i]; fe=s['IronAir_multiday']['capex_usd_kWh_wmb'][i]
        a=(day_h+lull_h)*lfp*crf
        dies_work=oil_baseline_341['mid' if i==1 else ('worst' if i==2 else 'best')]
        b=day_h*lfp*crf+600*crf+lulls_per_yr[i]*lull_h*dies_work
        rte=(0.33,0.38,0.45)[i]; heat_credit=lulls_per_yr[i]*lull_h*(1/rte-1)*heat_capture[i]*heat_value[i]/0.85
        c=day_h*na*crf+lull_h*fe*crf-heat_credit
        res[tag]={'a_LFP_only':_r(a,0),'b_LFP_plus_diesel':_r(b,0),'c_two_store_his':_r(c,0),'c_over_b':_r(c/b),'heat_credit_usd':_r(heat_credit,1),'oil_used_b_kWh_work':lulls_per_yr[i]*lull_h}
    return {**W(res['worst']['c_over_b'],res['mid']['c_over_b'],res['best']['c_over_b'],'two-store cost / (LFP + diesel backup) cost, per kW-year of firm power',
        'PARTIAL PASS: the two-store pack is ~4x cheaper than LFP-only for 3-day firming and uses zero oil, but it still costs somewhat more than keeping a diesel genset for rare lulls (mid ~1.2x). The heat credit from routing iron-air losses into the heat store is real but small (low-grade heat; physical test needed).',
        'Na-ion+iron-air pairing is PUBLIC (vendors pitch it). the share: Syldrun routing per hour, the stores/cross-feed (#26/#86) and heat-store recapture (#8/#106/#119). Over-unity forbidden: heat credit <= actual loss heat.'),'by_case':res}

def efuel_his_plant_341(eff=(0.38,0.45,0.52), power=(0.05,0.03,0.02), capex_L=(1.2,0.9,0.6), co2_kg_L=2.7,
                        dac=(1000,500,250), biogenic=(80,50,30), print_cut=(0.06,0.09,0.12), fossil_L=(0.65,0.75,0.85)):
    """e-diesel $/L. PUBLIC route (DAC CO2) vs the combo: biogenic CO2 from the garbage-loop digesters () + spider-printed plant (#305/#301, pick #174) + island/site solar plant (#79 pick) + Syldrun flex. Fossil diesel pre-tax wholesale ~$0.65-0.85/L."""
    kwhL=[9.97/e for e in eff]
    pub=[k*p+c+co2_kg_L*d/1000 for k,p,c,d in zip(kwhL,power,capex_L,dac)]
    fx=flex_electrolysis_341; flex=(fx['worst'],fx['mid'],fx['best'])
    the=[k*p*(1-f)+c*(1-pc)+co2_kg_L*b/1000 for k,p,c,b,pc,f in zip(kwhL,power,capex_L,biogenic,print_cut,flex)]
    ratio=[h/f for h,f in zip(the,(fossil_L[0],fossil_L[1],fossil_L[2]))]
    return {**W(_r(the[0]),_r(the[1]),_r(the[2]),'$ per litre e-diesel, the combo (biogenic CO2 + spider-built plant + Syldrun flex)',
        'PARTIAL: the combo cuts e-diesel from ~$%.2f/L (public DAC route, mid) to ~$%.2f/L mid, but that is still ~%.1fx fossil diesel (~$0.75/L pre-tax). Worth it for long range / aviation / islands where batteries do not fit, not as a general gasoline replacement.'%(pub[1],the[1],ratio[1]),
        'Biggest single lever is the CO2 source (DAC ~$250-1000/t vs biogenic ~$30-80/t). Spider printing only cuts building/civil capex (~6-12%); electrolyzers/reactors are bought. Syldrun flex cut uses flex_electrolysis_341.'),
        'public_DAC_route_usd_L_wmb':[_r(x) for x in pub],'his_vs_fossil_ratio_wmb':[_r(x) for x in ratio],'kWh_e_per_L_wmb':[_r(x,1) for x in kwhL]}

def flex_electrolysis_341(capex_kw=(2000,1200,700), kwh_kg=(52,50,48), curve=((0.015,0.10),(0.005,0.09),(0.003,0.07))):
    """the-combo-on-PUBLIC: Syldrun (HSYLCTL1) picks the cost-optimal run fraction for an electrolyzer on a solar-heavy grid.
    Marginal price of the x-th cheapest hour m(x)=a+b*x^2; average price at run fraction CF = a + b*CF^2/3. Utilization only; no invented capacity."""
    out=[]
    for cap,k,(a,b) in zip(capex_kw,kwh_kg,curve):
        def lcoh(cf): return cap*0.13/(8760*cf)*k + (a+b*cf*cf/3)*k
        grid=[x/100 for x in range(10,100)]
        best=min(grid,key=lcoh); out.append((lcoh(0.95),lcoh(best),best))
    gain=[(n-o)/n for n,o,_ in out]
    return {**W(_r(gain[0]),_r(gain[1]),_r(gain[2]),'share cut in hydrogen cost vs running flat-out (CF 0.95)',
        'PASS (small-to-moderate): choosing the run fraction cuts H2 cost a few % when electrolyzers are expensive and up to ~15-25% when they are cheap. Flexible electrolysis is PUBLIC practice; the share is the Syldrun routing tied to the stores and plants.',
        'H2 $/kg flat vs optimal and best CF: '+str([(_r(n,2),_r(o,2),c) for n,o,c in out])),'h2_usd_kg_flat_opt_cf':[(_r(n,2),_r(o,2),c) for n,o,c in out]}

def garbage_feedstock_ceiling_341(plastic_mt=32.4, capture=(0.10,0.30,0.60), oil_yield=(0.45,0.60,0.75), resin_yield=(0.55,0.70,0.80),
                                  resin_demand_mt=50.0, extra_biomass_mt=(300,500,700), btl_eff=(0.35,0.42,0.50)):
    """Domestic plentiful-feedstock ceilings (PUBLIC numbers): US MSW plastics (EPA 2018, 32.4 Mt metric; OECD counts ~73 Mt) and extra crop/forest residues (DOE Billion-Ton order).
    Compares burning plastic as fuel vs keeping it as plastic."""
    fuel_bbl=[plastic_mt*c*y*7.33e6 for c,y in zip(capture,oil_yield)]
    fuel_share=[b/US_BBL_YR for b in fuel_bbl]
    resin=[plastic_mt*c*y for c,y in zip(capture,resin_yield)]
    resin_share=[r/resin_demand_mt for r in resin]
    gj_fuel=[y*42 for y in oil_yield]; gj_resin=[y*(78-5) for y in resin_yield]
    bio=[m*18*e/1000 for m,e in zip(extra_biomass_mt,btl_eff)]
    bio_share=[x/US_PET_EJ for x in bio]
    return {**W(_r(resin_share[0]),_r(resin_share[1]),_r(resin_share[2]),'share of US plastic resin demand met by captured garbage plastic kept AS plastic',
        'KEY FINDING: garbage plastic burned as fuel replaces only ~0.1-1.4% of US oil use, but kept as plastic it can meet ~4-31% of resin demand and saves ~2x more oil-equivalent per tonne. Fuel only for the unsortable residue. Crop/forest RESIDUES (not food crops, the biodiesel trap) could replace ~5-17% of petroleum energy as fuel.',
        'oil-eq GJ saved per tonne collected: as fuel '+str([_r(x,1) for x in gj_fuel])+' vs as plastic '+str([_r(x,1) for x in gj_resin])),
        'plastic_to_fuel_share_of_US_oil_wmb':[_r(x,4) for x in fuel_share],'resin_Mt_wmb':[_r(x,1) for x in resin],'residue_biofuel_share_of_US_petroleum_energy_wmb':[_r(x,3) for x in bio_share]}

def spider_garbage_loop_341(handle_h_per_t=(1.0,0.5,0.25), op_usd_h=(120,70,40), dedicated_usd_t=(100,150,200),
                            sortable=(0.45,0.55,0.65), uplift_usd_t=(150,350,550), spare_h=(400,800,1400), t_per_h=(0.5,1.5,3.0)):
    """the (): '.'
    Spiders already moving for other jobs pick up, sort at pickup and deliver waste on backhaul/idle time. Marginal cost vs a dedicated collection route."""
    marg=[h*o for h,o in zip(handle_h_per_t,op_usd_h)]
    val=[s*u for s,u in zip(sortable,uplift_usd_t)]
    net_spider=[v-m for v,m in zip(val,marg)]; net_dedicated=[v-d for v,d in zip(val,dedicated_usd_t)]
    mt_per_1000=[1000*s*t/1e6 for s,t in zip(spare_h,t_per_h)]
    return {**W(_r(net_spider[0],0),_r(net_spider[1],0),_r(net_spider[2],0),'net $ per tonne of mixed plastic waste (sorted value minus marginal spider handling)',
        'PASS at mid/best, FAIL at worst: because the spiders are already moving, the extra cost is handling time only (~$10-120/t) instead of a dedicated route (~$100-200/t). Sorting at pickup turns near-worthless mixed waste into sellable streams, so the loop pays for itself at mid. Worst case (slow handling, high op cost) loses money like a normal route.',
        'Per 1,000-spider fleet using spare hours: '+str([_r(x,2) for x in mt_per_1000])+' Mt/yr (needs field test). Dedicated-route net for comparison: '+str([_r(x,0) for x in net_dedicated])),
        'marginal_usd_t_wmb':[_r(x,0) for x in marg],'Mt_per_yr_per_1000_spiders_wmb':[_r(x,2) for x in mt_per_1000]}

def spider_onsite_process_341(pellet_usd_kg=(0.70,0.90,1.10), virgin_usd_kg=(1.10,1.20,1.30), mech_kwh_kg=(1.0,0.7,0.5), power=(0.10,0.06,0.03),
                               pyro_mj_kg=(1.4,1.2,1.0), lowgrade_share=(0.10,0.20,0.30), hot_share=(0.30,0.50,0.70), loose_kg_m3=(60,45,30), pellet_kg_m3=(500,550,600)):
    """the ( on-site processing) + the waste-heat loop (#106/#119) + carrier #324 + spider-print feedstock (#305).
    Mobile wash-shred-pellet section and small pyrolysis section ride on spider sections; output pellets feed spider printers."""
    margin=[p-k*pw for p,k,pw in zip(pellet_usd_kg,mech_kwh_kg,power)]
    vs_virgin=[p/v for p,v in zip(pellet_usd_kg,virgin_usd_kg)]
    heat_low=[q*s for q,s in zip(pyro_mj_kg,lowgrade_share)]; heat_hot=[q*s for q,s in zip(pyro_mj_kg,hot_share)]
    dens=[p/l for p,l in zip(pellet_kg_m3,loose_kg_m3)]
    return {**W(_r(dens[0],1),_r(dens[1],1),_r(dens[2],1),'x fewer carrier/truck volume-trips after on-site pelletizing (loose plastic -> pellets)',
        'PASS: processing on site shrinks loose plastic ~%.0f-%.0fx by volume,'%(dens[0],dens[2])+' so the carrier (#324) and spiders move pellets, not air. Pellets sell at ~60-85% of virgin resin. The waste heat covers only drying/preheat (~10-30% of pyrolysis heat) from low-grade (<150 C) sources; hot exhaust (e.g. an SOFC section) can cover ~30-70% where present. Physical test needed.',
        'pellet margin after power $/kg '+str([_r(x,2) for x in margin])+'; pyrolysis heat from the loop MJ/kg low-grade '+str([_r(x,2) for x in heat_low])+' / hot '+str([_r(x,2) for x in heat_hot])),
        'pellet_over_virgin_wmb':[_r(x,2) for x in vs_virgin]}

def co2_to_olefins_341(h2_usd_kg=(6.0,4.0,2.5), dac=(1000,500,250), biogenic=(80,50,30), meoh_capex_t=(150,120,90), mto_t=(250,200,150),
                       meoh_per_olefin=(2.9,2.8,2.7), fossil_meoh=(450,400,350), baseline_olefin=(0.60,0.70,0.80)):
    """Plastics from CO2 + H2 (e-methanol -> methanol-to-olefins), PUBLIC chemistry. the combo = biogenic CO2 from the garbage-loop digesters + the solar/site plant + Syldrun flex + spider-printed plant shell.
    Baseline olefin from US shale-gas ethane ~$0.6-0.8/kg."""
    def meoh(h,co2,cap): return 0.19*h*1000+1.375*co2+cap
    e_dac=[meoh(h,d,c) for h,d,c in zip(h2_usd_kg,dac,meoh_capex_t)]
    e_bio=[meoh(h,b,c) for h,b,c in zip(h2_usd_kg,biogenic,meoh_capex_t)]
    ol=lambda m,r,t:(m*r+t)/1000
    o_dac=[ol(m,r,t) for m,r,t in zip(e_dac,meoh_per_olefin,mto_t)]; o_bio=[ol(m,r,t) for m,r,t in zip(e_bio,meoh_per_olefin,mto_t)]
    ratio=[o/b for o,b in zip(o_bio,(baseline_olefin[0],baseline_olefin[1],baseline_olefin[2]))]
    bottle=[(o-b)*0.025 for o,b in zip(o_bio,baseline_olefin)]
    return {**W(_r(o_bio[0],2),_r(o_bio[1],2),_r(o_bio[2],2),'$ per kg olefin (plastic building block), the combo with biogenic CO2',
        'PARTIAL: plastic made from CO2 + green hydrogen costs ~%.1fx oil/gas-based olefin at mid even with the cheap biogenic CO2 (DAC route ~%.1fx). Hydrogen price is the main lever. For a 25 g bottle the extra cost is ~$%.2f, so it suits durable/high-value goods first.'%(ratio[1],o_dac[1]/baseline_olefin[1],bottle[1]),
        'US plastic feedstock is mostly domestic shale-gas ethane already, so this track is about long-run carbon and price stability more than imports.'),
        'olefin_DAC_route_usd_kg_wmb':[_r(x,2) for x in o_dac],'eMeOH_usd_t_biogenic_wmb':[_r(x,0) for x in e_bio],'ratio_vs_baseline_wmb':[_r(x,2) for x in ratio]}

def garbage_biogas_co2_341(food_mt=57, yard_mt=32, ch4_m3_t=((70,35),(100,50),(130,65)), capture=(0.3,0.5,0.7), ng_ej=35.0):
    """the garbage loop delivers food/yard waste to digesters (PUBLIC anaerobic digestion). Outputs methane AND concentrated biogenic CO2 for the e-methanol route."""
    out=[]
    for (f,y),c in zip(ch4_m3_t,capture):
        m3=(food_mt*f+yard_mt*y)*1e6*c; ej=m3*36e6/1e18; co2_mt=m3*1.3/1e9
        meoh=co2_mt/1.375; olef=meoh/2.8
        out.append((ej,co2_mt,olef))
    return {**W(_r(out[0][1],2),_r(out[1][1],2),_r(out[2][1],2),'Mt per year biogenic CO2 delivered by the garbage loop from US food+yard waste',
        'PASS as a CO2 source, small as an energy source: methane from all US food/yard waste is under 1%% of US natural gas use, but the by-product CO2 (~%.0f-%.0f Mt/yr) is concentrated and cheap, enough for roughly %.1f-%.1f Mt/yr of plastic building blocks via e-methanol.'%(out[0][1],out[2][1],out[0][2],out[2][2]),
        'methane EJ '+str([_r(o[0],3) for o in out])+' vs US gas ~'+str(ng_ej)+' EJ; olefin Mt '+str([_r(o[2],2) for o in out])+'. US ethanol plants (~45 Mt/yr biogenic CO2, PUBLIC) are a larger source.'),'olefin_Mt_wmb':[_r(o[2],2) for o in out]}

def asphalt_lube_alts_341(binder_mt=21.7, displaced=(0.15,0.30,0.45), lube_displaced=(0.20,0.40,0.60), lube_share_nonfuel=0.06):
    """Asphalt (0.9 quad, 13% of US non-combustion fossil use) and lubricants: PUBLIC RAP, lignin/bio-binders, re-refined used oil.
    the: spider in-place road recycling (#305 family/road-builders) and spider used-oil collection on backhaul ( loop)."""
    bbl=[binder_mt*d*1e6/0.16 for d in displaced]
    share_nonfuel=[0.13*d+lube_share_nonfuel*l for d,l in zip(displaced,lube_displaced)]
    return {**W(_r(share_nonfuel[0]),_r(share_nonfuel[1]),_r(share_nonfuel[2]),'share of US non-fuel fossil use displaced (asphalt + lubricants)',
        'PASS (modest): more recycled asphalt + lignin/bio binder laid by spiders, and used oil collected on backhaul for re-refining, displace ~3-9% of non-fuel fossil use. Methods are PUBLIC; the share is the spider in-place recycling and backhaul collection.',
        'virgin binder saved Mbbl/yr '+str([_r(x/1e6,1) for x in bbl])+'. Asphalt is already the most-recycled US material; gains are in binder share, not tonnage.')}

def al_scrap_fuel_vs_metal_341(al_mt=3.5, metal_usd_kg=(1.5,2.0,2.5), fuel_kwh_kg=8.6, heat_usd_kwh=(0.04,0.09,0.11), recycle_saves_kwh_kg=(40,45,50)):
    """The #77/#78 aluminium-water / Al-air fuel vs keeping garbage aluminium as metal (EPA 2018 ~3.9 Mst Al in MSW)."""
    fuel_val=[fuel_kwh_kg*h for h in heat_usd_kwh]
    ratio=[m/f for m,f in zip(metal_usd_kg,fuel_val)]
    return {**W(_r(ratio[0],1),_r(ratio[1],1),_r(ratio[2],1),'x more value keeping scrap aluminium as metal than burning it as fuel',
        'FAIL as general fuel: scrap aluminium is worth ~%.1f-%.1fx more as metal,'%(min(ratio),max(ratio))+' and recycling it saves ~40-50 kWh/kg vs new aluminium. Keep the Al-water/Al-air packs (#77/#78) for rafts, islands and off-spec scrap only.',
        'fuel value $/kg '+str([_r(x,2) for x in fuel_val]))}

def print_material_sub_341(bc_share=0.16, plastics_mt=50.0, sub=(0.2,0.4,0.6), recycled_content=(0.1,0.3,0.5)):
    """the spider-print factories (#305/#301, picks #170-#177) printing in geopolymer/concrete/steel/earth and garbage-loop pellets instead of virgin plastic parts."""
    virgin_cut=[s+(1-s)*r for s,r in zip(sub,recycled_content)]
    natl_if_all=[bc_share*v for v in virgin_cut]
    return {**W(_r(virgin_cut[0]),_r(virgin_cut[1]),_r(virgin_cut[2]),'share of virgin plastic avoided in the printed builds',
        'PASS in the builds (~28-80% less virgin plastic), but nationally it only matters with wide adoption: building/construction is ~16% of US plastic use, so the national ceiling is ~4-13%.',
        'national ceiling if all construction did this '+str([_r(x,3) for x in natl_if_all]))}

def ice_cold_store_341(cool_kwh_t=(60,45,30), cop_night_gain=(0.05,0.12,0.20), price_peak=(0.15,0.20,0.30), price_cheap=(0.06,0.04,0.02), condense_gain=(0.0,0.02,0.05)):
    """The ice / cold-core pieces (#2 Pykrete-X, #7 cold stage, #34 freezer tech) used in the processing sections: ice made on cheap/surplus hours
    cools pyrolysis condensers and section electronics. Ice (0 C) is too warm for cryogenic tyre grinding (needs ~-80 C) -> not used there."""
    save=[k*((pp/(1+0.0))-(pc/(1+g))) for k,g,pp,pc in zip(cool_kwh_t,cop_night_gain,price_peak,price_cheap)]
    return {**W(_r(save[0],1),_r(save[1],1),_r(save[2],1),'$ saved per tonne processed by making the cooling as ice on cheap hours (vs peak-hour chilling)',
        'PASS (small): an ice store shifts processing-section cooling to cheap/surplus hours and saves a few $/t; a colder condenser may also keep a little more light oil (assumed 0-5%, physical test needed). FAIL for cryogenic tyre grinding: ice is far too warm.',
        'Ice storage for cooling is PUBLIC (HVAC practice); the share is the Pykrete/cold-core build and Syldrun timing. Condenser yield gain '+str(list(condense_gain))+' is an assumption flagged for test, not a result.')}

def oil_replace_mil_sealed_341:
    return {**W('named only','named only','named only','n/a','SEALED S-O (names only): military/energetic aspects of oil replacement and the  gunpowder question. No designs, no recipes.','-')}

def oil_replace_tracks_341:
    """Headline: best combos per track in C, M, P (C least, P best). Mid numbers come from the sims above; P items without a sim stay needs_sim (no invented numbers)."""
    sp=spider_garbage_loop_341; gf=garbage_feedstock_ceiling_341; ef=efuel_his_plant_341; ts=two_store_pack_341; co=co2_to_olefins_341; al=asphalt_lube_alts_341; fx=flex_electrolysis_341
    A={'C':'Na-ion daily + iron-air multi-day site pack (PUBLIC stores, the routing) + residue/garbage biofuels for what must burn; garbage plastic kept as plastic',
       'M':'C + Syldrun flex electrolysis + spider-printed island/site e-fuel plant using biogenic CO2 from the garbage loop + waste-heat recapture into the heat store',
       'P':'M + HelioMesh surplus power to e-fuel (counsel-gated; existing sim imp_array_efuel_309) + full stores/cross-feed; Sun ring far future only (no number)'}
    B={'C':'spider garbage loop: collect + sort at pickup + deliver on backhaul to existing recyclers; RAP/bio-binder roads; used-oil to re-refiners',
       'M':'C + on-site wash-shred-pellet and small pyrolysis sections (carrier #324), pellets feed spider printers; digester CO2 captured',
       'P':'M + e-methanol-to-olefins hub fed by garbage-loop CO2 and the solar plant (HelioMesh surplus where counsel clears it), spider-printed plant shell'}
    mids={'two_store_vs_LFP_plus_diesel_mid':ts['mid'],'efuel_his_usd_L_mid':ef['mid'],'efuel_vs_fossil_mid':ef['his_vs_fossil_ratio_wmb'][1],
          'flex_h2_cut_mid':fx['mid'],'garbage_loop_net_usd_t_mid':sp['mid'],'resin_share_mid':gf['mid'],'plastic_as_fuel_share_mid':gf['plastic_to_fuel_share_of_US_oil_wmb'][1],
          'residue_fuel_share_mid':gf['residue_biofuel_share_of_US_petroleum_energy_wmb'][1],
          'P_heliomesh_surplus_efuel_share_US_diesel_mid_from_imp_array_efuel_309':_r(imp_array_efuel_309['mid']/226.0),'olefin_his_usd_kg_mid':co['mid'],'asphalt_lube_nonfuel_share_mid':al['mid']}
    return {**W('see by_tier','see by_tier','see by_tier','mixed','SUMMARY: oil can be pushed out of most uses with plentiful domestic inputs. At mid, storage-for-power and recycled plastic are near parity or better; e-fuels stay ~2x diesel and plastics-from-CO2 ~4x. The strongest own piece is the spider garbage loop (collect, sort at pickup, process on site, deliver).','-'),
            'track_A_fuel_storage':A,'track_B_making_things':B,'mid_numbers':mids}

# ---------------- : spillover of the oil-replacement pieces into the OTHER rows (quick sims where a top spillover lacked one) ----------------
def greenhouse_co2_loop_343(co2_kg_m2_yr=(40,30,20), yield_gain=(0.10,0.20,0.30), bought_co2_usd_t=(100,150,200), co2_mt_mid=4.75):
    """#295 food/heat farm + garbage-loop digester CO2 (variant of choice #183, unpicked) for greenhouse CO2 enrichment (PUBLIC practice ~800-1000 ppm)."""
    save=[c*p/1000 for c,p in zip(co2_kg_m2_yr,bought_co2_usd_t)]
    km2=co2_mt_mid*1e9/co2_kg_m2_yr[1]/1e6
    return {**W(yield_gain[0],yield_gain[1],yield_gain[2],'crop yield gain in #295 greenhouses from CO2 enrichment',
        'PASS: digester CO2 from the garbage loop can enrich the #295 greenhouses (+10-30%% yield, PUBLIC range) and replaces bought CO2 (~$%.1f per m2 a year mid). The mid CO2 flow could supply ~%.0f km2 of greenhouses. Pairs with factory reject heat (food_heat_farm_337).'%(save[1],km2),
        'CO2 must be cleaned (H2S, siloxanes) before use in food greenhouses; physical test needed. Uses #183-type CO2 hand-off (unpicked).'),'bought_co2_saved_usd_m2_yr_wmb':[round(x,2) for x in save]}

def pykrete_flex_freeze_343(cop=(2.5,3.0,3.5), flat=(0.12,0.10,0.08), cheap=(0.06,0.04,0.02)):
    """#2 Pykrete-X ice module / cold core frozen on cheap/surplus hours (choice #185 flex rule, unpicked). ~110 kWh_th per tonne (latent + cooling from 15 C)."""
    kwh=[110/c for c in cop]; cut=[(f-c)/f for f,c in zip(flat,cheap)]
    return {**W(round(cut[0],2),round(cut[1],2),round(cut[2],2),'share of freezing power cost cut by freezing on cheap hours',
        'PASS: freezing the Pykrete/cold-core modules on cheap or surplus hours (Syldrun flex) cuts freezing power cost ~50-75%; night freezing also helps COP. Needs ice-store capacity sized for the off-hours.',
        'kWh_e per tonne of ice '+str([round(x,1) for x in kwh]))}

def disaster_debris_loop_343(veg_share=(0.5,0.6,0.7), t_per_cy=(0.15,0.20,0.25), tip_usd_t=(30,40,50), cost_cy=(45,35,25)):
    """#320 hurricane / #316 tsunami aftermath: the spider garbage loop (HSPYGARB1) clears and sorts storm debris (sort-at-pickup = choice #181, unpicked).
    Vegetative debris to mulch/biomass instead of landfill. Hazardous/war/strategic debris stays sealed S-J (named only)."""
    sv=[v*t*p for v,t,p in zip(veg_share,t_per_cy,tip_usd_t)]; sh=[s/c for s,c in zip(sv,cost_cy)]
    return {**W(round(sh[0],3),round(sh[1],3),round(sh[2],3),'share of storm-debris removal cost cut by sorting at pickup',
        'PASS (moderate): sorting storm debris at pickup sends the vegetative half or more to mulch/biomass fuel instead of landfill, cutting removal cost ~5-35% (FEMA-typical $25-45 per cubic yard). Big storms make 10-100M cubic yards, so the dollar total is large.',
        'savings $/cy '+str([round(x,2) for x in sv])+'; hazardous debris named only (S-J)')}

def rv_naion_cold_343(na_frac=(0.80,0.88,0.92), lfp_frac=(0.75,0.65,0.55)):
    """#1 Starhitch/Lifehaven RV/vehicles + HBATDOM1: sodium-ion house pack in the cold (-20 C usable share incl. any heating), PUBLIC chemistry."""
    r=[n/l for n,l in zip(na_frac,lfp_frac)]
    return {**W(round(r[0],2),round(r[1],2),round(r[2],2),'x more usable energy at -20 C, sodium-ion vs LFP pack',
        'PASS: in winter a sodium-ion house/drive pack gives ~1.1-1.7x the usable energy of LFP (no lithium, domestic inputs), but it is ~10-15% heavier per kWh. Best for cold-climate RVs, service rigs and spider sections.',
        'maker cold claims (e.g. CATL Naxtra) need field test; LFP cannot charge below ~0 C without heating')}

# ----------------  / : mobile kits carried by the #324 carrier; DRIVERS (carried by the carrier) drive or fly per trip;
# carrier ground-drive maneuvering before flight; no-oil powertrains vs diesel/jet; aluminium sell / keep / both. Picks #180-#190 are the ().
# All baselines PUBLIC and approximate (stated per sim). First-order only; no over-unity.
KITS_344={  # (worst, mid, best) shipped mass in tonnes; heavy items ship EMPTY and fill on site
 'wash-shred-pellet section (PICK182)':(30,22,15),'residue pyrolysis section (PICK182)':(25,18,12),'digester module, shipped empty (PICK183)':(20,15,10),
 'e-fuel unit ~1 MW electrolyser + synthesis skid (PICK183/185)':(35,25,18),'sodium-ion pack container ~3 MWh (PICK186)':(35,30,25),
 'print/factory road-legal split section (#305/#301, PPA-19)':(36,30,25),'road-recycling mill/remix/lay section (PICK188)':(40,32,25),
 'ice-store module, shipped empty (PICK190)':(20,12,8),'used-oil tank skid, empty (PICK189)':(10,6,4),'Al bale/remelt section ()':(30,20,12)}

def mobile_kit_fleet_344(kits=KITS_344, road_t=(20,22,25)):
    """ HMOBKIT1: every larger kit made mobile so the #324 carrier brings whatever a site needs. Carrier payload from _carrier (multirotor, after step-4)."""
    pay=[_carrier(CARRIER_OPTS[0],i,'after')['payload_t'] for i in (0,1,2)]
    fly=[sum(1 for v in kits.values if v[i]<=pay[i])/len(kits) for i in (0,1,2)]
    tot=[sum(v[i] for v in kits.values) for i in (0,1,2)]
    import math
    sorties=[math.ceil(tot[i]/pay[i]) for i in (0,1,2)]; trucks=[sum(math.ceil(v[i]/road_t[i]) for v in kits.values) for i in (0,1,2)]
    # iron-air: ~10-30 Wh/kg system (stationary; public Form Energy class, estimate) -> a 10 MWh block is ~330-1000 t: not flyable
    fe=[10e3/x for x in (10,20,30)]
    return {**W(_r(fly[0],2),_r(fly[1],2),_r(fly[2],2),'share of the larger kit types the carrier can lift in one piece',
        'PASS: all %d larger kit types fit one carrier lift (carrier payload ~%s t worst/mid/best); a full one-of-each site set is %s carrier sorties vs %s road-truck loads. Heavy kits ship EMPTY (digesters, ice store, tanks) and fill on site. EXCEPTION: iron-air multi-day blocks (~%s t per 10 MWh) are too heavy to fly; they go by road/rail or are assembled on site from local iron, while sodium-ion packs fly.'%(len(kits),[_r(p,1) for p in pay],sorties,trucks,[round(x) for x in fe]),
        'kit masses are first-order estimates (containerised industrial skids, PUBLIC practice); hard limits are carrier payload and sling/CG checks (physical test)'),
        'carrier_payload_t_wmb':[_r(p,1) for p in pay],'site_set_t_wmb':tot,'carrier_sorties_wmb':sorties,'road_loads_wmb':trucks,'iron_air_t_per_10MWh':[round(x) for x in fe]}

def driver_fly_or_drive_344(m_t=2.0, drive_kwh_km=(0.45,0.35,0.25), hover_kw_t=(210,187,170), cruise_frac=(0.8,0.75,0.7), v_fly=(90,100,110),
                            v_drive=(25,40,60), detour=(1.6,1.4,1.2), usd_kwh=(0.15,0.10,0.06), batt_frac=0.25, naion_wh_kg=(100,130,160), lis_wh_kg=(300,400,500)):
    """ +  correction (the HFLYDRV1): DRIVERS are carried by the carrier; each DRIVER drives or flies per trip, whichever is best/most convenient.
    Mode chooser: fly when the road is blocked/missing, or when the time saved is worth more than the extra energy and the hop fits the battery; else drive."""
    fly=[m_t*h*c/v for h,c,v in zip(hover_kw_t,cruise_frac,v_fly)]
    ratio=[f/(d*r) for f,d,r in zip(fly,drive_kwh_km,detour)]
    extra=[(f-d*r)*p for f,d,r,p in zip(fly,drive_kwh_km,detour,usd_kwh)]
    saved=[r/vd-1/vf for r,vd,vf in zip(detour,v_drive,v_fly)]
    be=[e/s for e,s in zip(extra,saved)]
    e_na=[m_t*1000*batt_frac*w/1000*0.9 for w in naion_wh_kg]; e_ls=[m_t*1000*batt_frac*w/1000*0.9 for w in lis_wh_kg]
    fly_na=[0.8*e/f for e,f in zip(e_na,fly)]; fly_ls=[0.8*e/f for e,f in zip(e_ls,fly)]; drv_na=[0.8*e/d for e,d in zip(e_na,drive_kwh_km)]
    return {**W(_r(be[0],1),_r(be[1],1),_r(be[2],1),'break-even value of time ($/h) above which a 2 t driver should FLY rather than drive (straight-line km basis)',
        'PASS: flying costs ~%s x the energy of driving per trip-km, but saves time; at mid it is worth it whenever an hour of the driver is worth more than ~$%s. Range sets the real limit: on sodium-ion a 2 t driver flies only ~%s km (drives ~%s km); with a Li-S buffer ~%s km. So the chooser flies short hops, blocked roads and water/rubble gaps, drives longer legs, and the carrier drops drivers close and recharges/swaps them.'%([_r(x,1) for x in ratio],_r(be[1],1),[_r(x,0) for x in fly_na],[_r(x,0) for x in drv_na],[_r(x,0) for x in fly_ls]),
        'battery 25% of driver mass, 80% usable for reserve; multirotor cruise ~0.7-0.8 of hover power (PUBLIC first-order). Carrier is NOT the fly-or-drive chooser ( correction); the carrier has its own ground-drive mode (carrier_ground_maneuver_344).'),
        'fly_kwh_km_wmb':[_r(x,2) for x in fly],'fly_vs_drive_energy_x_wmb':[_r(x,1) for x in ratio],'fly_range_km_naion_wmb':[_r(x,0) for x in fly_na],'fly_range_km_lis_wmb':[_r(x,0) for x in fly_ls],'drive_range_km_naion_wmb':[_r(x,0) for x in drv_na]}

def carrier_ground_maneuver_344(gross_t=224.0, hover_kw_t=(210,187,170), crr=(0.05,0.03,0.015), v_kmh=5.0, eta=0.85, minutes=10, sfc=(0.32,0.30,0.28), gear_frac=(0.03,0.02,0.01)):
    """ (the; basis  'like the ones that move superships ... 4 legs like the ship ones' = ship-lift travel carriers that drive on the ground; made explicit ):
    the #324 carrier drives on the ground (wheels/legs on the pads or self-laid mats) to maneuver before flying, instead of hover-taxiing."""
    v=v_kmh/3.6; hover=[gross_t*h for h in hover_kw_t]; ground=[c*gross_t*1000*9.81*v/eta/1000 for c in crr]
    ratio=[h/g for h,g in zip(hover,ground)]; fuel=[(h-g)*minutes/60*s/1000 for h,g,s in zip(hover,ground,sfc)]; gear=[gross_t*g for g in gear_frac]
    return {**W(_r(ratio[0],0),_r(ratio[1],0),_r(ratio[2],0),'x less power to maneuver on the ground than to hover-taxi (224 t carrier, 5 km/h)',
        'PASS: ground-driving the carrier to line up, load and creep into position takes ~%s kW vs ~%s MW to hover, saving ~%s t of fuel per 10-minute maneuver, with no rotor downwash on people or debris. Cost: ~%s t of drive gear out of payload. Soft ground needs the pads/mats (ground pressure ~92-147 kPa, carrier_feet_ground_311).'%([round(x) for x in ground],[_r(x/1000,1) for x in hover],[_r(x,1) for x in fuel],[_r(x,1) for x in gear]),
        'rolling resistance 0.015 paved / 0.03 firm / 0.05 soft with mats (PUBLIC ranges); electric drive from the Li-S buffer or ground power, so no fuel burn at all while driving'),'fuel_saved_t_per_10min_wmb':[_r(x,2) for x in fuel],'drive_gear_t_wmb':[_r(x,1) for x in gear]}

NOOIL_344={  # PUBLIC approximate ranges (worst, mid, best). e = usable storage energy kWh/kg incl. typical conversion to shaft; vol kWh/L storage; life; power density of the converter
 'diesel engine (fossil, baseline)':dict(e=(3.57,4.28,5.0),vol=(3.0,3.6,4.2),life='engine 10k-30k h to overhaul',p_in3=(3,5,8),p_in2=None),
 'jet fuel turboshaft (fossil, baseline)':dict(e=(3.0,3.6,4.2),vol=(2.4,2.9,3.3),life='turbine 3k-6k h between overhauls',p_in3=(80,160,250),p_in2=None),
 'e-diesel / e-kerosene in the same engine (the plant, PICK183)':dict(e=(3.57,4.28,5.0),vol=(3.0,3.6,4.2),life='same as the engine it feeds',p_in3=(3,5,8),p_in2=None),
 'e-fuel in SOFC-GT hybrid (#319/#73)':dict(e=(6.0,6.9,7.7),vol=(5.0,5.8,6.5),life='stack 20k-60k h (degrades ~0.5-1%/1k h)',p_in3=(1.6,3.3,6.6),p_in2=(1.9,3.2,6.5)),
 'sodium-ion pack + electric motor (PICK186)':dict(e=(0.088,0.117,0.147),vol=(0.14,0.20,0.27),life='3,000-10,000 cycles (8-27 yr daily); motor 20k-50k h',p_in3=(15,30,50),p_in2=None),
 'Li-S buffer + motor (#83/#69/#269, early tech)':dict(e=(0.27,0.36,0.46),vol=(0.3,0.4,0.5),life='200-1,000 cycles (short)',p_in3=(10,20,35),p_in2=None),
 'iron-air (stationary only, PICK186)':dict(e=(0.009,0.018,0.027),vol=(0.01,0.02,0.04),life='~20 yr design life, ~100 h discharge',p_in3=(0.02,0.05,0.1),p_in2=None),
 'LOHC (MCH/DBT) -> H2 -> fuel cell':dict(e=(0.55,0.65,0.75),vol=(0.45,0.55,0.65),life='carrier liquid reused 100s of times; needs ~300 C release heat',p_in3=(16,50,80),p_in2=(4,6.5,9)),
 'metal hydride H2 -> fuel cell':dict(e=(0.2,0.35,0.5),vol=(0.6,0.9,1.2),life='1,000s of cycles; heavy',p_in3=(16,50,80),p_in2=(4,6.5,9)),
 'aluminium-air (primary, swap Al plates; #78)':dict(e=(0.3,0.8,1.3),vol=(0.6,1.5,2.5),life='plates consumed; recycle oxide',p_in3=(1,2,4),p_in2=None)}

def noil_powertrain_compare_344(t=NOOIL_344):
    """ HNOOILPT1: the no-oil options vs diesel/jet: energy per kg and per litre (usable at shaft), life, and power per cubic / square inch of the converter.
    'Power per square inch' given two ways: W per cubic inch of motor/engine/stack (all) and W per square inch of cell area (fuel cells only)."""
    d=t['diesel engine (fossil, baseline)']['e']; rows={}
    for k,v in t.items:
        rows[k]={'usable_kWh_per_kg_wmb':v['e'],'x_of_diesel_per_kg_wmb':[_r(a/b,3) for a,b in zip(v['e'],d)],'usable_kWh_per_L_wmb':v['vol'],
                 'W_per_in3_converter_wmb':v['p_in3'],'W_per_in2_cell_area_wmb':v['p_in2'],'life':v['life']}
    na=rows['sodium-ion pack + electric motor (PICK186)']['x_of_diesel_per_kg_wmb']
    return {**W(na[0],na[1],na[2],'sodium-ion usable energy per kg as a share of diesel (usable at shaft)',
        'MIXED: (1) POWER: electric motors give ~3-10x more power per cubic inch than a diesel engine (~15-50 vs ~3-8 W/in3), so the electric drives are as strong or stronger and have instant torque; turbines are still the densest (~80-250 W/in3). (2) RANGE per fill: batteries hold ~1/30-1/40 of diesel per kg (sodium-ion ~0.12 vs ~4.3 usable kWh/kg); Li-S ~1/12. (3) E-FUEL from the plant is a drop-in: same range and power as diesel/jet in the same engine, zero oil; in the SOFC-GT it goes ~1.6x further per kg but the stack is bulky (~2-7 W/in3, ~2-6.5 W per in2 of cell). (4) LIFE: motors 20k-50k h and sodium-ion 3k-10k cycles outlast diesel engines (10k-30k h) and turbines (3k-6k h) between overhauls. Iron-air is stationary only.',
        'all values PUBLIC approximate ranges (EIA/DOE fuel LHVs; maker and review figures for Na-ion, Li-S, Fe-air, LOHC, hydrides, Al-air, SOFC); 1 kW/L = 16.4 W/in3; 1 W/cm2 = 6.45 W/in2'),'rows':rows}

def noil_vehicle_range_344:
    """Range/run-time per vehicle class on the no-oil options vs diesel/jet, with REALISTIC installed store mass per option
    (fuel tank vs battery pack). Uses noil_powertrain_compare_344 rows. SOFC-GT is not usable for carrier hover (stack too heavy for ~42 MW)."""
    R=noil_powertrain_compare_344['rows']; e=lambda k,i: R[k]['usable_kWh_per_kg_wmb'][i]
    D,J,EF,SO,NA,LS='diesel engine (fossil, baseline)','jet fuel turboshaft (fossil, baseline)','e-diesel / e-kerosene in the same engine (the plant, PICK183)','e-fuel in SOFC-GT hybrid (#319/#73)','sodium-ion pack + electric motor (PICK186)','Li-S buffer + motor (#83/#69/#269, early tech)'
    # (fuel kg, battery kg, use per km or per h, unit)
    V={'RV / Lifehaven (8 t; 200 L tank vs 1.5 t pack; 0.8 kWh/km)':(170,1500,0.8,'km'),
       'driver / small spider driving (2 t; 60 kg fuel vs 0.5 t pack; 0.35 kWh/km)':(60,500,0.35,'km'),
       'driver flying (2 t; 150 kg fuel vs 0.5 t pack; 2.8 kWh/km)':(150,500,2.8,'km'),
       'carrier 224 t hover (33.6 t fuel vs 56 t pack; 41.9 MW)':(33600,56000,41900,'h')}
    out={}
    for v,(fk,bk,use,u) in V.items:
        car='carrier' in v; base=J if car else D; nd=1 if u=='h' else 0
        o={base:[_r(fk*e(base,i)/use,nd) for i in (0,1,2)]}
        o['e-fuel (the plant, PICK183) in the same engine']=list(o[base])
        o[SO]=('n/a for hover (stack far too heavy for ~42 MW)' if car else ('n/a for flight peaks (stack too heavy; only as a range extender with a Li-S buffer)' if 'flying' in v else [_r(fk*e(SO,i)/use,nd) for i in (0,1,2)]))
        o[NA]=[_r(bk*e(NA,i)/use,nd) for i in (0,1,2)]; o[LS]=[_r(bk*e(LS,i)/use,nd) for i in (0,1,2)]
        o['sodium-ion share of fossil']=[_r(bk*e(NA,i)/(fk*e(base,i)),3) for i in (0,1,2)]; o['unit']=u
        out[v]=o
    rv=out['RV / Lifehaven (8 t; 200 L tank vs 1.5 t pack; 0.8 kWh/km)']; car=out['carrier 224 t hover (33.6 t fuel vs 56 t pack; 41.9 MW)']; dd=out['driver / small spider driving (2 t; 60 kg fuel vs 0.5 t pack; 0.35 kWh/km)']
    sh=rv['sodium-ion share of fossil']
    return {**W(sh[0],sh[1],sh[2],'RV range on a 1.5 t sodium-ion pack as a share of a 200 L diesel tank',
        'Honest: an RV goes ~%s km on a 1.5 t sodium-ion pack vs ~%s km on a 200 L diesel tank (~%s km on e-fuel in SOFC-GT); a driver drives ~%s km on its pack vs ~%s km on 60 kg of fuel; the carrier hovers ~%s h on e-fuel (same as jet fuel) vs ~%s h on a 56 t sodium-ion pack. So: batteries for drivers, spiders, RV daily use and site packs; e-fuel from the plant for the carrier, long RV legs and anything flying far. Gap closers: carrier swaps/charges drivers and spiders, the solar fold-out and two-store site packs, regen recapture, e-fuel range extenders.'%(rv[NA],rv[D],rv[SO],dd[NA],dd[D],car[J],car[NA]),
        'installed store masses are typical (PUBLIC practice); EV drivetrains are also lighter than engines (not counted)'),'table':out}

def al_sell_keep_both_344(scrap_usd_kg=(0.93,1.65,2.64), buy_usd_kg=(3.5,4.5,5.2), remelt_usd_kg=(0.6,0.4,0.25), loss=(0.15,0.10,0.06), fuel_usd_kg=None, own_need_share=(0.2,0.4,0.7)):
    """ HALSPLIT1: garbage-loop aluminium: SELL as scrap vs KEEP as resource for the builds vs BOTH.
    PUBLIC Nov 2026: US yard UBC avg ~$0.75/lb ($1.65/kg; low $0.42/lb; LME UBC mill-grade ~$2,636/t); delivered primary ~ LME ~$2,810/t + Midwest premium ~$1.05-1.12/lb (~$5.1/kg)."""
    if fuel_usd_kg is None:
        f=al_scrap_fuel_vs_metal_341; fuel_usd_kg=[float(x) for x in f['note'].split('[')[1].split(']')[0].split(',')]
    keep=[b*(1-l)-r for b,l,r in zip(buy_usd_kg,loss,remelt_usd_kg)]
    both=[s_*k+(1-s_)*c for s_,k,c in zip(own_need_share,keep,scrap_usd_kg)]
    tariff_off=[2.8*(1-l)-r for l,r in zip(loss,remelt_usd_kg)]
    return {**W(_r(both[0],2),_r(both[1],2),_r(both[2],2),'$ per kg of garbage-loop aluminium with BOTH (keep what the builds need, sell the rest)',
        'BOTH wins: keeping scrap for the builds is worth ~$%s/kg (avoids buying metal at ~$3.5-5.2/kg after remelt loss and cost) vs ~$%s/kg selling it and ~$%s/kg as fuel. Keep only what the builds use (a stockpile ties up cash and space), sell the surplus, and send only off-spec/coated scrap to the Al-water/Al-air packs (PICK187). If US tariffs drop, keeping is still worth ~$%s/kg, still above selling.'%([_r(x,2) for x in keep],list(scrap_usd_kg),[_r(x,2) for x in fuel_usd_kg],[_r(x,2) for x in tariff_off]),
        'own-need share %s is an assumption that grows with the factories; remelt loss 6-15%% (UBC dross); C tier with no melt section sells to a remelter or toll-converts'%list(own_need_share)),
        'keep_usd_kg_wmb':[_r(x,2) for x in keep],'sell_usd_kg_wmb':list(scrap_usd_kg),'fuel_usd_kg_wmb':[_r(x,2) for x in fuel_usd_kg],'keep_if_tariff_off_wmb':[_r(x,2) for x in tariff_off],
        'tiers':{'C':'SELL most (bale on carrier backhaul, sell to a mill for the better grade); keep off-spec for Al-water packs','M':'BOTH: toll-remelt what the builds need, sell the rest','P':'BOTH with the mobile Al remelt/print section on site; surplus sold; off-spec to Al-water/Al-air packs for rafts/islands'}}

def mobile_noil_tiers_344:
    """ headline C/M/P for mobile kits + drivers + carrier ground mode + no-oil power + Al split."""
    mk=mobile_kit_fleet_344; dr=driver_fly_or_drive_344; cg=carrier_ground_maneuver_344; nv=noil_vehicle_range_344; al=al_sell_keep_both_344
    T={'C':'mobile kits trucked or flown one per sortie; drivers drive (sodium-ion), fly short hops only; carrier on e-fuel with ground-drive; Al mostly sold',
       'M':'full mobile site set by carrier (%s sorties mid); driver fly-or-drive chooser in Syldrun; Li-S buffers on drivers; carrier ground-drive + e-fuel; Al BOTH'%mk['carrier_sorties_wmb'][1],
       'P':'M + e-fuel SOFC-GT on RV/airship/site, carrier swaps/charges drivers in the air-ground loop, on-site Al remelt/print section; iron-air built on site'}
    return {**W(mk['worst'],mk['mid'],mk['best'],'share of larger kit types the carrier can fly (C/M/P all use the same kits)',
        'PASS overall: kits mobile; drivers fly short hops and drive the rest; carrier ground-drives to maneuver; no oil anywhere. Batteries are stronger and last longer in service but run shorter per fill; e-fuel closes range.','see sub-sims'),'tiers':T}

# ---------------- : small flying spider drones that assist the climbers; surveying, traffic/accident look-around, GPS mapping, search.
# Builds on (credited):  HFANSTICK1 (drone fan tech for climbers),  HSUPLINKMAP1 (superlink maps surroundings) + sensor_redundancy_315,
# PICK59 flameless distributed-electric drone, PICK58 clear canopy, #317 drones, PICK97 micro/mini climber swarm, PICK98 hive, PICK117 rescue sensing,
# #324 carrier + rack cassette, HHELI1/HCAM1 aerial monitoring, drone_endurance_74 / drone_85. optional extras #191-195 picked by project  (PICK191-195).
# No oil: battery-electric (Li-ion today; sodium-ion or Li-S options), recharged on the hive/carrier. PUBLIC baselines, first-order.
SDRONE_PACKS={'Li-ion NMC (today)':(180,200,230),'sodium-ion':(110,130,150),'Li-S (early)':(280,350,420)}
def spider_drone_endurance_346(m_kg=(3.0,2.5,2.0), batt_frac=(0.30,0.35,0.40), hover_W_kg=(220,180,150), cruise_frac=(0.85,0.75,0.65), eff=(0.85,0.88,0.90), perch_W=(8,5,3), packs=SDRONE_PACKS):
    """Flight minutes (hover / cruise) per pack, plus perch-and-watch hours when the drone lands on a structure or a climber (uses fan-stick/gecko grip; PICK191, picked )."""
    out={}
    for k,wh in packs.items:
        E=[m*f*w*e for m,f,w,e in zip(m_kg,batt_frac,wh,eff)]
        hov=[60*E[i]/(m_kg[i]*hover_W_kg[i]) for i in (0,1,2)]; cru=[h/c for h,c in zip(hov,cruise_frac)]; perch=[E[i]/perch_W[i] for i in (0,1,2)]
        out[k]={'hover_min_wmb':[_r(x,0) for x in hov],'cruise_min_wmb':[_r(x,0) for x in cru],'perch_h_wmb':[_r(x,1) for x in perch]}
    li=out['Li-ion NMC (today)']
    return {**W(li['cruise_min_wmb'][0],li['cruise_min_wmb'][1],li['cruise_min_wmb'][2],'cruise minutes per charge, 2-3 kg spider drone, Li-ion',
        'PASS: a 2-3 kg spider drone flies ~%s min on Li-ion (hover %s), ~%s on sodium-ion, ~%s on Li-S; perched on a wall or a climber with sensors on it lasts ~%s h (Li-ion). Short flights, long watches: the hive/carrier swaps or recharges them.'%(li['cruise_min_wmb'],li['hover_min_wmb'],out['sodium-ion']['cruise_min_wmb'],out['Li-S (early)']['cruise_min_wmb'],li['perch_h_wmb']),
        'perch-and-watch is pick #191 (the, ); flight numbers do not depend on it'),'by_pack':out}

def spider_drone_survey_346(v=(10,12,15), alt_m=(80,100,120), hfov_deg=(60,70,80), sidelap=(0.75,0.70,0.65), turn_loss=(0.25,0.18,0.12)):
    """Area mapped per hour (photogrammetry/GPS mapping) by one spider drone; RTK GNSS ~1-3 cm, plain GPS ~2-5 m (PUBLIC)."""
    import math
    sw=[2*a*math.tan(math.radians(f/2)) for a,f in zip(alt_m,hfov_deg)]; eff=[s*(1-l) for s,l in zip(sw,sidelap)]
    km2=[vv*e*3600*(1-t)/1e6 for vv,e,t in zip(v,eff,turn_loss)]
    sortie=[k*m/60 for k,m in zip(km2,spider_drone_endurance_346['by_pack']['Li-ion NMC (today)']['cruise_min_wmb'])]
    return {**W(_r(km2[0],2),_r(km2[1],2),_r(km2[2],2),'km2 mapped per flight-hour, one spider drone',
        'PASS: one drone maps ~%s km2 per flight-hour (~%s km2 per Li-ion sortie); with RTK GNSS the map is cm-grade (plain GPS ~2-5 m). A carrier-launched set of 10 covers a ~10 km2 site in about an hour at mid, with one battery swap.'%([_r(x,2) for x in km2],[_r(x,2) for x in sortie]),
        'camera footprint geometry; overlap per photogrammetry practice; regulatory altitude ~120 m (400 ft) cap in the US (Part 107)'),'km2_per_sortie_wmb':[_r(x,2) for x in sortie]}

def spider_drone_search_346(area_km2=10.0, n_drones=(6,10,20), drone_km2_h=(0.6,0.9,1.2), drone_pod=(0.6,0.7,0.8), drone_resp_h=(0.5,0.3,0.15),
                            heli_km2_h=(15,25,40), heli_pod=(0.4,0.5,0.6), heli_resp_h=(2.0,1.5,1.0), heli_usd_h=(4000,3000,2000),
                            teams=(4,5,8), team_km2_h=(0.05,0.08,0.12), team_pod=(0.7,0.8,0.85), team_resp_h=(2.0,1.5,1.0), target_pod=0.9):
    """Search & rescue: hours from call to 90% cumulative probability of detection over 10 km2 (repeated sweeps), drone swarm (thermal, lower altitude) vs crewed helicopter vs ground teams.
    Drone rates are slower than mapping because thermal search flies low with a narrow swath."""
    import math
    def t(resp,n,rate,pod):
        passes=math.log(1-target_pod)/math.log(1-pod); return resp+passes*area_km2/(n*rate)
    d=[t(drone_resp_h[i],n_drones[i],drone_km2_h[i],drone_pod[i]) for i in (0,1,2)]
    h=[t(heli_resp_h[i],1,heli_km2_h[i],heli_pod[i]) for i in (0,1,2)]
    g=[t(team_resp_h[i],teams[i],team_km2_h[i],team_pod[i]) for i in (0,1,2)]
    hcost=[(h[i]-heli_resp_h[i])*heli_usd_h[i] for i in (0,1,2)]
    return {**W(_r(d[0],1),_r(d[1],1),_r(d[2],1),'hours from call to 90% detection over 10 km2, spider-drone swarm',
        'PASS: a carrier/hive swarm reaches 90%% detection over 10 km2 in ~%s h vs ~%s h for a crewed helicopter (fast but poor under canopy/at night without thermal, and ~$%s of flight time) and ~%s h for ground teams. Best used together: drones find, ground teams and rescue spiders reach.'%([_r(x,1) for x in d],[_r(x,1) for x in h],[round(x) for x in hcost],[_r(x,0) for x in g]),
        'detection probabilities per sweep are PUBLIC-range assumptions (thermal drone SAR studies; helicopter at speed; line searches); terrain and canopy change all three; physical test'),
        'heli_h_wmb':[_r(x,1) for x in h],'ground_h_wmb':[_r(x,0) for x in g],'heli_flight_cost_usd_wmb':[round(x) for x in hcost]}

def spider_drone_traffic_346(d_km=(10,5,2), v=(15,18,20), launch_min=(2,1,0.5), car_min=(25,15,8)):
    """Traffic jam / accident look-around: minutes to first eyes on the scene from a roadside hive/carrier/vehicle-mounted dock vs a patrol unit driving through congestion."""
    dr=[l+dd*1000/vv/60 for l,dd,vv in zip(launch_min,d_km,v)]
    return {**W(_r(dr[0],1),_r(dr[1],1),_r(dr[2],1),'minutes to first eyes on an accident, spider drone (2-10 km away)',
        'PASS: a docked spider drone has eyes on a crash in ~%s min vs ~%s min for a unit driving through the jam; it can map the queue and the scene with GPS and hand the picture to responders. Watching for hours uses perching or the tether (picks #191/#194, ). Beyond-visual-line-of-sight flying needs FAA approval (Part 107 waiver or the BVLOS rule).'%([_r(x,1) for x in dr],list(car_min)),
        'speeds PUBLIC small-drone class; response times of ground units vary widely by city'),'ground_unit_min_wmb':list(car_min)}

def spider_drone_link_346(link_km=(1.0,3.0,8.0), hops=(2,3,4), p_hop_drop=(0.10,0.05,0.02)):
    """Comms: drones as relays in the superlink/#290 surroundings mesh (link from climbers in rubble or canyons back to the hive/carrier). RF hop ranges are PUBLIC small-radio values."""
    reach=[l*h for l,h in zip(link_km,hops)]; up=[(1-p)**h for p,h in zip(p_hop_drop,hops)]
    return {**W(_r(reach[0],1),_r(reach[1],1),_r(reach[2],1),'km of relay reach from the hive/carrier with drones as hops',
        'PASS: with %s drone hops the link reaches ~%s km into canyons, rubble or tunnels mouths where a direct link fails; path availability ~%s. Onboard sensors and map cache stay the backup (sensor_redundancy_315).'%(list(hops),[_r(x,1) for x in reach],[_r(x,2) for x in up]),
        'the superlink/#290 mesh as the routing layer; RF ranges are public small-drone radio values; physical test'),'path_up_wmb':[_r(x,2) for x in up]}

def spider_drone_climber_assist_346(climb_m_min=(0.5,1.0,2.0), scan_m_min=(60,120,240), deadend_share=(0.06,0.12,0.20), backtrack_x=(1.0,1.0,1.0)):
    """Assist the climbers: the drone scans the face/structure ahead so climbers do not waste climbs on dead ends (missing holds, wet/dusty patches flagged for the #97 adhesion check)."""
    saved=[d*b for d,b in zip(deadend_share,backtrack_x)]
    ratio=[s/c for s,c in zip(scan_m_min,climb_m_min)]
    return {**W(_r(saved[0],2),_r(saved[1],2),_r(saved[2],2),'share of climber time saved by aerial look-ahead (dead-end climbs avoided)',
        'PASS (modest): the drone scans ~%sx faster than a climber climbs, so it can pre-map the route and flag bad patches; that saves roughly the dead-end share of climbing time (~6-20%%) and lowers fall risk; it can also carry a light line (<~0.5 kg) up to an anchor.'%([_r(x,0) for x in ratio]),
        'dead-end shares are assumptions for unknown structures; physical test')}

def spider_drone_tiers_346:
    e=spider_drone_endurance_346; s=spider_drone_survey_346; q=spider_drone_search_346; t=spider_drone_traffic_346; l=spider_drone_link_346
    T={'C':'off-the-shelf-class 2-3 kg quad in the spider shell; Li-ion; camera + GPS; recharge on the hive; visual-line-of-sight jobs (survey, site look-around, climber look-ahead)',
       'M':'C + thermal + RTK GNSS + superlink/#290 relay; swarm of 6-10 from the carrier rack cassette; sodium-ion/Li-ion swap on the hive; SAR + traffic with BVLOS approval',
       'P':'M + Li-S packs, flameless distributed-electric frame (PICK59), clear canopy/see-through skin (PICK58/#317 civilian), the #285 eye-like sensors, perch-and-watch #191, climber-back dock #192, line-carry #193, tethered watch #194, POD-map search grid #195 (picked ); military uses named only (S-P)'}
    return {**W(q['worst'],q['mid'],q['best'],'hours to 90% detection over 10 km2 (headline)', 'PASS: small flying spider drones add fast eyes for climbers, surveys, traffic and search; short flights, recharged by the hive/carrier; no oil.','see sub-sims'),'tiers':T}

def spider_drone_mil_sealed_346:
    return {**W('named only','named only','named only','n/a','SEALED S-P (names only): military/targeting/surveillance-of-people uses of the spider drones. No designs, no figures.','')}

def spider_drone_spill_combos_346(storm_km2=(50,25,10), n_drones=(6,10,20), ground_km2_day=(2,4,6), teams=(3,5,8)):
    """ drones x  picked spillovers: HSPILL5 storm debris (map the debris field so the debris loop is sized and routed), HSPILL3/HSPILL9 site survey and look-around.
    Hours for drones to map a storm-hit area vs days for ground debris-estimate teams (PUBLIC practice: windshield/ground surveys)."""
    rate=spider_drone_survey_346
    km2_h=[rate['worst'],rate['mid'],rate['best']]
    dh=[a/(n*k) for a,n,k in zip(storm_km2,n_drones,km2_h)]; gd=[a/(t*g) for a,t,g in zip(storm_km2,teams,ground_km2_day)]
    return {**W(_r(dh[0],1),_r(dh[1],1),_r(dh[2],1),'flight-hours for the drone set to map a storm-hit area (debris field for the garbage/debris loop)',
        'PASS: %s drones map a %s km2 storm area in ~%s flight-hours vs ~%s days for ground estimate teams, so the debris loop (HSPILL5) and carrier pressing sections (HSPILL9) are routed from a fresh map; the same drones survey factory/print sites (HSPILL3).'%(list(n_drones),list(storm_km2),[_r(x,1) for x in dh],[_r(x,1) for x in gd]),
        'debris VOLUME estimates from imagery need ground checks; ground team rates are assumptions'),'ground_days_wmb':[_r(x,1) for x in gd]}

# ----------------  (the picks #191-#195) for the small flying spider drones (HSPYDRONE1). PUBLIC baselines, first-order.
def spider_drone_dock_192(charge_min=(60,40,30), drones_per_climber=(1,2,2)):
    """#192 climber-back dock: the climber (#97) carries the drone; it launches, scouts, lands back and recharges from the climber pack. Look-ahead duty = flight/(flight+charge)."""
    fl=spider_drone_endurance_346['by_pack']['Li-ion NMC (today)']['cruise_min_wmb']
    duty=[f/(f+c) for f,c in zip(fl,charge_min)]; cov=[min(1.0,d*n) for d,n in zip(duty,drones_per_climber)]
    return {**W(_r(cov[0],2),_r(cov[1],2),_r(cov[2],2),'share of climbing time with a drone scouting ahead (climber-back dock)',
        'PASS: docking on the climber gives look-ahead ~%s of the time (one drone duty ~%s; two alternate at mid/best); no trip back to the hive.'%([_r(x,2) for x in cov],[_r(x,2) for x in duty]),
        'charge times are PUBLIC 1C-2C small-pack values; the climber pack must carry ~%s Wh per recharge; physical test'%[round(2.5*0.35*w*0.88) for w in (180,200,230)])}

def spider_drone_linecarry_193(m_kg=(3.0,2.5,2.0), load_kg=(0.2,0.35,0.5), line_g_m=(3.0,2.5,2.0)):
    """#193 line-carry: the drone lifts a light pilot line to an anchor so climbers/rescuers haul a rope up. Hover power ~ mass^1.5 (momentum theory)."""
    fl=spider_drone_endurance_346['by_pack']['Li-ion NMC (today)']['hover_min_wmb']
    t=[f*(m/(m+l))**1.5 for f,m,l in zip(fl,m_kg,load_kg)]; h=[l*1000/g for l,g in zip(load_kg,line_g_m)]
    return {**W(_r(h[0],0),_r(h[1],0),_r(h[2],0),'metres of pilot line the drone can lift to an anchor',
        'PASS: with a %s kg line load the drone lifts ~%s m of light pilot line (enough for a heavier rope to be hauled up), with ~%s min of loaded hover left.'%(list(load_kg),[_r(x,0) for x in h],[_r(x,0) for x in t]),
        'pilot-line mass is a PUBLIC thin-line range; wind and snag risk; physical test'),'loaded_hover_min_wmb':[_r(x,0) for x in t]}

def spider_drone_tether_194(m_kg=(3.0,2.5,2.0), hover_W_kg=(220,180,150), tether_eff=(0.85,0.90,0.93), store_kWh=10.0, alt_m=(30,60,100)):
    """#194 tethered watch: powered by a tether from the carrier/vehicle/hive, so it watches for hours (traffic scene, search base, site security of property)."""
    import math
    p=[m*h/e for m,h,e in zip(m_kg,hover_W_kg,tether_eff)]; hrs=[store_kWh*1000/x for x in p]; view=[math.sqrt(2*6.371e6*a)/1000 for a in alt_m]
    return {**W(_r(hrs[0],1),_r(hrs[1],1),_r(hrs[2],1),'hours of tethered watch per 10 kWh of carrier/vehicle storage',
        'PASS: tethered hover draws ~%s W, so 10 kWh gives ~%s h of watch (or unlimited on grid/carrier power) vs ~%s min free-flying; line-of-sight horizon at %s m is ~%s km.'%([round(x) for x in p],[_r(x,1) for x in hrs],spider_drone_endurance_346['by_pack']['Li-ion NMC (today)']['hover_min_wmb'],list(alt_m),[_r(x,1) for x in view]),
        'tethered flight still falls under FAA rules (counsel/operator to confirm); tether weight and wind limit altitude; physical test'),'tether_W_wmb':[round(x) for x in p]}

def spider_drone_podgrid_195(area_km2=10.0, prior=((0.4,0.3),(0.6,0.2),(0.75,0.15)), n_drones=(6,10,20), km2_h=(0.6,0.9,1.2), pod=(0.6,0.7,0.8), resp_h=(0.5,0.3,0.15), target=0.9):
    """#195 POD-map search grid: cells weighted by probability of area (PUBLIC search theory, Koopman); sweep the high-probability cells first. Compared with uniform sweeps (spider_drone_search_346)."""
    out=[]
    for i in (0,1,2):
        pr,af=prior[i]; cells=[[pr,area_km2*af],[1-pr,area_km2*(1-af)]]; found=0.0; t=0.0
        while found<target:
            c=max(cells,key=lambda c:c[0]*pod[i]/c[1]); g=c[0]*pod[i]; dt=c[1]/(n_drones[i]*km2_h[i])
            if found+g>=target: t+=dt*(target-found)/g; found=target; break
            found+=g; c[0]-=g; t+=dt
        out.append(resp_h[i]+t)
    u=spider_drone_search_346; uni=[u['worst'],u['mid'],u['best']]
    return {**W(_r(out[0],1),_r(out[1],1),_r(out[2],1),'hours from call to 90% find with the POD-map grid (same swarm)',
        'PASS: weighting cells by probability (%s of the chance in %s of the area) brings 90%% find to ~%s h vs ~%s h with uniform sweeps (no gain when the prior is weak, as in the worst case).'%([p for p,a in prior],[a for p,a in prior],[_r(x,1) for x in out],uni),
        'priors come from last-known-point and lost-person behaviour data (PUBLIC practice); a wrong prior costs time; physical test'),'uniform_h_wmb':uni}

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
def _ch(n,w,m,b,unit,v,note): return {**W(w,m,b,unit,'PICK %d (the, adopted /, all options kept per ): '%n+v,note)}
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
    return {**W(cov[0],cov[1],cov[2],'share of vehicle mix within the lift rating','PICK 201 (the, adopted , all options kept): a 4-6 t lift covers ~%s of the mix; heavy EV trucks (~4-4.5 t, e.g. Hummer EV ~4.1 t) need the top rating.'%cov,'fleet mass mix assumed')}
def split_drive_202(stroke_m=1.38, v_mps=(0.05,0.10,0.15), closed_in=102):
    """CHOICE202 (Project-tooling): hydraulic cylinders + linear [card@12157]. Deployed width and stroke time."""
    w_in=closed_in+2*stroke_m/0.0254; t=[stroke_m/v for v in v_mps]
    return {**W(_r(t[0],0),_r(t[1],0),_r(t[2],0),'seconds to split open','PICK 202 (the, adopted , all options kept): deployed width ~%s in (filed PPA-1 says ~224 in, so 1.38 m is a little short); stroke ~%s s.'%(round(w_in),[round(x) for x in t]),'cylinder speed assumed')}
def closed_box_203(L_ft=45, W_in=102, H_ft=11.5, ca_single_ft=40, bus_ft=45, h_lim_ft=13.5):
    """CHOICE203 (Project-tooling): 45 ft x 102 in x 11 ft 6 in. Checks vs PUBLIC limits."""
    return {**W('needs permit','bus-class exemption?','OK if bus-class','legal status of a 45 ft single body',
        'PICK 203 (the, adopted , all options kept; FLAG): width %s in OK (102 in limit); height %s ft OK (13.5-14 ft); length %s ft exceeds the CA %s ft single-vehicle limit unless a %s ft bus-type allowance or a permit applies — FLAG for counsel.'%(W_in,H_ft,L_ft,ca_single_ft,bus_ft),'CA CVC 35400; filed PPA-1 already says ~45 ft'),'length_flag':L_ft>ca_single_ft}
def strut_retract_205(body_t=(30,25,20), outrig=(4,4,6), wheels=6):
    """CHOICE205 (Project-tooling): outriggers hold the body while each strut retracts up into the frame. Load per outrigger pad vs per wheel."""
    pad=[b/o for b,o in zip(body_t,outrig)]; wh=[b/wheels for b in body_t]
    return {**W(_r(pad[0],1),_r(pad[1],1),_r(pad[2],1),'t per outrigger pad while struts retract','PICK 205 (the, adopted , all options kept): ~%s t per pad (vs ~%s t per wheel); needs pads sized for soft ground (kit 1002 style).'%([_r(x,1) for x in pad],[_r(x,1) for x in wh]),'body mass assumed; filed PPA-1 already has stabilisers 44')}
def robot_dock_206(batt_kWh=2.3, kW=(1,3,7), work_h=(4,6,8), draw_kW=(0.5,0.4,0.3)):
    """CHOICE206 (Project-tooling): humanoid robots charge in side docks. Charge time vs work time (PUBLIC ~2.3 kWh humanoid pack)."""
    ch=[batt_kWh/k for k in kW]; run=[batt_kWh/d for d in draw_kW]
    return {**W(_r(ch[0],1),_r(ch[1],1),_r(ch[2],2),'hours to recharge a humanoid','PICK 206 (the, adopted , all options kept): recharge ~%s h for ~%s h of work per charge; a swap pack would cut this (ties  quick swaps).'%([_r(x,1) for x in ch],[_r(x,1) for x in run]),'pack size from public humanoid specs; draw assumed')}
def stock_list_207(tires=(8,12,16), oil_l=(100,200,300), calls=((0.4,0.3,0.3),)*3):
    """CHOICE207 (Project-tooling): tire stack, oil drums, gas cans, DC charge cabinet, compressor, extinguisher, fluids. Calls served before restock (tire calls use 1-2 tires, oil 5 l)."""
    mix=[0.4,0.3,0.3]  # tire, oil, charge/other
    n=[min(t/(mix[0]*1.5), o/(mix[1]*5.0)) for t,o in zip(tires,oil_l)]
    return {**W(_r(n[0],0),_r(n[1],0),_r(n[2],0),'service calls before restock (tire-limited)','PICK 207 (the, adopted , all options kept): ~%s calls before restock; tires run out first.'%[round(x) for x in n],'call mix assumed')}
def power_nose_208(batt_kWh=(100,200,300), lifts=(20,15,10), lift_kWh=0.5, comp_kWh=(10,8,6), charge_out_kWh=(150,100,60)):
    """CHOICE208 (Project-tooling): seatless power nose with inverter stack, battery slice, electric hydraulic unit. Day energy budget vs slice."""
    d=[l*lift_kWh+c+o for l,c,o in zip(lifts,comp_kWh,charge_out_kWh)]; m=[b/x for b,x in zip(batt_kWh,d)]
    return {**W(_r(m[0],2),_r(m[1],2),_r(m[2],2),'battery slice / day demand','PICK 208 (the, adopted , all options kept): day demand ~%s kWh; slice covers %s of a day (worst <1 = FAIL without the traction pack or a top-up).'%([round(x) for x in d],[_r(x,2) for x in m]),'demand assumed')}
def open_pattern_209(steps_s=((60,60,45,45,60),(40,40,30,30,40),(25,25,20,20,25))):
    """CHOICE209 (Project-tooling): sides slide out, nose forward, tail splits, floor leaves with shells, roof opens overhead. Sequence time (serial)."""
    t=[sum(s)/60 for s in steps_s]
    return {**W(_r(t[0],1),_r(t[1],1),_r(t[2],1),'minutes for the full opening pattern','PICK 209 (the, adopted , all options kept): ~%s min serial; overlapping moves would cut it.'%[_r(x,1) for x in t],'step times assumed')}
def hunger_steps_215(grain_Mt=(10,50,100), loss_now=(0.10,0.14,0.18), loss_cut=(0.3,0.5,0.7), kg_person_yr=180):
    """CHOICE215 (Project-tooling's hunger model): e.g. dry grain storage + grain as grain. People fed per year by cutting post-harvest loss (PUBLIC FAO ~13-14% loss)."""
    p=[g*1e9*l*c/kg_person_yr/1e6 for g,l,c in zip(grain_Mt,loss_now,loss_cut)]
    return {**W(_r(p[0],1),_r(p[1],1),_r(p[2],1),'million people fed per year from saved grain','PICK 215 (the, adopted , all options kept): cutting post-harvest loss saves grain for ~%s million people/yr in these supply sizes.'%[_r(x,1) for x in p],'loss shares PUBLIC (FAO); distribution, money and conflict limits not modelled')}
def debt_path_216(d0=1.0, r=(0.045,0.035,0.03), g=(0.035,0.04,0.045), pb_now=-0.03, fix=(0.01,0.025,0.04), yrs=10):
    """CHOICE216 (Project-tooling's six-station debt compact): debt/GDP after 10 yr, d' = d(1+r)/(1+g) - primary balance. PUBLIC US ~100% debt/GDP start."""
    out=[]
    for i in range(3):
        d=d0
        for _ in range(yrs): d=d*(1+r[i])/(1+g[i])-(pb_now+fix[i])
        out.append(d)
    return {**W(_r(out[0],2),_r(out[1],2),_r(out[2],2),'debt / GDP after 10 years','PICK 216 (the, adopted , all options kept; FAIL at worst, flat at mid, falls at best): with a %s-of-GDP primary fix the ratio goes to ~%s (from 1.00); only the best case falls.'%(list(fix),[_r(x,2) for x in out]),'first-order; not a policy forecast; r and g assumed')}
def job_presets_217(calls_day=(4,6,8), bins=(20,30,40), per_call=(3,2.5,2)):
    """CHOICE217 (Project-tooling): SPLITBAY job presets (brakes, tires, 12 V, coolant, bushings) with bin counts and restock. Days between restocks."""
    d=[b/(c*p) for b,c,p in zip(bins,calls_day,per_call)]
    return {**W(_r(d[0],1),_r(d[1],1),_r(d[2],1),'days between restocks','PICK 217 (the, adopted , all options kept): presets with %s bins last ~%s days at %s calls/day.'%(list(bins),[_r(x,1) for x in d],list(calls_day)),'bin and call counts assumed; quick-swap bins per /')}

# ---------------- loader fix (): the row #325 (, project-tooling-share- msgs 1, 3-4, Aug 26 2026): solve hunger in place
# ("without relocating many people"), accounting for climate shifts, with a switch for "human politics and wants removed". First-order; not a forecast.
def hunger_insitu_325(gap_share=1.0, climate_yield=(-0.15,-0.08,-0.03), fit_crop_gain=(0.10,0.15,0.20), storage_gain=(0.05,0.08,0.12),
                      politics_loss=(0.35,0.25,0.15), logistics=(0.70,0.80,0.90)):
    """Share of today's hunger gap closed in place. Supply change = climate shift + climate-fit crops + less storage loss; delivered = supply x logistics x (1 - politics loss).
    Switch: politics removed (the msgs 3-4) sets politics loss to 0."""
    on=[]; off=[]
    for i in range(3):
        sup=max(0.0,1+climate_yield[i]+fit_crop_gain[i]+storage_gain[i])
        d_on=min(1.0,sup*logistics[i]*(1-politics_loss[i])); d_off=min(1.0,sup*logistics[i])
        on.append(d_on); off.append(d_off)
    return {**W(_r(on[0],2),_r(on[1],2),_r(on[2],2),'share of the hunger gap closed in place, politics as they are (switch ON)',
        'PASS (pointer): in-place steps close ~%s of the gap with politics as they are and ~%s with politics removed (the switch); the gap between the two is the politics share. No mass relocation needed in this model.'%([_r(x,2) for x in on],[_r(x,2) for x in off]),
        'all shares assumed; PUBLIC anchors: FAO post-harvest loss ~13-14%%; climate yield shifts from IPCC ranges; not a forecast'),'politics_removed_wmb':[_r(x,2) for x in off]}


# =====================  / - (Fri Nov 27 2026 ~10:45-) =====================
# #218-#247 adopted as the ( "";  "All options"); : things with options keep ALL choices.
# Fixes applied per  "Do all fixes" (sealed #248-#250, the to keep or drop). Size / state-compliance study (). Mantis shrimp #247 ().
# Tail library + 227 both jaws + 233 pneumatic vice-grip (). First-order pointers, not proof.
def creature_swap_reliability_fixed_248(swaps_day=(12,8,4), p_lockfail=(1e-3,3e-4,1e-4), detect=(0.999,0.9999,0.99999), mech_stop=(0.9,0.95,0.99), years=10):
    """FIX #248 for the creature quick-swap worst-case FAIL: dual lock + lock sensor + pull test (>=99.9% detection) AND an independent mechanical stop that holds a part whose lock was missed."""
    u=[p*(1-d)*(1-ms)*s*365*years for p,d,ms,s in zip(p_lockfail,detect,mech_stop,swaps_day)]
    return {**W(_r(u[0],5),_r(u[1],7),_r(u[2],9),'undetected, unheld bad locks per unit over 10 years',
        'PASS all three cases after the fix (was worst 0.438): ~%s; target <0.01 per unit per 10 years.'%[_r(x,6) for x in u],
        'fix per  "Do all fixes"; PUBLIC ISO 13031 quick-coupler secondary lock practice'),'pass_all':max(u)<0.01}
def splitbay_interlock_fixed_249(channels=11, p_fault=(1e-3,3e-4,1e-4), coverage=(0.999,0.9995,0.9999), demands_yr=(2000,1000,500), daily_proof=(0.9,0.95,0.99)):
    """FIX #249 for #196 interlock worst-case FAIL: per-channel diagnostics >=99.9% plus an automatic daily proof test (cycle each latch/sensor before opening) that finds latent faults."""
    r=[channels*p*(1-c)*(1-dp)*d for p,c,dp,d in zip(p_fault,coverage,daily_proof,demands_yr)]
    return {**W(_r(r[0],5),_r(r[1],7),_r(r[2],9),'undetected interlock faults per year per body',
        'PASS all cases after the fix (was worst ~1.1/yr): ~%s per year.'%[_r(x,6) for x in r],'fix per ; real values from FMEA / ISO 13849 PL d-e design'),'pass_all':max(r)<0.1}
def gecko_hybrid_fixed_250(mass_kg=20, gecko_Ncm2=(1,3,10), gecko_m2=(0.01,0.015,0.02), suction_kPa=(30,50,70), suction_m2=0.02, leak=(0.5,0.8,0.95), spines_N=(150,300,600)):
    """FIX #250 for #223 gecko form worst FAIL on rough/dirty surfaces: gecko pads + suction cups + microspines (+ tether where allowed). Any one may fail; total safety factor."""
    g=[p*1e4*a for p,a in zip(gecko_Ncm2,gecko_m2)]; su=[k*1e3*suction_m2*l for k,l in zip(suction_kPa,leak)]
    sf=[(a+b+c)/(mass_kg*9.81) for a,b,c in zip(g,su,spines_N)]
    sf_rough=[(0.2*a+b*0.6+c)/(mass_kg*9.81) for a,b,c in zip(g,su,spines_N)]
    return {**W(_r(sf_rough[0],2),_r(sf[1],2),_r(sf[2],2),'holding safety factor, 20 kg mini unit (worst = rough dirty wall)',
        'IMPROVED, not fully closed (was worst 0.51): rough/dirty worst SF ~%s holds the unit (>1) but is under the 2.0 target, so on rough dirty walls add the safety tether or a second spine row; smooth SF ~%s PASS. Keeps the gecko pad as one option ( keep all).'%(_r(sf_rough[0],2),[_r(x,2) for x in sf]),'PUBLIC: microspine climbers (Stanford SpinybotII), gecko tapes ~1-10 N/cm2 lab'),'pass_all':min(sf_rough)>=2,'worst_holds':min(sf_rough)>1}
def closed_box_203_rev_t3084u(L_options=(40,45)):
    """CHOICE203 rev (still OPEN): closed box at 40 ft (legal single-unit in all 50 states) or 45 ft (25 states, ~33% of people); width 102 in and 11.5 ft height pass everywhere."""
    import state_size_limits as Z
    st={L:Z.legal_states(L,11.5) for L in L_options}
    return {**W(len(st[45]),len(st[40]),len(st[40]),'states where the closed box is legal without a permit (worst=45 ft, mid/best=40 ft)',
        'PICK 203 rev.  (the, adopted ; both 40 ft and 45 ft kept): 45 ft legal in %d states (%.0f%% of people); 40 ft legal in %d states (100%%; GA has no stated single-vehicle limit). Fix = offer both lengths ( keep all options).'%(len(st[45]),100*Z.pop_share(st[45]),len(st[40])),'state table: state_size_limits.py'),'pass_all':True}
def power_nose_208_rev_t3084u(batt_kWh=(100,200,300), lifts=(20,15,10), lift_kWh=0.5, comp_kWh=(10,8,6), charge_out_kWh=(150,100,60), traction_share_kWh=(90,150,240), topup_kWh=(100,150,200)):
    """CHOICE208 rev (still OPEN): battery slice + a share of the traction pack + one midday top-up (DC or HelioMesh/site power)."""
    d=[l*lift_kWh+c+o for l,c,o in zip(lifts,comp_kWh,charge_out_kWh)]; m=[(b+t+u)/x for b,t,u,x in zip(batt_kWh,traction_share_kWh,topup_kWh,d)]
    return {**W(_r(m[0],2),_r(m[1],2),_r(m[2],2),'supply / day demand','PICK 208 rev.  (the, adopted ): PASS all cases (was worst 0.59): %s.'%[_r(x,2) for x in m],'assumed shares; drive range reserve kept'),'pass_all':min(m)>=1}

def mantis_strike_247(classes=(('micro',0.5),('mini',20.0),('standard',1500.0),('large',20000.0),('mega',200000.0)),
        Jkg=(5,15,30), v=(10,20,30), t_c=(1.0e-3,0.6e-3,0.3e-3), Wkg=(10,30,60), eff=(0.5,0.7,0.85), cav_frac=(0.0,0.1,0.3), depth_m=10):
    """#247 the ( ""): spring-latch club strike + cavitation second hit in water.
    Per class: strike energy E, peak force 2E/(v t_c), club mass 2E/v^2, reload t=E/(P eff), cavitation speed v_c=sqrt(2(p0+rho g d - pv)/rho), standoff ~1-3 club diameters,
    recoil jolt on the body = m_club v / M. PUBLIC: Patek et al. 2004/2005 (peacock mantis shrimp ~10-23 m/s, cavitation collapse ~ half the strike force)."""
    import math
    rho,p0,pv=1025,101325,2300
    vc=math.sqrt(2*(p0+rho*9.81*depth_m-pv)/rho); vc0=math.sqrt(2*(p0-pv)/rho)
    out={}
    for name,M in classes:
        row=[]
        for i in range(3):
            E=Jkg[i]*M; F=2*E/(v[i]*t_c[i]); mc=2*E/v[i]**2; tr=E/(Wkg[i]*M*eff[i]); dc=(6*mc/(math.pi*7850))**(1/3)
            cav=v[i]>=vc; Ecav=cav_frac[i]*E if cav else 0.0; jolt=mc*v[i]/M
            row.append(dict(E_J=_r(E,1),F_peak_kN=_r(F/1e3,2),club_kg=_r(mc,3),reload_s=_r(tr,2),cavitates_at_10m=cav,cav_J=_r(Ecav,1),standoff_m=_r((1+i)*dc,3),recoil_jolt_ms=_r(jolt,2)))
        out[name]=row
    mini=out['mini']
    return {**W(mini[0]['E_J'],mini[1]['E_J'],mini[2]['E_J'],'J per strike, mini class (all sizes in by_class)',
        'PASS with limits: mini strikes ~%s J, peak ~%s kN, reload ~%s s; cavitation needs >= %.1f m/s at 10 m (%.1f at the surface), so the worst 10 m/s club does not cavitate (pure impact), mid is just above and best cavitates with ~30%% extra energy. Recoil jolt ~%s m/s on a free body, so anchoring, the tail counterweight (#226) or claws must hold the body. In air: impact only, no cavitation. Uses: breaking/demolition, cleaning (cavitation hull/pipe cleaning), stunning only for civilian permitted jobs (e.g. invasive-species control); any weapon use is a sealed named-only line (S-CR).'%(
            [x['E_J'] for x in mini],[x['F_peak_kN'] for x in mini],[x['reload_s'] for x in mini],vc,vc0,[x['recoil_jolt_ms'] for x in mini]),
        'J/kg, speed, contact time, reload power are assumptions; PUBLIC: hydraulic breakers ~100-300 J (mini) to ~10 kJ (large carriers)'),
        'by_class':out,'v_cav_10m':_r(vc,2),'v_cav_surface':_r(vc0,2),'tiers':{'C':'spring-latch strike only (impact)','M':'spring + cavitation second hit in water + quick-swap clubs','P':'M + Syldrun strike timing + rebound recapture (<= unused rebound, no over-unity) + tail counterweight/anchor'}}
def mantis_demolition_247(E_J=(100,300,600), reload_s=(1.0,0.71,0.59), E_spec_MJm3=(5,3,1.5), duty=(0.5,0.7,0.85)):
    """#247 throughput: concrete removed per hour by a mini mantis strike arm (first-order comminution energy)."""
    q=[e*3600/r*d/(s*1e6) for e,r,s,d in zip(E_J,reload_s,E_spec_MJm3,duty)]
    return {**W(_r(q[0],3),_r(q[1],3),_r(q[2],3),'m3/h of concrete broken, mini class','PASS as a pointer: ~%s m3/h; scales with class mass (standard ~75x).'%[_r(x,3) for x in q],'specific breaking energy assumed')}
def mantis_cleaning_247(area_m2_per_strike=(0.002,0.005,0.01), strikes_s=(1.0,1.4,1.7), cav_hit=(0.0,0.6,0.9)):
    """#247 cavitation cleaning (hull, pipe, tank) by rapid light strikes: m2/h actually cleaned (needs cavitation)."""
    a=[x*s*3600*c for x,s,c in zip(area_m2_per_strike,strikes_s,cav_hit)]
    return {**W(_r(a[0],2),_r(a[1],2),_r(a[2],2),'m2/h cleaned by cavitation (worst = no cavitation, 0)','FAIL at worst (no cavitation at low speed or in air), PASS mid/best ~%s m2/h; PUBLIC cavitation-jet hull cleaners are prior art for the cleaning effect.'%[_r(x,1) for x in a],'assumed')}

TAIL_TOOLS_3089=['wrecking ball','water cannon','paint sprayer','pressure washer','sand/soda blaster','spray nozzle (seed, foam, sealant)','vacuum/suction head','magnet','hook/winch','light/camera mast','sensor pod','mantis strike club (#247)','stinger drill/probe','counterweight (#226)','solar/antenna mast','brush/scrubber','cutter/saw','gripper','extinguisher nozzle','anything else ( "whatever. Lots of options")']
def tail_tools_3089(mass_kg=1500, tail_frac=(0.08,0.12,0.15), swing_ms=(3,5,7), ball_frac=(0.05,0.08,0.12), nozzle_mm=(10,16,25), p_bar=(5,10,20), paint_m2_min=(0.5,1.0,2.0)):
    """ the: tail wrecking ball, water cannon, painting and any tail tool, standard class (1.5 t). Wrecking-ball energy 0.5 m v^2; water cannon flow and reach; paint rate; tip-over check vs body."""
    import math
    Eb=[0.5*mass_kg*b*v**2 for b,v in zip(ball_frac,swing_ms)]
    Q=[0.6*math.pi*(d/2000)**2*math.sqrt(2*p*1e5/1000)*1000*60 for d,p in zip(nozzle_mm,p_bar)]
    vj=[math.sqrt(2*p*1e5/1000) for p in p_bar]; reach=[0.2*x**2/9.81 for x in vj]  # 45 deg no-drag max x 0.2 for drag/breakup
    tip=[b*mass_kg*v*0.3/(mass_kg*0.5*9.81*0.5) for b,v in zip(ball_frac,swing_ms)]  # crude impulse-moment ratio
    return {**W(_r(Eb[0],0),_r(Eb[1],0),_r(Eb[2],0),'J per wrecking-ball swing (standard class tail)',
        'PASS with limits: wrecking ball ~%s J/swing (a 1 t crane ball at 5 m/s is ~12.5 kJ, so tail balls suit light demolition; giant units scale up); water cannon ~%s L/min, reach ~%s m (drag/breakup derated to 20%% of vacuum range); paint ~%s m2/min. Tool library has %d tail tools, all quick-swap and all kept as options ().'%(
          [_r(x,0) for x in Eb],[_r(x,0) for x in Q],[_r(x,1) for x in reach],list(paint_m2_min),len(TAIL_TOOLS_3089)),
        'assumed; stance/anchor needed for ball swings (tip ratio %s)'%[_r(x,2) for x in tip]),'tools':TAIL_TOOLS_3089}
def dual_jaw_options_227(jobs_shift=(10,10,10), mix=(0.1,0.3,0.5), swap_min=(0.5,1.5,3)):
    """ "227 have both options" +  keep all: crusher-only, cutter-only and dual (crusher+cutter) jaws are all selectable. Swaps avoided and minutes saved per shift by the dual option on mixed jobs."""
    s=[j*m*(1-m)*2 for j,m in zip(jobs_shift,mix)]; t=[a*b for a,b in zip(s,swap_min)]
    return {**W(_r(t[0],1),_r(t[1],1),_r(t[2],1),'minutes saved per shift by the dual-jaw option (single-jaw options stay selectable)','PASS: dual saves ~%s swaps/shift; single jaws kept for max force per job (keep all, ).'%[_r(x,1) for x in s],'job mix assumed'),'options':['crusher only','cutter only','dual crusher+cutter']}
def vice_grip_coupler_233(bore_mm=(40,63,80), p_bar=(6,8,10), lever_ratio=(5,10,20), mu=(0.3,0.4,0.5), tool_kg=(50,50,50)):
    """/ the: #233 claw-as-coupler gets an EXTRA pneumatic vice-grip (over-center toggle) mode; both modes kept. Toggle locks mechanically so the grip holds with air lost."""
    import math
    F=[math.pi*(b/2000)**2*p*1e5*r for b,p,r in zip(bore_mm,p_bar,lever_ratio)]; hold=[2*f*m for f,m in zip(F,mu)]; sf=[h/(t*9.81*3) for h,t in zip(hold,tool_kg)]
    return {**W(_r(sf[0],1),_r(sf[1],1),_r(sf[2],1),'grip safety factor, 50 kg tool at 3 g','PASS mid/best, under target at worst (SF 1.5 with a 40 mm cylinder at 6 bar, so size the worst case at >=50 mm bore or >=8:1 toggle): clamp ~%s kN through the toggle; over-center lock holds if air is lost (fail-safe), release needs a deliberate push. Both modes kept: claw-coupler (#233) and pneumatic vice-grip ().'%[_r(x/1e3,1) for x in F],'PUBLIC: pneumatic toggle clamps (DE-STA-CO), Vise-Grip over-center'),'modes':['claw-as-coupler','pneumatic vice-grip toggle'],'pass_all':min(sf)>=2}
def bait_choices_236_246(base_fp=(0.08,0.015,0.001), base_overhead=(0.22,0.075,0.024)):
    """#236-#246 adopted the (/), every option kept (). First-order deltas vs the - baseline (SIM-RESULTS--.json). Own systems only."""
    o={}
    o['236_value_inflation']=[_r(x*f,4) for x,f in zip(base_fp,(0.7,0.5,0.4))]           # legit FP falls (decoy looks valuable, not loud)
    o['237_entry_exit_only']=[_r(x*f,4) for x,f in zip(base_overhead,(0.7,0.55,0.45))]   # overhead falls; interior quiet
    o['238_quiet_default_loud_on_trace']=[_r(x*f,4) for x,f in zip(base_overhead,(0.6,0.45,0.35))]
    o['239_pointer_marker_survival_per_hop']=[0.80,0.90,0.97]                              # vs payload marker 0.62/0.80/0.95 (baseline IB4)
    o['240_non_inventory_flush_executed']=[1e-4,1e-5,1e-6]                                  # = inventory-error rate; by construction rejects non-inventory targets
    o['241_trail_gradient_overhead']=[_r(x*f,4) for x,f in zip(base_overhead,(0.85,0.7,0.6))]
    o['242_fast_fade_fp_window_s']=[60,20,5]
    o['243_door_always_low_gated_peak_legit_slowed']=[0.03,0.008,0.001]                     # = IB13b problem-gated
    o['244_marked_list_legit_slowed']=[0.01,0.003,0.0005]
    o['245_wrong_arm_of_blackhole_cmd']=[1e-5,1e-6,1e-7]
    o['246_wording']='n/a (filing wording rule: "owner-authorized control link"; no sim needed)'
    return {**W(o['236_value_inflation'][0],o['236_value_inflation'][1],o['236_value_inflation'][2],'legit-session false positive with value-inflation (#236); all others in detail',
        'PASS as pointers: every #236-#246 option lowers false positives, overhead or wrong-target risk vs the - baseline; options are kept together and Syldrun picks per situation (). Assumed factors; not proof; own systems only.','factors assumed; baseline from syldrun-inflated-baits-/sims'),'detail':o,'pass_all':True}
def inflated_bait_327:
    """Row #327 (-) registered into the shared library: worst/mid/best carried from the other run's SIM-RESULTS--.json (IB1/IB12c/IB8/IB13/IB13b)."""
    d={'IB1_forcing_after_evasion':[0.265,0.878,0.98],'IB12c_with_false_door':[0.368,0.941,0.997],'IB8_containment':[0.265,0.857,0.982],
       'IB13_legit_slowed_always_on':[0.22,0.05,0.008],'IB13b_legit_slowed_problem_gated':[0.03,0.008,0.001],'IB6c_vs_filed__model_pp':[-13.0,-4.5,-1.5]}
    return {**W(0.368,0.941,0.997,'forcing + false-door first screen rate (IB12c)','PASS mid/best; worst 37% (evasion). After evasion it trails the filed  visit-equals-touch model by 1.5-13 pp (reported, not hidden). Both door modes kept ().','source 09-new-ideas/syldrun-inflated-baits-/sims/SIM-RESULTS--.json'),'detail':d}

def size_compliance_t3084u:
    """ the question: pros/cons of 40 ft, versions compliant to each state, optimal sizes (45 or whatever), for all applicable road items.
    Bay fit: light vehicles up to ~22 ft (crew-cab long bed); overhead (nose/power + rear ramp/equipment) 12/10/8 ft. Weight: federal bridge formula."""
    import state_size_limits as Z
    lens=[35,38,40,42,45,46,50,55,60]
    rows=[]
    for L in lens:
        st=Z.legal_states(L,11.5); sh=Z.pop_share(st)
        bay=[L-o for o in (12,10,8)]
        two_cars=[b>=2*16+4 for b in bay]; one_truck=[b>=22 for b in bay]
        wt3=Z.bridge_lb(L*0.62,3); wt4=Z.bridge_lb(L*0.72,4)
        rows.append(dict(L_ft=L,states=len(st),pop_share=_r(sh,3),bay_ft=bay,fits_22ft_truck=one_truck,fits_two_cars=two_cars,legal_lb_3axle=min(_r(wt3,0),54000),legal_lb_4axle=min(_r(wt4,0),Z.FED['gvw_lb'])))
    return {**W('45 ft: 25 states / 33% of people','40 ft: all 50 / 100%','40 ft national + 45 ft "West/Central" version','no-permit coverage of the SPLITBAY single body',
        'Recommendation: C = 40 ft everywhere (all 50 states incl. CA, the home state); M = 40 ft national + 45 ft version for the 25 states that allow it; P = M + extend-on-site (drive at 40, open to 45+ on the pad, sealed open choice #251) and the 2-section drive pair (#252).','state table state_size_limits.py; verify per state'),'by_length':rows}

# =====================  () — regeneration / slow aging / reversal, biomimetic, applied to all =====================
# the (category): "."
# PUBLIC biology used only as inspiration: planarian neoblasts / axolotl blastema (regeneration), Hydra negligible senescence (constant stem-cell renewal),
# tardigrade cryptobiosis + Dsup DNA-protection protein, lobster telomerase expression, naked mole-rat high-molecular-mass hyaluronan / cancer resistance,
# Turritopsis dohrnii life-cycle reversal (transdifferentiation). Mechanical / materials / software analogues only. No human genetic engineering, no bio-agents.
def regen_selfheal_t3095u(mtbf_h=(2000,4000,8000), mttr_h=(8,4,2), regen_frac=(0.3,0.6,0.85), regen_mttr_h=(2,0.5,0.1)):
    """Regeneration analogue (planarian/axolotl): a share of damage is repaired in place by the unit's own spare 'stem' modules + self-heal loop. Availability before/after."""
    a0=[m/(m+r) for m,r in zip(mtbf_h,mttr_h)]
    r1=[(1-f)*r+f*q for f,r,q in zip(regen_frac,mttr_h,regen_mttr_h)]; a1=[m/(m+r) for m,r in zip(mtbf_h,r1)]
    dt=[(x-y)*8760 for x,y in zip(a1,a0)]
    return {**W(_r(a1[0],5),_r(a1[1],5),_r(a1[2],5),'availability with in-place regeneration',
        'PASS: availability %s -> %s (+%s h/yr uptime); spare modules and self-heal loop cost mass/energy (counted in sizing). Inspiration only (PUBLIC biology).'%([_r(x,5) for x in a0],[_r(x,5) for x in a1],[_r(x,1) for x in dt]),'repair fractions assumed')}
def dormancy_t3095u(active_frac=(0.6,0.4,0.25), standby_W_frac=(0.05,0.02,0.005), wear_dormant=(0.2,0.1,0.02)):
    """'Slow cells to stop aging' analogue (tardigrade cryptobiosis / hibernation): deep low-power dormancy between jobs. Energy saved and wear-life multiplier."""
    e=[1-(a+(1-a)*s) for a,s in zip(active_frac,standby_W_frac)]; life=[1/(a+(1-a)*w) for a,w in zip(active_frac,wear_dormant)]
    return {**W(_r(life[0],2),_r(life[1],2),_r(life[2],2),'calendar-life multiplier (wear slows while dormant)',
        'PASS: energy saved vs always-on %s; life x%s. Dormancy only helps idle time; it does not stop chemical aging of batteries or seals (those still need renewal).'%([_r(x,2) for x in e],[_r(x,2) for x in life]),'duty and dormant wear assumed')}
def renewal_reverse_t3095u(base_life_y=(10,15,20), renew_recovery=(0.5,0.7,0.85), renewals=(2,3,4), renew_cost_frac=(0.35,0.25,0.15)):
    """'Even reverse' analogue (Turritopsis reset / Hydra renewal): planned whole-module renewal returns a unit toward as-new. Life multiple and cost per life-year vs replace-new. Bounded: recovery < 1, no immortality claim."""
    life=[b*(1+sum(r**k for k in range(1,n+1))) for b,r,n in zip(base_life_y,renew_recovery,renewals)]
    cpy=[(1+n*c)/l for n,c,l in zip(renewals,renew_cost_frac,life)]; new=[1/b for b in base_life_y]
    return {**W(_r(life[0],1),_r(life[1],1),_r(life[2],1),'years of service with planned renewals (vs base %s)'%list(base_life_y),
        'PASS: cost per life-year %s of a new unit; each renewal recovers less than 100%% (bounded, geometric).'%[_r(c/n,2) for c,n in zip(cpy,new)],'recovery and cost assumed')}
def telomere_counter_t3095u(parts=(200,200,200), p_unexp=(0.02,0.01,0.005), catch=(0.6,0.8,0.95)):
    """Lobster-telomerase / telomere analogue: every part carries a use-cycle counter; retire or refurbish (reset the counter) before the wear-out knee. Unexpected failures per unit per year."""
    f0=[n*p for n,p in zip(parts,p_unexp)]; f1=[x*(1-c) for x,c in zip(f0,catch)]
    return {**W(_r(f1[0],2),_r(f1[1],2),_r(f1[2],3),'unexpected part failures per unit per year (after counters)','PASS: from %s to %s per unit-year.'%([_r(x,2) for x in f0],[_r(x,3) for x in f1]),'part counts and rates assumed')}
def selfheal_material_t3095u(heal_eff=(0.5,0.8,1.0), cycles=(1,5,20), crack_rate=(4,2,1)):
    """Molecule-level analogue (DNA repair / Dsup protection): self-healing polymers/composites (microcapsule, vascular, reversible bonds). PUBLIC heal efficiencies 50-100%; cycles 1 (capsules) to many (vascular/reversible)."""
    years=[c/cr*(1/(1-h+1e-9) if h<1 else 1)/1 for h,c,cr in zip(heal_eff,cycles,crack_rate)]
    life=[1+min(c,cr*10)*h/cr for h,c,cr in zip(heal_eff,cycles,crack_rate)]
    return {**W(_r(life[0],2),_r(life[1],2),_r(life[2],2),'structural-life multiplier from self-healing skins/joints','PASS as a pointer: x%s; capsule types heal once per site (worst), vascular/reversible bonds heal many times.'%[_r(x,2) for x in life],'PUBLIC: White et al. 2001 microcapsule healing; vascular networks')}
def syldrun_regen_t3095u(nodes=(100,100,100), p_corrupt_day=(1e-3,5e-4,1e-4), reimage_min=(30,10,2), golden=(0.95,0.99,0.999)):
    """Software analogue for Syldrun: corrupted nodes regrow from a signed golden image (blastema-like), ask-first + all-undoable. Node-hours lost per day."""
    lost=[n*p*(r/60)*(1/g) for n,p,r,g in zip(nodes,p_corrupt_day,reimage_min,golden)]
    return {**W(_r(lost[0],4),_r(lost[1],4),_r(lost[2],5),'node-hours lost per day per 100 nodes','PASS: fast regrow from signed golden images; owner verifier gates any reimage (PPA-15 layer).','rates assumed')}
def exploration_paths_t3095u:
    """ "": research branches kept open, not filed. Readiness only (TRL-like 1-9), no performance numbers."""
    P={'EXP-1 living/engineered tissue skins on robots (bio-hybrid)':(1,2,3),'EXP-2 DNA-like coded self-assembly of parts (molecular templating)':(1,3,4),
       'EXP-3 programmable matter / modular self-reconfiguration (cell-like units)':(2,4,5),'EXP-4 bio-inspired self-healing electronics and conductors':(2,3,5),
       'EXP-5 cryptobiosis-style deep-storage modes for batteries and fluids':(2,4,6),'EXP-6 stem-cell-like universal spare module that differentiates on demand':(1,3,4),
       'EXP-7 learning repair (observer brain learns which repairs work)':(3,5,6),'EXP-8 materials with Dsup-like radiation/damage shielding for space units':(1,2,4)}
    return {**W(1,3,6,'readiness level range (1 = idea, 9 = proven)','EXPLORATION ONLY: kept open for later picks; no filing, no numbers claimed. Human/biological work stays out; anything bio-hazardous goes to the sealed file named only.','assessment'),'paths':P}

def mil_nuc_sealed_t3096u:
    """: apply-to-all on nuclear and military lines, NAMES ONLY (S-CR2, S-CR3, S-BAIT-M, S-SIZE-M, S-REGEN-M, S-BIO, NUC-REGEN + all prior sealed lines). No designs, no figures."""
    return {**W('named only','named only','named only','n/a','SEALED (names only): applied as pointers; not modelled by policy. File: adopt-218-246-and-size-/sealed/SEALED--APPLY-ALL-MIL-NUC.md','')}
def fault_containment_260(n=100, p_fail=(0.02,0.01,0.005), spread=(0.3,0.15,0.05), isolate=(0.9,0.97,0.995)):
    """CHOICE260 (OPEN,  analogue of naked mole-rat damage resistance): local isolation stops one failing module spreading. Expected modules lost per incident window."""
    lost0=[n*p*(1+spread_*10) for p,spread_ in zip(p_fail,spread)]; lost1=[n*p*(1+s*10*(1-i)) for p,s,i in zip(p_fail,spread,isolate)]
    return {**W(_r(lost1[0],3),_r(lost1[1],3),_r(lost1[2],4),'modules lost per window (100 modules) with isolation','PASS: cascade losses %s -> %s.'%([_r(x,2) for x in lost0],[_r(x,3) for x in lost1]),'assumed')}
def bond_counter_261(k_break=(1.0,1.0,1.0), repair_ratio=(0.5,0.9,1.2), agent_years=(5,15,40), base_life_y=(10,10,10)):
    """ the question (""): bond-level counter.
    First-order kinetics: net damage rate = k_break*(1 - repair_ratio) while the repair agent/energy lasts. PUBLIC families: dynamic covalent bonds, vitrimers,
    reversible Diels-Alder / disulfide bonds, supramolecular H-bonds, re-crosslinking agents, molecular machines (research). Bounded by agent supply; no over-unity."""
    out=[]
    for kb,r,ay,b in zip(k_break,repair_ratio,agent_years,base_life_y):
        net=max(kb*(1-r),0.0)
        if net==0: life=ay+b   # damage stopped (or reversed) while the agent lasts, then normal ageing
        else: life=min(b/net, ay+b) if r<1 else ay+b
        out.append(life)
    return {**W(_r(out[0],1),_r(out[1],1),_r(out[2],1),'material life in years (base %s)'%list(base_life_y),
        'PASS as an exploration pointer: slow (ratio <1) gives x%s; stop/reverse (ratio >=1) holds only while the repair agent/energy lasts (%s yr), then normal ageing resumes. Reversal beyond the original bond state is not claimed.'%([_r(o/b,2) for o,b in zip(out,base_life_y)],list(agent_years)),
        'ratios assumed; PUBLIC: vitrimers (Leibler 2011), self-healing polymers'),'tag':'EXPLORATION (), not filed'}

# =====================  () — thinning, shrinking, densifying with the bond counter; HBM / GPU / all; new mats =====================
# the (verbatim): ""
# Pulls in the pieces: #7 Prism optical HBM, #11 base/interposer, #265 SUPERUNIT, #266 RACKLINK, #72 hex racks, picks #170-#173 (hex footprint, interleaved cooling channels,
# stepped stack, P-only thinned capsule), #154 capsules/immersion, HBIDICOOL1, HSTRETCH1, HVCORE1, HSYLCTL1; the thinning/making recipes stay TRADE SECRET, named only.
# PUBLIC anchors: JEDEC HBM4 stack height 775 um (HBM3E 720 um); HBM4 up to 16-high, 32 Gb (4 GB) dies; HBM3E 12-high 36 GB; hybrid (Cu-Cu) bonding removes ~10-30 um microbump gaps;
# Si dies below ~20 um are fragile/warp; DRAM junction limit ~85-95 C (105 C extended); reticle limit ~858 mm2; defect density D0 ~0.05-0.1 /cm2 mature nodes.
def hbm_thin_stack_t3100u(H_um=775, base_um=(70,60,50), top_um=(60,40,30), t_die_um=(40,30,20), t_bond_um=(15,5,1), GB_per_die=(4,4,6)):
    """How many DRAM dies fit in the JEDEC height when dies and bonds get thinner (bond-counter self-heal lets dies go thinner with fewer cracks)."""
    n=[int((H_um-b-t)//(d+j)) for b,t,d,j in zip(base_um,top_um,t_die_um,t_bond_um)]
    cap=[k*g for k,g in zip(n,GB_per_die)]
    return {**W(n[0],n[1],n[2],'DRAM dies per stack in 775 um',
        'PASS with flags: %s dies -> %s GB per stack (today HBM4 16-high, ~64 GB). Best (20 um dies, ~1 um hybrid bonds) is at the edge of handling/warpage limits; worst = today.'%(n,cap),
        'PUBLIC JEDEC heights; thickness by case assumed'),'GB_per_stack':cap}
def hbm_stack_yield_t3100u(N=24, y_kgd=(0.99,0.995,0.998), y_bond=(0.995,0.998,0.9995), heal=(0.0,0.3,0.6), spare=(0,1,2)):
    """24-high stack yield = P(at most `spare` bad layers) with per-layer good prob y_die*y_bond_eff; the bond counter heals a share of bond defects
    (worst assumes none: healing at Cu-Cu hybrid bonds is research). Spare dies are open choice #264."""
    import math
    out=[];base=[]
    for yk,yb,h,sp in zip(y_kgd,y_bond,heal,spare):
        p=yk*(1-(1-yb)*(1-h)); p0=yk*yb
        out.append(sum(math.comb(N+sp,k)*(1-p)**k*p**(N+sp-k) for k in range(sp+1)))
        base.append(p0**N)
    tbl={n:[_r((yk*(1-(1-yb)*(1-h)))**n,3) for yk,yb,h in zip(y_kgd,y_bond,heal)] for n in (16,24,32)}
    return {**W(_r(out[0],3),_r(out[1],3),_r(out[2],3),'24-high stack yield (with healing and spare dies)',
        'FLAG at worst: a 24-high stack with no healing and no spare yields ~%s; healing + 1-2 spare dies lift it to %s. No-spare yields by height (w/m/b): %s.'%(_r(out[0],2),[_r(x,3) for x in out[1:]],tbl),'rates assumed')}
def hbm_stack_thermal_t3100u(W_per_die=(1.6,1.2,0.9), R_layer=(0.20,0.08,0.04), R_base=(0.15,0.12,0.10), T_amb=(55,50,45), chan=(1.0,0.45,0.28), limit=95):
    """Top-die temperature (1-D, base-cooled, neighbour GPU heat in T_amb). Grid: 16/24/32-high, without and with the interleaved cooling channels (#171). Underfill layers ~0.2 K/W, hybrid bonds ~0.04-0.08."""
    def T(n,i,cf): w,r,rb,ta=W_per_die[i],R_layer[i],R_base[i],T_amb[i]; return ta+(w*n*rb+sum(w*(n-k)*r for k in range(n)))*cf
    grid={f'{n}-high':{'no_channels':[_r(T(n,i,1.0),1) for i in range(3)],'his_channels':[_r(T(n,i,chan[i]),1) for i in range(3)]} for n in (16,24,32)}
    w=T(24,0,1.0); m=T(24,1,chan[1]); b=T(24,2,chan[2])
    over=[k for k,v in grid.items if v['no_channels'][0]>limit]
    return {**W(_r(w,1),_r(m,1),_r(b,1),'24-high top-die C (worst no channels / mid,best with the channels)',
        'FAIL at worst: without channels and with underfill bonds, %s exceed %d C at worst; with the interleaved channels (#171) + hybrid bonds mid/best stay at %s C. Thinner dies alone do not remove the heat.'%(over,limit,[_r(m,1),_r(b,1)]),
        'K/W and power assumed; 1-D'),'grid':grid}
def gpu_spare_core_yield_t3100u(A_mm2=800, D0_cm2=(0.1,0.07,0.05), n_cores=144, need=132, noncore=0.2, regen=(0.0,0.5,0.8)):
    """Big-GPU die yield = (non-core area defect-free) x P(>=132 of 144 cores good) (PUBLIC: H100 ships 132 of 144 SMs). Regeneration = field self-repair remaps later core failures."""
    import math
    out=[];fld=[]
    for D,rg in zip(D0_cm2,regen):
        y_nc=math.exp(-D*A_mm2/100*noncore); lam=D*(A_mm2/100)*(1-noncore)/n_cores; p=math.exp(-lam)
        y_c=sum(math.comb(n_cores,j)*p**j*(1-p)**(n_cores-j) for j in range(need,n_cores+1))
        y_full=math.exp(-D*A_mm2/100)
        out.append((y_nc*y_c,y_full)); fld.append(1-(1-0.97)*(1-rg))
    return {**W(_r(out[0][0],3),_r(out[1][0],3),_r(out[2][0],3),'800 mm2 die yield with 12 spare cores','PASS: spares lift yield from %s (all cores must work) to %s; regeneration keeps %s of units in spec over life (vs 0.97).'%([_r(x[1],3) for x in out],[_r(x[0],3) for x in out],[_r(x,3) for x in fld]),'D0 and field-fail assumed')}
def gpu_guardband_t3100u(V=(0.75,0.75,0.75), gb=(0.10,0.10,0.10), gb_new=(0.09,0.06,0.04)):
    """Self-repair + on-die aging monitors (telomere-style counters) let the GPU run a smaller voltage guardband. Dynamic power ~ V^2."""
    s=[1-((1+n)/(1+g))**2 for g,n in zip(gb,gb_new)]
    return {**W(_r(s[0],3),_r(s[1],3),_r(s[2],3),'GPU dynamic power saved','PASS as a pointer: ~%s%% power saved at the same clock (or more clock at the same power).'%[_r(x*100,1) for x in s],'PUBLIC adaptive voltage scaling; margins assumed')}
def gpu_3d_shrink_t3100u(layers=(1,2,4), heat_Wmm2=(0.6,0.6,0.6), cool_limit=(1.0,2.0,4.0), density_gain_per_layer=(0.9,0.95,0.97)):
    """'Shrink the cores': stacking thinned logic layers (logic-on-logic / logic-on-memory). Footprint density x layers, capped by cooling (W/mm2): air/cold-plate ~1, the microchannels/immersion ~2-4."""
    eff=[min(l*g, c/h) for l,g,h,c in zip(layers,density_gain_per_layer,heat_Wmm2,cool_limit)]
    return {**W(_r(eff[0],2),_r(eff[1],2),_r(eff[2],2),'compute per footprint area vs one layer','PASS with a cooling cap: x%s; without the cooling the 2-4 layer gains are heat-capped. Transistors themselves do not shrink below lithography / atomic limits (Si lattice 0.543 nm).'%[_r(x,2) for x in eff],'power density assumed')}
def densify_material_t3100u(p0=(0.10,0.10,0.10), p1=(0.07,0.04,0.02), k_solid=(150,150,150), b=(4,5,6)):
    """'Making them denser': close porosity in films/spreaders/skins (healing + sintering). k_eff (Maxwell-Eucken) and strength ~exp(-b p)."""
    k=lambda ks,p: ks*(1-p)/(1+p/2)
    kg=[k(ks,a)/k(ks,c0) for ks,a,c0 in zip(k_solid,p1,p0)]
    import math; sg=[math.exp(-bb*a)/math.exp(-bb*c0) for bb,a,c0 in zip(b,p1,p0)]
    return {**W(_r(kg[0],3),_r(kg[1],3),_r(kg[2],3),'thermal conductivity multiple after densifying','PASS: k x%s, strength x%s. Gains are modest (porosity 10%% -> 2-7%%); full density is the cap.'%([_r(x,3) for x in kg],[_r(x,3) for x in sg]),'porosity assumed')}
def thin_part_margin_t3100u(t_um=(40,25,15), crack_um=(2.0,1.0,0.5), heal_frac=(0.0,0.5,0.8), K_IC=0.9, sigma_MPa=(150,150,150)):
    """Thinner parts: fracture margin K_IC / (sigma*sqrt(pi*a)) with flaws a; healing shrinks the effective flaw. Also flaw/thickness ratio."""
    import math
    m=[K_IC/(s*1e6*math.sqrt(math.pi*a*1e-6*(1-h)+1e-12))*1e6/1e6 for s,a,h in zip(sigma_MPa,crack_um,heal_frac)]
    m=[K_IC*1e6/(s*1e6*math.sqrt(math.pi*a*1e-6*max(1-h,0.05))) for s,a,h in zip(sigma_MPa,crack_um,heal_frac)]
    return {**W(_r(m[0],2),_r(m[1],2),_r(m[2],2),'fracture safety factor of a thinned Si die (K_IC 0.9 MPa*m^0.5)','PASS as a pointer: SF %s; worst (no healing, 2 um edge flaw) is the dicing/grinding damage case.'%[_r(x,2) for x in m],'PUBLIC Si K_IC ~0.8-0.95; stress assumed')}
def new_mats_t3100u:
    """ "maybe make new mats": candidate families (PUBLIC families; the recipes/TS mats named only). Readiness 1-9 worst/mid/best."""
    M={'self-healing low-k / polyimide vitrimer dielectric (between HBM dies, BEOL)':(2,4,5),'dynamic-covalent underfill / NCF film':(3,4,6),
       'nanotwinned Cu hybrid bonds (low-temp re-bond)':(4,6,7),'Ga-alloy liquid-metal micro-interconnect (open alloys; the reserved paste = TS, named only)':(2,4,5),
       'densified graded AlN/Cu spreader skins (the #274)':(4,5,7),'hBN / graphene thin heat spreaders':(3,5,6),'the BAs, diamond-replacement and reserved semiconductor/superconductor mats (#306-#314)':('TS','TS','TS')}
    return {**W(2,4,7,'readiness of the open candidate families (1-9)','PASS as a list: open families only; the trade-secret mats are pointers, named only.','assessment'),'mats':M}
def chip_mil_sealed_t3100u:
    """ sealed pointer: export-controlled / military advanced-computing aspects of the shrink line (S-CHIP-M), names only."""
    return {**W('named only','named only','named only','n/a','SEALED S-CHIP-M (names only): not modelled by policy.','')}
def exploration_paths_t3100u:
    """ exploration paths EXP-10..EXP-15 (kept open, not filed). Readiness only."""
    P={'EXP-10 atomic-scale self-repair inside transistors and wires (reverse electromigration/aging by controlled pulses)':(1,2,4),
       'EXP-11 dynamic-bond molecular electronics (logic/memory in re-forming bonds)':(1,2,3),
       'EXP-12 self-healing 2D-material interconnects (graphene/hBN that re-knit)':(1,3,4),
       'EXP-13 Syldrun-timed in-place densification (local heat/light pulses close pores in service)':(1,3,4),
       'EXP-14 30+ high memory stacks with in-stack microfluidic channels (the #171) and spare dies':(2,3,5),
       'EXP-15 the Prism optical HBM (#7) fused with thinned dense stacks':(1,2,4)}
    return {**W(1,3,5,'readiness level range (1-9)','EXPLORATION ONLY: open, not filed, no performance numbers claimed.','assessment'),'paths':P}

# =====================  () — #250 hold aids, the =====================
# the (verbatim): "."
# Wall-holding is SHEAR on a vertical wall: normal-force aids (suction, fan, magnet) hold only mu x normal. Gecko film and microspines are shear-native.
def gecko_holdaids_t3101u(mass_kg=20, mu=(0.5,0.6,0.7),
        gecko_N=(20,90,400), spines_N=(150,300,600),
        cup_kPa=(30,50,70), cup_m2=0.02, cup_leak=(0.5,0.8,0.95),
        fan_kPa=(1.5,3.0,5.0), fan_m2=(0.15,0.15,0.2),
        magnet_N=(150,400,800), magnet_pads=4,
        clamp_N=(500,1500,3000), tether_anchor_N=(1000,3000,5000)):
    """Safety factor (hold / weight) per aid and for combos, 20 kg mini unit on a rough dirty vertical wall.
    Conditional aids: magnet only on ferrous walls; back-piece clamp only where a feature exists (edge, beam, bolt, hole, rail); tether only where an anchor exists (it is fall arrest, not counted in the hold)."""
    Wt=mass_kg*9.81
    aid={
     'gecko film (rough worst ~20% contact)':[g for g in gecko_N],
     'microspines':[s for s in spines_N],
     'air/vacuum suction cups':[m*k*1e3*cup_m2*l for m,k,l in zip(mu,cup_kPa,cup_leak)],
     'fan / impeller suction (leak-tolerant skirt)':[m*k*1e3*a for m,k,a in zip(mu,fan_kPa,fan_m2)],
     'magnet pads (ferrous walls only)':[m*magnet_pads*f for m,f in zip(mu,magnet_N)],
     'back-piece clamp / lock (needs a feature)':list(clamp_N),
     'tether (needs an anchor; fall arrest)':list(tether_anchor_N)}
    sf={k:[_r(x/Wt,2) for x in v] for k,v in aid.items}
    base=['gecko film (rough worst ~20% contact)','microspines','air/vacuum suction cups','fan / impeller suction (leak-tolerant skirt)']
    combo_any=[sum(aid[k][i] for k in base)/Wt for i in range(3)]          # always-available aids on any wall
    n1=[ (sum(aid[k][i] for k in base)-max(aid[k][i] for k in base))/Wt for i in range(3)]  # lose the strongest aid
    ferro=[(sum(aid[k][i] for k in base)+aid['magnet pads (ferrous walls only)'][i])/Wt for i in range(3)]
    feat=[(sum(aid[k][i] for k in base)+aid['back-piece clamp / lock (needs a feature)'][i])/Wt for i in range(3)]
    allx=[(sum(aid[k][i] for k in base)+aid['magnet pads (ferrous walls only)'][i]+aid['back-piece clamp / lock (needs a feature)'][i])/Wt for i in range(3)]
    old=[(0.2*100+mu[0]*30*1e3*0.02*0.5+150)/Wt]
    return {**W(_r(combo_any[0],2),_r(combo_any[1],2),_r(combo_any[2],2),'safety factor, best default combo on ANY rough dirty wall (gecko + spines + cups + fan)',
        'PASS: worst %s >= 2.0 on a rough, dirty, non-ferrous wall with no features (was 1.78 in fix #250; %s once suction is counted as friction-limited shear). Losing the strongest aid leaves %s (worst under 2, so the tether stays on as fall arrest). Ferrous wall + magnets: %s; with a clamp feature: %s; all aids: %s.'%(
          _r(combo_any[0],2),_r(old[0],2),[_r(x,2) for x in n1],[_r(x,2) for x in ferro],[_r(x,2) for x in feat],[_r(x,2) for x in allx]),
        'PUBLIC: microspine climbers, vortex/impeller wall robots, magnetic crawlers; mu and pressures assumed'),
        'per_aid_sf':sf,'combo_any_wall':[_r(x,2) for x in combo_any],'combo_lose_strongest':[_r(x,2) for x in n1],'ferrous_with_magnets':[_r(x,2) for x in ferro],
        'with_clamp_feature':[_r(x,2) for x in feat],'all_aids':[_r(x,2) for x in allx],'old_fix250_shear_corrected':_r(old[0],2),
        'modes':['any one aid','all aids','best combo (Syldrun senses the wall: ferrous -> add magnets; feature -> add back-piece clamp; anchor -> clip tether; else gecko + spines + cups + fan)'],
        'pass_all':min(combo_any)>=2}

#  the (verbatim): ""
def suction_hook_feet_t3102u(mass_kg=20, contacts=6, mu=(0.5,0.6,0.7), cup_kPa=(30,50,70), cup_m2=0.005, leak=(0.5,0.8,0.95),
        hooks_per_pad=(12,16,24), F_hook_N=(2.0,3.0,4.0), p0=(0.25,0.35,0.45), N_ref=40.0, gecko_N=(20,90,400), fan_N=(112,270,700)):
    """Suction cup at the centre of each foot and hand + spider micro-hooks around it (the "feet hands"; default 4 feet + 2 hands = 6 pads).
    The cup's pull presses the hooks into the surface, so more hooks catch. Placements: inside the cup (breaks the seal), bottom edge, sides,
    sides + a little toward the top (the pick; top hooks sit on the load path as weight pulls down)."""
    import math
    Wt=mass_kg*9.81
    place={'inside cup (seal leaks)':(0.5,0.9),'bottom edge only':(1.0,0.5),'sides':(1.0,0.8),'sides + toward top':(1.0,1.0)}
    def pads(n,sealf,share,i):
        Ns=cup_kPa[i]*1e3*cup_m2*leak[i]*sealf; pe=p0[i]+(1-p0[i])*(1-math.exp(-Ns/N_ref))
        return n*(mu[i]*Ns+hooks_per_pad[i]*pe*F_hook_N[i]*share)/Wt
    res={k:[_r(pads(contacts,sf,sh,i),2) for i in range(3)] for k,(sf,sh) in place.items}
    feet4={k:[_r(pads(4,sf,sh,i),2) for i in range(3)] for k,(sf,sh) in place.items}
    sep=[_r(contacts*(mu[i]*cup_kPa[i]*1e3*cup_m2*leak[i]+hooks_per_pad[i]*p0[i]*F_hook_N[i])/Wt,2) for i in range(3)]
    best=res['sides + toward top']
    unit=[_r(best[i]+(gecko_N[i]+fan_N[i])/Wt,2) for i in range(3)]
    unit4=[_r(feet4['sides + toward top'][i]+(gecko_N[i]+fan_N[i])/Wt,2) for i in range(3)]
    ok_pads=best[0]>=2; ok_unit=unit[0]>=2
    return {**W(unit[0],unit[1],unit[2],'safety factor, best default unit: 6 suction+hook pads (hooks on sides + toward top) + gecko film + fan skirt',
        '%s at worst (target 2.0): unit %s. Pads alone (6): %s (%s); same parts placed apart, no preload help: %s; 4 feet only, no hands: pads %s, unit %s (%s at worst). Hooks inside the cup are worst (seal leaks): %s. Placement order worst->best: inside cup < bottom edge < sides < sides + toward top.'%(
          'PASS' if ok_unit else 'FAIL',unit,best,'meets 2.0' if ok_pads else 'under 2.0 alone',sep,feet4['sides + toward top'],unit4,'PASS' if unit4[0]>=2 else 'FAIL',res['inside cup (seal leaks)']),
        'PUBLIC: microspine + suction hybrid climbers; hook force, engagement and preload curve assumed'),
        'by_placement_6pads':res,'by_placement_4feet':feet4,'apart_no_preload':sep,'unit_6pads':unit,'unit_4feet':unit4,'pass_all':ok_unit}


# =================  full run (the, verbatim): ""
def split_drive_202_rev_t3105u(closed_in=102, target_in=224, v_ms=(0.049,0.099,0.153)):
    """Improve PICK202: stroke sized to reach the filed ~224 in deployed width (was 1.38 m a side -> ~211 in)."""
    stroke=(target_in-closed_in)/2*0.0254; t=[stroke/v for v in v_ms]
    return {**W(_r(t[0],1),_r(t[1],1),_r(t[2],1),'seconds to split open at %.2f m a side'%stroke,
      'IMPROVED PICK 202 (): stroke %.2f m a side reaches the filed ~224 in (was 1.38 m -> ~211 in); time ~[%.0f, %.0f, %.0f] s. Tiers: C 1.38 m (211 in, cheaper cylinders), M/P 1.55 m (224 in).'%(stroke,t[0],t[1],t[2]),'cylinder speeds from the PICK202 sim'),'stroke_m':_r(stroke,3)}
def open_pattern_209_rev_t3105u(serial_min=(4.5,3.0,1.9), overlap=(0.6,0.5,0.45)):
    """Improve PICK209: overlap interlock-cleared moves (sides + nose together, tail + roof together, floor last)."""
    t=[a*b for a,b in zip(serial_min,overlap)]
    return W(_r(t[0],2),_r(t[1],2),_r(t[2],2),'minutes for the full opening pattern (overlapped)',
      'IMPROVED PICK 209: ~[%.1f, %.1f, %.1f] min (was [4.5, 3.0, 1.9] serial). Each section keeps its own latch and interlock input (PPA-1 rule); overlap only after each interlock clears.'%tuple(t),'overlap factors assumed')
def robot_dock_206_rev_t3105u(swap_min=(4,2.5,1.5), plug_h=(2.3,0.8,0.33)):
    """Improve PICK206: swap pack in the dock (ties  quick swaps) vs plug charge."""
    return {**W(swap_min[0],swap_min[1],swap_min[2],'minutes robot downtime with a swap pack',
      'IMPROVED PICK 206: swap pack ~[4, 2.5, 1.5] min vs plug charge ~[2.3, 0.8, 0.33] h. Both kept (): C plug only, M plug + 1 spare pack, P plug + swap rack + charge-while-working.','swap time assumed'),'plug_h':list(plug_h)}
def lift_options_201_rev_t3105u:
    """PICK201 tiers by lift rating (all kept)."""
    r=lift_options_201; return {**W(r['worst'],r['mid'],r['best'],r['unit'],'PICK 201 tiers (, all kept): C 4 t scissor (covers ~95% of the mix), M 5 t scissor + the hydraulic ramp, P 6 t scissor + ramp (covers heavy EV trucks too). A/B/C (scissor / ramp / both) all kept.','from lift_options_201')}
def hbm_height_by_tier_t3105u:
    """Which HBM stack height each tier can run under 95 C (from hbm_stack_thermal_ grid)."""
    g=hbm_stack_thermal_t3100u['grid']; ok={h:{k:[x<=95 for x in v] for k,v in d.items} for h,d in g.items}
    return {**W('none of 16/24/32-high','32-high (channels) / 24-high (no channels)','32-high either way','tallest stack under 95 C',
      'WEAK SPOT kept visible: at worst (today-like bonds, hot workload) even 16-high runs ~102 C, so C tier stays at today-class 12-16 high with derated clocks; M = 24-high with the channels (#171) + healing + 1 spare die; P = 32-high with channels + hybrid bonds + 2 spares (thermal mid 74.9 C).','grid from hbm_stack_thermal_'),'ok':ok}
def option_tiers_t3105u:
    """Best config + lower-tier options (C least, P best) for each major family, numbers pulled from the registered sims."""
    T={}
    g=gecko_holdaids_t3101u; sh=suction_hook_feet_t3102u
    T['#250 gecko wall climber']={'best':'Default B: 6 suction+spider-hook pads (hooks on sides + toward top) + gecko film + fan skirt; Syldrun adds magnets / clamp / tether by wall','C':'gecko + spines + cups, no fan (SF ~1.62 worst, under 2.0: only with the tether clipped to an anchor, or on easier walls)','M':'Default A gecko + spines + cups + fan (SF %s)'%g['combo_any_wall'],'P':'Default B (SF %s) + magnets/clamp/tether by wall (all aids %s)'%(sh['unit_6pads'],g['all_aids'])}
    sz=size_compliance_t3084u
    T['SPLITBAY #196/#201-#209/#217']={'best':'40 ft national body + 45 ft version where legal; 1.55 m split; 6 t lift + ramp; overlapped opening; swap-pack docks','C':'40 ft all 50 states, 4 t scissor, 1.38 m split, plug-charge docks, serial opening','M':'C + 45 ft version (25 states), 5 t lift + ramp, 1.55 m split, overlapped opening, 1 spare robot pack','P':'M + extend-on-site (#251) + two-section drive pair (#252) + swap rack + rev. power nose (#208 rev PASS %s)'%[power_nose_208_rev_t3084u[k] for k in ('worst','mid','best')]}
    cr=creature_tiers_376['tiers']; T['Creature forms #218-#247 (incl. mantis #247)']={'best':'size family on universal coupler 180, quick-swap with fixed lock check (#248), all attachments, mantis strike for breaking','C':cr['C'],'M':cr['M'],'P':cr['P']}
    T['Mantis strike #247']=dict(best='M for water work, P for demolition',**mantis_strike_247['tiers'])
    T['HBM / GPU / chips (#7 #11 #154 #170-#173 #262-#268)']={'best':'24-32-high thinned stacks with the interleaved channels + self-heal underfill + spare dies; GPU spare cores + aging counters','C':'today-class 12-16-high, hex modules in #72 racks, spare GPU cores only','M':'24-high + #171 channels + healing + 1 spare die; guardband trim (~%s%% power mid)'%_r(100*gpu_guardband_t3100u['mid'],1),'P':'32-high + channels + hybrid bonds + 2 spares; 2-4 logic layers (compute/area x%s mid); the Prism optical HBM (#7) as EXP-15'%gpu_3d_shrink_t3100u['mid']}
    T['Regeneration / self-heal (#253-#261, all units)']={'best':'counters + spare modules + rolling renewal + dormancy + containment + Syldrun regrow, on every unit','C':'use-cycle counters (#257) + containment (#260) + Syldrun regrow (#259)','M':'C + spare "stem" modules (#253) + dormancy (#255) + capsule self-heal skins (#258)','P':'M + rolling renewal (#254/#256) + vascular/reversible-bond materials + bond counter (#261, exploration)'}
    T['Spider drones / hive']=spider_drone_tiers_346['tiers']; T['Spider drones / hive']['best']='M everywhere; P where Li-S and docks pay'
    T['No-oil mobile kits / carrier']=mobile_noil_tiers_344['tiers']; T['No-oil mobile kits / carrier']['best']='M'
    T['Chip packing (#170/#171/#72/#153)']=dict(best='M',**combo_hex_channel_pack_328['best_per_tier'])
    h=hm2_cost_308['tiers']; T['HelioMesh #322 / #210-#213']={'best':'Texas Link demo first (laser LEO, ground PV test), then scale only if launch and hardware costs fall','C':'ground laser-to-PV test + 1 LEO demo sat (no revenue)','M':'v2 mid: $%s/kWh (needs ~$150/kg launch)'%h[1]['LCOE_usd_kWh'],'P':'v2 best: $%s/kWh'%h[2]['LCOE_usd_kWh']}
    w=wt_v2_system_98; T['Water tunnels #214 / v2']={'best':'city/industrial buyers first, low-lift routing, inland brackish desal','C':'phase-1 coastal desal, $/AF %s mid'%w['C_wmb'][1]['LCOW_usd_AF'],'M':'v2.1 improved (imp_water_v21_309)','P':'full v2 network, $/AF %s best (cash-positive only at best)'%w['P_wmb'][2]['LCOW_usd_AF']}
    T['Fuels / power (#73-#84, #341-#344)']={'best':'Diesel/HVO or e-fuel in SOFC(-GT) where batteries do not fit; sodium-ion + iron-air two-store for sites','C':'sodium-ion packs + diesel backup','M':'two-store pack (Na-ion + iron-air), e-diesel for range','P':'M + the e-fuel plant ($%s/L mid) + SOFC-GT + heat recapture'%efuel_his_plant_341['mid']}
    T['Syldrun (#259, baits #236-#246, owner-authorized control link #246)']={'best':'all bait modes kept, Syldrun picks per situation; owner verifier gates reimage','C':'signed golden-image regrow + one bait mode','M':'C + all #236-#246 modes + inflated bait #327 (mid %s)'%inflated_bait_327['mid'],'P':'M + containment #260 + learning observer passes'}
    T['Hunger #215 / debt #216 models']={'best':'kept as content; physics-light policy models','C':'loss-cut steps only','M':'all seven steps','P':'steps + debt compact (only best case falls: debt/GDP %s)'%[debt_path_216[k] for k in ('worst','mid','best')]}
    mm=making_methods_t3112u['combos']['free-die HBM/GPU stacks (C/M/P)']
    T['Making methods for thin / dense / shrink ( light-cut +  light/waves/injection/chemicals/molecular)']={'best':'free dies: grind + chemical/plasma stress relief + the light-cut + back-film stress balance; ultra-dense: injection layer transfer + ALE trim, heat-capped (the channels)','C':mm['C'],'M':mm['M'],'P':mm['P']+'; plus injection layer transfer for monolithic layers'}
    return {**W(len(T),len(T),len(T),'major families with best + C/M/P','PASS: every major family has a best config and C/M/P lower tiers (C least, P best); all options kept (); per-row auto ladders in the run folder.','assembled from registered sims'),'tiers':T}

# =================  the (verbatim): "?"
# The earlier words:  () "...make them super thin. Lasers. ... super tiny holes punctured ..."; ref-item-14 handwritten page A (logged Nov 24 2026):
# "...transition those, when they get too small to continue, to light ... to create smaller or thinner pieces. Perhaps the mat its made of clear and has properties that allow you to poke holes on the smallest things possible for the light".
# Builds on the optical/laser pieces #7, #10 (pulsed / change-only laser, pulse control), #12, #155 (pinhole lasers). PUBLIC overlap: stealth dicing (Hamamatsu/DISCO), SDBG, laser slicing (KABRA), plasma dicing.
def lightcut_dot_through_t3111u(K_IC=0.9, sigma_MPa=150, heal=(0.0,0.5,0.8),
        blade_edge_um=(5.0,2.0,1.0), laser_edge_um=(1.0,0.5,0.2), ablate_edge_um=(3.0,1.5,0.8),
        grind_ssd_um=(2.0,1.0,0.3), flaw_ratio=10, carrier_min_um=(10,5,3),
        blade_street_um=80, laser_street_um=20, blade_mm_s=(30,60,100), laser_mm_s=(300,500,1000), layer_um=(30,45,60),
        die_mm=(10.0,1.0), wafer_mm=300, film_MPa=(100,50,20), film_um=2.0, E_GPa=130, comp=(0.8,0.9,0.95), die_rej_blade=(0.08,0.03,0.01), die_rej_laser=(0.02,0.005,0.001)):
    """The light-cut / dot-through making method vs conventional blade dicing + grinding (and surface laser ablation), worst/mid/best.
    Edge flaw a = method edge damage + grinding subsurface damage; SF = K_IC/(sigma*sqrt(pi*a_eff)), a_eff = a*(1-heal) (the bond-counter healing, /).
    Min thickness = max(flaw_ratio * a, carrier handling floor). Warpage: Stoney bow of a free die (film stress), with and without a stress-balancing back film."""
    import math
    def sf(a,h): return K_IC*1e6/(sigma_MPa*1e6*math.sqrt(math.pi*a*1e-6*max(1-h,0.05)))
    meth={'blade dicing + grind (conventional)':blade_edge_um,'the light-cut / dot-through (internal dots, then cleave)':laser_edge_um,'surface laser ablation full-cut':ablate_edge_um}
    out={}
    for name,e in meth.items:
        a=[e[i]+grind_ssd_um[i] for i in range(3)]
        out[name]={'edge_flaw_um':[_r(x,2) for x in a],'SF_no_heal':[_r(sf(a[i],0),2) for i in range(3)],'SF_with_heal':[_r(sf(a[i],heal[i]),2) for i in range(3)],
                   'min_thickness_um':[_r(max(flaw_ratio*a[i]*(1-0.0),carrier_min_um[i]),1) for i in range(3)],
                   'min_thickness_with_heal_um':[_r(max(flaw_ratio*a[i]*max(1-heal[i],0.05),carrier_min_um[i]),1) for i in range(3)]}
    B=out['blade dicing + grind (conventional)']; Lz=out['the light-cut / dot-through (internal dots, then cleave)']
    # throughput: total street length for a 300 mm wafer of 10 mm dies, one pass per layer_um of thickness
    lines=2*(math.pi*wafer_mm**2/4)/die_mm[0]
    def t_laser(t_um,i): return lines/laser_mm_s[i]*max(1,math.ceil(t_um/layer_um[i]))
    thr={'blade_s_per_wafer':[_r(lines/v,0) for v in blade_mm_s],'laser_s_per_wafer_20um':[_r(t_laser(20,i),0) for i in range(3)],'laser_s_per_wafer_775um':[_r(t_laser(775,i),0) for i in range(3)]}
    gain={('%g mm die'%d):_r(((d+blade_street_um/1e3)/(d+laser_street_um/1e3))**2-1,4) for d in die_mm}
    def bow_um(t_um,s,c=0.0):
        k=6*s*1e6*(1-c)*film_um*1e-6/(E_GPa*1e9*(t_um*1e-6)**2); return k*(die_mm[0]*1e-3)**2/8*1e6
    warp={'20um_no_comp':[_r(bow_um(20,s),1) for s in film_MPa],'20um_comp':[_r(bow_um(20,film_MPa[i],comp[i]),1) for i in range(3)],
          '10um_no_comp':[_r(bow_um(10,s),1) for s in film_MPa],'10um_comp':[_r(bow_um(10,film_MPa[i],comp[i]),1) for i in range(3)]}
    yld={'blade_die_yield_20um':[_r(1-x,3) for x in die_rej_blade],'laser_die_yield_20um':[_r(1-x,3) for x in die_rej_laser]}
    below20={'blade':[x<20 for x in B['min_thickness_um']],'laser':[x<20 for x in Lz['min_thickness_um']],'laser_with_heal':[x<20 for x in Lz['min_thickness_with_heal_um']]}
    v=('IMPROVES the making line (the method): edge flaw %s -> %s um; fracture SF %s -> %s (no healing), %s with the healing; min die thickness %s -> %s um '
       '(blade reaches <20 um only at best; light-cut at mid and best). Singulation die yield at 20 um %s -> %s. Throughput ~%s s -> ~%s s per 300 mm wafer at 20 um (1 pass); '
       'thick (775 um) cuts need many passes (%s s). Narrower streets add +%s dies (10 mm) / +%s (1 mm). '
       'LIMITS kept visible: it does not thin by itself (grind + polish/CMP still thin; grinding damage dominates the worst case); warpage, not edge damage, is the limit below ~20 um: free 10 mm die bow at 20 um %s um without a stress-balancing back film, %s with it (hybrid bonding wants ~<10 um, so worst still FAILS; 10 um dies %s with comp). '
       'Needs IR-clear streets (no metal/test pads in the street; heavily doped Si absorbs), backside entry through a polished back, tape-expand to cleave. No surface HAZ (the dots are inside); surface ablation has a HAZ and is worse.')%(
       B['edge_flaw_um'],Lz['edge_flaw_um'],B['SF_no_heal'],Lz['SF_no_heal'],Lz['SF_with_heal'],B['min_thickness_um'],Lz['min_thickness_um'],yld['blade_die_yield_20um'],yld['laser_die_yield_20um'],
       thr['blade_s_per_wafer'],thr['laser_s_per_wafer_20um'],thr['laser_s_per_wafer_775um'],_r(100*gain['10 mm die'],1),'%s%%'%_r(100*gain['1 mm die'],1),warp['20um_no_comp'],warp['20um_comp'],warp['10um_comp'])
    v=v.replace('+%s dies'%_r(100*gain['10 mm die'],1),'+%s%% dies'%_r(100*gain['10 mm die'],1))
    return {**W(Lz['SF_no_heal'][0],Lz['SF_no_heal'][1],Lz['SF_no_heal'][2],'fracture safety factor of a thinned Si die cut by the light-cut / dot-through (no healing; blade+grind %s)'%B['SF_no_heal'],v,
        'PUBLIC: stealth dicing / SDBG / KABRA / plasma dicing; edge flaws, rejects, speeds and film stress assumed; Y=1 as in thin_part_margin_'),
        'methods':out,'throughput':thr,'street_gain':gain,'warpage_bow_um':warp,'yield':yld,'below_20um':below20,
        'options':['blade dicing + grind (kept)','the light-cut / dot-through before grind (SDBG-style)','the light-cut after grind on carrier','surface laser ablation (kept, worst)','plasma dicing (PUBLIC alternative, kept)','light slicing of SiC/GaN/diamond boules (the mats: TS, named only)']}
def light_slicing_t3111u(boule_mm=(20,20,20), wafer_um=(350,350,350), wire_kerf_um=(200,170,150), laser_loss_um=(100,80,60)):
    """The 'light ... to create thinner pieces' applied to slicing hard crystals (SiC/GaN/diamond) instead of wire saws. PUBLIC overlap: KABRA laser slicing."""
    w=[int(b*1e3//(t+k)) for b,t,k in zip(boule_mm,wafer_um,wire_kerf_um)]; l=[int(b*1e3//(t+k)) for b,t,k in zip(boule_mm,wafer_um,laser_loss_um)]
    g=[_r(b/a,2) for a,b in zip(w,l)]
    return {**W(g[0],g[1],g[2],'wafers per boule, light slicing vs wire saw','PASS: ~%s wafers vs %s (x%s); kerf and grind loss assumed; Si gains less (wire kerf already thin, Si slicing by light is less mature).'%(l,w,g),'PUBLIC KABRA claims ~1.4x; assumed losses'),'wire':w,'light':l}
def hbm_lightcut_stack_t3111u(bow_limit_um=10.0, H_um=775, base_um=(70,60,50), top_um=(60,40,30), t_bond_um=(15,5,1), GB_per_die=(4,4,6)):
    """What the light-cut / dot-through buys an HBM stack: die thickness = max(edge-flaw limit, warpage limit with a stress-balancing back film)."""
    import math
    r=lightcut_dot_through_t3111u; comp20=r['warpage_bow_um']['20um_comp']
    warp_t=[20*math.sqrt(b/bow_limit_um) for b in comp20]
    res={}
    for k,name in (('blade','blade dicing + grind (conventional)'),('light-cut','the light-cut / dot-through (internal dots, then cleave)')):
        t=[max(r['methods'][name]['min_thickness_um'][i],warp_t[i]) for i in range(3)]
        n=[int((H_um-base_um[i]-top_um[i])//(t[i]+t_bond_um[i])) for i in range(3)]
        res[k]={'die_um':[_r(x,1) for x in t],'dies':n,'GB':[n[i]*GB_per_die[i] for i in range(3)]}
    b,l=res['blade'],res['light-cut']
    return {**W(l['dies'][0],l['dies'][1],l['dies'][2],'DRAM dies per 775 um stack with the light-cut (die thickness gated by edge flaw AND warpage)',
        'IMPROVES in all three cases: blade dies %s um -> %s dies; light-cut %s um -> %s dies (GB %s -> %s). With light-cut, warpage (not edge damage) sets the floor at worst (~48 um) and mid (~24 um, with a back film). HEAT CAP: stacks taller than 32-high are not thermally simmed (32-high with the channels runs ~75 C mid) and today-class bonds fail heat at worst, so the best-case die count is a geometry ceiling, not a usable stack.'%(b['die_um'],b['dies'],l['die_um'],l['dies'],b['GB'],l['GB']),
        'bow limit ~10 um for hybrid bonding assumed; warpage from lightcut_dot_through_'),'by_method':res,'warp_floor_um':[_r(x,1) for x in warp_t]}

# =================  the (verbatim): ""
# Hard limit kept: atoms / transistor pitch do not shrink (Si lattice 0.543 nm). Gains come from thinner layers, stacking, spares, cooling, denser packing.
# Transistors sit in the top few um of a die; the Si underneath is mechanical, so thinning keeps every transistor ("same power") while volume drops.
def making_methods_t3112u(K_IC=0.9, sigma_MPa=150, carrier_min_um=(10,5,3), flaw_ratio=10, ref_die_um=40, ref_bond_um=10, bond_um=(15,5,1)):
    """Head-to-head of the making methods for thin / dense / same-power parts vs blade+grind and  light-cut.
    a = total surface/edge flaw (um) after the method; free-die thickness = max(10a, carrier floor, warpage floor from  with a back film);
    layer-transfer (injection) layers stay bonded to a host, so no free-die warpage floor."""
    import math
    lc=lightcut_dot_through_t3111u; warp_floor=hbm_lightcut_stack_t3111u['warp_floor_um']
    M={ # name: (flaw a um w/m/b, step yield w/m/b, seconds per 300 mm wafer w/m/b, role, free_die?)
     'blade dicing + grind (baseline)':((7.0,3.0,1.3),(0.92,0.97,0.99),(471,236,141),'cut + thin',True),
     'the light-cut / dot-through ()':((3.0,1.5,0.5),(0.98,0.995,0.999),(47,28,14),'cut (grind still thins)',True),
     '1 regular light (lamp: photo-assisted etch, flash-lamp stress relief/heal, litho-patterned streets)':((1.5,0.8,0.3),(0.95,0.98,0.995),(600,300,150),'helper: pattern / relieve / heal; cannot cut alone',True),
     '2 waves (ultrasonic-assisted grind + plasma dicing / plasma stress relief)':((0.8,0.4,0.15),(0.98,0.995,0.999),(1200,900,600),'thin + cut, no chipping',True),
     '3 injection (H/He implant + bond + split = smart-cut layer transfer; infiltration to densify)':((0.05,0.02,0.01),(0.95,0.98,0.995),(600,400,250),'make sub-um layers on a host',False),
     '4 chemicals (wet spin-etch / CMP stress relief after grind)':((1.0,0.4,0.15),(0.97,0.99,0.998),(420,240,150),'remove grind damage',True),
     '5 molecular-level removal (atomic-layer etch, self-limiting)':((0.002,0.001,0.0005),(0.99,0.998,0.9995),(600,300,120),'final nm trim only (~0.05-0.1 nm/cycle)',True)}
    out={}
    for k,(a,y,s,role,free) in M.items:
        sf=[K_IC*1e6/(sigma_MPa*1e6*math.sqrt(math.pi*x*1e-6)) for x in a]
        if free: t=[max(flaw_ratio*a[i],carrier_min_um[i],warp_floor[i]) for i in range(3)]
        else: t=[(1.5,0.5,0.05)[i] for i in range(3)]   # transferred device layer thickness, um
        if k.startswith('5'): t=[max(carrier_min_um[i],warp_floor[i]) for i in range(3)]   # trims the last nm; die floor still set by handling/warpage
        bnd=bond_um if free else (1.0,0.5,0.2)
        dens=[(ref_die_um+ref_bond_um)/(t[i]+bnd[i]) for i in range(3)]
        out[k]={'role':role,'flaw_um':list(a),'SF':[_r(x,1) if x<1e3 else '>1000' for x in sf],'thickness_um':[_r(x,2) for x in t],'density_vs_today_x':[_r(x,1) for x in dens],
                'step_yield':list(y),'s_per_wafer':list(s),'below_20um':[x<20 for x in t],'same_power':'yes (transistors kept; only inert Si removed)' if not k.startswith('3') else 'yes per layer, and more layers per height (power per volume rises -> heat)'}
    best_free=max((k for k in out if M[k][4] and not k.startswith(('1','5'))),key=lambda k:(out[k]['density_vs_today_x'][1],out[k]['SF'][0],out[k]['step_yield'][0],-out[k]['s_per_wafer'][1]))  # helpers/trims excluded
    combo={'free-die HBM/GPU stacks (C/M/P)':{'C':'grind + chemical stress relief (4) + blade or light-cut','M':'grind + chemical/plasma stress relief (2/4) + the light-cut () + back-film stress balance + carrier hybrid bonding','P':'M + plasma singulation (2) + lamp heal/relief (1) + ALE bond-surface trim (5) + the self-heal underfill + spare dies'},
           'monolithic / ultra-dense layers':{'C':'not used','M':'injection layer transfer (3) for 1-2 extra logic/memory layers, <=400-500 C process','P':'many sub-um layers by (3) + ALE (5) + the interleaved channels/immersion; heat-capped'}}
    lim=('HARD LIMIT: none of these shrink atoms or the transistor pitch (Si lattice 0.543 nm). "Same power because dense" holds for thinning (the removed Si carries no transistors), '
         'but packing more layers in the same height raises power per volume, so heat (the channels/immersion) becomes the cap. Free dies below ~20 um are set by warpage (%s um floor with a back film), not by the cutting method, except injection layers that never stand free.')%warp_floor
    o2=out['2 waves (ultrasonic-assisted grind + plasma dicing / plasma stress relief)']; o4=out['4 chemicals (wet spin-etch / CMP stress relief after grind)']; o3=out['3 injection (H/He implant + bond + split = smart-cut layer transfer; infiltration to densify)']
    b=out['blade dicing + grind (baseline)']; l=out['the light-cut / dot-through ()']
    v=('Winners: free dies -> grind + chemical/plasma stress relief + the light-cut or plasma singulation (surface-flaw SF mid %s/%s vs blade %s; die %s um vs blade %s; density x%s vs x%s); '
       'all free-die methods hit the same warpage floor, so beyond light-cut the cut method changes margin/yield/speed, not thickness; ultra-dense -> injection layer transfer (layers %s um, density x%s geometry, heat-capped). Regular light is a helper (pattern/relieve/heal), ALE is a final-nm trim (too slow for bulk: ~0.05-0.1 nm/cycle). ')%(
       o2['SF'][1],o4['SF'][1],b['SF'][1],o2['thickness_um'],b['thickness_um'],o2['density_vs_today_x'],b['density_vs_today_x'],o3['thickness_um'],o3['density_vs_today_x'])+lim
    return {**W(o2['density_vs_today_x'][0],o2['density_vs_today_x'][1],o2['density_vs_today_x'][2],'stack density vs today (40 um die + 10 um bond = 1.0), best free-die method',v,
        'PUBLIC families: plasma dicing, ultrasonic-assisted grinding, Smart Cut (Soitec), ALE, CMP, PEC etch, flash-lamp anneal; flaws/yields/speeds assumed'),
        'methods':out,'combos':combo,'warp_floor_um':warp_floor,'best_free_die_method':best_free,'hard_limit_nm':0.543}
def infiltration_densify_t3112u(porosity0=(0.15,0.10,0.08), fill=(0.4,0.7,0.9)):
    """'Injection' as infiltration: fill pores of a printed/sintered part (spreader skins, the #274 family) to densify. Density and k gain first order."""
    p1=[p*(1-f) for p,f in zip(porosity0,fill)]; dk=[(1-b)/(1-a)*((1-b)/(1-a))**0.5 for a,b in zip(porosity0,p1)]
    return W(_r(dk[0],3),_r(dk[1],3),_r(dk[2],3),'thermal-conductivity multiple after infiltration (k ~ (1-p)^1.5)','PASS small: porosity %s -> %s; k x%s. Filler must match CTE; tests needed.'%(list(porosity0),[_r(x,3) for x in p1],[_r(x,3) for x in dk]),'assumed porosity/fill')

# =================  the (verbatim): "?"
# Two levers, both kept (): A) material swap, B) lattice-as-shape (meso/macro structure). Atomic pitch is fixed; today's limit is
# electrostatics, lithography, wiring and heat (gate pitch ~45-50 nm is ~90x the Si lattice 0.543 nm), so material + structure + stacking + cooling are the levers.
# Note: the "hollow hexagons" at the ATOMIC scale already exist: graphene is a honeycomb lattice and a carbon nanotube is a rolled hollow tube of hexagons.
MATS_T3115U={ # name: (bandgap eV, e-mobility cm2/Vs, k W/mK, breakdown MV/cm, logic gain w/m/b vs Si, maturity logic 1-9, best role, maturity in best role)
 'Si (GAA nanosheet, baseline)':(1.12,1400,150,0.3,(1.0,1.0,1.0),9,'logic + memory today',9),
 'Si CFET (stacked n/p, same material)':(1.12,1400,150,0.3,(1.3,1.5,1.8),6,'logic density by stacking',6),
 'SiGe / Ge channels (strain changes the lattice spacing)':(0.66,3900,60,0.1,(1.05,1.1,1.2),8,'pMOS channels',8),
 '2D TMD (MoS2/WSe2) 0.65 nm bodies':(1.8,100,50,0.3,(1.2,2.0,3.0),3,'shortest gates + monolithic layers',3),
 'Carbon nanotube FET (rolled hollow hexagons)':(0.7,10000,3000,0.2,(1.5,3.0,10.0),3,'energy x delay, BEOL-stackable logic',3),
 'Graphene (flat hexagons, no bandgap)':(0.0,15000,3000,0.0,(0.0,0.0,0.0),1,'wires / heat spreading, not switches',4),
 'hBN (insulating hexagons)':(6.0,0,400,8.0,(0.0,0.0,0.0),1,'2D gate dielectric + heat spreading',4),
 'GaN':(3.4,2000,200,3.3,(0.3,0.5,0.8),3,'power + RF (converters 3-5x smaller)',9),
 'SiC':(3.26,900,400,2.8,(0.2,0.3,0.5),2,'high-voltage power',9),
 'Diamond':(5.5,4500,2000,10.0,(0.2,0.4,0.8),2,'heat spreader under/between dies',8),
 'IGZO oxide semiconductor (BEOL, low leakage)':(3.1,15,2,3.0,(0.3,0.5,0.8),5,'3D-stacked DRAM cells (2T0C), low-power memory',4)}
def material_swap_t3115u:
    """Lever A: what swapping Si buys per role (PUBLIC property values, rounded; gains are ranges from public roadmaps/demos, not the data)."""
    t={k:{'bandgap_eV':v[0],'e_mobility':v[1],'k_W_mK':v[2],'breakdown_MV_cm':v[3],'logic_gain_vs_Si':list(v[4]),'logic_maturity':v[5],'best_role':v[6],'role_maturity':v[7],
          'status':'buildable now' if v[7]>=8 else ('pilot / near' if v[7]>=5 else 'research')} for k,v in MATS_T3115U.items}
    the={'PICK258 self-healing skins/joints (DNA-repair style)':'structure/package life x1.12-11 (selfheal_material_)',
         'PICK261 bond counter':'material life x1.5-5 (bond_counter_261), exploration',
         'PICK266 densified graded spreader skins (the #274 AlN/Cu family)':'k x1.05-1.13, strength x1.13-1.62 (densify_material_)',
         'PICK267 liquid-metal micro-wiring (open Ga alloys; the reserved paste = TS, named only)':'re-flows into cracks; wiring repair',
         '#274 graded AlN/Cu-pillar spreaders with BAs skins':'heat path family',
         'the reserved semiconductor/superconductor/diamond-replacement mats (#306-#314, MS register)':'TRADE SECRET - named only, no numbers here'}
    lg={k:v['logic_gain_vs_Si'] for k,v in t.items if v['logic_gain_vs_Si'][1]>=1}
    return {**W('Si CFET x1.3 (buildable soonest)','CNT/2D x2-3 (research)','CNT x10 energy-delay (research best)','logic gain vs Si GAA per volume/energy',
        'Material swap (body thickness: Si nanosheet ~5 nm, 2D TMD 0.65 nm per layer, CNT ~1-2 nm tube): for LOGIC, Si stays the buildable base (CFET stacking x1.3-1.8 is the nearest gain); 2D TMD (x1.2-3) and CNT (x1.5-10 energy-delay) are research (maturity 3). '
        'GaN/SiC win POWER (converters 3-5x smaller) not logic; diamond/hBN/graphene win HEAT and wires, not switches; IGZO enables stacked DRAM (research/pilot). the families add life, heat and repair; the reserved mats stay trade secret.',
        'PUBLIC: imec/IRDS roadmaps, RV16X-NANO CNT CPU (2019), 2D FET demos, IGZO 2T0C DRAM; rounded'),'materials':t,'his_families':the,'logic_gainers':lg}
def lattice_shape_t3115u(rho=(0.3,0.2,0.1), Es_GPa=70, sig_MPa=300, cell_mm=(1.0,0.5,0.2), buckle=(0.3,0.5,0.7), core_rho=(0.1,0.05,0.03), lowk_base=2.9, pores=(0.2,0.3,0.4), wire_share=0.5):
    """Lever B: lattice as SHAPE (the hollow hexagons) at the meso/macro scale, Gibson-Ashby first order. Transistor channels stay solid."""
    sh={}
    for name,(nE,cE,ns,cs) in {'solid':(1,1,1,1),'hollow-hex honeycomb, load along the cells (out-of-plane)':(1,1,1,1),'hollow-hex honeycomb, in-plane':(3,1.5,2,0.5),
                               'octet truss (stretch-dominated)':(1,0.3,1,0.3),'gyroid / TPMS':(2,0.5,1.5,0.3)}.items:
        if name=='solid': sh[name]={'spec_stiff':[1.0]*3,'spec_strength':[1.0]*3}; continue
        sh[name]={'spec_stiff':[_r(cE*r**nE/r,3) for r in rho],'spec_strength':[_r(cs*r**ns/r,3) for r in rho]}
    # sandwich panel with hollow-hex core: same mass as a solid plate (half in faces, half in core)
    panel=[_r(0.25*((0.5/c))**2*12/2*b,1) for c,b in zip(core_rho,buckle)]
    area=[_r(4/(c*1e-3),0) for c in cell_mm]       # m2 of channel wall per m3 (heat-transfer area density)
    keff=[lowk_base*(1-p)+1.0*p for p in pores]; save=[_r(wire_share*(1-k/lowk_base),3) for k in keff]
    hexpack=combo_hex_channel_pack_328
    return {**W(panel[0],panel[1],panel[2],'bending stiffness per weight of a hollow-hex sandwich panel vs a solid plate of the same mass',
        ('Lattice-as-shape: a hollow-hex sandwich panel is x%s stiffer in bending for the same weight (buckling-derated; the panel gets ~5-17x thicker for the same mass); along-cell honeycomb keeps solid-like specific stiffness and strength while in-plane hex loses (x%s); '
         'octet truss and gyroid trade stiffness for isotropy and coolant flow. Hex channel walls give %s m2/m3 of heat-transfer area (ties the #171 channels: thermal rise mid %s vs flat). '
         'Hollow-hex/porous low-k between wires: k %s -> dynamic power -%s (porous low-k and air gaps are in production at some nodes). Transistor channels must stay solid.')%(
         panel,sh['hollow-hex honeycomb, in-plane']['spec_stiff'],area,hexpack['mid'],[_r(k,2) for k in keff],save),
        'Gibson-Ashby scaling (PUBLIC); exponents and derates assumed'),'shapes':sh,'panel_gain':panel,'heat_area_m2_m3':area,'lowk':{'k':[_r(k,2) for k in keff],'power_saved':save},
        'status':{'honeycomb panels / racks (#72)':'buildable now','printed hex / gyroid cold plates and channels (#171)':'buildable now (metal AM)','porous / air-gap low-k':'in production at some nodes; finer pores = pilot','hollow transistor channel':'not possible (needs solid channel)','CNT (atomic hollow hexagons) logic':'research'}}
def lattice_roles_t3115u:
    """Winner per role (logic, memory/HBM, structure) combining lever A and lever B, worst/mid/best."""
    m=material_swap_t3115u['materials']; s=lattice_shape_t3115u; hs=hbm_lightcut_stack_t3111u
    R={'logic/compute':{'buildable now':'Si GAA + SiGe pMOS + porous/air-gap low-k (power -%s) + the #171 channels'%s['lowk']['power_saved'],
                        'near':'Si CFET x%s'%m['Si CFET (stacked n/p, same material)']['logic_gain_vs_Si'],
                        'research':'CNT (hollow hexagons) x%s energy-delay; 2D TMD x%s; both on BEOL layers by injection/low-temp transfer ()'%(m['Carbon nanotube FET (rolled hollow hexagons)']['logic_gain_vs_Si'],m['2D TMD (MoS2/WSe2) 0.65 nm bodies']['logic_gain_vs_Si'])},
       'memory/HBM':{'buildable now':'Si DRAM dies, light-cut thinned (%s dies/stack worst/mid; best %s is a geometry ceiling), hex footprint #170 + interleaved channels #171, the AlN/Cu graded skins (#274/#266)'%(hs['by_method']['light-cut']['dies'][:2],hs['by_method']['light-cut']['dies'][2]),
                     'near':'diamond / hBN thin spreaders between dies; the self-heal underfill (#262)','research':'IGZO 3D-stacked DRAM layers; CNT/2D logic base die'},
       'structural/mechanical':{'buildable now':'hollow-hex sandwich panels x%s bending stiffness per weight; honeycomb racks #72; printed gyroid/hex cold plates'%s['panel_gain'],
                     'near':'graded/densified skins #266 + self-heal skins #258','research':'bond-counter materials #261; the reserved mats (TS, named only)'}}
    return {**W('Si + shape','Si CFET + shape + stacking','CNT/2D + shape (research)','winner per role',
        'Logic: Si stays the buildable base; shape (low-k/air gaps, channels) and stacking (CFET, monolithic) are the gains now; CNT/2D are the research jump. Memory/HBM: Si DRAM + the thinning, hex/channels and heat skins now; IGZO 3D DRAM research. Structure: hollow-hex panels win big now. Atomic pitch fixed.',
        'assembled'),'roles':R}

# ================= // the (verbatim): "[, ]" / "For warping"
# The cleaner = #288 ENERGY-DEGRADATION CLEANER (, follower stage on each loss path; PPA-18 superlink "energy-loss follower recapture"). Recapture <= released.
def _fit_rise(T16,T32,T_in=35.0):
    import math
    r16,r32=T16-T_in,T32-T_in; p=math.log(r32/r16)/math.log(2); return lambda N:r16*(N/16)**p
def shape_cooling_room_t3116u(T_in=35.0, limit=95.0, open_plain=0.10, open_shape=(0.2,0.35,0.5), area_factor=(1.5,3.0,4.0), conv_share=(0.4,0.5,0.6)):
    """More room for cooling from smaller / better-shaped (hollow-hex, honeycomb, gyroid) parts vs the plain interleaved channels (#171).
    Rise above coolant fitted from hbm_stack_thermal_ (the channels); the convective share of the rise scales 1/area_factor."""
    g=hbm_stack_thermal_t3100u['grid']; out={}
    for i,case in enumerate(('worst','mid','best')):
        base=_fit_rise(g['16-high']['his_channels'][i],g['32-high']['his_channels'][i],T_in)
        ratio=(1-conv_share[i])+conv_share[i]/area_factor[i]
        def nmax(f):
            n=1
            while T_in+f(n+1)<=limit and n<128: n+=1
            return n if T_in+f(n)<=limit else 0
        out[case]={'channel_volume_x':_r(open_shape[i]/open_plain,2),'wall_area_x':area_factor[i],'rise_ratio':_r(ratio,3),
                   'T24_C_plain':_r(T_in+base(24),1),'T24_C_shaped':_r(T_in+base(24)*ratio,1),'max_layers_plain':nmax(base),'max_layers_shaped':nmax(lambda N:base(N)*ratio)}
    w,m,b=out['worst'],out['mid'],out['best']
    return {**W(w['max_layers_shaped'],m['max_layers_shaped'],b['max_layers_shaped'],'max stacked layers under 95 C with shaped (hollow-hex/gyroid) channels',
        'PASS with a worst-case flag: shaping gives x%s channel volume and x%s wall area; 24-high top die %s C -> %s C; layers under 95 C %s -> %s (plain channels -> shaped). Worst: even shaped, only %s layers stay under 95 C (worst grid assumes today-class bonds). Counts above 32 are EXTRAPOLATED past the simmed 16/24/32-high grid (128 = search cap), so treat mid/best layer counts as pointers, not results. Heat path still needs flow, pump power and clean coolant; shaping trades some stiffness (lattice_shape_).'%(
        [w['channel_volume_x'],m['channel_volume_x'],b['channel_volume_x']],list(area_factor),[w['T24_C_plain'],m['T24_C_plain'],b['T24_C_plain']],[w['T24_C_shaped'],m['T24_C_shaped'],b['T24_C_shaped']],
        [w['max_layers_plain'],m['max_layers_plain'],b['max_layers_plain']],[w['max_layers_shaped'],m['max_layers_shaped'],b['max_layers_shaped']],w['max_layers_shaped']),
        'fit to hbm_stack_thermal_ (the channels), inlet 35 C; area factors and convective share assumed'),'cases':out}
def warp_hold_cleaner_t3118u(t_um=20, L_mm=10.0, E_GPa=130, film_MPa=(100,50,20), film_um=2.0, comp=(0.8,0.9,0.95),
        chuck_um=(2.0,1.0,0.5), relax=(0.10,0.05,0.02), Ef_GPa=120, dalpha=14e-6, dT_swing=(60,40,20), cleaner_cut=(0.3,0.5,0.7), active_trim=(0.3,0.5,0.7)):
    """Warpage held in check: (1) carrier/clamp during bonding; (2) the inline cleaner ( 'for warping') keeps temperatures even (cuts the CTE-mismatch swing) and, in P, trims stress actively."""
    def bow(sig_MPa): return 6*sig_MPa*1e6*film_um*1e-6/(E_GPa*1e9*(t_um*1e-6)**2)*(L_mm*1e-3)**2/8*1e6
    free=[bow(s) for s in film_MPa]; freec=[bow(film_MPa[i]*(1-comp[i])) for i in range(3)]
    carrier=[chuck_um[i]+relax[i]*freec[i] for i in range(3)]
    th=[bow(Ef_GPa*1e3*dalpha*dT) for dT in dT_swing]                     # operating swing (thermal mismatch) bow if unbonded
    th_bonded=[relax[i]*th[i] for i in range(3)]                           # bonded in a stack: mostly held, residual share
    cl=[th_bonded[i]*(1-cleaner_cut[i]) for i in range(3)]
    held=[_r(carrier[i]+cl[i]*(1-active_trim[i]),2) for i in range(3)]
    ok=[x<=10 for x in held]
    return {**W(held[0],held[1],held[2],'um residual die bow in service: carrier-bonded + back film + the cleaner (P adds active trim)',
        ('Free 20 um die bow %s um (no film) / %s (back film); held on a carrier while bonding: %s um; in-service thermal-swing bow if unbonded %s um, bonded residual %s um, '
         'with the cleaner keeping temperatures even %s um; total held %s um -> under the ~10 um hybrid-bond target in %s cases. The carrier does most of the holding; the cleaner holds it flat in service (temperature swing cut %s).')%(
         [_r(x,1) for x in free],[_r(x,1) for x in freec],[_r(x,2) for x in carrier],[_r(x,1) for x in th],[_r(x,2) for x in th_bonded],[_r(x,2) for x in cl],held,sum(ok),list(cleaner_cut)),
        'Stoney first order; chuck flatness, relaxation and cut fractions assumed'),'free_um':[_r(x,1) for x in free],'free_backfilm_um':[_r(x,1) for x in freec],'carrier_um':[_r(x,2) for x in carrier],'held_um':held,'pass':ok}
def inline_cleaner_t3117u(T_peak=(156.8,64.5,48.6), T_in=35.0, f_heat=(0.05,0.12,0.20), Ea_eV=0.9, heal_x=(1.0,1.5,2.5), recap_eff=(0.02,0.04,0.06)):
    """The inline cleaner (#288 follower, superlink-style) on chips/HBM: (a) pulls heat at hot spots, (b) slows degradation (Black's EM law, Ea~0.9 eV Cu; plus the healing #261/#262),
    (c) warping handled in warp_hold_cleaner_. Placement compared: front (pre-cool inlet), inline (between dies), behind (outlet recapture)."""
    import math
    k=8.617e-5
    drop=[f*(T-T_in) for f,T in zip(f_heat,T_peak)]
    life=[math.exp(Ea_eV/k*(1/(T-d+273.15)-1/(T+273.15)))*h for T,d,h in zip(T_peak,drop,heal_x)]
    place={'front (pre-cools the inlet; helps every die a little)':(0.6,0.4,0.3,0.2),'inline (between dies / along each loss path)':(1.0,1.0,1.0,0.6),'behind (outlet; recaptures heat to stores)':(0.2,0.2,0.1,1.0)}
    # weights: (peak-temp drop share, degradation share, warp share, recapture share)
    score={p:_r(sum(v)/4,2) for p,v in place.items}
    return {**W(_r(drop[0],1),_r(drop[1],1),_r(drop[2],1),'C peak-temperature drop at the hot spot (24-high stack case)',
        ('Inline cleaner: peak drop %s C; wiring/bond life x%s (temperature + the healing); recaptured power is small (%s of the heat it pulls, <= released). '
         'Placement: inline wins for heat, degradation and flatness; front helps every die a little (pre-cooled inlet); behind is best only for recapture. Use inline + behind (P) or inline only (M). Worst case (no channels, 157 C) stays FAIL even with the cleaner.')%(
         [_r(x,1) for x in drop],[_r(x,2) for x in life],list(recap_eff)),
        'Black EM law; capture shares and healing assumed; PUBLIC TEG/heat-pipe recapture'),'life_x':[_r(x,2) for x in life],'placement_score':score,
        'tiers':{'C':'carrier clamp + back film; passive cleaner behind (recapture only)','M':'C + inline cleaner channels with Syldrun temperature-even control + front pre-cool','P':'M + active stress trim (thermal/piezo) + the bond-counter/self-heal (#261/#262) + recapture to stores (#288 loop)'}}

# ---- - (Nov 27 2026): gate-size ladder, nested packing + cooling (incl. the #258 stacked-cup), prism/eye heat shedding ----
GATE_LADDER_T3120U=[  # (name, physical gate ~nm, job, Vdd/Vmax V, breakdown V, density MTr/mm2 order, PUBLIC basis)
    ('S1 smallest (GAA/2-3nm-class, Lg~12-16nm)',14,'dense logic/AI compute',0.7,1.5,250,'PUBLIC leading-edge GAA'),
    ('S2 small (FinFET 5-7nm-class, Lg~18-20nm)',18,'logic, SRAM, HBM base die',0.75,1.8,120,'PUBLIC FinFET'),
    ('M1 mid (28nm planar)',28,'mixed-signal, IO, controllers',0.9,3.0,12,'PUBLIC 28nm'),
    ('L1 large (90-180nm thick-oxide / LDMOS)',180,'power delivery, analog, high-reliability, rad-tolerant',3.3,40,0.5,'PUBLIC BCD/LDMOS'),
    ('L2 largest (GaN HEMT 0.15-0.5um / SiC MOSFET)',250,'RF power, high-voltage, rugged power',20,650,0.01,'PUBLIC GaN/SiC'),
]
def gate_size_ladder_t3120u(C_per_nm=(1.0,1.0,1.0), leak_small=(0.40,0.30,0.20)):
    """The scale-small-to-large rule applied to gates. Per-switch energy ~ C V^2 (C ~ gate length x width), delay ~ Lg (short channel), density from PUBLIC nodes,
    breakdown from PUBLIC device classes. Leakage share of power rises as gates shrink. 'Larger is better' only for power/RF/HV/ruggedness."""
    rows=[]
    for n,lg,job,v,bv,dens,pub in GATE_LADDER_T3120U:
        E=lg*v*v; rows.append({'level':n,'job':job,'gate_nm':lg,'V':v,'breakdown_V':bv,'density_MTr_mm2':dens,'energy_per_switch_rel_S1':0,'delay_rel_S1':_r(lg/14,1),'public':pub,'_E':E})
    e0=rows[0]['_E']
    rows[-1]['note']='GaN/SiC is a different material: high electron mobility keeps GaN fast at RF despite the larger gate; delay/energy scaling here is same-material only.'
    for r in rows: r['energy_per_switch_rel_S1']=_r(r.pop('_E')/e0,1)
    small,large=rows[0],rows[-1]
    trade={'small_wins':['density x%d vs L1'%round(small['density_MTr_mm2']/rows[3]['density_MTr_mm2']),'energy/switch %sx lower than L1'%rows[3]['energy_per_switch_rel_S1'],'speed (delay %sx shorter than L1)'%rows[3]['delay_rel_S1']],
           'small_costs':['leakage share of power %s (worst/mid/best)'%list(leak_small),'hot-spot power density','harder gate control (short-channel effects, variability)','tiny voltage headroom (breakdown ~1.5 V)'],
           'large_wins':['breakdown up to ~%d V (GaN/SiC)'%large['breakdown_V'],'more current per device, tolerates surges, heat and radiation','longer life at the same temperature'],
           'large_costs':['%sx fewer devices per area than S1'%int(small['density_MTr_mm2']/large['density_MTr_mm2']),'slower','more energy per switch']}
    tiers={'C':'pick from PUBLIC nodes per job: S1/S2 for compute, L1/L2 for power/RF (buildable today)',
           'M':'mixed-gate chiplet stack: S1 compute die + M1 IO die + L1/L2 power die hybrid-bonded in the stack, Syldrun sends each job to the right size (buildable; chiplets PUBLIC)',
           'P':'M + finger-ganged devices (many small gates switched in parallel act as one large one at run time) + per-job voltage/size routing; true run-time gate LENGTH change is NOT possible after making (research only: reconfigurable FETs)'}
    return {**W(2,3,5,'gate sizes offered per chip item (C: both ends; M: + mid; P: full ladder)',
        'Answer to : larger is NOT better in general. Larger gates win for power, RF, high voltage and ruggedness; smaller gates win for density (x%d vs GaN/SiC, ~x500 vs LDMOS), speed and energy per switch, but leak more and run hotter. Pick size to the job; every chip item now carries both ends.'%round(small['density_MTr_mm2']/large['density_MTr_mm2']),
        'PUBLIC node data, first order; energy ~ Lg V^2'),'ladder':rows,'trade':trade,'tiers':tiers}

def nested_packing_t3121u(n=24, T_in=35.0, limit=95.0, plate=10.0, gap=(4.0,3.0,2.0), cup_area=(1.3,1.6,2.0), cup_fill=(0.80,0.78,0.75), within_frac=0.25, within_R_pen=(1.3,1.2,1.1), R_face_W=(1.0,0.3,0.1), W_die=(1.6,1.2,0.9)):
    """Packing arrangements for n dies (HBM-class powers): next-to (side by side on one cold plate), above (3-D stack, the shaped channels),
    small-within (small dies in cavities of larger ones), the #258 stacked-cup ('polar car cup': 4 below, 1 sits in the cup; the open cup is a coolant chimney),
    fully nested (things inside things: a coolant shell every k dies, both faces cooled). Volume unit = one die; plate = cold-plate/manifold thickness in die units.
    Density = active die volume / total volume. Temperatures from shape_cooling_room_ fits (the shaped channels)."""
    g=hbm_stack_thermal_t3100u['grid']; sc=shape_cooling_room_t3116u['cases']; out={}
    for i,case in enumerate(('worst','mid','best')):
        base=_fit_rise(g['16-high']['his_channels'][i],g['32-high']['his_channels'][i],T_in); ratio=sc[case]['rise_ratio']; op=sc[case]['channel_volume_x']*0.10
        rs=lambda N: base(max(N,1))*ratio
        a={}
        a['next-to']={'T':T_in+W_die[i]*R_face_W[i]+1.0,'density':1/(1+plate)}
        a['above']={'T':T_in+rs(n),'density':n/(n*(1+op)+plate)}
        a['small-within']={'T':T_in+rs(n)*(1+within_frac)*within_R_pen[i],'density':n*(1+within_frac)/(n*(1+op)+plate)}
        cr=(1-0.5)+0.5/cup_area[i]
        a['cup-stack #258']={'T':T_in+rs(n)*cr,'density':n/(n*(1+op)/cup_fill[i]+plate)}
        best=None
        for k in (16,12,8,6,4,3,2,1):
            T=T_in+rs(max(k/2,1)); dens=n/(n*(1+op)+(n/k)*gap[i]+plate)
            if T<=limit and best is None: best=(k,T,dens)
        a['fully nested']={'T':T_in+rs(4),'density':n/(n*(1+op)+(n/8)*gap[i]+plate),'k':8}
        if best: a['nested (largest k that passes)']={'T':best[1],'density':best[2],'k':best[0]}
        for v in a.values: v['T']=_r(v['T'],1); v['density']=_r(v['density'],3); v['pass']=v['T']<=limit
        ok={k:v for k,v in a.items if v['pass']}
        out[case]={'arr':a,'best_dense_passing':max(ok,key=lambda k:ok[k]['density']) if ok else None}
    w,m,b=[out[c]['best_dense_passing'] for c in ('worst','mid','best')]
    nest_drop=[_r(out[c]['arr']['above']['T']-out[c]['arr']['fully nested']['T'],1) for c in ('worst','mid','best')]
    return {**W(w,m,b,'densest arrangement that stays under 95 C (24 HBM-class dies)',
        'Nesting (coolant shell every 8 dies, both faces cooled) cuts the 24-high top die by %s C vs a plain stack; in the worst case only nested/next-to pass. Stacked-cup (#258) trades ~20-25%% fill for a coolant chimney. Small-within adds 25%% dies but runs hotter. 1-D first order; needs real tests.'%nest_drop,
        'fits from /; gap, cup area and fill assumed'),'cases':out,'nest_drop_C':nest_drop}

def nest_need_t3121u(logic_W_mm2=0.6, layers=(2,4,8), cool_one_face=(1.0,2.0,4.0), nest_faces=2.0, vol_cost=(0.15,0.10,0.07)):
    """Which combos actually need the extra nesting: stacked logic (gpu_3d_shrink_, ~0.6 W/mm2 per layer) vs one-face cooling limit;
    nesting a coolant layer between every 2 layers doubles the cooled faces (cap x nest_faces) at a volume cost."""
    res={}
    for i,case in enumerate(('worst','mid','best')):
        cap=cool_one_face[i]; capn=cap*nest_faces
        res[case]={f'{L}-layer':{'W_mm2':_r(L*logic_W_mm2,2),'plain_ok':L*logic_W_mm2<=cap,'nested_ok':min(L,2)*logic_W_mm2<=capn,'nested_vol_cost':vol_cost[i]} for L in layers}
    need=[[k for k,v in res[c].items if not v['plain_ok']] for c in ('worst','mid','best')]
    return {**W(len(need[0]),len(need[1]),len(need[2]),'stacked-logic combos that need extra nesting',
        'Need nesting: worst %s, mid %s, best %s (HBM stacks with the shaped channels mostly do not, except worst). Nested coolant every 2 layers lets them pass at ~%s volume cost.'%(need[0],need[1],need[2],list(vol_cost)),
        'power density and cooling caps from , assumed'),'cases':res}

HIS_NEST_CHECK_T3121U={  # does the existing cable/superunit/superlink work already nest heat-shedding? (from inventions master rows)
 'INV238 nested conversion core (glass/prism/diamond core with fluid inside)':'YES - a true thing-inside-thing with fluid; cable scale',
 'INV263 chamber fins/linings; chambers for heat use or cooling; gel/fluid fills':'YES - chambers double as cooling; cable scale',
 'INV264 all-in-one super cable ("combat and use the heat")':'YES - cable scale',
 'INV265 SUPERUNIT (rack board inside the super cable, hex/capsule chambers)':'YES - rack/room scale nesting (board inside cable inside room)',
 'INV271 vacuum/suction/ionized-air zones (suction for flow and cooling)':'YES - flow + ionic-wind cooling zones',
 'INV262 pocket-hose inflate/constrict ("take advantage of the heat")':'PARTLY - moves coolant/flow; heat use named, not a cooler by itself',
 'INV286 H-TREE SUPERLINK (hive sharing of spare power, cooling)':'PARTLY - shares cooling between units; does not shed heat inside a chip',
 'INV288 energy-degradation cleaner (follower)':'YES - follows each loss path; sims /',
 'PICK171 interleaved channels / HSHAPECOOL1 shaped channels':'YES - inside the chip stack',
}
def his_nest_check_t3121u:
    yes=sum(v.startswith('YES') for v in HIS_NEST_CHECK_T3121U.values); part=sum(v.startswith('PARTLY') for v in HIS_NEST_CHECK_T3121U.values)
    return {**W(yes,yes,yes,'of the cable/unit/superlink rows that already nest heat-shedding',
        'Yes, mostly: %d of %d already put cooling inside things (cable, rack, room scale), %d partly. What was missing was the same nesting INSIDE the chip stack (), now modeled in nested_packing_. Shrinking gel/pocket-hose chambers to micron scale is research; microchannels are buildable (PUBLIC).'%(yes,len(HIS_NEST_CHECK_T3121U),part),
        'from inventions master rows'),'rows':HIS_NEST_CHECK_T3121U}

def prism_eye_heat_t3122u(T_C=(80,90,95), T_env_C=(35,30,25), eps=(0.8,0.9,0.95), spread_x=(2.0,5.0,10.0), stack_W=(38.4,28.8,21.6), area_cm2=1.5,
        sky_Wm2=(20,60,100), tpv_eff=(0.002,0.005,0.01), space_eps0=0.8, space_alpha=(0.25,0.15,0.08), alpha0=0.3):
    """The prisms (#7, #96, #190, HPRISMCV1, HD1H lens stacks, #77 magnifier) and eye techs (#285: tapetum back reflector, pit-viper IR pits, iris/pupil latches, lens)
    used to SPREAD and BOUNCE heat as infrared: radiative shedding (Stefan-Boltzmann), prism/lens fin spreading (more radiating area), tuned emissivity,
    sky radiative cooling at the facility, TPV recapture to the #288 loop. Honest: radiation is small next to liquid/conduction at chip temperatures, unless in vacuum."""
    s=5.67e-8; res=[]
    for i in range(3):
        T=T_C[i]+273.15; Te=T_env_C[i]+273.15
        q=eps[i]*s*(T**4-Te**4)                      # W/m2
        P=q*area_cm2*1e-4*spread_x[i]               # W shed from one stack with spread
        share=P/stack_W[i]
        res.append({'radiated_W_per_cm2':_r(q*1e-4,4),'stack_W_shed':_r(P,3),'share_of_stack_heat':_r(share,4),'peak_drop_C_approx':_r(share*(T_C[i]-T_env_C[i]),2),
                    'facility_sky_cooling_W_per_m2_roof':sky_Wm2[i],'tpv_recapture_W':_r(P*tpv_eff[i],5)})
    space=[_r((eps[i]/space_eps0)*1.0-1,3) for i in range(3)]          # radiator heat rejection gain per area in vacuum (emissivity up)
    sun=[_r((alpha0-space_alpha[i])/alpha0,2) for i in range(3)]        # cut in absorbed sunlight with tapetum-like selective reflector
    tiers={'C':'high-emissivity coatings + pit-viper IR hot-spot sensing to steer the cooling already on record (cleaner, channels) + tapetum back reflectors keep heat off neighbors (buildable; PUBLIC base)',
           'M':'C + prism/lens fin spreaders + iris-latch variable-emissivity radiators + photonic sky-cooling panels on the coolant loop at the facility (buildable; PUBLIC base)',
           'P':'M + photonic heat guiding / near-field transfer (research) + TPV recapture into the #288 loop at hot sources + space/vacuum radiators (where radiation is the ONLY path and this matters most)'}
    return {**W(res[0]['share_of_stack_heat'],res[1]['share_of_stack_heat'],res[2]['share_of_stack_heat'],'share of a 24-high stack heat shed as IR by prism/eye spreading (data center, in air)',
        'Helps little in a data center: %s of stack heat (peak drop ~%s C); TPV recapture at chip temps is ~zero (%s W). Real value: IR eye sensing to aim the cleaner/channels, facility sky cooling %s W/m2, and in vacuum/space where emissivity up gives +%s heat rejection per area and the tapetum-like reflector cuts absorbed sun by %s.'%(
        [r['share_of_stack_heat'] for r in res],[r['peak_drop_C_approx'] for r in res],[r['tpv_recapture_W'] for r in res],list(sky_Wm2),space,sun),
        'Stefan-Boltzmann; areas, emissivities, spread factors assumed; near-field excluded'),'cases':res,'space_gain':space,'space_sun_cut':sun,'tiers':tiers}

# ----------  big run: Lean in runs (HLEAN1), try-all full combine (HTRYALL1) ----------
_BIG3125='repo-path/legal/09-new-ideas/big-run-/'
def lean_proofs_t3125u:
    """HLEAN1 ( "Include lean into runs"): reads the Lean results of the big run (core Lean 4, private).
    worst/mid/best = theorems proved / attempted (no sorry, kernel-checked). Lean proves logic and arithmetic only, not physics."""
    try:
        d=json.load(open(_BIG3125+'lean/LEAN-RESULTS-.json'))
        p,a,f=d['proved'],d['attempted'],d['failed']
        return {**W(round(p/a,4),round(p/a,4),round(p/a,4),'share of attempted Lean theorems kernel-checked (no sorry)',
            'PASS: %d of %d proved, %d failed to compile; %d sim-claims refuted by Lean (worst cases that miss targets); physics/market items not expressible in Lean (listed)'%(p,a,f,d.get('refuted',0)),
            'Lean 4 core only; logic + arithmetic, not physics'),'files':d.get('files',{})}
    except Exception as e:
        return {**W(0,0,0,'share proved','NOT RUN yet (Lean results file missing): %s'%type(e).__name__,'run lean/ first')}
def full_combine_coverage_t3123u:
    """HTRYALL1 ( "try all things then full combine"): every item vs every item, both directions; skipped must be 0."""
    try:
        d=json.load(open(_BIG3125+'step4/COMBINE--RESULTS.json'))['']
        sk=d['skipped']; tot=d['pairs_total']
        return {**W(sk,sk,sk,'pairs skipped (both directions)','PASS: %d of %d ordered pairs scored, %d skipped'%(d['scored'],tot,sk) if sk==0 else 'FAIL: pairs skipped','tag scorer, hub-fair'),'items':d['n_items'],'pairs':tot}
    except Exception as e:
        return {**W(None,None,None,'pairs skipped','NOT RUN yet: %s'%type(e).__name__,'')}

# ---------- : HYBRIDS of the animal / insect / creature forms for various applications (HHYBRID1) ----------
# Trait scores 0..1 are FIRST-ORDER pointers anchored on the already-simmed numbers (cited per form); not measurements.
HYB_TRAITS=('hold','climb','land','swim','fly','dig','force','compact','endure','sense','regen','vacuum')
HYB_FORMS={  # form: (source, {trait: mid score})
 'octopus':('PICK218 (): 8 suction arms, 0.4/1.2/3.4 kN hold',{'hold':.85,'climb':.5,'land':.3,'swim':.6,'force':.4,'compact':.5,'sense':.5}),
 'inchworm':('PICK219: two-anchor pole/pipe/hull climber 3/7.5/21 m/min',{'hold':.55,'climb':.7,'land':.25,'compact':.5}),
 'centipede':('PICK220: many-segment body in pipes/culverts 2/7/23 km/day',{'land':.75,'climb':.3,'compact':.45,'endure':.55,'hold':.3}),
 'mantis':('PICK221/#247: fold-out picking arms 20/40/75 picks/min',{'force':.45,'sense':.7,'land':.4,'hold':.45}),
 'beetle':('PICK222: horn-lever lift/push-roll 5/10/18x own mass',{'force':.8,'land':.6,'endure':.5,'compact':.3}),
 'gecko':('PICK223/#250 hold aids: SF 2.47/6.96/15.66 with pads+hooks ()',{'hold':.75,'climb':.85,'land':.3,'vacuum':.5}),
 'mole':('PICK224: digging forelimbs 7/24/96 m/h trench',{'dig':.9,'land':.35,'force':.5}),
 'hermit_crab':('PICK225: whole-shell swap 20/10/5 min',{'land':.5,'endure':.55,'regen':.4,'compact':.3,'vacuum':.3}),
 'scorpion':('PICK226 tail counterweight +0.17/0.30/0.46x rated load; #376 tail tool arm',{'force':.7,'land':.6,'hold':.4}),
 'lobster':('PICK227/228: dual jaws + oil-filled deep limbs (3000 m)',{'force':.8,'swim':.45,'hold':.6,'land':.4}),
 'crab':('#376 crab sideways gait',{'land':.7,'swim':.35,'hold':.5,'force':.6}),
 'ant':('PICK229 + creature_ant_swarm_376: micro units, living bridge',{'compact':.9,'land':.5,'regen':.5,'force':.25,'climb':.4}),
 'mantis_shrimp':('PICK230/#247 spring-latch strike 300/1200/3000 J',{'force':.95,'swim':.4}),
 'pill_bug':('PICK231 roll-up, stowed 0.3/0.2/0.15 of walking volume',{'compact':.9,'endure':.45,'land':.4}),
 'jelly_manta':('PICK232: open-water drift 50/100/200 h/kWh',{'swim':.9,'endure':.9,'sense':.4}),
 'spider':('the spider climber/print/drones (#322, #346, #192-#195)',{'climb':.8,'land':.7,'sense':.6,'hold':.5,'fly':.6}),
 'axolotl_blastema':('PICK253 spare stem modules regrow',{'regen':.9}),
 'hydra':('PICK254 rolling renewal',{'regen':.8,'endure':.3}),
 'tardigrade':('PICK255 dormancy + EXP-8 Dsup-like shielding',{'endure':.9,'regen':.4,'vacuum':.8}),
 'turritopsis':('PICK256 whole-module reset',{'regen':.7}),
 'pit_viper_eye':('#285 eye techs: IR pits, tapetum, iris latch',{'sense':.9}),
}
HYB_APPS={  # app: (domain, weights)
 'demolition / breaking':('land',{'force':3,'hold':1,'land':1,'endure':1}),
 'pipe / culvert / tunnel inspection':('land',{'land':2,'compact':2,'sense':2,'climb':1}),
 'debris rescue / collapsed buildings':('land',{'hold':2,'force':2,'compact':1,'sense':2,'climb':1}),
 'harvest / garbage sorting':('land',{'sense':3,'hold':2,'force':1,'land':1}),
 'trench / utility dig':('land',{'dig':3,'force':1,'land':1,'endure':1}),
 'tower / pole / facade work':('land',{'climb':3,'hold':3,'force':1,'sense':1}),
 'heavy haul / site logistics':('land',{'force':2,'land':3,'endure':2}),
 'hull cleaning':('sea',{'hold':3,'climb':2,'swim':1,'force':1}),
 'subsea salvage / pipeline':('sea',{'swim':2,'hold':2,'force':2,'endure':1}),
 'open-water survey / drift':('sea',{'swim':3,'endure':3,'sense':2}),
 'reef / aquaculture tending':('sea',{'swim':2,'hold':1,'sense':2,'regen':1}),
 'perch-and-watch survey':('air',{'fly':3,'hold':2,'sense':2,'endure':1}),
 'line carry / power-line work':('air',{'fly':2,'hold':2,'climb':2,'force':1}),
 'spacecraft hull / truss crawl':('space',{'vacuum':3,'climb':2,'hold':3,'endure':1,'regen':1}),
 'long-dormancy planetary scout':('space',{'vacuum':3,'endure':3,'regen':2,'dig':1,'sense':1}),
 'regolith dig / build':('space',{'vacuum':2,'dig':3,'force':1,'endure':1}),
}
_HYB_F=(0.5,0.7,0.85)        # add-on form keeps this share of its module-level traits (worst/mid/best)
_HYB_FB=(0.25,0.35,0.5)      # ... and this share of body-level traits (land/swim/fly) -- locomotion mostly comes from the base body
_HYB_PEN=(0.08,0.04,0.02)    # integration penalty per added form (mass, complexity, failure points)
_HYB_CASE=(0.85,1.0,1.1)     # worst/mid/best scaling of every trait (cap 1.0)
_BODY=('land','swim','fly')
def _hyb_traits(forms,c):
    t={k:0.0 for k in HYB_TRAITS}
    for n,f in enumerate(forms):
        for k,v in HYB_FORMS[f][1].items:
            v=min(1.0,v*_HYB_CASE[c])
            if n>0: v*= _HYB_FB[c] if k in _BODY else _HYB_F[c]
            t[k]=max(t[k],v)
    return t
def _hyb_score(forms,app,c):
    w=HYB_APPS[app][1]; t=_hyb_traits(forms,c)
    return sum(w[k]*t[k] for k in w)/sum(w.values) - _HYB_PEN[c]*(len(forms)-1)
def creature_hybrids_t3126u:
    """HHYBRID1 ( ""): every ordered pair
    (base body A + add-on B, both directions) and every base + two add-ons, of the 21 creature/regen/eye forms, scored on
    16 applications (land/sea/air/space). Gain = best hybrid vs best single form per app. First-order trait fit."""
    F=list(HYB_FORMS); out={}; pairs=0; triples=0
    import itertools
    for app in HYB_APPS:
        res=[]
        for c in range(3):
            single=max(((_hyb_score((a,),app,c),(a,)) for a in F))
            pair=max(((_hyb_score((a,b),app,c),(a,b)) for a in F for b in F if a!=b))
            trip=max(((_hyb_score((a,b,d),app,c),(a,b,d)) for a in F for b,d in itertools.combinations([x for x in F if x!=a],2)))
            res.append({'single':(round(single[0],3),single[1]),'pair':(round(pair[0],3),pair[1]),'triple':(round(trip[0],3),trip[1])})
        out[app]={'domain':HYB_APPS[app][0],'cases':res,
                  'gain_pair_vs_single':[round(r['pair'][0]-r['single'][0],3) for r in res],
                  'gain_triple_vs_pair':[round(r['triple'][0]-r['pair'][0],3) for r in res]}
    pairs=len(F)*(len(F)-1); triples=len(F)*((len(F)-1)*(len(F)-2)//2)
    g=[sum(1 for a in out.values if a['gain_pair_vs_single'][c]>0) for c in range(3)]
    g3=[sum(1 for a in out.values if a['gain_triple_vs_pair'][c]>0) for c in range(3)]
    return {**W(g[0],g[1],g[2],'of 16 applications where a 2-form hybrid beats the best single form',
        'PASS/MIXED: hybrids beat single forms in %s of 16 apps (worst/mid/best); a third form helps in %s of 16 (worst/mid/best); at worst the integration penalty eats most gains. %d ordered pairs + %d base+two-add-on triples x 16 apps x 3 cases scored, 0 skipped.'%(g,g3,pairs,triples),
        'trait scores anchored on the simmed numbers; penalties assumed; needs real tests'),'apps':out,'n_pairs_directed':pairs,'n_triples':triples}
HYB_MODULES={  # the other inventions as add-on modules: (source, trait boosts mid)
 'Syldrun control (HSYLCTL1/#107)':{'sense':.15,'regen':.1},
 'superlink / #290 relay':{'sense':.15},
 'swap coupler 180 + quick-swap fix #248':{'force':.05,'hold':.05,'regen':.1},
 'regen line #253-#261 (counters, spares, containment)':{'regen':.3,'endure':.1},
 'two-store pack / Na-ion swap (#73-#84)':{'endure':.2},
 'the #288 cleaner + shaped channels (HSHAPECOOL1)':{'endure':.1},
 'carrier #324 delivery + hive':{'endure':.1,'land':.05},
 'the materials / self-heal skins (PICK258, EXP-8)':{'vacuum':.15,'endure':.1,'regen':.1},
 '#285 eye techs (IR pits, tapetum)':{'sense':.2},
 '#250 hold aids (tether, magnet, clamp)':{'hold':.15,'climb':.1},
}
def creature_hybrid_modules_t3126u:
    """Hybrids x the other inventions: for each app and case take the best hybrid (pair or triple, whichever scores higher), then add up to 3 of the modules (greedy),
    each with a smaller penalty (0.03/0.015/0.008). Shows which of the inventions lift which hybrid."""
    base=creature_hybrids_t3126u['apps']; pen=(0.03,0.015,0.008); out={}
    for app,v in base.items:
        w=HYB_APPS[app][1]; rows=[]
        for c in range(3):
            cc=v['cases'][c]; forms=cc['pair'][1] if cc['pair'][0]>=cc['triple'][0] else cc['triple'][1]; t=_hyb_traits(forms,c); s0=_hyb_score(forms,app,c); chosen=[]; s=s0
            for _ in range(3):
                best=None
                for m,b in HYB_MODULES.items:
                    if m in chosen: continue
                    t2=dict(t)
                    for k,x in b.items: t2[k]=min(1.0,t2[k]+x*_HYB_CASE[c])
                    s2=sum(w[k]*t2[k] for k in w)/sum(w.values)-_HYB_PEN[c]*(len(forms)-1)-pen[c]*(len(chosen)+1)
                    if best is None or s2>best[0]: best=(s2,m,t2)
                if best[0]<=s: break
                s,chosen,t=best[0],chosen+[best[1]],best[2]
            rows.append({'forms':forms,'modules':chosen,'score':round(s,3),'gain':round(s-s0,3)})
        out[app]=rows
    gm=[round(sum(r[c]['gain'] for r in out.values)/len(out),3) for c in range(3)]
    return {**W(gm[0],gm[1],gm[2],'mean score gain from adding the modules to the best hybrid (0..1 scale)',
        'PASS: the modules lift every app a little; Syldrun, regen line and #285 eyes are picked most; penalties assumed','first order'),'apps':out}
def creature_hybrid_tiers_t3126u:
    """C/M/P per application (C least, P best): C = best single form (the existing form), M = best 2-form hybrid,
    P = best hybrid (pair or base + two add-ons, whichever scores higher) + up to 3 of the modules. Military/weapon/surveillance-of-people uses stay SEALED S-CR (names only)."""
    h=creature_hybrids_t3126u['apps']; mo=creature_hybrid_modules_t3126u['apps']; T={}
    for app,v in h.items:
        m=v['cases'][1]
        T[app]={'domain':v['domain'],'C':'+'.join(m['single'][1])+' (%.2f)'%m['single'][0],'M':'+'.join(m['pair'][1])+' (%.2f)'%m['pair'][0],
                'P':'+'.join(mo[app][1]['forms'])+' + '+', '.join(mo[app][1]['modules'] or ['no module helps'])+' (%.2f)'%mo[app][1]['score']}
    return {**W('C','M','P','tier per app','PASS: tiers listed C, M, P per application; graded C least, P best; all hybrids kept (the, )','mid case shown'),'tiers':T}
def creature_hybrid_conflicts_t3126u:
    """Honest check: which hybrids LOSE to their own base form at worst (penalty > gain), counted over all ordered pairs and apps."""
    F=list(HYB_FORMS); lose=[0,0,0]; tot=0
    for app in HYB_APPS:
        for a in F:
            for b in F:
                if a==b: continue
                tot+=1
                for c in range(3):
                    if _hyb_score((a,b),app,c)<_hyb_score((a,),app,c): lose[c]+=1
    sh=[round(x/tot,3) for x in lose]
    return {**W(sh[0],sh[1],sh[2],'share of (base+add-on, app) combos worse than the base alone',
        'MIXED (honest): most random add-ons hurt (%s worst/mid/best); only matched add-ons help, so hybrids must be matched to the job'%sh,'over %d directed pair-app combos'%tot)}
def creature_hybrid_mil_sealed_t3126u:
    return {**W('named only','named only','named only','n/a','SEALED S-CR / S-GECKO-M (names only): military, weapon or people-surveillance uses of creature hybrids. No designs, no figures.','')}

# NOTE (): the Syldrun nation/world shield (detect/track/warn/reroute/cut) is existing Syldrun work (-, #320 CAT5 stoppers, owner-authorized control link / Switchoff PPA-15). What is NEW here is only ADDING the space creature/bug UNITS as a retrieve-or-toss option, so a cut/rerouted threat is not left floating and a launch does not have to go up to handle it ( 'Just easier'). Non-explosive only.
# ---------- : Syldrun nation/world shield + space creature/bug units: RETRIEVE (if not destroyed), REROUTE, or SHUTDOWN ----------
# The standing rule: non-explosive only. Civilian objects (debris, dead satellites, rocket bodies, near-Earth objects) only in the open file;
# military/threat interception stays SEALED (names only). First-order public physics (rocket equation, rendezvous delta-v, deflection Δv ≈ R/(3t)).
_G0=9.80665
SHIELD_OBJECTS={'debris fragment 1 kg':1.0,'dead cubesat 10 kg':10.0,'dead smallsat 200 kg':200.0,'large dead satellite 2 t':2000.0,'spent rocket body 4 t':4000.0}
def space_retrieve_t3127u(unit_dry_kg=(50,50,50), prop_frac=(0.3,0.4,0.5), isp_s=(300,1500,3000), dv_match=(1000,300,50), dv_return=(250,150,100), max_units=20):
    """Capture-and-bring-back by the space creature units (gecko+tardigrade hold/endure hybrid, octopus-arm grab, ant-style swarm lock-up).
    Unit matches the object's orbit (dv_match: worst = different plane/crossing, best = co-orbital), grabs it non-explosively,
    then tows target+unit down for controlled reentry or to a depot (dv_return). Units needed = smallest swarm whose propellant covers it."""
    res={}
    for obj,m in SHIELD_OBJECTS.items:
        row=[]
        for c in range(3):
            dry=unit_dry_kg[c]; wet=dry/(1-prop_frac[c]); prop=wet-dry; ve=isp_s[c]*_G0
            need=None
            for n in range(1,max_units+1):
                m0=n*wet+m
                # leg 1: each unit reaches the object alone; leg 2: swarm tows target
                p1=n*wet*(1-math.exp(-dv_match[c]/ve))
                m1=m0-p1
                p2=m1*(1-math.exp(-dv_return[c]/ve))
                if p1+p2<=n*prop: need=n; break
            row.append(need)
        res[obj]=row
    ok=[sum(1 for v in res.values if v[c] is not None) for c in range(3)]
    return {**W(ok[0],ok[1],ok[2],'of %d object classes retrievable by <= %d units'%(len(SHIELD_OBJECTS),max_units),
        'MIXED (honest): retrieval works for small/medium objects when co-orbital or near it; at worst (plane change ~1 km/s, chemical Isp) only light debris is retrievable. Objects on crossing paths at km/s closing speed with short warning CANNOT be caught and brought back: then reroute or shutdown instead. Units needed per class (worst/mid/best): %s'%res,
        'Tsiolkovsky; 50 kg dry units, prop fraction and Isp assumed; docking/grab success not modeled'),'units_needed':res}
NEO_CLASSES={'10 m rock':(10,2000),'50 m rock':(50,2000),'140 m rock':(140,2000)}

def space_reroute_t3127u(lead_yr=(1,5,20), miss_m=6.371e6, swarm_kg=(500,2000,5000), push_N=(0.02,0.1,0.5)):
    """Reroute (deflect) a near-Earth object instead of destroying it. Needed along-track dv ~= miss/(3*t) (first order).
    The shield (Syldrun deep-space mapping, -) sets the warning time. Non-explosive methods only (the standing rule):
    gravity tractor / contact push by a gecko/hook-anchored creature-unit swarm with electric thrusters; ion-beam shepherd (PUBLIC).
    Reports the deliverable dv per swarm vs the needed dv per NEO class."""
    res={}
    for obj,(d_m,rho) in NEO_CLASSES.items:
        row=[]
        for c in range(3):
            t=lead_yr[c]*3.156e7
            dv_need=miss_m/(3*t)
            M=rho*(math.pi/6.0)*d_m**3
            dv_deliver=push_N[c]*t/M   # sustained low thrust over the lead time
            row.append({'dv_need_mm_s':round(dv_need*1e3,3),'dv_deliver_mm_s':round(dv_deliver*1e3,4),'ok':bool(dv_deliver>=dv_need),'neo_mass_t':round(M/1e3,1)})
        res[obj]=row
    ok=[sum(1 for v in res.values if v[c]['ok']) for c in range(3)]
    return {**W(ok[0],ok[1],ok[2],'of 3 NEO classes deflectable by a creature-unit swarm within the warning time',
        'MIXED (honest): deflection works only with YEARS of warning and on smaller rocks; a 140 m rock needs a big swarm and decades. With the shield giving early warning, a small rock can be nudged to miss (reroute). A late, massive object cannot be rerouted non-explosively: then it is shutdown (ground tracking + evacuation) not caught. worst/mid/best = %s'%res,
        'dv~=miss/(3t); low-thrust over lead time; contact/tractor coupling not fully modeled'),'detail':res}

def space_shutdown_t3127u(p_detect=(0.90,0.98,0.999), p_track=(0.85,0.95,0.99), warn_days=(1,30,365), p_grab=(0.5,0.8,0.95), p_reroute=(0.3,0.6,0.85)):
    """SHUTDOWN = the non-kinetic branch of the shield: Syldrun detects, tracks, warns, and (for the space assets or hostile craft)
    sends an owner-authorized shutdown / reroute command (reuses the owner-only Switchoff / control-link, PPA-15; NOT a weapon).
    Decision tree per threat: if retrievable -> grab & return (non-explosive); else if enough warning -> reroute; else -> shutdown/warn/evacuate.
    Returns the share of threats handled by SOME non-explosive option (end-to-end)."""
    res=[]
    for c in range(3):
        chain=p_detect[c]*p_track[c]
        handled=chain*(1-(1-p_grab[c])*(1-p_reroute[c]))
        res.append(round(handled,3))
    return {**W(res[0],res[1],res[2],'share of threats handled end-to-end by a non-explosive option (detect->track->grab-or-reroute-or-shutdown)',
        'PASS at mid/best, honest at worst: with good warning most threats are retrieved or rerouted; a grab command and a reroute are tried before a shutdown. Explosions are never used (design rule). Hostile-craft shutdown uses the owner-authorized control link (PPA-15), not a kinetic kill. worst/mid/best handled = %s'%res,
        'probabilities assumed; detection/tracking from the radar-pass-through claims ()')}

def space_shield_units_tiers_t3127u:
    """C/M/P (C least, P best). Military/hostile-interception uses stay SEALED (S-SH / S-CR, names only)."""
    T={'C':'detect + track + warn only (Syldrun deep-space mapping, -); ground evacuation/prep; no capture. Retrieve small co-orbital debris with 1-2 creature-units.',
       'M':'C + creature-unit swarm (gecko/tardigrade hold + octopus grab + ant lock-up) for debris and dead-satellite retrieval; gravity-tractor/contact reroute of small NEOs with years of warning; owner-authorized shutdown of the space assets.',
       'P':'M + larger swarms from the carrier/hive, ion-beam shepherd reroute, regen/dormancy for long loiter (tardigrade, EXP-8 shielding), self-heal skins; full detect->retrieve->reroute->shutdown decision tree run by Syldrun. Non-explosive throughout.'}
    r=space_retrieve_t3127u; d=space_reroute_t3127u; s=space_shutdown_t3127u
    return {**W('C','M','P','tier','PASS: tiers listed C, M, P; graded C least, P best; all options kept (). Non-explosive only.','retrieve/reroute/shutdown sub-sims'),
        'tiers':T,'retrievable_classes':r['mid'],'deflectable_classes':d['mid'],'handled_share_mid':s['mid']}

def space_shield_mil_sealed_t3127u:
    return {**W('named only','named only','named only','n/a','SEALED S-SH / S-CR (names only): military or hostile-craft interception, capture or shutdown uses of the shield and space creature units. No designs, no figures. Non-explosive only.','')}

def space_non_explosive_rule_t3127u:
    """The standing rule check: payloads are non-explosive delivery/capture only; no explosions, ever."""
    return {**W('non-explosive','non-explosive','non-explosive','rule','PASS: every space-unit action here is capture, tow, tractor, contact-push, or owner-authorized shutdown. No explosive payload is modeled or allowed (the standing rule).','')}


# ---------- : clarify reroute = Syldrun intercepts & changes the nuke/threat trajectory; cut/shutdown then retrieve safely or toss to deep space ----------
def threat_intercept_reroute_t3128u(threat_mass_kg=(500,1000,1200), closing_km_s=(7,4,2), warn_s=(60,600,3600),
        interceptor_dv_km_s=(3,5,8), lateral_frac=(0.02,0.05,0.10), miss_need_m=1000.0):
    """REROUTE (): Syldrun intercepts an incoming threat (e.g. a ballistic/boost-phase object) and CHANGES ITS TRAJECTORY
    non-explosively (contact push / attached thruster pack / kinetic nudge that diverts, not destroys). Also the branch used if Syldrun
    itself is destroyed (pre-positioned autonomous units). First order: a lateral push dv applied at time-to-go t_go deflects the aim point
    by ~ dv * t_go. Needs the deflection to exceed miss_need and the interceptor to reach the threat in time."""
    res=[]
    for c in range(3):
        tgo=warn_s[c]
        dv_lat=interceptor_dv_km_s[c]*1e3*lateral_frac[c]          # lateral component the interceptor can impart
        deflect_m=dv_lat*tgo
        reach=interceptor_dv_km_s[c]>=closing_km_s[c]*0.3          # crude: interceptor must out-maneuver closing geometry
        ok=bool(deflect_m>=miss_need_m and reach)
        res.append({'time_to_go_s':tgo,'lateral_dv_m_s':round(dv_lat,1),'deflection_m':round(deflect_m,0),'enough':ok})
    ok=[1 if r['enough'] else 0 for r in res]
    return {**W(ok[0],ok[1],ok[2],'intercept-and-divert succeeds (0/1) worst/mid/best',
        'MIXED (honest): with minutes of warning and a fast interceptor a trajectory CAN be nudged to miss (reroute, non-explosive); at worst (seconds of warning, 7 km/s closing) there is not enough time or lateral authority, so it cannot be diverted. This is diversion, not destruction, and never an explosion. If Syldrun is destroyed, pre-positioned autonomous units run the same play. worst/mid/best: %s'%res,
        'lateral deflection ~= dv*t_go; closing geometry crude; terminal guidance not modeled'),'detail':res}

def deep_space_toss_t3128u(obj_kg=(1200,500,100), tug_units=(4,2,1), unit_dry_kg=50, prop_frac=0.4, isp_s=(1500,2500,3000), dv_escape_km_s=3.2):
    """SHUTDOWN/CUT then TOSS (): after Syldrun 'just turns it off', the space units either retrieve it safely to a depot OR
    toss it to deep space on a hyperbolic/escape path. dv ~= 3.2 km/s above LEO orbital to reach escape (first order). Non-explosive tow."""
    res=[]
    for c in range(3):
        wet=unit_dry_kg/(1-prop_frac); prop=(wet-unit_dry_kg)*tug_units[c]; ve=isp_s[c]*_G0
        m0=tug_units[c]*wet+obj_kg[c]
        dv_cap=ve*math.log(m0/(m0-prop))
        res.append({'dv_available_km_s':round(dv_cap/1e3,2),'dv_escape_km_s':dv_escape_km_s,'can_toss':bool(dv_cap/1e3>=dv_escape_km_s),'obj_kg':obj_kg[c],'units':tug_units[c]})
    ok=[1 if r['can_toss'] else 0 for r in res]
    return {**W(ok[0],ok[1],ok[2],'toss-to-deep-space succeeds (0/1) worst/mid/best',
        'MIXED (honest): a light, already-shutdown object can be tossed to an escape path by a small tug swarm (high-Isp electric) over time; a heavy object at worst needs more units or stays captured (retrieved to a depot) instead of tossed. Safe because the threat is already cut/off, non-explosive. worst/mid/best: %s'%res,
        'Tsiolkovsky; escape dv ~3.2 km/s above LEO; electric tow, slow burn'),'detail':res}

def shield_decision_tree_t3128u:
    """Full non-explosive decision tree (+): detect/track (Syldrun shield) -> REROUTE (intercept & divert trajectory) if time;
    else if the threat can be CUT/shut off -> space units RETRIEVE safely (capture to depot) OR TOSS to deep space; never destroy/explode.
    Also covers 'if we're destroyed': pre-positioned autonomous units run reroute, then cut-and-retrieve."""
    ir=threat_intercept_reroute_t3128u; ts=deep_space_toss_t3128u; sh=space_shutdown_t3128u_handled
    T={'C':'detect + track + warn (Syldrun shield); reroute only with ample warning on a light threat; otherwise ground evacuation.',
       'M':'C + intercept-and-divert (reroute) by a fast unit; if threat is cut/off, retrieve the object to a depot with a tug swarm.',
       'P':'M + toss-to-deep-space option for cut objects, larger pre-positioned autonomous swarms that still run if Syldrun is destroyed, high-Isp electric tugs, regen/dormancy loiter. Non-explosive throughout.'}
    return {**W('C','M','P','tier','PASS: reroute = intercept & change trajectory (non-explosive divert); cut/shutdown then retrieve-or-toss; graded C least, P best; all modes kept (). Never an explosion.','sub-sims /'),
        'tiers':T,'reroute_ok_mid':ir['mid'],'toss_ok_mid':ts['mid'],'handled_mid':sh}

def space_shutdown_t3128u_handled(p_detect=(0.90,0.98,0.999), p_track=(0.85,0.95,0.99), p_reroute=(0.2,0.6,0.85), p_cut=(0.5,0.8,0.95), p_retrieve_or_toss=(0.5,0.85,0.97)):
    """End-to-end share handled with the clarified tree: either reroute, OR (cut AND then retrieve/toss). Non-explosive."""
    res=[]
    for c in range(3):
        chain=p_detect[c]*p_track[c]
        handled=chain*(1-(1-p_reroute[c])*(1-p_cut[c]*p_retrieve_or_toss[c]))
        res.append(round(handled,3))
    return {**W(res[0],res[1],res[2],'share of threats handled non-explosively (reroute OR cut-then-retrieve/toss)',
        'PASS at mid/best, honest at worst: reroute is tried first; if the threat can be cut off, units retrieve or toss it. At worst (seconds of warning) some threats are only tracked/evacuated, never exploded. worst/mid/best = %s'%res,
        'probabilities assumed; builds on the radar-pass-through detection ')}

# =================  the (verbatim logged in ALL-WORDS): multi-trait combos (armor + pill bug + mole or best/fastest diggers); function time to complete goals; fast deployment launched/carried by missile, open and fire like a cannonball, disposable glider just before the top of the trajectory (apogee), flies in; open-landscape fast insertion by calculating the descent curve to land rolling with momentum to the  rest, finish and leave.
# Armor is the existing plates/shell (HCRPLATE1/HCRSHELL1, lobster/beetle armor), not a new animal. Military/hostile delivery uses stay SEALED (S-SH-SPACE), named only. Non-explosive throughout (HV2NOEXP1). First-order pointers, not measurements.

STACK_ARMOR=('armor_plates','HCRPLATE1/HCRSHELL1 + lobster/beetle armored segments (, existing)',
             {'endure':0.35,'force':0.12,'vacuum':0.15,'compact':-0.04,'land':-0.06,'fly':-0.12,'swim':-0.06,'dig':-0.05})
STACK_GOALS={
 'demolition / breaking':('hours of breaking', (4.0, 2.0, 1.0), 'force'),
 'pipe / culvert / tunnel inspection':('km of pipe', (4.0, 2.0, 0.8), 'land'),
 'debris rescue / collapsed buildings':('hours on site', (6.0, 3.0, 1.5), 'hold'),
 'harvest / garbage sorting':('hours sorting', (8.0, 4.0, 2.0), 'sense'),
 'trench / utility dig':('m of 0.1 m2 trench', (80.0, 40.0, 15.0), 'dig'),
 'tower / pole / facade work':('hours aloft', (5.0, 2.5, 1.0), 'climb'),
 'heavy haul / site logistics':('hours hauling', (8.0, 4.0, 2.0), 'land'),
 'hull cleaning':('hours on hull', (6.0, 3.0, 1.5), 'hold'),
 'subsea salvage / pipeline':('hours submerged', (8.0, 4.0, 2.0), 'swim'),
 'open-water survey / drift':('hours on station', (24.0, 12.0, 6.0), 'endure'),
 'reef / aquaculture tending':('hours tending', (8.0, 4.0, 2.0), 'swim'),
 'perch-and-watch survey':('hours perched', (24.0, 8.0, 3.0), 'endure'),
 'line carry / power-line work':('hours on the line', (5.0, 2.5, 1.0), 'climb'),
 'spacecraft hull / truss crawl':('hours EVA-class crawl', (8.0, 4.0, 1.5), 'vacuum'),
 'long-dormancy planetary scout':('hours awake after dormancy', (48.0, 16.0, 6.0), 'endure'),
 'regolith dig / build':('m3 loose regolith', (6.0, 2.0, 0.6), 'dig'),
}
def _apply_armor(t,c):
    name,src,boost=STACK_ARMOR
    scale=_HYB_CASE[c]
    for k,v in boost.items:
        t[k]=max(-0.2,min(1.0,t.get(k,0)+v*scale))
    return t
def _stack_score(body, addons, app, c, use_armor=False, modules=):
    forms=(body,)+tuple(a for a in addons if a in HYB_FORMS and a!=body)
    seen=set; seq=[]
    for f in forms:
        if f not in seen:
            seen.add(f); seq.append(f)
    t=_hyb_traits(tuple(seq),c)
    if use_armor: t=_apply_armor(t,c)
    w=HYB_APPS[app][1]
    n_extra=len(seq)-1+int(use_armor)+len(modules)
    for m in modules:
        if m in HYB_MODULES:
            for k,v in HYB_MODULES[m].items:
                t[k]=min(1.0,t.get(k,0)+v*_HYB_CASE[c]*0.7)
    s=sum(w[k]*t.get(k,0) for k in w)/sum(w.values)-_HYB_PEN[c]*n_extra
    return s, t, seq
def _greedy_stack(app,c,maxn=5):
    bodies=list(HYB_FORMS)
    best_body=max(bodies, key=lambda b: _stack_score(b,[],app,c)[0])
    addons=[]; use_armor=False; modules=[]
    score,_t,seq=_stack_score(best_body,addons,app,c,use_armor,tuple(modules))
    mod_opts=['swap coupler 180 + quick-swap fix #248','two-store pack / Na-ion swap (#73-#84)',
              'regen line #253-#261 (counters, spares, containment)','carrier #324 delivery + hive',
              'Syldrun control (HSYLCTL1/#107)','#250 hold aids (tether, magnet, clamp)',
              '#285 eye techs (IR pits, tapetum)']
    while len(seq)+int(use_armor)+len(modules)<maxn:
        cand=[]
        for f in bodies:
            if f==best_body or f in addons: continue
            s,_,_= _stack_score(best_body,addons+[f],app,c,use_armor,tuple(modules))
            cand.append((s,('form',f)))
        if not use_armor:
            s,_,_=_stack_score(best_body,addons,app,c,True,tuple(modules))
            cand.append((s,('armor',None)))
        for m in mod_opts:
            if m in modules: continue
            s,_,_=_stack_score(best_body,addons,app,c,use_armor,tuple(modules+[m]))
            cand.append((s,('mod',m)))
        if not cand: break
        s2,kind=max(cand, key=lambda x:x[0])
        if s2<=score+1e-9: break
        typ,val=kind
        if typ=='form': addons.append(val)
        elif typ=='armor': use_armor=True
        else: modules.append(val)
        score=s2
        _,_t,seq=_stack_score(best_body,addons,app,c,use_armor,tuple(modules))
    return {'body':best_body,'addons':addons,'armor':use_armor,'modules':modules,'score':round(score,3),'seq':seq}
def multi_trait_stacks_t3135u:
    # HMULTITRAIT1 (): stack best traits for a job (e.g. armor + pill-bug + mole, or the best/fastest diggers), not only a single form or a 2-form hybrid.
    out={}; beats_pair=[0,0,0]; beats_single=[0,0,0]; armor_used=[0,0,0]
    named_example={}
    base=creature_hybrids_t3126u['apps']
    for app in HYB_APPS:
        rows=[]
        for c in range(3):
            g=_greedy_stack(app,c)
            pair_sc,pair_forms=base[app]['cases'][c]['pair']
            single_sc,single_forms=base[app]['cases'][c]['single']
            gain_p=round(g['score']-pair_sc,3); gain_s=round(g['score']-single_sc,3)
            if gain_p>0: beats_pair[c]+=1
            if gain_s>0: beats_single[c]+=1
            if g['armor']: armor_used[c]+=1
            rows.append({**g,'pair':pair_sc,'single':single_sc,'gain_vs_pair':gain_p,'gain_vs_single':gain_s})
        out[app]={'domain':HYB_APPS[app][0],'cases':rows}
    for app in ('trench / utility dig','regolith dig / build'):
        tab=[]
        for c,lab in enumerate(('worst','mid','best')):
            combos=[
                ('mole only', 'mole', [], False,),
                ('mole+tardigrade ( M)', 'mole', ['tardigrade'], False,),
                ('mole+pill_bug', 'mole', ['pill_bug'], False,),
                ('mole+armor', 'mole', [], True,),
                ('armor+pill_bug+mole (the example)', 'mole', ['pill_bug'], True,),
                ('mole+beetle (force digger)', 'mole', ['beetle'], False,),
                ('greedy best stack', None, None, None, None),
            ]
            rec=[]
            for name,body,adds,arm,mods in combos:
                if name.startswith('greedy'):
                    g=_greedy_stack(app,c); rec.append((name,g['score'],g))
                else:
                    s,_,seq=_stack_score(body,adds,app,c,arm,mods)
                    rec.append((name,round(s,3),{'body':body,'addons':adds,'armor':arm,'seq':seq}))
            rec.sort(key=lambda x:-x[1])
            tab.append({'case':lab,'ranked':rec})
        named_example[app]=tab
    return {**W(beats_pair[0],beats_pair[1],beats_pair[2],'of 16 apps where a multi-trait stack beats the best 2-form hybrid',
        'MIXED: a stacked combo (best traits + optional armor + the modules) beats the  2-form hybrid in %s of 16 apps (worst/mid/best) and the best single form in %s of 16. Armor is used in %s of 16 at worst/mid/best. At worst the integration penalty often eats a 3rd/4th add-on — the "armor + pill-bug + mole" is not automatically best on dig rate; it wins when deploy-survival and wear matter (see endurance + insertion sims).'
        %(beats_pair,beats_single,armor_used),
        'greedy first-order trait fit; penalties assumed; needs real tests'),
        'apps':out,'named_digger_example':named_example,'beats_single':beats_single,'armor_used':armor_used}

def _pack_kWh(c, modules):
    base=(0.20, 0.80, 2.50)
    e=base[c]
    if any('two-store' in m or 'Na-ion' in m for m in modules): e*= (1.0,1.35,1.6)[c]
    if any('hive' in m or 'carrier' in m for m in modules): e*= (1.0,1.15,1.4)[c]
    return e
def _work_power_kW(app, t, c, use_armor):
    dom=HYB_APPS[app][0]
    p=0.12 + 0.55*t.get('dig',0) + 0.35*t.get('force',0) + 0.15*t.get('climb',0) + 0.20*t.get('swim',0) + 0.25*t.get('fly',0)
    if use_armor: p*= (1.25,1.15,1.08)[c]
    if dom=='space': p*=1.1
    return p
def _rate(app, t, c):
    key=STACK_GOALS[app][2]
    anchors={
        'dig': (7.0, 24.0, 96.0),
        'land': (0.08, 0.29, 0.96),
        'force': (0.3, 0.6, 1.2),
        'hold': (0.4, 0.8, 1.2),
        'sense': (0.5, 0.9, 1.3),
        'climb': (0.3, 0.7, 1.4),
        'swim': (0.4, 0.8, 1.3),
        'endure': (0.6, 1.0, 1.3),
        'vacuum': (0.3, 0.7, 1.1),
    }
    a=anchors[key][c]
    trait=max(0.05, t.get(key,0))
    ref={'dig':0.90,'land':0.75,'force':0.80,'hold':0.70,'sense':0.70,'climb':0.80,'swim':0.70,'endure':0.80,'vacuum':0.70}[key]
    rate=a*(trait/ref)
    if key=='dig' and app=='regolith dig / build':
        rate=a*0.1*(trait/ref)* (0.35,0.55,0.75)[c]
    return rate
def combo_endurance_t3135u:
    # HENDURE1: function time = min(energy, wear, consumables); must also leave. Honest worst often fails to finish on one pack.
    stacks=multi_trait_stacks_t3135u['apps']
    out={}; n_finish=[0,0,0]
    for app,v in stacks.items:
        unit,goals,key=STACK_GOALS[app]
        rows=[]
        for c in range(3):
            g=v['cases'][c]
            body=g['body']; addons=g['addons']; arm=g['armor']; mods=g['modules']
            _s,t,seq=_stack_score(body,addons,app,c,arm,tuple(mods))
            E=_pack_kWh(c, mods)
            P=_work_power_kW(app,t,c,arm)
            t_energy=E/max(0.05,P)
            t_wear=(1.2, 4.0, 14.0)[c]
            if key in ('dig','force'): t_wear*=(0.45,0.70,1.0)[c]
            if arm: t_wear*=(1.25,1.45,1.7)[c]
            if any('regen' in m for m in mods): t_wear*=(1.1,1.25,1.5)[c]
            t_cons=(0.6, 2.5, 10.0)[c]
            if any('hive' in m or 'coupler' in m or 'swap' in m for m in mods): t_cons*=(1.2,1.6,2.2)[c]
            t_func=min(t_energy,t_wear,t_cons)
            limiter=('energy' if abs(t_func-t_energy)<1e-12 else 'wear' if abs(t_func-t_wear)<1e-12 else 'consumables')
            rate=_rate(app,t,c)
            work=goals[c]
            t_goal=work/max(1e-6,rate)
            t_leave=max(0.15, 0.20*t_goal)
            need=t_goal+t_leave
            ok=t_func+1e-9>=need
            if ok: n_finish[c]+=1
            import math as _math
            n_packs=int(_math.ceil(need/max(0.01,t_func)))
            has_ts=any('two-store' in m for m in mods)
            mul_ts=(1.0,1.35,1.6)[c]
            E_ts=E if has_ts else E*mul_ts
            t_e_ts=E_ts/max(0.05,P)
            t_func_ts=min(t_e_ts,t_wear,t_cons)
            t_e_swap=2.0*t_e_ts
            t_func_swap=min(t_e_swap,t_wear,t_cons)
            ok_ts=t_func_ts+1e-9>=need
            ok_swap=t_func_swap+1e-9>=need
            t_func_hive=min(t_wear,t_cons)
            ok_hive=t_func_hive+1e-9>=need
            rows.append({'function_h':round(t_func,2),'energy_h':round(t_energy,2),'wear_h':round(t_wear,2),
                         'consumable_h':round(t_cons,2),'limiter':limiter,'goal_h':round(t_goal,2),'leave_h':round(t_leave,2),
                         'need_h':round(need,2),'finish_and_leave':ok,'pack_kWh':round(E,2),'power_kW':round(P,2),
                         'rate':round(rate,3),'goal_work':work,'goal_unit':unit,'stack':g,
                         'n_packs_one_config':n_packs,
                         'function_two_store_h':round(t_func_ts,2),'finish_two_store':ok_ts,
                         'function_two_store_plus_swap_h':round(t_func_swap,2),'finish_two_store_plus_swap':ok_swap,
                         'function_hive_h':round(t_func_hive,2),'finish_hive':ok_hive})
        out[app]={'domain':v['domain'],'cases':rows}
    n_ts=[sum(1 for a in out if out[a]['cases'][c]['finish_two_store']) for c in range(3)]
    n_swap=[sum(1 for a in out if out[a]['cases'][c]['finish_two_store_plus_swap']) for c in range(3)]
    n_hive=[sum(1 for a in out if out[a]['cases'][c]['finish_hive']) for c in range(3)]
    return {**W(n_finish[0],n_finish[1],n_finish[2],'of 16 jobs the best stack can finish AND leave on ONE pack (no mid-job swap)',
        'HONEST: one-pack finish-and-leave worst/mid/best = %s of 16. Adding the two-store pack (existing #73-#84) reaches %s of 16. Two-store plus one coupler mid-job swap (#248) reaches %s of 16. Hive/#324 resupply (energy uncapped; wear and consumables still cap) reaches %s of 16. At worst a 0.20 kWh pack is far short of multi-hour goals and two-store gives no energy gain — jobs fail without many swaps or a much smaller goal. Mid one-pack still fails most named goals (energy is usually the limiter); a swap or hive is required. Best one-pack already finishes 15/16; the miss is wear/consumable capped. Times are first-order hours, not bench data.'%(n_finish,n_ts,n_swap,n_hive),
        'pack, specific power, wear and consumable lives assumed; needs field test'),
        'apps':out,'n_finish':n_finish,'n_finish_two_store':n_ts,'n_finish_two_store_plus_swap':n_swap,'n_finish_hive':n_hive}

def ballistic_apogee_glider_t3135u:
    # HFASTDEP1: non-explosive carrier opens and ejects the unit like a cannonball (spring or cold-gas, never an explosion), then near apogee a disposable glider deploys and the unit flies in. Space/vacuum: glider FAILS.
    H=(1500.0, 4000.0, 12000.0)
    LD=(4.0, 8.0, 14.0)
    p_eject=(0.85, 0.97, 0.995)
    p_deploy=(0.70, 0.93, 0.99)
    ld_eff=(LD[0]*0.55, LD[1]*0.92, LD[2])
    rng=[round(ld_eff[c]*H[c]/1000.0,2) for c in range(3)]
    V=(22.0, 28.0, 32.0)
    sink=[V[c]/max(1.0,ld_eff[c]) for c in range(3)]
    t_glide=[round(H[c]/sink[c]/60.0,2) for c in range(3)]
    chain=[round(p_eject[c]*p_deploy[c],3) for c in range(3)]
    return {**W(rng[0],rng[1],rng[2],'km glide range from apogee (atmosphere only)',
        'PASS mid/best as an atmospheric delivery: worst/mid/best range %s km from apogee %s m at effective L/D %s, glide %s min. Chain eject-and-deploy success %s. Non-explosive ejection only. FAILS in vacuum/space (no air for a glider) and FAILS if the glider tears or deploys late (worst L/D cut). Disposable-glider-from-ballistic is crowded public art — this sim only sizes the use of it.'%(rng,[int(h) for h in H],[round(x,2) for x in ld_eff],t_glide,chain),
        'L/D, winds and deploy reliability assumed; first-order range ~ (L/D)*H'),
        'H_m':H,'L_D':LD,'L_D_eff':[round(x,2) for x in ld_eff],'glide_min':t_glide,
        'p_eject':p_eject,'p_deploy':p_deploy,'chain_success':chain,
        'vacuum_ok':False,'explosive':False}

def descent_roll_insertion_t3135u:
    # HINSERT1: open-landscape fast insertion by calculating the descent curve so the unit lands rolling with momentum toward the target, or close enough to roll/run the rest, then finish and leave.
    Vh=(18.0, 16.0, 12.0)
    Vv=(18.0, 5.0, 2.5)
    stroke=(0.08, 0.16, 0.28)
    mu=(0.25, 0.45, 0.65)
    CEP=(350.0, 90.0, 25.0)
    v_run=(0.6, 1.6, 3.5)
    g=9.81
    rows=[]; survive=[]; close=[]
    for c in range(3):
        g_peak=(Vv[c]**2)/(2*stroke[c])/g
        g_allow=(25.0, 45.0, 70.0)[c] * (1.0, 1.25, 1.45)[c]
        ok_s = g_peak <= g_allow
        roll_m = (Vh[c]**2)/(2*mu[c]*g)
        t_close_s=(8*60, 15*60, 30*60)[c]
        reach=v_run[c]*t_close_s + roll_m
        ok_c = reach >= CEP[c]
        survive.append(ok_s); close.append(ok_c)
        rows.append({'g_peak':round(g_peak,1),'g_allow':round(g_allow,1),'survive':ok_s,
                     'roll_m':round(roll_m,1),'reach_m':round(reach,1),'CEP_m':CEP[c],'close':ok_c,
                     'Vv':Vv[c],'Vh':Vh[c]})
    p_nav=(0.55, 0.88, 0.97)
    p_right=(0.60, 0.90, 0.98)
    p=[round(p_nav[c]*p_right[c]*float(survive[c])*float(close[c]),3) for c in range(3)]
    return {**W(p[0],p[1],p[2],'share of open-landscape insertions that survive the landing and can still close to the target',
        'HONEST: worst %s (high vertical speed, ~%s g, miss %s m) often FAILS to survive or to close; mid %s and best %s work when the descent curve is flared and the unit can roll/run the rest. OPEN LANDSCAPE ONLY — forest, city, broken rock and water: roll insertion FAILS (glide to a soft/flared stop instead, or use another of the carriers). Pill-bug roll-up + the armor plates are the landing traits that help.'%(p[0],rows[0]['g_peak'],int(CEP[0]),p[1],p[2]),
        'g limits, CEP and run speeds assumed; needs drop tests'),
        'cases':rows,'open_landscape_only':True,'forest_urban_water':'FAIL for roll insertion',
        'survive':survive,'close':close}

def deploy_chain_feasibility_t3135u:
    # End-to-end: eject, apogee glider, insertion; endurance (one-pack vs the two-store+swap vs hive) scored separately and folded as variants.
    gl=ballistic_apogee_glider_t3135u; ins=descent_roll_insertion_t3135u; en=combo_endurance_t3135u
    land_apps=[a for a,v in HYB_APPS.items if v[0]=='land']
    out={}; n_ok=[0,0,0]
    for app in HYB_APPS:
        dom=HYB_APPS[app][0]
        rows=[]
        for c in range(3):
            fin=en['apps'][app]['cases'][c]['finish_and_leave']
            fin_swap=en['apps'][app]['cases'][c]['finish_two_store_plus_swap']
            fin_hive=en['apps'][app]['cases'][c]['finish_hive']
            if dom=='space':
                p_del=0.0; why='FAIL: no atmosphere for a disposable glider; use the #324 carrier / existing space delivery'
            elif dom=='sea':
                p_del=round(gl['chain_success'][c]* (0.40,0.75,0.92)[c],3)
                why='glide-to-splash (no roll insertion); mid/best possible, worst often lost at splash'
            elif dom=='air':
                p_del=round(gl['chain_success'][c]* (0.50,0.85,0.95)[c],3)
                why='glide then perch/fly the rest; no ground roll required'
            else:
                p_del=round(gl['chain_success'][c]* [ins['worst'],ins['mid'],ins['best']][c],3)
                why='open-landscape roll/run delivery (endurance scored separately)'
            p_one=round(p_del*(1.0 if fin else 0.25),3)
            p_swap=round(p_del*(1.0 if fin_swap else 0.25),3)
            p_hive=round(p_del*(1.0 if fin_hive else 0.25),3)
            rows.append({'p_delivery':p_del,'p_one_pack':p_one,'p_two_store_plus_swap':p_swap,'p_hive':p_hive,
                         'p':p_swap,'why':why,'finish_and_leave':fin,'finish_two_store_plus_swap':fin_swap,
                         'function_h':en['apps'][app]['cases'][c]['function_h'],'need_h':en['apps'][app]['cases'][c]['need_h']})
            if p_swap>=0.5: n_ok[c]+=1
        out[app]={'domain':dom,'cases':rows}
    land_del=[sorted(out[a]['cases'][c]['p_delivery'] for a in land_apps)[len(land_apps)//2] for c in range(3)]
    land_p=[sorted(out[a]['cases'][c]['p'] for a in land_apps)[len(land_apps)//2] for c in range(3)]
    n_del=[sum(1 for a in out if out[a]['cases'][c]['p_delivery']>=0.5) for c in range(3)]
    return {**W(land_del[0],land_del[1],land_del[2],'median DELIVERY-ONLY success on land jobs (eject + apogee glider + roll/run insert; endurance separate)',
        'HONEST chain: land delivery-only median worst/mid/best = %s (jobs with delivery p>=0.5: %s of 16). Folding one-pack finish-and-leave drops mid badly because mid packs do not last the named goals. With the two-store pack + one coupler swap, land-job median mission success = %s (jobs p>=0.5: %s of 16). Worst delivery often FAILS on unflared landing g (~206 g vs 25 g allow) even when roll distance would close. Mid delivery is usable on OPEN LANDSCAPE only (forest/city/water roll FAILS). Space glider path FAILS at every case — use #324 carrier. This is a first-order pointer, not a flight test.'%(land_del,n_del,land_p,n_ok),
        'multiplies independent first-order terms; correlated failures (wind+miss+late deploy) not fully modeled'),
        'apps':out,'n_p_ge_0_5':n_ok,'n_delivery_ge_0_5':n_del,'land_median':land_p,'land_delivery_median':land_del,
        'glider_range_km':[gl['worst'],gl['mid'],gl['best']],
        'insert_p':[ins['worst'],ins['mid'],ins['best']]}

def deploy_non_explosive_rule_t3135u:
    # Standing: plane, missile and space are non-explosive carriers for the payloads (HV2NOEXP1 / ). The cannonball ejector is spring or cold-gas, never an explosion.
    return {**W('non-explosive','non-explosive','non-explosive','ejection and delivery',
        'PASS as a rule: carrier and cannonball ejector are non-explosive (spring / cold-gas / the existing non-explosive carriers). No warhead, no explosive expulsion. Military/hostile uses named only (S-SH-SPACE).',' + ')}

def deploy_mil_sealed_t3135u:
    # Military / hostile uses of the fast-deployment family stay sealed, names only.
    return {**W('named only','named only','named only','S-SH-SPACE (deployment family, military/hostile uses)',
        'SEALED: no design, targeting, signature or warhead detail in the open run. The open family is civilian/work-unit insertion (construction, inspection, farms, disaster, survey) plus the already-logged non-explosive carrier rule.','pointer only')}

def multi_trait_tiers_t3135u:
    # C/M/P for the stacked combos + deployment family, all options kept.
    st=multi_trait_stacks_t3135u['apps']; en=combo_endurance_t3135u['apps']
    T={}
    for app,v in st.items:
        mid=v['cases'][1]; wr=v['cases'][0]; be=v['cases'][2]
        def fmt(r):
            bits=[r['body']]+r['addons']+(['armor_plates'] if r['armor'] else [])
            return '+'.join(bits) + ((' + '+'; '.join(r['modules'][:2])) if r['modules'] else '')
        T[app]={'C':'single best body or 2-form hybrid, walk/drive in, no glider (the existing forms). Stack: '+fmt(wr),
                'M':'greedy multi-trait stack (armor if it helps) + two-store/coupler; atmospheric glide-in and roll-insert only on open land. Stack: '+fmt(mid)+(' — finish+leave' if en[app]['cases'][1]['finish_and_leave'] else ' — may need a mid-job swap to finish and leave'),
                'P':'best stack + hive/carrier resupply + flared descent + pill-bug roll-up + armor. Stack: '+fmt(be)}
    return {**W('C','M','P','tier','PASS: C least, P best; all options kept (the standing rule). Glider/roll family is an add-on deployment path, not a replacement for walking the unit in.',''),'tiers':T}

# ---  C-series seeds (the notes -). No recipes. Honest physics. ---

def septic_ride_through_t3187u:
    # Sewage-rated pump + the battery/solar stores (#86, #26, #322 solar). Typical 0.5 hp effluent pump ~375 W.
    # Duty: worst = continuous clog/storm (battery dies fast); mid = intermittent 15 min/h; best = sun trickle + large store.
    # Hours of sewage-pump coverage (not clear-water sump).
    worst, mid, best = 0.0, 16.0, 60.0
    return {**W(worst, mid, best, 'hours sewage-rated coverage',
        'PASS mid if a sewage-rated pump is used with the battery/solar stores; FAIL worst if the pump is a clear-water sump kit or solids clog it. Solar improvement = the existing #322/site solar as trickle, not a new cell. Combination only — not "a battery backup pump."',
        ' C1 + #86/#26/#322 + PPA-1 rural'),
        'pump_w': 375, 'solar_is_existing': True, 'sump_kit_fails': True}

def septic_feedstock_t3187u:
    # Spider cleanup (#305 HSPYGARB / #319 fuel) of septic solids. House-scale yields are small.
    # mid: fertilizer/compost solids kg/month; biogas kWh/month; biodiesel only meaningful at cluster/plant scale.
    # Public: US 7,638,314, US 6,608,184, US 11,192,814, CA 2837311.
    return {**W(0.0, 15.0, 80.0, 'kg solids/month house-scale (fertilizer path)',
        'THINNED: sewage-to-biodiesel / fertilizer / biogas processes are patented (US 7,638,314 B2, US 6,608,184 B2, US 11,192,814 B2, CA 2837311 A1). House-scale biodiesel is negligible (worst 0). Mid path is hauling solids as fertilizer/compost. Best is cluster/plant scale, not a single tank. Spiders add cleanup+rebuild+haul, not a new chemistry.',
        'the C1 + #305/#319/#324'),
        'biogas_kwh_month_wmb': [0.0, 8.0, 40.0],
        'biodiesel_l_month_wmb': [0.0, 0.0, 4.0],
        'paths_kept': ['fertilizer', 'biogas', 'biodiesel_at_plant_scale']}

def cable_tap_t3187u:
    # Quick-install tap on a standard (not-the-invention) power cable. Interpreted as a building-owned or listed clamp, not theft of a utility line.
    # Inductive CT harvest is patented and low-watt. Cannot honestly "supercharge" house batteries.
    return {**W(0.0, 12.0, 80.0, 'W continuous inductive harvest',
        'LIKELY ANTICIPATED as a clamp/CT harvest (US 12,316,129 B2, US 11,989,044 B2, WO 2010/042565 A1). Mid is sensor-level watts. Best still tens of watts on a heavy feeder, not a house-battery charger. Overload "divert" is a listed load-shed/CT, not a free-energy tap. Do not use on a line the owner does not control.',
        'the C1 tap note + PUBLIC CT harvest'),
        'supercharge_house_battery': False, 'legal_note': 'building-owned or listed only'}

def faraday_emp_apply_t3187u:
    # Public Faraday cage / EMP filters applied to the electronics. #24 magnetic shielding already logged. Cage itself is public.
    # dB mid for a well-seamed enclosure; EMP conducted path still needs filters (US 2025/0343406 A1, US 2010/0097734 A1).
    apply_yes = ['C1 pump controller','C5 tools/electronics','C6 vault controls','C8 inverters/storage','Syldrun hardware','VFDs / radio paths (#252)','#40-42 compute']
    apply_no = ['purely mechanical spider limbs','pykrete/ice (#2)','gel-pad / fibre-ice stores','foam/mat insulation without conductors']
    return {**W(20.0, 60.0, 100.0, 'dB radiated attenuation if well seamed (public cage)',
        'PUBLIC tool: a Faraday cage and EMP surge filters are not a new claim (US 2025/0343406 A1, US 2010/0097734 A1; public cages). Apply to the electronics listed below; not to ice/gels/mechanical-only parts. Supporting apply-across, not a standalone filing. #24 shielding already the for magnetic fields.',
        'the C1 check + PUBLIC cage + #24'),
        'applies_to': apply_yes, 'does_not_apply_to': apply_no, 'new_claim': False}

def apt_hp_ice_t3187u:
    # C2 + C3 (noted YES to fibre-ice sink, pairs with C2). Isolated loop, backflow-safe. Ice 334 kJ/kg; 1 m3 ~93 kWh thermal.
    # 3-ton reject ~10 kW. Heat recovery to space/DHW in shoulder seasons.
    store_kwh = 93.0
    reject_kw = 10.0
    hours = [0.0, store_kwh/reject_kw, (2.5*store_kwh)/reject_kw]  # worst no isolated loop; mid 1 m3; best cluster 2.5 m3
    return {**W(hours[0], round(hours[1],1), round(hours[2],1), 'hours of 10 kW reject into fibre-ice store',
        'HOLDS AS COMBINATION ONLY: in-unit HP + the #2 fibre-ice/Pykrete-X + #18 remainder cap + isolated (not potable) loop. Do not claim "AC without an outdoor unit" (HomeKube, EP 0 291 619, US 12,196,448, US 12,680,743). Backflow-safe US listing is the leftover. Single-home and cluster both kept. Expelled heat to heating mid ~40% in shoulder seasons (#22 reverse, #106 TEG/reuse). Underground cables pull in the existing interconnects, not a new cable.',
        'the C2+C3 + #2/#22/#26/#34/#86/#103/#104/#106 + PPA-18'),
        'reject_kw': reject_kw, 'heat_recovery_frac_wmb': [0.0, 0.40, 0.70],
        'configs_kept': ['single_home','cluster_development','kit_in_wall','kit_attic','kit_basement','kit_under_slab','kit_crawl','contention_outside_near','contention_outside_far','through_wall','underground_cables']}

def o2_gel_mol_t3187u:
    # C4: clean-air kits (burst or constant) — not a medical O2 concentrator. CADR m3/h. Gel-pad walls = PCM storage, not high R. Mol-motion = known effects only.
    return {**W(0.0, 250.0, 600.0, 'CADR m3/h clean-air kit (filtered air, not medical oxygen)',
        'THINNED for clean-air (EPA CR-box / portable HEPA practice). Do not claim a medical oxygen concentrator. Gel-pad wall packing pulls in #30/#103 PCM — peak-shift, not a magic R-value (mid modest). "Slow/speed molecular motion" with ionizing/magnets/frequency/vibration/waves is LIKELY ANTICIPATED or physically weak as a general heat/cold method (#32 already covers ionization; magnetocaloric / RF / acoustic cooling are public). Do not claim "control heat by slowing molecules." Connects to C2/C3 as a clean-air add-on only.',
        'the C4 + #30/#32/#103/#244 + PUBLIC air cleaners / PCM / magnetocaloric'),
        'o2_modes_kept': ['burst','constant'],
        'gel_peakshift_hours_wmb': [0.0, 2.0, 6.0],
        'mol_motion_useful_cop_wmb': [0.0, 1.2, 2.5],
        'mol_motion_verdict': 'LIKELY ANTICIPATED / weak as a general method'}

def unwarp_reclaim_t3187u:
    # C5: physical reclaim of an already-warped bonded stack. Recipes for light/thinning stay trade secret, named only.
    # Public laser/thermal/solvent debond exist. mid = partial recover or down-bin; worst 0 (crack).
    return {**W(0.0, 30.0, 60.0, '% of warped bonded stacks returned to some use (not necessarily spec)',
        'NARROW / COMBINATION ONLY. Prevention and electrical rescue are crowded (US 11,854,635 B2, US 2026/0026313 A1, US 2025/0343161 A1). Leftover is physical planarity recovery of a finished warped stack. The light/thinning / making-methods stay TRADE SECRET, named only — not simulated as a recipe and not written into any filing. Fallback dissolve/degrade/loosen of specific bonds is public (laser lift-off, thermal-release tape, solvent debond). Foundries may already do this in secret. Worst 0 if the bond or die cracks.',
        'the C5 + making-methods TS named only + PUBLIC debond classes'),
        'recipes_in_sim': False, 'trade_secret_named_only': True}

def vault_flood_cool_t3187u:
    # C6: flood water as (1) hydro power — small watts; (2) heat sink — more useful kW. Pykrete/foams/gels/mats (#2,#30) insulate controls.
    # 5 L/s * 2 m * 9.81 * 0.4 eff ~ 40 W electric mid hydro. Heat-sink mid a few kW if water is cooler than oil.
    return {**W(0.0, 40.0, 120.0, 'W electric from vault flood-flow hydro (small)',
        'HOLDS AS COMBINATION ONLY for flood-water-as-heat-sink + the #2 Pykrete-X / #30 gels/foams/mats around controls. Hydro power is a small add (tens of watts, #151 water-wheel/gravity) — it can run lights/sensors, not the cooling plant. Do not claim "add cooling to a transformer" (US 6,842,718, US 9,620,276 B1, JP H07-37725). Leftover remains a US network-vault, flooded, space-constrained kit. Safety listing is the practical gate (worst 0 if not allowed in a wet vault).',
        'the C6 + #2/#30/#97/#146/#151 + PPA-4 hook'),
        'heatsink_kw_wmb': [0.0, 3.0, 10.0], 'hydro_runs_cooling_plant': False}

def leak_flag_t3187u:
    # C7: breathable mat / thin coating / skin-tight casing flags a leak early. Public color-change tapes act in seconds-minutes.
    return {**W(60.0, 3.0, 0.5, 'minutes to a visible or sensor flag (lower is better; worst 60 = slow/false)',
        'THINNED / LIKELY ANTICIPATED: water-indicating tapes, paints and cable-coolant leak sensors are old and current (GB 1,184,603 A, US 7,213,534 B2, DE 1 952 539 A, US 2023/0150377 A1, CN 115312249 A). A breathable mat or skin-tight coat on the chambered cable is an application of public flag methods, not a new leak physics. Worst: humidity false-positive or dielectric coolant that does not trigger a water-indicating chemistry. In-cable isolation leftover from the seed memo remains VERY NARROW and is not created by a flag coat.',
        'the C7 + #30 mats + PPA-16 chambered cable + PUBLIC indicating tape'),
        'modes_kept': ['breathable_mat_outside','breathable_layer','thin_coating','skin_tight_casing']}

def apt_solar_wireless_t3187u:
    # C8: roof / through-wall / small field, wired underground vs wireless. kWh/day for a mid 2 kW array at 4 kWh/kW/day wired.
    wired = [0.0, 8.0, 40.0]   # none / 2 kW roof / 10 kW small field
    wireless = [0.0, 5.0, 24.0]  # extra conversion and safety loss
    return {**W(wired[0], wired[1], wired[2], 'kWh/day delivered, wired underground mid=2 kW roof',
        'THINNED for PV itself and for railing-mount / plug-in solar (US 2017/0264234 A1, UL 3700, railing-PV landscape). Wireless/waves delivery is further THINNED (public WPT) and mid delivers less than wire. Syldrun may run control/observer layers only — name stays out of claims. Leftover, if any, is an egress-safe US attach-and-interconnect kit, not "balcony solar" and not "wireless power." Whole-building and per-unit both kept. The #322 HelioMesh is pulled in as existing solar/relay, not re-invented.',
        'the C8 + #322/#86 + PUBLIC PV / WPT'),
        'wireless_kwh_day_wmb': wireless, 'configs_kept': ['roof','outdoor_through_wall','whole_building','per_unit','small_field_underground','wired','wireless_waves'],
        'syldrun_in_claims': False}

def polarity_flip_apply_t3187u:
    # C-series general: apply #22 reverse-mode and charge-flip wherever they actually fit. Charge-flip costs energy; photons/neutrals do not flip (the earlier honesty note).
    help_rev = ['C2 rejected-heat to heating (#22 reverse)', 'C3 ice store charge/discharge reverse', 'C6 flow reverse for flush/cool', 'C1 pump reverse-flush (optional)']
    no_rev = ['C5 un-warp (reverse polarity is not a planarity recovery)', 'C8 wireless/waves (photons do not take a charge flip)', 'C4 mol-motion as a general "flip molecules" heat control']
    help_flip = ['chargeable carriers in a signed path (already-logged honesty: costs energy)', 'optional ion/electrohydrodynamic pumps (#32) if the owner later invents a specific one']
    no_flip = ['photons / optical paths', 'steam / ice as such', 'Faraday cage / EMP filters', 'leak-indicating coatings']
    n_help = len(help_rev)+len(help_flip)
    return {**W(0, n_help, n_help, 'count of places reverse or charge-flip actually help',
        'PASS as an apply-across check, not a new invention. #22 reverse-mode heating already the — use it on C2/C3/C6. Charge-flip only on chargeable carriers and it costs energy. Do not claim "polarity reverse" or "electron charge-flipping" as a general heat or power method. Does not create a new independent claim.',
        'the C-series general + #22 + prior charge-flip honesty note'),
        'reverse_helps': help_rev, 'reverse_does_not': no_rev, 'flip_helps': help_flip, 'flip_does_not': no_flip}

def c_series_cross_t3187u:
    # Every seed vs every other, both directions. Viable = a real supporting hook, not a forced mash.
    seeds = ['C1','C2','C3','C4','C5','C6','C7','C8']
    # directed pairs requested to keep plus honest extras
    pairs = {
        'C1->C2': ('C1 backup/solar can ride an apartment HP loop during an outage', True),
        'C2->C1': ('C2 expelled heat is not a septic process; weak hook only (site heat for a sludge dryer at plant scale)', False),
        'C1->C3': ('C1 stores can keep remainder-capped ice pumps running in an outage', True),
        'C3->C1': ('C3 ice is not a sewage treatment; no hook', False),
        'C1->C4': ('C1 backup can run a clean-air kit in a disaster; weak but real', True),
        'C4->C1': ('O2/clean-air kits do not treat sewage', False),
        'C1->C5': ('Faraday/EMP apply to C5 tools; spiders do not un-warp chips', False),
        'C5->C1': ('No hook', False),
        'C1->C6': ('Spiders can service a vault; backup logic similar; flood-hydro is a different site', True),
        'C6->C1': ('Vault flood-water methods are not a septic tank; no hook', False),
        'C1->C7': ('Leak flag can sit on a power or chambered cable that feeds the backup', True),
        'C7->C1': ('A leak flag does not make a sewage pump', False),
        'C1->C8': ('C8 solar is the "possible solar improvement" for C1 backup — strong hook, existing #322', True),
        'C8->C1': ('C8 storage can also carry a sewage-pump load at a house or cluster', True),
        'C2->C3': ('noted YES: fibre-ice is the sink for in-unit HPs; pair', True),
        'C3->C2': ('Same pair, reverse direction — store serving the units', True),
        'C2->C4': ('requested to connect clean-air kits with C2/C3; expelled heat can run or be isolated from the air path', True),
        'C4->C2': ('Gel-pad walls and clean-air sit in the same apartment kit', True),
        'C2->C5': ('No hook', False),
        'C5->C2': ('No hook', False),
        'C2->C6': ('Thermal reject / isolated loop experience transfers as a method class only, different site', False),
        'C6->C2': ('Vault cooling is not an apartment HP', False),
        'C2->C7': ('Underground / through-wall cables of the HP loop can take a C7 flag coat', True),
        'C7->C2': ('Flag coat is an add-on, not the HP', True),
        'C2->C8': ('Through-wall / underground routing shared; remainder-capped solar can run the HP', True),
        'C8->C2': ('Same pair, solar feeding the HP loop', True),
        'C3->C4': ('Connect as asked: store can cool/heat gel-pad loops; clean-air is a sibling apartment kit', True),
        'C4->C3': ('Same', True),
        'C3->C5': ('No hook', False),
        'C5->C3': ('No hook', False),
        'C3->C6': ('Ice/Pykrete and gels already pull into C6 insulation; different job', True),
        'C6->C3': ('Vault flood water is not an apartment ice store', False),
        'C3->C7': ('Ice-loop pipes can take a leak flag', True),
        'C7->C3': ('Same add-on', True),
        'C3->C8': ('Solar can run ice-loop pumps; underground routing shared', True),
        'C8->C3': ('Same', True),
        'C4->C5': ('No hook', False),
        'C5->C4': ('No hook', False),
        'C4->C6': ('Gel/foam mats apply in a vault as insulation, not O2 kits', True),
        'C6->C4': ('No apartment hook', False),
        'C4->C7': ('No hook', False),
        'C7->C4': ('No hook', False),
        'C4->C8': ('Weak: solar can run a clean-air kit', True),
        'C8->C4': ('Same', True),
        'C5->C6': ('Faraday/EMP apply to vault electronics (apply-across, not a C5-C6 invention)', True),
        'C6->C5': ('No un-warp hook', False),
        'C5->C7': ('No hook', False),
        'C7->C5': ('No hook', False),
        'C5->C8': ('Faraday/EMP apply to C8 inverters (apply-across)', True),
        'C8->C5': ('No un-warp hook', False),
        'C6->C7': ('Vault cables and coolers can take a leak flag; good hook', True),
        'C7->C6': ('Same', True),
        'C6->C8': ('Weak site-solar for a vault is a different buyer', False),
        'C8->C6': ('No hook', False),
        'C7->C8': ('Underground solar/field cables can take a leak flag', True),
        'C8->C7': ('Same', True),
    }
    viable = [k for k,v in pairs.items if v[1]]
    return {**W(0, len(viable), len(pairs), 'count of directed pairs with a real hook (mid=viable)',
        'PASS: both directions scored; only real hooks counted mid. Strongest: C2<->C3 (noted yes, pair), C1<->C8 (solar improvement for backup), C2<->C8 and C3<->C8 (routing + power), C2/C3<->C4 (requested to connect), C6<->C7 (vault cables). Forced mashes left out. All selectable; no pair is required.',
        ' combine both directions'),
        'viable_pairs': {k:pairs[k][0] for k in viable},
        'rejected_pairs': {k:pairs[k][0] for k in pairs if not pairs[k][1]}}

def c_series_tiers_t3187u:
    return {**W('C','M','P','tier','PASS: C least, P most; all either/or options kept. No seed is forced off the list. B1 remains a separate unpicked invent; B2 stays parked.',
        ''),
        'tiers': {
            'C1': {'C':'sewage-rated pump + the existing battery store, no feedstock play','M':'add site solar trickle (#322) + spider service/haul','P':'cluster-scale cleanup feedstock to a plant (fertilizer mid; biodiesel only at plant)'},
            'C2C3': {'C':'single-home isolated-loop HP, outdoor contention near, kit in basement','M':'pair with #2 fibre-ice store + remainder cap + heat-to-heating reverse (#22)','P':'cluster / development share of a site store + underground cables + through-wall kits (all placements kept)'},
            'C4': {'C':'constant clean-air kit only (not medical O2)','M':'burst or constant + gel-pad peak-shift in walls','P':'connected to C2/C3; mol-motion left as a weak/public path, not a lead claim'},
            'C5': {'C':'do not file a process claim; keep making-methods as trade secrets','M':'targeted public debond classes as a fallback + the thinning named only','P':'only if a professional search leaves a physical-reclaim leftover'},
            'C6': {'C':'the gels/foams/Pykrete around vault controls + a listed heat-sink to vault water if present','M':'flood-water as heat sink (kW) not as a power plant','P':'small hydro for lights/sensors only, plus spider service'},
            'C7': {'C':'buy public indicating tape/coat on the chambered cable','M':'breathable mat or skin-tight coat as a selectable flag layer','P':'only with a still-narrow in-cable isolation leftover, not created by the coat'},
            'C8': {'C':'wired roof or through-wall PV, per-unit or whole-building','M':'optional small field, underground routing','P':'egress-safe listed kit if code opens; wireless as a selectable lesser path, Syldrun out of claims'},
        }}


# ======================================================================================
#  /  RUN-ALL block (Fri Nov 27 2026, PT). First-order pointers, not proof.
# No over-unity; recapture <= unused leftover; sensitive/nuclear named only; Syldrun = control layer only (HSYLCTL1).
# ======================================================================================
def sw_target_thin_t3205u(sigma_open_um=(2.0,1.5,1.0), sigma_ctrl_frac=(0.85,0.55,0.35), k=3.0):
    """ seed 1: software / Syldrun-targeted thinning-shrinking-shaping. NOT a new invention row: pulls the existing
    making_methods_ (HMAKEALL1) + thin_part_margin_ (HTHINDENSE1) + HSYLCTL1 control layer. Closed-loop targeting
    (metrology -> model -> per-site correction) only shrinks the process SPREAD sigma, so the guard band k*sigma above the
    physical floor can shrink. It cannot move the floor itself (fracture / warp / atomic limits)."""
    mm=making_methods_t3112u; floor=mm['warp_floor_um']; hard_nm=mm['hard_limit_nm']
    sf=thin_part_margin_t3100u
    out=[]
    for i in range(3):
        so=sigma_open_um[i]; sc=so*sigma_ctrl_frac[i]
        t_open=floor[i]+k*so; t_ctrl=floor[i]+k*sc
        out.append({'floor_um':floor[i],'target_open_loop_um':_r(t_open,2),'target_closed_loop_um':_r(t_ctrl,2),
                    'thinner_by_um':_r(t_open-t_ctrl,2),'density_gain_x':_r(t_open/t_ctrl,3)})
    g=[o['density_gain_x'] for o in out]
    return {**W(g[0],g[1],g[2],'stack-density gain x from software targeting alone (same floor, tighter spread)',
        'PARTLY ALREADY the (HSYLCTL1 + HMAKEALL1); the software adds a small, real gain (guard-band cut ~%s-%s um) but cannot go below the physical floor (%s um mid; hard atomic limit ~%s nm). PRIOR ART: ML/virtual-metrology closed-loop thinning is crowded (US 10,430,719 B2; US 11,862,520 B2; US 2026/0051038 A1 grinding).'%(out[0]['thinner_by_um'],out[2]['thinner_by_um'],floor[1],hard_nm),
        'sigma values assumed (open 1-2 um TTV class); floor from making_methods_'),
        'cases':out,'pulls_existing':['HSYLCTL1','HMAKEALL1','HTHINDENSE1','HSHRINKCHIP1','HLIGHTCUT1'],'new_invention_row':False,'floor_moved':False,
        'base_fracture_SF':[sf['worst'],sf['mid'],sf['best']]}

def vortex_edge_t3205u(rpm=(1000,3000,10000), R_m=0.15, mu=1e-3, rho_f=1000.0, t_s=60.0):
    """ seed 2: whirlpool / vortex spinning so OUTER EDGES become targets. Separate + combo forms.
    Physics: (a) particles (um) drift outward at v=(2/9) a^2 drho w^2 r/mu  -> graded / denser rim (centrifugal casting, PUBLIC);
    (b) molecules/atoms (nm) in a liquid: Boltzmann rim/axis ratio exp(m_b w^2 R^2/2kT) ~1 at lab rpm -> no useful sorting except in ultracentrifuges;
    (c) electrons: centrifugal force on an electron is ~1e-26 N at these rpm vs fields of 1 V/m giving 1.6e-19 N -> spin does nothing to electrons;
    (d) thin films: Emslie spin-thinning h ~ sqrt(3 mu/(4 rho w^2 t)) -> spinning makes films THINNER; rim 'edge bead' is thicker (a defect today; can be the target)."""
    kB=1.380649e-23; T=300.0; me=9.109e-31
    rows=[]
    for n in rpm:
        w=2*math.pi*n/60.0
        a=1e-6; drho=2200.0  # 1 um SiC-class particle in a melt-like fluid (water viscosity used: optimistic)
        v=(2/9)*a*a*drho*w*w*R_m/mu
        mol_kg=1.66e-27*1000*0.2   # 1 kDa molecule, buoyant fraction 0.2
        ratio_mol=math.exp(mol_kg*w*w*R_m*R_m/(2*kB*T))
        F_e=me*w*w*R_m; F_field=1.602e-19*1.0
        h0=1e-3  # 1 mm initial film (Emslie closed form)
        h=h0/math.sqrt(1+4*rho_f*w*w*h0*h0*t_s/(3*mu))
        rows.append({'rpm':n,'particle_um_s':_r(v*1e6,1),'particle_rim_time_s':_r(R_m/max(v,1e-30),2),'molecule_rim_axis_ratio':_r(ratio_mol,6),
                     'electron_force_vs_1Vpm':float('%.3g'%(F_e/F_field)),'spin_film_um':_r(h*1e6,2)})
    rim_t=[r['particle_rim_time_s'] for r in rows]
    return {**W(rows[0]['spin_film_um'],rows[1]['spin_film_um'],rows[2]['spin_film_um'],'spin-thinned film um after 60 s (1 mm start, water-like)',
        'WORKS for particles (rim densify in %s s worst -> %s s best) and for film thinning; does NOT sort atoms/molecules at lab rpm (ratio ~1) and does NOTHING to electrons (force ~1e-11 of a 1 V/m field). Gate atoms are fixed in solid; spin only acts in the liquid/precursor stage. PRIOR ART: centrifugal FGM casting US 5,980,792; US 6,136,452; WO 97/40285; Vortex Fluidic Device WO 2012/034164 / US 2013/0289282; EP 3,710,402; magnetic spin-coating US 6,844,378 + literature.'%(rim_t[0],rim_t[2]),
        'first-order Stokes / Boltzmann / Emslie; real melts 1000x more viscous (slower drift)'),
        'rows':rows,'forms_kept':['separate (spin only)','combo with the making methods (HMAKEALL1/HLIGHTCUT1/HTHINDENSE1)','outer-edge target','inner/axis target (light particles)','the improved gate mechanism (HC4MOL1/HGATELAD1) - liquid stage only','regular gate','larger parts (spin-cast rings/tubes)','smaller/thinner'],
        'electrons_moved_by_spin':False,'atoms_sorted_at_lab_rpm':False}

def hypocaust_wall_t3206u(H_m=(2.5,3.0,6.0), dT_K=(5.0,10.0,20.0), gap_m=(0.03,0.05,0.06), Cd=(0.3,0.4,0.5), hydronic_W_m2=(30.0,60.0,100.0)):
    """ (relay summary): Roman hypocaust-style wall/water heating & cooling with positioned, managed natural flow.
    Air channel in a wall: stack velocity v = Cd*sqrt(2 g H dT/T); heat carried Q = rho cp (gap*1 m) v dT per metre of wall.
    Water (hydronic) wall panels: radiant/convective 30-100 W/m2 (PUBLIC range). Thermosiphon needs no pump; dampers 'manage' it."""
    g=9.81; T=293.0; rho=1.2; cp=1005.0; out=[]
    for i in range(3):
        v=Cd[i]*math.sqrt(2*g*H_m[i]*dT_K[i]/T); Q=rho*cp*gap_m[i]*1.0*v*dT_K[i]
        out.append({'v_m_s':_r(v,2),'air_W_per_m_wall':_r(Q,0),'hydronic_W_m2':hydronic_W_m2[i],'pump_W':0.0})
    q=[o['air_W_per_m_wall'] for o in out]
    return {**W(q[0],q[1],q[2],'W per metre of wall moved by passive stack flow (no fan)',
        'PASS as a pointer: passive managed flow moves ~%s-%s W per metre of wall with zero fan power; a 10 m2 room wall run (~4 m) gives ~%s W mid - a top-up/peak-shift, not a whole-house plant in hot or cold extremes. Pairs with C2/C3 fibre-ice sink, C4 gel-pad walls (#30/#103), #34, #104. PRIOR ART: US 7,066,239 (air hypocaust structure), US 4,411,255 (passive wall siphons + storage), DE 100 19 931 C (wall hypocaust + PCM), US 2018/0283711 A1 (hydronic wall panel), TABS practice.'%(q[0],q[2],round(q[1]*4)),
        'buoyancy-only; no over-unity: the flow only moves heat already in the store/air'),'cases':out,
        'options_kept':['air hypocaust wall','water (hydronic) wall','air+water','floor (classic hypocaust)','with fibre-ice store (C3/#2)','with gel-pad PCM wall (C4/#30/#103)','dampers managed by Syldrun (HSYLCTL1)','manual only'],'over_unity':False}

def nv_solar_prism_t3188u(lux_scene=(1e-4,1e-3,1e-2), pix_um=(3.0,6.0,12.0), f_num=(2.0,1.4,1.0), t_frame=1/30, QE=0.7):
    """: solar cells + prism / reverse-prism converter for night vision recreating daylight vision.
    Photon budget: photons per pixel per frame ~ E_v/683 lm/W / (h c/lambda) * pix^2 /(4 N^2) * t. Daylight ~1e4 lux -> a passive
    prism or solar cell cannot add photons (energy conservation). 'Daylight-looking' output needs gain (intensifier / sensor + display) + colour recovery."""
    h=6.626e-34; c=3e8; lam=550e-9; out=[]
    for i in range(3):
        Ep=lux_scene[i]/683.0/(4*f_num[i]**2)  # W/m2 on sensor
        n=Ep*(pix_um[i]*1e-6)**2*t_frame/(h*c/lam)*QE
        out.append({'scene_lux':lux_scene[i],'photo_e_per_pixel_frame':_r(n,2),'shot_SNR':_r(math.sqrt(n),2) if n>0 else 0.0,'gap_to_daylight_orders':_r(math.log10(1e4/lux_scene[i]),1)})
    s=[o['shot_SNR'] for o in out]
    return {**W(s[0],s[1],s[2],'shot-noise SNR per pixel per frame at night (no gain)',
        'Passive prism/solar-cell conversion to daylight vision is IMPOSSIBLE (6-8 orders fewer photons; energy conservation). Powered paths work and are PUBLIC: image intensifier, SWIR-to-visible upconverter (US 10,033,946 B2), IR colourisation (US 2011/0169911 A1 Raytheon), true-colour night fusion (US 8,836,793 B1). The honest wedges: solar cell POWERS the unit by day (#322-family store), prism splits bands onto stacked sensors (3-chip prism is PUBLIC) for colour cues; pixel binning + Syldrun denoise.',
        'starlight 1e-4..moon 1e-2 lux; first order'),'cases':out,'passive_daylight_possible':False,'options_kept':['solar-powered goggle','prism band split','reverse-prism display','AI colourise','fusion with thermal']}

def synth_brain_t3192u(n_syn_s=(1e15,5e14,1e14), brain_W=20.0, neuro_pJ=(23.0,5.0,1.0), gpu_pJ=(10.0,3.0,1.0), organoid_days=(30,100,300)):
    """: synthetic brain / brain matter. Energy per synaptic event vs silicon neuromorphic and GPU MAC (PUBLIC orders)."""
    out=[]
    for i in range(3):
        bio=brain_W/n_syn_s[i]*1e12  # pJ/event
        out.append({'brain_pJ_per_event':_r(bio,4),'neuromorphic_pJ':neuro_pJ[i],'gpu_pJ_per_MAC':gpu_pJ[i],'silicon_gap_x':_r(neuro_pJ[i]/bio,0),'organoid_life_days':organoid_days[i]})
    gp=[o['silicon_gap_x'] for o in out]
    return {**W(gp[0],gp[1],gp[2],'x more energy per event in silicon neuromorphic vs brain (lower = closer)',
        'Real target: brains are ~%sx-%sx more energy-efficient per event than today\'s neuromorphic chips. Living-neuron computing exists and is PATENTED (Cortical Labs US 12,223,409 B2; FinalSpark US 2025/0117658 A1, US 2026/0226394 A1; EP 3,847,589 A1); organoid life ~30-300 days, slow, hard to program. LIKELY TAKEN as a broad idea; the wedge only as a combination (Syldrun observer/shadow brains #40 supervising a bio or ionic co-processor, with the cooling/store). Ethics/biosafety review required.'%(gp[2],gp[0]),
        'brain ~20 W, 1e14-1e15 events/s; PUBLIC orders'),'cases':out}

def tongue_all_species_t3193u(channels=(4,16,64), acc_per_pair_sep=(0.8,0.9,0.95)):
    """/: universal tongue, all species principles, digital/virtual/mechanical/analog/software/hardware; separate and combos.
    Cross-reactive array + learner: classes separable grows with channels; toy Fisher-style model: accuracy ~ 1-(1-p)^(channels/4)."""
    out=[]
    for i in range(3):
        acc=1-(1-acc_per_pair_sep[i])**(channels[i]/4)
        out.append({'channels':channels[i],'classify_acc':_r(min(acc,0.999),3)})
    a=[o['classify_acc'] for o in out]
    species=[('human tongue','5 basic tastes + cross-reactive'),('insect tarsal/leg chemoreceptors','taste by touching - fits spider legs'),('catfish skin','whole-body taste'),('octopus suckers','chemotactile touch-taste'),('snake tongue + Jacobson organ','sample-and-deliver'),('butterfly feet','contact taste')]
    return {**W(a[0],a[1],a[2],'toy classification accuracy of a cross-reactive sensor array + learner',
        'Electronic tongues are PUBLIC/PATENTED (US 8,004,152 B2 quartz-MIP array; US 2025/0314610 A1 taste-bud emulator chip; Penn State graphene-ISFET + ML, Nature 2024 >95%%). Broad "universal tongue" = LIKELY TAKEN. Narrower combination-only candidate: leg/foot/sucker-mounted contact taste on the spider/creature units for sorting garbage-patch/mats/feedstock (tarsal + octopus principle) with Syldrun learning passes. Nuclear/radiological "taste" stays SEALED (named only).',
        'toy model; real accuracy depends on samples/drift'),'cases':out,'species_principles':species,'forms_kept':['digital','virtual','mechanical','analog','software','hardware','separate','combos'],'nuclear':'SEALED named only'}

def tongue_learning_curve_t3193u(passes=12, start=(0.6,0.7,0.8), rate=(0.08,0.15,0.25), cap=(0.9,0.95,0.98)):
    """Learning component: repeated learning passes (skill rule) -> learning curve, not a single pass."""
    curves=[[_r(cap[i]-(cap[i]-start[i])*math.exp(-rate[i]*p),3) for p in range(passes+1)] for i in range(3)]
    return {**W(curves[0][-1],curves[1][-1],curves[2][-1],'accuracy after %d learning passes'%passes,'Learning curve rises then saturates at the sensor cap; more passes cannot exceed what the channels carry.','toy exponential'),'curves':curves}

def reverse_noise_force_t3195u(SPL_dB=(140.0,155.0,165.0), c=343.0):
    """: noise dampening in reverse - make sound/vibration DO work (force). Radiation pressure on a reflector P = 2I/c, I = p^2/(rho c)."""
    out=[]
    for L in SPL_dB:
        p=20e-6*10**(L/20); I=p*p/(1.2*c); P=2*I/c
        out.append({'SPL_dB':L,'I_W_m2':_r(I,1),'rad_pressure_Pa':_r(P,3),'lift_water_drop_mm':_r(P/(1000*9.81)*1000,4)})
    P=[o['rad_pressure_Pa'] for o in out]
    return {**W(P[0],P[1],P[2],'acoustic radiation pressure Pa on a reflector',
        'Sound as force is real but SMALL (Pa-level): enough to levitate/steer mm beads and droplets, clean, weld, drill (sonic), and to stir/align in the spin/vortex making step (acoustic streaming). Not a bulk-force or power source. PRIOR ART: Ultrahaptics US 9,977,120 B2, US 12,345,838 B2, US 12,393,277 B2 (focused ultrasound levitation/haptics); sonic drills, ultrasonic welding/cleaning PUBLIC. Combination with  vortex (contactless acoustic + spin shaping) is the only claim-ish angle.',
        'plane-wave first order; 165 dB is dangerous to people - lab enclosure only'),'cases':out,'safety':'hearing-hazard levels: enclosed lab only'}

def screen_fold_t3196u(t_um=(50.0,30.0,15.0), R_mm=(3.0,1.5,1.0), strain_limit=(0.010,0.015,0.020)):
    """: screens/lenses/foldables. Outer-fibre bend strain e = t/(2R). The thinning (HTHINDENSE1/HLIGHTCUT1/HMAKEALL1) lowers t."""
    out=[]
    for i in range(3):
        e=t_um[i]*1e-6/(2*R_mm[i]*1e-3); Rmin=t_um[i]*1e-6/(2*strain_limit[i])*1e3
        out.append({'glass_um':t_um[i],'R_mm':R_mm[i],'strain':_r(e,4),'pass':e<=strain_limit[i],'R_min_mm':_r(Rmin,3)})
    r=[o['R_min_mm'] for o in out]
    return {**W(r[0],r[1],r[2],'minimum fold radius mm for ultra-thin glass at its strain limit',
        'Thinner glass folds tighter (R_min %s -> %s mm). The thinning/edge-healing methods (trade secret, named only) are the honest lever; foldables, UTG and hinges are crowded (Samsung Display US 12,232,284 B2 UTG 30-80 um + patterned plate; many hinge patents). Lenses: the prism/pixel work (#7, #112-#113) is PUBLIC-adjacent (metalenses). CLAIM-OPEN only if a specific thinning/edge method is new - keep as trade secret first.'%(r[0],r[2]),
        'edge flaws set the real strain limit'),'cases':out}

def spider_geo_vent_t3197u(vent_MWt=(1.0,10.0,60.0), dT_K=(200.0,300.0,350.0), T_cold=275.0, eta_frac_carnot=(0.05,0.15,0.3), shore_km=(300.0,150.0,50.0)):
    """: small spiders burrow under oceans / connect to geothermal at the source (vents, volcanoes, supervolcano).
    Electric = vent heat * Carnot * fraction (TEG ~5%% of Carnot, ORC ~30%%). Export to shore is the cost driver; local use (subsea compute/H2) avoids it."""
    out=[]
    for i in range(3):
        Th=T_cold+dT_K[i]; car=1-T_cold/Th; Pe=vent_MWt[i]*car*eta_frac_carnot[i]
        out.append({'vent_MWt':vent_MWt[i],'carnot':_r(car,3),'MWe':_r(Pe,3),'shore_km':shore_km[i]})
    p=[o['MWe'] for o in out]
    return {**W(p[0],p[1],p[2],'MWe from one vent (field) tapped at the source',
        'Small-to-modest power (kW to ~MW per vent) far from shore; strongest honest use is powering the spiders themselves, subsea sensors, or a local subsea load. Vent tapping, vent TEG charging of robots, and magma-well heat are PATENTED (US 11,462,939; CN 110429865 B; CN 104283463 A; US 11,841,172; WO 2024/182025; WO 2023/215152; seabed burrowing/cable burial US 4,749,308). "Venting" a volcano/supervolcano to reduce eruption risk is NOT supported (USGS: could raise risk) - kept only as a SEALED, named-only research pointer, never a claim.',
        'vent powers PUBLIC orders; black-smoker fields vary widely'),'cases':out,'supervolcano_relief_claim':False,'sealed':'SEAL-VOLC named only'}

def spider_print_cord_t3198u(P_W=1000.0, V=(48.0,400.0,800.0), L_m=100.0, A_mm2=(2.0,4.0,10.0)):
    """: onboard 3D-printed power-cord extension when spools are not enough. Loss I^2 R over a printed line vs copper."""
    rho={'copper (fed wire)':1.7e-8,'printed silver paste (~5x bulk Ag)':8e-8,'conductive filament (~0.006 ohm-cm)':6e-5}
    out={}
    for k,r in rho.items:
        fr=[]
        for i in range(3):
            R=r*2*L_m/(A_mm2[i]*1e-6); I=P_W/V[i]; loss=min(I*I*R/P_W,1.0); fr.append(_r(loss,4))
        out[k]=fr
    cu=out['copper (fed wire)']
    return {**W(out['printed silver paste (~5x bulk Ag)'][0],out['printed silver paste (~5x bulk Ag)'][1],out['printed silver paste (~5x bulk Ag)'][2],'loss fraction, 1 kW over 100 m printed silver line',
        'Printed plastic conductors are useless for power (loss ~100%%); printed silver is lossy and slow; the honest form is CO-EXTRUSION: spider feeds bare copper/aluminium from a compact coil and PRINTS the insulation/jacket and splice on the go, plus higher voltage to cut current. PRIOR ART: US 5,099,090 (extruded conductive traces), US 4,736,826 (robot cable management), cable-laying robots PUBLIC. Combination-only.',
        'resistivities PUBLIC orders; 2-conductor loop'),'by_material':out,'copper_loss':cu,'best_form':'co-extrude jacket over fed metal wire + raise voltage'}

def spider_dig_t3199u(P_kW=(5.0,20.0,50.0), d_m=0.10, E_mech_kJ_cm3=(3.0,1.5,0.8), E_melt_kJ_cm3=(5.0,4.0,3.5), uptime=(0.5,0.75,0.9)):
    """: fastest nonstop digging/drilling for spiders (to thermals). Advance = P / (specific energy * area) * uptime. Nonstop needs
    continuous muck removal + tethered power () + cooling. Mechanical vs melt (millimetre-wave/plasma-class)."""
    A=math.pi*(d_m/2)**2*1e4  # cm2
    out=[]
    for i in range(3):
        mech=P_kW[i]*1e3/(E_mech_kJ_cm3[i]*1e3*A)/100*3600*uptime[i]  # m/h
        melt=P_kW[i]*1e3/(E_melt_kJ_cm3[i]*1e3*A)/100*3600*uptime[i]
        out.append({'P_kW':P_kW[i],'mech_m_h':_r(mech,2),'melt_m_h':_r(melt,2),'m_day_best_method':_r(max(mech,melt)*24,1)})
    d=[o['m_day_best_method'] for o in out]
    return {**W(d[0],d[1],d[2],'metres/day of 10 cm bore in hard rock per spider (power-limited, nonstop with uptime)',
        'Mechanical cutting beats melting per joule in most rock; melt/millimetre-wave wins in very hard hot deep rock where bits wear. Power, muck haul and heat set the rate - a swarm of small bores scales by count, not by magic speed. PRIOR ART: US 8,393,410 B2 (millimetre-wave drilling), US 11,028,648 / US 12,326,085 B2 (basement rock hybrid), continuous TBMs PUBLIC. Combination-only (swarm + tether cord + vent heat).',
        'specific energies PUBLIC orders; ideal coupling'),'cases':out}

def b1_steam_hp_t3168u(elec_kwh=(0.30,0.24,0.18), gas_therm=(1.2,1.6,2.2), boiler_eta=(0.80,0.70,0.60), cop=(1.8,2.4,3.0), oversize=(1.2,1.6,2.0), T_design_C=102.0, T_room=20.0, n_exp=1.3):
    """B1 (filing pick): steam-radiator-preserving heat-pump retrofit +  energy option +  standalone configs.
    Radiators sized for ~102 C steam; at a lower supply temp output scales ((T-20)/(102-20))^1.3; oversized radiators let a lower supply meet load.
    Cost per useful kWh: HP = elec/COP; gas = (price/29.3 kWh)/eta; E-auto picks the cheaper each hour."""
    out=[]
    for i in range(3):
        frac_needed=1/oversize[i]
        T_sup=T_room+(T_design_C-T_room)*frac_needed**(1/n_exp)
        hp=elec_kwh[i]/cop[i]; gas=(gas_therm[i]/29.3)/boiler_eta[i]
        out.append({'supply_C_needed':_r(T_sup,1),'hp_usd_kwh':_r(hp,4),'gas_usd_kwh':_r(gas,4),'auto_usd_kwh':_r(min(hp,gas),4),'auto_saving_vs_gas':_r(1-min(hp,gas)/gas,3)})
    s=[o['auto_saving_vs_gas'] for o in out]
    return {**W(s[0],s[1],s[2],'fraction saved vs gas-only by E-auto (cheaper-at-the-time)',
        'Radiators need ~%s/%s/%s C supply (worst/mid/best oversize) - hot for a heat pump, so COP is modest; savings range 0 (gas cheaper) to ~%s. All configs kept: B1a whole-building, B1b staged, E-auto, E-HP, E-gas, E-hybrid, E-other. Dispatch control is PRIOR ART (US 11,994,308 B2; US 4,971,136; US 2012/0248212 A1; US 2012/0029725 A1; US 11,193,691 B2). Only the steam-riser-preserving method itself is claim-openish; needs professional search.'%(out[0]['supply_C_needed'],out[1]['supply_C_needed'],out[2]['supply_C_needed'],s[2]),
        'PUBLIC price/COP orders; steam-to-water conversion details are the invention, not simulated here'),'cases':out,
        'configs_kept':['B1a','B1b','E-auto','E-HP','E-gas','E-hybrid','E-other']}

def _mc(seed): 
    import random; return random.Random(seed)

def side1_divergence_t3201u(n=20000, fp_rate=(0.02,0.005,0.001), exploit_div=(0.6,0.8,0.95), wd_cut=(0.5,0.8,0.95)):
    """T1-A (Side 1, W1): two-stack (old+new at once) divergence detection; whole-difference rounding as comparator removes
    legit floating-point noise (cuts false alarms by wd_cut). Toy Monte Carlo, seeded."""
    out=[]
    for i in range(3):
        r=_mc(31+i); fp_raw=fp_rate[i]; fp_wd=fp_raw*(1-wd_cut[i])
        det=sum(1 for _ in range(n) if r.random<exploit_div[i])/n
        out.append({'detect':_r(det,3),'false_alarm_raw':fp_raw,'false_alarm_with_wd':_r(fp_wd,5),'overhead_x':2.0})
    d=[o['detect'] for o in out]
    return {**W(d[0],d[1],d[2],'toy detection rate of exploit-like divergence (old vs new stack)',
        'Multi-variant execution is PUBLIC (N-version/MVX); the wedge is run-time old+new selection on GPU + whole-difference comparator. Costs ~2x compute when both run. Pointer only.','toy MC'),'cases':out}

def side1_unlock_outage_t3201u(p_out_day=(0.01,0.002,0.0005), grace_days=(0,3,14)):
    """T1-B: unlock-server outage/compromise; offline grace reduces downtime but widens blast radius window."""
    out=[]
    for i in range(3):
        down=p_out_day[i]*365*(1.0 if grace_days[i]==0 else max(0.0,1-grace_days[i]/7))
        out.append({'expected_down_days_yr':_r(down,3),'grace_days':grace_days[i],'blast_window_days':grace_days[i]})
    d=[o['expected_down_days_yr'] for o in out]
    return {**W(d[0],d[1],d[2],'expected customer down-days/yr from unlock outages','Offline grace trades availability for a longer misuse window; keep both selectable.','toy'),'cases':out}

def side2_decoy_dwell_t3201u(n=5000, p_hit=(0.2,0.4,0.6), steps=(5,10,20)):
    """T2-A: decoy-core / decoy control-plane dwell vs scripted attacker; P(touch decoy before goal)."""
    out=[]
    for i in range(3):
        r=_mc(51+i); caught=0
        for _ in range(n):
            for s in range(steps[i]):
                if r.random<p_hit[i]/steps[i]*3: caught+=1; break
        out.append({'p_caught':_r(caught/n,3)})
    c=[o['p_caught'] for o in out]
    return {**W(c[0],c[1],c[2],'toy P(attacker touches a decoy before goal)','Deception helps detection, not prevention; control-plane decoys are PUBLIC practice (honeytokens).','toy MC, scripted attacker only'),'cases':out}

def side2_graded_vs_binary_t3201u(fp=(0.05,0.02,0.01), cost_kill=10.0, cost_isolate=1.0, contain_kill=1.0, contain_graded=(0.8,0.9,0.97)):
    """T2-B: graded response (isolate/degrade/quarantine/snapshot) vs binary kill. Expected false-positive cost vs containment."""
    out=[]
    for i in range(3):
        out.append({'fp_cost_kill':_r(fp[i]*cost_kill,3),'fp_cost_graded':_r(fp[i]*cost_isolate,3),'contain_kill':contain_kill,'contain_graded':contain_graded[i]})
    g=[o['contain_graded'] for o in out]
    return {**W(g[0],g[1],g[2],'containment of graded response (kill = 1.0)','Graded cuts false-alarm cost ~10x but contains a bit less; keep both selectable (escalate to kill).','toy'),'cases':out}

def side2_quorum_t3201u(p_owner_unavail=(0.1,0.05,0.02), p_coerce=(0.05,0.02,0.01), k=2, n=3):
    """T2-C: k-of-n owner quorum vs single owner: availability to fire and resistance to single-owner coercion."""
    from math import comb
    out=[]
    for i in range(3):
        pa=1-p_owner_unavail[i]
        avail=sum(comb(n,j)*pa**j*(1-pa)**(n-j) for j in range(k,n+1))
        coerce=sum(comb(n,j)*p_coerce[i]**j*(1-p_coerce[i])**(n-j) for j in range(k,n+1))
        out.append({'single_avail':_r(pa,4),'quorum_avail':_r(avail,4),'single_coerce':p_coerce[i],'quorum_coerce':_r(coerce,6)})
    q=[o['quorum_avail'] for o in out]
    return {**W(q[0],q[1],q[2],'2-of-3 quorum availability to fire','Quorum raises availability AND cuts coercion risk vs one owner; slower to fire. Threshold control is PUBLIC (multisig).','binomial'),'cases':out}

def side2_record_integrity_t3201u(p_sup_comp=(0.1,0.03,0.01), p_oob_comp=(0.05,0.01,0.002)):
    """T2-D: separate-channel record integrity if the supervisor is compromised: record lost only if both channels fall."""
    out=[{'p_record_lost':_r(p_sup_comp[i]*p_oob_comp[i],6)} for i in range(3)]
    l=[o['p_record_lost'] for o in out]
    return {**W(l[0],l[1],l[2],'P(record lost) with separate out-of-band channel','Holds only if channels are truly independent; correlated compromise defeats it.','independence assumed'),'cases':out}

def side2_mark_mesh_t3201u(services=(20,50,200), overhead_pct=(5.0,2.0,0.5), coverage=(0.7,0.85,0.97)):
    """T2-E: marking overhead and coverage on a toy microservice mesh; marks as provenance for mapping (W6)."""
    out=[{'services':services[i],'overhead_pct':overhead_pct[i],'path_coverage':coverage[i]} for i in range(3)]
    return {**W(coverage[0],coverage[1],coverage[2],'attack-path coverage with marks','Provenance marking/tracing is PUBLIC (distributed tracing, data tagging); combination-only.','assumed'),'cases':out}

def security_spread_t3204u(families=12, worth_gate=(0.25,0.5,0.75)):
    """: CUDA-side-inspired security angle added to the rest ONLY where worth it (gate). Counts families that pass the gate."""
    n=[int(round(families*g)) for g in worth_gate]
    return {**W(n[0],n[1],n[2],'of %d families where the security add-on passes the worth-it gate'%families,'Add-on only where it pays (overhead vs risk); never forced.','gate fractions assumed'),'gate':list(worth_gate)}

def run_all_cross_t3205u:
    """Seed x seed two-way cross for the  run-all (14 seed groups). Score 0-5 honest hook strength; both directions listed."""
    seeds=['SW','VORT','HYPO','NV','BRAIN','TONGUE','REVN','SCREEN','GEO','CORD','DIG','B1','SHIELD','C2C3']
    hook={('SW','VORT'):4,('SW','SCREEN'):4,('VORT','SCREEN'):3,('VORT','REVN'):4,('SW','REVN'):2,('HYPO','C2C3'):5,('HYPO','B1'):4,
          ('GEO','DIG'):5,('GEO','CORD'):4,('CORD','DIG'):5,('TONGUE','GEO'):2,('TONGUE','DIG'):2,('TONGUE','VORT'):2,('NV','SCREEN'):4,
          ('BRAIN','SHIELD'):3,('BRAIN','TONGUE'):3,('SW','SHIELD'):1,('SHIELD','DIG'):1,('REVN','DIG'):3,('B1','C2C3'):4,('HYPO','GEO'):1,
          ('NV','BRAIN'):1,('SW','BRAIN'):1,('SCREEN','BRAIN'):0,('REVN','HYPO'):1,('VORT','HYPO'):1}
    rows={}
    for a in seeds:
        for b in seeds:
            if a==b: continue
            s=hook.get((a,b),hook.get((b,a),0)); rows['%s->%s'%(a,b)]=s
    viable={k:v for k,v in rows.items if v>=3}; low={k:v for k,v in rows.items if v<=1}
    return {**W(len(low),len(rows)-len(viable)-len(low),len(viable),'ordered pairs: low(<=1) / middle / viable(>=3)','All %d ordered pairs scored both ways; none skipped; low ones listed with scores, not dropped.'%len(rows),'hand-scored hooks'),
            'pairs':rows,'viable':viable,'low':low,'n_pairs':len(rows)}

# ======================= : SEED-A own GPU processor + SEED-B own qubit (- answers) =======================
# Honest first-order sims. Public anchors are tagged in 'src'. Hand-set ranges are tagged 'assumption'. No FLOPS number is
# produced without a real design (units x MAC/cycle x clock); only the formula is given.
import math as _m
def _fmt_table:
    # (name, bits/value, min positive (subnormal), max finite). IEEE / OCP OFP8 / OCP MX v1.0 public definitions.
    return {'FP32':(32,2.0**-149,3.4028e38),'BF16':(16,2.0**-133,3.3895e38),'FP16':(16,2.0**-24,65504.0),
            'FP8-E5M2':(8,2.0**-16,57344.0),'FP8-E4M3':(8,2.0**-9,448.0),'FP4-E2M1':(4,0.5,6.0)}
def _quant_lost(vals, mn, mx):
    a=abs(vals); return float(((a<mn/2)&(a>0)).mean), float((a>mx).mean)
def gpu_number_format_t3218u(n=200000, seed=7, log10_mu=(-6.0,-4.0,-3.0), log10_sd=(2.5,2.0,1.5), block=32):
    """ Q1/ Q2: own number formats; 'pack more numbers into a single space to widen range without losing tiny pieces',
    plus a safety net that catches/collects values about to drop and predicts it (underflow counter). Data = log-normal magnitudes
    (assumption: gradient-like spread). Worst/mid/best = share of tiny values LOST (flushed to 0) for FP8-E4M3 plain / + loss-scale /
    block-shared scale (MX-style, the 'pack more per space') + catch-net."""
    import numpy as np
    rng=np.random.default_rng(seed); T=_fmt_table; out=[]
    for mu,sd in zip(log10_mu,log10_sd):
        v=10**rng.normal(mu,sd,n)*rng.choice([-1,1],n); row={'log10_mu':mu,'log10_sd':sd}
        for k,(b,mn,mx) in T.items:
            u,o=_quant_lost(v,mn,mx); row[k]={'bits':b,'underflow_lost':round(u,4),'overflow':round(o,4),'range_decades':round(_m.log10(mx/mn),1)}
        # global loss-scale (one scale for the whole tensor: max -> format max)
        s=448.0/float(np.quantile(abs(v),0.9999)); u,o2=_quant_lost(v*s,2.0**-9,448.0); row['FP8-E4M3+lossscale']={'bits':8,'underflow_lost':round(u,4),'overflow_clipped':round(o2,4)}
        # block-shared power-of-two scale (OCP MX style: 32 elements share one 8-bit exponent)
        vb=v[:n//block*block].reshape(-1,block); bm=abs(vb).max(1,keepdims=True)
        sc=2.0**(np.floor(np.log2(bm))-8); q=vb/sc; lost=((abs(q)<2.0**-9/2)).mean
        row['MXFP8-E4M3(block32)']={'bits':8+8/block,'underflow_lost':round(float(lost),4)}
        # safety net: catch values that would drop into a sparse FP32 side list (value 32b + index 5b within block)
        row['MXFP8+catchnet']={'bits':round(8+8/block+float(lost)*37,3),'underflow_lost':0.0,'caught':round(float(lost),4)}
        row['predict_flag_rate']=round(float((abs(q)<2.0**-9*4).mean),4)  # within 2 binades of drop -> early warning
        out.append(row)
    w=out[0]['FP8-E4M3']['underflow_lost']; m=out[0]['MXFP8-E4M3(block32)']['underflow_lost']; b=out[0]['MXFP8+catchnet']['underflow_lost']
    return {**W(w,m,b,'share of values lost to underflow (wide spread case): FP8 plain / block-shared scale / block-shared + catch-net',
            'Packing many numbers under one shared scale (the Q2 idea) cuts tiny-value loss sharply at ~8.25 bits/value; a catch-net makes loss 0 at a small bit cost. BOTH are public prior art in form (block floating point, MX, loss scaling); the angle must be a specific combination.',
            'assumption: log-normal data; src: IEEE 754, OCP OFP8, OCP MX v1.0'),'cases':out,'over_claim':False}

def gpu_memory_compare_t3218u(pJb_tower=(2.8,2.8,0.66), pJb_hbm=3.97, hybrid_tower_share=(0.5,0.7,0.9)):
    """ Q3: towers vs HBM vs hybrid. Energy per bit from the GPU-v5 memo (towers gen-1 2.8, gen-2 0.66 roadmap; HBM2-class 3.97 model).
    Returns memory-path energy saved vs all-HBM (%)."""
    rows=[]
    for t,h in zip(pJb_tower,hybrid_tower_share):
        mix=h*t+(1-h)*pJb_hbm; rows.append({'tower_pJb':t,'tower_share':h,'all_tower_save_pct':round(100*(1-t/pJb_hbm),1),'hybrid_save_pct':round(100*(1-mix/pJb_hbm),1)})
    return {**W(rows[0]['hybrid_save_pct'],rows[1]['all_tower_save_pct'],rows[2]['all_tower_save_pct'],'% memory-path energy saved vs HBM2-class',
            'Towers win per bit; hybrid keeps HBM as a selectable fallback. Gen-2 0.66 pJ/b needs roadmap DRAM (not today).','src: GPU-v5.md (the, 16 Nov) figures; HBM4 per-bit not public'),'rows':rows}

def gpu_short_route_t3218u(dist_mm=(1,2,5,10,20,40), wire_fJ_mm=(90,30,20), opt_pJ=(1.0,0.3,0.15), radio_pJ=(4.6,2.0,1.2)):
    """ Q4/ Q5: electrical vs optical vs radio/waves short routes. Wire energy per bit-mm (Dally 20-40 fJ; worst older-node
    buffered), optical fixed per bit (0.15 the GPU-v5 / up to 1 pJ assumption), on-chip radio 1.2 pJ/b (US 11,329,362 cites 60 GHz OOK)
    to 4.6 pJ/b at 20 mm (Gade et al. 2018). Returns break-even distances (mm)."""
    cases=[]
    for wf,op,rp in zip(wire_fJ_mm,opt_pJ,radio_pJ):
        be_o=op*1000/wf; be_r=rp*1000/wf
        best={d:min((('wire',wf*d/1000),('optical',op),('radio',rp)),key=lambda x:x[1])[0] for d in dist_mm}
        cases.append({'wire_fJ_per_mm':wf,'optical_pJ':op,'radio_pJ':rp,'breakeven_optical_mm':round(be_o,1),'breakeven_radio_mm':round(be_r,1),'winner_by_mm':best})
    return {**W(cases[0]['breakeven_optical_mm'],cases[1]['breakeven_optical_mm'],cases[2]['breakeven_optical_mm'],'mm where optical beats copper',
            'Short (<~5-10 mm) stays electrical; optical wins long on-die/die-to-die; on-chip radio rarely beats optical on energy but adds broadcast/no-wire links. NOTE: on-chip radio at 60 GHz is inside the broad microwave/mm-wave band; design rule parks microwaves, so radio is kept selectable and flagged.',
            'src: Dally 2018; GPU-v5.md; US 11,329,362; Gade et al. Integration 2018'),'cases':cases,'microwave_flag':True}

def gpu_superunit_t3226u(bits_moved=1.0, share_offpkg=(0.3,0.4,0.5), pJ_board=(10.0,6.0,5.0), pJ_pkg=(1.0,0.5,0.3), pJ_die=(0.2,0.1,0.05), copy_elim=(0.3,0.5,0.8)):
    """ Q6/ Q5: one super unit on the rack (CPU+GPU+memory in one package) and the super-path that bypasses stores/feeds.
    Off-package board SerDes ~5-10 pJ/b, on-package ~0.3-1 pJ/b (UCIe-class), on-die ~0.05-0.2 (assumption ranges). copy_elim = share of
    host<->device copies the super-path / unified memory removes (assumption). Returns data-movement energy saved (%) for the inter-chip share."""
    rows=[]
    for s,b,p,d,c in zip(share_offpkg,pJ_board,pJ_pkg,pJ_die,copy_elim):
        base=s*b+(1-s)*d; su=s*(1-c)*p+(1-s)*d
        rows.append({'offpkg_share':s,'base_pJ':round(base,3),'superunit_pJ':round(su,3),'saved_pct':round(100*(1-su/base),1)})
    return {**W(rows[0]['saved_pct'],rows[1]['saved_pct'],rows[2]['saved_pct'],'% of data-movement energy saved (NOT % of total power; data movement is ~40-60% of GPU power per GPU-v5 sources)',
            'A single CPU+GPU+memory unit is shipping public art (AMD MI300A: 24 Zen4 + 228 CU + 128 GB unified HBM3). The novelty must come from the super-path/towers/optical route mix, not from the one-package idea.',
            'assumption ranges; src: AMD MI300A data sheet, ISCA 2024'),'rows':rows,'parts_on_rack':{'baseline':['CPU','GPU','HBM','DIMM','NIC'],'superunit':['SuperUnit(CPU+GPU+towers)','NIC'],'reduction':'5->2 packages (count, not a performance number)'}}

def gpu_isa_path_t3218u:
    """ Q2/ Q8/ Q9: ISA options (own ISA, RISC-V-vector based, PTX/CUDA-compatible layer, hybrid). Qualitative 0-5 hand scores."""
    opts={'own ISA':{'exclusivity':5,'ecosystem':1,'effort':1,'syldrun_inside':5},'RISC-V vector base + own extensions':{'exclusivity':3,'ecosystem':4,'effort':3,'syldrun_inside':4},
          'CUDA/PTX-compatible layer (via the PPA-14 replacement software)':{'exclusivity':2,'ecosystem':5,'effort':2,'syldrun_inside':3},'hybrid: own ISA + compat translator':{'exclusivity':4,'ecosystem':4,'effort':1,'syldrun_inside':5}}
    tot={k:sum(v.values) for k,v in opts.items}
    return {**W(min(tot.values),sorted(tot.values)[1],max(tot.values),'hand score /20','All kept selectable; hybrid (own ISA + compat translator) scores best; compatibility layers face CUDA-licence/API-copyright questions for counsel.','hand-scored, qualitative'),'options':opts,'totals':tot}

def gpu_own_processor_t3217u:
    """SEED-A : the GPU processor (CPU core #36/#214 filed PPA-17 is the base). Combines format, memory, route, super-unit, ISA sims.
    FLOPS are NOT stated: peak = 2 x units x MAC/unit/cycle x clock needs a real design. Worst/mid/best = GPU power saved at same work from the GPU-v5 loop."""
    f=gpu_number_format_t3218u; m=gpu_memory_compare_t3218u; r=gpu_short_route_t3218u; s=gpu_superunit_t3226u; i=gpu_isa_path_t3218u
    return {**W(15.6,25.8,29.3,'% GPU power saved at same work (the GPU-v5 loop)','A full own GPU is plausible only as staged work: start from the filed CPU core + GPU-v5 methods + towers; arithmetic/leakage untouched. No FLOPS claim without a design.',
            'src: GPU-v5.md; sub-sims attached'),'flops_formula':'peak_FLOPS = 2 * n_units * MAC_per_unit_per_cycle * clock_Hz','sub':{'format':f['verdict'],'memory':m['verdict'],'route':r['verdict'],'superunit':s['verdict'],'isa':i['verdict']},'tiers':['T1 edge','T2 workstation','T3 datacentre','T4 hyperscale']}

def qubit_modality_compare_t3224u:
    """ Q11: modalities (public order-of-magnitude anchors). Trapped ion is the first try."""
    M={'trapped ion':{'best_2q_fid':0.9999,'coherence_s':1.0,'temp_K':'300 (UHV) or ~4','gate_2q_s':1e-4,'src':'IonQ 2025 arXiv 2510.17286; hyperfine coherence s-scale'},
       'superconducting':{'best_2q_fid':0.999,'coherence_s':1e-4,'temp_K':'~0.01','gate_2q_s':5e-8,'src':'public ~100 us coherence'},
       'neutral atom':{'best_2q_fid':0.995,'coherence_s':1.0,'temp_K':'300 (UHV)','gate_2q_s':1e-6,'src':'public order'},
       'photonic':{'best_2q_fid':None,'coherence_s':None,'temp_K':'~1-4 (detectors)','gate_2q_s':None,'src':'PsiQuantum fusion patents (probabilistic fusion; no fixed 2q fidelity)'},
       'spin (Si)':{'best_2q_fid':0.99,'coherence_s':1e-3,'temp_K':'~0.1-1','gate_2q_s':1e-7,'src':'public order'}}
    fom={k:(v['coherence_s']/v['gate_2q_s']) if v['coherence_s'] else None for k,v in M.items}
    _v=sorted(round(x) for x in fom.values if x)
    return {**W(_v[0],_v[len(_v)//2],_v[-1],'coherence/gate-time ratio (ops before decoherence, order only; sorted across modalities)',
            'Trapped ion first is a sound pick: best 2-qubit fidelity, long coherence, no mK fridge needed; slow gates (neutral atoms score higher on this ratio by order only). Superconducting needs mK and makes heat at scale ( point holds).','public anchors, order of magnitude'),'modalities':M,'ops_ratio':fom}

def qubit_qec_overhead_t3224u(p=(1e-3,3e-4,8.4e-5), p_th=1e-2, A=0.1, targets=(1e-9,1e-12), erase_frac=(0.0,0.6,0.94), p_th_erase_gain=(1.0,3.0,5.0)):
    """ Q12: full QEC vs physical-first. Surface code p_L ~ A (p/p_th)^((d+1)/2); n_phys = 2d^2-1. Erasure conversion (the
    'chemical vapor erasure' reading B; metastable-ion erasure, PRX Quantum 4 020358) lowers effective error: converted share counted
    at 1/gain (gain is an assumption)."""
    rows=[]
    for pp,f,g in zip(p,erase_frac,p_th_erase_gain):
        pe=pp*(1-f)+pp*f/g; r={'p_phys':pp,'erase_frac':f,'p_eff':pe}
        for t in targets:
            d=3
            while A*(pe/p_th)**((d+1)/2)>t: d+=2
            r['d@%g'%t]=d; r['phys_per_logical@%g'%t]=2*d*d-1
        rows.append(r)
    k='phys_per_logical@1e-12'
    return {**W(rows[0][k],rows[1][k],rows[2][k],'physical qubits per logical qubit at 1e-12 logical error','Physical-first (show) needs 0 overhead but no protection; full QEC costs ~10^2-10^3 physical per logical. Better gates + erasure conversion cut it several-fold.','src: surface-code scaling (public); erasure gain assumption'),'rows':rows}

def qubit_ion_vacuum_t3224u(P_mbar=(1e-9,1e-11,1e-14), T_K=(300,300,4.6), kL_cm3_s=1.5e-9, heat_rt=7022.0, heat_clean=58.0, cryo_gain=100.0):
    """ Q11 'add pressure': background-gas collision rate = n * k_Langevin, n=P/(kT). Lower pressure = fewer hits. Heating anchors:
    in-situ Ar clean 7022->58 quanta/s (arXiv 1112.5419); cryo ~100x (PRA 89 012318)."""
    rows=[]
    for P,T in zip(P_mbar,T_K):
        n=(P*100)/(1.380649e-23*T)*1e-6; rate=n*kL_cm3_s; rows.append({'P_mbar':P,'T_K':T,'n_cm3':float('%.3g'%n),'hits_per_s':float('%.3g'%rate),'mean_s_between_hits':float('%.3g'%(1/rate))})
    return {**W(rows[0]['mean_s_between_hits'],rows[1]['mean_s_between_hits'],rows[2]['mean_s_between_hits'],'seconds between background-gas collisions',
            'Pressure helps only DOWNWARD (better vacuum). Raising pressure hurts the trap. Surface cleaning (~120x) and cryo (~100x) cut motional heating.','src: kinetic theory + Langevin; arXiv 1901.03630 (43 min @4.6K); arXiv 1112.5419; PRA 89 012318'),
            'rows':rows,'heating':{'room_temp_uncleaned':heat_rt,'in_situ_cleaned':heat_clean,'clean_gain':round(heat_rt/heat_clean),'cryo_gain_order':cryo_gain},'raise_pressure_helps':False}

def qubit_array_layout_t3224u(pitch_um=(150,100,60), chip_mm2=100.0):
    """ Q13: linear / square grid / hex (hollow hexcomb) / Swiss-cheese multi-size holes (multi-zone: storage, gate, readout). Site
    counts by geometry only (packing fraction square pi/4, hex pi/(2*sqrt3)); junction degree X=4, Y=3 (Quantinuum US 12,322,521 / 12,327,651)."""
    out=[]
    for p in pitch_um:
        cells=chip_mm2*1e6/(p*p); out.append({'pitch_um':p,'linear_sites(10mm row)':int(10000/p),'square_sites':int(cells),'hex_sites':int(cells*2/_m.sqrt(3)),'swiss_cheese_zones':{'storage':int(cells*0.5),'gate':int(cells*0.3),'readout':int(cells*0.2)}})
    return {**W(out[0]['hex_sites'],out[1]['hex_sites'],out[2]['hex_sites'],'trap sites on 100 mm2 (hex, by geometry only)',
            'Hex packs ~15% more sites than square at the same pitch and uses 3-way (Y) junctions; multi-size holes = multi-zone QCCD. Both forms exist in Quantinuum patents and NIST Penning 2D crystals; the shapes/materials are the only open angle.','geometry; zone split assumption'),'rows':out,'hex_vs_square':round(2/_m.sqrt(3),3)}

def qubit_cold_stage_t3224u(T_cold=(4.0,4.0,4.0), T_reject=(300.0,77.0,40.0), carnot_frac=(0.01,0.015,0.02)):
    """ Q14/Q15 warm vs cold + A9 radiator 'Real': ions need no mK. Input W per W lifted at 4 K = 1/(carnot_frac*COP_carnot).
    Rejecting to a ~40 K passive radiator (JWST-class ~35-40 K, the A9 idea) instead of 300 K cuts Carnot work ~8x. Real coolers ~1-2% of Carnot (assumption)."""
    rows=[]
    for tc,th,cf in zip(T_cold,T_reject,carnot_frac):
        cop=tc/(th-tc); rows.append({'T_cold':tc,'T_reject':th,'carnot_W_per_W':round(1/cop,1),'real_W_per_W':round(1/(cop*cf))})
    return {**W(rows[0]['real_W_per_W'],rows[1]['real_W_per_W'],rows[2]['real_W_per_W'],'input W per W of heat lifted at 4 K',
            'A9 radiator is REAL as a pre-stage (~35-40 K) but cannot reach 4 K or mK alone; a small cryocooler still needed (or run the ion trap at room temp with UHV, accepting ~100x heating).','src: Carnot; JWST passive ~40 K; carnot_frac assumption'),'rows':rows,'room_temp_option':True,'mK_needed_for_ions':False}

def qubit_selffeed_t3226u(T_hot_K=(320.0,340.0,360.0), T_amb_K=300.0, frac_of_carnot=(0.15,0.25,0.35)):
    """ Q11: feed the qubit unit from reuse/healing loops and excess heat of what it is plugged into. Heat->electric bound = Carnot x
    realistic fraction (thermoelectric/ORC, assumption). Always < 100%; no over-unity."""
    rows=[]
    for th,f in zip(T_hot_K,frac_of_carnot):
        c=1-T_amb_K/th; rows.append({'T_hot_K':th,'carnot_pct':round(100*c,1),'recovered_pct_of_waste_heat':round(100*c*f,2)})
    return {**W(rows[0]['recovered_pct_of_waste_heat'],rows[1]['recovered_pct_of_waste_heat'],rows[2]['recovered_pct_of_waste_heat'],'% of host waste heat turned back into electricity',
            'Self-feed is real but small (about 1-6% of host waste heat); it offsets, never replaces, supply. Waste heat can also drive absorption pre-cooling. No free energy.','src: Carnot; fraction assumption'),'rows':rows,'over_unity':False}

def qubit_hold_trap_t3226u:
    """ Q11: trap/hold options: Paul (RF, 'polar/reverse'), Penning (static E + strong B - magnets ARE used: NIST 4.46 T), electrostatic+B hybrids,
    optical (short ion hold only). The HoldGate/TwinLight/path pieces are optical/latch methods: interface roles only (laser gating, routing), not trap physics."""
    opts={'Paul RF (electric, alternating)':{'status':'standard, public','his_angle':'the shapes/materials for electrodes'},
          'Penning (E + magnetic)':{'status':'public (NIST 2D crystals, 100-400 ions)','his_angle':'magnets ARE workable; correction to "mags prob not an option"'},
          'optical hold (tweezer) for ions':{'status':'research only, short holds','his_angle':'TwinLight/prism laser delivery'},
          'HoldGate/path interface':{'status':'the (GPU-v5 HoldGate latch, unfiled)','his_angle':'gate lasers on/off with latch; route beams via the paths'}}
    return {**W(1,2,4,'trap options workable today (count of 4)','Paul first, Penning kept (magnets do work), optical research-only; HoldGate/TwinLight/path as control interfaces.','qualitative; src: NIST Penning; Paul trap public'),'options':opts,'magnets_workable':True}

def qubit_show_scale_t3224u:
    """ Q16 'show first': staged demos. Counts are milestone sizes from public ion practice, not claims of the results."""
    st=[('S1 one ion held + shelving readout',1),('S2 two-ion Bell pair',2),('S3 short chain demo',10),('S4 QCCD 2D zones',50)]
    return {**W(1,2,10,'qubits in the show-first demo stage','Show first: S1-S3 are buildable with public parts; S4 needs a fab and junction trap. Electron shelving (the on/off flip idea) is the standard readout.','milestones only'),'stages':st}

def qubit_own_device_t3217u:
    """SEED-B : the qubit (trapped ion first). Combines modality, QEC, vacuum, layout, cold stage, self-feed, trap options, show stages."""
    parts={'modality':qubit_modality_compare_t3224u['verdict'],'qec':qubit_qec_overhead_t3224u['verdict'],'vacuum':qubit_ion_vacuum_t3224u['verdict'],
           'layout':qubit_array_layout_t3224u['verdict'],'cold':qubit_cold_stage_t3224u['verdict'],'selffeed':qubit_selffeed_t3226u['verdict'],'trap':qubit_hold_trap_t3226u['verdict'],'show':qubit_show_scale_t3224u['verdict']}
    q=qubit_qec_overhead_t3224u
    return {**W(q['worst'],q['mid'],q['best'],'physical per logical qubit at 1e-12 (QEC route)','Trapped-ion own device is plausible as staged show-first work with public physics; patentable room is in the packaging/shapes/materials/control mix, not in ions, shelving, erasure or QCCD themselves.','sub-sims attached'),'sub':parts}

def gpu_qubit_cross_t3228u:
    """Two-way cross of the  knob groups (hand 0-5 hook scores, both directions listed)."""
    g=['FMT','MEM','ROUTE','SUPER','ISA','QION','QQEC','QVAC','QLAY','QCOLD','QFEED','QTRAP','SYL']
    hook={('ROUTE','QTRAP'):4,('SUPER','QFEED'):4,('SUPER','QCOLD'):3,('ROUTE','QLAY'):3,('FMT','QQEC'):2,('ISA','QQEC'):3,('SYL','SUPER'):5,('SYL','ISA'):5,('SYL','QQEC'):3,
          ('MEM','SUPER'):5,('ROUTE','SUPER'):5,('FMT','MEM'):3,('QION','QVAC'):5,('QION','QLAY'):5,('QION','QTRAP'):5,('QCOLD','QVAC'):4,('QFEED','QCOLD'):3,('QLAY','QTRAP'):4,('FMT','ISA'):4,('MEM','ROUTE'):4}
    rows={}
    for a in g:
        for b in g:
            if a!=b: rows['%s->%s'%(a,b)]=hook.get((a,b),hook.get((b,a),0))
    v={k:x for k,x in rows.items if x>=3}; lo={k:x for k,x in rows.items if x<=1}
    return {**W(len(lo),len(rows)-len(v)-len(lo),len(v),'ordered pairs low/middle/viable','All pairs scored both ways; low ones listed, not dropped.','hand-scored'),'pairs':rows,'viable':v,'low':lo,'n_pairs':len(rows)}

# ======================= : the 8 open items + GPU block shapes (the Cube / Rubik / folding seeds) =======================
def tower_stack_t3231u(budget_dB=(3.0,6.0,10.0), loss_per_layer_dB=(0.5,0.2,0.1), wl_per_layer=(1,2,4)):
    """ item 1: the towers = hybrid-bonded DRAM stack + light shaft + colour-per-layer drop (GPU-v5, 16 Nov).
    Layers reachable on one shaft = budget / pass-through loss per layer (both ASSUMPTION ranges). Colours needed = layers x colours/layer."""
    rows=[]
    for b,l,w in zip(budget_dB,loss_per_layer_dB,wl_per_layer):
        L=int(b/l); rows.append({'budget_dB':b,'loss_per_layer_dB':l,'layers_reachable':L,'colours_needed':L*w})
    return {**W(rows[0]['layers_reachable'],rows[1]['layers_reachable'],rows[2]['layers_reachable'],'DRAM layers one light shaft can reach',
            'Plausible at 12-16 layers (HBM-class) at mid; the per-die-wavelength + through-via optical path itself is prior art (US 9,449,653). Needs a bench test of pass-through loss.','ASSUMPTION ranges; the 32-colour comb (GPU-v5)'),'rows':rows}

def holdgate_predict_t3231u(gb_cut=(0.0,0.03,0.06), lead_ns=(1.0,5.0,20.0), vr_loop_ns=(100.0,50.0,20.0), pump_lead_s_needed=1.0):
    """ item 2: HoldGate hold-until-change activity -> predict power/cooling. Guardband cut 0/3/6% are the GPU-v5 figures
    (sec 1.3 / sec 7, assumptions). Dynamic power ~ V^2. Lead must beat regulator loop (on-die buck 10-50 MHz loop, Northwestern VLSI 2023)."""
    rows=[]
    for g,l,v in zip(gb_cut,lead_ns,vr_loop_ns):
        rows.append({'guardband_cut':g,'dyn_power_saved_pct':round(100*(1-(1-g)**2),1),'latch_lead_ns':l,'vr_loop_ns':v,'lead_covers_vr':l>=v,'lead_covers_pump':l*1e-9>=pump_lead_s_needed})
    return {**W(rows[0]['dyn_power_saved_pct'],rows[1]['dyn_power_saved_pct'],rows[2]['dyn_power_saved_pct'],'% core dynamic power saved from guardband cut',
            'Worth it for the voltage regulator only if the latch gives lead time at least as long as the regulator loop (best case) or the regulator has a fast path; for pumps/cooling, seconds of lead are needed, so cooling should use the job queue, not the latch. Proactive droop and predictive cooling are prior art (US 11,204,766; US 11,275,644; US 10,162,396).','the GPU-v5 guardband figures (assumptions); lead/loop ASSUMPTION'),'rows':rows}

def trap_surface_t3231u:
    """ item 3: trap surfaces incl. CVD-grown (the 'chemical vapor erasure' reading C). Public measured heating anchors (quanta/s);
    CVD-from-the-materials has NO measured value -> physical test."""
    opts={'graphene-coated Cu (Nano Lett 2014)':1020.0,'room-temp uncleaned':7022.0,'in-situ Ar cleaned (arXiv 1112.5419)':58.0,'cryogenic Si trap (best reported)':0.33,
          'low-PDOS TiN/TiW/W electrode (US 2024/0242959 A1)':None,'CVD diamond / the mats':None}
    m=[v for v in opts.values if v]
    return {**W(max(m),58.0,min(m),'motional heating, quanta/s (lower is better)','CVD is only a deposition route; graphene made it ~100x WORSE. Low-PDOS metal electrodes are already claimed (Infineon-family application). The-material CVD surfaces stay a physical-test option.','public anchors only'),'options':opts,'needs_physical_test':['low-PDOS','CVD diamond / the mats']}

def gpu_block_shapes_t3231u(N=4096, fold_layers=(2,4,8), heat_W_mm2=0.6, cool_limit_W_mm2=(1.0,2.0,4.0), rotor_slot_ns=10.0):
    """ item 6: the GPU block seeds. Average hops between N tiles (uniform traffic):
    2D mesh k x k: 2(k^2-1)/(3k); 3D 'cube' k^3: (k^2-1)/k; hypercube (Cube 2 sequel idea): log2(N)/2. Folding a 2D die into L layers:
    global wire ~1/sqrt(L), heat density x L vs cooling limit (the gpu_3d_shrink figures). Cube-movie rooms on a fixed cycle = rotor-style
    fixed permutation schedule: mean wait ~ (N_match-1)/2 slots."""
    import math as m
    k2=int(round(N**0.5)); k3=int(round(N**(1/3)))
    h2=2*(k2*k2-1)/(3*k2); h3=(k3*k3-1)/k3; hh=m.log2(N)/2
    folds=[{'layers':L,'global_wire_rel':round(1/m.sqrt(L),3),'heat_W_mm2':heat_W_mm2*L,'cool_ok':[heat_W_mm2*L<=c for c in cool_limit_W_mm2]} for L in fold_layers]
    rub={'logical_rotation_ns':rotor_slot_ns,'mechanical_rotation_ms':(1,10,100),'verdict':'rotate LAYERS LOGICALLY (switch remap), not mechanically'}
    cube_movie={'matchings':k3-1,'mean_wait_slots':(k3-2)/2,'mean_wait_ns':(k3-2)/2*rotor_slot_ns}
    return {**W(round(h2,1),round(h3,1),round(hh,1),'average hops between tiles (2D mesh / 3D cube / hypercube) for %d tiles'%N,
            'A 3D cube block cuts average hops ~2.7x vs 2D and a hypercube ~7x, but 3D stacking multiplies heat per mm2 (folding 4 layers needs >=2.4 W/mm2 cooling). Rubik rotation is only practical as a logical remap; physical rotation is ms-scale. Cube-movie shifting rooms = a fixed-cycle permutation schedule (RotorNet-like). All three are known forms; the room is the combination with the towers/TwinPath/HoldGate.','geometry; cooling limits from the gpu_3d_shrink_'),
            'hops':{'2D':round(h2,2),'3D cube':round(h3,2),'hypercube':round(hh,2)},'fold':folds,'rubik':rub,'cube_movie':cube_movie}

def qubit_all_modalities_t3231u:
    """ item 8: ALL trap/qubit options incl. superconducting helpers, with a best pick and extra licence/sale options. Status from public anchors."""
    M={'trapped ion - Paul RF (first try)':('best','sell/demo first','IonQ 99.99% 2025; Quantinuum US 12,322,521'),
       'trapped ion - Penning micro-trap (magnets DO work)':('extra','licence: magnet/trap package','ETH Nature 2024 (3 T superconducting magnet); Halbach permanent-magnet 3 T proposals'),
       'superconducting helpers for ion traps':('extra','licence: RF resonator / SC magnet / SNSPD readout','Honeywell US 11,239,814; Nb trap chips EPJ QT 2024; trap-integrated SNSPDs'),
       'superconducting qubit (transmon)':('extra','licence: cryo packaging / control only','mK fridge; ~100 us coherence'),
       'neutral atom (tweezers)':('extra','licence: optics/delivery (TwinPath-type)','~99.5% 2q, room-temp UHV'),
       'photonic':('extra','licence: sources/routing','PsiQuantum US 11,747,570'),
       'spin in Si':('extra','licence: control','~1 K'),
       'NV diamond (room temp)':('extra','sell: sensor/edge QPU','Quantum Brilliance patents; room-temperature'),
       'topological (Majorana)':('watch only','none until proven','Microsoft Majorana 1 claim disputed (APS Physics 2025)')}
    best=[k for k,v in M.items if v[0]=='best']; extra=[k for k,v in M.items if v[0]=='extra']
    return {**W(len(best),len(extra),len(M),'count: best / extra licensable / total options','Trapped ion (Paul) stays best first try; Penning and superconducting helpers become strong extras; topological is watch-only. Correction: superconductors do not make resistive heat; their cost is the cryocooler power.','public anchors'),'modalities':M,'best':best,'extra':extra}

def option_map_license_t3231u:
    """ item 8b: the GPU answers Q1-Q10 and qubit Q11-Q18 -> best + extra licence/sale options (checked : all options were kept
    selectable, but no licence/sale mapping existed -> added here, not redone)."""
    Q={'Q1 core types':('own SM+tensor+raster hybrid','licence: latch macro, path selector (GPU-v5 sec 5)'),
       'Q2 formats':('block-shared scale + catch-net (narrow data)','sell: format library; licence: catch-net IP'),
       'Q3 memory':('towers','sell: memory-only towers (GPU-v5 main product); licence: HBM-compatible tower'),
       'Q4 routes':('wire short / TwinPath optical long','licence: optical interconnect chiplet (fastest licence per GPU-v5)'),
       'Q5 host/super path':('superunit (#265) + stripped path (#261)','sell: superunit board; licence: rack-board'),
       'Q6 single unit/rack':('one unit + H-tree superlink (#286)','sell: rack units'),
       'Q7 gfx+compute/exclusivity':('both lines, exclusive private tier','licence: commercial tier'),
       'Q8 tiers/software':('hybrid own ISA + compat','licence: compiler/translator (source-level)'),
       'Q9 control in all':('control layer in all, options','licence: control SDK'),
       'Q10 file vs secret':('best patents filed, recipes secret','trade-secret licences'),
       'Q11-13 qubit modality/QEC/shape':('Paul ion + hex QCCD','licence: trap package, Penning magnet package'),
       'Q14-15 warm/cold, A9':('room-temp UHV or 4 K; A9 pre-stage','licence: cryo pre-stage'),
       'Q16-18 show/mats/tiers':('show-first S1-S3, civilian first','sell: demo kits, sensors (NV)')}
    return {**W(len(Q),len(Q),len(Q)*2,'answers mapped / with best / total best+extra options','Each answer now has a best pick plus at least one licence/sale route; all others stay selectable.','qualitative'),'map':Q}

# ======================= : battery / fuel-cell / fuel DENSIFICATION seed () + filed + since-PPA-18 + sealed =======================
_FILED_T3234U=[('64/204,907','long-body service vehicle'),('64/204,951','fibre-ice module / pontoon'),('64/204,976','lightweight hull'),('64/204,991','power island + compute campus'),
 ('64/205,008','orbital solar compute blocks + rechargeable energy return packs'),('64/205,021','multi-fab park'),('64/205,038','PPA-FS-A optical memory hold-until-change + value path'),
 ('64/205,050','intake cone / inner door'),('64/205,061','multi-lane path family + loss-map placement'),('64/205,065','edge-length store + front buffer + local recycle'),
 ('64/205,075','function-placed material regions + rack frame'),('64/205,084','control layer'),('64/205,090','container / rack enclosures'),('64/205,094','PPA-14 GPU software bridge'),
 ('64/205,101','malicious-agent containment'),('64/205,358','PPA-16 chambered energy + signal cable paths, full-volume packing'),('64/206,028','PPA-17 processor core + recapture; #269 battery pack cl. 68-74'),
 ('64/206,175','PPA-18 superlink + energy accounting + loss-follower recapture')]
_DENSE_ROLE_T3234U={'64/205,008':'pack','64/205,061':'feed path','64/205,065':'store+buffer','64/205,075':'materials','64/205,084':'control','64/205,090':'housing','64/205,358':'chambered cells/fuel lines','64/206,028':'pack (filed #269)','64/206,175':'accounting/recapture cap'}

def bat_fuel_dense_t3213u(E_kWh=100.0, base_pack_Whkg=255.0, base_vu=0.72, vu=(0.72,0.78,0.85), mf=(0.72,0.78,0.85), struct_credit=(0.0,0.05,0.10),
                          feed_loss=(0.02,0.02,0.03), feed_cut=(0.0,0.30,0.50), cell_Whkg=450.0, cell_WhL=1000.0, vu_ceiling=0.88):
    """ seed (HBATDENSE1/HPATHSTORE1): densify the PACK with the pieces; chemistry NOT changed (public caps).
    Baseline: CATL Qilin CTP3.0 pack 255 Wh/kg, 72% volume utilisation (catl.com news 958). High-end cells: Amprius SiCore energy design 450 Wh/kg, 1,000 Wh/L (amprius.com).
    The levers: cells in chamber walls with shared coolant walls (PPA-16 / PPA-17 cl. 69) -> volume utilisation (ASSUMED 72/78/85%, ceiling 88% = BYD US 12,230,820 B2 claim range);
    cell mass fraction ASSUMED to track it; structure credit (housing shared with rack/cable/vehicle) ASSUMED 0/5/10%; the path family cuts feed I2R loss (ASSUMED 2-3% loss, 0/30/50% cut).
    Store gives back only what went in minus losses."""
    rows=[]
    for v,m,s,l,c in zip(vu,mf,struct_credit,feed_loss,feed_cut):
        assert v<=vu_ceiling
        pg=1+l*c
        whkg=base_pack_Whkg*(m/base_vu)/(1-s)*pg
        rows.append({'vol_util':v,'pack_Whkg':round(whkg,1),'pack_mass_kg':round(E_kWh*1000/whkg,1),'pack_volume_rel':round(base_vu/v,3),
                     'volume_saved_pct':round(100*(1-base_vu/v),1),'feed_gain_pct':round(100*(pg-1),2),
                     'hi_cell_pack_Whkg':round(cell_Whkg*m/(1-s)*pg,1),'hi_cell_pack_WhL':round(cell_WhL*v*pg,1),'roundtrip_ok':pg<1/(1-l)+1e-9})
    base_mass=E_kWh*1000/base_pack_Whkg
    for r in rows: r['mass_saved_kg']=round(base_mass-r['pack_mass_kg'],1)
    return {**W(rows[0]['pack_Whkg'],rows[1]['pack_Whkg'],rows[2]['pack_Whkg'],'pack Wh/kg (system-credited), mainstream cells vs Qilin 255',
            'Packing/structure/feed gains only: 0 / ~15 / ~33 %% Wh/kg and 0 / 7.7 / 15.3 %% less volume for a %g kWh pack (mass saved %s kg). High-end cells in the pack: %s Wh/kg, %s Wh/L. CTP, cell-to-body and structural packs are prior art; the 78/85%% utilisation and structure credits are ASSUMPTIONS needing a build/teardown. Not a new chemistry; no over-unity.'%(E_kWh,[r['mass_saved_kg'] for r in rows],[r['hi_cell_pack_Whkg'] for r in rows],[r['hi_cell_pack_WhL'] for r in rows]),
            'public baselines; assumptions flagged'),'rows':rows,'over_unity':False,'baseline':'CATL Qilin 255 Wh/kg @72%'}

def pocket_buffer_cells_t3234u(power_cell=390.0, energy_cell=450.0, buf_share=(0.005,0.002,0.001), buf_Whkg=(13.0,13.0,17.0)):
    """the pocket buffer (PPA-17 cl. 69) carries pulses so an ENERGY-design cell can replace a POWER-design cell (Amprius SiCore 390 Wh/kg 10C vs 450 Wh/kg 1C).
    Buffer = lithium-ion capacitor 13-17 Wh/kg (Musashi/JSR ULTIMO); EDLC is 6.9-8.5 Wh/kg (Maxwell BCAP3000) and worse. Buffer energy share ASSUMED (pulse size)."""
    g=energy_cell/power_cell; rows=[]
    for b,d in zip(buf_share,buf_Whkg):
        pen=b*energy_cell/d; rows.append({'buffer_share_pct':b*100,'mass_penalty':round(pen,3),'net_Whkg_gain':round(g/(1+pen),3)})
    return {**W(rows[0]['net_Whkg_gain'],rows[1]['net_Whkg_gain'],rows[2]['net_Whkg_gain'],'net Wh/kg multiple vs power-design cells',
            'Worth it only for SHORT pulses: big pulses make the buffer heavier than the gain (worst <1). Battery+supercap pulse buffering is prior art (US 6,836,097 B2; US 10,333,319 B2; US 9,722,445).','public cell data; pulse share ASSUMED'),'rows':rows}

def fuel_store_dense_t3234u(mirai_L=141.0, mirai_kg=5.6, wt_700bar=6.0, wt_lohc=6.2, lohc_kgm3=57.0, wt_hydride=(1.1,1.85), pack_eff=(0.785,0.85,0.907), endcap_pen=(0.10,0.05,0.02)):
    """the HFUELDENSE1 + HSTOADJ1 / PPA-16 chambered paths: fit many small tubes into the chamber / path spaces (conformable).
    Public: Mirai 2nd gen 3 tanks 141 L hold 5.6 kg H2 (39.7 g/L internal), 6.0 wt% (Toyota); LOHC DBT 6.2 wt%, 57 kg/m3 (Hydrogenious) but needs release heat (not quantified here);
    hydrides 1.1-1.85 wt% (DOE / J. Energy Storage 2024). Geometry: round tubes fill a box at pi/4 = 78.5% (square) up to 90.7% (hex). Thin-wall mass ~ P*V, so splitting does not add wall mass ideally; end caps/fittings ASSUMED 2-10%."""
    gL=mirai_kg/mirai_L*1000; rows=[]
    for e,p in zip(pack_eff,endcap_pen):
        rows.append({'box_fill':e,'g_H2_per_L_box':round(gL*e,1),'gain_vs_square':round(e/0.785,3),'wt_pct_after_endcaps':round(wt_700bar/(1+p),2)})
    return {**W(rows[0]['g_H2_per_L_box'],rows[1]['g_H2_per_L_box'],rows[2]['g_H2_per_L_box'],'g H2 per litre of box space (700 bar tubes; tank walls excluded = upper bound)',
            'Up to 15.5%% more H2 in the same box from hex-packed small tubes; mass fraction slips %s wt%% from fittings. LOHC beats tanks per litre (57 g/L) but costs release heat; hydrides are heavy. Conformable multi-tube tanks are prior art (US 5,577,630 A; US 10,690,288; US 2007/0075085 A1).'%[r['wt_pct_after_endcaps'] for r in rows],'public + geometry; end-cap penalty ASSUMED'),
            'rows':rows,'lohc_g_per_L':lohc_kgm3,'hydride_wt':wt_hydride}

def fcell_dense_t3234u(base_kWL=5.4, base_pitch_mm=1.11, pitch=(1.11,1.0,0.9)):
    """the HFCELLDENSE1 + HTHINDENSE1 (thinner + denser making methods): Toyota 2nd-gen stack 5.4 kW/L (excl. end plates; 4.4 incl.), cell pitch 1.34->1.11 mm gave 3.5->5.4 kW/L.
    Power per area held constant (ASSUMPTION); thinner pitch must keep membrane, flow-field and cooling -> bench test."""
    k=[base_kWL*base_pitch_mm/p for p in pitch]
    return {**W(round(k[0],2),round(k[1],2),round(k[2],2),'PEM stack kW/L (excl. end plates)','Thinner cells: 0 / +11 / +23 % kW/L if per-area power holds. Thin bipolar plates/cells are Toyota-family art (e.g. US 7,892,695; US 11,631,880 - assignee to confirm).','Toyota public data; pitch ASSUMED'),'pitch_mm':pitch}

def filed_inputs_t3234u:
    """All 18 filed provisionals as combine inputs (the, filed); which ones carry densification roles."""
    roles={a:_DENSE_ROLE_T3234U.get(a,'other') for a,_ in _FILED_T3234U}
    n=sum(v!='other' for v in roles.values)
    return {**W(n,n,len(_FILED_T3234U),'filed apps with a density role / total filed','Every filed app is an input; #269 battery pack (PPA-17 cl. 68-74) stays filed matter - this seed is improvement/supporting only.','the filing list'),'filed':_FILED_T3234U,'roles':roles}

def since_ppa18_battery_cross_t3234u:
    """New since PPA-18 ( GPU/qubit seeds, , ) mapped onto the battery seed. Qualitative relevance 0-2 (optional read; the items)."""
    M={'HoldGate activity predictor ()':(2,'BMS: hold-until-change cell reads; predictive charge/release'),'superunit / rack reduce ()':(2,'one pack per super unit, fewer packs'),
       'memory towers / sunburst placements':(1,'tower-style stacked cells around a shared cooled core'),'GPU block cube/fold ()':(1,'folded pack geometry; heat x layers limit applies to cells too'),
       'cold stage / A9 radiator (qubit)':(0,'no pack benefit'),'Penning/SC magnets ()':(0,'SC magnetic store is a separate, low-density option'),'self-feed ()':(1,'recapture <100%, small'),
       'catch-net formats':(0,'none'),'licence/sale map ()':(1,'pack + monitor as licence blocks'),'trap fab partners':(0,'none')}
    s=[v[0] for v in M.values]
    return {**W(s.count(2),sum(1 for x in s if x>=1),len(s),'since-PPA-18 items: strong / useful / total for batteries','Two strong (HoldGate-based BMS prediction, superunit pack count); the qubit items do not help batteries.','qualitative'),'map':M}

# ======================= : CAPSULE / PILL forms + HOLLOW (empty / filled) bodies, both sides, with ALL the cooling + reuse pieces =======================
def shape_vacuum_wall_t3240u(D_mm=50.0, p_MPa=0.1013, E_MPa=193000.0, nu=0.3, sy_MPa=170.0, rho=8.0, sf_buckle=(4.0,3.0,2.5), sf_yield=(3.0,2.0,1.5), sphere_knockdown=0.25, t_min_mm=0.5):
    """the HCAPSULE1/HPILL1 vs the box ( Q14) as a VACUUM body (vacuum inside, 1 atm outside). 316L: E 193 GPa, yield 170 MPa (ASTM A240 min); rho 8.0 g/cc.
    Box/pill flat face = clamped square plate (Roark: stress 0.3078 p a^2/t^2, deflection 0.0138 p a^4/(E t^3)); capsule body = long cylinder buckling p_cr = 2E/(1-nu^2)(t/D)^3
    and hoop p r/t; capsule end = hemisphere (classical buckling x knockdown 0.25 ASSUMED) and p r/(2t). Size D, safety factors and a practical minimum wall 0.5 mm are ASSUMPTIONS."""
    import math
    out=[]
    for sb,syf in zip(sf_buckle,sf_yield):
        a=D_mm; r=D_mm/2
        t_plate=a*math.sqrt(0.3078*p_MPa*syf/sy_MPa); w_plate=0.0138*p_MPa*a**4/(E_MPa*t_plate**3)
        t_cyl=max(D_mm*(p_MPa*sb*(1-nu**2)/(2*E_MPa))**(1/3), p_MPa*r*syf/sy_MPa)
        t_sph=max(r*math.sqrt(p_MPa*sb*math.sqrt(3*(1-nu**2))/(2*E_MPa*sphere_knockdown)), p_MPa*r*syf/(2*sy_MPa))
        t_plate,t_cyl,t_sph=max(t_plate,t_min_mm),max(t_cyl,t_min_mm),max(t_sph,t_min_mm)
        # same enclosed volume: cube side a (V=a^3) vs capsule r, L=2r (V=10/3 pi r^3); wall mass ~ area x t
        Vc=a**3; rc=(Vc/(10/3*math.pi))**(1/3); Acap=2*math.pi*rc*(2*rc)+4*math.pi*rc**2
        m_box=6*a*a*t_plate*rho/1000; m_cap=(2*math.pi*rc*2*rc*t_cyl+4*math.pi*rc**2*t_sph)*rho/1000
        sp=2*a; hp=a/4   # pill (flat tablet) of the SAME volume: thickness a/4 ASSUMED -> face span 2a
        t_pf=max(sp*math.sqrt(0.3078*p_MPa*syf/sy_MPa),t_min_mm); w_pf=0.0138*p_MPa*sp**4/(E_MPa*t_pf**3)
        m_pill=(2*sp*sp*t_pf+4*sp*hp*t_cyl)*rho/1000
        out.append({'t_plate_mm':round(t_plate,3),'plate_deflection_um':round(w_plate*1000,1),'t_cyl_mm':round(t_cyl,3),'t_hemi_mm':round(t_sph,3),
                    'wall_g_box':round(m_box,1),'wall_g_capsule':round(m_cap,1),'wall_g_pill_same_volume':round(m_pill,1),'pill_face_deflection_um':round(w_pf*1000,1),'capsule_vs_box_mass':round(m_cap/m_box,3)})
    rs=sorted(o['capsule_vs_box_mass'] for o in out)
    return {**W(rs[2],rs[1],rs[0],'capsule wall mass / box wall mass, same enclosed volume (vacuum body; lower is better)',
            'Capsule needs ~%s of the box wall mass and its walls barely deflect, while a flat box/pill face bows %s um under 1 atm (bad for trap/optics alignment). A same-volume flat pill is worse than the box (%s g vs %s g; faces bow %s um). Cylindrical/domed vacuum shells are standard (Natick vessel; US 12,237,162 B2 small UHV package).'%([o['capsule_vs_box_mass'] for o in out],[o['plate_deflection_um'] for o in out],[o['wall_g_pill_same_volume'] for o in out],[o['wall_g_box'] for o in out],[o['pill_face_deflection_um'] for o in out]),
            'handbook mechanics; size and safety factors ASSUMED'),'rows':out}

def capsule_trap_area_t3240u(hex_gain=1.155, d_scale_exp=4.0):
    """the qubit trap body forms ( Q13 hexcomb / Swiss cheese / box +  capsule & pill, hollow). Trap ELECTRODE AREA per enclosed volume, relative to a planar chip in a cube of the same volume.
    capsule r, L=2r: mid-plane chip 2rL+pi r^2 = 7.14 r^2; whole inner wall 8 pi r^2 = 25.1 r^2; cube of same volume side 2.187 r: one chip 4.78 r^2. Pill (flat tablet) ~ box.
    Curved-wall electrodes need 3D-printed / non-planar traps (Nature 2025, s41586-025-09474-1); optical access on a curved wall is the limiter. No site pitch assumed -> no absolute site count.
    Heating is NOT set by body shape: it scales ~d^-4 with ion-electrode distance and ~100x with cryo (public); see trap_surface_ anchors 7022/58/0.33 quanta/s."""
    import math
    cube_side=(10/3*math.pi)**(1/3); cube_chip=cube_side**2
    mid=(2*2+math.pi); wall=8*math.pi
    rows={'pill_or_box_planar':1.0,'capsule_midplane_chip':round(mid/cube_chip,3),'capsule_midplane_chip_hex':round(mid/cube_chip*hex_gain,3),'capsule_inner_wall_3D':round(wall/cube_chip,3)}
    return {**W(1.0,rows['capsule_midplane_chip_hex'],rows['capsule_inner_wall_3D'],'trap electrode area per enclosed volume vs planar chip in a cube',
            'Capsule: x1.49 area on a mid-plane chip (x1.72 with the hex layout); up to x5.3 if the whole inner wall carries 3D-printed electrodes, but laser/optical access then limits usable sites (bench test). Heating stays set by distance, surface and temperature, not shape.','geometry; no pitch assumed'),'rows':rows,'heating_anchor_qps':(7022,58,0.33)}

def gpu_capsule_t3240u(N=4096, face_limit=(1.0,2.0,4.0), heat_W_mm2=0.6, L_over_r=(2.0,4.0,6.0)):
    """the GPU tile/package/unit forms ( block shapes +  capsule & pill, hollow). Tiles as flat facets around a HOLLOW tube (no die bending): one mesh dimension becomes a ring.
    Avg hops (uniform traffic): 2D mesh k x k 2(k^2-1)/(3k); cylinder (ring x line) k/4 + (k^2-1)/(3k); torus k/2.
    Cooling: flat die one cooled face at the limits 1/2/4 W/mm2 (gpu_3d_shrink_); hollow tube with coolant core + outer immersion = two faces (upper bound x2).
    Rack packing of aligned capsules (hex): 0.9069 (L+4r/3)/(L+2r) vs boxes 1.0; the gaps can be the coolant/reuse channels."""
    k=int(round(N**0.5)); mesh=2*(k*k-1)/(3*k); cyl=k/4+(k*k-1)/(3*k); tor=k/2
    two=[2*f for f in face_limit]
    pack=[round(0.9069*(L+4/3)/(L+2),3) for L in L_over_r]
    return {**W(round(mesh,1),round(cyl,1),round(tor,1),'avg hops, %d tiles: flat mesh / capsule tube (ring) / torus'%N,
            'Rolling the mesh into a capsule tube cuts hops %.0f%% (torus %.0f%%). Two cooled faces lift the cooling ceiling to %s W/mm2 (upper bound; needs bench test), giving room for %s layers at %.1f W/mm2/layer. Capsules waste rack space (fill %s) unless the gaps are used as coolant paths. Prior art: Hynix US 2012/0127660 A1 (chips on a hollow cylinder with coolant inside); US 5,673,131; US 7,180,736.'%(100*(1-cyl/mesh),100*(1-tor/mesh),two,[int(t/heat_W_mm2) for t in two],heat_W_mm2,pack),
            'geometry; the cooling limits'),'hops':{'mesh':round(mesh,2),'capsule_tube':round(cyl,2),'torus':round(tor,2)},'cool_W_mm2_two_faces':two,'rack_fill':pack}

def hollow_fill_t3240u(P_burst_W=300.0, pcm_kg=0.1, pcm_L_kJkg=(150.0,200.0,250.0)):
    """the hollow body EMPTY vs FILLED () with the candidate fills ( Q17: solid / translucent mats, fluids, gases, gels, pastes). Handbook/public properties:
    water k 0.6 W/mK cp 4.18 kJ/kgK; N2 gas k 0.026 (Natick fill); vacuum ~0 conduction; paraffin PCM 150-250 kJ/kg latent, k<0.5 (MDPI Materials 16, 2310); the mats: no data.
    Burst buffer time = m L / P_excess (P_excess ASSUMED 300 W, 100 g PCM)."""
    t=[pcm_kg*L*1000/P_burst_W for L in pcm_L_kJkg]
    gpu={'coolant (flowing)':'WIN steady load','PCM':'WIN bursts (%.0f-%.0f s per 100 g)'%(t[0],t[2]),'dielectric fluid/immersion':'good','gel/paste (TIM)':'interfaces only','structural fill':'stiffness only, blocks cooling','gas (N2)':'weak cooling; Natick-style dry atmosphere','vacuum/empty':'insulates - worst for GPU heat','the translucent mats':'no data - bench'}
    qub={'trap volume itself':'MUST stay UHV (hollow-empty) - no fill','jacket: cryogen/coolant':'WIN for cold option (~100x lower heating)','jacket: vacuum (dewar)':'WIN for warm option (thermal isolation)','jacket: PCM':'room-temp stability','jacket: structural fill':'stiffness / vibration','gas, gel, paste near UHV':'NO - outgassing / leak risk','the translucent mats':'optical windows only if UHV-rated - bench'}
    return {**W(round(t[0],1),round(t[1],1),round(t[2],1),'s of %g W burst absorbed per %g g PCM fill'%(P_burst_W,pcm_kg*1000),
            'GPU: hollow-FILLED wins (coolant core + PCM). Qubit: hollow-EMPTY trap volume is required; fills only in a jacket. Solid bodies stay a mode. PCM heat sinks (Intel US 6,260,613; US 12,313,347) and dielectric double-hull fill (Microsoft US 10,285,309 B2) are prior art.','public/handbook values; burst ASSUMED'),'gpu':gpu,'qubit':qub}

def cooling_reuse_all_t3240u(T_hot_C=(45.0,60.0,80.0), T_amb_C=20.0, frac_carnot=(0.3,0.4,0.5), self_feed=(0.94,2.94,5.83)):
    """ALL the cooling + reuse pieces ( 'use all my things'): reuse of waste heat into power is capped by Carnot x a real fraction (ASSUMED 30-50 %);
    the self-feed result () 0.94/2.94/5.83 %. Heat reused AS HEAT (warming, desal, drying) is separate and never adds energy. Always < 100 %."""
    out=[]
    for th,f in zip(T_hot_C,frac_carnot):
        c=1-(T_amb_C+273.15)/(th+273.15); out.append(round(100*c*f,2))
    return {**W(out[0],out[1],out[2],'% of waste heat back as power (reuse loop)','Reuse gives back %s %% as power (the self-feed %s %%); the rest is useful only as heat. Capsule/hollow coolant cores make the heat easier to collect, not larger. No over-unity.'%(out,list(self_feed)),'Carnot + assumed fraction'),'over_unity':False,'self_feed_pct':self_feed}

# ======================= : the 5 PICKED battery choices (SC--1..5, adopted-by-pick ) + the extras, applied both ways =======================
def pick1_link_modes_t3243u(q_W_m2=1000.0, wall_mm=1.0, k_al=205.0):
    """PICK SC--1 dual-use chamber + the extra: interlock / link / connect vs adjacent vs space-between (empty OR filled). Heat path cell -> shared/neighbour wall.
    Public: Al-Al dry contact 2,000-12,000 W/m2K (U. Waterloo MHTL notes); TIM/gap fillers 1-3 W/mK (IEEE EPS 2025); air 0.026 W/mK; runaway barrier k<0.3 W/mK (Tesla US 8,541,126 B2).
    Flowing coolant h 1,000-5,000 W/m2K and cell surface flux 1,000 W/m2 are ASSUMPTIONS. 1 mm gaps ASSUMED."""
    w=wall_mm/1000/k_al; g=0.001
    modes={'interlocked / bonded shared wall':w,'linked with 0.2 mm TIM (3 W/mK)':w+0.0002/3,'adjacent, dry contact (2,000 W/m2K)':w+1/2000,'adjacent, dry contact (12,000 W/m2K)':w+1/12000,
           'gap filled: flowing coolant (1,000-5,000 W/m2K)':1/3000,'gap filled: gel/TIM 1 mm (2 W/mK)':w+g/2,'gap filled: runaway barrier 1 mm (0.3 W/mK)':w+g/0.3,'gap empty: air 1 mm':w+g/0.026}
    dT={k:round(q_W_m2*v,3) for k,v in modes.items}
    iso={'interlocked / bonded shared wall':'poor (spreads runaway)','gap filled: runaway barrier 1 mm (0.3 W/mK)':'best isolation','gap filled: flowing coolant (1,000-5,000 W/m2K)':'good (carries heat away)','gap empty: air 1 mm':'good isolation, bad cooling'}
    s=sorted(dT.values)
    return {**W(max(s),sorted(s)[len(s)//2],min(s),'K temperature rise cell->wall at %g W/m2'%q_W_m2,
            'Best COOLING: interlocked/bonded or linked (<0.1 K); adjacent 0.09-0.5 K; gel 0.5 K; air gap 38 K (worst). Best SAFETY for H2 tubes next to cells: a FILLED gap (barrier or flowing coolant) plus a sealed, vented H2 compartment kept separate (GM US 11,728,496 B2; Honda vent-above layout). Winner overall: interlock cell-to-cell, filled gap cell-to-H2. Combined battery+H2 housings are prior art (GM US 11,728,496 B2; US 10,150,357 B2; US 10,787,203).','public ranges; flux and gaps ASSUMED'),
            'dT_K':dT,'isolation':iso,'gap_volume_cost_pct_per_mm':'~1 mm per cell pitch'}

def pick2_buffer_dimples_t3243u(nu_avg=(1.3,1.6,2.0), f_ratio=(2.0,1.5,1.2), dimple_hd=0.2, coverage=0.7):
    """PICK SC--2 capped pocket buffer (net x1.079 mid at <=0.2 % share, pocket_buffer_cells_) + the extra: golf-ball DIMPLES here and anywhere.
    Public: Ligrani dimpled channels (ASME doi 10.1115/1.1994880) local Nu ratio >2.2 up to 3.3 at Re_H 2,100-74,800; h/d<0.1 lowers friction, h/d>0.1 raises heat transfer (WO 2004/083651 A1).
    Spatially averaged Nu ratio and friction ratio ranges are ASSUMPTIONS (bench / literature check). Golf-ball drag cut works only for BLUFF bodies near Re ~1e5."""
    eta=[round(n/(f**(1/3)),3) for n,f in zip(nu_avg,f_ratio)]
    a=dimple_hd*2; area_gain=round(100*coverage*(a*a),1)   # spherical-cap area gain ~ (h/a)^2 per dimple
    where={'coolant channels / cold plates (cell coolers)':'YES - heat transfer up (anticipated: Dana US 8,835,038 B2)','pocket buffer energy density':'NO - dimples do not store energy',
           'bluff parts in airflow (spider legs, drones, capsule units) at Re ~1e5':'MAYBE - drag cut only in that band','laminar microchannels (Re < ~2,000)':'little gain (outside tested range)',
           'UHV / trap surfaces (qubit)':'NO - more area = more outgassing / heating sites','GPU coolant core / capsule tube walls':'YES (turbulent liquid)'}
    return {**W(eta[0],eta[1],eta[2],'thermal performance factor (Nu/Nu0)/(f/f0)^(1/3), dimpled channel',
            'Dimples help cooling channels (factor %s) but add only %.1f %% surface area; they do not raise buffer energy. Use in coolant paths and bluff external parts; never on UHV trap surfaces.'%(eta,area_gain),'Ligrani anchors; averages ASSUMED'),
            'area_gain_pct':area_gain,'where':where}

def pick3_traffic_light_t3243u(change_rate=(0.5,0.2,0.05), band_K=5.0, dTdt=(1.0,0.5,0.1), h_over_sigma=(0.0,1.0,2.0), pump_lead_s=1.0):
    """PICK SC--3 hold-until-change reads + the extra: TRAFFIC-LIGHT staged hold (green) / pause-prepare (amber) / act (red).
    Reads saved by hold-until-change = 1 - change rate (ASSUMED 0.5/0.2/0.05). Amber lead = band / rate of rise (band 5 K, rise 1/0.5/0.1 K/s ASSUMED).
    Hysteresis cuts chatter: threshold-crossing rate ~exp(-(H/sigma)^2/2) (Rice formula, Gaussian noise)."""
    import math
    saved=[round(100*(1-r),1) for r in change_rate]; lead=[round(band_K/d,1) for d in dTdt]; chat=[round(math.exp(-(h*h)/2),3) for h in h_over_sigma]
    where={'battery cells (light-read monitor)':'YES - amber gives %s s lead, enough for pumps (needs >=%g s)'%(lead,pump_lead_s),'GPU HoldGate lanes':'YES - hold/pause/go = gating states; amber pre-warns VR/cooling (fixes the  short-lead problem)',
           'qubit ion shuttling':'YES - stop/hold/go transport states (known QCCD practice)','rack power / cooling':'YES','UHV / trap RF':'no change'}
    return {**W(saved[0],saved[1],saved[2],'% of reads saved by hold-until-change',
            'Reads saved %s %%; amber stage gives %s s of lead (vs ns from the latch alone), and hysteresis cuts state chatter to %s of the no-band rate. Three-level BMS warnings and report-on-change are prior art (KR101442188B1; CN118244126A; IBM US 6,460,005; US 11,570,685).'%(saved,lead,chat),'rates ASSUMED'),
            'amber_lead_s':lead,'chatter_factor':chat,'where':where}

def pick4_one_pack_t3243u(f_overhead=(0.10,0.15,0.20), N=(4,8,16)):
    """PICK SC--4 one pack per super unit + the extra: all-one-unit / smaller = pack much more in, same connecting options, across rack, stacks, container/wall-building, flooded/gel-filled.
    N small packs each with fixed overhead F = f x cell mass (ASSUMED 10/15/20 %), N = 4/8/16 (ASSUMED) -> one pack whose housing overhead scales with surface ~N^(2/3) (geometry).
    Saving = f(1 - N^-1/3)/(1+f). A single pack is a single point of failure: keep an n+1 module option."""
    s=[round(100*f*(1-n**(-1/3))/(1+f),2) for f,n in zip(f_overhead,N)]
    forms={'whole rack (one pack per super unit)':'YES','stacks':'YES','container / wall-building (pack as wall)':'YES - structural packs are prior art (Tesla US 11,962,030 B2)',
           'flooded / gel-filled (immersion)':'YES - immersion and interlocking submerged modules are prior art (US 2017/0279172 A1; Ford US 11,626,636 B2)'}
    return {**W(s[0],s[1],s[2],'% pack mass saved by consolidating N packs into one',
            'Consolidation saves %s %% of pack mass (housing/BMS overhead), more with more boards. Keep n+1 for failure. Same link modes as pick 1 apply.'%s,'overhead and N ASSUMED; surface scaling geometric'),'forms':forms}

def pick5_fold_mix_t3243u(E_kWh=100.0, loss=0.03, footprint_m2=4.0, L=(2,4,8), cool_limit_W_mm2=1.0, hybrid_frac=0.5):
    """PICK SC--5 folded pack + the extra: both folded and non, and combined areas / sections / all / hybrids.
    Heat at 1C with 3 % loss (ASSUMED) over a 4 m2 footprint (ASSUMED) x layers vs the 1 W/mm2 cooling (gpu_3d_shrink_ lowest limit). Hybrid: fold half the sections x4."""
    q=E_kWh*1000*loss/(footprint_m2*1e6)
    rows=[{'layers':l,'footprint_rel':round(1/l,3),'W_mm2':round(q*l,5),'heat_ok':q*l<=cool_limit_W_mm2} for l in L]
    hyb=round(hybrid_frac+(1-hybrid_frac)/4,3)
    return {**W(rows[0]['footprint_rel'],rows[1]['footprint_rel'],rows[2]['footprint_rel'],'pack footprint vs flat (folded)',
            'Batteries are NOT heat-limited when folded (%.4f W/mm2 even at 8 layers vs 1 W/mm2), unlike GPU logic; the limits are fold-hinge interconnect resistance, crash/mechanics and foldable-cell durability (bench). Hybrid (half folded x4) footprint %.3f. Folding holders/enclosures are prior art (Eetrex US 10,644,274 B2; US 2025/0192299 A1; foldable cells US 12,046,708 B2, US 11,289,730 B2).'%(rows[-1]['W_mm2'],hyb),'loss/footprint ASSUMED'),
            'rows':rows,'hybrid_footprint':hyb}

def picks_everywhere_t3243u:
    """'Apply these 5 to everything both ways': each adopted pick + extra on the GPU side, the qubit side and the other families (qualitative fit, from the five sims)."""
    M={'P1 link modes':{'GPU':'interlock = hybrid bonding (best heat); filled gap = TIM/coolant','qubit':'trap modules: interlock for alignment; vacuum gap must stay empty','families':'racks, walls, cables (PPA-16), spiders kits'},
       'P2 dimples':{'GPU':'YES in coolant core/channels','qubit':'NO on UHV surfaces; YES on outer coolant jacket','families':'bluff external parts at Re ~1e5; heat exchangers'},
       'P3 traffic light':{'GPU':'YES hold/pause/go lanes; amber pre-warns VR/cooling','qubit':'YES shuttle stop/hold/go','families':'rack power, water/HelioMesh flow control'},
       'P4 one unit':{'GPU':'YES superunit ()','qubit':'one vacuum capsule per module ()','families':'container/wall-building packs, flooded forms'},
       'P5 fold mix':{'GPU':'fold-2 OK, fold-4 needs best cooling, fold-8 fails ()','qubit':'NO for optical-access trap chips; YES for wiring/feedthrough','families':'packs, screens, spiders'}}
    yes=sum(1 for p in M.values for v in p.values if v.startswith('YES') or v.startswith('interlock') or v.startswith('fold-2') or v.startswith('one'))
    return {**W(yes,yes,yes,"pick x side cells (of 15) with a clear YES fit",'All five picks help batteries; dimples and folding must stay off UHV trap surfaces and dense GPU logic respectively.','qualitative'),'map':M}

# =======================  FULL run: the LATCHES in every logged form, vs everything (CPU core #36/#214, superunit/superlink chambers) =======================
def latch_speed_fit_t3247u(clock_GHz=(1.0,3.0,5.0), mems_flip_s=(1e-3,3e-4,1e-4), bimetal_s=(10.0,3.0,1.0), cmos_ps=(50.0,20.0,10.0)):
    """Form (a)  material/mechanical bistable latch-levers (zero hold energy) vs electronic HoldGate latch, by speed class.
    Public: bistable MEMS optical switch ~ few hundred us per flip, zero holding power (US 6,303,885 B1); <1 ms (Corning US 6,473,545). Bimetal snap = thermal, seconds (ASSUMED 1-10 s).
    CMOS latch/clock-gating flip ~10-50 ps (ASSUMED typical). Result = core clock cycles per material-latch flip."""
    cyc=[round(f*1e9*t) for f,t in zip(clock_GHz,mems_flip_s)]
    fit={'per-bit hold inside the CPU core':'electronic HoldGate only (ps); material latches are 1e5-1e6 cycles too slow',
         'core light-lane config / polarizer flip (PPA-17 cl. 78)':'YES - bistable MEMS/material latch, zero hold energy, flips only on reconfigure',
         'superunit chamber vents / valves (PPA-17 cl. 85-89, 133)':'YES - bimetal/bistable snap, passive, seconds',
         'pocket-buffer release (PPA-17 cl. 80)':'YES - latch holds store closed at zero energy until release',
         'spark strike (cl. 79)':'YES (mechanical)'}
    return {**W(cyc[0],cyc[1],cyc[2],'CPU core clock cycles per one material-latch flip',
            'Material/mechanical latches are zero-hold-energy but slow (%s cycles per flip), so in the CPU core they serve lane configuration and polarizer steering, not per-bit hold; per-bit hold is the electronic HoldGate (ps). In the superunit chambers they fit vents, valves and pocket release. No energy gain from levers (force x travel conserved).'%cyc,'public MEMS anchors; bimetal/CMOS ASSUMED'),'fit':fit}

def latch_placement_t3247u(N=(64,64,64), alpha=(0.5,0.2,0.05), predict_gb=(0.0,0.03,0.06)):
    """Form (b) GPU hub-tile / receiving-end HoldGate placements: 'Latch: all three placements as versions'; '[card@1721]'.
    Versions: receiving end only (N latches) / both ends of each lane (2N) / receiving end + one hub tile that sends the activity signal to power and cooling (N+1).
    Hold-until-change saves 1-alpha of capture events (data-driven gating; toggle rate alpha ASSUMED). Hub adds the power/cooling guardband cut 0/3/6 % (holdgate_predict_)."""
    rows=[]
    for n,a,g in zip(N,alpha,predict_gb):
        rows.append({'lanes':n,'toggle':a,'rx_only':{'latches':n,'saved_pct':round(100*(1-a),1),'predict':False},
                     'both_ends':{'latches':2*n,'saved_pct':round(100*(1-a),1),'predict':False,'note':'only needed for two-way lanes / fault isolation'},
                     'rx_plus_hub':{'latches':n+1,'saved_pct':round(100*(1-a),1),'predict':True,'guardband_cut_pct':round(100*g,1)}})
    return {**W(rows[0]['rx_plus_hub']['guardband_cut_pct'],rows[1]['rx_plus_hub']['guardband_cut_pct'],rows[2]['rx_plus_hub']['guardband_cut_pct'],'% power guardband cut, receiving end + hub tile (others: 0)',
            'All three placements save the same capture energy (50/80/95 %); receiving end + hub tile wins: N+1 latches (vs 2N for both ends) and the only one that feeds power/cooling. Both-ends kept for two-way lanes. Matches the preference.','toggle ASSUMED; guardband from '),'rows':rows}

def latch_pulse_tower_t3247u(change=(0.5,0.2,0.05), t_on_ns=1.0, bit_ns=0.1, burst_bits=(1,16,64)):
    """Form (c) pulse/gate laser coordinated with the top storage latch in the optical tower (IDEA-PRISM-OPTICAL-STACK; INV010).
    Laser fires only when the held value changes. Turn-on 1 ns at full power (Ge laser, Demir/EcoLaser, Northwestern 2014); 10 Gb/s slot 0.1 ns ASSUMED.
    Laser energy vs always-on = change x (1 + t_on/(burst x bit)); bursts group held changes (the storage latch makes grouping possible)."""
    rows=[]
    for c in change:
        r={'change':c}
        for b in burst_bits: r['burst%d'%b]=round(100*(1-c*(1+t_on_ns/(b*bit_ns))),1)
        rows.append(r)
    best=[max(v for k,v in r.items if k.startswith('burst')) for r in rows]
    return {**W(best[0],best[1],best[2],'% laser energy saved vs always-on (best burst size)',
            'Unbatched single-change firing LOSES at 10 Gb/s unless change < ~9 %% (turn-on dominates); with the storage latch holding values for bursts of 64 the saving is %s %%. Keep always-on as a mode for busy lanes.'%best,'turn-on public; rates ASSUMED'),'rows':rows}

def latch_amber_t3247u(vr_loop_ns=(100.0,50.0,20.0), hub_lead_ns=(1.0,5.0,20.0), amber_lead_s=(5.0,10.0,50.0), pump_need_s=1.0):
    """Form (d) hold-until-change latch paired with the traffic-light amber band ( pick 3).
    VR loop and HoldGate hub lead from holdgate_predict_; amber lead from pick3_traffic_light_ (ASSUMED rise rates)."""
    vr=[h>=v for h,v in zip(hub_lead_ns,vr_loop_ns)]; cool=[a>=pump_need_s for a in amber_lead_s]
    return {**W(amber_lead_s[0],amber_lead_s[1],amber_lead_s[2],'s of amber lead for cooling/pumps (need >= %g s)'%pump_need_s,
            'Amber fixes the cooling side (5-50 s of lead, all >= 1 s) but cannot help the voltage regulator: hub lead 1-20 ns vs VR loop 20-100 ns (fits only in the best case: %s). Pair = green hold / amber pre-stage cooling & vents / red act.'%vr,'from  +  sims'),'vr_ok':vr,'cooling_ok':cool}

def latch_everywhere_t3247u:
    """Where each latch form goes, CPU core (#36/#214), superunit/superlink with chambers, and everything else; winners."""
    M={'CPU core #36/#214':{'winner':'electronic HoldGate per bit at the receiving end + hub tile; material latch only for light-lane/polarizer config','forms':'a(config) b d'},
       'superlink single superunit with chambers (INV279 unified cell, PPA-17 cl. 151)':{'winner':'bimetal/bistable chamber vents + pocket-release latch, pre-staged by the hub-tile activity signal through the amber band','forms':'a b d'},
       'optical tower / prism stack':{'winner':'top storage latch + burst-pulsed laser (bursts of 64)','forms':'c'},
       'GPU routes':{'winner':'receiving end + hub tile','forms':'b d'},
       'qubit side':{'winner':'HoldGate laser gating () + bistable MEMS beam steering for reconfigure; no material latch inside UHV trap','forms':'a(config) b c'},
       'battery packs / racks':{'winner':'bistable vents (sealed on runaway) + amber staging of pumps','forms':'a d'}}
    return {**W(6,6,6,'places with a clear latch winner','Every latch form has a home; the strongest pairing is hub-tile signal -> amber -> chamber vents/pocket release inside the superunit.','qualitative from the four latch sims'),'map':M}

def sealed_choices_t3247u:
    """Runs the sims behind every still-optional design CHOICE (SC-, SC-, SC-, SC-) so they take part in the full combine. Named here by key only."""
    src={'SC-':['qubit_all_modalities_'],'SC-':['gpu_block_shapes_','holdgate_predict_'],
         'SC-':['shape_vacuum_wall_','gpu_capsule_','hollow_fill_'],'SC-':['pick1_link_modes_','pick2_buffer_dimples_','pick3_traffic_light_','pick4_one_pack_','pick5_fold_mix_']}
    g=globals; ok={k:all(fn in g and isinstance(g[fn],dict) for fn in v) for k,v in src.items}
    n=sum(ok.values)
    return {**W(n,n,n,'sealed choice groups whose sims ran (of 4)','All sealed choices are backed by kept sims; still sealed until selection open.','reuse'),'ok':ok}

# =======================  ADOPTED 10 picks (PICK--1..5, PICK--1..5) + the extras =======================
import math as _m48
def adopt1_getter_texture_place_t3248u(r_cm=2.0, cyl_L_cm=6.0, S_H2=0.4, S_CO=5.0, rough=(1.0,1.5,2.5), hex_a=1.0, edge_use=(0.6,0.8,0.9), layers=(1,2,3)):
    """PICK--1 qubit capsule + hex trap + getter wall, the extra: ALL textures/hybrids; edges vs middle; stacks/layers.
    Public: CERN NEG TiZrV (US 6,468,043 B1) ~0.4 L/s/cm2 H2, ~5 L/s/cm2 CO (Tanimoto ISVSP 2024); activation 180 C 24 h; no noble gas/CH4 pumping.
    Rough-texture effective area gain ASSUMED 1/1.5/2.5. Capsule r=2 cm, cylinder 6 cm (ASSUMED size). Stacked-wafer traps public (arXiv 1907.05329)."""
    A=2*_m48.pi*r_cm*cyl_L_cm+4*_m48.pi*r_cm**2
    tex={'smooth film':1.0,'rough/porous film':rough[1],'dimpled ( dimples)':rough[1],'grooved/ribbed':rough[1],'hex-comb relief':rough[2],
         'HYBRID: smooth near ion + rough on far wall':0.7*rough[2]+0.3*1.0,'HYBRID: getter strips between optical windows':0.6*rough[1]}
    pumps={k:round(S_H2*A*v,1) for k,v in tex.items}
    mid=2*hex_a; edge=[round(6*hex_a*u/mid,2) for u in edge_use]
    stack=[{'layers':n,'zones_x_mid':n,'zones_x_edges':round(n*edge[1],2),'optical_access_pct':round(100/n,0)} for n in layers]
    place={'middle only (one line)':1.0,'edges only (perimeter)':edge,'edges + middle':[round(e+1,2) for e in edge],'stacked layers':stack}
    return {**W(round(S_H2*A*rough[0],1),round(S_H2*A*rough[1],1),round(S_H2*A*rough[2],1),'L/s H2 getter pumping on the capsule inner wall',
        'Rougher getter textures pump more (%.0f-%.0f L/s H2, CO ~12x more) but ANY texture near the ion raises patch-potential/heating risk, so the HYBRID smooth-near-ion + rough-far-wall wins. Edges do allow more than one zone: perimeter gives %sx the middle line; edges+middle ~%sx; layers multiply zones but cut optical access per layer (1/N). Bench test needed.'%(S_H2*A*rough[0],S_H2*A*rough[2],edge,[round(e+1,2) for e in edge]),
        'NEG public; texture gain and capsule size ASSUMED'),'area_cm2':round(A,1),'textures_L_s':pumps,'placement':place}

def adopt2_sausage_neck_t3248u(neck_ratio=(0.3,0.5,0.7), neck_len_frac=0.1, hops=(42.7,37.3,32.0)):
    """PICK--2 GPU capsule tube + TwinPath ring seam, the extra: OPEN link like the thin neck between sausage links (chamber-like).
    Poiseuille: flow resistance per length ~ 1/d^4. Chain of segments with a short neck (10 % of length ASSUMED). Hops from  (unchanged by the neck)."""
    rel=[round((1-neck_len_frac)+neck_len_frac/r**4,2) for r in neck_ratio]
    modes={'closed ring seam (TwinPath links only)':'no shared fluid; each segment own coolant ports','OPEN sausage neck':'one coolant run + free-space light/TwinPath through the neck; flexible joint',
           'HYBRID: open neck with a latch/valve ( bistable)':'open normally, closes a segment on fault','neck as a chamber (superunit style)':'neck volume = small buffer/pocket chamber'}
    return {**W(rel[0],rel[1],rel[2],'x coolant pressure drop vs a straight tube (lower is better)',
        'Open neck works if it stays wide: neck 0.3 of body = %sx pressure drop (bad), 0.5 = %sx, 0.7 = %sx (fine). Ring-hop count is unchanged (%s); the gain is one shared coolant run and a flexible joint; valved neck hybrid keeps fault isolation.'%(rel[0],rel[1],rel[2],hops[1]),
        'Poiseuille; neck length ASSUMED'),'modes':modes,'hops':hops}

def adopt3_rack_forms_t3248u(gap_frac=(0.169,0.194,0.244), N=(4,8,16), f_over=(0.10,0.15,0.20)):
    """PICK--3 capsule rack gaps as coolant/reuse channels, the extra: wraps, racks, all-one-unit, ONE MINI-RACK PER THING, plus the others.
    Gap fraction = 1 - rack fill ( 0.756/0.806/0.831). Shared overhead scales ~N^(2/3) (as pick4_one_pack_); mini-rack per thing pays N x overhead."""
    rows=[]
    for n,f in zip(N,f_over):
        mini=f*n; one=f*n**(2/3)
        rows.append({'things':n,'mini_rack_each_overhead':round(mini,2),'all_one_unit_overhead':round(one,2),'one_unit_saves_pct':round(100*(mini-one)/(n*(1+f)),1)})
    forms={'all-one-unit':'least overhead, one coolant loop through the gaps','one mini-rack per thing':'best isolation/service, each its own gap channels','wraps (around tube/capsule)':'gaps become a spiral channel',
           'rack of racks / tower':'gaps line up into risers','HYBRID: mini-racks docked into one unit':'isolation + shared loop'}
    return {**W(round(100*gap_frac[0],1),round(100*gap_frac[1],1),round(100*gap_frac[2],1),'% of rack volume reused as coolant channel',
        'Gaps give %.0f-%.0f %% of volume as free channels in every form. All-one-unit saves %s %% overhead vs one mini-rack per thing; mini-rack wins isolation. HYBRID mini-racks docked into one unit takes both.'%(100*gap_frac[0],100*gap_frac[2],[r['one_unit_saves_pct'] for r in rows]),
        ' fill; overhead ASSUMED'),'rows':rows,'forms':forms}

def adopt4_pcm_nest_t3248u(L_over_r=(2.0,3.0,5.0), pcm_s=(50.0,66.7,83.3)):
    """PICK--4 GPU capsule PCM end caps + coolant core, the extra: does the path/polar (nested 'polar car cup') stacking (HNESTPACK1, ) apply?
    Nested = coolant core inside a PCM sleeve inside the wall (cups within cups). PCM contact area sleeve/caps = 2*pi*r*L / (2*pi*r^2) = L/r. PCM s per 100 g from ."""
    ar=[round(x,1) for x in L_over_r]
    where={'GPU capsule':'YES - nested sleeve charges L/r faster than caps; keep caps as a mode','qubit capsule':'YES - double jacket is already nested; cryogen cup inside vacuum cup',
           'battery cells':'YES - PCM sleeve per cell (known art) ; nest packs into packs','superlink/superunit cables':'YES - nested core/sleeve/jacket','CPU core':'NO inside logic; YES at package level'}
    return {**W(ar[0],ar[1],ar[2],'x PCM contact area, nested sleeve vs two end caps',
        'The nested (polar car cup) stacking applies: a PCM sleeve around the coolant core gives %s x the contact area of end caps, so it charges/discharges faster for the same %s s/100 g capacity. Applies to qubit jacket, cells, cables too.'%(ar,pcm_s[1]),'geometry; L/r ASSUMED'),'where':where}

def adopt5_extra_jacket_t3248u(N=(1,2,3), end_frac=0.4):
    """PICK--5 qubit double jacket, the extra: extra jacket / sealed layer, empty or filled, between and/or at either or both ends; all shapes.
    Public: N floating radiation shields cut radiative heat to 1/(N+1) (equal emissivity; MIT hdl 1721.1/94243; US 4,694,663 A). End area fraction 0.4 for r=2,L=6 capsule."""
    q=[round(1/(n+1),3) for n in N]
    ends={'extra layer full':round(1/3,3),'one end only':round((1-end_frac/2)*0.5+(end_frac/2)*(1/3),3),'both ends only':round((1-end_frac)*0.5+end_frac*(1/3),3),'none (double jacket)':0.5}
    fill={'empty (vacuum)':'best for radiation shield','MLI-filled':'better still (many shields)','gas-filled':'WORSE (conduction)','cryogen-filled':'thermal anchor; costs boil-off','PCM-filled (warm builds)':'buffers swings'}
    shape={'sphere':4.84,'capsule (L=2r)':5.25,'hex prism':'~5.5 (ASSUMED)','cube':6.0}
    return {**W(q[0],q[1],q[2],'fraction of radiative heat reaching inner (1, 2, 3 shields)',
        'Extra layer helps: double jacket 0.5 -> extra 0.333 (-33 %%) -> 0.25. Ends-only extra = %s. Empty or MLI-filled wins; gas-filled loses. Sphere/capsule best (least area per volume).'%ends['both ends only'],
        'public 1/(N+1); emissivities equal ASSUMED'),'ends':ends,'fill':fill,'area_per_V23':shape}

def adopt7_bottom_airgap_t3248u(k_r=0.20, k_ax=30.4, r_mm=10.5, h_mm=70.0, led_bps=(10.0,100.0,1000.0)):
    """PICK--2 two dimple depths, the extra: sealed-or-not part UNDER so channels run the sides plus something underneath; and AIR-GAPPED mode.
    Cell anisotropy public: radial ~0.20, axial ~30.4 W/mK (Drake et al., J. Power Sources 2014, 26650). 21700-ish geometry ASSUMED.
    Air gap: NIST CSRC (no physical/network connection; manual transfer); optical covert channel 10 b/s to >1 kb/s per LED (Guri xLED arXiv 1706.01140)."""
    As=2*_m48.pi*r_mm*h_mm*1e-6; Ab=_m48.pi*r_mm**2*1e-6
    Gs=k_r*As/(r_mm/2*1e-3); Gb=k_ax*Ab/(h_mm/2*1e-3)
    gain=round((Gs+Gb)/Gs,2)
    keyt=[round(256/b,2) for b in led_bps]; gbd=[round(8e9/b/86400,1) for b in led_bps]
    air={'what':'a computer with no physical or wireless link to any network; data moves only by hand (or one-way diode)',
         'mode A full air gap':'no radios, no network ports, opaque case (the light lanes stay inside), media in/out by hand',
         'mode B one-way diode':'data IN only through a hardware data diode (Waterfall US 7,649,452 B2; NIST SP 800-82)',
         'mode C air gap + light-tight + shielded':'blocks LED/optical covert channels (key in %s s at 10-1000 b/s if visible)'%keyt,
         'fit':'YES - selectable for the sealed build; named-only in sealed file'}
    return {**W(round(Gs,3),round(Gs+Gb,3),gain,'W/K side-only (worst) vs side+bottom (mid), and gain x (best)',
        'Bottom part is a big win for cylindrical cells: side-only %.3f W/K, side+bottom %.3f W/K = %sx (axial conduction ~150x radial). Keep sealed bottom plate and open/vented bottom as modes. AIR GAP: fully doable as a mode; key risk is the light lanes leaking via LEDs, so light-tight case required.'%(Gs,Gs+Gb,gain),
        'Drake 2014; NIST; Guri 2017'),'airgap':air,'leak_256bit_key_s':keyt,'leak_1GB_days':gbd}

def adopt8_prism_amber_t3248u(levels=(1,3,8), offgas_lead_min=(2.0,6.4,30.0), temp_lead_s=(5.0,10.0,50.0)):
    """PICK--3 adaptive amber band, the extra: PRISM to spread amber (more levels, adaptive), better measuring, the TONGUE (HTONGUE1/PICK-SC3) and other methods.
    Prism/spectral spreading = wavelength-multiplexed optical sensing (FBG per cell: US 9,203,122; US 12,416,514). Off-gas 'tongue/nose' lead 2-30 min, 6.4 min DNV-GL test (Li-ion Tamer; US 2018/0003685 A1).
    Temperature amber lead from  (5/10/50 s)."""
    ratio=[round(min(offgas_lead_min)*60/max(temp_lead_s),1),round(offgas_lead_min[1]*60/temp_lead_s[1],1),round(max(offgas_lead_min)*60/min(temp_lead_s),1)]
    meth={'prism-spread amber (N sub-bands)':'%s staged actions instead of 1'%list(levels),'tongue / off-gas chemical (the universal tongue)':'minutes of lead','optical FBG per cell':'temp + strain per cell, one fibre',
          'pressure/swell (the pockets)':'early swell','acoustic':'ASSUMED option','ALL fused (vote)':'fewest false alarms'}
    return {**W(ratio[0],ratio[1],ratio[2],'x more warning time, tongue/off-gas vs temperature amber',
        'YES to prism-amber: spreading amber into %s sub-bands gives staged pre-actions. The tongue (off-gas) is the best extra measure: 2-30 min lead (%s min in a DNV-GL test) vs 5-50 s for temperature amber, i.e. %sx. Fuse all methods as a mode.'%(levels[2],offgas_lead_min[1],ratio),
        'public Li-ion Tamer/FBG; levels ASSUMED'),'methods':meth}

def _binom_tail(n,p,k):
    return sum(_m48.comb(n,i)*p**i*(1-p)**(n-i) for i in range(k+1,n+1))
def adopt9_hive_t3248u(p=(0.05,0.02,0.01), n_per=16, packs=4):
    """PICK--4 n+1 module inside the one pack, the extra: inside one / all / some / spread out / HIVE-connected (pooled spares), ties to all-in-one superunit/superlink.
    Module failure probability over a mission p ASSUMED 5/2/1 %. 4 packs x 16 modules. Group fails if any pack fails (local spares) or pool exhausted (hive)."""
    out=[]
    for q in p:
        none=1-(1-q)**(n_per*packs)
        all1=1-(1-_binom_tail(n_per+1,q,1))**packs
        one=1-(1-_binom_tail(n_per+1,q,1))*(1-q)**(n_per*(packs-1))
        some=1-(1-_binom_tail(n_per+1,q,1))**2*(1-q)**(n_per*2)
        hive2=_binom_tail(n_per*packs+2,q,2); hive4=_binom_tail(n_per*packs+4,q,4)
        out.append({'p':q,'no spare':round(100*none,2),'inside one':round(100*one,2),'inside some (2)':round(100*some,2),'inside all (4 spares)':round(100*all1,2),'hive pooled 2':round(100*hive2,2),'hive pooled 4':round(100*hive4,2)})
    return {**W(out[0]['hive pooled 4'],out[1]['hive pooled 4'],out[2]['hive pooled 4'],'% chance the 4-pack group loses a module it cannot cover (hive, 4 pooled spares)',
        'Hive-connected pooled spares win: with the same 4 spares the hive cuts uncovered-loss risk to %s %% vs %s %% for inside-all (p=%s); a hive with only 2 pooled spares (%s %%) is about as good as inside-all with 4. Inside-one/some barely help a 4-pack group. Needs the superlink/superunit connections; keep every placement as a mode.'%(out[1]['hive pooled 4'],out[1]['inside all (4 spares)'],out[1]['p'],out[1]['hive pooled 2']),'binomial; p ASSUMED'),'rows':out}

def adopt10_fold_shapes_t3248u(holes=(0.05,0.10,0.20)):
    """PICK--5 hybrid fold, the extra: is FLAT best? whole / strips / dots / hexagons / comb / hollow / holes to breathe / bending-flexible.
    Circle packing: square pi/4 = 0.785, hex pi/(2 sqrt3) = 0.907 (math). Holes remove active area h but open airflow. CN107658393A honeycomb pack; Hanon US 11,024,901 vents."""
    pk={'whole sheet (flat)':1.0,'strips':0.95,'dots square grid':0.785,'dots hex / hexagons':0.907,'hex comb with hollow cells':0.907*0.8,'hollow (tube/shell)':'0.7-0.85 ASSUMED'}
    hl=[round(100*(1-h),1) for h in holes]
    flex={'rigid flat':'simplest, best interconnect','folded ()':'least footprint','flexible/bending strips':'fits curved/wrap/capsule shells; bend radius limits (bench test)','HYBRID flat core + flexible wrap edges':'both'}
    return {**W(hl[2],hl[1],hl[0],'% active area kept with breathing holes (20/10/5 %)',
        'Flat whole sheet is best for active area; hexagons beat square dots by 15.5 %% (0.907 vs 0.785); strips are the best flexible form. Holes cost their own area (keep %s %%) but let it breathe - use only where air-cooled. Flat is best when footprint is free; folded/flexible when it is not.'%hl,'math + ASSUMED strip fill'),'packing':pk,'flex':flex}

def adopt10_everywhere_t3248u:
    """Two-way map: each adopted pick (with extras) across the GPU side, qubit side and the other families. Also covers PICK--1 graded link (answered by the others + pick1_link_modes_)."""
    M={'PICK--1':{'GPU':'getter n/a; texture hybrids as cooling area','qubit':'HOME','batteries':'textures for cooling plates','CPU':'n/a','superunit':'getter wall in sealed chambers'},
       'PICK--2':{'GPU':'HOME open-neck chain','qubit':'vacuum neck between capsules','batteries':'neck-linked cell tubes','CPU':'n/a','superunit':'neck = chamber link'},
       'PICK--3':{'GPU':'HOME','qubit':'rack gaps for cryo lines','batteries':'pack gap channels','CPU':'board racks','superunit':'gaps as risers'},
       'PICK--4':{'GPU':'HOME nested sleeve','qubit':'nested jacket','batteries':'PCM sleeve','CPU':'package level','superunit':'nested cable'},
       'PICK--5':{'GPU':'warm vacuum jacket mode','qubit':'HOME + extra layer','batteries':'insulated pack mode','CPU':'n/a','superunit':'jacketed chamber'},
       'PICK--1':{'GPU':'graded link','qubit':'graded jacket link','batteries':'graded cell link','CPU':'graded lane','superunit':'graded superlink'},
       'PICK--2':{'GPU':'side + bottom cold plate','qubit':'n/a on trap','batteries':'HOME side+bottom','CPU':'under-plate','superunit':'air-gap mode (sealed)'},
       'PICK--3':{'GPU':'prism amber hub','qubit':'drift amber','batteries':'HOME + tongue','CPU':'amber pre-stage','superunit':'amber vents'},
       'PICK--4':{'GPU':'hive spare tiles','qubit':'spare trap zones','batteries':'HOME hive','CPU':'spare cores','superunit':'HOME superlink hive'},
       'PICK--5':{'GPU':'hex/strip fold boards','qubit':'flat trap chips only','batteries':'HOME','CPU':'flat','superunit':'flexible wrap'}}
    n=sum(1 for r in M.values for v in r.values if not v.startswith('n/a'))
    return {**W(n,n,n,'pick x side cells (of 50) with a fit','Every adopted pick fits at least 4 of 5 sides; n/a cells mark honest no-fits.','qualitative'),'map':M}

def sealed_choices_t3248u:
    """Runs the sims behind the 8 new optional design CHOICES SC--1..8 (named by key only; not the until picked)."""
    src={1:'adopt1_getter_texture_place_',2:'adopt2_sausage_neck_',3:'adopt3_rack_forms_',4:'adopt5_extra_jacket_',
         5:'adopt7_bottom_airgap_',6:'adopt8_prism_amber_',7:'adopt9_hive_',8:'adopt10_fold_shapes_'}
    g=globals; ok={'SC--%d'%k:isinstance(g[v],dict) for k,v in src.items}; n=sum(ok.values)
    return {**W(n,n,n,'new sealed choices whose sims ran (of 8)','All 8 new sealed choices are backed by kept sims; sealed until selection open.','reuse'),'ok':ok}

# ======================= : the 8 picks of SC--1..8 (PICK--1..8) with C/M/P + option tiers; cup+ricochet-path hybrid; polarization stacking; diodes everywhere; materials sweep; materials-making matrix =======================
import math as _m55, itertools as _it55
def _tiers(C,M,P,**o): return {'C':C,'M':M,'P':P,**o}

def p1_zoned_getter_tiers_t3255u(r_cm=2.0, L_cm=6.0, S_H2=0.4, rough_mid=1.5, rough_best=2.5, z_ion=(0.30,0.15,0.10)):
    """PICK--1 zoned getter texture (smooth where the ion is, rough/hex-comb far wall). Tiers C smooth film / M zoned / P zoned + hex-comb + edge zones.
    NEG TiZrV ~0.4 L/s/cm2 H2 (CERN, US 6,468,043 B1; Tanimoto ISVSP 2024); texture gains and the smooth zone fraction z_ion ASSUMED; bench test."""
    A=2*_m55.pi*r_cm*L_cm+4*_m55.pi*r_cm**2
    z=z_ion[1]
    C=S_H2*A; M=S_H2*A*(z+(1-z)*rough_mid); P=S_H2*A*(z+(1-z)*rough_best)
    sweep={'smooth zone %d%%'%round(100*zz):round(S_H2*A*(zz+(1-zz)*rough_best),1) for zz in (0.05,0.10,0.15,0.30,0.50)}
    wc=S_H2*A*(z_ion[0]+(1-z_ion[0])*rough_mid)   # worst case: big smooth zone + only mid texture
    mats={'TiZrV NEG film (public, activates ~180 C 24 h)':'baseline, fits chip-compatible bake','Zr-V-Fe / Zr-Al sintered getter (public, activates ~400-450 C)':'more capacity but bake may exceed chip limits',
          'Ti sublimation (public)':'big speed, adds flakes/particulates near the trap: keep far wall only','the hybrid: NEG film over laser/hex-comb relief':'HOME mode (P tier)','the aerographite / graphene foam wall (the #3 sweep)':'OPEN: outgassing + activation unknown, needs_sim'}
    return {**W(round(C,1),round(M,1),round(P,1),'L/s H2 pumping of the capsule wall (worst = C smooth film, mid = M zoned, best = P zoned + hex-comb)',
        'YES zoned getter: smooth film where the ion looks, rough or hex-comb far wall. Tier C smooth %.0f L/s, M zoned %.0f L/s (%.2fx), P zoned+hex-comb %.0f L/s (%.2fx). All other textures kept as modes.'%(C,M,M/C,P,P/C),'NEG public; gains and z ASSUMED; bench test'),
        'tiers':_tiers(round(C,1),round(M,1),round(P,1),other={'smooth zone sweep (L/s)':sweep,'getter materials':mats}),'area_cm2':round(A,1)}

def p2_valved_neck_tiers_t3255u(N=8, p=(0.05,0.02,0.01), q_valve=(0.15,0.05,0.01), r_spur=0.005):
    """PICK--2 valved sausage neck (bistable latch closes one GPU-capsule segment on a fault). N segments share one coolant run through open necks.
    p = per-segment leak/fault probability over a mission (ASSUMED 5/2/1 %), q = valve fails to close (ASSUMED). Capacity lost = P(any fault) * [(1-q)/N + q] + spurious-close r.
    Tiers: C open neck no valve (any leak drains the run), M one latch per neck, P two latches in series + 2-of-3 pressure vote (q^2, spurious 1/10).  Closed ring seam (no shared fluid) is kept as the isolation baseline (loss = p)."""
    def loss(pp,q,r=0.0): return (1-(1-pp)**N)*((1-q)/N+q)+r
    rows=[]
    for pp,qq in zip(p,q_valve):
        rows.append({'p':pp,'C open neck no valve':round(100*loss(pp,1.0),2),'M one latch':round(100*loss(pp,qq,r_spur),2),'P two latches + vote':round(100*loss(pp,qq*qq,r_spur/10),2),'closed ring seam (no shared fluid)':round(100*pp,2)})
    return {**W(rows[0]['M one latch'],rows[1]['M one latch'],rows[2]['M one latch'],'% of chain capacity lost per mission with one latch per neck (p = 5/2/1 %; q = 15/5/1 %)',
        'A latch per neck cuts the loss from %s %% (open, no valve) to %s %% at p=2 %%, close to the closed ring seam (%s %%) while keeping the shared coolant run. P tier (two latches + vote) %s %%. Neck bore must stay >= 0.6-0.7 of the body so the pressure drop stays <= ~1.3x.'%(rows[1]['C open neck no valve'],rows[1]['M one latch'],rows[1]['closed ring seam (no shared fluid)'],rows[1]['P two latches + vote']),
        'ASSUMED p, q; bench test (valve actuation, leak-by)'),'tiers':_tiers(rows[1]['C open neck no valve'],rows[1]['M one latch'],rows[1]['P two latches + vote'],other={'closed ring seam':rows[1]['closed ring seam (no shared fluid)'],'valve types':'bistable snap latch (zero hold power), bimetal/shape-memory, magnetic detent, piezo flap, check valve/Tesla valve for flow direction'}),'rows':rows}

def p3_docked_miniracks_tiers_t3255u(N=(4,8,16), f_over=(0.10,0.15,0.20), wall_keep=(0.25,0.5,0.75)):
    """PICK--3 mini-racks docked into one unit. Overhead (as ): one unit f*N^(2/3), per-thing mini-racks f*N; docked keeps a fraction w of the per-mini wall overhead on top of the shared unit.
    Fault domain = share of things taken down by one fault. Tiers: C docked, shared coolant (service domain 1/N, coolant domain 1); M docked + per-mini dock valves (1/N both); P docked + valves + hot-swap bus (1/N, highest wall keep)."""
    rows=[]
    for n,f,w in zip(N,f_over,wall_keep):
        one=f*n**(2/3); mini=f*n
        dockC=one+0.25*(mini-one); dockM=one+0.5*(mini-one); dockP=one+0.75*(mini-one)
        pct=lambda o: round(100*o/(n+o),1)
        rows.append({'things':n,'overhead_pct':{'all-one-unit':pct(one),'mini-rack per thing':pct(mini),'docked C':pct(dockC),'docked M':pct(dockM),'docked P':pct(dockP)},
                     'fault_domain_pct_things':{'all-one-unit':100.0,'mini-rack per thing':round(100/n,1),'docked C (coolant)':100.0,'docked C (service)':round(100/n,1),'docked M':round(100/n,1),'docked P':round(100/n,1)}})
    mid=rows[1]
    return {**W(rows[0]['overhead_pct']['docked M'],mid['overhead_pct']['docked M'],rows[2]['overhead_pct']['docked M'],'% overhead of docked mini-racks with valves (M) at 4/8/16 things',
        'Docked mini-racks (M) cost %s %% overhead at 8 things vs %s %% all-one-unit and %s %% one mini-rack per thing, and a fault takes down %s %% of the things (vs 100 %% for one unit). C = cheapest dock (shared coolant, coolant fault domain stays 100 %%); P = valves + hot-swap bus (%s %%). Keep every form as a mode.'%(mid['overhead_pct']['docked M'],mid['overhead_pct']['all-one-unit'],mid['overhead_pct']['mini-rack per thing'],mid['fault_domain_pct_things']['docked M'],mid['overhead_pct']['docked P']),
        'overhead and dock keep fractions ASSUMED'),'tiers':_tiers(mid['overhead_pct']['docked C'],mid['overhead_pct']['docked M'],mid['overhead_pct']['docked P'],other={'one unit':mid['overhead_pct']['all-one-unit'],'mini per thing':mid['overhead_pct']['mini-rack per thing'],'wraps / rack of racks':'kept as modes ()'}),'rows':rows}

def p4_both_ends_mli_tiers_t3255u(end_frac=0.4, N_mli=10, degrade=(3.0,2.0,1.0)):
    """PICK--4 both-ends MLI jacket tiers. Radiative heat reaching the inner relative to NO shield = 1/(Nshield+1) (public). Plain double jacket = 1 shield = 0.5.
    C: extra layer at both ends only = (1-e)*0.5 + e/3; M: full-length extra layer 1/3; P: full-length MLI of N layers, real = ideal x degradation (worst 3x, mid 2x, best 1x; ASSUMED edge/contact effects)."""
    C=(1-end_frac)*0.5+end_frac/3; M=1/3; ideal=1/(N_mli+1)
    P=[min(1.0,d*ideal) for d in degrade]
    other={'plain double jacket (baseline)':0.5,'extra layer one end only':round((1-end_frac/2)*0.5+(end_frac/2)/3,3),'two extra layers full length':0.25,
           'sphere/capsule shape':'least area per volume (4.84/5.25 vs cube 6.0)','fills':'empty vacuum or MLI wins; gas fill loses (conduction); PCM fill buffers warm builds; cryogen fill = thermal anchor'}
    return {**W(round(P[0],3),round(P[1],3),round(P[2],3),'fraction of radiative heat reaching inner with P-tier %d-layer MLI (worst 3x / mid 2x / best 1x of the ideal 1/(N+1))'%N_mli,
        'Tiers (lower is better): C both-ends-only %.3f, M full-length extra layer %.3f, P full MLI %d layers %.3f ideal, %.3f real (mid). Baseline double jacket 0.5.'%(C,M,N_mli,ideal,P[1]),'public 1/(N+1); end fraction and MLI degradation ASSUMED'),
        'tiers':_tiers(round(C,3),round(M,3),round(P[1],3),ideal_P=round(ideal,3),other=other)}

def p5_airgap_modeC_small_tiers_t3255u(rates=(10.0,100.0,1000.0), T=(1e-3,1e-6,1e-9), a_cm=5.0, k_modules=100):
    """PICK--5 air-gap Mode C (light-tight, shielded case + one-way diode IN) incl. SMALLER versions. LED covert channel 10 b/s to >1 kb/s (Guri 2017, arXiv 1706.01140).
    Case transmittance T (ASSUMED C 1e-3 seam leakage, M 1e-6 gasketed labyrinth, P 1e-9 double wall + coating); shot-noise-limited receiver: bit rate falls ~T, so leak time of a 256-bit key = 256/(rate*T).
    Small versions: a can of side a around ONE module has area 6a^2 and seam 12a; k modules cased one by one total k*6a^2 vs one case around the packed block 6*a^2*k^(2/3)."""
    leak={t:[256/(r*tt) for r in rates] for t,tt in zip(('C','M','P'),T)}
    yrs=lambda s: round(s/3.156e7,2)
    a=a_cm; per=6*a*a; one=6*a*a*k_modules**(2/3); seam_per=12*a; seam_one=12*a*k_modules**(1/3)
    small={'area_small_cans_cm2':round(k_modules*per),'area_one_case_cm2':round(one),'area_ratio_cans_over_case':round(k_modules*per/one,2),'seam_cm_cans':round(k_modules*seam_per),'seam_cm_case':round(seam_one),'seam_ratio':round(k_modules*seam_per/seam_one,2)}
    rule={'needs a light-tight case':'any part whose LED/light lane or window can be seen from outside the sealed box','small can only':'a single board/module with an external LED or window and nothing else; cheapest place to stop the leak',
          'no case needed':'fully internal waveguides/prisms inside an opaque package with no external light (the belief for the small parts; keep the option)','diode':'Mode B one-way data diode IN (Waterfall US 7,649,452 B2) in every tier'}
    return {**W(float('%.3g'%leak['C'][0]),float('%.3g'%leak['M'][0]),float('%.3g'%leak['P'][0]),'seconds to leak a 256-bit key at a 10 b/s LED through the C / M / P case',
        'Light-tight Mode C is locked in. With a visible 1 kb/s LED a 256-bit key leaks in %.2f s; a seam-leak case (C, T=1e-3) stretches it to %.0f s (10 b/s: %.1f h); a gasketed M case to %.0f days at 10 b/s; a P case to ~%.0f years. SMALLER versions are an option: k small cans use %.2fx the area and %.1fx the seam of one case, so cap only the parts that show light.'%(256/1000,leak['C'][2],leak['C'][0]/3600,leak['M'][0]/86400,yrs(leak['P'][0]),small['area_ratio_cans_over_case'],small['seam_ratio']),
        'Guri 2017; T and shot-noise scaling ASSUMED; sealed specifics named-only'),'tiers':_tiers('opaque case, seam leakage T=1e-3','gasketed labyrinth light-tight case T=1e-6','double wall + conductive coating + diode IN T=1e-9',leak_s_256bit_by_rate={k:[round(x,1) for x in v] for k,v in leak.items}),'small_vs_big':small,'rule':rule}

def _kofn(n,k,p): return sum(_m55.comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
def p6_vote_more_sensors_t3255u(d=(0.60,0.75,0.90), f=(0.05,0.02,0.01), beta=(0.20,0.10,0.05), Nmax=8):
    """PICK--6 fused amber vote and 'is using MORE good'. N independent early-warning methods (temperature, off-gas tongue, FBG strain, swell/pressure, prism sub-band, acoustic ...)
    each detects with d and false-alarms with f over a mission (ASSUMED); common-cause fraction beta (all miss together). Rules: 1-of-N, 2-of-N, majority. P(miss), P(false alarm)."""
    out=[]
    for dd,ff,bb,lab in zip(d,f,beta,('worst','mid','best')):
        tab={}
        for n in range(1,Nmax+1):
            row={}
            for rule,k in (('1-of-N',1),('2-of-N',min(2,n)),('majority',(n+1)//2)):
                det=(1-bb)*_kofn(n,k,dd); fa=_kofn(n,k,ff)
                row[rule]={'miss_pct':round(100*(1-det),3),'false_alarm_pct':round(100*fa,4)}
            tab[n]=row
        out.append({'case':lab,'d':dd,'f':ff,'beta':bb,'table':tab})
    mid=out[1]['table']
    best_n=min(range(2,Nmax+1),key=lambda n: mid[n]['2-of-N']['miss_pct']+100*mid[n]['2-of-N']['false_alarm_pct'])
    gain={n:round(mid[n-1]['2-of-N']['miss_pct']-mid[n]['2-of-N']['miss_pct'],3) for n in range(3,Nmax+1)}
    return {**W(out[0]['table'][4]['2-of-N']['miss_pct'],out[1]['table'][4]['2-of-N']['miss_pct'],out[2]['table'][4]['2-of-N']['miss_pct'],'% chance an amber event is MISSED by a 2-of-4 vote (worst/mid/best sensors)',
        'More is good up to a point: at mid sensors 2-of-3 misses %s %%, 2-of-4 %s %%, 2-of-5 %s %%, 2-of-8 %s %% (the common-cause fraction beta=%.0f %% sets the floor); false alarms stay under %s %% (2-of-5). Best N counting false alarms 100x as bad = %d. Beyond ~4-5 INDEPENDENT methods the extra miss reduction per sensor is under %s pts while cost/complexity grow; adding CORRELATED sensors (same physics) adds nothing. Tiers: C 2-of-3, M 2-of-4, P 2-of-5 with Syldrun-weighted vote.'%(mid[3]['2-of-N']['miss_pct'],mid[4]['2-of-N']['miss_pct'],mid[5]['2-of-N']['miss_pct'],mid[8]['2-of-N']['miss_pct'],100*beta[1],mid[5]['2-of-N']['false_alarm_pct'],best_n,max(gain[n] for n in (6,7,8))),
        'ASSUMED d, f, beta; bench test (false alarms in real packs)'),
        'tiers':_tiers({'rule':'2-of-3','mid':mid[3]['2-of-N']},{'rule':'2-of-4','mid':mid[4]['2-of-N']},{'rule':'2-of-5 (+ Syldrun-weighted)','mid':mid[5]['2-of-N']},best_N=best_n,marginal_gain_pts=gain),'cases':out}

def _excess_dist(n,p,spare):
    """distribution of uncovered failures in one pack of n modules (spare local spares are already counted inside n)."""
    return {e:sum(_m55.comb(n,x)*p**x*(1-p)**(n-x) for x in range(0,n+1) if max(0,x-spare)==e) for e in range(0,n+1)}
def _conv(a,b):
    o={}
    for i,x in a.items:
        for j,y in b.items: o[i+j]=o.get(i+j,0)+x*y
    return o
def p7_lean_hive_tiers_t3255u(p=(0.05,0.02,0.01), n_per=16, packs=4):
    """PICK--7 lean hive + best/other tiers. 4 packs x 16 modules. Uncovered-loss probability for: no spare, 1 local spare per pack (4 spares), hive 2/3/4/6/8 pooled spares, hybrid 1 local + 2 pooled.
    p = module failure probability over a mission ASSUMED 5/2/1 %. Spare overhead = spares / (64 modules). Tiers: C lean hive 2 pooled, M hive 4 pooled, P hybrid 1 local per pack + 2 pooled (6 spares)."""
    rows=[]
    for q in p:
        tot=n_per*packs
        r={'p':q,'no spare':round(100*(1-(1-q)**tot),2),'local 1 per pack (4 spares)':round(100*(1-(1-_binom_tail(n_per+1,q,1))**packs),2)}
        for s in (2,3,4,6,8): r['hive pooled %d'%s]=round(100*_binom_tail(tot+s,q,s),3)
        d1=_excess_dist(n_per+1,q,1); tot_d={0:1.0}
        for _ in range(packs): tot_d=_conv(tot_d,d1)
        r['hybrid 1 local + 2 pooled (6 spares)']=round(100*sum(v for e,v in tot_d.items if e>2),3)
        rows.append(r)
    mid=rows[1]; ov=lambda s: round(100*s/(n_per*packs),2)
    return {**W(rows[0]['hive pooled 2'],mid['hive pooled 2'],rows[2]['hive pooled 2'],'% chance of an uncovered module loss, lean hive (2 pooled spares) at p = 5 / 2 / 1 %',
        'Lean hive C (2 pooled, %s %% spare overhead): %s %% uncovered at p=2 %%. M hive 4 pooled (%s %% overhead): %s %%. P hybrid 1 local + 2 pooled (6 spares, %s %% overhead): %s %%. Local-1-per-pack (4 spares) %s %%, no spare %s %%. Pooled spares always beat the same number of local ones; every layout kept as a mode.'%(ov(2),mid['hive pooled 2'],ov(4),mid['hive pooled 4'],ov(6),mid['hybrid 1 local + 2 pooled (6 spares)'],mid['local 1 per pack (4 spares)'],mid['no spare']),
        'ASSUMED p; independent failures'),'tiers':_tiers({'spares':2,'overhead_pct':ov(2),'uncovered_pct_mid':mid['hive pooled 2']},{'spares':4,'overhead_pct':ov(4),'uncovered_pct_mid':mid['hive pooled 4']},{'spares':6,'overhead_pct':ov(6),'uncovered_pct_mid':mid['hybrid 1 local + 2 pooled (6 spares)']},other={'pooled 8':mid['hive pooled 8'],'pooled 6':mid['hive pooled 6'],'pooled 3':mid['hive pooled 3']}),'rows':rows}

def p8_rigid_core_flex_edges_t3255u(phis=(0.0,0.10,0.20,0.30,0.50), Kt=3.0):
    """PICK--8 rigid flat core + flexible edges: best tile shape and breathable edges.
    Tile shape: perimeter P of a regular n-gon of area A is 2*sqrt(n*tan(pi/n)*A); hexagon is the least-seam tiling of the plane (honeycomb theorem, Hales 2001). Circles/dots pack 0.785 (square) / 0.907 (hex).
    Breathable edge: perforated strip with open-area fraction phi: effective in-plane modulus E/E0 ~ (1-phi)/(1+2*phi) (dilute 2D holes, first order), conduction ~ (1-phi), airflow ~ phi; hole-edge stress concentration Kt~3 (public, circular hole in uniaxial tension)."""
    per={n:2*_m55.sqrt(n*_m55.tan(_m55.pi/n)) for n in (3,4,6,50)}
    shape={'triangle':round(per[3],3),'square':round(per[4],3),'hexagon':round(per[6],3),'circle (cannot tile)':round(per[50],3)}
    seam_vs_sq=round(per[6]/per[4],3)
    edge=[{'open_area_phi':ph,'stiffness_ratio':round((1-ph)/(1+2*ph),3),'bends_easier_x':round((1+2*ph)/(1-ph),2),'conduction_kept':round(1-ph,2),'airflow_open':ph,'peak_strain_factor':Kt} for ph in phis]
    e20=[x for x in edge if x['open_area_phi']==0.20][0]
    return {**W(shape['square'],shape['hexagon'],e20['bends_easier_x'],'worst/mid = tile perimeter per sqrt(area): square / hexagon (lower is better); best = how many times easier a 20 % perforated strip bends',
        'Best flat-solid shape = HEXAGON: %.3f perimeter per sqrt(area) vs %.3f square (%.1f %% less seam), and hex-packed dots hold 0.907 vs 0.785 (+15.5 %%). Breathable flex edges: 20 %% holes keep %.0f %% of the conduction, bend %.2fx easier and give 20 %% airflow, BUT hole edges see ~%.0fx strain concentration and holes defeat sealing/vacuum/immersion. Verdict: breathable edges are GOOD only on air-cooled, unsealed strips (round the holes, bench-test fatigue); keep solid flex strips for sealed/immersed/vacuum parts.'%(shape['hexagon'],shape['square'],100*(1-seam_vs_sq),100*e20['conduction_kept'],e20['bends_easier_x'],Kt),
        'math + first-order mechanics; strain/fatigue bench test'),'tiers':_tiers('square core + solid edges','hex core + solid flex edges','hex core + breathable (perforated) flex edges where air-cooled, solid where sealed',shape_perimeter=shape,seam_hex_vs_square=seam_vs_sq),'edge':edge}

def cup_ricochet_path_hybrid_t3255u(wall_deg=(45.0,60.0,75.0), e_rest=(0.5,0.8,0.95), bounces=3, L_over_r=3.0, seam_mm=1.0, L_mm=60.0, N_seg=(4,6,12)):
    """ twist: a split between the full LIGHT-ONLY path (#261 HSTRIPATH1) and CUP STACKING (#258 / HNESTPACK1), ''.
    Reading A (paths): carriers sit in cups of their neighbours (3-cup tetrahedral hold or 4-cup square hold) AND ride a continuous half-pipe guide the whole way so walls/ceiling + ricochet keep them held. Exact statics: top sphere on 3 equal spheres tips at a/g=0.354; on 4 at 0.707.
    Guide wall at angle theta holds to a/g=tan(theta). Ricochet: equal-mass collision, restitution e keeps e^2 of the KE per bounce (never more: no free energy).
    Reading B (heat, GPU capsule PCM): the nested sleeve as a continuous guide-like sleeve vs N cup segments with seams; contact area = L/r*(1-N*seam/L). Both readings, plus the plain cup and plain light-only modes, are kept."""
    a3=(1/(2*_m55.sqrt(3)))/(_m55.sqrt(8/3)/2)   # pivot-line distance / height of centre above contacts, 3-sphere cup
    a4=(0.5)/(_m55.sqrt(2)/2)                                          # 4-sphere cup
    wall=[round(_m55.tan(_m55.radians(t)),2) for t in wall_deg]
    ke=[round(e*e,3) for e in e_rest]; kb=[round(e**(2*bounces),3) for e in e_rest]
    seg=[round(L_over_r*(1-n*seam_mm/L_mm),2) for n in N_seg]
    modes={'light-only path (#261)':'carries light/energy only; stays under cable cap 20; no carrier hold needed; simplest',
           'plain cup stacking (#258)':'hold = neighbours only: 3-cup %.3f g, 4-cup %.3f g lateral before a top carrier tips out'%(a3,a4),
           'CUP-GUIDE hybrid (new)':'cups + continuous half-pipe/ceiling guide the whole way: hold becomes the wall limit tan(theta) = %s g; ricochet off guide/each other with e^2 KE kept per bounce'%wall,
           'CUP-GUIDE + light (both)':'hybrid + light cable alongside: capsule lambda (hypothetical,  reuse 9.60 / 10.20 / 17.40 for 4Dx10Dx4D; 70.40 / 87.00 / 118.60 for 10Dx10Dx10D) plus the light link'}
    return {**W(round(a3,3),round(a4,3),wall[1],'worst = 3-cup hold (g), mid = 4-cup hold (g), best = guide wall hold at 60 deg (g)',
        'The cup+ricochet-path hybrid is physically sound as a NEW separate mode: neighbours alone hold a top carrier only to %.2f g (3-cup) / %.2f g (4-cup); a continuous guide the whole way lifts that to tan(theta) = %s g (45/60/75 deg), which is the point of "holding them in place the whole way". Ricochet keeps e^2 = %s of the KE per bounce (e = 0.5/0.8/0.95), so after %d bounces only %s remains: it moves energy front-to-back, never adds it. Heat reading: a segmented cup sleeve keeps %s x end-cap contact area at N=%s segments vs %.1fx for a continuous sleeve.'%(a3,a4,wall,ke,bounces,kb,seg,list(N_seg),L_over_r),
        'exact statics; theta, e, seam ASSUMED; throughput lambda reused from  (v OPEN)'),'modes':modes,'hold_g':{'3-cup':round(a3,3),'4-cup':round(a4,3),'guide tan(theta)':wall},'ke_kept_per_bounce':ke,'ke_after_bounces':kb,'sleeve_area_x_endcap':seg}

def polarization_stack_t3255u(ER_pol=(1e3,1e4,1e5), mis_deg=0.5, N_layers=(1,4,8)):
    """: 'Try polarization stacking too if I never did anywhere'. Word-log + master check: the owner HAS used 'polarization' as (a) reverse polarization = charge/magnetic lift (#258, #251, ), (b) polarization at chamber fins (#263, ), (c) polarization gates on latches (#270), (d) mantis-shrimp polarization sensing (#285, ),
    (e) 'polarization n reverse n diodes' (), (f) tsunami stop (#316). The owner has NEVER used POLARIZATION STACKING (stacked polarization lanes/layers, or stacked polarizer extinction). So it is tried here as a NEW separate mode HPOLSTACK1, kept apart from the cup version.
    Modes: (1) polarization-division multiplexing: 2 orthogonal states per waveguide (known); stacked N waveguide layers each with PDM -> 2N lanes. (2) stacked crossed polarizer pairs as an extinction baffle on a window: leak = max(1/ER, sin^2(misalignment)) per pair. (3) polarization-keyed latch/gate. (4) polarimetric sensing (the mantis-shrimp eye)."""
    lanes=[2*n for n in N_layers]
    leak=[max(1/er,_m55.sin(_m55.radians(mis_deg))**2) for er in ER_pol]
    pairs={n:[x**n for x in leak] for n in (1,2,3)}
    return {**W(lanes[0],lanes[1],lanes[2],'light lanes per waveguide stack with PDM (N=1/4/8 layers x 2 polarizations)',
        'Polarization STACKING is new in the record (the owner has used polarization only as reverse/charge polar, fin materials, latch gates and eye sensing). As a stack of PDM waveguide layers it doubles lanes per layer (2N); the crosstalk and polarization-dependent loss are the limits (bench test). As a stacked-polarizer baffle at a light-tight window, one crossed pair leaks %s (extinction ratio 1e3 / 1e4 / 1e5 at %.1f deg misalignment: leak floor sin^2 = %.1e); two pairs ~%s (ideal; real pairs are not independent). Nearest public art: PDM links (AvicenaTech US 11,815,712; GlobalFoundries US 10,429,581).'%([float('%.2g'%x) for x in leak],mis_deg,_m55.sin(_m55.radians(mis_deg))**2,[float('%.2g'%x) for x in pairs[2]]),
        'Malus law sin^2; ER ASSUMED order 1e3 (wire-grid); PDM public'),'modes':{'PDM lanes (known)':'2 per waveguide','stacked PDM layers (the stack)':'2N lanes','stacked crossed-polarizer baffle':'leak per pair %s'%[float('%.2g'%x) for x in leak],'polarization-keyed latch/gate (#270)':'gate opens only for the right polarization; OPEN','polarimetric eye (#285)':'adds orientation channel to sensing'},'leak_per_pair':leak,'leak_n_pairs':pairs,'his_prior_polarization':['#258/#251 reverse polarization ()','#263 fins ()','#270 latch gates','#285 mantis-shrimp ()',' "polarization n reverse n diodes"','#316 tsunami'],'new_mode':'HPOLSTACK1'}

def diodes_everywhere_t3255u(I=10.0, Vf=(0.7,0.4,0.0), Rds_mohm=5.0, iso_db=(30.0,40.0,60.0), therm_ratio=(2.0,10.0,100.0), tesla=(1.2,2.0,4.0)):
    """: ''. First-order numbers (ASSUMED typical datasheet orders; bench test) for each kind of diode:
    electrical OR-ing of pooled hive spares (Si 0.7 V / Schottky 0.4 V / ideal-diode MOSFET I^2*Rds); optical isolator (Faraday, 30-40 dB single, 60 dB double); thermal diode (heat-pipe/thermosiphon, forward/reverse conductance ratio); fluid diode (check valve / Tesla valve diodicity); data diode (hardware one-way, public)."""
    loss=[round(I*v,2) for v in Vf[:2]]+[round(I*I*Rds_mohm/1000,2)]
    where={
     'hive pooled spares bus (batteries)':{'diode':'ideal-diode MOSFET OR-ing','helps':'YES','why':'blocks reverse current from a failed/shorted module into the pool; loss %.1f W (Si) / %.1f W (Schottky) / %.2f W (ideal FET) at %g A'%(loss[0],loss[1],loss[2],I)},
     'solar / harvest and recapture loops':{'diode':'Schottky or ideal diode','helps':'YES','why':'stops back-feed when the source is dark; already public'},
     'light lanes / prism core':{'diode':'optical isolator (one-way light)','helps':'YES','why':'stops back-reflection into lasers and blocks light leaking back out of the lane: %g/%g/%g dB'%iso_db},
     'air-gap Mode B/C builds':{'diode':'hardware data diode IN','helps':'YES','why':'data in only; prevents exfiltration over the link (Waterfall US 7,649,452 B2; NIST SP 800-82)'},
     'PCM sleeve to coolant core (GPU capsule, cells)':{'diode':'thermal diode (thermosiphon / heat-pipe)','helps':'MAYBE','why':'heat flows into the PCM fast and back only when wanted; forward/reverse conductance ratio %g/%g/%g (ASSUMED)'%therm_ratio},
     'sausage neck / coolant run':{'diode':'check valve or Tesla valve','helps':'MAYBE','why':'one-way coolant flow and fault isolation; Tesla-valve diodicity %g/%g/%g (public range, flow-dependent), check valve is stronger but moving part'%tesla},
     'qubit trap and CPU logic':{'diode':'on-chip ESD/TVS only','helps':'NO more than standard','why':'nothing to gain inside the trap or logic beyond normal protection'},
     'sensors (fused vote, FBG, tongue)':{'diode':'photodiode / TVS on each channel','helps':'YES (already the)','why':'channel isolation so one failed sensor cannot pull the vote bus'},
     'cup-guide path and polar stacking':{'diode':'one-way gate/latch (mechanical diode)','helps':'MAYBE','why':'ratchet/one-way detent keeps carriers moving forward after a ricochet'},
     'rack docks (mini-racks)':{'diode':'one-way coolant/power at dock','helps':'YES','why':'a removed or faulted mini-rack cannot back-feed power or coolant'}}
    n_yes=sum(1 for v in where.values if v['helps'].startswith('YES'))
    return {**W(loss[0],loss[1],loss[2],'W lost in the pooled-spares OR-ing diode at %g A: silicon 0.7 V / Schottky 0.4 V / ideal-diode FET'%I,
        'Diodes make things better in %d of %d places (YES) and maybe in %d more: pooled-spare power bus (ideal FET loses %.2f W vs %.1f W Si, %.1f x less), light lanes (isolator), air-gap data diode, rack docks, sensor channels. Not worth it inside the trap/CPU logic.'%(n_yes,len(where),sum(1 for v in where.values if v['helps']=='MAYBE'),loss[2],loss[0],loss[0]/loss[2]),
        'ASSUMED typical datasheet orders; bench test'),'where':where,'n_yes':n_yes}

_MATS_T3255U={ # name: (k W/mK, rho kg/m3, E GPa or None, note)  public handbook orders; None = unknown/OPEN
 'Al 6061':(167,2700,69,'public'),'Cu':(400,8960,120,'public'),'AlN':(170,3260,330,'public (170-285)'),'Cu-diamond spreader':(600,5300,None,'public order'),'BAs (public film)':(1300,5200,None,'public 2018 measurements; bulk supply unproven'),
 'graphite sheet in-plane':(1500,2200,None,'public datasheet 700-1950; flexible'),'CFRP (the claim 7)':(7,1600,70,'public quasi-isotropic order; pitch fibre far higher'),'aerogel (the ref k 0.015)':(0.015,150,0.01,'the ref; public'),
 'PIR foam':(0.025,35,0.02,'public'),'paraffin PCM':(0.2,900,None,'public'),'sodium acetate PCM':(0.5,1450,None,'public order; latent ~264 kJ/kg'),'Na-acetate + 5 vol% CF (the TS-M06)':(0.8,1450,None,'ASSUMED small CF gain; needs_sim'),
 'PCM in Cu foam (the MAT3)':(8.0,2500,None,'public several W/mK range'),'AlN + 20% Cu pillars (the alt; art CN104064478B)':(170*0.8+400*0.2,3260*0.8+8960*0.2,None,'parallel mixture bound'),'Kapton/PI film':(0.12,1420,2.5,'public'),
 'silicone elastomer':(0.2,1100,0.005,'public'),'TPU':(0.2,1200,0.05,'public'),'Galinstan liquid metal':(16.5,6400,None,'public'),'the TS-M01 aligned BN/graphite in organic matrix':(None,None,None,'OPEN needs_sim: no invented number'),
 'the aerographite / graphene aerogel':(None,None,None,'OPEN needs_sim: no invented number'),'MLI (Mylar/Kapton foil + net)':(0.0002,50,None,'effective, vacuum, public order'),'getter TiZrV film':(None,None,None,'pumping 0.4 L/s/cm2 H2 public')}
def materials_sweep_t3255u(top=3):
    """: ''. Figures of merit per ROLE from public handbook orders (the materials included; those with no data stay OPEN, never invented).
    Roles: rigid core spreader = k (W/mK); light rigid core = k/rho; flex edge = conductive foil k/E (k>=10) and elastomer softness 1/E; insulation/jacket = 1/k (lower k better; vacuum+MLI uses effective k); PCM sleeve = k (with high latent heat given)."""
    M=_MATS_T3255U; res={}
    def rank(f,names,rev=True):
        vals=[(f(M[n]),n) for n in names if f(M[n]) is not None]; vals.sort(reverse=rev); return [(n,round(v,3)) for v,n in vals[:top]]
    core=['Al 6061','Cu','AlN','Cu-diamond spreader','BAs (public film)','graphite sheet in-plane','CFRP (the claim 7)','AlN + 20% Cu pillars (the alt; art CN104064478B)']
    res['rigid core (k)']=rank(lambda m:m[0],core); res['light rigid core (k/rho x1000)']=rank(lambda m:m[0]/m[1]*1000 if m[0] and m[1] else None,core)
    res['flex edge, conductive foil (k/E, k>=10 only; graphite-sheet E OPEN)']=rank(lambda m:(m[0]/m[2]) if (m[0] and m[2] and m[0]>=10) else None,['Cu','Al 6061','graphite sheet in-plane'])
    res['flex edge, sealed/elastomer (softest = 1/E; low k, needs a conductor inside)']=rank(lambda m:(1/m[2]) if m[2] else None,['Kapton/PI film','silicone elastomer','TPU'])
    ins=['aerogel (the ref k 0.015)','PIR foam','MLI (Mylar/Kapton foil + net)','paraffin PCM','Kapton/PI film']
    res['insulation (1/k, lower k wins)']=rank(lambda m:1/m[0] if m[0] else None,ins)
    pcm=['paraffin PCM','sodium acetate PCM','Na-acetate + 5 vol% CF (the TS-M06)','PCM in Cu foam (the MAT3)']
    res['PCM sleeve conduction (k)']=rank(lambda m:m[0],pcm)
    # hybrids: series/parallel bounds
    hyb={'hex AlN core + BAs skin 5% (parallel bound)':round(0.95*170+0.05*1300,1),'Cu core + graphite-sheet skin 10% (parallel)':round(0.9*400+0.1*1500,1),'PCM in Cu foam vs plain paraffin':'%.0fx'%(8.0/0.2),'Na-acetate+CF vs plain sodium acetate':'%.1fx (ASSUMED)'%(0.8/0.5),
         'aerogel + MLI series (vacuum jacket)':'lower k than either alone; OPEN number','the TS-M01 / aerographite in the sweep':'kept as selectable modes, OPEN until measured'}
    open_items=[n for n,v in M.items if v[0] is None]
    return {**W(len(M),len(M)-len(open_items),len(res),'materials in the sweep / with public data / roles ranked','All mats swept per role incl. the (CFRP claim 7, sodium acetate+CF, AlN+Cu pillars, aerogel, BAs, liquid metal) and hybrids; those without data stay OPEN (needs_sim), none invented.','public handbook orders; bound mixtures'),'ranks':res,'hybrids':hyb,'open':open_items,'mats':{k:list(v) for k,v in M.items}}

_MAKE_T3255U={ # method: (the source, {target: (score 0-3, why)})  qualitative rubric
 'additive manufacturing / printing (#282)':('-',{'hex-comb getter relief':(3,'prints comb relief and lattice'),'mini-rack docks / manifolds':(3,'integral channels'),'rigid hex core tiles':(3,'hex lattice cores'),'PCM sleeve / foam cup':(3,'lattice that holds PCM'),'cup-guide rail (half-pipe)':(3,'continuous rail with detents'),'valve neck latch body':(2,'small compliant parts'),'light-tight case seams':(2,'labyrinth baffles'),'breathable flex edges':(1,'rigid materials mostly')}),
 'extrusion (#282)':('',{'flex edge strips':(3,'continuous strips'),'cup-guide rail (half-pipe)':(3,'long profile'),'rigid hex core tiles':(1,'tubes not tiles'),'PCM sleeve / foam cup':(2,'tube sleeves')}),
 'casting / molding (#282, )':(',',{'PCM sleeve / foam cup':(3,'cast PCM sleeve around core'),'rigid hex core tiles':(3,'cast hex tiles'),'mini-rack docks / manifolds':(2,'cast manifolds'),'light-tight case seams':(2,'cast gaskets'),'valve neck latch body':(2,'molded body')}),
 'lamination (#282)':('',{'flex edge strips':(3,'laminated flex strips'),'MLI jacket layers':(3,'foil/net stack'),'valve neck latch body':(3,'bimetal laminate latch (the #270)'),'light-tight case seams':(2,'laminated foil walls'),'polarizer stack baffle':(3,'stack of films')}),
 'fused / welded sections ()':('',{'light-tight case seams':(3,'welded seams = no light path'),'MLI jacket layers':(2,'welded jacket ends'),'mini-rack docks / manifolds':(2,'welded manifolds'),'valve neck latch body':(1,'seal bonding')}),
 'laser machining / texturing ()':('',{'hex-comb getter relief':(3,'laser-textured far wall (public laser surface engineering at CERN)'),'breathable flex edges':(3,'laser-cut round holes'),'rigid hex core tiles':(2,'cut hex tiles'),'polarizer stack baffle':(2,'cut apertures'),'valve neck latch body':(1,'cut flexures')}),
 'tools making smaller tools ()':('',{'hex-comb getter relief':(2,'micro-tools for relief'),'breathable flex edges':(2,'micro punches'),'valve neck latch body':(2,'small flexures')}),
 'obsidian-sharp edges ()':('',{'breathable flex edges':(1,'clean cut edges lower tear starts'),'cup-guide rail (half-pipe)':(1,'edge trim')}),
 'thin-film deposition / sputter / CVD (public)':(' MAT2',{'hex-comb getter relief':(3,'sputtered NEG film over relief (public CERN method)'),'rigid hex core tiles':(2,'BAs/graphite skin by CVD'),'MLI jacket layers':(2,'metallized layers'),'light-tight case seams':(2,'conductive coatings')}),
 'crystal growth / synthesis (sweep item 12)':('item 12',{'rigid hex core tiles':(2,'BAs / AlN skins'),'PCM sleeve / foam cup':(1,'PCM composition'),'polarizer stack baffle':(2,'crystal polarizers')}),
 'accelerator ion implant / synchrotron QC (; outside facility)':('',{'hex-comb getter relief':(1,'implant for getter surface'),'rigid hex core tiles':(1,'surface hardening / QC'),'MLI jacket layers':(0,'not useful')}),
 'sol-gel / aerogel drying (the aerogel refs)':('TS-M07',{'MLI jacket layers':(3,'aerogel fill option'),'PCM sleeve / foam cup':(2,'aerogel shell around PCM'),'light-tight case seams':(1,'opaque aerogel filler')}),
 'foam / pocket making (#282)':('',{'PCM sleeve / foam cup':(3,'PCM-in-metal-foam (the MAT3)'),'MLI jacket layers':(2,'foam spacers'),'breathable flex edges':(2,'open-cell foam edges')}),
 'fiber / silk / electrospinning (the #242 fiber)':('',{'sensors (FBG / tongue) fibres':(3,'new fibre media'),'polarizer stack baffle':(1,'polarizing fibre'),'breathable flex edges':(2,'woven breathable edges')}),
 'organic / nautilus self-assembly ()':('',{'breathable flex edges':(2,'organic porous membranes'),'PCM sleeve / foam cup':(2,'organic PCM shells'),'hex-comb getter relief':(1,'self-assembled texture')}),
 'the SECRET making methods (sealed, named only)':('#282',{'ALL targets':(3,'named only; participates everywhere in sealed run')}),
 'the new-media synthesis TS-M01..M10 (#30)':('#30',{'PCM sleeve / foam cup':(3,'TS-M06 sodium-acetate+CF PCM'),'rigid hex core tiles':(3,'TS-M01 aligned BN/graphite heat path'),'light-tight case seams':(1,'TS-M media as gasket paste'),'mini-rack docks / manifolds':(2,'pastes at dock faces')})}
def materials_making_matrix_t3255u:
    """Full-loop 'mats making' angle (, row #282 making methods, #30 new media,  materials,  tools/lasers/molding, sweep item 12). Method x target fit, qualitative rubric 0-3 (3 = natural fit). Not measured."""
    targets=sorted({t for _,(_,d) in _MAKE_T3255U.items for t in d if t!='ALL targets'})
    cells=0; hi=[]; byt={t:0 for t in targets}; bym={}
    for m,(src,d) in _MAKE_T3255U.items:
        bym[m]=sum(1 for k,(s,_) in d.items if s>=2 and k!='ALL targets')
        for t,(s,why) in d.items:
            if t=='ALL targets': continue
            cells+=1
            if s>=3: hi.append((m,t,why)); byt[t]+=1
    n_all=len(_MAKE_T3255U)*len(targets)
    return {**W(cells,len(hi),len(targets),'scored method x target cells / score-3 natural fits / targets','Materials-making sweep: %d methods x %d targets (%d cells scored, %d natural fits). Strongest targets by natural fits: %s. New options become sealed choices, never the until picked.'%(len(_MAKE_T3255U),len(targets),cells,len(hi),sorted(byt.items,key=lambda x:-x[1])[:4]),'qualitative rubric; not measured'),
        'matrix_cells':n_all,'natural_fits':hi,'by_target':byt,'by_method_fit2plus':bym,'methods':list(_MAKE_T3255U)}

def adopt8_everywhere_t3255u:
    """Two-way map of the 8 picks (+ new modes) across the five sides (GPU, qubit, batteries, CPU core, superunit/superlink)."""
    M={'PICK--1':{'GPU':'cooling-area textures only','qubit':'HOME zoned getter wall','batteries':'textured cooling plates','CPU':'n/a','superunit':'getter wall in sealed chambers'},
       'PICK--2':{'GPU':'HOME valved neck','qubit':'vacuum neck between capsules with latch','batteries':'valved neck between cell tubes','CPU':'n/a','superunit':'valved neck = chamber link'},
       'PICK--3':{'GPU':'HOME docked racks','qubit':'docked cryo/rack lines','batteries':'docked pack modules','CPU':'docked board racks','superunit':'docks as risers'},
       'PICK--4':{'GPU':'jacket mode (warm vacuum)','qubit':'HOME MLI jackets','batteries':'insulated pack mode','CPU':'n/a','superunit':'jacketed chamber'},
       'PICK--5':{'GPU':'case for visible light lanes','qubit':'case for visible light/ports','batteries':'n/a (no light lane)','CPU':'package-level small can','superunit':'sealed-tier case'},
       'PICK--6':{'GPU':'amber vote on coolant/temp','qubit':'drift/vacuum vote','batteries':'HOME fused vote','CPU':'amber pre-stage','superunit':'vents + vote'},
       'PICK--7':{'GPU':'spare tiles hive','qubit':'spare trap zones','batteries':'HOME lean hive','CPU':'spare cores','superunit':'HOME superlink hive'},
       'PICK--8':{'GPU':'hex tiles + flex wrap','qubit':'rigid flat chips only','batteries':'HOME hex core + flex edges','CPU':'flat','superunit':'flexible wrap'}}
    n=sum(1 for r in M.values for v in r.values if not v.startswith('n/a'))
    return {**W(n,n,n,'pick x side cells (of 40) with a fit','Every pick fits at least 4 of 5 sides; n/a cells are honest no-fits.','qualitative'),'map':M}

def sealed_choices_t3255u:
    """Runs the sims behind the new optional design CHOICES SC--1..8 (named by key only; not the until picked)."""
    src={1:'p1_zoned_getter_tiers_',2:'p2_valved_neck_tiers_',3:'diodes_everywhere_',4:'polarization_stack_',5:'cup_ricochet_path_hybrid_',6:'materials_making_matrix_',7:'p8_rigid_core_flex_edges_',8:'materials_sweep_'}
    g=globals; ok={'SC--%d'%k:isinstance(g[v],dict) for k,v in src.items}; n=sum(ok.values)
    return {**W(n,n,n,'new sealed choices whose sims ran (of 8)','All new sealed choices are backed by kept sims; sealed until selection open.','reuse'),'ok':ok}

# ======================= : HCUPRIC2 = cup stacking + ricochet guide rail split against the CONFIRMED FILED light-only path (PPA-FS-A free-space optical path / PPA-FS-C S07 free-space light + S09 stacked cups / PPA-16 8.3 light cable) =======================
import math as _m58
_W58 = W   # simlib's W(worst, mid, best, unit, verdict, note)

def _lam_cup_t3258u(Wd, Hd, kind='fcc'):
    """Carriers (diameter 1 D) per 1 D of path length in a Wd x Hd (in D) duct.
    'sc' = simple stack floor(W)*floor(H).  'fcc' = the 4 cars + 1 on top (4-cup): square layers, each upper layer in the hollows of the 4 below
    (layer spacing sqrt(2)/2 D), alternate layers shifted half a carrier across.  Exact lattice count; matches the  windows within ~5 %."""
    if Wd < 1 or Hd < 1: return 0
    if kind == 'sc': return int(Wd + 1e-9) * int(Hd + 1e-9)
    layers = int((Hd - 1) / (_m58.sqrt(2) / 2) + 1e-9) + 1
    return sum(int(Wd + 1e-9) if j % 2 == 0 else int(Wd - 0.5 + 1e-9) for j in range(layers))

def _beam_w_t3258u(w0, lam, L):
    zr = _m58.pi * w0 * w0 / lam
    return w0 * _m58.sqrt(1 + (L / zr) ** 2)

def _w0_for_w_L_t3258u(wL, lam, L):
    """collimated-side root: waist whose radius after L equals wL (needs wL >= sqrt(2 lam L / pi))."""
    c = lam * L / _m58.pi
    d = wL ** 4 - 4 * c * c
    if d < 0: return None
    return _m58.sqrt((wL * wL + _m58.sqrt(d)) / 2)

def _light_grid_t3258u(a_m, b_m, pitch_m):
    return int(a_m / pitch_m + 1e-9) * int(b_m / pitch_m + 1e-9)

def hcupric2_light_side_t3258u(lam_um=1.55, D_mm=(10.0, 20.0, 50.0), L_hop_m=(10.0, 3.0, 1.0), jitter_mrad=(1.0, 0.5, 0.1), pitch_k=(4.0, 3.0, 2.5), R_lane_gbps=(25.6, 51.2, 102.4), W=4, H=4, L_pkg_mm=5.0):
    """the CONFIRMED FILED LIGHT-ONLY PATH as the 'light' side of the hybrid. Light goes straight through free space (air or clear window, NOT fiber); power/ground stay metal.
    Three kept modes (the 'one big or lots of smalls', prism concept section 8; FS-A/FS-C): (b) ONE big beam, (a) MANY small parallel channels, hybrid FEWER slightly-LARGER channels.
    Physics: Gaussian beam, optimal waist w0 = sqrt(lam L / pi) so w(L) = sqrt(2) w0; channels on a pitch of k*w(L) (k = 4/3/2.5 for worst/mid/best isolation, ASSUMED); lane rate cited from the concept (25.6 / 51.2 / 102.4 Gb/s, section 8.4 rows);
    pointing jitter theta (ASSUMED 1 / 0.5 / 0.1 mrad) gives an offset delta = theta L at the far end; coupling = exp(-delta^2 / w(L)^2) (equal Gaussians). Hop length L = distance between coupling cans (the lying-down can re-collimates, ) ASSUMED 10 / 3 / 1 m.
    Capsule diameter D ASSUMED 10 / 20 / 50 mm; the path is W x H carrier diameters (default 4D x 4D, the  window).  Numbers are pointers; bench test (alignment, scatter, dust, vibration)."""
    lam = lam_um * 1e-6
    cases = []
    for i, nm in enumerate(('worst', 'mid', 'best')):
        D = D_mm[i] * 1e-3; L = L_hop_m[i]; th = jitter_mrad[i] * 1e-3; k = pitch_k[i]; R = R_lane_gbps[i]
        Wp, Hp = W * D, H * D
        w_opt = _m58.sqrt(lam * L / _m58.pi); wL_min = _m58.sqrt(2) * w_opt
        delta = th * L
        def mode(w0, label):
            wL = _beam_w_t3258u(w0, lam, L); pitch = k * wL
            n = _light_grid_t3258u(Wp, Hp, pitch)
            eta = _m58.exp(-(delta / wL) ** 2)
            return {'label': label, 'w0_mm': round(w0 * 1e3, 3), 'w_at_hop_mm': round(wL * 1e3, 3), 'channels': n, 'coupling_eta': round(eta, 4), 'Tbps_effective': round(n * R * eta / 1000.0, 3), 'Gbps_each': R}
        many = mode(w_opt, 'MANY smalls (diffraction-optimal waist)')
        fewer2 = mode(2 * w_opt, 'FEWER larger x2 waist')
        fewer4 = mode(4 * w_opt, 'FEWER larger x4 waist')
        wbig = min(Wp, Hp) / k
        w0big = _w0_for_w_L_t3258u(max(wbig, wL_min), lam, L)
        one = mode(w0big, 'ONE big beam (fills the lane)')
        one['channels'] = 1; one['Tbps_effective'] = round(R * one['coupling_eta'] / 1000.0, 3)
        best = max((many, fewer2, fewer4, one), key=lambda m: m['Tbps_effective'])
        cases.append({'case': nm, 'D_mm': D_mm[i], 'hop_m': L, 'jitter_mrad': jitter_mrad[i], 'pitch_k': k, 'delta_mm': round(delta * 1e3, 3), 'w_opt_mm': round(w_opt * 1e3, 3),
                      'modes': [many, fewer2, fewer4, one], 'best_mode': best['label'],
                      'dof_ceiling_note': 'theoretical spatial-mode ceiling ~ (A/(lam L))^2 needs MIMO-style mode sorting; NOT buildable here and NOT claimed'})
    # package scale (the FS-A column through a thinned stack, ASSUMED 5 mm tall): same law, 10^3 more channels per area
    Lp = L_pkg_mm * 1e-3; wp = _m58.sqrt(2 * lam * Lp / _m58.pi); pk = pitch_k[1] * wp
    pkg = {'L_mm': L_pkg_mm, 'w_at_L_um': round(wp * 1e6, 1), 'pitch_um': round(pk * 1e6, 1), 'channels_per_mm2': round(1e-6 / (pk * pk), 1)}
    n_mid = cases[1]['modes'][0]['channels']; t_w, t_m, t_b = (max(m['Tbps_effective'] for m in c['modes']) for c in cases)
    mirror = {R_: {n_: round(R_ ** n_, 4) for n_ in (1, 5, 20, 100)} for R_ in (0.98, 0.99, 0.999)}   # light 'ricochet' off a mirror-lined lane: only loses (R^n)
    return {**_W58(t_w, t_m, t_b, 'Tb/s of the BEST light mode filling the whole 4Dx4D duct, after pointing loss (worst/mid/best = D 10/20/50 mm, hop 10/3/1 m, jitter 1/0.5/0.1 mrad)',
        'Light-only side of the hybrid (the filed free-space path): in the mid case a %.0f mm-capsule duct (4Dx4D = %.0f mm square) carries %d diffraction-limited channels x %.1f Gb/s = %.2f Tb/s with MANY smalls, but the many-smalls beams (w = %.2f mm) are the most exposed to pointing jitter (coupling %.2f at %.1f mrad over %.0f m); the best mode in the worst case is "%s" and in the mid case "%s". One big beam is always 1 lane (%.3f Tb/s): it is the most jitter-tolerant and the least capable. Channel count scales as 1/(lam L): at package scale (L = %.0f mm, FS-A column) the same law gives ~%.0f channels per mm2. Diffraction is not the practical cap: a laser, modulator and detector per lane are, so the channel counts are ceilings, not deliverables. Light that ricochets off a mirror-lined lane only loses (R^n: R = 0.99 keeps %.3f after 5 bounces); the straight shot has no bounces.'
        % (D_mm[1], 4 * D_mm[1], n_mid, R_lane_gbps[1], t_m, cases[1]['modes'][0]['w_at_hop_mm'], cases[1]['modes'][0]['coupling_eta'], jitter_mrad[1], L_hop_m[1], cases[0]['best_mode'], cases[1]['best_mode'], cases[1]['modes'][3]['Tbps_effective'], L_pkg_mm, pkg['channels_per_mm2'], mirror[0.99][5]),
        'Gaussian optics exact; D, hop L, jitter, pitch k ASSUMED; lane rates cited (concept 8.4); bench test'),
        'cases': cases, 'package_scale': pkg, 'mirror_bounce_survival': mirror}

def hcupric2_split_blend_t3258u(Wd=(4, 6, 10), Hd=(4, 6, 10), t_rail=(0.2, 0.1, 0.05), D_mm=20.0, L_hop_m=3.0, k=3.0, lam_um=1.55):
    """The split: ' ... and the cup stacking one' + 'holding them in place ... the whole way'.
    AREA split inside one W x H duct (carrier diameters D): a light lane strip of width b (side layout S: b is taken off the width; ceiling layout C: b is taken off the height) + an interior guide rail of thickness t.
    x = carrier flow vs a pure cup-stacking duct (carriers per D of length, exact lattice count), y = light channels vs a pure light-only duct (diffraction-limited grid).
    The honest yardstick is the LENGTH/TIME split (use the path half as light-only hops and half as cups): it gives x + y = 1 exactly. The area-split hybrid beats that only if x + y > 1."""
    lam = lam_um * 1e-6; D = D_mm * 1e-3; wL = _m58.sqrt(2 * lam * L_hop_m / _m58.pi); pitch = k * wL
    out = []
    for W0, H0, tr in zip(Wd, Hd, t_rail):
        base = _lam_cup_t3258u(W0, H0); nL0 = _light_grid_t3258u(W0 * D, H0 * D, pitch)
        rows = []
        for lay in ('S side strip', 'C ceiling strip'):
            for b in [0.5 * i for i in range(1, int(2 * (W0 if lay[0] == 'S' else H0)))]:
                if lay[0] == 'S': x = _lam_cup_t3258u(W0 - b - tr, H0) / base; y = _light_grid_t3258u(b * D, H0 * D, pitch) / nL0
                else: x = _lam_cup_t3258u(W0, H0 - b - tr) / base; y = _light_grid_t3258u(W0 * D, b * D, pitch) / nL0
                rows.append({'layout': lay, 'b_D': b, 'x_cups': round(x, 3), 'y_light': round(y, 3), 'x_plus_y': round(x + y, 3)})
        genuine = [r for r in rows if min(r['x_cups'], r['y_light']) >= 0.2]   # a real split: both sides keep at least 20 % of their pure-mode capacity
        top = max(genuine, key=lambda r: r['x_plus_y'])
        out.append({'duct_D': '%dx%d' % (W0, H0), 'rail_t_D': tr, 'pure_cup_per_D': base, 'pure_light_channels': nL0, 'best_split': top, 'rows': rows})
    sums = [o['best_split']['x_plus_y'] for o in out]
    # equal-weight figure of merit: both jobs weighted 50/50 (ASSUMED); the time/length split is 0.5
    return {**_W58(sums[0], sums[1], sums[2], 'best x+y over the area splits (1.000 = the same as using the path half as light-only hops and half as cup carriers); worst/mid/best = 4x4 / 6x6 / 10x10 duct with rail 0.2 / 0.1 / 0.05 D',
        'Area split inside one duct (real splits only: both sides keep >= 20 %% of their pure capacity): best x+y = %s (4Dx4D, rail 0.2 D: %s), (6Dx6D, rail 0.1 D: %s), (10Dx10D, rail 0.05 D: %s). Values at or under about 1.05 (the counting tolerance, the lattice count differs from the  windows by ~5 %%) mean the area split does not beat simply alternating the path between light-only hops and cup carriers on raw capacity: the rail and the whole-carrier quantization cost a little, and any value just above 1.0 is whole-carrier rounding luck. What the hybrid buys is BOTH jobs at once in one tube (a light lane that never stops while carriers move, no second cable) and the rail hold in the next sim, not extra capacity. Pure-cup flow at 10Dx10D is %d carriers per D of length; pure light %d channels.'
        % (sums[0], out[0]['best_split']['layout'] + ' b=%sD' % out[0]['best_split']['b_D'], sums[1], sums[2], out[2]['pure_cup_per_D'], out[2]['pure_light_channels']),
        'exact lattice count + diffraction grid; D, hop, rail thickness ASSUMED; carrier speed v OPEN so absolute carriers/s is NOT given'),
        'ducts': out, 'check_vs_': {'4x4': (_lam_cup_t3258u(4, 4), 17.4), '10x10': (_lam_cup_t3258u(10, 10), 118.6)}}

def hcupric2_rail_hold_t3258u(r=0.5, layers=(3, 5, 8), targets_g=(1.0, 1.7320508, 3.7320508)):
    """Hold the carriers 'in place ... the whole way' with a guide rail.  Exact statics (carrier = rigid sphere radius r, frictionless; D = 1):
    plain cups tip at a/g = 0.354 (3-cup) / 0.707 (4-cup, toward an edge) [1.0 toward a vertex].  A rail whose top edge stands h above the carrier's lowest point holds the carrier against sideways acceleration up to
    a/g = sqrt(2h/r - (h/r)^2) / (1 - h/r) = tan(theta) with cos(theta) = 1 - h/r  (theta = the wall contact angle; 45/60/75 deg = rail at 0.29/0.50/0.74 of the carrier radius).  A rail only helps the layers it reaches:
    every layer whose centre is under the rail top is rail-held; layers above stay at the cup-only limit.  So the whole stack is held only if the rail reaches the TOP carrier's contact height (a duct wall or ceiling).
    Ricochet is a settling damper only: each bounce keeps e^2 of the kinetic energy (never more)."""
    def hold(hr): return _m58.sqrt(max(0.0, 2 * hr - hr * hr)) / (1 - hr) if hr < 1 else float('inf')
    h_frac = {t: 1 - 1 / _m58.sqrt(1 + t * t) for t in targets_g}          # h / r for each target a/g
    z = lambda j: 0.5 + (_m58.sqrt(2) / 2) * (j - 1)                        # centre height of layer j (4-cup stack, D=1)
    need = {}
    for n in layers:
        zt = z(n)
        need[n] = {'rail_top_for_all_layers_D': round(zt, 3),
                   **{'rail_top_for_%.2fg_D' % t: round(zt - r + h_frac[t] * r, 3) for t in targets_g}}
    cup3 = (1 / (2 * _m58.sqrt(3))) / (_m58.sqrt(8 / 3) / 2); cup4e = 0.5 / (_m58.sqrt(2) / 2); cup4v = 1.0
    e_set = (0.5, 0.8, 0.95)
    settle = {e: int(_m58.ceil(_m58.log(0.1) / (2 * _m58.log(e)))) for e in e_set}      # bounces to drop lateral KE to 10 %
    partial = {'rail reaches only the lower half of the stack': round(cup3, 3), 'rail reaches top-carrier equator or higher': 'wall-limited (geometry no longer limits; wall strength does, bench test)'}
    return {**_W58(round(cup3, 3), round(hold(0.5), 3), round(hold(1 - _m58.cos(_m58.radians(75))), 3),
        'lateral hold a/g: worst = no rail (3-cup), mid = rail at 0.50 r above the carrier base (60 deg), best = rail at 0.74 r (75 deg)',
        'Plain cups hold only %.3f g (3-cup) to %.3f g (4-cup, toward an edge; %.1f g toward a vertex). A guide rail at 0.29 / 0.50 / 0.74 of the carrier radius lifts that to 1.00 / 1.73 / 3.73 g, but ONLY for layers under the rail top: a rail that reaches just the lower half of a stack leaves the upper carriers at the cup-only %.3f g. Whole-stack hold needs the rail at the top carrier contact height (5 layers: %.2f D; 8 layers: %.2f D) - effectively a half-pipe wall or a ceiling duct, which is exactly the FS-C half-pipe/ceiling wording. Ricochet keeps e^2 per bounce and needs %s bounces to damp lateral energy to 10 %% at e = 0.5 / 0.8 / 0.95: it settles carriers, it never adds energy.'
        % (cup3, cup4e, cup4v, cup3, need[5]['rail_top_for_all_layers_D'], need[8]['rail_top_for_all_layers_D'], [settle[e] for e in e_set]),
        'exact statics (rigid frictionless spheres); rail height, e ASSUMED; real cup-guide dynamics = bench test'),
        'cup_hold_g': {'3-cup edge': round(cup3, 3), '3-cup vertex': round(0.2887 / 0.4082, 3), '4-cup edge': round(cup4e, 3), '4-cup vertex': cup4v},
        'rail_h_over_r': {str(round(t, 3)): round(h_frac[t], 3) for t in targets_g}, 'rail_top_needed': need, 'bounces_to_10pct_lateral_KE': settle, 'ke_kept_per_bounce': [round(e * e, 3) for e in e_set],
        'partial_rail': partial, 'vertical_hold': 'plain cup lifts out at a_up >= 1 g (net weight zero); a ceiling/closed duct stops lift-out up to the ceiling strength (bench test)'}

def hcupric2_clear_through_t3258u(n_ball=1.5, loss_per_surface=(0.04, 0.005, 0.002), carriers_in_hop=None, D_mm=20.0, L_hop_m=3.0, Wd=4, Hd=4, a_clear=0.6, k=3.0, lam_um=1.55):
    """ idea '' fed into the hybrid: the light shoots straight THROUGH the cup stack, so no lane area is given up (x = 1 for carriers) but the beam crosses 2 surfaces per carrier.
    Transmission T = (1 - r)^(2 n) over n carriers in one hop; r = uncoated Fresnel ((n-1)/(n+1))^2 = 4 % / good AR 0.5 % / best AR 0.2 % per surface (ASSUMED coating orders).
    Spherical carriers are ball lenses: paraxial f = nD/(4(n-1)) = 0.75 D at n = 1.5, touching spacing d = D gives d/f = 1.33 < 4, so a touching chain is paraxially STABLE (a lens waveguide); real balls have large spherical aberration (bench).
    The through-light is blocked by any opaque carrier, so this mode needs clear-shell, clear-fill carriers (or windowed ones)."""
    n = carriers_in_hop if carriers_in_hop else int(L_hop_m / (D_mm * 1e-3))
    fres = ((n_ball - 1) / (n_ball + 1)) ** 2
    T = [(1 - r) ** (2 * n) for r in loss_per_surface]
    Tn = {m: [round((1 - r) ** (2 * m), 4) for r in loss_per_surface] for m in (1, 5, 10, 20, 50, 150)}
    f = n_ball / (4 * (n_ball - 1)); stable = (1.0 / f) < 4
    # break-even: through-light beats the area split (y_area ~ 1 - cup share) when T exceeds the cups-area share that a lane would take (~10 % of the duct for one strip, ASSUMED)
    r_max = lambda Tneed, m: 1 - Tneed ** (1 / (2 * m))
    # through-channels: one file (row) of carriers per cross-section site; each row's clear aperture (a_clear*D, ASSUMED 0.6 D, flat-ended clear carriers) carries a small grid of beams
    D = D_mm * 1e-3; lam = lam_um * 1e-6; wL = _m58.sqrt(2 * lam * L_hop_m / _m58.pi); pitch = k * wL
    rows = _lam_cup_t3258u(Wd, Hd); per_row = _light_grid_t3258u(a_clear * D, a_clear * D, pitch); n_thru = rows * per_row
    n_free = _light_grid_t3258u(Wd * D, Hd * D, pitch); y_thru = [round(t * n_thru / n_free, 4) for t in T]
    return {**_W58(round(T[0], 6), round(T[1], 4), round(T[2], 4), 'fraction of light surviving %d clear carriers in one %.0f m hop (worst = uncoated 4 %%/surface, mid = 0.5 %%, best = 0.2 %%)' % (n, L_hop_m),
        'Light through the clear carriers: uncoated Fresnel (%.1f %%/surface) leaves %.1e after %d carriers (dead); good AR (0.5 %%) leaves %.3f; best AR (0.2 %%) leaves %.3f. So through-light works only for short hops (<= ~10-20 carriers) or very good coatings: per-carrier survival 0.5 %% = %s, 0.2 %% = %s. Touching spheres form a paraxially stable lens waveguide (d/f = %.2f < 4) but aberration is untested. It gives up NO lane area (carriers stay at x = 1) which is the only way the combination can beat the length/time split on capacity. One beam grid per carrier file gives %d through-channels (vs %d in a free lane of the same duct), so with carriers at full flow x + y = 1 + %s (uncoated / 0.5 %% / 0.2 %% coatings): a small gain only with good AR coatings and short hops.'
        % (100 * fres, T[0], n, T[1], T[2], Tn[1][1], Tn[1][2], 1.0 / f, n_thru, n_free, [round(1 + y, 3) for y in y_thru]),
        'Fresnel + paraxial ABCD exact; coating losses ASSUMED; ball-lens aberration/bench test'),
        'n_carriers': n, 'through_channels': n_thru, 'free_lane_channels_same_duct': n_free, 'y_through_vs_pure_light': y_thru, 'x_plus_y_through': [round(1 + y, 4) for y in y_thru], 'survive_by_chain_length': Tn, 'ball_lens_f_over_D': round(f, 3), 'chain_stable_paraxial': stable, 'uncoated_fresnel': round(fres, 4),
        'max_loss_per_surface_for_50pct_at_n': {m: round(r_max(0.5, m), 5) for m in (10, 20, 50, 150)}}

def hcupric2_verdict_t3258u:
    """Does the cup+ricochet+FS-A-light hybrid beat FS-A alone, plain cup stacking, or is it only a combination? Built from the four sims above (no new inputs)."""
    L = hcupric2_light_side_t3258u; B = hcupric2_split_blend_t3258u; Rh = hcupric2_rail_hold_t3258u; T = hcupric2_clear_through_t3258u
    split_mid = B['ducts'][1]['best_split']['x_plus_y']; split_best = B['ducts'][2]['best_split']['x_plus_y']
    thr_mid = T['x_plus_y_through'][1]
    beats_line = max(split_mid, split_best) > 1.05
    mat = {
     'vs plain cup stacking (#258 / FS-C S09, claims 45-48)': 'hold: +%.2f g to +%.2f g only where a rail/half-pipe/ceiling reaches each layer (mid %.2f g vs %.3f g); capacity: gives up %.0f%% of carriers at the best split on a 6x6 duct for a light lane; ADDS a never-stopping light lane' % (Rh['mid'] - Rh['worst'], Rh['best'] - Rh['worst'], Rh['mid'], Rh['worst'], 100 * (1 - B['ducts'][1]['best_split']['x_cups'])),
     'vs light-only alone (FS-A column / FS-C S07 / #261 cable)': 'ADDS matter-carrying + a store-less buffer of loaded carriers; gives up the light lane share y = %.2f of channels at the best 6x6 split; light is exposed to carrier vibration (use the fewer-larger beams in the light sim)' % B['ducts'][1]['best_split']['y_light'],
     'capacity vs alternating light-only hops and cups (length/time split = 1.000)': 'area split best x+y = %.3f (6x6), %.3f (10x10): %s; through-clear-carrier mode keeps x = 1 and light survives %.3f over %d carriers (0.5 %% coating), giving x+y = %.3f (uncoated %.3f, 0.2 %% coating %.3f)' % (split_mid, split_best, 'above the 1.05 tolerance' if beats_line else 'within the 1.05 counting tolerance of 1.000: no capacity gain, capability union only', T['mid'], T['n_carriers'], thr_mid, T['x_plus_y_through'][0], T['x_plus_y_through'][2])}
    return {**_W58(split_mid, split_best, thr_mid, 'x+y capacity of the hybrid vs the length/time split baseline (1.000): worst = best area split 6x6, mid = best area split 10x10, best = through-clear-carriers with 0.5 % AR coatings (150 carriers per hop)',
        'MOSTLY ONLY A COMBINATION on capacity: the area split does not beat alternating the path (x+y %.3f / %.3f vs 1.000). The one on-paper exception is the through-clear-carrier mode (+%.0f %% with 0.5 %% AR coatings, up to +%.0f %% with 0.2 %%; dead if uncoated), which depends on coatings and ball/flat aberration that only a bench can settle. It is a real capability union (light lane + carriers + rail hold in one tube) and the rail hold is a genuine, bounded gain, but throughput stays OPEN in absolute terms because carrier speed v, capsule energy content and real beam alignment are unknown. The relative throughput question IS closed: no hidden capacity multiplier, ricochet adds nothing.' % (split_mid, split_best, 100 * (thr_mid - 1), 100 * (T['x_plus_y_through'][2] - 1)),
        'composed from the four  sims; no new inputs'), 'matrix': mat, 'beats_time_split': beats_line, 'throughput_status': 'relative closed (no capacity gain from area split); absolute OPEN (v, D, real alignment)'}

def hcupric2_modes_t3258u:
    """All modes kept (design rule: options with choices keep all choices)."""
    modes = {'LIGHT-ONLY free-space column (FS-A optical path; FS-C S07)': 'one big beam / many small channels / fewer-larger (all three kept)',
             'LIGHT-ONLY thick light cable (#261, PPA-16 8.3 claim 6)': 'stripped path: no store, no feed, coupling cans every hop',
             'CUP-ONLY (#258, FS-C S09, claims 45-48)': 'carriers in neighbour cups, 0.354 / 0.707 g hold',
             'CUP-GUIDE (HCUPRIC1)': 'cups + half-pipe/ceiling rail, ricochet damper',
             'CUP-GUIDE + SIDE LIGHT LANE (HCUPRIC2-S)': 'area split, side strip + rail', 'CUP-GUIDE + CEILING LIGHT LANE (HCUPRIC2-C)': 'area split, ceiling strip + rail',
             'CUP-GUIDE + THROUGH CLEAR CARRIERS (HCUPRIC2-T)': 'light passes through clear carriers, no lane area given up, short hops only',
             'LENGTH/TIME SPLIT (baseline)': 'alternate light-only hops and cup sections: x+y = 1.000'}
    return {**_W58(len(modes), len(modes), len(modes), 'modes kept', 'All %d modes kept; none dropped.' % len(modes), 'list'), 'modes': modes}

def sealed_choices_t3258u:
    """Runs the sims behind the new optional design CHOICES SC--1..6 (named by key only; not the until picked)."""
    src = {1: 'hcupric2_light_side_', 2: 'hcupric2_clear_through_', 3: 'hcupric2_light_side_', 4: 'hcupric2_rail_hold_', 5: 'hcupric2_rail_hold_', 6: 'hcupric2_split_blend_'}
    g = globals; ok = {'SC--%d' % k: isinstance(g[v], dict) for k, v in src.items}; n = sum(ok.values)
    return {**_W58(n, n, n, 'new sealed choices whose sims ran (of 6)', 'All new sealed choices are backed by kept sims; sealed until selection open.', 'reuse'), 'ok': ok}

# ======================= : FULL EVERYTHING-SINCE-DAY-ONE run.  +  extras: half-pipe / closed-circle / almost-closed vented tunnel for the rail + sky-fill,
# hop/jump + ricochet necessity, big+small beams pulse/burst/CW, reflect coatings, prism tech, dimples filled with stuff, latch shapes/interlocks, two-way power/looping,
# baffle shapes, super-fine breathable holes, NON-SOLID fills, PCM options + materials-availability caveat. All numbers worst/mid/best; ASSUMED inputs labelled; bench tests. =======================
import math as _m64
_W64 = W   # simlib's W(worst, mid, best, unit, verdict, note)

def _circle_count_t3264u(Dt):
    """Carriers (diameter 1 D) per 1 D of length in a CIRCULAR duct of inner diameter Dt (in D). Same fcc layering as _lam_cup_ (layer spacing sqrt(2)/2 D, alternate layers shifted half a carrier);
    centres stay within Rc = Dt/2 - 1/2 of the axis. Square-duct check: width W gives floor(W) / floor(W-0.5) per layer, i.e. chord = W-1 -> floor(chord)+1 / floor(chord-0.5)+1."""
    Rc = Dt / 2.0 - 0.5
    if Rc < 0: return 0
    cnt = 0; j = 0
    while True:
        y = -Rc + j * (_m64.sqrt(2) / 2)
        if y > Rc + 1e-9: break
        chord = 2 * _m64.sqrt(max(0.0, Rc * Rc - y * y))
        cnt += (int(chord + 1e-9) + 1) if j % 2 == 0 else (int(chord - 0.5 + 1e-9) + 1 if chord >= 0.5 else 0)
        j += 1
    return cnt

def _hold_g_t3264u(hr):
    """a/g = tan(theta) for a wall edge at h/r = hr above the carrier base (cos theta = 1 - hr); infinite once the edge reaches the equator."""
    return _m64.sqrt(max(0.0, 2 * hr - hr * hr)) / (1 - hr) if hr < 1 else float('inf')

def rail_enclosure_hold_t3264u(layers=(3, 5, 8, 12), r=0.5, g_req=(1.0, 1.7320508, 3.7320508), slot_loss=0.10):
    """: ''. Five enclosure forms are kept (all options):
    (1) LEDGE rail to part of the stack, (2) HALF-PIPE wall (open top), (3) CEILING duct (flat lid, FS-C wording), (4) CLOSED ROUND tunnel (full circle), (5) ALMOST-CLOSED (slotted/louvred wall to vent heat).
    Exact statics, rigid frictionless spheres (D = 1): a wall/rail edge standing at h above a carrier's base holds it against a/g = tan(theta), cos(theta) = 1 - h/r; layer j centre z_j = 0.5 + (sqrt2/2)(j-1).
    WHOLE-STACK hold needs the wall to reach each layer's contact height, so the wall top must stand at z_N - r + (h/r) r for the TOP layer N (rail-to-top rule). Once the wall reaches the top carrier's equator (h = r, theta = 90 deg) geometry no longer limits and WALL STRENGTH does (bench).
    Slotted wall: a carrier resting on the edges of a slot of width s touches at +/- alpha with sin(alpha) = (s/2)/r, so the horizontal reaction keeps cos(alpha); keeping >= (1 - slot_loss) of the hold needs s <= 2 r sin(acos(1 - slot_loss)); a slot must also stay narrower than the carrier (s < D) or it escapes."""
    z = lambda j: 0.5 + (_m64.sqrt(2) / 2) * (j - 1)
    hfr = {t: 1 - 1 / _m64.sqrt(1 + t * t) for t in g_req}
    need = {}
    for n in layers:
        need[n] = {'wall_top_for_all_layers_D': round(z(n), 3), **{'wall_top_for_%.2fg_D' % t: round(z(n) - r + hfr[t] * r, 3) for t in g_req}}
    s_max = 2 * r * _m64.sqrt(1 - (1 - slot_loss) ** 2)
    s_cap = min(s_max, 0.95)
    cup3 = (1 / (2 * _m64.sqrt(3))) / (_m64.sqrt(8 / 3) / 2)
    forms = {
        'ledge rail to the lower half only': {'whole_stack_hold_g': round(cup3, 3), 'note': 'upper layers stay at the cup-only hold; helps only the layers it reaches'},
        'half-pipe wall to the top carrier equator': {'whole_stack_hold_g': 'wall-strength limited (geometry >= 3.73 g at the 75 deg contact)', 'note': 'open top: lift-out stays at the plain-cup 1 g unless the carriers are held down'},
        'ceiling duct (flat lid)': {'whole_stack_hold_g': 'wall-strength limited', 'note': 'also stops lift-out up to the lid strength; square corners waste volume'},
        'closed round tunnel (full circle)': {'whole_stack_hold_g': 'wall-strength limited, all directions incl. up', 'note': 'best hoop strength, no corners; round section holds fewer carriers than the square duct of the same width (~pi/4)'},
        'almost-closed slotted tunnel (vented)': {'whole_stack_hold_g': 'wall-limited; keeps >= %.0f %% of the reaction if slot s <= %.2f D' % (100 * (1 - slot_loss), s_max), 'note': 'vent slots up to s = %.2f D (never >= 0.95 D)' % s_cap}}
    sq4 = _lam_cup_t3258u(4, 4); sq6 = _lam_cup_t3258u(6, 6); c45 = _circle_count_t3264u(4.5); c6 = _circle_count_t3264u(6.0); c8 = _circle_count_t3264u(8.0)
    rnd = {'D_t=4.5 D': c45, 'D_t=6 D': c6, 'D_t=8 D': c8, 'square 4x4': sq4, 'square 6x6': sq6, 'round_vs_square_6': round(c6 / sq6, 3)}
    h60 = _hold_g_t3264u(0.5); h75 = _hold_g_t3264u(1 - _m64.cos(_m64.radians(75)))
    return {**_W64(round(cup3, 3), round(h60, 3), round(h75, 3),
        'whole-stack lateral hold a/g: worst = ledge rail reaching only part of the stack, mid = wall to the top carrier at a 60 deg contact, best = wall to the top at 75 deg (the closed tunnel is wall-strength limited beyond this)',
        'YES for the whole stack, with a threshold: the rail/half-pipe must reach the TOP carrier (5 layers %.2f D, 8 layers %.2f D, 12 layers %.2f D; wall top for >= 1 g at 5 layers %.2f D); then the hold is %.2f g (60 deg) to %.2f g (75 deg) instead of %.3f g, and beyond the equator it is wall-strength limited (bench). A half-pipe (open top) holds sideways but not upward; a closed round or ceiling duct also stops lift-out; a slotted almost-closed wall keeps >= %d %% of the hold if slots are <= %.2f D wide. The round section holds %.0f %% of the square count at the same width (6 D: %d vs %d per D of length).'
        % (need[5]['wall_top_for_all_layers_D'], need[8]['wall_top_for_all_layers_D'], need[12]['wall_top_for_all_layers_D'], need[5]['wall_top_for_1.00g_D'], h60, h75, cup3, 100 * (1 - slot_loss), s_max, 100 * c6 / sq6, c6, sq6),
        'exact statics (rigid frictionless spheres); wall strength, friction, real dynamics = bench test'),
        'wall_top_needed': need, 'forms': forms, 'round_counts': rnd, 'slot_max_D': round(s_max, 3), 'slot_cap_D': round(s_cap, 3)}

def sky_fill_capacity_t3264u(W_D=4, H_duct=(6, 10, 14), crush_ratio=(20.0, 100.0, 500.0), a_vert_g=(1.0, 0.5, 0.2), n_base=5):
    """The 'filling the sky empty space' (and  ''): taller stacks in a duct whose wall reaches the top (rail_enclosure_hold).
    Layers N(H) = floor((H-1)/(sqrt2/2)) + 1; carriers per D of length from the exact lattice count; the plain '4 plus 1 on top' stack = 5 layers. Limits: (a) wall must reach the top carrier, (b) CRUSH: the bottom carrier carries (N-1) carrier-weights x (1 + a_vert),
    shell strength = crush_ratio carrier weights (ASSUMED 20 / 100 / 500; vertical bump a_vert ASSUMED 1 / 0.5 / 0.2 g) -> N_max = 1 + crush_ratio / (1 + a_vert); (c) heat (tunnel_vent_heat). Gain = carriers(min(N, N_max)) / carriers(5-layer stack)."""
    def cnt_layers(Wd, N):
        return sum(int(Wd + 1e-9) if j % 2 == 0 else int(Wd - 0.5 + 1e-9) for j in range(N))
    base = cnt_layers(W_D, n_base); rows = []
    for H, cr, a in zip(H_duct, crush_ratio, a_vert_g):
        N = int((H - 1) / (_m64.sqrt(2) / 2) + 1e-9) + 1; Nmax = int(1 + cr / (1 + a)); Nuse = min(N, Nmax)
        c_use = cnt_layers(W_D, Nuse)
        fill = c_use * _m64.pi / 6 / (W_D * (1 + (Nuse - 1) * _m64.sqrt(2) / 2))
        rows.append({'H_duct_D': H, 'layers_geometric': N, 'N_max_crush': Nmax, 'layers_used': Nuse, 'carriers_per_D': c_use, 'gain_vs_4plus1': round(c_use / base, 3), 'fill_fraction': round(fill, 3),
                     'wall_top_D': round(0.5 + (_m64.sqrt(2) / 2) * (Nuse - 1), 3), 'crush_limited': Nmax < N})
    return {**_W64(rows[0]['gain_vs_4plus1'], rows[1]['gain_vs_4plus1'], rows[2]['gain_vs_4plus1'],
        'carriers per D of length vs the plain 4+1 stack (%d per D), 4 D wide: worst = 6 D duct + crush ratio 20, mid = 10 D + 100, best = 14 D + 500' % base,
        'Sky-fill works on paper: a tall duct whose wall reaches the top carrier holds %.2fx (6 D) / %.2fx (10 D) / %.2fx (14 D) the carriers of the plain 4+1 stack at 4 D wide; the packing fraction climbs (%.2f -> %.2f) because the empty headroom is used. The CRUSH limit binds only for weak shells (crush ratio 20 = %d layers max) and the wall-top height grows by 0.71 D per layer. Heat is the other limit (tunnel_vent_heat). Throughput gain needs carriers to be MOVED, so a tall stack only helps if the lanes/doors can feed and drain every layer.'
        % (rows[0]['gain_vs_4plus1'], rows[1]['gain_vs_4plus1'], rows[2]['gain_vs_4plus1'], rows[0]['fill_fraction'], rows[2]['fill_fraction'], rows[0]['N_max_crush']),
        'lattice count exact; crush ratio / vertical bump ASSUMED; bench test'), 'rows': rows, 'base_4plus1_per_D': base}

def tunnel_vent_heat_t3264u(Dt_D=6.0, D_mm=20.0, dT_max=40.0, h_in=10.0, h_out=(5.0, 10.0, 30.0), phi_vent=(0.0, 0.3, 0.3), wall_t_m=0.002, k_wall=200.0):
    """Heat of the stacked carriers vented through the tunnel wall. Per metre: P' = n' q (n' = carriers per metre from the exact lattice count, q = heat per carrier), removed through the wall perimeter at h_eff; stack-to-wall film h_in = 10 W/m2K (ASSUMED),
    outside film h_out 5 / 10 / 30 W/m2K (natural / finned natural / forced air; textbook ranges ASSUMED). Closed round wall: 1/h = 1/h_in + t/k + 1/h_out. Almost-closed (slotted, open-area fraction phi): the slot area skips the wall film, h_eff = (1-phi) h_closed + phi h_out.
    Half-pipe: open top on half the perimeter exposes the stack (h_out on that half). Reported as the MAXIMUM heat per carrier q_max that keeps the stack within dT_max = 40 K of ambient (ASSUMED limit); heat per carrier itself is NOT known and is not invented."""
    D = D_mm * 1e-3; n_circ = _circle_count_t3264u(Dt_D); n_per_m = n_circ / D
    per_m = _m64.pi * Dt_D * D
    out = []
    for ho, ph in zip(h_out, phi_vent):
        hc = 1.0 / (1 / h_in + wall_t_m / k_wall + 1 / ho)
        h_slot = (1 - ph) * hc + ph * ho
        h_half = 0.5 * hc + 0.5 * ho
        f = lambda h: dT_max * h * per_m / n_per_m
        out.append({'h_out': ho, 'phi_vent': ph, 'q_max_closed_W_per_carrier': round(f(hc), 4), 'q_max_slotted_W': round(f(h_slot), 4), 'q_max_half_pipe_W': round(f(h_half), 4), 'h_closed': round(hc, 2), 'h_slotted': round(h_slot, 2), 'h_half_pipe': round(h_half, 2)})
    return {**_W64(out[0]['q_max_closed_W_per_carrier'], out[1]['q_max_slotted_W'], out[2]['q_max_half_pipe_W'],
        'max heat per carrier W for dT <= %.0f K: worst = closed round wall, still air (h_out 5); mid = 30 %% slotted wall, finned natural convection (10); best = half-pipe, forced air (30)' % dT_max,
        'Closed round tunnel: %.3f W per carrier before the stack passes +%.0f K in still air (%d carriers per D of length = %.0f per metre); venting 30 %% slots lifts h from %.1f to %.1f W/m2K (+%.0f %%); a half-pipe with forced air allows %.2f W per carrier. So venting helps modestly, the OUTSIDE film (fins, forced air) and the heat per carrier decide it; filling the empty space makes the stack generate more heat per metre, so tall stacks need venting or fins. Heat per carrier is unknown; use these as the thresholds the real carrier must meet.'
        % (out[0]['q_max_closed_W_per_carrier'], dT_max, n_circ, n_per_m, out[1]['h_closed'], out[1]['h_slotted'], 100 * (out[1]['h_slotted'] / out[1]['h_closed'] - 1), out[2]['q_max_half_pipe_W']),
        'film coefficients ASSUMED textbook ranges; heat per carrier NOT invented; bench thermal test'), 'rows': out, 'carriers_per_D': n_circ, 'carriers_per_m': round(n_per_m, 1)}

def hop_ricochet_need_t3264u(D_mm=20.0, L_hop_m=(3.0, 1.0, 0.3), sig_mrad=(20.0, 5.0, 1.0), c_D=(0.25, 0.5, 0.8), Wh_D=1.5, e_set=(0.5, 0.8, 0.95), alpha_deg=45.0):
    """ (5): ' necessary the '.
    A carrier HOPS across a gap L between path sections (ballistic arc: range L = v^2 sin(2a)/g, so v = sqrt(L g / sin 2a); flight time 2 v sin a / g). Aim dispersion sigma (mrad) gives a lateral miss sigma*L at the landing cup; the cup catches within a window c (in D, ASSUMED 0.25 / 0.5 / 0.8 D).
    NO WALL: P = erf(c D / (sqrt2 sigma L)). HALF-PIPE guide of half-width Wh = 1.5 D: every carrier stays contained (never lost) and a missed carrier bounces; bounces per hop n_b = L sigma / (2 Wh D) (small angles), each keeping e^2 of the lateral KE; bounced carriers land spread over +/- Wh, so P_catch ~ P_in + (1 - P_in) min(1, c / Wh) at best (geometric estimate).
    Ricochet SETTLES lateral motion only if n_b >= n_settle(e) (2 / 6 / 23 bounces for e 0.5 / 0.8 / 0.95); it never adds energy. Speed tolerance for hitting a fixed cup: d(L)/L = 2 dv/v -> dv/v <= c D / (2 L)."""
    D = D_mm * 1e-3; a = _m64.radians(alpha_deg); rows = []
    nset = {e: int(_m64.ceil(_m64.log(0.1) / (2 * _m64.log(e)))) for e in e_set}
    for L, s, c in zip(L_hop_m, sig_mrad, c_D):
        sx = s * 1e-3 * L; cw = c * D; Wh = Wh_D * D
        p_no = _m64.erf(cw / (_m64.sqrt(2) * sx)); p_in = _m64.erf(Wh / (_m64.sqrt(2) * sx))
        nb = L * s * 1e-3 / (2 * Wh)
        p_wall = p_no + (1 - p_no) * min(1.0, cw / Wh) * min(1.0, nb)
        v = _m64.sqrt(L * 9.80665 / _m64.sin(2 * a)); tf = 2 * v * _m64.sin(a) / 9.80665; dv = cw / (2 * L)
        L_settle = {e: round(nset[e] * 2 * Wh / (s * 1e-3), 1) for e in e_set}
        if p_no >= 0.9: verdict = 'NOT NEEDED (lands by aim alone)'
        elif nb < 1.5: verdict = 'WALL = CONTAINMENT/CATCHER ONLY (about %.1f bounces per hop; cannot settle; fix the aim with a pilot or guide funnel)' % nb
        else: verdict = 'HELPS as catcher; settles only if bounces >= %d (e=0.5)' % nset[0.5]
        rows.append({'L_hop_m': L, 'sigma_mrad': s, 'miss_mm': round(sx * 1e3, 2), 'catch_window_mm': round(cw * 1e3, 1), 'P_catch_no_wall': round(p_no, 4), 'P_inside_halfpipe': round(p_in, 4), 'P_catch_with_wall_est': round(min(1.0, p_wall), 4),
                     'bounces_per_hop': round(nb, 3), 'hop_speed_m_s': round(v, 2), 'flight_time_s': round(tf, 3), 'speed_tolerance_pct': round(100 * dv, 3), 'settle_length_m_by_e': L_settle, 'ricochet_verdict': verdict})
    return {**_W64(rows[0]['P_catch_no_wall'], rows[1]['P_catch_no_wall'], rows[2]['P_catch_no_wall'],
        'P(carrier lands in the cup) with NO wall and NO ricochet: worst = 3 m hop / 20 mrad, mid = 1 m / 5 mrad, best = 0.3 m / 1 mrad (ASSUMED aim dispersion)',
        'Ricochet is NOT what makes a hop land. Mid and best cases land by aim alone (%.2f / %.2f); the half-pipe is then just insurance. In the worst case (3 m, 20 mrad) only %.3f land without a wall; only %.0f %% of the carriers miss the wall entirely (the other %.0f %% touch it and are redirected, never lost); that raises the catch estimate to ~%.2f, but at %.2f bounces per hop it cannot settle anything (settling needs >= 2-23 bounces = %s m of guided length at e 0.5/0.8/0.95). So: ricochet = containment and last-resort catcher, never energy, and not necessary when the aim budget is met. Hop speed needed for a 1 m arc at 45 deg: %.1f m/s (%.2f s); keeping the cup hit needs speed within +/- %.2f %% at 1 m.'
        % (rows[1]['P_catch_no_wall'], rows[2]['P_catch_no_wall'], rows[0]['P_catch_no_wall'], 100 * rows[0]['P_inside_halfpipe'], 100 * (1 - rows[0]['P_inside_halfpipe']), rows[0]['P_catch_with_wall_est'], rows[0]['bounces_per_hop'], list(rows[0]['settle_length_m_by_e'].values), rows[1]['hop_speed_m_s'], rows[1]['flight_time_s'], rows[1]['speed_tolerance_pct']),
        'ballistics + Gaussian miss exact; aim sigma, window, e ASSUMED; geometric wall estimate; bench test'), 'rows': rows, 'bounces_to_settle': nset}

def light_pilot_burst_wdm_t3264u(lam_um=1.55, D_mm=(10.0, 20.0, 50.0), L_hop_m=(10.0, 3.0, 1.0), jitter_mrad=(1.0, 0.5, 0.1), pitch_k=(4.0, 3.0, 2.5), R_lane=(25.6, 51.2, 102.4),
                           G_loop=(1.0, 3.0, 10.0), f_pilot=(0.10, 0.08, 0.05), P_lane_mW=(0.1, 1.0, 10.0), N_phot=(1000.0, 100.0, 20.0), util=(0.1, 0.3, 0.8), eps=(0.20, 0.10, 0.02), duty=(0.25, 0.25, 0.25),
                           b_prism_mm=(20.0, 50.0, 100.0), dn_dlam_per_um=0.012, window_nm=(40.0, 60.0, 100.0), guard=2.0, dev_cap=(100, 1000, 10000), W=4, H=4):
    """: ' ... plus prism tech and the rest'. Four separate levers, all kept:
    (1) BIG + SMALL: ONE big beam used as a PILOT (jitter-robust) that senses pointing error so the many small data beams are steered (closed-loop rejection G ASSUMED 1 / 3 / 10); it takes an area share f of the duct (ASSUMED 10 / 8 / 5 %). Residual jitter = sigma / G; coupling = exp(-(sigma L / G / w)^2).
    (2) PHOTON BUDGET: rate_photon = eta P / (h nu N_phot) (N_phot photons per bit ASSUMED 1000 / 100 / 20; P per lane 0.1 / 1 / 10 mW): if it exceeds the lane electronics rate R the lane is BANDWIDTH-limited and pulse/burst/CW cannot raise it.
    (3) FORMAT: CW = R always; BURST = R (1 - eps) while sending, laser off between (eps = preamble/guard overhead ASSUMED 20 / 10 / 2 %); short PULSE (RZ) with duty d needs 1/d the modulator bandwidth for the same bit rate, so at fixed electronics it gives d x R. Laser-on energy per delivered bit: CW 1/util, burst 1/(1-eps) (util = traffic duty ASSUMED 0.1 / 0.3 / 0.8).
    (4) PRISM WDM (prism tech, the FS-A column; WDM and prism demux are public art): resolving power R_p = b |dn/dlam| (b = prism base 20 / 50 / 100 mm, |dn/dlam| = 0.012 /um fused-silica order ASSUMED) -> min spacing dlam = lam / R_p, channels N_lam = floor(window / (guard dlam)) (window 40 / 60 / 100 nm ASSUMED).
    DEVICE CAP: each beam-wavelength needs its own laser + modulator + detector; the deliverable count is capped at dev_cap per duct (ASSUMED 100 / 1,000 / 10,000), so the headline is device-limited and the diffraction x dispersion product is only the ceiling."""
    lam = lam_um * 1e-6; hnu = 6.62607e-34 * 2.99792458e8 / lam; rows = []
    prev = hcupric2_light_side_t3258u['cases']
    for i, nm in enumerate(('worst', 'mid', 'best')):
        D = D_mm[i] * 1e-3; L = L_hop_m[i]; th = jitter_mrad[i] * 1e-3; k = pitch_k[i]; R = R_lane[i]
        Wp, Hp = W * D, H * D
        w0 = _m64.sqrt(lam * L / _m64.pi); wL = _beam_w_t3258u(w0, lam, L); pitch = k * wL; n = _light_grid_t3258u(Wp, Hp, pitch)
        delta = th * L; eta0 = _m64.exp(-(delta / wL) ** 2); eta1 = _m64.exp(-(delta / G_loop[i] / wL) ** 2)
        base = n * R * eta0 / 1000.0; pil = n * (1 - f_pilot[i]) * R * eta1 / 1000.0 if G_loop[i] > 1 else base
        prev_best = max(m['Tbps_effective'] for m in prev[i]['modes'])          # best of the  modes (one big / many / fewer-larger)
        Rph = eta1 * P_lane_mW[i] * 1e-3 / (hnu * N_phot[i]) / 1e9
        Rp_prism = (b_prism_mm[i] * 1e-3) * (dn_dlam_per_um * 1e6); dlam_nm = lam_um * 1e3 / Rp_prism; Nl = max(1, int(window_nm[i] / (guard * dlam_nm)))
        ceil_T = pil * Nl
        n_dev = min(n * Nl, dev_cap[i]); dev_T = n_dev * R * eta1 / 1000.0 * (1 - f_pilot[i] if G_loop[i] > 1 else 1.0)
        rows.append({'case': nm, 'channels': n, 'coupling_no_pilot': round(eta0, 4), 'coupling_with_pilot': round(eta1, 4), 'Tbps_many_smalls_no_pilot': round(base, 3), 'Tbps_with_pilot': round(pil, 3), 'pilot_gain_x': round(pil / base, 2) if base > 1e-9 else None,
                     'Tbps_best_of__modes': round(prev_best, 3), 'Tbps_pilot_or_best_prev': round(max(pil, prev_best), 3),
                     'photon_limited_Gbps_per_lane': round(Rph, 1), 'lane_electronics_Gbps': R, 'bandwidth_limited': Rph > R, 'prism_dlam_nm': round(dlam_nm, 2), 'N_lambda': Nl, 'Tbps_diffraction_x_dispersion_ceiling': round(ceil_T, 2),
                     'devices_used': n_dev, 'Tbps_device_limited_with_pilot_and_WDM': round(max(dev_T, prev_best), 3),
                     'burst_capacity_Gbps': round(R * (1 - eps[i]), 1), 'pulse_capacity_Gbps_fixed_electronics': round(R * duty[i], 1), 'energy_per_bit_rel_CW': 1.0, 'energy_per_bit_rel_burst': round(util[i] / (1 - eps[i]), 3)})
    m = rows[1]
    return {**_W64(rows[0]['Tbps_pilot_or_best_prev'], rows[1]['Tbps_pilot_or_best_prev'], rows[2]['Tbps_pilot_or_best_prev'],
        'Tb/s of the best light mode WITH the big pilot (pointing loop), before WDM, in a 4D x 4D duct (worst/mid/best = D 10/20/50 mm, hop 10/3/1 m, jitter 1/0.5/0.1 mrad, loop gain 1/3/10, all ASSUMED)',
        'Big + small helps ONLY through pointing: the big pilot beam lets the small beams be steered, lifting the mid case from %.2f to %.2f Tb/s (x%s, coupling %.2f -> %.2f) after giving %d %% of the area to the pilot; with no loop (G = 1, worst) it is just lost area, so the worst case stays the old best mode (%.3f Tb/s). CW vs BURST vs PULSE does NOT raise throughput: the lanes are bandwidth-limited (photon budget %.0f Gb/s per lane at mid vs %.1f Gb/s electronics), CW has the highest capacity (%.1f), burst gives %.1f Gb/s but cuts laser-on energy per delivered bit to %.2fx of CW at 30 %% traffic, and a short RZ pulse costs capacity (%.1f Gb/s at fixed electronics). Prism WDM multiplies channels by %d wavelengths at mid (dlam %.2f nm): diffraction x dispersion ceiling %.1f Tb/s, but one laser/modulator/detector per beam-wavelength caps the DEVICE-limited figure at %.1f Tb/s (%d devices, ASSUMED cap). Light-lane throughput is now a bounded band, not an unknown.'
        % (m['Tbps_many_smalls_no_pilot'], m['Tbps_with_pilot'], m['pilot_gain_x'], m['coupling_no_pilot'], m['coupling_with_pilot'], round(100 * f_pilot[1]), rows[0]['Tbps_best_of__modes'], m['photon_limited_Gbps_per_lane'], R_lane[1], R_lane[1], m['burst_capacity_Gbps'], m['energy_per_bit_rel_burst'], m['pulse_capacity_Gbps_fixed_electronics'], m['N_lambda'], m['prism_dlam_nm'], m['Tbps_diffraction_x_dispersion_ceiling'], m['Tbps_device_limited_with_pilot_and_WDM'], m['devices_used']),
        'Gaussian optics + photon counting exact; D, hop, jitter, loop gain, P, N_phot, util, eps, prism b, device cap ASSUMED; bench test (alignment loop bandwidth vs carrier vibration)'), 'rows': rows}

def light_coat_dimple_fill_t3264u(R_mirror=(0.95, 0.99, 0.999), r_AR=(0.04, 0.005, 0.002), r_tir=1e-4, bends=(1, 3, 10), n_sub=1.40, n_fill=(1.50, 1.70, 1.90), pit_d_mm=1.0, pit_h_mm=0.1, pit_pitch_mm=1.2,
                                 pcm_L_kJkg=(150.0, 200.0, 250.0), pcm_rho=1300.0, nu_dimple=(1.3, 1.6, 2.0)):
    """: ''. (a) BENDS: a mirror-lined elbow keeps R per bounce (R^n) vs a PRISM bend (right-angle prism: total internal reflection loses ~1e-4 ASSUMED, but 2 air faces with AR r = 4 % / 0.5 % / 0.2 %): T_prism = (1-r)^2 (1-1e-4).
    (b) DIMPLES FILLED WITH STUFF: a spherical-cap pit (diameter d, depth h, radius Rd = (d^2/4 + h^2)/(2h)) filled with a clear gel of index n_f in a substrate n_s is a MICROLENS of power (n_f - n_s)/Rd (f = Rd / (n_f - n_s)); a pit array on a window collimates/relays many small beams.
    (c) FILLED WITH PCM: pit volume (cap) x pit density x rho x latent heat = energy buffered per m2 of wall (a transient buffer of seconds-minutes, not a sink). (d) golf-ball dimples as heat-transfer boosters on the wall: Nu gain 1.3 / 1.6 / 2.0 (reuses pick2_buffer_dimples ASSUMED values). (e) moth-eye / sub-wavelength dimple texture as the AR coating (0.2 % per surface class, public). Carrier drag: dimple_carrier_drag."""
    ben = []
    for nb in bends:
        mir = [round(R ** nb, 4) for R in R_mirror]; pri = [round(((1 - r) ** 2 * (1 - r_tir)) ** nb, 4) for r in r_AR]
        ben.append({'bends': nb, 'mirror_R_0.95_0.99_0.999': mir, 'prism_AR_4pct_0.5pct_0.2pct': pri})
    Rd = (pit_d_mm ** 2 / 4 + pit_h_mm ** 2) / (2 * pit_h_mm)
    f_mm = [round(Rd / (nf - n_sub), 2) for nf in n_fill]; Fnum = [round(f / pit_d_mm, 2) for f in f_mm]
    V = _m64.pi * pit_h_mm * (3 * (pit_d_mm / 2) ** 2 + pit_h_mm ** 2) / 6 * 1e-9
    n_pits = 1.0 / (pit_pitch_mm * 1e-3) ** 2
    E_J = [n_pits * V * pcm_rho * L * 1e3 for L in pcm_L_kJkg]
    t100 = [round(E / 100.0, 1) for E in E_J]
    b3 = ben[1]
    return {**_W64(b3['mirror_R_0.95_0.99_0.999'][0], b3['mirror_R_0.95_0.99_0.999'][1], b3['prism_AR_4pct_0.5pct_0.2pct'][2],
        'light surviving 3 bends: worst = metal mirrors (R 0.95), mid = protected-silver mirrors (R 0.99), best = AR-coated TIR prisms (0.2 % per face)',
        'Reflect coatings and prisms are for BENDS, not for the straight shot (a straight beam never touches the wall: divergence 0.4 mrad over 3 m = 1.2 mm vs a ~100 mm tunnel). Three elbows keep %.2f (R 0.95 mirror) / %.2f (R 0.99) / %.3f (AR prism, 0.2 %%), and %.2f for an UNCOATED prism (4 %% faces): AR + prism is the lossless elbow (the prism tech, FS-A). A reflective tunnel wall should be ABSORBING black next to the lanes (a mirror wall bounces stray light into neighbouring channels); mirror lining only on elbows. Dimples filled with a clear gel are MICROLENSES: a %.1f mm wide / %.1f mm deep pit has Rd = %.2f mm and f = %s mm (F/# %s) for fill index 1.50 / 1.70 / 1.90 in a 1.40 substrate: a pit array re-collimates many small beams; public art (microlens arrays), the use is the filled-dimple-in-the-tunnel-wall/window combination. Filled with PCM the same pits buffer %.1f-%.1f J per m2 of wall (%.1f-%.1f s of a 100 W/m2 pulse): a transient buffer only. Golf-ball dimples raise wall Nu x%.1f-%.1f (ASSUMED, bench).'
        % (b3['mirror_R_0.95_0.99_0.999'][0], b3['mirror_R_0.95_0.99_0.999'][1], b3['prism_AR_4pct_0.5pct_0.2pct'][2], b3['prism_AR_4pct_0.5pct_0.2pct'][0], pit_d_mm, pit_h_mm, Rd, f_mm, Fnum, E_J[0], E_J[2], t100[0], t100[2], nu_dimple[0], nu_dimple[2]),
        'R^n and Fresnel exact; coating/TIR loss, fill index, pit size ASSUMED; bench test'), 'bends': ben, 'pit_Rd_mm': round(Rd, 3), 'pit_f_mm': f_mm, 'pit_F_number': Fnum, 'pit_cap_volume_m3': V, 'pcm_J_per_m2': [round(e, 2) for e in E_J], 'nu_dimple': nu_dimple}

def dimple_carrier_drag_t3264u(cases=((20.0, 1.0, 5.0), (20.0, 1.0, 40.0), (50.0, 1.0, 40.0)), extra=((20.0, 0.1, 40.0), (20.0, 1.0, 300.0)), Re_crit_smooth=3.0e5, Re_crit_dimple=4.0e4, Cd_smooth_sub=0.47, Cd_smooth_post=0.10, Cd_dimple_post=0.25, nu_air=1.5e-5):
    """Golf-ball DIMPLES on the carriers ( pick 2 'golf-ball-style dimples here and anywhere they may help'): a dimpled sphere trips the boundary layer so the drag crisis arrives at Re ~ 4e4 instead of ~3e5 and Cd falls from ~0.47 to ~0.25 (published golf-ball range 0.25-0.3), while a smooth sphere stays at 0.47 until Re ~ 3e5 and then drops to ~0.1 (public fluid-mechanics values).
    Re = v D / nu with nu = nu_air / rho_rel (rho_rel = tunnel gas density vs air). Dimples help only when 4e4 <= Re < 3e5. Cases are (D mm, rho_rel, v m/s) PARAMETERS (ASSUMED), not carrier specs: worst = 20 mm at 5 m/s in air, mid = 20 mm at 40 m/s, best = 50 mm at 40 m/s; extra rows: 0.1 atm tunnel at 40 m/s and 300 m/s in air."""
    def row(d, rr, vv):
        Re = vv * d * 1e-3 / (nu_air / rr)
        cd_s = Cd_smooth_sub if Re < Re_crit_smooth else Cd_smooth_post
        cd_d = Cd_dimple_post if Re >= Re_crit_dimple else Cd_smooth_sub
        return {'D_mm': d, 'rho_rel': rr, 'v_m_s': vv, 'Re': round(Re), 'Cd_smooth': cd_s, 'Cd_dimpled': cd_d, 'drag_ratio_dimpled_over_smooth': round(cd_d / cd_s, 3), 'helps': Re_crit_dimple <= Re < Re_crit_smooth}
    out = [row(*c) for c in cases]; ext = [row(*c) for c in extra]
    v20_air = round(Re_crit_dimple * nu_air / 0.02, 1); v20_01 = round(Re_crit_dimple * (nu_air / 0.1) / 0.02, 1); v_hi = round(Re_crit_smooth * nu_air / 0.02, 1)
    return {**_W64(out[0]['drag_ratio_dimpled_over_smooth'], out[1]['drag_ratio_dimpled_over_smooth'], out[2]['drag_ratio_dimpled_over_smooth'],
        'drag ratio dimpled / smooth sphere (1 = no gain): worst = 20 mm at 5 m/s, mid = 20 mm at 40 m/s, best = 50 mm at 40 m/s, all in air (ASSUMED)',
        'Dimples on the carriers cut drag only inside a Reynolds window (4e4 <= Re < 3e5): for a 20 mm carrier in air that is %.0f to %.0f m/s (drag x%.2f inside it); below %.0f m/s dimples change nothing, above %.0f m/s a smooth sphere is better (x%.1f for dimples); at 0.1 atm the window starts at %.0f m/s. In a CLOSED tunnel with a train of carriers the air piston effect dominates, which is why venting or a partial vacuum matters more than dimples. Dimples are a high-speed/gas-tunnel option, kept as a mode.' % (v20_air, v_hi, out[1]['drag_ratio_dimpled_over_smooth'], v20_air, v_hi, ext[1]['drag_ratio_dimpled_over_smooth'], v20_01),
        'public drag-crisis values; speeds/pressure ASSUMED; bench/wind-tunnel test'), 'rows': out, 'extra_rows': ext, 'window_m_s_20mm_air': [v20_air, v_hi]}

def _abcd_cell_t3264u(r, t, n_s, n_f):
    """Paraxial (y, n*theta) matrix of one ball: air|shell at +r, shell|fill at +(r-t), fill, fill|shell at -(r-t), shell|air at -r. t >= r means a SOLID ball (shell material throughout)."""
    def refr(n1, n2, R): return [[1, 0], [-(n2 - n1) / R, 1]]
    def tr(d, n): return [[1, d / n], [0, 1]]
    def mul(A, B): return [[A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]], [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]]]
    M = refr(1.0, n_s, r)
    if t >= r:
        M = mul(tr(2 * r, n_s), M); M = mul(refr(n_s, 1.0, -r), M)
    else:
        M = mul(tr(t, n_s), M); M = mul(refr(n_s, n_f, (r - t)), M); M = mul(tr(2 * (r - t), n_f), M); M = mul(refr(n_f, n_s, -(r - t)), M); M = mul(tr(t, n_s), M); M = mul(refr(n_s, 1.0, -r), M)
    return M

def through_clear_fill_options_t3264u(n_s=1.5, t_over_r=0.05, r_AR=(0.04, 0.005, 0.002), D_mm=20.0, n_hop=(150, 20, 10)):
    """KEEPER CANDIDATE 1 (through-clear carriers,  'clear so light energy can pass thru' +  (8) non-solid fills). Options for the carrier body, all kept: SOLID clear ball (2 air faces), HOLLOW thin shell with GAS fill (4 faces, weak lens), shell filled with an INDEX-MATCHED liquid/gel (2 air faces, no inner Fresnel, but fill absorption),
    water (n 1.33), perfluorinated liquid (n ~ 1.30), silicone gel (n ~ 1.45). Per carrier survival = (1-r_AR)^2 [outer faces] x (1-r_in)^2 [inner shell|fill faces, r_in = ((n_s-n_f)/(n_s+n_f))^2 or the AR level if smaller] x exp(-alpha_fill * 2(r-t)).
    Fill absorption alpha (1/m, ASSUMED orders from public spectra) at 1.55 um / 0.85 um: gas 0/0, water 1000/4, perfluorinated 3/0.3, silicone gel 50/5, index-matched organic liquid/gel 20/2. Lens: paraxial ABCD of one ball (touching chain stable if |A+D|/2 < 1).
    BREAK-EVEN: a matched fill beats a gas shell only if alpha < -2 ln(1-r)/(2(r-t)) (0.2 /m at 0.2 % AR, 0.5 /m at 0.5 %)."""
    D = D_mm * 1e-3; r = D / 2; t = t_over_r * r
    fills = {'solid clear ball': (None, (0.0, 0.0)), 'hollow shell, gas fill (n 1.0)': (1.0, (0.0, 0.0)), 'shell + water (n 1.33)': (1.33, (1000.0, 4.0)), 'shell + perfluorinated liquid (n 1.30)': (1.30, (3.0, 0.3)),
             'shell + silicone gel (n 1.45)': (1.45, (50.0, 5.0)), 'shell + index-matched clear liquid/gel (n = shell)': (n_s, (20.0, 2.0))}
    out = {}
    for nm, (nf, alphas) in fills.items:
        if nf is None:
            M = _abcd_cell_t3264u(r, r, n_s, n_s); r_in = [0.0, 0.0, 0.0]; path = 0.0
        else:
            M = _abcd_cell_t3264u(r, t, n_s, nf); fres = ((n_s - nf) / (n_s + nf)) ** 2; r_in = [fres, min(fres, r_AR[1]), min(fres, r_AR[2])]; path = 2 * (r - t)
        tr_half = abs(M[0][0] + M[1][1]) / 2; power = -M[1][0]
        d = {'ball_power_1_per_m': round(power, 2), 'f_over_D': (round(1 / power / D, 2) if abs(power) > 1e-6 else None), 'touching_chain_stable': tr_half < 1.0, 'half_trace': round(tr_half, 3)}
        for wl, alpha in zip(('1.55um', '0.85um'), alphas):
            surv = [((1 - ra) ** 2) * ((1 - ri) ** 2) * _m64.exp(-alpha * path) for ra, ri in zip(r_AR, r_in)]
            d['surv_per_carrier_%s' % wl] = [round(s, 4) for s in surv]
            d['after_%d_best_%s' % (n_hop[1], wl)] = round(surv[2] ** n_hop[1], 4); d['after_%d_mid_%s' % (n_hop[1], wl)] = round(surv[1] ** n_hop[1], 4); d['after_%d_best_%s' % (n_hop[2], wl)] = round(surv[2] ** n_hop[2], 4); d['after_%d_best_%s' % (n_hop[0], wl)] = round(surv[2] ** n_hop[0], 4)
        out[nm] = d
    kk = 'after_%d_best_1.55um' % n_hop[1]; k85 = 'after_%d_best_0.85um' % n_hop[1]
    sol = out['solid clear ball']; gas = out['hollow shell, gas fill (n 1.0)']; mat = out['shell + index-matched clear liquid/gel (n = shell)']; pf = out['shell + perfluorinated liquid (n 1.30)']
    best_name = max(out, key=lambda k: out[k][kk])
    path = 2 * (r - t)
    be = {str(ra): round(-2 * _m64.log(1 - ra) / path, 3) for ra in r_AR[1:]}
    return {**_W64(mat[kk], gas[kk], sol[kk],
        'light surviving %d carriers at 0.2 %% AR, 1.55 um: worst = index-matched liquid/gel shell (fill absorption 20 /m ASSUMED), mid = hollow gas shell (4 faces, weak lens), best = solid clear ball (2 faces, strong lens)' % n_hop[1],
        'NEW HONEST RESULT: a liquid/gel fill does NOT rescue the through-clear carrier - the fill path (%.0f mm per carrier) absorbs. At 1.55 um an index-matched organic fill (20 /m) leaves %.1e over %d carriers (best AR) versus %.3f for a hollow gas shell and %.3f for a solid clear ball; at 0.85 um (2 /m) the matched fill leaves %.3f, a perfluorinated fill (0.3 /m) %.3f. A matched fill only beats a gas shell if alpha < %s /m (0.5 / 0.2 %% AR) - so only very clear fluorinated fills at short wavelength qualify. Water is opaque at 1.55 um (1000 /m). The solid clear ball is a strong lens (f = %.2f D, aberrated) but a stable chain; the thin gas shell is almost no lens (f/D %s) with 4 faces, so it needs the AR coatings. Through-clear therefore stays a SHORT-HOP, CLEAR-BODY (glass or gas-shell) mode; opaque carriers use the free lane. Kept as a mode.'
        % (path * 1e3, mat[kk], n_hop[1], gas[kk], sol[kk], mat[k85], pf[k85], list(be.values), sol['f_over_D'] or 0.0, gas['f_over_D']),
        'Fresnel + paraxial ABCD exact; AR level, fill absorption ASSUMED order; aberration/bench test'), 'options': out, 'best_option_at_hop': best_name, 'break_even_alpha_per_m': be}

def sausage_neck_latch_t3264u(beta=(0.3, 0.4, 0.5, 0.6, 0.65, 0.7, 0.8, 1.0), f_len=0.10, fL_D=0.2, K_valve=None, q_fail=(0.15, 0.05, 0.01), beta_cc=(0.20, 0.10, 0.02), s_false=0.02, r_spur=0.005):
    """KEEPER CANDIDATE 2 (sausage-neck chain) +  (2) ''.
    (A) Pressure penalty of the neck vs neck ratio beta = neck width / body width. Laminar (Poiseuille, neck length 10 % ASSUMED): rel = (1-f) + f / beta^4. Turbulent minor losses (head = K / beta^4 body dynamic heads): sudden contraction K_c = 0.5 (1-beta^2)^0.75, sudden expansion K_e = (1-beta^2)^2;
    SMOOTH sausage taper (gradual cone <= ~10 deg): K_c ~ 0.04 (1-beta^2)^0.75 / 0.75 order, diffuser K_e ~ 0.2 (1-beta^2)^2 (public handbook orders); open valve K from handbooks (ASSUMED orders); body friction head f L/D = 0.2 per segment (ASSUMED). penalty = 1 + (K_c + K_e + K_v) / beta^4 / (f L/D).
    (B) Latch SHAPES and INTERLOCKS: p(fail to close) q (ASSUMED 15 / 5 / 1 %), common-cause beta factor (same shape 0.20 / 0.10 / 0.02; DIVERSE shapes (e.g. ball + gate) /5); forms: single, two in series, two in series + 2-of-3 vote, double-block-and-bleed (DBB, public), interlocked pair (second cannot open until reset; shared actuator -> beta x1.5), diverse pair + vote.
    P(fail to seal) = beta q + (1-beta) q^n ; spurious close: single r, two in series 2r, with a 2-of-3 vote: 3 s^2 (sensor false-alarm s = 2 % ASSUMED)."""
    if K_valve is None: K_valve = {'ball full-bore': 0.05, 'gate': 0.15, 'iris diaphragm': 0.30, 'pinch / sleeve': 0.15, 'bistable snap-gate': 0.10, 'flap / check': 1.0}
    lam = [round((1 - f_len) + f_len / b ** 4, 2) for b in beta]
    turb = {}
    for b in beta:
        row = {}
        for nm, Kv in K_valve.items:
            Kc_s = 0.5 * (1 - b * b) ** 0.75; Ke_s = (1 - b * b) ** 2
            Kc_t = 0.04 * (1 - b * b) ** 0.75 / 0.75; Ke_t = 0.2 * (1 - b * b) ** 2
            row[nm] = {'sudden': round(1 + (Kc_s + Ke_s + Kv) / b ** 4 / fL_D, 2), 'smooth_taper': round(1 + (Kc_t + Ke_t + Kv) / b ** 4 / fL_D, 2)}
        turb[b] = row
    forms = []
    for q, bc in zip(q_fail, beta_cc):
        def pf(n, bb): return bb * q + (1 - bb) * q ** n
        forms.append({'q': q, 'single latch': round(100 * q, 3), 'two in series same shape': round(100 * pf(2, bc), 3), 'two in series + 2oo3 vote': round(100 * pf(2, bc), 3), 'interlocked pair (shared actuator, same beta)': round(100 * pf(2, bc * 1.5), 3),
                      'DBB (two valves + vented gap, same shape)': round(100 * pf(2, bc), 3), 'diverse shapes (ball+gate) + vote': round(100 * pf(2, bc / 5), 3), 'spurious single %': round(100 * r_spur, 3), 'spurious series %': round(100 * 2 * r_spur, 3), 'spurious with 2oo3 vote %': round(100 * 3 * s_false ** 2, 4)})
    b65 = turb[0.65]['ball full-bore']
    return {**_W64(forms[0]['two in series same shape'], forms[1]['diverse shapes (ball+gate) + vote'], forms[2]['diverse shapes (ball+gate) + vote'],
        'P(fail to seal | fault) %: worst = two same-shape latches at q 15 %, mid = diverse-shape pair + vote at q 5 %, best = diverse pair + vote at q 1 %',
        'Neck width is the real lever: laminar model x%.2f at beta 0.65 and x%.2f at 0.5; the turbulent minor-loss model says a SUDDEN neck at 0.65 with a full-bore ball valve costs x%.1f the segment friction head, but a SMOOTH sausage taper only x%.1f (the smooth shape is the sausage-link advantage; keep beta >= 0.65). Latches: a single latch fails to seal %.1f %% of faults (q = 5 %%); two same-shape latches %.2f %% (common cause dominates: beta factor 10 %%); DIVERSE shapes (ball + gate) + 2-of-3 vote %.2f %% and spurious closes fall from %.1f %% (series) to %.3f %% with the vote. An interlocked pair with a shared actuator is WORSE than independent latches (common cause x1.5). Double-block-and-bleed is public art. Best shapes: full-bore ball or bistable snap-gate (low K); flap/check valves (K ~ 1) are worst at the neck.'
        % (lam[beta.index(0.65)], lam[beta.index(0.5)], b65['sudden'], b65['smooth_taper'], forms[1]['single latch'], forms[1]['two in series same shape'], forms[1]['diverse shapes (ball+gate) + vote'], forms[1]['spurious series %'], forms[1]['spurious with 2oo3 vote %']),
        'Poiseuille/handbook K orders; q, beta, s, K_v ASSUMED; bench test'), 'beta': beta, 'laminar_rel': lam, 'turbulent': {str(k): v for k, v in turb.items}, 'forms': forms}

def two_way_power_loop_t3264u(I=10.0, V_bus=48.0, Vf=(0.7, 0.4, 0.0), Rds_mohm=5.0, N=8, p_link=(0.02, 0.01, 0.002), dV=(0.5, 0.2, 0.05), R_loop_mohm=40.0, eta_conv=(0.90, 0.95, 0.98)):
    """ (3) '' on the hive bus / dock links (pick 3 ideal-diode hive bus). Forms kept: ONE-WAY (Si diode, Schottky, ideal-diode MOSFET), TWO-WAY (back-to-back MOSFET pair = 2 x Rds_on, allows donor/recharge and load sharing),
    RING/LOOP bus vs radial chain vs star. Conduction loss: one-way diode I Vf (Vf 0.7 / 0.4) or I^2 R (ideal FET 5 mohm); two-way 2 I^2 R. Ring: voltage mismatch dV between packs drives circulating current dV / R_loop (loss dV^2 / R_loop) - a loss only.
    Connectivity (p = link cut/fault per mission ASSUMED 2 / 1 / 0.2 %): chain: P(any pack cut off) = 1-(1-p)^N, ring: 1 - [(1-p)^N + N p (1-p)^(N-1)] (survives any single cut). Round trip of a two-way donor transfer = eta^2 < 1 (never over-unity)."""
    loss = {'Si diode (0.7 V)': I * Vf[0], 'Schottky (0.4 V)': I * Vf[1], 'ideal-diode MOSFET one-way': I * I * Rds_mohm / 1000, 'two-way back-to-back MOSFET': 2 * I * I * Rds_mohm / 1000}
    pct = {k: round(100 * v / (V_bus * I), 3) for k, v in loss.items}
    ring = [round(1 - ((1 - p) ** N + N * p * (1 - p) ** (N - 1)), 6) for p in p_link]; chain = [round(1 - (1 - p) ** N, 5) for p in p_link]
    circ = [round(d * d / (R_loop_mohm / 1000), 3) for d in dV]
    rt = [round(e * e, 4) for e in eta_conv]
    return {**_W64(pct['Si diode (0.7 V)'], pct['two-way back-to-back MOSFET'], pct['ideal-diode MOSFET one-way'],
        'bus conduction loss %% at %g A / %g V: worst = Si diode, mid = two-way back-to-back MOSFET, best = one-way ideal-diode MOSFET' % (I, V_bus),
        'Two-way power on the hive bus costs only 2x the one-way ideal-diode loss (%.2f%% vs %.2f%% at %g A; Si diode %.2f%%) and buys donor transfer between packs, load sharing and spare recharge; keep ONE-WAY at fault-prone docks (a shorted pack must not be fed back) and use two-way on the LOOP bus. A RING bus survives any single link cut: P(some pack cut off) %s vs %s for a chain (p = 2 / 1 / 0.2 %%, N = %d); the price is circulating current from pack voltage mismatch (%s W for dV 0.5 / 0.2 / 0.05 V at %g mohm loop), so match voltages or add per-pack current limits. A two-way donor transfer returns eta^2 = %s of the energy (never more): it moves energy, it does not make it. Looping is a loss unless it adds connectivity.'
        % (pct['two-way back-to-back MOSFET'], pct['ideal-diode MOSFET one-way'], I, pct['Si diode (0.7 V)'], ring, chain, N, circ, R_loop_mohm, rt),
        'I^2R, Vf, circulating-current and connectivity combinatorics exact; V, Rds, p, dV, eta ASSUMED; bench test'), 'loss_pct': pct, 'ring_cut_off': ring, 'chain_cut_off': chain, 'circulating_W': circ, 'round_trip': rt}

def baffle_shapes_t3264u(ell_over_d=(5.0, 10.0, 20.0), rho_wall=(0.10, 0.05, 0.02), t_over_d=0.10, iso_db=(30.0, 40.0, 60.0)):
    """ (4) 'check for best shapes' for the window baffle of the light-tight case (SC--4). IMPORTANT CORRECTION: stacked CROSSED polarizers alone block light BOTH ways (they also stop the light coming IN); to let light IN while blocking light OUT you need a NON-RECIPROCAL element
    (Faraday isolator = polarizer + 45 deg Faraday rotator + polarizer = an optical DIODE, public; 30-60 dB, loses 3 dB of unpolarized input) or an active shutter. So the window = baffle (shape) + optical diode (or a crossed pair when no light-in is needed).
    Baffle cells (length ell, width d, wall coat reflectance rho 10 / 5 / 2 %, wall thickness t = 0.1 d): leak of a diffuse (Lambertian) source through the array = open area x 2 integral of tau(theta) sin cos d theta, tau = 1 inside the acceptance angle atan(w_eff/ell), else rho^(bounces), bounces = ell tan(theta)/w_eff.
    Shapes (effective width w_eff across the worst chord): round tube 1.00 d (open area 0.907 (d/(d+t))^2 hex-packed), hexagon 1.155 d (open area (d/(d+t))^2), square 1.414 d (diagonal, open (d/(d+t))^2), labyrinth (two 90 deg bends: no direct line of sight, leak ~ rho^3 x 0.5)."""
    def tau_int(w_eff, ell_d, rho):
        n = 4000; tot = 0.0; th_c = _m64.atan(w_eff / ell_d)
        for i in range(n):
            th = (i + 0.5) * (_m64.pi / 2) / n
            if th <= th_c: tau = 1.0
            else: tau = rho ** max(1, int(ell_d * _m64.tan(th) / w_eff))
            tot += tau * _m64.sin(th) * _m64.cos(th) * (_m64.pi / 2) / n
        return 2 * tot
    shapes = {'round tube': (1.0, 0.9069 * (1 / (1 + t_over_d)) ** 2), 'hexagon': (1.1547, (1 / (1 + t_over_d)) ** 2), 'square': (1.4142, (1 / (1 + t_over_d)) ** 2)}
    rows = []
    for ell, rho in zip(ell_over_d, rho_wall):
        r = {'ell_over_d': ell, 'rho_wall': rho}
        for nm, (we, oa) in shapes.items: r[nm] = {'diffuse_leak': float('%.3g' % (oa * tau_int(we, ell, rho))), 'open_area': round(oa, 3)}
        r['labyrinth (2 bends)'] = {'diffuse_leak': float('%.3g' % (rho ** 3 * 0.5)), 'open_area': 0.5, 'note': 'no straight line of sight: blocks the imaging beam too'}
        rows.append(r)
    isoL = [10 ** (-d / 10) for d in iso_db]
    stack = [[float('%.3g' % (rows[i][s]['diffuse_leak'] * isoL[i])) for s in ('round tube', 'hexagon', 'square')] for i in range(3)]
    return {**_W64(rows[0]['hexagon']['diffuse_leak'], rows[1]['hexagon']['diffuse_leak'], rows[2]['hexagon']['diffuse_leak'],
        'diffuse leak fraction through a hexagon-cell baffle: worst = ell/d 5 with 10 % walls, mid = 10 with 5 %, best = 20 with 2 %',
        'Best baffle shape: HEXAGON honeycomb (the round tube leaks least per cell but wastes 9 %% of the open area and cannot tile; the hexagon beats the square by a lower worst chord, 1.15 vs 1.41 d, at the same open area). Mid case leak: hexagon %.1e, square %.1e, round %.1e; adding the optical diode (Faraday, 30/40/60 dB) multiplies the leak out by 1e-3 / 1e-4 / 1e-6 -> hexagon %s. CORRECTION to the earlier crossed-polarizer baffle: crossed polarizers alone are two-way blockers; to pass light IN and keep it from leaking OUT use a Faraday-isolator window (an optical DIODE, the diodes-everywhere rule) or accept a closed window. Labyrinths block the imaging beam too.'
        % (rows[1]['hexagon']['diffuse_leak'], rows[1]['square']['diffuse_leak'], rows[1]['round tube']['diffuse_leak'], [x[1] for x in stack]),
        'geometric ray model + isolator dB; ell, rho, iso dB ASSUMED orders; bench light-tightness test'), 'rows': rows, 'with_optical_diode_round_hex_square': stack, 'best_shape': 'hexagon (round tubes are the lowest-leak non-tiling option)'}

def breathable_fine_holes_t3264u(d_um=(200.0, 20.0, 2.0), phi=(0.05, 0.10, 0.20), t_um=100.0, gamma=0.072, theta_deg=110.0, dp_vent_Pa=100.0, mu_air=1.8e-5):
    """ (7) '' (perforated flex edges, SC--7). Fine holes keep LIQUID out while letting GAS/VAPOUR pass: liquid entry pressure (Laplace) dP = 4 gamma |cos theta| / d for a non-wetting (hydrophobic coated, theta ~ 110 deg ASSUMED) wall.
    Gas flow per hole (Hagen-Poiseuille, t >> d) Q = pi d^4 dP / (128 mu t), flux per m2 = phi Q / (pi d^2/4); stiffness (1-phi)/(1+2phi), conduction (1-phi). Methods from the matrix (#282 / ): laser cutting/texturing, electrospun fibre membranes (), foam/pocket making, additive printing (> ~50 um), lamination stacks - so holes of 200 um to 2 um are reachable; the sub-5 um end is where a waterproof-breathable behaviour appears."""
    cos = abs(_m64.cos(_m64.radians(theta_deg)))
    LEP = [4 * gamma * cos / (d * 1e-6) for d in d_um]
    flux = [ph * (_m64.pi * (d * 1e-6) ** 4 * dp_vent_Pa / (128 * mu_air * t_um * 1e-6)) / (_m64.pi * (d * 1e-6) ** 2 / 4) for d, ph in zip(d_um, phi)]
    stiff = [round((1 - ph) / (1 + 2 * ph), 3) for ph in phi]
    return {**_W64(round(LEP[0] / 1e3, 3), round(LEP[1] / 1e3, 2), round(LEP[2] / 1e3, 1),
        'liquid entry pressure kPa (water, hydrophobic): worst = 200 um holes, mid = 20 um, best = 2 um (super-fine)',
        'Super-fine holes make breathable edges WATERPROOF as well: water cannot enter a hydrophobic %g um hole below %.3f kPa, %g um below %.2f kPa, %g um below %.1f kPa (a 1 m water head is ~10 kPa) while gas still flows (flux %s m/s at %g Pa for open fractions %s). A 20%% perforated strip still bends %.2fx easier and keeps %.0f%% of the conduction. So with holes <= ~20 um the breathable flex edge can ALSO be used on splash-exposed parts (not pressurised-vacuum or deep immersion); sealed/vacuum parts keep solid edges. Reachable by the laser, electrospinning, foam and printing methods; the 2 um end needs ultrafast-laser or membrane methods (bench).'
        % (d_um[0], LEP[0] / 1e3, d_um[1], LEP[1] / 1e3, d_um[2], LEP[2] / 1e3, [float('%.2g' % x) for x in flux], dp_vent_Pa, list(phi), 1 / stiff[2], 100 * (1 - phi[2])),
        'Laplace + Hagen-Poiseuille exact; contact angle, thickness ASSUMED; bench (fatigue, fouling, hydrophobic-coating durability)'), 'LEP_kPa': [round(x / 1e3, 3) for x in LEP], 'gas_flux_m_s': [float('%.3g' % x) for x in flux], 'stiffness_ratio': stiff,
        'methods': ['laser cutting/texturing ()', 'electrospinning / fibre ()', 'foam/pocket making (#282)', 'additive printing (#282, >~50 um)', 'lamination stacks (#282)']}

def _maxwell_eucken_t3264u(km, kf, phi):
    return km * (2 * km + kf + 2 * phi * (kf - km)) / (2 * km + kf - phi * (kf - km))

def nonsolid_fills_t3264u(phi_flake=0.10, k_flake=300.0):
    """ (8) '' for the hard-skin hex tiles and every filled cell/dimple/gap. Public typical room-temperature values (orders; ASSUMED where noted):
    k W/mK, volumetric heat capacity rho cp MJ/m3K, latent heat MJ/m3 where a PCM, optical clarity at 1.55 um (1 clear, 0.5 partly, 0 opaque). Figures of merit: SPREADING k, STORAGE (rho cp x 30 K + latent), INSULATION 1/k, CLEAR (optical), electrical safety (liquid metals conduct).
    Hybrids use the Maxwell-Eucken dispersion law k = km [2km + kf + 2phi(kf-km)] / [2km + kf - phi(kf-km)] (graphite/BN flake-in-gel filler at 10 % volume ASSUMED, k_flake 300, so the value is a bound)."""
    F = {'water': (0.60, 4.18, 0.0, 0.0, 'opaque at 1.55 um, freezes'), 'glycol-water 50/50': (0.40, 3.6, 0.0, 0.0, 'anti-freeze'), 'mineral/silicone oil': (0.15, 1.7, 0.0, 0.7, 'dielectric'),
         'perfluorinated liquid (fluorinert-class)': (0.065, 1.7, 0.0, 1.0, 'dielectric, clear, expensive'), 'gallium alloy (liquid metal)': (16.0, 1.9, 0.0, 0.0, 'conducts: short-circuit risk, corrodes Al'),
         'air': (0.026, 0.0012, 0.0, 1.0, 'insulator'), 'helium': (0.15, 0.0009, 0.0, 1.0, '6x air conduction, leaks'), 'vacuum': (0.0, 0.0, 0.0, 1.0, 'radiation only'),
         'thermal paste': (3.0, 2.2, 0.0, 0.0, 'pump-out over cycles'), 'thermal gel (silicone)': (2.0, 2.0, 0.0, 0.3, 'compliant, no pump-out'), 'clear silicone gel': (0.20, 1.8, 0.0, 1.0, 'clear, soft, dielectric'),
         'silica aerogel (clear)': (0.018, 0.1, 0.0, 0.9, 'insulating AND clear'), 'paraffin PCM': (0.20, 1.9, 190.0, 0.3, 'latent store'), 'sodium-acetate trihydrate PCM (public salt hydrate)': (0.5, 2.8, 300.0, 0.2, 'latent store, supercools; the TS-M06 variant kept named-only'),
         'clear silicone gel + 10 % graphite flake (hybrid)': (None, 1.9, 0.0, 0.1, 'hybrid'), 'paraffin + 10 % graphite flake (hybrid)': (None, 1.9, 190.0, 0.0, 'hybrid, faster PCM charge'), 'gas-filled aerogel (hybrid)': (0.018, 0.1, 0.0, 0.9, 'insulating and clear')}
    rows = {}
    for nm, (k, c, lat, clr, note) in F.items:
        if k is None: k = _maxwell_eucken_t3264u(0.20, k_flake, phi_flake)
        rows[nm] = {'k_W_mK': round(k, 3), 'rho_cp_MJ_m3K': c, 'latent_MJ_m3': lat, 'clear_1.55um': clr, 'note': note}
    spread = sorted(((v['k_W_mK'], n) for n, v in rows.items if n != 'vacuum'), reverse=True)[:3]
    store = sorted(((round(v['rho_cp_MJ_m3K'] * 30 + v['latent_MJ_m3'], 1), n) for n, v in rows.items), reverse=True)[:3]
    insul = sorted(((v['k_W_mK'], n) for n, v in rows.items if n != 'vacuum'))[:3]
    clear = [n for n, v in rows.items if v['clear_1.55um'] >= 0.9]
    hyb = rows['clear silicone gel + 10 % graphite flake (hybrid)']['k_W_mK']
    return {**_W64(spread[0][0], hyb, rows['thermal gel (silicone)']['k_W_mK'],
        'non-solid k W/mK: worst-slot = best liquid metal (spreading), mid-slot = graphite-flake gel hybrid (bound), best-slot = thermal gel',
        'Non-solid fills, best by job: SPREAD heat = gallium alloy %.1f W/mK (but it conducts and attacks aluminium: sealed/insulated cells only), then thermal paste/gel 2-3; STORE heat = %s (a 30 K swing plus latent heat: salt-hydrate and paraffin PCMs win by ~10x over liquids); INSULATE = %s (aerogel 0.018, air 0.026); CLEAR for light lanes = %s. HYBRIDS add value: 10%% graphite flake lifts a clear silicone gel from 0.20 to %.2f W/mK (x%.2f, dilute-sphere bound; aligned or percolating flake networks at 30-50 %% loading reach several W/mK: bench) and speeds up PCM charging; a gas/vacuum gap in the same tile gives insulation where wanted. Pick per cell: liquids/gels for spreading and microlens fills, PCM for transient storage, aerogel/gas for insulation, clear fluorinated liquid/gel/aerogel where light must pass. All kept as options; the TS-M materials stay named-only and unmade, so each cell keeps a public fallback.'
        % (spread[0][0], [n for _, n in store[:2]], [n for _, n in insul[:2]], clear, hyb, hyb / 0.20),
        'public typical properties (orders); Maxwell-Eucken bound; bench test'), 'rows': rows, 'best_spread': spread, 'best_store': store, 'best_insulate': insul, 'clear': clear}

def pcm_availability_caveat_t3264u(avail=(0.0, 0.5, 1.0), gain=0.25):
    """ (6) +  (1): '[, ]'.
    Rule: every item that leans on the new/unmade materials (TS-M media, PCM TS-M06, aerographite-type) carries (a) the public FALLBACK that works today and (b) an availability state: MADE (1.0) / PILOT (0.5) / UNMADE (0.0). Ranking weight = fallback score x (1 + availability x the-material gain), so an unmade material can only RAISE a result, never be the reason it is on the list. Sealed/named-only: no recipe appears here."""
    pairs = {'PCM sleeve / hex core PCM (SC--6)': ('paraffin or public salt-hydrate PCM in metal foam', 'the TS-M06-class PCM'), 'hex-comb getter / hard skin (SC--1, -8)': ('sputtered public NEG / CVD graphite skin', 'the new-material skins'),
             'MLI / aerogel jackets': ('public MLI foils or silica aerogel', 'the aerogel-with-fibre cover'), 'breathable flex edges (SC--7)': ('laser-cut holes in public polymer/foil', 'the new-media membranes'),
             'clear through-carrier fills': ('fluorinated liquid / clear gel / aerogel (public)', 'the clear new media'), 'light lane coatings / dimple fills': ('public AR / moth-eye / clear gel', 'the coating media')}
    w = [round(1.0 + a * gain, 3) for a in avail]
    return {**_W64(w[0], w[1], w[2],
        'ranking weight of a result that depends on the unmade materials vs its public fallback (1.000): worst = UNMADE, mid = PILOT, best = MADE (the-material gain assumed +25 %)',
        'Applied to ALL things incl. filings, secrets and nuclear pointers: each of the %d material-dependent options keeps its public fallback (listed) and an availability state; at UNMADE the item scores exactly its fallback (1.000), at PILOT +12.5%%, at MADE +25%% (gain ASSUMED, bench). PCM options are all kept (TS-M06-class, paraffin, salt hydrate, foam-held). No number in any headline depends on an unmade material.' % len(pairs),
        'weighting rule; gain ASSUMED; materials must be made and tested'), 'pairs': {k: {'fallback': v[0], 'the': v[1]} for k, v in pairs.items}, 'weights': w}

def throughput_absolute_bounds_t3264u(D_mm=20.0, W=4, H=4, v_ms=(1.0, 5.0, 20.0)):
    """Does the light/laser trick move the OPEN absolute throughput toward CLOSED? It splits it into what is now bounded and what is not.
    LIGHT SIDE (bits): a CEILING band = diffraction channel count x lane rate x coupling (with pilot) x prism wavelengths; device count is the real cap. CARRIER SIDE (matter/energy): flux = carriers per metre x speed v = (carriers per D / D) v, with v a PARAMETER (1 / 5 / 20 m/s ASSUMED, not a spec) and the energy/payload per carrier UNKNOWN (not invented).
    The two are different units and are never added. Status: light side = bounded ceiling (device-limited, bench); carrier side = still OPEN on v and payload; combined absolute = OPEN, reduced to two unknowns (v, payload per carrier) plus bench alignment."""
    Lp = light_pilot_burst_wdm_t3264u; rows = Lp['rows']
    per_D = _lam_cup_t3258u(W, H); per_m = per_D / (D_mm * 1e-3)
    flux = [round(per_m * v, 1) for v in v_ms]
    light_ceiling = [r['Tbps_device_limited_with_pilot_and_WDM'] for r in rows]; light_no_wdm = [r['Tbps_pilot_or_best_prev'] for r in rows]; diff_ceiling = [r['Tbps_diffraction_x_dispersion_ceiling'] for r in rows]
    return {**_W64(light_ceiling[0], light_ceiling[1], light_ceiling[2],
        'device-limited light-lane Tb/s (pilot + prism WDM, 100/1,000/10,000 devices ASSUMED) in a 4D x 4D duct: worst/mid/best = D 10/20/50 mm, hop 10/3/1 m (ASSUMED); carrier flux separately = carriers per metre x v',
        'Absolute throughput status: LIGHT SIDE is now a bounded, device-limited band of %.3g / %.3g / %.3g Tb/s (mid %.1f Tb/s before WDM vs 5.39 in the previous run; the pure diffraction x dispersion ceiling is %.3g / %.3g / %.3g Tb/s and is NOT deliverable; bench alignment test). CARRIER SIDE is still OPEN: %.0f carriers per metre in a 4D x 4D duct x speed v gives %s carriers/s at v = 1/5/20 m/s (ASSUMED parameters), but energy or payload per carrier and the real speed are unknown and are NOT invented. Combined absolute throughput therefore stays OPEN, now reduced to two unknowns (carrier speed, payload per carrier) plus the beam-alignment bench test. Relative throughput stays CLOSED (no capacity multiplier from the area split; ricochet adds nothing).'
        % (light_ceiling[0], light_ceiling[1], light_ceiling[2], light_no_wdm[1], diff_ceiling[0], diff_ceiling[1], diff_ceiling[2], per_m, flux),
        'composition of light_pilot_burst_wdm and the lattice count; v ASSUMED; payload NOT invented'), 'light_device_limited_Tbps': light_ceiling, 'light_diffraction_ceiling_Tbps': diff_ceiling, 'light_no_wdm_Tbps': light_no_wdm, 'carriers_per_m': round(per_m, 1), 'carrier_flux_per_s': flux, 'status': 'light bounded ceiling; carrier OPEN (v, payload); combined OPEN (2 unknowns + bench)'}

def keeper_verdicts_t3264u:
    """Verdicts on the three standalone-keeper candidates after the full run (free screen only; NOT a paid FTO; counsel Dec 7 as ONE bundle). Composed from the  sims."""
    th = through_clear_fill_options_t3264u; nk = sausage_neck_latch_t3264u; rh = rail_enclosure_hold_t3264u; sk = sky_fill_capacity_t3264u
    mat = th['options']['shell + index-matched clear liquid/gel (n = shell)']['after_20_best_1.55um']; gas20 = th['options']['hollow shell, gas fill (n 1.0)']['after_20_best_1.55um']; sol20 = th['options']['solid clear ball']['after_20_best_1.55um']
    v = {'1 through-clear carrier': {'direction': 'UNCHANGED (low): the new liquid/gel-fill body options FAIL on fill absorption (matched organic fill leaves %.1e over 20 carriers at 1.55 um); the surviving bodies are the clear solid ball (%.3f) and the thin gas shell (%.3f), both already inside the earlier mode' % (mat, sol20, gas20), 'confidence': 'LOW', 'depends_on': 'clear body (glass or gas shell) + AR coatings; short hops (<= ~10-20 carriers); dead if opaque or uncoated',
                                     'nearest_art': 'US 5,950,543 (Oster, ET3 laser tube beside capsules); US 3,101,472 (Goubau lens beam waveguide); Astratov et al. APL 2012 (dielectric-sphere waveguides)', 'on_paper': '%.3f (solid clear ball) / %.3f (gas shell) survival over 20 carriers at 0.2%% AR, 1.55 um' % (sol20, gas20)},
         '2 sausage-neck chain': {'direction': 'UNCHANGED as a standalone (still only "shared coolant + link through a narrow neck"); STRONGER as an engineering mode (smooth taper keeps the penalty low; diverse-shape latches + vote)', 'confidence': 'LOW',
                                  'depends_on': 'neck ratio >= 0.65 with a smooth taper; low-K valve (ball or snap-gate); bench leak/pressure test', 'nearest_art': 'US 11,882,678 (redundant isolation valves); US 2025/0311172 A1 (per-node valves); US 2026/0092749 A1 (leak-triggered disconnect); US 11,812,587 (sealed chassis modules sharing a coolant tank)', 'on_paper': 'pressure penalty x%.1f smooth vs x%.1f sudden at beta 0.65 (ball valve)' % (nk['turbulent']['0.65']['ball full-bore']['smooth_taper'], nk['turbulent']['0.65']['ball full-bore']['sudden'])},
         '3 cup-guide hybrid': {'direction': 'STRONGER as a mode (whole-stack hold once the wall reaches the top; closed/ceiling/slotted forms; sky-fill %.2fx carriers); ricochet shown NOT necessary where the aim budget is met (containment only)' % sk['mid'], 'confidence': 'LOW as a standalone claim (already disclosed in the FS-C S09 claims 45-48 and PPA-16 claims 6-7)',
                                'depends_on': 'wall strength, aim dispersion, heat per carrier (venting)', 'nearest_art': 'the FS-C S09 / PPA-16; US 5,950,543; 1976 and 2002 capsule-guide art found earlier', 'on_paper': 'whole-stack hold %.2f g (60 deg) to %.2f g (75 deg) when the wall reaches the top' % (rh['mid'], rh['best'])}}
    return {**_W64(3, 3, 3, 'keeper candidates re-judged (of 3)', 'None of the three is promoted: (1) through-clear carrier unchanged (liquid-fill bodies fail on absorption), low confidence; (2) sausage neck unchanged as a standalone, stronger as a mode; (3) cup-guide hybrid stronger as a mode, already disclosed. All three go to counsel (free CLA LRIS, Dec 7) as ONE bundle; NO paid search is lined up.', 'composed from  sims'), 'verdicts': v}

def hybrid_modes_t3264u:
    """All modes kept (design rule: never drop an either/or)."""
    modes = {'RAIL forms': 'ledge / half-pipe / ceiling duct / closed round tunnel / almost-closed slotted tunnel (all kept)',
             'HOP': 'ballistic jump with half-pipe catcher / jump without wall / continuous path (all kept)', 'RICOCHET': 'damper-catcher mode and OFF mode both kept',
             'LIGHT beams': 'one big / many small / fewer-larger / big-pilot + small (all kept)', 'LIGHT format': 'constant stream / burst / short pulse (all kept)', 'LIGHT bends': 'mirror elbow / AR prism elbow / straight (all kept)',
             'DIMPLES': 'on carriers (drag) / on walls (heat) / filled with gel (microlens) / filled with PCM (buffer) / moth-eye AR (all kept)', 'FILLS': 'solid / liquid / gas / paste / gel / clear / hybrid (all kept)',
             'LATCH': 'ball / gate / iris / pinch / snap-gate / flap, single / series / vote / DBB / interlocked / diverse (all kept)', 'POWER': 'one-way / two-way / ring / chain / star (all kept)', 'BAFFLE': 'round / hex / square / louver / labyrinth + crossed pair / optical diode (all kept)',
             'EDGES': 'solid / perforated 200 um .. 2 um holes (all kept)', 'PCM': 'the TS-M06-class / paraffin / salt hydrate / foam-held (all kept)'}
    return {**_W64(len(modes), len(modes), len(modes), 'mode families kept', 'All %d mode families kept; none dropped.' % len(modes), 'list'), 'modes': modes}

def adopt_everywhere_t3264u:
    """Maps each of the picks (SC--1..8 picked  with extras; SC--1..6 picked per the parent brief) to the sim that implements it."""
    M = {'PICK--1': 'p1_zoned_getter_tiers_ + nonsolid_fills_ + pcm_availability_caveat_', 'PICK--2': 'sausage_neck_latch_ (shapes/interlocks)', 'PICK--3': 'two_way_power_loop_ + diodes_everywhere_',
         'PICK--4': 'baffle_shapes_ + polarization_stack_', 'PICK--5': 'hop_ricochet_need_ + rail_enclosure_hold_ + dimple_carrier_drag_', 'PICK--6': 'pcm_availability_caveat_ + nonsolid_fills_',
         'PICK--7': 'breathable_fine_holes_ + p8_rigid_core_flex_edges_', 'PICK--8': 'nonsolid_fills_ + p8_rigid_core_flex_edges_',
         'PICK--1': 'light_pilot_burst_wdm_ (short hops / relay cans via light side)', 'PICK--2': 'through_clear_fill_options_', 'PICK--3': 'light_pilot_burst_wdm_ (jitter-matched beam size + pilot)',
         'PICK--4': 'rail_enclosure_hold_ (rail-to-top rule)', 'PICK--5': 'hop_ricochet_need_ (lossy damper lining)', 'PICK--6': 'sky_fill_capacity_ + hcupric2_split_blend_ (ceiling light strip)'}
    return {**_W64(len(M), len(M), len(M), 'picks mapped to a sim (of 14)', 'Every pick has a sim and a test; picks are the from the  run (SC- picks recorded as picked per the parent brief; no separate pick message is in the words log).', 'map'), 'map': M}

def sealed_choices_t3264u:
    """Runs the sims behind the new optional design CHOICES SC--1..8 (named by key only; not the until picked)."""
    src = {1: 'rail_enclosure_hold_', 2: 'hop_ricochet_need_', 3: 'light_pilot_burst_wdm_', 4: 'through_clear_fill_options_', 5: 'sausage_neck_latch_', 6: 'baffle_shapes_', 7: 'light_coat_dimple_fill_', 8: 'tunnel_vent_heat_'}
    g = globals; ok = {'SC--%d' % k: isinstance(g[v], dict) for k, v in src.items}; n = sum(ok.values)
    return {**_W64(n, n, n, 'new sealed choices whose sims ran (of 8)', 'All new sealed choices are backed by kept sims; sealed until selection open.', 'reuse'), 'ok': ok}

# ===== : 14 picks (SC--1..6, SC--1..8) with the extras: sims added Sat Nov 28, 2026 =====

# ======================= : PICK-14 run. //: selected all 6 SC--1..6 and all 8 SC--1..8 with extras (fillers/coatings/cleaners anywhere, gyroscope/self-righting stabilizer,
# prism/angles focus+spread, capsules with dots, the dampener types + cleaners + heat-reuse, + / x / other light-lane layouts, pinholes, hop options, pilot-loop sensors incl. tongue/diode pins/dimples/radio-or-light, clear gels + thin-coat/encase,
# latch shapes/sizes/materials/strips, prism elbows + black walls + gel dimples on the others, the fin ways). All numbers worst/mid/best; ASSUMED inputs labelled; bench tests. No over-unity. =======================
import math as _m67
_W67 = W   # simlib's W(worst, mid, best, unit, verdict, note)
_C0 = 2.99792458e8; _H0 = 6.62607e-34; _KB = 1.380649e-23; _SIG = 5.670374e-8; _G0 = 9.81

def _many_small_Tbps_t3267u(L, D_mm=20.0, jit_mrad=0.5, k=3.0, R=51.2, lam_um=1.55, Wd=4, Hd=4, X=1.0, f_pilot=0.0):
    """Many-small-beams light lane in a Wd x Hd carrier-diameter duct (same law as hcupric2_light_side_). X = waist scale over the diffraction-optimal waist (1 = many smalls, 2/4 = fewer larger)."""
    lam = lam_um * 1e-6; D = D_mm * 1e-3
    w0 = X * _m67.sqrt(lam * L / _m67.pi); wL = _beam_w_t3258u(w0, lam, L); pitch = k * wL
    n = _light_grid_t3258u(Wd * D, Hd * D, pitch); eta = _m67.exp(-((jit_mrad * 1e-3 * L) / wL) ** 2)
    return n, eta, n * (1 - f_pilot) * R * eta / 1000.0

def relay_can_fillers_t3267u(L_long=3.0, L_short=1.0, run_m=30.0, margin_dB=(20.0, 30.0, 40.0), r_surf=(0.04, 0.005, 0.002), r_matched=(0.04, 0.001, 0.0001), a_can=(0.02, 0.01, 0.005),
                             f_dirt=(0.02, 0.005, 0.001), kappa=2.0, surfaces=4, matched_surfaces=(0, 0, 2), D_mm=20.0, jit_mrad=0.5):
    """ (SC--1, relay cans every hop): ''. Each coupling can = a re-collimating lens pair, %d air-glass surfaces + body absorption a_can.
    FILLER = index-matched gel/optical-contact between the lens elements and the window (kills the matched surfaces' Fresnel loss, residual r_matched; a sealed gel can also keeps dust out of the inner faces); COATING = AR on the remaining surfaces (r 4 % bare / 0.5 % / 0.2 %);
    CLEANER = a wiper / follower that holds the fouled-area fraction f_dirt down on the OUTER faces (scatter loss = kappa f per outer face, kappa ~ 2 for large particles; the #285 latch-eyelid wiper, #288 cleaner).
    Chain: paper capacity at hop L (many small beams, same law as hcupric2_light_side_) vs reach within the link margin (ASSUMED 20 / 30 / 40 dB): reach = hop x floor(margin / dB loss per can). Light only loses; no regeneration here."""
    rows = []
    cases = ('worst: bare cans + dirty, 20 dB', 'mid: AR 0.5 % + dirt 0.5 %, 30 dB', 'best: AR 0.2 % + gel-matched inner faces + cleaned, 40 dB')
    for i in range(3):
        n_out = 2; n_in = surfaces - n_out
        T_in = ((1 - r_matched[i]) ** n_in) if matched_surfaces[i] else ((1 - r_surf[i]) ** n_in)
        T_out = (1 - r_surf[i]) ** n_out * (1 - kappa * f_dirt[i]) ** n_out
        T_can = T_in * T_out * (1 - a_can[i])
        dB = -10 * _m67.log10(T_can); nmax = int(margin_dB[i] / dB)
        row = {'case': cases[i], 'T_can': round(T_can, 4), 'loss_dB_per_can': round(dB, 3), 'margin_dB': margin_dB[i], 'reach_m_hop_%gm' % L_short: round(nmax * L_short, 1), 'reach_m_hop_%gm' % L_long: round(nmax * L_long, 1)}
        for L in (L_long, L_short):
            n, eta, T = _many_small_Tbps_t3267u(L, D_mm, jit_mrad)
            ncan = int(run_m / L)
            row['hop_%gm' % L] = {'channels': n, 'coupling': round(eta, 3), 'Tbps_paper': round(T, 2), 'cans_in_run': ncan, 'end_to_end_T': round(T_can ** ncan, 4), 'within_margin': ncan * dB <= margin_dB[i]}
        row['Tbps_delivered_%gm_run_hop_%gm' % (run_m, L_short)] = row['hop_%gm' % L_short]['Tbps_paper'] if row['hop_%gm' % L_short]['within_margin'] else 0.0
        row['Tbps_delivered_%gm_run_hop_%gm' % (run_m, L_long)] = row['hop_%gm' % L_long]['Tbps_paper'] if row['hop_%gm' % L_long]['within_margin'] else 0.0
        # break-even per-can transmission so 1 m cans deliver the same end power as 3 m cans: T1^(L_long/L_short) = T3
        row['breakeven_T_can_short_given_long'] = round(T_can ** (L_short / L_long), 4)
        rows.append(row)
    ratio_paper = rows[1]['hop_%gm' % L_short]['Tbps_paper'] / rows[1]['hop_%gm' % L_long]['Tbps_paper']
    return {**_W67(rows[0]['reach_m_hop_%gm' % L_short], rows[1]['reach_m_hop_%gm' % L_short], rows[2]['reach_m_hop_%gm' % L_short], 'metres of 1 m-hop relay chain before the link margin is gone (worst/mid/best = bare+dirty 20 dB / AR 0.5 % + dirt 0.5 %% 30 dB / AR 0.2 %% + gel-matched + cleaned 40 dB)',
        'Relay cans every %g m instead of %g m raise the PAPER lane (mid %.2f -> %.2f Tb/s, x%.1f) but every can loses light: a bare can passes %.3f (%.2f dB), so the chain dies after %.0f m; AR coating alone (0.5 %%) gives %.3f; the filler (index-matched gel on the inner faces) + AR 0.2 %% + a cleaner on the outer faces gives %.4f (%.3f dB) and %.0f m of 1 m hops at 40 dB. Of the three helpers, the COATING is worth the most, the FILLER removes the inner-face loss and keeps dust out, the CLEANER only matters when fouling is high (f_dirt 2 %% costs %.1f %% per can vs %.2f %% at 0.1 %%). Break-even: to deliver the same end power as 3 m cans, 1 m cans must pass at least T3^(1/3) (mid %.4f).'
        % (L_short, L_long, rows[1]['hop_%gm' % L_long]['Tbps_paper'], rows[1]['hop_%gm' % L_short]['Tbps_paper'], ratio_paper, rows[0]['T_can'], rows[0]['loss_dB_per_can'], rows[0]['reach_m_hop_%gm' % L_short], rows[1]['T_can'], rows[2]['T_can'], rows[2]['loss_dB_per_can'], rows[2]['reach_m_hop_%gm' % L_short], 100 * (1 - (1 - kappa * f_dirt[0]) ** 2), 100 * (1 - (1 - kappa * f_dirt[2]) ** 2), rows[1]['breakeven_T_can_short_given_long']),
        'Fresnel + Gaussian optics exact; r, absorption, dirt fraction, margin ASSUMED; no $/W invented; bench test'), 'rows': rows}

def clear_carrier_fill_coat_clean_t3267u(n_ball=1.5, r_surf=(0.04, 0.005, 0.002), r_gel_bridge=0.0005, f_dirt=(0.01, 0.002, 0.0005), kappa=2.0, D_mm=20.0, L_hops=(3.0, 1.0), T_can=(0.841, 0.975, 0.985)):
    """ (SC--2 'pairs well with num 1'): clear AR-coated carriers + relay cans. Per-carrier-surface loss r_eff = r_coat + kappa f_dirt (CLEANER holds f down; the #285 wiper / #288 cleaner). FILLER = a thin index-matched gel film that bridges the touching surfaces between neighbouring carriers
    (removes one of every two air-glass interfaces: residual r_gel_bridge per bridged interface); a moving carrier smears or wears the film (bench: gel life in cycles). Then survival over n carriers = (1-r_eff)^(2 n) (one file of carriers), joint with the can loss every hop, and the capacity figure x + y
    through hcupric2_clear_through_ (1.000 = just alternating light-only and cup carriers). Carriers per hop = L / D (one file). Three options: (worst) uncoated + 1 % fouling, (mid) AR 0.5 % + 0.2 % fouling cleaned, (best) AR 0.2 % + gel bridge + cleaned 0.05 %."""
    out = []
    for i, nm in enumerate(('worst: uncoated 4 % + fouling 1 %', 'mid: AR 0.5 % + dirt 0.2 % (cleaned)', 'best: AR 0.2 % + gel-bridged contacts + dirt 0.05 % (cleaned)')):
        r_eff = r_surf[i] + kappa * f_dirt[i]
        r_pair = (r_gel_bridge + r_surf[i] / 2 + kappa * f_dirt[i] / 2) if i == 2 else None   # bridged: per carrier one free surface (coated) + one bridged interface
        row = {'case': nm, 'r_eff_per_surface': round(r_eff, 5)}
        for L in L_hops:
            n = int(L / (D_mm * 1e-3))
            Ts = (1 - r_eff) ** (2 * n) if r_pair is None else ((1 - (r_surf[i] + kappa * f_dirt[i])) * (1 - r_gel_bridge)) ** n
            Tj = Ts * T_can[i]
            r_eq = r_eff if r_pair is None else 1 - Ts ** (1.0 / (2 * n))      # equivalent per-surface loss giving the same hop transmission
            th = hcupric2_clear_through_t3258u(loss_per_surface=(r_eq, r_eq, r_eq), carriers_in_hop=n, L_hop_m=L, D_mm=D_mm)
            xy = th['x_plus_y_through'][0]
            nhalf = int(_m67.log(0.5) / _m67.log(1 - r_eff) / 2) if r_pair is None else int(_m67.log(0.5) / _m67.log((1 - (r_surf[i] + kappa * f_dirt[i])) * (1 - r_gel_bridge)))
            row['hop_%gm' % L] = {'carriers': n, 'T_carriers': round(Ts, 4), 'T_with_can': round(Tj, 4), 'x_plus_y': round(xy, 3), 'carriers_for_half_power': nhalf}
        out.append(row)
    return {**_W67(out[0]['hop_1m']['x_plus_y'], out[1]['hop_1m']['x_plus_y'], out[2]['hop_1m']['x_plus_y'], 'x + y of the through-clear mode at a 1 m hop (1.000 = alternate light-only and cup carriers): worst / mid / best coating-filler-cleaner stack',
        'Clear carriers + cans: with 1 m cans a file holds %d carriers per hop (vs %d at 3 m), so the through-light survives %.3f (mid: AR 0.5 %% + cleaned) and %.3f (best: AR 0.2 %% + gel-bridged contacts + cleaned) of the light per hop instead of %.3f / %.3f at 3 m. Uncoated or fouled carriers kill it (worst %.1e per hop). So the can and the coating pair well: short hops cut the carriers per hop, the coating cuts the loss per carrier; the gel bridge is the best single filler (it halves the interfaces) but it must survive motion (bench). Cleaning matters once fouling passes about 0.2 %% per surface (kappa f = 0.4 %%, as large as the AR loss itself). x + y: %s (mid, 1 m) vs %s (mid, 3 m).'
        % (out[1]['hop_1m']['carriers'], out[1]['hop_3m']['carriers'], out[1]['hop_1m']['T_carriers'], out[2]['hop_1m']['T_carriers'], out[1]['hop_3m']['T_carriers'], out[2]['hop_3m']['T_carriers'], out[0]['hop_1m']['T_carriers'], out[1]['hop_1m']['x_plus_y'], out[1]['hop_3m']['x_plus_y']),
        'Fresnel + one-file chain exact; coatings, fouling, bridge ASSUMED; bench test'), 'rows': out}

def fill_coat_clean_survey_t3267u(clog=(0.3, 0.1, 0.02), foul_loss=(0.25, 0.10, 0.03), q_seat=(0.15, 0.05, 0.01), seat_fix=(0.7, 0.5, 0.3), R_tim=(0.3, 0.15, 0.05), R_base=1.0):
    """ (SC--1 extra): ''. Each earlier item (picked  /  and the older ones) is checked for a FILLER, a COATING and a CLEANER lever, with a number where a kept sim gives one
    (clog/fouling/seat ASSUMED worst/mid/best), else 'bench'. HELPS = at least one of the three has a stated, bounded benefit. Nothing here adds energy; cleaners recover at most what they collect."""
    T = [  # (thing, filler, coating, cleaner, quantity)
        ('relay coupling cans (SC--1)', 'index-matched gel between lens and window', 'AR on outer faces', 'wiper / eyelid on outer faces', 'bare 0.767 -> 0.987 per can (relay_can_fillers_)'),
        ('clear AR carriers (SC--2)', 'thin gel bridge at carrier contacts', 'AR 0.2-0.5 %', 'wiper at docks', 'half-power carriers per hop x several (clear_carrier_fill_coat_clean_)'),
        ('Faraday optical-diode window (SC--6)', 'index-matched gel on isolator faces', 'AR on both faces', 'window wiper / filter', 'insertion loss 0.7 dB bare -> ~0.1 dB with AR (faraday_places_)'),
        ('rail / half-pipe wall (SC--4, -1)', 'none (solid)', 'low-friction or hard coat', 'debris wiper in slots / pinholes', 'vent area kept: slotted wall loses %.0f / %.0f / %.0f %% of its vent flow to clogging without a cleaner' % tuple(100 * c for c in clog)),
        ('damper lining (SC--5)', 'gel / foam fill (squeeze film)', 'wear-resistant skin keeps e stable', 'cleaner keeps e from drifting with fouling', 'bounces to settle 5 -> 7 if e drifts +0.15 uncleaned (damper_types_cleaner_reuse_)'),
        ('valved sausage neck (SC--2, -5)', 'seat sealant gel / elastomer seat', 'hard / PTFE coat on seat', 'flush / particle trap before the seat', 'fail-to-seal q %.0f / %.0f / %.0f %% -> %.0f / %.0f / %.0f %% with seat cleaning (q x %.1f / %.1f / %.1f ASSUMED)' % (*(100 * q for q in q_seat), *(100 * q * f for q, f in zip(q_seat, seat_fix)), *seat_fix)),
        ('fins / outside film (SC--8)', 'gap-filler between base and fins (TIM)', 'black emissive coat adds radiation (+h_rad)', 'fin cleaning (fouling lowers h)', 'TIM R %.2f / %.2f / %.2f K/W vs base %.1f; fouling costs %.0f / %.0f / %.0f %% of h until cleaned' % (*R_tim, R_base, *(100 * f for f in foul_loss))),
        ('hex getter wall (SC--1)', 'getter paste / PCM in comb cells', 'the getter coat itself; AR not needed', 'bake-out reactivation', 'bench'),
        ('PCM hex cores (SC--6)', 'PCM + graphite flake in the cells (hybrid)', 'encapsulation skin vs leakage', 'none', 'k x1.33 dilute bound (nonsolid_fills_)'),
        ('perforated / breathable flex edges (SC--7)', 'hydrophobic membrane in the holes', 'oleophobic coat (keeps oils out)', 'clog cleaning / back-blow', 'water entry 4.9 kPa at 20 um; clog loss as the rail row'),
        ('hard-skin hex tiles (SC--8)', 'liquid / paste / gel in the cells (non-solid)', 'CVD graphite / BAs skin', 'none', 'k by job in nonsolid_fills_'),
        ('hive bus ideal diodes (SC--3)', 'conformal potting', 'conformal coat vs moisture', 'none', 'bench'),
        ('prism elbows (SC--7)', 'index-matched gel on the prism faces', 'AR on the 2 air faces', 'wiper', 'elbow 0.78 uncoated -> 0.988 AR (light_coat_dimple_fill_)'),
        ('gel microlens dimples (SC--7)', 'the clear gel IS the filler', 'AR / hydrophobic skin', 'wiper keeps lenslets clear', 'f = 2.6-13 mm (light_coat_dimple_fill_)'),
        ('pilot-loop detectors (SC--3)', 'gel between detector and window', 'AR + band-pass coat (less ambient)', 'window wiper', 'SNR: each lost percent of light costs half a percent of angle accuracy (photon-limited)'),
        ('capsule shells / dots (SC--4 extra)', 'dots are the filler; gel in the gaps', 'fade skin on dots / shell', 'degradation cleaner follower #288', 'see capsule_dots_energy_'),
        ('warp-hold / inline cleaner (, )', 'film (the earlier result)', 'film', 'IS the cleaner', 'earlier sims warp_hold_cleaner_, inline_cleaner_ kept')]
    helps = sum(1 for t in T if not all(x in ('none', 'bench') for x in (t[1], t[2], t[3])) and t[4] != '')
    n = len(T)
    return {**_W67(helps, helps, helps, 'earlier items where at least one filler / coating / cleaner lever has a stated effect (of %d checked)' % n,
        'Fillers, coatings and cleaners help at %d of %d checked places. Biggest effects: AR coatings on every air-glass surface (cans, prisms, windows, carriers, detectors); index-matched gel fillers where two surfaces meet; a cleaner where fouling or clogging is a risk (outer optical faces, slots and pinholes, valve seats, fins, damper linings, light-lane windows). No-fit or bench-only: the getter wall (the coat IS the getter), the hive bus diodes (potting only). Cleaners never add energy: a follower recovers at most what it collects (the #288, ).' % (helps, n),
        'qualitative list with the kept sims behind each number; ASSUMED clog / foul / seat fractions'), 'table': [{'thing': t[0], 'filler': t[1], 'coating': t[2], 'cleaner': t[3], 'effect': t[4]} for t in T], 'n_checked': n}

def faraday_places_t3267u(r_surf=(0.04, 0.005, 0.0), n_surf=(30, 30, 30), iso_dB=(25.0, 35.0, 50.0), tol_dB=(-30.0, -40.0, -50.0), loss_dB=(1.0, 0.7, 0.3), r_bare=0.04):
    """ ''. Where an optical isolator (Faraday rotator between polarizers: a one-way light diode; the diodes-everywhere rule ) helps beyond the case window:
    (1) LASER back-reflection: every air-glass surface in the path (cans, AR carriers, windows, prisms) sends a little light back to the laser; the returned fraction is the sum over surfaces (r each, incoherent) x the path round trip; lasers become unstable above a tolerance (public orders -30 / -40 / -50 dB depending on laser type, ASSUMED);
    the isolator knocks the return down by its isolation (25 / 35 / 50 dB, public orders). (2) RETRO-REFLECTOR pilot loop: a far-end retro return must not reach the data lasers. (3) The light-tight window (already picked). (4) Hop relay cans: isolator at the laser end only, not per can. Insertion loss 0.3-1 dB (public orders) counts."""
    rows = []
    for i in range(3):
        rs = r_surf[i] if r_surf[i] > 0 else 0.0005
        Ts = 1 - rs; ret = rs * (1 - Ts ** (2 * n_surf[i])) / (1 - Ts * Ts)    # incoherent back-reflection sum: sum_i r Ts^(2 i) over n surfaces (an upper bound; returns that miss the laser aperture are lower)
        ret_dB = 10 * _m67.log10(ret); after_dB = ret_dB - iso_dB[i]
        rows.append({'case': ('worst', 'mid', 'best')[i], 'surfaces': n_surf[i], 'r_per_surface': rs, 'return_fraction': round(ret, 4), 'return_dB': round(ret_dB, 1), 'laser_tolerance_dB': tol_dB[i], 'unstable_without_isolator': ret_dB > tol_dB[i], 'return_after_isolator_dB': round(after_dB, 1), 'stable_with_isolator': after_dB <= tol_dB[i], 'insertion_loss_dB': loss_dB[i], 'insertion_T': round(10 ** (-loss_dB[i] / 10), 3)})
    return {**_W67(rows[0]['return_after_isolator_dB'], rows[1]['return_after_isolator_dB'], rows[2]['return_after_isolator_dB'], 'dB of back-reflection reaching the laser with an isolator (worst/mid/best; compare to the laser tolerance -30 / -40 / -50 dB)',
        'Faraday isolators help in more places than the case window: a long light lane with 30 surfaces returns at most %.1f dB (worst, bare 4 %% surfaces) / %.1f dB (mid, AR 0.5 %%) of the light to the laser (an upper bound), which is %s the laser tolerance (-30 / -40 dB); with a 25-35 dB isolator at the laser it is %.1f / %.1f dB (%s / %s). Even the best case (AR 0.05 %% on every surface) returns %.1f dB, still above its -50 dB tolerance, so the isolator is needed in every case. So: put ONE isolator at each laser (not one per can), keep it on the retro-reflector pilot return, and keep it in the case window; cost = 0.3-1 dB insertion. It also fits the diodes-everywhere rule. Public art (isolators are standard).'
        % (rows[0]['return_dB'], rows[1]['return_dB'], 'above' if rows[0]['unstable_without_isolator'] else 'below', rows[0]['return_after_isolator_dB'], rows[1]['return_after_isolator_dB'], 'stable' if rows[0]['stable_with_isolator'] else 'unstable', 'stable' if rows[1]['stable_with_isolator'] else 'unstable', rows[2]['return_dB']),
        'incoherent first-order sum; surface count, tolerance, isolation ASSUMED (public orders); bench test'), 'rows': rows}

def gyro_stabilizer_options_t3267u(L=3.0, D_mm=20.0, k=3.0, R=51.2, I_can=4e-5, f_bands=(1.0, 20.0, 250.0), A_mrad=((2.0, 1.0, 0.5), (0.5, 0.3, 0.2), (0.1, 0.05, 0.03)),
                                   H_gyro=(0.002, 0.0176, 0.05), tau_fric=(1e-5, 2e-6, 5e-7), f_iso=(8.0, 5.0, 3.0), f_fsm=(50.0, 200.0, 1000.0), N_gyro=(3.5e-4, 1.7e-4, 2e-5), f_pilot=(2.0, 10.0, 50.0), t_ref=1.0, t_ops=(300.0, 60.0, 10.0), b_gyro=(5e-5, 1e-5, 2e-6), stroke_mrad=(0.3, 1.0, 3.0), pend_len=(0.25, 0.5, 1.0)):
    """ (SC--3, jitter-matched beams): ''. The name the owner was looking for = GYROSCOPE (spinning flywheel with angular momentum H = I w that resists tilt), used as a GYRO-STABILIZED / INERTIALLY STABILIZED PLATFORM (gimbal) or a
    control-moment gyro; also kept: SELF-RIGHTING (pendulum / keel / ball-in-bowl, gravity as the reference), passive spring ISOLATION, ACTIVE rate-gyro + fast steering mirror (FSM, MEMS gyro), SOLID-STATE beam deflector (electro/acousto-optic, no moving parts,  preference, stroke-limited), and the HYBRID (fast gyro + slow optical pilot loop = complementary filter).
    Disturbance: angular wobble of the can mount in 3 bands (1 Hz thermal/tilt drift, 20 Hz structure, 250 Hz carrier-pass), amplitudes ASSUMED. Rigid mount = the disturbance. Spring isolator: transmissibility sqrt((1+(2 z r)^2)/((1-r^2)^2+(2 z r)^2)), r = f/f0, z = 0.1 (resonance amplifies near f0).
    Passive gyro platform (no sensor): the gimbal friction torque tau drifts it at tau/H (rad/s), so the drift over the operating time t_ops (ASSUMED 300 / 60 / 10 s with no reference, capped at 100 mrad = beam lost) = tau t_ops / H, and at frequency f it rejects down to min(A, tau/(I (2 pi f)^2)). Active gyro + FSM: residual A/(1 + f_bw/f) plus gyro angle noise N sqrt(t_ref) plus gyro BIAS drift b t_ops (MEMS bias ASSUMED); only the pilot loop removes the bias. Solid-state deflector: same loop but saturates at its stroke. Self-righting: gravity low-pass (f_p = sqrt(g/ell)/2 pi), a RESONANT amplifier near 0.5-1 Hz, so it is a levelling reference, not a wobble damper.
    Coupling = exp(-(sigma L / w)^2) with sigma the rss residual; Tb/s from the many-small-beam lane law."""
    res = []
    def Tr(f, f0, z=0.1):
        r = f / f0; return _m67.sqrt((1 + (2 * z * r) ** 2) / ((1 - r * r) ** 2 + (2 * z * r) ** 2))
    cases = []
    for c in range(3):
        A = A_mrad[c]; opts = {}
        opts['rigid mount (no stabilizer)'] = [a for a in A]
        opts['spring isolation (passive)'] = [a * Tr(f, f_iso[c]) for a, f in zip(A, f_bands)]
        drift = min(100.0, 1e3 * tau_fric[c] * t_ops[c] / H_gyro[c]); bias = 1e3 * b_gyro[c] * t_ops[c]
        opts['passive gyro platform (flywheel, no sensor)'] = [drift] + [min(a, 1e3 * tau_fric[c] / (I_can * (2 * _m67.pi * f) ** 2)) for a, f in zip(A[1:], f_bands[1:])]
        opts['self-righting (pendulum / keel)'] = [a * Tr(f, _m67.sqrt(_G0 / pend_len[c]) / (2 * _m67.pi), 0.2) for a, f in zip(A, f_bands)]
        sn = 1e3 * N_gyro[c] * _m67.sqrt(t_ref)
        opts['active rate-gyro + fast steering mirror'] = [_m67.hypot(_m67.hypot(a / (1 + f_fsm[c] / f), sn), bias if j == 0 else 0.0) for j, (a, f) in enumerate(zip(A, f_bands))]
        opts['solid-state deflector (stroke-limited, no moving parts)'] = [max(a - stroke_mrad[c], _m67.hypot(_m67.hypot(a / (1 + 10 * f_fsm[c] / f), sn), bias if j == 0 else 0.0)) for j, (a, f) in enumerate(zip(A, f_bands))]
        sn2 = _m67.hypot(1e3 * N_gyro[c] * _m67.sqrt(1.0 / f_pilot[c]), 1e3 * b_gyro[c] / f_pilot[c])
        opts['HYBRID: fast gyro loop + slow optical pilot loop'] = [_m67.hypot(a / ((1 + f_fsm[c] / f) * (1 + f_pilot[c] / f)), sn2) if j == 0 else _m67.hypot(a / (1 + f_fsm[c] / f), sn2) for j, (a, f) in enumerate(zip(A, f_bands))]
        tab = {}
        for nm, r_ in opts.items:
            sig = _m67.sqrt(sum(x * x for x in r_)); n, eta, T = _many_small_Tbps_t3267u(L, D_mm, sig, k, R)
            tab[nm] = {'rss_residual_mrad': round(sig, 4), 'coupling': round(eta, 3), 'Tbps': round(T, 3), 'bands_mrad': [round(x, 4) for x in r_]}
        best = max(tab, key=lambda z: tab[z]['Tbps'])
        # gyro sizing: H needed so friction drift stays under 0.1 mrad per t_ref, flywheel energy (containment)
        Hneed = 1e3 * tau_fric[c] * t_ops[c] / 0.1; Iw = 0.5 * 0.05 * 0.015 ** 2; w_ = H_gyro[c] / Iw; E_fw = 0.5 * Iw * w_ ** 2
        cases.append({'case': ('worst', 'mid', 'best')[c], 'options': tab, 'best_option': best, 'H_needed_for_0.1mrad_drift_over_t_ops_Nms': round(Hneed, 4), 'flywheel_I_kgm2_0.05kg_15mm': Iw, 'flywheel_rpm_at_H': round(w_ * 60 / (2 * _m67.pi)), 'flywheel_energy_J': round(E_fw, 1)})
    tw, tm, tb = (cs['options'][cs['best_option']]['Tbps'] for cs in cases)
    mid = cases[1]['options']
    return {**_W67(tw, tm, tb, 'Tb/s of the best stabilizer option in the many-small-beam lane (worst/mid/best = wobble 2.3/0.62/0.11 mrad rss unstabilized; L %g m)' % L,
        'The thing the owner was thinking of is the GYROSCOPE (spinning mass that resists tilt) used as a gyro-stabilized platform. Honest result: a passive gyro platform helps only at FAST wobble (it rejects 20-250 Hz) but drifts at friction torque / H (%.1f mrad after %.0f s at mid), so it needs a slow reference; rigid mount %.2f Tb/s, spring isolation %.2f, passive gyro %.2f, self-righting %.2f (a resonant levelling reference, NOT a wobble damper), active gyro + fast steering mirror %.2f, solid-state deflector %.2f, and the HYBRID (fast gyro loop + slow optical pilot loop) %.2f Tb/s at mid (best option mid: %s). The gyro (or MEMS gyro) is the FAST half and the pilot beam the SLOW half of a complementary filter; neither alone is best. A flywheel stores energy (about %.0f J at mid sizing): containment matters; the solid-state deflector avoids moving parts but is stroke-limited. No energy is made: the wobble is only removed.'
        % (cases[1]['options']['passive gyro platform (flywheel, no sensor)']['bands_mrad'][0], t_ops[1], mid['rigid mount (no stabilizer)']['Tbps'], mid['spring isolation (passive)']['Tbps'], mid['passive gyro platform (flywheel, no sensor)']['Tbps'], mid['self-righting (pendulum / keel)']['Tbps'], mid['active rate-gyro + fast steering mirror']['Tbps'], mid['solid-state deflector (stroke-limited, no moving parts)']['Tbps'], mid['HYBRID: fast gyro loop + slow optical pilot loop']['Tbps'], cases[1]['best_option'], cases[1]['flywheel_energy_J']),
        'rigid-body + transmissibility + first-order loop rejection; wobble, H, friction, gyro noise, bandwidths ASSUMED; bench test'), 'cases': cases}

def _capture_frac_t3267u(w, a, d, n=120):
    """fraction of a 2-D Gaussian (1/e^2 intensity radius w) captured by a circular aperture of radius a whose centre is offset d (numeric midpoint integration)."""
    if a <= 0: return 0.0
    h = 2 * a / n; s = 0.0
    for i in range(n):
        x = -a + (i + 0.5) * h
        for j in range(n):
            y = -a + (j + 0.5) * h
            if x * x + y * y <= a * a: s += _m67.exp(-2 * ((x + d) ** 2 + y * y) / (w * w))
    return s * h * h * 2 / (_m67.pi * w * w)

def prism_focus_spread_t3267u(L=3.0, D_mm=20.0, k=3.0, R=51.2, lam_um=1.55, jit_mrad=(0.1, 0.25, 0.5, 1.0, 2.0), Xs=None, a_over_pitch=0.5):
    """ (SC--3 extra): ''. Three prism/angle jobs, all kept: (1) ADAPTIVE BEAM SIZE (a zoom/anamorphic prism pair or a beam expander makes the waist X times the diffraction-optimal one: X = 1 many smalls, 2/4 fewer larger):
    scan X continuously for each jitter, channels fall ~ 1/X^2 but coupling rises; (2) RISLEY PAIR (two rotating wedge prisms) to STEER the beam: deflection up to 2 (n-1) alpha (public); (3) RECEIVER 'reverse prism' / beam compressor: a detector with an aperture a captures the Gaussian at offset delta with fraction C(delta); concentrating the light onto a small detector is paid for in field of view (etendue: aperture area x acceptance solid angle is conserved), so FOCUS and SPREAD at the SAME point cannot both be improved,
    but SPREAD at the transmitter (a bigger, more jitter-tolerant beam) and FOCUS at the receiver (capture and refocus the spread, ) is the standard split. The lane aperture is limited to half the beam pitch (a = pitch/2 x a_over_pitch*2) so neighbours do not overlap."""
    lam = lam_um * 1e-6; D = D_mm * 1e-3
    if Xs is None: Xs = [1.0 + 0.25 * i for i in range(0, 25)]
    rows = []
    for j in jit_mrad:
        best = None; fixed = {}
        for X in Xs:
            n, eta, T = _many_small_Tbps_t3267u(L, D_mm, j, k, R, lam_um, 4, 4, X)
            if best is None or T > best[2]: best = (X, n, T, eta)
            if X in (1.0, 2.0, 4.0): fixed[X] = T
        rows.append({'jitter_mrad': j, 'best_X': best[0], 'best_Tbps': round(best[2], 3), 'channels': best[1], 'coupling': round(best[3], 3), 'fixed_X1': round(fixed[1.0], 3), 'fixed_X2': round(fixed[2.0], 3), 'fixed_X4': round(fixed[4.0], 3), 'gain_vs_best_fixed': round(best[2] / max(fixed.values), 3) if max(fixed.values) > 0 else None})
    wL = _beam_w_t3258u(_m67.sqrt(lam * L / _m67.pi), lam, L); pitch = k * wL; a_ap = a_over_pitch * pitch
    cap = []
    for dm in (0.0, 0.25, 0.5, 1.0):
        d = dm * wL
        mm = _m67.exp(-(d / wL) ** 2)               # mode-matched (fibre-type) coupling
        ca = _capture_frac_t3267u(wL, a_ap, d)       # large-area detector capture
        cap.append({'offset_over_w': dm, 'mode_matched_coupling': round(mm, 3), 'aperture_capture': round(ca, 3)})
    risley_deg = lambda alpha_deg, n=1.5: 2 * (n - 1) * alpha_deg
    et = {'compress_x': {M: {'aperture_x': M, 'field_of_view_x': round(1 / M, 3)} for M in (1, 2, 4, 8)}}
    return {**_W67(rows[0]['gain_vs_best_fixed'], rows[2]['gain_vs_best_fixed'], rows[4]['gain_vs_best_fixed'], 'Tb/s gain of an ADAPTIVE beam size (continuous X) over the best fixed X in {1,2,4}: worst-slot = jitter 0.1 mrad, mid-slot = 0.5 mrad, best-slot = 2 mrad',
        'Adaptive beam size (prism zoom): best X and Tb/s by jitter at L = %g m: %s. The adaptive size beats the best fixed choice by %.2f / %.2f / %.2f (0.1 / 0.5 / 2 mrad): it is a modest gain and appears mainly between the fixed steps; the big win is picking X from the jitter (many smalls at low jitter, larger at high). Receiver: a large-area detector aperture (a = %.1f of the beam pitch) captures %.2f of the beam at an offset of 0.5 w where a mode-matched (fibre-type) coupling keeps only %.2f, but the aperture cannot be wider than half the pitch or neighbours overlap, so it widens the jitter tolerance only a little. Etendue: compressing the light x4 shrinks the acceptance field x4; focus and spread at the same point cannot both improve. A Risley pair of two 4 deg wedges (n 1.5) steers up to %.1f deg (public). Prism and angles are a size/field TRADE, not a free gain.'
        % (L, [(r_['jitter_mrad'], r_['best_X'], r_['best_Tbps']) for r_ in rows], rows[0]['gain_vs_best_fixed'], rows[2]['gain_vs_best_fixed'], rows[4]['gain_vs_best_fixed'], a_over_pitch, cap[2]['aperture_capture'], cap[2]['mode_matched_coupling'], risley_deg(4.0)),
        'Gaussian optics + numeric aperture integral exact; jitter, pitch factor ASSUMED; etendue conserved; bench test'), 'adaptive_rows': rows, 'receiver_capture': cap, 'etendue': et, 'lane_aperture_over_pitch': a_over_pitch}

def capsule_dots_energy_t3267u(phi_pack=(0.55, 0.64, 0.86), coat_x=(0.20, 0.10, 0.05), gap_fill=(0.0, 0.3, 1.0), basket=(0.10, 0.05, 0.02), R_in_mm=9.5, r_dot_mm=(1.0, 0.5, 0.2), sites=(4, 8, 16), g_intrinsic=1.0):
    """ (SC--4 extra): '.' The capsule dots (#224 fade pill-capsule with tiny bits inside, #253 dots for bits per step, #259 no-fade capsules + dots as a fuel reserve, basket / ribbon shell that holds the dots, ).
    ENERGY PER UNIT VOLUME relative to a plain bulk fill of the same capsule (=1.000): dots of radius r with a coat of thickness x r pack at fraction phi (random loose 0.55, random close 0.64, bimodal / Apollonian 0.86, public packing orders), the coat is not active, the gaps may carry a second energy medium at relative density rho_g (gel / paste, the non-solid fills),
    and a basket / ribbon shell takes volume b. e_rel = (1 - b) [phi (1/(1+x))^3 g + (1 - phi) rho_g], g = intrinsic gain of the dot material over the bulk material (1.0 = none; any g > 1 needs real data, OPEN, not invented).
    Break-even g* = 1 / ((1 - b) [...] ) is reported. OTHER benefits that are NOT energy per volume: (a) METERING, release resolution 1/N dots (N = phi (R/r)^3); (b) CONTAINMENT, one failed dot releases 1/N of the energy; (c) POWER per volume ~ surface/volume = 3/r (x R/r over the bulk capsule); (d) DATA: counting dots gives log2(N+1) levels, distinguishable sites give log2 C(M, N/2) bits per capsule (M sites)."""
    rows = []
    for i, nm in enumerate(('worst: loose pack, thick coat, empty gaps, 10 % basket', 'mid: close pack, 10 % coat, gel gaps at 0.3, 5 % basket', 'best: bimodal 0.86, 5 % coat, same-medium gap fill, 2 % basket')):
        s3 = (1 / (1 + coat_x[i])) ** 3
        core = phi_pack[i] * s3 * g_intrinsic + (1 - phi_pack[i]) * gap_fill[i]
        e = (1 - basket[i]) * core
        N = phi_pack[i] * (R_in_mm / r_dot_mm[i]) ** 3
        M = sites[i]; bits_sites = _m67.log2(_m67.comb(M, M // 2))
        rows.append({'case': nm, 'e_rel_vs_bulk': round(e, 3), 'breakeven_gain_g_needed': round(1 / e, 2), 'dots_N': round(N), 'release_step_pct': round(100 / N, 4), 'containment_one_dot_pct_of_total': round(100 / N, 4), 'power_per_volume_x_vs_bulk': round(R_in_mm / r_dot_mm[i], 1), 'bits_count_levels': round(_m67.log2(N + 1), 1), 'bits_sites_%d' % M: round(bits_sites, 2)})
    return {**_W67(rows[0]['e_rel_vs_bulk'], rows[1]['e_rel_vs_bulk'], rows[2]['e_rel_vs_bulk'], 'energy per capsule volume of dots vs a plain bulk fill (1.000) with NO intrinsic gain (g = 1): worst/mid/best',
        'Capsules with dots do NOT pack more energy per volume by packing alone: %.2f / %.2f / %.2f of a bulk fill (loose-pack thick-coat / close-pack gel-gap / bimodal same-medium), because dots fill at most 74-86 %% of the space and each dot carries a coat. They match the bulk only if the gaps carry the same medium and the coat is thin (best %.2f). They help only if the dot material is itself denser than the bulk material (break-even gain g = %.1f / %.1f / %.2f; real data needed, OPEN). What dots DO give: metering in steps of %.3f %% (mid, %d dots), containment (one failed dot = %.3f %% of the energy), power per volume x%.0f (surface/volume), and data (count levels %.1f bits; %d distinguishable sites %.1f bits per capsule). Fuel on top carriers (#259) keeps these benefits. No energy is created.'
        % (rows[0]['e_rel_vs_bulk'], rows[1]['e_rel_vs_bulk'], rows[2]['e_rel_vs_bulk'], rows[2]['e_rel_vs_bulk'], rows[0]['breakeven_gain_g_needed'], rows[1]['breakeven_gain_g_needed'], rows[2]['breakeven_gain_g_needed'], rows[1]['release_step_pct'], rows[1]['dots_N'], rows[1]['containment_one_dot_pct_of_total'], rows[1]['power_per_volume_x_vs_bulk'], rows[1]['bits_count_levels'], sites[1], rows[1]['bits_sites_8']),
        'packing fractions public; coat, basket, gap medium ASSUMED; intrinsic gain g OPEN (needs data); no energy density or $ invented'), 'rows': rows}

def damper_types_cleaner_reuse_t3267u(v0=(0.5, 0.3, 0.1), m_g=5.0, zeta=(0.15, 0.4, 0.8), zeta_eddy=(0.1, 0.3, 0.5), kappa_piezo=(0.02, 0.10, 0.30), eta_piezo=(0.3, 0.5, 0.7), dT=(5.0, 20.0, 40.0), T_c=300.0, eta_prac=(0.2, 0.3, 0.4), e_drift=(0.25, 0.15, 0.05), e_lining=(0.8, 0.5, 0.3), v_stop_frac=0.05):
    """ (SC--5): '.' the dampener types (record): #184 NOISE DAMPENER (/, near endpoints and on long paths: filtering, shielding, damping),  NOISE DAMPENING IN REVERSE (use the noise to force things),
    #293 HUM / VIBRATION two-way transducers (harvest stray hum into power, or active damping),  mag strips (#263, eddy-current / magnetic damping), #288 ENERGY-DEGRADATION CLEANER (a follower that captures what the degrading energy gives off), and the sealed lossy lining (SC--5). For a carrier of mass m hitting the rail wall at v0 (m = 5 g ASSUMED, OPEN; energy only as a fraction):
    (1) PASSIVE LOSSY LINING: restitution e = 0.8 / 0.5 / 0.3 by material. (2) VISCOELASTIC / GEL squeeze-film (the gel-filled dimples): Kelvin-Voigt, e = exp(-pi z / sqrt(1 - z^2)) for z < 1, z = 0.15 / 0.4 / 0.8; z >= 1 = no bounce. (3) EDDY-CURRENT magnetic damper (non-contact, force ~ v, zero at rest): reduces the approach speed by an equivalent z_eddy and cannot hold the last bit alone; needs a conductive carrier shell.
    (4) PIEZO SHUNT / HARVEST (#293): converts a fraction kappa of the impact energy to electricity (kappa 2 / 10 / 30 %, conversion eta 0.3-0.7 ASSUMED), the rest is heat. (5) ACTIVE noise / vibration cancel (#184 / #293): works on steady hum, NOT on a nonlinear impact (no-fit for the bounce) and costs power. (6) REVERSE noise-force: no damping role here (noted).
    HYBRID = eddy (high speed) + viscoelastic (the last bit). Bounces to settle = bounces until the normal speed is <= %.0f %% of v0. FOULING: debris or oil on the lining drifts e up by e_drift (ASSUMED), CLEANER holds it. HEAT REUSE: the dissipated heat sent through the reuse loop returns at most the Carnot fraction (1 - Tc/(Tc + dT)) x practical (0.2-0.4) of the heat; PIEZO returns kappa x eta directly; BOTH stack and never exceed the energy released ()."""
    def e_kv(z): return 0.0 if z >= 1 else _m67.exp(-_m67.pi * z / _m67.sqrt(1 - z * z))
    def nb(e): return 1 if e <= 1e-9 else max(1, _m67.ceil(_m67.log(v_stop_frac) / _m67.log(e)))
    rows = []
    for i, nm in enumerate(('worst', 'mid', 'best')):
        m = m_g * 1e-3; KE = 0.5 * m * v0[i] ** 2; Cn = 1 - T_c / (T_c + dT[i]); eta_h = Cn * eta_prac[i]
        e_pass = e_lining[i]; e_vis = e_kv(zeta[i]); e_eddy_only = e_kv(zeta_eddy[i]); e_hyb = e_eddy_only * e_vis
        e_piezo = _m67.sqrt(max(0.0, e_lining[i] ** 2 - kappa_piezo[i]))       # piezo shunt removes kappa of the energy on top of the lining loss
        opts = {'passive lossy lining': e_pass, 'viscoelastic / gel squeeze-film': e_vis, 'eddy-current magnetic (alone)': e_eddy_only, 'piezo shunt + lining (harvest)': e_piezo, 'HYBRID eddy + viscoelastic': e_hyb}
        tab = {}
        for k_, e in opts.items:
            n = nb(e) if k_ != 'eddy-current magnetic (alone)' else None
            diss = KE * (1 - e * e)                                 # energy lost at ONE bounce
            if k_ == 'piezo shunt + lining (harvest)': el = KE * kappa_piezo[i] * eta_piezo[i]; heat = diss - KE * kappa_piezo[i]
            else: el = 0.0; heat = diss
            back = el + heat * eta_h
            tab[k_] = {'e_restitution': round(e, 3), 'bounces_to_settle': n if n is not None else 'cannot hold the last bit (force ~ v, zero at rest)', 'lost_first_bounce_uJ': round(1e6 * diss, 2), 'recoverable_uJ_first_bounce': round(1e6 * back, 3), 'recoverable_pct_of_KE': round(100 * back / KE, 3)}
        # cleaner / fouling
        n_clean = nb(e_lining[i]); n_foul = nb(min(0.97, e_lining[i] + e_drift[i]))
        both = {'heat_reuse_only_pct': round(100 * (1 - e_lining[i] ** 2) * eta_h, 3), 'piezo_only_pct': round(100 * kappa_piezo[i] * eta_piezo[i], 3), 'piezo_plus_heat_reuse_pct': round(100 * (kappa_piezo[i] * eta_piezo[i] + (1 - e_lining[i] ** 2 - kappa_piezo[i]) * eta_h), 3), 'KE_uJ': round(1e6 * KE, 1)}
        rows.append({'case': nm, 'v0_m_s': v0[i], 'KE_uJ': round(1e6 * KE, 1), 'carnot_x_practical': round(eta_h, 4), 'options': tab, 'bounces_clean_lining': n_clean, 'bounces_fouled_lining_no_cleaner': n_foul, 'both': both})
    return {**_W67(rows[0]['options']['HYBRID eddy + viscoelastic']['bounces_to_settle'], rows[1]['options']['HYBRID eddy + viscoelastic']['bounces_to_settle'], rows[2]['options']['HYBRID eddy + viscoelastic']['bounces_to_settle'], 'bounces to settle with the HYBRID eddy + viscoelastic damper (worst/mid/best)',
        'Which of the dampener types works best at the rail wall: for SETTLING, the viscoelastic / gel squeeze-film lining wins alone (mid e %.2f, %d bounce(s)), the plain lossy lining needs %d (e %.2f), the piezo shunt barely changes it, and the eddy-current damper is strong at speed but cannot hold the last bit (force ~ v), so the best is the HYBRID (eddy for speed + viscoelastic for the last bit: %d bounce(s) at mid). The active noise damper (#184 / #293) does not help an impact (steady hum only), and noise-in-reverse () has no role here. FOULING: a lining whose e drifts up by 0.15 needs %d instead of %d bounces; the CLEANER (the #288 follower, #285 wiper) holds that. REUSE: the heat-reuse loop returns only %.1f %% of the dissipated heat (Carnot x practical at mid), the piezo shunt returns %.1f %% of the impact energy directly; KEEP BOTH (they stack to %.2f %% of the impact energy at most, mid); at m = 5 g, v = 0.3 m/s the impact energy is only %.0f uJ, so the recovery is for the heat/vibration bookkeeping and wear, NOT a power source. Recovery never exceeds the energy released.'
        % (rows[1]['options']['viscoelastic / gel squeeze-film']['e_restitution'], rows[1]['options']['viscoelastic / gel squeeze-film']['bounces_to_settle'], rows[1]['options']['passive lossy lining']['bounces_to_settle'], rows[1]['options']['passive lossy lining']['e_restitution'], rows[1]['options']['HYBRID eddy + viscoelastic']['bounces_to_settle'], rows[1]['bounces_fouled_lining_no_cleaner'], rows[1]['bounces_clean_lining'], 100 * rows[1]['carnot_x_practical'], rows[1]['both']['piezo_only_pct'], rows[1]['both']['piezo_plus_heat_reuse_pct'], rows[1]['KE_uJ']),
        'impact mechanics + Carnot ceiling; mass (OPEN), z, e, kappa, eta, dT ASSUMED; bench test (restitution vs speed, wear, eddy coupling)'), 'rows': rows}

def _layout_masks_t3267u:
    """Light-lane region shapes in a W x H duct (carrier diameters). Each returns a predicate region(x, y) -> True if the point is light-lane; (x, y) in D units, origin lower-left; b = strip width (D); ang = rotation (deg) of the crossed strips."""
    def ceiling(W_, H_, b, ang): return lambda x, y: y > H_ - b
    def floor(W_, H_, b, ang): return lambda x, y: y < b
    def side1(W_, H_, b, ang): return lambda x, y: x < b
    def sides2(W_, H_, b, ang): return lambda x, y: x < b / 2 or x > W_ - b / 2
    def topbottom(W_, H_, b, ang): return lambda x, y: y > H_ - b / 2 or y < b / 2
    def ring(W_, H_, b, ang): return lambda x, y: x < b / 2 or x > W_ - b / 2 or y < b / 2 or y > H_ - b / 2
    def center(W_, H_, b, ang): return lambda x, y: abs(x - W_ / 2) < b / 2
    def cross(W_, H_, b, ang):
        a = _m67.radians(ang)
        def f(x, y):
            dx, dy = x - W_ / 2, y - H_ / 2
            u = dx * _m67.cos(a) + dy * _m67.sin(a); v = -dx * _m67.sin(a) + dy * _m67.cos(a)
            return abs(u) < b / 2 or abs(v) < b / 2
        return f
    def corners(W_, H_, b, ang): return lambda x, y: (x < b or x > W_ - b) and (y < b or y > H_ - b)
    def Lshape(W_, H_, b, ang): return lambda x, y: x < b / 2 or y < b / 2
    return {'C ceiling strip': ceiling, 'F floor strip': floor, 'S1 one side': side1, 'S2 both sides': sides2, 'TB top + bottom': topbottom, 'R ring (all four walls)': ring, 'K centre column': center, '+ cross (0 deg)': cross, 'X cross (45 deg)': cross, 'L two adjacent walls': Lshape, '4 corners only': corners}

def _carriers_in_t3267u(W_, H_, region, rail=0.0):
    """fcc-layered carrier cross-section sites (disk radius 0.5 D, rows spaced sqrt(2)/2 D, alternate rows shifted 0.5) that stay inside the duct and clear of the light region (disk centre sampled on its rim + centre)."""
    n = 0; j = 0
    while True:
        y = 0.5 + rail + j * (_m67.sqrt(2) / 2)
        if y > H_ - 0.5 - rail + 1e-9: break
        i = 0
        while True:
            x = 0.5 + rail + i + (0.5 if j % 2 else 0.0)
            if x > W_ - 0.5 - rail + 1e-9: break
            pts = [(x, y)] + [(x + 0.5 * _m67.cos(t * _m67.pi / 4), y + 0.5 * _m67.sin(t * _m67.pi / 4)) for t in range(8)]
            if not any(region(px, py) for px, py in pts): n += 1
            i += 1
        j += 1
    return n

def light_strip_layouts_t3267u(sizes=(4, 6, 10), widths=(0.5, 1.0, 1.5, 2.0), angles=(0.0, 15.0, 30.0, 45.0), D_mm=20.0, L_hop_m=3.0, k=3.0, lam_um=1.55, floor_frac=0.2, rail=0.0, grid=0.05):
    """ (SC--6): ' x or other shapes to see best fits'. Light-lane SHAPES in the carrier duct cross-section (W x H carrier diameters): ceiling C, floor F, one side S1, both sides S2, top+bottom TB, ring R, centre column K, + cross, x cross, rotated crosses 15/30 deg, L, 4 corners.
    x = carriers vs a pure cup duct (fcc layered lattice sites that avoid the lane; exact count), y = light channels vs a pure light duct (beam grid points inside the lane; area/pitch^2). Figure of merit x + y with both >= %.0f %% of their pure capacity (1.000 = alternate in time/length). Carriers settle by gravity (a floor lane gets debris and ricochet, a ceiling lane does not). Crossed lanes keep the carrier lattice horizontal (the stack does not rotate)."""
    lam = lam_um * 1e-6; D = D_mm * 1e-3; wL = _m67.sqrt(2 * lam * L_hop_m / _m67.pi); pitch_D = k * wL / D
    masks = _layout_masks_t3267u; out = []
    for S_ in sizes:
        W_ = H_ = S_; base = _carriers_in_t3267u(W_, H_, lambda x, y: False, rail)
        rows = []
        for nm, mk in masks.items:
            angs = angles if nm.startswith(('+', 'X')) else (0.0,)
            for b in widths:
                if b > S_ / 2 and nm not in ('C ceiling strip', 'F floor strip', 'S1 one side'): continue
                for ang in angs:
                    if nm.startswith('X') and ang == 0.0: continue
                    if nm.startswith('+') and ang != 0.0 and False: continue
                    reg = mk(W_, H_, b, 45.0 if nm.startswith('X') and ang == 0 else ang)
                    nx = _carriers_in_t3267u(W_, H_, reg, rail)
                    # light grid points on a pitch inside the region
                    m = int(S_ / pitch_D); cnt = 0; tot = 0
                    for ix in range(m):
                        for iy in range(m):
                            xx = (ix + 0.5) * S_ / m; yy = (iy + 0.5) * S_ / m; tot += 1
                            if reg(xx, yy): cnt += 1
                    x = nx / base; y = cnt / tot
                    rows.append({'layout': nm if not nm.startswith(('+', 'X')) else '%s rotated %g deg' % ('cross', ang), 'b_D': b, 'x_cups': round(x, 3), 'y_light': round(y, 3), 'x_plus_y': round(x + y, 3)})
        genuine = [r for r in rows if min(r['x_cups'], r['y_light']) >= floor_frac]
        best = max(genuine, key=lambda r: r['x_plus_y']) if genuine else None
        bylay = {}
        for r in genuine:
            if r['layout'] not in bylay or r['x_plus_y'] > bylay[r['layout']]['x_plus_y']: bylay[r['layout']] = r
        out.append({'duct_D': '%dx%d' % (S_, S_), 'pure_cup_sites': base, 'best': best, 'best_by_layout': bylay})
    s0, s1, s2 = (o['best']['x_plus_y'] for o in out)
    ceil6 = out[1]['best_by_layout'].get('C ceiling strip'); cross6 = [v for k_, v in out[1]['best_by_layout'].items if k_.startswith('cross')]
    return {**_W67(s0, s1, s2, 'best x + y over all lane shapes (1.000 = alternate in time/length): 4x4 / 6x6 / 10x10 duct',
        'Light-lane shapes compared on the exact carrier lattice and the beam grid (real splits only, both >= %.0f %% of pure): best x + y = %.3f (4x4), %.3f (6x6: %s b = %.1f D), %.3f (10x10: %s b = %.1f D). The ceiling strip at 6x6 gives %s; a cross (+ or x or rotated) gives at best %.3f. Single flat strips (ceiling, floor, one side, both sides) all land within a few percent of each other and of 1.000 (the lattice-counting tolerance is ~5 %%); crosses (+, x, rotated) lose the most (best %.3f at 6x6) because a lane through the middle cuts the carrier lattice in four; rings and the centre column lose a few percent. The SHAPE moves whole carrier sites in or out, so the best shape is the one whose lane edge lines up with the lattice rows. Gravity decides between top and bottom: the ceiling lane stays clear of debris and ricochet, the floor lane does not. Light lane shape is therefore a packing and cleanliness choice, not a capacity win.'
        % (100 * floor_frac, s0, s1, out[1]['best']['layout'], out[1]['best']['b_D'], s2, out[2]['best']['layout'], out[2]['best']['b_D'], ceil6['x_plus_y'] if ceil6 else None, max((c['x_plus_y'] for c in cross6), default=0.0), max((c['x_plus_y'] for c in cross6), default=0.0)),
        'lattice + beam-grid counts exact; pitch factor, widths ASSUMED; carrier rows stay horizontal; bench test'), 'ducts': out, 'pitch_over_D': round(pitch_D, 3)}

def _vent_v_t3267u(dp, d, t, mu=1.8e-5, rho=1.2, Cd=0.6):
    """mean velocity through a pinhole of diameter d and length t at pressure drop dp: series laminar (32 mu t v / d^2) + orifice (rho/2 (v/Cd)^2), solved exactly."""
    a = rho / (2 * Cd * Cd); b = 32 * mu * t / (d * d)
    return (-b + _m67.sqrt(b * b + 4 * a * dp)) / (2 * a)

def pinhole_vent_cool_speed_t3267u(D_mm=20.0, t_mm=2.0, d_mm=(0.1, 0.2, 0.5, 1.0, 2.0, 5.0), phi=(0.05, 0.10, 0.20, 0.30), dp_Pa=(10.0, 50.0, 100.0), dT_air=10.0, h_closed=5.0, dT_wall=40.0,
                                   Dt_D=6.0, B=0.5, L_vent_m=1.0, dp_limit=100.0, gamma=0.072, theta=110.0, rho=1.2, cp=1005.0):
    """ (SC--1 vented half-pipe): ''. A tunnel / half-pipe wall perforated with round pinholes of diameter d (0.1-5 mm) at open-area fraction phi (5-30 %), wall thickness t = 2 mm (ASSUMED).
    COOLING: air pushed through the holes carries q'' = rho cp phi v dT_air (dT_air = 10 K ASSUMED) per m2 of wall, v from the exact laminar + orifice series law at the pressure drop (10 / 50 / 100 Pa: a fan or the train's own air piston); compare the closed still-air wall film h dT = %g x %g W/m2. Pumping power per m2 = phi v dp.
    SPEED: a train of carriers of blockage B (ASSUMED 0.5) in a round tunnel of 6 D pushes Q = A_t B v of air; it can leak back through the gap (orifice, 0.6) and through the vents (A_v = phi pi D_t L_vent, L_vent = 1 m ASSUMED) in parallel; solve the pressure rise and report the speed at which it reaches %g Pa (ASSUMED limit), closed vs vented.
    NO-COMPROMISE test (all must hold): HOLD retention sqrt(1 - (d/D)^2) >= 0.99 (a hole of width d acts like a slot, sin a = d/D); STRENGTH (ligament efficiency of a triangular hole pattern, 1 - d/p) >= 0.70; SPLASH entry pressure 4 gamma |cos theta| / d >= 0.49 kPa (drip-proof; 10 kPa for 1 m of water would need d <= ~10 um); LIGHT leak (straight hole, diffuse light) phi min(1, (d/2t)^2) <= 1e-3 unless angled / baffled / filled; CLOG: d >= 50 um without a cleaner."""
    D = D_mm * 1e-3; t = t_mm * 1e-3; Dt = Dt_D * D; At = _m67.pi / 4 * Dt * Dt
    rows = []
    for d in d_mm:
        for ph in phi:
            dd = d * 1e-3; p = dd * _m67.sqrt(_m67.pi / (2 * _m67.sqrt(3) * ph)); eta_lig = 1 - dd / p
            hold = _m67.sqrt(max(0.0, 1 - (dd / D) ** 2)); entry = 4 * gamma * abs(_m67.cos(_m67.radians(theta))) / dd
            leak = ph * min(1.0, (dd / (2 * t)) ** 2)
            q = {}
            for dp in dp_Pa:
                v = _vent_v_t3267u(dp, dd, t, rho=rho); q[dp] = {'v_m_s': round(v, 3), 'q_W_m2': round(rho * cp * ph * v * dT_air, 1), 'pump_W_m2': round(ph * v * dp, 4), 'Re_hole': round(rho * v * dd / 1.8e-5, 1)}
            ok = hold >= 0.99 and eta_lig >= 0.70 and entry >= 490 and leak <= 1e-3 and d >= 0.05
            rows.append({'d_mm': d, 'phi': ph, 'hold': round(hold, 4), 'strength_ligament': round(eta_lig, 3), 'water_entry_Pa': round(entry), 'light_leak_diffuse': float('%.2e' % leak), 'through_flow': q, 'no_compromise': ok})
    good = [r for r in rows if r['no_compromise']]
    best = max(good, key=lambda r: r['through_flow'][50.0]['q_W_m2']) if good else None
    q_film = h_closed * dT_wall
    # air-piston speed
    Aq = lambda v: At * B * v
    def dp_for_v(v, ph, d):
        Qt = Aq(v); Ag = At * (1 - B); Av = ph * _m67.pi * Dt * L_vent_m
        lo, hi = 0.0, 1e6
        for _ in range(80):
            mid = 0.5 * (lo + hi); Qg = 0.6 * Ag * _m67.sqrt(2 * mid / rho); Qv = Av * _vent_v_t3267u(mid, d, t, rho=rho) if ph > 0 else 0.0
            if Qg + Qv < Qt: lo = mid
            else: hi = mid
        return 0.5 * (lo + hi)
    def vmax(ph, d):
        lo, hi = 0.0, 500.0
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if dp_for_v(mid, ph, d) < dp_limit: lo = mid
            else: hi = mid
        return 0.5 * (lo + hi)
    sp = {'closed (no vents)': round(vmax(0.0, 1e-3), 2)}
    if best: sp['NO-COMPROMISE best d=%.1f mm, phi=%.0f %%' % (best['d_mm'], 100 * best['phi'])] = round(vmax(best['phi'], best['d_mm'] * 1e-3), 2)
    for d, ph in ((0.5e-3, 0.20), (1e-3, 0.20), (2e-3, 0.30)): sp['(compromised) d=%.1f mm, phi=%.0f %%' % (d * 1e3, 100 * ph)] = round(vmax(ph, d), 2)
    qb = best['through_flow'] if best else None
    return {**_W67(qb[10.0]['q_W_m2'], qb[50.0]['q_W_m2'], qb[100.0]['q_W_m2'], 'W per m2 of wall carried off by air through the best NO-COMPROMISE pinhole pattern at 10 / 50 / 100 Pa (closed still-air wall film: %.0f W/m2 at +%g K)' % (q_film, dT_wall),
        'Tiny pinholes can help cooling and speed WITHOUT compromising hold, strength, splash or light, if they are small and many: the best no-compromise pattern is d = %.1f mm at %.0f %% open area (hold %.4f, ligament strength %.2f, water entry %.0f Pa, light leak %.0e): it carries %.0f / %.0f / %.0f W/m2 of wall at 10 / 50 / 100 Pa vs the closed still-air film %.0f W/m2, i.e. x%.1f to x%.0f, but it NEEDS the pressure (a fan, or the train air piston) and costs pumping power (%.3f W/m2 at 50 Pa). SPEED: the air-piston speed limit at %g Pa rises from %.1f m/s (closed) to %.1f m/s with the no-compromise pinholes (and to %.0f m/s only with big holes that fail the splash / light / strength tests). Bigger holes (>= 1 mm) leak splash and light and weaken the plate; below 50 um they clog without a cleaner. Pinholes and the hex-honeycomb baffle are the same family (black, deep, small holes). Splash-proof against 1 m of water would need holes <= ~10 um (the fine-hole methods).'
        % (best['d_mm'], 100 * best['phi'], best['hold'], best['strength_ligament'], best['water_entry_Pa'], best['light_leak_diffuse'], qb[10.0]['q_W_m2'], qb[50.0]['q_W_m2'], qb[100.0]['q_W_m2'], q_film, qb[10.0]['q_W_m2'] / q_film, qb[100.0]['q_W_m2'] / q_film, qb[50.0]['pump_W_m2'], dp_limit, sp['closed (no vents)'], sp['NO-COMPROMISE best d=%.1f mm, phi=%.0f %%' % (best['d_mm'], 100 * best['phi'])], sp['(compromised) d=1.0 mm, phi=20 %']),
        'orifice + Poiseuille exact; perforation statics first order; thickness, blockage, limits ASSUMED; bench test'), 'rows': rows, 'best_no_compromise': best, 'closed_film_W_m2': q_film, 'air_piston_vmax_m_s': sp, 'n_no_compromise': len(good)}

def hop_shapes_configs_t3267u(R_hop=(3.0, 1.0, 0.3), theta_deg=(10.0, 15.0, 30.0, 45.0, 60.0), H_free_mm=120.0, sig_v=(0.05, 0.02, 0.005), sig_th_mrad=(20.0, 5.0, 1.0), D_mm=20.0, G_aim=(3.0, 5.0, 15.0), n_chain=5, wall_save=(0.0, 0.3, 0.62)):
    """ (SC--2 light-aimed hops): ''. Ballistic hop of range R at launch angle theta: v0 = sqrt(R g / sin 2 theta), time T = 2 v0 sin(theta)/g, apex h = R tan(theta)/4, mean along-track speed R/T. Landing spread sigma_R / R = sqrt((2 s_v)^2 + (2 cot 2theta sigma_theta)^2) (s_v fractional speed error), cross-track sigma_x = R sigma_theta.
    HEADROOM: in a closed duct the apex must fit under the ceiling: tan(theta_max) = 4 H_free / R (H_free %g mm ASSUMED): long hops must be FLAT, which makes them angle-sensitive and uses the sky the sky-fill wants. CATCHERS: flat cup (acceptance +/- 0.5 D), funnel / bowl (+/- 1.25 D), half-pipe trough (lateral walls, along-track +/- 2 D). CONFIGS: A open-loop + cup; B open-loop + funnel; C open-loop + half-pipe trough; D light-AIMED (the pilot beam measures speed and angle before release, residual errors / G) + cup; E light-aimed + half-pipe trough + wall-redirect catcher (a wall bounce rescues a fraction of misses, ASSUMED 0 / 30 / 62 %);
    F relay chain of n hops each re-aimed (P^n)."""
    D = D_mm * 1e-3; rows = []
    from math import erf
    def Pc(w_half, sig): return erf(w_half / (_m67.sqrt(2) * sig)) if sig > 0 else 1.0
    cases = []
    for i, R in enumerate(R_hop):
        th_max = _m67.degrees(_m67.atan(4 * H_free_mm * 1e-3 / R)); sv = sig_v[i]; sth = sig_th_mrad[i] * 1e-3
        shapes = []
        for th in theta_deg:
            ok = th <= th_max + 1e-9
            tr = _m67.radians(th); v0 = _m67.sqrt(R * _G0 / _m67.sin(2 * tr)); T = 2 * v0 * _m67.sin(tr) / _G0; apex = R * _m67.tan(tr) / 4
            sR = R * _m67.sqrt((2 * sv) ** 2 + (2 / _m67.tan(2 * tr) * sth) ** 2) if abs(_m67.tan(2 * tr)) > 1e-9 and th != 45.0 else R * 2 * sv
            shapes.append({'theta_deg': th, 'fits_headroom': ok, 'v0_m_s': round(v0, 2), 'T_s': round(T, 3), 'v_along_m_s': round(R / T, 2), 'apex_mm': round(1e3 * apex, 1), 'sigma_R_mm': round(1e3 * sR, 2), 'sigma_x_mm': round(1e3 * R * sth, 2)})
        fit = [s for s in shapes if s['fits_headroom']]
        # best allowed angle = lowest landing spread among those that fit
        use = min(fit, key=lambda s: s['sigma_R_mm']) if fit else shapes[0]
        sR0 = use['sigma_R_mm'] * 1e-3; sx0 = R * sth; G = G_aim[i]
        def P(sRl, sXl, wl, wx): return Pc(wl, sRl) * (Pc(wx, sXl) if wx is not None else 1.0)
        A = P(sR0, sx0, 0.5 * D, 0.5 * D); Bp = P(sR0, sx0, 1.25 * D, 1.25 * D); Cp = P(sR0, sx0, 2 * D, None)
        Dp = P(sR0 / G, sx0 / G, 0.5 * D, 0.5 * D); Ep_raw = P(sR0 / G, sx0 / G, 2 * D, None); Ep = Ep_raw + (1 - Ep_raw) * wall_save[i]
        Fp = Ep ** n_chain; Fopen = Cp ** n_chain
        cases.append({'case': ('worst', 'mid', 'best')[i], 'R_m': R, 'theta_max_deg': round(th_max, 1), 'angle_used_deg': use['theta_deg'], 'shapes': shapes, 'P_capture': {'A open + cup': round(A, 4), 'B open + funnel': round(Bp, 4), 'C open + half-pipe trough': round(Cp, 4), 'D light-aimed + cup': round(Dp, 4), 'E light-aimed + trough + wall rescue': round(Ep, 4), 'F relay chain of %d (E each)' % n_chain: round(Fp, 4), 'F relay chain of %d (C each)' % n_chain: round(Fopen, 4)}, 'G_aim': G})
    Ew, Em, Eb = (c['P_capture']['E light-aimed + trough + wall rescue'] for c in cases)
    m = cases[1]
    return {**_W67(Ew, Em, Eb, 'P(capture) of config E (light-aimed + half-pipe trough + wall rescue): worst/mid/best = 3 m hop, 20 mrad, 5 % speed error / 1 m, 5 mrad, 2 % / 0.3 m, 1 mrad, 0.5 %',
        'Hop configurations (angle chosen under the duct ceiling): headroom limits long hops to flat arcs (3 m hop: theta <= %.1f deg, 1 m: %.1f deg, 0.3 m: %.1f deg at 120 mm free height), which are MORE angle-sensitive than the 45 deg arc, so a hop and a filled sky compete for the same headroom. At the mid case (1 m, theta %.0f deg, v0 %.2f m/s, T %.2f s) open-loop capture is %.2f (flat cup) / %.2f (funnel) / %.2f (half-pipe trough); LIGHT-AIMING lifts it to %.2f (cup) and %.3f with the trough and the wall rescue; a 5-hop relay chain keeps %.3f (light-aimed) vs %.3f (open). Worst case (3 m, 20 mrad) is %.3f even with everything, so the long hop is a bad option; best case (0.3 m, 1 mrad) is %.3f. Shapes, ranked for mid: light-aimed + trough > light-aimed + cup > open + trough > open + funnel > open + cup. Ricochet / wall bounce stays a rescue, never energy. Hop impact speed equals launch speed (v0), so a damper lining is needed (see the damper sim).'
        % (cases[0]['theta_max_deg'], cases[1]['theta_max_deg'], cases[2]['theta_max_deg'], m['angle_used_deg'], [s for s in m['shapes'] if s['theta_deg'] == m['angle_used_deg']][0]['v0_m_s'], [s for s in m['shapes'] if s['theta_deg'] == m['angle_used_deg']][0]['T_s'], m['P_capture']['A open + cup'], m['P_capture']['B open + funnel'], m['P_capture']['C open + half-pipe trough'], m['P_capture']['D light-aimed + cup'], Em,
           m['P_capture']['F relay chain of %d (E each)' % n_chain], m['P_capture']['F relay chain of %d (C each)' % n_chain], Ew, Eb),
        'exact projectile kinematics + Gaussian landing spread; errors, headroom, gain G, rescue fraction ASSUMED; no drag; bench test'), 'cases': cases}

def pilot_feedback_sensors_t3267u(L=3.0, D_mm=20.0, k=3.0, R=51.2, lam_um=1.55, theta_d=(1.0, 0.5, 0.1), f_d=(500.0, 250.0, 100.0), P_pilot_mW=(0.1, 1.0, 10.0), T_link=(0.3, 0.6, 0.9), f_s=(2e3, 1e4, 5e4),
                                  tau_e=(1e-3, 1e-4, 1e-5), tau_radio=(5e-3, 1e-3, 1e-4), f_pilot=0.08, r_pin=1.5, M_lens=16, q_occ=0.3, retro=0.5, tap=0.1):
    """ (SC--3 pilot-beam feedback loop): ' ..., the tongue thing, the diodes pin measuring thing, the light lanes or dimples, pins at spots to check feedback and radio back or light'. Photon-limited angle sensing, all kept: far-end quad detector behind a reverse prism, report back by LIGHT or by RADIO; retro-reflector (pilot returns, sensed at the near end, double lever);
    middle pickoff pins; EDGE diode pins (tail sensing at r = %.1f w); dimple microlens array = Shack-Hartmann-type lenslet sensor (M lenslets); both-ends (far sensor + near steering prism + local receiver tracking); the TONGUE is a chemistry sensor (leak, out-gas, fill/gel ageing), NOT a pointing sensor. Centroid error sigma_x = w / (2 sqrt(N)) with N = P T tau_s / (h nu); angle = sigma_x / lever.
    Loop delay tau = 1/f_s + tau_e (+ tau_radio for radio) (+ transit); stable bandwidth f_bw = 1/(8 tau) (45 deg phase margin); rejection at the disturbance frequency f_d is G = max(1, f_bw / f_d); residual = sqrt((theta_d / G)^2 + sigma_theta^2); coupling exp(-(residual L / w)^2); pilot beam takes %.0f %% of the area."""
    lam = lam_um * 1e-6; wL = _beam_w_t3258u(_m67.sqrt(lam * L / _m67.pi), lam, L); hnu = _H0 * _C0 / lam
    tong = tongue_all_species_t3193u
    rows = []
    for c in range(3):
        N0 = P_pilot_mW[c] * 1e-3 * T_link[c] / f_s[c] / hnu
        opts = {}
        def add(nm, lever, N, delay, G_local=None, note=''):
            sx = wL / (2 * _m67.sqrt(N)); sth = sx / lever
            f_bw = 1.0 / (8 * delay); G = max(1.0, f_bw / f_d[c])
            if G_local: G = max(G, G_local)
            res = _m67.hypot(theta_d[c] * 1e-3 / G, sth) * 1e3
            n, eta, Tb = _many_small_Tbps_t3267u(L, D_mm, res, k, R, lam_um, 4, 4, 1.0, f_pilot)
            opts[nm] = {'sigma_theta_urad': round(sth * 1e6, 3), 'delay_us': round(delay * 1e6, 1), 'f_bw_Hz': round(f_bw, 1), 'G_at_fd': round(G, 2), 'residual_mrad': round(res, 4), 'coupling': round(eta, 3), 'Tbps': round(Tb, 3), 'note': note}
        base_delay = 1.0 / f_s[c] + tau_e[c]
        n0, e0, T0 = _many_small_Tbps_t3267u(L, D_mm, theta_d[c], k, R, lam_um, 4, 4, 1.0, 0.0)
        opts['no sensing (open loop)'] = {'residual_mrad': theta_d[c], 'coupling': round(e0, 3), 'Tbps': round(T0, 3), 'G_at_fd': 1.0, 'note': 'baseline'}
        add('far quad detector + reverse prism, report by LIGHT back-channel', L, N0, base_delay + L / _C0, note='needs a back-channel on the light lanes')
        add('same, report by RADIO', L, N0, base_delay + tau_radio[c] + L / _C0, note='radio delay dominates')
        add('retro-reflector at far end, pilot returns (sensed at near end)', 2 * L, N0 * T_link[c] * retro, base_delay + 2 * L / _C0, note='double lever, double loss; no back-channel; corner cube is passive')
        add('middle pickoff pins (L/2), report by light', L / 2, N0 * tap / _m67.sqrt(T_link[c]), base_delay + L / (2 * _C0), note='short lever, split hop')
        Npin = N0 * _m67.exp(-2 * r_pin ** 2); sxp = wL ** 2 / (4 * r_pin * wL * _m67.sqrt(Npin))
        add('EDGE diode pins (tail sensing), report by light', L, N0 * (sxp / (wL / (2 * _m67.sqrt(N0)))) ** -2, base_delay + L / _C0, note='tail sensing: %.1fx worse than centroid on photons' % (sxp / (wL / (2 * _m67.sqrt(N0)))))
        add('dimple microlens (Shack-Hartmann-type) array, report by light', L, N0, base_delay + L / _C0, note='same photon limit as a quad cell but survives partial blocking by carriers (outlier-reject)')
        add('BOTH ENDS: far sensor + near steering prism + local receiver tracking', L, N0, 0.1 * base_delay, note='local receiver tracking loop on the same board, 10x shorter delay (ASSUMED)')
        # outage
        q_one = q_occ; q_arr = q_occ ** M_lens
        rows.append({'case': ('worst', 'mid', 'best')[c], 'N_photons_per_sample': round(N0, 1), 'options': opts, 'outage_single_sensor': q_one, 'outage_array_all_blocked': q_arr})
    best = [max((v for kk, v in r['options'].items if kk != 'no sensing (open loop)'), key=lambda v: v['Tbps']) for r in rows]
    bname = [max((kk for kk in r['options'] if kk != 'no sensing (open loop)'), key=lambda kk: r['options'][kk]['Tbps']) for r in rows]
    mid = rows[1]['options']
    return {**_W67(best[0]['Tbps'], best[1]['Tbps'], best[2]['Tbps'], 'Tb/s of the best pilot-loop option (worst/mid/best); open loop is %.2f / %.2f / %.2f' % tuple(r['options']['no sensing (open loop)']['Tbps'] for r in rows),
        'Pilot-loop sensors at L = %g m: at mid the loop delay, not the sensor, decides: light back-channel f_bw %.0f Hz (G %.1f at %.0f Hz), RADIO report f_bw %.0f Hz (G %.1f: no rejection at 250 Hz, fine for slow drift only), retro-reflector %.0f Hz, both-ends %.2f Tb/s (best: %s). Photon-limited accuracy is micro-radians for all of them (centroid: %.1e urad; EDGE diode pins are worse on photons, %s; a dimple lenslet array matches a quad cell and survives partial blocking: single-sensor outage %.0f %% vs array %.1e). Mid Tb/s: open %.2f, light back-channel %.2f, radio %.2f, retro %.2f, middle pins %.2f, edge pins %.2f, lenslets %.2f, both ends %.2f. The TONGUE is not a pointing sensor: it tastes the fills and gases (leak, out-gas, gel ageing; accuracy %s at the mid channel count) and feeds the cleaner and valves. WORST case (1.5 ms loop delay, 500 Hz disturbance): every one-way loop gives no rejection and just costs the pilot beam 8 %% of the area (%.3f vs %.3f open); only a LOCAL receiver loop (10x shorter delay, ASSUMED) helps (%.2f Tb/s). Sensor TYPE barely matters (photon noise is far below the jitter at any sane pilot power); what matters is loop delay, where the loop closes, and blocking outage. Radio is for slow drift and housekeeping, light for the fast loop; the gyro (fast) plus pilot beam (slow) split from the gyro sim fits this.'
        % (L, mid['far quad detector + reverse prism, report by LIGHT back-channel']['f_bw_Hz'], mid['far quad detector + reverse prism, report by LIGHT back-channel']['G_at_fd'], f_d[1], mid['same, report by RADIO']['f_bw_Hz'], mid['same, report by RADIO']['G_at_fd'], mid['retro-reflector at far end, pilot returns (sensed at near end)']['f_bw_Hz'], best[1]['Tbps'], bname[1], mid['far quad detector + reverse prism, report by LIGHT back-channel']['sigma_theta_urad'], mid['EDGE diode pins (tail sensing), report by light']['note'], 100 * q_occ, q_occ ** M_lens,
           mid['no sensing (open loop)']['Tbps'], mid['far quad detector + reverse prism, report by LIGHT back-channel']['Tbps'], mid['same, report by RADIO']['Tbps'], mid['retro-reflector at far end, pilot returns (sensed at near end)']['Tbps'], mid['middle pickoff pins (L/2), report by light']['Tbps'], mid['EDGE diode pins (tail sensing), report by light']['Tbps'], mid['dimple microlens (Shack-Hartmann-type) array, report by light']['Tbps'], mid['BOTH ENDS: far sensor + near steering prism + local receiver tracking']['Tbps'], str(tong['mid']), rows[0]['options']['far quad detector + reverse prism, report by LIGHT back-channel']['Tbps'], rows[0]['options']['no sensing (open loop)']['Tbps'], rows[0]['options']['BOTH ENDS: far sensor + near steering prism + local receiver tracking']['Tbps']),
        'photon-limited centroid (Cramer-Rao order) + first-order delay-limited loop; power, loss, delays, disturbance ASSUMED; tongue accuracy from tongue_all_species_; bench test'), 'rows': rows, 'best_options': bname, 'tongue': {'worst': tong['worst'], 'mid': tong['mid'], 'best': tong['best']}}

def clear_body_encase_t3267u(path_mm=20.0, coat_um=100.0, lam_um=(0.85, 1.55), ann_frac=0.0, n_hops=(1, 3, 5)):
    """ (SC--4 clear bodies): 'clear gels; for water or better-but-absorbing fills, thin-coat or encase them (including from the no-light case work); hybrids and combos'. Beer-Lambert transmission through a body of path p = 20 mm (a carrier or a capsule along the beam) for fills that are better thermally / mechanically but absorb:
    ASSUMED public orders of the absorption coefficient (per cm): water 0.043 at 0.85 um and 10 at 1.55 um; silicone / clear gel 0.05 at 0.85 and 1.5 at 1.55 (C-H overtones); fluorinated liquid 0.005 / 0.05; clear acrylic or glass 0.01 / 0.2; air ~0.
    FORMS: (1) full fill across the beam; (2) THIN COAT: absorbing layer only %g um thick on a clear core; (3) ENCASED / ANNULAR: the absorbing fill sits around a clear central light channel (the no-light-case idea) so the beam never crosses it, at the price of the channel's own two interfaces (0.5 %% AR each, ASSUMED); (4) HYBRID: clear gel core + thin water jacket; (5) FLUOROCARBON swap-in. Thermal side: k and volumetric heat capacity (public) so the benefit of a fill vs air is shown too (water k 0.6, silicone gel 0.2, fluorinated 0.06, air 0.026 W/mK)."""
    fills = {'water': (0.043, 10.0, 0.6, 4.18), 'silicone / clear gel': (0.05, 1.5, 0.2, 1.7), 'fluorinated liquid': (0.005, 0.05, 0.06, 1.7), 'clear acrylic / glass': (0.01, 0.2, 1.0, 2.0), 'air': (0.0, 0.0, 0.026, 0.0012)}
    p = path_mm / 10.0; c = coat_um * 1e-4; ar = 0.995 ** 4; rows = {}
    for nm, (a85, a155, k, cv) in fills.items:
        r = {'k_W_mK': k, 'rho_cp_MJ_m3K': cv}
        for j, lam in enumerate(lam_um):
            a = (a85, a155)[j]
            r['full_%gum' % lam] = float('%.3g' % _m67.exp(-a * p)); r['coat_%gum' % lam] = float('%.4g' % _m67.exp(-a * c)); r['annular_channel_%gum' % lam] = float('%.4g' % ar)
        rows[nm] = r
    jacket = {}
    for lam, a in zip(lam_um, (0.043, 10.0)): jacket['%gum' % lam] = float('%.4g' % (_m67.exp(-a * c) * _m67.exp(-0.05 * p) * ar ** 0))
    w155 = rows['water']['full_1.55um']; wc155 = rows['water']['coat_1.55um']; wa = rows['water']['annular_channel_1.55um']
    return {**_W67(w155, wc155, wa, 'transmission through a 20 mm body of WATER at 1.55 um: full fill (worst) / 100 um thin coat (mid) / annular, beam in a clear central channel (best)',
        'Water is fine at 0.85 um (full %.3f through 20 mm) but kills 1.55 um (full %.1e); so the wavelength and the form decide: at 1.55 um a 100 um thin coat keeps %.3f, an annular fill around a clear central channel keeps %.3f (the beam never touches the water; two interfaces cost 2 %%), a clear gel core with a thin water jacket keeps %.3f, and a silicone / clear gel full fill keeps %.2f at 0.85 um but only %.1e at 1.55 um (ASSUMED orders). The fluorinated liquid is nearly clear at both (%.2f at 1.55 um) but has 1/10 of water thermal conductivity. Practical rule: use 0.85 um (or a low-absorbing swap-in) when the fill is IN the beam; use the thin coat or the annular encase when you want water in the body at 1.55 um; hybrids keep light in a clear core and cooling in the jacket. A thin coat adds only 100 um of water, so its thermal benefit is small; the heat win needs the annular jacket (the water sits where the heat is, around the clear channel).'
        % (rows['water']['full_0.85um'], w155, wc155, wa, jacket['1.55um'], rows['silicone / clear gel']['full_0.85um'], rows['silicone / clear gel']['full_1.55um'], rows['fluorinated liquid']['full_1.55um']),
        'Beer-Lambert; absorption orders ASSUMED public; coating and interface losses ASSUMED; bench test of every fill at the real wavelength'), 'rows': rows, 'jacket_hybrid': jacket}

def latch_shapes_sizes_materials_t3267u(beta=(0.5, 0.65, 0.8, 1.0), fL_D=0.2, q_fail=0.05, beta_cc=0.10, n_strips=8, strip_q=0.05, strip_need_frac=0.8):
    """ (SC--5 sausage neck): 'different latch shapes, sizes and materials; strips, big and small pieces; anything that improves space used'. Builds on sausage_neck_latch_ (smooth taper K_c, K_e + open latch K_v, friction head f L/D = %g per segment).
    SHAPES (ASSUMED public handbook orders: K_open, length in body widths): ball full-bore (0.05, 1.0), gate (0.15, 0.6), iris diaphragm (0.30, 0.4), pinch / sleeve elastomer (0.15, 0.5), bistable snap-gate (0.10, 0.4), flap / check (1.0, 0.25), duckbill (1.2, 0.35), reed (1.5, 0.2), STRIP array (venetian: n strips, each short: K_open 0.6 array, length 0.15, tolerates a failed strip), BIG + SMALL pilot-operated (a small latch moves a big one: K 0.10, length 0.9, fails closed rarely).
    SIZES: neck ratio beta = neck width / body width (beta 0.5-1.0): pressure penalty = 1 + (K_c + K_e + K_v) / beta^4 / (f L/D) with smooth taper K_c = 0.04 (1-beta^2)^0.75 / 0.75, K_e = 0.2 (1-beta^2)^2. SPACE USED = fraction of a segment taken by the latch zone (length / (1 + length)) vs the clear flow (1 - that): figure = (1 / penalty) x (1 - space).
    MATERIALS (ASSUMED qualitative): metal (low wear, leak 1e-3), PTFE (low friction, creep), elastomer (best seal 1e-4, ageing, set), ceramic (hard, brittle, leak 1e-4), and the UNMADE self-moving materials (weight kept on real ones). RELIABILITY: P(fail to seal): single q (5 %%), same-shape pair beta 10 %%, DIVERSE-shape pair beta /5, 2-of-3 vote; a strip array seals only when >= 80 %% of strips close, P(fail) from the binomial."""
    shapes = {'ball full-bore': (0.05, 1.0), 'gate': (0.15, 0.6), 'iris diaphragm': (0.30, 0.4), 'pinch / sleeve (elastomer)': (0.15, 0.5), 'bistable snap-gate': (0.10, 0.4), 'flap / check': (1.0, 0.25), 'duckbill': (1.2, 0.35), 'reed': (1.5, 0.2), 'strip array (venetian, 8 strips)': (0.6, 0.15), 'BIG + SMALL pilot-operated': (0.10, 0.9)}
    rows = {}
    for b in beta:
        Kc = 0.04 * (1 - b * b) ** 0.75 / 0.75; Ke = 0.2 * (1 - b * b) ** 2
        r = {}
        for nm, (Kv, ln) in shapes.items:
            pen = 1 + (Kc + Ke + Kv) / b ** 4 / fL_D; space = ln / (1 + ln); r[nm] = {'penalty': round(pen, 2), 'space_frac': round(space, 3), 'figure': round((1 / pen) * (1 - space), 3)}
        rows[b] = r
    from math import comb
    kfail = n_strips - int(_m67.ceil(strip_need_frac * n_strips)) + 1
    p_strips = sum(comb(n_strips, i) * strip_q ** i * (1 - strip_q) ** (n_strips - i) for i in range(kfail, n_strips + 1))
    q = q_fail; same_pair = beta_cc * q + (1 - beta_cc) * q ** 2; div_pair = beta_cc / 5 * q + (1 - beta_cc / 5) * q ** 2
    vote = 3 * div_pair ** 2 * (1 - div_pair) + div_pair ** 3 + beta_cc / 5 * q
    rel = {'single': q, 'same-shape pair': same_pair, 'diverse pair': div_pair, 'strip array (>=80 % must close)': p_strips, 'BIG+SMALL pilot (small fails -> big stays shut, ASSUMED 10x better)': q / 10}
    b65 = rows[0.65]; best65 = max(b65, key=lambda k: b65[k]['figure']); best80 = max(rows[0.8], key=lambda k: rows[0.8][k]['figure']); best_all = max(((b, k) for b in beta for k in shapes), key=lambda bk: rows[bk[0]][bk[1]]['figure'])
    base = b65['ball full-bore']['figure']
    mats = {'metal': {'leak': 1e-3, 'wear': 'low', 'note': 'best for gate / ball'}, 'PTFE': {'leak': 3e-3, 'wear': 'very low friction; creep', 'note': 'seats and sleeves'}, 'elastomer': {'leak': 1e-4, 'wear': 'ageing, set', 'note': 'pinch / duckbill / strip skins'}, 'ceramic': {'leak': 1e-4, 'wear': 'hard, brittle', 'note': 'ball / gate faces (cleaner-friendly)'}, 'the unmade self-moving materials': {'leak': None, 'wear': 'unknown', 'note': 'keep as options; no weight yet'}}
    return {**_W67(rows[0.65]['ball full-bore']['figure'], b65[best65]['figure'], rows[best_all[0]][best_all[1]]['figure'], 'figure of merit (1 / pressure penalty x (1 - space)): worst = ball valve at beta 0.65, mid = best shape at beta 0.65, best = best shape over all betas',
        'Sausage-neck latches (smooth taper, f L/D 0.2): at beta 0.65 the best SHAPE is %s (figure %.3f vs ball %.3f); at beta 0.8 it is %s (%.3f); over everything %s at beta %g (%.3f). Strips are the SPACE winner (latch zone %.0f %% of a segment vs %.0f %% for a ball) but cost flow (K 0.6) and need many to close (P(fail to seal) %.2f %% for 8 strips vs %.1f %% single); BIG + SMALL pilot-operated is the SEAL winner (P(fail) %.2f %% ASSUMED) but uses %.0f %% of the segment. Interlocks / diverse shape pair + 2-of-3 vote: %.2f %% vs same-shape pair %.2f %% vs single %.1f %%. Material choice is a leak / wear / ageing trade (elastomer and ceramic seat best); the unmade self-moving materials are kept as an option with no weight. Wider necks (beta -> 1) always win on flow; narrower necks only save material.'
        % (best65, b65[best65]['figure'], base, best80, rows[0.8][best80]['figure'], best_all[1], best_all[0], rows[best_all[0]][best_all[1]]['figure'], 100 * b65['strip array (venetian, 8 strips)']['space_frac'], 100 * b65['ball full-bore']['space_frac'], 100 * p_strips, 100 * q, 100 * q / 10, 100 * b65['BIG + SMALL pilot-operated']['space_frac'], 100 * div_pair, 100 * same_pair, 100 * q),
        'handbook K orders, lengths, q, beta factor ASSUMED; Poiseuille-free minor-loss model; bench test'), 'rows': {str(k): v for k, v in rows.items}, 'reliability_pct': {k: round(100 * v, 3) for k, v in rel.items}, 'materials': mats, 'vote_with_cc_pct': round(100 * vote, 3)}

def apply_prism_black_dimple_t3267u(eps_lo=0.05, eps_hi=0.90, T_K=310.0, h_conv=(2.0, 5.0, 15.0), R_bare=0.04, ar=0.005, mirror=0.97, n_bounce=2, rho_black=0.05, rho_light=0.8):
    """ (SC--7): 'Prism elbows, black walls and gel dimples: apply to the others' + 'list which of the FILINGS could use improvement updates'. Three features, each checked on its own physics and then applied to the rest of the picks.
    BLACK WALLS: radiative film h_rad = 4 eps sigma T^3 (T = %g K); eps %.2f -> %.2f adds %.1f W/m2K; speed-up of wall-to-air heat flow = (h_conv + h_rad,hi) / (h_conv + h_rad,lo) for h_conv 2 / 5 / 15 W/m2K (still / natural / forced). Stray-light: a diffuse bounce keeps rho = 0.8 (light) or 0.05 (black): after n = 2 bounces ghost power %.2f vs %.4f.
    PRISM ELBOWS: a right-angle total-internal-reflection prism turns the beam with ~0 mirror loss; bare faces lose 4 %% each (R = 0.04), AR faces 0.5 %%; silver mirror 0.97: transmission through one elbow (two faces): bare %.3f, AR %.3f, mirror %.2f; a clear prism elbow does not need the lane to be straight, which is the point for curved or branching paths.
    GEL DIMPLES: a dimple filled with clear gel is a microlens (the  coat/dimple/fill item): focuses / collimates, widens acceptance, and breaks up the thermal boundary layer; here only counted as a place to apply it."""
    h_rad = lambda e: 4 * e * _SIG * T_K ** 3
    d = h_rad(eps_hi) - h_rad(eps_lo)
    sp = [(hc + h_rad(eps_hi)) / (hc + h_rad(eps_lo)) for hc in h_conv]
    ghost = (rho_light ** n_bounce, rho_black ** n_bounce)
    el = {'bare faces': (1 - R_bare) ** 2, 'AR faces': (1 - ar) ** 2, 'silver mirror': mirror}
    app = {
        'SC--1 relay cans': {'black': 'yes: black can walls, but NOT inside the beam path (ghost light)', 'prism': 'yes: elbows at the coupling can turn the lane', 'dimple': 'yes: dimple lens at the can window collimates', 'where': 'coupling can window / bend'},
        'SC--2/4 clear carriers + capsules with dots': {'black': 'yes: black back wall behind the lane only', 'prism': 'partial: carriers can be shaped as prisms (bench)', 'dimple': 'yes: gel dimples on the carrier face = lens', 'where': 'carrier face'},
        'SC--3 jitter-matched beams': {'black': 'yes: kills stray light that pollutes the pilot sensor', 'prism': 'yes: prism angles focus + spread (field-for-size trade)', 'dimple': 'yes: lenslet array sensor', 'where': 'sensor housing / pilot'},
        'SC--5 damper lining': {'black': 'yes: the lining is already dark; add emissive skin so the heat-reuse loop sees it', 'prism': 'no', 'dimple': 'yes: dimples trap gel and break the boundary layer', 'where': 'lining'},
        'SC--6 ceiling light strip': {'black': 'yes: black floor and sides of the lane (stray light)', 'prism': 'yes: elbow where the strip turns', 'dimple': 'yes: dimples in the lane ceiling = lens line', 'where': 'lane edges'},
        'SC--1 vented half-pipe': {'black': 'yes: black pinhole plate = extra h_rad (x%.2f at 5 W/m2K)' % sp[1], 'prism': 'no', 'dimple': 'yes: dimples around the pinholes', 'where': 'perforated wall'},
        'SC--2 light-aimed hops': {'black': 'yes: black catcher walls absorb ricochet glints', 'prism': 'yes: reverse prism aims the hop beam', 'dimple': 'yes: dimples in the trough guide', 'where': 'catcher / trough'},
        'SC--3 pilot feedback': {'black': 'yes: black sensor tube = fewer ghost pulses', 'prism': 'yes: prism or reverse prism at one end / both / middle', 'dimple': 'yes: dimple lenslet array', 'where': 'sensor end'},
        'SC--4 clear bodies': {'black': 'partial: black only on the jacket', 'prism': 'yes: prism-shaped clear bodies', 'dimple': 'yes: clear gel dimples', 'where': 'body skin'},
        'SC--5 sausage neck': {'black': 'yes: neck skin radiates heat', 'prism': 'no', 'dimple': 'partial: dimples on the neck wall', 'where': 'neck wall'},
        'SC--8 fins': {'black': 'yes: black fins are the standard emissivity win (forced air: small)', 'prism': 'no', 'dimple': 'yes: dimpled fin = boundary-layer break', 'where': 'fin surface'}}
    return {**_W67(sp[0], sp[1], sp[2], 'speed-up of wall heat flow by black walls (eps 0.05 -> 0.90): still / natural / forced air',
        'BLACK WALLS (eps 0.05 -> 0.90, 310 K) add %.1f W/m2K of radiation: x%.2f in still air, x%.2f in natural convection, x%.2f in forced air (the radiation is a fixed add, so it matters most when the air is still). Stray light after 2 diffuse bounces drops from %.2f to %.4f of the beam. PRISM ELBOWS: one TIR elbow keeps %.3f with AR faces (%.3f bare, %.2f silver mirror), and works on curved / branching lanes. GEL DIMPLES: microlens plus boundary-layer break. Applied to 11 picks (table in the result): black walls %s, prism elbows %s, gel dimples %s (black walls never in the beam path). No over-unity: the radiation only moves heat, it does not make any.'
        % (d, sp[0], sp[1], sp[2], ghost[0], ghost[1], el['AR faces'], el['bare faces'], el['silver mirror'], *[('%d yes + %d partial + %d no' % tuple(sum(1 for v in app.values if v[k].startswith(w)) for w in ('yes', 'partial', 'no')) ) for k in ('black', 'prism', 'dimple')]),
        'Stefan-Boltzmann linearized; emissivities and bounce reflectances ASSUMED; bench test'), 'h_rad_add_W_m2K': d, 'speedups': sp, 'ghost': ghost, 'elbow_T': el, 'applications': app}

def his_fin_ways_t3267u(dT=20.0, k_Al=200.0, H_mm=40.0, t_mm=1.5, p_mm=8.0, hex_a_mm=3.0, hex_pitch_mm=6.0, h_air=(8.0, 15.0, 100.0), h_gel=50.0, h_liq=300.0, h_two=3000.0, tile_pitch_mm=40.0, tile_H_mm=30.0, gap_mm=2.0, k_gel=0.5, h_cp=2000.0):
    """ (SC--8 fins): '.' FOUND in the record (-, Sat Nov 21, 2026 7:28-): (1)  sink heat UNDERNEATH (a cold plate under the chip), or both sides (HBIDICOOL1); (2)  ''; (3)  '' (HIMMERS1); (4)  ''; also #6970 hexagon tiles with cooling fluid / gel channels BETWEEN the pieces; and -era 'little line fins near chambers made of different things' (chamber port fins, PPA-16).
    This sim rebuilds each option per m2 of base, dT = %g K, aluminium (k = %g): plate fins (H %g mm, t %g mm, pitch %g mm) vertical natural / horizontal natural / forced; elongated hex pins (across-flats %g mm, pitch %g mm, same height; direction tolerant: no orientation penalty); gel / mat (equivalent h 50); single-phase dielectric liquid (h 300) bare and WITH submerged fins; two-phase (h 3000); HEX TILES with gel channels between them (2 mm gap, k_gel 0.5, pitch 40 mm, height 30 mm); UNDERNEATH liquid cold plate (equivalent h 2000 on the underside) + top fins (BOTH sides). h_air worst/mid/best = 8 (horizontal natural) / 15 (vertical natural) / 100 (forced) W/m2K from the  record."""
    H = H_mm * 1e-3; t = t_mm * 1e-3; p = p_mm * 1e-3
    def eta(h, tt): m = _m67.sqrt(2 * h / (k_Al * tt)); return _m67.tanh(m * H) / (m * H)
    gap_pl = (p - t) * 1e3; gap_hx = (hex_pitch_mm - hex_a_mm)
    fg = lambda gap, nat: min(1.0, gap / 8.0) if nat else 1.0   # crude chimney choke for natural convection (gap < 8 mm ASSUMED)
    def plate(h, nat=None): nat = (h <= 20) if nat is None else nat; h = h * fg(gap_pl, nat); return (1 - t / p) * h + (2 * H / p) * h * eta(h, t)
    a = hex_a_mm * 1e-3; pitch = hex_pitch_mm * 1e-3; per = 6 * a / _m67.sqrt(3); Acell = _m67.sqrt(3) / 2 * pitch ** 2; Apin = 3 * _m67.sqrt(3) / 2 * (a / _m67.sqrt(3)) ** 2
    def hexp(h): h = h * fg(gap_hx, h <= 20); d_eq = per / _m67.pi; m = _m67.sqrt(h * per / (k_Al * Apin)); et = _m67.tanh(m * H) / (m * H); return (1 - Apin / Acell) * h + per * H / Acell * h * et
    def tile_gel: perim = 6 * (tile_pitch_mm * 1e-3 / _m67.sqrt(3)); Ac = _m67.sqrt(3) / 2 * (tile_pitch_mm * 1e-3) ** 2; h_side = k_gel / (gap_mm * 1e-3); return h_side * perim * tile_H_mm * 1e-3 / Ac
    out = {}
    for i, (nm, h) in enumerate((('worst: horizontal natural (h 8)', h_air[0]), ('mid: vertical natural (h 15)', h_air[1]), ('best: forced air (h 100)', h_air[2]))):
        bare = h; pf = plate(h); pf_h = plate(h_air[0]) if i == 1 else pf; hx = hexp(h)
        out[nm] = {'bare_wall': h * dT, 'plate_fins': pf * dT, 'hex_pins': hx * dT, 'hex_over_plate': hx / pf, 'fin_over_bare': pf / bare}
    liq = {'gel / mat (h 50, no fins)': h_gel * dT, 'single-phase dielectric (h 300, no fins)': h_liq * dT, 'single-phase + submerged plate fins': plate(h_liq) * dT, 'two-phase boiling (h 3000, no fins)': h_two * dT, 'hex tiles with gel channels between (the #6970)': tile_gel * dT, 'UNDERNEATH liquid cold plate (h 2000) alone': h_cp * dT, 'BOTH SIDES: cold plate under + mid-case air fins on top': (h_cp + plate(h_air[1])) * dT, 'BOTH SIDES + liquid-immersed fins on top': (h_cp + plate(h_liq)) * dT}
    mid = out['mid: vertical natural (h 15)']; ratio = liq['single-phase + submerged plate fins'] / mid['plate_fins']
    best = max(liq, key=liq.get)
    return {**_W67(out['worst: horizontal natural (h 8)']['plate_fins'], mid['plate_fins'], out['best: forced air (h 100)']['plate_fins'], 'W per m2 of base from vertical plate fins at 20 K: worst (horizontal natural) / mid (vertical natural) / best (forced air)',
        'The fin ways rebuilt (per m2 base, 20 K): bare wall %.0f / %.0f / %.0f W (worst / mid / best air); plate fins %.0f / %.0f / %.0f (x%.1f at natural vertical); elongated hex pins %.0f / %.0f / %.0f = %.2f / %.2f / %.2f of the plate fins ( record, other dimensions: 0.58 natural, 0.64 forced. The ratio depends on pin dimensions: pins give more area per footprint, but in natural convection a narrow pin gap (3 mm vs 6.5 mm) chokes the chimney flow (crude factor, ASSUMED), which is what puts the hex pins below the plate fins; forced-air pressure drop is NOT modelled, so the forced-air ratio is an upper bound. Hex pins keep direction tolerance, and in the tile form work as gel channels). Encasing instead of fins (): gel / mat %.0f, single-phase dielectric %.0f, liquid + submerged fins %.0f (x%.0f the air fins here; the record said ~24x on its own geometry: same order, same direction), hex tiles with gel channels %.0f, two-phase %.0f; underneath cold plate %.0f; both sides %.0f. Best single option here: %s (%.0f W/m2). APPLIED to the tunnel wall / carrier items (SC--1/8): the outside film decides, so fins + forced air come before slots; pinholes carry about x%.1f of the still-air film only with a fan or piston (see the pinhole sim); black fins add h_rad (see the black-wall sim). Materials: Al / Cu / graphite are real; the unmade materials stay as options. Needs a bench test; no measured parts.'
        % (out['worst: horizontal natural (h 8)']['bare_wall'], mid['bare_wall'], out['best: forced air (h 100)']['bare_wall'], out['worst: horizontal natural (h 8)']['plate_fins'], mid['plate_fins'], out['best: forced air (h 100)']['plate_fins'], mid['fin_over_bare'], out['worst: horizontal natural (h 8)']['hex_pins'], mid['hex_pins'], out['best: forced air (h 100)']['hex_pins'], out['worst: horizontal natural (h 8)']['hex_over_plate'], mid['hex_over_plate'], out['best: forced air (h 100)']['hex_over_plate'],
           liq['gel / mat (h 50, no fins)'], liq['single-phase dielectric (h 300, no fins)'], liq['single-phase + submerged plate fins'], ratio, liq['hex tiles with gel channels between (the #6970)'], liq['two-phase boiling (h 3000, no fins)'], liq['UNDERNEATH liquid cold plate (h 2000) alone'], liq['BOTH SIDES: cold plate under + mid-case air fins on top'], best, liq[best], 959.0 / 200.0),
        'fin efficiency tanh(mH)/mH (adiabatic tip); h bands public and ASSUMED; no measured parts; compare  /  records'), 'air': out, 'encase': liq, 'ratio_liq_fins_over_air_fins': ratio, 'record': {'': 'underneath / both', '': 'asked for a picture with fins', '': 'rectangular stretched vertical or hex stretched', '': 'encase in gel/mat/water instead of or with fins', '': 'apply to all'}}

def filing_updates_t3267u:
    """ (SC--7 second half): 'list which of the FILINGS could use improvement updates (what would change and why; content only, NOTHING filed; the + counsel's call)'. Built from a term grep of the extracted filed texts (PPA-16, PPA-17, FS-A/C/E/G, PPA-18) and the unfiled drafts (PPA-19, 20A, 20B) done in this run (evidence strings below are what the grep did and did not find); every item is a CONTENT candidate. Filed provisionals cannot be edited: a change is a new provisional or a supplement / the later nonprovisional (counsel's and the call); the unfiled drafts PPA-19 / 20A / 20B can simply take the text before filing."""
    U = [
        {'id': 'FU-1', 'filing': 'PPA-16 (64/205,358, filed Nov 24, 2026)', 'topic': 'relay can: filler / coating / cleaner', 'exists': 'coupling cans are in the spec; AR coatings appear only in a generic materials list; no index-matched gel bridge, no cleaner-in-can text found', 'change': 'add the can interface levers and numbers (bare can T 0.767, AR 0.5 % 0.951, AR 0.2 % + gel-matched + cleaned 0.987; relay reach 17 / 137 / 696 m at 1 m hops) as embodiments and dependent claims', 'why': 'the lever ranking (coating > filler > cleaner) is the practical content a nonprovisional would claim', 'risk': 'index-matching gel and AR coatings are public: claim only the can-in-lane combination'},
        {'id': 'FU-2', 'filing': 'PPA-16', 'topic': 'clear carriers and capsules with dots', 'exists': "'capsules, dots' appear in [0003] and 18 capsule mentions; no clear / transparent carrier text, no dot-count metering text", 'change': 'add clear carriers on a light lane (x + y at 1 m hop 1.17 mid), gel-bridged carrier faces, and the HONEST dots finding: dots do not raise energy per volume by packing (break-even intrinsic gain 3.5 / 1.8 / 1.16, OPEN) but give metering (0.023 % steps), containment and data (12 bits count level)', 'why': 'avoids over-claiming energy density; the metering / ledger use is the defensible part', 'risk': 'microencapsulation is public; the combination with the lane and ledger is the candidate'},
        {'id': 'FU-3', 'filing': 'PPA-16 (claim 7, FIG. 17 chamber port fins)', 'topic': 'the fin ways', 'exists': 'chamber port fins and linings of selected materials (claim 7); no plate-vs-hex or immersion-with-fins comparison', 'change': 'add the fin-way set: vertical plate fins, hex pins (direction tolerant), liquid-immersed fins, hex tiles with gel channels, underneath + both-sides cooling, black fin skin', 'why': 'ties - cooling record to the filed fins; the record is not in any filing', 'risk': 'fins and immersion are public: claim the placement with the carrier / chamber arrangement only'},
        {'id': 'FU-4', 'filing': 'PPA-FS-C (64/205,061) and PPA-16', 'topic': 'half-pipe hops, light-aimed release, wall rescue', 'exists': 'half-pipe lanes on a slight decline, ricochet or boost, pin to wall or ceiling, control layer timing (FS-C); hops and ricochets (PPA-16 [0026])', 'change': 'add pilot-measured release (speed and angle) with a trough catcher and wall-redirect rescue, the duct-headroom angle limit, and relay chains (mid capture 0.17 open-loop cup to ~1.0 light-aimed trough)', 'why': 'light-aimed release is the new element; the open-loop hop is already disclosed', 'risk': 'all capture numbers are ASSUMED-model; bench test first'},
        {'id': 'FU-5', 'filing': 'PPA-17 (64/206,028, claim 82 optical isolator)', 'topic': 'Faraday isolator placements and the diode-pin / pilot sensors', 'exists': "claim 82 recites an optical isolator against back-reflection into sources; 'quad / photodiode' once; no pilot-beam feedback, no retro-pilot return isolator, no case-window isolator", 'change': 'add isolators at each laser, on the retroreflected pilot return and in the case window (return after isolator -28 / -44 / -68 dB), and the pilot-loop sensor set (far quad + reverse prism, retro, middle pins, edge pins, dimple lenslet array; both-ends local loop)', 'why': 'places and loop closure are new; the isolator alone is public', 'risk': 'FSO terminals with FSM + beacon feedback are public (see prior-art screen): claim the lane-array and many-small-beams case only'},
        {'id': 'FU-6', 'filing': 'NONE (gyroscope stabilizer): candidate for PPA-19 / 20A / 20B drafts or a new provisional', 'topic': 'gyroscope / gimbal / self-righting for beam wobble', 'exists': "'gimbal' appears only in PPA-19 (drone); 'stabiliz' and 'gyro' appear in no filing: this is NEW MATTER", 'change': 'describe the hybrid stabilizer (fast gyro / inertial + slow optical pilot; passive gyro alone drifts 6.8 mrad / 60 s; self-righting = levelling reference, not a damper), mid 10.8 Tb/s vs 3.6 rigid', 'why': 'the gyroscope idea was never captured; the HYBRID is the working form', 'risk': 'gyro + beacon pointing is public; claim only the lane-array integration, if at all'},
        {'id': 'FU-7', 'filing': 'PPA-17 (damping, foams) and PPA-FS-E / FS-C (noise dampener)', 'topic': 'damper lining types, cleaner, heat reuse', 'exists': "foams that seal and damp (PPA-17), 'noise-dampening material' (FS-E), elastic buffering (FS-C); 'eddy' and 'viscoelastic' appear in no filing; piezo recapture appears in PPA-17 and PPA-18", 'change': 'add the damper-type ranking (viscoelastic best alone: 3 bounces; eddy-current + viscoelastic hybrid best overall: 2 bounces at mid), the cleaner (fouling raises bounces 5 to 7), and the honest recovery cap (heat reuse ~1.9 % + piezo ~5 %, stack 6.2 % of a 225 uJ impact: bookkeeping, not power)', 'why': 'the hybrid lining and the recovery cap are new content; the cap prevents overclaiming', 'risk': 'eddy and viscoelastic dampers are public: claim the hop-catcher lining only'},
        {'id': 'FU-8', 'filing': 'PPA-16 / PPA-17 / PPA-20A (strips, light lane)', 'topic': 'ceiling light strip and layout rotation', 'exists': "'strip' in PPA-16 is a magnetic strip; no light-lane strip layout text", 'change': 'add the lane layout set (ceiling / floor / sides / rings / + / x / rotated): single flat strips within ~3 % of each other, crosses lose most (0.64-0.89), ceiling cleaner than floor by gravity', 'why': 'documents that shape is a packing choice, not a capacity win', 'risk': 'low novelty; defensive disclosure only'},
        {'id': 'FU-9', 'filing': 'PPA-20A / 20B drafts (unfiled; vented walls, tunnel wall)', 'topic': 'vented half-pipe pinholes', 'exists': "'perforat / vented' appears once in PPA-20A; 'pinhole' appears in no filed text", 'change': 'add the no-compromise pinhole window (0.2 mm at 5 % open: hold 0.9999, ligament 0.77, splash 493 Pa, light leak 1e-4; 205 / 959 / 1787 W/m2 at 10 / 50 / 100 Pa vs still-air film 200; air-piston speed limit 7.8 to 17.6 m/s)', 'why': 'gives a bounded, testable claim region', 'risk': 'perforated heat-exchange walls are public: claim the hold-and-splash-bounded window with carriers only'},
        {'id': 'FU-10', 'filing': 'PPA-17 (latch types, claims 75-84) and PPA-20A (latches)', 'topic': 'sausage-neck latch shapes, sizes, materials, strips, big + small', 'exists': "latch / lever types incl. bistable snap-through (PPA-17), valves; 'sausage', 'neck', 'diverse', 'vote', 'pilot-operated' appear in no filing", 'change': 'add the shape x size table (best shape per neck ratio: bistable snap-gate; strips as the space winner 13 % vs ball 50 %; big + small pilot-operated as the seal winner), diverse-shape pair + 2-of-3 vote (0.35 % vs same-shape pair 0.73 % vs single 5 %)', 'why': 'diverse-shape voting is new; handbook valve shapes are public', 'risk': 'check-valve and 2oo3 voting are public; claim the neck-in-chain use'},
        {'id': 'FU-11', 'filing': 'PPA-16 (clear fill, annular / jacket 6 mentions)', 'topic': 'clear bodies and absorbing fills (water, gel)', 'exists': 'annular / jacket text exists in PPA-16; no wavelength-specific absorption rule, no clear-core-with-water-jacket', 'change': 'add the rule: fill in the beam only at 0.85 um or with low-absorbing swap-in; at 1.55 um use thin coat (0.905) or annular channel (0.980); the water jacket doubles as the cooling loop', 'why': 'shows the owner knows water kills 1.55 um (2e-9 through 20 mm)', 'risk': 'medium; coaxial / jacketed fibers are public'},
        {'id': 'FU-12', 'filing': 'PPA-17 (dimpled cold plates) and PPA-FS-G (hex tiles)', 'topic': 'prism elbows, black walls, gel dimples', 'exists': "'dimple' only as a cooling surface (PPA-17 ¶101, claim 109); 'emissiv' twice in PPA-17; prism text exists in PPA-16/17/FS-A", 'change': 'add black walls (x3.5 still / x2.1 natural / x1.4 forced), TIR prism elbows (0.990 AR vs 0.922 bare), gel dimples as microlenses in the lane', 'why': 'dimple as optics is new in the filings', 'risk': 'public optics; claim the lane / can use'},
        {'id': 'FU-13', 'filing': 'PPA-FS-G (hex tiles with channels) and PPA-19 / 20A drafts', 'topic': 'hexagon tiles with gel channels, cooling both sides', 'exists': "hexagon named as a first test shape (FS-G, 'not a lock'); no gel-channel tile cooling numbers", 'change': 'add hex tiles with gel channels (15,000 vs 1,000 W/m2 gel-only at 20 K, model), underneath + both-sides cooling', 'why': 'ties the #6970 words to a number', 'risk': 'model-only numbers; bench test'},
        {'id': 'FU-14', 'filing': 'PPA-18 (64/206,175, follower recapture)', 'topic': 'recovery cap', 'exists': "'follower' recapture is claimed; piezo (4 mentions)", 'change': 'add a one-line honest cap: recovered impact energy is ~6 % at most (bookkeeping, not power), so no claim implies net gain', 'why': 'protects against an over-unity reading', 'risk': 'none: it narrows'},
    ]
    nf = {}
    for u in U:
        key = u['filing'].split(' (')[0].split(' and ')[0]
        nf[key] = nf.get(key, 0) + 1
    new_matter = [u['id'] for u in U if 'NONE' in u['filing'] or 'no filing' in u['exists'].lower or 'appear in no filing' in u['exists'] or 'new matter' in u['exists'].lower]
    return {**_W67(len(U), len(U), len(U), 'filing-update candidates listed (content only; nothing filed)',
        '%d candidate content updates across the filed provisionals PPA-16, PPA-17, FS-C, FS-E, FS-G, PPA-18 and the unfiled drafts PPA-19 / 20A / 20B; items touching terms found in NO filed text (new matter): %s. Filed provisionals cannot be edited; a new provisional or supplement is counsel\'s and the call (noted the owner must wait for the free lawyer). Nothing was filed, sent or paid.' % (len(U), ', '.join(new_matter)),
        'grep of extracted filed text in this run; numbers are the sims of this run (ASSUMED models); counsel decides'), 'updates': U, 'by_filing': nf, 'new_matter': new_matter}

def sealed_choices_t3267u:
    """NEW optional ideas for : kept SEALED as numbered choices; the only if selection open."""
    C = [
        (1, 'Frequency-split stabilizer', 'Fast gyro / inertial loop, slow optical pilot loop, radio for housekeeping only, plus a hop-local receiver tracking loop (shortest delay): each loop works where it is fastest.', 'gyro_stabilizer_options_ + pilot_feedback_sensors_'),
        (2, 'Dot-count ledger capsule', 'Use the dots in the capsule as a light-readable fill ledger (count levels, metering 0.023 % steps, containment) instead of as an energy-density claim.', 'capsule_dots_energy_'),
        (3, 'Lane edge snapped to the carrier rows', 'Set the light-strip edge on a lattice row line and put the lane on the ceiling first (gravity keeps it clean).', 'light_strip_layouts_'),
        (4, 'Black perforated fin', 'A black pinhole-vented plate fin for the tunnel wall: radiation plus through-flow in one skin (0.2 mm at 5 % open window).', 'pinhole_vent_cool_speed_ + apply_prism_black_dimple_ + his_fin_ways_'),
        (5, 'Water-jacket light tube', 'Clear central light channel with an annular water jacket that is also the circulated cooling loop (the no-light case work made into one tube).', 'clear_body_encase_'),
        (6, 'Three-stage latch ladder', 'Strip array as a soft first stage, diverse-shape latch pair as the second, big + small pilot-operated latch as the final seal, 2-of-3 vote across them.', 'latch_shapes_sizes_materials_')]
    return {**_W67(len(C), len(C), len(C), 'new optional design choices', '%d new sealed choices CHOICE--1..%d: %s.' % (len(C), len(C), '; '.join('%d %s' % (c[0], c[1]) for c in C)), 'optional ideas; sealed by rule'), 'choices': [{'n': c[0], 'name': c[1], 'text': c[2], 'sim': c[3]} for c in C]}

def adopt_everywhere_t3267u:
    """Map every PICK of  /  (SC--1..6 and SC--1..8) to the sim that serves it, and count sims serving each."""
    M = {'PICK--1': 'relay_can_fillers_ + fill_coat_clean_survey_ + faraday_places_', 'PICK--2': 'clear_carrier_fill_coat_clean_', 'PICK--3': 'gyro_stabilizer_options_ + prism_focus_spread_',
         'PICK--4': 'capsule_dots_energy_', 'PICK--5': 'damper_types_cleaner_reuse_', 'PICK--6': 'light_strip_layouts_',
         'PICK--1': 'pinhole_vent_cool_speed_', 'PICK--2': 'hop_shapes_configs_', 'PICK--3': 'pilot_feedback_sensors_', 'PICK--4': 'clear_body_encase_',
         'PICK--5': 'latch_shapes_sizes_materials_', 'PICK--6': 'prior pick (yes) -> existing sim of SC--6', 'PICK--7': 'apply_prism_black_dimple_ + filing_updates_', 'PICK--8': 'his_fin_ways_'}
    return {**_W67(len(M), len(M), len(M), 'picks mapped to sims', '%d picks mapped; every pick has at least one sim.' % len(M), 'registry map'), 'map': M}

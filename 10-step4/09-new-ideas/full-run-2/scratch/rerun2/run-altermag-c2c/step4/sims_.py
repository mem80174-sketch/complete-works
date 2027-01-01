""" sims: altermagnetism (PUBLIC enabler) x ALL the items, plus the one-whole / unified-package chip-to-chip knob (/).
First-order physics only. Sims are POINTERS, not proof. Every input is either a cited public figure or a stated assumption range.
No measured property is invented; where a public value is a calculation (DFT/NEGF) it is labelled 'calc'. All results model-only / needs_bench.
Public sources: Science 394:541 (29 Oct 2026, doi 10.1126/science.adv3196; arXiv 2501.17380) MnTe chiral altermagnon, magnon ~32-35 meV, T_N ~307-310 K;
J. Korean Phys. Soc. review 2026 (s40042-026-01731-4): alpha-MnTe T_N 307 K semiconductor g-wave, ARPES split ~0.4 eV; CrSb T_N ~705 K metal, split 0.6-1.0 eV;
RuO2 contested (npj Spintronics 2024 muSR: nonmagnetic bulk and 11 nm films; Nano Convergence 2026 review: strained thin films may differ);
Mn5Si3 electrical 180-degree Neel-vector switching (Sci. Adv. adn0479; Pt/Mn5Si3 6x4 um crossbar, 41% max switching ratio at 180 K, ~500 cycles);
CrSb MTJ TMR 60% vacuum / 20% hBN (APL 127:182409, calc); KV2Se2O AMTJ TMR 4.6e7 % (arXiv 2604.14817, calc) and ~1e12 % (arXiv 2512.20072, calc);
Nature Rev. Mater. (s41578-025-00779-1): zero net magnetization, vanishing stray field, THz-range spin dynamics.
Unified-package anchors are the same as the registered / sims (AMD MI300A data sheet / ISCA 2024; Dally 2018; UCIe-class).
W1 calibration: syldrun-weekly/sealed/CUDA-WEAK-SPOTS-.md (halving modelled comm latency -> decode x1.329/x1.255/x1.191). CUDA list is ON HOLD (): sim only."""
import math
MU0=4e-7*math.pi; GAMMA_HZ_T=28.0e9; H_EVS=4.135667e-15; KB=1.380649e-23
def W(w,m,b,unit,verdict,note=''): return {'worst':w,'mid':m,'best':b,'unit':unit,'verdict':verdict,'note':note}

# public-known altermagnet (or candidate) families only; None = not verified here (no number invented)
AM_MATERIALS={
 'alpha-MnTe':{'TN_K':307,'kind':'semiconductor, g-wave','split_eV':0.4,'status':'confirmed candidate (chiral altermagnon, Science 2026)','src':'Science 394:541; JKPS 2026'},
 'CrSb':{'TN_K':705,'kind':'metal, g-wave','split_eV':(0.6,1.0),'status':'benchmark altermagnet (ARPES)','src':'JKPS 2026; PMC11621956'},
 'Mn5Si3 (thin film)':{'TN_K':None,'kind':'metal film, spin-splitting AFM','split_eV':None,'status':'electrical 180-deg switching shown at 180 K (below room temp)','src':'Sci. Adv. adn0479'},
 'KV2Se2O':{'TN_K':None,'kind':'quasi-2D metal, d-wave','split_eV':None,'status':'reported room-temperature candidate; TMR figures are calc only','src':'arXiv 2604.14817, 2512.20072'},
 'RuO2':{'TN_K':None,'kind':'rutile metal, d-wave (proposed)','split_eV':None,'status':'CONTESTED: muSR says nonmagnetic bulk and 11 nm films; strained ultrathin films may differ','src':'npj Spintronics 2024; Nano Convergence 2026'},
}

def am_material_temp_t3726u(T_op_K=(378.15,358.15,298.15), keep_frac=0.5):
    """Which public altermagnets keep their order at the operating temperatures. Mean-field order fraction sqrt(1-T/TN) (first-order
    assumption near TN); PASS if >= keep_frac (assumption 0.5). worst/mid/best = CrSb order fraction at 105 C / 85 C / 25 C junction."""
    pts={'4 K (qubit cryo)':4.0,'77 K (LN2)':77.0,'230 K (deep-cooled store)':230.0,'298 K (25 C room)':298.15,'358 K (85 C chip)':358.15,'378 K (105 C hot chip / hot space side)':378.15}
    tab={}
    for k,v in AM_MATERIALS.items:
        if v['TN_K'] is None: tab[k]={p:'needs_bench (no verified T_N used)' for p in pts}; continue
        tab[k]={p:(round(math.sqrt(max(0.0,1-T/v['TN_K'])),3)) for p,T in pts.items}
    f=lambda T:round(math.sqrt(max(0.0,1-T/705.0)),3)
    tmax={k:(round(v['TN_K']*(1-keep_frac**2),1) if v['TN_K'] else None) for k,v in AM_MATERIALS.items}
    return {**W(f(T_op_K[0]),f(T_op_K[1]),f(T_op_K[2]),'CrSb order fraction (mean-field) at 105 C / 85 C / 25 C',
        'PASS for CrSb on hot packages (keeps ~0.68-0.70 of its order at 85-105 C, 0.76 at 25 C). FAIL for MnTe on any hot chip: T_N 307 K is ~34 C, so MnTe is a cooled-side / cryo / qubit-side material only (the freezer/ice-store cooling would have to hold it below ~230 K for half its order). Mn5Si3 switching is shown only at 180 K. KV2Se2O and RuO2: needs_bench; RuO2 is contested and ranks last.',
        'mean-field shape is an assumption; real M(T) differs; T_N values from cited public sources'),'table':tab,'max_T_for_half_order_K':tmax,'materials':AM_MATERIALS}

def am_bit_crosstalk_t3726u(d_nm=(20,15,10), t_nm=1.5, Ms=1.2e6, Bk_T=0.5, eps=(0.01,0.005,0.002), am_residual=1e-3):
    """Stray-field-free density: dipole field of a perpendicular FM bit B=mu0 m k/(4 pi r^3) (k=1 side neighbour, 2 stacked neighbour);
    pitch must keep B < eps*Bk. AM bit has ~zero net moment (residual fraction am_residual, assumption). Litho pitch floor = 2d.
    Ms ~1.2 MA/m CoFeB-class (public order), Bk 0.5 T and eps are assumptions. Returns in-plane density gain AM vs FM (x)."""
    rows=[]
    for d,e in zip(d_nm,eps):
        m=Ms*math.pi*(d*1e-9/2)**2*t_nm*1e-9; Ba=e*Bk_T
        r_side=(MU0*m*1/(4*math.pi*Ba))**(1/3)*1e9; r_stack=(MU0*m*2/(4*math.pi*Ba))**(1/3)*1e9
        am_side=(MU0*m*am_residual/(4*math.pi*Ba))**(1/3)*1e9
        p_fm=max(2*d,r_side); p_am=max(2*d,am_side); pv_fm=max(2*d,r_stack); pv_am=max(2*d,am_side*2**(1/3))
        rows.append({'d_nm':d,'eps':e,'fm_side_rmin_nm':round(r_side,1),'fm_stack_rmin_nm':round(r_stack,1),'litho_pitch_nm':2*d,
                     'inplane_gain_x':round((p_fm/p_am)**2,2),'stacked_layer_gain_x':round(pv_fm/pv_am,2)})
    return {**W(rows[0]['inplane_gain_x'],rows[1]['inplane_gain_x'],rows[2]['inplane_gain_x'],'x bit density, AM vs FM, in-plane (stray field only)',
        'PARTIAL: at today\'s ~20 nm bits the array is litho-limited, so "no stray field" gives ~1.0x; only at ~10 nm bits with a tight crosstalk budget does it reach ~1.4-1.5x (and ~1.5x on stacked layers). The bigger practical win is dropping the field-cancelling reference stack and placing memory right next to sensors/qubits/logic.',
        'Ms, Bk, eps, residual are assumption ranges; reference-layer offset fields not modelled'),'rows':rows}

def am_write_time_t3726u(Bk_T=(0.3,0.6,1.0), f_am_THz=(0.25,1.0,8.0), t_fm_sot_ps=(1000,500,200), t_driver_ps=(1000,300,50)):
    """Write speed. FM resonance f=gamma*Bk (28 GHz/T); AM exchange-enhanced dynamics 0.25-1 THz (AFM order, e.g. NiO ~1 THz) up to the
    MnTe magnon top ~35 meV = 8.5 THz (upper bound). Intrinsic ~1/(2f). System time = max(intrinsic, device SOT time, array driver).
    FM SOT 0.2-1 ns and driver RC are assumption ranges. Returns system write-time gain AM vs FM SOT (x)."""
    mnte_THz=round(0.035/H_EVS/1e12,2); rows=[]
    for b,fa,tf,td in zip(Bk_T,f_am_THz,t_fm_sot_ps,t_driver_ps):
        fi=1e12/(2*GAMMA_HZ_T*b); ai=1e12/(2*fa*1e12)
        fm=max(fi,tf,td); am=max(ai,td)
        rows.append({'fm_intrinsic_ps':round(fi,1),'am_intrinsic_ps':round(ai,2),'intrinsic_gain_x':round(fi/ai,0),'fm_system_ps':fm,'am_system_ps':am,'system_gain_x':round(fm/am,2)})
    return {**W(rows[0]['system_gain_x'],rows[1]['system_gain_x'],rows[2]['system_gain_x'],'x faster write, system level (AM vs FM SOT-MRAM)',
        'PARTIAL: the material itself is ~30-290x faster in these cases, but the wires and drivers set the real write time, so system gain is ~1-4x. The short paths / straight-through / RACKLINK pieces are what unlock the upper end.',
        'MnTe magnon top 35 meV = %.2f THz (Science 2026); others assumption ranges'%mnte_THz),'rows':rows,'mnte_magnon_THz':mnte_THz}

def am_read_margin_t3726u(fm_tmr=2.0, am_read=(0.01,0.40,2.0)):
    """Read signal relative to a CoFeB/MgO FM MTJ (~150-250% TMR at room temp, public order; 200% used). AM options: worst = Hall-type
    readout only (sub-% to ~1%, assumption, needs_bench); mid = CrSb MTJ calc 20-60% (APL 2025); best = HYBRID (AM pinning/reference + FM
    free layer) reads like FM. KV2Se2O calc TMR (4.6e7 %, 1e12 %) is ideal-DFT and NOT used as a device value. Returns read margin AM/FM."""
    r=[round(a/fm_tmr,3) for a in am_read]
    return {**W(r[0],r[1],r[2],'read margin vs FM MRAM (1.0 = same)',
        'WEAK SPOT: pure-AM readout today is 0.005-0.2x of FM MRAM. HYBRID mode (AM reference/pin layer, FM free layer) keeps full read margin and still removes the reference-layer stray field. Pure AM read waits on bench data.',
        'Mn5Si3 Hall readout and 41% switching ratio at 180 K are the only measured device numbers found; TMR figures are calc'),'modes':{'C':'none (keep FM MRAM / the stores as-is)','M':'HYBRID AM-pinned FM MTJ','P':'pure AM bit + AM-MTJ readout (needs_bench)'}}

def am_nonvolatile_idle_t3726u(leak_share=(0.05,0.15,0.30), idle_frac=(0.1,0.3,0.5), restore_overhead=(0.5,0.2,0.05)):
    """Normally-off mode: nonvolatile AM latches let idle blocks power off with no state loss. Saving (% of chip power) =
    leak_share x idle_frac x (1-restore_overhead). All assumption ranges. Same capacity exists with any fast NVM; AM edge = fast save/restore
    and no stray field next to logic. Runs as a Syldrun-chosen MODE beside the #125 idle-on backfill (which wins when useful work exists)."""
    v=[round(100*l*i*(1-o),2) for l,i,o in zip(leak_share,idle_frac,restore_overhead)]
    return W(v[0],v[1],v[2],'% chip power saved (power-off idle with AM state hold)',
        'PASS as a mode: small at worst (~0.25%), real at best (~14%). Syldrun picks per block: idle-on backfill (#125) when there is useful work, AM power-off hold when there is not.','assumption ranges; public normally-off computing concept')

def am_cache_capacity_W2_t3726u(k=(1.25,2.0,4.0), wait_share=(0.10,0.20,0.30)):
    """W2 (memory waits) effect, SIM ONLY (CUDA list on hold). Miss ratio ~ C^-0.5 (public square-root rule of thumb). k = on-package
    capacity multiplier from a dense nonvolatile AM layer (assumption). Speed-up = 1/(1 - wait_share x miss_cut)."""
    rows=[]
    for kk,w in zip(k,wait_share):
        cut=1-kk**-0.5; rows.append({'k':kk,'miss_cut_pct':round(100*cut,1),'speedup_x':round(1/(1-w*cut),3)})
    return {**W(rows[0]['speedup_x'],rows[1]['speedup_x'],rows[2]['speedup_x'],'x speed on memory-wait-bound steps (W2, sim only)',
        'SMALL-TO-MODERATE: 1.01-1.18x. Any dense on-package memory gives the same effect; AM is one route, not a unique one.','rule-of-thumb + assumption ranges; CUDA on hold'),'rows':rows}

def unified_package_latency_W1_t3726u(halving=(1.191,1.255,1.329), share_onpkg=(0.25,0.5,0.75), hop_ratio=(0.5,0.3,0.1)):
    """W1 chip-to-chip, SIM ONLY. Calibrate comm share c from the on-record halving result s: c=2(1-1/s). One-whole unit keeps share_onpkg of
    messages inside the package at hop_ratio of the off-package delay (assumptions). Latency cut r = share x (1-ratio); speed = 1/(1-c r).
    Decode only (train/prefill are not message-bound: 0 to +2.7% on record)."""
    rows=[]
    for s,sh,hr in zip(halving,share_onpkg,hop_ratio):
        c=2*(1-1/s); r=sh*(1-hr); rows.append({'comm_share':round(c,3),'latency_cut':round(r,3),'decode_speedup_x':round(1/(1-c*r),3)})
    return {**W(rows[0]['decode_speedup_x'],rows[1]['decode_speedup_x'],rows[2]['decode_speedup_x'],'x decode tokens/s from keeping chip-to-chip messages inside one unit (W1, sim only)',
        'PASS as a pointer: ~1.04x / 1.17x / 1.50x on decode, on top of path D already counted. This is the biggest chip-to-chip lever in this run, and it comes from the one-whole unit, not from altermagnets.',
        'calibrated to CUDA-WEAK-SPOTS- W1 halving figures; share/ratio are assumptions; CUDA list ON HOLD'),'rows':rows}

def unified_die_yield_t3726u(A_mono_cm2=(20.0,14.0,10.0), D0=(0.2,0.1,0.07), A_chiplet_cm2=(2.0,1.5,1.0), bond_yield=(0.99,0.995,0.999), reticle_cm2=8.58):
    """Why 'one whole thing' must be one PACKAGE (chiplets / 3D stack), not one die. Poisson yield Y=exp(-D0 A). Reticle limit 26x33 mm
    (8.58 cm2, public). DRAM and logic use different processes (public), so HBM cannot sit on the same die anyway. Returns silicon cost per
    good unit, monolithic / chiplet (x)."""
    rows=[]
    for Am,d,Ac,by in zip(A_mono_cm2,D0,A_chiplet_cm2,bond_yield):
        Ym=math.exp(-d*Am); Yc=math.exp(-d*Ac); n=math.ceil(Am/Ac); Ypk=by**n
        cost_m=Am/Ym; cost_c=Am/(Yc)/Ypk
        rows.append({'mono_cm2':Am,'over_reticle_x':round(Am/reticle_cm2,2),'mono_yield':round(Ym,3),'chiplet_yield':round(Yc,3),'n_chiplets':n,'assembly_yield':round(Ypk,3),'cost_ratio_mono_over_chiplet':round(cost_m/cost_c,2)})
    return {**W(rows[0]['cost_ratio_mono_over_chiplet'],rows[1]['cost_ratio_mono_over_chiplet'],rows[2]['cost_ratio_mono_over_chiplet'],'x silicon cost per good unit, one die vs chiplets in one package',
        'FAIL for one single die (over the reticle, and DRAM cannot share a logic die); PASS for one PACKAGE / 3D stack with known-good chiplets. Wafer-scale with spare tiles is the P-only extreme (public route).',
        'D0 and areas are assumption ranges; reticle and process facts public'),'rows':rows}

def unified_package_heat_t3726u(P_W=(1500,1000,700), A_cm2=(30,40,50), dT_K=40, h_ref={'air':50,'single-phase immersion':500,'forced single-phase':1500,'cold plate (direct liquid)':10000,'two-phase':10000}):
    """Heat of one-whole unit. q=P/A, needed h=q/dT (dT 40 K budget to keep HBM-type memory ~<85-95 C, assumption). Compared with the
    registered immersion_h ranges (500 / 1,500 / 10,000+ W/m2K). Returns needed h (W/m2K)."""
    need=[round(p/(a*1e-4)/dT_K) for p,a in zip(P_W,A_cm2)]
    ok={n:[k for k,v in h_ref.items if v>=n] for n in need}
    return {**W(need[0],need[1],need[2],'W/m2K needed at the package skin',
        'PASS only with direct liquid / two-phase / the distributed channels (#104, #171 cooling-channels-first, #154 housings, #146 flood/seal). Air and plain immersion FAIL at one-whole power. Stacked memory on logic adds layer resistance: the interleaved channels are required for the P stack.',
        'P, A, dT assumption ranges'),'passes_with':ok}

def am_thz_link_t3726u(f_THz=(0.3,1.0,1.0), d_mm=(10,5,1), Ptx_uW=(1,10,100), eff=(1e-6,1e-5,1e-4), G_dBi=10, NF_dB=10, frac_bw=0.1, his_optical_pJ=(0.267,0.220,0.189)):
    """AM THz emitter as an on-package radio link (the #266 RACKLINK radio option). Friis + Shannon. Spintronic THz emitters are
    femtosecond-laser pumped today: wall-plug efficiency eff is an assumption range (needs_bench). Returns wall-plug pJ/bit."""
    rows=[]
    for f,d,p,e in zip(f_THz,d_mm,Ptx_uW,eff):
        lam=3e8/(f*1e12); fspl=(4*math.pi*d*1e-3/lam)**2; g=10**(G_dBi/10)
        prx=p*1e-6*g*g/fspl; B=frac_bw*f*1e12; N=KB*290*B*10**(NF_dB/10); C=B*math.log2(1+prx/N)
        rows.append({'f_THz':f,'d_mm':d,'Ptx_uW':p,'SNR_dB':round(10*math.log10(prx/N),1),'Gbps':round(C/1e9,1),'pJ_per_bit_wall':round((p*1e-6/e)/C*1e12,1)})
    return {**W(rows[0]['pJ_per_bit_wall'],rows[1]['pJ_per_bit_wall'],rows[2]['pJ_per_bit_wall'],'pJ/bit wall-plug (the optical link: 0.19-0.27 pJ/bit)',
        'FAIL today vs the optical links (~5x-70x worse per bit even with generous assumptions). Keep as P-only research mode / sensing, needs_bench; electrically driven AM THz oscillators are not shown yet.',
        'eff, Ptx are assumptions; Friis/Shannon public'),'rows':rows,'his_optical_pJ':his_optical_pJ}

def am_field_robust_t3726u(fm_disturb_mT=(100,30,10), am_limit_T=(1,5,20)):
    """External-field robustness: FM bits/sensors disturbed at ~10-100 mT (assumption, MRAM immunity order); AM order holds until a
    spin-flop/exchange-scale field (1-20 T, assumption, material-specific, needs_bench). Serves sensors near the motors/MHD/maglev,
    Syldrun tamper-resistant event record (S5), space/nuclear instrumentation (sealed track). Returns tolerance ratio AM/FM (x)."""
    r=[round(a/(f/1000),0) for a,f in zip(am_limit_T,fm_disturb_mT)]
    return W(r[0],r[1],r[2],'x higher external field before state is disturbed (AM vs FM)',
        'PASS (pointer): a magnet held to the case cannot wipe or flip an AM record the way it can disturb FM MRAM; useful for the air-gapped endless event recorder and field-heavy placements. Not proof against other attacks (heat above T_N, current, radiation): defence-in-depth stays.',
        'both ends assumption ranges; needs_bench per material')

def am_stray_qubit_t3726u(N_bits=(1e9,1e8,1e6), z_mm=(1,3,10), d_nm=20, t_nm=1.5, Ms=1.2e6, aligned=(True,True,False), am_residual=1e-3, zeeman_kHz_per_uT=14.0):
    """Stray field at a qubit from a nearby memory array. FM: aligned N m or random sqrt(N) m, B~mu0 M/(4 pi z^3) (point-dipole, first
    order). AM ~ residual fraction. Zeeman-sensitive qubit ~14 kHz/uT (1.4 MHz/G, public); clock-state ion qubits are first-order insensitive."""
    m=Ms*math.pi*(d_nm*1e-9/2)**2*t_nm*1e-9; rows=[]
    for N,z,al in zip(N_bits,z_mm,aligned):
        M=m*(N if al else math.sqrt(N)); B=MU0*M/(4*math.pi*(z*1e-3)**3)
        rows.append({'N':N,'z_mm':z,'aligned':al,'fm_B_nT':float('%.3g'%(B*1e9)),'am_B_nT':float('%.3g'%(B*am_residual*1e9)),'fm_shift_Hz_sensitive_qubit':float('%.3g'%(B*1e6*zeeman_kHz_per_uT*1e3))})
    return {**W(rows[0]['fm_B_nT'],rows[1]['fm_B_nT'],rows[2]['fm_B_nT'],'nT at the qubit from a FM memory array (AM is ~1,000x less)',
        'SMALL: even a 1-Gbit FM array 1 mm away gives only ~tens of nT; random arrays give far less. AM helps only field-sensitive qubits at very close placement; for the trapped-ion clock qubits (SEED-B) it is a minor placement plus. Bulk magnetic parts (nickel plating, connectors) matter more.',
        'point-dipole first order; Ms assumption'),'rows':rows}

def am_ane_harvest_t3726u(S_ane_uVK=(0.1,1.0,5.0), S_te_uVK=200.0):
    """Recapture check (standing rule ): anomalous Nernst / spin-caloritronic harvesting vs a Bi2Te3-class thermoelectric
    (~200 uV/K, public). AM Nernst coefficients are not verified here: range is an assumption. Power factor ~S^2 (same conductivity assumed)."""
    r=[float('%.2g'%((s/S_te_uVK)**2)) for s in S_ane_uVK]
    return W(r[0],r[1],r[2],'power factor vs thermoelectric (1.0 = same)',
        'FAIL for power (1e-7 to 6e-4 of a thermoelectric). KEPT (recapture rule): as a self-powered heat-flux SENSOR feeding Syldrun cooling timing; trickle routed to the stores, losses counted, never over-unity.',
        'assumption; needs_bench')

def am_motor_shield_t3726u:
    """Altermagnets have ~zero net magnetization: no remanence (motors, maglev, MHD, bearings, induction need flux) and relative
    permeability ~1 (no DC shielding). First-order: torque ~ Br -> ~0; shielding factor ~ mu_r t/D -> ~1 (no shielding)."""
    return {**W(0.0,0.0,0.0,'fraction of a NdFeB/ferrite motor or mu-metal shield replaced by AM',
        'FAIL as magnets or shields: keep the #23 magnets, #24 shielding, #161 maglev, #172 mag-slide, #244-#246 timed magnets on their current materials. AM role there is only the non-polluting SENSOR / memory placed inside them.','first-order physics'),'rows':[]}

def am_syldrun_learn_t3726u(passes=12, h0=0.3, h_inf=(0.6,0.75,0.9), tau=(6.0,4.0,2.5)):
    """Learning component (repeated passes, learning curve): Syldrun learns which state to hold in the AM layer and which mode to pick
    (idle-on backfill vs AM power-off hold). Toy curve h_k = h_inf - (h_inf-h0) exp(-k/tau); all parameters are assumptions."""
    curves=[[round(hi-(hi-h0)*math.exp(-k/t),3) for k in range(1,passes+1)] for hi,t in zip(h_inf,tau)]
    return {**W(curves[0][-1],curves[1][-1],curves[2][-1],'right-mode / right-placement rate after %d passes'%passes,
        'PASS as a pointer: the curve flattens by pass ~8-12; company oversight () caps what it may change.','toy learning curve; assumptions'),'curves':curves}

def am_full_family_table_t3726u:
    """Summary of the family verdicts (no new numbers; pulls the sims above)."""
    fam=[('memory / stores / HBM-tower hold layer','PARTIAL-PASS (hybrid M; pure AM P needs_bench)'),('chip-to-chip interconnect','SMALL direct effect; big lever is the one-whole unit'),
         ('spintronic logic / idle hold','PASS as a mode'),('sensors','PASS (field-robust, stray-free)'),('motors / actuators / maglev / MHD','FAIL (no net moment)'),
         ('energy converters','FAIL for power; KEEP as sensor/recapture trickle'),('shielding','FAIL as a shield; PASS as non-polluting material'),
         ('quantum / qubit','SMALL placement plus; magnon research P-only'),('Syldrun hardware control','PASS (tamper-resistant record, fast nonvolatile state)'),
         ('CUDA W1-W10 (sim only, on hold)','W1 via unified package 1.04/1.17/1.50x; W2 1.01-1.18x; W7/W3-W6/W10 no AM effect; W8/W9 small')]
    _n=len([f for f in fam if f[1].startswith('PASS') or f[1].startswith('PARTIAL')]); return {**W(_n,_n,_n,'families (of %d) with a PASS/PARTIAL verdict'%len(fam),'see table','summary only'),'families':fam}

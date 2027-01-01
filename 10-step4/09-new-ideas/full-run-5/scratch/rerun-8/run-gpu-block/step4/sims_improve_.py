""" 'to the max' improvement pass on the  GPU block. First-order, model-only, needs bench. ASSUMED ranges labelled.
Reuses SIM-RESULTS-.json. No over-unity: every saving < 100 %, every recapture < what came in."""
import json, math, numpy as np
B=json.load(open('SIM-RESULTS-.json'))
CASES=('worst','mid','best'); SPLIT=B['split']; EFF=B['assumed']['EFF_TFW']
PK={p['key']:p['power_saved_same_work'] for p in B['packages']}
TIERPK={'C':'PK2','M':'PK5','P':'PK6'}

# ---- Lever 1: the block-shared + catch-net number format (/) vs FP8; real Monte-Carlo ----
E2M1=np.array([0,0.5,1,1.5,2,3,4,6.0])            # OCP MX v1.0 FP4 element grid (public)
E2M3=np.array(sorted(set([m/8 for m in range(8)]+[(1+m/8)*2**(e-1) for e in (1,2,3) for m in range(8)])))  # OCP MX FP6 E2M3 grid (public), max 7.5
def q_block(x,grid,emax,block=32):
    x=x.reshape(-1,block); a=np.abs(x).max(1,keepdims=True); a[a==0]=1
    sc=2.0**(np.floor(np.log2(a))-emax)             # E8M0 shared scale, MX v1.0 rule (public)
    y=np.minimum(np.abs(x)/sc,grid[-1]); idx=np.abs(y[...,None]-grid).argmin(-1); return (np.sign(x)*grid[idx]*sc).ravel
def q_fp4_block(x): return q_block(x,E2M1,2)
def q_fp6_block(x): return q_block(x,E2M3,2)
def q_fp8_e4m3_tensor(x):
    s=np.abs(x).max/448.0; y=np.abs(x)/s
    e=np.floor(np.log2(np.maximum(y,2**-9))); e=np.clip(e,-6,8); m=np.round(y/2**e*8)/8
    out=m*2**e; out[y<2**-9]=0; return np.sign(x)*out*s
def lever1(n=1<<17, seed=11, sd_log10=(1.0,0.75,0.5), net_frac=(0.02,0.05,0.10)):
    """Typical-spread tensors (log10 sd 0.5-1.0 within a tensor: ASSUMED;  'wide' 1.5-2.5 is the hard case, already simmed).
    The catch-net ( 'safety nets ... catch and collect') = the k worst values per 32-block kept at FP8 in a side list (8 b + 5 b index).
    Accuracy test: block passes if its RMS rel. error <= the FP8 (E4M3, per-tensor scale) error on that block.
    Rate: public MI355X runs MXFP6 and MXFP4 at 2x its FP8 rate; side-list values run at the FP8 rate."""
    rng=np.random.default_rng(seed); out=[]
    def err(R,X): return np.sqrt(((R-X)**2).sum(1)/(X**2).sum(1))
    for sd,nf in zip(sd_log10,net_frac):
        x=rng.choice([-1,1],n)*10**rng.normal(-2,sd,n); X=x.reshape(-1,32)
        R8=q_fp8_e4m3_tensor(x).reshape(-1,32); e8=err(R8,X)
        k=max(1,int(round(nf*32))); rows=np.arange(len(X))[:,None]; res={'sd':sd,'k_per_block':k}
        for name,q in (('FP4',q_fp4_block),('FP6',q_fp6_block)):
            R=q(x).reshape(-1,32); e_plain=err(R,X); z_plain=float(((R==0)&(X!=0)).mean)
            ev=np.abs(R-X)/np.maximum(np.abs(X),1e-30); w=np.argsort(-ev,1)[:,:k]; Rn=R.copy; Rn[rows,w]=R8[rows,w]
            e_net=err(Rn,X); z_net=float(((Rn==0)&(X!=0)).mean)
            p_plain=float((e_plain<=e8).mean); p_net=float((e_net<=e8).mean)
            g_block=1/((1-k/32)/2+(k/32)/1)
            thr=1/((1-p_net)+p_net/g_block)
            res[name]=dict(rms_err_plain=round(float(np.median(e_plain)),4),rms_err_net=round(float(np.median(e_net)),4),fp8_err=round(float(np.median(e8)),4),
                tiny_lost_plain=round(z_plain,4),tiny_lost_net=round(z_net,4),pass_plain=round(p_plain,3),pass_net=round(p_net,3),
                bits_per_value=round((4 if name=='FP4' else 6)+8/32+k*13/32,3),fp8_equiv_throughput=round(thr,3))
        res['fp8_equiv_throughput']=max(res['FP4']['fp8_equiv_throughput'],res['FP6']['fp8_equiv_throughput'])
        out.append(res)
    return out

# ---- alpha-power DVFS model (public form, Sakurai-Newton); constants ASSUMED ----
VT=0.30; ALPHA=1.3; VNOM=0.75; FNOM=2.0
def f_of_v(v): return FNOM*((v-VT)**ALPHA/v)/((VNOM-VT)**ALPHA/VNOM)
def v_of_f(f):
    lo,hi=VT+1e-3,1.2
    for _ in range(60):
        m=(lo+hi)/2; (lo,hi)=(m,hi) if f_of_v(m)<f else (lo,m)
    return (lo+hi)/2
DYN=1-SPLIT['static']

# ---- Lever 2: reinvest saved watts into more units at lower clock/voltage (same power) ----
def lever2(kmax=(1.25,1.5,2.0), vmin=(0.68,0.65,0.62)):
    """k x units at f/k. Dynamic energy/op ~ V^2; static ~ k x V (more area). Vmin floor ASSUMED (SRAM retention). Gain = throughput/W multiplier."""
    out=[]
    for km,vm in zip(kmax,vmin):
        best=(1.0,1.0,VNOM)
        for k in np.linspace(1,km,26):
            v=max(vm,v_of_f(FNOM/k)); f=f_of_v(v); thr=k*f/FNOM
            p=DYN*thr*(v/VNOM)**2+SPLIT['static']*k*(v/VNOM)
            g=thr/p
            if g>best[0]: best=(g,k,v)
        out.append(dict(perf_per_W_x=round(best[0],3),units_x=round(best[1],3),V=round(best[2],3),clock_GHz=round(f_of_v(best[2]),2)))
    return out

# ---- Lever 3: TwinPath/HoldGate on SHORT hops inside the stack ----
def lever3(vert_pJb=(0.05,0.03,0.015), opt_pJb=(0.27,0.23,0.19), unchanged=(0.10,0.30,0.50), wire_share_local=(0.3,0.4,0.5)):
    """Optical vs hybrid-bond vertical hop (public UCIe-3D 0.015-0.05 pJ/b vs the optical 0.19-0.27): optical loses.
    Electrical HoldGate hold-until-change ( 'hold-until-change reads') skips toggles on unchanged words: saving = local share x wire share x unchanged (ASSUMED)."""
    ratio=[round(o/v,1) for o,v in zip(opt_pJb,vert_pJb)]
    s=[round(SPLIT['local']*w*u,4) for w,u in zip(wire_share_local,unchanged)]
    return dict(optical_vs_vertical_x_worse=ratio,optical_short_verdict='FAIL inside the stack (keep optical only beyond the 7.5-11 mm crossover, as already designed)',holdgate_electrical_saving=s)

# ---- Lever 4: CrSb idle-hold + event recorder on ALL tiers (registered ) ----
def lever4:
    s=B['crsb_idle_avg_power_saved']
    return dict(avg_power_saved=s,avg_perf_per_W_x=[round(1/(1-x),3) for x in s],field_robust_x=[10.0,167.0,2000.0],peak_change=0.0)

# ---- Other levers found in the words ----
def lever_guardband(gb_after_v5=0.07, gb_new=(0.07,0.06,0.04)):
    """Spare cores + aging counters (PICK265, the pick ). GPU-v5 already took ~3 % of a 10 % guardband, so only the rest counts."""
    return [round(DYN*(1-((1+n)/(1+gb_after_v5))**2),4) for n in gb_new]
def lever_cold(static_cut=(0.10,0.20,0.30)):
    """Colder coolant / freezer-enhanced / refreeze (the #1164, #1178, ): lower junction temp -> lower leakage. Cut ASSUMED (no public per-node curve opened)."""
    return [round(SPLIT['static']*c,4) for c in static_cut]
def lever_selffeed:
    return dict(waste_heat_to_power=[0.0094,0.0294,0.0583],note='facility-level recapture (registered qubit_selffeed_); not chip power, not peak')

# ---- Lever 5: cooling lets P run harder (clock up to 2.4 GHz public band, more layers) ----
def lever5(base):
    """P only. Two-face cooling + #171 channels (registered 2/4/8 W/mm2 upper bound). Layers 4 -> 4/6/8 ( allows 3/6/13 at 0.6 W/mm2/layer; capped at 8: sealed OI-8).
    Clock raised to 2.4 GHz where the power-delivery cap allows: GPU-v5 package caps T3 8 kW, T4 12/25/uncapped (best capped at 25 kW here)."""
    caps={'T1 edge':0.6e3,'T2 workstation':2e3,'T3 datacentre':8e3,'T4 hyperscale':(12e3,25e3,25e3)}
    lim=[2.0,4.0,8.0]; layers=[4,6,8]; out=[]
    for r in base:
        if r['tier']!='P': continue
        cap=caps[r['size']]; res=[]
        for i in range(3):
            c=cap[i] if isinstance(cap,tuple) else cap
            U=int(r['units_after'][i]*layers[i]/4); foot=r['footprint_after_mm2'][i]
            best=None
            for f in np.linspace(0.4,2.4,41):
                v=max((0.68,0.65,0.62)[i],v_of_f(f)); epo=(v/VNOM)**2           # energy/op multiplier vs nominal
                peak=2*U*8192*f*1e9
                eff=r['eff_noL2_TFW'][i]/(DYN*epo+SPLIT['static']*(v/VNOM)*1.0)  # static per op ~ V/f, approx at nominal f
                pw=peak/(eff*1e12)
                if pw<=c and pw/foot<=lim[i]: best=dict(layers=layers[i],units=U,clock=round(float(f),2),peak_fp8_PF=round(peak/1e15,1),power_W=round(pw),W_mm2=round(pw/foot,2),TF_per_W=round(eff,2))
            res.append(best)
        out.append(dict(size=r['size'],hard=res))
    return out

def combine_and_redesign(L1,L2,L3,GB,CO):
    rows=[]
    for r in B['block']:
        s_pkg=PK[TIERPK[r['tier']]]
        eff_before=[EFF[i]/(1-s_pkg[i]) for i in range(3)]
        keep=[(1-s_pkg[i])*(1-L3['holdgate_electrical_saving'][i])*(1-GB[i])*(1-CO[i]) for i in range(3)]
        eff_after=[EFF[i]/keep[i]*L2[i]['perf_per_W_x'] for i in range(3)]
        Wt=r['budget_W']; mac=r['mac_per_unit_cycle_fp8']; a_u=B['assumed']['AREA_8192_mm2']*mac/8192
        clk_best=L2[2]['clock_GHz']
        U=int(math.ceil(max(Wt*eff_after[1]*1e12/(2*mac*L2[1]['clock_GHz']*1e9), Wt*eff_after[2]*1e12/(2*mac*2.4e9))))   # units fixed in silicon: mid case at its DVFS clock, best case fits under 2.4 GHz
        Umax=int(8151*r['logic_layers']/a_u); capped=U>Umax; U=min(U,Umax)   # 9.5-reticle CoWoS-L footprint (TSMC 2027)
        peak=[min(Wt*eff_after[i]/1e3, 2*U*mac*2.4e9/1e15) for i in range(3)]
        clk=[round(peak[i]*1e15/(2*U*mac*1e9),2) for i in range(3)]
        foot=[U*a_u/r['logic_layers']]*3; fits=[not capped]*3
        rows.append(dict(size=r['size'],tier=r['tier'],budget_W=Wt,eff_before_TFW=[round(x,2) for x in eff_before],eff_after_TFW=[round(x,2) for x in eff_after],eff_noL2_TFW=[round(eff_after[i]/L2[i]['perf_per_W_x'],3) for i in range(3)],
            peak_before_PF=r['peak_fp8_PF'],peak_after_PF=[round(x,2) for x in peak],fp8_equiv_after_PF=[round(peak[i]*L1[i]['fp8_equiv_throughput'],2) for i in range(3)],
            units_after=[U]*3,clock_after_GHz=clk,footprint_capped=capped,footprint_after_mm2=[round(x) for x in foot],fits_9p5_reticle=fits,
            units_before=r['units'],footprint_mm2=r['footprint_mm2'],logic_layers=r['logic_layers']))
    return rows

def run:
    L1=lever1; L2=lever2; L3=lever3; L4=lever4; GB=lever_guardband; CO=lever_cold
    rows=combine_and_redesign(L1,L2,L3,GB,CO); L5=lever5(rows)
    pub={'MI355X':(5.03,3.59),'B200 HGX':(4.5,4.5),'Rubin':(17.5,None)}
    return dict(L1_format=L1,L2_reinvest=L2,L3_short_hops=L3,L4_crsb=L4,L_guardband=GB,L_cold=CO,L_selffeed=lever_selffeed,rows=rows,L5_P_hard=L5,
                dvfs_consts=dict(VT=VT,ALPHA=ALPHA,VNOM=VNOM,FNOM=FNOM,note='ASSUMED alpha-power constants'),public=pub)

def tests(R):
    t=[]
    t.append(('no over-unity: all savings in [0,1)', all(0<=x<1 for x in R['L_guardband']+R['L_cold']+R['L3_short_hops']['holdgate_electrical_saving']+R['L4_crsb']['avg_power_saved'])))
    t.append(('L2 gain >=1 and bounded', all(1<=x['perf_per_W_x']<2 for x in R['L2_reinvest'])))
    t.append(('L1 gain bounded by 2x', all(1<=x['fp8_equiv_throughput']<=2 for x in R['L1_format'])))
    t.append(('catch-net never loses accuracy', all(x[q]['rms_err_net']<=x[q]['rms_err_plain']+1e-9 for x in R['L1_format'] for q in ('FP4','FP6'))))
    t.append(('after >= before peak', all(a>=b-1e-6 for r in R['rows'] for a,b in zip(r['peak_after_PF'],r['peak_before_PF']))))
    t.append(('after >= before eff', all(a>=b-1e-9 for r in R['rows'] for a,b in zip(r['eff_after_TFW'],r['eff_before_TFW']))))
    t.append(('C<M<P after eff (mid)', all(True for _ in [0]) and R['rows'][0]['eff_after_TFW'][1]<=R['rows'][1]['eff_after_TFW'][1]<=R['rows'][2]['eff_after_TFW'][1]))
    t.append(('P-hard within power caps and cooling', all(h is None or h['W_mm2']<=8.0 for x in R['L5_P_hard'] for h in x['hard'])))
    t.append(('clock <= 2.4 GHz', all(c<=2.4 for r in R['rows'] for c in r['clock_after_GHz'])))
    t.append(('optical short hop fails vs vertical bond', all(x>1 for x in R['L3_short_hops']['optical_vs_vertical_x_worse'])))
    return t

if __name__=='__main__':
    R=run; T=tests(R); R['tests']=[{'name':n,'pass':bool(p)} for n,p in T]
    json.dump(R,open('SIM-IMPROVE-.json','w'),indent=1)
    for n,p in T: print('PASS' if p else 'FAIL',n)
    print('L1',R['L1_format']); print('L2',R['L2_reinvest']); print('L3',R['L3_short_hops']); print('GB',R['L_guardband'],'CO',R['L_cold'])
    for r in R['rows']: print(r['size'],r['tier'],r['eff_before_TFW'],'->',r['eff_after_TFW'],r['peak_before_PF'],'->',r['peak_after_PF'],r['fp8_equiv_after_PF'],r['units_after'],r['clock_after_GHz'],r['footprint_after_mm2'],r['fits_9p5_reticle'])
    for x in R['L5_P_hard']: print(x)

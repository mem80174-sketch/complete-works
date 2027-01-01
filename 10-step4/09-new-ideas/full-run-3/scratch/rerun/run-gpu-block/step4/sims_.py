""" /  GPU block design + package vs 3D stack vs hybrids. First-order, model-only, needs bench.
Every public anchor is cited in ANCHORS below. Ranges are (worst, mid, best). No over-unity. Assumptions are labelled ASSUMED."""
import json, math
ANCH = {
 'B200_HGX': 'NVIDIA Blackwell datasheet + Lenovo LP2226: HGX B200 FP8 dense 4.5 PF, FP16 dense 2.25 PF, 1000 W TGP, 7.7 TB/s; 148 SMs (chipsandcheese/Hot Chips 2024), 2 reticle-limited dies',
 'B200_GB200': 'NVIDIA Blackwell datasheet: B200 in GB200 FP8 dense 5 PF, up to 1200 W',
 'MI355X': 'AMD MI355X product page + ROCm MI350 docs: 256 CUs, 2.4 GHz, FP8 dense 5.03 PF, FP16 dense 2.52 PF, 1400 W TBP, 8 TB/s, 256 MB Infinity Cache, 160 KB LDS/CU, 8 XCDs vertically stacked on 2 IODs (3D hybrid on 2.5D)',
 'RUBIN': 'NVIDIA Vera Rubin NVL72 page/datasheet + NVIDIA tech blog Jul 21 2026: Rubin FP8 dense 17.5 PF, FP16 dense 4 PF, NVFP4 35 PF dense / 50 PF sparse, 224 SMs, 2 reticle-limited dies, 288 GB HBM4 at 19.2 TB/s (revised Sep 2026 from 22); NVL72 MaxP 227 kW for 72 GPUs + 36 CPUs. No official per-GPU power.',
 'WSE3': 'Cerebras WSE-3: 46,225 mm2 wafer, 900k cores, 44 GB SRAM, 125 PF sparse FP16 (~15 PF dense per The Register estimate), CS-3 23-27 kW',
 'UCIE': 'Nature Electronics 2024 (s41928-024-01126-y): UCIe-A ~0.25 pJ/b; UCIe-3D 0.03 pJ/b at 9 um, 0.015 pJ/b at 1 um. TSMC 2025 UCIe 3nm 0.6 pJ/b measured',
 'SOIC': 'TSMC SoIC: hybrid bond pitch sub-10 um, 3nm stacking in volume 2025; SoIC_H VLSI 2022: >60% die-to-die I/O power cut vs microbump',
 'RETICLE': 'Reticle 26x33 mm = 858 mm2; TSMC CoWoS-L 9.5-reticle (~8,151 mm2) in 2027 (TrendForce Apr 2025)',
 'MI300A': 'AMD MI300A: CPU + GPU + HBM in one package (public; anticipated plain one-package idea,  screen)',
}
W = lambda a,b,c: [a,b,c]
CASES = ('worst','mid','best')

# ---- registered results reused (not recomputed) ----
REG = {
 'gpu_v5_saving': W(0.156,0.258,0.293),        # the GPU-v5 loop, % GPU power saved at same work (16 Nov)
 'gpu_v5_perf_same_power': W(1.26,1.53,1.64),
 'superunit_dm_saved': W(0.889,0.935,0.978),   # gpu_superunit_, inter-chip data-movement share only
 'c2c_decode': W(1.042,1.166,1.502),           # unified_package_latency_W1 
 'single_die_cost': W(33.1,3.32,1.86),         # unified_die_yield  (x cost per good unit vs chiplets)
 'skin_h_needed': W(12500,6250,3500),          # unified_package_heat  W/m2K
 'cool_limit_Wmm2': W(1.0,2.0,4.0),            # the gpu_3d_shrink_ (air/cold plate ~1, the channels/immersion 2-4)
 'cool_limit_2face_Wmm2': W(2.0,4.0,8.0),      # gpu_capsule_ two cooled faces (upper bound)
 'hops_4096': {'2D mesh':42.7,'capsule ring':37.3,'torus':32.0,'3D cube':15.9,'hypercube (optical long links)':6.0},  #  / 
 'optical_beats_copper_mm': W(11.1,10.0,7.5),  # gpu_short_route_
 'mem_path_saved_towers': W(0.147,0.295,0.834),# gpu_memory_compare_ vs HBM2-class
 'crsb_idle_saved': W(0.0025,0.036,0.1425),    # am_nonvolatile_idle_ (average power, not peak)
 'his_optical_pJb': W(0.27,0.23,0.19),         #  the optical link range
}
# GPU-v5 power split (assumption anchored to SC'25 / ASAP 2024, GPU-v5.md)
SPLIT = {'static':0.25,'arithmetic':0.30,'memory path':0.18,'global/die-to-die':0.135,'local':0.135}

# ---- 1. package options ----
D2D_pJb = {  # die-to-die energy per bit, worst/mid/best
 'board': W(10.0,6.0,5.0),          #  registered board level
 '2.5D': W(0.6,0.4,0.25),           # UCIE / TSMC 2025 (public)
 '3D':   W(0.05,0.03,0.015),        # UCIe-3D 9 um / 1 um (public); worst ASSUMED 0.05 for coarse pitch
}
F_REM = W(0.05,0.075,0.10)     # ASSUMED share of total power still in short electrical die-to-die + memory PHY after the optical global routes
LEAK_PEN = W(0.10,0.05,0.02)   # ASSUMED static-power rise from hotter stacked layers
F_GLOB_REM = W(0.03,0.05,0.07) # ASSUMED share still in on-die electrical global wires

def stack_yield(n, y_kgd=W(0.99,0.995,0.998), y_bond=W(0.995,0.998,0.9995)):
    return [round(k**n * b**(n-1),4) for k,b in zip(y_kgd,y_bond)]

def package_compare:
    out=[]
    def opt(key,name,d2d,layers,cool,mem,the,public,feas,notes):
        e=[]
        for i in range(3):
            s=0.0
            if d2d in ('3D',):
                s += F_REM[i]*(1-D2D_pJb['3D'][i]/D2D_pJb['2.5D'][i]) - SPLIT['static']*LEAK_PEN[i]
            if d2d=='board':
                s -= F_REM[i]*(D2D_pJb['board'][i]/D2D_pJb['2.5D'][i]-1)*0.1  # board hops cost more (only 10% of that traffic leaves the board unit: ASSUMED)
            if layers[i]>1:
                s += F_GLOB_REM[i]*(1-1/math.sqrt(layers[i]))
            if the: s = 1-(1-s)*(1-REG['gpu_v5_saving'][i])
            e.append(round(s,4))
        heat=[0.6*layers[i] for i in range(3)]   # W/mm2 footprint at 0.6 W/mm2 per layer (gpu_3d_shrink basis; B200 1000 W / ~1700 mm2 ~0.6)
        ok=[heat[i]<=cool[i] for i in range(3)]
        dens=[round(min(layers[i]*(0.9,0.95,0.97)[i], cool[i]/0.6),2) for i in range(3)]
        out.append(dict(key=key,name=name,d2d_pJb=D2D_pJb[d2d],layers=layers,power_saved_same_work=e,
                        footprint_heat_Wmm2=heat,cooling_limit_Wmm2=cool,heat_ok=ok,compute_per_footprint=dens,
                        stack_yield=stack_yield(max(layers)) if max(layers)>1 else [1,1,1],memory=mem,the=the,public=public,feasible=feas,notes=notes))
    c1,c2=REG['cool_limit_Wmm2'],REG['cool_limit_2face_Wmm2']
    opt('PK0','GPU-v5 partial: the pieces around/inside a vendor GPU (HGPUIMPROVE1)','2.5D',W(1,1,1),c1,'the towers beside HBM',True,'vendor GPU public; the pieces the','today-class parts + bench of TwinPath/HoldGate','build-chain step 0 / buyer option ()')
    opt('PK1','Board-level SUPERUNIT #265 (separate packages on the rack board)','board',W(1,1,1),c1,'HBM/towers per package',True,'the filed (PPA-16)','yes','C-floor; chip-to-chip messages leave the package')
    opt('PK2','2.5D package: own GPU chiplets + CPU core #36 + HBM/towers on the #11 base/interposer','2.5D',W(1,1,1),c1,'HBM4-class + towers beside',True,'2.5D CoWoS-class is PUBLIC (B200/Rubin)','yes (CoWoS-L to 9.5 reticle 2027)','lowest risk own-GPU tier')
    opt('PK3','3D stack only: memory/logic stacked, no interposer','3D',W(2,2,4),c1,'stacked DRAM/SRAM on logic only (capacity-limited)',True,'3D SoIC PUBLIC','partial: HBM-class capacity cannot fit on top; heat-capped on 1 cooled face','fails capacity + heat alone')
    opt('PK4','Hybrid 3.5D: 3D compute-on-base-die + 2.5D interposer with HBM','3D',W(2,2,2),c1,'HBM4-class beside',False,'PUBLIC (AMD MI300/MI355)','yes (shipping class)','public baseline for the hybrid')
    opt('PK5','Hybrid 3.5D + the pieces: TwinPath/HoldGate optical global, towers, #171 interleaved channels, two-sided/two-phase cooling, Syldrun control','3D',W(2,2,2),c2,'towers + HBM hybrid ( Q3)',True,'combination-only on PUBLIC hybrid','yes + bench the optics/towers','M lead')
    opt('PK6','PK5 + 2-4 folded logic layers ( cube/fold) + CrSb idle-hold layer','3D',W(2,3,4),c2,'towers main + HBM option',True,'combination-only','needs bench (stack heat, CrSb)','P lead')
    opt('PK7','Capsule tube hybrid (): facets around a coolant core, ring/torus links','3D',W(3,6,13) and W(2,4,4),c2,'towers around',True,'ANTICIPATED form; combination-only','needs bench (seals, facet assembly)','P alternate')
    opt('PK8','Monolithic single die (everything on one die)','2.5D',W(1,1,1),c1,'DRAM cannot share a logic die',False,'-','FAIL: over reticle, 1.9-33x cost per good unit','kept only as a listed low-ranked option')
    opt('PK9','Wafer-scale with spare tiles + the towers (P-only extreme)','3D',W(1,1,1),c1,'on-wafer SRAM (WSE-3 class) + towers',True,'PUBLIC route (Cerebras)','P-only, needs wafer partner','extreme upper bound; not a lead')
    return out

# ---- 2. block design per tier ----
SIZE_W = {'T1 edge':130,'T2 workstation':600,'T3 datacentre':1200,'T4 hyperscale':1800}  # GPU-v5 reference classes (T3 = GB200 B200 cap 1200 W public; T4 1.8 kW = GPU-v5 ASSUMPTION)
EFF_TFW = W(4.5, 5.56, 9.72)   # FP8 dense TF/W, same-node public: B200 HGX 4.5PF/1000W; Rubin lower bound 17.5PF/(227kW/72); Rubin at reported ~1.8 kW (NOT official)
CLK = W(1.6,2.0,2.4)            # GHz band: B200 tensor 1.86 / MI355X 2.4 (public)
AREA_8192 = 2*858/160           # mm2 per 8192-FP8-MAC unit upper bound (B200: 2 reticle dies, 160 physical SMs) ~10.7
TIERS = {
 'C': dict(pkg='PK2', mac=4096, layers=1, sram_kb=512, llc_mb=0.5, cool=REG['cool_limit_Wmm2']),
 'M': dict(pkg='PK5', mac=8192, layers=2, sram_kb=768, llc_mb=1.0, cool=REG['cool_limit_2face_Wmm2']),
 'P': dict(pkg='PK6', mac=8192, layers=4, sram_kb=1024, llc_mb=2.0, cool=REG['cool_limit_2face_Wmm2'], budget_x=2.0),  # P: 2x package power on ~M footprint (ASSUMED power delivery; needs bench)
}
def block_design(pk):
    sav={p['key']:p['power_saved_same_work'] for p in pk}
    rows=[]
    for size,Wb in SIZE_W.items:
        for t,c in TIERS.items:
            s=sav[c['pkg']]
            Wt=Wb*c.get('budget_x',1.0)
            eff=[EFF_TFW[i]/(1-s[i]) for i in range(3)]
            # units fixed in silicon: sized so the newest-node (best) efficiency fills the budget at the mid clock; worse cases are power-capped
            U=max(4, int(round(Wt*eff[2]*1e12/(2*c['mac']*CLK[1]*1e9)/4))*4)
            peak=[min(2*U*c['mac']*CLK[i]*1e9, Wt*eff[i]*1e12) for i in range(3)]
            pw=[peak[i]/(eff[i]*1e12) for i in range(3)]
            clk_eff=[peak[i]/(2*U*c['mac']*1e9) for i in range(3)]
            area=U*AREA_8192*c['mac']/8192
            foot=area/c['layers']
            dens=Wt/foot
            cool_ok=[dens<=c['cool'][i] for i in range(3)]
            split={k:round(Wt*v,1) for k,v in SPLIT.items}
            rows.append(dict(size=size,tier=t,package=c['pkg'],budget_W=Wt,effective_clock_GHz=[round(x,2) for x in clk_eff],units=U,mac_per_unit_cycle_fp8=c['mac'],
                clock_GHz=CLK,peak_fp8_PF=[round(x/1e15,2) for x in peak],peak_fp16_PF=[round(x/2e15,2) for x in peak],
                peak_fp4_PF=[round(2*x/1e15,2) for x in peak],power_at_peak_W=[round(x) for x in pw],
                eff_TF_per_W=[round(x,2) for x in eff],sram_per_unit_KB=c['sram_kb'],llc_MB=round(U*c['llc_mb'],1),
                logic_layers=c['layers'],silicon_mm2_upper=round(area),footprint_mm2=round(foot),footprint_W_mm2=round(dens,2),
                cooling_ok=cool_ok,power_split_W=split))
    return rows

def vs_public(rows):
    pub={'Rubin (FP8 dense 17.5 PF)':17.5,'MI355X (5.03)':5.03,'B200 GB200 (5.0)':5.0,'B200 HGX (4.5)':4.5}
    out={}
    for r in rows:
        if r['size'] in ('T3 datacentre','T4 hyperscale'):
            out[r['size']+' '+r['tier']]={k:[round(x/v,2) for x in r['peak_fp8_PF']] for k,v in pub.items}
    return out

def eff_vs_public(pk):
    sav={p['key']:p['power_saved_same_work'] for p in pk}
    pub={'MI355X 3.59 TF/W':3.59,'B200 HGX 4.5 TF/W':4.5,'Rubin >=5.56 TF/W (bound from NVL72 227 kW/72)':5.56,'Rubin ~9.72 TF/W (if ~1.8 kW, reported not official)':9.72}
    return {'his_TF_per_W':{t:[round(EFF_TFW[i]/(1-sav[c['pkg']][i]),2) for i in range(3)] for t,c in TIERS.items},'public':pub}
def same_power_vs_rubin(pk):
    """Rubin-class node, same power: compute-bound gain only if freed watts are reinvested (GPU-v5 rule)."""
    sav={p['key']:p['power_saved_same_work'] for p in pk}
    return {k:[round(1/(1-x),3) for x in sav[k]] for k in ('PK0','PK2','PK5','PK6')}

def run:
    pk=package_compare; rows=block_design(pk)
    res=dict(anchors=ANCH,registered_reused=REG,split=SPLIT,assumed={'F_REM':F_REM,'LEAK_PEN':LEAK_PEN,'F_GLOB_REM':F_GLOB_REM,'EFF_TFW':EFF_TFW,'CLK':CLK,'AREA_8192_mm2':round(AREA_8192,2)},
             packages=pk,block=rows,vs_public=vs_public(rows),eff_vs_public=eff_vs_public(pk),same_power_vs_rubin=same_power_vs_rubin(pk),
             crsb_idle_avg_power_saved=REG['crsb_idle_saved'],c2c_decode=REG['c2c_decode'],superunit_dm_saved=REG['superunit_dm_saved'])
    return res

# ---- tests ----
def tests(res):
    t=[]
    pk={p['key']:p for p in res['packages']}
    t.append(('C<M<P saving mid', pk['PK2']['power_saved_same_work'][1] < pk['PK5']['power_saved_same_work'][1] < pk['PK6']['power_saved_same_work'][1]))
    t.append(('no over-unity', all(0<=x<1 for p in res['packages'] for x in p['power_saved_same_work'] if p['the']) ))
    t.append(('3D-only heat fails worst', pk['PK3']['heat_ok'][0] is False))
    t.append(('peak formula', all(abs(r['peak_fp8_PF'][i]-2*r['units']*r['mac_per_unit_cycle_fp8']*r['effective_clock_GHz'][i]*1e9/1e15)<=0.01*r['peak_fp8_PF'][i]+0.01 for r in res['block'] for i in range(3))))
    t.append(('clock within public band', all(r['effective_clock_GHz'][i]<=2.4+1e-9 for r in res['block'] for i in range(3))))
    t.append(('fp16 = fp8/2', all(abs(r['peak_fp16_PF'][1]*2-r['peak_fp8_PF'][1])<0.02 for r in res['block'])))
    t.append(('all cases within budget', all(r['power_at_peak_W'][i]<=r['budget_W']+1 for r in res['block'] for i in range(3))))
    by={(r['size'],r['tier']):r for r in res['block']}
    t.append(('C<M<P peak per size (mid)', all(by[(s,'C')]['peak_fp8_PF'][1]<=by[(s,'M')]['peak_fp8_PF'][1]<=by[(s,'P')]['peak_fp8_PF'][1] for s in SIZE_W)))
    return t

if __name__=='__main__':
    r=run; T=tests(r)
    r['tests']=[{'name':n,'pass':bool(p)} for n,p in T]
    json.dump(r,open('SIM-RESULTS-.json','w'),indent=1)
    for n,p in T: print('PASS' if p else 'FAIL', n)
    for p in r['packages']: print(p['key'],p['power_saved_same_work'],p['heat_ok'],p['compute_per_footprint'],p['stack_yield'])
    for b in r['block']: print(b['size'],b['tier'],b['budget_W'],b['effective_clock_GHz'],b['units'],b['mac_per_unit_cycle_fp8'],b['peak_fp8_PF'],b['power_at_peak_W'],b['footprint_mm2'],b['footprint_W_mm2'],b['cooling_ok'])
    print(json.dumps(r['vs_public'])); print(r['same_power_vs_rubin'])

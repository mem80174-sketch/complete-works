import json, csv, os, math, io, contextlib
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO):
    import system as S
R=S.R
K={
'B10_HG_CARRY':{'carry':1},'B10_3D_CUBE':{'cluster':'cube'},'B10_HYB_OPT_SI':{'link':'3tier'},'B10_OVF_LANE':{'overflow':1},
'B10_SANDWICH_SUB1':{'lanes':'triad'},'B10_EVERY_LANE_SUB1':{'lanes':'every'},'B10_INROAD_SWITCH':{'inroad':1},'B10_INV_PATH_BAL':{'lanes':'triad'},
'B10_COLLATZ_FOLD':{'collatz':1},'B10_PRIME_MOBIUS_PACK':{'banks':'prime'},'B10_WHEEL_PYR':{'trays':1},'B10_NEGEXP_SCALE':{'fmt':'negexp'},
'B10_FLASHPOINT_EXIT':{'flash':'exit'},'B10_TAPER_ROOT_VEIN':{'roots':'taper','hub':'roots'},'B10_UNEQUAL_DIRECT_EXIT':{'hub':'direct_center45'},
'B10_TIER1_CU_GEM_LOCAL':{'link':'3tier'},'B10_TIER2_LASER_PRISM_OPT':{'link':'3tier'},'B10_TIER3_WAVE_HOP_PAST':{'link':'3tier'},'B10_3TIER_CUDA_SECURITY':{'sec':1},
'B10_CRYSTAL_WRAP_RACK':{'sec':1},'B10_PATHCUT_NEUTRALIZE':{'sec':1},'B10_TEMPCLOUD_UNDO':{'sec':1},'B10_SQUARED_EXP_JUMP':{'jump':2},
'B10_4MOD_HEAT_ENERGY_FREQ':{'sense':1},'B10_4MOD_EM_WDM_OPTICAL':{'sense':1},'B10_4MOD_NCC_CLOSED_LOOP':{'sense':1},'B10_CER_HEX':{'thermal':1},
'B11_3D_HEX_CUBE_STACK':{'cluster':'hex'},'B11_CERAMIC_THERMAL_FRAME':{'thermal':1},'B11_CONE_ENTRY':{'hub':'cone'},'B11_HG_RAPID_EXIT':{'doors':8},
'P5_3D_XHUB_OMNI':{'hub':'xhub'},'P5_8DOOR_HG_EXIT':{'doors':8},'P5_CERAMIC_EDGE_FRAME':{'thermal':1},'P5_CONE_ENTRY':{'hub':'cone'},'P5_DP_FAULT_BYPASS':{'bypass':1},
'P5_ENDPOINT_VIA_LAND':{'hub':'xhub'},'P5_HOLLOW_HEX_STACK':{'cluster':'hollow_hex'},'P5_MORPHING_UNIV_EXIT':{'exits':'morph'},'P5_ROUTING_SHAPE_LIB':{'hub':'xhub'},'P5_W_OVERLAY_SYNC':{'hub':'xhub_w'},
'P6_SUBLEVEL_UNDERLANE':{'lanes':'under'},'P6_MULTI_DOMAIN_FALLBACK':{'fallback':3},'P6_GEM_SILICON_HYBRID':{'thermal':1},'P6_ADAPTIVE_STIFF_SUB':{'thermal':1},
'P7_SYL_CONTROL_LAYER':{'ctrl':1},'P7_SYL_MULTICUDA_FALLBACK':{'fallback':3},
}
for k in ['P6_COLLATZ_STATE_GATE','P6_DECOY_BAIT_DOORS','P6_ENTRY_EXIT_MARKERS','P6_HOLDGATE_QUAR_SCRUB','P6_MTD_SLOT_REMAP','P6_NATIVE_HYBRID_CUDA','P6_UPSTREAM_HEAVY_TRACE','P7_SSC_4MOD_BASELINE_GUARD','P7_SSC_MULTIKEY_STREAMS','P7_SYL_BIDIR_TRACE_CLONES']:
    K[k]={'sec':1}
X={'INV434':{'link':'3tier'},'HSYSCOOL1':{'thermal':1},'HFINSWEEP1':{'thermal':1},'HLANE2':{'lanes':'under'},'HROAD1':{'overflow':1},'HRAILTHRU1':{'link':'3tier'},
'HSTAGE1':{'exits':'morph'},'Q-CAPSULE-HYBRID-1':{'cluster':'hex'},'HFILED269':{'power':1},'HFUELBATT-INDEX-T4128U1':{'power':1},'HWRING-T4537U1':{'power':1},'CHOICE--1':{}}
NONE={'INV453':'steel furnace has no role in this math system','HSPILL1':'farm and digester loop has no role here','HSEASTATE1':'sea-state table is for ships','PICK--1':'sea-state pick is for ships',
'HSUBSHIP-QUICKDROP1':'ship dive system','PICK210':'satellite laser link is far outside a chip','PICK13':'robot arm trunk','HLADDER':'cooling tier ladder for buildings','PICK--1':'a recording sheet, not a design piece','CHOICE--6':'unpicked optional choice'}

# thermal: leakage rises about 2x per 30 K; a cooler stack cuts static power
def thermal_factor(dT): return 2**(-dT/30)

def parse(st):
    cfg={}; note=''
    if st.startswith('knob:') or st.startswith('ext:'):
        a,b=st.split(':')[1].split(',')
        cfg.update(K.get(a,{}))
        if st.startswith('knob:'): cfg.update(K.get(b,{}))
        elif b in X: cfg.update(X[b])
        else: note=NONE.get(b,'unmapped')
    else:
        for kv in st.split(';'):
            k,v=kv.split('='); cfg[k]=int(v) if v.isdigit else v
    if cfg.get('lanes')=='pyramid': cfg['lanes']='triad'
    return cfg,note

def evaluate(cfg,kind='ordinary'):
    c=dict(S.results[kind]['baseline']); c.update({k:v for k,v in cfg.items if k not in ('thermal','power')})
    if c['fmt']!='block': c['net']=0
    e=S.interp(c,kind,0.01)
    r=S.system(c,kind,0.01)
    return e,r['latency_ps']

base={k:S.results[k]['baseline_pJ'] for k in S.WK}
blat={k:S.results[k]['baseline_r']['latency_ps'] for k in S.WK}
summary=[]
for fn in ('BEST-COMBOS.csv','private/BEST-COMBOS-PRIVATE.csv'):
    rows=list(csv.DictReader(open(fn)))
    for row in rows:
        if row['settings']=='private': continue
        cfg,note=parse(row['settings'])
        if note:
            row['retest_result']='not retested as a pair: '+note; continue
        parts=[]
        for kind in ('ordinary','outliers','wide'):
            e,l=evaluate(cfg,kind); parts.append(f'{kind} {100*(e/base[kind]-1):+.1f}% energy')
            summary.append((row['combo'],kind,e/base[kind]-1,l/blat[kind]-1))
        e,l=evaluate(cfg,'ordinary')
        row['retest_result']='; '.join(parts)+f'; latency {100*(l/blat["ordinary"]-1):+.1f}%'
        if cfg.get('carrier'): row['retest_result']+='; forces an optical link; against WDM on the same optical link carrier saves at most 11% of link bits'
        if cfg.get('thermal'): row['retest_result']+='; cooling partner unmeasured, each 3 K cooler saves about 0.7%'
        if cfg.get('power'): row['retest_result']+='; power partner supplies the same load, no change to math energy'
    with open(fn,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader; w.writerows(rows)

# full combined latest design with every piece on
FULL=dict(fmt='negexp',res=4,carry=1,hub='xhub_w',cluster='hollow_hex',lanes='under',flash='exit',roots='taper',link='3tier',overflow=1,bypass=1,exits='morph',banks='prime',inroad=1,sec=1,fallback=3,sense=1,backup=1,ctrl=1)
full={k:{'pJ':S.interp(FULL,k,0.01),'r':S.system(FULL,k,0.01)} for k in S.WK}
FULLB=dict(FULL,fmt='block',net=1,res=0)
fullb={k:S.interp(FULLB,k,0.01) for k in S.WK}
# ablation of the full design on ordinary
abl={}
for key in FULL:
    c=dict(FULL); c[key]=S.results['ordinary']['baseline'].get(key,S.DEF[key])
    abl[key]=S.interp(c,'ordinary',0.01)-full['ordinary']['pJ']
# best design plus security
bestsec={k:S.interp(dict(S.results[k]['best'],sec=1,fallback=3,sense=1,backup=1),k,0.01) for k in S.WK}

# security overhead sensitivity: checks once per 64, 512, 4096 ops
secs={n:(R['security']['overhead_total_pJ']/n)/base['ordinary'] for n in (64,512,4096)}
# partner combos
P={}
b=S.results['ordinary']['baseline']; br=S.system(b,'ordinary',0.01)
# HoldGate gating of unchanged link values
g=np.random.default_rng(1); stream=np.repeat(g.integers(0,256,2000),2)[:4000]
unch=float(np.mean(stream[1:]==stream[:-1]))
P['001 HoldGate']={'unchanged_share_in_test_stream':unch,'wire_saving_pJ':br['wire_pJ']*unch}
# crystal unit / optical core: break-even optical energy per MAC
P['011 crystal core']={'baseline_math_pJ':br['math_pJ'],'break_even_optical_pJ_per_MAC':br['math_pJ']}
# HyperIDs: compute-in-memory removes wire cost
P['014/015 HyperIDs']={'wire_removed_pJ':br['wire_pJ'],'share':br['wire_pJ']/br['total_pJ']}
# GEM and materials thermal
P['016 GEM and materials']={f'{d}K_cooler_saving_pct':100*br['static_pJ']*(1-thermal_factor(d))/br['total_pJ'] for d in (1,3,5,10)}
# control layer
P['006/046 control layer']={'saving_pct':100*(S.interp(dict(b,ctrl=0),'ordinary',0.01)/base['ordinary']-1)}
# multi-lane and self-refilling lanes
P['003/022 lanes']={'shoulder_vs_always_pct':100*(1-R['overflow'][0.75]['shoulder']['powered_lane_cycles']/R['overflow'][0.75]['always']['powered_lane_cycles'])}
# rack-edge storage and super cable: off-chip link
P['004/010 off-chip']={'ucie_pJ_per_value':br['bits']*0.25,'cpo_pJ_per_value':br['bits']*6.25}
# color-coded optical core
P['008 color core']={'carrier_bits_saved':R['carrier'][8]['bits_saved_per_value']}
# H-tree superlink
P['009 H-tree superlink']={'htree_vs_xtree_wire':R['hub']['htree']['unique_wire_mm']/R['hub']['xtree45']['unique_wire_mm']}
# CUDA replacement and hybrid runtime: translation overhead per kernel launch
P['047/048 CUDA bridge']={'break_even':'a translation step costing T ops is under 1% once a kernel does 100 T ops'}
# security hardware and observer
P['055/056 security hardware']={'overhead_share':(bestsec['ordinary']-S.results['ordinary']['best_pJ'])/S.results['ordinary']['best_pJ']}
# power: energy per 1e12 MAC
e12=base['ordinary']*1e12/1e12
P['power']={'joules_per_1e12_MAC':e12,'watts_at_100_TMAC_s':e12*100}
# reuse: recapture of unused returns
P['reuse']={'note':'energy already spent in switching cannot be recovered by a digital return path; reuse here is operand reuse','reuse_1_vs_16':S.OUT['sensitivity']['ordinary']['reuse1_scale0.25'][1]/base['ordinary']}
# optical break-even inside the system
P['optical']={o:S.interp(dict(b,link='3tier'),'ordinary',0.01,opt=o,reuse=1,scale=1.0) for o in (50,100,400,6250)}
json.dump({'sec_share':secs,'full':full,'full_block':fullb,'ablation':abl,'best_with_security':bestsec,'partners':P,'combos':summary},open('raw/combos.json','w'),indent=1,default=float)
print({k:(round(v['pJ'],3),round(base[k],3)) for k,v in full.items})
print(fullb)
print({k:round(v,4) for k,v in abl.items})
print(bestsec)
print(json.dumps(P,default=float))
for kind in ('ordinary','outliers','wide'):
    ss=sorted([s for s in summary if s[1]==kind],key=lambda z:z[2])
    print(kind,[(s[0][:50],round(100*s[2],1)) for s in ss[:4]])
print(len({s[0] for s in summary}))

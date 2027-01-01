# Item 23 (, verbatim): ""
# (a) shadow copies of both CUDAs, all encrypted, each side has the other's instructions: checked against  (never take others' data, only keep yours) and  (never cheat, steal or lie).
# (b) delegation layouts sphere, Venn, boxes (and the pooled model already run), push down, pull when idle, and the reverse (small units up to the brains), high priority at the central and side brains.
# Every parameter marked (A) is mine. Worst / middle / best. Saved in item23_check.json.
import json, random, heapq, math
random.seed(23)
CASES=("worst","mid","best"); out={}
F=json.load(open('../work-match-2026-11-18/full_space.json'))['20000']
WIN=F['classes']['FULL DMZ (key mesh + shielded moving volleys)']; RLY=F['relay']['FULL DMZ (key mesh + shielded moving volleys)']['DMZ wipe to placeholder, the takeover erases the CUDA while taking over ()']
FS=json.load(open('failsafe_check.json'))
# ---------------- (a) shadow copies
WORD=32; ENC_ns={"worst":0.05,"mid":0.03,"best":0.01}; ENC_pJ=0.5; LINKLOAD={"worst":0.45,"mid":0.35,"best":0.20}  # (A) encryption time and energy per word; share of the DMZ link busy with the normal stream
HASH_MISS=2.0**-32                                                                                                     # (A) compare of the two copies by a 32-bit tag
WORDT={"worst":3.2,"mid":1.6,"best":0.64}; HOP={"worst":8.872,"mid":6.426,"best":5.174}                                 # the saved word time and hop energy
base_wrong=[FS[c]["latch + check + 2 retries"]["wrong_value_rate"] for c in CASES]
out['a']={}
variants=[("S0: no copies, sealed matching only (the current winner)",dict(copies=0,plain_hold=False,erased=False,compare=False)),
("S1: each side holds the other's instructions only as ciphertext it cannot open; used inside the sealed zone",dict(copies=1,plain_hold=False,erased=False,compare=True)),
("S2: copies opened only inside the sealed zone to run, then wiped ( wipe)",dict(copies=1,plain_hold=False,erased=True,compare=True)),
("S3: each side keeps the other's instructions in the clear and runs them locally",dict(copies=1,plain_hold=True,erased=False,compare=True))]
for i,c in enumerate(CASES):
    rows={}
    for nm,v in variants:
        rho=LINKLOAD[c]*(1+v['copies']); wait=WORDT[c]*(rho/(1-rho)-LINKLOAD[c]/(1-LINKLOAD[c]))   # extra queueing on the shared link when the copy rides along
        lat=WIN['latency_ns'][i]+(ENC_ns[c]*2 if v['copies'] else 0.0)+wait
        en=WIN['energy_pJ'][i]+(HOP[c]*v['copies']+ENC_pJ*2 if v['copies'] else 0.0)
        wrong=base_wrong[i]*(HASH_MISS if v['compare'] else 1.0)
        retained=0.0 if v['copies']==0 else (0.0 if v['erased'] and False else float(WORD))
        if v['erased']: retained=RLY['relay_residue_bits_per_word'][i]
        plain_ns=0.0
        if v['erased']: plain_ns=RLY['relay_plaintext_window_ns'][i]
        if v['plain_hold']: plain_ns=float('inf')
        r1_read = (not v['plain_hold']) and plain_ns==0.0
        r1_rest = retained==0.0
        rows[nm]=dict(match=WIN['chain_worst_mid_best'][i],wrong_value_rate=wrong,latency_ns=lat,energy_pJ=en,link_load=rho,retained_other_bits_per_word=retained,plaintext_window_ns=plain_ns,
                      exposure_tap_share=WIN['eavesdropper_one_detector_reads_share'][i] if not v['plain_hold'] else 1.0,R1_never_read_others=r1_read,R1_keep_only_yours=r1_rest,t1045_consent_needed=bool(v['copies']))
    out['a'][c]=rows
# ---------------- (b) delegation layouts
N_UNITS=24; BR_SPEED=4.0; NJ=6000; HIGH=0.10; HEAVY=0.20
LOAD={"worst":0.95,"mid":0.80,"best":0.50}
def layout(name):
    # returns unit reach (set of brains per unit), unit hops from its brain, entry weights over domains (list of brain sets)
    if name=="pool (the model already run)": return [{0,1,2}]*N_UNITS,[1]*N_UNITS,[({0,1,2},1)]
    if name=="boxes (3 disjoint, one brain each)": return [{k//8} for k in range(N_UNITS)],[1]*N_UNITS,[({0},8),({1},8),({2},8)]
    if name=="Venn (3 overlapping circles)":
        reg=[({0},4),({1},4),({2},4),({0,1},3),({0,2},3),({1,2},3),({0,1,2},3)]
        reach=[];
        for r,n in reg: reach+= [r]*n
        return reach,[1]*N_UNITS,reg
    if name=="sphere (inner core reached by all, outer shells by one brain through the core)":
        reach=[{0,1,2}]*6+[{0}]*6+[{1}]*6+[{2}]*6
        return reach,[1]*6+[2]*18,[({0,1,2},1)]
LAYS=["pool (the model already run)","boxes (3 disjoint, one brain each)","Venn (3 overlapping circles)","sphere (inner core reached by all, outer shells by one brain through the core)"]
POLS=["down: brain pushes to the shortest unit queue","pull: idle units take from the brains","up: units send jobs up to the brains"]
def sim(c,lay,pol,seed):
    random.seed(seed); reach,hops,entries=layout(lay)
    J=[(random.randint(1,10),random.randint(1,10),random.random<HIGH) for _ in range(NJ)]
    mean_d=sum(d for s,d,h in J)/NJ; cap=N_UNITS+3*BR_SPEED
    lam=LOAD[c]*cap/mean_d; t=0; arr=[]
    for _ in range(NJ): t+=random.expovariate(lam); arr.append(t)
    thr=sorted(s*d for s,d,h in J)[int(NJ*(1-HEAVY))]
    free=[0.0]*(N_UNITS+3)   # units 0..23, brains 24..26
    lat=[];hlat=[];work=0.0;hopsum=0;shared=0;busy=0.0;fin=0.0;overflow=0
    for k,(s,d,h) in enumerate(J):
        now=arr[k]
        # entry domain
        dom=random.choices([e[0] for e in entries],weights=[e[1] for e in entries])[0]
        heavy=s*d>=thr
        if lay.startswith("boxes") or lay.startswith("Venn"): brains=sorted(dom)
        else: brains=[0,1,2] if lay.startswith("pool") or lay.startswith("sphere") else sorted(dom)
        if lay.startswith("sphere"): brains=[0,1,2]
        units=[u for u in range(N_UNITS) if reach[u]&set(brains) or (lay.startswith("sphere") and reach[u]&{0,1,2})]
        if lay.startswith("boxes") or lay.startswith("Venn"): units=[u for u in range(N_UNITS) if reach[u]&dom]
        if lay.startswith("pool"): units=list(range(N_UNITS))
        if lay.startswith("sphere"): units=[u for u in range(N_UNITS) if (reach[u]==({0,1,2}) or True)]
        bsel=[24+b for b in brains]
        brain_ok=min(free[b] for b in bsel)-now<2.0*mean_d
        if h or (heavy and pol.startswith("down") and brain_ok):
            cand=bsel; hp=0 if h else 1
            tgt=min(cand,key=lambda x:free[x]); sp=BR_SPEED; hop=1
        else:
            if pol.startswith("down"):
                tgt=min(units,key=lambda u:max(free[u],now)); tgt=min(units,key=lambda u:(max(free[u]-now,0)/mean_d)//1*1000+random.random); hop=hops[tgt]
            elif pol.startswith("pull"):
                # heavy jobs wait on the brain queue; light jobs go to whichever eligible unit frees first
                tgt=min(units+bsel,key=lambda x:free[x]) if heavy else min(units,key=lambda u:free[u]); hop=hops[tgt] if tgt<N_UNITS else 1
            else:
                u=random.choice(units); backlog=max(free[u]-now,0)/mean_d
                if backlog>3.0 or (heavy and brain_ok): tgt=min(bsel,key=lambda x:free[x]); hop=1+ (hops[u]-1)
                else: tgt=u; hop=0
            sp=BR_SPEED if tgt>=N_UNITS else 1.0
        sp=BR_SPEED if tgt>=N_UNITS else 1.0
        start=max(free[tgt],now+0.02*hop*mean_d*0+0.0); w=d/sp
        free[tgt]=start+w; fin=max(fin,start+w); work+=d; hopsum+=hop
        lat.append(start+w-now+0.02*hop*mean_d); 
        if h: hlat.append(lat[-1])
        # exposure: ran on a server reachable from more than one brain domain
        if tgt<N_UNITS and len(reach[tgt])>1: shared+=1
        if tgt>=N_UNITS and lay.startswith("pool"): shared+=1
    util=work/(cap*fin)
    mean_hops=hopsum/NJ
    chain=[1-(1-m)**max(1.0,1+mean_hops*0) for m in WIN['chain_worst_mid_best']]
    # extra links crossed: sphere outer units add one link; local units add none
    chain=[1-(1-m)*(1+mean_hops)/2.0 for m in WIN['chain_worst_mid_best']]   # the winner counts one link; each extra link crossed multiplies its failure rate
    energy=(work+0.03*mean_d*hopsum)/NJ
    return dict(mean_time=sum(lat)/NJ,high_priority_time=sum(hlat)/len(hlat),utilization=util,exposure_shared_share=shared/NJ,energy_per_job=energy,mean_hops=mean_hops,match=chain[["worst","mid","best"].index(c)] if False else chain)
out['b']={}
for c in CASES:
    rows={}
    for lay in LAYS:
        for pol in POLS:
            rs=[sim(c,lay,pol,s) for s in (1,2,3)]
            agg={k:(sum(r[k] for r in rs)/3 if k!='match' else [sum(r['match'][i] for r in rs)/3 for i in range(3)]) for k in rs[0]}
            rows[f"{lay} | {pol}"]=agg
    out['b'][c]=rows
json.dump(out,open('item23_check.json','w'),indent=1,default=str)
for c in CASES:
    print(c)
    for k,v in out['a'][c].items: print(f"  a {k[:60]:60s} lat {v['latency_ns']:.2f} en {v['energy_pJ']:.1f} wrong {v['wrong_value_rate']:.1e} retained {v['retained_other_bits_per_word']} win {v['plaintext_window_ns']} R1read {v['R1_never_read_others']} R1rest {v['R1_keep_only_yours']}")
    for k,v in out['b'][c].items: print(f"  b {k[:100]:100s} t {v['mean_time']:.2f} hp {v['high_priority_time']:.2f} util {v['utilization']:.3f} exp {v['exposure_shared_share']:.2f} en {v['energy_per_job']:.2f} hops {v['mean_hops']:.2f}")

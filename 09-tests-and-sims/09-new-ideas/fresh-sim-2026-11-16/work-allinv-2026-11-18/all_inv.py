#  /  /  / : all-inventions pass. The-only baselines come from the saved results (REDO2, core, cpu_sim); today's translator levers are tested on the quantities they can touch.
# Every figure (A) is mine. Worst / middle / best everywhere. Nothing here edits the claims or drafts.
import json, sys, math
sys.path.insert(0,'../work-match-2026-11-18')
import engine as E
CASES=("worst","mid","best")
FS='../'
RB=json.load(open(FS+'work-redo2-2026-11-18/results/rb_summary.json')); CORE=json.load(open(FS+'work-core-2026-11-18/core_sims.json')); CPU=json.load(open(FS+'results/cpu_sim.json'))["towers"]
F=json.load(open('../work-match-2026-11-18/full_space.json')); T=json.load(open('../work-match-2026-11-18/timing_check.json')); BR=json.load(open('../work-match-2026-11-18/brain_check.json'))
out={}
# S1: routing at the endpoint counts of the tiles and towers (1,024 / 2,048 / 4,096 lanes), route only, the modifiers (spares, HoldGate, TwinPath) on or off
routes=[("none",1,"-"),("table",1,"-"),("tree",4,"steer"),("tree",8,"steer"),("roots",8,"steer"),("veins",4,"steer"),("veins",8,"steer"),("prism",8,"steer"),("prism",16,"steer"),("prism",32,"steer"),("grid",1,"steer"),("domino",7,"steer"),("mahjong",144,"steer"),("maze",4,"steer")]
out["S1"]={}
for need in (1024,2048,4096):
    rows=[]
    for ro in routes:
        for mo in ((0,0,0),(0,1,1),(1,1,1)):
            r={c:E.evaluate(,ro,mo,need,c) for c in CASES}
            rows.append(dict(route=f"{ro[0]}{'' if ro[0] in('none','table') else ro[1]}",mods="".join(map(str,mo)),success=[r[c]['success'] if r[c]['covers'] else 0.0 for c in CASES],latency_ns=[r[c]['latency_ns'] for c in CASES],margin_dB=[r[c]['margin'] for c in CASES]))
    out["S1"][str(need)]=rows
# S2: tower yield (lanes n, lane failure rate p worst/mid/best = 0.04/0.01/0.001): the spares (A6), local groups of 16, mirrored halves
def pgood(n,k,p):
    lp=math.log(p); lq=math.log(1-p); tot=0.0
    for i in range(0,k+1):
        tot+=math.exp(math.lgamma(n+1)-math.lgamma(i+1)-math.lgamma(n-i+1)+i*lp+(n-i)*lq)
    return min(1.0,tot)
PF={"worst":0.04,"mid":0.01,"best":0.001}
out["S2"]=[]
for n in (1024,2048,4096):
    opts=[("no spares",0.0,lambda p:pgood(n,0,p)),("the A6 spares 5% (global pool)",0.05,lambda p:pgood(n,int(n*0.05),p)),("the A6 spares 10% (global pool)",0.10,lambda p:pgood(n,int(n*0.10),p)),
          ("groups of 16 with 1 spare each (brain-style local)",1/16,lambda p:pgood(16,1,p)**(n//16)),("groups of 16 with 2 spares each",2/16,lambda p:pgood(16,2,p)**(n//16)),
          ("mirrored halves (two full copies, brain hemispheres)",1.0,lambda p:(1-p*p)**n)]
    for nm,ov,fn in opts:
        row=dict(lanes=n,option=nm,area_overhead=ov)
        for c in CASES: y=fn(PF[c]); row[c]=dict(yield_=y,yield_per_area=y/(1+ov))
        out["S2"].append(row)
# S3: return fire on a lane word (32 bits) from the translator timing results
out["S3"]=[]
for c in CASES:
    p=T[c]['latch_deskew']['p_word_exact']
    out["S3"].append(dict(case=c,p_word=p,after_1_repeat=1-(1-p)**2,after_2_repeats=1-(1-p)**3,throughput_factor_1=1.0/(1+(1-p)),throughput_factor_2=1.0/(1+(1-p)+(1-p)**2)))
# S4: qubits: classical readout only (the qubit ideas hold no quantum state; vote is classical error correction of a readout)
from math import comb
out["S4"]=[]
for c,pp in zip(CASES,(1e-2,1e-3,1e-4)):
    row=dict(case=c,p_physical=pp)
    for k in (1,3,5,7): row[f"vote_{k}"]=sum(comb(k,j)*pp**j*(1-pp)**(k-j) for j in range((k+1)//2,k+1))
    out["S4"].append(row)
# S5: software runtimes: translator winner (full DMZ), with the thin wall variants and the item-20 relay
out["S5"]={}
for need in ("300","2000","20000"):
    d=F[need]; cl=d['classes']; w=d['wall']; rl=d['relay']['FULL DMZ (key mesh + shielded moving volleys)']
    best_brain=min((m for k,m in d['brain'].items if k.endswith('| whole') and 'S2 mirrored' in k and 'G4' in k),key=lambda m:0)
    out["S5"][need]=dict(direct=cl["DIRECT (no DMZ: no key mesh, open wire)"],full_dmz=cl["FULL DMZ (key mesh + shielded moving volleys)"],bypass=w["(a) bypass: separate lanes, never touch"]["two-way volleys as before (no relay)"],shoot=w["(b) shoot through: same space, opposite directions"]["two-way volleys as before (no relay)"],
        relay_his=w["(a) bypass: separate lanes, never touch"]["DMZ wipe to placeholder, the takeover erases the CUDA while taking over ()"],brain_G4_S2=best_brain)
# baselines (the only)
out["B_chip"]={k:dict(paper=v['TBs']['paper'],worst=v['TBs']['worst'],mid=v['TBs']['mid'],best=v['TBs']['best']) for k,v in RB['sets'].items}
out["B_core"]=CORE["S-A"]; out["B_cpu"]=CORE["S-A2"]
json.dump(out,open('all_inv.json','w'),indent=1,default=str)
print("S1 best by worst success per size:")
for need,rows in out["S1"].items:
    b=sorted(rows,key=lambda r:(-round(r['success'][0],3),r['latency_ns'][0]))[:4]; print(need,[(r['route'],r['mods'],[round(x,3) for x in r['success']],[round(x,3) for x in r['latency_ns']]) for r in b])
    pr=[r for r in rows if r['route'].startswith('prism') and r['mods']=='011']; print('   prism',[(r['route'],[round(x,3) for x in r['success']],[round(x,3) for x in r['latency_ns']]) for r in pr])
print("S2");  [print(r['lanes'],r['option'][:45],round(r['worst']['yield_'],4),round(r['mid']['yield_'],4),round(r['best']['yield_'],4),round(r['worst']['yield_per_area'],3)) for r in out["S2"]]
print("S3",out["S3"]); print("S4",out["S4"])

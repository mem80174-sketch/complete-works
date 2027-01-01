# Check 2 lock pass: the game-board mazes (#1021 "", #1022 "Mazes and games like dos")
# and the cipher encasing (#0965 "...... ") as their OWN layers.
# Effects are stand-in assumptions (A). Encasing sits ON TOP of standard vetted encryption (classical ciphers alone are broken). Lane A multi-start on the full space + exhaustive over the two new layers x the
# saved best + exhaustive over new layers x (maze, filters, quarantine, clouds) around the Lane A best. Writes ck/lock_pass.json. Check only.
import sys, json, math, itertools, random
import numpy as np
W="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; sys.path.insert(0,W+"/work-c6-2026-11-19"); sys.path.insert(0,W+"/work-race-g1-2026-11-19")
import lock_battery as L
from lane_util import lane_A
ATK=L.ATK; NA=len(ATK)
#            brute side  replay mitm fault insider scan  dos  malware
EPG=np.array([.5,  .1,   .4,    .3,  .2,   .1,     .6,   0,   .5])   # game-board layer effectiveness per class (A)
GB_L=[0,.5,.8,1.0]; GB_NS=[0,1,2,3]; GB_FP=[0,5e-5,1e-4,2e-4]; GB_DOS=[1,1.05,1.1,1.15]; GB_Q=[0,.1,.2,.25]; GB_NAMES=["off","one game board","combined boards","combined and extended boards"]
EPE=np.array([.2,  .3,   .2,    .3,  .1,   .4,     .1,   0,   .2])   # cipher encasing (level 1) per class (A)
EPE2=np.array([.3, .4,   .4,    .5,  .15,  .6,     .2,   0,   .3])   # encasing + unlock only from the main servers (A)
EN_NS=[0,3,8]; EN_FP=[0,5e-5,1e-4]; EN_DOS=[1,1,1.15]; EN_NAMES=["off","cipher encasing","encasing + unlock only from main servers"]
SHARE=float(sys.argv[2]) if len(sys.argv)>2 else 0.4   # overlap of game boards with the existing mazes (A); sensitivity 0 / 0.2 / 0.4
SP=L.SP+[("gameboard",[0,1,2,3]),("encase",[0,1,2])]; NAMES=[n for n,_ in SP]; BASE=tuple(L.BASE)+(0,0)
def probs(p,case):
    q,det,fp,ns=L.probs(p[:-2],case); q=np.array(q); gb,en=p[-2],p[-1]; es=L.ESC[case]; mz=dict(zip(L.NAMES,p[:-2]))["maze"]
    if gb:
        e=np.minimum(.97,EPG*es*GB_L[gb])*(1-SHARE if mz else 1.0); f=1-e; f[ATK.index("denial of service")]*=GB_DOS[gb]; q=q*f
        det=[1-(1-d)*(1-GB_Q[gb]) for d in det]; fp+=L.FPM[case]*GB_FP[gb]; ns+=L.NSM[case]*GB_NS[gb]
    if en:
        e=np.minimum(.97,(EPE if en==1 else EPE2)*es); f=1-e; f[ATK.index("denial of service")]*=EN_DOS[en]; q=q*f
        fp+=L.FPM[case]*EN_FP[en]; ns+=L.NSM[case]*EN_NS[en]
    return np.minimum(q,.999),det,fp,ns
def J(p,case,prof):
    q,det,fp,ns=probs(p,case); wo,wf=L.PROFILES[prof]; ph=.5*q.max+.5*q.mean
    return -math.log(max(ph,1e-12))*math.exp(-wo*ns/100)*math.exp(-wf*fp*100)
saved=json.load(open(W+"/work-c6-2026-11-19/lock_race.json"))["rows"]; out={}
for prof in L.PROFILES:
    for case in L.CASES:
        F=lambda p: J(p,case,prof); sv=tuple(saved[prof][case]["truth"]["best"]); svp=tuple(next(x for x in v if str(x)==str(s)) for (n,v),s in zip(L.SP,sv))+(0,0)
        J0=F(svp); rg=random.Random(3); starts=[svp,BASE]+[tuple(rg.choice(v) for _,v in SP) for _ in range(30)]; bA,jA=None,-1
        if int(sys.argv[1])>=2:   # FIX round 2: Syldrun stage-1 scaled-down screen (every second value, 3000 sampled points) seeds the top 3 starts
            cs=list(itertools.product(*[v[::2] if len(v)>3 else v for _,v in SP])); cs=random.Random(7).sample(cs,min(3000,len(cs))); starts+=sorted(cs,key=lambda p:-F(p))[:3]
        for s in starts:
            b,j,_,_,_=lane_A(SP,F,s,(("gameboard","maze"),("encase","refresh"),("encase","mesh"),("gameboard","filters")),{})
            if j>jA: bA,jA=b,j
        if int(sys.argv[1])>=2:   # FIX round 2: all-pairs sweep (every pair of knobs exhaustively) from the Lane A best until nothing moves
            moved=True
            while moved:
                moved=False
                for i1,i2 in itertools.combinations(range(len(SP)),2):
                    for a1 in SP[i1][1]:
                        for a2 in SP[i2][1]:
                            p=list(bA); p[i1]=a1; p[i2]=a2; j=F(tuple(p))
                            if j>jA*(1+1e-12): bA,jA,moved=tuple(p),j,True
        idx={n:i for i,n in enumerate(NAMES)}; bE,jE=bA,jA
        for center in (svp,bA):
            for gb,en,mz,fl,qu,cl in itertools.product([0,1,2,3],[0,1,2],[0,1,2],[0,1,2,3],[0,1,2,3],[0,1,2,3]):
                p=list(center); p[idx["gameboard"]]=gb; p[idx["encase"]]=en; p[idx["maze"]]=mz; p[idx["filters"]]=fl; p[idx["quarantine"]]=qu; p[idx["clouds"]]=cl
                j=F(tuple(p))
                if j>jE: bE,jE=tuple(p),j
        q0=probs(svp,case)[0]; q1,det,fp,ns=probs(bE,case)
        layer={}
        for gb in range(4):
            for en in range(3):
                p=list(bE); p[idx["gameboard"]]=gb; p[idx["encase"]]=en; layer[f"{GB_NAMES[gb]} / {EN_NAMES[en]}"]=F(tuple(p))/J0-1
        out[f"{prof}|{case}"]=dict(J_saved=J0,J_new=jE,gain=jE/J0-1,A_J=jA,A_ok=jA>=0.995*jE,best=[str(x) for x in bE],gameboard=GB_NAMES[bE[-2]],encase=EN_NAMES[bE[-1]],
            hold_saved=float(1-q0.mean),hold_new=float(1-q1.mean),worst_class_saved=ATK[int(np.argmax(q0))],worst_class_new=ATK[int(np.argmax(q1))],p_worst_saved=float(q0.max),p_worst_new=float(q1.max),ns=ns,fp=fp,layers=layer)
        print(prof,case,"gain %.1f%%"%(100*(jE/J0-1)),out[f"{prof}|{case}"]["gameboard"],"|",out[f"{prof}|{case}"]["encase"],"hold %.4f->%.4f"%(1-q0.mean,1-q1.mean),ATK[int(np.argmax(q1))],"A_ok",jA>=0.995*jE,flush=True)
json.dump(out,open(f"ck/lock_r{sys.argv[1]}_share{SHARE}.json","w"),indent=1)

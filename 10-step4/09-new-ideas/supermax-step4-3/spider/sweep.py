import math,itertools,json
# PUBLIC limits (US): width 8.5 ft (23 CFR 658.15; CA CVC 35100); height 13.5 ft common / 14 ft CA (CVC 35250);
# single-vehicle length 40 ft CA (CVC 35400); gross 80,000 lb, single axle 20,000 lb, tandem 34,000 lb (23 CFR 658.17) + bridge formula.
W=8.5; H_ALL=13.5; H_CA=14.0; L_SINGLE=40.0
CASES={'worst':dict(c=0.20,e=1.0,f=1,ntel=3,Ls=20.0,lam=0.06),'mid':dict(c=0.05,e=1.5,f=2,ntel=2,Ls=30.0,lam=0.04),'best':dict(c=0.01,e=2.0,f=3,ntel=1,Ls=40.0,lam=0.02)}
# lam (A): mass of one main leg as a share of one legal unit's gross (small limb = half); real value needs_sim
# (A) brackets, NOT data: c coordination overhead, e telescoping/expand factor (the compacting combines), f leg fold segments, ntel telescoping stages, Ls section length within the 40 ft public cap
def poly_margin(pts):
    k=len(pts); 
    if k<3: return 0.0
    cx=sum(p[0] for p in pts)/k; cy=sum(p[1] for p in pts)/k
    P=sorted(pts,key=lambda p:math.atan2(p[1],p[0]))
    d=9e9
    for a in range(k):
        (x1,y1),(x2,y2)=P[a],P[(a+1)%k]
        cr=(x2-x1)*(0-y1)-(y2-y1)*(0-x1); L=math.hypot(x2-x1,y2-y1)
        if cr<=1e-12: return 0.0
        d=min(d,cr/L)
    return d
def legs(N): return [(math.cos(2*math.pi*i/N),math.sin(2*math.pi*i/N)) for i in range(N)]
def walk_margin(N):   # fraction of support radius; alternating gait for N>=6, crawl (3 of 4) for N=4
    V=legs(N)
    if N>=6 and N%2==0: return poly_margin(V[0::2])
    return min(poly_margin(list(c)) for c in itertools.combinations(V,N-1))  # one foot lifted, worst foot
def stand_margin(N): return poly_margin(legs(N))
def lose_one(N):      # one main leg failed, all others down
    V=legs(N)[1:]; return poly_margin(V)
def evaluate(Nm,ns,s,case,oversize=False,outriggers=True):
    p=CASES[case]; Wd=W*(1.4 if oversize else 1.0)   # oversize: permit width tier, (A) +40%, needs state permit
    A=s*(Wd*p['e'])*p['Ls']                            # deployed body area from split + telescoping
    R=math.sqrt(2*A/(3*math.sqrt(3)))                  # hexagon circumradius with that area
    reach=p['f']*(Wd/2)                                # folded leg stowed across width, unfolds f segments
    Rs=R+reach
    wm=walk_margin(Nm)*Rs; sm=stand_margin(Nm)*Rs
    tip_walk=math.degrees(math.atan(wm/H_ALL)) if wm>0 else 0.0
    per_main=Nm/s; per_small=ns/s
    auto=1.0 if per_main>=6 else (0.7 if per_main>=4 else (0.4 if per_main>=3 else 0.15))  # 0.15 = wheels only
    working=ns+(Nm if outriggers else max(0,Nm-3))     # outriggers (PPA-1 stabilisers) free legs to work as arms
    speed=s/(1+p['c']*(s-1))*(working/max(1,6))
    joints=Nm*3+ns*6+(s-1)*2+Nm*p['ntel']
    unpack=3+2*p['ntel']+math.ceil(math.log2(s))+1      # critical-path steps (seconds per step OPEN)
    stowed=s*Wd*p['Ls']; ratio=(math.pi*Rs**2)/stowed
    red=lose_one(Nm)>0
    return dict(Nm=Nm,ns=ns,s=s,case=case,oversize=oversize,R_ft=round(R,1),support_R_ft=round(Rs,1),walk_margin_ft=round(wm,1),stand_margin_ft=round(sm,1),
        tip_walk_deg_at_13p5ft=round(tip_walk,1),autonomy=auto,working_limbs=working,speed_index=round(speed,2),joints=joints,unpack_steps=unpack,
        payload_left=round(max(0,1-p['lam']*(Nm+0.5*ns)/s),3),deployed_over_stowed=round(ratio,2),lose_one_leg_ok=red,road=('Tier0 legal on dimensions (weight needs_sim)' if not oversize else 'oversize permit tier'))
def score(r,wts):
    pm=r['Nm']/r['s']
    m=dict(stab=walk_margin(r['Nm'])/0.924,                       # diminishing with legs (geometry)
           pay=min(1,r['s']/4)*r['payload_left'],               # legal gross scales with number of legal units (80,000 lb cap each, public); self-mass OPEN
           speed=min(1,r['speed_index']/8),auto=r['autonomy'],road=(1.0 if not r['oversize'] else 0.6),
           simp=max(0,1-r['joints']/160),
           red=(lose_one(int(pm)) /0.924 if pm>=3 and float(pm).is_integer else 0.0))   # a section still stands after losing one leg
    return round(sum(wts[k]*m[k] for k in wts)/sum(wts.values),3)
TIERS={'Commercial':dict(stab=1,pay=1,speed=1.5,auto=1,road=2,simp=1,red=0.5),
       'Private':dict(stab=1,pay=0.5,speed=0.7,auto=0.7,road=2,simp=2,red=0.5),
       'Military':dict(stab=1.5,pay=1.5,speed=1,auto=1.5,road=0.7,simp=0.5,red=2)}
rows=[]
for Nm in (4,6,8,10,12,14,16):
    for ns in (0,2,4,6,8):
        for s in (1,2,3,4,6,8):
            if s>Nm: continue
            for case in CASES:
                for ov in (False,True):
                    rows.append(evaluate(Nm,ns,s,case,ov))
res={}
for t,w in TIERS.items:
    allowed=[r for r in rows if (t=='Military' or not r['oversize']) and (t!='Private' or r['s']<=2)]
    for r in allowed: r['_s']=score(r,w)
    best={}
    for r in allowed:
        k=(r['Nm'],r['ns'],r['s'],r['oversize'])
        best.setdefault(k,{})[r['case']]=r['_s']
    ranked=sorted(best.items,key=lambda kv:-kv[1].get('mid',0))[:8]
    res[t]=[dict(Nm=k[0],ns=k[1],s=k[2],oversize=k[3],worst=v.get('worst'),mid=v.get('mid'),best=v.get('best')) for k,v in ranked]
# leg-count curve (single geometry, mid case, s=2, ns=4)
curve=[{k:evaluate(N,4,2,'mid')[k] for k in ('Nm','walk_margin_ft','stand_margin_ft','tip_walk_deg_at_13p5ft','lose_one_leg_ok','joints','speed_index')} for N in (4,6,8,10,12,14,16)]
gait=[{'N':N,'walk_margin_frac':round(walk_margin(N),3),'stand_margin_frac':round(stand_margin(N),3),'lose_one_leg_frac':round(lose_one(N),3)} for N in (4,6,8,10,12,14,16)]
knee=[{'from':a,'to':b,'margin_gain':round(walk_margin(b)-walk_margin(a),3),'extra_joints':(b-a)*(3+2)} for a,b in ((4,6),(6,8),(8,10),(10,12),(12,14),(14,16))]
json.dump(dict(knee=knee,rows=rows,tiers=res,curve=curve,gait=gait,cases=CASES),open('SPIDER-SWEEP-.json','w'),indent=1)
for g in gait: print(g)
for k in knee: print(k)
for c in curve: print(c)
for t in res: print(t); [print('  ',x) for x in res[t][:5]]
print(evaluate(8,4,2,'mid'))

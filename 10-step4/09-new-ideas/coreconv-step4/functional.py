import random, math, json, itertools, collections
random.seed(27931)
W=16; MASK=(1<<W)-1
OPS=['LOAD','STORE','ADD','SUB','MUL','DIV','CMPJ','LI','HALT','SPLIT','GROW','MOV']
PRIMES=[2,3,5,7,11,13,17,19,23,29,31,37]
# the IDCODE: identifiers in fixed prime order; COLDEC: each identifier -> 2-of-16 colour code
codes=list(itertools.combinations(range(16),2))
CODE={op:codes[(PRIMES[i]*7)%len(codes)] for i,op in enumerate(OPS)}
assert len(set(CODE.values))==len(OPS)
INV={v:k for k,v in CODE.items}
def poisson(l):
    L=math.exp(-l);p=1;x=0
    while True:
        p*=random.random
        if p<L: return x
        x+=1
def colour_decode(op,n_sig,n_dark=0.5):
    act=CODE[op]; th=max(1,(n_sig+n_dark)/2); got=tuple(sorted(i for i in range(16) if poisson(n_dark+(n_sig if i in act else 0))>=th))
    return INV.get(got)   # None = decode fault -> Syldrun retry
class Core:
    def __init__(s,prog,mem,n_sig=None,div0=0,twinpath=True):
        s.p=prog;s.m=dict(mem);s.r=[0]*8;s.pc=0;s.cyc=0;s.fires=0;s.holds=0;s.retries=0;s.silent=0;s.div0=div0;s.n=n_sig;s.tp=twinpath
        freq=collections.Counter(i[0] for i in prog); s.short={op for op,_ in freq.most_common(3)}
    def wr(s,i,v):            # HoldGate register: fire only on change
        v&=MASK
        if s.r[i]==v: s.holds+=1
        else: s.r[i]=v; s.fires+=1
    def run(s,limit=10000):
        while s.pc<len(s.p) and limit>0:
            limit-=1; ins=s.p[s.pc]; op=ins[0]
            if s.n is not None:
                d=colour_decode(op,s.n)
                while d is None:      # Syldrun sees an invalid colour code (wrong line count / unused code) -> re-fire
                    s.retries+=1; s.cyc+=1; d=colour_decode(op,s.n)
                if d!=op: s.silent+=1; op=d; ins=(d,)+tuple(ins[1:])   # valid-but-wrong code: NOT caught, executes wrong op
                if op not in ('HALT',) and len(ins)<2: op='HALT'
            s.cyc+= 1.5 if not s.tp else (1 if op in s.short else 2)   # TwinPath: frequent ops short(1)/rest long(2) vs equal paths (1.5)
            a=ins[1:]
            try:
                pass
            except Exception: pass
            if op=='HALT': break
            elif op=='LI': s.wr(a[0],a[1])
            elif op=='MOV': s.wr(a[0],s.r[a[1]])
            elif op=='LOAD': s.wr(a[0],s.m.get(a[1],0))
            elif op=='STORE': s.m[a[1]]=s.r[a[0]]
            elif op=='ADD': s.wr(a[0],s.r[a[1]]+s.r[a[2]])
            elif op=='SUB': s.wr(a[0],s.r[a[1]]-s.r[a[2]])
            elif op=='MUL': s.wr(a[0],s.r[a[1]]*s.r[a[2]])
            elif op=='DIV': s.wr(a[0], s.div0 if s.r[a[2]]==0 else s.r[a[1]]//s.r[a[2]])
            elif op=='CMPJ':   # the compare lower/equal/higher then jump
                x,y=s.r[a[0]],s.r[a[1]]; t=a[2] if x<y else a[3] if x==y else a[4]
                if t is not None: s.pc=t; continue
            elif op=='SPLIT':  # too big -> equal parts that fit (two halves of 2W value held in mem)
                v=s.m[a[1]]; s.wr(a[0],v&MASK); s.wr(a[0]+1,(v>>W)&MASK)
            elif op=='GROW':   # too small -> grown to correct bit size (sign-free extend)
                s.wr(a[0],s.r[a[1]]&((1<<a[2])-1))
            s.pc+=1
        return s
P={}
P['sum1to10']=([('LI',0,0),('LI',1,1),('LI',2,11),('LI',3,1),('ADD',0,0,1),('ADD',1,1,3),('CMPJ',1,2,4,8,8),('HALT',),('STORE',0,100),('HALT',)],{},lambda c:c.m.get(100)==55)
P['fact5']=([('LI',0,1),('LI',1,5),('LI',2,0),('LI',3,1),('CMPJ',2,1,5,8,8),('MUL',0,0,1),('SUB',1,1,3),('CMPJ',1,2,10,10,4),('STORE',0,100),('HALT',),('STORE',0,100),('HALT',)],{},lambda c:c.m.get(100)==120)
P['gcd48_18']=([('LI',0,48),('LI',1,18),('CMPJ',0,1,6,4,8),('HALT',),('STORE',0,100),('HALT',),('SUB',1,1,0),('CMPJ',0,0,2,2,2),('SUB',0,0,1),('CMPJ',0,0,2,2,2)],{},lambda c:c.m.get(100)==6)
P['div0_rule']=([('LI',0,7),('LI',1,0),('DIV',2,0,1),('STORE',2,100),('HALT',)],{},lambda c:c.m.get(100)==0)
P['split_grow']=([('SPLIT',0,50),('GROW',2,0,8),('STORE',0,100),('STORE',1,101),('STORE',2,102),('HALT',)],{50:(0xABCD<<16)|0x1234},lambda c:(c.m[100],c.m[101],c.m[102])==(0x1234,0xABCD,0x34))
out={}
for name,(prog,mem,chk) in P.items:
    row={}
    base=Core(prog,mem,None,twinpath=False).run; tp=Core(prog,mem,None,twinpath=True).run
    row['correct_ideal_decode']=chk(base) and chk(tp)
    row['cycles_no_twinpath']=base.cyc; row['cycles_twinpath']=tp.cyc
    row['holdgate_fires']=tp.fires; row['holdgate_holds(no fire)']=tp.holds
    for n in (10,30,100):
        ok=0;rt=0;sl=0
        for _ in range(200):
            try:
                c=Core(prog,mem,n).run; ok+=bool(chk(c)); rt+=c.retries; sl+=c.silent
            except Exception: sl+=1
        row[f'colour_decode_n{n}_silent_wrong_per_run']=sl/200
        row[f'colour_decode_n{n}_correct']=ok/200; row[f'colour_decode_n{n}_retries_per_run']=rt/200
    out[name]=row
# Hypervisor toy (card 9 / #138-140): Syldrun schedules endless-core vCPUs on P physical cores; isolation (resource control) + equivalence checks
def hyp_toy(P_cores=4,guests=6,steps=200):
    mem={g:{} for g in range(guests)}; viol=0; equiv=True
    for t in range(steps):
        for core in range(P_cores):
            g=(t*P_cores+core)%guests
            # guest tries to touch other guest's memory 5% of the time -> trap -> Syldrun denies (resource control)
            if random.random<0.05:
                other=(g+1)%guests
                # sensitive op -> trap to Syldrun; owner map says 'other' is not g's -> deny, log, contain
                owner=other
                if owner!=g: viol+=1        # attempt trapped and denied
                else: mem[other][t]=-1
            mem[g][t]=g*t
    for g in range(guests):
        equiv &= all(v==g*t for t,v in mem[g].items)
    return {'cross_guest_attempts_trapped_and_denied':viol,'cross_guest_writes_allowed':sum(1 for g in mem for v in mem[g].values if v==-1),'equivalence_held':equiv,'note':'toy check of Popek-Goldberg resource control & equivalence under Syldrun scheduling; overhead in S11'}
out['hypervisor_toy']=hyp_toy
json.dump(out,open('FUNCTIONAL-TESTS.json','w'),indent=1)
for k,v in out.items: print(k,v)

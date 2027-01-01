import json, math, os, itertools, csv, time
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import model as M
R=M.R
rng=np.random.default_rng(77)

# Workload: dot products of 64 terms. Each value travels from memory through the hub to a lane.
def make(kind,rows=512,K=64):
    g=np.random.default_rng({'ordinary':1,'heavy_tail':2,'outliers':3,'wide':4}[kind])
    def gen():
        if kind=='ordinary': return g.standard_normal((rows,K))
        if kind=='heavy_tail': return g.standard_t(3,(rows,K))
        if kind=='outliers':
            x=g.standard_normal((rows,K)); m=g.random(x.shape)<0.01; x[m]*=30; return x
        if kind=='wide':
            return np.exp2(g.uniform(-8,8,(rows,K)))*g.uniform(1,2,(rows,K))
    return gen(),gen()
WK={k:make(k) for k in ('ordinary','heavy_tail','outliers','wide')}

def encode(x,fmt,mb,base=2,net=0,res=0,rngb=32):
    """returns decoded values, bits per value, mantissa bits used by multiplier"""
    sh=x.shape; f=x.reshape(-1)
    if fmt in ('float','negexp'):
        eb=math.ceil(math.log2(rngb/math.log2(base)))+1
        v,r=M.qfloat(f,mb,float(base))
        bits=1+mb-(1 if base==2 else 0)+eb
        if res:
            st=np.abs(v)*2.0**-(mb+res-1); v=v+np.round(r/st)*st; bits+=res
        return v.reshape(sh),bits,mb+res
    if fmt=='block':
        y=f.reshape(-1,32).copy()
        if net:
            j=np.argmax(np.abs(y),1); big=y[np.arange(len(y)),j].copy(); y[np.arange(len(y)),j]=0
            q=M.qblock(y.reshape(-1),mb).reshape(-1,32).copy(); q[np.arange(len(y)),j]=M.qfloat(big,8)[0]
            return q.reshape(sh),mb+8/32+19/32,mb
        q=M.qblock(f,mb+res)
        return q.reshape(sh),mb+res+8/32,mb+res
    if fmt=='wideint':
        st=2.0**-60; q=np.round(f/st)*st
        return q.reshape(sh),128,128

def accuracy(kind,fmt,mb,base=2,net=0,res=0,carry=0):
    A,B=WK[kind]
    if kind=='wide':
        # multiplicative chain: every factor matters equally
        qa,bits,mm=encode(A,fmt,mb,base,net,res,32)
        lr=np.log2(A).sum(1); lq=np.log2(np.maximum(qa,1e-300)).sum(1)
        return float(np.sqrt(np.mean((2**(lq-lr)-1)**2))),bits,mm
    ref=(A*B).sum(1)
    rb=128 if kind=='wide' else 32
    qa,bits,mm=encode(A,fmt,mb,base,net,res,rb); qb,_,_=encode(B,fmt,mb,base,net,res,rb)
    out=(qa*qb).sum(1)
    err=M.relerr(out,ref)
    return err,bits,mm

CACHE={}
def acc_c(*a):
    if a not in CACHE: CACHE[a]=accuracy(*a)
    return CACHE[a]

def size_for(kind,fmt,target,base=2,net=0,res=0):
    for mb in range(2,30):
        e,b,mm=acc_c(kind,fmt,mb,base,net,res)
        if e<=target: return mb,e,b,mm
    return None

DEF=dict(fmt='float',base=2,net=0,res=0,carry=0,hub='xtree45',cluster='cube',lanes='fused',flash='exit',roots='taper',
 link='std',overflow=1,bypass=1,exits='shared_bus',doors=8,banks='xor',inroad=1,collatz=0,carrier=0,sec=0,fallback=1,sense=0,backup=0,ctrl=0,trays=0,jump=2)

def system(cfg,kind='ordinary',target=0.01,opt=None,reuse=16,scale=0.25):
    c=dict(DEF); c.update(cfg)
    if c['fmt']=='wideint':
        e,b,mm=acc_c(kind,'wideint',128,2,0,0); mb=128
    else:
        r=size_for(kind,c['fmt'],target,c['base'],c['net'],c['res'])
        if r is None: return None
        mb,e,b,mm=r
    # math energy per MAC
    if c['fmt']=='block' and kind=='wide':
        em=M.e_fmul(mm); dm=M.d_mul(mm)+M.d_add(mm)
        if c['net']: em+=M.e_fmul(8)/32
    elif c['fmt']=='block':
        em=M.e_mul(mm)+M.e_add(mm+8); dm=M.d_mul(mm)
        if c['net']: em+=M.e_fmul(8)/32
    elif c['fmt']=='wideint': em=M.e_mul(128)+M.e_add(128); dm=M.d_mul(128)
    else:
        em=M.e_fmul(mm)+(0 if kind=='wide' else M.e_fadd(mm)); dm=M.d_mul(mm)+M.d_add(mm)
        if c['base']&(c['base']-1): em+=M.e_mul(mm); dm+=M.d_mul(mm)
    if c['carry']: em+=M.e_add(8)
    if c['trays']: em+=M.e_add(8)*2
    bits=b
    if c['collatz']: bits=b*R['collatz']['total_bits_to_recover']/512; em+=M.e_add(16)*4
    # transport
    h=R['hub'][c['hub']]; L=h['mean_mm']
    cl=R['clusters'][c['cluster']]; cf=cl['mean_mm']/R['clusters']['cube']['mean_mm']; L*=cf*scale
    ln=R['lanes'].get(c['lanes'],R['lanes']['fused']); L+=0.05*ln['lateral_hops']
    pos={'root':0,'mid':0.5,'exit_bay':0.9,'exit':1.0}[c['flash']]
    wide=max(bits,64)
    moved=bits*pos+wide*(1-pos)
    if c['roots']=='uniform': moved*=1.0  # unicast traffic: taper saves area, not switched bits
    o=opt if opt is not None else M.I['optical']['cpo_fJ_bit']
    if c['carrier']:
        cr=R['carrier'][8]; moved_c=moved-cr['bits_saved_per_value']
        ew=moved_c*o/1000/cr['uniform_util']/reuse
    else:
        ew=moved*M.link_e(c['link'],L,o)/1000/reuse
    lat=h['latency_ps']*cf*scale+dm*M.G
    # traffic overheads
    ov=R['overflow'][0.75]['shoulder' if c['overflow'] else 'always']
    static=M.I['static_share']['value']*em*ov['powered_lane_cycles']/R['overflow'][0.75]['always']['powered_lane_cycles']
    bk={'xor':R['banks']['rau_xor_16'],'prime':R['banks']['prime_17'],'golden':R['banks']['golden_16'],'pow2':R['banks']['pow2_16']}[c['banks']]
    lat+=bk*20
    ex=R['exits'][c['exits']]; lat+=ex['mean_wait']*500
    if not c['inroad']: lat+=4*500*0.2
    extra=0.0
    if c['sec']: extra+=R['security']['overhead_total_pJ']/64
    if c['sense']: extra+=R['sensing']['sensor_energy_pJ_per_sample']/1024
    if c['backup']: extra+=0.01*em
    if c['fallback']>1: static*=1+0.05*(c['fallback']-1)
    if c['bypass']: extra+=0.01*ew
    if c['ctrl']: static*=R['boost_slow']['boost_slow']['energy_per_work']/R['boost_slow']['fixed']['energy_per_work']
    tot=em+ew+static+extra
    return dict(err=e,mb=mb,bits=moved,math_pJ=em,wire_pJ=ew,static_pJ=static,extra_pJ=extra,total_pJ=tot,math_depth=dm,latency_ps=lat)

OUT={}
# equal accuracy comparison of formats
fmt_rows=[]
for kind in WK:
    for tgt in (0.05,0.01,0.002):
        for nm,cfg in (('float',{}),('negexp',{'fmt':'negexp'}),('block',{'fmt':'block'}),('block+net',{'fmt':'block','net':1}),
                       ('negexp+underlane4',{'fmt':'negexp','res':4}),('negexp_base4',{'fmt':'negexp','base':4}),('negexp_base16',{'fmt':'negexp','base':16}),('wideint',{'fmt':'wideint'})):
            r=system(cfg,kind,tgt)
            if r: fmt_rows.append(dict(kind=kind,target=tgt,name=nm,**r))
OUT['formats']=fmt_rows
with open('raw/formats.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(fmt_rows[0])); w.writeheader(); w.writerows(fmt_rows)

# measured software speed of the math
def t_of(fn,n=5):
    best=1e9
    for _ in range(n):
        t=time.perf_counter(); fn(); best=min(best,time.perf_counter()-t)
    return best
A,B=WK['ordinary']
Ai=(A*100).astype(np.int16); Bi=(B*100).astype(np.int16)
OUT['software_speed_s']={'float64_dot':t_of(lambda:(A*B).sum(1)),'float32_dot':t_of(lambda:(A.astype(np.float32)*B.astype(np.float32)).sum(1)),
 'int16_dot':t_of(lambda:(Ai.astype(np.int32)*Bi).sum(1)),'collatz_fold_512b':t_of(lambda:M.collatz_fold((1<<511)+12345),2)}

def interp(cfg,kind,target,**kw):
    """energy at exactly the target error, interpolated between neighboring bit widths"""
    r=system(cfg,kind,target,**kw)
    if r is None: return None
    c=dict(DEF); c.update(cfg)
    if r['mb']<=2: return r['total_pJ']
    e0=acc_c(kind,c['fmt'],r['mb']-1,c['base'],c['net'],c['res'])[0]
    r0=system(cfg,kind,e0*1.0000001,**kw)
    if r0 is None or r0['mb']!=r['mb']-1 or e0<=r['err']: return r['total_pJ']
    t=(math.log(e0)-math.log(target))/(math.log(e0)-math.log(r['err']))
    return r0['total_pJ']+t*(r['total_pJ']-r0['total_pJ'])

# search
space=dict(fmt=['negexp','block'],net=[0,1],res=[0,4],hub=['xhub','xhub_w','xhub_2zone','cone','cone_center','roots','direct_center45','xtree45'],
 cluster=['cube','hex','hollow_hex','cube_8links'],lanes=['fused','triad','every','under'],flash=['exit','exit_bay'],banks=['xor','prime','golden'],base=[2,4])
keys=list(space)
results={}
for kind in WK:
    best=[]
    for vals in itertools.product(*[space[k] for k in keys]):
        cfg=dict(zip(keys,vals)); cfg['ctrl']=1
        if cfg['fmt']=='block' and cfg['base']!=2: continue
        if cfg['fmt']!='block' and cfg['net']: continue
        e=interp(cfg,kind,0.01)
        if e: best.append((e,cfg))
    best.sort(key=lambda z:z[0])
    bl=[]
    for fm in ('float','block'):
        for hb in ('xtree45','htree','direct_center45'):
            for cl_ in ('cube','cube_8links'):
                cfg=dict(fmt=fm,hub=hb,cluster=cl_,ctrl=1); bl.append((interp(cfg,kind,0.01),cfg))
    bl.sort(key=lambda z:z[0])
    # same routing freedom: octilinear only
    oct_=[z for z in best if z[1]['hub'] not in ('cone','cone_center')][0]
    # baseline given known outlier-aware quantization (LLM.int8, Dettmers 2022)
    bln=min((interp(dict(bl[0][1],fmt='block',net=1),kind,0.01),bl[0][0]))
    results[kind]={'searched':len(best),'best':best[0][1],'best_pJ':best[0][0],'best_r':system(best[0][1],kind,0.01),
      'best_octilinear':oct_[1],'best_octilinear_pJ':oct_[0],
      'baseline':bl[0][1],'baseline_pJ':bl[0][0],'baseline_r':system(bl[0][1],kind,0.01),'baseline_with_outlier_quant_pJ':bln}
OUT['search']=results
# sensitivity to reuse and distance
sens={}
for kind in WK:
    b=results[kind]
    sens[kind]={f'reuse{ru}_scale{sc}':(interp(b['best'],kind,0.01,reuse=ru,scale=sc),interp(b['baseline'],kind,0.01,reuse=ru,scale=sc)) for ru in (1,16,64) for sc in (0.25,1.0)}
    sens[kind]['targets']={t:(interp(b['best'],kind,t),interp(b['baseline'],kind,t)) for t in (0.05,0.01,0.002)}
OUT['sensitivity']=sens
json.dump(OUT,open('raw/system.json','w'),indent=1,default=float)
for k,v in results.items():
    print(k,v['searched'],v['best'],round(v['best_pJ'],4),'oct',round(v['best_octilinear_pJ'],4),'base',v['baseline'],round(v['baseline_pJ'],4),round(v['baseline_with_outlier_quant_pJ'],4))
    print('  ',{a:tuple(round(x,3) for x in z) for a,z in sens[k].items() if a!='targets'}, sens[k]['targets'])

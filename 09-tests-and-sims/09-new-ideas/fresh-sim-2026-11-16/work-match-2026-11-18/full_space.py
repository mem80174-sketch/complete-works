#  / : EVERY combination of all stages, exhaustively, per size (300 / 2,000 / 20,000 instructions), worst / middle / best.
# Stages: matcher row (engine.py rows + engine_codes.py rows: every carrier set, every code set, routing, spares/HoldGate/TwinPath) x key mesh (none, 24 key rules of 1D/XY, serial/parallel, 0 or 5 ink kinds)
#         x arithmetic (7 policies) x transport/timing (2 plain + 11 volley/timing variants) x return fire (0, 1, 2 repeats).
# Method: every matcher ROW is enumerated and counted; rows with identical results in all three cases are evaluated once and counted with their multiplicity (exact, not sampled);
#         every unique matcher is crossed with every (mesh, arithmetic, transport, repeat) in numpy; nothing is pruned. Chain rate = P(found) x P(mesh) x P(value exact) x P(arithmetic = vendor-style), then repeats.
import json, re, copy, time, sys
import numpy as np
from math import comb
CASES=("worst","mid","best")
t0=time.time
K0=json.load(open('keys_check.json')); KXY=json.load(open('keys_xy.json')); INK=json.load(open('ink_check.json'))
T=json.load(open('timing_check.json')); V2=json.load(open('volley_check2.json')); TT=json.load(open('totaled_check.json')); Rz=json.load(open('restamp_check.json')); CS=json.load(open('code_single.json'))
HOLD={"worst":0.3,"mid":0.5,"best":0.7}; TWIN={"worst":0.6,"mid":0.8,"best":0.9}
WT={"worst":3.2,"mid":1.6,"best":0.64}
fac=lambda c:(TWIN[c]*0.3+(1-TWIN[c]))*(1-HOLD[c])
PACT={"worst":0.999,"mid":0.9999,"best":0.99999}
def alt(n,t,p): return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(t,n+1))
def meshes(need):
    K={n:copy.deepcopy(v) for n,v in K0[need].items}; K.update(copy.deepcopy(KXY[need]))
    for n in list(K.keys):
        k=int(re.search(r'(\d) keys',n).group(1)); t=int(re.search(r'any (\d)',n).group(1)) if 'any' in n else k
        for tech,td in INK.items:
            new=copy.deepcopy(K[n])
            for lay in ("ser","par"):
                for c in CASES:
                    r=new[lay][c]; i=td[c]
                    r['success']*=alt(k,t,PACT[c]); r['latency_ns']*=1+(i['arm_ns']+i['erase_ns'])/i['period_ns']; r['energy_pJ']+=i['energy_pJ_per_volley']
            K[n+" + ink: "+tech.split(' (')[0]]=new
    L=[("no key mesh",None,None)]
    for n,v in K.items:
        for lay in ("ser","par"): L.append((n,lay,v[lay]))
    ms=np.array([[1.0 if m is None else m[c]['success'] for c in CASES] for _,_,m in L])
    ml=np.array([[0.0 if m is None else m[c]['latency_ns']*fac(c) for c in CASES] for _,_,m in L])
    me=np.array([[0.0 if m is None else m[c]['energy_pJ']*(1-HOLD[c]) for c in CASES] for _,_,m in L])
    md=np.array([[0.0 if m is None else 1-m[c]['false_accept_by_errors'] for c in CASES] for _,_,m in L])   # chance a failed chain is noticed (mesh present), none = nothing to notice it
    return [f"{n} [{l}]" if l else n for n,l,_ in L],ms,ml,me,md
ARITH={}
pct=lambda f:np.array([f(c)/100 for c in CASES])
ARITH["rounding on their side only (vendor's own order and rounding)"]=(np.ones(3),pct(lambda c:Rz[c]['zero_and_restamp']['no_restamp_sequential_vs_exact']['match_pct']))
ARITH["the side whole, rounded once at the boundary"]=(pct(lambda c:Rz[c]['his_side_whole_round_once_at_boundary_vs_vendor_sequential']['match_pct']),np.ones(3))
for Kk in (8,32): ARITH[f"zero and restamp every {Kk}"]=(pct(lambda c:Rz[c]['zero_and_restamp'][f'K={Kk}']['vs_vendor_sequential']['match_pct']),pct(lambda c:Rz[c]['zero_and_restamp'][f'K={Kk}']['vs_exact']['match_pct']))
ARITH["fixed-point 2^32 on the side"]=(pct(lambda c:CS['exact'][c]['exact_vs_vendor_sequential_float32']['match_pct']),pct(lambda c:CS['exact'][c]['fixedpoint_2^32_vs_exact_pct']))
ARITH[" vendor total + the whole difference (own per-step rounding)"]=(np.ones(3),pct(lambda c:TT[c]['sum_exact_reconstructs_pct']))
ARITH[" exact total rounded once + the whole difference"]=(pct(lambda c:TT[c]['A_vendor_side_matches_vendor_sequential_pct']),pct(lambda c:TT[c]['sum_exact_reconstructs_pct']))
AN=list(ARITH); A_seq=np.array([ARITH[a][0] for a in AN]); A_ex=np.array([ARITH[a][1] for a in AN])      # (7,3)
TR=[("no latch",None),("latch deskew",None)]+[(n,n) for n in V2['worst'] if n!="static, open, no compensation (plain)" or True]
TN=[t[0] for t in TR]
tw=np.zeros((len(TR),3)); tl=np.zeros((len(TR),3)); te=np.zeros((len(TR),3))
for j,(n,v) in enumerate(TR):
    for i,c in enumerate(CASES):
        if v is None:
            k='no_latch' if n=="no latch" else 'latch_deskew'
            tw[j,i]=T[c][k]['p_word_exact']; tl[j,i]=T[c]['cost']['word_time_ns']; te[j,i]=T[c]['cost']['hop_pJ_per_word']+(T[c]['cost']['latch_pJ_per_word'] if n!="no latch" else 0)
        else:
            r=V2[c][v]; tw[j,i]=r['delivery_first']; tl[j,i]=r['latency_ns']-15*WT[c]; te[j,i]=r['energy_pJ_per_word']
NR=3
def load_matchers(need):
    rows=[]
    for f in (f"engine_{need}.json",f"engine_codes_{need}.json"):
        for r in json.load(open(f)): rows.append(r)
    return rows
LOG=open('full_space.log','w')
def log(*a):
    s=" ".join(str(x) for x in a); print(s,flush=True); LOG.write(s+"\n"); LOG.flush
final={}
for need in ("300","2000","20000"):
    rows=load_matchers(need)
    key={}
    for r in rows:
        t=tuple((bool(r[c]['covers']),round(r[c]['success'],12),round(r[c]['latency_ns'],9)) for c in CASES)
        key.setdefault(t,[0,r])[0]+=r.get('_n',1)
    U=list(key.values); cnt=np.array([u[0] for u in U],dtype=np.int64)
    sid=np.array([[ (u[1][c]['success'] if u[1][c]['covers'] else 0.0) for c in CASES] for u in U]); mlat=np.array([[u[1][c]['latency_ns'] for c in CASES] for u in U])
    names,ms,ml,me,md=meshes(need)
    NM,NA,NT=len(names),len(AN),len(TR); inner=NM*NA*NT
    # inner arrays (inner,3): p0 factor, notice prob, latency, energy
    i_p=(ms[:,None,None,:]*A_seq[None,:,None,:]*tw[None,None,:,:]).reshape(inner,3)
    i_d=np.broadcast_to(md[:,None,None,:],(NM,NA,NT,3)).reshape(inner,3)
    i_l=(ml[:,None,None,:]+tl[None,None,:,:]+0*A_seq[None,:,None,:]).reshape(inner,3)
    i_e=(me[:,None,None,:]+te[None,None,:,:]+0*A_seq[None,:,None,:]).reshape(inner,3)
    i_x=np.broadcast_to(A_ex[None,:,None,:],(NM,NA,NT,3)).reshape(inner,3)
    total=int(cnt.sum)*inner*NR
    log(f"NEED {need}: matcher rows {len(rows)} (unique outcomes {len(U)}); meshes {NM}; arithmetic {NA}; transports {NT}; repeats {NR}; inner {inner}; TOTAL combinations {total:,}  [{time.time-t0:.0f}s]")
    live=np.where(sid[:,0]>0)[0]; dead=np.where(sid[:,0]<=0)[0]
    def tot_for(idx,n):
        p0=sid[idx][:,None,:]*i_p[None,:,:]                     # (u,inner,3)
        if n==0: return p0
        tot=p0.copy; fail=1-p0; d=i_d[None,:,:]
        for _ in range(n):
            tot=tot+fail*d*p0; fail=fail*d*(1-p0)
        return tot
    CH=24; stats=dict(total=total,dead_worst=int(cnt[dead].sum)*inner*NR)
    for th in (0.99,0.999,0.9999): stats[f"all3>={th}"]=0
    stats["chain99_all3_and_his_side_exact"]=0; 
    Wmax=-1.0; chunkmax=[]
    bm=np.zeros(NM); ba=np.zeros(NA); bt=np.zeros(NT); bu=np.zeros(len(U)); brp=np.zeros(NR)
    for n in range(NR):
        for s in range(0,len(live),CH):
            idx=live[s:s+CH]; tot=tot_for(idx,n); w=tot[:,:,0]
            chunkmax.append((float(w.max),n,s))
            comp=tot[:,:,0]+1e-6*tot[:,:,1]+1e-12*tot[:,:,2]; c4=comp.reshape(len(idx),NM,NA,NT)
            bm=np.maximum(bm,c4.max(axis=(0,2,3))); ba=np.maximum(ba,c4.max(axis=(0,1,3))); bt=np.maximum(bt,c4.max(axis=(0,1,2)))
            bu[idx]=np.maximum(bu[idx],comp.max(axis=1)); brp[n]=max(brp[n],float(comp.max))
            m=cnt[idx][:,None]
            ok=[(tot[:,:,c]) for c in range(3)]
            for th in (0.99,0.999,0.9999):
                stats[f"all3>={th}"]+=int(((ok[0]>=th)&(ok[1]>=th)&(ok[2]>=th))*m).sum if False else int((((ok[0]>=th)&(ok[1]>=th)&(ok[2]>=th)).sum(axis=1)*cnt[idx]).sum)
            ex=(i_x.min(axis=1)>=0.9999)  # (inner,) exact on the side in all three cases (broadcast later)
            vend=(A_seq.min(axis=1)>=0.9999)
            good=((ok[0]>=0.99)&(ok[1]>=0.99)&(ok[2]>=0.99))&(ex[None,:])
            stats["chain99_all3_and_his_side_exact"]+=int((good.sum(axis=1)*cnt[idx]).sum)
            Wmax=max(Wmax,float(w.max))
        log(f"  repeats={n} pass1 done [{time.time-t0:.0f}s] Wmax={Wmax:.9f}")
    # pass 2: candidates within 1e-6 of the best worst-case
    cands=[]
    for wmx,n,s in chunkmax:
        if wmx>=Wmax-1e-6:
            idx=live[s:s+CH]; tot=tot_for(idx,n)
            sel=np.argwhere(tot[:,:,0]>=Wmax-1e-6)
            for a,b in sel:
                mi=int(idx[a]); p=tot[a,b]
                mult=1+(1-sid[mi]*i_p[b])*(1 if n>=1 else 0)+((1-sid[mi]*i_p[b])**2 if n>=2 else 0)
                cands.append((round(float(p[0]),9),round(float(p[1]),9),round(float(p[2]),9),float(i_x[b].min),-float((mlat[mi]+i_l[b])[1]*mult[1]),-float(i_e[b][1]*mult[1]),mi,int(b),n))
    cands.sort(reverse=True)
    log(f"  candidates within 1e-6 of best worst-case: {len(cands)}")
    def describe(c):
        mi,b,n=c[6],c[7],c[8]; im,rem=divmod(b,NA*NT); ia,it=divmod(rem,NT)
        r=U[mi][1]; carriers=r.get('carriers') or ("codes "+str(r.get('codes'))+" "+str(r.get('layout')))
        return dict(matcher=dict(carriers=r.get('carriers'),codes=r.get('codes'),layout=r.get('layout'),route=r.get('route'),mods=r.get('mods'),rows_with_same_result=int(cnt[mi])),mesh=names[im],arithmetic=AN[ia],transport=TN[it],repeats=n,
            chain=[c[0],c[1],c[2]],exact_his_side_min=c[3],latency_mid_ns=-c[4],energy_mid_pJ=-c[5])
    top=[describe(c) for c in cands[:12]]
    # best per transport / per arithmetic / per mesh family among all (rank by worst,mid,best only)
    def best_by(fn):
        d={}
        for c in cands:
            k=fn(describe(c)); d.setdefault(k,c)
        return {k:describe(v) for k,v in list(d.items)[:12]}
    def fam(n): return n.split(' + ink: ')[0].split(' | ')[0] if ' | ' in n else ('no key mesh' if n=='no key mesh' else '1D keys (the two-key and multi-key rows)')
    fb={}
    for i,nm in enumerate(names):
        f=fam(nm)+(" + ink" if " + ink: " in nm else ""); fb[f]=max(fb.get(f,0),bm[i])
    ordr=np.argsort(-bu)[:15]
    def mdesc(i):
        r=U[int(i)][1]; return dict(carriers=r.get('carriers'),codes=r.get('codes'),layout=r.get('layout'),route=r.get('route'),mods=r.get('mods'),rows_with_same_result=int(cnt[int(i)]),composite=float(bu[int(i)]))
    breakdown=dict(best_by_mesh_family={k:round(float(v),9) for k,v in sorted(fb.items,key=lambda x:-x[1])},best_by_arithmetic={AN[i]:round(float(ba[i]),9) for i in range(NA)},best_by_transport={TN[i]:round(float(bt[i]),9) for i in range(NT)},best_by_repeats={str(i):round(float(brp[i]),9) for i in range(NR)},top_matchers=[mdesc(i) for i in ordr])
    final[need]=dict(breakdown=breakdown,total_combinations=total,matcher_rows=len(rows),unique_outcomes=len(U),meshes=NM,arithmetics=NA,transports=NT,repeats=NR,inner=inner,stats=stats,best_worst=Wmax,candidates=len(cands),top=top,
        mesh_names=names,arith_names=AN,transport_names=TN)
    log(f"  stats {stats}")
    log(f"  BEST chain (worst/mid/best): {top[0]['chain']} | {top[0]['mesh']} | {top[0]['arithmetic']} | {top[0]['transport']} | repeats {top[0]['repeats']} | matcher {top[0]['matcher']} [{time.time-t0:.0f}s]")
    json.dump(final,open('full_space.json','w'),indent=1)
log("DONE",f"{time.time-t0:.0f}s")

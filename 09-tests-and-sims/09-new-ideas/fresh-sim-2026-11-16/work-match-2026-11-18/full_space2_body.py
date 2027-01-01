final={}
def pareto(vecs):
    """indices of vectors not dominated by any other (all columns: bigger is better); exact duplicates already merged"""
    n=len(vecs); order=np.lexsort(tuple(-vecs[:,i] for i in range(vecs.shape[1]-1,-1,-1))); keep=[]
    kept=np.zeros((0,vecs.shape[1]))
    for i in order:
        v=vecs[i]
        if len(kept) and np.any(np.all(kept>=v-1e-15,axis=1)): continue
        keep.append(i); kept=np.vstack([kept,v])
    return np.array(keep)
FAMF=lambda n: n.split(' + ink: ')[0].split(' | ')[0] if ' | ' in n else ('no key mesh' if n.startswith('no key mesh') else '1D keys (the two-key and multi-key rows)')
for need in ("300","2000","20000"):
    rows=load_matchers(need); key={}
    for r in rows:
        t=tuple((bool(r[c]['covers']),round(r[c]['success'],12),round(r[c]['latency_ns'],9)) for c in CASES)
        key.setdefault(t,[0,r])[0]+=r.get('_n',1)
    U=list(key.values); cnt=np.array([u[0] for u in U],dtype=np.int64); nrows=int(cnt.sum)
    sid=np.array([[ (u[1][c]['success'] if u[1][c]['covers'] else 0.0) for c in CASES] for u in U]); mlat=np.array([[u[1][c]['latency_ns'] for c in CASES] for u in U])
    names,ms,ml,me,md,mg=meshes(need)
    NM,NA=len(names),len(AN); NT0=len(TR); NT=NT0*NC
    TN2=[f"{TN[j]} + check: {CHK[c][0]}" for j in range(NT0) for c in range(NC)]
    tw2=np.array([[tw[j,i]*CPOK[c,i] for i in range(3)] for j in range(NT0) for c in range(NC)])
    tl2=np.array([[tl[j,i]+CSL[c]*UIps[CASES[i]]/1000.0*fac(CASES[i]) for i in range(3)] for j in range(NT0) for c in range(NC)])
    te2=np.array([[te[j,i]+CSL[c]*HOPpJ[CASES[i]]*(1-HOLD[CASES[i]]) for i in range(3)] for j in range(NT0) for c in range(NC)])
    tcov=np.array([[CCOV[c,i] for i in range(3)] for j in range(NT0) for c in range(NC)])
    tsh=np.array([TSH[j] for j in range(NT0) for c in range(NC)]); texp=np.array([TEXP[j] for j in range(NT0) for c in range(NC)])
    meshnone=np.array([n.startswith("no key mesh") for n in names])
    inner=NM*NA*NT
    i_p=(ms[:,None,None,:]*A_seq[None,:,None,:]*tw2[None,None,:,:]).reshape(inner,3)
    i_d=(1-(1-md[:,None,None,:])*(1-tcov[None,None,:,:])+0*A_seq[None,:,None,:]).reshape(inner,3)
    i_l=(ml[:,None,None,:]+tl2[None,None,:,:]+0*A_seq[None,:,None,:]).reshape(inner,3)
    i_e=(me[:,None,None,:]+te2[None,None,:,:]+0*A_seq[None,:,None,:]).reshape(inner,3)
    i_x=np.broadcast_to(A_ex[None,:,None,:],(NM,NA,NT,3)).reshape(inner,3)
    i_none=np.broadcast_to(meshnone[:,None,None],(NM,NA,NT)).reshape(inner)
    i_sh=np.broadcast_to(tsh[None,None,:],(NM,NA,NT)).reshape(inner)
    # class: 0 direct (no mesh, unshielded) 1 shield only 2 mesh only 3 full DMZ (mesh + shielded)
    i_cl=(np.where(i_none,0,2)+np.where(i_sh,1,0)).astype(int)
    total=nrows*inner*NR
    live=np.where(sid[:,0]>0)[0]; dead=np.where(sid[:,0]<=0)[0]
    vec=np.hstack([sid[live],-mlat[live]]); pk=live[pareto(vec)]
    log(f"NEED {need}: matcher rows {nrows} (unique outcomes {len(U)}, live {len(live)}, dominance-front {len(pk)}); meshes {NM}; arithmetic {NA}; transport x board-check {NT}; repeats {NR}; inner {inner}; TOTAL combinations {total:,}  [{time.time-t0:.0f}s]")
    def tot_for(idx,n):
        p0=sid[idx][:,None,:]*i_p[None,:,:]
        if n==0: return p0
        tot=p0.copy; fail=1-p0; d=i_d[None,:,:]
        for _ in range(n):
            tot=tot+fail*d*p0; fail=fail*d*(1-p0)
        return tot
    CH=max(1,int(2e7/(inner*3)))
    bm=np.zeros(NM); ba=np.zeros(NA); bt=np.zeros(NT); bu=np.zeros(len(U)); brp=np.zeros(NR); bcl=np.full((4,NR),-1.0); best_cl={}
    ct=np.zeros((4,),dtype=np.int64)
    for n in range(NR):
        for s in range(0,len(pk),CH):
            idx=pk[s:s+CH]; tot=tot_for(idx,n)
            comp=tot[:,:,0]+1e-6*tot[:,:,1]+1e-12*tot[:,:,2]; c4=comp.reshape(len(idx),NM,NA,NT)
            bm=np.maximum(bm,c4.max(axis=(0,2,3))); ba=np.maximum(ba,c4.max(axis=(0,1,3))); bt=np.maximum(bt,c4.max(axis=(0,1,2)))
            bu[idx]=np.maximum(bu[idx],comp.max(axis=1)); brp[n]=max(brp[n],float(comp.max))
            for k in range(4):
                sel=np.where(i_cl==k)[0]
                if len(sel)==0: continue
                cc=comp[:,sel]; a,b=np.unravel_index(int(cc.argmax),cc.shape); v=float(cc[a,b])
                if v>bcl[k,n]: bcl[k,n]=v; best_cl[(k,n)]=(int(idx[a]),int(sel[b]))
        log(f"  repeats={n} pass done [{time.time-t0:.0f}s]")
    # overall ranking: collect, per class and per repeat, the best; plus top overall by composite (re-evaluate winners)
    def metrics(mi,b,n):
        im,rem=divmod(b,NA*NT); ia,it=divmod(rem,NT); j=it//NC; c=it%NC
        p=tot_for(np.array([mi]),n)[0,b]; p0=sid[mi]*i_p[b]
        mult=1+(1-p0)*(1 if n>=1 else 0)+((1-p0)**2 if n>=2 else 0)
        r=U[mi][1]
        exposure=[float(texp[it][i]) for i in range(3)]
        return dict(matcher=dict(carriers=r.get('carriers'),codes=r.get('codes'),layout=r.get('layout'),route=r.get('route'),mods=r.get('mods'),rows_with_same_result=int(cnt[mi])),
            mesh=names[im],arithmetic=AN[ia],transport=TN[j],board_check=CHK[c][0],repeats=n,
            chain_worst_mid_best=[round(float(x),9) for x in p],exact_his_side_min=float(i_x[b].min),
            latency_ns=[round(float((mlat[mi]+i_l[b])[i]*mult[i]),4) for i in range(3)],energy_pJ=[round(float(i_e[b][i]*mult[i]),3) for i in range(3)],
            eavesdropper_one_detector_reads_share=exposure,key_forgery_guess_work_bits=[int(mg[im][i]) for i in range(3)],
            other_side_sees_plaintext_during_match=bool(meshnone[im]),shielded=bool(tsh[it]),
            _idx=(int(mi),int(b),int(n)))
    CLN=["DIRECT (no DMZ: no key mesh, open wire)","shield only (no key mesh, shielded moving volleys)","key mesh only (open wire)","FULL DMZ (key mesh + shielded moving volleys)"]
    cls={}
    for k in range(4):
        ns=[n for n in range(NR) if (k,n) in best_cl]
        if not ns: continue
        ent=[metrics(*best_cl[(k,n)][:1],best_cl[(k,n)][1],n) for n in ns]
        ent.sort(key=lambda m:(m['chain_worst_mid_best'][0],m['chain_worst_mid_best'][1],m['chain_worst_mid_best'][2]),reverse=True)
        cls[CLN[k]]=ent[0]
    # every top DMZ combo (full DMZ, each repeat setting) vs its direct counterpart: same matcher, arithmetic, board check, repeats; mesh none; best unshielded transport
    pairs=[]
    for n in range(NR):
        if (3,n) not in best_cl: continue
        mi,b=best_cl[(3,n)]; im,rem=divmod(b,NA*NT); ia,it=divmod(rem,NT); c=it%NC
        cand=[im2*NA*NT+ia*NT+it2 for im2 in np.where(meshnone)[0] for it2 in range(NT) if (not tsh[it2]) and it2%NC==c]
        pp=tot_for(np.array([mi]),n)[0,cand]; cc=pp[:,0]+1e-6*pp[:,1]+1e-12*pp[:,2]; bb=cand[int(cc.argmax)]
        pairs.append(dict(with_dmz=metrics(mi,b,n),direct=metrics(mi,bb,n)))
    # top 12 overall (by worst, mid, best) among class winners and per transport/mesh bests
    def fb_of:
        fb={}
        for i,nm in enumerate(names):
            f=FAMF(nm)+(" + ink" if " + ink: " in nm else ""); fb[f]=max(fb.get(f,0),bm[i])
        return {k:round(float(v),9) for k,v in sorted(fb.items,key=lambda x:-x[1])}
    ordr=np.argsort(-bu)[:15]
    def mdesc(i):
        r=U[int(i)][1]; return dict(carriers=r.get('carriers'),codes=r.get('codes'),layout=r.get('layout'),route=r.get('route'),mods=r.get('mods'),rows_with_same_result=int(cnt[int(i)]),composite=float(bu[int(i)]))
    # group every unique matcher by game/route content for the 'did games help' table
    breakdown=dict(best_by_mesh_family=fb_of,best_by_arithmetic={AN[i]:round(float(ba[i]),9) for i in range(NA)},best_by_transport_and_check={TN2[i]:round(float(bt[i]),9) for i in range(NT)},best_by_repeats={str(i):round(float(brp[i]),9) for i in range(NR)},top_matchers=[mdesc(i) for i in ordr])
    final[need]=dict(total_combinations=total,matcher_rows=nrows,unique_outcomes=len(U),live=len(live),dominance_front=len(pk),dead_matchers_rows=int(cnt[dead].sum),meshes=NM,arithmetics=NA,transports_x_checks=NT,repeats=NR,inner=inner,
        classes=cls,dmz_vs_direct_pairs=pairs,breakdown=breakdown,mesh_names=names,arith_names=AN,transport_names=TN2,check_params=[dict(name=CHK[c][0],slots=CHK[c][1],cov=[float(x) for x in CCOV[c]]) for c in range(NC)])
    for k,v in cls.items: log(f"  CLASS {k}: chain {v['chain_worst_mid_best']} | {v['mesh']} | {v['arithmetic']} | {v['transport']} | {v['board_check']} | rep {v['repeats']} | lat {v['latency_ns']} | expose {v['eavesdropper_one_detector_reads_share']} | matcher {v['matcher']}")
    json.dump(final,open('full_space.json','w'),indent=1,default=str)
    log(f"  done need {need} [{time.time-t0:.0f}s]")
log("DONE",f"{time.time-t0:.0f}s")

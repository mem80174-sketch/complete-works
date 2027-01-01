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
    mg=np.array([[0.0 if m is None else float(m[c].get('guess_work_bits',0)) for c in CASES] for _,_,m in L])
    return [f"{n} [{l}]" if l else n for n,l,_ in L],ms,ml,me,md,mg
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
# ---  DMZ vs direct: transport shield flags and exposure (share of the session an eavesdropper with one detector reads)
TSH=np.zeros(len(TR),bool); TEXP=np.zeros((len(TR),3)); TGW=None
for j,(n,v) in enumerate(TR):
    if v is None: TSH[j]=False; TEXP[j]=1.0
    else:
        TSH[j]=not n.startswith("static, open")
        for i,c in enumerate(CASES):
            r=V2[c][v]; TEXP[j,i]=r['observer_capture_1det']*(r['read_if_one_key_leaks'] if TSH[j] else 1.0)
# --- - board checks (placement checks) folded into the transport stage. (A) parameters: check slots, weight below which every error is caught, share of heavier errors missed.
from math import erfc, sqrt
Qf=lambda x:0.5*erfc(x/sqrt(2))
M0={"worst":-1.5,"mid":4.5,"best":10.5}; UIps={"worst":100.0,"mid":50.0,"best":20.0}; HOPpJ={"worst":0.22,"mid":0.19,"best":0.16}
CHK=[("no board check",0,99,0.0),("grid parity rows+cols (chess/checkers board, 4x8)",12,4,0.0015),("neighbour-count grid (Minesweeper-style DOS game)",64,3,0.01),("domino end-match chain",11,2,1/7),("mahjong set-completion (groups of 3)",11,2,1/3),("go liberty count",12,2,1/8)]
def chk_cov(c,slots,wmin,u):
    if slots==0: return 0.0,1.0
    pb=Qf(7.0*10**(M0[c]/20))+T[c]["latch_deskew"]["p_bit_misarrive"]; n=32+slots
    pw=[comb(n,k)*pb**k*(1-pb)**(n-k) for k in range(0,6)]
    fail=1-pw[0]
    if fail<=0: return 1.0,1.0
    low=sum(pw[k] for k in range(1,min(wmin,6))); high=max(0.0,fail-low)
    return (low+high*(1-u))/fail,(1-pb)**slots
NC=len(CHK)
CCOV=np.array([[chk_cov(c,sl,w,u)[0] for c in CASES] for _,sl,w,u in CHK]); CPOK=np.array([[chk_cov(c,sl,w,u)[1] for c in CASES] for _,sl,w,u in CHK])
CSL=np.array([sl for _,sl,_,_ in CHK])
def load_matchers(need):
    rows=[]
    for f in (f"engine_{need}.json",f"engine_codes_{need}.json"):
        for r in json.load(open(f)): rows.append(r)
    return rows
LOG=open('full_space2.log','w')
def log(*a):
    s=" ".join(str(x) for x in a); print(s,flush=True); LOG.write(s+"\n"); LOG.flush
final={}
BR=json.load(open('brain_check.json'))
WL=json.load(open('wall_check.json')); WNM=list(WL['worst'].keys); NW=len(WNM)
RL=json.load(open('relay_check.json')); RN=RL['names']; NRL=len(RN)
TVOL=np.array([v is not None and not n.startswith("static, open") for (n,v) in TR])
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
    i_ex=(i_x.min(axis=1)>=0.9999)
    i_cl=(np.where(i_none,0,2)+np.where(i_sh,1,0)).astype(int)
    total=nrows*inner*NR*NRL*NW*len(BR['storage'])*len(BR['signalling'])*len(BR['scenarios'])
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
    bm=np.zeros(NM); ba=np.zeros(NA); bt=np.zeros(NT); bu=np.zeros(len(U)); brp=np.zeros(NR); bcl=np.full((4,NR),-1.0); blat=np.full((4,NR),1e18); best_cl={}
    ct=np.zeros((4,),dtype=np.int64)
    for n in range(NR):
        for s in range(0,len(pk),CH):
            idx=pk[s:s+CH]; tot=tot_for(idx,n)
            comp=tot[:,:,0]+1e-6*tot[:,:,1]+1e-12*tot[:,:,2]-1000.0*(~i_ex)[None,:]; c4=comp.reshape(len(idx),NM,NA,NT)
            bm=np.maximum(bm,c4.max(axis=(0,2,3))); ba=np.maximum(ba,c4.max(axis=(0,1,3))); bt=np.maximum(bt,c4.max(axis=(0,1,2)))
            bu[idx]=np.maximum(bu[idx],comp.max(axis=1)); brp[n]=max(brp[n],float(comp.max))
            for k in range(4):
                sel=np.where(i_cl==k)[0]
                if len(sel)==0: continue
                cc=comp[:,sel]; mx=float(cc.max); aa,bb=np.nonzero(cc>=mx-1e-6)
                lat=mlat[idx[aa]][:,1]+i_l[sel[bb]][:,1]; ex=np.array([texp[int(bi)%NT][0] for bi in sel[bb]]); q=int(np.lexsort((lat,ex))[0]); vr=round(mx,6); sc=ex[q]*1e6+lat[q]*1e-6
                if vr>bcl[k,n] or (vr==bcl[k,n] and sc<blat[k,n]): bcl[k,n]=vr; blat[k,n]=sc; best_cl[(k,n)]=(int(idx[aa[q]]),int(sel[bb[q]]))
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
    def relay_metrics(mi,b,n,r,w=0,g=None,sc='whole'):
        im,rem=divmod(b,NA*NT); ia,it=divmod(rem,NT); j=it//NC
        rm=np.array([RL[c][RN[r]]['match'] for c in CASES]); rlat=np.array([RL[c][RN[r]]['lat'] for c in CASES]); one=RL['worst'][RN[r]]['one_way']
        wm=np.array([WL[c][WNM[w]]['match_multiplier'] for c in CASES]); wlat=np.array([WL[c][WNM[w]]['latency_ns'] for c in CASES]); wen=np.array([WL[c][WNM[w]]['energy_pJ_per_word'] for c in CASES])
        bm_=np.ones(3); blat=np.zeros(3); ben=np.ones(3)
        if g is not None:
            St,Sg=g
            for i,c in enumerate(CASES):
                sc_=BR['signal_cost'][Sg][c]; stc=BR['storage_cost'][St][c]
                m=1.0-BR['share_lost'][St][sc]
                e=1.0-tw2[it][i]
                if sc_['vote']>1:
                    kk=sc_['vote']; pe=sum(comb(kk,j)*e**j*(1-e)**(kk-j) for j in range((kk+1)//2,kk+1)); m*=(1-pe)/max(1-e,1e-300)
                m*=(1-sc_['pmiss'])
                if sc_['wta']: m*=(1-(1-sid[mi][i])*0.5)/max(sid[mi][i],1e-300)
                bm_[i]=m; blat[i]=sc_['lat']+stc['lat']; ben[i]=sc_['en']*stc['en']
        p0=sid[mi]*i_p[b]*rm*wm*bm_; fail=1-p0; tot=p0.copy; d=i_d[b]
        for _ in range(n): tot=tot+fail*d*p0; fail=fail*d*(1-p0)
        mult=1+(1-p0)*(1 if n>=1 else 0)+((1-p0)**2 if n>=2 else 0)
        tlv=tl2[it]*(0.5 if (one and TVOL[j]) else 1.0)
        lat=(mlat[mi]+ml[im]+tlv+rlat+wlat+blat)*mult
        base=metrics(mi,b,n); base.pop('_idx')
        base.update(relay=RN[r],relay_uses_dmz=bool(RL['worst'][RN[r]]['dmz']),relay_one_way=bool(one),chain_worst_mid_best=[round(float(x),9) for x in tot],latency_ns=[round(float(x),4) for x in lat],
            relay_residue_bits_per_word=[RL[c][RN[r]]['res_bits'] for c in CASES],relay_p_any_residue=[RL[c][RN[r]]['p_any_residue'] for c in CASES],relay_plaintext_window_ns=[RL[c][RN[r]]['window'] for c in CASES],
            energy_pJ=[round(float((i_e[b][i]*ben[i]+RL[CASES[i]][RN[r]]['energy']+wen[i])*mult[i]),3) for i in range(3)],brain=(None if g is None else dict(storage=g[0],signalling=g[1],scenario=sc)),
            wall=WNM[w],wall_crosstalk_dB=[WL[c][WNM[w]]['crosstalk_dB'] for c in CASES],wall_apertures=WL['worst'][WNM[w]]['apertures'],
            eavesdropper_one_tap_reads_share=[float(texp[it][i]*WL[CASES[i]][WNM[w]]['share_one_tap_sees']) for i in range(3)],eavesdropper_two_taps_read_share=[float(texp[it][i]*WL[CASES[i]][WNM[w]]['share_two_taps_see']) for i in range(3)])
        return base
    relay_tbl={}
    for k in (0,3):
        for n in range(NR):
            if (k,n) not in best_cl: continue
            for r in range(NRL):
                m=relay_metrics(best_cl[(k,n)][0],best_cl[(k,n)][1],n,r); relay_tbl.setdefault(CLN[k],{}).setdefault(RN[r],[]).append(m)
    relay_best={}
    for cl,dd in relay_tbl.items:
        for rn,lst in dd.items:
            lst.sort(key=lambda m:(round(m['chain_worst_mid_best'][0],6),round(m['chain_worst_mid_best'][1],6)),reverse=True); relay_best.setdefault(cl,{})[rn]=lst[0]
    wall_tbl={}
    for k in (3,):
        for w in range(NW):
            for r in range(NRL):
                best=None
                for n in range(NR):
                    if (k,n) not in best_cl: continue
                    m=relay_metrics(best_cl[(k,n)][0],best_cl[(k,n)][1],n,r,w)
                    key_=(round(m['chain_worst_mid_best'][0],6),round(m['chain_worst_mid_best'][1],6),round(m['chain_worst_mid_best'][2],6))
                    if best is None or key_>best[0]: best=(key_,m)
                wall_tbl.setdefault(WNM[w],{})[RN[r]]=best[1]
    brain_tbl={}
    for St in BR['storage']:
        for Sg in BR['signalling']:
            for sc in BR['scenarios']:
                best=None
                for n in range(NR):
                    if (3,n) not in best_cl: continue
                    m=relay_metrics(best_cl[(3,n)][0],best_cl[(3,n)][1],n,0,0,(St,Sg),sc)
                    key_=tuple(round(x,6) for x in m['chain_worst_mid_best'])
                    if best is None or key_>best[0]: best=(key_,m)
                brain_tbl[f"{St} | {Sg} | {sc}"]=best[1]
    # every top DMZ combo (full DMZ, each repeat setting) vs its direct counterpart: same matcher, arithmetic, board check, repeats; mesh none; best unshielded transport
    pairs=[]
    for n in range(NR):
        if (3,n) not in best_cl: continue
        mi,b=best_cl[(3,n)]; im,rem=divmod(b,NA*NT); ia,it=divmod(rem,NT); c=it%NC
        cand=[im2*NA*NT+ia*NT+it2 for im2 in np.where(meshnone)[0] for it2 in range(NT) if (not tsh[it2]) and it2%NC==c]
        pp=tot_for(np.array([mi]),n)[0,cand]; cc=pp[:,0]+1e-6*pp[:,1]+1e-12*pp[:,2]-1000.0*(~i_ex[cand]); bb=cand[int(cc.argmax)]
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
        classes=cls,relay=relay_best,brain=brain_tbl,wall=wall_tbl,wall_names=WNM,relay_names=RN,dmz_vs_direct_pairs=pairs,breakdown=breakdown,mesh_names=names,arith_names=AN,transport_names=TN2,check_params=[dict(name=CHK[c][0],slots=CHK[c][1],cov=[float(x) for x in CCOV[c]]) for c in range(NC)])
    for k,v in cls.items: log(f"  CLASS {k}: chain {v['chain_worst_mid_best']} | {v['mesh']} | {v['arithmetic']} | {v['transport']} | {v['board_check']} | rep {v['repeats']} | lat {v['latency_ns']} | expose {v['eavesdropper_one_detector_reads_share']} | matcher {v['matcher']}")
    json.dump(final,open('full_space.json','w'),indent=1,default=str)
    log(f"  done need {need} [{time.time-t0:.0f}s]")
log("DONE",f"{time.time-t0:.0f}s")

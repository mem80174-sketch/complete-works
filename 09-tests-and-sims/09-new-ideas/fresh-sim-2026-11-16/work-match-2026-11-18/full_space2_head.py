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
LOG=open('full_space.log','w')
def log(*a):
    s=" ".join(str(x) for x in a); print(s,flush=True); LOG.write(s+"\n"); LOG.flush

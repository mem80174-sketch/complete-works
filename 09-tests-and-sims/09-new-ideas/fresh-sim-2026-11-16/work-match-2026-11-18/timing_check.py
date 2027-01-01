# : timing-encoded values. Each value is split into bits sent over the long path and short path (TwinPath style) with assigned delays so they arrive in order.
# All numbers (A) = optional assumptions except the 0.349 UI skew budget, 5 ps/mm glass (n=1.5), 0.034 dB/cm and 0.16-0.22 pJ/bit hop, 0.005 pJ/bit latch (the saved lane model).
import json, numpy as np
from math import erfc, sqrt, log10
from fractions import Fraction
def Q(x): return 0.5*erfc(x/sqrt(2))
CASES=("worst","mid","best")
P={"worst":dict(UI=100.0,jit=20.0,eps=1e-3,dT=10.0,hop=0.22,short=0.6,M=-1.5),
   "mid":dict(UI=50.0,jit=8.0,eps=3e-4,dT=2.0,hop=0.19,short=0.8,M=4.5),
   "best":dict(UI=20.0,jit=2.0,eps=1e-4,dT=0.5,hop=0.16,short=0.9,M=10.5)}
NB=32; TCLK=8   # bits per value, clock period in UI for the latch (A)
BUDGET=0.349    # the skew budget in UI
def ulp(x,y):
    xi=x.view(np.int32).astype(np.int64); yi=y.view(np.int32).astype(np.int64)
    xi=np.where(xi<0,-(xi&0x7fffffff),xi); yi=np.where(yi<0,-(yi&0x7fffffff),yi)
    return np.abs(xi-yi)
rng=np.random.default_rng(1305)
out={}
for case in CASES:
    p=P[case]; UI=p["UI"]
    dmax=NB*UI                                   # longest assigned delay, ps
    sig_skew=p["eps"]*dmax + 1e-5*p["dT"]*dmax   # fabrication length error plus thermal change of delay (glass dn/dT 1e-5 per K), ps
    sig_t=sqrt(p["jit"]**2+sig_skew**2)
    sel=Q(7.0*10**(p["M"]/20))                   # path-select error per bit at the link margin
    res=dict(sigma_skew_ps=round(sig_skew,3),sigma_total_ps=round(sig_t,3))
    for mode,tol in (("no_latch",BUDGET*UI),("latch_deskew",TCLK*UI/2)):
        pbit=min(1.0,2*Q(tol/sig_t)+sel)
        word_ok=(1-pbit)**NB
        # Monte Carlo check of the analytic bit error
        t=rng.normal(0,sig_t,(200000,))
        mc=float((np.abs(t)>tol).mean)
        # adjacent-value order swap (values spaced one word apart; no latch: swap if arrival gap error exceeds one word slot)
        pswap=Q((UI if mode=="no_latch" else TCLK*UI)/(sqrt(2)*sig_t))   # values launched one UI apart (bits on parallel lanes); the latch reads in assigned order inside its clock window
        res[mode]=dict(p_bit_misarrive=pbit,mc_check=mc,p_word_exact=word_ok,p_swap_adjacent_values=pswap)
    # cost
    Lcm=dmax/1000*0.2*100                         # ns*0.2 m/ns -> metres -> cm  (dmax ps -> ns)
    Lcm=dmax/1000.0*20.0                          # 0.2 m/ns = 20 cm/ns
    loss=0.034*Lcm
    Erel=p["short"]*1.0+(1-p["short"])*10**(loss/10)
    res["cost"]=dict(long_path_glass_cm=round(Lcm,2),long_path_loss_dB=round(loss,2),word_time_ns=round(NB*UI/1000,3),laser_energy_vs_all_short=round(Erel,3),hop_pJ_per_word=round(NB*p["hop"]*Erel,3),latch_pJ_per_word=round(NB*0.005,3),extra_glass_for_skew_budget_mm=round(BUDGET*UI*0.2,2))
    # order test: 1024 values arrive in assigned order; adjacent swaps with prob pswap
    M=3000
    if case=="worst": x=(rng.normal(0,1,(M,1024))*10.0**rng.integers(-3,4,(M,1024))).astype(np.float32)
    elif case=="mid": x=rng.uniform(-1,1,(M,1024)).astype(np.float32)
    else: x=rng.uniform(1,2,(M,1024)).astype(np.float32)
    def seqsum(a):
        s=np.zeros(a.shape[0],np.float32)
        for k in range(a.shape[1]): s=(s+a[:,k]).astype(np.float32)
        return s
    ref=seqsum(x)                                    # vendor-style sequential float32, values in the assigned order
    xi=np.rint(x.astype(np.float64)*2.0**24).astype(np.int64)
    refx=xi.sum(axis=1)
    o={}
    for mode in ("no_latch","latch_deskew"):
        ps=res[mode]["p_swap_adjacent_values"]
        # exaggerate nothing: use the real probability; also report a stressed case (x100) so the effect is visible
        for tag,pp in (("as_modelled",ps),("stress_x100",min(1.0,ps*100))):
            y=x.copy; swaps=0
            sw=rng.random((M,1023))<pp
            for k in range(1023):
                m=sw[:,k]
                if m.any:
                    a=y[m,k].copy; y[m,k]=y[m,k+1]; y[m,k+1]=a
            swaps=float(sw.sum(axis=1).mean)
            yi=np.rint(y.astype(np.float64)*2.0**24).astype(np.int64)
            fl=seqsum(y)
            o[f"{mode}_{tag}"]=dict(mean_swaps_per_sum=round(swaps,3),float_sum_bit_match_pct=round(float(100*(ulp(fl,ref)==0).mean),2),fixed_point_sum_bit_match_pct=round(float(100*(yi.sum(axis=1)==refx).mean),2))
    res["order_test"]=o
    out[case]=res; print(case,json.dumps(res),flush=True)
json.dump(out,open("timing_check.json","w"),indent=1)

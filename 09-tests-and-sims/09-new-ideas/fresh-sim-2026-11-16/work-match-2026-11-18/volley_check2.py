#  volleys (shielded + moving) +  prism-like bounce and long/short split paths for timing compensation + : every timing idea of the on. Translator setup only.
# All timing ideas are used by NAME only in the docs; this file holds the model switches. (A) = assumption of mine.
import json
from math import erfc, sqrt
def Q(x): return 0.5*erfc(x/sqrt(2))
CASES=("worst","mid","best")
RT=json.load(open('ratios_check.json')); T=json.load(open('timing_check.json')); K=json.load(open('keys_check.json'))
M0={"worst":-1.5,"mid":4.5,"best":10.5}; HOP={"worst":0.22,"mid":0.19,"best":0.16}; WT={"worst":3.2,"mid":1.6,"best":0.64}; UI={"worst":100.0,"mid":50.0,"best":20.0}
SETTLE={"worst":10.0,"mid":2.0,"best":0.5}; DRIFT={"worst":20e-6,"mid":5e-6,"best":1e-6}; CIPH_NS={"worst":1.0,"mid":0.5,"best":0.2}; CIPH_PJ_BIT=0.05
SWITCH_PJ={"worst":20.0,"mid":10.0,"best":5.0}; RATCH_PJ={"worst":10.0,"mid":6.0,"best":3.0}; HOLD={"worst":0.3,"mid":0.5,"best":0.7}; TWIN={"worst":0.6,"mid":0.8,"best":0.9}
SPREAD_MM={"worst":40.0,"mid":20.0,"best":8.0}     # (A) path length spread across the 128 hop positions
RESID={"worst":0.05,"mid":0.02,"best":0.01}          # (A) residual length error after trimming, share of the spread
PS_MM=5.0; LOSS_DB_CM=0.034; CYC_NS=45.0; BEAT_HZ=4000.0
HS=128; V=16; R_SYNC=1000; R_MESH=1000; KEYBITS=128; N_SESSION=1_000_000
def pbit_link(c,latch,dM=0.0): return Q(7.0*10**((M0[c]+dM)/20))+(T[c]['latch_deskew']['p_bit_misarrive'] if latch else T[c]['no_latch']['p_bit_misarrive'])
def mesh(c): r=K['20000']['3 keys, any 2 mesh']['par'][c]; return r['latency_ns'],r['energy_pJ'],r['success']
FULL=dict(spacing=None,naut=None,latch=True,comp="split+bounce",holdgate=True,early=True,beat=False,cycler=False,twin=True,shield=True,moving=True)
def run(c,o,Vw=V):
    latch=o['latch']; moving=o['moving']; shield=o['shield']
    t_data=Vw*WT[c]*(2.0 if o['spacing'] in ('golden128','pi128') else 1.0)   # a 128-UI period doubles the word time
    # hop settle, one step early hides one word time (the 17 Nov gate idea); cycler option is slow mechanical stepping
    settle=0.0; settle_full=0.0
    if moving:
        settle_full=CYC_NS if o['cycler'] else SETTLE[c]
        settle=max(0.0,settle_full-WT[c]) if o['early'] else settle_full
    # path-length skew between hop positions
    off_ps=SPREAD_MM[c]*PS_MM
    window_ps=(4*UI[c]) if latch else (0.349*UI[c])
    comp=o['comp']
    if comp=="none": resid_ps=off_ps; pad_cm=0.0; pad_ns=0.0
    else:
        resid_ps=off_ps*RESID[c]; pad_cm=SPREAD_MM[c]/10.0/2.0                   # average padding to equal length
        pad_ns=off_ps/1000.0                                                       # everyone waits for the longest path
    # share of hop positions whose skew exceeds the window (uniform skew over 0..resid)
    kindn=None
    if o['naut']:
        kindn,mode=o['naut']
        if mode=='split': resid_ps*=0.5
        if mode=='sliced': resid_ps=min(resid_ps,UI[c]/16.0)
    p_skew=max(0.0,1-window_ps/resid_ps) if moving and resid_ps>0 else 0.0
    if moving and o['spacing']: p_skew=min(1.0,p_skew+RT['spacing'][c][o['spacing']]['p_collision_per_word'])
    # sync between the two sides: pilot every R_SYNC volleys, or a slow regulator beat
    period=t_data+settle
    if moving:
        elapsed=(1e9/BEAT_HZ) if o['beat'] else R_SYNC*period
        sig=DRIFT[c]*elapsed; guard=settle_full/2+(WT[c] if o['early'] else 0.0)   # the early gate adds one word of margin
        p_sync=2*Q(guard/sig) if sig>0 else 0.0
    else: p_sync=0.0
    ml,me,ms=mesh(c)
    dM=RT['spacing'][c][o['spacing']]['margin_gain_dB'] if o['spacing'] else 0.0
    p_bits=(1-pbit_link(c,latch,dM))**(32*Vw)
    p1=p_bits*(1-p_sync)*(1-p_skew)*ms          # the key mesh seeds the hop schedule; a failed mesh loses the volley
    p2=1-(1-p1)**2
    lat=settle+pad_ns+(CIPH_NS[c] if shield else 0.0)+t_data
    # energy: pad loss raises laser energy on the uncommon-bit share only if TwinPath is on, otherwise on every bit
    loss_db=LOSS_DB_CM*pad_cm
    if kindn:
        loss_db+=RT['nautilus'][c][kindn]['pad_bend_dB']+(0.16 if o['naut'][1]=='sliced' else 0.0)
    lf=10**(loss_db/10)
    share_unc=(1-TWIN[c]) if o['twin'] else 1.0
    optical=(1-share_unc)+share_unc*lf
    hold=(1-HOLD[c]) if o['holdgate'] else 1.0
    e_word=HOP[c]*optical*hold+(32*CIPH_PJ_BIT*hold if shield else 0.0)+(0.01 if o['holdgate'] else 0.0)  # +activity signal bit per word
    e_vol=Vw*e_word+(SWITCH_PJ[c] if moving else 0.0)+(RATCH_PJ[c] if shield and moving else 0.0)+(me/R_MESH if shield and moving else 0.0)+(16*HOP[c]*32/R_SYNC if moving and not o['beat'] else 0.0)
    base=Vw*HOP[c]
    cap1=1/HS if moving else 1.0; cap8=8/HS if moving else 1.0
    return dict(delivery_first=p1,delivery_with_retry=p2,p_sync_fail=p_sync,p_skew_fail=p_skew,latency_ns=round(lat,3),energy_pJ_per_word=round(e_vol/Vw,4),
        energy_x_vs_plain_static=round(e_vol/base,3),throughput_efficiency=round(t_data/period,4),pad_loss_dB=round(loss_db,3),
        observer_capture_1det=cap1,observer_capture_8det=cap8,observer_capture_wideband=1.0,
        read_if_one_key_leaks=(1.0/N_SESSION*R_MESH if (shield and moving) else 1.0))
def with_(**kw): o=dict(FULL); o.update(kw); return o
VARIANTS={
 "ALL the timing ideas on (volleys, shielded, moving)":FULL,
 "no path-length compensation":with_(comp="none"),
 "no top latch deskew":with_(latch=False),
 "no latch and no compensation":with_(latch=False,comp="none"),
 "no gate-one-step-early":with_(early=False),
 "no HoldGate / laser pulsed with storage":with_(holdgate=False),
 "no TwinPath (pad every bit)":with_(twin=False),
 "slow regulator beat as the only sync (no pilot)":with_(beat=True),
 "lens-cycler stepping as the hop switch":with_(cycler=True),
 "static, open, no compensation (plain)":with_(moving=False,shield=False,comp="none",early=False,holdgate=False,twin=False),
 "static, shielded":with_(moving=False,shield=True,comp="none",early=False),
 "ALL + golden-ratio timing spacing":with_(spacing="golden"),
 "ALL + pi timing spacing":with_(spacing="pi"),
 "ALL + nautilus (golden spiral) whole":with_(naut=("golden","whole")),
 "ALL + nautilus (golden spiral) split pair":with_(naut=("golden","split")),
 "ALL + nautilus (golden spiral) sliced taps":with_(naut=("golden","sliced")),
 "ALL + nautilus (pi spiral) whole":with_(naut=("pi","whole")),
 "ALL + nautilus (pi spiral) split pair":with_(naut=("pi","split")),
 "ALL + nautilus (pi spiral) sliced taps":with_(naut=("pi","sliced")),
 "ALL + golden spacing over 128 UI (twice the word time)":with_(spacing="golden128"),
 "ALL + pi spacing over 128 UI (twice the word time)":with_(spacing="pi128"),
 "ALL + golden spacing + golden nautilus split pair":with_(spacing="golden",naut=("golden","split")),
}
out={c:{n:run(c,o) for n,o in VARIANTS.items} for c in CASES}
out["sweep_all_on"]={c:{f"V={v}":{k:run(c,FULL,v)[k] for k in ("delivery_first","throughput_efficiency","latency_ns","energy_pJ_per_word")} for v in (4,16,64,256)} for c in CASES}
json.dump(out,open('volley_check2.json','w'),indent=1)
for n in VARIANTS:
    print(n)
    for c in CASES:
        r=out[c][n]; print(f"  {c}: del {r['delivery_first']:.6f}/{r['delivery_with_retry']:.8f} sync {r['p_sync_fail']:.1e} skew {r['p_skew_fail']:.2f} lat {r['latency_ns']} E {r['energy_pJ_per_word']} x{r['energy_x_vs_plain_static']} thr {r['throughput_efficiency']} pad {r['pad_loss_dB']}dB")

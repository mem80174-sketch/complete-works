# : "?"
# Read as: both sides send data in bursts (volleys) at each other, the data shielded (encrypted), and everything keeps moving (path, position, key change every volley; moving-target style).
# Modes: S0 static + open; S1 static + shielded; M0 moving + open; V1 shielded+moving volleys; V2 = V1 + decoy volleys; V3 = V1 + fresh key-mesh every volley.
# All parameters marked (A) are my assumptions. Uses link margins (keys_check.py), latch-deskew bit error (timing_check.json) and the 3-key mesh numbers (keys_check.json).
import json
from math import erfc, sqrt, log10, log2
def Q(x): return 0.5*erfc(x/sqrt(2))
CASES=("worst","mid","best")
T=json.load(open('timing_check.json')); K=json.load(open('keys_check.json'))
M0={"worst":-1.5,"mid":4.5,"best":10.5}; HOP={"worst":0.22,"mid":0.19,"best":0.16}; WT={"worst":3.2,"mid":1.6,"best":0.64}   # ns per 32-bit word
SETTLE={"worst":10.0,"mid":2.0,"best":0.5}      # (A) ns for a path/colour switch to settle
DRIFT={"worst":20e-6,"mid":5e-6,"best":1e-6}     # (A) relative clock drift between the two sides
CIPH_NS={"worst":1.0,"mid":0.5,"best":0.2}; CIPH_PJ_BIT=0.05   # (A) shield (stream cipher) latency per volley and energy per bit
SWITCH_PJ={"worst":20.0,"mid":10.0,"best":5.0}; RATCH_PJ={"worst":10.0,"mid":6.0,"best":3.0}   # (A) energy per hop switch and per key ratchet step
OBS_RETUNE={"worst":1.0,"mid":10.0,"best":100.0}  # (A) ns an observer needs to find and follow a hop (worst = a fast, good observer)
H_COL,H_PATH=16,8; HS=H_COL*H_PATH               # the 16 colours per column x the 8-way veins paths = 128 hop positions
V=16; R_SYNC=1000; R_MESH=1000; N_SESSION=1_000_000; DUTY=0.10; KEYBITS=128      # (A)
out={}
def pbit(c): return Q(7.0*10**(M0[c]/20))+T[c]['latch_deskew']['p_bit_misarrive']
def mesh(c):
    r=K['20000']['3 keys, any 2 mesh']['par'][c]; return r['latency_ns'],r['energy_pJ'],r['success']
def row(c,mode,V=V):
    moving = mode in ("M0","V1","V2","V3"); shield = mode in ("S1","V1","V2","V3")
    t_data=V*WT[c]; settle=SETTLE[c] if moving else 0.0
    period=t_data+settle
    # delivery
    sig=DRIFT[c]*period*R_SYNC*1e0                  # ns of misalignment before the next resync pilot, 1 sigma
    p_sync_fail=2*Q((settle/2)/sig) if moving and sig>0 else 0.0
    p_bits=(1-pbit(c))**(32*V)
    p_key_ok=1.0
    mlat=mnrg=0.0
    if mode=="V3":
        ml,me,ms=mesh(c); p_key_ok=ms; mlat=ml; mnrg=me
    p1=p_bits*(1-p_sync_fail)*p_key_ok
    p2=1-(1-p1)**2                                  # one return-fire retry (both sides shoot at once, so the ack rides the next volley)
    # latency (first volley complete, delivered), cost
    lat=settle+(CIPH_NS[c] if shield else 0.0)+t_data+mlat
    lat_retry=lat+period+mlat
    e_word=HOP[c]+(32*CIPH_PJ_BIT if shield else 0.0)
    e_vol=V*e_word+(SWITCH_PJ[c] if moving else 0.0)+(RATCH_PJ[c] if mode in ("V1","V2","V3") else 0.0)+mnrg
    if moving: e_vol+=(16*HOP[c]*32/R_SYNC)             # resync pilot, 16 words per R_SYNC volleys
    if mode in ("V1","V2"): e_vol+=mesh(c)[1]/R_MESH      # full key-mesh every R_MESH volleys
    if mode=="V2": e_vol=e_vol/DUTY                        # idle slots filled with decoy volleys
    base=V*HOP[c]
    # exposure to an observer
    S_list={"1 detector":1,"8 detectors":8,"wideband (all 128)":HS}
    cap={k:(min(1.0,s/HS) if moving else 1.0) for k,s in S_list.items}      # share of volleys whose ciphertext the observer captures
    follow=max(0.0,1-OBS_RETUNE[c]/t_data) if moving else 1.0              # share of a volley a follower still catches after it finds the hop (needs the hop)
    if not moving: leak_cap=1.0
    # plaintext exposure
    if not shield: plain_given_cap={k:cap[k] for k in cap}
    else: plain_given_cap={k:cap[k]*2.0**(-KEYBITS) for k in cap}            # must also break the cipher (A: 128-bit key, no break assumed)
    # one key leaked: share of the session read
    if not shield: leak=1.0
    elif mode=="S1": leak=1.0                                              # one static key reads everything
    elif mode=="V3": leak=1.0/N_SESSION                                      # fresh mesh each volley
    else: leak=min(1.0,R_MESH/N_SESSION)                                     # ratchet state leaks until the next mesh re-key
    activity=1.0 if mode in ("V2",) else (DUTY if moving or shield else DUTY)  # share of time the observer can see that something is being sent (bursts show activity unless decoys fill the gaps)
    return dict(mode=mode,delivery_first=p1,delivery_with_retry=p2,p_sync_fail=p_sync_fail,latency_ns=round(lat,3),latency_retry_ns=round(lat_retry,3),
        energy_pJ_per_word=round(e_vol/V,4),energy_x_vs_static_open=round(e_vol/base,3),throughput_efficiency=round(t_data/period,4),
        observer_cipher_captured=cap,observer_follower_catch_share=round(follow,3),observer_plaintext_read_given_capture=plain_given_cap,
        share_of_session_read_if_one_key_leaks=leak,activity_visible_share=activity)
for c in CASES:
    out[c]={m:row(c,m) for m in ("S0","S1","M0","V1","V2","V3")}
    out[c]["sweep_V1"]={f"V={v}":{k:row(c,"V1",v)[k] for k in ("delivery_first","delivery_with_retry","throughput_efficiency","latency_ns","energy_pJ_per_word")} for v in (4,16,64,256)}
json.dump(out,open('volley_check.json','w'),indent=1)
for c in CASES:
    print(c)
    for m in ("S0","S1","M0","V1","V2","V3"):
        r=out[c][m]; print(f" {m} del {r['delivery_first']:.6f}/{r['delivery_with_retry']:.8f} sync {r['p_sync_fail']:.2e} lat {r['latency_ns']}/{r['latency_retry_ns']} E {r['energy_pJ_per_word']} x{r['energy_x_vs_static_open']} thr {r['throughput_efficiency']} cap {[round(v,4) for v in r['observer_cipher_captured'].values]} follow {r['observer_follower_catch_share']} leak {r['share_of_session_read_if_one_key_leaks']:.1e} act {r['activity_visible_share']}")
    print(' sweep',{k:(round(v['delivery_first'],5),v['throughput_efficiency']) for k,v in out[c]['sweep_V1'].items})

# : "".
# Principle set (known physics): vanishing/invisible ink = a pattern that is unreadable until activated (heat, light, chemical, voltage) and that fades or is erased after use;
# steering = charged or magnetic particles moved by electric or magnetic fields, or metal electrodes, so the pattern changes place.
# Applied to the sealed zone: the key pattern is stored as ink: hidden at rest, armed (readable) only for the key mesh, then erased; with steering the pattern also sits at a different place each time.
# Techs: photochromic, thermochromic, electrochromic, electrophoretic (charged pigment moved by a field), magnetic ink steered by a magnet or electrodes.
# All figures are (A) assumptions of mine, in the range of published devices (E-ink pixels ~10-100 ms, electrochromic ms-s, photochromic ns-ms, thermochromic ms, ferrofluid ms).
import json
CASES=("worst","mid","best")
K=json.load(open('keys_check.json')); V=json.load(open('volley_check2.json'))
TECH={ # t_act, t_erase (ns), cycles, energy per arm+erase (nJ), steered positions, per case
 "photochromic (light reveals, fades by itself)":dict(t=("1e6","1e4","1e2"),e=("1e7","1e5","1e3"),cyc=(1e4,1e5,1e6),nrg=(100,10,1),pos=1),
 "thermochromic (heat reveals)":dict(t=("1e7","1e6","1e5"),e=("1e7","1e6","1e5"),cyc=(1e5,1e6,1e7),nrg=(1000,300,100),pos=1),
 "electrochromic (voltage reveals and fades)":dict(t=("1e8","1e7","1e6"),e=("1e8","1e7","1e6"),cyc=(1e4,1e5,1e6),nrg=(10000,1000,100),pos=1),
 "electrophoretic (charged pigment moved by a field)":dict(t=("1e8","1e7","1e6"),e=("1e8","1e7","1e6"),cyc=(1e6,1e7,1e8),nrg=(1000,300,100),pos=16),
 "magnetic ink steered by a magnet or metal electrodes":dict(t=("1e7","1e6","1e5"),e=("1e7","1e6","1e5"),cyc=(1e7,1e8,1e9),nrg=(10000,1000,100),pos=16)}
P_ACT={"worst":0.999,"mid":0.9999,"best":0.99999}; P_GHOST={"worst":1e-2,"mid":1e-3,"best":1e-4}; P_STRAY={"worst":1e-3,"mid":1e-5,"best":1e-7}
DUTY=0.01; N_SESSION=1_000_000
PER_V={c:16*{"worst":3.2,"mid":1.6,"best":0.64}[c]+{"worst":10.0,"mid":2.0,"best":0.5}[c] for c in CASES}   # volley period ns (V=16 + hop settle)
def mesh_t(c): return K['20000']['3 keys, any 2 mesh']['par'][c]['latency_ns']
out={}
for name,d in TECH.items:
    out[name]={}
    for i,c in enumerate(CASES):
        ta=float(d['t'][i]); te=float(d['e'][i]); tm=mesh_t(c)
        w=ta/2+tm+te/2                                  # time the key can be read: half the arming ramp, the mesh, half the erase ramp
        period=max(w/DUTY, ta+tm+te)
        R=period/PER_V[c]                               # volleys between re-keys that the ink allows
        duty=w/period
        steer=1.0/d['pos']                              # a fixed probe sees the key at its place 1/pos of the time
        capture=(duty+P_GHOST[c]+P_STRAY[c])*steer
        capture=min(1.0,capture)
        life_h=d['cyc'][i]*period/1e9/3600.0
        e_per_volley=d['nrg'][i]*1000.0/R               # pJ per volley
        out[name][c]=dict(arm_ns=ta,erase_ns=te,period_ns=period,volleys_between_rekey=R,readable_share=duty,ghost=P_GHOST[c],stray=P_STRAY[c],
            key_store_capture_at_random_time=capture,steered_positions=d['pos'],lifetime_hours=life_h,energy_pJ_per_volley=e_per_volley,
            leak_share_if_key_store_leaks=min(1.0,R/N_SESSION),p_arm=P_ACT[c])
json.dump(out,open('ink_check.json','w'),indent=1)
for n in out:
    print(n)
    for c in CASES:
        r=out[n][c]; print(f"  {c}: period {r['period_ns']:.3g} ns R {r['volleys_between_rekey']:.3g} capture {r['key_store_capture_at_random_time']:.2e} life {r['lifetime_hours']:.3g} h E {r['energy_pJ_per_volley']:.3g} pJ/vol leak {r['leak_share_if_key_store_leaks']:.3g}")

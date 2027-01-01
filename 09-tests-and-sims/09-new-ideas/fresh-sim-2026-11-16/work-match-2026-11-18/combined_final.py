# : combine ALL prior translator results into the best end-to-end setup, using only the ideas. Lean: one enumeration.
# Chain: (1) ID/matcher  (2) sealed-zone key mesh  (3) arithmetic/rounding  (4) timing transport.  Worst / middle / best.
# End-to-end bit-identical rate = P(ID found) x P(keys mesh) x P(32-bit value arrives exact) x P(arithmetic bit-matches the vendor-style result).
# "Vendor-style" = numpy proxies (sequential float32 sum with round-half-even). No Nvidia hardware was used.
import json, itertools
CASES=("worst","mid","best")
VOL_ALL="volleys, shielded + moving, all the timing ideas (-)"; VOL_NL="volleys, shielded + moving, no top latch"; VOL_NC="volleys, shielded + moving, no latch and no path compensation"
VMAP={VOL_ALL:"ALL the timing ideas on (volleys, shielded, moving)",VOL_NL:"no top latch deskew",VOL_NC:"no latch and no compensation"}
WTc={"worst":3.2,"mid":1.6,"best":0.64}; SETc={"worst":10.0,"mid":2.0,"best":0.5}; PADc={"worst":0.2,"mid":0.1,"best":0.04}
K=json.load(open('keys_check.json')); KXY=json.load(open('keys_xy.json')); INK=json.load(open('ink_check.json')); TT=json.load(open('totaled_check.json')); VV=json.load(open('volley_check2.json')); T=json.load(open('timing_check.json')); Rz=json.load(open('restamp_check.json')); CS=json.load(open('code_single.json'))
for _n in KXY: K[_n].update(KXY[_n])
import re, copy
from math import comb as _comb
def _alt(n,t,p): return sum(_comb(n,i)*p**i*(1-p)**(n-i) for i in range(t,n+1))
PACT={"worst":0.999,"mid":0.9999,"best":0.99999}
for _need in list(K.keys):
    for _n in list(K[_need].keys):
        _k=int(re.search(r'(\d) keys',_n).group(1)); _t=int(re.search(r'any (\d)',_n).group(1)) if 'any' in _n else _k
        for _tech,_td in INK.items:
            _short=_tech.split(' (')[0]
            _new=copy.deepcopy(K[_need][_n])
            for _lay in ("ser","par"):
                for _c in ("worst","mid","best"):
                    _r=_new[_lay][_c]; _i=_td[_c]
                    _r['success']*=_alt(_k,_t,PACT[_c]) if True else 1
                    _r['latency_ns']=_r['latency_ns']*(1+(_i['arm_ns']+_i['erase_ns'])/_i['period_ns'])
                    _r['energy_pJ']=_r['energy_pJ']+_i['energy_pJ_per_volley']
                    _r['key_capture']=_i['key_store_capture_at_random_time']; _r['ink_R']=_i['volleys_between_rekey']; _r['ink_life_h']=_i['lifetime_hours']
            K[_need][_n+" + ink: "+_short]=_new

HOLD={"worst":0.3,"mid":0.5,"best":0.7}; TWIN={"worst":0.6,"mid":0.8,"best":0.9}
fac=lambda c:(TWIN[c]*0.3+(1-TWIN[c]))*(1-HOLD[c])           # HoldGate and TwinPath applied to the mesh time as in the matcher
def ids(need):
    E=json.load(open(f'engine_codes_{need}.json')); C=json.load(open(f'engine_{need}.json'))
    pick=lambda rows,f:[x for x in rows if f(x)][0]
    o={}
    o["the veins matcher (steered tag, 8-way)"]=pick(E,lambda x:x['codes']=='none' and x['route']=='veins8-steer' and x['mods']=='011')
    for k,n in (("P","primes code"),("B","1s/0s code"),("R","Roman numerals code"),("K","Braille code"),("A","alphabet code")):
        o[n]=pick(E,lambda x,k=k:x['codes']==k and x['layout']=='ser' and x['route']=='none' and x['mods']=='011')
    o["colour + flashes + 1s/0s on veins 8-way"]=pick(C,lambda x:x['carriers']=='Cf+Ff+Df' and x['route']=='veins8-steer' and x['mods']=='011')
    return o
def arith:
    a={}
    pct=lambda f:{c:f(c)/100 for c in CASES}
    a["rounding on their side only, vendor's own order and rounding per step"]=dict(seq={c:1.0 for c in CASES},pair=pct(lambda c:0),exact=pct(lambda c:Rz[c]['zero_and_restamp']['no_restamp_sequential_vs_exact']['match_pct']),over=pct(lambda c:Rz[c]['int32_overflow_pct_by_K']['no_restamp']),extra=0.0)
    a["the side whole (exact), rounded once at the boundary"]=dict(seq=pct(lambda c:Rz[c]['his_side_whole_round_once_at_boundary_vs_vendor_sequential']['match_pct']),pair=pct(lambda c:Rz[c]['his_side_whole_round_once_at_boundary_vs_vendor_pairwise']['match_pct']),exact={c:1.0 for c in CASES},over={c:0.0 for c in CASES},extra=0.0)
    for Kk in (8,32):
        a[f"the side whole + zero and restamp every {Kk}"]=dict(seq=pct(lambda c:Rz[c]['zero_and_restamp'][f'K={Kk}']['vs_vendor_sequential']['match_pct']),pair=pct(lambda c:Rz[c]['zero_and_restamp'][f'K={Kk}']['vs_vendor_pairwise']['match_pct']),exact=pct(lambda c:Rz[c]['zero_and_restamp'][f'K={Kk}']['vs_exact']['match_pct']),over=pct(lambda c:Rz[c]['int32_overflow_pct_by_K'][f'K={Kk}']),extra={c:Rz[c]['zero_and_restamp'][f'K={Kk}']['extra_wide_adds_pct']/100 for c in CASES})
    a["fixed-point 2^32 on the side, no rounding"]=dict(seq=pct(lambda c:CS['exact'][c]['exact_vs_vendor_sequential_float32']['match_pct']),pair=pct(lambda c:CS['exact'][c]['exact_vs_pairwise_float32']['match_pct']),exact=pct(lambda c:CS['exact'][c]['fixedpoint_2^32_vs_exact_pct']),over={c:0.0 for c in CASES},extra=0.0)
    a[" vendor gets rounded total (its own per-step rounding), the side keeps the whole difference"]=dict(seq={c:1.0 for c in CASES},pair={c:0.0 for c in CASES},exact={c:TT[c]['sum_exact_reconstructs_pct']/100 for c in CASES},over={c:TT[c]['B_overflow32_pct']/100 for c in CASES},over64={c:TT[c]['B_overflow64_pct']/100 for c in CASES},dbits={c:TT[c]['B_difference_bits']['max_bits'] for c in CASES},extra=0.0)
    a[" vendor gets the exact total rounded once, the side keeps the whole difference"]=dict(seq={c:TT[c]['A_vendor_side_matches_vendor_sequential_pct']/100 for c in CASES},pair={c:0.0 for c in CASES},exact={c:TT[c]['sum_exact_reconstructs_pct']/100 for c in CASES},over={c:TT[c]['A_overflow32_pct']/100 for c in CASES},over64={c:TT[c]['A_overflow64_pct']/100 for c in CASES},dbits={c:TT[c]['A_difference_bits']['max_bits'] for c in CASES},extra=0.0)
    return a
AR=arith
out={}
for need in (300,2000,20000):
    ID=ids(need); rows=[]
    for iname,ix in ID.items:
        if not all(ix[c]['covers'] for c in CASES): continue
        for mname,mv in [("no key mesh",None)]+[(n,K[str(need)][n]) for n in K[str(need)]]:
            for lay in (("-",) if mv is None else ("ser","par")):
                for aname,av in AR.items:
                    for lat in ("no latch","latch deskew",VOL_ALL,VOL_NL,VOL_NC):
                        row=dict(id=iname,mesh=mname if mv is None else f"{mname} [{lay}]",arith=aname,transport=lat)
                        for c in CASES:
                            ms=1.0 if mv is None else mv[lay][c]['success']
                            isv=lat in VMAP
                            vr=VV[c][VMAP[lat]] if isv else None
                            tw=vr['delivery_first'] if isv else T[c]['no_latch' if lat=="no latch" else 'latch_deskew']['p_word_exact']
                            sid=ix[c]['success']
                            e2e=sid*ms*tw*av['seq'][c]
                            if isv:
                                lat_tr=vr['latency_ns']-(16-1)*WTc[c]        # first word of the volley: hop settle + pad + cipher + one word
                                en_tr=vr['energy_pJ_per_word']
                            else:
                                lat_tr=T[c]['cost']['word_time_ns']; en_tr=T[c]['cost']['hop_pJ_per_word']+(T[c]['cost']['latch_pJ_per_word'] if lat!="no latch" else 0)
                            lat_ns=ix[c]['latency_ns']+(0 if mv is None else mv[lay][c]['latency_ns']*fac(c))+lat_tr
                            en=(0 if mv is None else mv[lay][c]['energy_pJ']*(1-HOLD[c]))+en_tr
                            row[c]=dict(bit_identical=e2e,p_id=sid,p_mesh=ms,p_transport=tw,p_arith_match_seq=av['seq'][c],match_exact=av['exact'][c],match_pair=av['pair'][c],overflow32=av['over'][c],overflow64=av.get('over64',{}).get(c,0.0),diff_bits=av.get('dbits',{}).get(c,0),latency_ns=lat_ns,energy_pJ=en,guess_bits=0 if mv is None else mv[lay][c]['guess_work_bits'],obs_capture_1det=(vr['observer_capture_1det'] if isv else 1.0),obs_read_if_key_leaks=(max(vr['read_if_one_key_leaks'],min(1.0,(0 if mv is None else mv[lay][c].get('ink_R',0))/1e6)) if isv else 1.0),key_capture=(1.0 if mv is None else mv[lay][c].get('key_capture',1.0)),ink_life_h=(None if mv is None else mv[lay][c].get('ink_life_h')),moving_shielded=isv)
                        rows.append(row)
    rows.sort(key=lambda r:(r['worst']['bit_identical'],r['mid']['bit_identical'],r['best']['bit_identical'],r['worst']['match_exact'],r['mid']['match_exact'],-r['mid']['latency_ns']),reverse=True)
    out[need]=dict(count=len(rows),top=rows[:25],all_first=rows[0])
    # also best per arithmetic and best by exactness
    byar={}
    for r in rows:
        byar.setdefault(r['arith'],r)
    out[need]['best_per_arith']=list(byar.values)
    exr=sorted(rows,key=lambda r:(r['worst']['match_exact']*r['worst']['p_id']*r['worst']['p_mesh']*r['worst']['p_transport'],r['mid']['match_exact'],r['best']['match_exact']),reverse=True)
    out[need]['best_exact']=exr[0]
    prot=[r for r in rows if not r['mesh'].startswith('no key mesh')]
    out[need]['best_protected']=prot[:10]
    pb={}
    for r in prot: pb.setdefault(r['arith'],r)
    out[need]['best_protected_per_arith']=list(pb.values)
    pe=sorted(prot,key=lambda r:(r['worst']['match_exact']*r['worst']['p_id']*r['worst']['p_mesh']*r['worst']['p_transport'],r['mid']['match_exact']*r['mid']['p_id']*r['mid']['p_mesh'],r['best']['match_exact']*r['best']['p_id']*r['best']['p_mesh']),reverse=True)
    out[need]['best_protected_exact']=pe[0]
    vol=[r for r in prot if r['worst']['moving_shielded']]
    out[need]['best_volley']=vol[:6]
    vb={}
    for r in vol: vb.setdefault(r['transport'],r)
    out[need]['best_volley_per_transport']=list(vb.values)
    out[need]['volley_ref']=[r for r in vol if r['mesh']=='5 keys, any 3 mesh [ser]' and r['arith'].startswith(' vendor gets rounded total') and r['transport']==VOL_ALL][0]
    out[need]['best_id_alt']={}
    for r in prot:
        out[need]['best_id_alt'].setdefault(r['id'],r)
    print('NEED',need,'setups',len(rows),'protected',len(prot))
    for r in rows[:4]+[exr[0]]:
        print('  ',r['id'],'|',r['mesh'],'|',r['arith'],'|',r['transport'],[f"{r[c]['bit_identical']*100:.2f}" for c in CASES],[f"{r[c]['latency_ns']:.3g}" for c in CASES],[f"{r[c]['energy_pJ']:.3g}" for c in CASES],[f"{r[c]['match_exact']*100:.1f}" for c in CASES])
json.dump(out,open('combined_final.json','w'),indent=1,default=float)

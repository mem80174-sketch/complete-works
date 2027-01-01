import json
C3=("worst","mid","best")
K=json.load(open('keys_check.json')); TT=json.load(open('totaled_check.json')); V1=json.load(open('volley_check.json')); V2=json.load(open('volley_check2.json')); CF=json.load(open('combined_final.json'))
f=lambda x,d=2:f"{x:.{d}f}"
def s3(vals,d=2,pct=True): return " / ".join((f(v*100,d) if pct else (f"{v:.3g}")) for v in vals)+("%" if pct else "")
o={}
# keys
rows=["| Keys and rule | Layout | Mesh succeeds, worst / middle / best | Wrong key accepted by read errors, worst / middle / best | Guess work for a guesser without the lock codes (bits) | Latency (ns) | Energy (pJ) |","|---|---|---|---|---|---|---|"]
for n,v in K['20000'].items:
    for lay,ln in (("ser","one channel"),("par","one channel per key")):
        r=v[lay]; rows.append(f"| {n} | {ln} | {s3([r[c]['success'] for c in C3],3)} | "+" / ".join(f"{r[c]['false_accept_by_errors']:.1e}" for c in C3)+f" | {r['worst']['guess_work_bits']} | "+" / ".join(str(r[c]['latency_ns']) for c in C3)+" | "+" / ".join(str(r[c]['energy_pJ']) for c in C3)+" |")
o['keys']="\n".join(rows)
# totaled
rows=["| Measure | Worst | Middle | Best |","|---|---|---|---|"]
def R(label,fn): rows.append(f"| {label} | "+" | ".join(fn(TT[c]) for c in C3)+" |")
R("Unit (smallest step) of the whole numbers",lambda t:f"2^-{t['unit_exponent_F']}")
R("The side exact: vendor total plus the kept difference equals the exact sum (1,500 sums of 1,024 numbers)",lambda t:f"{t['sum_exact_reconstructs_pct']}%")
R("Variant B (vendor side runs its own per-step rounding, every step's rounding caught and totalled): vendor-side output matches the vendor-style sequential result",lambda t:f"{t['B_vendor_side_matches_vendor_pct']}%")
R("Variant B: size of the kept difference, bits (largest / 99th percentile / mean, with sign)",lambda t:f"{t['B_difference_bits']['max_bits']} / {t['B_difference_bits']['p99_bits']} / {t['B_difference_bits']['mean_bits']}")
R("Variant B: difference overflows 32 bits / 64 bits",lambda t:f"{t['B_overflow32_pct']}% / {t['B_overflow64_pct']}%")
R("Variant A (vendor side gets the exact total rounded once): vendor-side output matches the vendor-style sequential result",lambda t:f"{t['A_vendor_side_matches_vendor_sequential_pct']}%")
R("Variant A: size of the kept difference, bits (largest / 99th percentile / mean)",lambda t:f"{t['A_difference_bits']['max_bits']} / {t['A_difference_bits']['p99_bits']} / {t['A_difference_bits']['mean_bits']}")
R("Variant A: difference overflows 32 bits / 64 bits",lambda t:f"{t['A_overflow32_pct']}% / {t['A_overflow64_pct']}%")
R("For comparison: the whole exact sum needs, bits (largest / 99th percentile / mean)",lambda t:f"{t['exact_sum_bits']['max_bits']} / {t['exact_sum_bits']['p99_bits']} / {t['exact_sum_bits']['mean_bits']}")
R("The whole exact sum overflows 32 bits / 64 bits",lambda t:f"{t['exact_overflow32_pct']}% / {t['exact_overflow64_pct']}%")
R("Multiply-add (unfused vendor-style, 60,000 each): kept difference, bits (largest / 99th percentile / mean)",lambda t:f"{t['muladd_unfused_difference_bits']['max_bits']} / {t['muladd_unfused_difference_bits']['p99_bits']} / {t['muladd_unfused_difference_bits']['mean_bits']}")
R("Multiply-add: exact result needs, bits (largest / 99th percentile / mean)",lambda t:f"{t['muladd_exact_bits']['max_bits']} / {t['muladd_exact_bits']['p99_bits']} / {t['muladd_exact_bits']['mean_bits']}")
R("Multiply-add: difference overflows 32 bits / 64 bits",lambda t:f"{t['muladd_diff_overflow32_pct']}% / {t['muladd_diff_overflow64_pct']}%")
R("Cost of catching every step's rounding (float operations per add: with / without)",lambda t:f"{t['cost_float_ops_per_add_with_TwoSum']} / {t['cost_float_ops_per_add_plain']}")
o['totaled']="\n".join(rows)
# volley modes
names={"S0":"Static path, open (no shield, not moving)","S1":"Static path, shielded","M0":"Moving (hopping path, position and colour), open","V1":"The volleys: shielded and moving, key ratchet each volley, full key mesh every 1,000 volleys","V2":"V1 plus decoy volleys filling idle time","V3":"V1 with a fresh two-of-three key mesh before every volley"}
rows=["| Mode | Volley arrives exact, first try (worst / middle / best) | With one return-fire retry | First-volley latency (ns) | Energy per word (x plain static) | Throughput (data share of time) | Observer with 1 detector captures | Wideband observer captures | Share of the session read if one key leaks | Observer sees activity |","|---|---|---|---|---|---|---|---|---|---|"]
for m,n in names.items:
    r=[V1[c][m] for c in C3]
    rows.append(f"| {n} | {s3([x['delivery_first'] for x in r],4)} | {s3([x['delivery_with_retry'] for x in r],6)} | "+" / ".join(str(x['latency_ns']) for x in r)+" | "+" / ".join(f"x{x['energy_x_vs_static_open']}" for x in r)+" | "+" / ".join(str(x['throughput_efficiency']) for x in r)+" | "+f"{list(r[0]['observer_cipher_captured'].values)[0]*100:.2f}% of volleys"+" | "+f"{list(r[0]['observer_cipher_captured'].values)[2]*100:.0f}% (ciphertext only)"+" | "+f"{r[0]['share_of_session_read_if_one_key_leaks']:.0e}"+" | "+f"{r[0]['activity_visible_share']*100:.0f}% of the time |")
o['volley']="\n".join(rows)
rows=["| Setup (V=16 words per volley) | Arrives exact, first try (worst / middle / best) | With retry | Latency of the whole volley (ns) | Energy per word (pJ) | Throughput | Skew fail (share of hop positions outside the window) | Padding loss (dB) |","|---|---|---|---|---|---|---|---|"]
for n in V2['worst']:
    r=[V2[c][n] for c in C3]
    rows.append(f"| {n} | {s3([x['delivery_first'] for x in r],4)} | {s3([x['delivery_with_retry'] for x in r],6)} | "+" / ".join(str(x['latency_ns']) for x in r)+" | "+" / ".join(str(x['energy_pJ_per_word']) for x in r)+" | "+" / ".join(str(x['throughput_efficiency']) for x in r)+" | "+" / ".join(f"{x['p_skew_fail']:.2f}" for x in r)+" | "+" / ".join(str(x['pad_loss_dB']) for x in r)+" |")
o['volley2']="\n".join(rows)
rows=["| Volley length | Arrives exact, first try (worst / middle / best) | Throughput | Latency (ns) | Energy per word (pJ) |","|---|---|---|---|---|"]
for k in V2['sweep_all_on']['worst']:
    r=[V2['sweep_all_on'][c][k] for c in C3]
    rows.append(f"| {k.replace('V=','')} words | {s3([x['delivery_first'] for x in r],3)} | "+" / ".join(str(x['throughput_efficiency']) for x in r)+" | "+" / ".join(str(x['latency_ns']) for x in r)+" | "+" / ".join(str(x['energy_pJ_per_word']) for x in r)+" |")
o['sweep']="\n".join(rows)
# combined
def line(r): return f"| {r['id']} | {r['mesh']} | {r['arith']} | {r['transport']} | "+" / ".join(f"{r[c]['bit_identical']*100:.3f}" for c in C3)+"% | "+" / ".join(f"{r[c]['match_exact']*100:.0f}" for c in C3)+"% | "+" / ".join(f"{r[c]['latency_ns']:.3g}" for c in C3)+" | "+" / ".join(f"{r[c]['energy_pJ']:.3g}" for c in C3)+f" | {r['worst']['obs_capture_1det']*100:.2f}% / {r['worst']['obs_read_if_key_leaks']:.0e} |"
H="| Matcher | Key mesh | Arithmetic | Transport | Whole chain bit-identical to the vendor-style result (worst / middle / best) | The side exact (worst / middle / best) | Latency (ns) | Energy (pJ) | Observer with 1 detector captures / share read if a key leaks (worst) |\n|---|---|---|---|---|---|---|---|---|"
for need in ("300","2000","20000"):
    c=CF[need]
    o['top_'+need]=H+"\n"+"\n".join(line(r) for r in c['best_protected'][:2])
    o['volley_'+need]=H+"\n"+"\n".join(line(r) for r in c['best_volley_per_transport'])
    o['volley_top_'+need]=H+"\n"+"\n".join(line(r) for r in c['best_volley'][:4])
    o['perarith_'+need]=H+"\n"+"\n".join(line(r) for r in c['best_protected_per_arith'])
    o['count_'+need]=c['count']
json.dump(o,open('docs_tables.json','w'),indent=1)
print(o['top_20000']); print; print(o['volley_20000']); print(o['count_20000'])

# ----  tables
KX=json.load(open('keys_xy.json'))
def allmesh(need):
    d={}
    for n,v in K[need].items:
        d["1D (the rows above) | "+n]=v
    for n,v in KX[need].items: d[n]=v
    return d
def krow(n,lay,r,extra=""):
    n=n.replace(" | ","; ")
    return f"| {n} | {'one channel' if lay=='ser' else 'one channel per key'} | {s3([r[c]['success'] for c in C3],3)} | "+" / ".join(f"{r[c]['false_accept_by_errors']:.1e}" for c in C3)+f" | {r['worst']['guess_work_bits']} | "+" / ".join(str(r[c]['latency_ns']) for c in C3)+" | "+" / ".join(str(r[c]['energy_pJ']) for c in C3)+" |"
KH="| Keys, axes and rule | Layout | Mesh succeeds (worst / middle / best) | Wrong key accepted by read errors | Guess work (bits) | Latency (ns) | Energy (pJ) |\n|---|---|---|---|---|---|---|"
for need in ("300","20000"):
    D=allmesh(need)
    sel=[("2 keys, both must mesh ()"),("3 keys, any 2 mesh"),("5 keys, any 3 mesh")]
    rows=[KH]
    for ax in ["1D (the rows above)","XY split","XY full, both axes must mesh","XY full, either axis may mesh"]:
        for nm in sel:
            key=f"{ax} | {nm}"
            if key in D:
                for lay in ("ser","par"): rows.append(krow(key,lay,D[key][lay]))
    o['xy_'+need]="\n".join(rows)
    cand=[]
    for n,v in D.items:
        for lay in ("ser","par"):
            r=v[lay]
            if all(r[c]['success']>=0.999 for c in C3): cand.append((n,lay,r))
    def pick(label,keyf,rev=False):
        n,lay,r=sorted(cand,key=keyf,reverse=rev)[0]
        return krow(f"**{label}:** {n}",lay,r)
    crit=[KH,
     pick("fastest",lambda x:(x[2]['worst']['latency_ns'],x[2]['worst']['energy_pJ'])),
     pick("fastest on one channel (keys sent one after another)",lambda x:(x[1]!="ser",x[2]['worst']['latency_ns'],x[2]['worst']['energy_pJ'])),
     pick("cheapest in energy",lambda x:(x[2]['worst']['energy_pJ'],x[2]['worst']['latency_ns'])),
     pick("most guess work",lambda x:(x[2]['worst']['guess_work_bits'],-x[2]['worst']['energy_pJ']),True),
     pick("most guess work per pJ",lambda x:(x[2]['worst']['guess_work_bits']/x[2]['worst']['energy_pJ'],-x[2]['worst']['latency_ns']),True),
     pick("highest worst-case success",lambda x:(x[2]['worst']['success'],-x[2]['worst']['latency_ns']),True)]
    o['crit_'+need]="\n".join(crit)
    o['ncand_'+need]=(len(cand),len(D)*2)
json.dump(o,open('docs_tables.json','w'),indent=1)
print(o['crit_20000']); print(o['ncand_20000'])

# ---- ink table
INK=json.load(open('ink_check.json'))
from math import comb
alt=lambda n,t,p:sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(t,n+1))
PA={"worst":0.999,"mid":0.9999,"best":0.99999}
base=[r for r in CF['20000']['best_volley'] if '3 keys, any 2 mesh [ser]' in r['mesh'] and 'ink' not in r['mesh'] and r['arith'].startswith(' vendor gets rounded total') and 'all the timing' in r['transport'] and r['mesh'].startswith('3 keys')]
base=base[0] if base else [r for r in CF['20000']['best_volley'] if r['arith'].startswith(' vendor gets rounded total')][0]
rows=["| Key storage | Chain bit-identical, 20,000 instructions (worst / middle / best) | Key store readable at a random moment | Ink arm and erase time (ns) | Volleys between re-keys the ink allows | Share of the session read if the key store leaks | Wear life at that cadence (hours) | Extra energy (pJ per volley) |","|---|---|---|---|---|---|---|---|"]
rows.append("| Electronic keys, no ink (the setup above) | "+" / ".join(f"{base[c]['bit_identical']*100:.3f}" for c in C3)+"% | 100% (readable at all times) | none | 1,000 (the mesh renews it) | 0.1% | no limit | 0 |")
for n,v in INK.items:
    rows.append(f"| {n} | "+" / ".join(f"{base[c]['bit_identical']*alt(3,2,PA[c])*100:.3f}" for c in C3)+"% | "+" / ".join(f"{v[c]['key_store_capture_at_random_time']*100:.3g}%" for c in C3)+" | "+" / ".join(f"{v[c]['arm_ns']:.0e} + {v[c]['erase_ns']:.0e}" for c in C3)+" | "+" / ".join(f"{v[c]['volleys_between_rekey']:.2g}" for c in C3)+" | "+" / ".join(f"{v[c]['leak_share_if_key_store_leaks']*100:.3g}%" for c in C3)+" | "+" / ".join(f"{v[c]['lifetime_hours']:.3g}" for c in C3)+" | "+" / ".join(f"{v[c]['energy_pJ_per_volley']:.3g}" for c in C3)+" |")
o['ink']="\n".join(rows)
json.dump(o,open('docs_tables.json','w'),indent=1)
print(o['ink'])

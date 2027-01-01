#  "Improve all possible": improve the best end-to-end setup using only the ideas. Tested lever: return fire (the volley's own ack: a failed chain is detected by the key mesh and the volley is shot again), plus the spare routes (already in the matcher).
# Translator setup only (). (A) = assumption: errors are independent between attempts; detection by the key mesh misses with the mesh false-accept rate.
import json
CF=json.load(open('combined_final.json')); K=json.load(open('keys_check.json')); C3=("worst","mid","best")
out={}
for need in ("300","2000","20000"):
    base=CF[need]['volley_ref']
    mk=K[need]['5 keys, any 3 mesh']['ser'] if '5 keys, any 3 mesh' in K[need] else None
    res={"setup":dict(id=base['id'],mesh=base['mesh'],arith=base['arith'],transport=base['transport'])}
    for n in (0,1,2):
        row={}
        for c in C3:
            p=base[c]['bit_identical']; fa=K[need]['5 keys, any 3 mesh']['ser'][c]['false_accept_by_errors']
            d=1-fa
            tot=p; fail=1-p
            for i in range(n): tot+=fail*d*p; fail=fail*d*(1-p)
            e_lat=base[c]['latency_ns']*(1+(1-p)*(1 if n>=1 else 0)+((1-p)**2 if n>=2 else 0))
            e_en=base[c]['energy_pJ']*(1+(1-p)*(1 if n>=1 else 0)+((1-p)**2 if n>=2 else 0))
            row[c]=dict(bit_identical=tot,mean_latency_ns=round(e_lat,3),mean_energy_pJ=round(e_en,3),wrong_but_accepted=(1-p)*fa)
        res[f"retries={n}"]=row
    out[need]=res
json.dump(out,open('improve_pass.json','w'),indent=1)
for need in out:
    print(need)
    for n in (0,1,2):
        r=out[need][f"retries={n}"]; print(' retries',n,' / '.join(f"{r[c]['bit_identical']*100:.5f}" for c in C3),'| lat',' / '.join(str(r[c]['mean_latency_ns']) for c in C3),'| E',' / '.join(str(r[c]['mean_energy_pJ']) for c in C3))

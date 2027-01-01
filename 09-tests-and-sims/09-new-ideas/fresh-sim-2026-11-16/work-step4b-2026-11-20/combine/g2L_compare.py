# compare f1 size options A-D (pass R) with the previous flagship (flag r16) and sealed (sealed r16). -> ck/g2L_compare.json
import json,sys
R=int(sys.argv[1]); F=json.load(open("ck/g2_flag_r16.json"))["items"]; S=json.load(open("ck/g2_sealed_r16.json"))["items"]; out={}
X={c:json.load(open(f"ck/g2_f1{c}_r{R}.json")) for c in "ABCD"}
for k in F:
    row=dict(flag_r16=F[k]["exh_J"],sealed_r16=S[k]["exh_J"],flag_pick=F[k]["exh_best"])
    for c in "ABCD": v=X[c]["items"][k]; row[c]=dict(J=v["exh_J"],pick=v["exh_best"],A_ok=v["A_ok"],gain_vs_flag=v["exh_J"]/F[k]["exh_J"]-1 if F[k]["exh_J"]>0 else None)
    out[k]=row
json.dump(out,open("ck/g2L_compare.json","w"),indent=1)
for k,r in out.items():
    ch=any(abs(r[c]["gain_vs_flag"] or 0)>1e-6 for c in "ABCD")
    if ch: print(k,"flag %.4g sealed %.4g"%(r["flag_r16"],r["sealed_r16"]),{c:("%+.1f%%"%(100*r[c]["gain_vs_flag"]),r[c]["pick"]) for c in "ABCD"})
print("A_ok all:",all(r[c]["A_ok"] for r in out.values() for c in "ABCD"))

# reruns identical + Lane A vs truth tallies -> ck/extra_checks.md and merged into ck/checks_final.json. usage: extra_checks.py <CF> <CS>
import json, sys, os
CF,CS_=sys.argv[1],sys.argv[2]; L=lambda p: json.load(open(p)); res=[]
def chk(i,n,ok,d=""): res.append((i,n,bool(ok),d)); print(("PASS " if ok else "FAIL ")+i,n,str(d)[:150])
a=L("ck/g2_flag_r9.json"); b=L("ck/g2_flag_r10.json"); chk("R1","rerun identical: group 2 pass 9 vs pass 10 (39 cells, picks and scores)",all(a["items"][k]["exh_J"]==b["items"][k]["exh_J"] and a["items"][k]["exh_best"]==b["items"][k]["exh_best"] for k in a["items"]),39)
f1=L("ck/fam_r1.json")["rows"]; p7=L("../work-race-g1-2026-11-19/ck/supermax_p7.json")["rows"]
same=[k for k in f1 if p7.get(k,{}).get("truth") and abs(f1[k]["exh_J"]-p7[k]["truth"])<=1e-9*abs(p7[k]["truth"])]
chk("R2","rerun identical: families pass 1 truth vs the 19 Nov p7 truth (same grids)",len(same)==sum(1 for k in f1 if p7.get(k,{}).get("truth")),len(same))
n1=L("ck/NUC-SECURE-fam_r1.json")["rows"]; n5=L("ck/NUC-SECURE-fam_r5.json")["rows"]
chk("R3","rerun identical: nuclear items pass 1 vs pass 5 (no nuclear change, so no nuclear file update)",all(n1[k]["exh_J"]==n5[k]["exh_J"] and n1[k]["exh_best"]==n5[k]["exh_best"] for k in n1),len(n1))
l2=L("ck/lock_r2_share0.4.json"); l3=L("ck/lock_r3_share0.4.json"); chk("R4","rerun identical: lock round 2 vs round 3",all(l2[k]["J_new"]==l3[k]["J_new"] and l2[k]["best"]==l3[k]["best"] for k in l2),9)
sys.argv=["ultra_combine.py",CF,"flag"]; import ultra_combine as C
cf=L(f"ck/combine_flag_r{CF}.json"); bad=0; n=0
for k,r in cf["rows"].items():
    wl,tier,o=k.split("|")
    for c,v in r.items():
        rr=C.ev(tuple(v["best"]),wl,c,C.TIERS[tier]); n+=1
        if rr is None or abs(rr["tps"]-v["tps"])>1e-9*v["tps"]: bad+=1
chk("R5",f"rerun identical: every final combine pick re-scored ({n} cells) gives the same result",bad==0,bad)
cs=L(f"ck/combine_sealed_r{CS_}.json")
fa=L("ck/fam_r5.json")["rows"]; ga=a["items"]
tot=dict(group2=(sum(v["A_ok"] for v in ga.values()),len(ga)),families=(sum(v["A_ok"] for v in fa.values()),len(fa)),combine_flag=(sum(v["A_ok"] for r in cf["rows"].values() for v in r.values()),216),combine_sealed=(sum(v["A_ok"] for r in cs["rows"].values() for v in r.values()),216),lock=(sum(1 for v in l3.values() if v["A_J"]>=0.995*L("ck/lock_truth_r1_share0.4.json")[[k for k in l3 if l3[k] is v][0]]["truth_J"]),9))
chk("A1","Lane A (Syldrun) at the truth best or inside the 0.5% band",all(x==y for x,y in tot.values()),tot)
worst=min(v["A_J"]/v["truth_J"] for r in cf["rows"].values() for v in r.values())
chk("A2","Lane A never below 99.5% of truth in the final flagship combine",worst>=0.995,round(worst,4))
cfin=L("ck/checks_r_final.json") if os.path.exists("ck/checks_r_final.json") else None
md="".join(f"| {r[0]}: {r[1]} | {'PASS' if r[2] else 'FAIL'} | {str(r[3])[:90].replace('|','/')} |\n" for r in res)
open("ck/extra_checks.md","w").write(md)
base=L("ck/checks_super_out.json"); base["res"]+=res; json.dump(base,open("ck/checks_final.json","w"),indent=1,default=str)
print(sum(r[2] for r in base["res"]),"of",len(base["res"]))

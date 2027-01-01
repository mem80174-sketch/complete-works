# FINAL phase: reruns identical + Lane A vs truth + audit results -> ck/checks_ult.json. usage: extra_checks_final.py <combine flag round> <sealed round>
import json, sys, os
CF,CS_=sys.argv[1],sys.argv[2]; L=lambda p: json.load(open(p)); res=[]
def chk(i,n,ok,d=""): res.append((i,n,bool(ok),d)); print(("PASS " if ok else "FAIL ")+i,n,str(d)[:150])
def same(a,b): return all(a[k]["exh_J"]==b[k]["exh_J"] and a[k]["exh_best"]==b[k]["exh_best"] for k in a)
for s in ("flag","sealed"):
    a=L(f"ck/g2_{s}_r15.json")["items"]; b=L(f"ck/g2_{s}_r16.json")["items"]; chk("R1"+s[0],f"rerun identical: group 2 ({s}) pass 15 vs pass 16 (39 cells, picks and scores)",same(a,b),len(a))
a=L("ck/g2_flag_r10.json")["items"]; b=L("ck/g2_flag_r11.json")["items"]; chk("R1n","rerun identical with a NEW random seed: group 2 flag, super pass 10 vs final pass 11 (39 cells)",same(a,b),len(a))
a=L("ck/g2_flag_r10.json")["items"]; b=L("ck/g2_flag_r16.json")["items"]; chk("R1m","group 2 flag: final pass 16 equals the super pass 10 in every cell (refined grids added in the final phase found nothing better)",same(a,b),len(a))
f5=L("ck/fam_r5.json")["rows"]; f6=L("ck/fam_r6.json")["rows"]; f11=L("ck/fam_r11.json")["rows"]
fs=lambda x,y: all(x[k]["exh_J"]==y[k]["exh_J"] and x[k]["exh_best"]==y[k]["exh_best"] for k in x)
mx=max(abs(f11[k]["exh_J"]/f5[k]["exh_J"]-1) for k in f5 if f5[k]["exh_J"]); nd=sum(1 for k in f5 if f5[k]["exh_J"]!=f11[k]["exh_J"])
chk("R2","families: pass 5 = pass 6 exactly (378 cells); final pass 11 (9 refined grid values added) differs in %d cells by at most %.4f%% (plateau)"%(nd,100*mx),fs(f5,f6) and mx<0.005,(nd,round(100*mx,4)))
n1=L("ck/NUC-SECURE-fam_r1.json")["rows"]; n11=L("ck/NUC-SECURE-fam_r11.json")["rows"]
chk("R3","rerun identical: nuclear items pass 1 vs pass 11 (no nuclear change, so no nuclear file update)",all(n1[k]["exh_J"]==n11[k]["exh_J"] and n1[k]["exh_best"]==n11[k]["exh_best"] for k in n1),len(n1))
ok=True
for sh in ("0.0","0.2","0.4"):
    a=L(f"ck/lock_r3_share{sh}.json"); b=L(f"ck/lock_r4_share{sh}.json"); ok&=all(a[k]["J_new"]==b[k]["J_new"] and a[k]["best"]==b[k]["best"] for k in a)
chk("R4","rerun identical: lock round 3 vs round 4 at game-board overlap 0 / 0.2 / 0.4 (27 cells)",ok,27)
if os.path.exists("ck/lock_truth_r3_share0.4.json"):
    a=L("ck/lock_truth_r1_share0.4.json"); b=L("ck/lock_truth_r3_share0.4.json"); chk("R4t","exhaustive lock truth (3,538,944 x 12 per cell) rerun from scratch equals the super run (9 cells)",all(abs(a[k]["truth_J"]-b[k]["truth_J"])<=1e-12*abs(a[k]["truth_J"]) and a[k]["best"]==b[k]["best"] for k in a),9)
sys.argv=["ultra_combine.py",CF,"flag"]; import ultra_combine as C
cf=L(f"ck/combine_flag_r{CF}.json"); bad=0; n=0
for k,r in cf["rows"].items():
    wl,tier,o=k.split("|")
    for c,v in r.items():
        rr=C.ev(tuple(v["best"]),wl,c,C.TIERS[tier]); n+=1
        if rr is None or abs(rr["tps"]-v["tps"])>1e-9*v["tps"]: bad+=1
chk("R5",f"rerun identical: every final combine pick re-scored ({n} cells) gives the same result",bad==0,bad)
cs=L(f"ck/combine_sealed_r{CS_}.json")
tot=dict(group2_flag=(sum(v["A_ok"] for v in L("ck/g2_flag_r16.json")["items"].values()),39),group2_sealed=(sum(v["A_ok"] for v in L("ck/g2_sealed_r16.json")["items"].values()),39),families=(sum(v["A_ok"] for v in f11.values()),len(f11)),combine_flag=(sum(v["A_ok"] for r in cf["rows"].values() for v in r.values()),216),combine_sealed=(sum(v["A_ok"] for r in cs["rows"].values() for v in r.values()),216),lock=(sum(1 for sh in ("0.0","0.2","0.4") for v in L(f"ck/lock_r4_share{sh}.json").values() if v["A_ok"]),27))
chk("A1","Lane A (Syldrun) at the truth best or inside the 0.5% band",all(x==y for x,y in tot.values()),tot)
worst=min(v["A_J"]/v["truth_J"] for r in cf["rows"].values() for v in r.values())
chk("A2","Lane A never below 99.5% of truth in the final flagship combine",worst>=0.995,round(worst,4))
au=L(f"ck/final_audit_r{CF}.json")
chk("D1","tier cap recheck (no double count): delivered memory multiple never above the tier cap in any of 216 cells; iso-bandwidth tier stays at m = 1",not au["A1_tier_cap"]["bad"],au["A1_tier_cap"]["cells"])
chk("D2","tiers monotone: iso-bandwidth <= m up to 2 <= m up to 8 in all 72 workload/objective/case triples",not au["A5_monotone_bad"],len(au["A5_monotone_bad"]))
chk("D3","waterfall: stepwise knob groups reproduce each flagship tokens/s exactly (contributions multiply to the total, no double counting)",all(v["match"] for v in au["A2_waterfall"].values()),len(au["A2_waterfall"]))
mid=[s for s in au["A3_sensitivity"]]
chk("D4","message-path stand-in sensitivity: path D stays best of A/B/C/D and never below today in every scenario and case",all(s["best_path"]=="D" and s["vs_today"]>=0 for s in mid),len(mid))
reg=au["A4_regret"]; chk("D5","cross-case regret: a pick tuned for one case loses no more than 6% in another (decode-70B free)",min(reg.values())>=0.94,round(min(reg.values()),4))
md="".join(f"| {r[0]}: {r[1]} | {'PASS' if r[2] else 'FAIL'} | {str(r[3])[:90].replace('|','/')} |\n" for r in res)
open("ck/extra_checks_final.md","w").write(md)
base=L(f"ck/checks_r{CF}.json"); base["res"]=[tuple(x) for x in base["res"]]+res; json.dump(base,open("ck/checks_ult.json","w"),indent=1,default=str)
print(sum(r[2] for r in base["res"]),"of",len(base["res"]))

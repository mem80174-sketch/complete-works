# gather every number the SUPER reports need into ck/super_numbers.json. usage: super_numbers.py <combine round flag> <combine round sealed>
import json, sys, statistics as st, collections
CF, CS_ = sys.argv[1], sys.argv[2]; G2R=9; FAMR=5
L=lambda p: json.load(open(p)); N={}
cf=L(f"ck/combine_flag_r{CF}.json"); cs=L(f"ck/combine_sealed_r{CS_}.json"); names=list(cf["space"])
N["headline"]={k.split("|")[0]:{c:dict(x=v["x_vs_baseline"],today_x=v["today_x"],gain=v["gain_vs_today"],ept=v["ept_gain_vs_today"],best=dict(zip(names,map(str,v["best"])))) for c,v in r.items()} for k,r in cf["rows"].items() if k.endswith("m up to 8 (free)|speed")}
N["objectives_decode70"]={k.split("|")[1]+"|"+k.split("|")[2]:{c:dict(x=v["x_vs_baseline"],ept=v["ept_gain_vs_today"],risk=v["risk"]) for c,v in r.items()} for k,r in cf["rows"].items() if k.startswith("decode-70B")}
N["sealed_vs_flag"]=[(k,c,cs["rows"][k][c]["truth_J"]/v["truth_J"]-1) for k,r in cf["rows"].items() for c,v in r.items() if cs["rows"][k][c]["truth_J"]>v["truth_J"]*1.005]
N["sealed_headline"]={c:cs["rows"]["decode-70B-b256-8k|m up to 8 (free)|speed"][c]["x_vs_baseline"] for c in ("worst","mid","best")}
N["combine_Aok"]=(sum(1 for r in cf["rows"].values() for v in r.values() if v["A_ok"]),sum(len(r) for r in cf["rows"].values()))
N["combine_sealed_Aok"]=(sum(1 for r in cs["rows"].values() for v in r.values() if v["A_ok"]),sum(len(r) for r in cs["rows"].values()))
cnt=collections.defaultdict(collections.Counter)
for r in cf["rows"].values():
    for v in r.values():
        for n,x in zip(names,v["best"]): cnt[n][str(x)]+=1
N["pick_counts"]={n:cnt[n].most_common(8) for n in names}
gf=L(f"ck/g2_flag_r{G2R}.json"); gs=L(f"ck/g2_sealed_r{G2R}.json"); c2=L("../work-check2-2026-11-19/ck/g2_hisonly.json")
N["g2"]={k:dict(today=v["base_J"],best=v["exh_J"],pick=v["exh_best"],vs_today=(v["exh_J"]/v["base_J"]-1) if v["base_J"]>0 else None,vs_check2=v["exh_J"]/c2["items"][k]["exh_J"]-1 if c2["items"][k]["exh_J"] else None,sealed_gain=gs["items"][k]["exh_J"]/v["exh_J"]-1 if v["exh_J"] else 0,sealed_pick=gs["items"][k]["exh_best"],A_ok=v["A_ok"]) for k,v in gf["items"].items()}
N["g2_cards"]=gf["cards"]; N["g2_edge_capped"]=gf.get("edge_capped")
fam=L(f"ck/fam_r{FAMR}.json")["rows"]; p7=L("../work-race-g1-2026-11-19/ck/supermax_p7.json")["rows"]
F=collections.defaultdict(list); P=collections.defaultdict(list)
for k,v in fam.items():
    key=k.split("|")[0]+("|"+k.split("|")[1] if k.startswith("ppa") else "")
    if v["start_J"]>0: F[key].append(v["exh_J"]/v["start_J"]-1)
    if p7.get(k,{}).get("truth"): P[key].append(v["exh_J"]/p7[k]["truth"]-1)
N["fam"]={k:dict(n=len(F[k]),median_vs_start=st.median(F[k]) if F[k] else None,max_vs_p7=max(P[k]) if P[k] else None,median_vs_p7=st.median(P[k]) if P[k] else None) for k in sorted(set(F)|set(P))}
N["fam_cells"]={k:dict(best=fam[k]["exh_best"],J=fam[k]["exh_J"],start=fam[k]["start_J"]) for k in fam if not k.startswith("ppa")}
N["fam_Aok"]=(sum(1 for v in fam.values() if v["A_ok"]),len(fam))
lk=L("ck/lock_r3_share0.4.json"); lt=L("ck/lock_truth_r1_share0.4.json"); lt0=L("ck/lock_truth_r2_share0.0.json")
N["lock"]={k:dict(gain=lt[k]["truth_J"]/lk[k]["J_saved"]-1,A_vs_truth=lk[k]["A_J"]/lt[k]["truth_J"],gameboard=lk[k]["gameboard"],encase=lk[k]["encase"],truth0_gameboard=lt0[k]["best"][-2]) for k in lk}
N["deltas"]={r:L(f"ck/delta_r{r}.json") for r in range(1,11) if __import__("os").path.exists(f"ck/delta_r{r}.json")}
N["checks"]=L("ck/checks_final.json") if __import__("os").path.exists("ck/checks_final.json") else None
json.dump(N,open("ck/super_numbers.json","w"),indent=1,default=str); print("ok")

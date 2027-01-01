import json,glob
L={f.split("g2_")[1][:-5]:json.load(open(f)) for f in glob.glob("ck/g2_*.json") if "analysis" not in f}
H=L["hisonly"]; out={"items":{},"cards":{},"Aok":{}}
for k,v in H["items"].items:
    row={"hisonly":v["exh_J"],"hisonly_best":v["exh_best"]}
    for lab,d in L.items:
        if lab=="hisonly": continue
        w=d["items"].get(k)
        if w: row[lab]=w["exh_J"]; row[lab+"_best"]=w["exh_best"]; row[lab+"_gain_vs_his"]=(w["exh_J"]/v["exh_J"]-1) if v["exh_J"] else None
    out["items"][k]=row
for lab,d in L.items: out["Aok"][lab]=(sum(1 for w in d["items"].values if w["A_ok"]),len(d["items"]))
out["cards"]=L["full"]["cards"]; out["cards_hisonly"]=H["cards"]; out["TS-M08"]=L["full"]["N8_switch"]
json.dump(out,open("ck/g2_analysis.json","w"),indent=1)
print("A_ok",out["Aok"])
for k,r in out["items"].items:
    s=" ".join(f"{lab[5:] if lab.startswith('plus_') else lab}:{100*r[lab+'_gain_vs_his']:+.1f}%" for lab in L if lab!="hisonly" and r.get(lab+"_gain_vs_his") not in (None,) and abs(r[lab+'_gain_vs_his'])>1e-4)
    print(k, "the %.4g %s |"%(r["hisonly"],r["hisonly_best"]), s or "no iffy changes")
for k,v in out["cards"].items:
    R=lambda d:{o:(round(x["J"],4) if x else None) for o,x in (d or {}).items}; print("CARD",k,R(v),"| hisonly",R(H["cards"].get(k)))

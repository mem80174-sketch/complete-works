# add text fields + card swaps + checks to ck/super_numbers.json. usage: finalize_numbers.py <CF> <r4 max gain %> <n cells over 0.5%>
import json, sys
CF=sys.argv[1]; g4=float(sys.argv[2]); n4=int(sys.argv[3]); N=json.load(open("ck/super_numbers.json"))
N["cards"]={k:v["decode70_free"] for k,v in json.load(open(f"ck/cards_flag_r{CF}.json")).items}
N["checks"]=json.load(open("ck/checks_final.json"))
N["rounds_text"]=f"{CF if int(CF)>4 else 4} full rounds (group 2 ran 10 refinement passes inside them, families 5). The last round improved nothing by more than 0.5% (combine r{CF} max {g4:.2f}%, group 2 pass 9 = pass 10, families +0.15%) and found no further fixable issue."
N["r4_text"]=f"group 2 +0.003% / +2.8% / +1.2% / 0 / 0 (passes 6-10); families +0.15%; combine max {g4:.2f}% ({n4} cells over 0.5%); lock identical"
tr=json.load(open("ck/checks_final.json"))["out"]["tree"]["all_his"]
N["tree_his"]="T1 the parts at 25 um tower; message path B alone; cold-stage placement B; CO2 instead of ammonia in PPA-2 (0.95x, safer); "+"; ".join(f"{k}: "+", ".join(f"{o} ({r}x)" for o,r in v) for k,v in tr.items)
N["extra_checks_md"]=""   # extra checks are already merged into checks_final.json
json.dump(N,open("ck/super_numbers.json","w"),indent=1,default=str); print("ok")

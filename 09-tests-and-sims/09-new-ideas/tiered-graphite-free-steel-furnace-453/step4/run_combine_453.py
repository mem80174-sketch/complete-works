#!/usr/bin/env python3
# Step 4 combine for #453 tiered graphite-free steel recovery furnace (-, Dec 23 2026)
import os, sys, re, json, math, collections, glob, hashlib
os.umask(0o077)
import numpy as np
RUN_DIR = "/workspace/legal/09-new-ideas/tiered-graphite-free-steel-furnace-453"
R = os.path.join(RUN_DIR, "step4")
G = "/workspace/legal/"
protected_files = [G+"INVENTIONS-MASTER.md", G+"WORDS-MASTER.txt"]
def sha(p):
    h=hashlib.sha256; h.update(open(p,'rb').read); return h.hexdigest
open(os.path.join(RUN_DIR,"CHECKSUMS-START.txt"),"w").write("".join(f"{sha(p)}  {p}\n" for p in protected_files))

fin35_src = open(G+"09-new-ideas/full-run-/step4/run_combine__fin35.py").read
pre_src = fin35_src[:fin35_src.index("ALL=items+pubitems+")]
pre_src = re.sub(r"^R\s*=\s*['\"][^'\"]+['\"]", f"R = {R+'/'!r}", pre_src, flags=re.M)
import builtins
_o = builtins.open
ns = {"__file__": __file__}
exec(pre_src, ns)
builtins.open = _o
items, pubitems = ns["items"], ns["pubitems"]
SEALROWS, TSROWS = ns["SEALROWS"], ns["TSROWS"]
MT = open(G+"INVENTIONS-MASTER.md", encoding="utf-8").read
_ex = {x[0] for x in items}
master_rows = re.findall(r'^\| (\d+) \| ([^|]+) \|', MT, flags=re.M)
uniq = sorted({int(a) for a,_ in master_rows})
for num_s, desc in master_rows:
    key = f"INV{int(num_s):03d}"
    if key not in _ex:
        items.append((key, desc.strip, "item", True)); _ex.add(key)
sys.path.insert(0, G+"09-new-ideas/run-step4-all-against-all-/step4")
from newk_t7325u import NEWK_T7325U
for k,t,o in NEWK_T7325U:
    if k not in _ex: items.append((k,t,o,True)); _ex.add(k)

# Carry-forward knobs from Dec 22 runs (HelioMesh, #451 coal-stack, #452 catcher)
prev = open(G+"09-new-ideas/catcher-v2-maxed-step4-/step4/run_catcher_v5_step4.py").read
carry = []
for name in ["CARRY_KNOBS","NEWK_CATCHERV2_DEC22","NEWK_V5","NEWK_V21"]:
    m = re.search(name+r"\s*=\s*(\[.*?\n\])", prev, flags=re.S)
    if m: carry += eval(m.group(1))
# #451 coal-stack knobs from its run if present
for f in glob.glob(G+"09-new-ideas/coal-stack-refinery-step4-/**/*.py", recursive=True):
    s = open(f, errors="ignore").read
    for m in re.finditer(r'\("(H(?:451|COAL)[A-Z0-9_]*)",\s*"([^"]+)"', s):
        carry.append((m.group(1), m.group(2), "the"))
for k,t,o in carry:
    if k not in _ex: items.append((k,t,o,True)); _ex.add(k)

# NEW #453 knobs, each tied to the verbatim words
NEWK_453 = [
 ("H453REFINERY23","Apply the #451 coal-stack/byproduct refinery to steel plants: slag becomes the next ash (cement/aggregate, stack-CO2 mineralization), baghouse dust zinc and iron recovery, waste heat ()", "the"),
 ("H453DCITY23","): co-location, retired data-center racks stripped and recycled, manufacturing boom of cities, plexes, plants, factories (//)", "the"),
 ("H453SHREDSPIN23","Grind/smash up the scrap then spin sort; floating, density differs so spinning handles separation; optional solution to help divide and spin; copper saved (/)", "the"),
 ("H453ARCUP23","Arc furnace upgrade or new invention: must ; rod below the chamber, graphite under/over, magnets under/over to induce a forced charge with less current; mix graphite with non-impurity material to last longer; or do away with graphite period (/)", "the"),
 ("H453HYBRIDSLAG23","Hybrid or gem-type holder for the slag, zapped by laser or electric to get hot fast; speed optional but too slow hurts productivity ()", "the"),
 ("H453PREP23"," noted ()", "the"),
 ("H453DOUBLEFEED23","Double feed: top slag EAF recovery,  ()", "the"),
 ("H453TIERED23",", combined with the rest, so all materials come out sorted for recovery ()", "the"),
 ("H453CRADLE23","Cradling furnace rocking back and forth or slide-gliding the bottom almost 180 deg but not all the way, or low spin; controlled melt lets slag melt and movement removes it from steel ()", "the"),
 ("H453ULTRA23","Ultrasound or something to precision target sticky bits to knock off, like polar removing skimming ()", "the"),
 ("H453SLOWCOOK23","Save heat/power and almost slow cook everything, expected to make purer stuff or more ()", "the"),
 ("H453HISTORY23","Inspired by old Japanese katana (tatara) slow controlled smelting and old Roman stepped hearths (/)", "the"),
 ("H453ALLCAT23","Hit eventually all the plentiful-material categories; steel chosen first; give companies and people better options so all can profit and benefit (/)", "the"),
]
added=[]
for k,t,o in NEWK_453:
    if k not in _ex: items.append((k,t,o,True)); _ex.add(k); added.append(k)

ALL = items + pubitems + [(k,t,o,True) for k,t,o in ns["PUB_"]]
for key in ["PUB_","PUB_","PUB_","PUB__B","PUB__C","PUB__D"]:
    ALL += [("PUB-"+k,t,o,True) for k,t,o in ns[key]]
seen=set; keep=[]
for x in ALL:
    if x[0] in seen: continue
    seen.add(x[0]); keep.append(x)
ALL=keep
ids=[x[0] for x in ALL]; n=len(ALL)
ispub=np.array([x[0].startswith("PUB-") for x in ALL])
ispriv=np.array([x[0].startswith(("TS-","MS-","NUC","SEALED-PTR","NUCLEAR-PTR","INV030","INV043","INV294","INV303","INV304")) or x[0] in {f"INV{r:03d}" for r in (SEALROWS|TSROWS)} for x in ALL])
sys.path.insert(0, G+"09-new-ideas/run-all-/step4")
from tagfix_t3247u import F as _F47
ALL=[(x[0], x[1]+" | tag-fix : "+_F47[x[0]])+tuple(x[2:]) if x[0] in _F47 else x for x in ALL]
src=open(G+"09-new-ideas/supermax-step4-/run.py").read
blk=src[src.index("TAG={"):src.index("pairs_total=n*(n-1)")]
sn={"np":np,"re":re,"ALL":ALL,"n":n}
exec(blk, sn)
X,E,neg=sn["X"],sn["E"],sn["neg"]
sys.path.insert(0, G+"09-new-ideas/STEP4-SIM-LIBRARY")
import step4_scorer, step4_loader
S_OLD=sn["S"]; S=step4_scorer.hub_fair_scores(X,E,neg)
TW=0.5*(S+S.T); np.fill_diagonal(TW,-1e9)
c_old,h_old=step4_scorer.top10_concentration(S_OLD); c_new,h_new=step4_scorer.top10_concentration(S)
top10=np.argpartition(-TW,10,axis=1)[:,:10]
hc=collections.Counter(top10.ravel)
top_hubs=[(ids[i], round(cnt/n,4), ALL[i][1][:90]) for i,cnt in hc.most_common(12)]
ix={k:i for i,k in enumerate(ids)}
is_syl=np.array([("syldrun" in (x[0]+" "+x[1]).lower) or x[0].upper.startswith(("HSYL","SYL")) for x in ALL])
okj=(~ispub)&(~ispriv)&(~is_syl)
anchors=[k for k,_,_ in NEWK_453]+["INV453"]
anchor_set=set(anchors)
partners={}
combos=[]
for a in anchors:
    if a not in ix: continue
    i=ix[a]
    order=[j for j in np.argsort(-TW[i]) if j!=i and okj[j] and ids[j] not in anchor_set][:20]
    partners[a]=[{"id":ids[j],"two_way":round(float(TW[i,j]),3),"desc":ALL[j][1][:160]} for j in order]
    for j in order[:10]:
        combos.append({"anchor":a,"partner":ids[j],"two_way":round(float(TW[i,j]),3),"partner_desc":ALL[j][1][:160]})
combos.sort(key=lambda d:-d["two_way"])
# union of winning partners across anchors (top 10 each) = winning combinations carried forward
win=collections.OrderedDict
for c in combos:
    win.setdefault(c["partner"], {"id":c["partner"],"best_two_way":c["two_way"],"anchors":[],"desc":c["partner_desc"]})
    win[c["partner"]]["anchors"].append(c["anchor"])
winners=sorted(win.values, key=lambda d:-d["best_two_way"])
inv_idx=[i for i,k in enumerate(ids) if re.match(r"^INV\d{3}$",k) and k!="INV453" and okj[i]]
master_top={}
for a in anchors:
    if a not in ix: continue
    i=ix[a]
    master_top[a]=[{"id":ids[j],"two_way":round(float(TW[i,j]),3),"desc":ALL[j][1][:140]} for j in sorted(inv_idx,key=lambda j:-TW[i,j])[:15]]
syl_scores={a:(round(float(TW[ix[a], ix["HSYLCTL1"]]),3) if "HSYLCTL1" in ix and a in ix else None) for a in anchors}
priv_top={}
for a in anchors:
    if a not in ix: continue
    i=ix[a]
    pj=[j for j in np.argsort(-TW[i]) if (ispriv[j] or is_syl[j])][:3]
    priv_top[a]=[ids[j] for j in pj]
iu=np.triu_indices(n,1); vals=TW[iu]
thr=float(np.quantile(vals,0.02)); lowq=int((vals<=thr).sum)
negp=(neg[:,None]+neg[None,:])>0
# low-ranked pairs that involve a #453 anchor: cycled back and physics-checked in sim script
low_anchor=[]
for a in anchors:
    if a not in ix: continue
    i=ix[a]
    order=[j for j in np.argsort(TW[i]) if j!=i and okj[j]][:10]
    low_anchor.append({"anchor":a,"lowest":[{"id":ids[j],"two_way":round(float(TW[i,j]),3),"desc":ALL[j][1][:100]} for j in order]})

# coverage of master rows: every INV row must be in ALL
missing_rows=[r for r in uniq if f"INV{r:03d}" not in ix]
M=step4_loader.load
summary={
 "run_id":"tiered-graphite-free-steel-furnace-453","date_pt":"2026-12-23 PT",
 "master_row_max":max(uniq),"master_rows_unique":len(uniq),"missing_master_rows_in_combine":missing_rows,
 "items_total":n,"pairs_directed":n*(n-1),"pairs_undirected":n*(n-1)//2,
 "carry_knobs_loaded":len(carry),"new_453_knobs":added,
 "top10_concentration":round(float(c_new),4),"top10_concentration_old":round(float(c_old),4),
 "max_hub_share":round(float(h_new),4),"max_hub_share_old":round(float(h_old),4),
 "flagged_hubs_gt_40pct":[h for h in top_hubs if h[1]>0.40],
 "top_hubs":top_hubs,
 "partners_top20_per_anchor":partners,"winning_partners_union":winners,
 "master_rows_top15_per_anchor":master_top,
 "syldrun_control_layer_pointer_private_noncommercial":syl_scores,
 "private_or_sealed_top_partners_ids_only":priv_top,
 "lowq_bottom2pct_pairs":lowq,"lowq_threshold":round(thr,3),
 "neg_flagged_pairs":int(np.nansum(negp[iu])),
 "lowest_anchor_pairs":low_anchor,
 "words_loader_entries":len(M),
}
json.dump(summary, open(os.path.join(R,"STEP4-COMBINE-453.json"),"w"), indent=1)
print(json.dumps({k:summary[k] for k in ["master_row_max","master_rows_unique","missing_master_rows_in_combine","items_total","pairs_directed","carry_knobs_loaded","new_453_knobs","top10_concentration","top10_concentration_old","max_hub_share","flagged_hubs_gt_40pct","lowq_bottom2pct_pairs","words_loader_entries"]},indent=0))
print("HUBS", [(h[0],h[1]) for h in top_hubs])
print("WINNERS", len(winners))
for w in winners[:60]: print(f"  {w['id']:22s} {w['best_two_way']:7.3f} {len(w['anchors']):2d} {w['desc'][:95]}")
print("INV453 master top:", [(m['id'],m['two_way']) for m in master_top.get('INV453',[])])

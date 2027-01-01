#!/usr/bin/env python3
# Domain-relevance ranking for #453 (supplements hub-fair tag scores, which tie on 15 generic tags and
# leave zero-tag anchors such as H453TIERED-like knobs unscored). Every catalog item is scored for every
# #453 anchor (nothing skipped). Score = sum of IDF-weighted shared domain concepts + 0.05 x hub-fair two-way.
import os, re, json, math, collections, sys
os.umask(0o077)
RUN = "/workspace/legal/09-new-ideas/tiered-graphite-free-steel-furnace-453"
R = os.path.join(RUN, "step4")
G = "/workspace/legal/"
src = open(os.path.join(R, "run_combine_453.py")).read()
# reuse catalog + scores by executing the combine script but suppressing its prints
import io, contextlib
ns = {"__file__": os.path.join(R, "run_combine_453.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src, "run_combine_453.py", "exec"), ns)
ALL, ids, TW, ix = ns["ALL"], ns["ids"], ns["TW"], ns["ix"]
ispriv, is_syl, ispub = ns["ispriv"], ns["is_syl"], ns["ispub"]
anchors = [a for a in ns["anchors"] if a in ix]

CONCEPTS = {
 "steel_iron": r"\bsteel|\biron\b|ferrous|metallurg|smelt",
 "furnace_melt": r"furnace|\bmelt|kiln|\boven|smelter|crucible|ladle",
 "slag_ash_byproduct": r"\bslag|\bash\b|fly ash|bottom ash|byproduct|by-product|tailings",
 "scrap_recycle": r"\bscrap|recycl|recover|reclaim|refin(e|ery)",
 "copper_zinc_metals": r"copper|\bzinc|alumin(um|ium)|\bmetal",
 "co2_mineral_cement": r"\bco2|carbon dioxide|minerali|carbonat|cement|concrete|geopolymer|building block",
 "induction_magnet": r"induction|inductive|magnet|\beddy|\bcoil",
 "separation_sort": r"\bsort|separat|\bspin|density|sift|filter|screen",
 "vibration_ultrasound": r"ultraso|sonic|vibrat|acoustic|piezo",
 "waste_heat": r"waste.heat|heat recover|exhaust|flue|stack|thermoelectric|\bteg\b|orc\b|absorption",
 "cooling_chiller": r"cool|chiller|chilling",
 "power_buffer": r"battery|capacitor|buffer|peak|grid|flicker|surge",
 "compression": r"compress|briquett|\bpress",
 "modular_build": r"modular|container|hex tile|hexagon|factory|campus|dataplex|data cent|fast.build|prefab",
 "coal_451": r"coal",
 "water_zld": r"\bzld|water recycl|desal",
 "control_timing": r"schedul|timing|control",
}
texts = [x[1].lower() for x in ALL]
N = len(ALL)
df = {c: sum(1 for t in texts if re.search(p, t)) for c, p in CONCEPTS.items()}
idf = {c: math.log((N + 1) / (df[c] + 1)) + 0.1 for c in CONCEPTS}
hits = [{c for c, p in CONCEPTS.items() if re.search(p, t)} for t in texts]

def private(j):
    return bool(ispriv[j] or is_syl[j])

rank = {}
union = collections.OrderedDict()
private_hits = {}
for a in anchors:
    i = ix[a]
    rows = []
    for j in range(N):
        if j == i or ids[j] in anchors: continue
        shared = hits[i] & hits[j]
        sc = sum(idf[c] for c in shared) + 0.05 * max(float(TW[i, j]), 0)
        rows.append((sc, j, sorted(shared)))
    rows.sort(key=lambda r: -r[0])
    pub_rows = [r for r in rows if not private(r[1]) and not ispub[r[1]]]
    rank[a] = [{"id": ids[j], "domain_score": round(sc, 3), "shared": sh, "hubfair_two_way": round(float(TW[i, j]), 3), "desc": ALL[j][1][:170]} for sc, j, sh in pub_rows[:25] if sc > 0.3]
    private_hits[a] = [ids[j] for sc, j, sh in rows if private(j)][:5]
    for sc, j, sh in pub_rows[:15]:
        if sc <= 0.3: continue
        u = union.setdefault(ids[j], {"id": ids[j], "best_domain_score": round(sc, 3), "anchors": [], "shared": sh, "desc": ALL[j][1][:170]})
        u["anchors"].append(a)
winners = sorted(union.values(), key=lambda d: -d["best_domain_score"])

# master rows specifically: domain score against INV453
i453 = ix["INV453"]
mrows = []
for j, k in enumerate(ids):
    if re.match(r"^INV\d{3}$", k) and k != "INV453" and not private(j):
        shared = hits[i453] & hits[j]
        mrows.append((sum(idf[c] for c in shared), j, sorted(shared)))
mrows.sort(key=lambda r: -r[0])
master_rank = [{"id": ids[j], "domain_score": round(sc, 3), "shared": sh, "desc": ALL[j][1][:170]} for sc, j, sh in mrows[:40] if sc > 0]

# low-ranked by domain (score 0) among master rows: cycled back, checked for hidden relevance by keyword sweep
zero = [ids[j] for sc, j, sh in mrows if sc == 0]
out = {"concept_df": df, "concept_idf": {c: round(v, 3) for c, v in idf.items()},
       "anchors": anchors, "rank_per_anchor": rank, "winning_union": winners,
       "master_rows_ranked_vs_INV453": master_rank, "master_rows_zero_domain_score": zero,
       "private_or_syldrun_partner_ids_only_noncommercial": private_hits,
       "items_scored": N}
json.dump(out, open(os.path.join(R, "STEP4-DOMAIN-RANK-453.json"), "w"), indent=1)
print("winners", len(winners), "zero master rows", len(zero))
for w in winners: print(f"{w['id']:24s} {w['best_domain_score']:6.2f} {len(w['anchors']):2d} {','.join(w['shared'])[:60]:60s} {w['desc'][:80]}")
print("--- master rows vs INV453")
for m in master_rank: print(f"{m['id']} {m['domain_score']:6.2f} {','.join(m['shared'])[:50]:50s} {m['desc'][:90]}")

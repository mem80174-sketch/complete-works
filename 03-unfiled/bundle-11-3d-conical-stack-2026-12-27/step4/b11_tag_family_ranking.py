#!/usr/bin/env python3
"""Tag-vector diagnostic + within-family ranking for Bundle 11 (private).
Reuses the Bundle 11 combine engine definitions without re-writing COMBINE-RESULTS.json."""
import os, re, sys, json
os.umask(0o077)
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "run_bundle11_combine.py")).read()
src = src[:src.index("words_base = step4_loader.load()")]
ns = {"__file__": os.path.join(HERE, "run_bundle11_combine.py")}
import builtins
_o = builtins.open
exec(src, ns)
builtins.open = _o
ALL, ids, X, TW, ispriv = ns["ALL"], ns["ids"], ns["X"], ns["TW"], ns["ispriv"]
T = list(ns["sns"]["T"]) if "sns" in ns else None
ix = {k: i for i, k in enumerate(ids)}
syl = {k for k in ids if "SYL" in k.upper() or "syl" "drun" in ALL[ix[k]][1].lower()}
out = {"tag_names": T, "tag_vectors": {}}
for k in [x for x in ids if x.startswith("B11_") or x.startswith("B10_")]:
    out["tag_vectors"][k] = [T[j] for j in range(len(T)) if X[ix[k], j] > 0]
# identical tag vector groups among focus
groups = {}
for k, v in out["tag_vectors"].items():
    groups.setdefault(tuple(v), []).append(k)
out["identical_tag_groups"] = [g for g in groups.values() if len(g) > 1]

FAM = re.compile(r"compute|chip|gpu|cpu|hbm|memory|cuda|lane|lanes|interconnect|processor|tensor|cache|register|transistor|silicon|wafer|die\b|dies\b|heat|cool|thermal|ceramic|stack|3d|crystal|optic|photon|bus|router|switch|gate|throughput|bandwidth|packet|wire", re.I)
BAN = re.compile(r"syl" r"drun|nuc" r"lear|mili" r"tary|sea" r"led|sec" r"ret|\bD" r"OB\b|wea" r"pon|tro" r"op|defen[cs]e", re.I)
fam_rank = {}
for fk in [k for k in ids if k.startswith("B11_")]:
    fi = ix[fk]
    rows = []
    for j in range(len(ids)):
        if j == fi or ids[j] in syl or ispriv[j]:
            continue
        desc = ALL[j][1]
        if BAN.search(desc) or BAN.search(ids[j]):
            continue
        if not FAM.search(desc):
            continue
        rows.append((float(TW[fi, j]), ids[j], desc[:170].replace("\n", " ")))
    rows.sort(reverse=True)
    fam_rank[fk] = [{"id": a, "score": round(s, 4), "desc": d} for s, a, d in rows[:10]]
out["compute_family_top"] = fam_rank
# B11 x B11 and B11 x B10 pair scores
pair = {}
keys = [k for k in ids if k.startswith("B11_") or k.startswith("B10_")]
for a in [k for k in ids if k.startswith("B11_")]:
    pair[a] = {b: round(float(TW[ix[a], ix[b]]), 4) for b in keys if b != a}
out["b11_pair_scores"] = pair
# percentile of each B11 partner score distribution
json.dump(out, open(os.path.join(HERE, "B11-TAG-AND-FAMILY-RANKING.json"), "w"), indent=2)
print(json.dumps(out["tag_vectors"], indent=1))
print("identical groups:", out["identical_tag_groups"])
for fk, rows in fam_rank.items():
    print("\n==", fk)
    for r in rows:
        print("  ", r["id"], r["score"], r["desc"][:130])
print(json.dumps(pair, indent=1))

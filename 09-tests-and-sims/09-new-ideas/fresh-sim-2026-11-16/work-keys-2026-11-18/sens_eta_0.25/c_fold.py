# -*- coding: utf-8 -*-
"""PHASE A2 content: fold-in index. (1) the dated idea-log entries tagged to registry items by keyword; (2) the 9-question post mapped to the redo; (3) the 28 joins (inventor pick  18 Nov);
(4) pointers to the combo pass and space pass results. Parsing only, no sims. Output: results/ideas_index.json"""
import re, json
LOG="/workspace/legal/09-new-ideas/IDEA-PRISM-OPTICAL-STACK.md"
KEY=[("chip line: latch, HoldGate, TwinPath, gating",r"latch|holdgate|hold gate|twinpath|twin path|gate|bounce|prism|window|shutter|laser|waveguide|hollow"),
("towers, stacking, scale, shapes",r"tower|stack|layer|die|scale|shape|slot|sizes?|tile"),
("heating and cooling media",r"cool|heat|cold|radiator|gel|liquid|gas|paste|powder|water|ice|steam|thermal|temperature|pcm|fluid|organic|dust|solar|volcanic|insulat|blanket|foil"),
("places, climates, space",r"space|moon|climate|underwater|vacuum|sea|ocean|desert|arctic|planet|mars|orbit|outer|underground|lake|pool|moon"),
("PPA-1..6 originals",r"ppa|pontoon|hull|vehicle|starhitch|lifehaven|wellspring|sunreach|swiftforge|cold-core|warmcrete|fibre|fiber|foam|campus|fab park|compute campus"),
("CPU package and cores",r"cpu|core|package|memory|dram|hbm|gpu|rack|chip"),
("magnets, sound, vibration",r"magnet|sound|vibration|acoustic"),
("quantum",r"quantum|qubit"),
("nuclear (separate)",r"nuclear|reactor|fusion|fission"),
("rules: secrecy, legal, claims, process",r"secret|nda|legal|claim|patent|lawyer|always|mine|save|log|verbatim|keep|order|sequence|redo|report|question|ask"),
("commercial: cost, price, buyers, tiers",r"cost|price|sell|buy|market|tier|cheap|value|gen[- ]?\d|level|c m p|commercial|military|private")]
def parse:
    txt=open(LOG,encoding="utf-8").read.split("\n"); ents=[]; cur=None
    for i,l in enumerate(txt):
        if l.startswith("## ") and i>=352:
            if cur: ents.append(cur)
            cur=dict(line=i+1,head=l[3:].strip,body=[])
        elif cur is not None: cur["body"].append(l)
    if cur: ents.append(cur)
    return ents
def tag(e):
    t=(e["head"]+" "+" ".join(e["body"])).lower; hits=[k for k,p in KEY if re.search(p,t)]; return hits
def build:
    ents=parse; out=[]
    for e in ents:
        h=tag(e); body=" ".join(x.strip for x in e["body"] if x.strip)
        out.append(dict(line=e["line"],head=e["head"],tags=h,mapped=bool(h),preview=body[:160]))
    return out
POST9=[   # the 9-question post (problems 1..9f) -> what the redo does with it (text from CPU-OPEN-PROBLEMS-2026-11-18.md, rebuilt in the final doc)
 ("P1","hole-fill order / latch placement"),("P2","tower scale and placement"),("P3","quantum honesty / non-qubit quantum tech"),("P4","cooling and heat limits"),
 ("P5","CPU package pieces"),("P6","tiers, gens, levels"),("P7","places and climates"),("P8","media and materials"),("P9","manufacturing"),]
JOINS="28 new joins (inventor pick  18 Nov: 'add the 28 new joins')"
if __name__=="__main__":
    o=build; json.dump(dict(n=len(o),n_unmapped=sum(not x["mapped"] for x in o),entries=o,joins=JOINS),open("results/ideas_index.json","w"),indent=1)
    print(len(o),sum(not x["mapped"] for x in o)); [print(x["line"],x["head"][:90],x["tags"][:2]) for x in o if not x["mapped"]]

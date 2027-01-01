# -*- coding: utf-8 -*-
import json, os, re, glob, hashlib, subprocess, sys
HERE=os.path.dirname(os.path.abspath(__file__)); FS=os.path.dirname(HERE); RES=HERE+"/results"; sys.path.insert(0,HERE)
import der_params as DP
S=json.load(open(RES+"/der_summary.json")); C=json.load(open(RES+"/der_comp.json")); R=json.load(open(RES+"/der_pkg.json"))
CHK=[]
def chk(i,t,ok,d=""): CHK.append(dict(id=i,title=t,ok=bool(ok),detail=d)); print(("PASS " if ok else "FAIL "),i,t,"|",d)
# 1 paper reproduces saved
st1=json.load(open(os.path.join(os.path.dirname(HERE),"work-redo-2026-11-18/results/pkg_stage1.json"))); sav={}
for x in st1:
    if x.get("feasible") and x["P"]:
        k=(x["key"],x["cool"]); sav[k]=max(sav.get(k,0),x["P"]["TBs"])
import der_pkg as D
bad=[]
for sk,cn in D.SAVED.items:
    p=S["sets"][sk]["P"]["paper"]
    if not p or abs(p["TBs"]/sav[(sk,cn)]-1)>0.006: bad.append((sk,p and p["TBs"],sav[(sk,cn)]))
chk("E01","Paper re-run reproduces the saved package TB/s for every set (within 0.6%)",not bad,f"mismatches: {bad}")
# 2 ordering
bad=[]
for sk in S["sets"]:
    for L in "CMP":
        r=S["sets"][sk][L]; 
        if not all(r[c] for c in ("worst","mid","best")): bad.append((sk,L,"missing")); continue
        w,m,b=(r[c]["TBs_per_kW"] for c in ("worst","mid","best"))
        if not (w<=m*1.001 and m<=b*1.001): bad.append((sk,L,w,m,b))
chk("E02","Worst <= normal <= best on TB/s per kW for every set and line",not bad,f"violations: {bad}")
# 3 the-only class names
bad=[r["tid"] for r in R if r["tid"].startswith("the|") and r["cool"] not in ("C1","C4","C5","C6a","C6b","C7")]
chk("E03","Every headline run uses the saved class (C1, C4 to C7); no optional media class",not bad,f"offenders: {bad[:3]}")
bad=[r["tid"] for r in R if r["cool"] in ("MA","MB","MC-a","MC-p","MC-r") and not r["tid"].split("|")[0] in ("C1","C2")]
chk("E04","optional media classes (MA, MB) appear only in numbered choices C-1 and C-2",not bad,str(bad[:3]))
# 5 MC median inside corners
bad=[]
for sk,d in S["sets"].items:
    m=d.get("mc"); w=d["P"]["worst"]; b=d["P"]["best"]
    if not m or not w or not b: bad.append((sk,"no mc")); continue
    if not (w["TBs_per_kW"]*0.95<=m["perkW"][1]<=b["TBs_per_kW"]*1.05): bad.append((sk,m["perkW"][1],w["TBs_per_kW"],b["TBs_per_kW"]))
chk("E05","Monte Carlo median lies between the worst and best corners",not bad,f"{bad}")
# 6 parameter directions
hi={"wpe","rate","deliver","gside"}; bad=[]
for k in DP.KEYS:
    c=DP.CASE[k]; w,m,b=c["worst"],c["mid"],c["best"]
    ok=(w<=m<=b) if k in hi else (w>=m>=b)
    if not ok: bad.append(k)
chk("E06","Every parameter is ordered worst, normal, best in the right direction",not bad,str(bad))
# 7 commercial
chk("E07","NVL72 datasheet yardstick 1,400 TB/s / 227 kW = 6.17 TB/s per kW",abs(S["commercial"]["datasheet"]-6.1674)<0.001,f"{S['commercial']['datasheet']:.3f}; strongest {S['commercial']['strongest']:.2f}; weakest {S['commercial']['weakest']:.2f}")
# 8 tier paper values equal saved table
txt=open(FS+"/FRESH-SIM-REPORT.md",encoding="utf-8").read; bad=[]
for t in S["tiers"]:
    gen="Gen-1" if t["gen"].startswith("Gen-1") else "Gen-2"; ver="Cheapest/fastest" if "cheapest" in t["gen"] else "Best-in-slot"
    tier=t["tier"]; cell={"T1 Edge":"Value|T1 Edge","T3 Datacentre":"Value|T3 Datacentre","Value T4":"Value|T4 Hyperscale","Best T4":"Best|T4 Hyperscale"}[tier]
    pat=re.compile(r"^\| "+gen+r" \| "+re.escape(ver)+r" \| "+re.escape(cell)+r" \|.*",re.M); m=pat.search(txt)
    if not m: bad.append((t["gen"],tier,"row not found")); continue
    cols=[c.strip for c in m.group(0).split("|")]
    # x VR per kW with vents is the column after 'Rack TB/s per kW' -> index 8
    v=cols[9]
    if abs(float(v)-t["paper"])>0.051: bad.append((t["gen"],tier,v,t["paper"]))
chk("E08","Tier-cell paper values equal the saved tier table (FRESH-SIM-REPORT 18.1)",not bad,f"{bad}")
# 9 survivals sane
bad=[]
for sk,d in S["sets"].items:
    for c in ("worst","mid","best"):
        p=d["P"]["paper"]; x=d["P"][c]
        if p and x and not (0<=x["TBs_per_kW"]/p["TBs_per_kW"]<=1.6): bad.append((sk,c))
chk("E09","All survival ratios between 0 and 1.6",not bad,str(bad))
# 10 radiator formula
chk("E10","Radiator formula reproduces the saved 960 m2 per MW within 1%",abs(C["radiator"]["paper"]["area_m2_per_MW"]/960-1)<0.01,f"{C['radiator']['paper']['area_m2_per_MW']}")
# 11 spares monotonic
rows=[r for r in C["spare_lanes"]["rows"] if r["lanes"]==1080]; ok=all(rows[i]["worst"]<=rows[i+1]["worst"]+1e-9 for i in range(len(rows)-1))
chk("E11","More spare lanes never lowers the repaired fraction",ok,str([r['worst'] for r in rows]))
# 12 counters sane
bad=[(sk,r["key"],r["recovered"]) for sk,d in S["counters"].items for r in d["rows"] if r["recovered"] is not None and not -0.05<=r["recovered"]<=1.6]
chk("E12","Counter recovery fractions are between 0 and 160%",not bad,str(bad))
# 13 single loss at worst does not beat paper
bad=[(sk,r["key"],round(r["surv"],3)) for sk,d in S["tornado"].items for r in d["rows"] if r["surv"]>1.02]
chk("E13","No single worst-value loss improves on paper",not bad,str(bad))
# 14 claims md5
old=dict(l.split("  ",1)[::-1] for l in open("/tmp/claims_md5_derate_before.txt").read.strip.splitlines); chg=[]
for p,h in old.items:
    if hashlib.md5(open(p if os.path.isabs(p) else os.path.join("/workspace/legal",p),"rb").read).hexdigest!=h: chg.append(p)
chk("E14","Claims, nonprovisional and provisional text files unchanged (md5)",not chg,f"{len(old)} files, changed: {chg}")
CL=f"{len(old)} files unchanged" if not chg else "CHANGED"
# 15 appends pure
ts=open("/tmp/tsd").read.strip; bk="/workspace/legal/backups/"; pairs=[("IDEA-PRISM-OPTICAL-STACK.md","/workspace/legal/09-new-ideas/IDEA-PRISM-OPTICAL-STACK.md"),("DECISIONS-ROUND-2026-11-17.md",FS+"/DECISIONS-ROUND-2026-11-17.md"),("CORRECTIONS-LOG.md",FS+"/CORRECTIONS-LOG.md")]
bad=[]
for n,p in pairs:
    a=open(bk+f"{n}.pre-derate-{ts}","rb").read; b=open(p,"rb").read
    if not (b.startswith(a) and len(b)>len(a)): bad.append(n)
chk("E15","Idea log, decisions round and corrections log edits are pure appends",not bad,str(bad))
# 16 charts
need=["d1_survival","d2_tornado","d3_mc","d4_tiers","d5_counters","d6_components"]; miss=[n for n in need if not os.path.exists(f"{HERE}/charts/{n}.png")]
chk("E16","All six charts exist",not miss,str(miss))
# 17 doc checks
doc=open(FS+"/DERATING-2026-11-18.md",encoding="utf-8").read if os.path.exists(FS+"/DERATING-2026-11-18.md") else ""
if doc:
    q=["[, ]","."]
    chk("E17","The three standing-rule quotes appear verbatim",all(x in doc for x in q))
    tabs=re.findall(r"^\|[^\n]*\n\|---",doc,re.M); hw=[t for t in tabs if "Worst" in t]; ok=all(("Normal" in t or "normal" in t) and "best" in t.lower for t in hw)
    chk("E18","Every table that shows a worst case also shows normal and best",ok,f"{len(hw)} tables with worst")
    sec1=doc.split("## 1. Headline")[1].split("## 2.")[0]
    chk("E19","Section 1 headline contains no optional-derived class names",not re.search(r"\b(MA|MB|MC-[a-z])\b",sec1))
    chk("E20","No secrets or credentials in the document",not re.search(r"password|api[_-]?key|secret key|bearer ",doc,re.I))
    chk("E21","Questions numbered from Q74",bool(re.search(r"\*\*74\. ",doc)))
    chk("E22","'always mine' table (Section 2) present with delta column","## 2. The-only results vs with the un-picked choices" in doc and "Delta" in doc)
# 22b tier labels
TL=json.load(open(RES+"/tier_labels.json"))
ok=len(TL["rows"])==36 and all(r["make"] in ("Easiest","Middle","Hardest") and r["time"] in ("Fastest","Middle","Slowest") and r["price_tier"] in ("Cheapest","Middle","Most costly") for r in TL["rows"])
chk("E24","36 saved builds carry manufacturability, time and cost labels",ok)
ok=all(r["months_case"]["best"]<=r["months_case"]["mid"]<=r["months_case"]["worst"] and r["price_idx"]["best"]<=r["price_idx"]["mid"]<=r["price_idx"]["worst"] for r in TL["rows"])
chk("E25","Time and cost ranges are ordered best <= normal <= worst for every build",ok)
cat=glob.glob(FS+"/CATALOG*")+glob.glob("/workspace/legal/**/CATALOG*",recursive=True)
chk("E26","No catalog document exists (the 8:10 AM hold)",not cat,str(cat))
hard=[r for r in TL["rows"] if r["make"]=="Hardest"]; easy=[r for r in TL["rows"] if r["make"]=="Easiest"]
chk("E27","Hardest builds are all T4 and never the cheapest version; easiest are never the best-in-slot version",all("T4" in r["cell"] and not r["ver"].startswith("Cheap") for r in hard) and all(not r["ver"].startswith("Best") for r in easy),f"{len(hard)} hardest, {len(easy)} easiest")
# 23 no drawings touched
new=subprocess.run("find /workspace/legal -path '*drawings*' -newer /tmp/claims_md5_derate_before.txt -type f | head",shell=True,capture_output=True,text=True).stdout.strip
chk("E23","No drawing files created or changed",not new,new)
json.dump(dict(total=len(CHK),passed=sum(c["ok"] for c in CHK),checks=CHK,claims=CL),open(RES+"/der_checks.json","w"),indent=1)
print(sum(c["ok"] for c in CHK),"of",len(CHK))

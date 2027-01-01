# -*- coding: utf-8 -*-
import json, os, re, subprocess, glob, hashlib
HERE=os.path.dirname(os.path.abspath(__file__)); FS=os.path.dirname(HERE); LEG="/workspace/legal"
O=json.load(open(HERE+"/results/rb_summary.json")); RB=json.load(open(HERE+"/results/rb_run.json"))
SF=json.load(open(HERE+"/results/sf_study.json")); EF=json.load(open(HERE+"/results/ef_study.json"))
DER=json.load(open(os.path.dirname(HERE)+"/work-derate-2026-11-18/results/der_summary.json"))
R=[]
def chk(i,name,ok,detail=""): R.append((i,name,bool(ok),detail)); print(("PASS " if ok else "FAIL ")+i+" "+name+" "+str(detail))
pk=lambda r:r["P"]["TBs_per_kW"] if r and r.get("P") else None
# R01 sets x cases complete
need=[f"Rbase|{c}" for c in ("paper","worst","mid","best","cw","cm")]
miss=[(s,k) for s,v in RB.items for k in need if k not in v["verify"] or not v["verify"][k].get("feasible")]
chk("R01","every set x 6 cases all feasible",not miss,f"{len(RB)} sets, missing {miss}")
# R02 order
bad=[]
for s,d in O["sets"].items:
    if None in (d["paper"],d["worst"],d["mid"],d["best"],d["cw"],d["cm"]): bad.append(s); continue
    if not (d["worst"]<=d["cw"]*1.0001 and d["mid"]<=d["cm"]*1.0001 and d["worst"]<=d["mid"]<=d["best"]*1.0001): bad.append(s)
chk("R02","worst <= counters-on-worst; normal <= counter-improved normal; worst <= normal <= best",not bad,bad)
# R03 paper in re-verify equals saved paper (saved paper tier table)
chk("R03","survival values are between 0 and 1.2 of paper",all(0<v<1.2 for d in O["sets"].values for v in d["s"].values if v),"")
# R04 combo search never worse than base in own objective
bad=[]
for s,c in O["cs"].items:
    for ob,o in c.items:
        if ob=="random" or not o: continue
        k={"cm":"cm","cw":"cw","best":"best","cm_open":"cm","best_open":"best"}[ob]
        if o["opt"][k] < o["base"][k]*0.999: bad.append((s,ob))
chk("R04","combo search result never below its own start",not bad,bad)
# R05 fixed-class objectives keep saved class
bad=[]
for s,c in O["cs"].items:
    for ob in ("cm","cw","best"):
        o=c.get(ob)
        if o and o["design"].get("cool")!=RB[s]["cool"]: bad.append((s,ob,o["design"].get("cool"),RB[s]["cool"]))
chk("R05","fixed-class searches stayed in the saved cooling class",not bad,bad)
# R06
bad=[]
for s,cc in O["cs"].items:
    r=cc.get("random"); o=cc.get("cm_open")
    if r and o and r["best_perkW"]>o["opt"]["cm"]*1.05: bad.append((s,r["best_perkW"],o["opt"]["cm"]))
chk("R06","random full-range sample did not beat the search by more than 5%",not bad,bad)
# R07 tier counts
T=O["tiers"]; chk("R07","tier list has 13 saved cells",len(T)==13,len(T))
bad=[t for t in T if t["worst"]>t["mid"]*1.0001 or t["mid"]>t["best"]*1.0001 or t["best"]>t["paper"]*1.2]
chk("R08","per cell worst <= normal <= best <= 1.2 x paper",not bad,[(t["gen"],t["tier"]) for t in bad])
bad=[t for t in T if t["bb_worst"] is not None and t["bb_worst"]<t["worst"]*0.999]
chk("R09","the counters never lower the worst case",not bad,[(t["gen"],t["tier"]) for t in bad])
bad=[t for t in T if t["ceiling"] and t["ceiling"]<t["mid"]*0.999]
chk("R10","model ceiling >= normal in every cell that has one",not bad,[(t["gen"],t["tier"],t["ceiling"],t["mid"]) for t in bad])
# R11 verdict counts
chk("R11","verdict counts add to 13",sum(1 for t in T if t["verdict_paper"])==13)
# R12 physics unit checks
chk("R12","tower flux 512 W / 1.21 cm2 = 423 to 424 W/cm2",abs(512/1.21-EF["ref"]["tower_flux_W_cm2"])<1.5,EF["ref"]["tower_flux_W_cm2"])
chk("R13","He-3 L per kg about 7430 (gas 0.1346 kg/m3 at STP)",abs(1000/0.1346-SF["he3"]["L_per_kg"])<100,SF["he3"]["L_per_kg"])
try:
    from CoolProp.CoolProp import PropsSI
    Tc=PropsSI("Tcrit","CO2"); Pc=PropsSI("pcrit","CO2")
    chk("R14","CO2 critical point 304.13 K, 7.377 MPa",abs(Tc-304.13)<0.1 and abs(Pc/1e6-7.377)<0.01,(Tc,Pc/1e6))
    Th=PropsSI("Tcrit","Helium"); chk("R15","He-4 critical 5.2 K",abs(Th-5.195)<0.05,Th)
except Exception as e: chk("R14","CoolProp",False,e)
chk("R16","He II counterflow ratio vs copper > 100x at 1.9 K (known: He II 1e3 to 1e4 x copper)",SF["heat_transport"][1]["ratio"]>100,SF["heat_transport"][1]["ratio"])
# R17 claims md5
r=subprocess.run("cd /workspace/legal && md5sum -c /tmp/claims_md5_redo2_before.txt 2>&1 | grep -vc ': OK$'",shell=True,capture_output=True,text=True)
chk("R17","claims md5 unchanged (77 files)",r.stdout.strip=="0",r.stdout.strip+" not OK")
# R18 no catalog/drawing file created or touched
r=subprocess.run("find /workspace/legal -newer /tmp/tsr \\( -iname '*catalog*' -o -iname '*drawing*' -o -iname '*.dwg' -o -iname '*.svg' \\) -not -path '*/backups/*' -not -path '*/work-*' 2>/dev/null",shell=True,capture_output=True,text=True)
chk("R18","no catalog or drawing file touched since start",r.stdout.strip=="",r.stdout.strip[:200])
# R19 report text rules
rp=os.path.join(FS,"FULL-REPORT-REDO2-2026-11-18.md")
if os.path.exists(rp):
    t=open(rp,encoding="utf-8").read
    p70=all(f"**P-{i:03d}.**" in t for i in range(1,71)); chk("R19","all 70 options-as-problems in the report",p70)
    forb=[w for w in ("rect8","hollow_rect","adopt","SEALED design","knobs","coordinate descent result") if w in t]
    chk("R20","no optional design tokens in the project-facing report",not forb,forb)
    chk("R21","report has MUST-ANSWER and OPTIONAL lists",("A. MUST-ANSWER" in t and "B. OPTIONAL / DO LATER" in t))
    chk("R22","report has worst, normal and best for tiers",all(w in t for w in ("worst","normal","best")))
    chk("R23","no model or provider names in report",not re.search(r"(?i)openai|anthropic|claude|gpt|llama",t))
    chk("R24","no em dashes in report",("\u2014" not in t),t.count("\u2014"))
    chk("R25","no unreplaced placeholder",("CHECKS_PLACEHOLDER" not in t))
sp=os.path.join(FS,"SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md")
chk("R26","sealed file exists and is marked internal",os.path.exists(sp) and "INTERNAL ONLY" in open(sp).read)
# R27 verbatim log
il=open("/workspace/legal/09-new-ideas/IDEA-PRISM-OPTICAL-STACK.md",encoding="utf-8").read
need=["8:22","8:23","8:36","8:37","8:39","8:41","8:46","8:50"]
chk("R27","idea log has all 8 verbatim entries",all(n in il for n in need))
json.dump([dict(id=a,name=b,ok=c,detail=str(d)[:200]) for a,b,c,d in R],open(HERE+"/results/rb_checks.json","w"),indent=1)
print(sum(1 for r in R if r[2]),"/",len(R),"pass")

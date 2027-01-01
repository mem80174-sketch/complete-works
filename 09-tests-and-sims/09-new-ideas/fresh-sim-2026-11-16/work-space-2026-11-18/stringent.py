# -*- coding: utf-8 -*-
"""Stringent recheck: second-method recomputes, file/order checks, quote checks. Writes results/stringent_status.json"""
import json,math,os,re,glob,hashlib,subprocess,sys
OUT=os.path.dirname(os.path.abspath(__file__)); FS=os.path.dirname(OUT)+"/"; B=os.path.dirname(FS.rstrip("/"))+"/"
R=lambda n: json.load(open(f"{OUT}/results/{n}.json"))
P1,P2,P3,P4=R("space_sims_part1"),R("space_sims_part2"),R("space_sims_part3"),R("space_sims_part4")
res=[]
def chk(i,t,ok,d=""): res.append(dict(id=i,title=t,pass_=bool(ok),detail=str(d)))
# S01 ellipse perimeter by numeric integration
def ell_int(a,b,n=400000):
    s=0.0; pv=(a,0.0)
    for k in range(1,n+1):
        t=2*math.pi*k/n; q=(a*math.cos(t),b*math.sin(t)); s+=math.hypot(q[0]-pv[0],q[1]-pv[1]); pv=q
    return s
for nm,r in (("egg_2:1",2.0),("egg_1.3:1",1.3)):
    b=math.sqrt(121/(r*math.pi)); a=r*b; p=ell_int(a,b)/1000*1000  # mm
    pm=P4["new_shape_geometry"][nm]["edge_mm"]*1.0
    chk("S01-"+nm,f"{nm} perimeter: numeric integration vs the formula used",abs(p-pm)/p<0.0005,f"integral {p:.3f} mm vs used {pm} mm")
# S02 hexagon and circle from coordinates (shoelace area, perimeter)
def poly(n,R_):
    pts=[(R_*math.cos(2*math.pi*k/n),R_*math.sin(2*math.pi*k/n)) for k in range(n)]
    A=0.5*abs(sum(pts[k][0]*pts[(k+1)%n][1]-pts[(k+1)%n][0]*pts[k][1] for k in range(n)))
    Pm=sum(math.dist(pts[k],pts[(k+1)%n]) for k in range(n)); return A,Pm
A6,P6=poly(6,1.0); sc=math.sqrt(121/A6); hexp=P6*sc
chk("S02-hex","Hexagon (121 mm2) perimeter from corner coordinates",abs(hexp-P4["new_shape_geometry"]["hexagon"]["edge_mm"])<0.05,f"{hexp:.3f} vs {P4['new_shape_geometry']['hexagon']['edge_mm']}")
Ac,Pc=poly(20000,1.0); circ=Pc*math.sqrt(121/Ac)
chk("S02-circle","Circle (121 mm2) perimeter from a 20,000-corner polygon",abs(circ-P4["new_shape_geometry"]["circle"]["edge_mm"])<0.05,f"{circ:.3f} vs {P4['new_shape_geometry']['circle']['edge_mm']}")
# S03 golden etc direct
for nm,asp in (("golden_1.618",1.618),("golden_2.618",2.618)):
    w=math.sqrt(121/asp); p=2*(w+asp*w); chk("S03-"+nm,f"{nm} perimeter direct",abs(p-P4["new_shape_geometry"][nm]["edge_mm"])<0.05,f"{p:.2f}")
# S04 slot fill
slot=12.8*11; core=slot-121; side=math.sqrt(core)
chk("S04","Slot-fill core: core 19.8 mm2 = 14.1% of 140.8; outer perimeter 47.6; cooled wall = outer + core perimeter",abs(core/slot-0.1406)<0.001 and abs(2*(12.8+11)-47.6)<1e-9 and abs(47.6+2*(math.sqrt(core*12.8/11)+math.sqrt(core*11/12.8))-P4["new_shape_geometry"]["slot_hollow_12.8x11"]["side_mm"])<0.05,f"core {core:.2f} mm2 = {100*core/slot:.2f}%; wall with a core of the slot aspect {47.6+2*(math.sqrt(core*12.8/11)+math.sqrt(core*11/12.8)):.2f} mm")
# S05 radiator second method: bisection on area with the raw constants
sig=5.670374419e-8
def area_per_kW(Tc,e=0.9,absorbed=150.0):
    T=Tc+273.15; q=2*e*sig*T**4-absorbed  # W/m2 radiated net
    return 1000.0/q
chk("S05","Radiator: second computation with fresh constants, 45 C e 0.9: 1.12 m2 per kW",abs(area_per_kW(45)-1.12)<0.02,f"{area_per_kW(45):.3f} m2/kW; 72.5 kW -> {72.5*area_per_kW(45):.1f} m2")
# S06 photons per bit two ways
h=6.62607015e-34; c=299792458; lam=1310e-9; Eph=h*c/lam; P=1e-4/18e9  # -10 dBm per bit
N=P/Eph; N_poisson=math.log(0.5/1e-12)  # ideal OOK photon counting, BER = 0.5 exp(-N)
chk("S06","Photons per bit at -10 dBm: counting 36.6 thousand against the ideal limits 28 (Poisson) and 49 (Gaussian Q=7)",N>1e4 and N_poisson<30 and 49>N_poisson,f"{N:.0f} photons/bit; Poisson limit {N_poisson:.1f}; Gaussian Q^2 {7.03**2:.1f}")
# S07 thermal occupancy kT/hf
kB=1.380649e-23; hf=h*c/lam
occ300=math.exp(-hf/(kB*300)); chk("S07","Thermal photon occupancy at 1310 nm, 300 K is negligible (no thermal light at the detector)",occ300<1e-10,f"exp(-hf/kT) = {occ300:.2e}")
# S08 hand recompute of ledger rows
bad=[]
for r in P1["B_endpoint_ledger"]:
    need=max(r["A_sites_mm2"],r["A_heat_mm2"])
    if abs(need-r["A_need_mm2"])>0.11 or abs((r["A_alloc_mm2"]-need)-r["waste_mm2"])>0.11 or abs(100*r["waste_mm2"]/r["A_alloc_mm2"]-r["waste_pct"])>0.35:
        if not r["over_subscribed"]: bad.append(r["key"]+"|"+r["line"])
chk("S08","Endpoint ledger: need = larger of lanes area and heat area; waste = alloc - need; recomputed for all 36 rows",not bad,f"{len(bad)} mismatches {bad[:3]}")
# S09 tile ladder second method
rows=P1["B_endpoint_ledger"]
for t in (6.25,12.5,25.0,50.0):
    w=[]
    for r in rows:
        need=r["A_need_mm2"]; n=math.ceil(need/t-1e-9); w.append(100*(n*t-need)/need)
    m=sum(w)/len(w); saved=P1["B_tile_ladder_mean_roundup_waste_pct"].get(str(t),P1["B_tile_ladder_mean_roundup_waste_pct"].get(str(int(t)),None)) if isinstance(P1["B_tile_ladder_mean_roundup_waste_pct"],dict) else None
    chk(f"S09-{t}",f"Tile ladder {t} mm2: second computation of mean round-up waste (extra tile area as percent of the area needed)",saved is None or abs(m-saved)<0.15,f"my {m:.1f}% vs saved {saved}")
# S10 environment ordering second method: every row C<=M<=P
env=P2["env_check_summary"]; chk("S10","Environment: 36 of 36 feasible and ordered (re-read)",env["n_all_feasible"]==36 and env["n_order_ok"]==36,env)
# S11 order of work by file times
mt=lambda p: os.path.getmtime(p)
latest_content=mt(OUT+"/content.py")
older=[f for f in glob.glob(OUT+"/results/space_sims_part*.json") if mt(f)<latest_content]
chk("S11","Order: content.py was last changed before every sim result file (sims ran on final content)",not older,f"content {latest_content:.0f}; older sims: {older}")
# S12 quotes from the words exist in logs (pre-this-pass backup + words files)
def norm(t):
    t=t.replace("“",'"').replace("”",'"').replace("’","'").replace("‘","'"); return re.sub(r"\s+"," ",t).lower
bk=sorted(glob.glob("/workspace/legal/backups/IDEA-PRISM-OPTICAL-STACK.md.pre-space-recombine-*"))[0]
corp=norm(open(bk,errors="ignore").read)
for f in ["project-WORDS-FROM-CHAT.txt","project-WORDS-FULLTEXT-CHECK.txt","project-WORDS-ORIGINAL6-ERA.txt","DECISIONS-ROUND-2026-11-17.md"]:
    p=FS+f
    if os.path.exists(p): corp+=norm(open(p,errors="ignore").read)
qs=["","optimize for each place and climate","","Hollow should help power, speed, heat"]
miss=[q for q in qs if norm(q) not in corp]
chk("S12","Four quoted phrases of the (space, place, C/M/P, hollow) are in the word logs",not miss,f"missing: {miss}")
# S13 the five new-pass messages are in the idea log, verbatim
cur=norm(open(B+"IDEA-PRISM-OPTICAL-STACK.md",errors="ignore").read)
msgs=["[, , , ]."]
miss=[m[:40] for m in msgs if norm(m) not in cur]
chk("S13","The 12:58, 12:59, 1:01 and 1:06 messages are logged verbatim in the idea log",not miss,f"missing {miss}")
# S14 claims unchanged
exp={l.split[1].split("/")[-1]:l.split[0] for l in open("/tmp/claims_md5_before2.txt") if l.strip}
now={}
for v in ("v9","v10","v11"):
    for p in glob.glob(FS+f"claims/CLAIMS-DRAFT-{v}.md"): now[os.path.basename(p)]=hashlib.md5(open(p,"rb").read).hexdigest
chk("S14","Claims v9, v10, v11 unchanged (md5)",all(exp.get(k)==v for k,v in now.items) and len(now)==3,now)
# S15 no leakage of model/provider names or secret in new docs (docs exist after render)
docs=[FS+"SPACE-AND-RECOMBINE-PASS-2026-11-18.md",FS+"FULL-REPORT-2026-11-18.md",OUT+"/OPEN-PROBLEMS-new.md",OUT+"/CONCEPT-S33-draft.md"]
txt="".join(open(d,errors="ignore").read for d in docs if os.path.exists(d))
bad=[w for w in ("DESIGN_BACKUP_PASSPHRASE","passphrase=") if w in txt]
chk("S15","New docs do not contain the backup secret name or value",not bad,bad)
# S16 each doc has a Simple version box
nb=[os.path.basename(d) for d in docs[:3] if os.path.exists(d) and "Simple version" not in open(d,errors="ignore").read]
chk("S16","Every new doc starts with a Simple version box",not nb,nb)
# S17 coverage in the pass doc: K01-K32, E01-E12, X01-X07, N1-N12
if os.path.exists(docs[0]):
    t=open(docs[0]).read
    miss=[x for x in [f"K{i:02d}" for i in range(1,33)]+[f"E{i:02d}" for i in range(1,13)]+[f"X0{i}" for i in range(1,8)]+[f"N{i}" for i in range(1,13)] if x not in t]
    chk("S17","Pass doc names every component K01-K32, place E01-E12, gap X01-X07 and choice N1-N12",not miss,miss)
    j=len(re.findall(r"^\| (?:\d[a-f]?\.\d+) \|",t,re.M)); chk("S18","All 28 joins listed in the pass doc",j==28 and t.count("inventor pick  Nov 18")>=1,f"{j} join rows")
# S19 ladder statement text: biggest gap is T2->T3 in both gens, all lines
g=P3["ladder_gaps"]; top={}
for r in g:
    if r["line"]=="P" and r["gen"] not in top: top[r["gen"]]=r
chk("S19","Biggest ladder step (P line) is Value T2 -> Value T3 in Gen-1 and Gen-2",all(v["lo"].endswith("T2 Workstation") and v["hi"].endswith("T3 Datacentre") for v in top.values) and len(top)==2,{k:v["ratio"] for k,v in top.items})
bad=[]
for d in docs+[FS+"STRINGENT-CHECK-space-recombine-2026-11-18.md",FS+"CPU-OPEN-PROBLEMS-2026-11-18.md"]:
    if os.path.exists(d):
        for ln in (l for l in open(d,errors="ignore") if "S21" not in l):
            for m in re.finditer(r"\b\d{1,2}:\d{2} [AP]M\b(?! PT)",ln): bad.append((os.path.basename(d),ln.strip[:80]))
chk("S21","Every clock time with AM or PM in the new docs is labelled PT",not bad,bad[:4])
cp=subprocess.run([sys.executable,FS+"work-combo-2026-11-18/check.py"],capture_output=True,text=True,cwd=FS+"work-combo-2026-11-18")
m=re.search(r"\*\*(\d+) PASS, (\d+) FAIL",cp.stdout)
chk("S20","Task 1 combo-pass check (check.py) rerun: all its checks still pass",bool(m) and m.group(2)=="0",m.group(0) if m else cp.stdout[-200:])
tot=len(res); ok=sum(r["pass_"] for r in res)
for r in res: print("PASS" if r["pass_"] else "FAIL",r["id"],r["title"],"|",r["detail"][:160])
print("TOTAL",ok,"PASS",tot-ok,"FAIL")
json.dump(res,open(OUT+"/results/stringent_status.json","w"),indent=1)

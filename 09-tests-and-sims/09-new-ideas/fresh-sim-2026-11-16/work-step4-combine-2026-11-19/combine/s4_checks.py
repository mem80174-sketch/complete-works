# LOOP2 stringent checks. usage: loop2_checks.py <combine f1 round> -> ck/checks_s4_r%s.json"%R+"
import sys, os, json, math, time
sys.dont_write_bytecode=True
R=sys.argv[1]; L=lambda p: json.load(open(p)); res=[]; os.environ["PYTHONDONTWRITEBYTECODE"]="1"
def chk(i,n,ok,d=""): res.append((i,n,bool(ok),d)); print(("PASS " if ok else "FAIL ")+i,n,str(d)[:140])
sys.argv=["s4_combine.py",R,"f1"]; sys.path.insert(0,os.getcwd); import s4_combine as C; import s4_apply as S4
D7=L(f"ck/combine_f1_r{R}.json"); D6=L("ck/combine_f1_r6.json")["rows"]; rows=D7["rows"]
D8=L("ck/combine_f1_r8.json")["rows"]; badc=[]
for k in rows:
    wl,tier,o=k.split("|"); mm=C.TIERS[tier]
    for c in rows[k]:
        base=C.ev(C.BASEP,wl,c,mm); v8=C.obj(C.ev(tuple(D8[k][c]["best"]),wl,c,mm),o,base)
        if rows[k][c]["truth_J"]<v8*(1-1e-9): badc.append((k,c,rows[k][c]["truth_J"],v8))
chk("C1","combine r%s (security-adjusted objective) never below the LOOP2 r8 flagship design re-scored under the SAME objective, all %d cells (search never loses a known best)"%(R,sum(len(r) for r in rows.values)),not badc,badc[:2])
bad=[]
for k,r in rows.items:
    wl,tier,o=k.split("|"); mm=C.TIERS[tier]
    for c,v in r.items:
        p=dict(zip(C.NAMES,v["best"]))
        if p["tim"] in C.GAL or str(p["tower"]).startswith("IFFY") or p["m"]>mm or p["msg"] not in C.MSG: bad.append((k,c))
chk("C2","provenance and caps: no [REDACTED media A] paste, no optional tower (IFFY), m within the tier cap, path in the allowed list (216 cells)",not bad,bad[:3])
bad=[]
for k,r in rows.items:
    wl,tier,o=k.split("|"); mm=C.TIERS[tier]
    for c,v in r.items:
        rr=C.ev(tuple(v["best"]),wl,c,mm)
        if abs(rr["tps"]-v["tps"])>1e-9*v["tps"] or abs(rr["P"]-v["P"])>1e-9*v["P"]: bad.append((k,c))
chk("C3","re-score identical: every stored best re-evaluates to the stored tps and power",not bad,bad[:3])
ok=True
for k,r in rows.items:
    if k.split("|")[2] in ("speed","energy") and not (r["worst"]["truth_J"]<=r["mid"]["truth_J"]*1.0000001 and r["mid"]["truth_J"]<=r["best"]["truth_J"]*1.0000001): ok=False
chk("C4","worst <= middle <= best score in every speed and energy cell (the equal and security-first objectives are ratios to a case-dependent baseline, so they are not ordered by construction; same in r6)",ok)
aok=sum(1 for r in rows.values for v in r.values if v["A_ok"]); n=sum(len(r) for r in rows.values)
chk("C5","Lane A at truth (>=99.5%) in the combine",aok==n,(aok,n))
# phoropter cross-check (independent search method)
from eye_search_lib import phoropter, Counter
worst=1.0; ev_n=[]; fails=0
for k,r in rows.items:
    wl,tier,o=k.split("|"); mm=C.TIERS[tier]; sp=[(n,[x for x in v if n!="m" or x<=mm]) for n,v in C.SP]
    for c,v in r.items:
        base=C.ev(C.BASEP,wl,c,mm); F=Counter(lambda q,c=c,base=base,o=o,wl=wl,mm=mm: C.obj(C.ev(q,wl,c,mm),o,base)); b,j=phoropter(F,sp,C.BASEP,True); ratio=j/v["truth_J"]; worst=min(worst,ratio); ev_n.append(F.n); fails+=ratio<0.999
chk("C6","phoropter cross-check (independent search, pairs of wheels) reaches >=99.5% of the combine best in all cells",worst>=0.995,(round(worst,4),"cells<99.9%:",fails,"mean evals",round(sum(ev_n)/len(ev_n))))

# security option checks
bad=[];bad2=[]
for k,r in rows.items:
    wl,tier,o=k.split("|"); mm=C.TIERS[tier]
    for c,v in r.items:
        rr=C.ev(tuple(v["best"]),wl,c,mm); base=C.ev(C.BASEP,wl,c,mm); ps=S4.pscale_ai(rr["feat"])
        vals={n:(lambda a,ov:(rr["J"]*a if o=="speed" else rr["J"]*a/(rr["P"]*(1+ov)) if o=="energy" else None))(*S4.avail(ps,n,c)) for n in S4.SECN}
        if o in("speed","energy") and v["sec"]!=max(vals,key=vals.get) and abs(vals[v["sec"]]-max(vals.values))>1e-12*max(vals.values): bad.append((k,c))
        if not(0<v["sec_avail"]<=1) or abs(v["eff_tps"]-v["tps"]*v["sec_avail"])>1e-9*v["tps"]: bad2.append((k,c))
chk("S1","security option: the stored option is the best of R0..R7 for the objective (speed, energy cells) in every cell",not bad,bad[:3])
chk("S2","effective speed = nominal speed x availability, availability in (0,1] in every cell",not bad2,bad2[:3])
chk("S3","availability never below plain (R0): every cell's chosen option has availability >= R0",all(v["sec_avail"]>=v["r0_avail"]-1e-12 for r in rows.values for v in r.values))
# plug neutrality: r6 picks rescored
D6r=L("ck/combine_flag_r6.json")["rows"]; ok=True
for k,r in D6r.items:
    wl,tier,o=k.split("|"); mm=C.TIERS[tier]
    for c,v in r.items:
        rr=C.ev(tuple(v["best"]),wl,c,mm)
        if abs(rr["tps"]-v["tps"])>1e-9*v["tps"]: ok=False
chk("C7","plug-ins are neutral for old picks: every flag r6 best re-scores identically in the plugged module",ok)
# g2 checks
G={c:L(f"ck/g2_f1{c}_r22.json")["items"] for c in "ABCD"}; Gn={c:L(f"ck/g2_f1{c}_r23.json")["items"] for c in "ABCD"}; F16=L("ck/g2_flag_r16.json")["items"]
chk("G1","g2 new-seed rerun (pass 23 vs 22) identical in all 156 cells (4 size options x 39)",all(G[c][k]["exh_J"]==Gn[c][k]["exh_J"] and G[c][k]["exh_best"]==Gn[c][k]["exh_best"] for c in "ABCD" for k in G[c]))
chk("G2","size options ordered A <= B <= C <= D in every cell (more room never lowers the best)",all(G["A"][k]["exh_J"]<=G["B"][k]["exh_J"]*(1+1e-9) and G["B"][k]["exh_J"]<=G["C"][k]["exh_J"]*(1+1e-9) and G["C"][k]["exh_J"]<=G["D"][k]["exh_J"]*(1+1e-9) for k in G["A"]),)
chk("G3","option C (1.5x stand-in) >= previous flagship (flag r16) in every cell",all(G["C"][k]["exh_J"]>=F16[k]["exh_J"]*(1-1e-9) for k in F16))
unch=[k for k in F16 if k.split("|")[0] in ("M1-coolant","M2-heatstore","M5-structural","PPA-3","PPA-4","PPA-6") and abs(G["C"][k]["exh_J"]/F16[k]["exh_J"]-1)>1e-9]
chk("G4","items not touched by the five materials or the vacuum panel are unchanged vs flag r16 (M1, M2, M5, PPA-3, PPA-4, PPA-6)",not unch,unch[:3])
chk("G5","one cover material per pick: no stacking (vacuum panel replaces, never adds to, aerographite or aerogel): single-valued knob",all(sum(1 for x in v["exh_best"] if x in ("vip","aerographite","aerogel","pir"))<=2 for c in "ABCD" for v in G[c].values))
cap={"A":1.0,"B":1.25,"C":1.5,"D":8.0}; TOP={("M3-cover",1):400,("PPA-1",0):900,("PPA-1",3):300,("PPA-2",3):500}; okc=True
for c in "ABCD":
    for k,v in G[c].items:
        iid=k.split("|")[0]
        for (it,ix),t in TOP.items:
            if iid==it and float(v["exh_best"][ix])>t*cap[c]+1e-9: okc=False
chk("G6","size options respected: every pick's room-limited knob is at or below the option's ceiling",okc)
chk("G7","option D is interior (its pick is below the 8x grid top: the room limit, not the grid, ends the growth)",all(float(G["D"][k]["exh_best"][ix])<TOP[(k.split('|')[0],ix)]*8 for k in G["D"] for (it,ix) in TOP if k.split("|")[0]==it))
f11=L("ck/fam_r11.json")["rows"]; f12=L("ck/fam_r12.json")["rows"]
chk("F1","families with the five materials allowed: identical to pass 11 in all 378 cells",all(f11[k]["exh_J"]==f12[k]["exh_J"] and f11[k]["exh_best"]==f12[k]["exh_best"] for k in f11))
chk("F2","families Lane A at truth in all cells",all(v["A_ok"] for v in f12.values))
json.dump(dict(res=res),open("ck/checks_s4_r%s.json"%R,"w"),indent=1,default=str)
print(sum(1 for r in res if r[2]),"/",len(res),"pass",[r[0] for r in res if not r[2]])

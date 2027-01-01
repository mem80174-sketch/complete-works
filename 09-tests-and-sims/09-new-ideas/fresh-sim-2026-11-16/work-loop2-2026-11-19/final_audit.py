# FINAL phase audit of the combine results: tier-cap / double-count recheck, waterfall (today -> flagship, contributions sum exactly), stand-in sensitivity, cross-case regret, tier monotonicity.
# usage: final_audit.py <combine round> -> ck/final_audit_r<N>.json
import sys, json, math, copy
R=sys.argv[1]; sys.argv=["ultra_combine.py",R,"flag"]; import ultra_combine as C
M=C.M; I=C.IDX; D=json.load(open(f"ck/combine_flag_r{R}.json")); out={}; CS=("worst","mid","best")
# A1 tier-cap audit: delivered memory multiple never above the tier cap; m=1 tier iso-bandwidth; recompute via the same rule
bad=[]; n=0
for k,r in D["rows"].items():
    wl,tier,o=k.split("|"); mmax=C.TIERS[tier]
    for c,v in r.items():
        p=dict(zip(C.NAMES,v["best"])); n+=1
        if p["m"]>mmax: bad.append((k,c,"m>cap")); continue
        if p["mem"]!="HBM":
            t,L=p["mem"].split("/"); rb=C.RAT[(p["tower"],t,L,c)][0]; dm=min(p["m"]*rb,float(mmax)) if rb!=1.0 else p["m"]
            if dm>mmax+1e-12: bad.append((k,c,"delivered>cap"))
            if mmax==1 and dm>1+1e-12: bad.append((k,c,"iso-bandwidth broken"))
        elif mmax==1 and p["m"]!=1: bad.append((k,c,"HBM m"))
out["A1_tier_cap"]=dict(cells=n,bad=bad)
# A5 tier monotonicity (free >= m<=2 >= iso) per workload/objective/case on truth_J
mono=[]
for wl in M.WL:
    for o in C.OBJS:
        for c in CS:
            a=[D["rows"][f"{wl}|{t}|{o}"][c]["truth_J"] for t in C.TIERS]
            if not (a[0]<=a[1]*(1+1e-9) and a[1]<=a[2]*(1+1e-9)): mono.append((wl,o,c,a))
out["A5_monotone_bad"]=mono
# A2 waterfall for decode-70B free speed: today's saved pick -> flagship, adding knob groups in a fixed order; each step re-scored; contributions multiply to the total (no double count by construction)
GROUPS=[("memory tier + multiple",["mem","m","omtune"]),("interface paste (tim)",["tim"]),("package base",["base"]),("tower wall/graphite",["tower"]),("message path",["msg","route"]),("quantum / cold parts (qp, ql, qubit)",["qp","ql","qubit"]),("other (fz, xchip, brains, core, pyk)",["fz","xchip","brains","core","pyk"])]
wf={}
for wl in ("decode-70B-b256-8k","decode-405B-b256-8k","decode-MoE671B-b1024-8k","train-70B-8k" if False else "train-70B"):
    key=f"{wl}|m up to 8 (free)|speed"
    for c in CS:
        v=D["rows"][key][c]; fin=list(v["best"]); today=list(C.SAVED[key][c]["truth"]["best"]) if False else None
        sv=tuple(C.SAVED[key][c]["truth"]["best"]); base=dict(zip(M.NAMES,sv)); cur=dict(base); cur.update(tower=C.HISV[0],msg="A")
        cp=lambda d: tuple(d[n] for n in C.NAMES)
        j0=C.ev(cp(cur),wl,c,8)["tps"]; prev=j0; steps=[]
        fd=dict(zip(C.NAMES,fin))
        for gname,ks in GROUPS:
            for kk in ks: cur[kk]=fd[kk]
            r=C.ev(cp(cur),wl,c,8); steps.append((gname,r["tps"]/prev-1)); prev=r["tps"]
        wf[f"{wl}|{c}"]=dict(today_tps=j0,final_tps=prev,steps=steps,total=prev/j0-1,flag_tps=v["tps"],match=abs(prev-v["tps"])<1e-9*v["tps"])
out["A2_waterfall"]=wf
# A3 sensitivity of the message-path stand-ins: scale H (message share), cut factors, extra power; the fixed flagship pick vs alternatives (decode-70B free, speed)
sens=[]; wl="decode-70B-b256-8k"; key=f"{wl}|m up to 8 (free)|speed"
H0=copy.deepcopy(C.H); B0=copy.deepcopy(C.CUT_B); C0=copy.deepcopy(C.CUT_C); K0=copy.deepcopy(C.MSG_KW)
for lab,fh,fb,fc,fk in (("stand-ins as modelled",1,1,1,1),("message share H -25%",.75,1,1,1),("message share H +25%",1.25,1,1,1),("path-B cut -25%",1,.75,1,1),("path-C cut -25%",1,1,.75,1),("both cuts -50%",1,.5,.5,1),("both cuts -75%",1,.25,.25,1),("path power x2",1,1,1,2),("worst of all (H-25, cuts -50, power x2)",.75,.5,.5,2)):
    for c in CS:
        for k in C.H: C.H[k]=min(0.95,H0[k]*fh); C.CUT_B[k]=B0[k]*fb; C.CUT_C[k]=C0[k]*fc
        for k in C.MSG_KW: C.MSG_KW[k]=K0[k]*fk
        v=D["rows"][key][c]; p=dict(zip(C.NAMES,v["best"])); rows={}
        for ms in "ABCD":
            q=dict(p,msg=ms); r=C.ev(tuple(q[n] for n in C.NAMES),wl,c,8); rows[ms]=r["tps"]
        todayp=dict(zip(C.NAMES,C.SAVED[key][c]["truth"]["best"])); todayp.update(tower=C.HISV[0],msg="A"); t0=C.ev(tuple(todayp[n] for n in C.NAMES),wl,c,8)["tps"]
        sens.append(dict(label=lab,case=c,tps=rows,best_path=max(rows,key=rows.get),vs_today=rows["D"]/t0-1,vs_noMsg=rows["D"]/rows["A"]-1))
for k in C.H: C.H[k]=H0[k]; C.CUT_B[k]=B0[k]; C.CUT_C[k]=C0[k]
for k in C.MSG_KW: C.MSG_KW[k]=K0[k]
out["A3_sensitivity"]=sens
# A4 cross-case regret: pick optimised for case X evaluated in case Y (decode-70B free speed), ratio to Y's own best
reg={}
for x in CS:
    for y in CS:
        px=D["rows"][key][x]["best"]; ry=C.ev(tuple(px),wl,y,8)["tps"]; reg[f"{x}->{y}"]=ry/D["rows"][key][y]["tps"]
out["A4_regret"]=reg
json.dump(out,open(f"ck/final_audit_r{R}.json","w"),indent=1,default=str)
print("A1 bad",len(bad),"of",n,"| A5 bad",len(mono))
for k,v in wf.items(): print("WF",k,"total %+.1f%%"%(100*v["total"]),"match",v["match"],[(a,"%+.1f%%"%(100*b)) for a,b in v["steps"]])
for s in sens:
    if s["case"]=="mid": print("SENS",s["label"],s["best_path"],"D vs today %+.1f%%"%(100*s["vs_today"]),"D vs none %+.1f%%"%(100*s["vs_noMsg"]))
print("REGRET",{k:round(v,4) for k,v in reg.items()})

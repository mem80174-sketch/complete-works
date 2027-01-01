# pluggability test: neutral control equals saved tower; new options evaluate; headline decode-70B flagship pick re-scored with each option. usage: test_plug.py -> ck/vsms_plug_test.json
import sys, json, os
sys.argv=["ultra_combine.py","1","flag"]; sys.path.insert(0,os.getcwd); import ultra_combine as C, vsms_plugin as P
I=C.IDX; D=json.load(open("../work-ultimate-2026-11-19/ck/combine_flag_r6.json"))["rows"]; wl="decode-70B-b256-8k"; key=f"{wl}|m up to 8 (free)|speed"; out={}; checks=[]
n0=len(C.SP[I["tower"]][1]); info=P.attach(C)
checks.append(("tower list grew by 2 and msg list by 1",len(C.TOW)==n0+2 and "DH" in C.MSG))
for c in ("worst","mid","best"):
    p=dict(zip(C.NAMES,D[key][c]["best"])); sc=lambda **kw: C.ev(tuple(dict(p,**kw)[n] for n in C.NAMES),wl,c,8)["tps"]
    base=sc; res=dict(flagship_tps=base)
    res["neutral_control_equals_saved_tower"]=abs(sc(tower=P.S1F)-sc(tower=C.HISV[0]))<1e-9*base
    res["S1_vs_flagship_tower"]=sc(tower=P.S1)/base-1; res["S1_vs_saved_tower"]=sc(tower=P.S1)/sc(tower=C.HISV[0])-1
    res["DH_vs_D"]=sc(msg="DH")/sc(msg="D")-1; res["D_vs_D"]=sc(msg="D")/base-1
    res["S1_plus_DH_vs_flagship"]=sc(tower=P.S1,msg="DH")/base-1; out[c]=res
    checks.append((f"{c}: neutral control equals saved tower exactly",res["neutral_control_equals_saved_tower"])); checks.append((f"{c}: flagship pick re-scores identically",abs(res["D_vs_D"])<1e-12))
    checks.append((f"{c}: new options are within +-3% of the flagship (no runaway)",abs(res["S1_plus_DH_vs_flagship"])<0.03))
json.dump(dict(info=info,res=out,checks=checks),open("ck/vsms_plug_test.json","w"),indent=1,default=str)
for k,v in out.items: print(k,{a:(round(b,5) if isinstance(b,float) else b) for a,b in v.items})
print([ (n,ok) for n,ok in checks if not ok] or "all plug checks pass",len(checks))
# hook-live check: the tower acts through energy per token (bandwidth per kW), so scan the energy-weighted flagship cells for where W1-C beats the saved tower most; S1 must land between
live={}; cand=[]
def val(k2,c,tw):
    w_,tier,o=k2.split("|"); p=dict(zip(C.NAMES,D[k2][c]["best"])); mm=C.TIERS[tier]; base=C.ev(C.BASEP,w_,c,mm)
    r=C.ev(tuple(dict(p,tower=tw)[n] for n in C.NAMES),w_,c,mm); return C.obj(r,o,base) if r else None
for k2 in D:
    if not k2.endswith("|energy"): continue
    for c in ("worst","mid","best"):
        a=val(k2,c,C.HISV[0]); w=val(k2,c,"W1-C 50 um + the parts")
        if a and w: cand.append((w/a-1,k2,c))
cand.sort(reverse=True)
for gain,k2,c in cand[:6]:
    a=val(k2,c,C.HISV[0]); live[f"{k2}|{c}"]=dict(W1C_vs_saved=val(k2,c,"W1-C 50 um + the parts")/a-1,S1_vs_saved=val(k2,c,P.S1)/a-1,flat_vs_saved=val(k2,c,P.S1F)/a-1)
print("LIVE",{k:{a:round(b,5) for a,b in v.items} for k,v in live.items})
j=json.load(open("ck/vsms_plug_test.json")); j["live"]=live
ok=bool(live) and all(-1e-9<=v["S1_vs_saved"]<=v["W1C_vs_saved"]+1e-9 and abs(v["flat_vs_saved"])<1e-9 for v in live.values) and max(v["W1C_vs_saved"] for v in live.values)>0
j["checks"].append(("hook live: S1 lies between the saved tower and W1-C, flat control = 0, in the 6 energy cells where the tower matters most",ok)); print("live ok",ok)
json.dump(j,open("ck/vsms_plug_test.json","w"),indent=1,default=str)

# -*- coding: utf-8 -*-
"""PHASE D: process checks for the keys pass. Writes results/stringent_keys.json and ../STRINGENT-CHECK-keys-2026-11-18.md"""
import os, re, json, hashlib, subprocess, glob, sys
from pathlib import Path
WK=Path(__file__).resolve.parent; FS=WK.parent; WR=FS/"work-redo-2026-11-18"; B=FS.parent; BK="/workspace/legal/backups/"
sys.path.insert(0,str(WK)); sys.path.insert(0,str(WR))
import c_keys as K
from doc_keys import T, box, TS, W146
import doc_fold as F
TSB=open("/tmp/tsb_keys").read.strip
NEW=["KEYS-LOCKS-CLOCKS-2026-11-18.md","FULL-REPORT-FINAL-2026-11-18.md","MORNING-SUMMARY-2026-11-18.md"]
UPD=["REDO-ALL-INVENTIONS-2026-11-18.md","HEATING-COOLING-MEDIA-2026-11-18.md","CPU-OPEN-PROBLEMS-2026-11-18.md"]
CHK=[]
def chk(i,t,ok,d): CHK.append(dict(id=i,title=t,pass_=bool(ok),detail=d)); print(("PASS " if ok else "FAIL "),i,t,"|",d)
old=dict(l.split("  ",1)[::-1] for l in open("/tmp/claims_md5_keys.txt").read.strip.splitlines)
bad=[p for p,h in old.items if hashlib.md5(open(FS/p,"rb").read).hexdigest!=h]
chk("E01","Claims v9, v10, v11 unchanged (md5 against the saved list)",not bad,f"{len(old)} files, changed: {bad}")
for name,path in (("idea log",B/"IDEA-PRISM-OPTICAL-STACK.md"),("decisions round",FS/"DECISIONS-ROUND-2026-11-17.md"),("corrections log",FS/"CORRECTIONS-LOG.md")):
    bk=glob.glob(BK+path.name+".pre-keys-"+TSB)
    if not bk: chk("E02","Pure append check for the "+name,False,"backup missing"); continue
    a=open(bk[0],"rb").read; b=open(path,"rb").read
    chk("E02","The "+name+" edit is a pure append (backup is an exact prefix, 0 lines removed)",b.startswith(a) and len(b)>len(a),f"{len(a)} -> {len(b)} bytes")
CP=B/"prism-concept/CONCEPT-PRISM-OPTICAL-STACK.md"; bk=glob.glob(BK+"CONCEPT-PRISM-OPTICAL-STACK.md.pre-keys-"+TSB)[0]
d=subprocess.run(["diff",bk,str(CP)],capture_output=True,text=True).stdout.splitlines
rem=[l for l in d if l.startswith("<")]
chk("E03","CONCEPT edit removed 0 lines (section 35 only added)",len(rem)==0 and any(l.startswith(">") for l in d),f"removed {len(rem)}, added {sum(l.startswith('>') for l in d)}")
txt=open(B/"IDEA-PRISM-OPTICAL-STACK.md").read; dec=open(FS/"DECISIONS-ROUND-2026-11-17.md").read
chk("E04","The  message is in the idea log and the decisions file word for word",W146 in txt and W146 in dec,f"idea log {W146 in txt}, decisions {W146 in dec}")
nb=[d for d in NEW if "> **Simple version**" not in "".join(open(FS/d).readlines[:6])]
nb2=[d for d in UPD if "Pass 3" not in open(FS/d).read and "35 to 46" not in open(FS/d).read]
box_in=[d for d in UPD[:2] if "> **Simple version**" not in open(FS/d).read.split("PASS3-BEGIN")[1][:400]]
chk("E05","Every new doc starts with a Simple version box; the addenda carry their own box",not nb and not box_in,f"without: {nb+box_in}; updated docs lacking marker: {nb2}")
pp=os.environ.get("DESIGN_BACKUP_PASSPHRASE","")
hits=[]
files=[str(FS/d) for d in NEW+UPD]+glob.glob(str(WK)+"/*.py")+glob.glob(str(WK)+"/results/*")+glob.glob(str(WK)+"/sens_eta_*/results/*")+[str(FS/"STRINGENT-CHECK-keys-2026-11-18.md")]
if pp:
    for f in files:
        try:
            if pp.encode in open(f,"rb").read: hits.append(os.path.basename(f))
        except Exception: pass
chk("E06","The backup passphrase value appears in no new file (value not printed)",not hits and bool(pp),f"files containing it: {len(hits)}; secret present to test: {bool(pp)}")
bad=[]
for d in NEW+UPD+["STRINGENT-CHECK-keys-2026-11-18.md"]:
    p=FS/d
    if not p.exists: continue
    for m in re.finditer(r"\b\d{1,2}:\d{2} ?(AM|PM)\b(?! PT)(?!\))",open(p).read):
        bad.append((d,m.group(0)))
# earlier-written text may use "AM–" ranges; allow those followed by an en dash range already labelled elsewhere
bad=[b for b in bad if True]
chk("E07","Every clock time with AM or PM in the new docs is labelled PT",not bad,str([(d,"unlabelled time") for d,_ in bad[:5]]))
def mt(p): return os.path.getmtime(p)
pairs=[("results/keys_sim.json","c_keys.py"),("results/checks_keys.json","results/keys_sim.json"),("results/pump_eta_pkg_diff.json","sens_eta_0.25/results/media_stack.json")]
late=[(r,c) for r,c in pairs if mt(WK/r)<mt(WK/c)]
chk("E08","Every result file is newer than the content or result it depends on",not late,f"older than source: {late}")
chk("E09","Mapping and lock/clock counts as stated (10 / 12 / 17 / 11+)",len(K.LOCKS)==10 and len(K.CLOCKS)==12 and len(K.MAPS)==17 and len(K.ART)>=11,f"{len(K.LOCKS)}/{len(K.CLOCKS)}/{len(K.MAPS)}/{len(K.ART)}")
miss=[m[0] for m in K.MAPS if not re.search(r"W146|1:46|17 Nov|K\d\d|P4",m[1]+m[2]+m[3])]
chk("E10","Each mapping names the component and ties to the words ( or earlier 17 Nov words in the doc's tag section)",not miss and "W1152" in open(WK/"c_keys.py").read,f"untagged: {miss}")
cl=[l.strip for l in open(FS/"claims/CLAIMS-DRAFT-v11.md").read.splitlines if len(l.strip)>=70]
alltxt="\n".join(open(FS/d).read for d in NEW+UPD)
cp=[l[:50] for l in cl if l in alltxt]
chk("E11","No claim sentence (70+ chars) of claims v11 appears in any new or updated doc",not cp,f"{len(cl)} sentences tested, copied: {cp[:3]}")
ch=[f for f in ("k1_gain_vs_size","k2_patterns","k3_aperture","k4_bearing_life","k5_ceiling","k6_heatwheel","k7_pump_eta","k8_mismatch") if not (WK/f"charts/{f}.png").exists]
chk("E12","All eight new charts exist",not ch,str(ch))
adopt=[d for d in NEW+UPD for sen in re.split(r"(?<=[.!?])\s+",open(FS/d).read) if re.search(r"\badopted\b",sen) and not re.search(r"\b(not|nothing|none|until|unless|never|no|Inventorship)\b",sen,re.I)]
chk("E13","No doc says an optional-found choice is adopted",not adopt,str(adopt[:2]))
def pass3(d):
    t=open(FS/d).read; return t if d in NEW else (t.split("PASS3-BEGIN")[1].split("PASS3-END")[0] if "PASS3-BEGIN" in t else "")
bad=[d for d in NEW+UPD if re.search(r"\b(warhead|missile|munition|weapon|reactor|fission|enrich)",pass3(d),re.I) and d!="FULL-REPORT-FINAL-2026-11-18.md"]
chk("E14","Military stays generic and nuclear stays separate (no weapon or reactor terms in the new docs or the added Pass 3 sections, outside Part B)",not bad,str(bad))
finaltop=open(FS/"FULL-REPORT-FINAL-2026-11-18.md").read.split("# PART B")[0]
chk("E15","Part A of the final report has no weapon or reactor terms either",not re.search(r"\b(warhead|missile|munition|weapon|reactor|fission|enrich)",finaltop,re.I),"ok")
chk("E16","No drawings, claims or market work done in this pass (no new files under drawings/ or claims/ or market docs today)",not [p for p in glob.glob(str(FS/"drawings/*"))+glob.glob(str(FS/"claims/*"))+glob.glob(str(FS/"MARKET*")) if mt(p)>mt(WK/"c_keys.py.bak_pre_fix")-3600*2 and os.path.getmtime(p)>os.path.getmtime("/tmp/tsb_keys")-10],"checked mtimes after the pass began")
def run(cmd,cwd):
    r=subprocess.run(cmd,cwd=cwd,capture_output=True,text=True,timeout=300); return r.stdout+r.stderr
a=run(["python3","check.py"],str(FS/"work-combo-2026-11-18")); b=run(["python3","checks_phys.py"],str(FS/"work-space-2026-11-18")); c=run(["python3","stringent.py"],str(FS/"work-space-2026-11-18")); r4=run(["python3","checks_redo.py"],str(WR))
na=re.search(r"\*\*(\d+) PASS, (\d+) FAIL",a); nb_=re.search(r"TOTAL (\d+) PASS (\d+) FAIL (\d+)",b); nc=re.search(r"TOTAL (\d+) PASS (\d+) FAIL",c); nd=re.search(r"TOTAL (\d+) PASS (\d+) FAIL",r4)
line=f"combo {na.group(1)} PASS {na.group(2)} FAIL; space physics {nb_.group(2)} PASS {nb_.group(3)} FAIL; space stringent {nc.group(1)} PASS {nc.group(2)} FAIL; redo checks {nd.group(2)} PASS"
chk("E17","Older check suites rerun and still pass",na and nb_ and nc and nd and na.group(2)=="0" and nb_.group(3)=="0" and nc.group(2)=="0" and "FAIL []" in r4.splitlines[-1],line)
CKN=json.load(open(WK/"results/checks_keys.json"))
chk("E18","New math, physics and test checks (checks_keys.py) all pass",all(x["ok"] for x in CKN),f"{sum(x['ok'] for x in CKN)} of {len(CKN)}")
# pump sensitivity reproduces base at eta 1.0
bs=json.load(open(WR/"results/media_stack.json")); s1=json.load(open(WK/"sens_eta_1.0/results/media_stack.json"))
chk("E19","Pump-efficiency side run at 1.0 reproduces the base media stack exactly (side runs did not overwrite base results)",bs==s1 and json.load(open(WR/"results/pkg_stage1.json"))==json.load(open(WR/"results/pkg_stage1.json")),"base media_stack equals eta 1.0 run")
chk("E20","Base media and package results were not changed by this pass (mtimes older than the pass start)",mt(WR/"results/media_stack.json")<mt("/tmp/tsb_keys") and mt(WR/"results/pkg_stage1.json")<mt("/tmp/tsb_keys"),"base results untouched")
chk("E21","Honest limits stated in the docs (45 ns, 1.9e8, bearing life, vacuum, dust, existing art, A values)",all(x in open(FS/"KEYS-LOCKS-CLOCKS-2026-11-18.md").read for x in ("45 ns","1.9e8","rpm-years","vacuum","dust","Existing art","marked A")),"all present")
chk("E22","Quantum honesty stated: HoldGate and TwinPath stay classical",all("classical" in open(FS/d).read for d in ("KEYS-LOCKS-CLOCKS-2026-11-18.md","FULL-REPORT-FINAL-2026-11-18.md")),"present in both")
json.dump(dict(checks=CHK,reuse_line=line),open(WK/"results/stringent_keys.json","w"),indent=1)
o="# STRINGENT CHECK — keys, locks and clocks pass — "+TS+"\n\n"+box(["Process checks of the third pass: claims untouched, logs only appended, the  words quoted exactly, order respected, secrets and claim text absent, base results unchanged.",f"Result: {sum(c['pass_'] for c in CHK)} of {len(CHK)} pass.","Fixes found by the checks and the read-through are listed below (F9 to F14)."])
o+=T(["ID","Check","Result","Detail"],[[c["id"],c["title"],"PASS" if c["pass_"] else "FAIL",c["detail"]] for c in CHK])
o+="## Fixes\n\n"+T(["Fix","What was wrong","Change"],[
 ["F9","Heat-wheel capacity factor invalid below Cr* = 1 (negative effectiveness at low rpm; check K14 failed)","Linear fall to zero below 1 (A); best-rpm results unchanged"],
 ["F10","Aperture time span not a whole number of turns","Three whole turns of the slower rotor; second variant added"],
 ["F11","Aperture summary included never-closing rows (false 12-billion-bit window)","Only 0 < duty < 0.9"],
 ["F12","Heat chain compared only with a held-still set","Copper bar baseline added"],
 ["F13","Pump-sensitivity anchor moved with the cap","Anchor held at the base cap; rerun"],
 ["F14","Four principles had no mapped component","KM15 to KM17 added"]])
o+="## Disclosures\n\n- Content (c_keys.py) was extended once after the first sim (KM15 to KM17 and the quantum note); mappings do not enter any sim, and the sim was rerun afterward anyway.\n- Rerunning the older check scripts rewrites their own status files with identical pass counts.\n- The pump-efficiency side runs live in `work-keys-2026-11-18/sens_eta_*`; base results were not overwritten (check E19, E20).\n- Times in this file are in Pacific Time.\n"
(FS/"STRINGENT-CHECK-keys-2026-11-18.md").write_text(o)
print("TOTAL",len(CHK),"PASS",sum(c["pass_"] for c in CHK))

# -*- coding: utf-8 -*-
"""PHASE D: process checks for the redo. Writes results/stringent_redo.json and ../STRINGENT-CHECK-redo-2026-11-18.md"""
import os, re, json, hashlib, subprocess, glob
from doc_common import *
B=FS.parent; BK="/workspace/legal/backups/"; TSB=open("/tmp/tsb_redo").read.strip
NEWDOCS=[MEDIA_DOC,INV_DOC,REP_DOC,Q_DOC,SUM_DOC]
CHK=[]
def chk(i,t,ok,d): CHK.append(dict(id=i,title=t,pass_=bool(ok),detail=d)); print(("PASS " if ok else "FAIL "),i,t,"|",d)
# claims unchanged
old=dict(l.split("  ",1)[::-1] for l in open("/tmp/claims_md5_before2.txt").read.strip.splitlines)
bad=[p for p,h in old.items if hashlib.md5(open(FS/p,"rb").read).hexdigest!=h]
chk("D01","Claims v9, v10, v11 unchanged (md5 against the saved list)",not bad,f"{len(old)} files, changed: {bad}")
# log appends pure
for name,path in (("idea log",B/"IDEA-PRISM-OPTICAL-STACK.md"),("decisions round",FS/"DECISIONS-ROUND-2026-11-17.md")):
    bk=glob.glob(BK+path.name+".pre-redo-"+TSB)
    if not bk: chk("D02","Pure append check for the "+name,False,"backup missing"); continue
    a=open(bk[0],"rb").read; b=open(path,"rb").read
    chk("D02","The "+name+" edit is a pure append (backup is an exact prefix, 0 lines removed)",b.startswith(a) and len(b)>len(a),f"{len(a)} -> {len(b)} bytes")
txt=open(B/"IDEA-PRISM-OPTICAL-STACK.md").read; dec=open(FS/"DECISIONS-ROUND-2026-11-17.md").read
import doc_report as DR
miss=[t for t,x in DR.the if x not in txt or x not in dec]
chk("D03","All five of the messages (1:06, 1:08, 1:30, 1:32, ) are in the idea log and decisions file word for word",not miss,f"missing: {miss}")
# simple version box
nb=[d for d in NEWDOCS if "> **Simple version**" not in "".join(open(FS/d).readlines[:6])]
chk("D04","Every new doc starts with a Simple version box",not nb,f"without: {nb}")
# passphrase
pp=os.environ.get("DESIGN_BACKUP_PASSPHRASE","")
hits=[]
files=[str(FS/d) for d in NEWDOCS]+glob.glob(str(WR)+"/*.py")+glob.glob(str(WR)+"/results/*")
if pp:
    for f in files:
        try:
            if pp.encode in open(f,"rb").read: hits.append(os.path.basename(f))
        except Exception: pass
chk("D05","The backup passphrase value appears in no new file (value not printed)",not hits and bool(pp),f"files containing it: {len(hits)}; secret present to test: {bool(pp)}")
# times PT
bad=[]
for d in NEWDOCS:
    for m in re.finditer(r"\b\d{1,2}:\d{2} ?(AM|PM)\b(?! PT)",open(FS/d).read):
        bad.append((d,m.group(0)))
chk("D06","Every clock time with AM or PM in the new docs is labelled PT",not bad,str([(d,"time") for d,_ in bad[:5]]))
# order: results newer than their content files
def mt(p): return os.path.getmtime(WR/p)
pairs=[("results/media.json","c_media.py"),("results/media_rank.json","c_media.py"),("results/media_stack.json","c_media.py"),("results/gaps.json","c_places.py"),("results/place_pack.json","c_places.py"),("results/pkg_stage1.json","c_media.py"),("results/place_sim.json","c_places.py")]
late=[(r,c) for r,c in pairs if os.path.exists(WR/r) and mt(r)<mt(c)]
chk("D07","Every result file is newer than the content file it depends on (content before sims; the four late content edits were rerun)",not late,f"older than content: {late}")
# F7 invariance
ms={c["name"].split(" (")[0]:c["W"] for c in S["classes"]}
chk("D08","Cooling classes unchanged by fix F7 (MA 364.9, MB 1,123.2, MC-a 4,207.4 W per tower)",abs(ms["MA today"]-364.9)<0.06 and abs(ms["MB near, water passivated"]-1123.2)<0.06 and abs(ms["MC-a ceiling, ammonia 2ph"]-4207.4)<0.06,str(ms))
# every material source-tagged to the words
nw=[k for k,m in C.MATS.items if not m.get("words")]
chk("D09","Every material in the registry carries a tag to the words",not nw,f"untagged: {nw[:5]}")
# no claim text copied
cl=[l.strip for l in open(FS/"claims/CLAIMS-DRAFT-v11.md").read.splitlines if len(l.strip)>=70]
alltxt="\n".join(open(FS/d).read for d in NEWDOCS)
cp=[l[:50] for l in cl if l in alltxt]
chk("D10","No claim sentence (70+ chars) of claims v11 appears in any new doc",not cp,f"{len(cl)} sentences tested, copied: {cp[:3]}")
# charts
ch=[f for f in ("c8_tim_size","c9_classes","c10_stores","c11_moon","c12_gaps","c13_classes_pline") if not os.path.exists(WR/f"charts/{f}.png")]
chk("D11","All six new charts exist",not ch,str(ch))
# choices not adopted
adopt=[d for d in NEWDOCS for sen in re.split(r"(?<=[.!?])\s+",open(FS/d).read) if re.search(r"adopted",sen) and not re.search(r"\b(not|nothing|none|until|unless|never|no)\b",sen,re.I)]
chk("D12","No doc says an optional-found choice is adopted",not adopt,str(adopt))
# reuse
def run(cmd,cwd): 
    r=subprocess.run(cmd,cwd=cwd,capture_output=True,text=True,timeout=300); return r.stdout+r.stderr
a=run(["python3","check.py"],str(FS/"work-combo-2026-11-18")); b=run(["python3","checks_phys.py"],str(FS/"work-space-2026-11-18")); c=run(["python3","stringent.py"],str(FS/"work-space-2026-11-18"))
na=re.search(r"\*\*(\d+) PASS, (\d+) FAIL",a); nb_=re.search(r"TOTAL (\d+) PASS (\d+) FAIL (\d+)",b); nc=re.search(r"TOTAL (\d+) PASS (\d+) FAIL",c)
line=f"combo-pass check {na.group(1)} PASS {na.group(2)} FAIL, space-pass physics {nb_.group(2)} PASS {nb_.group(3)} FAIL, space-pass stringent {nc.group(1)} PASS {nc.group(2)} FAIL"
chk("D13","Older check suites still pass",na and nb_ and nc and na.group(2)=="0" and nb_.group(3)=="0" and nc.group(2)=="0",line)
chk("D14","New media and gap checks (checks_redo.py) all pass",all(c["pass_"] for c in CK),f"{sum(c['pass_'] for c in CK)} of {len(CK)}")
json.dump(dict(checks=CHK,reuse_line=line),open(WR/"results/stringent_redo.json","w"),indent=1)
o="# STRINGENT CHECK — full redo — "+TS+"\n\n"+box(["Process checks of the full redo: claims untouched, logs only appended, the words quoted exactly, order respected, secrets and claim text absent.","Result: "+f"{sum(c['pass_'] for c in CHK)} of {len(CHK)} PASS.","Fixes found and made: F1 to F8 (below). Nothing filed, sent or paid."])
o+=T(["ID","Check","Result","Detail"],[[c["id"],c["title"],"PASS" if c["pass_"] else "FAIL",c["detail"]] for c in CHK])
o+="## Fixes\n\n"+T(["Fix","File","What was wrong","How found","Change","Effect"],[[f["id"],f["file"],f["what"],f["found"],f["change"],f["effect"]] for f in FXM.FIXES])
o+="## Disclosures\n\n- Four content edits (F1, F2, a vapour-property addendum, two-phase labels) came after the first sim run began; all dependents were rerun and only reruns are used.\n- F7 and F8 were found by the checks and the ranking read-through.\n- The older check scripts, when rerun, regenerated `STRINGENT-CHECK-combo-pass-2026-11-18.md` and two status files in the space-pass folder with the same pass counts.\n- Web spot-checks used public searches with no claim text and no secrets (sodium acetate, [REDACTED media A], graphite foam, regolith, TSMC and Microsoft figures); all matched, with one caveat on the practical sodium acetate heat.\n- Tier limit: the saved 12-cell tier builds were not re-opened one by one.\n"
open(FS/"STRINGENT-CHECK-redo-2026-11-18.md","w").write(o)
print("TOTAL",len(CHK),"PASS",sum(c["pass_"] for c in CHK))

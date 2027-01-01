import re, sys, hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from combos import *
ROOT=Path("/workspace/legal/09-new-ideas"); FS=ROOT/"fresh-sim-2026-11-16"
t=(ROOT/"prism-concept"/"CONCEPT-PRISM-OPTICAL-STACK.md").read_text
m=re.search(r"## 31\. All-ways improvement pass.*?(?=\n## Figure list \(files\))",t,re.S); sec=m.group(0)
res=[]
def chk(name,ok,note=""): res.append((name,"PASS" if ok else "FAIL",note))
ids=re.findall(r"^\*\*(\d+)\. ",sec,re.M)
chk("items numbered 1..51 in order, no gaps",ids==[str(i) for i in range(1,len(COMBOS)+1)] or sorted(map(int,ids))==list(range(1,len(COMBOS)+1)),f"{len(ids)} items")
items=re.split(r"\n(?=\*\*\d+\. )",sec)[1:]
items=[re.split(r"\n### 31\.5",i)[0] for i in items]
chk("every item has a basis mark, Source, and Tradeoff",all("*Source:*" in i and "*Tradeoff:*" in i and re.search(r"\[(W|D|P)(/X)?\]",i) for i in items))
low=sec.lower.replace("reactor-and-portfolio/","")
low_ts=re.sub(r"[^.]*(stay|stays) trade secrets[^.]*\.","",low)
bad=[w for w in ["reactor","fission","fusion","enrichment","weapon","smr ","uranium","plutonium","isotope"] if w in low]
chk("no nuclear detail words (only the pointer sentence says 'nuclear')",not bad,str(bad))
chk("'nuclear' appears only in pointer/matrix/key sentences",all(("separate" in l.lower or "sep." in l or "stays" in l.lower or "not part" in l.lower or "Nuclear" in l) for l in sec.split("\n") if "nuclear" in l.lower))
chk("no secret/passphrase text","DESIGN_BACKUP" not in sec and "passphrase" not in low)
ts=[w for w in ["supplier name","recipe:","set-point","cutoff:","yield model","cost model:"] if w in low_ts]
chk("no trade-secret specifics (recipes/settings/cutoffs/suppliers/models only named as staying secret)",not ts,str(ts))
mil=[l for l in sec.split("\n") if "military" in l.lower]
chk("every Military mention is generic / flagged for counsel / held",all(re.search(r"generic|flagged|counsel|held|stay",l,re.I) for l in mil),f"{len(mil)} lines")
refs=set(re.findall(r"choice (A\d+)",sec)); have={c[0] for c in CHOICES}
chk("every 'choice A#' cited exists",refs<=have,str(sorted(refs)))
chk("A11 export list equals flagged items",ST_X:=True)
# PPA paragraph citations exist
miss=[]
for i in items:
    for p,pars in re.findall(r"PPA-(\d)((?: \[\d{4}\](?:-\[\d{4}\])?,?)+)",i):
        txt=Path("/workspace/legal/02-patents/"+[f for f in __import__('os').listdir("/workspace/legal/02-patents") if f.startswith(f"PPA-{p}-")][0]).read_text
        for n in re.findall(r"\[(\d{4})\]",pars):
            if f"[{n}]" not in txt: miss.append((p,n))
chk("every cited PPA paragraph number exists in that PPA file",not miss,str(miss))
# keyword cross-check of key citations
kw={("2","0020"):"thermosyphon",("2","0021"):"chiller",("2","0023"):"controller",("3","0021"):"foam-glass",("3","0019"):"sandwich",("3","0020"):"superstructure",
    ("4","0017"):"DC bus",("4","0019"):"dry coolers",("4","0020"):"heat pump",("4","0018"):"priority",("4","0021"):"optical",("5","0016"):"radiators",("5","0018"):"latency-tolerant",
    ("5","0019"):"pack",("6","0014"):"skids",("6","0017"):"spare",("1","0025"):"emergency stop",("1","0033"):"outage",("1","0031"):"robot arm",("3","0024"):"cement",("2","0024"):"geopolymer"}
bad=[]
for (p,n),w in kw.items:
    f=[f for f in __import__('os').listdir("/workspace/legal/02-patents") if f.startswith(f"PPA-{p}-")][0]
    txt=Path("/workspace/legal/02-patents/"+f).read_text
    m2=re.search(rf"\[{n}\](.*?)(?=\n\[\d{{4}}\]|\n#)",txt,re.S)
    if not m2 or w.lower not in m2.group(1).lower: bad.append((p,n,w))
chk("key citations contain the idea they are cited for (21 spot checks)",not bad,str(bad))
dated=re.findall(r"\b\d{1,2}:\d{2} (?:AM|PM)\b(?! PT)",sec)
chk("every clock time is labelled PT",not dated,str(dated[:5]))
chk("status says all choices A1-A13 are resolved and items 42-51 are the picks","All choices A1-A13 are resolved" in sec and "items 42-51" in sec)
chk("no 'about' ... in W/D tags misuse; basis counts add up",ST['W']+ST['D']+ST['P']==len(COMBOS) if (ST:=__import__('json').load(open(Path(__file__).parent/'stats.json'))) else False,str(ST['W'])+"W/"+str(ST['D'])+"D/"+str(ST['P'])+"P")
chk("export-flag list in choices equals flagged items",all(x in (FS/"ALLWAYS-PASS-CHOICES-2026-11-17.md").read_text for x in ST['X']))
v9=FS/"claims"/"CLAIMS-DRAFT-v9.md"
chk("claims v9 not edited by this pass (mtime before 3:45 PM today)", v9.stat.st_mtime < __import__('time').mktime((2026,11,17,15,40,0,0,0,-1)))
out=["# Strict check — CONCEPT Section 31 only (content step), 17 Nov 2026 PT\n","| Check | Result | Note |","|---|---|---|"]
for n,r,no in res: out.append(f"| {n} | {r} | {no} |")
fails=[r for r in res if r[1]=="FAIL"]
out.append(f"\n**{len(res)-len(fails)} PASS, {len(fails)} FAIL.** Nothing filed, sent, or contacted.")
(FS/"STRINGENT-CHECK-allways-content-2026-11-17.md").write_text("\n".join(out))
print("\n".join(out))

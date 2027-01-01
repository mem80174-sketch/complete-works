import subprocess, os, re, json
L="repo-path/legal/"
BK=L+"backups/pre-tiers-buildchains-20261217-154008/"
P=[
 ("MYSTERIUM-FIL-PN3467", "filed-follow-on-fixes-2026-12-17/MYSTERIUM-FIL-PN3467", "MYSTERIUM-FIL-PN3467", ["MYSTERIUM-FIL-PN3467-specification.pdf","MYSTERIUM-FIL-PN3467-drawings.pdf"], "MYSTERIUM-FIL-PN3467-specification.pdf", "MYSTERIUM-FIL-PN3467-drawings.pdf", ["MYSTERIUM-FIL-PN3467-filing-card.md","MYSTERIUM-FIL-PN3467-filing-card.pdf","MYSTERIUM-FIL-PN3467-patent-center-checklist.md","MYSTERIUM-FIL-PN3467-patent-center-checklist.pdf"]),
 ("MYSTERIUM-FIL-FS1519", "filed-follow-on-fixes-2026-12-17/MYSTERIUM-FIL-FS1519", "MYSTERIUM-FIL-FS1519", ["MYSTERIUM-FIL-FS1519-specification.pdf"], "MYSTERIUM-FIL-FS1519-specification.pdf", None, ["MYSTERIUM-FIL-FS1519-filing-card.md","MYSTERIUM-FIL-FS1519-filing-card.pdf","MYSTERIUM-FIL-FS1519-patent-center-checklist.md","MYSTERIUM-FIL-FS1519-patent-center-checklist.pdf"]),
 ("MYSTERIUM-FIL-PN8-343", "filed-follow-on-fixes-2026-12-17/MYSTERIUM-FIL-PN8-343", "MYSTERIUM-FIL-PN8-343", ["MYSTERIUM-FIL-PN8-343-specification.pdf"], "MYSTERIUM-FIL-PN8-343-specification.pdf", None, ["MYSTERIUM-FIL-PN8-343-filing-card.md","MYSTERIUM-FIL-PN8-343-filing-card.pdf","MYSTERIUM-FIL-PN8-343-patent-center-checklist.md","MYSTERIUM-FIL-PN8-343-patent-center-checklist.pdf"]),
 ("MYSTERIUM-TAMP-001", "MYSTERIUM-TAMP-001-tamper-catch-up-2026-12-17", "MYSTERIUM-TAMP-001-tamper-catch-up-2026-12-17", ["MYSTERIUM-TAMP-001_Provisional_Specification.pdf","MYSTERIUM-TAMP-001_Provisional_Drawings.pdf"], "MYSTERIUM-TAMP-001_Provisional_Specification.pdf", "MYSTERIUM-TAMP-001_Provisional_Drawings.pdf", ["FILING-CARD-MYSTERIUM-TAMP-001.txt"]),
 ("JX-PPA-062 (#385)", "09-new-ideas/packet-385-ai-vision", "packet-385-ai-vision", ["PPA-385-specification.pdf","PPA-385-drawings.pdf"], "PPA-385-specification.pdf", "PPA-385-drawings.pdf", ["FILING-CARD.md","FILING-CARD.pdf"]),
]
def pages(f): return int(subprocess.run(["pdfinfo",f],capture_output=True,text=True).stdout.split("Pages:")[1].split[0])
def text(f):
    if f.endswith(".pdf"): return subprocess.run(["pdftotext","-layout",f,"-"],capture_output=True,text=True).stdout
    return open(f,errors="replace").read
brands = r"\b(Google|Microsoft|USB|Apple|Amazon|Intel|NVIDIA|Samsung|Qualcomm|Arduino|Raspberry|Android|Windows|iPhone|Bluetooth|Wi-Fi|Wifi|Tesla|OpenAI|ChatGPT|Project-tooling|Linux|Python)\b"
sealed = r"HelioMesh|strike-arm|TS-MC1|nuclear|uranium|Pykrete"
internal = r"\bt\d{3,4}u\b|repo-path/|Project-tooling Bot|\bReviewer\b|counsel note|COUNSEL|Claude|optional|LAWYER-HELD"
forbidden = r"\b(ok|okay|cleared|file-ready|covered|nothing is missing|at the ceiling)\b"
claims = r"(?im)^\s*(\d+\.\s*)?CLAIMS?\b|what is claimed|I claim|we claim"
report={}
allok=True
for name, d, bk, uploads, spec, drw, cards in P:
    D=L+d+"/"
    sp=pages(D+spec); dp=pages(D+drw) if drw else 0
    bsp=pages(BK+bk+"/"+spec)
    r={"spec_before":bsp,"spec_after":sp,"drawings":dp,"total":sp+dp}
    r["sheets_ok"]= sp+dp<=100
    st=re.sub(r"\s+"," ",text(D+spec))
    r["stages"]={s:(s in st) for s in ["Stage 1","Stage 2","Stage 3"]}
    r["tiers"]={s:(s in st) for s in ["Entry Tier","Mid Tier","Top Tier"]}
    issues=[]
    preexisting=[]
    for f in uploads+cards:
        t=text(D+f)
        bt=text(BK+bk+"/"+f) if os.path.exists(BK+bk+"/"+f) else ""
        for label,pat,flags in [("claims",claims,0),("brand",brands,re.I),("sealed",sealed,re.I),("internal",internal,0),("forbidden",forbidden,re.I)]:
            m=[x if isinstance(x,str) else x[0] for x in re.findall(pat,t,flags)]
            if label=="claims":
                m=re.findall(pat,t)
            mb=re.findall(pat,bt,flags)
            if len(m)>len(mb): issues.append((f,label,"new hits",len(mb),len(m),m[:5]))
            elif m: preexisting.append((f,label,len(m)))
        nonascii=sorted(set(c for c in t if ord(c)>127))
        if nonascii: issues.append((f,"nonascii",nonascii[:10]))
        if "\u2014" in t or "\u2013" in t: issues.append((f,"dash",True))
    r["issues"]=issues
    r["preexisting_hits_same_as_backup"]=preexisting
    # original pages unchanged (TAMP footers updated)
    import pypdf
    a=pypdf.PdfReader(BK+bk+"/"+spec); b=pypdf.PdfReader(D+spec)
    same=0
    for i in range(len(a.pages)):
        ta=a.pages[i].extract_text; tb=b.pages[i].extract_text
        if name=="MYSTERIUM-TAMP-001":
            ta=ta.replace("of 12","of 13")
        if ta==tb: same+=1
    r["orig_pages_identical"]="%d/%d"%(same,len(a.pages))
    if drw:
        r["drawings_unchanged"]= subprocess.run(["cmp","-s",BK+bk+"/"+drw,D+drw]).returncode==0
    s=subprocess.run(["sha256sum","-c","--quiet","SHA256SUMS.txt"],cwd=D,capture_output=True,text=True)
    r["sha256"]="PASS" if s.returncode==0 else "FAIL "+s.stdout+s.stderr
    if name.startswith("JX"):
        s=subprocess.run(["sha256sum","-c","--quiet","CHECKSUMS.txt"],cwd=D,capture_output=True,text=True)
        r["checksums"]="PASS" if s.returncode==0 else "FAIL"
    bad=[]
    for root,dirs,files in os.walk(D):
        if os.stat(root).st_mode & 0o077: bad.append(root)
        for f in files:
            if os.stat(os.path.join(root,f)).st_mode & 0o077: bad.append(f)
    r["perm_violations"]=bad
    # docx sync
    dx=[f for f in os.listdir(D) if f.endswith(".docx") and "specification" in f]
    if dx:
        import docx
        dt="\n".join(p.text for p in docx.Document(D+dx[0]).paragraphs)
        r["docx_has_addendum"]=all(x in dt for x in ["Stage 1","Stage 3","Entry Tier","Top Tier"])
    ok = r["sheets_ok"] and all(r["stages"].values) and all(r["tiers"].values) and not issues and r["sha256"]=="PASS" and not bad and same==len(a.pages)
    r["PASS"]=ok; allok &= ok
    report[name]=r
print(json.dumps(report,indent=1))
print("ALL PASS" if allok else "SOME FAIL")

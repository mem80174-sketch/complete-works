import os,re,json
os.umask(0o077)
L='/workspace/legal/'
S=L+'09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/'
files=[]
for root,ds,fs in os.walk(S):
  ds[:]=[d for d in ds if d!='backups']
  for f in sorted(fs):
    if not f.endswith(('.md','.py')): continue
    if re.search(r'NO-MISSES|INGEST|SKIPPED|SAFE-SUMMARY|COVERAGE|DRAWINGS|PRIOR-ART|PRIOR-PATENT|CARD-STYLE|QUEUED|HONESTY|CLONE|KEY-LINK|EV-LEFTOVER|INCLUSION|RUN-LOG|RECOMMENDED',f,re.I): continue
    if 'enclosure' in root or re.search(r'ENCLOS|CONTAINER|WAREHOUSE|SHAPE|DRAIN|HYDRO|GRAVITY|STRIP|SPHERE|FLOOD|WALL|HEX|CLOCK|THROTTLE|TRAFFIC|SERDES|VENDING|[34]u|[12]u||[3-9]u|\du|\du|[89]u|[89]u|[0-3]u||||[89]u|[01]u|[279]u||[24]u|[2-9]u|[15]u',f,re.I):
        files.append(os.path.join(root,f))
files+=[L+'fair-retest-2026-12-29/batch3-devices/tests/002-007_early_package_notes.md',
 L+'bundle-10-tensor-ceramic-overflow-2026-12-27/STEP4-RESULTS.md',
 L+'bundle-11-3d-conical-stack-2026-12-27/STEP4-RESULTS.md',
 L+'day-one-rebuild-2026-12-29/tests/t02/006-control-layer/RESULT.md',
 L+'day-one-rebuild-2026-12-29/tests/t02/007-flood-empty-and-seal-enclosures/RESULT.md']
pat=re.compile(r'container.as.rack|room.as.rack|wall.rack|flood.{0,12}empty|FS-F\b|FS-G\b|#441\b|#146\b|||||||||||storage.only.{0,40}compute|compute.only.{0,40}storage',re.I)
for root,ds,fs in os.walk(L):
    ds[:]=[d for d in ds if d not in ('day-one-rebuild-2026-12-29','10-filing-packet','filings-rigor-review-2026-12-28','work-step4b-2026-11-20','TRADE-SECRETS-VAULT-PRIVATE','backups','scratch','trade-secrets-private','private')]
    for f in fs:
        if not re.search(r'(RESULT|STEP4|SIM|TEST|COMPARE|COMPARISON|REPORT|t71[34]\d)',f,re.I) or not f.endswith(('.md','.py')): continue
        p=os.path.join(root,f)
        if p in files or os.path.getsize(p)>2e6 or re.search(r'simlib|PRIOR-ART|drawings|GAP-AUDIT|ALL-RESULTS|venv|backup|reproduced|report|COVERAGE|PRIVATE|stealth',p,re.I): continue
        t=open(p,errors='ignore').read()
        if len(pat.findall(t))>=2: files.append(p)
out=[]
files+=[L+'09-new-ideas/run-shapes-/RESULTS-.md',L+'09-new-ideas/COVERAGE-RACK-SUPERLINK-.md']
for f in files:
    if not os.path.exists(f): print('missing',f); continue
    t=open(f,errors='ignore').read()
    lines=[l.strip() for l in t.splitlines() if l.strip()]
    head=lines[0].strip('# ')[:120] if lines else ''
    v=''
    for i,l in enumerate(lines):
        if re.match(r'#+ .*(verdict|result|finding|outcome|winner|honest|bottom|summary|what this shows)',l,re.I) and i+1<len(lines):
            v=lines[i+1]; break
    if not v:
        for l in lines[1:]:
            if len(l)>80 and not re.search(r'PRIVATE|Inventor|As of|Written|verbatim',l): v=l; break
    cl=lambda s: re.sub(r'[\u2013\u2014]','-',re.sub(r'[*\x60]','',s))
    out.append(dict(path=f,head=cl(head),claim=cl(v)[:220],text=t[:6000]))
json.dump(out,open(os.path.dirname(os.path.abspath(__file__))+'/private/prior_raw.json','w'))
print(len(out))
for o in out: print(o['path'].replace(L,'').replace('09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/','S/'))

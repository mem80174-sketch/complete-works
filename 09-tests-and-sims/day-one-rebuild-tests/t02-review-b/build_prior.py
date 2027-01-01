import os,re,glob,json
L='/workspace/legal/'
S=L+'09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/'
files=[]
for f in sorted(os.listdir(S)):
    if not f.endswith('.md'): continue
    if re.search(r'NO-MISSES|INGEST|SKIPPED|SAFE-SUMMARY|COVERAGE|DRAWINGS|PRIOR-ART|PRIOR-PATENT|CARD-STYLE|QUEUED|HONESTY|CLONE|KEY-LINK|EV-LEFTOVER|INCLUSION|RUN-LOG|RECOMMENDED',f): continue
    m=re.search(r'T(\d{4})U',f)
    if not m: continue
    n=int(m.group(1))
    if 1900<=n<=2400 and re.search(r'STORE|RACK|CONTAINER|HEX|WALL|SUPER|SEMI|PLACEMENT|JAM|RECYCL|FEED|BUFFER|ENCAS|ENDPOINT|IONIZ|CORE|FRAME|HEAT|LOSS|GRAVITY|WAREHOUSE|CAPACITY|MAGNET|LEVIT|POWER|CONVERT|DOOR',f):
        files.append(S+f)
files+=[S+'s4b__store_placement_loss_map.py',S+'s4b_sims_.py',S+'s4b__placement_section_solid.py',S+'s4b__wallfeed_hextile_storeadj.py',
 L+'fair-retest-2026-12-29/batch3-devices/tests/002-007_early_package_notes.md',
 L+'09-new-ideas/run-adopt8-full-/RESULTS-.md',
 L+'bundle-10-tensor-ceramic-overflow-2026-12-27/STEP4-RESULTS.md',
 L+'bundle-11-3d-conical-stack-2026-12-27/STEP4-RESULTS.md',
 L+'bundle-11-3d-conical-stack-2026-12-27/STEP4-XHUB-HYBRIDS-ADDENDUM.md',
 L+'day-one-rebuild-2026-12-29/tests/t02/004-rack-edge-storage/RESULT.md',
 L+'day-one-rebuild-2026-12-29/tests/t02/005-material-regions-and-rack-frame/RESULT.md']
pat=re.compile(r'rack.edge|edge.length store|functional (rack )?frame|material regions|FS-D\b|FS-E\b|#439|#440|||||',re.I)
for root,ds,fs in os.walk(L):
    ds[:]=[d for d in ds if d not in ('day-one-rebuild-2026-12-29','10-filing-packet','filings-rigor-review-2026-12-28','work-step4b-2026-11-20','TRADE-SECRETS-VAULT-PRIVATE','backups','scratch','trade-secrets-private','private')]
    for f in fs:
        if not re.search(r'(RESULT|STEP4|SIM|TEST|COMPARE|COMPARISON|REPORT|supermicro||)',f,re.I) or not f.endswith(('.md','.py')): continue
        p=os.path.join(root,f)
        if p in files or os.path.getsize(p)>2e6 or re.search(r'simlib|report|PRIOR-ART|drawings|GAP-AUDIT|pick5|ALL-RESULTS|batch1',p): continue
        t=open(p,errors='ignore').read()
        if len(pat.findall(t))>=2: files.append(p)
out=[]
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
    out.append(dict(path=f,head=cl(head),claim=cl(v)[:220],text=t[:5000]))
json.dump(out,open(os.path.dirname(os.path.abspath(__file__))+'/private/prior_raw.json','w'))
print(len(out))
for o in out: print(o['path'].replace(L,''))

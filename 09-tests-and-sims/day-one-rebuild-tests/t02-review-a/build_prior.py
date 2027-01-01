import os,re,glob,csv,json
L='/workspace/legal/'
S=L+'09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/'
P=L+'09-new-ideas/fresh-sim-2026-11-16/work/prism-concept/'
files=[]
files+= [P+f for f in ['CONCEPT-PRISM-OPTICAL-STACK.md','CHECK-2026-11-16.md','ceiling-v4/CEILING-v4.md','gpu-v5/GPU-v5.md','base-v6/BASE-v6.md','prism_heatreuse.py','prism_lineup.py','prism_materials.py','prism_placement.py']]
files+= sorted(glob.glob(P+'SECTION23_*.md'))
for f in sorted(os.listdir(S)):
    if not f.endswith('.md'): continue
    if re.search(r'NO-MISSES|INGEST|SKIPPED|SAFE-SUMMARY|COVERAGE|DRAWINGS|PRIOR-ART|PRIOR-PATENT|CARD-STYLE|QUEUED|HONESTY|SYL-|CLONE|KEY-LINK|EV-LEFTOVER|INCLUSION|RUN-LOG|RECOMMENDED',f): continue
    m=re.search(r'T(\d{4})U',f)
    if not m: continue
    n=int(m.group(1))
    if 1860<=n<=2750: files.append(S+f)
files+=[L+'09-new-ideas/run-hybrid-fsa-/RESULTS-.md',L+'09-new-ideas/run-adopt8-full-/RESULTS-.md',
 L+'09-new-ideas/full-run-/step4/crystal-hyperlink-/REVERSE-STACKCUP-.json',
 L+'09-new-ideas/full-run-/step4/newk_.py',
 L+'fair-retest-2026-12-29/batch1-devices/14-twinpath/twinpath.py',
 L+'fair-retest-2026-12-29/batch1-reviewed/14-twinpath/tp2.py',
 L+'fair-retest-2026-12-29/batch3-devices/tests/002-007_early_package_notes.md',
 L+'bundle-10-tensor-ceramic-overflow-2026-12-27/STEP4-RESULTS.md',
 L+'bundle-11-3d-conical-stack-2026-12-27/STEP4-RESULTS.md',
 L+'bundle-11-3d-conical-stack-2026-12-27/STEP4-XHUB-HYBRIDS-ADDENDUM.md',
 L+'day-one-rebuild-2026-12-29/tests/t02/001-holdgate-and-twinpath/RESULT.md',
 L+'day-one-rebuild-2026-12-29/tests/t02/002-cone-intake/RESULT.md',
 L+'day-one-rebuild-2026-12-29/tests/t02/003-multi-lane-signal-paths/RESULT.md']
for d in ['lightcut-','thin-dense-shrink-','spider-print-hbm-shapes-','run-gpu-qubit-','run-altermag-c2c-','063-DIODES-DIAMOND-CONES-HEAT-REUSE-DEC11']:
    g=sorted(glob.glob(L+'09-new-ideas/'+d+'/*RESULT*.md')+glob.glob(L+'09-new-ideas/'+d+'/*REPORT*.md'))
    files+=g[:1]
# other later runs mentioning holdgate in result filenames
for f in glob.glob(L+'09-new-ideas/*/RESULTS*.md'):
    if f in files: continue
    t=open(f,errors='ignore').read()
    if len(re.findall(r'HoldGate|TwinPath|holdgate',t))>=5: files.append(f)
out=[]
for f in files:
    if not os.path.exists(f): print('missing',f); continue
    t=open(f,errors='ignore').read()
    head=next((l.strip('# ').strip() for l in t.splitlines() if l.strip()),'')[:120]
    # find a verdict-ish line
    lines=[l.strip() for l in t.splitlines() if l.strip()]
    v=''
    for i,l in enumerate(lines):
        if re.match(r'#+ .*(verdict|result|finding|outcome|winner|honest|bottom|summary|what this shows)',l,re.I) and i+1<len(lines):
            v=lines[i+1]; break
    if not v:
        for l in lines[1:]:
            if len(l)>80 and not re.search(r'PRIVATE|Inventor|As of|Written|verbatim',l): v=l; break
    v=re.sub(r'[\u2013\u2014]','-',re.sub(r'[*\x60]','',v))[:220]
    out.append(dict(path=f,head=re.sub(r'[\u2013\u2014]','-',head),claim=v,text=t[:6000]))
json.dump(out,open(os.path.dirname(os.path.abspath(__file__))+'/private/prior_raw.json','w'))
print(len(out))

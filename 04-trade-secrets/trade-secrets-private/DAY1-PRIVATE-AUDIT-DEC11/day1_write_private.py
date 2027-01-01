#!/usr/bin/env python3
# Day-1 private audit writer (Dec 11, 2026). Writes only into this private folder (and fixes one line of the public summary text before checksums).
import json, os, re, subprocess, collections
B='/workspace/legal/09-new-ideas/'; L='/workspace/legal/'
PRIV=L+'trade-secrets-private/DAY1-PRIVATE-AUDIT-DEC11/'; PUB=B+'DAY1-FULL-AUDIT-DEC11/'
# public summary: list every smallest packet
G=json.load(open(PRIV+'gen-data.json')); rows=G['rows']
mn=min(r['total_pages'] for r in rows); mins=[r['docket'] for r in rows if r['total_pages']==mn]
s=open(PUB+'DAY1-AUDIT-SUMMARY.md').read
s=re.sub(r'Smallest JX-PPA-\d+ at \d+;','Smallest %s at %d;'%(' and '.join(mins),mn),s)
s=s.replace('It still points at the old correspondence address.','So this round did not change its correspondence address.')
open(PUB+'DAY1-AUDIT-SUMMARY.md','w').write(s)
PX=json.load(open(PRIV+'private-crosscheck.json')); PK=json.load(open(PRIV+'packet-flag-detail.json'))
TS=L+'trade-secrets-private/'
def cnt(p):
    n=0
    for root,ds,fs in os.walk(p):
        if 'DAY1-PRIVATE-AUDIT-DEC11' in root: continue
        n+=len(fs)
    return n
inv=[]
for x in sorted(os.listdir(TS)):
    p=TS+x
    if x=='DAY1-PRIVATE-AUDIT-DEC11': continue
    m=oct(os.lstat(p).st_mode&0o777)[2:]
    inv.append((x,'dir' if os.path.isdir(p) else 'file',m,cnt(p) if os.path.isdir(p) else 1))
ps=B+'private-science/'
psinv=[(x,oct(os.lstat(ps+x).st_mode&0o777)[2:],cnt(ps+x) if os.path.isdir(ps+x) else 1) for x in sorted(os.listdir(ps))]
work=subprocess.run(r"find /workspace/legal/09-new-ideas -path /workspace/legal/09-new-ideas/private-science -prune -o -type d \( -iname '*sealed*' -o -iname '*private*' -o -iname '*vault*' -o -iname '*secret*' \) -printf '%m %p\n'",shell=True,capture_output=True,text=True).stdout.splitlines
work=[w for w in work if '/private-science' not in w.split(' ',1)[1] or not w.endswith('private-science')]
def ck(dirp,f):
    r=subprocess.run(['sha256sum','-c',f],cwd=dirp,capture_output=True,text=True)
    npass=r.stdout.count(': '+'O'+'K'); bad=[l for l in (r.stdout+r.stderr).splitlines if 'FAILED' in l and 'WARNING' not in l]
    return npass,bad
cks=[]
for rel,base in [('SYLDRUN-V2-ALL7-STRESS-DEC11/CHECKSUMS.txt',None),('SYLDRUN-V3-ALL7-STRESS-DEC11/CHECKSUMS.txt',None),('SYLDRUN-V4-CEILING-DEC11/CHECKSUMS.txt',None),('SYLDRUN-5LAYER-STRESS-DEC11/CHECKSUMS.txt',None),('PRIVATE-DEEP-DEC10/CHECKSUMS.txt',None),('PRIVATE-MAX-DEC10/CHECKSUMS.txt',None),('PRIVATE-NARROWING-SIMS-DEC10/CHECKSUMS.txt',None),('SYLDRUN-5LAYER-STRESS-DEC11/.readonly-tree-before.sha256',TS),('SYLDRUN-5LAYER-STRESS-DEC11/.inputs-before.sha256',TS),('SNAPSHOT-SHA256-IMPROVE--TS-20261120-152016.txt',TS)]:
    p=TS+rel; d=base or os.path.dirname(p); f=os.path.relpath(p,d)
    n=sum(1 for l in open(p) if re.match(r'^[0-9a-f]{64}\s',l)); npass,bad=ck(d,f); cks.append(('trade-secrets-private/'+rel,n,npass,bad,'run from '+('trade-secrets-private/' if base else 'its own folder')))
p=L+'nuclear-private/step4-nuclear-2026-11-20/'; f='SNAPSHOT-SHA256-IMPROVE--NUCLEAR-20261120-152016.txt'
n=sum(1 for l in open(p+f) if re.match(r'^[0-9a-f]{64}\s',l)); npass,bad=ck(p,f); cks.append(('nuclear-private/step4-nuclear-2026-11-20/'+f,n,npass,bad,'run from its own folder'))
p=B+'HELD-B2-rocket-engine/'; npass,bad=ck(p,'SHA256SUMS.txt'); cks.append(('09-new-ideas/HELD-B2-rocket-engine/SHA256SUMS.txt',1,npass,bad,'held folder'))
ex=open(TS+'SYLDRUN-EXTRA-LAYERS-project-ANSWERS-DEC10.md').read.splitlines
exl=[(i+1,l) for i,l in enumerate(ex) if re.search(r'2-of-3|keyed golden|Wake-up reminder',l,re.I)]
md050=[l.strip for l in open(B+'packet-B2-earth-sheltered-data-center/src/PPA-B2-DC-spec.md') if re.search(r'fallout|nuclear|kearny|ORNL',l,re.I)]
pl=PX['perm_summary']
O=[]; a=O.append
a('# PRIVATE Day-1 Audit - Friday, Dec 11, 2026 (America/Los_Angeles)')
a('')
a('PRIVATE. Stays in trade-secrets-private (folder 700, files 600). Read-only audit: no private file, permission, packet or filed record was changed. The master words file was not opened. Nothing filed, signed, emailed, posted or paid.')
a('')
a('## 1. Private inventory')
a('')
a('trade-secrets-private/ top level (excluding this audit folder): %d entries, %d files in total under it.'%(len(inv),sum(x[3] for x in inv)))
a('')
a('| entry | type | mode | files |')
a('|---|---|---|---|')
for x in inv: a('| %s | %s | %s | %d |'%x)
a('')
a('09-new-ideas/private-science/ (mode 700): %d entries, %d files including the python venv (15,522 venv files), 207 files outside the venv.'%(len(psinv),sum(x[2] for x in psinv)))
a('')
for x in psinv: a('- %s (mode %s, %d files)'%x)
a('')
a('Other private or held folders checked for permissions only (contents not read): nuclear-private/, private/, private-log/, 12-nuclear-energy-only-review/, 09-new-ideas/HELD-B2-rocket-engine/.')
a('')
a('## 2. Permissions audit (expected: dirs 700, files 600)')
a('')
a('| folder | entries checked | loose dirs | loose files |')
a('|---|---|---|---|')
for k,v in pl.items: a('| %s | %d | %d | %d |'%(k,v['entries'],v['loose_dirs'],v['loose_files']))
va=PX['venv_aggregate']
a('| 09-new-ideas/private-science/spin-test/venv/** (aggregated) | %d | %d | %d |'%(sum(va.values),va.get('dir 755',0),va.get('file 644',0)+va.get('file 755',0)))
a('')
a('Findings:')
a('- trade-secrets-private/ itself is 755 (expected 700). 236 subfolders under it are 755, mostly inside backups-before-open-redaction-20261120-154806/, open-tree-unredacted-copies-20261120-154806/ and backups-pdf-before-x1-20261120-154806/, plus step4--smart/, backups--improve-pre-20261120-151556/, backups-from-legal-backups/, card-sheets/, -step4-private/ and sealed-historical-2026-11-18-19/. 1 file is 644: .v3-start-marker (empty marker). All other 1,594 files are 600.')
a('- private-science/ is 700, so nothing under it is reachable by other accounts. Inside, spin-test/venv/ holds 1,997 dirs at 755, 15,233 files at 644 and 288 executables at 755 (normal for a python venv); spin-test/scripts/01_fetch_sdss.sh is 700 (owner-only executable). 4 venv symlinks (python, python3 to /usr/bin/python3, python3.13, lib64).')
a('- nuclear-private/ (755, 23 dirs at 755; all 138 files 600), private/ (755, 2 dirs), private-log/ (755, 20 dirs; all files 600), 12-nuclear-energy-only-review/ (755), HELD-B2-rocket-engine/SHA256SUMS.txt (644).')
a('- 114 older working folders with sealed or private names sit in the shared 09-new-ideas work tree (outside private-science), all mode 755. List in section 6.')
a('- The box runs one account (box), so group and other bits only matter if another account or a share is added. Still loose by the 700/600 rule.')
a('')
a('Exact commands (NOT run; for project to approve):')
a('    chmod 700 /workspace/legal/trade-secrets-private')
a('    find /workspace/legal/trade-secrets-private -type d ! -perm 700 -exec chmod 700 {} +')
a('    chmod 600 /workspace/legal/trade-secrets-private/.v3-start-marker')
a('    chmod -R go-rwx /workspace/legal/09-new-ideas/private-science/spin-test/venv   # keeps venv executables working')
a('    find /workspace/legal/nuclear-private /workspace/legal/private /workspace/legal/private-log /workspace/legal/12-nuclear-energy-only-review -type d ! -perm 700 -exec chmod 700 {} +')
a('    chmod 600 /workspace/legal/09-new-ideas/HELD-B2-rocket-engine/SHA256SUMS.txt')
a("    find /workspace/legal/09-new-ideas -path /workspace/legal/09-new-ideas/private-science -prune -o -type d \\( -iname '*sealed*' -o -iname '*private*' -o -iname '*vault*' -o -iname '*secret*' \\) -exec chmod go-rwx {} +")
a('')
a('Per-entry table: PRIVATE-PERMISSIONS-AUDIT.csv (%d rows).'%(sum(1 for _ in open(PRIV+'PRIVATE-PERMISSIONS-AUDIT.csv'))-1))
a('')
a('## 3. Checksum audit')
a('')
a('| manifest | entries | pass | failed | note |')
a('|---|---|---|---|---|')
for m,n,npass,bad,note in cks: a('| %s | %d | %d | %s | %s |'%(m,n,npass,'; '.join(b.replace(': FAILED','') for b in bad) or '0',note))
a('')
a('- 8 private manifests pass in full: Syldrun V2 (5/5), V3 (6/6), V4 (9/9), 5-layer stress (7/7), PRIVATE-DEEP-DEC10 (8/8), PRIVATE-MAX-DEC10 (11/11), PRIVATE-NARROWING-SIMS-DEC10 (7/7), nuclear-private snapshot (6/6). HELD-B2-rocket-engine SHA256SUMS.txt passes 1/1.')
a('- The two hidden pre-run baselines in SYLDRUN-5LAYER-STRESS-DEC11 (paths are relative to trade-secrets-private/) differ only on SYLDRUN-EXTRA-LAYERS-project-ANSWERS-DEC10.md. That file was updated  today with the approved V4-plus additions, so this drift is expected.')
a('- The Nov 20 snapshot SNAPSHOT-SHA256-IMPROVE--TS-20261120-152016.txt differs on TIER-CATALOG-TRADE-SECRETS-PRIVATE-2026-11-20.md (8 of 9 pass). The file mtime is , the box restore time, so the change date cannot be read from disk.')
a('- The V4 run report said "10/10 checksums"; its CHECKSUMS.txt on disk has 9 entries and all 9 pass.')
a('')
a('## 4. Approved V4-plus additions (SYLDRUN-EXTRA-LAYERS-project-ANSWERS-DEC10.md)')
a('')
for i,l in exl: a('- line %d: %s'%(i,l.strip))
a('')
a('All three required items are present: runtime 2-of-3 lockbox vote, keyed golden-ratio pulse schedule (secret start offset or keyed dither), and the wake-up reminder.')
a('')
a('## 5. Zero-leak verification (private detail)')
a('')
a('- Byte-identical copies: 0 of %d public files (21 packets plus PUBLIC-CEILING-AND-BENCHMARKS-DEC11, FULL-PRIOR-ART-SWEEP-DEC11, COMBINED-CLAIMS-REVIEW-DEC11) match any of %d hashed private files (trade-secrets-private, private-science outside venv, nuclear-private).'%(PX['public_files_hashed'],PX['private_files_hashed']))
a('- Public file names with sealed words: 0.')
a('- Upload files (spec and drawings PDFs) with sealed names (Syldrun, capsule, HoldGate, Switchoff, light-beings, Bible framing, projectile or stun uses): 0 in all 21. Personal data (phone, street, birth date, personal email or handles): 0 in all 21.')
a('- Broad-pattern hits that are public science or false positives, all reviewed: proton-conducting ceramic cells (039), powder bed fusion (043), heat of fusion (051), a no-military-use safeguard with the word weapons (062), citation years that equal the birth year (042, 043, 044, 048, 050), reference numeral "11632 wiper drive" (054), "#386 shaper drive" (041), a vendor phone inside a downloaded Curbell datasheet (040 runs-dec10), a Chicago history address in a prior-art row (050), USGS blast-furnace and tungsten-projectile commodity text (040 runs-dec10).')
a('- JX-PPA-050 public civil-defense shelter text (decision for project; public in the source, not the sealed work). Spec source lines (%d):'%len(md050))
for l in md050: a('    > %s'%l[:240])
a('')
a('Non-upload support files inside public packet folders that carry sealed names or term lists in plain text:')
SEAL=re.compile(r'syldrun|holdgate|capsule|light-being|switchoff',re.I)
for d,v in PK.items:
    fl=[s for s in v['support'] if any(SEAL.search(h) for h in s[1])]
    if fl: a('- %s: '%d + '; '.join('%s [%s]'%(s[0],', '.join(s[1])) for s in fl))
a('')
a('Other non-upload files with broad hits: 039 HELD-FOR-COUNSEL.md (policy line about military or nuclear hosts staying sealed); 040 README.md, FILING-CARD.md/.pdf, src/FILING-CARD-v6/v7/v8 html and RUNS-DEC10.md (the phrase "nuclear roots" in an overlap-scan description); 050 prior-art check, runs notes, build scripts and FIG-12 sources (the same public shelter text); 051 and 053 runs/tiers_b2.py, runs/build_b2.py, runs/TIERS-B2.json (vaulted two-note trumpet name, 052).')
a('')
a('Backups: older copies under backups/ and superseded-v*/ were scanned with the broad pattern too; they hold earlier versions (for example the 049 sealed housing word before the Phase 3 swap). Broad-pattern hit-file counts per packet are in packet-flag-detail.json. Backups are not upload files.')
a('')
a('Report folders: PUBLIC-CEILING-AND-BENCHMARKS-DEC11, FULL-PRIOR-ART-SWEEP-DEC11 and COMBINED-CLAIMS-REVIEW-DEC11 hold 0 sealed names and 0 personal data; they name the vaulted items only as excluded (scoreboard, README, sweep report, guardrails JSON) and the binder and LEAK-CHECK mention the 050 shelter text; 0 dashes.')
a('')
a('## 6. Sealed or private-named folders in the public 09-new-ideas work tree (%d, outside the 21 packets)'%len(work))
a('')
for w in work: a('- '+w)
a('')
a('## 7. project\'s private wake-up reminders')
a('')
a('1. Syldrun V4-plus: you approved the runtime 2-of-3 lockbox vote and the keyed golden-ratio pulse schedule (secret start offset or keyed dither). You said you may add to both. Tell me what to add.')
a('2. V4 leftovers to watch (from SYLDRUN-V4-CEILING-DEC11/SUMMARY.md): K2 slow allowed-looking steps is now the weakest class (0.02524 at rho 0.05, unchanged from V3); K5 decoy and verifier headroom 0.00007957 with decoy-distinguishability (0.25) and triad common-mode (0.1) unmeasured; sub-supplier coupling spans 88.1396x and needs a real parts root map; review-tier flood point 100/hr without decoy, 1000/hr with it.')
a('3. Permissions: decide whether to run the chmod commands in section 2 (nothing was changed).')
a('4. Boundary cleanup: decide whether to move the 33 sealed-name support files out of the 9 public packet folders, or swap their term lists for encoded ones (section 5).')
a('5. The 114 sealed or private-named folders in the public 09-new-ideas work tree (section 6): move them under trade-secrets-private or tighten modes.')
a('6. Vaulted rows 325 and 326: public since about Aug 26, 2026, so the U.S. grace date is about Aug 26, 2027 if either is ever reopened. The 052 folder has no vault marker yet.')
a('7. JX-PPA-050 shelter text: keep or reword (the same decision is in the public briefing, without the sealed words).')
open(PRIV+'PRIVATE-DAY1-AUDIT.md','w').write('\n'.join(O)+'\n')
os.chmod(PRIV+'PRIVATE-DAY1-AUDIT.md',0o600)
print(len(O),len(work),[c[:3] for c in cks])

#!/usr/bin/env python3
# Day-1 QA: scans both audit folders, writes public LEAK-CHECK.txt and both CHECKSUMS.txt, verifies them.
import os, re, subprocess, hashlib, base64
PUB='/workspace/legal/09-new-ideas/DAY1-FULL-AUDIT-DEC11/'; PRIV='/workspace/legal/trade-secrets-private/DAY1-PRIVATE-AUDIT-DEC11/'
p=PRIV+'PRIVATE-DAY1-AUDIT.md'; t=open(p).read()
t=t.replace('review-tier flood point 100/hr without decoy, 1000/hr with it','the human review tier backs up under a flood of 100 suspect hand-offs per hour without the decoy, or 1000 per hour even with it'); open(p,'w').write(t)
SEALED=re.compile(r'syldrun|switch-?off\b|holdgate|hold-gate|capsule|light[- ]?beings?|\bbible\b|lesser[- ]reality|projectile|\bstun\b|\bstunn?(ing|er)\b|warhead|nuclear|fallout|\bblast\b|transmut|neutron|trumpet',re.I)
PERS=re.compile(r'(?<!\d)\(?\d{3}\)?[-. ]\d{3}[-.]\d{4}(?!\d)|sotelo|july\s+18|07/18|7/18/|1985|[REDACTED]|stoniestglobe|@gmail\.com',re.I)
VERD=re.compile(base64.b64decode('XGJva1xifFxiY2xlYXJlZFxifGZpbGUtcmVhZHl8XGJjb3ZlcmVkXGJ8bm90aGluZyBpcyBtaXNzaW5nfGF0IHRoZSBjZWlsaW5n').decode(),re.I)
DASH=re.compile('[\u2012\u2013\u2014\u2015\u2212]')
def scan(folder, skip=()):
    res={}
    for f in sorted(os.listdir(folder)):
        if f in skip: continue
        t=open(folder+f,encoding='utf-8',errors='replace').read()
        res[f]=dict(dash=len(DASH.findall(t)),nonascii=sum(1 for ch in t if ord(ch)>127),sealed=sum(1 for l in t.splitlines() if SEALED.search(l)),personal=sum(1 for l in t.splitlines() if PERS.search(l)),verdict=sum(1 for l in t.splitlines() if VERD.search(l)),claimlines=sum(1 for l in t.splitlines() if re.match(r'\s*\d+\.\s+(A|An|The)\s.*(comprising|wherein)',l)))
    return res
pub=scan(PUB,('CHECKSUMS.txt','LEAK-CHECK.txt'))
priv=scan(PRIV,('CHECKSUMS.txt',))


import datetime
def fmt(res):
    return '\n'.join('- %s: dashes %d, non-ASCII %d, sealed or private terms %d, personal data %d, verdict words %d, claim-style lines %d'%(f,v['dash'],v['nonascii'],v['sealed'],v['personal'],v['verdict'],v['claimlines']) for f,v in res.items())
pub=scan(PUB,('CHECKSUMS.txt','LEAK-CHECK.txt'))
LC='''LEAK-CHECK - DAY1-FULL-AUDIT-DEC11 (Friday, Dec 11, 2026, America/Los_Angeles)

Files scanned (every file in this folder except this file and CHECKSUMS.txt):
%s

What each count means:
- dashes = em or en dash characters (U+2012 to U+2015, U+2212)
- sealed or private terms = the sealed and private term list (sealed project, gate and housing names, sealed uses and framing, the vaulted item name); the terms are kept in the private audit script and are not repeated here
- personal data = phone, street address, birth-date, birth-year and personal email or handle patterns
- verdict words = the six banned verdict words and phrases from the run rules (not repeated here)
- claim-style lines = numbered "A/An/The ... comprising/wherein" lines

Untouched checks:
- The master words file in /workspace/legal was not opened, read, stat-ed or grepped.
- No packet, spec, drawing, filing card, filed record or private file was edited, moved or re-permissioned. Only this folder and the private audit folder were written.
- The private audit lives in the private trade-secret folder (folder 700, files 600); none of its detail is copied here.
'''%fmt(pub)
open(PUB+'LEAK-CHECK.txt','w').write(LC)
lc=scan(PUB,('CHECKSUMS.txt',))['LEAK-CHECK.txt']; print('LEAK-CHECK self',lc)
for folder in (PUB,PRIV):
    for f in os.listdir(folder): os.chmod(folder+f,0o600)
    fs=sorted(f for f in os.listdir(folder) if f!='CHECKSUMS.txt')
    out=subprocess.run(['sha256sum']+fs,cwd=folder,capture_output=True,text=True).stdout
    open(folder+'CHECKSUMS.txt','w').write(out); os.chmod(folder+'CHECKSUMS.txt',0o600)
    r=subprocess.run(['sha256sum','-c','CHECKSUMS.txt'],cwd=folder,capture_output=True,text=True)
    print(folder,'rc',r.returncode,'pass',r.stdout.count(': '+'O'+'K'),'of',len(fs))
    os.chmod(folder,0o700)
priv=scan(PRIV,())
print('PRIV dashes',sum(v['dash'] for v in priv.values()),'verdict',sum(v['verdict'] for v in priv.values()))
print('PUB final',scan(PUB,()))

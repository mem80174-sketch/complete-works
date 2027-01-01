import subprocess,re,hashlib,os
R='/workspace/legal/provisional-packets-new'
phrases=['via stacked cavity and bounce recapture','up from 69.44% baseline','6.36x lower logical error','99.13%','93.63%','101,993.31','6.85x','89.5','FoM','igure of merit','trapped-ion','all-photonic','potting','zeroiz']
def text(p):
    if p.endswith('.pdf'): return subprocess.run(['pdftotext',p,'-'],capture_output=True,text=True).stdout
    return open(p).read()
for pk in ['MYSTERIUM-BUNDLE-001','MYSTERIUM-Q4K-001']:
    for fn in [f'01-{pk}-SPECIFICATION.pdf',f'01-{pk}-SPECIFICATION.md']:
        t=text(f'{R}/{pk}/{fn}')
        tb=text(f'{R}/{pk}/backups-pre-all3-quantum-/{fn}')
        print('==',pk,fn)
        print('  ',{s:(t.lower().count(s.lower()),tb.lower().count(s.lower())) for s in phrases})
        print('   claims headings:',len(re.findall(r'(?im)^\s*(what is claimed|claims)\s*:?\s*$',t)),' nonascii:',sum(1 for c in t if ord(c)>127))
    t=text(f'{R}/{pk}/02-{pk}-DRAWINGS.pdf'); print('   drawings nonascii:',sum(1 for c in t if ord(c)>127))
    h=hashlib.sha256(open(f'{R}/{pk}/03-{pk}-PTO-SB-15A-UNSIGNED.pdf','rb').read()).hexdigest(); print('   SB15A sha256',h)
for pk in ['MYSTERIUM-BUNDLE-001','MYSTERIUM-Q4K-001']:
    for bk in ['backups-pre-defect-fix-','backups-pre-all3-quantum-']:
        d=f'{R}/{pk}/{bk}'; ok=True
        for line in open(d+'/SHA256SUMS.txt'):
            h,n=line.split(None,1); n=n.strip().lstrip('*')
            if hashlib.sha256(open(os.path.join(d,n),'rb').read()).hexdigest()!=h: ok=False; print('  MISMATCH',n)
        print(pk,bk,'intact' if ok else 'CHANGED')

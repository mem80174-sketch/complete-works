import subprocess, re, collections
R='/workspace/legal/provisional-packets-new'
def txt(f): return subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout
def norm_words(t, bundle):
    t=re.sub(r'-\n\s*(?=\S)','-',t)  # rejoin hyphenated line breaks
    if bundle:
        t=re.sub(r'(?m)^\s*Attorney Docket No\.: MYSTERIUM-BUNDLE-001\s*$','',t)
        t=re.sub(r'(?m)^\s*\d+\s*$','',t)
        t=re.sub(r'Page \d+ of \d+','',t)
    else:
        t=re.sub(r'PROVISIONAL PATENT APPLICATION SPECIFICATION','',t)
        t=re.sub(r'Docket: MYSTERIUM-Q4K-001','',t)
        t=re.sub(r'Page \d+ of \d+','',t)
    return collections.Counter(t.split())
for pk,fn,bundle in [('MYSTERIUM-BUNDLE-001','01-MYSTERIUM-BUNDLE-001-SPECIFICATION.pdf',True),('MYSTERIUM-Q4K-001','01-MYSTERIUM-Q4K-001-SPECIFICATION.pdf',False)]:
    for kind in ['pdf','md']:
        f2=fn.replace('.pdf','.'+kind)
        if kind=='pdf':
            a=norm_words(txt(f'{R}/{pk}/backups-pre-all3-quantum-/{f2}'),bundle); b=norm_words(txt(f'{R}/{pk}/{f2}'),bundle)
        else:
            a=collections.Counter(open(f'{R}/{pk}/backups-pre-all3-quantum-/{f2}').read().split()); b=collections.Counter(open(f'{R}/{pk}/{f2}').read().split())
        lost=a-b
        print('=====',pk,kind,'lost tokens (count):',sum(lost.values()))
        print('  ',dict(lost))

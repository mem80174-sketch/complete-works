import subprocess, re, difflib, sys
R='/workspace/legal/provisional-packets-new'
def txt(f): return subprocess.run(['pdftotext',f,'-'],capture_output=True,text=True).stdout
def words(t, drop_labels=False):
    t=t.replace('\u2010','-')
    # join hyphen line breaks
    t=re.sub(r'-\n(?=[a-z0-9])','-',t)
    if drop_labels:
        t=re.sub(r'(Sheet )?\b\d+/(25|31|6|12)\b', lambda m: m.group(0), t)
    return t.split()
for pk,fn in [('MYSTERIUM-BUNDLE-001','01-MYSTERIUM-BUNDLE-001-SPECIFICATION.pdf'),('MYSTERIUM-Q4K-001','01-MYSTERIUM-Q4K-001-SPECIFICATION.pdf'),('MYSTERIUM-BUNDLE-001','01-MYSTERIUM-BUNDLE-001-SPECIFICATION.md'),('MYSTERIUM-Q4K-001','01-MYSTERIUM-Q4K-001-SPECIFICATION.md')]:
    a=words(open(f'{R}/{pk}/backups-pre-all3-quantum-/{fn}').read() if fn.endswith('.md') else txt(f'{R}/{pk}/backups-pre-all3-quantum-/{fn}'))
    b=words(open(f'{R}/{pk}/{fn}').read() if fn.endswith('.md') else txt(f'{R}/{pk}/{fn}'))
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    print('=====',pk,fn,'backup words',len(a),'new words',len(b))
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op in ('delete','replace'):
            print(' ',op,'| OLD:', ' '.join(a[i1:i2])[:400], '| NEW:', ' '.join(b[j1:j2])[:400])

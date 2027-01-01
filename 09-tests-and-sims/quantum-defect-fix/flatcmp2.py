import subprocess,re,sys
def flat(f,bundle):
    t=subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout
    t=re.sub(r'(?m)^\s*Page \d+ of \d+\s*$','',t)
    t=re.sub(r'(?m)^\s*PROVISIONAL PATENT APPLICATION SPECIFICATION\s+Docket: MYSTERIUM-Q4K-001\s*$','',t)
    t=re.sub(r'(?m)^\s*Attorney Docket No\.: MYSTERIUM-BUNDLE-001\s*$','',t)
    if bundle: t=re.sub(r'(?m)^\s*\d{1,3}\s*$','',t)
    t=re.sub(r'(\w)-\n\s*(\w)',r'\1-\2',t)
    t=re.sub(r'\s+',' ',t)
    return t
def chunks(t):
    return [s.strip() for s in re.split(r'(?<=[.;:])\s+', t) if len(s.strip())>20]
bundle = 'BUNDLE' in sys.argv[1]
a=flat(sys.argv[1],bundle); b=flat(sys.argv[2],bundle)
bf=b.replace(' ','')
miss=[s for s in chunks(a) if s.replace(' ','') not in bf]
print('== backup:',sys.argv[1].split('provisional-packets-new/')[1],' -> new:',sys.argv[2].split('/')[-1],'| chunks missing:',len(miss))
for m in miss: print('   -', m[:350])

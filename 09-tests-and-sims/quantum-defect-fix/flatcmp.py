import subprocess,re,sys,collections
def flat(f):
    t=subprocess.run(['pdftotext',f,'-'],capture_output=True,text=True).stdout
    t=re.sub(r'-\n\s*','-',t)
    t=re.sub(r'\s+',' ',t)
    return t
def sents(t):
    return [s.strip() for s in re.split(r'(?<=[.;:])\s+', t) if len(s.strip())>25]
a=flat(sys.argv[1]); b=flat(sys.argv[2])
bf=re.sub(r'\s+','',b)
miss=[s for s in sents(a) if re.sub(r'\s+','',s) not in bf]
print(sys.argv[1].split('/')[-2], 'vs', sys.argv[2], ': sentences in first not found in second:', len(miss))
for m in miss: print('   -', m[:300])

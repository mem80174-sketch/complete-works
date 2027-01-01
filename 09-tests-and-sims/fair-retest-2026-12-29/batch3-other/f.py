import sys,re
F='/workspace/legal/filings-rigor-review-2026-12-28/work/txt/'
f=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3]); n=int(sys.argv[4]) if len(sys.argv)>4 else 4000
L=open(F+f+'.txt').read().split('\n')[a-1:b]
t=' '.join(x for x in L if not re.search(r'Attorney Docket|^\s*Page \d',x))
t=re.sub(r'\s+',' ',t)
print(t[:n])

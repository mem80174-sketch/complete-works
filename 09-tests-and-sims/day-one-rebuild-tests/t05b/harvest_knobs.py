import re, glob, csv, os
os.umask(0o077)
L='/workspace/legal/'
files = glob.glob(L+'09-new-ideas/step4-*2026-12-2*/step4/*.py') + glob.glob(L+'bundle-1*/step4/*.py') + glob.glob(L+'step4-bundle09*/*.py') + glob.glob(L+'bundle-11*/*.py')
pat = re.compile(r'\(\s*["\']((?:H[A-Z0-9_-]+2[4-9])|(?:B1[01][A-Z0-9]*_[A-Z0-9_]+)|(?:P[0-9]_[A-Z0-9_]+)|(?:[A-Z0-9_]*B0?9[A-Z0-9_]*))["\']\s*,\s*["\'](.{10,600}?)["\']\s*,', re.S)
K={}
for f in sorted(files):
    s=open(f,errors='ignore').read()
    for k,d in pat.findall(s):
        d=' '.join(d.split())
        if k not in K or len(d)>len(K[k][0]): K[k]=(d,f.replace(L,''))
w=csv.writer(open(os.path.dirname(os.path.abspath(__file__))+'/later-knobs.csv','w'))
w.writerow(['knob','description','source'])
for k,(d,f) in sorted(K.items()): w.writerow([k,d,f])
print(len(K))
for k,(d,f) in sorted(K.items()):
    if k.startswith('B1'): print(k, d[:150])

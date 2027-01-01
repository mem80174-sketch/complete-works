import glob,re,os
base='/workspace/legal/day-one-rebuild-2026-12-29/tests/'
files=sorted(glob.glob(base+'*/PARENT-REVIEW.md')+glob.glob(base+'*/REVIEW.md')+glob.glob(base+'*/RESULT.md'))
pat=re.compile(r'filed|as-filed|claim(ed|s)? (in|by) the filing|the filing (says|states|claims)', re.I)
for f in files:
    L=open(f,errors='ignore').read().splitlines()
    hits=[(i,l.strip()) for i,l in enumerate(L,1) if pat.search(l)]
    print('====', f.replace(base,''), 'lines', len(L), 'filed-mentions', len(hits))
    for i,l in hits[:14]:
        print(f'  {i}: {l[:330]}')

import re,sys,glob,os
pat=re.compile(sys.argv[1],re.I)
files=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='all' else [os.path.basename(f)[:-4] for f in sorted(glob.glob('txt/*.txt')) if 'FS-B' not in f]
w=int(sys.argv[3]) if len(sys.argv)>3 else 250
ctx=int(sys.argv[4]) if len(sys.argv)>4 else 0
for n in files:
    lines=open(f'txt/{n}.txt').read().split('\n')
    pg=0;pgs=[]
    for l in lines:
        m=re.match(r'=====PAGE (\d+)=====',l)
        if m: pg=int(m.group(1))
        pgs.append(pg)
    for i,l in enumerate(lines):
        if pat.search(l):
            seg=' / '.join(x.strip() for x in lines[max(0,i-ctx):i+ctx+1] if x.strip())
            m=pat.search(seg)
            s=max(0,m.start()-w//2)
            print(f'[{n} p{pgs[i]}] {re.sub(chr(32)+"+"," ",seg[s:s+w])}')

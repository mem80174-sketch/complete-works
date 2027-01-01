import io, zipfile, os, sys, subprocess
URL='https://motchallenge.net/data/MOT17.zip'
SIZE=int('15d4bc4f1',16)
class R(io.RawIOBase):
    def __init__(s): s.p=0; s.cache={}
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s,o,w=0):
        s.p = o if w==0 else (s.p+o if w==1 else SIZE+o); return s.p
    def get(s,a,b):
        return subprocess.run(['curl','-sSf','-r',f'{a}-{b}',URL],capture_output=True,check=True).stdout
    def read(s,n=-1):
        if n<0: n=SIZE-s.p
        n=min(n,SIZE-s.p)
        if n<=0: return b''
        for (a,d) in s.cache.items():
            if a<=s.p and s.p+n<=a+len(d):
                o=s.p-a; s.p+=n; return d[o:o+n]
        d=s.get(s.p,s.p+n-1); s.p+=n; return d
    def readinto(s,b):
        d=s.read(len(b)); b[:len(d)]=d; return len(d)
    def prefetch(s,a,b):
        s.cache={a:s.get(a,min(b,SIZE-1))}
r=R(); r.prefetch(SIZE-8_000_000,SIZE-1)
z=zipfile.ZipFile(r)
infos=z.infolist()
seqs=sorted({i.filename.split('/')[2] for i in infos if '/train/' in i.filename and i.filename.endswith('.jpg')})
print(seqs, flush=True)
for sq in [x for x in seqs if x.endswith('FRCNN')]:
    pre=f'MOT17/train/{sq}/'
    want=[i for i in infos if i.filename.startswith(pre) and (i.filename.endswith('gt.txt') or i.filename.endswith('seqinfo.ini') or (i.filename.endswith('.jpg') and int(os.path.basename(i.filename)[:6])<=600))]
    want.sort(key=lambda i:i.header_offset)
    k=0
    while k<len(want):
        a=want[k].header_offset; j=k
        while j+1<len(want) and want[j+1].header_offset-a<60_000_000: j+=1
        b=want[j].header_offset+want[j].compress_size+2000
        r.prefetch(a,b)
        for i in want[k:j+1]:
            out=os.path.join('mot',i.filename); os.makedirs(os.path.dirname(out),exist_ok=True)
            open(out,'wb').write(z.read(i))
        k=j+1
    print('done',sq,len(want),flush=True)

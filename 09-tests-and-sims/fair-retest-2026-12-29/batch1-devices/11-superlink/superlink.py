import numpy as np, json, os, math
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# Each network is a list of segments (length, current carried).
def htree(n):
    segs=[]; path=0
    def rec(size,count,axis):
        nonlocal path
        if count==1: return
        half=size/4
        segs.append((half,count/2)); segs.append((half,count/2))
        rec(size/2 if axis else size,count//2,not axis)
        rec(size/2 if axis else size,count//2,not axis)
    # standard H tree: alternate x and y splits
    def build(w,h,cnt,ax):
        if cnt==1: return
        if ax==0:
            d=w/4; segs.extend([(d,cnt/2)]*2); build(w/2,h,cnt//2,1); build(w/2,h,cnt//2,1)
        else:
            d=h/4; segs.extend([(d,cnt/2)]*2); build(w,h/2,cnt//2,0); build(w,h/2,cnt//2,0)
    build(1.0,1.0,n,0); return segs
def comb(n):
    m=int(round(math.sqrt(n))); p=1/m; segs=[]
    # trunk along center column from the middle outward, rows branch both ways
    # trunk segments between rows
    half=m//2
    for side in (0,1):
        rem=n//2
        segs.append((p/2,rem))
        for r in range(half):
            rem-=m
            if rem>0: segs.append((p,rem))
    for r in range(m):
        for side in (0,1):
            rem=m//2; segs.append((p/2,rem))
            for c in range(m//2-1):
                rem-=1; segs.append((p,rem))
    return segs
def loss(segs,V=1.0):
    # optimal area allocation A_i proportional to I_i for fixed volume
    L=np.array([s[0] for s in segs]); I=np.array([s[1] for s in segs],float)
    S=(L*I).sum()
    return S*S/V, L.sum()
R={}
for n in (16,64,256):
    h=htree(n); c=comb(n)
    lh,lenh=loss(h); lc,lenc=loss(c)
    # path length of htree
    k=int(math.log2(n)); pl=sum(0.25/2**(i//2) for i in range(k))
    R[n]=dict(htree_length=lenh,comb_length=lenc,htree_loss=lh,comb_loss=lc,loss_ratio=lh/lc,htree_path=pl)
# validation: 4-leaf htree total length = 2*0.25 + 4*0.25 = 1.5
R['validation_4leaf_length']=sum(s[0] for s in htree(4))
json.dump(R,open('results.json','w'),indent=1); print(json.dumps(R,indent=1))

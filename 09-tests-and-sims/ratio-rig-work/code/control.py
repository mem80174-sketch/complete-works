import numpy as np
exec(open('code/scan.py').read().split('# Pair families')[0].replace("rows.append","pass;rows.append"))
rng2=np.random.default_rng(13)
iu=np.triu_indices(N,1)
def paircount(x,lt,w):
    dd=np.abs(x[iu[0]]-x[iu[1]]); return int((abs(dd-abs(lt))<w).sum())
ctrl=10**rng2.uniform(np.log10(1.05),np.log10(60),60)
res={}
for fam,x in [('C',lr),('D',lM),('E',lR)]:
    nulls=smooth_draw(x,1000); ps=[]
    for T in ctrl:
        k=np.log10(T); obs=paircount(x,k,0.005); nl=np.array([paircount(y,k,0.005) for y in nulls]); ps.append((1+(nl>=obs).sum())/1001)
    ps=np.array(ps); res[fam]=((ps<0.05).mean(),np.median(ps))
    print(fam,'control random targets: fraction p<0.05 =',(ps<0.05).mean(),' median p',np.median(ps))
# family A/B controls
for T in []: pass
psA=[];psB=[]
for T in ctrl:
    lt=np.log10(T); obs=int((abs(lr-lt)<W_OBJ).sum()); nl=(abs(nullA-lt)<W_OBJ).sum(1); psA.append((1+(nl>=obs).sum())/(B+1))
print('A control fraction p<0.05',np.mean(np.array(psA)<0.05))

import numpy as np, glob, json
def load(fn):
    t=open(fn).read(); body=t.split('$$SOE')[1].split('$$EOE')[0]
    rows=[]
    for ln in body.strip().splitlines():
        p=[x.strip() for x in ln.split(',')]
        rows.append([float(p[0])]+[float(x) for x in p[2:8]])
    return np.array(rows)
out={}
for fn in sorted(glob.glob('horizons/*_10m.txt')):
    n=fn.split('/')[-1].split('_')[0]; d=load(fn); r=np.linalg.norm(d[:,1:4],axis=1); i=np.argmin(r)
    out[n]=(d[i,0], r[i]-6378.137)
    print(n, d[i,0], round(r[i]-6378.137,1))
json.dump(out,open('horizons/perigee_coarse.json','w'))

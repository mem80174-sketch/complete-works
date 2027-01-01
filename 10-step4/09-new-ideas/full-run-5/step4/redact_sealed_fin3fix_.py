"""( fin3 fix, Dec 4 20:4x PT, parent-approved: the fin3 open files were never redacted) : move every pairing that names a sealed / held / trade-secret / military / nuclear item out of the open combine files of combine--fin3/
into sealed--fin3/SEALED-REDACTED-FROM-OPEN-FIN3FIX-.json (mode 600). A sealed item's own TIERS entry stays as 'named only'. Only this pass's fin3 files are edited."""
import json,os,glob
R='/workspace/legal/09-new-ideas/full-run-/step4/combine--fin3/'; SD='/workspace/legal/09-new-ideas/full-run-/sealed--fin3/'
SEAL=('TS-','MS-','NUC','SEAL','INV043','INV303','INV304','INV294','INV379','INV322','INV323','INV365','INV369','INV375','INV385','INV405','INV030','INV296','INV297','INV298','INV299')+tuple('INV%03d'%n for n in range(306,316))
def s(x): return isinstance(x,str) and x.startswith(SEAL)
moved={}
def clean(o,path):
    if isinstance(o,dict):
        out={}
        for k,v in o.items():
            if s(k):
                if isinstance(v,dict) and v and all(isinstance(x,str) and 'named only' in x for x in v.values()): out[k]=v; continue
                if isinstance(v,str) and 'named only' in v: out[k]=v; continue
                moved.setdefault(path,{})[k]=v; continue
            out[k]=clean(v,path+'/'+str(k))
        return out
    if isinstance(o,list):
        out=[]
        for i,v in enumerate(o):
            if s(v) or (isinstance(v,(list,tuple)) and any(s(x) for x in v)): moved.setdefault(path,[]).append(v); continue
            out.append(clean(v,path+'[%d]'%i))
        return out
    return o
for f in sorted(glob.glob(R+'*.json')):
    if os.path.basename(f)=='INCLUSION-PER-MESSAGE-.json': continue
    o=json.load(open(f)); c=clean(o,os.path.basename(f))
    if c!=o:
        fd=os.open(f+'.tmp',os.O_WRONLY|os.O_CREAT|os.O_TRUNC,0o600); os.write(fd,json.dumps(c,indent=0,ensure_ascii=False,default=str).encode()); os.close(fd); os.replace(f+'.tmp',f)
os.makedirs(SD,mode=0o700,exist_ok=True)
fd=os.open(SD+'SEALED-REDACTED-FROM-OPEN-FIN3FIX-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(moved,indent=0,ensure_ascii=False,default=str).encode()); os.close(fd)
print('moved entries from',len(moved),'paths')

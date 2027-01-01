""" WRITE GUARD (import first). Any write / chmod / rename / delete / mkdir outside full-run-/ is redirected into scratch/redirected-/ or dropped, and logged.
Covers builtins.open, io.open, os.open, pathlib.Path.open/write_text/write_bytes/touch/chmod/mkdir/unlink/rename/replace, os.chmod/remove/unlink/rename/replace/makedirs/mkdir, shutil.copy*/move/rmtree."""
import builtins, io, os, pathlib, shutil
RUN='/workspace/legal/09-new-ideas/full-run-/'; RED=RUN+'scratch/redirected-/'
_mk0=os.makedirs; _mk0(RED,exist_ok=True)
LOG=[]
def inside(p):
    try: return os.path.abspath(os.fspath(p)).startswith(RUN)
    except TypeError: return True   # fd ints etc.
def red(p):
    ap=os.path.abspath(os.fspath(p)); nf=RED+ap.strip('/').replace('/','__'); LOG.append(('redirect',ap)); return nf
_open0=builtins.open
def gopen(f,mode='r',*a,**k):
    if isinstance(f,(str,bytes,os.PathLike)) and any(c in mode for c in 'wax+') and not inside(f): f=red(f)
    return _open0(f,mode,*a,**k)
builtins.open=gopen; io.open=gopen
_osopen0=os.open
def gosopen(p,flags,*a,**k):
    if flags & (os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_APPEND|os.O_TRUNC) and not inside(p): p=red(p)
    return _osopen0(p,flags,*a,**k)
os.open=gosopen
def _drop(name,orig,n=1):
    def f(*a,**k):
        if all(inside(x) for x in a[:n]): return orig(*a,**k)
        LOG.append(('dropped '+name,[str(x) for x in a[:n]]))
    return f
for nm,n in (('chmod',1),('remove',1),('unlink',1),('rmdir',1),('rename',2),('replace',2),('mkdir',1),('makedirs',1),('utime',1),('chown',1)):
    if hasattr(os,nm): setattr(os,nm,_drop('os.'+nm,getattr(os,nm),n))
for nm,n in (('copy',2),('copy2',2),('copyfile',2),('copytree',2),('move',2),('rmtree',1),('copymode',2),('copystat',2)):
    o=getattr(shutil,nm)
    setattr(shutil,nm,(lambda o,nm,n:(lambda *a,**k: o(*a,**k) if all(inside(x) for x in a[1:2] if n==2) and (n==2 or inside(a[0])) else LOG.append(('dropped shutil.'+nm,[str(x) for x in a[:2]]))))(o,nm,n))
P=pathlib.Path
_po=P.open
def popen(self,mode='r',*a,**k):
    if any(c in mode for c in 'wax+') and not inside(self): return _open0(red(self),mode,*a,**k)
    return _po(self,mode,*a,**k)
P.open=popen
_wt,_wb=P.write_text,P.write_bytes
P.write_text=lambda self,*a,**k:_wt(self if inside(self) else P(red(self)),*a,**k)
P.write_bytes=lambda self,*a,**k:_wb(self if inside(self) else P(red(self)),*a,**k)
for nm in ('touch','chmod','mkdir','unlink','rename','replace','rmdir','lchmod','symlink_to','hardlink_to'):
    if hasattr(P,nm):
        o=getattr(P,nm); setattr(P,nm,(lambda o,nm:(lambda self,*a,**k: o(self,*a,**k) if inside(self) and all(inside(x) for x in a[:1] if nm in ('rename','replace')) else LOG.append(('dropped Path.'+nm,str(self)))))(o,nm))
def report(): return {'redirected_or_dropped':len(LOG),'examples':LOG[:20]}

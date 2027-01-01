""": load the model modules the  loop used. Every file write by a re-run model goes to an in-memory store (MEM), never to disk;
a later read of the same path is served from MEM (so chained scripts see the walked upstream numbers)."""
import sys,os,io,builtins,pathlib,json
S='/workspace/legal/09-new-ideas/full-run-/step4/'; OLD='/workspace/legal/09-new-ideas/full-run-/step4/'; LIBD='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'
MEM={}
_open0=builtins.open
class _W(io.StringIO):
    def __init__(s,p): super().__init__(); s._p=p
    def close(s): MEM[s._p]=s.getvalue(); super().close()
    def __exit__(s,*a): s.close()
class _WB(io.BytesIO):
    def __init__(s,p): super().__init__(); s._p=p
    def close(s): MEM[s._p]=s.getvalue().decode('utf-8','replace'); super().close()
    def __exit__(s,*a): s.close()
def _gopen(f,mode='r',*a,**k):
    p=os.path.abspath(str(f)) if isinstance(f,(str,pathlib.Path)) else f
    if any(c in mode for c in 'wax+'): return _WB(p) if 'b' in mode else _W(p)
    if isinstance(p,str) and p in MEM: return io.StringIO(MEM[p]) if 'b' not in mode else io.BytesIO(MEM[p].encode())
    return _open0(f,mode,*a,**k)
builtins.open=_gopen; io.open=_gopen
def _wt(self,data,*a,**k): MEM[os.path.abspath(str(self))]=data
pathlib.Path.write_text=_wt; pathlib.Path.write_bytes=lambda self,d,*a,**k:MEM.__setitem__(os.path.abspath(str(self)),d.decode('utf-8','replace'))
_rt0=pathlib.Path.read_text
pathlib.Path.read_text=lambda self,*a,**k: MEM[os.path.abspath(str(self))] if os.path.abspath(str(self)) in MEM else _rt0(self,*a,**k)
pathlib.Path.chmod=lambda self,*a,**k:None; pathlib.Path.mkdir=lambda self,*a,**k:None
os.chmod=lambda *a,**k:None; os.makedirs=lambda *a,**k:None; os.mkdir=lambda *a,**k:None
os.remove=lambda *a,**k:None; os.unlink=lambda *a,**k:None; os.rename=lambda *a,**k:None; os.replace=lambda *a,**k:None
import shutil; shutil.copy=shutil.copy2=shutil.copyfile=shutil.move=shutil.rmtree=lambda *a,**k:None
for p in (LIBD,OLD,S): sys.path.insert(0,p)

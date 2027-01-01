# -*- coding: utf-8 -*-
import sys, os, json, math
H="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"
HERE=os.path.join(H,"work-pool-2026-11-18"); RES=os.path.join(HERE,"results"); CH=os.path.join(HERE,"charts")
for p in (os.path.join(H,"work-redo-2026-11-18"),os.path.join(H,"work-keys-2026-11-18"),os.path.join(H,"work-space-2026-11-18"),HERE): sys.path.insert(0,p)
_cwd=os.getcwd(); os.chdir(os.path.join(H,"work-redo-2026-11-18"))
import c_media as C, media_lib as L, mlib
os.chdir(HERE)
_MODEL={}
def model():
    """tower thermal model (loads once, about 20 s): returns object with W(cf), mm, RIF, RTOP"""
    if not _MODEL:
        os.chdir(os.path.join(H,"work-redo-2026-11-18")); G=mlib.load(); os.chdir(HERE)
        M=G["M"]; _MODEL.update(M=M,mm=M.mm,W=M.ceiling,RIF=M.RIF,RTOP=M.RTOP,G=G)
    class O: pass
    o=O(); o.__dict__.update(_MODEL); return o
def save(name,obj): json.dump(obj,open(os.path.join(RES,name+".json"),"w"),indent=1,default=lambda o: float(o) if hasattr(o,"__float__") else str(o))
def load(name): return json.load(open(os.path.join(RES,name+".json")))

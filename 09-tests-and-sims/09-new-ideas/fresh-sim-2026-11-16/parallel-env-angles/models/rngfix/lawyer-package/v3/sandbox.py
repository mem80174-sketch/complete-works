"""Import the prism models from a private /tmp copy so that module-level side effects (prism_materials, gating, combos, maxw, prism_lineup
write JSON/PNG on import) never touch the original files again. Fix for the 16 Nov 2026 14:09-14:13 PT timestamp slip."""
import os, shutil, sys, contextlib, io, importlib
PC="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-rngfix/prism-concept"; SB="/tmp/prism_sandbox_freshsim_rngfix"   # RNG-fix rerun (16 Nov 2026 ~10 PM PT): own copy + own sandbox
def sandbox(refresh=False):
    if refresh or not os.path.isdir(SB):
        shutil.rmtree(SB,ignore_errors=True); os.makedirs(SB)
        for f in os.listdir(PC):
            if f.endswith((".py",".json")): shutil.copy2(os.path.join(PC,f),SB)
        shutil.copytree(os.path.join(PC,"verification"),os.path.join(SB,"verification"))
    for p in (SB,os.path.join(SB,"verification")):
        if p not in sys.path: sys.path.insert(0,p)
    return SB
def load(*names):
    sb=sandbox(); cwd=os.getcwd(); os.chdir(os.path.join(sb,"verification")); mods=[]
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            for n in names: mods.append(importlib.import_module(n))
    finally: os.chdir(cwd)
    return mods

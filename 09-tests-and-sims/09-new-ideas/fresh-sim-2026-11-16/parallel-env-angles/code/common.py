"""Shared loader for the parallel shapes/Gen-3 job (PRIVATE, the project).
Loads the ceiling-v4 tower model from THIS folder's private copy (code/prism-concept), never from the main job's files.
Two patches only, both labelled: EDGE_UM replaces the square-tower edge literal (44,000 um = 4 x 11 mm), SIDE_F scales side-wall cooling g_side.
Every sim gives the link model its OWN fixed seed (set_seed) so results do not depend on draw order."""
import os, sys, io, contextlib, json
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,".."))
PC=os.path.join(ROOT,"code","prism-concept"); C4=os.path.join(PC,"ceiling-v4","sims","ceiling_v4.py")
RES=os.path.join(ROOT,"results"); os.makedirs(RES,exist_ok=True)
def load_c4():
    src=open(C4).read().split('\nif __name__=="__main__":')[0]; assert src.count("pitch=44000*")==1
    src=src.replace("pitch=44000*","pitch=EDGE_UM*")
    g={"__file__":C4,"__name__":"c4_pg3","EDGE_UM":44000.0}
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(src,C4,"exec"),g)
    oc=g["cool"]; SF={"f":1.0}; g["_SF"]=SF
    def cool(n): d=dict(oc(n)); d["g_side"]=d.get("g_side",0.0)*SF["f"]; return d
    g["cool"]=cool; return g
def set_seed(g,seed):
    """Fresh fixed seed for both random streams (link model redesign.rng, simulate.rng). Also clears the result cache."""
    for name,m in list(sys.modules.items()):
        if name in ("redesign","simulate") and hasattr(m,"rng"): m.rng=np.random.default_rng(seed)
    g["_C"].clear()
def known_knobs():
    return json.load(open(os.path.join(PC,"ceiling-v4","results","ceiling_v4.json")))["results"]

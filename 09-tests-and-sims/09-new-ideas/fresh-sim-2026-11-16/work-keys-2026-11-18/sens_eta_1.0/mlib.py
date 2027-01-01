# model loader (same pattern as gen25_projection.py: work-merged ceiling_v4, per-call fixed RNG) + helpers
import os, json, math, time, sys
H="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"
C4=os.path.join(H,"work-merged","prism-concept","ceiling-v4","sims","ceiling_v4.py")
def load():
    G={"__file__":C4,"__name__":"c4"}
    exec(compile(open(C4).read().split('\nif __name__=="__main__":')[0],C4,"exec"),G)
    return G

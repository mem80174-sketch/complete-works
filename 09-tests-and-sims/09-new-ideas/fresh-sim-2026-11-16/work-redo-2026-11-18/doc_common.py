# -*- coding: utf-8 -*-
import json, sys, subprocess, collections
from pathlib import Path
WR=Path(__file__).resolve().parent; FS=WR.parent; sys.path.insert(0,str(WR))
import c_media as C, c_places as P, c_inv as I, fixes as FXM
sys.path.insert(0,str(FS/"work-space-2026-11-18")); import content as SPC
R=lambda n: json.load(open(WR/f"results/{n}.json"))
M=R("media"); S=R("media_stack"); RK=R("media_rank"); G=R("gaps"); PK=R("place_pack"); CK=R("checks_redo"); IDX=R("ideas_index")
PS=R("place_sim") if (WR/"results/place_sim.json").exists() else None
ST1=R("pkg_stage1")
TS=subprocess.run(["date","+%-I:%M %p"],capture_output=True,text=True).stdout.strip()+" PT 18 Nov 2026"
def T(h,rows):
    s="| "+" | ".join(h)+" |\n|"+"|".join("---" for _ in h)+"|\n"
    for r in rows: s+="| "+" | ".join(str(x).replace("|","/") for x in r)+" |\n"
    return s+"\n"
def f0(x): return f"{x:,.0f}"
def f1(x): return f"{x:,.1f}"
def f2(x): return f"{x:,.2f}"
def box(lines): return "> **Simple version**\n"+"\n".join("> "+l for l in lines)+"\n\n"
MEDIA_DOC="HEATING-COOLING-MEDIA-2026-11-18.md"; INV_DOC="REDO-ALL-INVENTIONS-2026-11-18.md"; REP_DOC="FULL-REPORT-REDO-2026-11-18.md"; Q_DOC="CPU-OPEN-PROBLEMS-2026-11-18.md"; SUM_DOC="MORNING-SUMMARY-2026-11-18.md"
def top(key,n=5):
    return [r for r in RK[key]["top"][:n]]
def topnames(key,n=3): return "; ".join(f'{r["name"]} ({r["score"]})' for r in RK[key]["top"][:n])

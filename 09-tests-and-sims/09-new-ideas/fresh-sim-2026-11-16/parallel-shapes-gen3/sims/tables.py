#!/usr/bin/env python3
"""Build markdown tables from results/*.json (no new numbers). Writes ../results/TABLES.md"""
import os,json
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","results"); L=[]
def J(n):
    p=os.path.join(R,n); return json.load(open(p)) if os.path.exists(p) else None
t1=J("t1_tower_shapes.json")
if t1:
    rows=t1["rows"]; cases=("Gen-1|today","Gen-2|near","Gen-2|ceiling")
    L.append("## T1 tower footprint shapes (seed 3101; repeat seed 3102 shown when different)\n")
    L.append("| Shape | Footprint mm² | Edge / cooled side mm | "+" | ".join(f"{c} pkg TB/s (vs square)" for c in cases)+" |"); L.append("|---"*(3+len(cases))+"|")
    names=list(t1["variants"].keys())
    for nm in names:
        v=t1["variants"][nm]; cells=[]
        for c in cases:
            a=rows.get(f"3101|{c}|{nm}"); b=rows.get(f"3101|{c}|square"); a2=rows.get(f"3102|{c}|{nm}")
            if not a or "pkg_TBs" not in a: cells.append("n/a"); continue
            s=f"{a['pkg_TBs']:,.1f} ({100*(a['pkg_TBs']/b['pkg_TBs']-1):+.1f} %)"
            if a2 and a2.get("pkg_TBs")!=a["pkg_TBs"]: s+=f" [seed 3102: {a2.get('pkg_TBs')}]"
            cells.append(s)
        L.append(f"| {nm} | {v['foot']:.1f} | {v['edge']:.1f} / {v['side']:.1f} | "+" | ".join(cells)+" |")
    L.append("")
t5=J("t5_gen3_gen4.json")
if t5:
    L.append("## T5 Gen-3 / Gen-4 projections and cut-down versions (seed 3201; [repeat 3202] if different)\n")
    L.append("| Set | Tower shape | Towers | Bits/tower | Lane Gb/s | Package TB/s | Package kW | TB/s per pkg kW | x VR NVL72 per kW (6.17) |"); L.append("|---"*9+"|")
    for k,r in t5["rows"].items():
        sd,kind,nm,sh=k.split("|")
        if sd!="3201": continue
        if "pkg_TBs" not in r: L.append(f"| {nm} | {sh} | {r} |||||||"); continue
        r2=t5["rows"].get(f"3202|{kind}|{nm}|{sh}",{}); rep="" if r2.get("pkg_TBs")==r["pkg_TBs"] else f" [3202: {r2.get('pkg_TBs')}]"
        L.append(f"| {nm} | {sh} | {r['towers']} | {r['bits']:,} | {r['rate']} | {r['pkg_TBs']:,.1f}{rep} | {r['pkg_kW']} | {r['TBs_per_pkg_kW']} | {r['TBs_per_pkg_kW']/6.17:.1f}x (package only) |")
    L.append("")
open(os.path.join(R,"TABLES.md"),"w").write("\n".join(L)); print("\n".join(L))

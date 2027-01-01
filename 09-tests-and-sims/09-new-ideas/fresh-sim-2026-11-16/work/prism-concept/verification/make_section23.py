#!/usr/bin/env python3
import json
R=json.load(open("redesign_results.json")); H=R["headline"]; RM=R["roadmap"]
def tbl():
    L=["| ID | Bits | Per-bit rate (Gb/s) | TB/s | In-stack W (memory layers + base die) | of which DRAM layers | Ext. laser W | Total package W (in-stack + laser) | Verdict, 6.0 dB | Verdict, 8.8 dB |",
       "|---|---:|---:|---:|---:|---:|---:|---:|---|---|"]
    for t in "CPM":
        for w in [8192,10240,12288]:
            a=H[f"{t}-{w}/BF"]; b=H[f"{t}-{w}/CB"]
            L.append(f'| {t}-{w} | {w:,} | {a["rate"]} | {a["TBs"]:.3f} | **{a["instack"]}** | {a["dram"]} | {a["laser_W"]} | {a["package"]} | **{a["overall"]}** | {b["overall"]} ({b["instack"]} W) |')
    return "\n".join(L)
def tdetail():
    L=["| ID (6.0 dB) | Lit optical channels | Shaft waveguides @32 λ | Worst-lane launch dBm | Link | Link +FEC | Light absorbed in stack W | Top latch + clock W | Base-die drivers W | In-stack at research DRAM (1.28 pJ/b) W | In-stack at today's HBM2-class DRAM (2.72 pJ/b) W |",
       "|---|---:|---:|---:|---|---|---:|---:|---:|---:|---:|"]
    import math
    for t in "CPM":
        for w in [8192,10240,12288]:
            a=H[f"{t}-{w}/BF"]
            L.append(f'| {t}-{w} | {a["lanes"]:,} | {math.ceil(a["lanes"]/32)} | {a["worst_dBm"]} | {a["link"]} | {a["link"]} | {a["optical"]} | {a["top_latch_clock"]} | {a["base_tx"]} | {a["instack_research"]} | {a["instack_today"]} |')
    return "\n".join(L)
def troad():
    L=["| ID | TB/s | In-stack W (roadmap DRAM, 6.0 dB) | Total package W | Status |","|---|---:|---:|---:|---|"]
    for k,v in RM.items():
        if k.endswith("/BF"): L.append(f'| {k[:-3]} | {v["TBs"]:.3f} | {v["instack"]} | {v["package"]} | future / roadmap embodiment (over 160 W) |')
    return "\n".join(L)
src=open("SECTION23_template.md").read().replace("{{TABLE}}",tbl()).replace("{{DETAIL}}",tdetail()).replace("{{ROAD}}",troad())
open("SECTION23.md","w").write(src); print(src[:400])

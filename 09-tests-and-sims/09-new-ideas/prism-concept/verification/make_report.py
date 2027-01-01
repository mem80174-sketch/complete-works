#!/usr/bin/env python3
"""Builds REPORT.md tables from math_check.json / sim_results.json / verdicts.json, then REPORT.pdf via headless Chrome."""
import json, base64, subprocess, markdown
from pathlib import Path
D=Path(__file__).parent
m=json.load(open(D/"math_check.json")); s=json.load(open(D/"sim_results.json")); v=json.load(open(D/"verdicts.json"))
def t21():
    L=["| ID | TB/s (recomputed) | Doc in-stack W | Recomputed BF in-stack W | Recomputed CB in-stack W | Doc laser W BF | Recomputed BF | Doc CB | Recomputed CB | 200G λ-channels | Shafts @32λ (incl. spares) | Shafts @224G | × HBM4E |","|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for r in m["sec21"]:
        L.append(f'| {r["id"]} | {r["TBs"]:.3f} | {r["doc_instack"]} | {r["instack_BF"]} | **{r["instack_CB"]}** | {r["doc_laser"]} | {r["laser_BF"]} | {r["doc_laser_CB"]} | {r["laser_CB"]} | {r["lambda_channels"]} | {r["shafts_incl_spares"]} | {r["shafts_224G"]} | {r["vs_HBM4E"]} |')
    return "\n".join(L)
def tlink():
    L=["| ID | Budget | Lit lanes | Worst-lane launch needed, dBm (95th pct stack) | Margin vs 100 mW/lane, median / 5th pct (dB) | Laser optical W (per-lane trim) | **Laser electrical W, nominal 15% WPE** (range 12–21%) | Concept-file laser W |","|---|---|---:|---:|---:|---:|---:|---:|"]
    doc={r["id"]:(r["doc_laser"],r["doc_laser_CB"]) for r in m["sec21"]}
    for r in s["links"]:
        o=r["laser_opt_W_trim"] if "laser_opt_W_trim" in r else None
        lo,hi=o/0.21,o/0.12
        L.append(f'| {r["id"]} | {r["budget"]} | {r["active"]} | {r["req_dBm_p95"]} | {r["margin_med"]} / {r["margin_p5"]} | {o} | **{r["laser_elec_W_trim"]}** ({lo:.0f}–{hi:.0f}) | {doc[r["id"]][0 if r["budget"]=="BF" else 1]} |')
    return "\n".join(L)
def ttherm():
    L=["| ID / budget | Optical heat in stack W | I/O electronics W (nominal) | **In-stack total W, nominal** (low–high) | Doc in-stack W | W/cm² (121 mm² die) | DRAM+I/O at 0.83–4.7 pJ/bit (W) | pJ/bit allowed for 40 W |","|---|---:|---:|---:|---:|---:|---:|---:|"]
    doc={r["id"]:r["doc_instack"] for r in m["sec21"]}
    for k,t in s["thermal"].items():
        L.append(f'| {k} | {t["optical_heat"]} | {t["io_nom"]} | **{t["instack_nom"]}** ({t["instack_range"][0]}–{t["instack_range"][1]}) | {doc[k.split("/")[0]]} | {t["instack_nom"]/1.21:.0f} | {t["dram_lo"]:.0f}–{t["dram_hi"]:.0f} | {v[k]["pJ_per_bit_allowed_for_40W"]} |')
    return "\n".join(L)
def tverd():
    L=["| Version | 6.0 dB (BF): link / link+FEC / thermal → **overall** | 8.8 dB (CB): link / link+FEC / thermal → **overall** |","|---|---|---|"]
    for t in "CPM":
        for w in [8192,12288,16384]:
            a=v[f"{t}-{w}/BF"]; b=v[f"{t}-{w}/CB"]
            L.append(f'| {t}-{w} | {a["link"]} / {a["link_with_FEC"]} / {a["thermal"]} → **{a["overall"]}** | {b["link"]} / {b["link_with_FEC"]} / {b["thermal"]} → **{b["overall"]}** |')
    return "\n".join(L)
def txt():
    L=["| Configuration (106 GBd PAM4, ±50 GHz laser grid error) | Median penalty dB | 95th pct dB | Share of trials with eye closed |","|---|---:|---:|---:|"]
    for k,x in s["xt"].items():
        f=lambda q: "closed" if q>=99 else f"{q:.2f}"
        L.append(f'| {k} | {f(x["median"])} | {f(x["p95"])} | {x["frac_closed"]:.0%} |')
    return "\n".join(L)
def ttime():
    tm=s["timing"]; L=["| Case | Median skew ps | 99.9th pct ps | ÷ 18 Gb/s bit (55.6 ps) | ÷ 16 Gb/s bit (62.5 ps) | ÷ 200G PAM4 UI (9.4 ps) | ÷ 8:1 word clock (500 ps) |","|---|---:|---:|---:|---:|---:|---:|"]
    for k in ["unequalised 0/1 only","unequalised 0/1 + lateral","fold-equalised"]:
        x=tm[k]; L.append(f'| {k} | {x["p50"]:.1f} | {x["p99.9"]:.1f} | {x["frac_of_18 Gb/s bit"]:.0%} | {x["frac_of_16 Gb/s bit"]:.0%} | {x["frac_of_200G PAM4 UI"]:.0%} | {x["frac_of_8:1 word @16G"]:.1%} |')
    return "\n".join(L)
src=open(D/"REPORT_template.md").read()
for k,f in {"{{T21}}":t21,"{{TLINK}}":tlink,"{{TTHERM}}":ttherm,"{{TVERD}}":tverd,"{{TXT}}":txt,"{{TTIME}}":ttime}.items(): src=src.replace(k,f())
open(D/"REPORT.md","w").write(src)
html=markdown.markdown(src,extensions=["tables","fenced_code"])
for png in sorted(D.glob("chart*.png")):
    html=html.replace(f'src="{png.name}"',f'src="data:image/png;base64,{base64.b64encode(png.read_bytes()).decode()}"')
css="body{font-family:DejaVu Sans,Arial,sans-serif;font-size:10.5px;margin:18px;line-height:1.35}table{border-collapse:collapse;margin:6px 0;font-size:9px}td,th{border:1px solid #999;padding:2px 4px}th{background:#eee}img{max-width:100%}h1{font-size:18px}h2{font-size:15px;border-bottom:1px solid #ccc}h3{font-size:12.5px}code{font-size:9px}"
(D/"REPORT.html").write_text(f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>{html}</body></html>")
r=subprocess.run(["google-chrome","--headless","--no-sandbox","--disable-gpu","--no-pdf-header-footer",f"--print-to-pdf={D/'REPORT.pdf'}",f"file://{D/'REPORT.html'}"],capture_output=True,text=True)
print(r.returncode,(D/"REPORT.pdf").stat().st_size)

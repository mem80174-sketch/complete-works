#!/usr/bin/env python3
"""Regenerates top50-money-potential.png from the scoreboard table in MASTER-IMPROVE-LIST.md (single source of truth)."""
import re,os,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
H=os.path.dirname(os.path.abspath(__file__)); s=open(os.path.join(H,"MASTER-IMPROVE-LIST.md")).read
blk=s.split("### 2.1 Scoreboard")[1].split("### 2.2")[0]
rows=[(int(m[0]),m[1].strip,int(m[2]),m[3]) for m in re.findall(r"^\| (\d+) \| ([^|]+) \| [^|]+ \| (\d) \|.*\| \*\*(IMPROVE|REINVENT)\*\* \|$",blk,re.M)]
assert [r[0] for r in rows]==list(range(1,51)),len(rows)
col={5:"#1f4e79",4:"#2e75b6",3:"#5b9bd5",2:"#9dc3e6",1:"#c6dbef"}
fig,ax=plt.subplots(figsize=(10,14)); y=list(range(len(rows)))[::-1]
bars=ax.barh(y,[r[2] for r in rows],color=[col[r[2]] for r in rows])
for bb,r in zip(bars,rows):
    if r[3]=="REINVENT": bb.set_hatch("///"); bb.set_edgecolor("#b03a2e")
from matplotlib.patches import Patch
ax.legend(handles=[Patch(facecolor="#5b9bd5",label="IMPROVE: license into an existing product"),Patch(facecolor="#5b9bd5",hatch="///",edgecolor="#b03a2e",label="[R] REINVENT: project builds the version")],loc="lower right",fontsize=7)
ax.set_yticks(y); ax.set_yticklabels([f"#{r[0]}  {r[1]}"+(" [R]" if r[3]=="REINVENT" else "") for r in rows],fontsize=7)
for yy,r in zip(y,rows): ax.text(r[2]+0.05,yy,str(r[2]),va="center",fontsize=6)
ax.set_xlim(0,5.4); ax.set_ylim(-0.7,len(rows)-0.3); ax.set_xlabel("Money potential (estimate, 1-5)"); ax.set_title("Top 50 uses of the methods\nby money potential",fontweight="bold")
for sp in ("top","right"): ax.spines[sp].set_visible(False)
fig.text(0.01,0.005,"Private. 16 Nov 2026 PT (final recheck; 5:11 PM decisions and 7:09 PM IMPROVE/REINVENT marks applied). Estimates of licensing/sale upside. Not legal advice. Nothing filed.",fontsize=6)
fig.subplots_adjust(left=0.52,right=0.97,top=0.95,bottom=0.04); fig.savefig(os.path.join(H,"top50-money-potential.png"),dpi=110); print(len(rows),"rows")

import json, os, math
from pathlib import Path
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, numpy as np
HERE=Path(__file__).resolve().parent; CH=HERE/"charts"; B=json.load(open(HERE/"results/bio_sim.json"))
plt.rcParams.update({"font.size":8,"axes.spines.top":False,"axes.spines.right":False})
# b1 murray
fig,axs=plt.subplots(1,2,figsize=(10,3.3)); T=B["B1_murray_tree"]; x=[r["tier"] for r in T]
for key,lab,col in (("dp_n3.0","Murray n=3 tree","#3a7d5c"),("dp_n2.0","n=2 (area preserving)","#7a9cc6"),("dp_uniform_tree","uniform-diameter tree","#c44"),("dp_straight_parallel","straight parallel channels","#b08a4a")):
    axs[0].plot(range(5),[r[key] for r in T],marker="o",ms=3,label=lab,color=col)
axs[0].set_yscale("log"); axs[0].set_xticks(range(5)); axs[0].set_xticklabels(x,fontsize=6.5); axs[0].set_ylabel("manifold pressure drop, Pa (same channel volume)"); axs[0].legend(fontsize=6)
ns=[1.5,2.0,2.33,2.5,3.0,3.5,4.0]
for r,c in zip(T[:3],("#3a7d5c","#7a9cc6","#b08a4a")):
    v=[r[f"dp_n{n}"] for n in ns]; axs[1].plot(ns,np.array(v)/min(v),marker="o",ms=3,label=r["tier"],color=c)
axs[1].set_xlabel("branching exponent n"); axs[1].set_ylabel("pressure drop / best"); axs[1].set_title("Best n: 3 when laminar (small tiers), 2.3 to 2.5 when turbulent",fontsize=7.5); axs[1].legend(fontsize=6)
fig.suptitle("Chart B1. Murray's-law tree manifold: 12 to 42x lower pressure drop than a uniform tree; 8 to 28x lower than straight parallel channels",fontsize=8.5); fig.tight_layout(); fig.savefig(CH/"b1_murray.png",dpi=130); plt.close(fig)
# b2 venation
fig,ax=plt.subplots(figsize=(7,3.2)); ps=[0.01,0.02,0.05,0.10]
for r in B["B3_venation"]: ax.plot([p*100 for p in ps],[r[f"served_p{p}"]*100 for p in ps],marker="o",ms=3,label=f'{r["design"]} (length x{r["length_vs_tree"]})')
ax.set_xlabel("channels failed at random, percent"); ax.set_ylabel("terminals still served, percent"); ax.legend(fontsize=6); ax.set_title("Chart B2. Leaf-vein loops: +22 percent channel length keeps 99 percent served at 5 percent failures (tree: 55 percent)",fontsize=8)
fig.tight_layout(); fig.savefig(CH/"b2_veins.png",dpi=130); plt.close(fig)
# b3 phyllotaxis
GA=math.pi*(3-math.sqrt(5)); N=200; i=np.arange(N)+0.5; r=np.sqrt(i/N); th=i*GA
fig,axs=plt.subplots(1,3,figsize=(10,3.2))
axs[0].scatter(r*np.cos(th),r*np.sin(th),s=4); axs[0].set_aspect("equal"); axs[0].set_title("137.5 degree (sunflower), N=200",fontsize=8)
s=int(round(math.sqrt(N*4/math.pi))); xs=(np.arange(s)+0.5)/s*2-1; P=np.array([(a,b) for a in xs for b in xs if a*a+b*b<=1]); axs[1].scatter(P[:,0],P[:,1],s=4,color="#c44"); axs[1].set_aspect("equal"); axs[1].set_title("square grid",fontsize=8)
rows=B["B4_phyllotaxis"][:2]; lab=[f'N={r["N"]}' for r in rows]; xx=np.arange(2)
axs[2].bar(xx-0.2,[r["sunflower (137.5 deg)"]["peak_sidelobe"] for r in rows],0.2,label="sunflower",color="#3a7d5c"); axs[2].bar(xx,[r["square grid"]["peak_sidelobe"] for r in rows],0.2,label="square",color="#c44"); axs[2].bar(xx+0.2,[r["hex grid"]["peak_sidelobe"] for r in rows],0.2,label="hex",color="#b08a4a")
axs[2].set_xticks(xx); axs[2].set_xticklabels(lab); axs[2].set_ylabel("peak sidelobe (1 = grating lobe)"); axs[2].legend(fontsize=6)
fig.suptitle("Chart B3. Golden-angle placement: no grating lobes (0.24 to 0.38 vs about 1); coverage is no better than a grid",fontsize=8.5); fig.tight_layout(); fig.savefig(CH/"b3_phyllo.png",dpi=130); plt.close(fig)
# b4 helix angle
fig,axs=plt.subplots(1,3,figsize=(10,3.1)); a=np.linspace(5,85,300)
tm=[max(1/math.sin(math.radians(x))**2,1/(2*math.cos(math.radians(x))**2)) for x in a]; tb=min(tm)
axs[0].plot(a,np.array(tm)/tb,color="#7a9cc6"); axs[0].set_ylim(0,6); axs[0].axvline(54.74,color="k",ls="--",lw=0.7); axs[0].set_xlabel("winding angle, deg"); axs[0].set_ylabel("wall thickness / best"); axs[0].set_title("wound pressure wall: best 54.7",fontsize=8)
Ex=lambda t,E1,E2,G,nu:1/(math.cos(math.radians(t))**4/E1+(1/G-2*nu/E1)*math.sin(math.radians(t))**2*math.cos(math.radians(t))**2+math.sin(math.radians(t))**4/E2)
axs[1].plot(a,[Ex(t,230,10,5,0.25) for t in a],label="carbon fibre ply, E GPa",color="#3a7d5c"); axs[1].plot(a,[90*math.cos(math.radians(t))**2+1.98 for t in a],label="k in fibre-ice, W/mK",color="#c44"); axs[1].set_xlabel("fibre angle from the axis, deg"); axs[1].legend(fontsize=6); axs[1].set_title("axial stiffness and axial heat fall with angle",fontsize=8)
V=np.sin(np.radians(a))**2*np.cos(np.radians(a)); axs[2].plot(a,V/V.max(),color="#b08a4a"); axs[2].axvline(54.74,color="k",ls="--",lw=0.7); axs[2].set_xlabel("helix angle, deg"); axs[2].set_ylabel("enclosed volume / max"); axs[2].set_title("fixed-length helix: volume peaks at 54.7 (heart, worms)",fontsize=8)
fig.suptitle("Chart B4. The magic angle and fibre-angle trade-offs",fontsize=9); fig.tight_layout(); fig.savefig(CH/"b4_helix_angles.png",dpi=130); plt.close(fig)
print("ok")

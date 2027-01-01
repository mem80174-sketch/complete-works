import sys, textwrap, importlib.util, shutil, time
from pathlib import Path
BASE=Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16")
sys.path.insert(0,str(Path(__file__).parent))
from data25 import ITEMS
spec=importlib.util.spec_from_file_location("mq",str(BASE/"work-allinv-2026-11-18/make_open_q_cards.py")); G=importlib.util.module_from_spec(spec); spec.loader.exec_module(G)
OUT=BASE/"visuals-sealed25-2026-11-18"; OUT.mkdir(exist_ok=True); G.OUT=OUT
from matplotlib.patches import Rectangle
GREEN="#d6f2d6"; GREEN_INK="#1d5a1d"
def merge(it):
    keys=list(it["opts"]); sc={k:it["A"].index(k)+1+it["B"].index(k)+1 for k in keys}
    order=sorted(keys,key=lambda k:(sc[k],it["A"].index(k)))
    return order,sc
def wrap(s,n): return "\n".join(textwrap.wrap(s,n))
def card(i,it):
    order,sc=merge(it); fig,ax=G.new_fig
    ax.add_patch(Rectangle((0,1848),1080,72,facecolor=G.HEADER,edgecolor='none',zorder=2))
    G.txt(ax,540,1884,f"YOUR PICK {i} OF 25   ({it['id']})",18,weight='bold',color=G.WHITE)
    G.txt(ax,540,1790,it["title"],34,weight='bold')
    # green box
    h=330; y=1700-h
    G.rbox(ax,64,y,952,h,GREEN,radius=18)
    G.txt(ax,88,1700-30,"FROM YOUR IDEAS  (your words)",13,ha='left',weight='bold',color=GREEN_INK)
    body="\n\n".join(wrap("- "+q,66) for q in it["quotes"])
    G.txt(ax,88,1700-60,body,17,ha='left',va='top')
    # options
    top=y-30; bh=300
    for n,k in enumerate(order):
        lab="ABC"[n]; text,tested=it["opts"][k]; by=top-bh-n*(bh+22)
        G.rbox(ax,64,by,952,bh,G.YEL if n==0 else G.GREY,radius=18,lw=2.4)
        G.rbox(ax,84,by+bh-76,64,56,G.HEADER,radius=12)
        G.txt(ax,116,by+bh-48,lab,28,weight='bold',color=G.WHITE)
        tag="  (best-ranked)" if n==0 else ""
        G.txt(ax,166,by+bh-48,f"Option {lab}{tag}",16,ha='left',weight='bold',color=G.MUTED)
        G.txt(ax,88,by+bh-96,wrap(text,58),19,ha='left',va='top',weight='bold')
        G.txt(ax,88,by+60,wrap(tested,74),14,ha='left',va='top',color=G.MUTED,style='italic')
    ft="Pick A, B or C, or tweak one. More or fewer options is fine."
    if it["left"]: ft+="\nAlso: "+it["left"]
    G.txt(ax,540,150,ft,19,style="italic")
    return G.save(fig,f"sealed25-{i:02d}-{it['id']}.png")
def main:
    paths=[]; rows=[]
    for i,it in enumerate(ITEMS,1):
        paths.append(card(i,it)); order,sc=merge(it); rows.append((i,it,order,sc))
    # markdown
    L=[]
    L+=["# SEALED-25 answered with combos of the own ideas (18 Nov 2026, evening PT)","",
    "Built from the words only. Items are named by neutral label. The sealed file was not opened, edited or rerun (`rb_sealed.py` not run); claims v9-v11 untouched (md5 checked). 'Stealing' item (SH2) dropped per : noted only as an **counsel-call item**.","",
    "## The rules for Syldrun (verbatim, logged)","",
    "-  (): \"?\"",
    "-  (): \".\"",
    "-  /  (): \"\" / \"In carda\" (cards).","",
    "## How it was run","",
    "- **Lane A (Syldrun, the software method):** coordinate descent, knob order set by priority (speed and accuracy first, then safety, then cost), worst case first, keep the top 3. Where a model exists it was run as in the earlier races; where none exists (rules, business, naming choices) Lane A ranks the ideas by the stated priority order.",
    "- **Lane B:** same four rules, independent ranking (exhaustive scan or Bayesian search where a model exists; safety-first reading of the words elsewhere).",
    "- **Merge:** Borda count of both lanes' ranks; ties go to Lane A. Option A on each card is the merged best. Every option is built only from the ideas and words.",
    "- **Models run this pass (fresh):** coldest-stage with and without wires; diamond-replacement film (the materials only); orbital-block loop limit; power-island heat value and lift. Others reuse existing race results (Group-2 report, software optimal amounts).",
    "- **Honest limits:** stand-in numbers `(A)`, not measurements. Where a higher-scoring option exists that is not built from the words, it is left out (G2-2, G2-3, G2-4 each have one in the sealed file; they stay optional-only unless selection open them by number). Counsel judges inventorship; the pick establishes the contribution, it does not guarantee it.","",
    "## Result","",
    f"- **25 of 25** now have a ranked top-3 built from the words, ready for the pick (cards made).",
    f"- **{sum(1 for it in ITEMS if it['kind']=='DIRECT')}** are DIRECT (the words nearly settle it; Option A is a restatement plus a test): "+", ".join(it['id'] for it in ITEMS if it['kind']=='DIRECT')+".",
    f"- **{sum(1 for it in ITEMS if it['kind']=='COMBO')}** are COMBO (a real choice among the ideas): "+", ".join(it['id'] for it in ITEMS if it['kind']=='COMBO')+".",
    f"- **{sum(1 for it in ITEMS if it['left'])}** keep one hint-free leftover question (below).","",
    "## Items, options and lane comparison",""]
    for i,it,order,sc in rows:
        L+=[f"### {i}. {it['id']}: {it['title']}  [{it['kind']}]","","The ideas used:"]+[f"- {q}" for q in it["quotes"]]+[""]
        for n,k in enumerate(order):
            t,te=it["opts"][k]; L.append(f"- **Option {'ABC'[n]}**: {t}  _({te})_")
        la=" > ".join("ABC"[order.index(k)] for k in it["A"]); lb=" > ".join("ABC"[order.index(k)] for k in it["B"])
        L+=["",f"Lane A order (in final letters): {la}. Lane B order: {lb}. Agree on #1: {'yes' if it['A'][0]==it['B'][0] else 'no'}.",""]
        if it["left"]: L+=[f"Leftover (hint-free): {it['left']}",""]
    L+=["## Hint-free leftover questions","" ]+[f"- {it['id']}: {it['left']}" for it in ITEMS if it['left']]
    L+=["","## Also asked (): ?","",
    "Plain answer, not legal advice: the code on record written or commissioned is the as copyright (the owner owns the software the owner directs and keeps its files). For patents, an invention needs a human who conceived it; software output alone can't be named as inventor. The choices, ideas and picks (like the ones on these cards) are what count as the contribution, so picking and shaping the results matters. Whether a specific output is patentable or whose it is stays a question for counsel (counsel call).","",
    "## counsel-call item (not a card)","","- SH2: whether holding another side's copy counts as 'stealing' (dropped from the list per ; kept here for the call).","",
    "## Files touched","","- New: this file, `visuals-sealed25-2026-11-18/` (25 cards), `work-sealed25-2026-11-18/` (scripts, t25.json).",
    "- Rerun note: `diamond_lanes.py` was run once by accident at import (rewrote `ck/diamond_lanes.json` and `ck/diamond.store`); both were restored by rerunning from the original empty state; the store matches its `.prev` byte for byte. Backups in `work-sealed25-2026-11-18/bak/`.",""]
    out=BASE/"SEALED-25-ANSWERED-2026-11-18.md"
    if out.exists: shutil.copy(out,str(out)+".pre-"+time.strftime("%H%M%S"))
    out.write_text("\n".join(L))
    print("\n".join(str(p) for p in paths)); print(out)
main

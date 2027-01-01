#!/usr/bin/env python3
"""Hint-free final open-question cards (3 after ). Problem only; the parts are '?'."""
import importlib.util
from pathlib import Path
src="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/visuals-cpu-open-2026-11-18/make_cpu_cards.py"
spec=importlib.util.spec_from_file_location("cc",src); cc=importlib.util.module_from_spec(spec); spec.loader.exec_module(cc)
G=cc.G; G.OUT=Path(__file__).resolve.parent
from matplotlib.patches import Rectangle
new_fig,rbox,txt,arrow,section_label,footer,save=G.new_fig,G.rbox,G.txt,G.arrow,G.section_label,G.footer,G.save
GREY,YEL,SOFT,MUTED=G.GREY,G.YEL,G.SOFT,G.MUTED
given,yellow=cc.given,cc.yellow
def header(ax,num,title):
    ax.add_patch(Rectangle((0,1848),1080,72,facecolor=G.HEADER,edgecolor='none',zorder=2))
    txt(ax,540,1884,f"OPEN QUESTION {num} OF 3",18,weight='bold',color=G.WHITE)
    txt(ax,540,1780,title,36,weight='bold')
def row(ax,y,labels,qidx=):
    n=len(labels); w=(952-(n-1)*30)/n
    for i,l in enumerate(labels):
        x=64+i*(w+30); c=YEL if i in qidx else GREY
        rbox(ax,x,y,w,130,c,radius=16); txt(ax,x+w/2,y+65,l,22,weight='bold')
def card(num,title,settled,labels,qidx,note,question,boxes,foot,fname,h=230):
    fig,ax=new_fig; header(ax,num,title)
    y=given(ax,settled,h); section_label(ax,y-50,"THE SITUATION")
    by=y-230; row(ax,by,labels,qidx); txt(ax,540,by-55,note,17,color=MUTED)
    txt(ax,540,800,question,24,weight='bold')
    if len(boxes)==1: yellow(ax,170,430,740,230,boxes[0])
    else: yellow(ax,64,430,460,230,boxes[0],52); yellow(ax,556,430,460,230,boxes[1],52)
    footer(ax,foot); return save(fig,fname)
cards=[
 (1,"Making the diamond replacement","Cubic BAs thin film is your word for what replaces diamond.\nAlways keep it yours. Organic and non-organic molecule designs.",
  ["your\nreplacement","how it\nis made","heat path\nfilm"],(1,),"Your materials tests are done;\nthe making step is not in your words.",
  "How would your diamond replacement\nbe made?",["YOUR way of making it is"],"How is your diamond replacement made?","c2-open-1-diamond-replacement-making.png"),
 (2,"Proof the lock can't be broken","Encryption, safety, privacy, hack and break proof.\nSealed zone locked from both sides. Keys, locks and clocks.",
  ["your\nlock","what shows\nit holds","you\naccept it"],(1,2),"A test can show a lock held against what was tried,\nnot against everything.",
  "What would you accept as proof\nthe lock can't be broken?",["YOU accept"],"What proof of the lock do you accept?","c2-open-2-lock-proof.png"),
 (3,"Which inventions are for AI","You asked to combine everything with the software\nto see if you can invent new or better AI/SI.",
  ["memory, CPU,\nsoftware","cooling,\nmaterials","fab park,\nothers"],(1,2),"The first group is marked for AI use in your words.\nFor the other two your words do not say.",
  "Should the cooling and materials,\nand the fab park and others, be marked for AI use?",["Cooling + materials:\nyes / no","Fab park + others:\nyes / no"],"Which of your inventions are marked for AI use?","c2-open-3-ai-use-scope.png"),
]
if __name__=="__main__":
    for c in cards:
        if c[0] != 3: print(card(*c))  # card 3 (AI-use) answered YES, : not regenerated

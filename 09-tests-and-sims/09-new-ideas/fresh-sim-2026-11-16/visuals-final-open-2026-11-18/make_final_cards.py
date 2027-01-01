#!/usr/bin/env python3
"""Hint-free final open-question cards (8). Problem only; the parts are '?'."""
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
    txt(ax,540,1884,f"FINAL OPEN QUESTION {num} OF 8",18,weight='bold',color=G.WHITE)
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
 (1,"Holding 0 and 1 at once","Quantum anything is in scope and must be yours.\nYour HoldGate and latches hold one definite 0 or 1.",
  ["0","0 and 1\ntogether","1"],(1,),"The middle one must stay both, untouched, longer than one step takes.",
  "What would hold a 0 and a 1 at once\nwithout being disturbed?",["YOUR holder is"],"What holds a 0 and a 1 at the same time?","final-open-1-qubit-holder.png"),
 (2,"Fixing a qubit's own errors","Self diagnostic and fixes. Failsafes on all things.\nWatch for outside interference and cut it off.",
  ["qubit","error\nhappens","fixed"],(1,),"A qubit can't be copied or read directly to check it.",
  "How would a qubit's own error\nbe caught and then fixed?",["Caught by","Fixed by"],"How is a qubit's own error caught and fixed?","final-open-2-qubit-errors.png"),
 (3,"The coldest stage","Your cooling, cold-site, cold-store and freezer combos\nhandle the warm and middle stages.",
  ["room","cold","coldest\n(near zero)"],(2,),"The last stage must reach about 10 to 20 thousandths of a degree above absolute zero.",
  "What would make the coldest stage\nsmaller or cheaper?",["YOUR coldest stage is"],"What makes the coldest stage smaller or cheaper?","final-open-3-coldest-stage.png"),
 (4,"Storing a quantum state","Your central store and HoldGate keep normal 0s and 1s.\nAny quantum tech is in scope.",
  ["quantum\nstate","store it","use it\nlater"],(1,),"The stored state must stay intact and can't be backed up by copying.",
  "Do you want to store quantum states,\nand what would hold them?",["Want it? yes / no","Held by"],"Do you store quantum states, and in what?","final-open-4-quantum-memory.png"),
 (5,"Single-photon source and detector","In scope. Your LED, laser, pulsed and gated sources,\ndetector plus latch and timing alignment are settled.",
  ["source","one photon\nat a time","detector"],(0,2),"One photon out at a time, and each single arrival counted.",
  "What kind of single-photon source\nand detector do you want?",["Source kind","Detector kind"],"What kind of single-photon source and detector?","final-open-5-photon-source-detector.png"),
 (6,"What to sense","In scope. Your detector, latch and change-only signal\ncan read whatever you name.",
  ["something\nout there","sensor","your\nreading"],(0,),"The sensor is ready; it needs a target.",
  "What would you sense?",["YOU would sense"],"What would your quantum sensor sense?","final-open-6-what-to-sense.png"),
 (7,"What the original six run for","Worst, middle and best cases, for each place and climate.\n(Vehicle, fibre-ice module, hull, power island,\norbital blocks, fab park.)",
  ["one of\nthe six","job it\ndoes","how long\nit lasts"],(1,2),"Each of the six needs a job and a working life.",
  "What is each of the original six\nto run for, and for how long?",["Runs for","For how long"],"What does each of the six run for, and how long?","final-open-7-original-six-duty.png",250),
 (8,"Who may open the sealed file","Your secrets stay hidden and returned. Always yours.\nRight now it's closed to everyone.",
  ["sealed\nfile","who opens\nit later","when"],(1,2),"Choices: counsel only, you after you answer, or never.",
  "Who may open the sealed file later?",["YOUR choice"],"Who may open the sealed file?","final-open-8-sealed-file.png"),
]
if __name__=="__main__":
    for c in cards: print(card(*c))

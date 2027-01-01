import importlib.util
from pathlib import Path
spec=importlib.util.spec_from_file_location("fc","make_final_cards.py"); fc=importlib.util.module_from_spec(spec); spec.loader.exec_module(fc)
G=fc.G; txt=G.txt; rbox=G.rbox
GREEN="#d6f2d6"
def done_box(ax,body,height=300):
    y=1710-height
    rbox(ax,64,y,952,height,GREEN,radius=18)
    txt(ax,88,1710-34,"DONE  (answered by your ideas)",13,ha='left',weight='bold',color='#1d5a1d')
    txt(ax,540,y+height/2-14,body,18)
    return y
fc.given=lambda ax,body,h=300: done_box(ax,body,300)
done={
2:"Errors in the control side: failsafes on all things,\nself diagnostic and fixes, outside-interference cutoff,\n3-brain vote. Readout and data path are protected.\nOPEN: the qubit's own errors.",
3:"Room-temp and middle cooling: your cooling, cold-site,\ncold-store and freezer combos, tuned per place\nand climate. Superfluid test was run.\nOPEN: the coldest stage (near absolute zero).",
5:"In scope and yours. Your LED, laser, pulsed and gated\nsources, detector plus latch, and timing alignment\nare all set for the classical side.\nOPEN: which kind of single-photon source and detector.",
6:"In scope and yours. Your detector, latch and\nchange-only signal can read any target you name.\nOPEN: the target to sense.",
8:"Secrets hidden and returned, always yours.\nClosed to everyone by default. Nothing leaves\nwithout your OK.\nOPEN: who may open it later.",
}
for c in fc.cards:
    if c[0] in done:
        c=list(c); c[2]=done[c[0]]; c[9]=c[9].replace(".png","-partly.png")
        print(fc.card(*c))

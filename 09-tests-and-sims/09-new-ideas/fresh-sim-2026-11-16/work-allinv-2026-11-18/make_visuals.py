import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
D='/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/visuals-open-2026-11-18/'
GREY="#d9dde3"; YEL="#fff3b0"; BLU="#cfe3ff"
def fig(title,q):
    f,a=plt.subplots(figsize=(9,5.2),dpi=130); a.set_xlim(0,10); a.set_ylim(0,6); a.axis('off')
    a.text(5,5.65,title,ha='center',va='center',fontsize=15,weight='bold'); a.text(5,0.35,q,ha='center',va='center',fontsize=12,style='italic',wrap=True)
    return f,a
def box(a,x,y,w,h,t,c=GREY,fs=11,bold=False):
    a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.04,rounding_size=0.12",fc=c,ec="#444",lw=1.2)); a.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=fs,weight='bold' if bold else 'normal')
def arrow(a,x1,y1,x2,y2): a.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='-|>',mutation_scale=18,lw=1.6,color="#333"))
# 1 command list
f,a=fig("Open item 1: the command list","Which vendor commands are on YOUR chip's list, and what number does each get?")
ex=["add two numbers","multiply two numbers","load from memory","store to memory","divide"]
a.text(2.4,5.05,"Vendor commands (examples)",ha='center',fontsize=11); a.text(7.6,5.05,"On YOUR chip's list?",ha='center',fontsize=11)
for i,t in enumerate(ex):
    y=4.1-i*0.75; box(a,0.9,y,3.0,0.55,t,GREY); arrow(a,4.0,y+0.27,5.5,y+0.27); box(a,5.6,y,1.0,0.55,"yes / no ?",YEL,fs=10); box(a,6.8,y,1.2,0.55,"number ?",YEL,fs=10)
f.savefig(D+"open-01-command-list.png"); plt.close(f)
# 2 what each becomes
f,a=fig("Open item 2: what a vendor command becomes","On YOUR chip, what does each of these other commands turn into?")
a.text(2.4,5.05,"Vendor command (examples)",ha='center',fontsize=11); a.text(7.6,5.05,"YOUR chip",ha='center',fontsize=11)
for i,t in enumerate(["compare two numbers","jump to another place","wait for the other side","convert a number format"]):
    y=4.0-i*0.9; box(a,0.6,y,3.6,0.6,t,GREY,fs=10); arrow(a,4.3,y+0.3,5.6,y+0.3); box(a,5.7,y,3.3,0.6,"?",YEL,fs=20,bold=True)
f.savefig(D+"open-02-what-each-becomes.png"); plt.close(f)
# 10 prices
f,a=fig("Open item 10: prices","What does each tier cost?")
names=["S1","S2","S3","S4","S5","S6","S7","S8","S9","S10"]
for i,n in enumerate(names):
    x=0.45+i*0.93; h=0.5+i*0.3
    box(a,x,1.1,0.8,h,n,GREY,fs=10,bold=True)
    free=(i<3)
    box(a,x,1.2+h,0.8,0.5,"free" if free else "?",("#d6f5d6" if free else YEL),fs=11 if free else 16,bold=not free)
a.text(5,5.1,"your words: S1 to S3 free worldwide, first middle (S4) free in the US   |   everything else: ?",ha='center',fontsize=10)
f.savefig(D+"open-10-prices.png"); plt.close(f)
# 12 short path
f,a=fig("Open item 12: the short path","How many of the most common commands stay on the short path?")
for i in range(8): box(a,0.5+i*0.62,3.9,0.52,0.5,"cmd",GREY,fs=8)
a.text(3.0,4.7,"commands, most common on the left",ha='center',fontsize=10)
box(a,0.5,1.9,4.2,1.0,"SHORT PATH (close, quick)\nholds: ? commands",YEL,fs=12)
box(a,5.4,1.9,4.0,1.0,"LONG PATH (to the brain)\nall the rest",GREY,fs=12)
arrow(a,2.0,3.8,2.0,3.0); arrow(a,7.0,3.8,7.0,3.0)
f.savefig(D+"open-12-short-path-size.png"); plt.close(f)
# 18 pure version
f,a=fig("Open item 18: your pure version, from the floor up","What is your pure version made of, layer by layer?")
labs=["apps","?","?","?","floor: ?"]
for i,l in enumerate(labs):
    box(a,3.2,4.4-i*0.85,3.6,0.7,l,(BLU if i==0 else YEL),fs=14 if l=="?" else 12,bold=(l=="?"))
a.text(7.2,2.9,"how many layers? ?",fontsize=11)
f.savefig(D+"open-18-pure-version.png"); plt.close(f)
# 19 name
f,a=fig("Open item 19: the platform's name","What do you want the platform to be called?")
box(a,2.5,2.0,5.0,2.2,"HELLO, my name is\n\n?",YEL,fs=22,bold=True)
f.savefig(D+"open-19-platform-name.png"); plt.close(f)

# 4b overflow and exceptions
f,a=fig("Open part of item 4: results that do not fit","What should your chip give in each of these cases?")
a.text(2.4,5.05,"Vendor result (examples)",ha='center',fontsize=11); a.text(7.6,5.05,"YOUR chip gives",ha='center',fontsize=11)
for i,t in enumerate(["too many equal parts needed","too small: what size?","divide by zero"]):
    y=4.0-i*0.9; box(a,0.6,y,3.6,0.6,t,GREY,fs=10); arrow(a,4.3,y+0.3,5.6,y+0.3); box(a,5.7,y,3.3,0.6,"?",YEL,fs=20,bold=True)
f.savefig(D+"open-04-overflow-exceptions.png"); plt.close(f)

# 12b shadow timer ( answered the size; only the timer is left)
f,a=fig("Open part of item 12: how long a command stays on the short side","If the short side runs short of room, how long should a command stay there before it goes back?")
box(a,0.8,3.2,3.0,0.9,"command on the SHORT side",BLU); arrow(a,3.9,3.65,5.6,3.65); box(a,5.7,3.2,3.4,0.9,"goes back after ?",YEL,fs=16,bold=True)
box(a,0.8,1.6,3.0,0.9,"rest on the LONG side",GREY); arrow(a,3.9,2.05,5.6,2.05); box(a,5.7,1.6,3.4,0.9,"comes over after ?",YEL,fs=15,bold=True)
f.savefig(D+"open-12b-shadow-timer.png"); plt.close(f)

#!/usr/bin/env python3
"""Hint-free CPU-core open-question cards (problem only, the parts are '?'). Reuses helpers from the earlier card script."""
import sys, importlib.util
from pathlib import Path
src = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-allinv-2026-11-18/make_open_q_cards.py"
spec = importlib.util.spec_from_file_location("mq", src); mq = importlib.util.module_from_spec(spec); spec.loader.exec_module(mq)
mq.OUT = Path(__file__).resolve.parent
G=mq
new_fig,rbox,txt,arrow,section_label,footer,save=G.new_fig,G.rbox,G.txt,G.arrow,G.section_label,G.footer,G.save
GREY,YEL,BLU,SOFT,MUTED,EDGE=G.GREY,G.YEL,G.BLU,G.SOFT,G.MUTED,G.EDGE
from matplotlib.patches import Rectangle

def header(ax,num,title):
    ax.add_patch(Rectangle((0,1848),1080,72,facecolor=G.HEADER,edgecolor='none',zorder=2))
    txt(ax,540,1884,f"CPU CORE OPEN QUESTION {num}",18,weight='bold',color=G.WHITE)
    txt(ax,540,1780,title,36,weight='bold')

def given(ax,body,height=230):
    y=1710-height
    rbox(ax,64,y,952,height,BLU,radius=18)
    txt(ax,88,1710-34,"ALREADY SETTLED  (your words)",13,ha='left',weight='bold',color='#1a3658')
    txt(ax,540,y+height/2-14,body,19)
    return y

def yellow(ax,x,y,w,h,label,fs=64):
    rbox(ax,x,y,w,h,YEL,radius=20,lw=2.4)
    txt(ax,x+w/2,y+h-38,label,17,color=MUTED)
    txt(ax,x+w/2,y+h/2-14,"?",fs,weight='bold')

def card1:
    fig,ax=new_fig; header(ax,1,"Steps from order to answer")
    y=given(ax,"Your core handles orders like load, store, add, subtract,\nmultiply, divide, compare, jump and wait.\nOrders are sorted by priority.")
    section_label(ax,y-50,"EXAMPLE OF THE SITUATION")
    by=y-230
    rbox(ax,64,by,300,130,GREY,radius=16); txt(ax,214,by+65,"order arrives:\n3 + 4",22,weight='bold')
    arrow(ax,380,by+65,430,by+65)
    rbox(ax,446,by,200,130,YEL,radius=16); txt(ax,546,by+65,"? ... ?",34,weight='bold')
    arrow(ax,662,by+65,712,by+65)
    rbox(ax,728,by,288,130,GREY,radius=16); txt(ax,872,by+65,"7 is ready",22,weight='bold')
    txt(ax,540,by-55,"Something happens between the order and the 7.",17,color=MUTED)
    txt(ax,540,820,"From the moment an order reaches your core\nto the moment the answer is ready,\nwhat happens, step by step?",24,weight='bold')
    yellow(ax,170,430,740,230,"YOUR steps, in order")
    footer(ax,"What are the steps inside your core, in order?")
    return save(fig,"cpu-open-1-steps-order-to-answer.png")

def card2:
    fig,ax=new_fig; header(ax,2,"The math unit")
    y=given(ax,"Your chip gives exact add, subtract, multiply and divide.\nToo big splits into equal parts; too small grows to size;\nrounding is totaled and you keep the whole difference.")
    section_label(ax,y-50,"EXAMPLE OF THE SITUATION")
    by=y-250
    rbox(ax,64,by+100,300,110,GREY,radius=16); txt(ax,214,by+155,"0101  (5)",24,weight='bold')
    rbox(ax,64,by-20,300,110,GREY,radius=16); txt(ax,214,by+35,"0011  (3)",24,weight='bold')
    arrow(ax,380,by+155,470,by+100); arrow(ax,380,by+35,470,by+90)
    rbox(ax,486,by+30,280,130,YEL,radius=16); txt(ax,626,by+95,"?",64,weight='bold')
    arrow(ax,782,by+95,830,by+95)
    rbox(ax,846,by+40,170,110,GREY,radius=16); txt(ax,931,by+95,"1000\n(8)",22,weight='bold')
    txt(ax,540,by-110,"Two numbers go in as 0s and 1s. The sum comes out.",17,color=MUTED)
    txt(ax,540,800,"Inside your math unit, what does your chip do\nto those two numbers to make the sum?",24,weight='bold')
    yellow(ax,170,430,740,230,"YOUR math unit does")
    footer(ax,"What happens between the two numbers going in and the sum coming out?")
    return save(fig,"cpu-open-2-math-unit.png")

def card3:
    fig,ax=new_fig; header(ax,3,"Numbers in use right now")
    y=given(ax,"Your HoldGate latch holds a 0 or a 1\nuntil it changes.")
    section_label(ax,y-50,"EXAMPLE OF THE SITUATION")
    by=y-250
    txt(ax,540,by+170,"The core is working on  A + B  and needs  C  next.",20)
    for i,l in enumerate("ABC"):
        rbox(ax,200+i*250,by,200,120,GREY,radius=16); txt(ax,300+i*250,by+60,l,40,weight='bold')
    txt(ax,540,by-50,"These numbers must be held somewhere close to the math.",17,color=MUTED)
    txt(ax,540,800,"What holds the numbers your core is\nworking on right now?",24,weight='bold')
    yellow(ax,64,430,460,230,"How many at once",56)
    yellow(ax,556,430,460,230,"How big each one is",56)
    txt(ax,540,370,"and where on the core they sit",18,color=MUTED)
    rbox(ax,290,230,500,110,YEL,radius=18); txt(ax,540,285,"?",56,weight='bold')
    footer(ax,"How many numbers does your core hold at once, how big, and where?")
    return save(fig,"cpu-open-3-registers.png")

def card4:
    fig,ax=new_fig; header(ax,4,"Keeping the core in step")
    y=given(ax,"Your links line up to one common timing reference,\nthe gate can open one step early,\nand light fires only on a change.")
    section_label(ax,y-50,"EXAMPLE OF THE SITUATION")
    by=y-260
    for i,(l,x) in enumerate([("part A",64),("part B",404),("part C",744)]):
        rbox(ax,x,by,272,120,GREY,radius=16); txt(ax,x+136,by+60,l,26,weight='bold')
    txt(ax,540,by-60,"All three must finish before the next step can start.",17,color=MUTED)
    txt(ax,540,800,"What keeps part A, part B and part C\nin step with each other inside your core?",24,weight='bold')
    yellow(ax,170,430,740,230,"YOUR core keeps step by")
    footer(ax,"What keeps every part of your core in step?")
    return save(fig,"cpu-open-4-core-timing.png")

def card5:
    fig,ax=new_fig; header(ax,5,"Near memory on the chip")
    y=given(ax,"The most used things stay on the short side, the rest on the\nlong side, and timers send things back. In the software\nthe short side has no limit (\"infinite\").")
    section_label(ax,y-50,"EXAMPLE OF THE SITUATION")
    by=y-290
    rbox(ax,120,by,840,230,SOFT,ec="#888888",radius=18); txt(ax,540,by+200,"the chip (room is limited)",16,color=MUTED)
    rbox(ax,170,by+40,200,120,GREY,radius=14); txt(ax,270,by+100,"core",26,weight='bold')
    rbox(ax,430,by+40,230,120,YEL,radius=14); txt(ax,545,by+100,"short side\n?",24,weight='bold')
    rbox(ax,720,by+40,200,120,GREY,radius=14); txt(ax,820,by+100,"long side\n(towers)",20,weight='bold')
    txt(ax,540,by-50,"On a real chip, the short side needs real room.",17,color=MUTED)
    txt(ax,540,800,"How much room does the short side get,\nand how many steps sit between\nthe core and the towers?",24,weight='bold')
    yellow(ax,64,430,460,230,"Room for the short side",52)
    yellow(ax,556,430,460,230,"Steps before the towers",52)
    footer(ax,"How much room on the chip, and how many steps before the towers?")
    return save(fig,"cpu-open-5-near-memory.png")

def card6:
    fig,ax=new_fig; header(ax,6,"How many cores, how big")
    y=given(ax,"Six sizes per generation. Workstation: bigger power and\nsmaller chips, and both. You said you were not sure\nwhich is better and asked for questions on this part.")
    section_label(ax,y-50,"EXAMPLE OF THE SITUATION")
    by=y-290
    rbox(ax,200,by,680,230,SOFT,ec="#888888",radius=18); txt(ax,540,by+200,"one package (outline only)",16,color=MUTED)
    for i in range(3):
        rbox(ax,260+i*190,by+50,150,110,YEL,radius=12); txt(ax,335+i*190,by+105,"?",40,weight='bold')
    txt(ax,540,by-50,"Package size and heat are limited. Cores must fit.",17,color=MUTED)
    txt(ax,540,800,"For one package, how many cores,\nand how big is each?",24,weight='bold')
    yellow(ax,64,430,460,230,"How many cores",52)
    yellow(ax,556,430,460,230,"How big each core",52)
    footer(ax,"How many cores in a package, and how big is each one?")
    return save(fig,"cpu-open-6-core-count-size.png")

def card7:
    fig,ax=new_fig; header(ax,7,"Your big and small brains")
    y=given(ax,"3 big brains at the top delegate jobs to smaller ones.\nThe small ones filter back when idle. High priority\ntasks stay with the central or side brains.",250)
    section_label(ax,y-50,"EXAMPLE OF THE SITUATION")
    by=y-390
    for i in range(3):
        rbox(ax,230+i*230,by+170,180,110,GREY,radius=55); txt(ax,320+i*230,by+225,"big",24,weight='bold')
    for i in range(6):
        rbox(ax,115+i*145,by,115,90,GREY,radius=12); txt(ax,172+i*145,by+45,"small",16,weight='bold')
    for i in range(3):
        arrow(ax,320+i*230,by+165,540,by+100,lw=1.6,scale=14)
    txt(ax,540,by-50,"Brains are things that sit somewhere and do the deciding.",17,color=MUTED)
    txt(ax,540,800,"What are your big brains and your small brains\nmade of, and where do they sit?",24,weight='bold')
    yellow(ax,64,430,460,230,"Big brains are",52)
    yellow(ax,556,430,460,230,"Small brains are",52)
    footer(ax,"What are the big and small brains made of, and where do they sit?")
    return save(fig,"cpu-open-7-big-small-brains.png")

if __name__=="__main__":
    from PIL import Image
    for f in (card1,card2,card3,card4,card5,card6,card7):
        p=f; im=Image.open(p); print(p.name,im.size,p.stat.st_size)


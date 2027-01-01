import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle, Ellipse
from PIL import Image
C='../crops-/'
AX=1430;TOP=455;BOT=2930;H=BOT-TOP
n=lambda x,y:((x-AX)/H,(BOT-y)/H)
R=[(1430,455),(1650,475),(1800,540),(1880,700),(1935,860),(1965,905),(1970,1020),(1710,1020),(1710,945),(1715,1850),(1760,1860),(1760,1880),(1830,1900),(1830,2090),(1760,2100),(1760,2580),(1765,2580),(1765,2680),(1745,2680),(1720,2780),(1700,2790),(1690,2860),(1630,2915),(1430,2930)]
L=[(1430,455),(1210,475),(1060,540),(990,700),(1030,860),(1020,905),(950,915),(950,975),(1020,980),(1160,980),(1160,945),(1145,1850),(1150,1860),(1150,2580),(1145,2580),(1145,2680),(1160,2680),(1220,2780),(1240,2790),(1250,2860),(1320,2915),(1430,2930)]
xs,ys=zip(*[n(*p) for p in (R+L[::-1])])
fig=plt.figure(figsize=(16,12))
fig.suptitle("WHAT IS BEING ADDED ( +  + ) — the run has NOT started. Nothing here is locked: not count, placement, stack, height, fuel, frame vs engine, or best.",fontsize=11,weight='bold')
def bell(ax,cx,cy,s,col='k',lw=1):
    t=np.linspace(0,1,25); w=0.12+0.38*t**2.2; yy=cy+1.0*s*(1-t)
    ax.fill(np.r_[cx-w*s,(cx+w*s)[::-1]],np.r_[yy,yy[::-1]],fc='#eee',ec=col,lw=lw)
# ---- row 1: frames AND engine options
for k,t in enumerate(['OUTSIDE','INSIDE (cutaway)']):
    ax=fig.add_axes([0.02+0.11*k,0.64,0.10,0.26]); ax.set_aspect('equal'); ax.axis('off')
    ax.fill(xs,ys,fc='#f4f4f4' if k==0 else 'white',ec='k',lw=1.3)
    if k==1:
        a,b=zip(*[(x-np.sign(x)*0.015 if abs(x)>0.015 else x,min(max(y,0.012),0.988)) for x,y in zip(xs,ys)]); ax.fill(a,b,fc='white',ec='k',lw=.6,ls='--')
    ax.set_xlim(-.45,.45);ax.set_ylim(-.03,1.03);ax.set_title(t,fontsize=8)
fig.text(0.02,0.635,"the photo shape, standing as photographed (top=top, rounded end=bottom),\nin and out. Wall schematic, thickness not the. No product name.\nNo internals of the invented.",fontsize=7,va='top')
ax=fig.add_axes([0.26,0.62,0.22,0.30]); ax.imshow(Image.open(C+'c_top3.png')); ax.axis('off')
ax.set_title('the 3 small drawings (the sketch crop):\n"outside and, or, inside options"',fontsize=8)
ax=fig.add_axes([0.50,0.62,0.48,0.30]); ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,6)
ax.add_patch(Rectangle((0.1,3.3),4.6,2.4,fc='#fff5cc',ec='k')); ax.text(2.4,4.5,': the outside / inside ones\ncould be the FRAMES\n(photo shape in+out AND the 3 small drawings)',ha='center',va='center',fontsize=8.5)
ax.add_patch(Rectangle((5.2,3.3),4.6,2.4,fc='#fff5cc',ec='k')); ax.text(7.5,4.5,'AND one or more may ALSO work for\nHIS ENGINE design (which: not locked)',ha='center',va='center',fontsize=8.5)
ax.text(5,2.7,'Try all. Not locked as only the frame. Adds to : the = frame, engines, mats.',ha='center',fontsize=8.5,weight='bold')
ax.text(5,1.6,'Moving nozzles ("Make my nozzles move"; , ): joint/mechanism not drawn, not invented. Count and placement: try all.',ha='center',fontsize=8,color='tab:red')
ax.text(5,0.6,'Each hole contains the engines (). A bunch of those: engine bell nozzles ALL THE SAME SIZE.',ha='center',fontsize=8)
# ---- row 2
ax=fig.add_axes([0.02,0.31,0.20,0.26]); ax.imshow(Image.open(C+'c_circle.png')); ax.axis('off')
ax.set_title('the hole-circle drawing (the crop).\n"Bottom view looking up" — counts NOT taken from it',fontsize=8)
ax=fig.add_axes([0.24,0.30,0.26,0.28]); ax.axis('off'); ax.set_xlim(0,10);ax.set_ylim(0,9); ax.set_aspect('equal')
ax.set_title('BOTTOM VIEW LOOKING UP = from underneath the rocket\n(general groupings of the different sized holes;\nSCHEMATIC, not the layout, not a count)',fontsize=7.5)
ax.add_patch(Ellipse((5,4.5),9.4,7.6,fc='white',ec='k',lw=1.2))
rng=[(2.2,5.6,1.15),(5.0,6.3,1.15),(7.6,5.4,1.15),(3.2,2.9,1.15),(6.6,2.9,1.15),(4.1,4.5,0.62),(5.9,4.4,0.62),(5.0,3.5,0.4),(4.9,5.0,0.4)]
for x,y,r in rng:
    ax.add_patch(Circle((x,y),r,fc='white',ec='k',lw=1.1)); bell(ax,x,y-r*0.45,r*0.7)
ax.text(5,0.15,'every hole holds the engines (same-size bells inside);\nsizes/counts/placement NOT locked, try all',ha='center',fontsize=7,va='bottom')
ax=fig.add_axes([0.52,0.30,0.20,0.28]); ax.imshow(Image.open(C+'c_engine.png')); ax.axis('off')
ax.annotate('',xy=(150,150),xytext=(330,60),arrowprops=dict(arrowstyle='->',color='tab:red',lw=2)); ax.text(0.5,-0.04,'READ (not locked): nipple = coolant engine connect',transform=ax.transAxes,ha='center',va='top',color='tab:red',fontsize=8)
ax.set_title('the main engine sketch (the crop): the small raised piece at\nthe top under "coolant intake" (my read of the sketch)',fontsize=7.5)
ax=fig.add_axes([0.74,0.30,0.24,0.28]); ax.imshow(Image.open(C+'c_top3.png').crop((650,330,1024,560))); ax.axis('off')
ax.annotate('',xy=(120,95),xytext=(250,30),arrowprops=dict(arrowstyle='->',color='tab:red',lw=2)); ax.text(0.5,-0.04,'READ (not locked): the 2-way-looking mark under the smoother\n3rd drawing = the bottom where flame comes out',transform=ax.transAxes,ha='center',va='top',color='tab:red',fontsize=7.5)
ax.set_title('The 3rd drawing, its bottom (the crop).\nNo arrow added to the main bell.',fontsize=7.5)
# ---- row 3
ax=fig.add_axes([0.05,0.06,0.25,0.18]); ax.set_xlim(0,3.6);ax.set_ylim(0,135);ax.set_xticks([]);ax.set_ylabel('metres',fontsize=8)
for x,h,c,lab in [(0.3,124,'#ccc','stack\n124 m/407 ft'),(1.5,52,'#aaa','ship\n52 m/171 ft'),(2.6,72,'#bbb','Super Heavy\n72 m/236 ft')]:
    ax.add_patch(Rectangle((x,0),0.6,h,fc=c,ec='k')); ax.text(x+0.3,h+2,lab,ha='center',fontsize=6.5)
ax.set_title('PUBLIC size reference (SpaceX Starship specs page)\nNOT the locked height; none picked',fontsize=7.5)
ax=fig.add_axes([0.34,0.04,0.31,0.21]); ax.axis('off'); ax.set_xlim(0,10);ax.set_ylim(0,6)
ax.add_patch(Rectangle((0,0.2),10,5.6,fc='#e8f0ff',ec='k'))
ax.text(5,3.0,'FUEL (): the "stronger but lasts less" fuel/battery\ncan go in these engines for payload power on liftoff;\nused WITH alternate propellants OR standard rocket propellant.\nWhich of the fuels it is: not named, not named here.\nNormal rocket fuel alone = PUBLIC.   E_out <= E_in.',ha='center',va='center',fontsize=8)
ax=fig.add_axes([0.68,0.04,0.30,0.21]); ax.axis('off'); ax.set_xlim(0,10);ax.set_ylim(0,6)
ax.add_patch(Rectangle((0,0.2),4.7,5.6,fc='#fff5cc',ec='k')); ax.text(2.35,3,'the (what matters)\n\nFRAME\nENGINES\nMATS',ha='center',va='center',fontsize=9,weight='bold')
ax.add_patch(Rectangle((5.2,0.2),4.8,5.6,fc='#e6e6e6',ec='k',ls='--')); ax.text(7.6,3,'"normal rocket stuff\ninside to make it work"\nPUBLIC, NOT the.\nGeneral only;\nno detailed engine\ndrawn as the.',ha='center',va='center',fontsize=7.5)
fig.text(0.5,0.012,"Not included: BT-1, BT-2, the public inside-out engine picture, any SpaceX photo. Red = my reads of the sketch, labelled reads, not locked. Schematic shapes are pictures of intent, not designs.",ha='center',fontsize=8)
fig.savefig('../adding-picture-.png',dpi=130); fig.savefig('../adding-picture-.pdf')

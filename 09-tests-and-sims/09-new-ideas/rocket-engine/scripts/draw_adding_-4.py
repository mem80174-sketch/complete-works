import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle
AX=1430;TOP=455;BOT=2930;H=BOT-TOP
n=lambda x,y:((x-AX)/H,(BOT-y)/H)
R=[(1430,455),(1650,475),(1800,540),(1880,700),(1935,860),(1965,905),(1970,1020),(1710,1020),(1710,945),(1715,1850),(1760,1860),(1760,1880),(1830,1900),(1830,2090),(1760,2100),(1760,2580),(1765,2580),(1765,2680),(1745,2680),(1720,2780),(1700,2790),(1690,2860),(1630,2915),(1430,2930)]
L=[(1430,455),(1210,475),(1060,540),(990,700),(1030,860),(1020,905),(950,915),(950,975),(1020,980),(1160,980),(1160,945),(1145,1850),(1150,1860),(1150,2580),(1145,2580),(1145,2680),(1160,2680),(1220,2780),(1240,2790),(1250,2860),(1320,2915),(1430,2930)]
prof=R+L[::-1]; xs,ys=zip(*[n(*p) for p in prof])
fig=plt.figure(figsize=(14,10)); fig.patch.set_facecolor('white')
fig.suptitle("WHAT IS BEING ADDED () — the run has NOT started. Nothing here is locked: not count, placement, stack layout, height or best.",fontsize=11,weight='bold')
# 1 shape out/in (standing, same as photo)
for k,(l,t) in enumerate([(0.03,'OUTSIDE'),(0.17,'INSIDE (cutaway)')]):
    ax=fig.add_axes([l,0.50,0.14,0.38]); ax.set_aspect('equal'); ax.axis('off')
    ax.fill(xs,ys,fc='#f4f4f4' if k==0 else 'white',ec='k',lw=1.4)
    if k==1:
        ins=[(x-np.sign(x)*0.015 if abs(x)>0.015 else x,min(max(y,0.012),0.988)) for x,y in zip(xs,ys)]; a,b=zip(*ins); ax.fill(a,b,fc='white',ec='k',lw=.7,ls='--')
    ax.set_xlim(-.45,.45); ax.set_ylim(-.03,1.03); ax.set_title(t,fontsize=9)
fig.text(0.03,0.50,"the photo shape, standing as photographed\n(top of photo = top, rounded end = bottom, front view).\nIn and out. Wall schematic, thickness not the.\nNo internals of the invented.",fontsize=7.5,va='top')
# 2 bunch of same bells
ax=fig.add_axes([0.36,0.50,0.28,0.38]); ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,6); ax.set_aspect('equal')
def bell(ax,cx,cy,s=1,move=False):
    t=np.linspace(0,1,30); w=0.12+0.38*t**2.2; y=cy+1.6*s-1.6*s*t*2/1.0*0.5*2
    xl=cx-w*s; xr=cx+w*s; yy=cy+1.6*s*(1-t)
    ax.plot(np.r_[xl,xr[::-1],xl[0]],np.r_[yy,yy[::-1],yy[0]],'k',lw=1.2); ax.fill(np.r_[xl,xr[::-1]],np.r_[yy,yy[::-1]],fc='#eee')
    if move: ax.add_patch(FancyArrowPatch((cx-.9*s,cy-.15),(cx+.9*s,cy-.15),arrowstyle='<->',mutation_scale=10,connectionstyle='arc3,rad=-0.5',color='tab:red'))
for i,cx in enumerate([1.3,3.1,4.9,6.7]): bell(ax,cx,2.6,0.9,move=True)
ax.text(8.2,3.3,'… how many:\nnot locked,\ntry all',fontsize=8)
ax.text(0,5.5,'"a bunch of those": engine bell nozzles,\nALL THE SAME SIZE (4 drawn only as a picture)',fontsize=8,va='top')
ax.text(0,0.55,'red arrows = the nozzles MOVE ("Make my nozzles move"):\njoint/mechanism not drawn, not invented.\nCount and placement not locked; try all.',fontsize=7.5,color='tab:red',va='top')
# 3 three hole sizes
ax=fig.add_axes([0.68,0.50,0.30,0.38]); ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,6); ax.set_aspect('equal')
ax.text(0,5.9,'"Bottom view looking up" (the words, kept exactly)',fontsize=8,weight='bold',va='top')
for (r,x,lab) in [(1.0,1.5,'BIG\nmaybe 8-9 or more'),(0.62,5.0,'MID\n2 and 4'),(0.35,8.2,'SMALL\n3')]:
    ax.add_patch(Circle((x,3.6),r,fc='white',ec='k',lw=1.3)); ax.text(x,2.2,lab,ha='center',fontsize=7.5,va='top')
ax.text(0,1.0,'The 3 sizes = the written candidates, NOT locked.\n"" = INTENT.\nNo layout and no max number drawn; no count from the doodle.\nCircle sizes here are only to tell the 3 sizes apart, not to scale.',fontsize=7.5,va='top')
# 4 height reference bar
ax=fig.add_axes([0.06,0.07,0.38,0.25]); ax.set_xlim(0,3.6); ax.set_ylim(0,135); ax.set_xticks([])
ax.set_ylabel('metres'); 
for x,h,c,lab in [(0.3,124,'#cccccc','full stack\n124 m / 407 ft'),(1.5,52,'#aaaaaa','Starship (ship)\n52 m / 171 ft'),(2.6,72,'#bbbbbb','Super Heavy\n72 m / 236 ft')]:
    ax.add_patch(Rectangle((x,0),0.6,h,fc=c,ec='k')); ax.text(x+0.3,h+2,lab,ha='center',fontsize=7.5)
ax.set_title('PUBLIC size reference only (SpaceX Starship technical-specifications page). NOT the locked height;\nwhich one is not picked: all three kept.',fontsize=8)
# 5 inside / what matters
ax=fig.add_axes([0.52,0.08,0.45,0.30]); ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,6)
ax.add_patch(Rectangle((0.2,0.3),4.4,5.2,fc='#fff5cc',ec='k')); ax.text(2.4,3.0,'the (what matters)\n\nthe FRAME\nthe ENGINES\nthe MATS',ha='center',va='center',fontsize=10,weight='bold')
ax.add_patch(Rectangle((5.2,0.3),4.5,5.2,fc='#e6e6e6',ec='k',ls='--')); ax.text(7.45,3.0,'"normal rocket stuff inside\nto make it work"\n\nPUBLIC, NOT the.\nGeneral only; no detailed\nengine is drawn as the.',ha='center',va='center',fontsize=8.5)
fig.text(0.5,0.015,"Not included: BT-1, BT-2, the public inside-out engine picture, any SpaceX photo. EXAMPLE arrangements: none drawn. Energy: E_out <= E_in. Shapes are pictures of intent, not designs.",ha='center',fontsize=8)
fig.savefig('../adding-picture-.png',dpi=150); fig.savefig('../adding-picture-.pdf')

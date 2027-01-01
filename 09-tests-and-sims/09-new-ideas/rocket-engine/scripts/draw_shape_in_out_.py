# Shape-only outline traced from  photo (pixel stations measured on the photo).
# Ratios are photo-measured proportions, NOT a spec, NOT inches. No internals invented.
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
AX=1430; TOP=455; BOT=2930; H=BOT-TOP
def n(x,y): return ((x-AX)/H, (BOT-y)/H)   # width/height normalised to total height, y up
# right-half profile (x,y) pixel stations from the photo, top to bottom
R=[(1430,455),(1650,475),(1800,540),(1880,700),(1935,860),(1965,905),(1970,1020),(1710,1020),
   (1710,945),(1715,1850),(1760,1860),(1760,1880),(1830,1900),(1830,2090),(1760,2100),(1760,2580),
   (1765,2580),(1765,2680),(1745,2680),(1720,2780),(1700,2790),(1690,2860),(1630,2915),(1430,2930)]
L=[(1430,455),(1210,475),(1060,540),(990,700),(1030,860),(1020,905),(950,915),(950,975),(1020,980),
   (1160,980),(1160,945),(1145,1850),(1150,1860),(1150,2580),(1145,2580),(1145,2680),(1160,2680),
   (1220,2780),(1240,2790),(1250,2860),(1320,2915),(1430,2930)]
prof=R+L[::-1]
fig,axs=plt.subplots(1,2,figsize=(11,8.5))
for k,ax in enumerate(axs):
    xs,ys=zip(*[n(*p) for p in prof])
    ax.fill(xs,ys,facecolor='#f4f4f4' if k==0 else 'white',edgecolor='black',lw=1.6)
    for yb in (905,980,1850,2580,2680,2780):  # body break lines seen in the photo
        xl,_=n(1145 if yb>1800 else 1020,yb); xr,_=n(1765 if yb>1800 else 1965,yb)
        ax.plot([xl,xr],[n(0,yb)[1]]*2,color='gray',lw=0.8)
    ax.axvline(0,color='gray',ls='-.',lw=0.6)
    ax.set_aspect('equal'); ax.set_xlim(-0.45,0.45); ax.set_ylim(-0.05,1.05); ax.axis('off')
    if k==1:
        # inside cutaway of SAME outer shape: schematic wall only (offset ~1.5% of height), thickness NOT measured, NOT the
        import numpy as np
        t=0.015
        ins=[(x-np.sign(x)*t if abs(x)>t else x, y) for x,y in zip(xs,ys)]
        ix,iy=zip(*ins); ax.fill(ix,[min(max(v,0.012),0.988) for v in iy],facecolor='white',edgecolor='black',lw=0.8,ls='--')
        ax.text(0,-0.04,'hollow interior left open: no internals drawn (what of the goes inside is up to the run)',ha='center',fontsize=8,color='dimgray')
    labels=[('cap dome top',455),('cap widest + side tab/lip',905),('upper body',1400),('lower body + side button',1990),('band',2630),('collar',2730),('rounded cup bottom',2900)]
    for t_,y in labels:
        ax.annotate(t_,xy=(n(1430,y)[0]+0.0,n(0,y)[1]),xytext=(0.30,n(0,y)[1]),fontsize=7,va='center')
axs[0].set_title('OUTSIDE (front view)',fontsize=11)
axs[1].set_title('INSIDE (cutaway of the same outer shape)',fontsize=11)
fig.suptitle("Shape traced from  photo — try both in and out (the words: \"\")",fontsize=8.5)
fig.text(0.5,0.045,"Proportions are photo-measured ratios (total height = 1.00; widest at cap ≈ 0.41 incl. tab/lip; upper body ≈ 0.22; lower body ≈ 0.25; cup ≈ 0.19 at top). Not a spec, not inches.\n"
 "Cutaway wall is SCHEMATIC: thickness not measured, not the. No chambers, channels or engine parts are invented inside. Shape only.",ha='center',fontsize=7.5)
for ext in ('png','pdf'): fig.savefig(f'../shape-in-out-.{ext}',dpi=200)

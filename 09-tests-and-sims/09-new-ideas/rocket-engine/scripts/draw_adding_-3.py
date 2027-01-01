import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Rectangle
from PIL import Image

C='../crops-/'
AX=1430;TOP=455;BOT=2930;H=BOT-TOP
n=lambda x,y:((x-AX)/H,(BOT-y)/H)
R=[(1430,455),(1650,475),(1800,540),(1880,700),(1935,860),(1965,905),(1970,1020),(1710,1020),(1710,945),(1715,1850),(1760,1860),(1760,1880),(1830,1900),(1830,2090),(1760,2100),(1760,2580),(1765,2580),(1765,2680),(1745,2680),(1720,2780),(1700,2790),(1690,2860),(1630,2915),(1430,2930)]
L=[(1430,455),(1210,475),(1060,540),(990,700),(1030,860),(1020,905),(950,915),(950,975),(1020,980),(1160,980),(1160,945),(1145,1850),(1150,1860),(1150,2580),(1145,2580),(1145,2680),(1160,2680),(1220,2780),(1240,2790),(1250,2860),(1320,2915),(1430,2930)]
xs,ys=zip(*[n(*p) for p in (R+L[::-1])])

fig=plt.figure(figsize=(16.5,15.4))
fig.suptitle("WHAT IS BEING ADDED (–) — the run has NOT started. Nothing here is locked.\n"
             " corrects the 2-way arrow and 3-9.or more (NOT 8-9).  confirms that read and the flame effects. : hex shafts take coolant and fuel to the neck.",
             fontsize=10.5, weight='bold')

# ---- row 1: photo shape, 3 small drawings, , size ----
for k,t in enumerate(['OUTSIDE','INSIDE (cutaway)']):
    ax=fig.add_axes([0.02+0.10*k,0.72,0.095,0.18]); ax.set_aspect('equal'); ax.axis('off')
    ax.fill(xs,ys,fc='#f4f4f4' if k==0 else 'white',ec='k',lw=1.3)
    if k==1:
        a,b=zip(*[(x-np.sign(x)*0.015 if abs(x)>0.015 else x,min(max(y,0.012),0.988)) for x,y in zip(xs,ys)])
        ax.fill(a,b,fc='white',ec='k',lw=.6,ls='--')
    ax.set_xlim(-.45,.45); ax.set_ylim(-.03,1.03); ax.set_title(t,fontsize=8)
fig.text(0.02,0.712,"the photo shape, standing as photographed\n(top=top, rounded end=bottom), in and out.\nWall schematic, thickness not the.\nNo product name. No internals of the invented.",fontsize=6.5,va='top')

ax=fig.add_axes([0.24,0.71,0.20,0.19]); ax.imshow(Image.open(C+'three-small.png')); ax.axis('off')
ax.set_title('the 3 small drawings (the crop): "outside and, or, inside options"',fontsize=7.5)
fig.text(0.34,0.705,'(Earlier 3rd-drawing read of the 2-way arrow was wrong.)',fontsize=7,ha='center',color='dimgray')

ax=fig.add_axes([0.46,0.80,0.52,0.11]); ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,6)
ax.add_patch(Rectangle((0.1,3.15),4.7,2.7,fc='#fff5cc',ec='k'))
ax.text(2.45,4.5,': the outside / inside ones\ncould be the FRAMES\n(photo shape in+out AND the 3 small drawings)',ha='center',va='center',fontsize=8)
ax.add_patch(Rectangle((5.1,3.15),4.8,2.7,fc='#fff5cc',ec='k'))
ax.text(7.5,4.5,'AND one or more may ALSO work for\nHIS ENGINE design (which: not locked).\nTry all. Not locked as only the frame.',ha='center',va='center',fontsize=8)
ax.text(5,1.3,'SIZE (, confirmed ): these engines are the SAME size — one type and one size,\nlike modern rockets. Not the .\nOriginal quotes kept, with that meaning:\n(1) : "."\n(2)  sketch: "This is the Engine or Nozzle or bell or whatever. Not all Same Size."\nDo not treat "Not all Same Size" as building different engine sizes.',
        ha='center',va='center',fontsize=7.5)

# ---- row 2: holes+writing, 2-way arrow, engine+flame ----
ax=fig.add_axes([0.02,0.41,0.29,0.24]); ax.imshow(Image.open(C+'holes-and-writing.jpg'), aspect='auto'); ax.axis('off')
ax.set_title('the hole-circle and written lines (the crop). BOTTOM VIEW LOOKING UP =\nlooking underneath the rocket. Counts NOT taken from the doodle. Not locked.',fontsize=7.5)

ax=fig.add_axes([0.32,0.41,0.16,0.24]); ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,10)
ax.text(5,5,'Each hole contains the engines\nhe just made.\nEach grouping houses the number\nhe wrote OR best amounts in each:\n  Big: maybe 3-9.or more\n  Small: 3 - best\n  Mid: 2 mid size 4 - best\n"or best amounts" keeps best\nas an option.\nStack the 3 sized holes to\nmax capacity (intent).\nHow many and placement\nNOT locked; try all.\n\nNo layout picture is drawn here:\nno invented count or arrangement.',
        ha='center',va='center',fontsize=7.4)

ax=fig.add_axes([0.49,0.41,0.22,0.24]); ax.imshow(Image.open(C+'arrow-tight.jpg'), aspect='auto'); ax.axis('off')
ax.set_title('the 2-way arrow (the zoom)',fontsize=8)
fig.text(0.60,0.404,'Shows the different steps: FROM "3-9" UP to the engine bottom\n(where flame comes out) AND DOWN to "the numbers correspond\nto those bell nozzle engins."',ha='center',va='top',fontsize=7)

ax=fig.add_axes([0.72,0.41,0.26,0.24]); ax.imshow(Image.open(C+'engine-with-flame.jpg'), aspect='auto'); ax.axis('off')
ax.set_title('the engine close-up ()',fontsize=8)
fig.text(0.85,0.404,'Short strokes out of the OPEN BOTTOM = the flame effects,\nwhere the up arrow points. Flame comes out that open bottom.\nStrokes copied as drawn; no invented flame shape, length, pattern, or count.\nNipple at the TOP under Coolant = coolant engine connect (read).',ha='center',va='top',fontsize=6.8)


# ----  band: hex shafts, cooling methods, mats, who makes what ----
ax=fig.add_axes([0.02,0.195,0.22,0.125]); ax.imshow(Image.open(C+'hex-shaft-.jpg'), aspect='auto'); ax.axis('off')
ax.set_title('the hex shaft close-up ()',fontsize=8)
ax=fig.add_axes([0.26,0.175,0.72,0.145]); ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,6)
ax.add_patch(Rectangle((0,0.15),10,5.7,fc='#f3fff0',ec='k'))
ax.text(5,3.15,
 ' (the words): These (the drawn hex shaft, and the or capsule shaped) are the hex shafts that take in\n'
 'the coolant AND the . Keep "Hexagon SHAPES" written and "hex shafts" spoken.\n'
 'Keep capsule shaped as the or. Keep "Converge at chock/Neck." How converge/expel is built is not invented.\n'
 'The shafts will contain the best cooling-channel methods on record. Which is NOT locked. All the cooling-channel methods stay options.\n'
 'Vein is one, not the best. Try all. Best is for the run to compare and the owner to choose.\n'
 'Best mats AND/OR public, of course, in ALL places. The mats and public mats as options everywhere. No material invented.\n'
 'The owner is just making the frame and the  / public, not the.',
 ha='center',va='center',fontsize=7.3)

# ---- row 3: height, fuel, move, the vs public ----
ax=fig.add_axes([0.04,0.025,0.20,0.14]); ax.set_xlim(0,3.6); ax.set_ylim(0,135); ax.set_xticks([]); ax.set_ylabel('metres',fontsize=8)
for x,h,c,lab in [(0.3,124,'#ccc','stack\n124 m/407 ft'),(1.5,52,'#aaa','ship\n52 m/171 ft'),(2.6,72,'#bbb','Super Heavy\n72 m/236 ft')]:
    ax.add_patch(Rectangle((x,0),0.6,h,fc=c,ec='k')); ax.text(x+0.3,h+2,lab,ha='center',fontsize=6.5)
ax.set_title('PUBLIC size reference (SpaceX Starship specs page)\nNOT the locked height; none picked',fontsize=6.5,pad=2)

ax=fig.add_axes([0.27,0.02,0.28,0.145]); ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,6)
ax.add_patch(Rectangle((0,0.15),10,5.7,fc='#e8f0ff',ec='k'))
ax.text(5,3.05,'FUEL (): the "stronger but lasts less" fuel/battery\ncan go in these engines for payload power on liftoff;\nused WITH alternate propellants OR standard rocket propellant.\nWhich of the fuels it is: not named, not named here.\nNormal rocket fuel alone = PUBLIC.   E_out <= E_in.',
        ha='center',va='center',fontsize=7.5)

ax=fig.add_axes([0.57,0.02,0.18,0.145]); ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,6)
ax.add_patch(Rectangle((0,0.15),10,5.7,fc='#ffe8e8',ec='k'))
ax.text(5,3.05,'MOVE (, confirmed):\nmaybe all, maybe some.\nAll probably not needed\nand more costly.\nDo not lock all moving.\nJoint not drawn, not invented.\n( /  kept;\nt1765u not forced on the engine.)',
        ha='center',va='center',fontsize=7.4)

ax=fig.add_axes([0.77,0.02,0.21,0.145]); ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,6)
ax.add_patch(Rectangle((0,0.15),4.8,5.7,fc='#fff5cc',ec='k'))
ax.text(2.4,3.05,'the\nhe is just making\nthe FRAME and\nthe ENGINES\n\nMats: the and/or\npublic, in all places',ha='center',va='center',fontsize=7,weight='bold')
ax.add_patch(Rectangle((5.1,0.15),4.9,5.7,fc='#e6e6e6',ec='k',ls='--'))
ax.text(7.55,3.05,'The rest inside is\nlikely whatever\ncompany uses it /\npublic, not the.\nNo internals invented\nas the. No company\nlocked.',ha='center',va='center',fontsize=6.6)

fig.text(0.5,0.006,"Not included: BT-1, BT-2, the public inside-out engine picture, any SpaceX photo. No invented hole layout. Written big-hole number is 3-9.or more, not 8-9. Rest inside: whatever company uses it / public, not the.",
         ha='center',fontsize=8)
fig.savefig('../adding-picture-.png',dpi=130)
fig.savefig('../adding-picture-.pdf')
print('wrote')

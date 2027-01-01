#!/usr/bin/env python3
"""PPA-19 black-and-white patent-style drawings. Private draft. Not filed."""
import os, html, math
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,'..','svg'); os.makedirs(OUT,exist_ok=True)
N=21; E=html.escape
def T(x,y,t,fs=14,a='middle',b=False,it=False):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" text-anchor="{a}"{" font-weight=\"bold\"" if b else ""}{" font-style=\"italic\"" if it else ""}>{E(t)}</text>'
def R(x,y,w,h,lab='',fs=14,dash=False,r=0,sw=2):
    o=[f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="white" stroke="black" stroke-width="{sw}"{" stroke-dasharray=\"7,5\"" if dash else ""}/>']
    L=lab.split('\n') if lab else []; lh=fs+3; y0=y+h/2-(len(L)-1)*lh/2+fs/3
    o+=[T(x+w/2,y0+i*lh,l,fs) for i,l in enumerate(L)]; return o
def C(x,y,r,fill='white',sw=2,dash=False):
    return [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="black" stroke-width="{sw}"{" stroke-dasharray=\"5,4\"" if dash else ""}/>']
def L(x1,y1,x2,y2,sw=2,dash=False,arrow=False):
    return [f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="black" stroke-width="{sw}"{" stroke-dasharray=\"7,5\"" if dash else ""}{" marker-end=\"url(#a)\"" if arrow else ""}/>']
def P(d,sw=2,fill='none',dash=False,arrow=False):
    return [f'<path d="{d}" fill="{fill}" stroke="black" stroke-width="{sw}"{" stroke-dasharray=\"7,5\"" if dash else ""}{" marker-end=\"url(#a)\"" if arrow else ""}/>']
def REF(x,y,tx,ty,n):
    # leader line from (tx,ty) label to (x,y) target
    return [f'<line x1="{tx:.1f}" y1="{ty:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="black" stroke-width="1"/>',T(tx+(0 if abs(tx-x)<1 else (8 if tx>x else -8)),ty+(5 if abs(tx-x)>=1 else (-6 if ty<y else 18)),str(n),15,'start' if tx>x else ('end' if tx<x else 'middle'),b=True)]
def save(fig,els):
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="8.5in" height="11in" viewBox="0 0 816 1056" font-family="Arial, Helvetica, sans-serif">
<defs><marker id="a" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto"><path d="M0,0 L10,4 L0,8 z" fill="black"/></marker></defs>
<rect width="816" height="1056" fill="white"/>{T(408,60,f"{fig}/{N}",16)}
{chr(10).join(els)}
{T(408,1000,f"FIG. {fig}",26,b=True)}</svg>'''
    p=os.path.join(OUT,f'FIG-{fig:02d}.svg'); open(p,'w').write(svg); os.chmod(p,0o600)
def hose(x1,x2,y,h=22,wavy=False,amp=18,n=4):
    if not wavy: return R(x1,y-h/2,x2-x1,h)
    pts=[];o=[]
    for s in (-1,1):
        d=f"M{x1},{y+s*h/2}"
        steps=60
        for i in range(1,steps+1):
            x=x1+(x2-x1)*i/steps; yy=y+amp*math.sin(2*math.pi*n*i/steps)+s*h/2; d+=f" L{x:.1f},{yy:.1f}"
        o+=P(d)
    return o
def door(x,y,s=1.0):
    # cone/funnel energy door opening to the left
    return P(f"M{x},{y-12*s} L{x-45*s},{y-45*s} L{x-45*s},{y+45*s} L{x},{y+12*s} Z",fill='white')
def chamber(x,y,w=70,h=60): return R(x-w/2,y-h/2,w,h,r=6)
def part(x,y,w=90,h=60,lab='PART'): return R(x-w/2,y-h/2,w,h,lab)
def B(x,y,w,h,lab,num=None,fs=13,dash=False,r=4):
    t=lab+(f"\n{num}" if num is not None else ''); return R(x,y,w,h,t,fs,dash,r)
def A(x1,y1,x2,y2,dash=False): return L(x1,y1,x2,y2,2,dash,True)
def hexa(cx,cy,r):
    import math
    pts=' '.join(f'{cx+r*math.cos(math.radians(60*k+30)):.0f},{cy+r*math.sin(math.radians(60*k+30)):.0f}' for k in range(6))
    return f'<polygon points="{pts}" fill="none" stroke="black" stroke-width="3"/>'

def f1():
    e=[T(408,90,'FACTORY SYSTEM 100 — joined cluster and road-legal sections',13,b=True)]
    cx,cy,r=250,280,42
    e+=[hexa(cx,cy,r), T(cx,cy+4,'110',11)]
    import math
    for k in range(6):
        a=math.radians(30+k*60)
        x=cx+(r*math.sqrt(3))*math.cos(a)
        y=cy+(r*math.sqrt(3))*math.sin(a)
        e+=[hexa(x,y,r)]
    e+=REF(cx+r,cy,cx+150,cy-80,112)
    e+=REF(cx+r*1.6, cy+r*1.7, 430, 430, 114)
    e+=[T(250,480,'joined facility (edge-to-edge pack)',12,it=True)]
    e+=[T(620,120,'SECTIONS 120 (split for the road)',12,b=True)]
    for i in range(3):
        y=150+i*110
        e+=B(520,y,200,70,f'section 120{"abc"[i]}',120,fs=12)
        e+=C(545,y+80,8)+C(695,y+80,8)
    e+=REF(520,185,490,185,116)
    e+=REF(720,185,760,185,118)
    e+=[T(620,500,'joints 118 open for travel',12,it=True)]
    e+=B(200,560,416,70,'CONTROL LAYER 128 (drive / rejoin permission)',128,fs=12)
    e+=[T(408,680,'Each section is sized for public-road rules; limbs stow inside the legal width.',12,it=True)]
    e+=B(140,720,536,80,'parked envelope, limbs rolled in — about 8.5 ft width in one embodiment',None,fs=12)
    save(1,e)

def f2():
    e=[T(408,90,'PARK, LEVEL, LOWER INTERLOCKS AND GAIT',13,b=True)]
    e+=P('M120,260 L200,200 L360,200 L440,260 L440,340 L120,340 Z')
    e+=[T(280,250,'BODY 112',12)]
    for x in (160,240,320,400):
        e+=L(x,340,x-20,420,3)+L(x,340,x+20,420,3)+L(x-24,420,x+24,420,3)
    e+=REF(400,420,470,450,114)
    e+=L(120,340,40,400,3)+L(40,400,80,400,3)+L(440,340,520,400,3)+L(500,400,540,400,3)
    e+=REF(40,400,40,360,126)
    e+=B(80,500,200,70,'PARK + LEVEL\nINTERLOCK 122',122,fs=11)
    e+=B(310,500,200,70,'LOWER-STATE\nINTERLOCK 124',124,fs=11)
    e+=B(540,500,200,80,'REJOIN PERMITTED\nONLY IF 122 SATISFIED',118,fs=11)
    e+=A(180,340,180,500)+A(410,420,410,500)
    e+=B(200,640,416,60,'tripod gait for travel; all working feet down before a lift or high work',None,fs=11)
    e+=B(200,730,416,70,'failed sensor or controller defaults to do-not-drive / do-not-rejoin',None,fs=11)
    e+=B(200,830,416,50,'CONTROL LAYER 128',128,fs=12)
    save(2,e)

def f3():
    e=[T(408,90,'UNPACK AT THE SITE; CONTAINER MODULES AND ROLES',13,b=True)]
    e+=B(60,120,180,80,'MODULE 130\npower / fuel',130,fs=11)
    e+=B(260,120,180,80,'MODULE 130\ncontrol',130,fs=11)
    e+=B(460,120,180,80,'MODULE 130\ntools / coupler',130,fs=11)
    e+=B(660,120,90,80,'130',130,fs=12)
    e+=[T(408,240,'container-sized seed set (freight footprints and container-as-rack sizes)',12,it=True)]
    for i,t in enumerate(['CARRIER','PLACER','FASTENER','INSPECTOR']):
        e+=B(60+i*190,280,170,70,f'{t}\nROLE 132',132 if i==0 else None,fs=11)
    e+=B(250,400,316,80,'COUNTERWEIGHT SECTION 134\ndocks to the lifting section',134,fs=11)
    e+=[T(408,530,'Hands and tools swap by role at the tool changer (FIG. 6).',13,it=True)]
    e+=B(140,580,536,80,'drive or carry sections 120 to the site; unpack modules 130; assemble the working facility',None,fs=12)
    e+=B(140,700,536,70,'remaining modules are unloaded by the first work units 110',None,fs=12)
    save(3,e)

def f4():
    e=[T(408,90,'ADDITIVE CONSTRUCTION OF THE FACILITY; SPEED-FIRST RULE',13,b=True)]
    e+=B(60,130,160,90,'ADDITIVE\nHEAD 140',140,fs=11)
    e+=B(250,130,160,90,'CONVENTIONAL\nTOOL 142',142,fs=11)
    e+=A(140,220,200,280)+A(330,220,280,280)
    e+=B(80,280,140,70,'SHELLS 144',144,fs=11)
    e+=B(240,280,140,70,'FRAMES 146',146,fs=11)
    e+=B(400,280,140,70,'RACKS 148',148,fs=11)
    e+=B(560,280,160,70,'JIGS 150',150,fs=11)
    e+=B(160,410,496,70,'PRECISION TOOLS 152 — purchased, not printed in the ordinary course',152,fs=11)
    e+=B(250,520,316,54,'SPEED-FIRST RULE 154',154,fs=12)
    e+=B(40,620,230,90,'SIMPLE / HIGH-VOLUME\nPOUR OR PREFAB 156',156,fs=11)
    e+=B(290,620,230,90,'COMPLEX / CUSTOM\nPRINTED 158',158,fs=11)
    e+=B(540,620,230,90,'CUSTOM METAL\nDIRECTED-ENERGY 160',160,fs=11)
    e+=A(408,574,155,620)+A(408,574,405,620)+A(408,574,655,620)
    e+=[T(408,760,'The same fleet is reused at later sites. Coordinated print paths; interlocks observed.',12,it=True)]
    save(4,e)

def f5():
    e=[T(408,90,'SIZE FAMILY 170 AND HIVE / CORE UNIT 178',13,b=True)]
    sizes=[('MICRO\n171',70),('MINI\n172',90),('STANDARD\n173',120),('LARGE\n174',150),('MEGA\n175',180)]
    x=40
    for t,w in sizes:
        e+=B(x,160,w,w,t,None,fs=11)
        x+=w+16
    e+=B(80,400,250,70,'LEG EXTENSIONS 176',176,fs=11)
    e+=B(360,400,280,70,'CLIMBING APPENDAGES 177',177,fs=11)
    e+=B(180,520,456,120,'HIVE / CORE UNIT 178\ncarries, charges, maintains,\nand dispatches smaller units',178,fs=13)
    e+=[T(408,700,'Classes share a control language and, where practical, a coupler standard.',12,it=True)]
    e+=[T(408,740,'The hive may remain as a mother factory after a carrier has delivered it.',12,it=True)]
    save(5,e)

def f6():
    e=[T(408,90,'UNIVERSAL COUPLER, TERRAIN KITS, AND CIVILIAN HEADS',13,b=True)]
    e+=B(280,110,256,70,'UNIVERSAL COUPLER 180',180,fs=12)
    e+=B(280,210,256,60,'QUICK TOOL-CHANGER 182',182,fs=11)
    e+=A(408,180,408,210)
    e+=[T(200,300,'TERRAIN KITS 184',13,b=True)]
    kits=['snow / ice','soft ground / swamp','rock / rubble','slope / mountain','vegetation / forest','sand / beach','confined / indoor','underground heading']
    for i,k in enumerate(kits):
        e+=B(40+(i%4)*190,320+(i//4)*80,180,64,k,184 if i==0 else None,fs=11)
    e+=[T(220,500,'CIVILIAN WORK HEADS 186 (illustrative sectors)',13,b=True)]
    heads=['construction / demo','agriculture','inspection','rescue / clearing','snow handling','beach / nearshore','sorting / packing','survey']
    for i,k in enumerate(heads):
        e+=B(40+(i%4)*190,520+(i//4)*80,180,64,k,186 if i==0 else None,fs=11)
    e+=B(40,710,230,80,'HANDS 188\njamming / rigid / pads / trunk',188,fs=11)
    e+=B(290,710,230,80,'legs work as arms\nwhen outriggers are set',126,fs=11)
    e+=B(540,710,230,80,'sensors ride with the unit\nand share readings',None,fs=11)
    save(6,e)

def f7():
    e=[T(408,90,'SPACE-CAPABLE CLUSTER 200 — DETACH AND RECONNECT',13,b=True)]
    e+=B(308,210,200,140,'CORE\nMODULE 210',210,fs=12)
    e+=B(80,130,160,100,'MODULE 210',210,fs=11)
    e+=B(576,130,160,100,'MODULE 210',210,fs=11)
    e+=B(80,380,160,100,'MODULE 210',210,fs=11)
    e+=B(576,380,160,100,'MODULE 210',210,fs=11)
    e+=A(240,180,308,250)+A(576,180,508,250)+A(240,420,308,320)+A(576,420,508,320)
    e+=[T(408,190,'detach / reconnect',12,it=True)]
    e+=B(80,530,200,80,'GRAPPLER GROUP 212',212,fs=11)
    e+=B(308,530,200,80,'DOCKING PORT 214',214,fs=11)
    e+=B(536,530,200,80,'CORNER TANKS 216\nballast / shield',216,fs=11)
    e+=B(180,660,456,70,'SWAPPABLE PROPULSION / POWER / RESOURCE 218',218,fs=11)
    e+=[T(408,780,'Civilian construction, servicing, and habitat support. Mixed plans may be used.',12,it=True)]
    save(7,e)

def f8():
    e=[T(408,90,'AERIAL CARRIER 300 — SHORT HOP, LONG RANGE, CASSETTE, STANDOFF',13,b=True)]
    e+=B(200,110,416,54,'CARRIER BODY 310',310,fs=12)
    e+=B(80,190,200,90,'SHORT-HOP MODE 318\nrotors + lift jet',318,fs=11)
    e+=B(308,190,200,90,'PROPULSION\nSYSTEM 316',316,fs=11)
    e+=B(528,190,208,90,'LONG-RANGE MODE 320\nlighter-than-air (per trip)',320,fs=11)
    e+=A(408,164,408,190)
    e+=B(80,310,656,70,'BAY 312  with RACK-CASSETTE 324 (stores and dispenses small units)',324,fs=12)
    e+=B(80,410,300,80,'STRADDLE / LANDING GEAR 314\nthen works as a mother unit',314,fs=11)
    e+=B(436,410,300,80,'MISSION PLANNER 322\nrange vs. count of units',322,fs=11)
    e+=B(80,530,656,90,'WIND-STANDOFF RULE 326\nif site wind exceeds a gate, hold off;\nlast leg by raft, barge, or ground convoy',326,fs=12)
    e+=[T(408,660,'Mode is switchable per trip. Planner figures are first-order and open.',12,it=True)]
    e+=B(150,685,516,50,'planner example: about 118 h reduced to about 105 h',105,fs=12)
    e+=B(150,720,516,70,'work units 110 / hive 178 loaded, flown, then dispatched at the site',None,fs=12)
    save(8,e)

def f9():
    e=[T(408,90,'ASK-FIRST OBSERVER, TOKEN, UNDO, AND SELF-DIAGNOSTIC HARNESS',13,b=True)]
    e+=B(280,110,256,54,'OBSERVER 400',400,fs=12)
    e+=B(60,210,300,80,'IRREVERSIBLE ACTION\nask the person first',None,fs=12)
    e+=B(456,210,300,80,'REVERSIBLE ACTION\nmay run with UNDO 402',402,fs=12)
    e+=A(408,164,210,210)+A(408,164,606,210)
    e+=B(248,340,320,80,'ONE-TIME APPROVAL TOKEN 404\nbound to the exact action',404,fs=12)
    e+=B(248,450,320,80,'GATE 406\nchecks the token inside the gate',406,fs=12)
    e+=A(408,420,408,450)
    e+=B(60,580,300,80,'TRAINING LABELS 408\napprovals and refusals',408,fs=12)
    e+=B(456,560,300,100,'SELF-DIAGNOSTIC HARNESS 410\nstuck permit, skipped ask,\nstale token, failed undo',410,fs=11)
    e+=A(300,530,210,580)+A(508,530,606,560)
    e+=[T(408,720,'A token for one action does not authorize a different action. Labels do not bypass the gate.',12,it=True)]
    e+=[T(408,760,'On a harness fault: fail-safe (ask every action, or stop motion) and report.',12,it=True)]
    save(9,e)

def f10():
    e=[T(408,90,'STACKED MEMORY PACKAGES, CHANNELS, AND RECTANGULAR INTERPOSER',13,b=True)]
    e+=[hexa(200,230,70), T(200,235,'500',13)]
    e+=REF(200,160,200,120,502)
    e+=[T(200,330,'hex, still-flat footprint',12,it=True)]
    e+=B(360,160,180,140,'LAYERS 506',506,fs=12)
    for i in range(4):
        y=185+i*25
        e+=L(370,y,530,y,1,True)
    e+=REF(530,220,620,220,508)
    e+=[T(450,330,'cooling channels 508',12,it=True)]
    e+=[hexa(700,200,26), hexa(745,228,26), hexa(700,256,26)]
    e+=REF(745,200,780,140,504)
    e+=[T(720,310,'rack 504',12)]
    e+=B(80,400,320,70,'RECTANGULAR INTERPOSER 516\nfirst, lower-cost variant 512',516,fs=11)
    e+=B(80,490,80,50,'514',514,fs=12)
    e+=B(170,490,80,50,'514',None,fs=12)
    e+=B(260,490,80,50,'514',None,fs=12)
    e+=[T(230,570,'hex modules 514 on interposer 516',12,it=True)]
    e+=B(430,400,306,70,'OPTIONAL STEPPED STACK 510',510,fs=12)
    e+=B(430,490,306,80,'OPTIONAL FACETED CAPSULE 518\nof planar dies (later variant)',518,fs=11)
    e+=B(80,620,656,54,'interconnect 520   ·   optional resonant micro-ring 522 in an optical path',522,fs=12)
    e+=[T(408,720,'Ball-shaped or truly spherical packages are not used. Die-thinning methods are not described.',12,it=True)]
    save(10,e)

def f11():
    e=[T(408,90,'INDEPENDENT MECHANICAL STOP 600',13,b=True)]
    e+=B(230,120,356,54,'MACHINE 610  (printer or build equipment)',610,fs=12)
    e+=B(60,210,280,80,'ELECTRONIC\nCONTROLLER 612',612,fs=12)
    e+=B(476,210,280,90,'STOP 600 is independent\nof 612, of any network,\nand of observer 400',600,fs=11)
    e+=B(230,340,356,80,'STORED-ENERGY ELEMENT 614\nspring, gas spring, or counterweight',614,fs=12)
    e+=B(60,460,300,90,'PATH 616\ninterrupts the power train',616,fs=12)
    e+=B(456,460,300,90,'PATH 618\ninterrupts feedstock or motion',618,fs=12)
    e+=A(408,420,210,460)+A(408,420,606,460)
    e+=B(80,590,656,70,'A trip can complete when electrical power to the machine is absent.\nA jam in one path does not prevent the other.',None,fs=12)
    e+=B(80,690,320,100,'DEFAULT: fitted to each additive\nmachine and each conventional\nbuild machine of the factory',None,fs=12)
    e+=B(416,690,320,100,'ALTERNATIVE: fitted first to\nlarger or higher-risk machines;\nremainder optional later',None,fs=12)
    e+=[T(408,840,'The stop does not rely on a stored secret, a password, or a numeric code.',12,it=True)]
    e+=[T(408,880,'Proof-testing at a scheduled interval is part of the embodiment.',12,it=True)]
    save(11,e)

def f12():
    e=[T(408,90,'FUEL AND POWER ASSIGNMENT 700  (SHORT VS. LONG RANGE)',13,b=True)]
    e+=B(230,130,356,54,'ENERGY SYSTEM 700  (two or more sources)',700,fs=12)
    e+=B(60,230,300,110,'SHORT-RANGE 710\nelectrical stores and a fuel cell',710,fs=12)
    e+=B(456,230,300,110,'LONG-RANGE 720\ndense liquid fuel in a high-temp\nfuel cell or hybrid + BUFFER 722',722,fs=11)
    e+=B(180,390,456,70,'CONTROL LAYER 128 reroutes around a failed source',128,fs=12)
    e+=A(210,340,300,390)+A(606,340,516,390)
    e+=B(180,510,456,90,'WASTE HEAT 730  reused\nspace heat, process, recapture loop, or FIG. 15',730,fs=12)
    e+=A(408,460,408,510)
    e+=[T(408,660,'Assignment is selected per trip or per job. Recapture never exceeds energy given off.',13,it=True)]
    e+=[T(408,710,'Specific fuel-composition recipes are not described.',13,it=True)]
    save(12,e)

def f13():
    e=[T(408,90,'NEARSHORE PROTECTION AND POWER ADD-ON 800',13,b=True)]
    e+=[T(120,150,'SEA',13,b=True), T(680,150,'LAND',13,b=True)]
    e+=L(40,210,776,210,1,True)
    for x in range(80,300,40):
        e+=L(x,210,x,330,3)+C(x,210,6)
    e+=REF(80,330,80,380,812)
    e+=P('M340,150 L500,150 L520,370 L320,370 Z')
    e+=REF(500,150,580,130,810)
    e+=B(340,410,180,70,'CHAMBERS 814',814,fs=11)
    e+=B(540,410,180,70,'REVERSIBLE PTO 816',816,fs=11)
    e+=A(430,370,430,410)+A(520,445,540,445)
    e+=B(540,530,180,70,'LEE ARMOR 818\nscour apron',818,fs=11)
    e+=[T(408,660,'Ordinary waves: generate power. Large surge: wall and belt resist; PTO may feather, lock, or reverse.',12,it=True)]
    e+=[T(408,710,'Not offered as a device that, by itself, stops a surge at a city scale. Site-specific design is required.',12,it=True)]
    save(13,e)

def f14():
    e=[T(408,90,'CIVILIAN COASTAL STRIP 850  (LIMITED SLIVER)',13,b=True)]
    e+=P('M40,200 C200,140 400,260 776,180 L776,360 L40,360 Z',dash=True)
    e+=[T(120,240,'SEA',12), T(680,260,'LAND',12)]
    e+=B(60,140,200,50,'STRIP 852',852,fs=12)
    for x in range(120,500,50):
        e+=C(x,280,7)
    e+=REF(120,280,120,410,858)
    e+=B(200,420,300,60,'DRAG ARRAY 856  on pile foundations',856,fs=12)
    e+=B(60,520,250,80,'SENSOR SET 854\nwind, level, wave, current',854,fs=12)
    e+=B(360,520,250,80,'SURGE GATES 860\nor a pile belt',860,fs=12)
    e+=B(80,640,656,70,'Reduces local damage and may generate some power. Does not steer or stop a storm at sea.',None,fs=12)
    e+=[T(408,760,'No delivery vehicle or other vehicle for acting on a storm offshore.',12,it=True)]
    e+=[T(408,800,'Siting is civilian and coastal.',12,it=True)]
    save(14,e)

def f15():
    e=[T(408,90,'WASTE-HEAT GROWING STRUCTURES 900  (FOOD-SECURITY RIDER)',13,b=True)]
    e+=B(80,150,280,110,'FACTORY 100\nHIVE 178\nCARRIER 300',100,fs=13)
    e+=A(360,205,480,205)
    e+=B(480,150,260,110,'WASTE HEAT 730',730,fs=13)
    e+=A(610,260,610,320)
    e+=B(180,320,456,120,'ENCLOSED GROWING STRUCTURES 900\ngreenhouse, growth house, or indoor racks',900,fs=13)
    e+=[T(408,500,'The same work units that build the factory can build the structures and connect the heat loop.',13,it=True)]
    e+=[T(408,550,'Growing structures use heat that was already going to be rejected. They do not manufacture energy.',13,it=True)]
    e+=B(180,620,456,70,'Lights, water, and summer cooling are separate loads.',None,fs=12)
    save(15,e)

def f16():
    e=[T(408,90,'WASTE-FEEDSTOCK LOOP 920',14,b=True)]
    e+=B(60,130,300,90,'WORK UNITS 110 on return legs\nor idle time only: RULE 922',922,fs=12)
    e+=A(360,175,450,175)
    e+=B(450,130,300,90,'SORTING HEAD 924\ncamera + near-infrared, on coupler',924,fs=12)
    e+=A(600,220,600,270)
    e+=B(450,270,300,80,'SINGLE STREAMS 926\nby material type',926,fs=12)
    e+=A(450,310,370,310)
    e+=B(60,260,310,100,'MOBILE PROCESSING SECTION 928\nwash, shred, pellet\n(delivered by CARRIER 300)',928,fs=12)
    e+=B(170,400,200,70,'RESIDUE SECTION 930\nunsortable only',930,fs=12)
    e+=A(270,360,270,400,dash=True)
    e+=B(450,390,300,80,'METAL STREAM 940\nkept as metal',940,fs=12)
    e+=A(600,350,600,390)
    e+=B(450,510,300,80,'DIGESTER MODULE 932\nwet organic waste -> biogas',932,fs=12)
    e+=A(600,590,600,640)
    e+=B(450,640,300,90,'FUEL SYNTHESIS UNIT 934\nCO2 + hydrogen -> liquid fuel',934,fs=12)
    e+=B(60,520,310,90,'FEEDSTOCK 936 (pellets)\nto printers of work units 110\nfor non-structural parts',936,fs=12)
    e+=A(100,360,100,520)
    e+=B(60,660,310,80,'USED-OIL RULE 938\nsealed tank, return legs',938,fs=12)
    e+=[T(408,800,'Control layer plans collection on return legs and routes each stream.',13,it=True)]
    e+=[T(408,830,'The loop does not make energy.',13,it=True)]
    save(16,e)

def f17():
    e=[T(408,90,'MOBILE KIT MODULES 960 FOR ONE CARRIER LIFT',14,b=True)]
    e+=B(208,130,400,90,'AERIAL CARRIER 300\ncarried load per trip',300,fs=13)
    for k,(x,lab) in enumerate([(70,'PROCESSING\n928'),(250,'RESIDUE\n930'),(430,'DIGESTER\n932 (empty)'),(610,'FUEL UNIT\n934')]):
        e+=B(x,300,140,90,lab,None,fs=12)
        e+=L(x+70,220,x+70,300,1,dash=True)
        e+=C(x+20,300,5)+C(x+120,300,5)
    e+=REF(90,300,60,270,962)
    e+=B(70,430,140,70,'BATTERY\nPACK',None,fs=12)+B(250,430,140,70,'PRINT /\nFACTORY',None,fs=12)+B(430,430,140,70,'COLD STORE\n(empty)',None,fs=12)+B(610,430,140,70,'TANK\n(empty)',None,fs=12)
    e+=B(208,560,400,70,'FILL-ON-SITE CONNECTION 964\nwater, slurry, ice, or fuel added at site',964,fs=12)
    e+=A(500,500,450,560)
    e+=B(208,680,400,80,'ROAD-DELIVERED STORE 966\nvery heavy multi-day store, by road or built on site',966,fs=12)
    e+=[T(408,800,'Every kit module 960 has lifting points 962 and a shipped mass within the carried load.',12,it=True)]
    e+=REF(140,345,40,345,960)
    save(17,e)

def f18():
    e=[T(408,90,'DRIVER UNITS 980 AND CARRIER GROUND-DRIVE MODE 988',14,b=True)]
    e+=B(158,130,500,110,'AERIAL CARRIER 300  (bay 312)\ncarries driver units 980',300,fs=13)
    e+=C(230,262,20)+C(330,262,20)+C(486,262,20)+C(586,262,20)
    e+=REF(230,262,120,300,988)
    e+=[T(408,320,'ground-drive mode 988 on gear 314: drive to maneuver before flying and after landing',12,it=True)]
    e+=B(60,380,220,90,'DRIVER UNIT 980\nground drive 982\nflight propulsion 984',980,fs=12)
    e+=B(300,380,220,90,'MODE CHOOSER 986\nper trip: drive or fly',986,fs=12)
    e+=A(280,425,300,425)
    e+=B(560,360,200,60,'DRIVE\n(longer legs)',None,fs=12)+B(560,440,200,60,'FLY\n(short hops, gaps)',None,fs=12)
    e+=A(520,410,560,390)+A(520,440,560,470)
    e+=B(60,540,700,120,'Inputs to 986: road or path open or blocked; trip distance vs flight range left;\ntime saved vs extra energy; wind and weather; load.',None,fs=12)
    e+=B(158,720,500,80,'RECHARGE OR EXCHANGE POINT 994 on carrier 300',994,fs=12)
    save(18,e)

def f19():
    e=[T(408,90,'SMALL FLYING WORK UNIT 740',14,b=True)]
    # top view: body, arms, rotors
    e+=hexa(260,260,55).split('\n') if False else [hexa(260,260,55)]
    for k,(dx,dy) in enumerate([(-120,-90),(120,-90),(-120,90),(120,90)]):
        e+=L(260,260,260+dx,260+dy,3)+C(260+dx,260+dy,38,dash=True)+C(260+dx,260+dy,6)
    e+=REF(270,295,330,440,742)+REF(200,215,90,150,745)+REF(140,170,60,110,744)
    e+=[T(200,440,'top view (legs folded under)',12,it=True)]
    # side view: legs, pads, sensor head, store
    e+=R(470,220,200,50,'',r=10)+R(490,272,120,18)+C(680,245,16)
    e+=REF(680,245,740,190,748)+REF(550,281,560,330,750)+REF(600,232,640,170,752)+REF(520,245,470,170,753)
    for x in (480,540,600,660):
        e+=P(f"M{x},270 L{x-15},320 L{x-5},360",sw=2)+R(x-18,358,26,8)
    e+=REF(465,320,420,340,746)+REF(478,366,440,400,747)
    e+=[T(570,420,'side view (legs stood for perching)',12,it=True)]
    # modes
    e+=B(40,470,230,110,'DOCK 754\nlatch, charge contacts,\npack exchanger on hive,\ncarrier, or cassette',None,fs=11)
    e+=B(290,470,230,110,'PERCH-AND-WATCH 756\ngrips, rotors off,\nsensors and link on',None,fs=11)
    e+=B(540,470,230,110,'CLIMBER-BACK DOCK 758\non climbing work unit,\nfed from its store',None,fs=11)
    e+=R(160,660,500,40,'climbing work unit (size family)',fs=12)+R(380,630,60,30,'758',fs=12)
    e+=A(410,630,410,590,dash=True)
    e+=B(160,760,500,90,'LINE-CARRY RELEASE 760\ncarries pilot line 762 to an anchor; lets go on command',None,fs=12)
    e+=P("M410,850 C 430,880 390,910 410,940",dash=True)+REF(410,900,470,920,762)
    save(19,e)

def f20():
    e=[T(408,90,'TETHERED WATCH AND PROBABILITY SEARCH GRID',14,b=True)]
    e+=R(90,380,220,70,'GROUND POWER UNIT 766\nwith winch',fs=12)+REF(90,415,60,470,766)
    e+=P("M200,380 C 210,300 190,230 200,170",sw=2)+REF(198,280,250,280,764)
    e+=R(160,140,80,30,'740',fs=12)
    e+=[T(200,500,'on carrier, vehicle, or hive',12,it=True)]
    e+=B(400,130,360,70,'SEARCH PLANNER 768\ncell probabilities, updated after each sweep',None,fs=12)
    gx,gy,cw=430,240,60
    for i in range(5):
        for j in range(4):
            e+=R(gx+i*cw,gy+j*cw,cw,cw,dash=(i+j)%2==1)
    e+=R(gx+2*cw,gy+cw,cw,cw,'high',fs=12,sw=4)+R(gx+3*cw,gy+cw,cw,cw,'high',fs=12,sw=4)
    e+=REF(gx+cw/2,gy+3.5*cw,gx-30,gy+4.6*cw,770)
    e+=A(580,200,580,240)
    e+=B(400,560,360,80,'flying work units 740 sweep the\nhighest-probability cells first',None,fs=12)
    e+=A(580,480,580,560)
    e+=B(400,690,360,80,'MAP 772 shared over the link;\nfinds passed to ground teams',None,fs=12)
    e+=A(580,640,580,690)
    save(20,e)

def f21():
    e=[T(408,90,'UNIVERSAL COUPLER AND TERRAIN KITS',14,b=True)]
    e+=[hexa(408,230,70),T(408,236,"UNIT 110",13)]
    e+=R(368,305,80,36,'COUPLER',fs=12)+REF(448,323,520,323,180)
    kits=[(1001,'ROAD TYRES\n(no kit)'),(1002,'OUTRIGGER\nPADS'),(1003,'WIDE SWAMP /\nMUD PADS'),(1004,'RUBBER\nTRACK PODS'),(1005,'SKIS +\nGROUSER TRACKS'),(1006,'SELF-LAID\nMATS'),(1007,'ROCK FEET:\nspikes, pads, anchors'),(1008,'WINCH +\nANCHOR KIT'),(1009,'FLOAT /\nPONTOON KIT')]
    for k,(n,lab) in enumerate(kits):
        c,r=k%3,k//3; x=110+c*215; y=430+r*170
        e+=R(x,y,170,80,lab,fs=12,r=6)+[T(x+85,y+108,str(n),15,b=True)]
        e+=L(408,341,x+85,y,1,dash=True)
    e+=[T(408,960,'kits fitted and removed at the coupler in the field (184)',12,it=True)]
    save(21,e)

for i in range(1,N+1):
    globals()[f'f{i}']()
open(os.path.join(D,'drawings.html'),'w').write('<!doctype html><html><head><style>@page{size:8.5in 11in;margin:0}body{margin:0}img{width:8.5in;height:11in;display:block;page-break-after:always}</style></head><body>'+''.join(f'<img src="../svg/FIG-{i:02d}.svg">' for i in range(1,N+1))+'</body></html>')
print('ok',N)

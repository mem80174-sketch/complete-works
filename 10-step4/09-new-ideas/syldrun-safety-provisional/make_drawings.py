#!/usr/bin/env python3
"""B/W drawings for PPA-15 (containment). Private. Not filed."""
import os,html,math
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'svg'); os.makedirs(OUT,exist_ok=True)
N=34; E=html.escape
def txt(x,y,t,fs=14,anchor='middle',b=False,it=False):
    return f'<text x="{x}" y="{y}" font-size="{fs}" text-anchor="{anchor}"{" font-weight=\"bold\"" if b else ""}{" font-style=\"italic\"" if it else ""}>{E(t)}</text>'
def rect(x,y,w,h,label='',ref=None,dash=False,r=0,fs=14,top=False):
    o=[f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="white" stroke="black" stroke-width="2"{" stroke-dasharray=\"7,5\"" if dash else ""}/>']
    L=label.split('\n') if label else []; lh=fs+3
    y0=(y+18+fs/3) if top else (y+h/2-(len(L)-1)*lh/2+fs/3)
    o+= [txt(x+w/2,y0+i*lh,l,fs) for i,l in enumerate(L)]
    if ref: o.append(txt(x+w-4,y-6,ref,15,'end',b=True))
    return o
def arrow(x1,y1,x2,y2,dash=False):
    return [f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="black" stroke-width="2"{" stroke-dasharray=\"7,5\"" if dash else ""} marker-end="url(#a)"/>']
def save(fig,els):
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="8.5in" height="11in" viewBox="0 0 816 1056" font-family="Arial, Helvetica, sans-serif">
<defs><marker id="a" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto"><path d="M0,0 L10,4 L0,8 z" fill="black"/></marker></defs>
<rect width="816" height="1056" fill="white"/>{txt(408,60,f"{fig}/{N}",16)}
{chr(10).join(els)}
{txt(408,1000,f"FIG. {fig}",26,b=True)}</svg>'''
    p=os.path.join(OUT,f'FIG-{fig:02d}.svg'); open(p,'w').write(svg); os.chmod(p,0o600)
# grid flow: nodes {id:(col,row,label,ref,dash)}, cols 0..2 (or 'w' wide), edges [(a,b,dash)]
CW,CH,X0,Y0,W,H=230,135,88,110,190,85
def pos(c,r): return X0+c*CW, Y0+r*CH
def flow(fig,nodes,edges,notes=()):
    els=[];geo={}
    for k,(c,r,lab,ref,*d) in nodes.items():
        dash=bool(d and d[0])
        if c=='w': x,y=pos(0,r); w=W+2*CW
        else: x,y=pos(c,r); w=W
        geo[k]=(x,y,w,H); els+=rect(x,y,w,H,lab,ref,dash)
    for a,b,*dd in edges:
        ax,ay,aw,ah=geo[a]; bx,by,bw,bh=geo[b]
        acx,acy,bcx,bcy=ax+aw/2,ay+ah/2,bx+bw/2,by+bh/2
        if abs(acy-bcy)<5:  # same row
            x1=ax+aw if bcx>acx else ax; x2=bx if bcx>acx else bx+bw; els+=arrow(x1,acy,x2,bcy,bool(dd and dd[0]))
        else:
            sy=ay+ah if bcy>acy else ay; ey=by if bcy>acy else by+bh
            cx1=max(ax,min(bcx,ax+aw)); cx2=max(bx,min(acx,bx+bw))
            els+=arrow(cx1 if aw>W else acx,sy,cx2 if bw>W else bcx,ey,bool(dd and dd[0]))
    for x,y,t in notes: els.append(txt(x,y,t,13,it=True))
    save(fig,els)
def nest(fig,layers,inner,note=''):
    els=[];x,y,w,h=100,110,616,760
    for lab,ref,dash in layers:
        els+=rect(x,y,w,h,lab,ref,dash,top=True); x+=45;y+=60;w-=90;h-=110
    els+=rect(x,y,w,h,inner[0],inner[1])
    if note: els.append(txt(408,920,note,13,it=True))
    save(fig,els)

flow(1,{'e':(0,0,'Entry points\n(mark in/out)','10'),'f':(1,0,'Filter layers','12'),'c':(2,0,'Temporary and\nshadow clouds','14'),
 's':(1,1,'Nested\nsuper-safety box','16',1),'g':(0,2,'One-way\nentry-only gate','18'),'k':(1,2,'Endless core','20'),'o':(2,2,'Observers\n(learn only)','22'),
 'u':(0,3,'Sanitized\nupdate path','24'),'x':(1,3,'Expel channel\n(separate)','26'),'h':(2,3,'External human\nkillswitch','28')},
 [('e','f'),('f','c'),('c','s'),('e','g'),('g','k'),('k','o',1),('u','e'),('k','x'),('h','k',1)])
flow(2,{'m':(1,0,'Main brain(s)\n(3 / 2 / 1 switch)','30'),'a':(0,1,'Sub-brain','32'),'b':(1,1,'Sub-brain','32'),'c':(2,1,'Sub-brain','32'),
 'st':(1,2,'Central storage','34'),'ob':(0,3,'Observer brain','36'),'so':(1,3,'Sub-observers','38'),'t':(2,3,'Temporary and\nshadow brains','40',1)},
 [('m','a'),('m','b'),('m','c'),('b','st'),('ob','m',1),('so','ob'),('t','st',1)])
nest(3,[('Temporary cloud','42',1),('Box','44',0),('Temporary cloud','46',1)],('Super-safety box /\nsandbox (no escape)','48'))
flow(4,{'d':(0,0,'Data / connection /\napplication / download','50'),'e':(1,0,'Marked entry point','52'),'b':(2,0,'Initial box','54'),
 'n':(0,2,'Unmarked path','56',1),'x':(1,2,'Does not work','58')},[('d','e'),('e','b'),('d','n',1),('n','x')],[(408,340,'all data begin or leave through marked entry points')])
flow(5,{'a':(0,0,'Item anywhere\n(any time)','60'),'m':(1,0,'Marked bad?','62'),'p':(2,0,'Proceeds','64'),'g':(1,1,'One-way\nentry-only gate','66'),'v':(1,2,'Endless core / void','68')},
 [('a','m'),('m','p'),('m','g'),('g','v')],[(560,230,'not bad'),(470,250,'bad')])
nest(6,[('Layer (type A)','70',0),('Layer (type B)','72',1),('Layer (type C)','74',0),('Layer (type D)','76',1)],('Endless core','78'),'many mixed-type layers before the core')
flow(7,{'c':(1,0,'Core interior','80'),'m':(0,1,'Mazes','82'),'p':(1,1,'Puzzles','84'),'h':(2,1,'Mirror-houses','86'),'g':(0,2,'Games','88'),'d':(1,2,'Dead ends','90'),'b':(2,2,'Bounce-backs','92')},
 [('c','m'),('c','p'),('c','h'),('p','g'),('p','d'),('p','b')])
flow(8,{'c':(1,0,'Containment process','94'),'d':(0,1,'Further\ndimensions','96'),'b':(1,1,'One-way\nregions','98'),'p':(2,1,'Parallel worlds\n(decoy copies)','100'),'l':(1,2,'Continuous sending\n(never ends)','102',1)},
 [('c','d'),('c','b'),('c','p'),('b','l',1)])
flow(9,{'e':(0,0,'Entry','104'),'t':(1,0,'Per-entry phantom /\ntemp-cloud filters','106'),'a':(2,0,'Tailored journey\nand counters','108'),'g':(1,1,'Goal-chase decoy\n(rainbow-to-gold)','110'),'n':(1,2,'No real goal reached','112')},
 [('e','t'),('t','a'),('t','g'),('g','n')])
flow(10,{'g':(0,0,'Group of bots','114'),'c':(1,0,'Count over\nthreshold?','116'),'s':(2,0,'Pre-staged in\nendless region','118'),'m':(2,1,'Misbehaves?','120'),'x':(1,2,'Close: eliminate\nor export','122'),'f':(2,2,'Still functions','124')},
 [('g','c'),('c','s'),('s','m'),('m','x'),('m','f')])
flow(11,{'i':(0,0,'Contained item','126'),'s':(1,0,'Temporary shadow','128'),'e':(2,0,'Updating encasing','130'),'t':(1,1,'Force-move\n("teleport")','132'),'d':(1,2,'Destination\n(core / quarantine)','134')},
 [('i','s'),('s','e'),('e','t'),('t','d')])
flow(12,{'m':(0,0,'Entry mark','136'),'b':(1,0,'Counter / temporary /\nshadow bot','138'),'a':(2,0,'Attracting mark\n(magnet-like)','140'),'s':(1,1,'Swarm members','142'),'f':(1,2,'Intercept and\nforce-move','144')},
 [('a','b'),('b','m'),('b','s'),('s','f')])
flow(13,{'k':(0,0,'Endless core','146'),'x':(1,0,'Expel / teleport-out\nchannel','148'),'r':(2,0,'Removable drive','150'),'u':(0,2,'Sanitized update /\nupload channel','152'),'p':(2,1,'Human physical\ndestruction','154')},
 [('k','x'),('x','r'),('r','p')],[(408,460,'channels kept separate')])
flow(14,{'a':(0,0,'Threats\n(grouped)','156'),'1':(0,1,'Core box 1','158'),'2':(1,1,'Core box 2\n(diverse design)','160'),'3':(2,1,'Core box 3','162'),'c':(1,2,'Crack in one box\ndoes not free all','164',1)},
 [('a','1'),('a','2'),('2','c',1)])
flow(15,{'o':(0,0,'Observer\n(observe only)','166'),'s':(1,0,'Sub-observers','168'),'p':(2,0,'Multi-pass learning','170'),'m':(1,1,'Main brain(s)','172'),'n':(1,2,'No control taken','174',1)},
 [('s','o'),('o','p'),('p','m'),('m','n',1)])
flow(16,{'h':(1,0,'Human command','176'),'i':(0,1,'Internal\nself-kill','178'),'l':(1,1,'Layers across\ncomponents','180'),'x':(2,1,'External human-\noperated stop','182'),'v':(1,2,'Independent\nconfirmation','184')},
 [('h','i'),('h','l'),('h','x'),('x','v')])
flow(17,{'s':(0,0,'Safety-area\ncompute','186'),'b':(1,0,'Backups','188'),'i':(2,0,'Isolated resources','190'),'k':(1,1,'Compute-power knob','192'),'o':(1,2,'Learning / speed /\nsecurity','194')},
 [('s','k'),('b','k'),('i','k'),('k','o')])
flow(18,{'h':(0,0,'Hostile swarm','196'),'c':(2,0,'Counter-swarm /\nneutralizing agents','198'),'m':(1,1,'Marks + one-way gates','200'),'e':(1,2,'Endless region','202')},
 [('c','h'),('h','m'),('m','e')])
flow(19,{'d':(0,0,'DMZ\n(blocked both sides)','204'),'k':(1,0,'Mesh keys\n(tooth-by-tooth)','206'),'i':(2,0,'Interceptors:\nblock / absorb /\nbounce / scramble','208'),
 'q':(1,1,'Quarantine','210'),'e':(0,2,'Erase','212'),'s':(1,2,'Scramble /\noverwrite','214'),'f':(2,2,'Falsify','216')},[('i','q'),('q','e'),('q','s'),('q','f')])
flow(20,{'u':(0,0,'Update / upgrade','218'),'s':(1,0,'Sanitized dimension\n(same template)','220'),'c':(2,0,'Sealed and cleared','222'),'e':(2,1,'Marked entry points\nonly','224'),'b':(0,2,'Initial box','226',1)},
 [('u','s'),('s','c'),('c','e')],[(183,495,'never injected straight in')])
flow(21,{'i':(1,0,'Incoming item','228'),'l':(0,1,'Legitimate:\ncleared through','230'),'b':(2,1,'Bad-marked /\nswarm item','232'),'p':(0,2,'Proceeds','234'),'c':(2,2,'Pulled in,\ncontained','236'),'x':(2,3,'Optional expel for\nphysical destruction','238')},
 [('i','l'),('i','b'),('l','p'),('b','c'),('c','x')])
flow(22,{'o':(0,0,'Owner device / token\n(secret off-device)','240'),'v':(1,0,'Supervisor verifies\nsigned command','242'),'l':(2,0,'Lock-screen pad:\nusual code + selection','244'),
 'k':(1,1,'Halt; wipe memory;\nzeroize sealing key','246'),'d':(0,1,'Dead-man check-in\n(configurable)','248'),'u':(2,1,'Duress: apparent\nunlock + silent wipe','250'),'t':(1,2,'Test / confirm mode\n(sandbox copy only)','252',1)},
 [('o','v'),('l','v'),('v','k'),('d','k'),('u','k'),('t','k',1)])
flow(23,{'a':(0,0,'Archive room','254'),'l':(1,0,'Library room','256'),'s':(2,0,'Storage room','258'),'g':(1,1,'Contained AI output','260'),'h':(1,2,'Owner: numbered\noptions + log','262'),
 'o':(0,3,'View-only observer','264'),'b':(2,3,'Isolated brain','266')},[('g','l'),('g','h'),('o','b',1)],[(408,640,'temporary secure connection')])
def f24():
    els=[]
    for i,(x,ref) in enumerate([(100,'270'),(440,'272')]):
        els+=rect(x,200,280,300,'',ref,r=30); els+=rect(x+35,250,210,200,'',None,dash=True,r=20); els+=rect(x+80,300,120,100,'Inner case\n(item)' if i==0 else 'Next part',None)
        els.append(txt(x+140,235,'outer wall',13)); els.append(txt(x+140,475,'sealed space',13,it=True))
    els+=arrow(380,350,438,350); els.append(txt(408,560,'merge, enter, become new bubble; previous bubble vanishes',14))
    els+=rect(100,640,616,90,'Staged: sealed space → case → check safe / hiding → next bubble','274')
    save(24,els)
f24()
flow(25,{'m':(0,0,'Marked list\n(per use type)','276'),'p':(1,0,'Partner-code match','278'),'r':(2,0,'Leftover →\nendless core','280'),'d':(1,1,'Decompose to\nsmallest units','282'),
 't':(1,2,'Rebuild to task-\nspecific template','284'),'x':(2,2,'Remainder erased /\nquarantined','286'),'k':(0,2,'Linked internal\nkill switches','288',1),'s':(0,1,'Per-device\nbehavior spec','290')},
 [('m','p'),('p','r'),('p','d'),('d','t'),('t','x'),('s','t'),('k','d',1)])
flow(26,{'i':(0,0,'Intruder action','292'),'w':(1,0,'Dream world\n(in sealed bubble)','294'),'h':(2,0,'Harmful trigger:\nno real effect','296'),'r':(1,1,'Replay through real\nentry points','298'),
 's':(0,2,'Kill-switch stamp','300'),'e':(1,2,'External device /\ncloud / drive','302'),'f':(2,2,'Friend or foe?','304'),'a':(2,3,'Disable once\nor alarm','306')},
 [('i','w'),('w','h'),('w','r'),('s','e'),('e','f'),('f','a')])
flow(27,{'b':(0,0,'Attached bubble','308'),'t':(1,0,'Trail bubbles\n(redundant copies)','310'),'r':(2,0,'Reverse-time\naction','312'),'s':(0,1,'Shadow riders\n(hidden)','314'),
 'k':(1,1,'Carried re-entry\nlink','316'),'c':(2,1,'Clone bubbles\n(camouflaged)','318',1),'z':(1,2,'Last resort:\nlegally gated kill','320',1)},
 [('b','t'),('t','r'),('b','s'),('t','k'),('k','z',1),('c','r',1)])
flow(28,{'u':(0,0,'Upstream source','322'),'d':(1,0,'Door','324'),'s':(2,0,'Protected system','326'),'i':(1,1,'Same bubble + marking\ninbound and outbound','328'),
 'c':(0,2,'Door shut;\ndata kept','330'),'t':(0,3,'Traceback to\nfirst source','332'),'o':(2,2,'Door kept open:\nmonitor upstream','334'),'x':(2,3,'Close off /\ncontain','336')},
 [('u','d'),('d','s'),('d','i'),('i','c'),('c','t'),('i','o'),('o','x')])
def f29():
    els=rect(100,130,250,80,'Marking','340')+rect(466,130,250,80,'Energy pre-staged\nat containment','342')+rect(100,280,250,80,'Kill sized to attack\nsize and speed','344')+rect(466,280,250,80,'Teleport-out\n(does not wait)','346')
    els+=arrow(350,170,464,170)+arrow(591,210,591,278)+arrow(225,210,225,278)
    y=600
    for side in (0,1):
        x=150 if side==0 else 470
        els.append(f'<polygon points="{x},{y} {x+190},{y+40} {x},{y+80}" fill="white" stroke="black" stroke-width="2" transform="{"" if side==0 else f"rotate(180 {x+95} {y+40})"}"/>')
    els.append(txt(408,540,'meshing teeth (swivel; seesaw both sides or curved)',14)); els.append(txt(408,740,'348',15,b=True))
    els+=arrow(80,640,140,640)+arrow(670,640,740,640)
    els.append(txt(408,790,'squeeze through; swivel closed to compress and shoot out',13,it=True))
    save(29,els)
f29()

flow(30,{'v':(1,0,"Owner-only verifier\n(system's own stop)",'350'),'c':(1,1,'Multiple check-downs','352'),
 'l':(0,2,'Lock-screen path\n(usual code + selection)','354'),'d':(1,2,'Dead-man /\nmissed check-in','356'),'h':(2,2,'External human\nstop','358'),
 'a':(1,3,'Additional owner-only\ntermination method(s)','360',1),'t':(0,3,'Test / confirm\n(sandbox copy)','362',1),'s':(2,3,'Stop executes','364')},
 [('v','c'),('c','l'),('c','d'),('c','h'),('d','s'),('h','s'),('a','s',1)],[(408,670,'redundant ways: usable if the phone is broken or not with the owner')])
def f31():
    els=rect(70,100,676,610,'',None)
    boxes=[(100,130,"System's control",'366'),(440,130,'Core','368'),(100,430,'Upload place','370'),(440,430,'Download place','372')]
    for x,y,lab,ref in boxes:
        els+=rect(x,y,276,240,'',ref,dash=True,r=30); els.append(txt(x+138,y+25,'endless core (camouflaged)',12,it=True))
        els+=rect(x+48,y+70,180,110,lab,None)
    els.append(txt(408,740,'Isolated space (374)',15))
    save(31,els)
f31()
flow(32,{'i':(1,0,'Isolated space','376'),'f1':(0,1,'Factory 1:\nstocks inactive bots;\nrefills empty places','378'),'f2':(1,1,'Factory 2:\nreturns wiped /\nquarantined','380'),'f3':(2,1,'Factory 3:\n3 shadow main brains\n+ shadow observer','382'),
 'dr':(0,2,'Door: bot pushed\nout = activated','384'),'sc':(2,2,'Shadow copies\nfor each bot','386')},
 [('i','f1'),('i','f2'),('i','f3'),('f1','dr'),('f3','sc'),('sc','dr',1)])
def f33():
    els=rect(100,150,200,90,'Origin','388')+rect(516,150,200,90,'Destination','390')
    els.append('<line x1="300" y1="195" x2="514" y2="195" stroke="black" stroke-width="2" stroke-dasharray="3,6" marker-end="url(#a)"/>')
    els.append(txt(408,180,'temporary shadow link',13)); els.append(txt(408,225,'vanishes as traveled (one-way)',13,it=True))
    els+=rect(250,330,316,80,'Outside: no entry by a vanished link','392',dash=True)
    els+=rect(100,520,270,90,"Internal stop (executable\nby the system's control)",'394')+rect(446,520,270,90,'Further stop\nfor humans','396')
    save(33,els)
f33()

flow(34,{'b':(1,0,'Stop instances in bubbles\nspread across hosts','398'),'t':(0,1,'Television\n(via its remote)','400'),'f':(1,1,'Fax connection','402'),'o':(2,1,'Other host that can be\nactivated / show a screen','404'),
 'c':(1,2,'Code screen (tailored to\nhost system interface)','406'),'n':(1,3,'Owner enters contact\nnumber, then owner code','408'),'v':(1,4,'Owner-only verification\n→ stop','410')},
 [('b','t'),('b','f'),('b','o'),('t','c'),('f','c'),('o','c'),('c','n'),('n','v')],[(408,800,'each host route is also a check-down layer; no numbers or codes shown')])
print('drew',len(os.listdir(OUT)))

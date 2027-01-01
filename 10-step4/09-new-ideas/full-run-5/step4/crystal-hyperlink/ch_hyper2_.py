""": hyper unit, primary case per the clarification - heat passes through the sealed shell into the stacked cooling, no stray loss out the sides.
Head to head (same 4P crystal, 3,600 W, the hs 3,500-12,500 W/m2K on the coolant side): (1) hyper unit, (2) PN-9A single crystal with the normal face cooling,
(3) standard liquid cold-plate rack, (4) standard air rack. Real 1-D conduction + contact resistance + convection; spreading in a high-k shell counted as a
larger outer face (approximation, stated). Fully sealed and leaky cases kept as references (HYPER file). Writes CRYSTAL-HYPERLINK-HYPER2-.json (new). No packet."""
import json,math,os,sys
H=os.path.dirname(os.path.abspath(__file__))+'/'
A=5773e-6; W=3600.0; WID=math.sqrt(5773)/1000; HS=(3500,12500); TC=25.0
TIM=(5e-6,2e-5)            # PUBLIC high-performance TIM contact resistance, m2K/W (5-20 mm2K/W)
SUBGAP={'seated (crystal face on the shell, TIM only)':(None,0.0),'water / gelled water':(0.6,None),'oil (the-named)':(0.13,None),'silicone gel (the-named)':(0.18,None),
        'thermal paste (PUBLIC)':(4.0,None),'open Ga-alloy liquid metal (PUBLIC; the open pick, not the reserved paste)':(16.5,None)}
GAPS=(10e-6,100e-6,1e-3)
SHELL={'silicon (the crystal)':148,'diamond CVD (the-named)':2000,'silicon carbide (the-named)':370,'glass / fused silica':1.4}
T_SH=0.005
AIR_RSA=(0.08,0.2)         # PUBLIC best large air heat sinks, K/W (sink to air) - at 3.6 kW this is the air limit
def hyper(sub,gap,shell,hs,tim,faces):
    k,_=SUBGAP[sub]; ks=SHELL[shell]
    Ain=A*faces; Aout=((WID+2*T_SH)**2)*faces if ks>=148 else Ain     # high-k shell spreads to its full outer face
    R=0.0; parts={}
    if k is not None: parts['substance gap']=gap/(k*Ain)
    parts['shell']=T_SH/(ks*Ain); parts['TIM shell-plate']=tim/Aout; parts['coolant (the hs)']=1/(hs*Aout)
    R=sum(parts.values); return TC+W*R,{p:round(W*v,2) for p,v in parts.items}
def pn9a(hs,faces=2): return TC+W/(hs*A*faces),{'coolant at the faces (the hs, no shell, no TIM)':round(W/(hs*A*faces),2)}
def coldplate(hs,tim,faces=1):
    parts={'TIM die-plate':tim/(A*faces),'plate wall (Cu 3 mm, PUBLIC)':0.003/(400*A*faces),'coolant (same hs range)':1/(hs*A*faces)}
    return TC+W*sum(parts.values),{p:round(W*v,2) for p,v in parts.items}
def air(rsa,tim):
    parts={'TIM':tim/A,'sink to air':rsa}; return TC+W*sum(parts.values),{p:round(W*v,2) for p,v in parts.items}
rows=[]
for hs in HS:
    for tim in TIM:
        for faces in (1,2):
            for shell in SHELL:
                for sub in SUBGAP:
                    for gap in ([0.0] if SUBGAP[sub][0] is None else GAPS):
                        T,p=hyper(sub,gap,shell,hs,tim,faces); rows.append(dict(form='hyper unit (stacked on cooling, sealed sides)',hs=hs,TIM=tim,faces=faces,shell=shell,substance=sub,gap_um=round(gap*1e6,1),T_hot=round(T,1),dT_breakdown=p))
        T,p=coldplate(hs,tim); rows.append(dict(form='standard liquid cold-plate rack',hs=hs,TIM=tim,faces=1,T_hot=round(T,1),dT_breakdown=p))
        T,p=coldplate(hs,tim,2); rows.append(dict(form='standard liquid cold-plate rack (two-sided)',hs=hs,TIM=tim,faces=2,T_hot=round(T,1),dT_breakdown=p))
    for f in (1,2):
        T,p=pn9a(hs,f); rows.append(dict(form='PN-9A single crystal, the normal face cooling',hs=hs,faces=f,T_hot=round(T,1),dT_breakdown=p))
for rsa in AIR_RSA:
    for tim in TIM:
        T,p=air(rsa,tim); rows.append(dict(form='standard air rack (best large heat sink)',R_sa=rsa,TIM=tim,T_hot=round(T,1),dT_breakdown=p))
def best(form,**kw):
    c=[r for r in rows if r['form']==form and all(r.get(k)==v for k,v in kw.items)]; return min(c,key=lambda r:r['T_hot']) if c else None
def worst(form,**kw):
    c=[r for r in rows if r['form']==form and all(r.get(k)==v for k,v in kw.items)]; return max(c,key=lambda r:r['T_hot']) if c else None
h2h={}
for hs in HS:
    for faces in (1,2):
        h2h['hs %d, %d cooled face(s)'%(hs,faces)]={
          'hyper unit, best (seated, high-k shell, best TIM)':best('hyper unit (stacked on cooling, sealed sides)',hs=hs,faces=faces),
          'hyper unit, floating crystal 100 um in water':best('hyper unit (stacked on cooling, sealed sides)',hs=hs,faces=faces,substance='water / gelled water',gap_um=100.0),
          'hyper unit, floating crystal 1 mm in water':best('hyper unit (stacked on cooling, sealed sides)',hs=hs,faces=faces,substance='water / gelled water',gap_um=1000.0),
          'PN-9A single crystal, the normal face cooling':best('PN-9A single crystal, the normal face cooling',hs=hs,faces=faces),
          'standard liquid cold-plate rack':best('standard liquid cold-plate rack' if faces==1 else 'standard liquid cold-plate rack (two-sided)',hs=hs)}
air_best=best('standard air rack (best large heat sink)')
cap={'hyper unit (sealed sides, silicon shell, still air outside)':'stray to room ~2.3 W of 3,600 W (0.06 %) in the HYPER model -> ~99.9 % of heat into the cooling loop',
     'standard direct-to-chip liquid rack':'PUBLIC typical: roughly 70-90 % of rack heat to the liquid, the rest to room air (memory, power parts, fans)',
     'standard air rack':'0 % to liquid: all heat to room air (fans and room cooling)','PN-9A with the cooling':'capture share not stated in the text (the-OPEN)'}
out={'what':__doc__,'rows':rows,'head_to_head':h2h,'air_rack_best':air_best,'heat_capture':cap,
 'verdict':{'cooler?':'NO against PN-9A with the face cooling and NO against a liquid cold plate at the same coolant hs: the sealed shell adds shell + contact (TIM) resistance on the path, so the hyper unit runs hotter by those terms; a seated crystal in a diamond / silicon shell comes close (the shell spreads heat to a slightly larger face). A floating crystal in still liquid is far hotter: the liquid gap is the dominant resistance (1 mm of water ~1,000 K at 3.6 kW). YES against a standard air rack, which cannot hold 3.6 kW on one package at all.',
   'more efficient?':'YES on heat capture: with sealed, insulated sides almost all heat (~99.9 %) goes into the stacked cooling, vs ~70-90 % for typical liquid racks and 0 % for air racks - less room cooling and less stray heat into neighbours. Chip efficiency itself follows temperature (cooler = less leakage); since the hyper unit is not cooler than PN-9A direct cooling, there is no chip-efficiency gain over PN-9A; there is one over air.',
   'what would make it cooler':'seat the crystals on the cooling-side wall (no floating gap), use a high-k shell (diamond / silicon / SiC) as the spreader, cool two faces, or let the substance flow through the cooling (the flood / empty plumbing) instead of a sealed still fill'}}
o=json.dumps(out,sort_keys=True,default=str); out['pass2']='unchanged' if o==json.dumps(json.loads(o),sort_keys=True) else 'moved'
fd=os.open(H+'CRYSTAL-HYPERLINK-HYPER2-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0,default=str).encode); os.close(fd)
for k,v in h2h.items:
    print(k); [print('  ',kk,vv['T_hot'] if vv else None) for kk,vv in v.items]
print('air best',air_best['T_hot'])

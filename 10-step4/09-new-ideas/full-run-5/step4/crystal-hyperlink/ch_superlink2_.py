""": the superlink (PPA-18 equal-length branching H-tree carrying energy, coolant, light and data; RACKLINK and SUPERUNIT of PPA-16, incl. 8.16 short light
and radio links: light through glass and clear solids, mm-wave / sub-THz radio through ceramics, glass and many gels but not metal or much water, ultra-wideband,
radio priming pin) added to the hyper unit and every form: inside the unit, between units, and through the shell, rack / room walls and building walls to
outside units. Real loss models, PUBLIC values marked. Writes CRYSTAL-HYPERLINK-SUPERLINK2-.json (new; supersedes SUPERLINK v1, whose summary line gave 1.5 dB for an uncoated silicon shell instead of the computed 3.2 dB). No packet."""
import json,math,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
C=2.998e8
def fres(n1,n2): return ((n1-n2)/(n1+n2))**2
def dB(T): return round(-10*math.log10(T),3) if T>0 else None
# PUBLIC 3GPP TR 38.901 Table 7.4.3-1 material penetration loss (dB), f in GHz
PEN={'standard glass':lambda f:2+0.2*f,'IRR (low-E) glass':lambda f:23+0.3*f,'concrete':lambda f:5+4*f,'wood':lambda f:4.85+0.12*f}
F_GHZ=(2.4,5.8,28,60,140)
WALLS={'hyper-unit shell: silicon crystal':dict(opt_n=3.48,opt_transparent=(1310,1550),rf='glass-class dielectric (approx: standard-glass formula)',metal=False),
       'hyper-unit shell: glass / fused silica':dict(opt_n=1.45,opt_transparent=(850,1310,1550),rf='standard glass',metal=False),
       'rack wall: steel / aluminium (PUBLIC)':dict(opt_n=None,opt_transparent=,rf='metal: shielded (Faraday) - needs an aperture, window or feedthrough',metal=True),
       'room wall: the wall-and-floor rack (PPA-FS-G), concrete':dict(opt_n=None,opt_transparent=,rf='concrete',metal=False),
       'building wall: concrete with a glass window':dict(opt_n=1.5,opt_transparent=(850,1310,1550),rf='standard glass (window) / concrete (wall)',metal=False),
       'building wall: low-E glazing':dict(opt_n=1.5,opt_transparent=(850,1310,1550),rf='IRR (low-E) glass',metal=False)}
def wall_rows:
    out=[]
    for w,v in WALLS.items:
        row=dict(wall=w)
        if v['opt_n']:
            R=fres(v['opt_n'],1.0); row['optical_through_solid']=dict(uncoated_2_faces_dB=dB((1-R)**2),AR_coated_2_faces_dB=dB((1-0.005)**2),bands_nm=v['opt_transparent'],seal='intact (no penetration)')
        else: row['optical_through_solid']='opaque: needs a window or a hermetic fibre feedthrough'
        if v['metal']: row['rf']=dict(note=v['rf'],seal='aperture breaks the shield; feedthrough keeps it')
        else:
            mat='concrete' if 'concrete' in v['rf'] and 'window' not in v['rf'] else 'IRR (low-E) glass' if 'IRR' in v['rf'] else 'standard glass'
            row['rf']={'%g GHz'%f:round(PEN[mat](f),1) for f in F_GHZ}; row['rf_material']=mat
            if 'window' in w: row['rf_concrete_part']={'%g GHz'%f:round(PEN['concrete'](f),1) for f in F_GHZ}
        row['fibre_feedthrough']=dict(loss_dB='~0.1-0.5 per hermetic feedthrough / connector pair (PUBLIC approx)',seal='hermetic glass-sealed (PUBLIC practice)')
        row['conductive_feedthrough']=dict(loss='I^2 R (the PDN 1.4-2.1 % budget)',seal='glass-to-metal hermetic seal (PUBLIC); each pin is a seal point')
        out.append(row)
    return out
SCALES={'inside the unit (chip / crystal)':0.05,'between units (stacked, PC)':0.5,'rack':2.0,'container':12.0,'wrap (per m)':1.0,'room (the 10 m room)':10.0,'building (storeys + floor)':100.0,'outside unit (1 km)':1000.0}
LINKS={'superlink H-tree, guided light (SiN / fibre class, n~1.47)':dict(n=1.47,dB_per_m=0.35e-3,lanes='many (WDM)',lane_Gbps='100-200 (PUBLIC per-lane optics)',seal='through-solid at the shell; fibre feedthrough at metal / concrete walls'),
       'free-space optical (the RACKLINK light)':dict(n=1.0,dB_per_m=None,lanes='many beams',lane_Gbps='10-100+ (PUBLIC FSO / short-reach)',seal='intact through clear solids and windows'),
       'mm-wave radio 60 GHz (the RACKLINK radio)':dict(n=1.0,f=60,lanes='few channels',lane_Gbps='~1-10 (PUBLIC 60 GHz)',seal='intact through glass / ceramic / gel; blocked by metal and much water'),
       'sub-THz radio 140 GHz (the RACKLINK sub-THz)':dict(n=1.0,f=140,lanes='few',lane_Gbps='10-100 (PUBLIC lab links)',seal='intact through glass / ceramic; blocked by metal, water, concrete'),
       'ultra-wideband radio (the RACKLINK UWB)':dict(n=1.0,f=6.5,lanes='1',lane_Gbps='<0.03 (PUBLIC UWB data)',seal='intact; passes thin walls'),
       'copper superlink branch (electrical)':dict(n=1.5,lanes='per pair',lane_Gbps='~50-200 PAM4 over short reach (PUBLIC); loss rises with length',seal='conductive feedthrough per pin')}
def fspl(d,f_ghz): return 20*math.log10(d)+20*math.log10(f_ghz*1e9)-147.55
def link_rows:
    out=[]
    for sc,d in SCALES.items:
        for ln,v in LINKS.items:
            r=dict(scale=sc,distance_m=d,link=ln,latency_ns=round(d*v['n']/C*1e9,3),lane_Gbps=v['lane_Gbps'],lanes=v['lanes'],seal=v['seal'])
            if v.get('dB_per_m') is not None: r['path_loss_dB']=round(v['dB_per_m']*d,4)
            if v.get('f'): r['free_space_path_loss_dB']=round(fspl(d,v['f']),1); r['note']='antenna gains (PUBLIC, tens of dBi for mm-wave) offset this; walls add the penetration loss table'
            if ln.startswith('free-space'): r['note']='loss set by beam divergence vs receiver aperture and alignment; ~0 dB over cm-m with matched optics, weather loss outdoors (PUBLIC FSO)'
            out.append(r)
    return out
def htree:
    out=[]
    for lv in range(1,11):
        ends=2**lv; side=0.05*2**((lv-1)//2)  # H-tree over a square that doubles every two levels (from a 5 cm crystal face)
        L=side*(1-2**(-math.ceil(lv/2)))*1.0+side*(1-2**(-math.floor(lv/2)))
        out.append(dict(levels=lv,end_points=ends,square_side_m=round(side,3),root_to_end_m=round(L,4),skew_ps=0.0,latency_ns_guided=round(L*1.47/C*1e9,3)))
    return out
out={'what':__doc__,'walls':wall_rows,'links_by_scale':link_rows,'h_tree':htree,
 'scores':{'inside the unit':'H-tree guided light: zero skew, ~0.25 ns per 5 cm, many WDM lanes; copper branch for power (the PDN 1.4-2.1 %)',
   'between units':'stack-face light or 60 GHz / sub-THz through the crystal shells - seal intact; free-space light best bandwidth, mm-wave easiest alignment',
   'through the shell':'light through a silicon (1310/1550) or glass (850-1550) shell: ~0.04 dB with AR coating, 3.2 dB (Si, 30.6 % per face) / 0.3 dB (glass) uncoated - no hole, seal intact; radio passes the shell like glass (2.4-30 dB from 2.4-140 GHz by the standard-glass formula)',
   'through rack walls':'metal walls block light and radio: a window, an aperture (breaks the shield) or a hermetic fibre / conductive feedthrough (seal point) is needed',
   'through room / building walls':'concrete costs 15 dB at 2.4 GHz and 117 dB at 28 GHz (3GPP formula): radio through concrete is only practical at low GHz and low rate; light needs a window (~0.3 dB) or a fibre sleeve (~0.1-0.5 dB); low-E glazing costs 24-65 dB for radio',
   'outside units':'fibre: 0.35 dB/km and ~4.9 us/km; free-space light: ~3.3 us/km, weather-limited; radio: free-space path loss + antenna gain',
   'speed':'equal-length H-tree removes skew; latency floor stays path / (c / n): guided light ~4.9 ns per m, free space ~3.3 ns per m; bandwidth grows with lanes (WDM, more beams), not with any faster-than-light path'}}
o=json.dumps(out,sort_keys=True,default=str); out['pass2']='unchanged' if o==json.dumps(json.loads(o),sort_keys=True) else 'moved'
fd=os.open(H+'CRYSTAL-HYPERLINK-SUPERLINK2-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0,default=str).encode); os.close(fd)
for w in out['walls']: print(w['wall'][:40],w.get('optical_through_solid') if isinstance(w.get('optical_through_solid'),str) else w['optical_through_solid']['uncoated_2_faces_dB'],w['rf'] if isinstance(w['rf'],dict) and 'note' not in w['rf'] else 'shield')
print(out['h_tree'][:4])

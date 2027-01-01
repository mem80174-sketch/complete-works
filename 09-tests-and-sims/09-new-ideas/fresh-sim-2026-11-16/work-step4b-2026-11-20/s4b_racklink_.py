#!/usr/bin/env python3
"""RACKLINK /: #266 upgraded #11 rack board with prism radio-optic rack-to-part links.
Public physics only, sized from the shapes. No official number moves. OPEN where unknown."""
import json, math
c=299792458.0; mu0=4e-7*math.pi; rho_cu=1.68e-8   # public constants
su=json.load(open('SUPERUNIT--2026-11-24.json'))
hops={'wrap_best_avg':su['hop_geometry']['wrap']['best']['avg_m'],'wrap_mid_avg':su['hop_geometry']['wrap']['mid']['avg_m'],
      'wrap_worst_max':su['hop_geometry']['wrap']['worst']['max_m'],'rack_mid_avg':su['hop_geometry']['racks']['mid']['avg_m'],
      'rack_worst_avg':su['hop_geometry']['racks']['worst']['avg_m'],'board_close':0.05}
def fspl(d,f): return 20*math.log10(4*math.pi*d*f/c)       # isotropic free-space path loss (Friis), public
def skin(f): return math.sqrt(rho_cu/(math.pi*f*mu0))          # copper skin depth, public
bands=[ # name, f (Hz), public band note
 ('near-field magnetic / inductive (13.56 MHz, ISM / NFC)',13.56e6,'public ISM band; reactive near field at hop distances; passes non-metals, blocked by metal'),
 ('UWB (6.5 GHz, FCC 3.1-10.6 GHz)',6.5e9,'public FCC UWB band; passes plastics, glass, wood; metal reflects'),
 ('60 GHz mm-wave (57-71 GHz FCC unlicensed)',60e9,'public: O2 absorption peak about 15 dB/km (negligible at under 1 m); IEEE 802.11ad/ay multi-Gb/s'),
 ('D-band sub-THz (140 GHz, 110-170 GHz)',140e9,'public research band for short chip/board links; passes plastics/ceramics, water absorbs strongly'),
 ('sub-THz (300 GHz, IEEE 802.15.3d 252-325 GHz)',300e9,'public standard for short-range links up to about 100 Gb/s; very short range'),
]
res={'hops_m':hops,'bands':[]}
for n,f,note in bands:
    lam=c/f; r={'band':n,'f_Hz':f,'wavelength_m':lam,'near_field_edge_m(lambda/2pi)':lam/(2*math.pi),'cu_skin_depth_um':skin(f)*1e6,'note':note,'fspl_dB':{}}
    for k,d in hops.items: r['fspl_dB'][k]=round(fspl(d,f),1) if d>lam/(2*math.pi) else 'near field (FSPL n/a)'
    res['bands'].append(r)
# optical: silicon transparency edge from public bandgap 1.12 eV
res['optical']={'si_bandgap_eV':1.12,'si_transparent_beyond_um':round(1.23984/1.12,3),
 'note':'1310/1550 nm light passes through silicon (silicon photonics, public); visible light is absorbed by silicon; glass/clear solids pass visible and IR ( clear solids). Collimated beam: geometric loss depends on optics (OPEN).'}
# choice 2: pinch vs no-pinch per area, public facts
res['choice2_public']={'G657_A1_10mm_1turn_1550_dB_max':0.75,'G657_A2_7.5mm_1turn_1550_dB_max':0.5,'G657_B3_5mm_1turn_1550_dB_max':0.15,
 'source':'ITU-T G.657 (08/2024) Tables 1-2; FOA reference'}
json.dump(res,open('RACKLINK--2026-11-24.json','w'),indent=1)
for b in res['bands']: print(b['band'],'| lambda %.4g m | NF edge %.4g m | Cu skin %.3g um |'%(b['wavelength_m'],b['near_field_edge_m(lambda/2pi)'],b['cu_skin_depth_um']),b['fspl_dB'])
print(res['optical'])

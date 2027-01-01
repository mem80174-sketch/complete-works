from model import *
import csv
r1=json.load(open(H+'/raw/001.json')); r2=json.load(open(H+'/raw/002.json')); r3=json.load(open(H+'/raw/003.json')); S=json.load(open(H+'/raw/system.json'))
A=r1['avg_real']; TW=r1['tower']
rows=[]
def add(src,combo,settings,res): rows.append([src,combo,settings,res])
f=lambda x:f'{x:.3f}'
add('Prism concept section 10','passive silicon nitride paths, unequal, deskew at top latch','two paths, TIA receivers',f(TW['combined_literal'])+' pJ/bit against '+f(TW['std_optical'])+' for one standard path')
add('Prism concept section 17','shaft one third up then edges, color per layer','12 dies',f"{TW['shaft_edge']['hybrid_dB']:.1f} dB against {TW['shaft_edge']['central_dB']:.1f} dB central")
add('Prism concept section 23','photodiode-driven latch','2 fF, 0.2 V, 0.03 pJ clock',f(TW['rxless_hg'])+' pJ/bit')
add('Prism concept 23.15','latch-coordinated laser gating on bursty traffic','50 percent use',f(r1['holdgate']['burst']['0.5']['gated_hg'])+' against '+f(r1['holdgate']['burst']['0.5']['gated_nrz'])+' for plain idle gating')
add('Prism concept 23.18','heat reuse with warm water','80 C to 35 C, ZT 1',f"{100*r1['addons']['heat_reuse']:.1f} percent of heat")
add('Base v6','glass core, paths everywhere, hub latch','glass 0.034 dB/cm, 100 mm',f(TW['reach']['100']['hg'])+' pJ/bit against '+f(TW['reach']['100']['copper'])+' copper')
add(' PK5','hybrid 3.5D package with optical global routes','8 near copper stacks plus 16 far at 100 mm',f(S['hybrid_package']['8+16@100']['optical_far'])+' against '+f(S['hybrid_package']['8+16@100']['copper_far'])+' all copper')
add(' pick 171','interleaved cooling channels','every 4 dies',f"{TW['thermal']['interleaved_every4']:.1f} K rise")
add('','open side with four feeders','4 feeds',f"{r2['open_side']['4']['total_W']:.0f} W against {r2['nvl72_shelves']['total_W']:.0f} W for the NVL72 shelf layout")
add(' cup combo','full fill of the path with close packing','FCC packing',f"{100*r3['packing']['fcc']:.0f} percent fill against {100*r3['packing']['simple_cubic']:.0f} percent")
add(' stripped path','thick light-only path, no store','free-space 1 mm beam over 1 m',f"{100*r3['freespace_1mm_beam']['1']:.0f} percent of light caught")
add(' hybrid','light lane and carriers sharing one tube','half area each','0.5 of each single-mode capacity; carriers have no specified speed')
add(' core A','color-decode core','2 of 16 colors',f"{math.log2(120):.1f} bits per symbol")
add('bundle 11 X-hub','3D conical spread entry','64 nodes',f"{json.load(open(H+'/raw/partners.json'))['030']['result']['cube_hops']:.2f} hops against {json.load(open(H+'/raw/partners.json'))['030']['result']['flat_hops']:.2f} flat")
add('bundle 10 overflow','congestion-triggered overflow lanes','70 percent load',f"{r3['congestion']['0.7']['shoulder']['mean']:.2f} ticks delay against {r3['congestion']['0.7']['lpi']['mean']:.2f} for low-power idle")
b=S['search_best_his_only']; add('this search','per-lane choice of HoldGate or polarity coding, photodiode latch','8 Gb/s, one path',f(b['pJ'])+' pJ/bit')
b=S['search_best_his_only_tia']; add('this search','per-lane choice of HoldGate or polarity coding, standard receiver','8 Gb/s, one path',f(b['pJ'])+' pJ/bit')
with open(H+'/BEST-COMBOS.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['source','combo','settings','retest_result']); w.writerows(rows)

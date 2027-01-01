"""Filed diode-made media D1 to D3, where the medium itself computes.
Each candidate is scored two ways: analog in-memory (1 switch per op) and digital (100 switches per 8-bit op).
Local wiring energy is included. Run: python3 media_test.py"""
import json, math, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE,'common'))
from media import *
eps0=8.854e-12
OUT={'baseline':baseline()}
assert abs(BASE_J_PER_OP-222.2e-15)<1e-15

def both(name, E, t, area, layer, **kw):
    a=evaluate(name+' [analog]', E, t, area, layer, switches=1, **kw)
    d=evaluate(name+' [digital]', E, t, area, layer, switches=DIGITAL_SWITCHES, **kw)
    return [a,d]

d1=[]
for mu,L in ((0.01,10.0),(1.0,3.0),(10.0,1.0)):
    f=mu*1e-4*1.0/(L*1e-6)**2
    Cj=eps0*3*(L*1e-6)**2/100e-9
    d1+=both(f'D1 filed mu {mu} L {L}um', 0.5*Cj, 1/f, (2*L)**2, 2*L, wire_V=1.0, bits_per_dev=0,
             source='filed transit relation; capacitance from geometry', note='plain diode junction stores nothing')
pub1=[]
pub1+=both('D1 organic filament synapse', 1.23e-15, 115e-9, 0.25, 1.0, bits_per_dev=5, retention_s=1e6, wire_V=1.0,
          source='Liu et al. Nat Commun 2023 (50 nm, 21 to 115 ns, 32 states, 1e6 s, 1 kb array); 1.23 fJ Xu et al. Sci Adv 2016', note='best figures from two papers combined; 0.5 um pitch assumed')
pub1+=both('D1 OECT', 10e-12, 1/26e3, 400, 20, bits_per_dev=10, wire_V=0.5,
          source='Sci Adv ady0279 26 kHz on 20 by 10 um; about 10 pJ in Joule 2021 review; 10-bit states Nat Electron 2023', note='')
pub1+=both('D1 organic FET 40 MHz', 0.5*eps0*4*(5e-6)**2/10e-9*3**2, 1/40e6, 100, 10, bits_per_dev=0, wire_V=3.0,
          source='Sci Adv aeb9693 40 MHz flexible organic transistor', note='gate energy from assumed 5 by 5 um gate')
OUT['D1_filed']=d1; OUT['D1_published']=pub1

d2=[]
for d in (2.0,5.0,18.0):
    A=math.pi*(d*1e-6/2)**2
    Cj=eps0*12.9*A/0.5e-6
    for Rc in (10,1e5,1e6):
        f=min(1/(2*math.pi*(100+Rc)*Cj), 1e5/(2*math.pi*0.5e-6))
        pitch=1.5*d
        d2+=both(f'D2 {d}um Rc {Rc:g}', 0.5*Cj, 1/f, pitch**2, pitch, bits_per_dev=0, wire_V=1.0,
                  source='filed RC relation; 18 um from Nature 2026 fluidic microLED assembly', note='diode stores nothing')
OUT['D2']=d2
OUT['diode_only_cascade']={f'Vf {vf}':[round(x,3) for x in diode_cascade(1.0,vf)] for vf in (0.2,0.3,0.6)}

cry=IN['cryo']; d3=[]
for label,E,f,jj in (('RSFQ 8-bit op 100 gates',1e-15,20e9,100),('AQFP 8-bit adder',12e-18,5e9,1000)):
    for cl,w in (('large 360 W/W',cry['large_W_per_W']),('small PT415',cry['small_W_per_W'])):
        area=jj*1e8/3.8e6
        # heat budget at the cold stage: the wall budget of the baseline system divided by the cooler ratio
        r=evaluate(f'D3 {label}, {cl}', E, 1/f, area, 500, bits_per_dev=area*1e-8*0.4e6, wall_per_W=w,
            heat_W_per_L=BASE_W_PER_L/w,
            source='RSFQ about 10 aJ per gate; AQFP 8-bit adder about 12 aJ at 5 GHz; 3.8M junctions per cm2; 0.4 Mbit/cm2 Sci Rep 2023', note='junction counts assumed; cryostat volume not counted')
        d3.append(r)
OUT['D3']=d3
OUT['memristive_reference']=dict(TFLOPS_per_W=[28.63,40.91], x_baseline=[28.63e12/BASE_OPS_PER_J,40.91e12/BASE_OPS_PER_J], on_chip_Mb=64,
    source='Khwa et al. Nature 2025, 22 nm, 64 Mb memristor, mixed precision')
# overhead sweep for the best organic case
OUT['overhead_sweep']={str(o):evaluate('x',1.23e-15,115e-9,0.25,1.0,wire_V=1.0,overhead=o)['x_baseline_per_watt'] for o in (1,10,100,1000)}
json.dump(OUT, open(os.path.join(HERE,'raw','media.json'),'w'), indent=1)
def p(r): print(f"{r['name']:42s} E {r['E_wall_J']*1e15:9.3g}fJ xW {r['x_baseline_per_watt']:8.3g} t {r['switch_s']:8.2g} xL {r['x_baseline_per_L']:8.3g} {r['limited_by']:11s} xM {r['x_baseline_memory']:8.3g}")
for r in d1+pub1+d2+d3: p(r)
print(OUT['overhead_sweep'])

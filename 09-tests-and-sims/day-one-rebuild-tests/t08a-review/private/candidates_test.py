"""PRIVATE. Candidate media proposed in the Dec 4 HyperID work for the medium that stores and computes.
Run: python3 private/candidates_test.py"""
import json, math, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(HERE),'common'))
from media import *
HERE=os.path.dirname(os.path.abspath(__file__))
eps0=8.854e-12
OUT={'baseline':baseline}
def both(name,E,t,area,layer,**kw):
    return [evaluate(name+' [analog]',E,t,area,layer,switches=1,**kw), evaluate(name+' [digital]',E,t,area,layer,switches=DIGITAL_SWITCHES,**kw)]
rows=[]
# Polariton liquid light. Pump fluence 39 uJ/cm2 threshold over a 2x2 um cavity, run at 2x threshold.
pump = 2*39e-6*1e-8*4   # J
rows+=both('polariton integrated 2x2 um', pump+10e-15, 1e-12, 4*2, 20, bits_per_dev=1, retention_s=1e-12, drive_eff=0.3,
    source='Light Sci Appl 2025 s41377-025-02050-2: 2x2 um, threshold 39 uJ/cm2, ~10 fJ switching, ps', note='pump at 2x threshold; laser wall-plug 0.3 assumed; state lasts about 1 ps')
pump2 = 2*180e-6*1e-8*(math.pi*20*13)
rows+=both('polariton vertical cavity NOR gate', pump2+4e-12, 1e-12, 40*26, 20, bits_per_dev=1, retention_s=1e-12, drive_eff=0.3,
    source='Nat Commun 2024 s41467-024-49690-3: ~1 ps, 4 pJ control, 40x26 um pump; 180 uJ/cm2 from Zasedatelev 2019', note='')
# Ionic liquid / iontronic
rows+=both('iontronic fluidic memristor', 23e-15, 4.8e-3, 100, 10, bits_per_dev=1, retention_s=4.8e-3, wire_V=1.0,
    source='angstrom fluidic memristor 2-23 fJ per spike; Kamsma PNAS 2024 4.8 ms', note='10 um pitch assumed; memory fades in ms')
rows+=both('iontronic 1 um channel at 1 V', 23e-15, (1e-6)**2/(7.6e-8*1.0), 4, 2, bits_per_dev=1, retention_s=(1e-6)**2/(2*1e-9), wire_V=1.0,
    source='ion drift L^2/(mu V) with K+ mobility 7.6e-8', note='scaled estimate, not a built device')
# MOF
rows+=both('MOF single crystal memristor', 10e-3*0.081, 0.227, 100, 10, bits_per_dev=1, retention_s=2e7,
    source='Commun Mater 2024 s43246-024-00573-6 table 1: set 0.227 s, 10 mW threshold, 81 ms spike, retention to 2e7 s', note='10 um pitch assumed')
# Liquid crystal
rows+=both('ferroelectric liquid crystal', 0.5*eps0*10*(5e-6)**2/2e-6*5**2, 160e-6, 25, 5, bits_per_dev=1, wire_V=5.0,
    source='FLC switching about 160 us', note='5 um pixel at 5 V assumed')
# Fluidic bubble logic
E_b = 0.5*6894.76*0.2e-9*0.010
rows+=both('bubble logic', E_b, 2e-3, 200*200, 200, bits_per_dev=1,
    source='Prakash and Gershenfeld Science 2007: 2 ms gate, 0.5 psi, 0.2 uL/s, 10 ms toggle', note='')
OUT['rows']=rows
OUT['polariton_pump_J']={'integrated':pump,'vertical':pump2}
# break-even pump fluence for the integrated cavity
OUT['polariton_break_even_fluence_uJ_cm2']=(BASE_J_PER_OP*0.3)/(4e-8)*1e6
import system as SY
# The materials as the carrier: conductivity needed to match the baseline pad with no graphite
need_k=(SY.H/4)/(100e-6/6.0)
OUT['materials_break_even']=dict(carrier_k_to_match_pad_without_graphite=need_k,
  carrier_k_for_30K_on_core=(SY.H/4)/((30-10)*2*SY.LD['core_m2']/SY.Q-SY.R_CP),
  cladding_permittivity_to_beat_low_k=2.4)
A=SY.LD['core_m2']; Q=SY.Q
pp={}
pp['new media family 1 bond line K']=dict(aligned_BN=Q/A/2*2.78e-6, baseline_pad=Q/A/2*100e-6/6.0)
pp['new media family 3 light loss dB']={f'{n} {L} mm':l*L for n,l in (('water',0.56),('mineral oil',0.13)) for L in (1.3,10)}
pp['new media family 6 fibres core K']=SY.rise(SY.H/4/(0.6*57), A)
pp['new media family 8 switching paste core K']={'off':SY.rise(SY.H/4/0.38,A),'on':SY.rise(SY.H/4/3.5,A)}
SY.FL['galinstan']=dict(rho=6440,mu=0.0024,cp=296,k=16.5)
pp['media A galinstan core 10 K']=SY.best_flow('galinstan',A,1e-3,0.3,budget_K=10)
# new superconductor: cooler cost at 151 K with 10 percent of Carnot
w151=(300-151)/151/0.1
sc=151/4.2  # switching energy scales with temperature to stay above thermal noise
pp['new superconductor at 151 K']=dict(W_per_W=w151, RSFQ_x_baseline=BASE_J_PER_OP/(1e-15*sc*w151), AQFP_x_baseline=BASE_J_PER_OP/(12e-18*sc*w151))
OUT['private_partners']=pp
json.dump(OUT, open(os.path.join(HERE,'candidates.json'),'w'), indent=1)
for r in rows: print(f"{r['name']:48s} E {r['E_wall_J']*1e15:9.3g}fJ xW {r['x_baseline_per_watt']:8.3g} t {r['switch_s']:8.2g} xL {r['x_baseline_per_L']:8.3g} {r['limited_by']:11s} xM {r['x_baseline_memory']:8.3g}")
print(OUT['polariton_pump_J'], OUT['polariton_break_even_fluence_uJ_cm2'])

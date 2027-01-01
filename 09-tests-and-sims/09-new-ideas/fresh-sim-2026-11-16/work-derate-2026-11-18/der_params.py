# -*- coding: utf-8 -*-
"""Derating parameters: worst / mid / best per loss. 'paper' = 1.0 (or 0 dB). Source tags: PUB = public figure (cited in doc), SIM = from the saved sims, A = optional assumption (no public figure)."""
# positive 'loss_db' = more loss than paper. 'deliver','rate','wpe','E' are multipliers.
PARAMS=[
 # key, label, worst, mid, best, unit, tag, basis
 ("loss_db","Optical loss added (connector, alignment, aging)",1.00,0.40,-0.30,"dB","PUB","TIA-568 max 0.75 dB per mated pair, typical field 0.3 dB, low-loss MPO 0.1 dB typical / 0.35 max; +0.25 dB for aging/misalignment (A)"),
 ("wpe","Laser wall-plug efficiency",0.75,0.92,1.08,"x","PUB/A","External CPO lasers about 0.30 with cooler (Springer 2022); life falls 1.9-4.5x per +20 K (Photonica); 0.75 = end-of-life drift (A)"),
 ("Rtop","Top contact / TIM resistance (pump-out, aging, voids)",1.50,1.15,0.90,"x","A","No public figure cited; paste/liquid-metal drift range is an assumption (A)"),
 ("gside","Side-wrap contact conductance",0.70,0.90,1.05,"x","A","Graphite-sheet contact scatter and delamination (A)"),
 ("Rif","Bond-gap / interface resistance (voids, thickness spread)",1.30,1.10,1.00,"x","A","Bond-line thickness and void spread (A)"),
 ("Rcav","Channel resistance (manufacturing tolerance, fouling)",1.30,1.10,0.95,"x","A","Channel width tolerance on a 150 um cavity: R scales steeply with gap (A)"),
 ("pump_drop","Pump efficiency loss (heat class drop)",0.18,0.06,0.00,"fraction","SIM","The saved pump sweep: water class drops 15-18% at pump efficiency 0.25 (keys/gears pass)"),
 ("hotspot","Hot-spot margin (local flux above average)",0.08,0.03,-0.02,"margin","A","Adds to the model's own thermal margin knob (A)"),
 ("inlet","Coolant inlet temperature",45.0,40.0,25.0,"C","PUB","NVIDIA Vera Rubin NVL72 lists 45 C inlet; ASHRAE warm-water classes W32-W45; paper uses 30 C"),
 ("E","DRAM energy per bit (hot refresh, real vs spec)",1.25,1.10,0.95,"x","A","Real parts run above datasheet typical at temperature (A)"),
 ("rate","Lane rate (timing and voltage guard-band)",0.88,0.95,1.02,"x","A","Guard-band for skew, jitter and supply droop; typical design margin 5-12% (A)"),
 ("deliver","Delivered fraction after post-bond failures (after repair)",0.93,0.98,1.00,"x","A/PUB","12-high HBM3E stack yields reported about 70% (Micron) to 80% (SK hynix); the tile known-good sort and spare lanes repair most (A)"),
 ("pitch","Lane-pitch floor tolerance (MIN_PITCH multiplier)",1.10,1.04,1.00,"x","A","Alignment and process tolerance on the pitch rule (A)"),
]
KEYS=[p[0] for p in PARAMS]
CASE={k:dict(worst=w,mid=m,best=b) for k,_,w,m,b,*_ in PARAMS}
PAPER=dict(loss_db=0.0,wpe=1.0,Rtop=1.0,gside=1.0,Rif=1.0,Rcav=1.0,pump_drop=0.0,hotspot=0.0,inlet=None,E=1.0,rate=1.0,deliver=1.0,pitch=1.0)
def case(name):
    if name=="paper": return dict(PAPER)
    return {k:CASE[k][name] for k in KEYS}
def mc(rng):
    d={}
    for k in KEYS:
        a,b,c=CASE[k]["worst"],CASE[k]["mid"],CASE[k]["best"]
        lo,hi=min(a,c),max(a,c); d[k]=rng.triangular(lo,hi,b)
    return d

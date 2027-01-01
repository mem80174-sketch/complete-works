import csv, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F={
'carry_modes':'holds: carry keeps sum drift under one step; matches error-feedback quantization',
'scale_boost':'scale-down and boost equals block scaling; 0.02 steps need 7 bits',
'trays':'several trays no better than one bucket',
'pyramid':'pyramid widths lose to a flat width at equal energy',
'cube':'holds: 3D cube about halves hops versus flat',
'combos':'optical core must beat about 0.3 pJ per MAC; cooling saves about 0.7% per 3 K',
'overflow':'holds against always-on lanes (about 25% less powered time); about even with idle gating',
'search':'earlier top combos retested in BEST-COMBOS.csv',
'lanes':'sandwiched lanes cut side hops versus segregated banks; every-lane costs more tracks',
'inroad':'in-road switching equals a standard pipelined header decoder',
'collatz':'does not hold: recovering a 512-bit value needs about 2240 bits',
'banks':'holds: prime banks cut conflicts; prime banking is known (Burroughs BSP)',
'security':'earlier detection rates were assumed; measured here as overhead and redundancy',
'underlanes':'halves main-layer width, same as a standard multilayer router',
'hub':'X-hub matches 45-degree routing; cone from the edge is longer than a centered hub',
'clusters':'hex fewer hops than 6-link cube, about even with an 8-link cube',
'exits':'morphing exits match a shared bit-sliced bus',
'letters':'Y is shortest as a Steiner tree; V best for 120 degree exits',
'bypass':'D/P loops match standard bypass',
'negexp':'equals floating point with the same fields; large gains were against 512-bit integers',
'power_jump':'base 2 or 4 best; repeated squaring beats linear steps but an exponent add is one step',
'flashpoint':'exit Flashpoint is best and equals a float bus decoded at the consumer',
'roots':'tapering saves wire area, same as a traffic-sized tree',
'interconnect':'crossover about 8 mm at 400 fJ/bit and about 128 mm at commercial 6.25 pJ/bit',
'sensing':'four sensors help only when independent',
'backups':'filed power-jump hop visits a quarter of 8 planes and is predictable; keyed hopping fixes it',
'carrier':'carrier identity saves at most 2 to 4 bits per value; parallel speedup is ordinary WDM',
'split_grow':'unlimited equal split explodes in bits; size shift and grow work',
'safety_net':'holds for outlier-heavy data, not for ordinary data',
}
rows=list(csv.DictReader(open('PRIOR-TESTS.csv')))
for r in rows: r['retest_finding']='; '.join(F[k] for k in r['retested_in'].split(';'))
with open('PRIOR-TESTS.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

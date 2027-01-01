import csv,json,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P=json.load(open('private/prior_raw.json'))
A=json.load(open('raw/006.json')); B=json.load(open('raw/006b.json')); C=json.load(open('raw/007.json')); c6=json.load(open('raw/comb6.json')); c7=json.load(open('raw/comb7.json'))
M=[
(r'1893|2066|2163|006-control',('.py the; combos.py comb6',f"coordinated control {100*A['gain']:.1f} percent over a per-phase controller")),
(r'1930|1931',('.py vending',f"serves {100*A['vending']['vend']['served']:.1f} percent against {100*A['vending']['cap']['served']:.1f} for rack capping")),
(r'1999|2049|2051',('.py clock, gears',f"optical trunk with resonant local clocking {c6['hybrid_res_W']:.1f} W against {A['clock']['resonant_global_W']:.1f} W resonant")),
(r'2252|2257',('.py gears, regulator',f"shunt loses {A['regulator']['shunt']:.0f} W against {A['regulator']['switch']:.0f} W for a switching regulator")),
(r'2259',('.py pins',f"reconfigurable array waits {A['pins']['pins']:.3f} against {A['pins']['balance']:.3f} for work stealing")),
(r'2171|2302|2304|2170',('t006b.py traffic, crossing',f"delay {B['matched']['1.95']['observed']:.2f} against {B['matched']['1.95']['adaptive']:.2f} at equal energy")),
(r'232\d|233\d|serdes',('t006b.py serdes, converter',f"adaptive converter uses {100*B['converter']['adaptive_E']/B['converter']['fixed_E']:.0f} percent of fixed converter energy")),
(r'2020|warehouse',('.py room',f"two packed levels hold {C['room']['packed']['L2_k0.85']['units']/C['room']['standard_units']:.1f} times one standard level")),
(r'2021|shape|enclosure',('.py shapes, housing',f"hex fills {100*C['shapes']['20x20']['hex']:.0f} percent of a 20 m floor")),
(r'2027|drain',('.py service, speedup',f"a 10 L compartment drains in {C['service']['compartment_s']:.0f} s")),
(r'2039|strip',('.py strips',f"{C['strips']['C_pF']:.1f} pF across 1 mm")),
(r'2003|2004|2005|2006|2299|hydro|gravity',('.py thermo1, thermo2, turbine2',f"two-phase loop carries 132 kW; turbine returns {C['turbine2']['W']:.0f} W")),
(r'1997|flood',('.py leak',f"16 compartments limit a leak to {100*C['leak']['16']:.0f} percent")),
(r'2038|heat',('.py boiling, reuse',f"boiling gives {C['boiling']['10000']:.3f} K/W")),
(r'2048|2104|wall',('.py wallfeed, tiles',f"wall feeds lose {C['wallfeed']['wall']:.0f} W against {C['wallfeed']['both']:.0f} W")),
(r'2009|container|4167|3632|007',('.py container; combos.py comb7',f"{c7['combined']['kW']/1000:.1f} MW against 1 MW commercial")),
]
rows=[]
for p in P:
    f=os.path.basename(p['path'])
    for pat,(w,fd) in M:
        if re.search(pat,f,re.I): break
    else: w,fd='combos.py comb6, comb7',f"combined control {100*c6['gain_vs_resonant']:.1f} percent; combined enclosure {c7['combined']['kW']/1000:.1f} MW"
    cl=re.sub(r'PPA-[A-Z0-9-]+','filing',p['claim'])
    rows.append([f,p['path'],cl,w,fd])
with open('PRIOR-TESTS.csv','w',newline='') as fh:
    x=csv.writer(fh); x.writerow(['test','path','earlier_claim','retested_in','retest_finding']); x.writerows(rows)
print(len(rows))

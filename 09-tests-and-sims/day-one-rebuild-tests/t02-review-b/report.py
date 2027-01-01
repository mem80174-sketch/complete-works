from model import *
import csv
a=load('004'); b=load('005'); s=load('system')
done=list(csv.DictReader(open('COMBOS-DONE.csv'))); owed=list(csv.DictReader(open('COMBOS-OWED.csv')))
nw=sum(1 for _ in csv.DictReader(open('WORDS-USED.csv'))); np_=sum(1 for _ in csv.DictReader(open('PRIOR-TESTS.csv')))
N4='Rack-edge storage'; N5='Material regions and rack frame'
path='tests/t02-review-b/RESULT.md'
R=[
(4,N4,'Edge-length store as data storage','mixed',
 'With the same drives and packing, a full rack holds about 187 to 206 PB either way. Packing 45 percent of the space with drives would reach 332 PB and draw 68 kW. Two 25 mm side strips beside a compute rack add 56 PB and 11.4 kW. Store links use 18 W against 35 to 40 W from a central store.',
 'Supermicro ASG-4116S-NU160R, 40 drives per rack unit','Wins on capacity only if packing beats 25 percent of the chassis volume','Service access and cooling of the side strips'),
(4,N4,'Edge-length store as energy storage','about even',
 'Spreading the store along the edge cuts delivery loss from 54 W to 26 W. The converter itself loses about 2,000 W. A real backup shelf density needs 343 L for 8.8 kWh.',
 'OCP ORv3 backup shelves at top and bottom','Segment converters may lose at most 0.02 percentage points more','Cell balancing'),
(4,N4,'Front buffer','mixed',
 'A 6 L supercapacitor carries the 60 kW peak for up to a second. Standard power shelves already carry capacitors for about 78 ms. A buffer at the load holds droop to 0.24 V against 2.4 V at the door.',
 'GB300 NVL72 power shelf capacitors','Wins when peaks last longer than the shelf capacitors cover','Buffer lifetime'),
(4,N4,'Focal point feed and interceptors','mixed',
 'Three focal points cut total wiring from 10.8 m to 6.4 m but lengthen each trip from 0.6 m to 0.8 m. Interceptors save distance only when traffic is redirected nearby.',
 'Direct feeds','Depends on whether wiring or delay matters more','Exact layout'),
(4,N4,'Store feed with feeders, pre-waking and cache','mixed',
 'Two feeders cut delay from 322 to 19 ticks against one. Pre-waking trims delay at light load from 6.6 to 5.6 ticks. A cache cuts 17.6 to 6.6 ticks, and standard stores use caches too.',
 'Shared store with a cache','Pre-waking pays when arrivals are predictable','Synthetic traffic'),
(4,N4,'Local recycle','mixed',
 'Thermoelectric recovery from 55 C coolant returns about 1.4 kW, 1 percent, with a payback near 7 years. Placed in series with the chips it adds more leakage than it returns. Unused light returns about 3 W. A solid-state tap switches far faster than a spinning wheel.',
 'No recovery, or direct reuse of warm water','Pays back in about 7 years at 5 dollars per watt','Heat exchanger size'),
(4,N4,'Jam relief and heat-assisted conversion','about even',
 'Recycling into a depot drops 6.8 percent of traffic against 6.1 percent for an equally large buffer. Dumping drops more. Heating a converter raises its loss.',
 'Larger buffer of the same total size','Even with a larger buffer','Synthetic traffic'),
(4,N4,'Combined latest design','mixed',
 'One side strip holds 28 PB of data at 5.7 kW and the other holds 1 to 12 kWh. Links save 22 W, delivery 29 W, feed delay is 6.9 against 7.3 ticks, and heat recovery returns 1.4 kW.',
 'Central store with cache and top and bottom backup shelves','Heat recovery payback near 7 years','Side strip space is assumed'),
(5,N5,'Function-placed materials','mixed',
 'Chosen by math, aluminum sized for equal loss is cheapest inside the rack. A superconductor inside the rack costs 5.8 kW of cooling. On a 10 MW, 800 V outside feeder of 200 m it loses 36 kW against 129 kW for copper. Better switches at conversion points save 0.7 to 3.5 kW, though GaN is already used in industry.',
 'Copper busbar fed from top and bottom, GaN converters','Superconductor wins beyond about 45 m on a 10 MW low-voltage feeder; at 13.8 kV copper wins','Superconductor capital cost'),
(5,N5,'Sectioned unit','beats',
 'Splitting each tray in two adds 15 W and saves about 24,000 to 240,000 dollars a year in replacements, depending on how many failures scrap a whole tray.',
 'One-piece compute tray','Wins if more than about 0.1 percent of failures would scrap the tray','Repair practice'),
(5,N5,'Functional rack frame','mixed',
 'Moving busbar, manifolds and cables into the rails frees about 30 L. Shortcuts between neighboring trays save about 160 to 970 W. A cooled busbar is already standard.',
 'OCP rack with busbar, manifolds and central switches','Shortcut savings scale with neighbor traffic','Leak risk in structural rails'),
(5,N5,'Two-way power and dual supply','about even',
 'A 70/30 split loses 42 W against 114 W from one end and 29 W from equal top and bottom feeds. Two-way flow lets the store carry the 60 kW peak.',
 'Top and bottom power shelves','Best at an even split','Second supply cost'),
(5,N5,'Encased endpoint electronics','mixed',
 'Immersion needs 17 cm2 of cooling area for a 5 W part against 83 cm2 in fan air and 1.7 cm2 on a cold plate. Potting adds heat resistance.',
 'Cold plate or immersion','Wins where no cold plate is fitted','Fluid choice'),
(5,N5,'Ionizing core stack','depends on an unmeasured property',
 'As an avalanche detector, 6 dB of gain could cut laser power by 75 percent. Noise shielding and radio links behave as standard parts.',
 'Standard PIN detector','Needs a measured device','No device specified'),
(5,N5,'Light through the rack','about even',
 'Over 2 m, fused silica loses 0.62 dB against 0.60 dB for fiber. Polymer loses 8.6 dB. An open beam arrives 3 ns sooner and tolerates 10 um of shift when widened.',
 'Fiber cabling','Even with fiber','Vibration'),
(5,N5,'Hex and container-as-rack','mixed',
 'Removing aisles about doubles floor use. Hexagons save 7 percent of wall length. A gravity loop yields under 1 W.',
 'Rows of racks with aisles','Needs remote service','Cooling of a packed room'),
(5,N5,'Combined latest design','mixed',
 'Math-chosen conductors, two-section trays and frame shortcuts save about 310 W and free about 30 L. A new semiconductor 1.5 points better than GaN would add about 2 kW.',
 'OCP-style rack with GaN converters','New semiconductor needs a bench measurement','Assumed traffic mix'),
]
with open('SUMMARY.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['n','name','version','outcome','key_result','baseline','break_even','limits','path'])
    for r in R: w.writerow(list(r)+[path])
L=['# Rack-edge storage and Material regions and rack frame','',
'Shared model of one 132 kW rack. Code: model.py, .py, .py, combos.py, best_combos.py. Inputs: inputs.json. Raw output: raw/.','']
cur=None
for r in R:
    if r[1]!=cur: cur=r[1]; L+=['## '+cur,'']
    L+=[f'### {r[2]}: {r[3]}',f'- Result: {r[4]}',f'- Baseline: {r[5]}',f'- Break-even: {r[6]}',f'- Left out: {r[7]}','']
L+=['## Best combination',
f"An 18-segment edge store, frame shortcuts and coolant heat recovery give a net of {s['best']['net_W']:.0f} W against {s['base']['net_W']:.0f} W for the baseline bus. Most of that is the heat recovery.",'',
'## Changes from the first pass',
'- Added the data storage reading, which project raised when asking about petabytes.',
'- Baseline power now comes from top and bottom shelves instead of one end.',
'- Backup volume now uses the real OCP shelf density.',
'- Material placement now follows the instruction to choose by math, with the superconductor also tested on the outside feeder.',
'- Added store feed, jam relief, encased endpoints, the ionizing core, the optical rack and container packing.',
'- Combined cases now run the working features together.','',
'## Combinations',
f'{len(done)} combinations modeled and {len(owed)} owed. HyperIDs were tested as the edge store medium: they would need about 1,170 TB per liter to match flash, which needs a bench measurement. GEM was tested as a heat carrier in the frame.',
f'{nw} messages and {np_} earlier tests were reviewed.','',
'## Sources',
'- https://www.storagereview.com/news/supermicro-petascale-4u-160-nvme-ssd-20pb-asg-4116s-nu160r',
'- https://www.solidigm.com/content/dam/solidigm/en/site/products/technology/p5336-product-brief/documents/solidigm-d5-p5336-product-brief.pdf',
'- https://www.opencompute.org/documents/open-rack-v3-bbu-shelf-spec-rev1-1-pdf-1',
'- https://developer.nvidia.com/blog/how-new-gb300-nvl72-features-provide-steady-power-for-ai',
'- https://www.vesc-superbar.de/wp-content/uploads/2026/05/Whitepaper_SLDC_NC.pdf',
'- https://www.osti.gov/servlets/purl/17429479',
'- https://thirdnine.ai/guides/gpu-failure-rates/',
'- https://www.powerelectronicsnews.com/gan-vs-si-at-48-v-an-update-from-the-front-lines/']
open('RESULT.md','w').write('\n'.join(L)+'\n')

import sys; sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch'); from docgen import topdf
R='/workspace/legal/09-new-ideas/run-pick5-/bench/'
T=[
('B1','Pressure drop vs flow, every shape and gap','Pump water through each coupon at 6 flows (0.25 to 2 x design). Log flow and pressure across the block ports.','Model within ±10 % (±20 % gyroid/foam)'),
('B2','Heat removed at 20 K base-to-inlet','Heat the base, hold 20 K above inlet, run C 2 / M 10 / P 50 kPa heads, 3 repeats, each fluid. Log heater power.','q within ±10 % of model'),
('B3','Fluid temperature rise along flow length','Run the 4 heater powers on the flow-length coupons. Log inlet and outlet temperature.','Rise within ±10 %'),
('B4','Elliptical-pin multipliers (0.6, 0.9 assumed)','Run the two pin designs in oil and water at 6 flows.','Multipliers within ±5 %'),
('B5','Gyroid and foam (extrapolated)','Run 3 sizes of each at 6 flows.','q and dP within ±20 %, else drop mode'),
('B6','Clogging / strainer / fouling','3 particle loads x 24 h, water and dielectric. Log dP rise.','dP rise under 20 % at rated load'),
('B7','Corrosion / erosion of 0.2 mm walls','Strips in each fluid, 100 / 500 / 1,000 h. Weigh or measure wall.','Wall loss under 10 % at 1,000 h'),
('B8','Pump power vs model','From B1 data: flow x pressure.','Within ±10 %'),
('B9','Orientation / air bubbles','4 orientations x 3 repeats on the three default shapes.','q change under 10 %'),
('B10','Al vs Cu fin efficiency, 100 / 150 / 300 mm','Run both metals at 3 heights.','Within ±5 % of fin formula'),
('B11','Header / manifold split; hybrid wall at 0.5, 1, 2, 5 kPa','Taps on header and across fins; U and Z; 4 heads; plain vs hybrid. Log spread (worst channel / mean).','Header loss ±10 %; spread ±5 %'),
('B12','Repeat defaults after 1,000 h','Re-run the B2 points on each fluid default.','q change under 10 %'),
('B13','Equal-terms test vs a named product','Same footprint, flow and head as the datasheet; 3 flows. Report ours / reference.','No claim unless interval excludes 1.0'),
('B14','Real flow lengths (13 L options)','3 pump heads on the flow-length coupons.','q(L)/q(0.1 m) within ±10 % of 0.45-0.75'),
('B15','Tier ladder C < M < P','C, M, P heads on each fluid default.','Order holds; each step ±10 %'),
]
md=['# BENCH-TEST CHECKLIST B1 to B15 — fin block (one page, for a free or low-cost tester)',
'Prepared Sat Nov 28, 2026 (Pacific time) for **the project**. CONTENT ONLY: nothing bought, nobody contacted. Full plan: BENCH-TEST-PLAN-. All model values and pass windows are **ASSUMED / model-only** until measured.',
'**Before you start:** (1) confidentiality and data-ownership agreement signed; (2) share only mode ID, fin geometry, fluid, head, measurement list; (3) return raw data, keep or copy no unit; (4) ask counsel whether to file the relevant provisional first. **Never share** any sealed, secret, military or nuclear item or any trade-secret method.',
'**Set-up:** calibrated flow meter (1-2 %), pressure transducer across ports (0.5 % FS), RTD at base (4+ sites) and inlet/outlet (0.2 K), heater with copper spreader, power meter (0.5 %). Steady state = base drift under 0.1 K per minute. Units to build: 380 (middle estimate; 217 best case, 870 worst case, from the assumed unit-to-unit spread).',
'| Done | ID | Test | What to do | Pass rule (assumed) |','|---|---|---|---|---|']
for i,t,d,p in T: md.append('| ☐ | %s | %s | %s | %s |'%(i,t,d,p))
md.append('**Run order:** B1+B8, then B2+B15, B4, B11, B14+B3, then B5, B10, B13, then the long tests B6, B7, B9, B12. If B1 shows louver / wavy / offset multipliers off by more than 20 %, stop and tell project. **Return:** raw data sheet (BENCH-DATASHEET-TEMPLATE-.csv), photos of each set-up, instrument serials and calibration dates. A measured value never changes the C < M < P order; it replaces the assumed model number.')
open(R+'BENCH-CHECKLIST-B1-B15-.md','w').write('\n\n'.join(md[:5])+'\n'+'\n'.join(md[5:-1])+'\n\n'+md[-1])
topdf(R+'BENCH-CHECKLIST-B1-B15-.md',landscape=True,css_extra='body{font-size:10.5px;margin:8px 12px;line-height:1.2}td,th{font-size:10px;padding:3.5px 4px}h1{font-size:15px;margin:2px 0}p{margin:2px 0}')

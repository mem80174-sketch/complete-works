import json,os,csv
H=os.path.dirname(os.path.abspath(__file__)); B=os.path.join(H,'..')
def L(n): return json.load(open(os.path.join(B,'raw',n+'.json')))
r1,r2,r3,r4,r5,r6,r7,S,C=[L(n) for n in ('001','002','003','004','005','006','007','system','combinations')]
f=lambda x,d=2: f'{x:.{d}f}'
rows=[]
def add(n,name,ver,out,key,base,be,lim,path): rows.append([n,name,ver,out,key,base,be,lim,path])
def write(folder,title,intro,items,extra=''):
    s=f'# {title}\n\n{intro}\n\n'
    for it in items:
        n,name,ver,out,key,base,be,lim,path=it
        s+=f'## {ver}: {out}\n- Result: {key}\n- Baseline: {base}\n- Break-even: {be}\n- Left out: {lim}\n\n'
    s+=extra+'\nCode: test.py in this folder. Inputs: ../common/inputs.json. Raw output: ../raw/.\n'
    open(os.path.join(B,folder,'RESULT.md'),'w').write(s)
def group(n,name,folder,intro,vs,extra=''):
    st=len(rows)
    for v in vs: add(n,name,*v,f'tests/t02/{folder}/RESULT.md')
    write(folder,name,intro,rows[st:],extra)

h=r1['holdgate']; t=r1['tower']; tw=r1['twinpath']; th=r1['thermal']; m=r1['mix']
group(1,'HoldGate and TwinPath','001-holdgate-and-twinpath',
'Whole system: one processor package with eight memory stacks moving 131 Tb/s, inside a 132 kW rack. Metric: energy per delivered bit including laser, driver, receiver, serializer, tuning and latch. Traffic is a synthetic mix of bf16 weights, activations, KV cache, fp8 weights and integer indices.',
[
('HoldGate alone','mixed',f"Firing only on change cuts light pulses from {f(m['ook'])} to {f(m['holdgate'])} per bit. With a directly modulated laser the link drops from {f(h['direct_ook'],3)} to {f(h['direct_holdgate'],3)} pJ/bit. With a shared continuous laser it rises from {f(h['shared_cw_baseline'],3)} to {f(h['shared_cw_holdgate'],3)} pJ/bit. Against on-off keying it wins on weights, KV cache and indices and loses on sparse activations and random data; against data bus inversion it is about even.",
 f"On-off keying and data bus inversion on the same link ({f(h['direct_dbi_ac'],3)} pJ/bit)",f"Latch and compare must cost under {f(h['breakeven_latch_fJ_vs_ook'],1)} fJ/bit",'Clock recovery on long runs without pulses; real workload traces'),
('TwinPath alone','loses',f"Sending each bit down a short or long path costs {f(tw['twin_assigned'])} pJ/bit, or {f(tw['twin_shared_receiver'])} with one shared receiver. Putting the common value on the short path saves {f(tw['assignment_gain_pJ']*1000,2)} fJ/bit. The paths differ by {f(tw['skew_ps'],0)} ps, which the top storage can absorb.",
 f"One on-off keyed path at {f(tw['single_ook'])} pJ/bit",'No setting in the sweep wins, because a second path and receiver cost more than the path loss difference','Crosstalk between paths; electrical TwinPath'),
('Four to eight paths','loses',f"One pulse on one of 4 paths carries 2 bits at {f(r1['multipath']['4']['pJ_per_bit'])} pJ/bit; 8 paths cost {f(r1['multipath']['8']['pJ_per_bit'])} pJ/bit and need {f(r1['multipath']['8']['lanes_per_bit_rate'],1)} times the lanes.",
 f"One on-off keyed path at {f(tw['single_ook'])} pJ/bit",'Needs receivers that cost far less than today\'s','Selector design for many paths'),
('Combined tower package','loses',f"HoldGate plus TwinPath costs {f(t['combined_pJ'])} pJ/bit, {f(t['combined_W'],0)} W per package. HoldGate on a single path costs {f(t['holdgate_single_path_pJ'])} pJ/bit, {f(t['holdgate_single_path_W'],0)} W.",
 f"HBM interface at 0.29 pJ/bit, {f(t['hbm_W'],0)} W per package; a standard optical link at {f(t['standard_optical_pJ'])} pJ/bit",f"Driver, receiver and serializer together must fall from {f(t['electronics_now_pJ'])} to {f(t['breakeven_electronics_pJ'])} pJ/bit. Published receivers alone are about 0.55 pJ/bit",'Yield, packaging cost, laser lifetime'),
('Tower with the same freedom as the baseline','mixed',f"Running lanes at the memory's own 8 Gb/s removes the serializer: {f(t['native_8G_pJ'])} pJ/bit with typical parts and {f(t['native_8G_best_pJ'],3)} pJ/bit with every part at its best published value. Optical also wins once the link is longer than about {f(t['crossover_mm'],0)} mm.",
 'HBM interface at 0.29 pJ/bit','All parts at best published values at once','The copper length curve beyond 25 mm is an estimate'),
('Placement and cooling','mixed',f"Moving receivers out of the layers lowers stack rise from {f(th['hbm_rise'],1)} to {f(th['hub_on_top_rise'],1)} K, but the bits still need wires down to each layer, which brings the link to {f(t['hub_plus_layer_wires_pJ'])} pJ/bit. Receivers in each layer give {f(th['per_layer_rx_rise'],1)} K. Two-sided cooling gives {f(th['two_sided_rise'],1)} K against {f(th['hbm_two_sided_rise'],1)} K for HBM cooled the same way. A 20 percent hollow core removes only {f(th['hollow_core_W_removed_at_20K'],1)} W. Stacking on the GPU adds about {f(th['on_gpu_extra_K'],0)} K.",
 'HBM stack with the same cooling','Not applicable','Lateral spreading and hot spots'),
('Later add-ons','mixed',f"A coating that saves 1 dB saves {f(r1['addons']['coating_1dB_saving_pJ']*1000,1)} fJ/bit. Recapturing unused light returns {f(r1['addons']['recapture_light_pJ']*1000,1)} fJ/bit. A mechanical shutter takes about {int(r1['addons']['shutter_bits_per_switch']):,} bit times to move, so it can only reconfigure lanes. A converter pair adds energy.",
 'The same link without the add-on','Each add-on must cost less than the few fJ/bit it saves','Prism inside the HoldGate and nested conversion core have no specified physics to model'),
('Tiers C, M and P','mixed',f"C with common parts {f(r1['tiers']['C'])} pJ/bit, M with extra margin {f(r1['tiers']['M'])} pJ/bit, P with best parts {f(r1['tiers']['P'])} pJ/bit.",
 'HBM at 0.29 pJ/bit','P comes close to HBM','Tier part choices are assumed'),
],f"Shoreline: at the filed 20 um tile pitch one wavelength gives {f(t['shoreline_Tbps_per_mm_20um'],1)} Tb/s per mm, so about {f(t['wavelengths_to_match_ucie_20um'],1)} wavelengths per tile are needed to match UCIe at 5.27.\n")

pc=r2['power_cone']; os_=r2['open_side']
group(2,'Cone intake','002-cone-intake',
'Whole system: the power and signal entry of a 132 kW, 50 V rack. Metric: loss at the intake and delivered throughput.',
[
('Cone intake for power','loses',f"A cone made from the same copper as a straight bar loses {f(pc['4']['loss_W'],1)} W at a 4 to 1 taper against {f(r2['power_cone_uniform_W'],1)} W. Adding copper lowers loss, but a thicker straight bar with the same copper lowers it more.",
 f"Straight copper bar and 97 percent power shelf; the shelf itself loses {f(r2['shelf_loss_W'],0)} W",'None for a fixed copper budget','Skin effect and connector heating'),
('Superconducting intake','loses',f"Cooling a 0.5 m superconducting intake takes {f(r2['hts_intake']['cryo_W'],0)} W to save {f(r2['hts_intake']['copper_saved_W'],0)} W of copper loss.",
 'Copper intake',f"Pays off only beyond about {f(r2['hts_breakeven_length_m'],0)} m of run, or with a superconductor that needs no cooling",'Quench protection and cost'),
('Cone intake for light','mixed',f"A wide cone cannot push more light into a single-mode guide than the guide accepts: a 50 um mouth passes {f(r2['optical_cone']['50um_0.1rad']*100,1)} percent. A tapered coupler lowers mismatch loss from {f(r2['optical_taper']['unmatched_dB'],1)} dB toward the edge coupler's level.",
 'Edge coupler at about 0.6 dB','Matches the baseline when built as a long taper','The taper curve is a simplified model'),
('Cone plus indexing release','loses',f"A mechanical index at 1 ms per cycle would need {int(r2['index']['mechanical_1ms']['bits_needed_per_cycle_for_1Tbps']):,} bits per cycle to carry 1 Tb/s. For power it adds a contact pair costing {f(r2['index_power']['extra_contact_W'],0)} W.",
 'Fixed busbar or electronic switch','Useful only for slow reconfiguration','Wear and alignment'),
('Open side with regulator','beats',f"Four parallel feeds cut contact loss from {f(os_['1']['contact_W'],0)} to {f(os_['4']['contact_W'],0)} W and bus loss from {f(os_['1']['bus_W'],0)} to {f(os_['4']['bus_W'],1)} W. A fuse adds about {f(r2['regulator']['fuse_W'],0)} W on either side.",
 'Single-end busbar feed','Wins whenever the extra connectors cost less than the saved energy','Extra connector cost and space'),
])

g=r3['geometry']; lm=r3['loss_map']; br=r3['branching']; cg=r3['congestion']
group(3,'Multi-lane signal paths','003-multi-lane-signal-paths',
'Whole system: links inside the package and rack. Metric: energy per bit, bandwidth per area and delay under bursts.',
[
('Lane geometry','mixed',f"A lane twice as tall cuts delay from {f(g['standard']['delay_ps'],1)} to {f(g['tall_2x']['delay_ps'],1)} ps but raises switching energy from {f(g['standard']['E_fJ'],0)} to {f(g['tall_2x']['E_fJ'],0)} fJ. Stacked layers add bandwidth in proportion to layers. Meander lanes add loss and delay.",
 'Standard UCIe wiring on the same number of layers','Tall lanes suit power delivery; thin lanes suit data','Crosstalk between stacked layers'),
('Loss-map placement','beats',f"Sizing each segment to its current cuts loss from {f(lm['uniform_W'],0)} to {f(lm['matched_sizes_W'],0)} W with the same copper. Reinforcing only the tightest node gives {f(lm['tightest_node_W'],0)} W. Silver there saves about {f(lm['silver_saving_usd_yr'],0)} dollars a year for {f(lm['silver_cost_usd'],0)} dollars of silver.",
 'Uniform copper bus','Matches the standard engineering optimum','Manufacturing of tapered segments'),
('Branching fabric','mixed',f"A trunk and midpoint tree uses {f(br['tree_total_mm'],0)} mm of wire against {f(br['p2p_total_mm'],0)} mm for direct links, but each bit crosses two links, {f(br['tree_pJ'])} against {f(br['p2p_pJ'])} pJ/bit. A shortest spanning layout uses {f(br['mst_mm'],0)} mm.",
 'Direct point-to-point links','Wins when wiring area matters more than energy','Switch contention'),
('Second store on the path','mixed',f"Going through a second store costs {f(r3['second_store']['via_store_pJ'])} pJ/bit against 0.29 direct.",'Direct link',f"Data must be reused about {f(r3['second_store']['breakeven_reuses'],1)} times",'Cache hit rates of real workloads'),
('Congestion features','mixed',f"At 70 percent load shoulder lanes cut mean delay from {f(cg['0.7']['base']['mean'],1)} to {f(cg['0.7']['shoulder_tuned']['mean'],2)} ticks and use {f(cg['0.7']['shoulder_tuned']['energy_per_pkt'])} lane-ticks per packet against {f(cg['0.7']['always']['energy_per_pkt'])} for always-on lanes. Standard low-power idle gives {f(cg['0.7']['lpi']['mean'],2)} ticks at {f(cg['0.7']['lpi']['energy_per_pkt'])}. At 85 percent load shoulders are slightly ahead.",
 'Low-power idle on all lanes','Roughly even with low-power idle','Charged lanes, half pipes and ramps have no specified physical carrier'),
('Media by distance','beats',f"Copper is cheaper per bit up to about {f(r3['media_crossover_mm'],0)} mm and light beyond that, which supports the short-solid, long-light rule.",
 'One medium for every distance','Crossover near 76 mm','Copper energy beyond 25 mm is an estimate'),
('Capsule carriers','depends on an unmeasured property',f"Read as multi-level signaling, 4 levels cost {f(r3['capsule_levels']['4']['pJ'])} pJ/bit against {f(r3['capsule_levels']['2']['pJ'])} for 2 levels; 8 levels cost {f(r3['capsule_levels']['8']['pJ'])}. A physical carrier crossing 1 mm at 1 m/s takes 1 ms against {f(r3['capsule_physical']['light_transit_ps'],1)} ps for light.",
 'Standard two-level and four-level signaling','A physical carrier would need to move near light speed','No carrier material or size is specified; a bench prototype is required'),
])

d4=r4['delivery']; hr=r4['heat_recycle']
group(4,'Rack-edge storage','004-rack-edge-storage',
'Whole system: backup and peak storage for the 132 kW rack, plus recovery of unused energy. Metric: delivery loss and net regained power.',
[
('Edge-length store','mixed',f"An 8.8 kWh store takes {f(r4['store']['volume_L'],0)} L, a {f(r4['store']['edge_cross_section_cm2'],0)} cm2 column along the rack edge. Spreading it along the edge cuts bus loss from {f(d4['central_bottom_W'],0)} to {f(d4['edge_18_W'],0)} W during discharge. A single store in the middle already reaches {f(d4['central_middle_W'],0)} W.",
 'Central battery backup unit on the 48 V bus',f"Each segment's converter may lose at most {f(r4['breakeven_converter_penalty_per_doubling']*100,3)} percentage points per doubling of segments",'Cell balancing and service access'),
('Front buffer and peak shaving','mixed',f"A 12 mF buffer holds a 60 kW step to 1 V. Covering the 60 kW peak needs about {f(r4['peak_shave']['100ms']['cap_L'],0)} L of supercapacitors.",
 'Rack provisioned for the 192 kW peak; standard racks also use bus capacitors','Wins when the buffer costs less than the extra supply capacity','Buffer lifetime'),
('Focal point feed','mixed',f"Feeding through one focal point shortens total path from {f(r4['focal']['direct_total_m'],0)} to {f(r4['focal']['focal_total_m'],0)} m but concentrates {f(r4['focal']['focal_current_A'],0)} A there.",'Direct feeds','Depends on the conductor at the focal point','Layout details'),
('Local recycle','mixed',f"Thermoelectric recovery from 55 C coolant returns about {f(hr['ZT1.0_share0.5']['W'],0)} W, {f(hr['ZT1.0_share0.5']['eff']*100,1)} percent of rack power. Unused light returns {f(r4['optical_recycle']['recovered_W'],2)} W per package.",
 'No recovery, or standard waste-heat reuse',f"Light recovery must cost under {f(r4['optical_recycle']['breakeven_overhead_uW_per_lane'],0)} uW per lane",'Thermoelectric module cost'),
('Store and recycle together','mixed',f"Saves {f(r4['both']['delivery_saving_W'],0)} W during discharge and recovers about {f(r4['both']['heat_W'],0)} W of heat.",'Central backup unit without recovery','Same as the parts above','Interaction between the two is small'),
])

c5=r5['conductors']
group(5,'Material regions and rack frame','005-material-regions-and-rack-frame',
'Whole system: the rack power, heat and signal paths. Metric: loss, heat carried and cost.',
[
('Function-placed package','loses',f"A superconducting intake raises loss to {f(r5['regions']['hts_intake_W'],0)} W. Silver saves {f(c5['copper']['loss_W']-c5['silver']['loss_W'],0)} W for {f(c5['silver']['cost'],0)} dollars. Aluminum sized for equal loss weighs half as much and costs {f(c5['aluminum_equal_loss']['cost'],0)} dollars.",
 f"Copper busbar at {f(c5['copper']['loss_W'],0)} W",f"Cooling would need to cost under {f(r5['regions']['breakeven_cryo_W_per_W'],2)} W per W, below the physical limit at 77 K",'Semiconductor regions are the same on both sides'),
('Sectioned unit','mixed',f"Splitting into 4 sections cuts each repair to a quarter of the unit. Joints at tray level add {f(r5['sections_tray']['4']['joint_loss_W'],0)} W; joints carrying the full rack current add {f(r5['sections']['4']['joint_loss_W'],0)} W.",
 'One-piece unit','Wins when repair savings exceed joint losses','Failure rates'),
('Functional rack frame','mixed',f"A frame rail carrying power matches a busbar. Solid rails conduct only {f(r5['frame_heat']['copper']['W_at_10K_over_1m'],1)} W in copper, while a liquid channel in the rail carries the full load for {f(r5['frame_liquid']['pump_W'],0)} W of pumping. Light along the rail has about the same delay as copper.",
 'OCP rack with busbar, liquid manifolds and cabled links','Even with the baseline','Leak risk inside structural members'),
('Large outside plus small inside supply','beats',f"Feeding 20 to 30 percent from the far end cuts bus loss from {f(r5['split_feed_with_feeder']['0'],0)} to {f(r5['split_feed_with_feeder']['0.2'],0)} W, including the feeder cable.",
 'Single-end feed','Wins if the extra feeder copper is affordable','Second supply cost'),
])

group(6,'Control layer','006-control-layer',
'Whole system: one package under a changing workload, with control of clock speed and coolant flow. No control rule is filed, so this tests a learning observer and a perfect-foresight upper bound.',
[
('Smart throttle and cooling','mixed',f"A tuned standard controller reaches {f(r6['dvfs']['work_per_kJ'],3)} work units per kJ. Perfect foresight reaches {f(r6['oracle']['work_per_kJ'],3)}, {f(r6['oracle_gain']*100,2)} percent more, and removes {r6['dvfs']['sla_miss']} missed speed targets. The learning observer reaches {f(r6['learned']['work_per_kJ'],3)}.",
 'Tuned dynamic voltage and frequency scaling with flow control',f"Even perfect control pays only if it uses under {f(r6['oracle_breakeven_ctrl_W'],1)} W per package",'Synthetic workload; one package'),
('Lookahead traffic control','beats',f"Looking 10 ticks ahead cuts mean delay from {f(r6['traffic']['0']['mean'],2)} to {f(r6['traffic']['10']['mean'],2)} ticks for about 1 percent more energy.",
 'Reactive shoulder lanes','Needs a real preview of arriving work','Preview is assumed perfect'),
('Priority carriers','mixed',f"Priority traffic waits {f(r6['priority']['preempt']['hi'],2)} ticks instead of {f(r6['priority']['fifo']['hi'],2)}; other traffic waits {f(r6['priority']['preempt']['lo'],2)} instead of {f(r6['priority']['fifo']['lo'],2)}.",
 'First come first served','Standard priority queuing gives the same','Starvation handling'),
('Converter resolution and clock','mixed',f"Each extra converter bit doubles its energy. At 16 GHz, 100 fs of clock jitter limits a converter to {f(r6['clock']['100fs'],1)} bits.",
 'Fixed-resolution converter','Lowering resolution where it is not needed saves energy','No new clock design is specified'),
('Syldrun brains and observers','depends on an unmeasured property','No algorithm or power figure exists to run. The perfect-foresight bound above is the most any controller can gain in this model.','Tuned standard controller',f"Under {f(r6['oracle_breakeven_ctrl_W'],1)} W per package",'Needs a working controller to measure'),
])

ct=r7['container']; rm=r7['room']; hs=r7['housing']
group(7,'Flood, empty and seal enclosures','007-flood-empty-and-seal-enclosures',
'Whole system: a 40 ft container and a 30 by 20 by 6 m hall. Metric: computing power per volume and cooling overhead.',
[
('Shaped racks','mixed',f"In a 20 by 20 m floor, hexagons fill {f(r7['shapes']['20x20']['hex']*100,0)} percent against {f(r7['shapes']['20x20']['square']*100,0)} for squares and use 7 percent less wall. Rectangles sized to the space fill all of it. Rectangular boards fill only {f(r7['board_fit']['hex']*100,0)} percent of a hexagon.",
 'Rectangular racks','Hexagons win on wall material; rectangles win on fill','Structure and access'),
('Container as rack','beats',f"Packing trays directly into the container with 30 percent for service and 20 percent for utilities holds {f(ct['packed_svc0.3_util0.2']['kW']/1000,1)} MW, {f(ct['packed_svc0.3_util0.2']['ratio'],1)} times one row of racks. Two rows of racks serviced from outside doors reach {f(ct['two_rows_outside_service']['kW']/1000,1)} MW.",
 'One row of GB200-class racks',f"Wins while service and utilities take under {f(ct['breakeven_free_fraction']*100,0)} percent of the volume",'Weight limits and fire code'),
('Room as rack','beats',f"Filling the hall with 40 percent for service holds {f(rm['packed_svc0.4']['MW'],0)} MW against {f(rm['standard_MW'],0)} MW, or {f(rm['stacked_two_high_racks']['MW'],0)} MW for racks stacked two high. Floor load rises to {f(rm['floor_kg_m2_packed_svc0.4'],0)} kg/m2.",
 'Standard rack rows','Wins on density if the building carries the load','Power and cooling plant outside the hall'),
('Submerged housings','mixed',f"Oil at 0.5 m/s gives {f(hs['oil_0.5']['R_conv'],2)} K/W over 100 cm2 against 0.02 for a cold plate. Water gives {f(hs['water_0.5']['R_conv'],3)} and liquid metal {f(hs['liquid_metal_0.5']['R_conv'],4)}. Matching a cold plate in oil needs {f(r7['housing_area_to_match_m2']*1e4,0)} cm2 of surface.",
 'Cold plate and immersion tank',f"Fluid conductivity of {f(r7['breakeven_fluid_k'],1)} W/mK; liquid metals reach this, dielectric oils do not",'Seal reliability'),
('Data strips on housings','mixed',f"A 1 cm2 strip pair 1 mm apart couples {f(r7['strips']['C_pF'],1)} pF, usable for short links.",'Wired or optical links','Short range only','Crosstalk in a shared bath'),
('Flood, empty and seal with gravity circulation','loses',f"Gravity circulation drives only {f(r7['thermosyphon_drive_Pa_at_10K'],0)} Pa at a 10 K rise, so through cold plates the coolant rises about {f(r7['thermosyphon']['132000W_0.1m']['dT'],0)} K. An inline turbine returns {f(r7['turbine']['0.3']['turbine_W'],2)} W. A pump for the same loop uses {f(r7['pumped_loop_W'],0)} W. Draining a 10 L housing takes {f(r7['drain_s']['0.01'],0)} s.",
 'Pumped liquid loop','Gravity flow works only with very low resistance paths','Two-phase thermosyphons were not modeled'),
])

# system
sy=S
add(0,'Computing package group','Combined system','loses',
 f"As filed the rack draws {f(sy['as_filed_combined']['total_W']/1000,1)} kW, {f(sy['as_filed_combined']['vs_baseline_pct'],1)} percent more. With the best kept options it draws {f(sy['best_kept_options']['total_W']/1000,1)} kW, {f(sy['best_kept_options']['vs_baseline_pct'],1)} percent more. With best published parts it draws {f(sy['optimistic_parts']['total_W']/1000,1)} kW.",
 f"GB200-class rack with HBM at {f(sy['baseline']['total_W']/1000,1)} kW; given the same feeds and heat recovery, {f(sy['baseline_same_freedom']['total_W']/1000,1)} kW",
 f"Link energy of {f(sy['breakeven_link_pJ'],2)} pJ/bit",'Capital cost of the optical package','tests/t02/SYSTEM.md')
open(os.path.join(B,'SYSTEM.md'),'w').write('# Computing package group as one system\n\n'+'\n'.join(f"- {k}: {v['total_W']/1000:.1f} kW total, link {v['link_W']/1000:.1f} kW, distribution {v['dist_W']/1000:.2f} kW, regained {v['recycle_W']/1000:.2f} kW, {v['energy_usd_yr']:,.0f} dollars a year" for k,v in sy.items if isinstance(v,dict) and 'total_W' in v)+f"\n\nBreak-even link energy: {sy['breakeven_link_pJ']:.2f} pJ/bit.\nContainer density: {sy['density']['container_ratio']:.1f} times one row of racks.\n")
with open(os.path.join(B,'SUMMARY.csv'),'w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['n','name','version','outcome','key_result','baseline','break_even','limits','path']); w.writerows(rows)

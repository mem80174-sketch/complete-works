import json,hashlib,sys
sys.path.insert(0,'.')
from sims_t4065u import OUT
REG='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'
R=json.load(open(REG)); have={e['id'] for e in R['sims']}
F='/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/'
def sha(p): return hashlib.sha256(open(p,'rb').read).hexdigest
ADD='2026-12-02 - held-back the items added (no run; not a loop)'
def e(i,fn,serves,closure,cases,executed,verdict,needs=True):
    return dict(id=i,function=fn,serves=serves,added=ADD,needs_sim=needs,kind='sim',cases=cases,executed=executed,
      executed_in=' adds pass (not a run)' if executed else 'not executed in this pass; queued for the full run when start ()',
      loop_status=('executed (on-paper first-order; '+closure+'; not a loop)') if executed else 'queued (not executed; not a loop)',
      loop_verdict=verdict,unit=fn,closure=closure)
new=[
 e('sim_engine_hex_vs_capsule_shafts_','wetted perimeter and hydraulic diameter at equal cross-section area: hexagon shaft vs capsule shaft (capsule L/D 1, 2, 4 = EXAMPLE inputs, NOT the); circle as reference only',
   ['','','','HENG-HEXSHAFT1','HENG-CAPSULE1'],'item_specific_first_order',OUT['hex_vs_capsule'],True,
   'PARTIAL: pure geometry; hexagon has less wall per area (less friction), longer capsules have more wall (more cooling surface, more friction). Both the shapes kept as options; no best locked; flow/heat numbers needs_sim.'),
 e('sim_engine_hole_counts_ringfit_','largest hole-to-base diameter ratio for N equal holes on one ring (single-ring layout is an EXAMPLE, NOT the placement). The written engine-per-hole options, not locked, OR best amounts: Big maybe 3-9.or more (no invented max); Small 3 - best; each mid hole houses 4 - best. 2 mid-size is the grouping-hole count, NOT an engine count. Example N=3,4,9 are EXAMPLE, NOT the. 6 and 8 are NOT the numbers.',
   ['','HENG-HOLECOUNTS1'],'generic_pointer',OUT['ring_fit'],True,
   'POINTER: example single-ring geometry only, NOT the placement;  the hole counts (12; 6 large; 2 mid; 6 small); 3 or best not 3 is best; example ring N=3,4,9 NOT the placement; 8 still not the written number; do not invent a further doodle count; 2 is mid grouping holes, not an engine count.'),
 e('sim_photo_shape_in_out_','revolved outer shape traced from  photo (ratios only, side tab/button left out as not round): volume/H^3, surface/H^2, isoperimetric quotient; INSIDE = same outline as a cavity',
   ['','','HSHAPE-PHOTO-INOUT1'],'item_specific_first_order',OUT['photo_shape'],True,
   'PARTIAL: geometry of the shape at photo proportions; not a spec, not inches; wall thickness not measured, not the; what it is used for is up to the run (in and out).'),
 e('check_engine_chamber_energy_','energy rule check for the chamber between the hex shafts and the top connection (coolant into the shaft channels; fuel method; air making electricity; whatever of the fits)',
   ['','HENG-CHAMBER1','HENG-CHAMBER-FUEL1','HENG-CHAMBER-AIRPOWER1'],'rule_check',OUT['chamber_rule'],True,
   'RULE: E_out <= E_in; chamber uses are options, real numbers needs_sim.'),
]
for s,res,fn,serves in [
 ('work-step4b-2026-11-20/s4b_rocket_chamber.py','work-step4b-2026-11-20/ck/rocket_chamber_results.json','Nov 20 step 4b rocket combustion chamber pass: public vs the coated tree/vein/helix/web channels, pulsed transpiration, lattice jacket, BAs spreader, burst counter agents (re-run queued)',['','','','','HENG-NOV20-1']),
 ('work-step4b-2026-11-20/s4_rocket.py','work-step4b-2026-11-20/ck/rocket_results.json','Nov 20 step 4 rocket throat/wall pass: plain vs the helix vs the tree/vein channels (re-run queued)',['','','','HENG-NOV20-1']),
 ('work-step4b-2026-11-20/s4_channels.py','work-step4b-2026-11-20/ck/channels_results.json','Nov 20 step 4 coolant channel shapes: straight, tree (Murray), leaf vein, cluster root, coated/bare (re-run queued)',['','','','','HENG-NOV20-1'])]:
    i='earlier_'+s.split('/')[-1][:-3]+'_'
    x=e(i,fn,serves,'recording_only',{'earlier_result_file':F+res,'earlier_result_sha256':sha(F+res),'script':F+s,'script_sha256':sha(F+s)},False,
      'RECORDING: earlier results on file (Nov 20); these sims were never in the live library, so the engine cooling work was missing from the run; re-run queued, not executed now.')
    new.append(x)
new.append(e('needs_engine_sketch_items_','needs_sim placeholder for  sketch items with no numbers on record: ribbed panels; diamond-like angled faces with more or fewer sides; smoother; outside and/or inside options; converge at choke/neck; tree root vein design tried among all; plus Nov 20 words: neck wear, rifled screw shape, spinning engine / lower sections / rotating nozzles, umbrella top, all nozzle shapes and sizes',
   ['','','','','','','','','HENG-SKETCH1','HENG-NOV20-1'],'recording_only',{},False,
   'NEEDS_SIM: no sizes or mechanisms on record; run tries all as modes; nothing locked.'))
added=[x['id'] for x in new if x['id'] not in have]
R['sims'].extend([x for x in new if x['id'] not in have])
json.dump(R,open(REG,'w'),indent=1)
json.dump(new,open('../scratch/registry_adds_.json','w'),indent=1)
print(len(added),added,len(R['sims']))

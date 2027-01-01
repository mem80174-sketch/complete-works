"""-: append ONLY test entries for the three newly added the knobs to the LIVE registry (entries appended; nothing else touched). Sims named already exist in the live registry."""
import json, hashlib
LIVE='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'
R=json.load(open(LIVE)); ids={e['id'] for e in R['sims']}
ADD='2026-12-03 - (items verified missing from the  item set: engine as one entry, PN-9A crystal unit, PN-3 fin block)'
T={'HENG-ENGINE-FROM-DRAWINGS-T4128U1':['needs_engine_sketch_items_','needs_engine_bunch_move_stack_','needs_engine_holes_nipple_flame_fuel_','needs_engine_holes_clusters_move_','needs_inout_photo_shape_frame_engine_','needs_inout_sketch_three_frame_engine_','needs_inout_frame_engine_capacity_fuels_'],
   'HCRYSTAL-UNIT-PN9A-T4128U1':['crystal_optics_','crystal_shapes_','crystal_surfaces_','crystal_single_unit_'],
   'HFIN-BLOCK-PN3-T4128U1':['LIB-pn3_fin_provisional_','LIB-fin_hybrid_combo_sweep_','LIB-fin_double_layer_','LIB-fin_surface_enhancement_','LIB-fin_oil_large_vs_hybrid_small_','LIB-fin_fuel_coolant_modes_']}
new=[]
for k,sims in T.items:
    for s in sims: assert s in ids,s
    tid='test_item_%s_'%k; assert tid not in ids
    new.append({'id':tid,'function':'test for this item: its sims %s give worst<=middle<=best; output <= input (no over-unity); tier placement attached; fail on any unlabelled or invented number'%', '.join(sims),'serves':[k],'added':ADD,'kind':'test','needs_sim':True,'executed':False})
R['sims']+=new; s=json.dumps(R,indent=1); json.loads(s); open(LIVE,'w').write(s)
print(len(new),'tests added; total',len(json.load(open(LIVE))['sims']),hashlib.sha256(open(LIVE,'rb').read).hexdigest)

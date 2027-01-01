import csv, os, re
H=os.path.dirname(os.path.abspath(__file__)); A=os.path.join(H,'..','all-things')
rows=[r for r in csv.DictReader(open(os.path.join(A,'COMBOS-OWED.csv'))) if r['batch']=='t04']
M='modeled'; L='left for t08a-review'; O='still owed'
S={
('016','001'):(M,'gem_combos.py holdgate, combined','HoldGate gating of unchanged link values'),
('016','007'):(M,'gem_combos.py flood_fill_s, yield_min_dP_Pa, parallel_fill, soften_energy_kJ','fill and drain of the gel body through shared ports'),
('016','011'):(L,'','crystal with GEM and HyperIDs is in t08a-review'),
('016','018'):(L,'','LightGate is in t08a-review'),
('016','025'):(M,'gem_combos.py tamper_shell_K_at_1Wcm2, tamper_window_K, combined','potting shell and heat window'),
('016','027'):(M,'gem_combos.py tensor_lowbit, tensor_carry_err, combined','low-bit math with residual carry'),
('016','035'):(L,'','4 K computer is in t08a-review'),
('016','046'):(L,'','Syldrun control is in t08a-review'),
('016','049'):(M,'gem_combos.py security_gem, combined','fallback plane overhead in GEM'),
('016','059'):(L,'','sealed Syldrun layers belong with the Syldrun work in t08a-review'),
('016','102'):(M,'engine_combos.py feed','GEM power body for the electric feed'),
('016','103'):(M,'engine_combos.py gel_liner, gelled_fuel_isp, avionics_shock','GEM liner, gelled fuel, avionics mount'),
('016','104'):(M,'engine_combos.py ground_chp, gem_units_per_MW_fuel','ground power unit feeding GEM'),
('016','111'):(M,'gem_combos.py power_body_kg, power_body_conv_sweep, combined','hybrid store in the GEM power body'),
('016','116'):(M,'gem_combos.py super_battery_24h_kg, hot_stage_insulation_mm','super-battery cascade feeding GEM, assumed cell figures'),
('016','123'):(M,'gem_combos.py ceramic_hex, enclosure_wall_W_m2, panel_compute_W_m2','GEM fill in the panel core and panel as enclosure'),
('016','125'):(M,'gem_combos.py materials, silicon_replace','new materials as filler, sheets and skeleton'),
('016','126'):(M,'gem_combos.py fuel_mix_kg, sofc_crossover_h, gelled_fuel','fuel mixes feeding GEM and gelled fuel'),
('016','130'):(M,'gem_combos.py robot_torso','GEM as torso compute in the scanning robot'),
('016','132'):(M,'gem_combos.py armor_*, mr_*','GEM interlayer in non-lethal armor'),
('016','139'):(M,'private/private_combos.py','private; see private folder'),
('016','LEVER-REUSE'):(M,'gem_combos.py reuse, pcm_burst_s, combined','heat, light and gel recovery'),
('034','003'):(M,'interconnect_combos.py multilane','shoulder lanes under bursty load'),
('034','004'):(M,'interconnect_combos.py rack_edge_*','edge store bus loss and data distance'),
('034','010'):(M,'interconnect_combos.py supercable*','superunit layout and shared cable'),
('034','011'):(M,'interconnect_combos.py crystal_layout, crystal_optical_loss','stacked crystal layout and laser through crystal'),
('034','014'):(L,'','HyperID all-in-one with the interconnect is in t08a-review'),
('034','015'):(L,'','HyperID standalone is in t08a-review'),
('034','032'):(M,'interconnect_combos.py payload_numerics, payload_bits, carrier_bk, combined','executed negative-exponent payloads'),
('034','033'):(M,'interconnect_combos.py routes, flashpoints, taper, data_tree, combined','root routes and Flashpoint placement'),
('034','046'):(L,'','Syldrun control is in t08a-review'),
('034','049'):(M,'interconnect_combos.py security_fallback, fault, combined','fallback planes and domain isolation'),
('034','050'):(M,'interconnect_combos.py pathcut_*, combined','path-cut switch cost'),
('034','059'):(M,'private/private_combos.py','private; logging overhead only'),
('034','102'):(M,'engine_combos.py feed_link_avail','isolated links between the two feeds'),
('034','103'):(M,'engine_combos.py sensor_net','engine sensor network'),
('034','104'):(M,'engine_combos.py ground_chp; interconnect_combos.py supply_kg_per_kW_h','ground power for the interconnect load'),
('034','111'):(M,'interconnect_combos.py ride_through_Wh_1min, supply_kg_per_kW_h','ride-through storage for the interconnect load'),
('034','116'):(O,'','super-battery has no checked cell figures yet; waits for its own test'),
('034','126'):(M,'interconnect_combos.py supply_kg_per_kW_h','fuel per kWh for the interconnect load'),
('034','LEVER-MATS'):(M,'interconnect_combos.py materials_*','cladding permittivity and conductor resistivity sweeps'),
('034','LEVER-REUSE'):(M,'interconnect_combos.py reuse, combined','thermoelectric recovery'),
}
assert set(S)=={(r['invention'],r['partner']) for r in rows}
with open(os.path.join(H,'COMBOS-DONE.csv'),'w',newline='') as f:
    w=csv.writer(f); w.writerow(['invention','invention_name','partner','partner_name','status','model','note'])
    for r in rows:
        s=S[(r['invention'],r['partner'])]; w.writerow([r['invention'],r['invention_name'],r['partner'],r['partner_name'],*s])
items={r['id'] if 'id' in r else list(r.values())[0]:r for r in csv.DictReader(open(os.path.join(A,'ITEMS.csv')))}
links=list(csv.DictReader(open(os.path.join(A,'LINKS.csv'))))
rec={'016':set(),'034':set()}
for l in links:
    if l['item'] in rec and l['standing_lever']!='yes' and items.get(l['partner'],{}).get('kind') in ('dossier','candidate'): rec[l['item']].add(l['partner'])
for (i,p) in S: rec[i].add(p)
extra={('016','010'):(M,'super cable power to GEM was modeled in t04'),('016','122'):(M,'gem_combos.py materials, slag-basalt ceramic'),('016','175'):(L,'HyperID making method belongs with t08a-review'),('016','181'):(M,'private/private_combos.py'),('016','178'):('names only','weapon-excluded item kept to its name')}
owed=[]
with open(os.path.join(H,'combination-screen.csv'),'w',newline='') as f:
    w=csv.writer(f); w.writerow(['n','title','for_016','for_034'])
    allp=sorted(rec['016']|rec['034'])
    for p in allp:
        nm=items.get(p,{}).get('name',p)
        cols=[]
        for i in ('016','034'):
            if p==i: cols.append('self'); continue
            if (i,p) in S: st=S[(i,p)]; cols.append(f'in: {st[0]}, {st[2]}')
            elif (i,p) in extra: st=extra[(i,p)]; cols.append(f'in: {st[0]}, {st[1]}')
            elif p in ('014','015') and i=='016': cols.append('in: left for t08a-review, HyperIDs with GEM')
            elif (i,p) in (('016','034'),('034','016')): cols.append('in: GEM cladding on the interconnect was modeled in t04')
            elif p in rec[i]:
                cols.append(f'in: still owed, recorded partner {nm} not reached in this run')
                owed.append([i,p,'both',f'recorded partner {nm} not reached in this run','tests/all-things/LINKS.csv'])
            else: cols.append('n/a')
            if (i,p) in S and S[(i,p)][0]==O: owed.append([i,p,'partner adds to this invention',S[(i,p)][2],'tests/all-things/COMBOS-OWED.csv'])
        w.writerow([p,nm,*cols])
with open(os.path.join(H,'COMBOS-OWED.csv'),'w',newline='') as f:
    w=csv.writer(f); w.writerow(['invention','partner','direction','why_relevant','source']); w.writerows(owed)
from collections import Counter
print(Counter(v[0] for v in S.values()), 'owed', len(owed))

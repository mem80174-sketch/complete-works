"""- chain ledger for everything since , checked read-only against all 32 filed texts."""
import csv,json,re,glob,os
FILED_TXT={os.path.basename(f)[:-4]:open(f,errors='ignore').read for f in glob.glob('../scratch/filedtxt/*.txt')}
APPNO={'PPA-1':'64/204,907','PPA-2':'64/204,951','PPA-3':'64/204,976','PPA-4':'64/204,991','PPA-5':'64/205,008','PPA-6':'64/205,021','PPA-14':'64/205,094','PPA-15':'64/205,101','PPA-16':'64/205,358','PPA-17':'64/206,028','PPA-18':'64/206,175','PPA-19':'64/209,179','PPA-20A':'64/209,196','PPA-20B':'64/209,206','PPA-20C':'64/209,170','PPA-20D':'64/209,236','PPA-FS-A':'64/205,038','PPA-FS-B':'64/205,050','PPA-FS-C':'64/205,061','PPA-FS-D':'64/205,065','PPA-FS-E':'64/205,075','PPA-FS-F':'64/205,084','PPA-FS-G':'64/205,090','PN-3':'64/209,221','PN-4':'64/209,213','PN-6':'64/209,228','PN-7':'64/209,246','PN-8A':'64/209,401','PN-8BC':'64/209,404','PN-8D':'64/209,407','PN-8E1':'64/209,409','PN-8E2':'64/209,410'}
# status: FILED = specific text in a filed app; GENERAL = concept filed, this arrangement not; NEW = no filed text; HELD/SEALED = kept out
I=[
# --- altermagnet run 
('A01','PART','Altermagnet hybrid hold layer in stores / towers (AM reference, FM free layer) HAMMEM1','','am_bit_crosstalk/write_time/read_margin_','NEW',r'altermagnet','PN-9A §7.9, claim 11'),
('A02','PART','Altermagnet power-off idle state hold, chosen per block vs idle-on (#125) HAMLOGIC1','','am_nonvolatile_idle_ 0.25/3.6/14.25 %','NEW',r'altermagnet','PN-9A §7.9, claim 10'),
('A03','PART','Field-robust altermagnet event record for the controller (civil) HAMSYL1',' + -','am_field_robust_ 10/167/2000x','NEW',r'altermagnet|event recorder','PN-9A §7.9, claim 12'),
('A04','PART','Altermagnet field-robust sensors, incl. inside motors/maglev as sensor only HAMSENSE1','','am_field_robust_','NEW',r'altermagnet','PN-9A §7.9, claim 13'),
('A05','PART','Altermagnet heat-flux (Nernst) sensor feeding cooling timing; trickle to stores HAMCONV1','','am_ane_harvest_ (sensor only)','NEW',r'altermagnet|Nernst','PN-9A §7.9, claim 13'),
('A06','MATERIAL','CrSb on hot side; MnTe cooled side only; Mn5Si3 cryo; KV2Se2O pending; RuO2 last HAMMAT1','','am_material_temp_','NEW',r'CrSb|MnTe','PN-9A §7.16 (qubit-side placement held)'),
('A07','PART','Altermagnet THz link inside RACKLINK HAMLINK1','','am_thz_link_ FAIL','NEW',r'altermagnet','kept out (failed; research mode only)'),
('A08','PART','Altermagnet next to qubits HAMQUBIT1','','am_stray_qubit_','HELD',r'qubit','HELD for counsel (quantum screen, as PN-8H)'),
('A09','PART','Altermagnet nuclear-instrument records / military records / signature','','sealed','SEALED','','SEALED (B1-B4, C1-C4)'),
('A10','LEVER','Altermagnet cache for CUDA W2 HAMCUDA1','','am_cache_capacity_W2_','HELD',r'altermagnet','HELD (CUDA on hold by the word)'),
('A11','LEVER','Altermagnet motors / shields replacement HAMMOTOR1/HAMSHIELD1','','am_motor_shield_ FAIL','NEW','','kept out (failed)'),
# --- chip to chip
('B01','CONNECTION','One-unit package keeps chip-to-chip messages inside (1.04/1.17/1.50x decode)',', ','c2c_decode_','GENERAL',r'SUPERUNIT','PN-9A §7.10, claim 16'),
('B02','SUBASSY','Data-movement energy 88.9-97.8 % saved in one superunit','','registered ','FILED',r'SUPERUNIT','PPA-16 (#265) / PN-8E1'),
('B03','RULE','One package or 3D stack, never one die (1.9-33x cost)','','single_die_cost_','NEW','','PN-9A §7.12 (rule)'),
('B04','SPEC','Package skin h 3,500-12,500 W/m2K','','skin_h_','NEW','','PN-9A §7.3 data'),
# --- GPU block / improve
('C01','RUNG','Step 0 GPU-v5 partial around a vendor GPU','; Nov 16','GPU-v5 loop 15.6/25.8/29.3 %','FILED',r'HGPUIMPROVE1','PN-8E1 numeral 4866'),
('C02','RUNG','Own GPU concept from CPU core + GPU-v5 methods','/','—','FILED',r'HGPUOWN1','PN-8E1 numeral 4958'),
('C03','SUBASSY','Detailed GPU block design: units, MAC/unit, clocks, SRAM, LLC, floorplan per T1-T4 x C/M/P',', ','SIM-RESULTS-','NEW',r'MAC per|8,192','PN-9A §7.12'),
('C04','SUBASSY','Package options PK0-PK9 (board / 2.5D / hybrid / stack / capsule tube / wafer-scale)','','RESULTS-','GENERAL',r'interposer','PN-9A §7.12 (wafer-scale P-max held)'),
('C05','LEVER','Number packing + catch-net (FP6 1.13-1.15x)',', ','LIB-gpu_number_format_','FILED',r'packing more','PN-8A K7 (claims approved ); PN-8E2'),
('C06','LEVER','Wide-and-slow reinvest of saved watts (1.15-1.28x perf/W)','#1045, GPU-v5 rule','sims_improve_','NEW','','PN-9A §7.13, claim 15'),
('C07','LEVER','HoldGate electrical hold inside the stack (0.4-3.4 %)','#0316/#0329, ','sims_improve_','GENERAL',r'HoldGate','PPA-17 / PN-8A; arrangement in PN-9A'),
('C08','RULE','Light only beyond 7.5-11 mm crossover; copper bonds inside stack','/','sims_improve L3','NEW','','PN-9A §7.5'),
('C09','LEVER','Spare cores + aging counters (PICK265)','','LIB-gpu_spare_core_yield_','FILED',r'PICK265','PN-8E1 numeral 5937'),
('C10','LEVER','Cold coolant / freezer-enhanced (2.5-7.5 %)','#1164, #1178','sims_improve','GENERAL',r'[Ff]reezer','PN-8BC (#34); arrangement PN-9A'),
('C11','RUNG','P run harder: 4-8 layers to 2.4 GHz, designed delivery caps',', ','CRYSTAL-IMPROVE P_hard_new','NEW','','PN-9A §7.13 (sustained+burst; >8.8 kW sustained not claimed)'),
('C12','PART','Raster/graphics pipeline SKU',' Q1, ','no figure','FILED',r'HGPURASTER1','PN-8E1 numeral 4821'),
('C13','PART','Cube / hypercube floorplan','','hops 42.7 -> 15.9 -> 6.0','FILED',r'HGPUHYPER1','PN-8E1 numeral 4865'),
('C14','PART','Nanotwinned-Cu hybrid bonds (PICK263); backside-thinned layers (PICK268)','adopted picks','—','FILED',r'PICK263|PICK268','PN-8E1 5936 / 5938'),
('C15','PART','CPU core chiplet in the unit (#214; #36 qubit part held)','','—','GENERAL',r'#214|core','PN-8D (#214); #36 in held PN-8H'),
# --- crystal -
('D01','ASSY','Crystal single unit: one sealed unit, modular inside, all parts combined','-, ','SIM-CRYSTAL single_unit','NEW',r'single unit','PN-9A §7.1, claim 1'),
('D02','PART','Hex body',', ','hex reach -12 %','GENERAL',r'hexagon','PPA-16 (#265 chambers), PN-8E1 4820; body use PN-9A'),
('D03','PART','Hex-capsule body with domed coolant caps','','sims_crystal shapes','NEW',r'hex.capsule','PN-9A §7.2, claim 1'),
('D04','PART','Hollow coolant core 5-15 % (coolant distance -57 % at 5 %)',', ','sims_shapes_','GENERAL',r'hollow hex','PN-8BC 5820 (lattice); body core PN-9A claim 2'),
('D05','PART','Capsule / square / triangle / rhombus / circle kept as lesser shapes',', ','sims_shapes_','GENERAL',r'capsule','PPA-FS-C/PPA-16; listed PN-9A'),
('D06','PART','Dimples on channel walls (two depths)',', , ','registered fin run','FILED',r'dimple','PN-8E1 4847/5912; PN-8D 8.54'),
('D07','PART','Pimples (protrusions) and dimple+pimple in hottest layers',', ','sims_crystal surfaces TPF','NEW',r'pimple','PN-9A §7.3, claim 3'),
('D08','PART','Louvered / wavy / offset-strip plates; elliptical pins in oil','','registered fin run ','FILED',r'louver|elliptical pin','PN-3'),
('D09','PART','Grooves in silicon; rifling in metal feed tubes','','sims_shapes_','GENERAL',r'rifl','rifling in PPA-6/20C etc.; grooves new; PN-9A claim 4'),
('D10','PART','Ducts: round tubes (feeds), slot tunnels between layers, deep 8:1 channels','','sims_shapes ducts','GENERAL',r'tunnel','PN-8A K3 pipes; ducts in unit PN-9A claim 2'),
('D11','CONNECTION','Equal-length (H-tree) coolant manifold rooted at a ring around the hollow core','#286, ','path 0.25 vs 1.0','GENERAL',r'H.TREE|equal-length','PPA-19 (#286 power and path); coolant use PN-9A claim 2'),
('D12','PART','Non-stick (slip) feed walls (pump -10 to -30 %)',', ','sims_watercube','GENERAL',r'non-stick','PPA-20B (non-stick fill); feeds PN-9A claim 4'),
('D13','PART','Lightly gelled water cube burst buffer (cap, base pocket, pad, clip-on)','','sims_watercube_ 4.6-46 s','NEW',r'water cube','PN-9A §7.4, claim 5'),
('D14','PART','Prism out + reverse prism in, both; colour IDs',', ; #19, #96','sims_crystal optics','GENERAL',r'reverse.prism','PPA-FS-A (#19), PPA-17 (#96), PN-8A; placement PN-9A claim 6'),
('D15','PART','PIN photodiode catch points + monitor PINs',', , ','—','GENERAL',r'photodiode','PN-8D 8.41 (#218); catch-point use PN-9A claim 6'),
('D16','MATERIAL','Clear medium: glass / fused silica (C), silicon nitride (M/P)','','SiN 0.3-0.8 dB/cm public','GENERAL',r'silicon nitride','PPA-2/20A; PN-9A §7.16'),
('D17','PART','Prism-face spacer against light interference','','needs bench','FILED',r'spacer','PN-8E2 §8.1'),
('D18','SUBASSY','Rack feet/pads + wrap as base and skin of the unit','/, ','—','FILED',r'rack pad|wrap','PN-8A claims 1-3 (approved )'),
('D19','PART','Bit / prism converter pair at the optical gate (#92/#96/#216)',', ','—','FILED',r'prism converter','PPA-17 (#96, #216); PN-8D (#92)'),
('D20','PART','Base / interposer (#11), SUPERUNIT (#265), RACKLINK (#266)','Nov 13; ','—','FILED',r'SUPERUNIT','PPA-16'),
('D21','CONTROL','Syldrun HSYLCTL1 times bursts, buffers, pumps, colours, reroute','#107','—','FILED',r'Syldrun','PPA-FS-F; PN-8E1'),
('D22','PART','Two-phase / HIMMERS1 / ice store above unit',', ','—','GENERAL',r'two-phase','PPA-2/20A etc.'),
# --- crystal improve 
('E01','CONNECTION','Power entry from several sides through the rack pads','/ (pads), parent levers','PDN 25 uOhm 4-side model','NEW',r'rack pad.{0,80}power','PN-9A §7.7, claim 8'),
('E02','PART','Power converters in the base under the stack',' ("converters"), #11','PDN 5 uOhm public','GENERAL',r'converter','#11 base PPA-16; vertical feed PN-9A claim 8'),
('E03','CONNECTION','Equal-length (H-tree) power grid from base converters','#286','3.3 uOhm model','FILED',r'equal-length branching','PPA-19 (#286)'),
('E04','PART','Backside power on die (public PowerVia-class)','public option (not the words)','perf/W x1.031-1.063','NEW','','PN-9A mentions as known option; not claimed'),
('E05','PART','Higher-voltage input (48 V / facility)','parent lever list (public practice)','37.5 A / 2.25 A','NEW','','PN-9A mentions as option; not claimed'),
('E06','SUBASSY','Memory-cooling layer with tunnels between logic and memory + hollow core',', , ','HBM ~32 C vs 95-145 C','GENERAL',r'Cooling layer','PPA-20A numeral 200 (cooling layer between towers and processor); tunnel+core PN-9A claim 7'),
('E07','SUBASSY','Pre-tested sub-stacks + 1-2 spare units + controller map-out','','spares: 0.966-0.9997 with 1 spare','GENERAL',r'PICK253|Blastema','PN-8E1 4942 (spare stem modules), 5937; unit form PN-9A claim 9'),
('E08','RUNG','Package-size options: 9.5-reticle, 14-reticle, superunit of crystals','','package_size','GENERAL',r'SUPERUNIT','superunit filed PPA-16; sizes in PN-9A; wafer-scale held'),
('E09','LEVER','Gel burst turbo: +10 % power for 4.6-46 s','/','burst','NEW','','PN-9A claim 5'),
# --- W2/W7
('F01','CONNECTION','W2: light path that removes store-and-feed','','—','FILED',r'super path','PN-8A K4 §8.4, numerals 4040-4042 (approved)'),
('F02','CONNECTION','W7: diodes on any necessary wire','','—','FILED',r'diode','PN-8A 4053; PN-8D 8.41/8.54'),
# --- ladder
('G01','RUNG','One build-chain ladder, step 0 to superunit; lower rungs stay buyer options',', , ','LADDER-.json','GENERAL',r'every lesser tier','filed packets state "every lesser tier stays a selectable option"; ladder itself PN-9A claim 14'),
('G02','LEVER','On/off option matrix per rung',', ','LADDER options','NEW','','PN-9A claim 15'),
('G03','RUNG','Military-specific variants (robust, secure-domain); nuclear instrument compute','','sealed','SEALED','','SEALED; HELD for counsel'),
('G04','RUNG','Wafer-scale crystal P-max (43-47 kW)','/','package_size','HELD','','HELD for counsel (conservative export / secrecy screen)'),
]
STEPS=['Pre-test sub-stacks','Bond logic layers with tunnel layers','Bond memory-cooling layer and memory','Mount on base with converters and core chiplet','Attach edge optics block','Fit domed caps with gel cubes','Connect manifold and non-stick feeds','Fit rack pads and wrap','Burn-in and map spares','Insert in rack via superlink']
for i,s in enumerate(STEPS,1): I.append((f'S{i:02d}','ASSY-STEP',s,', ','FIG. 14','NEW','','PN-9A §7.15, claim 18'))
for i in range(1,17): I.append((f'DR{i:02d}','DRAWING',f'FIG. {i}','','src/FIG-%02d.svg'%i,'NEW','','PN-9A drawings'))
rows=[]
for (iid,cat,item,words,nums,status,pat,place) in I:
    hits=[k for k,t in FILED_TXT.items if pat and re.search(pat,t,re.I)] if pat else []
    rows.append(dict(id=iid,category=cat,item=item,his_words=words,numbers=nums,filed_status=status,grep_hits=';'.join(f'{h} {APPNO.get(h,"")}' for h in sorted(hits)[:6]),placement=place))
if __name__=='__main__':
    with open('../CHAIN-LEDGER-.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader; w.writerows(rows)
    json.dump(rows,open('LEDGER-.json','w'),indent=1)
    from collections import Counter; print(len(rows),Counter(r['filed_status'] for r in rows),Counter(r['category'] for r in rows))
    for r in rows:
        if r['filed_status']=='FILED' and not r['grep_hits']: print('CHECK',r['id'])
        if r['filed_status']=='NEW' and r['grep_hits'] and r['category'] not in ('DRAWING','ASSY-STEP'): print('NEW-but-hits',r['id'],r['grep_hits'])

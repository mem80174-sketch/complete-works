import json, re, itertools, collections
from knobs import K
from msgs_all import load
from topics import T
S=json.load(open('SIMS-RESULTS.json'))['results']; F=json.load(open('FUNCTIONAL-TESTS.json'))
key={k[0]:k for k in K}
HELPS={'timing':{'decode','sample','quantize','execute','register','clock','reinstate','convert_in'},
 'control':'*','calibrate':{'sample','quantize','convert_in','convert_out','convert_body','timing','clock','reinstate'},
 'material':{'quantize','convert_in','joint','sample','convert_body','thermal','carrier'},
 'thermal':'*','env':{'register','convert_in','control','sample','memory'},'verify':{'execute','control','decode','register','clock','reinstate'},
 'carrier':{'decode','fetch','convert_in','joint','timing'},'register':{'execute','sample','clock','control'},
 'decode':{'execute','control'},'fetch':{'decode','register'},'clock':{'timing','sample','register','execute'},
 'convert_in':{'quantize','sample','decode','execute'},'sample':{'quantize'},'quantize':{'convert_out','calibrate'},
 'reinstate':{'timing','sample','quantize','convert_body'},'joint':{'convert_in','carrier','timing'},
 'convert_body':{'sample','quantize','convert_out'},'memory':{'execute','fetch'},'core':{'control','convert_body'},
 'execute':{'memory','register'},'convert_out':{'carrier','joint'},'private':set}
LOW={'TIMECRYSTAL':'no usable timing mechanism found (S13)','SHOOT':'all-optical Kerr logic needs ~1.7-29,800 W peak per switch (S2) -> energy cost, kept as option','NUCLEAR':'private pointer only, separate run','SECRETS':'sealed pointer only'}
pairs=0; score=collections.Counter; detail=[]
for a,b in itertools.permutations(K,2):
    pairs+=1; sa,sb=a[1],b[1]; h=HELPS.get(sa,set)
    s=2 if (h=='*' or sb in h) else (1 if sa==sb else 0)
    if a[0] in LOW or b[0] in LOW: s-=1
    score[a[0]]+=s
    if s<0: detail.append((a[0],b[0],s))
# ---- architectures ----
def feas(keys):
    p=0; notes=[]
    for k in keys:
        if k=='SHOOT': p-=3; notes.append('S2 Kerr power')
        if k=='TIMECRYSTAL': p-=3; notes.append('S13 no mechanism')
    return p,notes
CORES={
'A  Colour-decode hybrid core (the pieces)':['TP','COLDEC','IDCODE','SPECREV','PRISMCONV','DIODE','FMT','DIV0','CMPJ','MATH','LDST','HG','MULTILASER','BAFFLE','OVERLAP','PULSES','GLASS','RADIO','CLOCK','C8.1','C8.2','C8.3','SYL','BRAINS','HYP','ENDLESS','C9.1','C9.2','C9.3','IDLEON','IDLEREROUTE','LEAN','COOL','COLDPATH','RADHARD','TAMPER','RECAP','TOWERS','C3.2','C3.3'],
'B  Key-mesh decode core (sealed-zone match)':['TP','KEYMESH','MATCHCAR','IDCODE','DIODE','FMT','DIV0','CMPJ','MATH','LDST','HG','CLOCK','SYL','BRAINS','LEAN','COOL','RECAP'],
'C  All-optical core (beams through each other)':['TP','COLDEC','SHOOT','LOGIC01','HG','MULTILASER','BAFFLE','GLASS','SYL','LEAN'],
'D  Licensed core in the filed package (baseline, card 3.1)':['C3.1','TP','HG','TOWERS','SYL','COOL'],
'E  Time-crystal clocked core':['TP','COLDEC','HG','TIMECRYSTAL','SYL'],
}
CONVS={
'Z  Three-way honeycomb converter (catalytic-converter body)':['CATCONV','VEHMECH','LARGERCONV','MULTILASER','PULSES','C5.1','HGCONV','PRISMHG','C4.2','PRISMCONV','NESTED','C4.1','DIODE','DIODECORE','DOTS','C4.3','VALUEASSIGN','PINS','TYPEENTRY','OUTREFORM','FADECAP','CORE3IN1','SYLADC','SPECAN','HEATCONV','RECAP','BAFFLE','OVERLAP','GLASS','FOAMGEL','CONVPAIR','PRISMPAIR','C6.1','C6.2','C6.3','BREAKDOWN','TETRIS','ARTILLERY','LIGHTPULL','C7.1','C7.2','C7.3','C5.2','SYL','LEAN','COLDPATH'],
'X  Electro-optic prism flash ADC (prism-angle to the right diode)':['PRISMCONV','GLASS','DIODE','DIODECORE','C4.1','HGCONV','C4.2','MULTILASER','PULSES','C5.1','SYLADC','BAFFLE','DOTS','SYL','LEAN'],
'W  Ionizing / semi-core photoconductive sampler':['IONIZE','SEMICORE','SILICON','MULTILASER','PULSES','HGCONV','PIANO','C5.3','SYLADC','SYL','COOL'],
'Y  Multi-laser weighted DAC (amounts summed on a diode)':['MULTILASER','DIODE','OUTREFORM','SYL','SYLADC','LEAN'],
'P  Piano-key / switch comparator bank (electronic flash)':['PIANO','SWITCHES','C5.3','SPARK','SYLADC','SYL'],
'V  Time-crystal converter':['TIMECRYSTAL','MAGNETS','SYL'],
}
uncovered={'CONVPAIR','PRISMPAIR','HYP','ENDLESS','C9.1','C9.2','C9.3','CLOCK','C8.1','C8.2','C8.3','IDLEON','LIGHTPULL','C7.1','C7.2','C7.3','ARTILLERY','LARGERCONV','NOANALOG','TIMECRYSTAL','CATCONV','MULTILASER','BAFFLE','COLDEC','IDCODE','FMT','DIV0','CMPJ','LEAN','C4.1','C5.1','C6.2','C5.2'}
def rank(D):
    out=[]
    for name,ks in D.items:
        the=sum(1 for k in ks if k in key); pair=sum(score[k] for k in ks)/max(1,len(ks)); f,n=feas(ks); nov=sum(1 for k in ks if k in uncovered)
        out.append({'arch':name,'knobs':ks,'n_his_knobs':the,'avg_pair_synergy':round(pair,1),'feasibility_penalty':f,'not_yet_filed_knobs':nov,'rank_score':round(the*0.5+pair*0.1+f*5+nov*0.7,1),'notes':n})
    return sorted(out,key=lambda r:-r['rank_score'])
RC=rank(CORES); RV=rank(CONVS)
# ---- Syldrun coverage ----
SYLT=[('laser timing / amount per laser (MULTILASER)','timing-skew detector diodes; pin probes #217','Lean laser_slots_distinct','skew learning curve S4'),
('baffle / deflector state at overlap points (BAFFLE)','ISI monitor at diode row; periscope #248','-','S4 ISI'),
('prism / EO steering voltage (PRISMCONV, converter X)','diode-row position readback','-','level calibration S5/S6'),
('colour decode re-fire (COLDEC/IDCODE)','line-count check on diode row','Lean lit_lt (unidirectional loss always caught)','retries in FUNCTIONAL-TESTS'),
('compare-and-jump, divide rule, split/grow (FMT/CMPJ/DIV0)','instruction stream','Lean cmpj_*, hisDiv_*, split_rebuild','ISA tests 5/5 pass'),
('HoldGate write/hold (HG)','held vs incoming compare','Lean hg_*','fires vs holds counted'),
('TwinPath assignment (TP, card 3.2)','opcode frequency counter','-','cycles saved in tests'),
('gate opening / reinstater lane count (CONVPAIR, card 6)','gate queue depth, heat','Lean reinstate_identity','S7'),
('cooling: pumps, flood gates, refreeze (COOL, COLDPATH)','temperature sensors','-','S10 noise vs T'),
('power gating vs leave-on backfill (IDLEON, IDLEREROUTE)','utilization + leakage meter','-','S12 rule (OPEN numbers)'),
('converter codes, ENOB, jitter (SYLADC, SPECAN)','spectrum-analyzer-like readout #198','-','S4/S5 learning passes'),
('heat-assisted conversion + recapture (HEATCONV, RECAP)','heat flow meters #176','Lean no_over_unity','S15 zero violations'),
('clock deskew (CLOCK, card 8)','arrival-time compare at HoldGates','-','S9'),
('hypervisor scheduling, vCPU spawn/recycle, containment (HYP, ENDLESS, card 9)','trap events','-','hypervisor toy: 45 trapped/denied, 0 allowed; S11'),
('tamper alarm and door close (TAMPER)','received-power monitor, observers #91','-','needs_measurement'),
('radiation events (RADHARD)','error counters on latches','-','OPEN'),
('owner-only stop (#255)','owner token','Lean only_owner_stops','-'),
('inventorship routing of any AI output to project (#88-#90)','output log','-','standing rule')]
syl_missing=[t for t in SYLT if t[1] in ('','-')]
# ---- inclusion audit over every message ----
M=load; rel=collections.Counter; per=[]
CORE_TOPICS={'light_overlap','glass_crystal_quartz','multi_laser_timed','radio','opaque_deflect','diodes','car_mechanics','cpu_core','instruction_decode_execute','keys_teeth_match','holdgate','twinpath_short_long','prism','converter','analog','adc_dac_serdes','pulses','clock_gear','hypervisor_virtual','reinstate_split','light_pull_joint','artillery_volley','idle_on','time_crystal','larger_converter','rad_space','monitor_tamper','ioniz_semi','code_carriers','lens'}
RX={k:re.compile(v,re.I) for k,v in T.items}
for m in M:
    hit=[k for k,r in RX.items if r.search(m['txt'])]
    core=[k for k in hit if k in CORE_TOPICS]
    for k in core: rel[k]+=1
    per.append({'id':m['id'],'date':m['date'],'core_topics':core,'other_topics':[k for k in hit if k not in CORE_TOPICS],'quote':m['txt'][:240].replace('\n',' ')})
n_core=sum(1 for p in per if p['core_topics'])
json.dump({'pairs_evaluated_ordered':pairs,'pairs_skipped':0,'negative_pairs':detail[:200],'n_negative':len(detail),'knob_synergy':score,'core_rank':RC,'conv_rank':RV,'syldrun':SYLT,'syldrun_missing_sensor':len(syl_missing),'messages_checked':len(M),'messages_with_core_conv_topics':n_core,'topic_counts':rel},open('COMBINE-RESULTS.json','w'),indent=1,default=str)
json.dump(per,open('INCLUSION-PER-MESSAGE.json','w'),indent=0,ensure_ascii=False)
print('pairs',pairs,'neg',len(detail),'msgs',len(M),'core msgs',n_core,'syl missing',len(syl_missing))
for r in RC: print('CORE',r['rank_score'],r['arch'],r['notes'])
for r in RV: print('CONV',r['rank_score'],r['arch'],r['notes'])

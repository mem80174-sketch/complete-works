import json,re,sys,collections
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); from step4_loader import load
import sims_t3726u as SM
OUT='/workspace/legal/09-new-ideas/full-run-/scratch/rerun2/run-altermag-c2c-/'
M=load; IT=json.load(open(OUT+'step4/COMBINE--ITEMS.json')); RES=json.load(open(OUT+'step4/COMBINE--RESULTS.json'))
rows=json.load(open(OUT+'scratch/master-rows.json'))['rows']; S2=json.load(open(OUT+'scratch/master-rows.json'))['S2']
SEALROWS={43,303,304}; TSROWS={30,296,297,298,299}|set(range(306,316))
FAM=[('qubit / quantum','qubit|quantum|ion trap|trapped.ion|penning|paul trap','HAMQUBIT1','SMALL placement plus; magnon research P-only','am_stray_qubit_, am_material_temp_'),
 ('magnets / motors / actuators','magnet|motor|maglev|mhd|bearing|induction|actuat|\\bcoil|levitat|smes','HAMMOTOR1','FAIL as flux source; keep current magnets; AM only as embedded sensor','am_motor_shield_, am_field_robust_'),
 ('shielding','shield','HAMSHIELD1','FAIL as shield; PASS as non-polluting neighbour material','am_motor_shield_'),
 ('memory / stores','memory|\\bstore|hbm|tower|cache|storage|buffer|latch|holdgate|optical.store','HAMMEM1','PARTIAL-PASS: hybrid AM-pinned bits (M), pure AM (P, needs_bench); density ~1.0-1.46x, write ~1-4x, read margin 0.005-1.0x','am_bit_crosstalk_, am_write_time_, am_read_margin_, am_cache_capacity_W2_'),
 ('chip / rack / chip-to-chip / path','gpu|cpu|\\bcore|chip|interposer|rack|superunit|racklink|superlink|h-tree|serdes|\\bdie\\b|package|path|cable|link|lane|road','HUNI1/HC2C1','PASS via one-whole PACKAGE (not one die); AM link FAIL today; W1 decode 1.04/1.17/1.50x (sim only)','unified_package_latency_W1_, unified_die_yield_, unified_package_heat_, am_thz_link_'),
 ('energy converters / recapture','convert|harvest|recapture|thermoelec|energy door|cross-feed|reuse|waste heat','HAMCONV1','FAIL for power; KEEP as heat-flux sensor trickle (recapture rule)','am_ane_harvest_'),
 ('sensors','sens|detect|measur|monitor|probe|scan','HAMSENSE1','PASS: field-robust, stray-free sensors','am_field_robust_'),
 ('logic / idle / clock','clock|gate|idle|logic|throttl','HAMLOGIC1','PASS as a Syldrun-chosen mode (0.25/3.6/14.25 % chip power)','am_nonvolatile_idle_'),
 ('space','space|satellite|orbit|helio|lunar|mars','HAMMAT1','CrSb only for hot space side; MnTe cold side only','am_material_temp_'),
 ('materials / making','material|\\bmats?\\b|alloy|layer|film|crystal|coating|compound','HAMMAT1','needs_bench: public families only; CrSb leads; RuO2 last','am_material_temp_'),
 ('cooling / heat','cool|heat|therm|freez|ice','HUNI1','the cooling carries the one-whole unit (needs h 3,500-12,500 W/m2K); MnTe needs the deep cooling','unified_package_heat_, am_material_temp_'),
 ('Syldrun / security','syldrun|secur|observer|quarantine|kill|bubble|event rec|air.?gap|shadow|bait|marked|key mesh|undo','HAMSYL1','PASS (pointer): field-robust tamper-resistant nonvolatile record and state; defence-in-depth stays','am_field_robust_, am_syldrun_learn_')]
def fams(t):
    s=t.lower; return [f for f in FAM if re.search(f[1],s)]
def first_id(src):
    m=re.findall(r'(t\d{3,4}u|#\d{4})',src); return m[0] if m else ''
# ---- per-row AM fit (ALL rule) ----
rowtab=[]
for n in sorted(rows,key=int):
    r=rows[n]; ni=int(n)
    if ni in SEALROWS or ni in TSROWS:
        rowtab.append((ni,'(sealed / trade-secret row, named only)',r['o'][:30],'sealed run only','private pointer','see sealed file','in combine as pointer')); continue
    fs=fams(r['t'])
    rowtab.append((ni,r['t'][:110].replace('|','/'),r['o'][:30].replace('|','/'),'; '.join(f[0] for f in fs[:3]) or 'no direct AM fit','; '.join(sorted({f[2] for f in fs[:3]})) or 'tag combine only',(fs[0][3] if fs else 'no AM effect expected; scored in combine (tags)'),(fs[0][4] if fs else 'combine score only')))
cnt=collections.Counter(x[3].split(';')[0] for x in rowtab)
# ---- inclusion audit: every message ----
STOP=set('that this with have from what they them then there their would could should about just like also into your will been were when which while some more most make made thing things want need know dont does doing done only even much very same other others still okay yeah yes into onto over under where again here because maybe perhaps really think lets please thanks thank good great nice cool well sure right something anything everything everyone someone really cant wont im ive youre its'.split)
corpus=' '.join(t.lower for k,t in zip(IT['ids'],IT['texts']) if not k.startswith('WORDS-'))
fullcorp=open('/workspace/legal/INVENTIONS-MASTER.md').read.lower+' '+corpus
words_ids={k[6:] for k in IT['ids'] if k.startswith('WORDS-')}
msg=[];zero=[];flag=[]
for m in M:
    toks={w for w in re.findall(r"[a-z]{4,}",m['txt'].lower) if w not in STOP}
    if m['id'] in words_ids: cov=1.0; how='WORDS item (verbatim) + master'
    elif not toks: cov=1.0; how='no content tokens'
    else:
        miss=[w for w in toks if w not in fullcorp]; cov=1-len(miss)/len(toks); how='master/combine tokens'
        if cov==0: zero.append((m['id'],m['date'][:30],m['txt'][:80].replace('\n',' '),miss[:5]))
        elif cov<0.8: flag.append((m['id'],round(cov,2),miss[:6]))
    msg.append((m['id'],round(cov,3),how))
json.dump({'rowtab':rowtab,'msg':msg,'zero':zero,'flag':flag},open(OUT+'step4/AUDIT-.json','w'),indent=0)
print(len(M),'messages;',len(zero),'zero;',len(flag),'flagged; rows',len(rowtab)); print(cnt.most_common)
print(zero[:30])

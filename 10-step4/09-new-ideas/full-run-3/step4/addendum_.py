import json,re,csv,subprocess,os,markdown
os.chdir('/workspace/legal/09-new-ideas/full-run-')
REG=json.load(open('../STEP4-SIM-LIBRARY/REGISTRY.json')); RB={e['id']:e for e in REG['sims']}
NEED={'heat balance':'U·A and ΔT for this item','heat-to-work <= Carnot':'hot/cold temperatures','mass / flow balance':'flow efficiencies','capture vs clog':'capture and clog rates','space only':'emissivity/absorptivity, area','property screen':'material properties','energy budget':'stage efficiencies','store round-trip':'round-trip efficiency','detection probability':'signal-to-noise','averaging gain':'number of repeats','load / stress':'load, area, material','optical loss chain':'element count, reflectance','bounce geometry':'bounce count, loss per bounce','layered escape':'number of layers, catch per layer','red-team':'attacker adaptation','throughput / latency':'utilization','memory-bandwidth roofline':'arithmetic intensity, peak, bandwidth','flow / queue':'load','thickness scaling':'thickness, conductivity','field forces':'field strength','charge/ion transport':'conductivity, field','power = drag x speed':'Cd, area, speed','process rate and yield':'yield'}
rows=[]
for l in open('Q20-TABLE--V4.md'):
    m=re.match(r'^\| #(\d+) \|',l)
    if m and 'generic public pointer' in l.split('|')[3]:
        c=l.split('|'); n=int(m.group(1)); mm=re.search(r'\((sim_item_INV\S+)\)',c[3]); sid=mm.group(1) if mm else ''
        f=RB.get(sid,{}).get('function',''); ks=[k for k in NEED if k in f]
        rows.append([n,c[2].strip[:90],sid,'; '.join(ks),'; '.join(NEED[k] for k in ks),'the words for this row give none of these quantities (deep search of row text and its logged t-ids found only "100%"/"99%" goal/attribution words in 6 rows, not inputs); left generic, not invented'])
with open('GAPS-GENERIC-249-.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['row','item','generic sim','public kernels','inputs needed (the or measured)','why not item-specific']); w.writerows(rows)
print('gaps rows',len(rows))
d=json.load(open('REMAINING-SIMS-.json')); S=d['sims']
def t(k): v=S[k]; return f"| {k} | {v['closure']} | {v['worst']} / {v['mid']} / {v['best']} | {v['verdict'][:150].replace('|','/')} |"
md=open('step4/addendum__template.md').read.format(T1=t('sim_q392_hull_sphere_capsule_'),T2=t('sim_q394_wave_making_at_200m_'),T3=t('sim_q392_kg_ceiling_walnut_'),RN=d['registry_n'],RE=d['registry_executed_true'],NG=len(rows))
open('ADDENDUM-.md','w').write(md)
css='body{font-family:"Times New Roman",serif;font-size:10pt;margin:14mm}table{border-collapse:collapse;font-size:7.5pt;width:100%}td,th{border:1px solid #777;padding:2px 3px}'
open('scratch/ADDENDUM-.html','w').write('<html><meta charset="utf-8"><style>'+css+'</style><body>'+markdown.markdown(md,extensions=['tables'])+'</body></html>')
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--print-to-pdf=ADDENDUM-.pdf','scratch/ADDENDUM-.html'],capture_output=True,timeout=120)
for f in ('ADDENDUM-.md','ADDENDUM-.pdf','GAPS-GENERIC-249-.csv','Q20-TABLE--V4.md','Q20-TABLE--V4.pdf','REMAINING-SIMS-.json'): os.chmod(f,0o600)

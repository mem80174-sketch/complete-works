
import re, subprocess, json, os, glob
O='/workspace/legal/09-new-ideas/STANDALONE-CATCHUP-PARTS-ASSEMBLY-FIRMWARE-2026-12-12'
W='/workspace/legal/09-new-ideas/STANDALONE-CATCHUP-WORK-2026-12-12'
res={}
def txt(p): return subprocess.run(['pdftotext','-layout',p,'-'],capture_output=True).stdout.decode('utf-8','replace')
docs={'SPEC.md':open(O+'/STANDALONE-CATCHUP-SPEC.md',encoding='utf-8',errors='replace').read(),
      'SPEC.pdf':txt(O+'/STANDALONE-CATCHUP-SPEC.pdf'),'DRAWINGS.pdf':txt(O+'/STANDALONE-CATCHUP-DRAWINGS.pdf')}
SENS=['syldrun','holdgate','nuclear','itar','uranium','plutonium','thorium','transmut','crystal','capsule','bible','light-being','1985','july 18']
EXTRA=r'christmas|christ\b|weapon|military|missile|reactor|radioact|isotope|fission|fusion|proton|neutron|secret|vault|top-tier|aunt|father|birthday|words master|project-all-words'
BAN=r'\bok\b|cleared|file-ready|covered|nothing is missing|at the ceiling'
for k,t in docs.items():
    r={}
    r['non_ascii']=sum(1 for ch in t if ord(ch)>127 and ch!='\x0c')
    r['em_dash']=t.count('\u2014'); r['en_dash']=t.count('\u2013')
    r['banned']=re.findall(BAN,t,re.I)
    r['sensitive_substring']={s:len(re.findall(re.escape(s),t,re.I)) for s in SENS if re.search(re.escape(s),t,re.I)}
    r['sensitive_wordboundary_itar']=len(re.findall(r'\bitar\b',t,re.I))
    r['extra_sensitive']=sorted(set(m.lower() for m in re.findall(EXTRA,t,re.I)))
    r['claims_heading']=re.findall(r'(?im)^\s*(claims?|what is claimed.*|i claim.*|we claim.*)\s*$',t)
    r['word_claim']=len(re.findall(r'\bclaim',t,re.I))
    r['app_numbers']=re.findall(r'\b6\d/\d{3},\d{3}\b',t)
    r['phone']=re.findall(r'\(?\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b',t)
    r['street']=re.findall(r'\b\d{2,6}\s+[A-Z][a-z]+\s+(Street|St|Avenue|Ave|Road|Rd|Drive|Dr|Lane|Ln|Court|Ct|Way|Blvd)\b',t)
    r['standalone_notice']=('Related applications: None (standalone)' in re.sub(r'\s+',' ',t))
    res[k]=r
# fidelity: every packet BOM row and assembly step present verbatim (after ASCII mapping) in MD
P=json.load(open(W+'/parsed.json'))
md=docs['SPEC.md']
miss=[]
for p in P['packets']:
    for row in p['bom']:
        for cell in row:
            if cell not in md: miss.append((p['fam'],cell))
    for s in p['steps']:
        if s not in md: miss.append((p['fam'],s[:60]))
res['packet_fidelity_missing']=miss
# numbers in packet BOM originals vs MD
nums_src=set()
for f in glob.glob('/workspace/legal/09-new-ideas/PHASE2-PUBLIC-REBUILD-DEC11/packets/*.md'):
    t=open(f).read(); sec=re.search(r'## 5\. Parts List.*?## 7\.',t,re.S).group(0)
    nums_src|=set(re.findall(r'\d+\.\d+',sec))
res['packet_bom_numbers_missing']=sorted(n for n in nums_src if n not in md)
# drawings numerals present in spec text
dn=set(re.findall(r'\b([1-5][0-2]\d)\b',docs['DRAWINGS.pdf']))
res['drawing_numerals_not_in_spec']=sorted(n for n in dn if not re.search(r'\b'+n+r'\b',md))
need=[str(x) for r0 in (100,200,300,400,500) for x in range(r0,r0+29 if r0==100 else r0+25 if r0==200 else r0+21,2)]
res['spec_fig_numerals_not_in_drawings']=sorted(n for n in need if n not in dn)
# pages, sizes, perms
for f in ['STANDALONE-CATCHUP-SPEC.pdf','STANDALONE-CATCHUP-DRAWINGS.pdf']:
    info=subprocess.run(['pdfinfo',O+'/'+f],capture_output=True,text=True).stdout
    fonts=subprocess.run(['pdffonts',O+'/'+f],capture_output=True,text=True).stdout.splitlines()[2:]
    res[f]={'pages':re.search(r'Pages:\s+(\d+)',info).group(1),'size':re.search(r'Page size:\s+(.*)',info).group(1),'bytes':os.path.getsize(O+'/'+f),
            'fonts_all_embedded':all(' yes ' in l for l in fonts),'fonts':[l.split()[0] for l in fonts]}
print(json.dumps(res,indent=1))

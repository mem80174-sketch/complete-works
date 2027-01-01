
import re, subprocess, sys, json
sys.path.insert(0,'/workspace/legal/MYSTERIUM-4MOD-001-four-mode-kv-pool-2026-12-17/work')
from parts import PARTS
H='/workspace/legal/MYSTERIUM-4MOD-001-four-mode-kv-pool-2026-12-17'
SPEC=H+'/MYSTERIUM-4MOD-001_Provisional_Specification.pdf'; DRW=H+'/MYSTERIUM-4MOD-001_Provisional_Drawings.pdf'
def pt(p): return subprocess.run(['pdftotext','-layout',p,'-'],capture_output=True,text=True).stdout
T=set(r[0] for r in PARTS)
prose=open(H+'/work/prose.txt').read
UNIT=r'(?:mm2|mm|m3|m2|W\b|kW|TB|PB|GB|ns|nm|um|%|\[|units?\b|stacks?\b|tokens?\b|hosts?\b|times\b|PF)'
tok=re.compile(r'(?<![\w.,/\-])(?<!/\s)(\d{3})(?!\w|[.,]\d|/|\s/|\s*'+UNIT+')')
S=set(tok.findall(prose))
drw=pt(DRW); D=set(re.findall(r'(?<![\w.\-])(\d{3})(?![\w.])',drw))
spec=pt(SPEC); specnums=set(re.findall(r'(?<![\w.,])(\d{3})(?![\w.,])',spec))
res={'table':len(T),'spec_text':len(S),'drawings':len(D),
 'spec_not_in_table':sorted(S-T),'spec_not_in_drawings':sorted(S-D),
 'table_not_in_spec':sorted(T-S),'table_not_in_drawings':sorted(T-D),
 'drawings_not_in_table':sorted(D-T),'drawings_not_in_spec':sorted(D-S),
 'table_not_in_spec_pdf':sorted(T-specnums)}
# figures
figs_spec=set(re.findall(r'FIG\. (\d+)',spec)); figs_drw=set(re.findall(r'FIG\. (\d+)',drw))
res['figs_spec']=sorted(figs_spec,key=int); res['figs_drw']=sorted(figs_drw,key=int); res['fig_mismatch']=sorted(figs_spec^figs_drw)
res['PASS']=all(not res[k] for k in ['spec_not_in_table','spec_not_in_drawings','table_not_in_spec','table_not_in_drawings','drawings_not_in_table','drawings_not_in_spec','table_not_in_spec_pdf','fig_mismatch'])
# text scans
both=spec+'\n'+drw
SEALED={'sealed_project':r'syldrun|switch-?off\b|holdgate|hold-gate','sealed_housing':r'capsule','sealed_use':r'projectile|\bstun\b|\bstunn?(ing|er|s)?\b|warhead|weapon',
 'blast_nuclear':r'\bblast\b|fallout|nuclear|\bfission|\bfusion\b|transmut|neutron|proton','framing':r'light[- ]?beings?|\bbible\b|lesser[- ]reality|\bangel',
 'vaulted':r'JX-PPA-052|two-note trumpet|trumpet|#325|#326|row 325|row 326|hunger model|solvency','extra':r'heliomesh|TS-MC1|making cascade|owner-only stop|owner stop'}
PERSONAL={'phone':r'(?<!\d)\(?\d{3}\)?[-. ]\d{3}[-.]\d{4}(?!\d)','street':r'sotelo|\b\d{3,6}\s+[A-Z][a-z]+\s+(Drive|Dr\.|Street|St\.|Avenue|Ave\.|Road|Rd\.|Lane|Ln\.|Court|Ct\.|Boulevard|Blvd\.?)\b','birth':r'1985|july\s+18|07/18|7/18/','email_handle':r'[REDACTED]|stoniestglobe|@gmail\.com'}
INTERNAL={'turn_tags':r'\bt\d{3,5}[us]\b','pick':r'PICK\d|\bH-\d|JX-PPA|PPA-\d|PPA-FS|PN-\d|MYSTERIUM-(?!4MOD-001)','words':r'the words|re-checked|source to be','folders':r'/workspace|\.py\b|\.md\b|\.json\b'}
BRANDS=r'supermicro|marvell|celestial|micron|kioxia|nvidia|\bamd\b|intel\b|samsung|\bcxl\b|pcie|nvme|ddr\d|\bu\.2\b|e3\.s|e1\.s|e3\.l|hbm|\busb\b|hdmi|wi-?fi|bluetooth|ethernet|sony|microsoft|nintendo|cuda|hyperid|\bgem\b|superunit|crystal hyperlink'
BANNED=r'\bok\b|\bokay\b|cleared|file-ready|covered|nothing is missing|at the ceiling'
CLAIM=r'claim'
scans={}
for name,pats in (('sealed',SEALED),('personal',PERSONAL),('internal',INTERNAL)):
    for k,p in pats.items: scans[name+':'+k]=len(re.findall(p,both,0 if (name=='internal' or k=='street') else re.I))
scans['brands']=len(re.findall(BRANDS,both,re.I)); scans['banned_words']=len(re.findall(BANNED,both,re.I)); scans['claim_words']=len(re.findall(CLAIM,both,re.I))
docxtxt=subprocess.run(['python3','-c','import docx;d=docx.Document("'+H+'/MYSTERIUM-4MOD-001_Provisional_Specification.docx");print("\\n".join(p.text for p in d.paragraphs));[print(c.text) for t in d.tables for r in t.rows for c in r.cells]'],capture_output=True,text=True).stdout
scans['non_ascii_docx']=sum(1 for ch in docxtxt if ord(ch)>127)
scans['dashes_pdf']=len(re.findall('[\u2012\u2013\u2014\u2015\u2212]',both))
res['scans']=scans
res['scan_hits']={k:v for k,v in scans.items if v}
# show context for hits
ctx=[]
for p in [BRANDS,BANNED,CLAIM]+list(SEALED.values)+list(INTERNAL.values)+list(PERSONAL.values):
    for m in re.finditer(p,both,re.I):
        ctx.append(both[max(0,m.start-40):m.end+40].replace('\n',' '))
res['hit_context']=ctx[:20]
print(json.dumps(res,indent=1))
json.dump(res,open(H+'/work/verify-result.json','w'),indent=1)

import json,re,sys,subprocess,markdown,html
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick4-/scratch')
from crosscheck import sec20, APP
import addendum_rows as AR
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D='/workspace/legal/09-new-ideas/run-pick4-/'
cc=json.load(open(D+'scratch/crosscheck-data.json')); ocr=json.load(open(D+'scratch/ocr-fs-summary.json'))
st=json.load(open(D+'scratch/ppa20c-stats.json'))['stats']
def esc(s): return html.escape(str(s)).replace('|','/')
sec={}
for f,fn in (('PPA-20A','spec20A.txt'),('PPA-20B','spec20B.txt')):
    for app,v in sec20(D+'scratch/'+fn,None).items(): sec[app]=(f,v['text'])
def steps(txt):
    n=len(re.findall(r'\bS\d+:',txt))
    if n: return n
    m=re.search(r'(Assembly order|Making and assembly|Assembly)[^\[]{0,1800}',txt)
    if not m: return 0
    p=m.group(0); n=len(re.findall(r'\(\d+\)',p))
    return n if n else p.count(';')+1
names=list(cc)
md=[];a=md.append
a("# PPA-20 TEMPLATE-FIX ADDENDUM (): numeral cross-check for all 18 filings, thin-list fill for FS-B to FS-G, assembly drawing lists\n")
a("**DRAFT FOR the REVIEW. Content only. The PPA-20A and PPA-20B draft files were NOT edited (they are protected); this addendum sits beside them. Nothing filed, sent or paid. PPA-21 stays HELD.**\n")
a("Date: Saturday, Nov 28, 2026, America/Los_Angeles. Run , PICK--2 (\"2 yes please\").\n")
a("## 1. Correction to an earlier note\n")
a("The  gap note said the FS-A to FS-G filed drawings carry almost no numerals. That came from reading the PDF text layer. Those seven drawing PDFs are raster images (no text layer). Reading them with OCR shows they DO carry reference numerals, and the PPA-20B numerals (840 to 976) do appear in them. What is true: the filed SPEC TEXT of FS-A to FS-G contains (almost) no reference numerals, so the numerals exist in the drawings only. OCR can misread digits; every OCR-derived number below is flagged and should be checked visually before anyone relies on it.\n")
a("## 2. Drawing list and reference-numeral cross-check, all 18 filed\n")
a("Method: drawings PDFs read with pdftotext (PPA-1 to 6, 14 to 18) or OCR (FS-A to FS-G); numerals of 10 or more; spec numerals from the filed spec text (small numbers may be quantities); PPA-20A/20B rows compared with the filed drawings. 'Parts list', 'ordered assembly' and 'assembly drawing' mean present in the FILED text/drawings.\n")
a("| Filing | Application | Sheets | FIGs drawn | FIGs in spec | Drawing numerals | Spec numerals | In both | Drawing only | Spec only | Parts list | Ordered assembly | Assembly drawing | Covered by | PPA-20 rows (found in drawings) |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for n in names:
    c=cc[n]
    cov=c.get('p20_doc') or ('PPA-20C draft' if n in st else '-')
    ar=('%d (%d)'%(c['p20_rows'],c['p20_in_drawing'])) if 'p20_rows' in c else ('%d (rows of 20C)'%st[n]['rows'] if n in st else '-')
    asm='none'; oa=('flow chart FIG. '+','.join(c['assembly_figs_in_filed'])+' (making method)') if c['assembly_figs_in_filed'] else 'no'
    a('| %s | %s | %d | %d | %d | %d | %d | %d | %d | %d | no | %s | %s | %s | %s |'%(n,c['app'],c['sheets'],len(c['figs_drawn']),len(c['figs_in_spec']),c['n_dr_nums'],c['n_spec_nums'],c['n_both'],len(c['dr_only']),len(c['spec_only']),oa,asm,cov,ar))
a('\n![numerals per filing](xcheck-chart.png)\n')
a("Reading the table: 0 of 18 filed have a parts list or an assembly drawing. Three (PPA-2 FIG. 3, PPA-3 FIG. 5, PPA-17 FIG. 59) have a making-method flow chart in the filed text (steps S1 to S7, or an eleven-step method for the unified cell), which is a process order but not a parts assembly order; the other 15 have no ordered assembly. PPA-1 to 6 and PPA-14, 16, 17, 18 have numerals in both text and drawings. PPA-15 has numerals only in its 34 drawing sheets. FS-A to FS-G have numerals only in their drawings (OCR). The FIG count columns differ for FS-A and FS-F because their specs describe figures by range (for example FIG. 1 to 56) and their drawing PDFs reuse sheets of FS-A.\n")
a("## 3. PPA-20A / 20B rows that are NOT found as numerals in the filed drawings\n")
a("These are rows in the PPA-20A or 20B tables whose numeral was not found in that filing's drawings. For 20A rows several are quantities read as numerals (for example 100 in '100 kWh'); the rest are real part numerals missing from the drawings. Counsel list, to be checked by eye.\n")
a('| Filing | PPA-20 doc | Rows | Found in drawings | Not found (check) |\n|---|---|---|---|---|')
for n in names:
    c=cc[n]
    if 'p20_rows' in c: a('| %s | %s | %d | %d | %s |'%(n,c['p20_doc'],c['p20_rows'],c['p20_in_drawing'],', '.join(c['p20_not_in_drawing']) or 'none'))
fa=set(ocr['PPA-FS-A']['nums']); a("\nPPA-20B section 6 cross-references to FS-A numerals ('038: 306', '038: 126', '038: 304'): found in the FS-A drawings by OCR: %s.\n"%', '.join(x for x in ('306','126','304') if x in fa))
a("## 4. Drawing-only and spec-only numerals for the five newest filings\n")
for n in ('PPA-14','PPA-15','PPA-16','PPA-17','PPA-18'):
    c=cc[n]; a('- **%s**: drawing-only %d (%s); spec-only %d (%s).'%(n,len(c['dr_only']),(', '.join(c['dr_only'][:30])+(' ...' if len(c['dr_only'])>30 else '')) if n!='PPA-15' else 'all 198; spec has no numerals',len(c['spec_only']),', '.join(c['spec_only'][:30]) or 'none'))
a("\n## 5. Thin-list fill: new numbered rows for FS-B to FS-G\n")
a("PPA-20B listed several parts only as 'Further parts, unnumbered' and gave FS-F (control layer, section 6) only 9 rows. Below, each of those unnumbered parts and each filed FS-F claim element gets its own row with a NEW numeral (1101 to 1157). These new numerals are NOT in the filed drawings; they exist only in this addendum (nothing about the filed drawings changes). Format: Ref. / Part / Where it goes / What it does / Made of / Source.\n")
a('| Ref. | Filing | Part | Where it goes | What it does | Made of / kind | Source |\n|---|---|---|---|---|---|---|')
num=1101; added={}
for r in AR.ROWS:
    a('| %d | %s | %s | %s | %s | %s | %s |'%(num,esc(r[0]),esc(r[1]),esc(r[2]),esc(r[3]),esc(r[4]),esc(r[5]))); added[r[0]]=added.get(r[0],0)+1; num+=1
a('\nRows added per filing: '+'; '.join('%s %d'%(k,v) for k,v in added.items())+'. Total %d.\n'%len(AR.ROWS))
a("Assembly order for the new FS-F rows: connect the state inputs and the command outputs of control layer 906 one part at a time (as 20B section 6 already says), add the value-to-path table and the sequencer, then the remainder cap and physical-limit guard, then the optional commanded parts (shifter, shunt, regulator, preemption stage, register stage, converter control). Utilization is raised toward, and not above, a physical limit.\n")
a("## 6. Assembly drawing lists for the 13 sections already in PPA-20A / 20B\n")
a("None of the 13 filings has an assembly drawing. Proposed new drawings per section (all to be drawn; nothing exists yet): A-1 assembled view with numerals, A-2 exploded or sub-assembly view, A-3 assembly sequence chart, A-4 interconnection map.\n")
a('| Filing | In | Assembly steps found in the section (heuristic) | Existing FIGs that show parts | Proposed new assembly drawings |\n|---|---|---|---|---|')
tot=0
for n in names:
    c=cc[n]
    if c.get('p20_doc'):
        app=c['app']; stp=steps(sec[app][1]); tot+=4
        a('| %s | %s | %d | %d | A-1, A-2, A-3, A-4 |'%(n,c['p20_doc'],stp,len(c['figs_drawn'])))
a('\nTotal new assembly drawings proposed for the 13: %d. For PPA-14 to 18 see PPA-20C (%d more).\n'%(tot,sum(v['drawings'] for v in st.values())))
a("## 7. What to fix before the non-provisional filings (suggestions only)\n")
for s in ["Add reference numerals to the spec text of FS-A to FS-G (and PPA-15) so the text and drawings use the same numerals.",
          "Add a parts list, ordered assembly steps and assembly drawings to all 18 (PPA-20, 20B and 20C drafts hold the content).",
          "Check the PPA-20A and PPA-20B rows listed in section 3 against the drawings by eye; add any real part numeral that is missing from a drawing.",
          "Re-check OCR-derived numerals for FS-A to FS-G visually (digit misreads possible).",
          "Nothing here changes a filed application; any change to filed text is for counsel."]: a('- '+s)
txt='\n'.join(md)
open(D+'ppa-20c/PPA-20-TEMPLATE-FIX-ADDENDUM-.md','w').write(txt)
# chart
fig,ax=plt.subplots(figsize=(10,3.6)); x=range(len(names))
ax.bar([i-0.27 for i in x],[cc[n]['n_dr_nums'] for n in names],0.27,label='drawing numerals'); ax.bar(x,[cc[n]['n_spec_nums'] for n in names],0.27,label='spec-text numerals'); ax.bar([i+0.27 for i in x],[cc[n]['n_both'] for n in names],0.27,label='in both')
ax.set_xticks(list(x)); ax.set_xticklabels([n.replace('PPA-','') for n in names],rotation=0,fontsize=8); ax.legend(fontsize=8); ax.set_title('Reference numerals per filed application (FS-x rows use OCR of raster drawings)',fontsize=9)
plt.savefig(D+'ppa-20c/xcheck-chart.png',dpi=130,bbox_inches='tight'); plt.close()
CSS="body{font-family:Arimo,Arial,sans-serif;font-size:10px;line-height:1.33;margin:16px}table{border-collapse:collapse;width:100%;margin:6px 0}td,th{border:1px solid #888;padding:3px 4px;vertical-align:top;font-size:7.6px;word-break:break-word}th{background:#e8e8e8}td:first-child{white-space:nowrap}h1{font-size:15px}h2{font-size:12.5px}img{max-width:100%}"
h=D+'ppa-20c/PPA-20-TEMPLATE-FIX-ADDENDUM-.html'
open(h,'w').write("<html><head><meta charset='utf-8'><style>"+CSS+"</style></head><body>"+markdown.markdown(txt,extensions=['tables'])+"</body></html>")
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--print-to-pdf='+D+'ppa-20c/PPA-20-TEMPLATE-FIX-ADDENDUM-.pdf','file://'+h],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=180)
json.dump({'added':added,'n_added':len(AR.ROWS),'n_new_assembly_13':tot},open(D+'scratch/addendum-stats.json','w'))
print(added,tot)

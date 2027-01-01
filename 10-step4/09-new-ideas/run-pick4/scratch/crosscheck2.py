import json,re,sys
sys.path.insert(0,'.')
from crosscheck import *
raw=json.load(open('crosscheck-raw.json')); ocr=json.load(open('ocr-fs-summary.json'))
s20={}
for f,fn in (('20A','spec20A.txt'),('20B','spec20B.txt')):
    s20.update({app:dict(v,doc='PPA-'+f) for app,v in sec20(fn,None).items()})
def figdescs(n):
    t=spec_text(n); body,_=spec_split(t)
    i=body.lower().find('brief description'); seg=body[i:i+25000] if i>=0 else body
    return {m.group(1):m.group(2)[:200] for m in re.finditer(r'FIG\.? ?(\d+)\s+(?:shows|—|-|is|are|illustrates|depicts|:)\s*(.{0,200})',seg)}
out={}
for n in PDF:
    r=raw[n]; app=APP[n]
    if n in ocr:
        drn={k:v for k,v in ocr[n]['nums'].items()}; figd=sorted({f for f in ocr[n]['page_fig'] if f},key=int); pages=ocr[n]['pages']; src='OCR of raster sheets (rapidocr), verify visually'
    else:
        drn=r['dr_nums']; figd=r['fig_drawn']; pages=r['pages']; src='text layer of drawings PDF'
    sp=set(r['spec_nums']); dn=set(drn)
    fd=figdescs(n)
    asm=[f for f,t in fd.items() if re.search(r'assembl|exploded|build order|construct|manufactur|making|step-by-step',t,re.I)]
    row={'filing':n,'app':app,'sheets':pages,'num_source':src,'figs_drawn':figd,'figs_in_spec':r['fig_spec'],
         'figs_spec_not_drawn':sorted(set(r['fig_spec'])-set(figd),key=int),'figs_drawn_not_spec':sorted(set(figd)-set(r['fig_spec']),key=int),
         'n_dr_nums':len(dn),'n_spec_nums':len(sp),'n_both':len(dn&sp),'dr_only':sorted(dn-sp,key=int),'spec_only':sorted(sp-dn,key=int),
         'assembly_figs_in_filed':asm,'parts_list':False,'ordered_assembly':False,'making_method_flowchart':bool(asm)}
    if app in s20:
        rows=s20[app]['rows']; refs=s20[app]['refs']
        row['p20_doc']=s20[app]['doc']; row['p20_rows']=len(rows)
        row['p20_in_drawing']=len(rows&dn); row['p20_in_spec']=len(rows&sp)
        miss=sorted(rows-dn,key=int); row['p20_not_in_drawing']=miss
        row['p20_in_neither']=sorted(rows-dn-sp,key=int)
        row['p20_xref']=refs
    out[n]=row
    print(n,sheets:=pages,'drN',len(dn),'spN',len(sp),'both',len(dn&sp),('| p20 rows %d inDr %d inSpec %d notDr %d'%(row['p20_rows'],row['p20_in_drawing'],row['p20_in_spec'],len(row['p20_not_in_drawing'])) if 'p20_rows' in row else ''), 'asmFigs',asm)
json.dump(out,open('crosscheck-data.json','w'),indent=1)

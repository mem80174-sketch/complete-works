
import docx, subprocess, os, sys
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
sys.path.insert(0,'/workspace/legal/MYSTERIUM-4MOD-001-four-mode-kv-pool-2026-12-17/work')
from spec_text import S, TITLE, DOCKET, H
from parts import PARTS
TABLES={
'T1':('TABLE 1. Whole units per scale in the model, worst / middle / best [DERIVED]',['Scale','Worst','Middle','Best'],
 [['2U slice 220','41','69','141'],['4U chassis 222','82','138','282'],['42U cabinet 224','866','1459','2963'],['40 ft enclosure 200','39623','82323','135329']]),
'T2':('TABLE 2. Mode B if all units ran: power at 3600 W per unit [MODELED] and compute at 40.23 PF per unit, middle case [MODELED]; all products [DERIVED]',['Scale case','Units by volume','Power, kW','Compute, PF','Units by power budget'],
 [['2U worst','41','147.6','1649.43','1'],['2U middle','69','248.4','2775.87','1'],['2U best','141','507.6','5672.43','1'],
  ['4U worst','82','295.2','3298.86','3'],['4U middle','138','496.8','5551.74','3'],['4U best','282','1015.2','11344.86','3'],
  ['42U worst','866','3117.6','34839.18','36'],['42U middle','1459','5252.4','58695.57','36'],['42U best','2963','10666.8','119201.49','36'],
  ['40 ft worst','39623','142642.8','1594033.29','550'],['40 ft middle','82323','296362.8','3311854.29','586'],['40 ft best','135329','487184.4','5444285.67','660']]),
'T3':('TABLE 3. Mode C examples; splits storage / compute [ASSUMED]; optical storage at 25% fill [ASSUMED]; other values [DERIVED]',['Scale case','Split','Storage units','Compute units','Optical storage, PB','Compute, kW','Compute, PF'],
 [['2U worst','50/50','20','21','4.1268366988220673554104264709107445902548998936378','75.6','844.83'],
  ['2U middle','50/50','34','35','7.0156223879975145041977250005482658034333298191842','126.0','1408.05'],
  ['2U middle','70/30','48','21','9.9044080771729616529850235301857870166117597447308','75.6','844.83'],
  ['42U middle','70/30','1021','438','210.67501347486653849370227133999351133251263957021','1576.8','17620.74'],
  ['42U middle','30/70','437','1022','90.171381869262171715717818389399769297069562675985','3679.2','41115.06'],
  ['42U best','50/50','1481','1482','305.59225754777408766814208017094063690837533712388','5335.2','59620.86'],
  ['40 ft middle','50/50','41161','41162','8493.2362680107557208024281984578579039740967261012','148183.2','1655947.26'],
  ['40 ft best','50/50','67664','67665','13961.913919454818276824554836385231097750377320156','243594.0','2722162.95']]),
'T4':('TABLE 4. Mode D pool capacity; one 198 GB stack per unit [ASSUMED count, MODELED stack]; 25% stack fill [ASSUMED]; baseline is a 32 TB 2U appliance per 2U of height [PUBLISHED]; other values [DERIVED]',['Scale case','Pool units','One stack, TB','Times baseline','25% fill, TB','Times baseline','Baseline, TB'],
 [['2U worst','41','8.118','0.2536875','8157.996','254.937375','32'],['2U middle','69','13.662','0.4269375','13729.32','429.04125','32'],['2U best','141','27.918','0.8724375','28055.61','876.7378125','32'],
  ['4U worst','82','16.236','0.2536875','16315.992','254.937375','64'],['4U middle','138','27.324','0.4269375','27458.838','429.04434375','64'],['4U best','282','55.836','0.8724375','56111.418','876.74090625','64'],
  ['42U worst','866','171.468','0.25516071428571428571428571428571428571428571428571','172314.054','256.41972321428571428571428571428571428571428571429','672'],
  ['42U middle','1459','288.882','0.42988392857142857142857142857142857142857142857143','290307.6','432.00535714285714285714285714285714285714285714286','672'],
  ['42U best','2963','586.674','0.87302678571428571428571428571428571428571428571429','589569.156','877.33505357142857142857142857142857142857142857143','672'],
  ['40 ft worst','39623','7845.354','0.77830892857142857142857142857142857142857142857143','7884070.92','782.14989285714285714285714285714285714285714285714','10080'],
  ['40 ft middle','82323','16299.954','1.5159927455357142857142857142857142857142857142857','16380394.668','1523.4742064732142857142857142857142857142857142857','10752'],
  ['40 ft best','135329','26795.142','2.2152068452380952380952380952380952380952380952381','26927376.894','2226.1389627976190476190476190476190476190476190476','12096']]),
}
d=docx.Document()
sec=d.sections[0]; sec.left_margin=sec.right_margin=sec.top_margin=sec.bottom_margin=Inches(1)
stl=d.styles['Normal']; stl.font.name='Times New Roman'; stl.font.size=Pt(12)
stl.paragraph_format.line_spacing=1.5; stl.paragraph_format.space_after=Pt(6)
def para(t,bold=False,center=False,size=None):
    p=d.add_paragraph(); rn=p.add_run(t); rn.bold=bold
    if size: rn.font.size=Pt(size)
    import re as _re
    p.alignment=WD_ALIGN_PARAGRAPH.CENTER if center else (WD_ALIGN_PARAGRAPH.LEFT if _re.search(r'[\d.]{20,}',t) else WD_ALIGN_PARAGRAPH.JUSTIFY)
    return p
def table(cap,hdr,rows,widths=None,fs=8):
    p=para(cap,True,False,10)
    t=d.add_table(rows=1,cols=len(hdr)); t.style='Table Grid'
    for i,h in enumerate(hdr):
        c=t.rows[0].cells[i]; c.text=''; rr=c.paragraphs[0].add_run(h); rr.bold=True
    for row in rows:
        cs=t.add_row().cells
        for i,v in enumerate(row): cs[i].text=v
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                p.paragraph_format.line_spacing=1.0; p.paragraph_format.space_after=Pt(1); p.alignment=WD_ALIGN_PARAGRAPH.LEFT
                for rr in p.runs: rr.font.size=Pt(fs)
    if widths:
        for row in t.rows:
            for i,wd in enumerate(widths): row.cells[i].width=Inches(wd)
    d.add_paragraph()
para(TITLE,True,True,13); para('UNITED STATES PROVISIONAL PATENT APPLICATION',False,True); para('',False,True); para('Attorney Docket Number: '+DOCKET,False,True); para('Entity status: Micro Entity',False,True)
n=0; PROSE=[]
for k,t in S:
    if k=='T':
        if t=='BILL': table('TABLE 5. Reference numerals and parts',['Ref.','Part','Function','Material / generic type','Quantity / placement'],[list(r) for r in PARTS],[0.45,1.15,1.9,1.7,1.3],9)
        else:
            cap,hdr,rows=TABLES[t]; table(cap,hdr,rows,None,9)
    elif k=='H': para(t,True)
    else:
        n+=1; tt=t.replace('[N]','[%04d]'%n,1); para(tt); PROSE.append(tt)
hp=sec.header.paragraphs[0]; hp.text='Attorney Docket No. '+DOCKET+'    Provisional Application    '; hp.alignment=WD_ALIGN_PARAGRAPH.CENTER; hp.runs[0].font.size=Pt(9)
fp=sec.footer.paragraphs[0]; fp.text=DOCKET; fp.alignment=WD_ALIGN_PARAGRAPH.CENTER; fp.runs[0].font.size=Pt(9)
out=H+'/'+DOCKET+'_Provisional_Specification.docx'; d.save(out)
open(H+'/work/prose.txt','w').write('\n'.join([t for k,t in S if k=='H']+PROSE))
subprocess.run(['libreoffice','--headless','--convert-to','pdf','--outdir',H+'/work',out],capture_output=True)
os.replace(H+'/work/'+DOCKET+'_Provisional_Specification.pdf',H+'/'+DOCKET+'_Provisional_Specification.pdf')
print('paras',n)

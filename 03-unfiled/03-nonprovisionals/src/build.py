import os, re, json, sys, glob, subprocess
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_BREAK, WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
ROOT='/workspace/legal/03-nonprovisionals'
# project chose to skip provisionals and file original nonprovisionals.
# Do not insert a 35 U.S.C. 119(e) benefit claim unless a provisional has actually been filed.
def load(i):
    g={}; exec(open(f'{ROOT}/src/np{i}.py').read(),g); return g['D']
def claim_text(c):
    num,dep,txt=c; return f"{num}. "+txt
def sections(D, provisional=False):
    """returns list of (heading, [paragraph strings])"""
    S=[]
    if not provisional:
        S.append(("CROSS-REFERENCE TO RELATED APPLICATIONS",["This application does not claim the benefit of any prior-filed provisional or other application."]))
    S.append(("STATEMENT REGARDING FEDERALLY SPONSORED RESEARCH OR DEVELOPMENT",["Not applicable."]))
    S.append(("TECHNICAL FIELD",[D['field']]))
    S.append(("BACKGROUND",D['background']))
    S.append(("SUMMARY",D['summary']))
    S.append(("BRIEF DESCRIPTION OF THE DRAWINGS",[f"{f} {d}" for f,d in D['figs']]))
    dd=[]
    for h,ps in D['detailed']:
        dd.append(("__sub__",h)); dd+=ps
    S.append(("DETAILED DESCRIPTION",dd))
    return S
def build_docx(D, path, provisional=False):
    doc=Document()
    st=doc.styles['Normal']; st.font.name='Times New Roman'; st.font.size=Pt(12)
    st.element.rPr.rFonts.set(qn('w:eastAsia'),'Times New Roman')
    st.paragraph_format.line_spacing=1.5; st.paragraph_format.space_after=Pt(6)
    for s in doc.sections:
        s.top_margin=Inches(1); s.bottom_margin=Inches(1); s.left_margin=Inches(1); s.right_margin=Inches(1)
    # page numbers footer
    fp=doc.sections[0].footer.paragraphs[0]; fp.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=fp.add_run(); 
    for tag,txt in (('begin',None),(None,'PAGE'),('end',None)):
        if tag:
            e=r._r.makeelement(qn('w:fldChar'),{qn('w:fldCharType'):tag}); r._r.append(e)
        else:
            e=r._r.makeelement(qn('w:instrText'),{}); e.text=txt; r._r.append(e)
    def head(t):
        p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; rr=p.add_run(t); rr.bold=True
    if provisional:
        p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.add_run("PROVISIONAL APPLICATION FOR PATENT").bold=True
    head(D['title'])
    n=0
    for h,ps in sections(D,provisional):
        head(h)
        for para in ps:
            if isinstance(para,tuple):
                p=doc.add_paragraph(); p.add_run(para[1]).italic=True; continue
            n+=1; doc.add_paragraph(f"[{n:04d}] {para}")
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    head("CLAIMS")
    doc.add_paragraph("What is claimed is:")
    for c in D['claims']:
        lines=claim_text(c).split("\n")
        p=doc.add_paragraph(lines[0])
        for l in lines[1:]:
            q=doc.add_paragraph(l); q.paragraph_format.left_indent=Inches(0.5)
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    head("ABSTRACT")
    doc.add_paragraph(D['abstract'])
    cp=doc.core_properties; cp.author=''; cp.last_modified_by=''; cp.comments=''; cp.title=''
    doc.save(path)
def build_md(D, provisional=False):
    out=[f"# {D['title']}\n"]
    if provisional: out.insert(0,"**PROVISIONAL APPLICATION FOR PATENT — draft, not filed.** Inventor and applicant: [project TO FILL: full legal name], [project TO FILL: city, state, country]. Docket "+D['ppa_docket']+".\n\n")
    n=0
    for h,ps in sections(D,provisional):
        out.append(f"\n## {h}\n")
        for para in ps:
            if isinstance(para,tuple): out.append(f"\n### {para[1]}\n"); continue
            n+=1; out.append(f"[{n:04d}] {para}\n")
    out.append("\n## CLAIMS\n\nWhat is claimed is:\n")
    for c in D['claims']: out.append(claim_text(c).replace("\n","\n    ")+"\n")
    out.append(f"\n## ABSTRACT\n\n{D['abstract']}\n")
    return "\n".join(out)
def soffice_pdf(docx, outdir):
    subprocess.run(['soffice','--headless','--convert-to','pdf','--outdir',outdir,docx],check=True,capture_output=True)
def drawings_pdf(D, svgs, out_pdf, label):
    pages=[]
    N=len(svgs)
    for i,s in enumerate(svgs):
        pages.append(f'<div class="sheet"><div class="num">{i+1}/{N}</div>{open(s).read()}</div>')
    html=f'''<html><head><meta charset="utf-8"><title>{label}</title><style>@page{{size:8.5in 11in;margin:1in 0.625in 0.4in 1in}}
body{{margin:0}} .sheet{{page-break-after:always;height:9.5in;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative}}
.sheet svg{{width:100%;height:auto}} .num{{position:absolute;top:0;width:100%;text-align:center;font:14pt Arial}}</style></head><body>{"".join(pages)}</body></html>'''
    h=out_pdf.replace('.pdf','.html'); open(h,'w').write(html)
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={out_pdf}',h],check=True,capture_output=True)
    os.remove(h)

#!/usr/bin/env python3
"""Patch CONCEPT-PRISM-OPTICAL-STACK.pdf in place of a full rebuild (usage-saver rule): fix 3 known warnings on pp.94/96/102/104,
append §§23.16-23.20 + figures (rendered with build_pdf.py's own CSS via headless Chrome). Backup: backups/20261116-pre-v3/.
Also applies the same text fixes + appended sections to the .md so a future rebuild matches. project pt473u authorised."""
import os, re, sys, base64, subprocess, shutil
import pymupdf as fitz
PC="/workspace/legal/09-new-ideas/prism-concept"; V3=os.path.dirname(os.path.abspath(__file__))
PDF=f"{PC}/CONCEPT-PRISM-OPTICAL-STACK.pdf"; MD=f"{PC}/CONCEPT-PRISM-OPTICAL-STACK.md"; BK=f"{PC}/backups/20261116-pre-v3"
assert os.path.isfile(f"{BK}/CONCEPT-PRISM-OPTICAL-STACK.pdf") and os.path.isfile(f"{BK}/CONCEPT-PRISM-OPTICAL-STACK.md")
FONT="/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"; COL=(0x11/255,)*3
SECS=["SECTION23_16.md","SECTION23_17.md","SECTION23_18.md","SECTION23_19.md","SECTION23_20.md"]
FIGS=[(f"{PC}/fig18-placement-on-top-vs-around.png","FIG. 18. Section 23.16: towers on top of the GPU vs around it (engineering estimate; implementation options)."),
      (f"{PC}/fig19-materials.png","FIG. 19. Section 23.17: materials and shapes for tower heat (engineering estimate; implementation options)."),
      (f"{PC}/fig20-heatreuse-materials.png","FIG. 20. Section 23.18: heat reuse and outside-the-box materials screen (engineering estimate; implementation options)."),
      (f"{PC}/fig21-lineup.png","FIG. 21. Section 23.19: Value / Middle / Best lineup, Commercial < Military < Private (engineering estimate).")]
FIGS+=[(f"{V3}/drawings/FIG{i}.png",f"Patent-style drawing set v3, sheet {i}/11 (FIG. {i} of the attorney drawing set; reference numerals per lawyer-package/v3/DRAWINGS-v3-KEY.md; schematic, not to scale).") for i in range(1,12)]
# ---------- 1. source sections (demote headings) ----------
def demote(t): return re.sub(r"^(#+)",lambda m:"#"*min(6,len(m.group(1))+2),t,flags=re.M)
sec_md="\n\n".join(demote(open(f"{PC}/{s}").read()) for s in SECS)
# ---------- 2. MD: same fixes + append ----------
md=open(f"{BK}/CONCEPT-PRISM-OPTICAL-STACK.md").read()
rep=[("None is feasible at today's DRAM energy.","(Superseded: §§23.11–23.14 list a feasible Gen-1 family at today's DRAM energy.)"),
     ("None is feasible at today's.","Superseded by §§23.11–23.14."),
     ("3,584 b: 7.62 TB/s, 170 W (15.6 %)","3,584 b: 7.62 TB/s, 170 W (15.5 %)"),
     ("Ceilings are ≈165 W (S3) and ≈201 W (S5).","Ceilings are ≈164–165 W (S3) and ≈201 W (S5)."),
     ("The tightest is M-3584 under S5 at 15.6 %.","The tightest is M-3584 under S5 at 15.5 %.")]
for a,b in rep:
    assert md.count(a)==1,(a,md.count(a)); md=md.replace(a,b)
marker="\n---\n\n## Figure list (files)"
assert md.count(marker)==1
figlist="\n- `fig18-placement-on-top-vs-around.png` — FIG. 18, Section 23.16 placement\n- `fig19-materials.png` — FIG. 19, Section 23.17 materials\n- `fig20-heatreuse-materials.png` — FIG. 20, Section 23.18 heat reuse\n- `fig21-lineup.png` — FIG. 21, Section 23.19 lineup\n- `lawyer-package/v3/drawings/FIG1–FIG11.png` — patent-style attorney drawing set v3 (Section 23.20)\n"
md=md.replace(marker,"\n\n"+sec_md+"\n"+marker,1).rstrip("\n")+"\n"+figlist
open(MD,"w").write(md)
# ---------- 3. render appended pages with build_pdf's CSS ----------
sys.path.insert(0,PC); import build_pdf as B
body_md,disp,inl=B.protect_math(sec_md)
import markdown
body=markdown.markdown(body_md,extensions=["tables","sane_lists","smarty"],output_format="html"); body=B.restore_math(body,disp,inl)
figs="\n".join(B.fig_html(__import__("pathlib").Path(p),c) for p,c in FIGS)
html=f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/><style>{B.CSS}</style></head><body><div class="banner"><strong>CONFIDENTIAL</strong> — Private written concept &nbsp;|&nbsp; the project &nbsp;|&nbsp; Update 16 November 2026, America/Los_Angeles &nbsp;|&nbsp; Not filed, not for publication, not a legal opinion</div>
<h2>23 (continued). Sections 23.16–23.20 (update of 16 Nov 2026)</h2>{body}<h3>Figures for Sections 23.16–23.20</h3>{figs}</body></html>"""
open("/tmp/append.html","w").write(html)
r=subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--no-pdf-header-footer","--print-to-pdf=/tmp/append.pdf","file:///tmp/append.html"],capture_output=True,text=True)
assert os.path.getsize("/tmp/append.pdf")>10000, r.stderr[-500:]
# ---------- 4. patch pages ----------
doc=fitz.open(f"{BK}/CONCEPT-PRISM-OPTICAL-STACK.pdf")
def patch(pg,old,new,maxw=None,trail=False):
    p=doc[pg-1]; rs=p.search_for(old); assert len(rs)==1,(pg,old,rs); r=rs[0]
    spans=[s for b in p.get_text("dict",clip=r)["blocks"] for l in b.get("lines",[]) for s in l["spans"]]; s=spans[0]
    size=s["size"]; x0,y=s["origin"]
    p.add_redact_annot(fitz.Rect(r.x0,r.y0+0.5,r.x1,r.y1-0.5),fill=(1,1,1)); p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE)
    f=fitz.Font(fontfile=FONT); limit=(maxw if maxw else (r.x1-x0)+0.5)
    while f.text_length(new,fontsize=size)>limit and size>6: size-=0.1
    p.insert_text((x0,y),new,fontsize=size,fontname="LibSerif",fontfile=FONT,color=COL)
    return round(size,2)
log=[]
log.append(("p102 margin",patch(102,"15.6","15.6 ".strip() and "15.5")))
log.append(("p102 S3",patch(102,"Ceilings are ≈165 W (S3) and ≈201 W (S5).","Ceilings are ≈164–165 W (S3) and ≈201 W (S5).",maxw=576-222.7)))
log.append(("p104",patch(104,"15.6 %.","15.5 %.")))
log.append(("p94",patch(94,"None is feasible at today’s DRAM energy.","(Superseded: §§23.11–23.14 list a feasible Gen-1 family at today’s DRAM energy.)",maxw=576-235.7)))
log.append(("p96",patch(96,"None is feasible at today’s","Superseded by §§23.11–23.14")))
add=fitz.open("/tmp/append.pdf"); n0=doc.page_count; doc.insert_pdf(add)
tmp=PDF+".tmp"; doc.save(tmp,garbage=3,deflate=True); doc.close(); os.replace(tmp,PDF)
print("patched",log,"pages",n0,"->",fitz.open(PDF).page_count,"appended",add.page_count)

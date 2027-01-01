import sys
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph
md_path, pdf_path, m = sys.argv[1], sys.argv[2], float(sys.argv[3])
text = Path(md_path).read_text(encoding="utf-8")
styles = getSampleStyleSheet()
h1 = ParagraphStyle("H1", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=12, leading=15, spaceAfter=6)
h2 = ParagraphStyle("H2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=10.5, leading=13, spaceBefore=8, spaceAfter=4)
h3 = ParagraphStyle("H3", parent=styles["Heading3"], fontName="Helvetica-Bold", fontSize=9.5, leading=12, spaceBefore=6, spaceAfter=3)
body = ParagraphStyle("Body", parent=styles["Normal"], fontName="Helvetica", fontSize=9, leading=12, spaceAfter=4)
def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
story = []
for raw_line in text.splitlines():
    ln = raw_line.strip()
    if not ln:
        continue
    if ln.startswith("# "):
        story.append(Paragraph(esc(ln[2:]), h1))
    elif ln.startswith("## "):
        story.append(Paragraph(esc(ln[3:]), h2))
    elif ln.startswith("### "):
        story.append(Paragraph(esc(ln[4:]), h3))
    else:
        story.append(Paragraph(esc(ln), body))
doc = SimpleDocTemplate(str(pdf_path), pagesize=letter, leftMargin=m*inch, rightMargin=m*inch, topMargin=m*inch, bottomMargin=m*inch)
doc.build(story)

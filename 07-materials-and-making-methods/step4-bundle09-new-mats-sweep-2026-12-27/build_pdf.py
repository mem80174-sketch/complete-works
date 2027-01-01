import os
os.umask(0o077)
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Preformatted
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from xml.sax.saxutils import escape
import re
OUT = "/workspace/legal/step4-bundle09-new-mats-sweep-2026-12-27"
src = open(os.path.join(OUT, "STEP4-B09-MATS-CIVILIAN-SWEEP.md")).read().splitlines()
ss = getSampleStyleSheet()
body = ParagraphStyle("b", parent=ss["BodyText"], fontSize=8.5, leading=11)
small = ParagraphStyle("s", parent=body, fontSize=6.5, leading=8)
def fmt(t):
    t = escape(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return t
story = []
i = 0
while i < len(src):
    line = src[i]
    if line.startswith("|"):
        rows = []
        while i < len(src) and src[i].startswith("|"):
            cells = [c.strip() for c in src[i].strip().strip("|").split("|")]
            if not all(re.fullmatch(r"-+", c) for c in cells):
                rows.append([Paragraph(fmt(c), small) for c in cells])
            i += 1
        n = max(len(r) for r in rows)
        rows = [r + [Paragraph("", small)] * (n - len(r)) for r in rows]
        w = 540.0 / n
        t = Table(rows, colWidths=[w] * n, repeatRows=1)
        t.setStyle(TableStyle([("GRID", (0,0), (-1,-1), 0.25, colors.grey), ("VALIGN", (0,0), (-1,-1), "TOP")]))
        story.append(t); story.append(Spacer(1, 6))
        continue
    if line.startswith("# "):
        story.append(Paragraph(fmt(line[2:]), ss["Title"]))
    elif line.startswith("## "):
        story.append(Paragraph(fmt(line[3:]), ss["Heading2"]))
    elif line.startswith("### "):
        story.append(Paragraph(fmt(line[4:]), ss["Heading3"]))
    elif line.startswith("- "):
        story.append(Paragraph("&bull; " + fmt(line[2:]), body))
    elif line.strip():
        story.append(Paragraph(fmt(line), body))
    else:
        story.append(Spacer(1, 4))
    i += 1
SimpleDocTemplate(os.path.join(OUT, "STEP4-B09-MATS-CIVILIAN-SWEEP.pdf"), pagesize=letter, leftMargin=36, rightMargin=36, topMargin=36, bottomMargin=36).build(story)
print("pdf built")

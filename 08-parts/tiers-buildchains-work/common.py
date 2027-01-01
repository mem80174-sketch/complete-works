#!/usr/bin/env python3
"""Build addendum pages and append them to the five standalone specification PDFs."""
import io, os, sys
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Frame, BaseDocTemplate, PageTemplate, NextPageTemplate, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from pypdf import PdfReader, PdfWriter

F = "/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("LSerif", F + "LiberationSerif-Regular.ttf"))
pdfmetrics.registerFont(TTFont("LSerif-Bold", F + "LiberationSerif-Bold.ttf"))
pdfmetrics.registerFontFamily("LSerif", normal="LSerif", bold="LSerif-Bold", italic="LSerif", boldItalic="LSerif-Bold")

OUT = "/workspace/tiers-buildchains-work/addenda"
os.makedirs(OUT, exist_ok=True)

def styles(size, leading):
    body = ParagraphStyle("b", fontName="LSerif", fontSize=size, leading=leading, alignment=TA_JUSTIFY, spaceAfter=leading*0.45)
    head = ParagraphStyle("h", fontName="LSerif-Bold", fontSize=size, leading=leading, alignment=TA_CENTER, spaceBefore=leading*0.5, spaceAfter=leading*0.45)
    return body, head

def build(name, items, start_page, header_fn, footer_fn, margins, size=12, leading=15.6, maxpages=9):
    """items: list of ('h'|'p', text). margins = (left, right, top, bottom)."""
    left, right, top, bottom = margins
    buf = io.BytesIO()
    body, head = styles(size, leading)
    state = {"n": start_page}
    def deco(c, doc):
        c.saveState()
        header_fn(c, state["n"])
        footer_fn(c, state["n"])
        c.restoreState()
        state["n"] += 1
    c = canvas.Canvas(buf, pagesize=letter)
    flow = [Paragraph(t, head if k == "h" else body) for k, t in items]
    # draw manually page by page
    pages = 0
    remaining = flow
    while remaining:
        deco(c, None)
        remaining = list(remaining)
        frame = Frame(left, bottom, 612 - left - right, 792 - top - bottom, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        frame.addFromList(remaining, c)
        c.showPage()
        pages += 1
        if pages > maxpages:
            raise RuntimeError("too many pages")
    c.save()
    path = os.path.join(OUT, name + ".pdf")
    open(path, "wb").write(buf.getvalue())
    return path, pages

def hdr_docket(docket):
    def f(c, n):
        c.setFont("LSerif", 12)
        s = "Attorney Docket No. " + docket
        c.drawRightString(540, 792 - 36.5 - 10.5, s)  # approx baseline
    return f

def ftr_center(c, n):
    c.setFont("LSerif", 12)
    c.drawCentredString(306, 792 - 742.7 - 10.5, str(n))

def hdr_tamp(c, n):
    c.setFont("LSerif", 10)
    c.drawCentredString(306, 792 - 36.4 - 8.5, "Attorney Docket No. MYSTERIUM-TAMP-001    Provisional Application    ")

def ftr_tamp(total):
    def f(c, n):
        c.setFont("LSerif", 10)
        c.drawCentredString(306, 792 - 746.0 - 8.5, "MYSTERIUM-TAMP-001           Page %d of %d" % (n, total))
    return f

def hdr_none(c, n):
    pass

M_FIL = (72, 72, 80, 72)
M_TAMP = (72, 72, 80, 72)
M_385 = (84.4, 85.4, 90, 80)

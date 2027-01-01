#!/usr/bin/env python3
"""Build the PPA-20C file packet (spec, drawings, filing card). Nothing is filed or paid."""
from __future__ import annotations
import html, re, subprocess, shutil
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.lib.utils import ImageReader
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.lib.colors import HexColor, black, white

ROOT = Path("/workspace/legal/09-new-ideas/run-file-packets-")
OUT = ROOT / "packets" / "JX-PPA-020C-PPA-20C"
SCR = ROOT / "scratch"
SRC_MD = Path("/workspace/legal/09-new-ideas/run-pn2-fix-/drafts/PPA-20C-DRAFT-.md")
SEQ_DIR = Path("/workspace/legal/09-new-ideas/run-pick4-/ppa-20c")

TITLE = (
    "BUILD DETAIL, PARTS LISTS, SUB-ASSEMBLIES AND PROPOSED ASSEMBLY ORDER "
    "FOR A HYBRID SOFTWARE PACKAGE WITH A SEALED MATCHING ZONE, A CONTAINED "
    "SAFETY SYSTEM WITH AN OWNER-ONLY STOP, A CHAMBERED ENERGY-AND-DATA CABLE "
    "WITH RACK-BOARD PIECES, A CONVERTER AND UNIFIED CELL, AND AN EQUAL-LENGTH "
    "BRANCHING SUPERLINK"
)
DOCKET = "JX-PPA-020C"
FEE_URL = "https://www.uspto.gov/learning-and-resources/fees-and-payment/uspto-fee-schedule"
FEE_NOTE = "USPTO fee schedule, Effective January 19, 2025 (Last revised November 1, 2026)"
FEE_PROV_MICRO = "65.00"
FEE_SIZE_MICRO = "90.00"

SEQ = [
    ("FIG. 1", "PPA-14", "64/205,094", "ppa20c-seq-PPA-14.png",
     "Proposed assembly sequence for the hybrid software package with a sealed matching zone (PPA-14)."),
    ("FIG. 2", "PPA-15", "64/205,101", "ppa20c-seq-PPA-15.png",
     "Proposed assembly sequence for the contained safety system with an owner-only stop, named only (PPA-15)."),
    ("FIG. 3", "PPA-16", "64/205,358", "ppa20c-seq-PPA-16.png",
     "Proposed assembly sequence for the chambered energy-and-data cable with rack-board pieces (PPA-16)."),
    ("FIG. 4", "PPA-17", "64/206,028", "ppa20c-seq-PPA-17.png",
     "Proposed assembly sequence for the converter, core, energy arrangement and unified cell (PPA-17)."),
    ("FIG. 5", "PPA-18", "64/206,175", "ppa20c-seq-PPA-18.png",
     "Proposed assembly sequence for the equal-length branching superlink (PPA-18)."),
]

ABSTRACT = (
    "Build detail is provided for apparatus described in five related provisional "
    "applications of the same inventor: a hybrid software package with a vendor side, "
    "a native side and a sealed matching zone; a contained safety system with entry "
    "filters, an endless core, brains, observers and an owner-only stop (named only); "
    "a chambered energy-and-data cable with rack-board pieces and superunits; a converter, "
    "core, energy arrangement and control layer with a unified cell; and an equal-length "
    "branching superlink with ledgers, a follower stage, sensing and relay. For each, a "
    "parts list, sub-assemblies, a proposed assembly order and an assembly-drawing list "
    "are given. The assembly order, sub-assembly grouping and tier labels are proposed, "
    "because the five earlier filings do not state them. Sealed, secret, nuclear and "
    "military items stay named only."
)


def clean_spec_markdown(raw: str) -> str:
    """Drop working banners; keep the invention text and PROPOSED labels."""
    lines = raw.splitlines
    # Start at the content title (second H1), skip  working header
    start = 0
    seen = 0
    for i, l in enumerate(lines):
        if l.startswith("# PPA-20C"):
            seen += 1
            if seen == 2:
                start = i
                break
    body = lines[start:]
    out = []
    skip_next_blank = False
    for l in body:
        # drop stale / working banners, keep How-to-read and PROPOSED labels
        if l.startswith("**DRAFT FOR the REVIEW"):
            continue
        if l.startswith("**PRIVATE. DRAFT"):
            continue
        if "PPA-21 stays HELD" in l:
            continue
        if l.startswith("# PPA-20C DRAFT:"):
            # replace informal draft title with formal title as H1
            out.append("# " + TITLE)
            continue
        if l.startswith("Date: Saturday, Nov 28"):
            continue
        if re.match(r"!\[", l.strip):
            # images belong in the drawings PDF
            continue
        out.append(l)
    text = "\n".join(out)
    # collapse 3+ blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip + "\n"


def inline_html(s: str) -> str:
    # escape then restore simple markdown
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", s)
    return s


def md_to_html(md: str) -> str:
    lines = md.splitlines
    parts = []
    i = 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i])
                i += 1
            parts.append(table_html(rows))
            continue
        if l.startswith("### "):
            parts.append(f"<h3>{inline_html(l[4:])}</h3>")
        elif l.startswith("## "):
            parts.append(f"<h2>{inline_html(l[3:])}</h2>")
        elif l.startswith("# "):
            parts.append(f"<h1>{inline_html(l[2:])}</h1>")
        elif l.startswith("---"):
            parts.append("<hr/>")
        elif l.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline_html(lines[i][2:])}</li>")
                i += 1
            parts.append("<ul>" + "".join(items) + "</ul>")
            continue
        elif re.match(r"^\(\d+\)\s", l):
            # numbered assembly steps, may wrap as single long lines
            parts.append(f"<p class='step'>{inline_html(l)}</p>")
        elif l.strip == "":
            parts.append("")
        else:
            parts.append(f"<p>{inline_html(l)}</p>")
        i += 1
    return "\n".join(parts)


def table_html(rows: list[str]) -> str:
    body = []
    header_done = False
    for r in rows:
        cells = [c.strip for c in r.strip.strip("|").split("|")]
        if all(re.match(r"^:?-+:?$", c.replace(" ", "")) for c in cells):
            continue
        tag = "th" if not header_done else "td"
        header_done = True
        tds = "".join(f"<{tag}>{inline_html(c)}</{tag}>" for c in cells)
        body.append(f"<tr>{tds}</tr>")
    return "<table>" + "".join(body) + "</table>"


def write_spec_html(md: str) -> Path:
    body = md_to_html(md)
    # prepend formal front matter (not a working banner)
    front = f"""
<p class="kicker">PROVISIONAL APPLICATION FOR PATENT</p>
<p class="meta"><strong>Inventor:</strong> the project &nbsp;|&nbsp;
<strong>Residence:</strong> California &nbsp;|&nbsp;
<strong>Attorney docket number:</strong> {html.escape(DOCKET)}</p>
<p class="meta">This application is related to United States provisional applications
64/205,094; 64/205,101; 64/205,358; 64/206,028; and 64/206,175, of the same inventor.
No benefit or priority is claimed under 35 U.S.C. 111(b)(7). This application takes
its own filing date. The build detail in this specification is set out in full here
and does not depend on those earlier applications for essential disclosure.</p>
<p class="meta"><strong>Notice.</strong> The assembly order, sub-assembly grouping and
tier labels in this specification are proposed. They are not stated in the five earlier
filings. Sealed, secret, nuclear and military items, including key material and the
owner-only stop, stay named only: no keys, codes, timings or parameters are given.</p>
"""
    # append abstract
    abstract = f"<h2>Abstract</h2><p>{html.escape(ABSTRACT)}</p>"
    css = """
@page {
  size: letter;
  margin: 0.7in 0.7in 0.8in 0.7in;
  @bottom-center {
    content: "JX-PPA-020C  ·  Page " counter(page);
    font-family: "Times New Roman", Times, serif;
    font-size: 9pt;
  }
}
html, body {
  font-family: "Times New Roman", Times, serif;
  font-size: 10.5pt;
  line-height: 1.28;
  color: #000;
}
h1 { font-size: 13pt; line-height: 1.25; margin: 0 0 10pt 0; text-align: left; }
h2 { font-size: 12pt; margin: 14pt 0 6pt 0; page-break-after: avoid; }
h3 { font-size: 11pt; margin: 10pt 0 4pt 0; page-break-after: avoid; }
p { margin: 0 0 6pt 0; text-align: justify; }
p.kicker { text-align: center; font-weight: bold; letter-spacing: 0.04em; margin: 0 0 8pt 0; }
p.meta { text-align: left; font-size: 10pt; margin: 0 0 7pt 0; }
p.step { margin: 0 0 6pt 0; text-align: justify; }
ul { margin: 0 0 8pt 1.1em; padding: 0; }
li { margin: 0 0 3pt 0; }
table { border-collapse: collapse; width: 100%; margin: 0 0 10pt 0; font-size: 8pt; line-height: 1.2; page-break-inside: auto; }
tr { page-break-inside: avoid; }
th, td { border: 0.4pt solid #000; padding: 2pt 3pt; vertical-align: top; text-align: left; }
th { font-weight: bold; background: #f3f3f3; }
hr { border: none; border-top: 0.6pt solid #000; margin: 10pt 0; }
"""
    html_doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"/>
<title>{html.escape(TITLE)}</title>
<style>{css}</style>
</head><body>
{front}
{body}
{abstract}
</body></html>"""
    path = SCR / "ppa20c-spec.html"
    path.write_text(html_doc, encoding="utf-8")
    path.chmod(0o600)
    return path


def chrome_pdf(html_path: Path, pdf_path: Path) -> None:
    tmp = SCR / (pdf_path.stem + "-chrome.pdf")
    cmd = [
        "google-chrome",
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",  # we use CSS page numbers
        f"--print-to-pdf={tmp}",
        "--print-to-pdf-no-header",
        f"file://{html_path}",
    ]
    subprocess.run(cmd, check=True, capture_output=True, text=True, timeout=180)
    shutil.move(str(tmp), str(pdf_path))
    pdf_path.chmod(0o600)


def build_drawings_pdf(path: Path) -> int:
    c = pdfcanvas.Canvas(str(path), pagesize=letter)
    width, height = letter
    n = len(SEQ)
    for i, (figno, short, appno, fn, desc) in enumerate(SEQ, 1):
        img_path = SEQ_DIR / fn
        img = ImageReader(str(img_path))
        iw, ih = img.getSize
        # margins and caption band
        left, right, top, bottom = 0.6*inch, 0.6*inch, 0.7*inch, 1.15*inch
        max_w = width - left - right
        max_h = height - top - bottom
        scale = min(max_w / iw, max_h / ih)
        dw, dh = iw * scale, ih * scale
        x = (width - dw) / 2
        y = bottom + (max_h - dh) / 2
        # border
        c.setStrokeColor(black)
        c.setLineWidth(0.6)
        c.rect(0.45*inch, 0.45*inch, width - 0.9*inch, height - 0.9*inch)
        c.drawImage(img, x, y, width=dw, height=dh, preserveAspectRatio=True, mask="auto")
        # captions
        c.setFont("Times-Bold", 11)
        c.drawCentredString(width/2, 0.78*inch, figno)
        c.setFont("Times-Roman", 8)
        cap = f"{desc} The assembly order is proposed and is not stated in application {appno}."
        # wrap caption
        from reportlab.pdfbase.pdfmetrics import stringWidth
        words = cap.split
        lines, cur = [], ""
        for w in words:
            trial = (cur + " " + w).strip
            if stringWidth(trial, "Times-Roman", 8) <= width - 1.2*inch:
                cur = trial
            else:
                lines.append(cur); cur = w
        if cur:
            lines.append(cur)
        yy = 0.64*inch
        for line in lines:
            c.drawCentredString(width/2, yy, line)
            yy -= 9
        c.setFont("Times-Roman", 8)
        c.drawString(0.55*inch, 0.50*inch, f"{DOCKET}")
        c.drawRightString(width - 0.55*inch, 0.50*inch, f"Sheet {i} of {n}")
        c.showPage
    c.save
    path.chmod(0o600)
    return n


def page_count(path: Path) -> int:
    return len(PdfReader(str(path)).pages)


def size_fee_sheets(spec_pages: int, drawing_sheets: int) -> tuple[int, bool, int, str]:
    """Return total sheets, size_fee_applies, extra_blocks, explanation."""
    total = spec_pages + drawing_sheets
    if total <= 100:
        return total, False, 0, f"{total} sheets (specification {spec_pages} + drawings {drawing_sheets}), not more than 100, so no size fee."
    extra = total - 100
    blocks = (extra + 49) // 50  # each additional 50 sheets or fraction
    return total, True, blocks, (
        f"{total} sheets (specification {spec_pages} + drawings {drawing_sheets}), "
        f"which is more than 100, so a provisional size fee applies for {blocks} "
        f"additional 50-sheet block(s)."
    )


def build_filing_card(spec_pages: int, drawing_sheets: int, total: int, size_applies: bool, blocks: int, explain: str, out_md: Path, out_pdf: Path) -> None:
    size_line = (
        f"Yes. Add fee code 3085, ${FEE_SIZE_MICRO} micro × {blocks} = "
        f"${blocks * 90:.2f} micro, in addition to the basic filing fee."
        if size_applies else
        f"No. {explain} Do not select fee 3085 unless the live count at filing is over 100."
    )
    basic = f"${FEE_PROV_MICRO} micro (fee code 3005, 37 CFR 1.16(d))"
    md = f"""# Patent Center filing card — {DOCKET} (PPA-20C)

Monday, November 30, 2026, America/Los_Angeles. **Draft packet only. Nothing has been filed, sent, or paid.** project decides whether to file. This application takes its **own filing date**.

## Totals to say in the chat box
- Drawings PDF: **{drawing_sheets} sheets**, **{drawing_sheets} figures** (FIG. 1 to FIG. {drawing_sheets})
- Specification PDF: **{spec_pages} pages**
- Together for the size-fee count (specification + drawings): **{total} sheets**
- Claims: none in this packet (claims are optional in a provisional; they were held on this draft)
- Size fee: **{"YES — " + str(blocks) + " block(s) at $" + FEE_SIZE_MICRO + " micro each" if size_applies else "NO"}**
- Basic filing fee (if the owner certifies micro): **{basic}**

{explain}

## What to type in each box (Patent Center, new provisional)

| Box | Type this |
|---|---|
| Application type | Provisional application for patent (35 U.S.C. 111(b)) |
| Title of invention | {TITLE} |
| Attorney docket number | {DOCKET} |
| Inventor name | the project |
| Inventor residence | California |
| Applicant | the project (inventor-applicant) |
| Entity status | Micro — only if you certify on form PTO/SB/15A. Micro is not automatic. |
| Correspondence address | Use counsel's office when you are matched with counsel. Until then, use your PO box. Do not type your home address. |
| Benefit / priority | None. A provisional cannot claim the benefit of another provisional. This case takes its own filing date. |
| First fee | Fee code 3005, {basic}. Confirm the live amount on the USPTO fee schedule at the moment of filing. |
| Size fee | {size_line} |

## Document descriptions to pick for each upload
1. **PPA-20C-specification.pdf** — choose **Specification** (this file is the specification and the abstract; there are no claims in this packet).
2. **PPA-20C-drawings.pdf** — choose **Drawings-only black and white line drawings**.
3. **PTO/SB/15A** (micro-entity certification) — attach if you are certifying micro. You must sign it yourself.
4. If Patent Center asks for an Application Data Sheet, fill the web ADS with the same title, docket, inventor, residence and correspondence as above. Do not upload private notes.

## Fees (live, confirmed this morning)
Source: {FEE_URL}
{FEE_NOTE}

| Code | Rule | Description | Micro amount |
|---|---|---|---|
| 3005 | 37 CFR 1.16(d) | Provisional application filing fee | ${FEE_PROV_MICRO} |
| 3085 | 37 CFR 1.16(s) | Provisional application size fee, for each additional 50 sheets that exceeds 100 sheets | ${FEE_SIZE_MICRO} |

Confirm both amounts on that page at the moment of filing. Do not invent a fee figure.

## Notes that must stay in view before anyone files this
- This packet takes its **own filing date**. It does not get the dates of PPA-14 to PPA-18.
- The **assembly order is PROPOSED**. It is not stated in the five earlier filings. Sub-assembly grouping and tier labels are also proposed / optional design choices.
- counsel's question is still open: file PPA-20C as a **separate** build-detail provisional, or **fold** this detail into the later nonprovisional drafting? This packet is ready if you decide to file it separately. Nothing is filed until you say so.
- Many assembly views listed in the specification (exploded sub-assembly views and interconnection maps) are marked “to draw” and are **not** in the drawings PDF. The drawings PDF has the five proposed assembly-sequence charts only.
- PPA-15's already-filed case has 34 drawing sheets; those stay in that filed case and are not re-filed here.
- Sealed keys, the owner-only stop, nuclear and military specifics stay **named only**.
- Counsel should still review incorporation-by-reference of unpublished provisionals; this specification is written to carry its own parts text.
- Counsel should still review export and secrecy-order risk before any foreign filing.
"""
    out_md.write_text(md, encoding="utf-8")
    out_md.chmod(0o600)

    # one-page (or two if needed) PDF card, compact
    styles = getSampleStyleSheet
    styles.add(ParagraphStyle(name="H", fontName="Times-Bold", fontSize=11, leading=13, spaceAfter=4, alignment=TA_CENTER))
    styles.add(ParagraphStyle(name="H2", fontName="Times-Bold", fontSize=9, leading=11, spaceBefore=5, spaceAfter=2))
    styles.add(ParagraphStyle(name="B", fontName="Times-Roman", fontSize=8, leading=10, spaceAfter=2))
    styles.add(ParagraphStyle(name="Tiny", fontName="Times-Roman", fontSize=7.5, leading=9.5, spaceAfter=1))
    styles.add(ParagraphStyle(name="Warn", fontName="Times-Bold", fontSize=8, leading=10, spaceAfter=3))

    def P(text, st="B"):
        return Paragraph(html.escape(text).replace("\n", "<br/>"), styles[st])

    def cell(text, st="Tiny"):
        return Paragraph(html.escape(text), styles[st])

    story = [
        P("Patent Center filing card — JX-PPA-020C (PPA-20C)", "H"),
        P("Monday, November 30, 2026, Pacific Time. Draft packet only. Nothing has been filed, sent, or paid. You decide whether to file. This application takes its own filing date.", "Warn"),
        P("Totals", "H2"),
        P(f"Drawings: {drawing_sheets} sheets, {drawing_sheets} figures (FIG. 1–{drawing_sheets}).  Specification: {spec_pages} pages.  Size-fee count (spec + drawings): {total} sheets.  Claims: none in this packet.  Size fee: {'YES, '+str(blocks)+' block(s)' if size_applies else 'NO'}.  Basic micro filing fee: ${FEE_PROV_MICRO} (code 3005), confirm live.", "B"),
        P(explain, "Tiny"),
        P("What to type in each box", "H2"),
    ]
    box_rows = [
        [cell("Box"), cell("Type this")],
        [cell("Application type"), cell("Provisional application for patent (35 U.S.C. 111(b))")],
        [cell("Title of invention"), cell(TITLE)],
        [cell("Attorney docket number"), cell(DOCKET)],
        [cell("Inventor name"), cell("the project")],
        [cell("Inventor residence"), cell("California")],
        [cell("Applicant"), cell("the project (inventor-applicant)")],
        [cell("Entity status"), cell("Micro — only if you certify on form PTO/SB/15A. Micro is not automatic.")],
        [cell("Correspondence address"), cell("Use counsel's office when you are matched with counsel. Until then, use your PO box. Do not type your home address.")],
        [cell("Benefit / priority"), cell("None. A provisional cannot claim the benefit of another provisional. This case takes its own filing date.")],
        [cell("First fee"), cell(f"Fee code 3005, ${FEE_PROV_MICRO} micro (37 CFR 1.16(d)). Confirm the live amount at filing.")],
        [cell("Size fee"), cell(size_line)],
    ]
    t = Table(box_rows, colWidths=[1.4*inch, 5.7*inch])
    t.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, 0), "Times-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 7.5),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.3, black),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ("BACKGROUND", (0, 0), (-1, 0), HexColor("#eeeeee")),
    ]))
    story += [t, P("Uploads and document descriptions", "H2"),
              P("1) PPA-20C-specification.pdf — Specification (specification and abstract; no claims in this packet).  2) PPA-20C-drawings.pdf — Drawings-only black and white line drawings.  3) PTO/SB/15A micro-entity certification, if you certify micro; you must sign it.  4) Fill the web ADS with the same title, docket, inventor, residence and correspondence. Do not upload private notes.", "B"),
              P("Live fees (confirm at filing)", "H2"),
              P(f"Source: {FEE_URL}  —  {FEE_NOTE}.  3005 provisional filing fee micro ${FEE_PROV_MICRO}.  3085 provisional size fee micro ${FEE_SIZE_MICRO} for each additional 50 sheets over 100.", "Tiny"),
              P("Notes that must stay in view", "H2"),
              P("Own filing date (not the dates of PPA-14 to PPA-18). Assembly order, sub-assembly grouping and tier labels are PROPOSED and are not stated in the earlier filings. counsel's question is still open: file this as a separate provisional, or fold it into the later nonprovisional? Many listed exploded views are not yet drawn; this drawings PDF has only the five proposed sequence charts. PPA-15’s already-filed 34 drawing sheets are not re-filed here. Sealed keys and the owner-only stop stay named only. Counsel should still review export / secrecy-order risk and the earlier incorporation-by-reference question.", "Tiny"),
              ]
    def footer(canv, doc):
        canv.saveState
        canv.setFont("Times-Roman", 7)
        canv.drawString(0.55*inch, 0.38*inch, "Draft filing card  ·  not filed  ·  not a legal opinion  ·  PPA-20C")
        canv.drawRightString(letter[0]-0.55*inch, 0.38*inch, f"Page {doc.page}")
        canv.restoreState
    doc = SimpleDocTemplate(str(out_pdf), pagesize=letter,
                            leftMargin=0.5*inch, rightMargin=0.5*inch,
                            topMargin=0.45*inch, bottomMargin=0.5*inch,
                            title="Filing card JX-PPA-020C",
                            author="the project work product (draft)")
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    out_pdf.chmod(0o600)


def main:
    OUT.mkdir(parents=True, exist_ok=True)
    raw = SRC_MD.read_text(encoding="utf-8")
    md = clean_spec_markdown(raw)
    (SCR / "ppa20c-spec-cleaned.md").write_text(md, encoding="utf-8")
    (SCR / "ppa20c-spec-cleaned.md").chmod(0o600)
    html_path = write_spec_html(md)
    spec_pdf = OUT / "PPA-20C-specification.pdf"
    chrome_pdf(html_path, spec_pdf)
    drawings_pdf = OUT / "PPA-20C-drawings.pdf"
    nfig = build_drawings_pdf(drawings_pdf)
    sp = page_count(spec_pdf)
    ds = page_count(drawings_pdf)
    assert ds == nfig == 5
    total, applies, blocks, explain = size_fee_sheets(sp, ds)
    build_filing_card(sp, ds, total, applies, blocks, explain,
                      OUT / "PPA-20C-filing-card.md",
                      OUT / "PPA-20C-filing-card.pdf")
    # short readme in the packet
    readme = OUT / "README.md"
    readme.write_text(
        f"# PPA-20C packet ({DOCKET})\n\n"
        f"Monday, November 30, 2026, America/Los_Angeles. Draft packet for the review. "
        f"**Nothing filed, sent, or paid.**\n\n"
        f"- Specification: PPA-20C-specification.pdf ({sp} pages)\n"
        f"- Drawings: PPA-20C-drawings.pdf ({ds} sheets, {nfig} figures)\n"
        f"- Filing card: PPA-20C-filing-card.pdf and .md\n"
        f"- Size-fee count: {total} sheets. {explain}\n"
        f"- Source draft:  ( original was not overwritten).\n"
        f"- Assembly order is PROPOSED. Own filing date. counsel's separate-vs-fold question is still open.\n",
        encoding="utf-8",
    )
    readme.chmod(0o600)
    print(f"SPEC_PAGES={sp}")
    print(f"DRAWING_SHEETS={ds}")
    print(f"FIGURES={nfig}")
    print(f"TOTAL_SHEETS={total}")
    print(f"SIZE_FEE_APPLIES={applies}")
    print(f"SIZE_FEE_BLOCKS={blocks}")
    print(f"EXPLAIN={explain}")
    print(f"OUT={OUT}")


if __name__ == "__main__":
    main

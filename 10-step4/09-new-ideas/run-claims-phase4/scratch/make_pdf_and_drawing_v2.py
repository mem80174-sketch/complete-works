#!/usr/bin/env python3
"""Phone-readable v2 PDFs for claim review and drawing-index trace. Do not overwrite v1."""
from __future__ import annotations
import html, json, re, sys
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, KeepTogether, ListFlowable, ListItem,
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.colors import HexColor, black
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

sys.path.insert(0, str(Path(__file__).resolve.parent))
# reuse quote helpers from make_review_v2 by importing after preventing auto-run?
# Safer: load pages json + rebuild drawing pages with copied lookup from the json index.

ROOT = Path("/workspace/legal/09-new-ideas/run-claims-phase4-")
DRAW = Path("/workspace/legal/09-new-ideas/run-drawings-phase3-")
data = json.loads((ROOT / "scratch/review-v2-pages.json").read_text)
pages = data["pages"]
missing = data["missing"]

# --- typography: large enough for a phone ---
styles = getSampleStyleSheet
styles.add(ParagraphStyle(name="Kicker", fontName="Times-Bold", fontSize=11, leading=14, textColor=HexColor("#222"), spaceAfter=4))
styles.add(ParagraphStyle(name="H1", fontName="Times-Bold", fontSize=18, leading=22, alignment=TA_LEFT, spaceAfter=10))
styles.add(ParagraphStyle(name="H2", fontName="Times-Bold", fontSize=16, leading=20, spaceBefore=0, spaceAfter=8))
styles.add(ParagraphStyle(name="Body", fontName="Times-Roman", fontSize=13, leading=18, spaceAfter=8))
styles.add(ParagraphStyle(name="Quote", fontName="Times-Italic", fontSize=13, leading=18, leftIndent=10, rightIndent=6, spaceBefore=2, spaceAfter=8, textColor=HexColor("#111")))
styles.add(ParagraphStyle(name="QuoteLabel", fontName="Times-Bold", fontSize=12, leading=16, spaceBefore=6, spaceAfter=2))
styles.add(ParagraphStyle(name="Note", fontName="Times-Roman", fontSize=9, leading=12, textColor=HexColor("#333"), spaceBefore=10))
styles.add(ParagraphStyle(name="Box", fontName="Times-Roman", fontSize=13, leading=20, spaceAfter=3))
styles.add(ParagraphStyle(name="Center", fontName="Times-Italic", fontSize=12, leading=16, alignment=TA_CENTER, spaceAfter=10))
styles.add(ParagraphStyle(name="Warn", fontName="Times-Bold", fontSize=13, leading=18, textColor=HexColor("#111"), spaceAfter=8))


def P(text, style="Body"):
    text = html.escape(text).replace("\n", "<br/>")
    return Paragraph(text, styles[style])


def footer(canvas, doc):
    canvas.saveState
    canvas.setFont("Times-Roman", 8)
    canvas.drawString(0.65 * inch, 0.4 * inch, "Draft for your review  ·  not filed  ·  v2")
    canvas.drawRightString(letter[0] - 0.65 * inch, 0.4 * inch, f"Page {doc.page}")
    canvas.restoreState


def claim_flow(p):
    story = []
    story.append(P(p["family_title"], "H2"))
    story.append(P(p["claim_label"], "Kicker"))
    story.append(P("What this covers, in plain language:", "QuoteLabel"))
    story.append(P(p["plain"], "Body"))
    if p.get("lesser"):
        story.append(P("This is a lesser / buyer option, kept so you have a choice. It is not being used as the main claim if it overlaps known public art.", "Body"))
    if p.get("quotes"):
        for q in p["quotes"]:
            cut = "  (excerpt of a longer message; words not changed)" if q.get("cut") else ""
            story.append(P(f"Your words ({q['date']}){cut}:", "QuoteLabel"))
            # typographic quotes
            story.append(P("“" + q["words"] + "”", "Quote"))
    else:
        story.append(P("No quote of your words was found in the words master for this item. It may rest on an already-filed paper, an unfiled draft, or a source that does not point to a saved message. It is listed at the end.", "Warn"))
    if p.get("optional") and p.get("my_wording"):
        w = p["my_wording"]
        if len(w) > 800:
            w = w[:800].rsplit(" ", 1)[0] + "…"
        # strip internal t-ids from the visible wording as much as practical
        w = re.sub(r"\b(t\d+u[a-z0-9]*)\b", "", w)
        w = re.sub(r"\(\s*(P\d+[A-Z]?|Q\d+)(,\s*(P\d+[A-Z]?|Q\d+))*\s*;?[^)]*\)", "", w)
        w = re.sub(r"\(\s*\)", "", w)
        w = re.sub(r"\s+,", ",", w)
        w = re.sub(r" {2,}", " ", w)
        w = w.replace(" ,", ",")
        w = __import__("re").sub(r"\s+([.,;:])", r"\1", w).strip
        if p.get("quotes"):
            story.append(P("My wording, based on your words:", "QuoteLabel"))
        else:
            story.append(P("My wording (no matching quote of your words was found in the words master for this item):", "QuoteLabel"))
        story.append(P(w, "Body"))
    story.append(P("Your decision:", "QuoteLabel"))
    story.append(P("[    ]  Approve", "Box"))
    story.append(P("[    ]  Change (write how on the line below)", "Box"))
    story.append(P("[    ]  Drop", "Box"))
    story.append(P("________________________________________________________________", "Box"))
    if p.get("quotes"):
        ids = ", ".join(q["id"] for q in p["quotes"])
        story.append(P("Message marks (only for the file, not the words): " + ids, "Note"))
    return story


def build_review:
    out = ROOT / "CLAIM-REVIEW-SHEETS--v2.pdf"
    doc = SimpleDocTemplate(
        str(out), pagesize=letter,
        leftMargin=0.65 * inch, rightMargin=0.65 * inch,
        topMargin=0.55 * inch, bottomMargin=0.65 * inch,
        title="Claim review v2 — your words next to each claim",
        author="the project work product (draft; for the review)",
    )
    story = []
    for i, p in enumerate(pages):
        if i:
            story.append(PageBreak)
        if p["kind"] == "intro":
            story.append(P(p["title"], "H1"))
            story.append(P(" (Pacific Time).", "Center"))
            story.append(P(p["body"], "Body"))
        else:
            story.extend(claim_flow(p))
    # missing list
    story.append(PageBreak)
    story.append(P("Items with no quote of your words", "H1"))
    story.append(P(
        "These claims or options did not get a verbatim quote from the words master. "
        "Many later-nonprovisional outlines rest on your already-filed papers rather than a saved message. "
        "They are listed plainly so you can see the gaps.",
        "Body",
    ))
    if not missing:
        story.append(P("Every item in this review has at least one quoted message.", "Body"))
    else:
        for n, m in enumerate(missing, 1):
            story.append(P(f"{n}. {m['family']} — {m['claim']}", "Body"))
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    out.chmod(0o600)
    from pypdf import PdfReader
    return out, len(PdfReader(str(out)).pages)



# ----- drawing index trace v2 -----
def build_drawing:
    import sys
    sys.path.insert(0, str(DRAW / "scratch"))
    from family_defs import family_defs
    from make_review_v2 import quotes_for, tags_from

    fams = family_defs
    md_lines = [
        "# Drawing index — your words (v2)",
        "",
        " (Pacific Time). Draft for your review. This does not replace the first drawing index.",
        "",
        "For each drawing family, you will see what the sheets are, then YOUR words in quotation marks with a plain date. The little letter-and-number marks are only in a small note at the bottom.",
        "",
    ]
    story_chunks = []
    missing_d = []

    for fam in fams:
        tags = tags_from(fam.get("traces") or "")
        qs = quotes_for(tags, limit=3, context=fam.get("title","") + " " + (fam.get("notes") or ""), allow_lesser=("" in (fam.get("traces") or "")))
        fig_list = ", ".join(f"{a}" for a,_,_ in (fam.get("special") or []) ) or "standard set (list, overall, sections, steps, modes)"
        title = fam["title"]
        md_lines += [f"## {title}", "", f"Family folder: {fam['id']}", "", f"Figures in this set include: {fig_list}.", ""]
        if fam.get("notes"):
            # notes may contain codes; keep brief and plain
            md_lines += [f"Note: {fam['notes']}", ""]
        if qs:
            for q in qs:
                cutn = " (excerpt of a longer message; words not changed)" if q.get("cut") else ""
                md_lines += [f"Your words ({q['date']}){cutn}:", "", f"> “{q['words']}”", ""]
            md_lines += [f"*Message marks (only for the file, not the words): " + ", ".join(q["id"] for q in qs) + "*", "", "---", ""]
        else:
            md_lines += ["**No quote of your words was found in the words master for this drawing family.** The first index still has the source marks in a footnote-style list, but I could not turn them into a saved message quote.", "", "---", ""]
            missing_d.append({"family": fam["id"], "title": title, "traces": fam.get("traces","")})
        story_chunks.append((title, fam["id"], fig_list, fam.get("notes",""), qs))

    if missing_d:
        md_lines += ["## Drawing families with no quote of your words", ""]
        for i,m in enumerate(missing_d,1):
            md_lines.append(f"{i}. {m['family']} — {m['title']}")
        md_lines.append("")

    md_path = DRAW / "DRAWING-INDEX-TRACE-PLAIN--v2.md"
    # actually save v2 beside Phase 3 index but also a copy in claims folder? User said drawing index trace. Don't overwrite v1 index.
    # Put the new file in the drawings folder as v2, and a copy path in claims pack for convenience? I'll write to drawings folder as specified "drawing index trace" and also claims pack.
    md_path.write_text("\n".join(md_lines), encoding="utf-8")
    md_path.chmod(0o600)
    # copy
    cp = ROOT / "DRAWING-INDEX-TRACE-PLAIN--v2.md"
    cp.write_text(md_path.read_text(encoding="utf-8"), encoding="utf-8")
    cp.chmod(0o600)

    out = DRAW / "DRAWING-INDEX-TRACE-PLAIN--v2.pdf"
    doc = SimpleDocTemplate(
        str(out), pagesize=letter,
        leftMargin=0.65 * inch, rightMargin=0.65 * inch,
        topMargin=0.55 * inch, bottomMargin=0.65 * inch,
        title="Drawing index — your words (v2)",
        author="the project work product (draft; for the review)",
    )
    story = [P("Drawing index — your words", "H1"),
             P(" (Pacific Time). This does not replace the first drawing index.", "Center"),
             P("For each drawing family: what the sheets are, then your words in quotation marks with a plain date. Message marks are only in a small note at the bottom.", "Body"),
             PageBreak]
    for i, (title, fid, fig_list, notes, qs) in enumerate(story_chunks):
        if i:
            story.append(PageBreak)
        story.append(P(title, "H2"))
        story.append(P("Figures in this set include: " + fig_list + ".", "Body"))
        if notes:
            story.append(P(notes, "Body"))
        if qs:
            for q in qs:
                cutn = "  (excerpt of a longer message; words not changed)" if q.get("cut") else ""
                story.append(P(f"Your words ({q['date']}){cutn}:", "QuoteLabel"))
                story.append(P("“" + q["words"] + "”", "Quote"))
            story.append(P("Message marks (only for the file, not the words): " + ", ".join(q["id"] for q in qs), "Note"))
        else:
            story.append(P("No quote of your words was found in the words master for this drawing family.", "Warn"))
    if missing_d:
        story.append(PageBreak)
        story.append(P("Drawing families with no quote of your words", "H1"))
        for n,m in enumerate(missing_d,1):
            story.append(P(f"{n}. {m['family']} — {m['title']}", "Body"))
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    out.chmod(0o600)
    # copy pdf to claims pack too
    import shutil
    shutil.copy2(out, ROOT / out.name)
    (ROOT / out.name).chmod(0o600)
    from pypdf import PdfReader
    return out, len(PdfReader(str(out)).pages), missing_d


if __name__ == "__main__":
    path, n = build_review
    print("REVIEW_PDF", path, "pages", n)
    dpath, dn, dmiss = build_drawing
    print("DRAWING_PDF", dpath, "pages", dn, "no_quote", len(dmiss))
    for m in dmiss:
        print("  DRAW_MISS", m["family"])

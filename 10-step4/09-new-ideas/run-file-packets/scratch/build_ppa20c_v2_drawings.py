#!/usr/bin/env python3
"""PPA-20C v2 drawings: keep FIG. 1-5 order charts; add assembled, exploded/SA, and interconnect views."""
from __future__ import annotations
import json, re, html
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.pdfbase.pdfmetrics import stringWidth

SCR = Path("/workspace/legal/09-new-ideas/run-file-packets-/scratch")
OUT_PDF = Path("/workspace/legal/09-new-ideas/run-file-packets-/packets/JX-PPA-020C-PPA-20C/PPA-20C-drawings-v2.pdf")
DOCKET = "JX-PPA-020C"
DATA = json.loads((SCR / "ppa20c-v2-data.json").read_text())
ORDERS = {k: v for k, v in json.loads((SCR / "ppa20c-v2-orders.json").read_text()).items()}

# Official 57-list families and SA exploded IDs (SA-X has no separate exploded view)
FAMILY_ORDER = ["14", "15", "16", "17", "18"]
APPNO = {
    "14": "64/205,094",
    "15": "64/205,101",
    "16": "64/205,358",
    "17": "64/206,028",
    "18": "64/206,175",
}
SHORT = {
    "14": "Hybrid software package with a sealed matching zone",
    "15": "Contained safety system with an owner-only stop (named only)",
    "16": "Chambered energy-and-data cable with rack-board pieces",
    "17": "Converter, core, energy arrangement and unified cell",
    "18": "Equal-length branching superlink",
}
SEALED_SA = {("14", "SA-3"), ("15", "SA-7")}  # named only

# Build figure catalog: FIG. 1-5 order charts first, then per-family A-1, A-2.x, A-4
CATALOG = []  # list of dicts


def parts_for_sa(fam, sa_id):
    out = []
    for p in DATA[fam]["parts"]:
        m = re.search(r"\b(SA-\d+|SA-X)\b", p["where"])
        if m and m.group(1) == sa_id:
            out.append(p)
    return out


def exploded_sas(fam):
    """SA entries that have an A-2.x listed (exclude SA-X)."""
    return [sa for sa in DATA[fam]["sa"] if sa["id"].startswith("SA-") and sa["id"] != "SA-X" and re.match(r"SA-\d+$", sa["id"])]


def build_catalog():
    # FIG. 1-5: keep the five existing assembly-order charts
    for i, fam in enumerate(FAMILY_ORDER, 1):
        CATALOG.append({
            "fig": i,
            "kind": "order",
            "fam": fam,
            "list_id": "A-3",
            "title": f"Proposed assembly sequence for {SHORT[fam]} (application {APPNO[fam]}).",
        })
    fig = 6
    for fam in FAMILY_ORDER:
        sas = exploded_sas(fam)
        CATALOG.append({
            "fig": fig,
            "kind": "assembled",
            "fam": fam,
            "list_id": "A-1",
            "title": f"Proposed assembled view of every sub-assembly for {SHORT[fam]} (application {APPNO[fam]}).",
        })
        fig += 1
        for j, sa in enumerate(sas, 1):
            CATALOG.append({
                "fig": fig,
                "kind": "exploded",
                "fam": fam,
                "list_id": f"A-2.{j}",
                "sa": sa,
                "title": f"Proposed sub-assembly view of {sa['id']}, {sa['name']} (application {APPNO[fam]}).",
            })
            fig += 1
        CATALOG.append({
            "fig": fig,
            "kind": "interconnect",
            "fam": fam,
            "list_id": "A-4",
            "title": f"Proposed interconnection map of the sub-assemblies for {SHORT[fam]} (application {APPNO[fam]}).",
        })
        fig += 1
    return fig - 1


def wrap(text, font, size, max_w):
    words = str(text).split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if stringWidth(trial, font, size) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]


def page_frame(c, fig, total, caption, proposed=True, named_only=False):
    W, H = letter
    c.setStrokeColorRGB(0, 0, 0)
    c.setFillColorRGB(0, 0, 0)
    c.setLineWidth(0.8)
    c.rect(0.45*inch, 0.45*inch, W - 0.9*inch, H - 0.9*inch)
    # caption band
    c.setFont("Times-Bold", 11)
    c.drawCentredString(W/2, 0.82*inch, f"FIG. {fig}")
    c.setFont("Times-Roman", 7)
    notes = caption
    if proposed:
        notes += " Proposed: sub-assembly grouping and this view are not stated in the earlier filing."
    if named_only:
        notes += " Named only: no keys, codes, timings or parameters are shown."
    lines = wrap(notes, "Times-Roman", 7, W - 1.15*inch)
    y = 0.70*inch
    for line in lines[:3]:
        c.drawCentredString(W/2, y, line)
        y -= 8.5
    c.setFont("Times-Roman", 8)
    c.drawString(0.55*inch, 0.50*inch, DOCKET)
    c.drawRightString(W - 0.55*inch, 0.50*inch, f"Sheet {fig} of {total}")
    # inner drawing area
    return (0.6*inch, 1.05*inch, W - 0.6*inch, H - 0.65*inch)


def box(c, x, y, w, h, lines, font="Helvetica", size=7, lw=0.7):
    c.setLineWidth(lw)
    c.setStrokeColorRGB(0, 0, 0)
    c.setFillColorRGB(1, 1, 1)
    c.rect(x, y, w, h, stroke=1, fill=1)
    c.setFillColorRGB(0, 0, 0)
    total_h = len(lines) * (size + 1.5)
    ty = y + h/2 + total_h/2 - size
    for line in lines:
        c.setFont(font, size)
        c.drawCentredString(x + w/2, ty, line)
        ty -= (size + 1.5)


def draw_order(c, item, total):
    fam = item["fam"]
    steps = ORDERS[fam]
    named = "owner-only stop" in item["title"].lower() or any("named only" in html.unescape(s[1]).lower() for s in steps)
    inner = page_frame(
        c, item["fig"], total, item["title"],
        proposed=True,
        named_only=named,
    )
    x0, y0, x1, y1 = inner
    c.setFont("Helvetica-Bold", 9)
    c.drawCentredString((x0+x1)/2, y1 - 14, f"A-3  Proposed assembly sequence  —  PPA-{fam}  {APPNO[fam]}")
    # single-column numbered sequence, top to bottom, same step content as the earlier order charts
    n = len(steps)
    gap_y = 10
    bw = min(460, x1 - x0 - 36)
    bh = min(44, ((y1 - y0 - 50) - (n - 1) * gap_y) / max(n, 1))
    cx = (x0 + x1) / 2
    x = cx - bw / 2
    top = y1 - 32
    for i, (num, title) in enumerate(steps):
        y = top - (i + 1) * bh - i * gap_y
        label = f"({num})  {html.unescape(title)}"
        lines = wrap(label, "Helvetica", 8, bw - 12)
        box(c, x, y, bw, bh, lines, size=8, lw=0.9)
        if i < n - 1:
            c.setLineWidth(0.8)
            c.line(cx, y, cx, y - gap_y + 2)
            c.line(cx, y - gap_y + 2, cx - 4, y - gap_y + 8)
            c.line(cx, y - gap_y + 2, cx + 4, y - gap_y + 8)
    c.setFont("Helvetica-Oblique", 7)
    c.drawCentredString(cx, y0 + 6, "Steps run from top to bottom in the numbered order. This order is proposed.")


def draw_assembled(c, item, total):
    fam = item["fam"]
    sas = exploded_sas(fam)
    leftovers = [sa for sa in DATA[fam]["sa"] if sa["id"] == "SA-X"]
    named = any((fam, sa["id"]) in SEALED_SA for sa in sas)
    inner = page_frame(c, item["fig"], total, item["title"], proposed=True, named_only=named)
    x0, y0, x1, y1 = inner
    c.setFont("Helvetica-Bold", 9)
    c.drawCentredString((x0+x1)/2, y1 - 14, f"A-1  Proposed assembled view  —  PPA-{fam}  {APPNO[fam]}")
    items = sas + leftovers
    n = len(items)
    cols = 2
    rows = (n + 1) // 2
    gap_x, gap_y = 16, 12
    bw = ((x1 - x0) - 20 - gap_x) / 2
    bh = min(58, ((y1 - y0 - 50) - (rows - 1) * gap_y) / max(rows, 1))
    start_y = y1 - 36 - bh
    for i, sa in enumerate(items):
        col = i % 2
        row = i // 2
        x = x0 + 10 + col * (bw + gap_x)
        y = start_y - row * (bh + gap_y)
        extra = "  (named only)" if (fam, sa["id"]) in SEALED_SA else ""
        leftover = "  (remaining numerals; no separate exploded view)" if sa["id"] == "SA-X" else ""
        lines = wrap(f"{sa['id']}  {html.unescape(sa['name'])}{extra}{leftover}", "Helvetica-Bold", 7, bw - 10)
        lines += wrap(f"Numerals {sa['numerals']}", "Helvetica", 7, bw - 10)
        box(c, x, y, bw, bh, lines, size=7)
    # outer bracket label
    c.setFont("Helvetica-Oblique", 7)
    c.drawCentredString((x0+x1)/2, y0 + 6, "Each block is a proposed sub-assembly of the apparatus. Part numerals come from the earlier filing.")


def draw_exploded(c, item, total):
    fam = item["fam"]
    sa = item["sa"]
    parts = parts_for_sa(fam, sa["id"])
    named = (fam, sa["id"]) in SEALED_SA
    inner = page_frame(c, item["fig"], total, item["title"], proposed=True, named_only=named)
    x0, y0, x1, y1 = inner
    c.setFont("Helvetica-Bold", 9)
    sa_name = html.unescape(sa["name"])
    head = f"{item['list_id']}  {sa['id']}  {sa_name}"
    if named and "named only" not in sa_name.lower():
        head += "  —  named only"
    c.drawCentredString((x0+x1)/2, y1 - 12, head)
    c.setFont("Helvetica", 7)
    c.drawCentredString((x0+x1)/2, y1 - 24, f"PPA-{fam}  {APPNO[fam]}    {len(parts)} parts from the parts table")
    if not parts:
        c.setFont("Helvetica-Oblique", 9)
        c.drawCentredString((x0+x1)/2, (y0+y1)/2, "No separately tagged parts for this sub-assembly in the parts table.")
        return
    n = len(parts)
    if n <= 8:
        cols = 2
        size = 8
    elif n <= 18:
        cols = 2
        size = 7
    elif n <= 28:
        cols = 3
        size = 6.5
    else:
        cols = 4
        size = 6
    rows = (n + cols - 1) // cols
    gap_x, gap_y = 10, 8
    top = y1 - 36
    bot = y0 + 14
    bw = ((x1 - x0) - 16 - (cols - 1) * gap_x) / cols
    bh = min(42, ((top - bot) - (rows - 1) * gap_y) / max(rows, 1))
    # exploded offset: each row slightly shifted right to suggest a pulled-apart stack
    for i, p in enumerate(parts):
        col = i % cols
        row = i // cols
        shift = row * 3
        x = x0 + 8 + col * (bw + gap_x) + shift
        y = top - (row + 1) * bh - row * gap_y
        name = html.unescape(p["name"])
        # do not add internals for sealed key / stop parts; keep the filed name only
        lines = wrap(f"{p['ref']}    {name}", "Helvetica", size, bw - 8)
        box(c, x, y, bw - 4, bh, lines, size=size, lw=0.6)
        # small leader tick on the left of the box to a numeral already inside
    c.setFont("Helvetica-Oblique", 7)
    foot = "Sub-assembly view. Each box is one part from the parts table, identified by its numeral and name."
    if named:
        foot += " Named only."
    c.drawCentredString((x0+x1)/2, y0 + 4, foot)


def draw_interconnect(c, item, total):
    fam = item["fam"]
    sas = exploded_sas(fam)
    named = any((fam, sa["id"]) in SEALED_SA for sa in sas)
    inner = page_frame(c, item["fig"], total, item["title"], proposed=True, named_only=named)
    x0, y0, x1, y1 = inner
    c.setFont("Helvetica-Bold", 9)
    c.drawCentredString((x0+x1)/2, y1 - 14, f"A-4  Proposed interconnection map  —  PPA-{fam}  {APPNO[fam]}")
    n = len(sas)
    # vertical flow down the center, with leftover note
    bw = min(360, x1 - x0 - 40)
    bh = min(36, ((y1 - y0 - 50) - (n - 1) * 16) / max(n, 1))
    cx = (x0 + x1) / 2
    top = y1 - 40
    for i, sa in enumerate(sas):
        y = top - (i + 1) * bh - i * 16
        x = cx - bw/2
        extra = " (named only)" if (fam, sa["id"]) in SEALED_SA else ""
        lines = wrap(f"{sa['id']}  {html.unescape(sa['name'])}{extra}", "Helvetica", 7.5, bw - 10)
        box(c, x, y, bw, bh, lines, size=7.5, lw=0.9)
        if i < n - 1:
            c.setLineWidth(0.9)
            c.line(cx, y, cx, y - 16 + 2)
            c.line(cx, y - 16 + 2, cx - 4, y - 16 + 9)
            c.line(cx, y - 16 + 2, cx + 4, y - 16 + 9)
    leftovers = [sa for sa in DATA[fam]["sa"] if sa["id"] == "SA-X"]
    c.setFont("Helvetica-Oblique", 7)
    note = "Arrows show the proposed assembly order of the sub-assemblies."
    if leftovers:
        note += f" Remaining numerals ({leftovers[0]['numerals']}) are in the parts list and are not a separate exploded view."
    c.drawCentredString(cx, y0 + 6, note)


def main():
    total = build_catalog()
    assert total == 57, total
    assert CATALOG[0]["kind"] == "order" and CATALOG[0]["fig"] == 1
    assert CATALOG[4]["kind"] == "order" and CATALOG[4]["fig"] == 5
    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    c = pdfcanvas.Canvas(str(OUT_PDF), pagesize=letter)
    c.setTitle("PPA-20C drawings v2")
    c.setAuthor("the project")
    for item in CATALOG:
        kind = item["kind"]
        if kind == "order":
            draw_order(c, item, total)
        elif kind == "assembled":
            draw_assembled(c, item, total)
        elif kind == "exploded":
            draw_exploded(c, item, total)
        elif kind == "interconnect":
            draw_interconnect(c, item, total)
        else:
            raise SystemExit(kind)
        c.showPage()
    c.save()
    OUT_PDF.chmod(0o600)
    # write catalog for the spec updater
    cat_path = SCR / "ppa20c-v2-figure-catalog.json"
    # make JSON-serializable (drop sa objects' extra if needed — sa is a dict already)
    serial = []
    for it in CATALOG:
        d = {k: v for k, v in it.items() if k != "sa"}
        if "sa" in it:
            d["sa_id"] = it["sa"]["id"]
            d["sa_name"] = it["sa"]["name"]
        serial.append(d)
    cat_path.write_text(json.dumps(serial, indent=2), encoding="utf-8")
    cat_path.chmod(0o600)
    print("DRAWINGS", OUT_PDF, "pages", total)
    print("FIG 1-5:", [x["title"][:60] for x in CATALOG[:5]])


if __name__ == "__main__":
    main()

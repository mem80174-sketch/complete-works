#!/usr/bin/env python3
"""Phase 3 draft patent-style drawings (). NEW files only. Filed packets untouched."""
from __future__ import annotations

import csv
import json
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve.parent))
from patent_sheet import Sheet
from fig_builders import (
    fig_list_sheet, fig_overall, fig_sections, fig_steps, fig_modes,
    fig_legend_marks, fig_held, SPECIAL,
)
from family_defs import family_defs

ROOT = Path("/workspace/legal/09-new-ideas/run-drawings-phase3-")
FAMDIR = ROOT / "families"
SCRATCH = ROOT / "scratch"
TRACE_ROWS = []


def write_parts_list(out: Path, fam, fig_plan):
    lines = [
        f"# PARTS-AND-ASSEMBLY-LIST — {fam['id']}",
        "",
        "**DRAFT FOR the REVIEW.** Sunday, November 29, 2026, Pacific Time (America/Los_Angeles).",
        "",
        "New file only. This does not amend a filed packet. The owner must understand and approve every part and every figure. Inventorship / claim scope / legal effect are not decided here.",
        "",
        f"**Family:** {fam['title']}",
        f"**Source tags (the words / closed cards / unfiled build-detail tables used for names):** {fam['traces']}",
        f"**Notes:** {fam['notes']}",
        "",
    ]
    if fam.get("new_matter"):
        lines += [
            "**NEW MATTER FLAG (relative to the 18 filed only):** PN-4 is the unfiled PPA-21 improvements draft (). FIG. 12 goes into PN-4 when the owner files it. It is new matter only relative to the 18 already-filed packets and takes PN-4's filing date, not their dates. It does not amend the 18 filed packets.",
            "",
        ]
    lines += [
        "## Checklist mapping (honest)",
        "This draft is aimed at FILE-READY-CHECKLIST lines 1 (parts), 2 (sub-assemblies), 3 (assembly steps + drawings), and 6 (modes, C<M<P). These lines are **not checked as final**. They are drafted for the review. Line 4 (claim-to-part) waits for Phase 4. Line 7 (deep screen) was done as a free screen in Phase 2, not a clearance. Line 10 checksums are recorded for this run.",
        "",
        "## Figure list (brief descriptions)",
        "| Figure | Brief description |",
        "|---|---|",
    ]
    for fig_id, brief, _ in fig_plan:
        lines.append(f"| {fig_id} | {brief} |")
    lines += [
        "",
        "## Parts list (numbered; what it is and does)",
        "No invented dimensions are restated here. If a filed description already has a size, that size is not copied onto these new sheets. Anything not in the words is marked TBD by tests/bench.",
        "",
        "| Ref. | Part | Where it goes | What it does |",
        "|---|---|---|---|",
    ]
    for p in fam["parts"]:
        lines.append(f"| {p.get('ref','')} | {p.get('part','')} | {p.get('where','')} | {p.get('does','')} |")
    if not fam["parts"]:
        lines.append("| — | (no numbered rows extracted) | | |")
    lines += ["", "## Sub-assemblies (little sections)",
              ": . Tests choose order ( / ).", ""]
    for name, refs in fam["groups"]:
        lines.append(f"- **{name}** — parts: {refs}")
    lines += ["", "## Assembly / making order (draft)"]
    for i, s in enumerate(fam["steps"], 1):
        lines.append(f"{i}. {s}")
    lines += ["", "## Modes and lesser versions (; C<M<P)"]
    for label, desc, tier in fam["modes"]:
        lines.append(f"- **{label}** ({tier}): {desc}")
    lines += ["", "Lesser / lower-tier versions that are better than, equal to, or just under today's market stay as selectable options for buyers and are never pruned as dominated.", ""]
    path = out / f"PARTS-AND-ASSEMBLY-LIST-{fam['id']}.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    path.chmod(0o600)


def render_family(fam):
    fid = fam["id"]
    out = FAMDIR / fid
    figdir = out / "figures"
    figdir.mkdir(parents=True, exist_ok=True)

    fig_plan = [
        ("FIG. 1", "Brief list of the drawings in this new draft set.", "list"),
        ("FIG. 2", "Overall view of numbered parts in this family (schematic; no invented sizes).", "overall"),
        ("FIG. 3", "Little sections, then joined (); tests choose order.", "sections"),
        ("FIG. 4", "Assembly / making order (draft). Tests may choose a different order.", "steps"),
        ("FIG. 5", "Alternative embodiments and lesser / lower-tier versions kept ().", "modes"),
    ]
    n = 6
    for _label, brief, kind in fam.get("special") or []:
        fig_plan.append((f"FIG. {n}", brief, kind))
        n += 1

    total = len(fig_plan)
    rendered = []
    for i, (fig_id, brief, kind) in enumerate(fig_plan, 1):
        sh = Sheet(fid, fig_id, brief, i, total)
        if kind == "list":
            fig_list_sheet(sh, [(a, b) for a, b, _ in fig_plan])
        elif kind == "overall":
            fig_overall(sh, fam["parts"], "Numbered parts (schematic). Full list is in the parts document.")
        elif kind == "overall_extra_p1":
            focus = [x for x in fam["parts"] if str(x.get("ref")) in {"54", "55", "58", "48", "48A", "22", "24", "28", "20"}]
            fig_overall(sh, focus or fam["parts"][:8],
                        "Bay rail 55, actuators 58, and related bay parts (new sheet;  DI-N2, DI-N3).")
        elif kind == "sections":
            fig_sections(sh, fam["groups"], fam["notes"][:180])
        elif kind == "steps":
            fig_steps(sh, fam["steps"],
                      "Sizes and exact fasteners: TBD by tests/bench unless already in a filed description (not restated as new numbers here).")
        elif kind == "modes":
            fig_modes(sh, fam["modes"])
        elif kind == "marks":
            rows = [(x["ref"], x["part"], x["does"]) for x in fam["parts"]]
            fig_legend_marks(sh, rows, "P75-P78 draft marks (filed sheets untouched).",
                             "Reserved unique bands 2101+/2201+/2301+/2401+/2501+/2601+ replace confusable D-*-n marks (). Optional bookkeeping (); the owner may change it. Not the invention. 48A/B/C and 60A/B/C unchanged.")
        elif kind == "held_p20":
            fig_held(sh, "P20 (aluminum and seawater power for boats) is held (). Hedged guesses are not drawn as a closed difference. Not screened as a closed extra in Phase 2.")
        elif kind in SPECIAL:
            SPECIAL[kind](sh)
        else:
            sh.title_line(brief)
            sh.text((sh.x0 + sh.x1) / 2, (sh.y0 + sh.y1) / 2, "See parts list.", size=9, ha="center")
        stem = fig_id.replace(" ", "").replace(".", "")
        png = figdir / f"{stem}.png"
        svg = figdir / f"{stem}.svg"
        sh.save(png, svg)
        rendered.append((fig_id, brief, png, svg))
        TRACE_ROWS.append({
            "family_id": fid,
            "family_title": fam["title"],
            "set": fam["set"],
            "figure": fig_id,
            "brief": brief,
            "kind": kind,
            "png": str(png.relative_to(ROOT)),
            "source_ids": fam["traces"],
            "checklist_lines": "1,2,3,6 (DRAFT — not a checked file-ready line)",
            "new_matter_flag": (
                "YES — relative to the 18 filed only; FIG. 12 goes into PN-4 (unfiled PPA-21 improvements draft) when the owner files it; takes PN-4's date, not the dates of the 18"
                if fam.get("new_matter")
                else "no (new sheet for later NP / extras; filed packets not edited)"
            ),
            "notes": fam["notes"],
        })
    write_parts_list(out, fam, fig_plan)
    return rendered


def make_family_pdf(fam_id, rendered, title):
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Image, Paragraph, Spacer, PageBreak
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.colors import HexColor
    import html

    out = FAMDIR / fam_id / f"{fam_id}-DRAWINGS-DRAFT.pdf"
    styles = getSampleStyleSheet
    styles.add(ParagraphStyle(name="H", fontName="Times-Bold", fontSize=12, leading=15, spaceAfter=8))
    styles.add(ParagraphStyle(name="B", fontName="Times-Roman", fontSize=8, leading=11, textColor=HexColor("#111")))
    story = [
        Paragraph("DRAFT — FOR the REVIEW  ·  NEW SHEETS (do not amend a filed packet)", styles["H"]),
        Paragraph(html.escape(title), styles["B"]),
        Paragraph("Sunday, November 29, 2026, Pacific Time. No invented dimensions. The owner must approve every figure.", styles["B"]),
        Spacer(1, 8),
    ]
    for fig_id, brief, png, svg in rendered:
        if png.exists:
            story.append(Image(str(png), width=7.4 * inch, height=9.6 * inch, kind="proportional"))
            story.append(PageBreak)
    if story and isinstance(story[-1], PageBreak):
        story.pop
    doc = SimpleDocTemplate(str(out), pagesize=letter,
                            leftMargin=0.4 * inch, rightMargin=0.4 * inch,
                            topMargin=0.35 * inch, bottomMargin=0.35 * inch,
                            title=f"DRAFT drawings — {fam_id}",
                            author="the project work product (draft; for the review)")
    doc.build(story)
    out.chmod(0o600)
    return out


def main:
    FAMDIR.mkdir(parents=True, exist_ok=True)
    fams = family_defs
    index_rows = []
    t0 = datetime.now
    for fam in fams:
        rendered = render_family(fam)
        pdf = make_family_pdf(fam["id"], rendered, fam["title"])
        index_rows.append((fam, rendered, pdf))
        print(f"OK {fam['id']}  figs={len(rendered)}  pdf={pdf.name}", flush=True)

    tr = ROOT / "FIGURE-TRACE-.csv"
    with tr.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["family_id", "family_title", "set", "figure", "brief", "kind",
                                          "png", "source_ids", "checklist_lines", "new_matter_flag", "notes"])
        w.writeheader
        w.writerows(TRACE_ROWS)
    tr.chmod(0o600)

    lines = [
        "# DRAWING INDEX — Phase 3 ()",
        "",
        "**DRAFT FOR the REVIEW.** Sunday, November 29, 2026, Pacific Time (America/Los_Angeles).",
        "",
        "New sheets only. Filed packets were not edited. Phases 4–5 were not started. Nothing was filed, sent, paid, or unsealed.",
        "",
        "Every figure is schematic / assembly-order in style: black-and-white line work, numbered references, no invented dimensions. Where a detail is not the, it is marked TBD by tests/bench or shown as a generic box labelled in the words. Lesser versions are kept (). Military / sealed items are general boxes, named only. Secrets are not drawn.",
        "",
        "The owner must understand and approve every figure before any of these sheets is used in a filing.",
        "",
        "| Family | Set | Figures | Family PDF | Parts list |",
        "|---|---|---|---|---|",
    ]
    for fam, rendered, pdf in index_rows:
        lines.append(
            f"| {fam['id']} | {fam['set']} | {len(rendered)} | `{pdf.relative_to(ROOT)}` | `families/{fam['id']}/PARTS-AND-ASSEMBLY-LIST-{fam['id']}.md` |"
        )
    lines += ["", f"Total families: {len(index_rows)}. Total figures: {len(TRACE_ROWS)}.", ""]
    idx = ROOT / "DRAWING-INDEX-.md"
    idx.write_text("\n".join(lines) + "\n", encoding="utf-8")
    idx.chmod(0o600)
    counts = {fam["id"]: len(rendered) for fam, rendered, pdf in index_rows}
    (SCRATCH / "figure-counts.json").write_text(
        json.dumps({"counts": counts, "total": len(TRACE_ROWS), "families": len(index_rows)}, indent=2),
        encoding="utf-8")
    print("TOTAL", len(TRACE_ROWS), "families", len(index_rows), "elapsed_s", (datetime.now - t0).total_seconds)
    return index_rows


if __name__ == "__main__":
    main

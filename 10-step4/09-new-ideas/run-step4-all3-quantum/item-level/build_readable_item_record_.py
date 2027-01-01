#!/usr/bin/env python3
""": readable Markdown + PDF of the item-level Step 4 record."""
import csv, json, os, re
from xml.sax.saxutils import escape
RUN = "/workspace/legal/09-new-ideas/run-step4-all3-quantum-"
HERE = RUN + "/item-level-"
os.umask(0o077)
rows = list(csv.DictReader(open(HERE + "/INCLUSION-MATRIX-ITEM-LEVEL-.csv", encoding="utf-8")))
C = json.load(open(HERE + "/CHECKS-ITEM-LEVEL-.json"))
orig = json.load(open(RUN + "/step4/COMBINE-ALL3-QUANTUM-.json"))
rep = json.load(open(HERE + "/reproduced-outputs/step4/COMBINE-ALL3-QUANTUM-.json"))
KCOLS = [("T1a", "Q-R2-BOUNCE-RECAP-1"), ("T1b", "Q-R2-PARITY-ROUTER-1"), ("", "Q-R2-4K-SPECIES-MAG-1"), ("T1d", "Q-R2-TRIPOD-SHOTTY-1"), ("T1e", "Q-R2-FADING-WAVE-1"),
         ("T2a", "Q-ION-OPENMID-TRAP-1"), ("T2b", "Q-ION-POLAR-TIMING-012"), ("", "Q-ION-PRISM-RECAP-1"), ("T2d", "Q-ION-MAG-CRYO-SHIELD-1"),
         ("T3a", "Q-PHOT3D-ZEROVAC-1"), ("T3b", "Q-PHOT3D-FUSION-GOLDEN-1"), ("", "Q-PHOT3D-SNSPD-PARITY-1"), ("X", "Q-ALL3-INTEROP-TIE-1")]

def asc(s):
    for a in "\u2010\u2011\u2012\u2013\u2014\u2015\u2212": s = s.replace(a, "-")
    return s

cmp_keys = [k for k in orig if k not in ("verbatim_messages_checked", "verbatim_ideas_and_instructions", "verbatim_newly_added_since_")]
same = {k: orig[k] == rep[k] for k in cmp_keys}
diffs = [k for k in orig if orig[k] != rep.get(k)]
st = C["status_counts"]
mc = C["message_classes"]

L = []
A = L.append
A("# Step 4 Item-Level Record - All 3 Quantum Types vs Every Catalog Item ()")
A("")
A("Built December 18, 2026 (PT) for the \"Fix please\" (). Source run: run-step4-all3-quantum-. The saved script step4/run_step4_all3_quantum.py was re-executed with only its output paths redirected, so the original outputs were not overwritten. Filing packets were not changed.")
A("")
A("## Summary and count reconciliation")
A("")
A("- Catalog items: %d (unique ids %d). Rows in this record: %d." % (C['catalog_items'], C['unique_ids'], C['rows_written_open_csv']))
A("- Comparisons per quantum knob: %d (each knob against every other item, not itself). Directed pairs over all items: %s; finite (tested): %s; skipped: %s." % (C['catalog_items'] - 1, format(orig['directed_pairs_total'], ','), format(orig['directed_pairs_finite'], ','), orig['directed_pairs_skipped']))
A("- Inventions-master rows: %d of 450 present as INV001-INV450 items. Missing: %s." % (C['inventions_master_rows_present'], C['inventions_master_rows_missing'] or 'none'))
A("- Pairs excluded for negative physics / over-unity: 6223 undirected pairs, all involving the %d flagged items %s (3112 + 3111 = 6223). These pairs were still scored; the flag subtracts a penalty of 3 per flagged side." % (len(C['negative_flag_items']), ', '.join(C['negative_flag_items'])))
A("- Items not tested against all 13 quantum knobs: %d%s." % (len(C['not_tested_items']), (": " + ' '.join(C['not_tested_items'])) if C['not_tested_items'] else ""))
A("")
A("### Status counts (overall)")
A("")
A("| Status | Items |")
A("|---|---:|")
for k in ("included", "tested", "low-ranked", "excluded for negative physics / over-unity"):
    A("| %s | %d |" % (k, st.get(k, 0)))
A("| total | %d |" % sum(st.values()))
A("")
A("Status rules, kept consistent with the original scoring:")
A("- excluded for negative physics / over-unity: the item carries the script's negative-physics flag (NEG regex, not cleared by NEGOK).")
A("- included: the item is one of the 13 quantum knobs, HSYLCTL1 (named in the  inclusion matrix), or is in the top-10 open partners of at least one quantum knob as computed by the original method (okj = not PUBLIC-prefix and not private).")
A("- low-ranked: not excluded or included, and its two-way score is 0 or less against every one of the 13 quantum knobs (mostly items with no scoring tags).")
A("- tested: every other item; it has finite forward and reverse scores against all 13 knobs.")
A("- The original run did not save a per-item status, so these labels are derived from its saved scoring rules, not copied from a saved label.")
A("")
A("### Status counts by quantum type")
A("")
heads = ["tested", "included (top-10 partner)", "low-ranked (best two-way <= 0)", "excluded (negative physics / over-unity)", "quantum knob of this type (self)", "quantum knob of another type"]
A("| Type | " + " | ".join(heads) + " |")
A("|---|" + "---:|" * 6)
for t, lab in (("Type 1", "Type 1 solid-state hybrid"), ("Type 2", "Type 2 2D/3D open-middle trapped-ion"), ("Type 3", "Type 3 pure 3D all-photonic"), ("Cross-type", "Cross-type interop")):
    d = C["status_by_type"][t]
    A("| %s | " % lab + " | ".join(str(d.get(k, 0)) for k in heads) + " |")
A("")
A("## Reproduction check against the original saved JSON")
A("")
A("- Identical to the original: " + ', '.join(k for k in cmp_keys if same[k]) + ".")
A("- Differing keys: " + (', '.join(diffs) or 'none') + ".")
for k in diffs:
    A("  - %s: original %s, reproduced %s." % (k, orig[k], rep[k]))
if diffs:
    A("  - Cause: the words log WORDS-MASTER.txt gained messages after the  run (it was modified ). The loader counts every message in the log, and the script's \"through \" label is only text. The catalog, scores, hub-fairness, group results (including every top-10 partner list) and sim results do not depend on these later messages.")
A("")
A("## Verbatim messages (WORDS-MASTER.txt through )")
A("")
A("- Loader entries in the log now: %d; after  (excluded): %d; through  (including t7435ua0): %d." % (C['messages_loader_total_now'], C['messages_after__excluded'], C['messages_through_']))
A("- Original  audit: 7,275 messages through . The 3 entries added since then through  are , t7435ua0 and .")
for k, v in mc.items():
    A("- %s: %d" % (k, v))
A("- Messages mapped to at least one catalog item by an explicit message-id citation in the item's id, origin or description: %d." % C['messages_mapped_to_at_least_one_item'])
A("- Mapping file: MESSAGE-TO-ITEM-MAP-ITEM-LEVEL-.csv (message ids and mapped item ids only, no message text).")
A("- Gap: most messages are not cited by id inside any catalog entry, so an id-citation mapping cannot show message by message whether each message's idea is represented. Those messages are not claimed as mapped. The original audit also only counted messages by a chat/idea rule; it did not map each message to an item.")
A("")
A("## Private items")
A("")
A("- %d items are listed in the open files by id only: " % C['private_items_redacted_in_open_files'] + ", ".join("%d %s" % (v, k) for k, v in C["private_kind_counts"].items()) + ". Their descriptions, earliest ids and cited messages are kept only in /workspace/legal/trade-secrets-private/step4-item-level-/INCLUSION-MATRIX-ITEM-LEVEL-PRIVATE-FULL-.csv.")
A("- Their scores and status are shown, because scores are numbers only.")
A("")
A("## Filing specification check")
A("")
A("- Items whose catalog id appears in the MYSTERIUM-BUNDLE-001 specification text: %d %s." % (C['spec_bundle_yes'], C['spec_bundle_yes_ids']))
A("- Items whose catalog id appears in the MYSTERIUM-Q4K-001 specification text: %d %s." % (C['spec_q4k_yes'], C['spec_q4k_yes_ids']))
A("- Every other item is marked \"not checked\": the specifications do not use catalog ids, and a text match on descriptions would not be reliable. \"not checked\" does not mean the item is absent from the specification.")
A("")
A("## Column key for the item table")
A("")
A("- T1a-T1e: Type 1 solid-state hybrid knobs (" + ", ".join(k for c, k in KCOLS[:5]) + ").")
A("- T2a-T2d: Type 2 trapped-ion knobs (" + ", ".join(k for c, k in KCOLS[5:9]) + ").")
A("- T3a-: Type 3 all-photonic knobs (" + ", ".join(k for c, k in KCOLS[9:12]) + ").")
A("- X: cross-type interop knob Q-ALL3-INTEROP-TIE-1.")
A("- Each value is the two-way score TW = S(knob to item) + S(item to knob). \"self\" means the item is that knob. Forward and reverse scores are in the CSV.")
A("- Status abbreviations: INC = included, TST = tested, LOW = low-ranked, EXC = excluded for negative physics / over-unity.")
A("- Master: inventions-master row number if the item is that row.")
A("")
hdr = ["#", "Item id", "Description / catalog text (short)", "Earliest id & date", "Master", "PUBLIC", "Status"] + [c for c, _ in KCOLS] + ["Bundle spec", "Q4K spec"]
A("| " + " | ".join(hdr) + " |")
A("|" + "---|" * len(hdr))
def short_status(s):
    return {"included": "INC", "tested": "TST", "low-ranked": "LOW", "excluded": "EXC"}.get(s.split(" ")[0], s)
for r in rows:
    d = r["description_or_verbatim"]
    if len(d) > 70: d = d[:67].rstrip() + "..."
    mr = r["inventions_master_row"].replace("row ", "")
    if mr and r["inventions_master_kind"] != "OPEN": mr += " (" + ("sealed" if r["inventions_master_kind"] == "SEALED" else "TS ptr") + ")"
    vals = [r["catalog_index"], r["item_id"], d, r["earliest_id_and_date"], mr, r["PUBLIC_flag"], short_status(r["status"])] + [r[c + "_two_way"] for c, _ in KCOLS] + [
        "yes" if r["in_MYSTERIUM-BUNDLE-001_spec"].startswith("yes") else "not checked",
        "yes" if r["in_MYSTERIUM-Q4K-001_spec"].startswith("yes") else "not checked"]
    vals = [asc(str(v)).replace("|", "/") for v in vals]
    A("| " + " | ".join(vals) + " |")
A("")
A("## Low-ranked and excluded items")
A("")
A("| Item id | Status | Best two-way vs any quantum knob |")
A("|---|---|---:|")
for r in rows:
    if r["status"].startswith(("low-ranked", "excluded")):
        A("| %s | %s | %s |" % (r['item_id'], short_status(r['status']), r['best_two_way_any_quantum_knob']))
md = asc("\n".join(L) + "\n")
open(HERE + "/INCLUSION-MATRIX-ITEM-LEVEL-.md", "w", encoding="utf-8").write(md)
os.chmod(HERE + "/INCLUSION-MATRIX-ITEM-LEVEL-.md", 0o600)

from reportlab.lib.pagesizes import letter, legal, landscape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

ss = getSampleStyleSheet()
body = ParagraphStyle("b", parent=ss["BodyText"], fontName="Helvetica", fontSize=8.5, leading=10.5)
h1 = ParagraphStyle("h", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=14, leading=17)
h2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11, leading=13)
cell = ParagraphStyle("c", parent=ss["BodyText"], fontName="Helvetica", fontSize=5.4, leading=6.4)
cellb = ParagraphStyle("cb", parent=cell, fontName="Helvetica-Bold")

def P(s, st=body):
    s = asc(s)
    s = "".join(ch if ord(ch) < 256 else "?" for ch in s)
    return Paragraph(escape(s), st)

story = []
tbl = None
small_tbl = None
def flush_small():
    global small_tbl
    if small_tbl:
        data = [[P(c, cellb) for c in small_tbl[0]]] + [[P(c, cell) for c in r] for r in small_tbl[1:]]
        t = Table(data, repeatRows=1, hAlign="LEFT")
        t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.2, colors.grey), ("BACKGROUND", (0, 0), (-1, 0), colors.Color(0.9, 0.9, 0.9))]))
        story.append(t); story.append(Spacer(1, 4))
    small_tbl = None
def flush():
    global tbl
    if tbl:
        data = [[P(c, cellb) for c in tbl[0]]] + [[P(c, cell) for c in r] for r in tbl[1:]]
        widths = [20, 84, 190, 70, 34, 32, 28] + [30] * 13 + [42, 42]
        t = Table(data, colWidths=widths, repeatRows=1)
        t.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.2, colors.grey),
            ("BACKGROUND", (0, 0), (-1, 0), colors.Color(0.9, 0.9, 0.9)),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 1.5), ("RIGHTPADDING", (0, 0), (-1, -1), 1.5),
            ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
        ]))
        story.append(t)
    tbl = None

for ln in md.split("\n"):
    if ln.startswith("|"):
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-+:?", c) for c in cells): continue
        if cells and cells[0] == "#":
            tbl = [cells]
        elif tbl is not None:
            tbl.append(cells)
        else:
            if small_tbl is None: small_tbl = []
            small_tbl.append(cells)
        continue
    flush_small()
    if tbl is not None: flush()
    if not ln.strip(): continue
    if ln.startswith("# "): story.append(P(ln[2:], h1))
    elif ln.startswith("## "): story.append(Spacer(1, 4)); story.append(P(ln[3:], h2))
    elif ln.startswith("### "): story.append(P(ln[4:], h2))
    else: story.append(P(ln[2:] if ln.startswith("- ") else ln))
flush_small(); flush()
out = HERE + "/INCLUSION-MATRIX-ITEM-LEVEL-.pdf"
doc = SimpleDocTemplate(out, pagesize=landscape(legal), leftMargin=18, rightMargin=18, topMargin=20, bottomMargin=20, title="Step 4 Item-Level Record ")
def footer(c, d):
    c.setFont("Helvetica", 7); c.drawRightString(landscape(legal)[0] - 18, 10, "Page %d" % d.page)
doc.build(story, onFirstPage=footer, onLaterPages=footer)
os.chmod(out, 0o600)
print("ok", len(rows))

from xml.sax.saxutils import escape
p="build_spec.py"
s=open(p,encoding="utf-8").read()
old = '''def make_table(data, col_widths):
    t = Table(data, colWidths=col_widths, repeatRows=1)'''
assert s.count(old)==1
new = '''_CELL = ParagraphStyle("CellUSPTO", fontName="Times-Roman", fontSize=7.5, leading=9.0, alignment=TA_LEFT)
_CELL_H = ParagraphStyle("CellHeadUSPTO", fontName="Times-Bold", fontSize=7.5, leading=9.0, alignment=TA_LEFT)

def make_table(data, col_widths):
    # Wrap every cell in a Paragraph so long text wraps inside its column
    # instead of overflowing into neighboring columns or off the page.
    data = [
        [Paragraph(escape(str(c)), _CELL_H if r == 0 else _CELL) if not isinstance(c, Paragraph) else c for c in row]
        for r, row in enumerate(data)
    ]
    t = Table(data, colWidths=col_widths, repeatRows=1)'''
s = s.replace(old, new)
open(p,"w",encoding="utf-8").write(s)
print("patched table wrap")

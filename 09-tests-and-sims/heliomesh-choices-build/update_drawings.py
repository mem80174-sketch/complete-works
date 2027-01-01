import fitz, re, os
os.umask(0o077)
from reportlab.pdfbase.pdfmetrics import stringWidth
src='/workspace/legal/heliomesh-us-provisional-2026-12-20/02-MYSTERIUM-HELIOMESH-001-DRAWINGS.pdf'
d=fitz.open(src)
changed=[]
for i,pg in enumerate(d):
    for x in pg.get_contents():
        c=d.xref_stream(x)
        new=re.sub(rb'\((\d{1,2})/21\)', lambda m: b'('+m.group(1)+b'/22)', c)
        def hx(m):
            h=m.group(1)
            if h.upper().endswith(b'2F3231') and len(h)<=10:
                return b'[<'+h[:-2]+b'32'+b'>]'
            return m.group(0)
        new=re.sub(rb'\[<([0-9A-Fa-f]+)>\]', hx, new)
        if new!=c:
            d.update_stream(x,new); changed.append((i+1,x))
print('header streams changed', changed)
pg=d[20]
lab=[]
def tj(x, y, text, size=8):
    return b'\nq\nBT\n1 0 0 1 %.2f %d Tm\n/helv %d Tf [<%s>]TJ\nET\nQ\n' % (x, y, size, text.encode().hex().upper().encode())
for x in pg.get_contents():
    c=d.xref_stream(x)
    if b'434f4d4d45524349414c202f20464c4f4f52' in c:
        w=stringWidth('COMMERCIAL','Helvetica',8)
        d.update_stream(x, tj(110-w/2, 536, 'COMMERCIAL')); lab.append('C')
    elif b'<4d4944444c45>' in c:
        w=stringWidth('MIDDLE / MILITARY','Helvetica',8)
        d.update_stream(x, tj(306-w/2, 536, 'MIDDLE / MILITARY')); lab.append('M')
    elif b'<42455354>' in c:
        w=stringWidth('PRIME / TOP-END BEST','Helvetica',8)
        d.update_stream(x, tj(502-w/2, 536, 'PRIME / TOP-END BEST')); lab.append('P')
print('tier labels', lab)
f22=fitz.open('fig22.pdf')
d.insert_pdf(f22)
d.save('drawings-new.pdf', garbage=3, deflate=True)
print('pages', len(d))

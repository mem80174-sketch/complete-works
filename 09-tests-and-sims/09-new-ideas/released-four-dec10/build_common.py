#!/usr/bin/env python3
# Shared builder for the Dec 10, 2026 packets: markdown -> HTML -> PDF (headless Chrome), simple line-drawing figures, dash and leak checks.
import markdown, re, os, subprocess, json, math, glob, html
CSS = 'body{font-family:"Times New Roman",serif;font-size:11.5pt;line-height:1.45;margin:22mm 20mm}table{border-collapse:collapse;font-size:8.6pt;width:100%}td,th{border:1px solid #777;padding:2px 4px;vertical-align:top}th{background:#eee}h1{font-size:15pt}h2{font-size:12.5pt}h3{font-size:11.5pt}pre{white-space:pre-wrap;border:1px solid #999;padding:4px;font-size:10pt;background:#f6f6f6}'
def md_html(md, title, dst):
    md = re.sub(r'([^\n-][^\n]*)\n(- |\d+\. )', r'\1\n\n\2', md)
    body = markdown.markdown(md, extensions=['tables'])
    open(dst, 'w').write(f'<html><head><meta charset="utf-8"><title>{html.escape(title)}</title><style>{CSS}</style></head><body>{body}</body></html>')
def pdf(src_html, dst_pdf):
    subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={dst_pdf}','file://'+os.path.abspath(src_html)], check=True, capture_output=True, timeout=180)
def pages(p):
    out = subprocess.run(['pdfinfo', p], capture_output=True, text=True).stdout
    return int(re.search(r'Pages:\s+(\d+)', out).group(1))
def md_pdf(md_path, pdf_path, title):
    h = pdf_path[:-4] + '.html'; h = os.path.join(os.path.dirname(md_path), os.path.basename(h))
    md_html(open(md_path).read(), title, h); pdf(h, pdf_path); return pages(pdf_path)
# ---------- figures ----------
W, Hh = 816, 1056
def T(x, y, s, size=13, anchor='middle'):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" fill="black" stroke="none">{html.escape(s)}</text>'
def arrow(x1, y1, x2, y2):
    a = math.atan2(y2-y1, x2-x1); L = 9
    p1 = (x2-L*math.cos(a)+4*math.sin(a), y2-L*math.sin(a)-4*math.cos(a)); p2 = (x2-L*math.cos(a)-4*math.sin(a), y2-L*math.sin(a)+4*math.cos(a))
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/><polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="black"/>'
def box(x, y, w, h, label, num=None, sub=None):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}"/>' + T(x+w/2, y+h/2-(4 if sub else -4), label)
    if sub: s += T(x+w/2, y+h/2+14, sub, 11)
    if num: s += f'<line x1="{x+w}" y1="{y+h/2}" x2="{x+w+36}" y2="{y+h/2-14}" stroke-width="0.8"/>' + T(x+w+40, y+h/2-10, str(num), 13, 'start')
    return s
def lead(x, y, num, dx=40, dy=-20):
    return f'<line x1="{x}" y1="{y}" x2="{x+dx}" y2="{y+dy}" stroke-width="0.8"/>' + T(x+dx+(4 if dx>0 else -4), y+dy+4, str(num), 13, 'start' if dx>0 else 'end')
def fig_blocks(f):
    bx = f['boxes']; n = len(bx); s = ''
    if f.get('layout','col') == 'col':
        h = min(76, (760/n)-24); gap = (780 - n*h)/max(1,n); y0 = 140
        pos = [(150, y0+i*(h+gap), 480, h) for i in range(n)]
        for i,(b,p) in enumerate(zip(bx,pos)):
            s += box(*p, b['t'], b.get('n'), b.get('s'))
            if f.get('chain', True) and i < n-1: s += arrow(390, p[1]+p[3], 390, pos[i+1][1])
    else:
        cols = f.get('cols', 2); rows = math.ceil(n/cols); w = (640/cols)-40; h = min(90, 760/rows-40)
        pos = [(90+(i%cols)*(w+70), 150+(i//cols)*(h+60), w, h) for i in range(n)]
        for b,p in zip(bx,pos): s += box(*p, b['t'], b.get('n'), b.get('s'))
        for a,b in f.get('links', []):
            pa, pb = pos[a], pos[b]
            s += arrow(pa[0]+pa[2]/2, pa[1]+pa[3], pb[0]+pb[2]/2, pb[1]) if pb[1] > pa[1] else arrow(pa[0]+pa[2], pa[1]+pa[3]/2, pb[0], pb[1]+pb[3]/2)
    return s
def fig_custom(f):
    return f['svg']
def build_figs(figs, docket, outdir):
    os.makedirs(outdir, exist_ok=True); pages_html = []
    for i,f in enumerate(figs, 1):
        body = fig_custom(f) if 'svg' in f else fig_blocks(f)
        note = ''.join(T(408, 980+14*k, line, 11) for k,line in enumerate(f.get('notes', [])))
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}" font-family="Arial" font-size="13" stroke="black" fill="none" stroke-width="1.6">'
               + T(408, 70, f'FIG. {i}', 20) + T(408, 92, f['title'], 12) + body + note + T(736, 1040, f'{docket} Sheet {i} of {len(figs)}', 11, 'end') + '</svg>')
        open(os.path.join(outdir, f'FIG-{i:02d}.svg'), 'w').write(svg); pages_html.append(svg)
    h = os.path.join(outdir, 'drawings.html')
    open(h, 'w').write('<html><head><meta charset="utf-8"><style>@page{size:8.5in 11in;margin:0}body{margin:0}div{page-break-after:always;width:8.5in;height:11in;overflow:hidden}</style></head><body>' + ''.join(f'<div>{p}</div>' for p in pages_html) + '</body></html>')
    return h
# ---------- checks ----------
DASH = re.compile('[\u2012\u2013\u2014\u2015\u2212]')
def dash_count(folder):
    tot = {}
    for p in glob.glob(folder + '/**/*', recursive=True):
        if '/backups/' in p or '/superseded' in p or os.path.isdir(p): continue
        if p.endswith('.pdf'):
            t = subprocess.run(['pdftotext', p, '-'], capture_output=True, text=True).stdout
        elif p.endswith(('.md','.html','.svg','.txt','.json','.py')):
            t = open(p, errors='ignore').read()
        else: continue
        tot[os.path.relpath(p, folder)] = len(DASH.findall(t))
    return tot
LEAK = ['syldrun','pn-8h','pn-5a','pn-5b','pn-5c','pn-5d','alchemy','nuclear','weapon','stun','heliomesh','military','California address','birth','phone','trap-and-hold','trapped ion','ion trap','spider']
def leak_scan(folder, allow=()):
    hits = {}
    for p in glob.glob(folder + '/**/*', recursive=True):
        if '/backups/' in p or '/superseded' in p or os.path.isdir(p): continue
        if p.endswith('.pdf'): t = subprocess.run(['pdftotext', p, '-'], capture_output=True, text=True).stdout.lower()
        elif p.endswith(('.md','.html','.svg')): t = open(p, errors='ignore').read().lower()
        else: continue
        for w in LEAK:
            if w in t and w not in allow: hits.setdefault(os.path.relpath(p, folder), []).append(w)
    return hits

import fitz, sys, os
sys.path.insert(0,'.')
from content import BC
P = {
"MYSTERIUM-BUNDLE-001": ("/workspace/legal/provisional-packets-new/MYSTERIUM-BUNDLE-001", "01-MYSTERIUM-BUNDLE-001-SPECIFICATION", "Attorney Docket No.: MYSTERIUM-BUNDLE-001", None),
"MYSTERIUM-Q4K-001": ("/workspace/legal/provisional-packets-new/MYSTERIUM-Q4K-001", "01-MYSTERIUM-Q4K-001-SPECIFICATION", "Attorney Docket No.: MYSTERIUM-Q4K-001", "PROVISIONAL PATENT APPLICATION SPECIFICATION"),
"MYSTERIUM-DOME-001": ("/workspace/legal/provisional-packets-new/MYSTERIUM-DOME-001", "01-MYSTERIUM-DOME-001-SPECIFICATION", "Attorney Docket No.: MYSTERIUM-DOME-001", "PROVISIONAL PATENT APPLICATION SPECIFICATION"),
"MYSTERIUM-SEACITY-001": ("/workspace/legal/provisional-packets-new/MYSTERIUM-SEACITY-001", "01-MYSTERIUM-SEACITY-001-SPECIFICATION", "Attorney Docket No.: MYSTERIUM-SEACITY-001", None),
"MYSTERIUM-VIS-001": ("/workspace/legal/09-new-ideas/packet-385-ai-vision", "MYSTERIUM-VIS-001-specification", "Attorney Docket No.: MYSTERIUM-VIS-001", "PROVISIONAL PATENT APPLICATION SPECIFICATION"),
}
MDSRC = {"MYSTERIUM-VIS-001": "src/PPA-385-spec.md"}
HEAD = "Tier-by-Tier Build Chains and Upgrade Paths for the Licensing Tiers"
INTRO = "Each licensing tier above is matched to a step-by-step build chain, so a licensee can start with today's commercially available parts and upgrade to the next tier without discarding installed hardware."

def md_block(rows):
    s = "\n### " + HEAD + "\n\n" + INTRO + "\n\n| Licensing Tier | Step-by-Step Build Chain | Upgrade Path to Next Tier |\n|---|---|---|\n"
    for a,b,c in rows:
        s += f"| {a} | {b} | {c} |\n"
    return s

def update_md(docket):
    d, base, _, _ = P[docket]
    mp = os.path.join(d, MDSRC.get(docket, base + ".md"))
    s = open(mp, encoding='utf-8').read()
    if HEAD in s:
        print(docket, 'md already has build chain'); return
    s = s.rstrip('\n') + '\n' + md_block(BC[docket])
    open(mp, 'w', encoding='utf-8').write(s)

def draw_content(page, rows, x0, x1, y):
    W = x1 - x0
    page.insert_text((x0, y+11), HEAD, fontname='hebo', fontsize=10.5)
    y += 20
    rc = page.insert_textbox(fitz.Rect(x0, y, x1, y+40), INTRO, fontname='helv', fontsize=9.5, lineheight=1.25)
    y += 40 - rc + 6
    cols = [118, (W-118)*0.56, (W-118)*0.44]
    xs = [x0, x0+cols[0], x0+cols[0]+cols[1], x1]
    hdr = ["Licensing Tier", "Step-by-Step Build Chain", "Upgrade Path to Next Tier"]
    allrows = [hdr] + [list(r) for r in rows]
    for ri, r in enumerate(allrows):
        font = 'hebo' if ri == 0 else 'helv'
        # measure height
        h = 0
        for ci, txt in enumerate(r):
            # estimate lines via textbox dry run on scratch
            tmp = fitz.open(); tp = tmp.new_page(width=612, height=792)
            rc = tp.insert_textbox(fitz.Rect(0, 0, cols[ci]-8, 700), txt, fontname=font, fontsize=8.5, lineheight=1.25)
            used = 700 - rc
            h = max(h, used)
            tmp.close()
        h += 8
        if ri == 0:
            page.draw_rect(fitz.Rect(x0, y, x1, y+h), color=(0,0,0), fill=(0.92,0.92,0.92), width=0.4)
        else:
            page.draw_rect(fitz.Rect(x0, y, x1, y+h), color=(0,0,0), width=0.4)
        for ci in range(1,3):
            page.draw_line((xs[ci], y), (xs[ci], y+h), color=(0,0,0), width=0.4)
        for ci, txt in enumerate(r):
            page.insert_textbox(fitz.Rect(xs[ci]+4, y+4, xs[ci+1]-4, y+h), txt, fontname=font, fontsize=8.5, lineheight=1.25)
        y += h
    return y

def update_pdf(docket):
    d, base, left, right = P[docket]
    pp = os.path.join(d, base + ".pdf")
    doc = fitz.open(pp)
    n0 = doc.page_count
    last = doc[-1]
    last_text = last.get_text()
    if HEAD in last.get_text():
        print(docket, 'pdf already has build chain'); return
    bottom = max(b['bbox'][3] for b in last.get_text('dict')['blocks'] if b.get('lines') and b['bbox'][1] < 700)
    # footer positions
    x0 = 72
    x1 = 540
    if False:
        page = last; y = bottom + 14; mode='same page'
    else:
        page = doc.new_page(width=612, height=792)
        page.insert_text((72, 39), left, fontname='helv', fontsize=8.5)
        if right:
            w = fitz.get_text_length(right, fontname='helv', fontsize=8.5)
            page.insert_text((540 - w, 39), right, fontname='helv', fontsize=8.5)
        np_ = doc.page_count
        # footer style
        ft = last_text
        if 'Page ' in ft and (' of ' in ft):
            lab = f'Page {np_} of {np_}'
            for p in list(doc)[:-1]:
                for h in p.search_for(f'Page '):
                    pass
                for b in p.get_text('dict')['blocks']:
                    for l in b.get('lines', []):
                        t = ''.join(s['text'] for s in l['spans']).strip()
                        if t.startswith('Page ') and t.endswith(f' of {n0}') and l['bbox'][1] > 700:
                            r = fitz.Rect(l['bbox'])
                            p.add_redact_annot(fitz.Rect(r.x0-1, r.y0-1, r.x1+1, r.y1+1), fill=(1,1,1))
                            p.apply_redactions(images=0, graphics=0)
                            nt = t.replace(f' of {n0}', f' of {np_}')
                            size = l['spans'][0]['size']
                            w = fitz.get_text_length(nt, fontname='helv', fontsize=size)
                            cx = (r.x0 + r.x1) / 2
                            p.insert_text((cx - w/2, l['spans'][0]['origin'][1]), nt, fontname='helv', fontsize=size)
        else:
            lab = f'- {np_} -'
        w = fitz.get_text_length(lab, fontname='helv', fontsize=8.5)
        page.insert_text((306 - w/2, 745), lab, fontname='helv', fontsize=8.5)
        y = 70; mode='new page'
    yend = draw_content(page, BC[docket], x0, x1, y)
    print(docket, mode, 'pages', n0, '->', doc.page_count, 'content ends y', round(yend,1))
    doc.save(pp + '.tmp', garbage=3, deflate=True)
    os.replace(pp + '.tmp', pp)

if __name__ == '__main__':
    for dk in sys.argv[1:]:
        update_md(dk); update_pdf(dk)

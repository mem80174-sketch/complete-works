import re,sys,subprocess
P='/workspace/legal/provisional-packets-new'
def pdftext(f):
    return subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout
def tables(md):
    """return list of (startline, rows list of first-col)"""
    lines=md.split('\n'); tabs=[]; cur=None
    for i,l in enumerate(lines):
        if l.strip().startswith('|'):
            if cur is None: cur=[i+1,[]]
            cells=[c.strip() for c in l.strip().strip('|').split('|')]
            if re.fullmatch(r'\d{3,4}',cells[0]): cur[1].append(cells[0])
        else:
            if cur is not None: tabs.append(cur); cur=None
    if cur: tabs.append(cur)
    return tabs
def check(name, mdp, drawp, ndigits):
    md=open(mdp).read(); dt=pdftext(drawp)
    tabs=tables(md)
    print('==',name,'tables (line, rows):',[(t[0],len(t[1])) for t in tabs])
    allrows=[r for t in tabs for r in t[1]]
    listed=set(allrows)
    pat=r'\b\d{%d}\b'%ndigits if ndigits else r'\b\d{3,4}\b'
    dn=set(re.findall(pat,dt))
    # drawing numerals: candidates are numbers that are in listed or look like numerals; filter decimals
    dn={n for n in dn if not re.search(r'\d\.'+n, dt)}
    print(' drawing numeral candidates not in any parts table:',sorted(dn-listed))
    spec_nonlist = md
    # numerals in listed but not elsewhere in description (outside tables)
    desc_lines=[l for l in md.split('\n') if not l.strip().startswith('|')]
    desc='\n'.join(desc_lines)
    missing_desc=[n for n in sorted(listed) if not re.search(r'\b'+n+r'\b',desc)]
    print(' parts-list numerals not in description text:',missing_desc)
    missing_draw=[n for n in sorted(listed) if n not in dn]
    print(' parts-list numerals not found in drawings:',missing_draw)
    dups=[n for n in listed if allrows.count(n)>1]
    print(' numerals appearing in more than one table row:',sorted(set(dups)))
    return listed,dn
if __name__=='__main__':
    B=P+'/MYSTERIUM-BUNDLE-001/'; Q=P+'/MYSTERIUM-Q4K-001/'
    check('BUNDLE',B+'01-MYSTERIUM-BUNDLE-001-SPECIFICATION.md',B+'02-MYSTERIUM-BUNDLE-001-DRAWINGS.pdf',4)
    check('Q4K',Q+'01-MYSTERIUM-Q4K-001-SPECIFICATION.md',Q+'02-MYSTERIUM-Q4K-001-DRAWINGS.pdf',0)

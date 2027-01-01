import re, subprocess, os, stat, pymupdf
from collections import Counter
P='/workspace/legal/provisional-packets-new/MYSTERIUM-BUNDLE-001/'
MD=P+'01-MYSTERIUM-BUNDLE-001-SPECIFICATION.md'; SP=P+'01-MYSTERIUM-BUNDLE-001-SPECIFICATION.pdf'; DR=P+'02-MYSTERIUM-BUNDLE-001-DRAWINGS.pdf'; SB=P+'03-MYSTERIUM-BUNDLE-001-PTO-SB-15A-UNSIGNED.pdf'
def txt(pdf):
    return subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout
md=open(MD).read(); sp=txt(SP); dr=txt(DR)
def pages(pdf): return int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo',pdf],capture_output=True,text=True).stdout).group(1))
L=md.split('\n')
def tables():
    tabs=[];cur=None
    for i,l in enumerate(L):
        if l.strip().startswith('|'):
            if cur is None: cur=[]
            if not re.match(r'^\|[\s:\-|]+\|$', l.strip()): cur.append([c.strip() for c in l.strip().strip('|').split('|')])
        else:
            if cur: tabs.append(cur); cur=None
    if cur: tabs.append(cur)
    return tabs
T=tables()
for t in T: print('table header', t[0], 'rows', len(t)-1, 'colcounts', dict(Counter(len(r) for r in t)))
parts=[t for t in T if len(t[0])==5]
uni=[t for t in T if t[0][0]=='Reference Numeral']
print('five-col tables', len(parts), 'unified tables', len(uni))
src={}
for t in parts:
    if t in uni: continue
    for r in t[1:]: src[r[0]]=r
print('part table rows', len(src))
urows=[r for t in uni for r in t[1:]]
nums=[r[0] for r in urows]
print('unified headers', [t[0] for t in uni])
print('unified rows', len(urows), 'unique', len(set(nums)), 'dups', [n for n,c in Counter(nums).items() if c>1])
print('unified empty cells', sum(1 for r in urows for c in r if not c), 'rows not 5 cols', sum(1 for r in urows if len(r)!=5))
print('unified rows identical to part-table rows', all(src.get(r[0])==r for r in urows), 'set equal', set(nums)==set(src))
EXP=set(src)
inblock=lambda n: 1100<=n<=1612 or 2100<=n<=2522 or 3100<=n<=4010
def toks(s): return set(int(x) for x in re.findall(r'(?<![\d.,])(\d{4})(?!\d)', s) if inblock(int(x)))
D=toks(dr); S=toks(sp+'\n'+md)
print('drawings numerals', len(D), 'missing', sorted(EXP-D), 'extra', sorted(D-EXP))
print('spec numerals', len(S), 'missing', sorted(EXP-S), 'extra', sorted(S-EXP))
# names consistency: each numeral in text? check drawing tokens outside blocks
print('spec pages', pages(SP), 'drawing sheets', pages(DR), 'SB pages', pages(SB), 'total', pages(SP)+pages(DR))
# figures
figs=[]
d=pymupdf.open(DR)
for i in range(len(d)):
    t=d[i].get_text()
    figs.append((i+1, sorted(set(int(x) for x in re.findall(r'FIG\.\s*(\d+)', t))), sorted(set(re.findall(r'Sheet\s+(\d+/\d+)', t))), 'MYSTERIUM-BUNDLE-001' in t))
print('sheets figs:', figs)
print('raster images in drawings', sum(len(d[i].get_images()) for i in range(len(d))))
# color check
col=0
for i in range(len(d)):
    for drw in d[i].get_drawings():
        for c in (drw.get('color'), drw.get('fill')):
            if c and len(set(round(v,3) for v in c))>1: col+=1
    for b in d[i].get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            for s in l['spans']:
                if s['color']!=0: col+=1
print('non-gray color items in drawings', col)

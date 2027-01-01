import re, subprocess
from collections import Counter
P='/workspace/legal/provisional-packets-new/MYSTERIUM-BUNDLE-001/'
def txt(f): return subprocess.run(['pdftotext','-layout',P+f,'-'],capture_output=True,text=True).stdout
md=open(P+'01-MYSTERIUM-BUNDLE-001-SPECIFICATION.md').read()
sp=txt('01-MYSTERIUM-BUNDLE-001-SPECIFICATION.pdf'); dr=txt('02-MYSTERIUM-BUNDLE-001-DRAWINGS.pdf')
rows=lambda L:[ [c.strip() for c in l.strip().strip('|').split('|')] for l in L]
L=md.split('\n')
tabs=[];cur=None
for l in L:
    if l.strip().startswith('|'):
        if cur is None: cur=[]
        if not re.match(r'^\|[\s:\-|]+\|$', l.strip()): cur.append([c.strip() for c in l.strip().strip('|').split('|')])
    else:
        if cur: tabs.append(cur); cur=None
if cur: tabs.append(cur)
part={};uni={}
for t in tabs:
    tgt = uni if t[0][0]=='Reference Numeral' else part
    for r in t[1:]:
        if re.fullmatch(r'\d{4}',r[0]): tgt[r[0]]=r
print('tables', len(tabs), 'col counts', [dict(Counter(len(r) for r in t)) for t in tabs])
EXP=set(part)
print('part rows',len(part),'unified rows',len(uni),'identical',part==uni)
inb=lambda n: 1100<=n<=1612 or 2100<=n<=2522 or 3100<=n<=4010
def toks(s):
    return set(x for x in re.findall(r'(?<![\d.,\-/])(\d{4})(?![\d.,\-/])', s) if inb(int(x)))
D=toks(dr); S=toks(sp); M=toks(md)
print('listed',len(EXP),'in drawings',len(D&EXP),'listed missing from drawings',sorted(EXP-D),'drawing tokens not listed',sorted(D-EXP))
print('listed missing from spec pdf',sorted(EXP-S),'spec pdf tokens not listed',sorted(S-EXP))
print('listed missing from md',sorted(EXP-M),'md tokens not listed',sorted(M-EXP))
# text occurrences of extra tokens
for x in sorted((D|S)-EXP):
    for name,t in (('draw',dr),('spec',sp)):
        for m in re.finditer(r'(?<!\d)'+x+r'(?!\d)',t):
            print(x,name,repr(t[max(0,m.start()-40):m.end()+20].replace('\n',' ')))
            break

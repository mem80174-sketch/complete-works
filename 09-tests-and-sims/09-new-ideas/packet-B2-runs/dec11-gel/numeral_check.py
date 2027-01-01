import re,glob
P='/workspace/legal/09-new-ideas/packet-B2-hyperid-gel-medium/'
spec=open(P+'src/PPA-B2-HY-spec.md').read()
nums=re.findall(r'^- (105\d\d): (.*)$',spec,re.M)
ids=[n for n,_ in nums]
print('numeral table',len(ids),'unique',len(set(ids)),min(ids),max(ids))
d=set()
for f in glob.glob(P+'src/figs/FIG-*.svg'):
    t=re.sub(r'<[^>]+>',' ',open(f).read())
    d|=set(re.findall(r'(?<![\d.])(10\d{3})(?![\d.])',t))
print('drawing numerals not in table:',sorted(d-set(ids)),'| drawn',len(d))
body=spec.split('## 6. DETAILED')[1]
tbl_start=body.index('### 6.11'); tbl_end=body.index('### 6.12')
txt=body[:tbl_start]+body[tbl_end:]
used=set(re.findall(r'(?<![\d.,/])(105\d\d)(?![\d.])',txt))|d
print('table numerals not drawn or used in text:',sorted(set(ids)-used))
print('text numerals not in table:',sorted(set(re.findall(r'(?<![\d.,/])(105\d\d)(?![\d.])',txt))-set(ids)))

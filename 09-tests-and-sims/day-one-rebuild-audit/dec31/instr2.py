import re
skip=re.compile(r"filing|outreach|website|lawyer|usage|business email|subscription|X reply|gift post|licensing|pinned|account|billing|sign|pro bono|builders|X ads|X cleanup|teaser|email|shared post|shared X post", re.I)
lines=open('instr.txt').read().splitlines()
for n,l in enumerate(lines):
    if n<150: continue
    p=l.split(' | ')
    if len(p)>3 and skip.search(p[3]): continue
    if int(p[0])>=6107: continue
    print(l[:200])

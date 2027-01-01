import re,json
src=open('../../IDEA-PRISM-OPTICAL-STACK.md',encoding='utf-8').read
parts=re.split(r'\n(?=## )',src)
out=[]
for p in parts:
    h=p.split('\n',1)[0]
    if not re.search(r'(?i)project|verbatim|the words',h): continue
    if 'paraphrase' in h.lower and 'verbatim' not in h.lower.replace('not verbatim',''): pass
    body=p.split('\n',1)[1] if '\n' in p else ''
    qs=re.findall(r'[“"]([^”"\n]{12,}?)[”"](?=\s|$|[.,;:)])',body)
    # also blockquote lines
    bq=[l[2:].strip for l in body.split('\n') if l.startswith('> ')]
    out.append(dict(head=h[3:].strip,quotes=qs,blockquotes=bq))
json.dump(out,open('words_idea.json','w'),indent=1,ensure_ascii=False)
tot=sum(len(q) for o in out for q in o['quotes'])
print(len(out),'sections',tot,'chars')
